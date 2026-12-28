"""Inspect, audit data quality, compute trapezoidal electrical energy (Wh),
and propose a flight-level train/val/test split for the CMU DJI Matrice 100
dataset (Phase 2.2).

Reads ONLY from unmodified raw files under:
    02_Datasets/CMU_Drone_Dataset/raw/

Writes processed summary artifacts (never modifying raw/) under:
    02_Datasets/CMU_Drone_Dataset/processed/
        - flight_energy_summary.csv
        - flight_split_proposal.csv
        - inspection_summary.json

Strict rules:
- Never modify original raw files.
- Never train ML models or run optimization in Phase 2.2.
- Never fabricate missing measurements.
- Strictly enforce Decision D4: empirical payload evidence is supported only up to 500 g.
"""

from __future__ import annotations

import json
import math
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CMU_DIR = PROJECT_ROOT / "02_Datasets" / "CMU_Drone_Dataset"
RAW_DIR = CMU_DIR / "raw"
PROC_DIR = CMU_DIR / "processed"
META_DIR = CMU_DIR / "metadata"

RANDOM_SEED = 42
ACTIVE_CURRENT_THRESHOLD_A = 5.0  # Threshold distinguishing motor-on flight from ground idle
MAX_EMPIRICAL_PAYLOAD_G = 500.0


def haversine_m(lon1: np.ndarray, lat1: np.ndarray, lon2: np.ndarray, lat2: np.ndarray) -> np.ndarray:
    """Vectorized Haversine horizontal distance in meters between consecutive WGS84 points."""
    r = 6371000.0
    p1 = np.radians(lat1)
    p2 = np.radians(lat2)
    dp = np.radians(lat2 - lat1)
    dl = np.radians(lon2 - lon1)
    a = np.sin(dp / 2.0) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2.0) ** 2
    return 2.0 * r * np.arcsin(np.sqrt(np.clip(a, 0.0, 1.0)))


def inspect_master_flights_csv() -> Dict[str, Any]:
    """Inspect combined flights.csv schema, row count, null counts, and flight IDs."""
    fpath = RAW_DIR / "flights.csv"
    if not fpath.exists():
        return {"present": False}

    total_rows = 0
    columns: List[str] = []
    null_counts: Dict[str, int] = {}
    flight_ids: set[int] = set()
    neg_current_rows = 0
    invalid_voltage_rows = 0

    for i, chunk in enumerate(pd.read_csv(fpath, chunksize=100_000, low_memory=False)):
        if i == 0:
            columns = list(chunk.columns)
            null_counts = {c: 0 for c in columns}
        total_rows += len(chunk)
        for c in columns:
            null_counts[c] += int(chunk[c].isna().sum())
        if "flight" in chunk.columns:
            flight_ids.update(int(x) for x in chunk["flight"].dropna().unique())
        if "battery_current" in chunk.columns:
            neg_current_rows += int((chunk["battery_current"] < 0).sum())
        if "battery_voltage" in chunk.columns:
            invalid_voltage_rows += int(((chunk["battery_voltage"] <= 0) | (chunk["battery_voltage"] > 33.0)).sum())

    return {
        "present": True,
        "size_bytes": fpath.stat().st_size,
        "total_rows": total_rows,
        "columns": columns,
        "unique_flights": len(flight_ids),
        "null_counts": null_counts,
        "neg_current_rows": neg_current_rows,
        "invalid_voltage_rows": invalid_voltage_rows,
    }


def inspect_raw_rosbags_zip(all_flight_ids: set[int]) -> Dict[str, Any]:
    zpath = RAW_DIR / "raw_files.zip"
    if not zpath.exists():
        return {"present": False}
    with zipfile.ZipFile(zpath, "r") as zf:
        names = [n for n in zf.namelist() if not n.endswith("/") and "__MACOSX" not in n]
        exts: Dict[str, int] = {}
        bag_ids: set[int] = set()
        for n in names:
            ext = Path(n).suffix.lower() or "(none)"
            exts[ext] = exts.get(ext, 0) + 1
            parts = Path(n).parts
            for p in parts:
                if p.isdigit():
                    bag_ids.add(int(p))
    return {
        "present": True,
        "size_bytes": zpath.stat().st_size,
        "file_count": len(names),
        "extension_counts": exts,
        "flights_missing_rosbag": sorted(all_flight_ids - bag_ids),
        "sample_entries": names[:10],
    }


def classify_flight_usability(row: Dict[str, Any]) -> Tuple[str, str]:
    """Classify each flight for empirical modeling usability with explicit exclusion reasons."""
    route = str(row["route"]).strip()
    payload = float(row["payload_g"])

    if row["n_rows"] < 2 or row["duration_s"] <= 0:
        return "EXCLUDED_DATA_QUALITY", "Insufficient rows or non-positive duration"
    if row["voltage_nulls"] > 0 or row["current_nulls"] > 0 or row["time_nulls"] > 0:
        return "EXCLUDED_DATA_QUALITY", "Missing voltage, current, or time measurements"
    if row["invalid_voltage_rows"] > 0:
        return "EXCLUDED_DATA_QUALITY", "Non-positive or out-of-sensor-range (>33 V) battery voltage"
    if row["non_monotonic_dt_count"] > 0:
        return "EXCLUDED_DATA_QUALITY", "Non-monotonic (negative dt) timestamps detected"

    if route.startswith("A"):
        if row["energy_trap_wh"] <= 0:
            return (
                "ANCILLARY_GROUND_TEST",
                "Ground avionics test (A1: no props/no motors); slight negative raw current (~-0.15 A) reflects Mauch PL-200 Hall sensor zero-offset",
            )
        return "ANCILLARY_GROUND_TEST", "Ground avionics/ancillary power test (not flying mission)"

    if not math.isfinite(row["energy_trap_wh"]) or row["energy_trap_wh"] <= 0:
        return "EXCLUDED_DATA_QUALITY", "Non-positive or non-finite integrated electrical energy"
    if route == "H":
        return "USABLE_HOVER_TEST", "Low-altitude hover test (3 m AGL); separate from cruise/delivery flights"
    if payload > MAX_EMPIRICAL_PAYLOAD_G:
        return (
            "OUTLIER_GT500G_DIAGNOSTIC_ONLY",
            f"Single exploratory flight at {payload:.0f} g (>500 g empirical design limit; cannot validate heavy payloads per D4)",
        )
    if row["max_dt_s"] > 5.0:
        return "USABLE_WITH_GAP_WARNING", f"Operational flight <=500 g with telemetry gap (max dt={row['max_dt_s']:.2f} s)"
    return "USABLE_OPERATIONAL_LE500G", "Valid operational flight within documented <=500 g empirical payload range"


def assign_flight_level_splits(summary_df: pd.DataFrame) -> pd.DataFrame:
    """Propose a reproducible stratified 70/15/15 FLIGHT-LEVEL train/val/test split.

    Guarantees:
    - Every flight ID belongs to exactly one partition (zero row-level leakage).
    - Operational flights <= 500 g are stratified by (payload_g, altitude_group) using RANDOM_SEED=42.
    - Non-operational flights (ancillary, hover) and >500 g outlier are placed in explicit reference partitions.
    """
    rng = np.random.default_rng(RANDOM_SEED)
    out = summary_df[
        [
            "flight_id",
            "date",
            "route",
            "payload_g",
            "speed_cmd_ms",
            "altitude_cmd_raw",
            "n_rows",
            "duration_s",
            "energy_trap_wh",
            "usability_class",
        ]
    ].copy()
    out["proposed_split"] = ""
    out["stratification_key"] = ""

    eligible_mask = out["usability_class"].isin(
        ["USABLE_OPERATIONAL_LE500G", "USABLE_WITH_GAP_WARNING"]
    )
    out.loc[out["usability_class"] == "ANCILLARY_GROUND_TEST", "proposed_split"] = "reference_ancillary_only"
    out.loc[out["usability_class"] == "USABLE_HOVER_TEST", "proposed_split"] = "reference_hover_only"
    out.loc[out["usability_class"] == "OUTLIER_GT500G_DIAGNOSTIC_ONLY", "proposed_split"] = "diagnostic_outlier_750g_only"
    out.loc[out["usability_class"] == "EXCLUDED_DATA_QUALITY", "proposed_split"] = "excluded_quality"

    eligible = out[eligible_mask].copy()
    eligible["strat_key"] = (
        eligible["payload_g"].astype(int).astype(str)
        + "g_alt"
        + eligible["altitude_cmd_raw"].astype(str)
    )

    assignments: Dict[int, Tuple[str, str]] = {}
    # Deterministic per-stratum proportional 70/15/15 assignment
    for skey, grp in eligible.groupby("strat_key", sort=True):
        fids = grp["flight_id"].to_numpy().copy()
        rng.shuffle(fids)
        n = len(fids)
        if n == 1:
            splits = ["train"]
        elif n == 2:
            splits = ["train", "test"]
        else:
            n_val = max(1, int(round(0.15 * n)))
            n_test = max(1, int(round(0.15 * n)))
            n_train = n - n_val - n_test
            if n_train < 1:
                n_train = 1
                n_val = max(0, (n - 1) // 2)
                n_test = n - n_train - n_val
            splits = ["train"] * n_train + ["val"] * n_val + ["test"] * n_test
        for fid, sp in zip(fids, splits):
            assignments[int(fid)] = (sp, str(skey))

    for idx, row in out[eligible_mask].iterrows():
        sp, skey = assignments[int(row["flight_id"])]
        out.at[idx, "proposed_split"] = sp
        out.at[idx, "stratification_key"] = skey

    out.loc[~eligible_mask, "stratification_key"] = out.loc[~eligible_mask, "usability_class"]
    return out


def main() -> int:
    PROC_DIR.mkdir(parents=True, exist_ok=True)
    META_DIR.mkdir(parents=True, exist_ok=True)

    params_df = pd.read_csv(RAW_DIR / "parameters.csv")
    params_map = {int(r["flight"]): r for _, r in params_df.iterrows()}

    flights_zip_path = RAW_DIR / "flights.zip"
    per_flight_rows: List[Dict[str, Any]] = []
    global_col_nulls: Dict[str, int] = {}
    all_dts: List[np.ndarray] = []
    sample_columns: List[str] = []

    with zipfile.ZipFile(flights_zip_path, "r") as zf:
        csv_members = sorted(
            [n for n in zf.namelist() if n.endswith(".csv") and "__MACOSX" not in n]
        )
        zip_flight_ids = {int(Path(n).stem) for n in csv_members}

        for member in csv_members:
            fid = int(Path(member).stem)
            with zf.open(member) as fh:
                df = pd.read_csv(fh)
            if not sample_columns:
                sample_columns = list(df.columns)
                global_col_nulls = {c: 0 for c in sample_columns}
            for c in sample_columns:
                global_col_nulls[c] += int(df[c].isna().sum())

            n_rows = len(df)
            exact_dup_rows = int(df.duplicated().sum())
            dup_time_rows = int(df["time"].duplicated().sum())

            t = df["time"].to_numpy(dtype=float)
            v = df["battery_voltage"].to_numpy(dtype=float)
            curr = df["battery_current"].to_numpy(dtype=float)
            wspd = df["wind_speed"].to_numpy(dtype=float)
            wang = df["wind_angle"].to_numpy(dtype=float)
            lon = df["position_x"].to_numpy(dtype=float)
            lat = df["position_y"].to_numpy(dtype=float)
            alt_z = df["position_z"].to_numpy(dtype=float)
            vx = df["velocity_x"].to_numpy(dtype=float)
            vy = df["velocity_y"].to_numpy(dtype=float)
            vz = df["velocity_z"].to_numpy(dtype=float)

            dt = np.diff(t)
            non_mono = int(np.sum(dt < 0))
            zero_dt = int(np.sum(dt == 0))
            pos_dt = dt[dt > 0]
            if len(pos_dt) > 0:
                all_dts.append(pos_dt)
            med_dt = float(np.median(pos_dt)) if len(pos_dt) > 0 else float("nan")
            mean_dt = float(np.mean(pos_dt)) if len(pos_dt) > 0 else float("nan")
            p95_dt = float(np.percentile(pos_dt, 95)) if len(pos_dt) > 0 else float("nan")
            max_dt = float(np.max(pos_dt)) if len(pos_dt) > 0 else float("nan")
            gaps_gt_1s = int(np.sum(dt > 1.0))
            gaps_gt_5s = int(np.sum(dt > 5.0))
            eff_hz = (1.0 / med_dt) if (math.isfinite(med_dt) and med_dt > 0) else float("nan")

            duration_s = float(t[-1] - t[0]) if n_rows >= 2 else 0.0

            # Instantaneous power P = V * I (W)
            power_w = v * curr
            # Trapezoidal integration over timestamps: Wh = sum(0.5*(P_k + P_{k+1}) * dt_k / 3600)
            valid_step = np.isfinite(power_w[:-1]) & np.isfinite(power_w[1:]) & np.isfinite(dt) & (dt >= 0)
            energy_trap_wh = float(np.sum(0.5 * (power_w[:-1][valid_step] + power_w[1:][valid_step]) * dt[valid_step]) / 3600.0)
            energy_rect_wh = float(np.sum(power_w[:-1][valid_step] * dt[valid_step]) / 3600.0)

            # Active motor-on energy (I >= 5 A) to separate ground-idle standby from airborne consumption
            active_step = valid_step & ((curr[:-1] >= ACTIVE_CURRENT_THRESHOLD_A) | (curr[1:] >= ACTIVE_CURRENT_THRESHOLD_A))
            energy_active_trap_wh = float(np.sum(0.5 * (power_w[:-1][active_step] + power_w[1:][active_step]) * dt[active_step]) / 3600.0)
            active_duration_s = float(np.sum(dt[active_step]))

            # Horizontal & 3D path length from GNSS position_x (lon), position_y (lat), position_z (m)
            d_horiz = haversine_m(lon[:-1], lat[:-1], lon[1:], lat[1:])
            dz = np.diff(alt_z)
            d_3d = np.sqrt(d_horiz ** 2 + dz ** 2)
            valid_pos = np.isfinite(d_horiz) & (d_horiz < 200.0)  # Guard against any single-step GPS jump
            horiz_dist_m = float(np.sum(d_horiz[valid_pos]))
            path_3d_dist_m = float(np.sum(d_3d[valid_pos]))
            gps_jump_steps = int(np.sum(d_horiz >= 200.0))

            horiz_speed = np.sqrt(vx ** 2 + vy ** 2)
            rel_alt = alt_z - np.nanmin(alt_z) if np.any(np.isfinite(alt_z)) else np.array([np.nan])

            pmeta = params_map.get(fid)
            rec = {
                "flight_id": fid,
                "date": str(pmeta["date"]) if pmeta is not None else "",
                "local_time": str(pmeta["local_time"]) if pmeta is not None else "",
                "route": str(pmeta["route"]) if pmeta is not None else "",
                "payload_g": float(pmeta["payload"]) if pmeta is not None else float("nan"),
                "speed_cmd_ms": float(pmeta["speed"]) if pmeta is not None else float("nan"),
                "altitude_cmd_raw": str(pmeta["altitude"]) if pmeta is not None else "",
                "n_rows": n_rows,
                "duration_s": round(duration_s, 3),
                "active_duration_s": round(active_duration_s, 3),
                "median_dt_s": round(med_dt, 4),
                "mean_dt_s": round(mean_dt, 4),
                "p95_dt_s": round(p95_dt, 4),
                "max_dt_s": round(max_dt, 4),
                "effective_hz": round(eff_hz, 2),
                "exact_dup_rows": exact_dup_rows,
                "dup_time_rows": dup_time_rows,
                "non_monotonic_dt_count": non_mono,
                "zero_dt_count": zero_dt,
                "gaps_gt_1s": gaps_gt_1s,
                "gaps_gt_5s": gaps_gt_5s,
                "time_nulls": int(df["time"].isna().sum()),
                "voltage_nulls": int(df["battery_voltage"].isna().sum()),
                "current_nulls": int(df["battery_current"].isna().sum()),
                "wind_nulls": int(df["wind_speed"].isna().sum() + df["wind_angle"].isna().sum()),
                "invalid_voltage_rows": int(((v <= 0) | (v > 33.0)).sum()),
                "neg_current_rows": int((curr < 0).sum()),
                "high_current_gt100a_rows": int((curr > 100.0).sum()),
                "invalid_wind_rows": int(((wspd < 0) | (wang < 0) | (wang > 360.0)).sum()),
                "voltage_min_v": round(float(np.nanmin(v)), 3),
                "voltage_mean_v": round(float(np.nanmean(v)), 3),
                "voltage_max_v": round(float(np.nanmax(v)), 3),
                "current_min_a": round(float(np.nanmin(curr)), 3),
                "current_mean_a": round(float(np.nanmean(curr)), 3),
                "current_max_a": round(float(np.nanmax(curr)), 3),
                "power_mean_w": round(float(np.nanmean(power_w)), 2),
                "power_max_w": round(float(np.nanmax(power_w)), 2),
                "energy_trap_wh": round(energy_trap_wh, 4),
                "energy_rect_wh": round(energy_rect_wh, 4),
                "trap_vs_rect_diff_pct": round(abs(energy_trap_wh - energy_rect_wh) / energy_trap_wh * 100.0, 4) if energy_trap_wh > 0 else float("nan"),
                "energy_active_trap_wh": round(energy_active_trap_wh, 4),
                "horiz_dist_m": round(horiz_dist_m, 2),
                "path_3d_dist_m": round(path_3d_dist_m, 2),
                "gps_jump_steps_ge200m": gps_jump_steps,
                "max_horiz_speed_ms": round(float(np.nanmax(horiz_speed)), 3),
                "max_rel_alt_m": round(float(np.nanmax(rel_alt)), 2),
                "wind_speed_mean_ms": round(float(np.nanmean(wspd)), 3),
                "wind_speed_max_ms": round(float(np.nanmax(wspd)), 3),
            }
            uclass, ureason = classify_flight_usability(rec)
            rec["usability_class"] = uclass
            rec["usability_notes"] = ureason
            per_flight_rows.append(rec)

    summary_df = pd.DataFrame(per_flight_rows).sort_values("flight_id").reset_index(drop=True)
    summary_df.to_csv(PROC_DIR / "flight_energy_summary.csv", index=False)

    split_df = assign_flight_level_splits(summary_df)
    split_df.to_csv(PROC_DIR / "flight_split_proposal.csv", index=False)

    # Check parameter-vs-zip ID alignment and master flights.csv consistency
    param_ids = set(int(x) for x in params_df["flight"].unique())
    master_info = inspect_master_flights_csv()
    rosbag_info = inspect_raw_rosbags_zip(param_ids)

    concat_dts = np.concatenate(all_dts) if all_dts else np.array([np.nan])

    # Local time format anomalies in parameters.csv
    local_time_anomalies = []
    for _, r in params_df.iterrows():
        lt = str(r["local_time"]).strip()
        try:
            hr = int(lt.split(":")[0])
            if hr < 6 or hr > 20:
                local_time_anomalies.append({"flight_id": int(r["flight"]), "date": str(r["date"]), "local_time": lt})
        except Exception:
            local_time_anomalies.append({"flight_id": int(r["flight"]), "date": str(r["date"]), "local_time": lt})

    op_le500 = summary_df[summary_df["usability_class"].isin(["USABLE_OPERATIONAL_LE500G", "USABLE_WITH_GAP_WARNING"])]

    inspection_summary = {
        "parameters_csv_rows": len(params_df),
        "parameters_csv_columns": list(params_df.columns),
        "flights_zip_csv_count": len(zip_flight_ids),
        "param_vs_zip_missing_in_zip": sorted(param_ids - zip_flight_ids),
        "param_vs_zip_missing_in_params": sorted(zip_flight_ids - param_ids),
        "per_flight_columns": sample_columns,
        "total_telemetry_rows_across_zip": int(summary_df["n_rows"].sum()),
        "total_flight_hours": round(float(summary_df["duration_s"].sum() / 3600.0), 3),
        "total_active_flight_hours": round(float(summary_df["active_duration_s"].sum() / 3600.0), 3),
        "total_horiz_distance_km": round(float(summary_df["horiz_dist_m"].sum() / 1000.0), 3),
        "total_3d_distance_km": round(float(summary_df["path_3d_dist_m"].sum() / 1000.0), 3),
        "global_sampling_dt_s": {
            "median": round(float(np.median(concat_dts)), 4),
            "mean": round(float(np.mean(concat_dts)), 4),
            "p05": round(float(np.percentile(concat_dts, 5)), 4),
            "p95": round(float(np.percentile(concat_dts, 95)), 4),
            "max": round(float(np.max(concat_dts)), 4),
            "effective_median_hz": round(float(1.0 / np.median(concat_dts)), 2),
        },
        "global_column_nulls": global_col_nulls,
        "total_exact_dup_rows": int(summary_df["exact_dup_rows"].sum()),
        "total_dup_time_rows": int(summary_df["dup_time_rows"].sum()),
        "total_non_monotonic_dt": int(summary_df["non_monotonic_dt_count"].sum()),
        "total_gaps_gt_1s": int(summary_df["gaps_gt_1s"].sum()),
        "total_gaps_gt_5s": int(summary_df["gaps_gt_5s"].sum()),
        "total_neg_current_rows": int(summary_df["neg_current_rows"].sum()),
        "total_invalid_voltage_rows": int(summary_df["invalid_voltage_rows"].sum()),
        "total_invalid_wind_rows": int(summary_df["invalid_wind_rows"].sum()),
        "total_gps_jump_steps_ge200m": int(summary_df["gps_jump_steps_ge200m"].sum()),
        "local_time_anomalies": local_time_anomalies,
        "usability_counts": summary_df["usability_class"].value_counts().to_dict(),
        "route_counts": summary_df["route"].value_counts().to_dict(),
        "payload_distribution_all_flights": summary_df["payload_g"].value_counts().sort_index().to_dict(),
        "payload_distribution_usable_operational_le500g": op_le500["payload_g"].value_counts().sort_index().to_dict(),
        "energy_stats_usable_operational_le500g": {
            "count": len(op_le500),
            "min_wh": round(float(op_le500["energy_trap_wh"].min()), 3),
            "median_wh": round(float(op_le500["energy_trap_wh"].median()), 3),
            "mean_wh": round(float(op_le500["energy_trap_wh"].mean()), 3),
            "max_wh": round(float(op_le500["energy_trap_wh"].max()), 3),
            "mean_active_wh": round(float(op_le500["energy_active_trap_wh"].mean()), 3),
            "max_trap_vs_rect_diff_pct": round(float(op_le500["trap_vs_rect_diff_pct"].max()), 4),
            "by_payload_g": {
                str(int(k)): {
                    "count": int(len(g)),
                    "mean_energy_wh": round(float(g["energy_trap_wh"].mean()), 3),
                    "mean_active_wh": round(float(g["energy_active_trap_wh"].mean()), 3),
                    "mean_power_w": round(float(g["power_mean_w"].mean()), 2),
                    "mean_dist_m": round(float(g["horiz_dist_m"].mean()), 1),
                }
                for k, g in op_le500.groupby("payload_g")
            },
        },
        "proposed_split_counts": split_df["proposed_split"].value_counts().to_dict(),
        "proposed_split_by_payload_le500g": (
            split_df[split_df["proposed_split"].isin(["train", "val", "test"])]
            .groupby(["proposed_split", "payload_g"])["flight_id"]
            .count()
            .unstack(fill_value=0)
            .to_dict()
        ),
        "master_flights_csv": master_info,
        "raw_files_zip": rosbag_info,
    }

    (PROC_DIR / "inspection_summary.json").write_text(
        json.dumps(inspection_summary, indent=2), encoding="utf-8"
    )
    print(json.dumps(inspection_summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Phase 2.2.1 Technical Refinement & Independent Audit for the CMU DJI Matrice 100 Dataset.

Generates derived technical refinement outputs strictly from unmodified raw files
and Phase 2.2 processed summaries:
  - 02_Datasets/CMU_Drone_Dataset/processed/energy_offset_sensitivity.csv
  - 02_Datasets/CMU_Drone_Dataset/processed/route_split_audit.csv
  - 02_Datasets/CMU_Drone_Dataset/processed/refinement_audit_summary.json

Strict integrity rules:
  - NEVER modifies any file in 02_Datasets/CMU_Drone_Dataset/raw/
  - NEVER modifies Phase 2.2 Version 1 split (flight_split_proposal.csv) or flight_energy_summary.csv
  - NEVER trains ML models, downloads ERA5, or implements optimization algorithms
  - Preserves Decision D4 (500 g empirical payload boundary) and flight-level leakage protections
"""

from __future__ import annotations

import hashlib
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
ACTIVE_CURRENT_THRESHOLD_A = 5.0
STANDBY_CURRENT_MAX_A = 0.25  # Strictly below A2 minimum motor-spin current (~0.35 A)
MIN_STANDBY_SAMPLES = 5
PITTSBURGH_2019_MAG_DECLINATION_DEG = -9.0  # ~9 deg West in Pittsburgh, PA (2019)


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def _trap_wh(voltage: np.ndarray, current: np.ndarray, dt: np.ndarray, mask: np.ndarray) -> float:
    power = voltage * current
    valid = mask & np.isfinite(power[:-1]) & np.isfinite(power[1:]) & np.isfinite(dt) & (dt >= 0)
    return float(np.sum(0.5 * (power[:-1][valid] + power[1:][valid]) * dt[valid]) / 3600.0)


def _safe_pct_diff(new_val: float, base_val: float) -> float:
    if not math.isfinite(base_val) or abs(base_val) < 1e-9:
        return float("nan")
    return float((new_val - base_val) / base_val * 100.0)


def compute_energy_offset_sensitivity(
    params_df: pd.DataFrame, summary_df: pd.DataFrame
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """Task 1: Quantify Mauch PL-200 Hall-effect zero-offset, hysteresis, and integration sensitivity."""
    pmap = {int(r["flight"]): r for _, r in params_df.iterrows()}
    smap = {int(r["flight_id"]): r for _, r in summary_df.iterrows()}

    # Pass 1: Extract raw traces, standby baselines, and A1 time-weighted offset
    flight_cache: Dict[int, Dict[str, Any]] = {}
    a1_time_weighted_num = 0.0
    a1_time_weighted_den = 0.0
    a1_all_currents: List[np.ndarray] = []

    with zipfile.ZipFile(RAW_DIR / "flights.zip", "r") as zf:
        for fid in sorted(pmap.keys()):
            with zf.open(f"flights/{fid}.csv") as fh:
                df = pd.read_csv(fh)
            t = df["time"].to_numpy(dtype=float)
            v = df["battery_voltage"].to_numpy(dtype=float)
            c = df["battery_current"].to_numpy(dtype=float)
            dt = np.diff(t)
            route = str(pmap[fid]["route"]).strip()

            if route == "A1":
                valid_dt = np.isfinite(dt) & (dt >= 0)
                a1_time_weighted_num += float(np.sum(0.5 * (c[:-1][valid_dt] + c[1:][valid_dt]) * dt[valid_dt]))
                a1_time_weighted_den += float(np.sum(dt[valid_dt]))
                a1_all_currents.append(c)

            act_idx = np.where(c >= ACTIVE_CURRENT_THRESHOLD_A)[0]
            if len(act_idx) > 0:
                pre_c = c[: act_idx[0]]
                mid_c = c[act_idx[0] : act_idx[-1] + 1]
                post_c = c[act_idx[-1] + 1 :]
                pre_standby = pre_c[pre_c < STANDBY_CURRENT_MAX_A]
                post_standby = post_c[post_c < STANDBY_CURRENT_MAX_A]
                mid_neg_count = int(np.sum(mid_c < 0.0))
            else:
                pre_standby = c[c < STANDBY_CURRENT_MAX_A] if route == "A1" else np.array([], dtype=float)
                post_standby = np.array([], dtype=float)
                mid_neg_count = 0

            pre_med = float(np.median(pre_standby)) if len(pre_standby) >= MIN_STANDBY_SAMPLES else float("nan")
            post_med = float(np.median(post_standby)) if len(post_standby) >= MIN_STANDBY_SAMPLES else float("nan")
            hyst = (post_med - pre_med) if (math.isfinite(pre_med) and math.isfinite(post_med)) else float("nan")

            flight_cache[fid] = {
                "t": t,
                "v": v,
                "c": c,
                "dt": dt,
                "route": route,
                "date": str(pmap[fid]["date"]),
                "payload_g": float(pmap[fid]["payload"]),
                "pre_n": int(len(pre_standby)),
                "post_n": int(len(post_standby)),
                "pre_med": pre_med,
                "post_med": post_med,
                "hysteresis": hyst,
                "mid_neg_count": mid_neg_count,
                "neg_rows": int(np.sum(c < 0.0)),
                "n_rows": int(len(c)),
            }

    a1_global_offset_a = a1_time_weighted_num / a1_time_weighted_den
    a1_pooled_median_a = float(np.median(np.concatenate(a1_all_currents)))

    # Compute date-level fallback baselines from operational/A1 flights with valid standby
    date_baselines: Dict[str, List[float]] = {}
    for fid, info in flight_cache.items():
        if math.isfinite(info["pre_med"]) and math.isfinite(info["post_med"]):
            base = 0.5 * (info["pre_med"] + info["post_med"])
        elif math.isfinite(info["pre_med"]):
            base = info["pre_med"]
        elif math.isfinite(info["post_med"]):
            base = info["post_med"]
        else:
            continue
        date_baselines.setdefault(info["date"], []).append(base)
    date_med_map = {d: float(np.median(vals)) for d, vals in date_baselines.items()}

    # Pass 2: Compute all integration variants per flight
    out_rows: List[Dict[str, Any]] = []
    for fid in sorted(flight_cache.keys()):
        info = flight_cache[fid]
        v, c, dt = info["v"], info["c"], info["dt"]
        route = info["route"]
        srow = smap[fid]

        # Determine justified per-flight zero-offset estimate b_hat (A)
        if route == "A1":
            flight_offset_a = float(np.median(c))
            offset_method = "a1_own_motors_off_median"
        elif route in ("A2", "A3"):
            flight_offset_a = a1_global_offset_a
            offset_method = "same_day_a1_reference_offset"
        elif math.isfinite(info["pre_med"]) and math.isfinite(info["post_med"]):
            flight_offset_a = 0.5 * (info["pre_med"] + info["post_med"])
            offset_method = "per_flight_pre_post_standby_midpoint"
        elif math.isfinite(info["pre_med"]):
            flight_offset_a = info["pre_med"]
            offset_method = "per_flight_pre_standby_median"
        elif math.isfinite(info["post_med"]):
            flight_offset_a = info["post_med"]
            offset_method = "per_flight_post_standby_median"
        else:
            # E.g. Hover flight 221 starts and ends airborne (0 standby rows)
            flight_offset_a = date_med_map.get(info["date"], a1_global_offset_a)
            offset_method = "same_date_median_fallback_no_standby"

        all_steps = np.ones(len(dt), dtype=bool)
        active_steps = (c[:-1] >= ACTIVE_CURRENT_THRESHOLD_A) | (c[1:] >= ACTIVE_CURRENT_THRESHOLD_A)

        # Method 1: Original signed-current trapezoidal integration
        e_orig = _trap_wh(v, c, dt, all_steps)

        # Method 2a: Justified per-flight additive sensor-offset-corrected integration (I_corr = I - b_hat)
        c_corr_flight = c - flight_offset_a
        e_corr_flight = _trap_wh(v, c_corr_flight, dt, all_steps)
        e_active_corr_flight = _trap_wh(v, c_corr_flight, dt, active_steps)

        # Method 2b: Sensitivity bound assuming constant A1 offset (-0.1517 A) across entire campaign
        c_corr_a1 = c - a1_global_offset_a
        e_corr_a1 = _trap_wh(v, c_corr_a1, dt, all_steps)

        # Method 2c: Naive zero-clipping max(I, 0) — diagnostic contrast ONLY (not recommended)
        c_clip = np.maximum(c, 0.0)
        e_clip = _trap_wh(v, c_clip, dt, all_steps)

        # Method 3: Active motor-on integration (I >= 5.0 A, original signed current)
        e_active = _trap_wh(v, c, dt, active_steps)

        out_rows.append(
            {
                "flight_id": fid,
                "date": info["date"],
                "route": route,
                "payload_g": info["payload_g"],
                "usability_class": str(srow["usability_class"]),
                "duration_s": float(srow["duration_s"]),
                "active_duration_s": float(srow["active_duration_s"]),
                "neg_current_rows": info["neg_rows"],
                "mid_flight_neg_rows": info["mid_neg_count"],
                "pre_standby_n": info["pre_n"],
                "post_standby_n": info["post_n"],
                "pre_standby_median_a": round(info["pre_med"], 5) if math.isfinite(info["pre_med"]) else np.nan,
                "post_standby_median_a": round(info["post_med"], 5) if math.isfinite(info["post_med"]) else np.nan,
                "hysteresis_post_minus_pre_a": round(info["hysteresis"], 5) if math.isfinite(info["hysteresis"]) else np.nan,
                "flight_offset_est_a": round(flight_offset_a, 5),
                "offset_estimation_method": offset_method,
                "a1_global_offset_a": round(a1_global_offset_a, 5),
                "energy_orig_signed_wh": round(e_orig, 4),
                "energy_per_flight_offset_corr_wh": round(e_corr_flight, 4),
                "energy_a1_fixed_offset_corr_wh": round(e_corr_a1, 4),
                "energy_zero_clipped_diag_wh": round(e_clip, 4),
                "energy_active_motor_on_wh": round(e_active, 4),
                "energy_active_per_flight_offset_corr_wh": round(e_active_corr_flight, 4),
                "diff_flight_corr_minus_orig_wh": round(e_corr_flight - e_orig, 4),
                "diff_flight_corr_minus_orig_pct": round(_safe_pct_diff(e_corr_flight, e_orig), 4),
                "diff_a1_fixed_minus_orig_wh": round(e_corr_a1 - e_orig, 4),
                "diff_a1_fixed_minus_orig_pct": round(_safe_pct_diff(e_corr_a1, e_orig), 4),
                "diff_zero_clip_minus_orig_wh": round(e_clip - e_orig, 4),
                "diff_zero_clip_minus_orig_pct": round(_safe_pct_diff(e_clip, e_orig), 4),
                "diff_active_minus_orig_wh": round(e_active - e_orig, 4),
                "diff_active_minus_orig_pct": round(_safe_pct_diff(e_active, e_orig), 4),
                "diff_active_corr_minus_orig_wh": round(e_active_corr_flight - e_orig, 4),
                "diff_active_corr_minus_orig_pct": round(_safe_pct_diff(e_active_corr_flight, e_orig), 4),
            }
        )

    sens_df = pd.DataFrame(out_rows).sort_values("flight_id").reset_index(drop=True)

    # Build group summaries
    op_mask = sens_df["usability_class"].isin(["USABLE_OPERATIONAL_LE500G", "USABLE_WITH_GAP_WARNING"])
    op_df = sens_df[op_mask]

    def _agg_block(sub: pd.DataFrame) -> Dict[str, Any]:
        return {
            "n_flights": int(len(sub)),
            "mean_offset_est_a": round(float(sub["flight_offset_est_a"].mean()), 5),
            "min_offset_est_a": round(float(sub["flight_offset_est_a"].min()), 5),
            "max_offset_est_a": round(float(sub["flight_offset_est_a"].max()), 5),
            "mean_orig_wh": round(float(sub["energy_orig_signed_wh"].mean()), 4),
            "mean_flight_corr_wh": round(float(sub["energy_per_flight_offset_corr_wh"].mean()), 4),
            "mean_a1_fixed_corr_wh": round(float(sub["energy_a1_fixed_offset_corr_wh"].mean()), 4),
            "mean_zero_clip_wh": round(float(sub["energy_zero_clipped_diag_wh"].mean()), 4),
            "mean_active_wh": round(float(sub["energy_active_motor_on_wh"].mean()), 4),
            "mean_active_flight_corr_wh": round(float(sub["energy_active_per_flight_offset_corr_wh"].mean()), 4),
            "mean_diff_flight_corr_wh": round(float(sub["diff_flight_corr_minus_orig_wh"].mean()), 4),
            "mean_abs_diff_flight_corr_wh": round(float(sub["diff_flight_corr_minus_orig_wh"].abs().mean()), 4),
            "max_abs_diff_flight_corr_wh": round(float(sub["diff_flight_corr_minus_orig_wh"].abs().max()), 4),
            "mean_diff_flight_corr_pct": round(float(sub["diff_flight_corr_minus_orig_pct"].mean()), 4),
            "max_abs_diff_flight_corr_pct": round(float(sub["diff_flight_corr_minus_orig_pct"].abs().max()), 4),
            "mean_diff_a1_fixed_wh": round(float(sub["diff_a1_fixed_minus_orig_wh"].mean()), 4),
            "mean_diff_a1_fixed_pct": round(float(sub["diff_a1_fixed_minus_orig_pct"].mean()), 4),
            "mean_diff_zero_clip_wh": round(float(sub["diff_zero_clip_minus_orig_wh"].mean()), 4),
            "mean_diff_zero_clip_pct": round(float(sub["diff_zero_clip_minus_orig_pct"].mean()), 4),
            "mean_diff_active_wh": round(float(sub["diff_active_minus_orig_wh"].mean()), 4),
            "mean_diff_active_pct": round(float(sub["diff_active_minus_orig_pct"].mean()), 4),
            "max_abs_diff_active_pct": round(float(sub["diff_active_minus_orig_pct"].abs().max()), 4),
        }

    hyst_valid = sens_df["hysteresis_post_minus_pre_a"].dropna()
    stats = {
        "a1_time_weighted_mean_offset_a": round(a1_global_offset_a, 5),
        "a1_pooled_median_offset_a": round(a1_pooled_median_a, 5),
        "total_mid_flight_negative_rows": int(sens_df["mid_flight_neg_rows"].sum()),
        "hysteresis_summary_a": {
            "n_flights_with_both_pre_and_post": int(len(hyst_valid)),
            "n_strictly_nonnegative": int((hyst_valid >= 0).sum()),
            "min_a": round(float(hyst_valid.min()), 5),
            "median_a": round(float(hyst_valid.median()), 5),
            "mean_a": round(float(hyst_valid.mean()), 5),
            "p75_a": round(float(hyst_valid.quantile(0.75)), 5),
            "max_a": round(float(hyst_valid.max()), 5),
        },
        "operational_le500g_all": _agg_block(op_df),
        "operational_le500g_by_payload_g": {
            str(int(k)): _agg_block(g) for k, g in op_df.groupby("payload_g")
        },
        "hover_H": _agg_block(sens_df[sens_df["route"] == "H"]),
        "ancillary_A1": _agg_block(sens_df[sens_df["route"] == "A1"]),
        "ancillary_A2": _agg_block(sens_df[sens_df["route"] == "A2"]),
        "ancillary_A3": _agg_block(sens_df[sens_df["route"] == "A3"]),
        "outlier_750g_flight76": _agg_block(sens_df[sens_df["flight_id"] == 76]),
    }
    return sens_df, stats


def _stratified_train_val_assign(
    df_pool: pd.DataFrame, val_fraction: float, seed: int
) -> Dict[int, str]:
    """Deterministically assign flight IDs in df_pool into train/val stratified by (payload_g, altitude)."""
    rng = np.random.default_rng(seed)
    tmp = df_pool.copy()
    tmp["skey"] = tmp["payload_g"].astype(int).astype(str) + "g_alt" + tmp["altitude_cmd_raw"].astype(str)
    assign: Dict[int, str] = {}
    for _, grp in tmp.groupby("skey", sort=True):
        fids = grp["flight_id"].to_numpy().copy()
        rng.shuffle(fids)
        n = len(fids)
        if n == 1:
            labels = ["train"]
        else:
            n_val = max(1, int(round(val_fraction * n)))
            n_train = max(1, n - n_val)
            n_val = n - n_train
            labels = ["train"] * n_train + ["val"] * n_val
        for fid, lab in zip(fids, labels):
            assign[int(fid)] = lab
    return assign


def build_route_split_audit(
    summary_df: pd.DataFrame, split_v1_df: pd.DataFrame
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """Task 2: Audit V1 split unchanged and create V2 route-generalization evaluation splits."""
    route_feasibility = {
        "R1": "DOMINANT_ROUTE_STANDALONE_LORO_INFEASIBLE_N181",
        "R2": "INSUFFICIENT_N1_POOLED_OOD_ONLY",
        "R3": "INSUFFICIENT_N1_POOLED_OOD_ONLY",
        "R4": "INSUFFICIENT_N1_POOLED_OOD_ONLY",
        "R5": "EXPLORATORY_LORO_PERMITTED_N4_0G_ONLY_CAVEAT",
        "R6": "EXPLORATORY_LORO_PERMITTED_N5_EXTENDED_DISTANCE_CAVEAT",
        "R7": "INSUFFICIENT_N2_MULTI_ALT_CASE_STUDY_ONLY",
        "H": "REFERENCE_HOVER_ONLY",
        "A1": "REFERENCE_ANCILLARY_ONLY",
        "A2": "REFERENCE_ANCILLARY_ONLY",
        "A3": "REFERENCE_ANCILLARY_ONLY",
    }

    audit = split_v1_df.rename(columns={"proposed_split": "split_v1_stratified_payload_alt"}).copy()
    audit = audit.merge(
        summary_df[["flight_id", "horiz_dist_m", "max_rel_alt_m"]], on="flight_id", how="left"
    )
    audit["route_loro_feasibility"] = audit["route"].map(route_feasibility)
    audit.loc[audit["payload_g"] > 500.0, "route_loro_feasibility"] = "DIAGNOSTIC_OUTLIER_750G_EXCLUDED"

    op_mask = audit["usability_class"].isin(["USABLE_OPERATIONAL_LE500G", "USABLE_WITH_GAP_WARNING"])

    # Initialize all V2 split columns with preserved non-ML roles
    for col in (
        "v2_ood_route_holdout_split",
        "v2_loro_r6_holdout_split",
        "v2_loro_r5_holdout_split",
    ):
        audit[col] = audit["split_v1_stratified_payload_alt"]

    # Proposal 2A: Pooled OOD Route Holdout (Train/Val strictly on R1 n=181; Test strictly on R2-R7 n=14)
    r1_pool = audit[op_mask & (audit["route"] == "R1")]
    r1_assign = _stratified_train_val_assign(r1_pool, val_fraction=0.18, seed=RANDOM_SEED + 101)
    for idx, r in audit[op_mask].iterrows():
        fid = int(r["flight_id"])
        if r["route"] == "R1":
            audit.at[idx, "v2_ood_route_holdout_split"] = f"{r1_assign[fid]}_r1"
        else:
            audit.at[idx, "v2_ood_route_holdout_split"] = "test_ood_non_r1_routes"

    # Proposal 2B: Exploratory LORO Fold — Hold out R6 (n=5, spans 0/250/500g, ~836 m extended distance)
    non_r6_pool = audit[op_mask & (audit["route"] != "R6")]
    non_r6_assign = _stratified_train_val_assign(non_r6_pool, val_fraction=0.15, seed=RANDOM_SEED + 206)
    for idx, r in audit[op_mask].iterrows():
        fid = int(r["flight_id"])
        if r["route"] == "R6":
            audit.at[idx, "v2_loro_r6_holdout_split"] = "test_loro_r6"
        else:
            audit.at[idx, "v2_loro_r6_holdout_split"] = non_r6_assign[fid]

    # Proposal 2C: Exploratory LORO Fold — Hold out R5 (n=4, 0 g only, 4-8 m/s)
    non_r5_pool = audit[op_mask & (audit["route"] != "R5")]
    non_r5_assign = _stratified_train_val_assign(non_r5_pool, val_fraction=0.15, seed=RANDOM_SEED + 205)
    for idx, r in audit[op_mask].iterrows():
        fid = int(r["flight_id"])
        if r["route"] == "R5":
            audit.at[idx, "v2_loro_r5_holdout_split"] = "test_loro_r5"
        else:
            audit.at[idx, "v2_loro_r5_holdout_split"] = non_r5_assign[fid]

    def _dist_tables(col_name: str) -> Dict[str, Any]:
        sub = audit[op_mask]
        return {
            "counts": sub[col_name].value_counts().to_dict(),
            "by_route": pd.crosstab(sub["route"], sub[col_name]).to_dict(),
            "by_payload_g": pd.crosstab(sub["payload_g"].astype(int), sub[col_name]).to_dict(),
            "by_speed_ms": pd.crosstab(sub["speed_cmd_ms"].astype(int), sub[col_name]).to_dict(),
            "by_altitude": pd.crosstab(sub["altitude_cmd_raw"].astype(str), sub[col_name]).to_dict(),
        }

    route_stats = {
        "v1_stratified_payload_alt": _dist_tables("split_v1_stratified_payload_alt"),
        "v2_ood_route_holdout": _dist_tables("v2_ood_route_holdout_split"),
        "v2_loro_r6_holdout": _dist_tables("v2_loro_r6_holdout_split"),
        "v2_loro_r5_holdout": _dist_tables("v2_loro_r5_holdout_split"),
    }
    return audit, route_stats


def audit_wind_kinematics(params_df: pd.DataFrame, summary_df: pd.DataFrame) -> Dict[str, Any]:
    """Task 3: Empirical vector-kinematics audit testing whether ambient wind can be recovered."""
    pmap = {int(r["flight"]): r for _, r in params_df.iterrows()}
    r1_ids = summary_df[
        (summary_df["route"] == "R1") & (summary_df["payload_g"] <= 500.0)
    ]["flight_id"].tolist()

    leg_records: List[Dict[str, Any]] = []
    tilt_p95_list: List[float] = []
    tilt_max_list: List[float] = []
    corr_vx_ve_list: List[float] = []
    corr_vy_vn_list: List[float] = []

    with zipfile.ZipFile(RAW_DIR / "flights.zip", "r") as zf:
        for fid in r1_ids:
            with zf.open(f"flights/{fid}.csv") as fh:
                df = pd.read_csv(fh)
            t = df["time"].to_numpy(dtype=float)
            dt = np.diff(t)
            vx = df["velocity_x"].to_numpy(dtype=float)
            vy = df["velocity_y"].to_numpy(dtype=float)
            vz = df["velocity_z"].to_numpy(dtype=float)
            qx = df["orientation_x"].to_numpy(dtype=float)
            qy = df["orientation_y"].to_numpy(dtype=float)
            qz = df["orientation_z"].to_numpy(dtype=float)
            qw = df["orientation_w"].to_numpy(dtype=float)
            wspd = df["wind_speed"].to_numpy(dtype=float)
            wang = df["wind_angle"].to_numpy(dtype=float)

            # Rotate body-frame velocity to ENU via R(q)
            r00 = 1.0 - 2.0 * (qy * qy + qz * qz)
            r01 = 2.0 * (qx * qy - qz * qw)
            r02 = 2.0 * (qx * qz + qy * qw)
            r10 = 2.0 * (qx * qy + qz * qw)
            r11 = 1.0 - 2.0 * (qx * qx + qz * qz)
            r12 = 2.0 * (qy * qz - qx * qw)
            v_e = r00 * vx + r01 * vy + r02 * vz
            v_n = r10 * vx + r11 * vy + r12 * vz
            gspd = np.hypot(v_e, v_n)

            # Verify ENU alignment against GPS position derivative
            dlat_m = np.diff(df["position_y"].to_numpy(dtype=float)) * 111132.0
            dlon_m = (
                np.diff(df["position_x"].to_numpy(dtype=float))
                * 111320.0
                * math.cos(math.radians(float(df["position_y"].iloc[0])))
            )
            valid_dt = dt > 0
            vn_gps = dlat_m[valid_dt] / dt[valid_dt]
            ve_gps = dlon_m[valid_dt] / dt[valid_dt]
            corr_vx_ve_list.append(float(np.corrcoef(v_e[:-1][valid_dt], ve_gps)[0, 1]))
            corr_vy_vn_list.append(float(np.corrcoef(v_n[:-1][valid_dt], vn_gps)[0, 1]))

            pitch = np.degrees(np.arcsin(np.clip(2.0 * (qw * qy - qz * qx), -1.0, 1.0)))
            roll = np.degrees(np.arctan2(2.0 * (qw * qx + qy * qz), 1.0 - 2.0 * (qx * qx + qy * qy)))
            tilt = np.hypot(pitch, roll)

            cruise = gspd > 3.0
            if int(np.sum(cruise)) < 30:
                continue

            tilt_p95_list.append(float(np.percentile(tilt[cruise], 95)))
            tilt_max_list.append(float(np.max(tilt[cruise])))

            wang_true = wang + PITTSBURGH_2019_MAG_DECLINATION_DEG
            wamb_e = wspd * np.sin(np.radians(wang_true)) - v_e
            wamb_n = wspd * np.cos(np.radians(wang_true)) - v_n
            track = (np.degrees(np.arctan2(v_e, v_n)) + 360.0) % 360.0

            leg_vecs = []
            for lo, hi in ((0, 120), (120, 240), (240, 360)):
                lm = cruise & (track >= lo) & (track < hi)
                if int(np.sum(lm)) >= 15:
                    leg_vecs.append((float(np.median(wamb_e[lm])), float(np.median(wamb_n[lm]))))

            if len(leg_vecs) == 3:
                pts = np.array(leg_vecs)
                dists = [
                    float(np.linalg.norm(pts[i] - pts[j]))
                    for i in range(3)
                    for j in range(i + 1, 3)
                ]
                leg_records.append(
                    {
                        "flight_id": fid,
                        "speed_cmd_ms": float(pmap[fid]["speed"]),
                        "max_leg_diff_ms": max(dists),
                        "mean_leg_diff_ms": float(np.mean(dists)),
                        "mean_wspd_minus_gspd_ms": float(np.mean(wspd[cruise] - gspd[cruise])),
                    }
                )

    ldf = pd.DataFrame(leg_records)

    # Hover & ancillary wind_speed checks
    hover_wspd = summary_df.loc[summary_df["route"] == "H", ["flight_id", "wind_speed_mean_ms"]].to_dict("records")
    a1_wspd = summary_df.loc[summary_df["route"] == "A1", ["flight_id", "wind_speed_mean_ms"]].to_dict("records")
    a3_wspd = summary_df.loc[summary_df["route"] == "A3", ["flight_id", "wind_speed_mean_ms"]].to_dict("records")

    return {
        "n_r1_flights_audited": int(len(ldf)),
        "body_to_enu_validation": {
            "median_corr_Re_vs_gps_vE": round(float(np.median(corr_vx_ve_list)), 4),
            "median_corr_Rn_vs_gps_vN": round(float(np.median(corr_vy_vn_list)), 4),
        },
        "cruise_tilt_deg": {
            "median_of_flight_p95_deg": round(float(np.median(tilt_p95_list)), 2),
            "max_of_flight_p95_deg": round(float(np.max(tilt_p95_list)), 2),
            "max_overall_deg": round(float(np.max(tilt_max_list)), 2),
        },
        "closed_loop_excess_airspeed_ms": {
            "pct_flights_positive": round(float((ldf["mean_wspd_minus_gspd_ms"] > 0).mean() * 100.0), 2),
            "min_ms": round(float(ldf["mean_wspd_minus_gspd_ms"].min()), 3),
            "median_ms": round(float(ldf["mean_wspd_minus_gspd_ms"].median()), 3),
            "mean_ms": round(float(ldf["mean_wspd_minus_gspd_ms"].mean()), 3),
            "max_ms": round(float(ldf["mean_wspd_minus_gspd_ms"].max()), 3),
        },
        "three_leg_ambient_wind_discrepancy_ms": {
            "min_max_leg_diff_ms": round(float(ldf["max_leg_diff_ms"].min()), 3),
            "median_max_leg_diff_ms": round(float(ldf["max_leg_diff_ms"].median()), 3),
            "mean_max_leg_diff_ms": round(float(ldf["max_leg_diff_ms"].mean()), 3),
            "max_max_leg_diff_ms": round(float(ldf["max_leg_diff_ms"].max()), 3),
            "by_commanded_speed_ms": {
                str(int(k)): {
                    "n": int(len(g)),
                    "median_max_leg_diff_ms": round(float(g["max_leg_diff_ms"].median()), 3),
                    "mean_max_leg_diff_ms": round(float(g["max_leg_diff_ms"].mean()), 3),
                    "mean_wspd_minus_gspd_ms": round(float(g["mean_wspd_minus_gspd_ms"].mean()), 3),
                }
                for k, g in ldf.groupby("speed_cmd_ms")
            },
        },
        "hover_wind_speed_mean_ms": hover_wspd,
        "a1_ground_wind_speed_mean_ms": a1_wspd,
        "a3_props_idle_wind_speed_mean_ms": a3_wspd,
        "ambient_wind_recovery_defensible": False,
    }


def main() -> int:
    params_df = pd.read_csv(RAW_DIR / "parameters.csv")
    summary_df = pd.read_csv(PROC_DIR / "flight_energy_summary.csv")
    split_v1_path = PROC_DIR / "flight_split_proposal.csv"
    v1_sha_before = _sha256(split_v1_path)
    split_v1_df = pd.read_csv(split_v1_path)

    sens_df, offset_stats = compute_energy_offset_sensitivity(params_df, summary_df)
    sens_df.to_csv(PROC_DIR / "energy_offset_sensitivity.csv", index=False)

    route_audit_df, route_stats = build_route_split_audit(summary_df, split_v1_df)
    route_audit_df.to_csv(PROC_DIR / "route_split_audit.csv", index=False)

    wind_stats = audit_wind_kinematics(params_df, summary_df)

    # Task 4 reconciliation exact values directly from raw-derived summary
    hover_df = summary_df[summary_df["route"] == "H"]
    f76_df = summary_df[summary_df["flight_id"] == 76]
    reconciliation = {
        "hover_flights": hover_df[
            ["flight_id", "payload_g", "duration_s", "active_duration_s", "power_mean_w", "energy_trap_wh", "energy_active_trap_wh"]
        ].to_dict("records"),
        "hover_mean_energy_trap_wh": round(float(hover_df["energy_trap_wh"].mean()), 4),
        "hover_mean_energy_active_wh": round(float(hover_df["energy_active_trap_wh"].mean()), 4),
        "hover_mean_power_w": round(float(hover_df["power_mean_w"].mean()), 2),
        "flight76_energy_trap_wh": round(float(f76_df["energy_trap_wh"].iloc[0]), 4),
        "flight76_power_mean_w": round(float(f76_df["power_mean_w"].iloc[0]), 2),
        "scientific_data_article_number_verified": 155,
        "scientific_data_doi": "10.1038/s41597-021-00930-x",
    }

    v1_sha_after = _sha256(split_v1_path)
    assert v1_sha_before == v1_sha_after, "Version 1 split file was unexpectedly modified!"

    report_json = {
        "phase": "2.2.1",
        "version_1_split_preserved_sha256": v1_sha_after,
        "task1_energy_offset_sensitivity": offset_stats,
        "task2_route_split_audit": route_stats,
        "task3_wind_kinematics_audit": wind_stats,
        "task4_reconciliation": reconciliation,
    }
    (PROC_DIR / "refinement_audit_summary.json").write_text(
        json.dumps(report_json, indent=2), encoding="utf-8"
    )
    print(json.dumps(report_json, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

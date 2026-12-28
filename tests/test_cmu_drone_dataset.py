"""Automated validation tests for Phase 2.2 CMU DJI Matrice 100 dataset
acquisition, raw integrity preservation, trapezoidal Wh energy audit,
and leak-free flight-level train/val/test split proposal.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CMU_DIR = PROJECT_ROOT / "02_Datasets" / "CMU_Drone_Dataset"
RAW_DIR = CMU_DIR / "raw"
META_DIR = CMU_DIR / "metadata"
PROC_DIR = CMU_DIR / "processed"

REQUIRED_OUTPUTS = [
    META_DIR / "CMU_DATASET_SOURCE_REGISTER.md",
    META_DIR / "CMU_DATASET_INSPECTION_REPORT.md",
    META_DIR / "CMU_DATA_QUALITY_REPORT.md",
    META_DIR / "fetch_manifest.json",
    PROC_DIR / "flight_energy_summary.csv",
    PROC_DIR / "flight_split_proposal.csv",
    PROC_DIR / "inspection_summary.json",
    # Phase 2.2.1 technical refinement deliverables
    META_DIR / "CMU_PHASE22_TECHNICAL_REFINEMENT_REPORT.md",
    META_DIR / "route_generalization_evaluation_proposal.md",
    PROC_DIR / "energy_offset_sensitivity.csv",
    PROC_DIR / "route_split_audit.csv",
    PROC_DIR / "refinement_audit_summary.json",
]


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


@pytest.mark.parametrize("path", REQUIRED_OUTPUTS, ids=lambda p: p.name)
def test_required_phase22_outputs_exist(path: Path) -> None:
    assert path.exists(), f"Missing required Phase 2.2 output: {path}"
    assert path.stat().st_size > 0, f"Empty Phase 2.2 output: {path}"


def test_raw_files_preserved_and_checksums_verified() -> None:
    manifest = json.loads((META_DIR / "fetch_manifest.json").read_text(encoding="utf-8"))
    assert manifest["dataset_doi"].startswith("10.1184/R1/12683453")
    assert manifest["license_name"] == "CC BY 4.0"

    downloaded = [f for f in manifest["files"] if f.get("saved_file")]
    assert len(downloaded) >= 5, "Expected all original KiltHub files plus API metadata archived"
    for entry in downloaded:
        fpath = PROJECT_ROOT / entry["saved_file"]
        assert fpath.exists(), f"Missing archived raw file: {fpath}"
        assert fpath.stat().st_size == entry["size_bytes"]
        if entry.get("md5_expected"):
            assert entry["md5_match"] is True, f"MD5 mismatch for {entry['name']}"
        assert _sha256(fpath) == entry["sha256"], f"SHA-256 modified for raw file {entry['name']}"


def test_flight_energy_summary_completeness_and_units() -> None:
    params = pd.read_csv(RAW_DIR / "parameters.csv")
    summary = pd.read_csv(PROC_DIR / "flight_energy_summary.csv")

    assert len(summary) == len(params) == 209
    assert summary["flight_id"].is_unique
    assert set(summary["flight_id"]) == set(params["flight"])

    usable = summary[summary["usability_class"].isin(["USABLE_OPERATIONAL_LE500G", "USABLE_WITH_GAP_WARNING"])]
    assert len(usable) >= 190
    assert (usable["energy_trap_wh"] > 0).all()
    assert (usable["duration_s"] > 0).all()
    assert (usable["voltage_min_v"] > 15.0).all()
    assert (usable["payload_g"] <= 500.0).all()


def test_flight_level_split_zero_leakage_and_500g_boundary() -> None:
    split_df = pd.read_csv(PROC_DIR / "flight_split_proposal.csv")
    assert len(split_df) == 209
    assert split_df["flight_id"].is_unique

    ml_splits = split_df[split_df["proposed_split"].isin(["train", "val", "test"])]
    assert len(ml_splits) >= 190

    # Strict flight-level disjointness
    train_ids = set(split_df.loc[split_df["proposed_split"] == "train", "flight_id"])
    val_ids = set(split_df.loc[split_df["proposed_split"] == "val", "flight_id"])
    test_ids = set(split_df.loc[split_df["proposed_split"] == "test", "flight_id"])
    assert train_ids.isdisjoint(val_ids)
    assert train_ids.isdisjoint(test_ids)
    assert val_ids.isdisjoint(test_ids)

    # All 3 empirical payload levels (0, 250, 500 g) present in every ML split, and NEVER >500 g
    for sp_name in ("train", "val", "test"):
        sub = split_df[split_df["proposed_split"] == sp_name]
        assert set(sub["payload_g"].unique()) == {0.0, 250.0, 500.0}, f"Payload imbalance in {sp_name}"
        assert sub["payload_g"].max() <= 500.0

    # Non-operational and >500 g outlier flights strictly separated from ML train/val/test
    non_op = split_df[~split_df["proposed_split"].isin(["train", "val", "test"])]
    assert (non_op["route"].str.startswith("A") | (non_op["route"] == "H") | (non_op["payload_g"] > 500.0)).all()


def test_energy_offset_sensitivity_integrity() -> None:
    summary = pd.read_csv(PROC_DIR / "flight_energy_summary.csv")
    sens = pd.read_csv(PROC_DIR / "energy_offset_sensitivity.csv")

    assert len(sens) == 209
    assert sens["flight_id"].is_unique
    assert set(sens["flight_id"]) == set(summary["flight_id"])
    # Original signed energy must match Phase 2.2 flight_energy_summary.csv exactly
    merged = sens.merge(summary[["flight_id", "energy_trap_wh", "energy_active_trap_wh"]], on="flight_id")
    assert (merged["energy_orig_signed_wh"] - merged["energy_trap_wh"]).abs().max() < 1e-3
    assert (merged["energy_active_motor_on_wh"] - merged["energy_active_trap_wh"]).abs().max() < 1e-3
    # Zero mid-flight negative current rows across all 209 flights
    assert int(sens["mid_flight_neg_rows"].sum()) == 0
    # Hysteresis post - pre strictly non-negative across all paired flights
    hyst = sens["hysteresis_post_minus_pre_a"].dropna()
    assert len(hyst) >= 180
    assert (hyst >= 0.0).all()


def test_route_split_audit_preserves_v1_and_prevents_leakage() -> None:
    split_v1 = pd.read_csv(PROC_DIR / "flight_split_proposal.csv")
    audit = pd.read_csv(PROC_DIR / "route_split_audit.csv")
    audit_meta = json.loads((PROC_DIR / "refinement_audit_summary.json").read_text(encoding="utf-8"))

    # Version 1 file hash & exact per-flight assignments preserved untouched
    assert _sha256(PROC_DIR / "flight_split_proposal.csv") == audit_meta["version_1_split_preserved_sha256"]
    assert len(audit) == 209
    assert (audit["flight_id"].values == split_v1["flight_id"].values).all()
    assert (audit["split_v1_stratified_payload_alt"].values == split_v1["proposed_split"].values).all()

    # Protocol 2A: OOD Non-R1 Holdout — strict route disjointness & <=500 g boundary
    ood_train = audit[audit["v2_ood_route_holdout_split"] == "train_r1"]
    ood_val = audit[audit["v2_ood_route_holdout_split"] == "val_r1"]
    ood_test = audit[audit["v2_ood_route_holdout_split"] == "test_ood_non_r1_routes"]
    assert set(ood_train["route"].unique()) == {"R1"}
    assert set(ood_val["route"].unique()) == {"R1"}
    assert "R1" not in set(ood_test["route"].unique())
    assert len(ood_train) + len(ood_val) + len(ood_test) == 195
    assert set(ood_train["flight_id"]).isdisjoint(set(ood_val["flight_id"]))
    assert set(ood_train["flight_id"]).isdisjoint(set(ood_test["flight_id"]))
    assert set(ood_val["flight_id"]).isdisjoint(set(ood_test["flight_id"]))
    assert pd.concat([ood_train, ood_val, ood_test])["payload_g"].max() <= 500.0

    # Protocol 2B: Exploratory LORO-R6 (n=5, strictly R6 in test, 0 R6 in train/val)
    r6_test = audit[audit["v2_loro_r6_holdout_split"] == "test_loro_r6"]
    r6_tv = audit[audit["v2_loro_r6_holdout_split"].isin(["train", "val"])]
    assert len(r6_test) == 5
    assert set(r6_test["route"].unique()) == {"R6"}
    assert "R6" not in set(r6_tv["route"].unique())
    assert len(r6_test) + len(r6_tv) == 195

    # Protocol 2C: Exploratory LORO-R5 (n=4, strictly R5 in test, 0 R5 in train/val)
    r5_test = audit[audit["v2_loro_r5_holdout_split"] == "test_loro_r5"]
    r5_tv = audit[audit["v2_loro_r5_holdout_split"].isin(["train", "val"])]
    assert len(r5_test) == 4
    assert set(r5_test["route"].unique()) == {"R5"}
    assert "R5" not in set(r5_tv["route"].unique())
    assert len(r5_test) + len(r5_tv) == 195


def test_phase221_wind_and_reconciliation_audit() -> None:
    audit_meta = json.loads((PROC_DIR / "refinement_audit_summary.json").read_text(encoding="utf-8"))
    wind = audit_meta["task3_wind_kinematics_audit"]
    rec = audit_meta["task4_reconciliation"]

    assert wind["ambient_wind_recovery_defensible"] is False
    assert wind["n_r1_flights_audited"] == 181
    assert rec["hover_mean_energy_trap_wh"] == pytest.approx(17.0377, abs=1e-3)
    assert rec["flight76_energy_trap_wh"] == pytest.approx(25.8418, abs=1e-3)
    assert rec["scientific_data_article_number_verified"] == 155
    assert rec["scientific_data_doi"] == "10.1038/s41597-021-00930-x"

"""Automated spatial and provenance validation tests for Phase 2.1
Tiruchirappalli geographical and healthcare datasets.

Validates:
- CRS validity (EPSG:4326 storage & EPSG:32644 metric projection)
- District boundary validity and realistic area (~4,000-5,000 km^2)
- Schema compliance, zero missing/invalid coordinates, zero duplicates
- Strict spatial containment inside Tiruchirappalli district boundary
- Explicit provenance, license, and verification_status tagging
- Strict hypothetical labelling for candidate drone base locations
- Airspace red-zone exclusion for candidate drone bases
"""

from __future__ import annotations

from pathlib import Path

import geopandas as gpd
import pandas as pd
import pytest
from shapely.geometry import Point

PROJECT_ROOT = Path(__file__).resolve().parents[1]
GEO_DIR = PROJECT_ROOT / "02_Datasets" / "Trichy_Geography"
PROC_DIR = GEO_DIR / "processed"
META_DIR = GEO_DIR / "metadata"
VAL_DIR = GEO_DIR / "validation"

VOTR_LON = 78.71500
VOTR_LAT = 10.76556
RED_ZONE_RADIUS_M = 5000.0

REQUIRED_DELIVERABLES = [
    PROC_DIR / "district_boundary.geojson",
    PROC_DIR / "medical_facilities.csv",
    PROC_DIR / "blood_banks.csv",
    PROC_DIR / "candidate_base_locations.csv",
    PROC_DIR / "population_data.csv",
    META_DIR / "elevation_metadata.md",
    META_DIR / "airspace_restrictions.md",
    META_DIR / "DATA_SOURCE_REGISTER.md",
    VAL_DIR / "GEOGRAPHICAL_DATA_VALIDATION.md",
    GEO_DIR / "TRICHY_GEOGRAPHICAL_DATA_REPORT.md",
]


@pytest.mark.parametrize("path", REQUIRED_DELIVERABLES, ids=lambda p: p.name)
def test_required_deliverables_exist_and_nonempty(path: Path) -> None:
    assert path.exists(), f"Missing required deliverable: {path}"
    assert path.stat().st_size > 0, f"Empty deliverable: {path}"


def test_district_boundary_valid_and_area_reasonable() -> None:
    gdf = gpd.read_file(PROC_DIR / "district_boundary.geojson")
    assert len(gdf) >= 1
    assert gdf.crs is not None
    assert gdf.crs.to_epsg() == 4326
    geom = gdf.geometry.union_all()
    assert geom.is_valid and not geom.is_empty
    area_km2 = gdf.to_crs("EPSG:32644").geometry.area.sum() / 1e6
    # Official Tiruchirappalli area ~4,404 km^2 (Census 2011 ~4,509 km^2)
    assert 4000.0 <= area_km2 <= 5000.0, f"Unexpected district area: {area_km2:.1f} km^2"


def test_medical_facilities_schema_and_containment() -> None:
    df = pd.read_csv(PROC_DIR / "medical_facilities.csv")
    required_cols = [
        "facility_id",
        "facility_name",
        "facility_type",
        "latitude",
        "longitude",
        "district",
        "source_name",
        "source_url",
        "verification_status",
        "data_license",
        "last_verified_date",
    ]
    for col in required_cols:
        assert col in df.columns, f"Missing column {col} in medical_facilities.csv"
    assert len(df) > 0
    assert df["facility_id"].is_unique
    assert df["latitude"].notna().all() and df["longitude"].notna().all()
    assert df["latitude"].between(9.5, 12.0).all()
    assert df["longitude"].between(77.5, 80.0).all()
    assert (df["district"] == "Tiruchirappalli").all()
    assert df["source_url"].notna().all()
    assert df["verification_status"].notna().all()

    bnd = gpd.read_file(PROC_DIR / "district_boundary.geojson").geometry.union_all()
    pts = [Point(lon, lat) for lon, lat in zip(df["longitude"], df["latitude"])]
    outside = sum(not bnd.covers(pt) for pt in pts)
    assert outside == 0, f"{outside} medical facilities fall outside district boundary"


def test_blood_banks_schema_and_containment() -> None:
    df = pd.read_csv(PROC_DIR / "blood_banks.csv")
    required_cols = [
        "blood_bank_id",
        "blood_bank_name",
        "category",
        "latitude",
        "longitude",
        "district",
        "source_name",
        "source_url",
        "verification_status",
        "data_license",
        "last_verified_date",
    ]
    for col in required_cols:
        assert col in df.columns, f"Missing column {col} in blood_banks.csv"
    assert len(df) > 0
    assert df["blood_bank_id"].is_unique
    assert (df["district"] == "Tiruchirappalli").all()
    assert df["source_url"].notna().all()
    # Any row with non-null coordinates must lie inside Tiruchirappalli
    bnd = gpd.read_file(PROC_DIR / "district_boundary.geojson").geometry.union_all()
    geocoded = df.dropna(subset=["latitude", "longitude"])
    assert len(geocoded) > 0
    for _, row in geocoded.iterrows():
        pt = Point(row["longitude"], row["latitude"])
        assert bnd.covers(pt), f"Blood bank outside boundary: {row['blood_bank_name']}"


def test_candidate_bases_hypothetical_and_airspace_screened() -> None:
    df = pd.read_csv(PROC_DIR / "candidate_base_locations.csv")
    required_cols = [
        "candidate_id",
        "candidate_name",
        "latitude",
        "longitude",
        "selection_reason",
        "source",
        "source_url",
        "verification_status",
        "hypothetical_status",
    ]
    for col in required_cols:
        assert col in df.columns, f"Missing column {col} in candidate_base_locations.csv"
    assert len(df) >= 8
    assert df["candidate_id"].is_unique
    assert df["latitude"].notna().all() and df["longitude"].notna().all()
    assert (df["hypothetical_status"] == "HYPOTHETICAL_RESEARCH_CANDIDATE").all()

    bnd = gpd.read_file(PROC_DIR / "district_boundary.geojson").geometry.union_all()
    gdf_cand = gpd.GeoDataFrame(
        df,
        geometry=[Point(lon, lat) for lon, lat in zip(df["longitude"], df["latitude"])],
        crs="EPSG:4326",
    )
    assert all(bnd.covers(pt) for pt in gdf_cand.geometry)

    # Confirm all candidate bases lie strictly outside the 5 km VOTR airport red zone
    cand_utm = gdf_cand.to_crs("EPSG:32644")
    votr_utm = (
        gpd.GeoSeries([Point(VOTR_LON, VOTR_LAT)], crs="EPSG:4326")
        .to_crs("EPSG:32644")
        .iloc[0]
    )
    dists_m = cand_utm.geometry.distance(votr_utm)
    assert (dists_m >= RED_ZONE_RADIUS_M).all(), (
        f"Candidate base inside 5 km VOTR red zone! Min dist = {dists_m.min():.1f} m"
    )


def test_population_data_census_2011_integrity() -> None:
    df = pd.read_csv(PROC_DIR / "population_data.csv")
    assert len(df) == 9, "Expected 9 Census 2011 taluks for Tiruchirappalli"
    assert (df["census_year"] == 2011).all()
    assert int(df["total_population"].sum()) == 2722290
    assert df["source_url"].notna().all()

# IMDLO – Phase 2.1 Tiruchirappalli Geographical Data Report

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Study Area (Decision D1):** Tiruchirappalli District, Tamil Nadu, India  
**Date:** 2026-12-28  
**Phase 2.1 Status:** **`PARTIALLY COMPLETED`** *(All 10 deliverables generated, inspected, and validated via `pytest`; reported as `PARTIALLY COMPLETED` rather than `COMPLETED` solely because live DGCA DigitalSky vector export failed TLS verification, 1 official NIC hospital [GH Srirangam] is missing from OSM, and most private/PHC coordinates rely on OSM community geocoding rather than an official ABDM HFR bulk coordinate export.)*  
**Next-Step Gate:** **STOPPED after Phase 2.1. Zero CMU or ERA5 downloads started; zero optimization or ML models implemented. Waiting for human review before Phase 2.2.**

---

## 1. Environment Synchronization Summary (Part A — `COMPLETED`)

- Existing `.venv` (`Python 3.11.9`) preserved in place (not recreated or deleted).
- Installed all **6 missing approved D6 packages** (`cdsapi 0.7.7`, `xarray 2026.9.0`, `netCDF4 1.7.6`, `geopandas 1.2.1`, `shapely 2.2.0`, `pyproj 3.7.2`) while keeping all pre-existing core packages untouched (`numpy 2.4.6`, `pandas 3.1.2`, `pyomo 6.11.0`, `highspy 1.16.1`, `ortools 9.15.6755`, etc.). `osmnx` and `rasterio` remain deferred per D6.
- Updated `docs/environment_test.py` (20/20 package imports + NumPy + HiGHS + GeoPandas/Shapely/PyProj UTM 44N transform **PASSED**) and saved `docs/ENVIRONMENT_VERIFICATION_REPORT.md`.

---

## 2. Deliverables Inventory (`02_Datasets/Trichy_Geography/`)

| # | Deliverable | Exact Relative Path | Records / Scope | Validation Status |
|---|---|---|---|---|
| 1 | `district_boundary.geojson` | `02_Datasets/Trichy_Geography/processed/district_boundary.geojson` | `1` valid polygon (`4,511.28 km²` UTM 44N; 0.23% vs. OSM) | **`VERIFIED` / PASS** |
| 2 | `medical_facilities.csv` | `02_Datasets/Trichy_Geography/processed/medical_facilities.csv` | `306` real medical facilities (`2` Govt Med College, `20` Govt Hospitals, `51` PHCs/UPHCs, `173` Private Hospitals, `60` Clinics/Centres; 4 duplicates removed) | **`PASS`** (`5` NIC+OSM; `301` OSM-geocoded) |
| 3 | `blood_banks.csv` | `02_Datasets/Trichy_Geography/processed/blood_banks.csv` | `13` real geocoded blood banks (all 13 cross-checked with TNSACS/e-RaktKosh; 0 duplicates) | **`PASS`** (`OSM_GEOCODED_CROSSCHECKED_TNSACS`) |
| 4 | `candidate_base_locations.csv` | `02_Datasets/Trichy_Geography/processed/candidate_base_locations.csv` | `18` strictly **hypothetical** candidate bases across all 9 taluks; 0 inside 5 km VOTR Red Zone (`15` Green, `2` Outer Yellow, `1` Inner Yellow) | **`PASS`** (`HYPOTHETICAL_RESEARCH_CANDIDATE`) |
| 5 | `population_data.csv` | `02_Datasets/Trichy_Geography/processed/population_data.csv` | `9` Census of India 2011 taluks (Total `2,722,290`; Rural `1,384,257`; Urban `1,338,033`) | **`PASS`** (2011 Taluk resolution) |
| 6 | `elevation_metadata.md` | `02_Datasets/Trichy_Geography/metadata/elevation_metadata.md` | All 4 Copernicus DEM GLO-30 AWS COG tiles HTTP `200 OK` + 10 verified elevation points (`63–264 m AMSL`) | **`VERIFIED`** |
| 7 | `airspace_restrictions.md` | `02_Datasets/Trichy_Geography/metadata/airspace_restrictions.md` | VOTR ARP (`10.76556° N, 78.71500° E`) + statutory Drone Rules 2021 5/8/12 km preliminary buffers | **`PARTIALLY COMPLETED`** (DigitalSky TLS cert expired) |
| 8 | `DATA_SOURCE_REGISTER.md` | `02_Datasets/Trichy_Geography/metadata/DATA_SOURCE_REGISTER.md` | Full URLs, retrieval timestamps, licences, SHA-256 hashes, and unavailable portal audit | **`VERIFIED`** |
| 9 | `GEOGRAPHICAL_DATA_VALIDATION.md` | `02_Datasets/Trichy_Geography/validation/GEOGRAPHICAL_DATA_VALIDATION.md` | Complete 10-point validation scorecard, deduplication log, and gap record | **`PASS`** |
| 10 | `TRICHY_GEOGRAPHICAL_DATA_REPORT.md` | `02_Datasets/Trichy_Geography/TRICHY_GEOGRAPHICAL_DATA_REPORT.md` | This executive summary report | **`COMPLETED`** |
| *QA* | Overview Map | `02_Datasets/Trichy_Geography/maps/trichy_geography_overview.png` | Visual verification of district boundary, facilities, blood banks, VOTR airspace rings, and 18 hypothetical candidates | **`VERIFIED`** |
| *Raw* | Preserved Raw Downloads | `02_Datasets/Trichy_Geography/raw/` (11 raw files + `fetch_manifest.json`) | Unmodified raw geoBoundaries, OSM Overpass/Nominatim, NIC/TNSACS/e-RaktKosh/TNGIS HTML, Copernicus samples | **`PRESERVED`** |

---

## 3. Reproducible Scripts & Automated Tests Created

- `03_Data_Preprocessing/scripts/collect_trichy_raw_data.py` — Archives raw open GIS/portal/DEM payloads with SHA-256 manifest.
- `03_Data_Preprocessing/scripts/process_and_validate_trichy_geography.py` — Deterministic cleaning, deduplication, real-proxy candidate screening (no optimization), validation JSON, and QA map rendering.
- `tests/test_trichy_geography.py` — Automated `pytest` validation suite covering all 10 deliverables, CRS, area, spatial containment, schema integrity, zero VOTR red-zone violations, and Census 2011 sums.

---

## 4. Known Limitations & Remaining Blockers Before Full Phase 2.1 Closure

1. **DGCA DigitalSky Live Map (`airspace_restrictions.md`):** `digitalsky.dgca.gov.in` returned an expired TLS certificate on `2026-12-28`, preventing automated live vector export. Preliminary VOTR ARP concentric rings (Drone Rules 2021) do not yet capture non-airport military/industrial restricted zones (e.g., OFT/HAPP near Thiruverumbur) or exact runway-perimeter buffers.
2. **Coordinate Verification Tier (`medical_facilities.csv` & `blood_banks.csv`):** Five Government Hospitals are institutionally verified on `tiruchirappalli.nic.in` and matched to OSM coordinates (`GOV_PORTAL_VERIFIED_OSM_GEOCODED`), and all 13 blood banks are cross-checked with TNSACS/e-RaktKosh (`OSM_GEOCODED_CROSSCHECKED_TNSACS`). The remaining 301 medical facilities carry community-contributed OSM coordinates (`OSM_COMMUNITY_GEOCODED`) rather than government-surveyed GPS.
3. **Missing Official Hospital (`Government Hospital, Srirangam`):** Listed on `tiruchirappalli.nic.in`, absent from OSM Overpass extract; excluded rather than fabricated.
4. **Population Vintage & Resolution (`population_data.csv`):** Census of India **2011** at **Taluk (ADM3)** resolution (post-2011 administrative splits into Tiruchirappalli East/West and Marungapuri are not disaggregated in 2011 tables; Tiruchirappalli taluk rural/urban split derived as exact district residual).
5. **Elevation Per-Facility Extraction:** All 4 Copernicus DEM GLO-30 COG tiles are verified live on AWS S3, while full 30 m raster sampling is deferred per D6 (`rasterio` deferred).
6. **ERA5 Bounding Box Now Locked for Phase 2.3:** Verified Tiruchirappalli polygon bounds `[78.16565° E, 10.29456° N, 79.01526° E, 11.40501° N]` support a clean padded 0.25° ERA5 extraction box `[North=11.50, West=78.00, South=10.25, East=79.25]` when Phase 2.3 is approved.

**Ready for human review before proceeding to Phase 2.2 (CMU DJI Matrice 100 dataset download and inspection).**

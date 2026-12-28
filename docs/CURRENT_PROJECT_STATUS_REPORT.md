# IMDLO – Current Project Status & Workspace Audit Report

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Workspace Audited:** `D:\IMDLO_Research_Project`  
**Audit Date:** 2026-12-28  
**Audit Scope:** Full read-only inspection of all workspace folders, documentation, datasets, Python files, virtual environment packages, and Git state.  
**Execution Compliance:** Zero files deleted or overwritten; zero datasets downloaded; zero algorithms implemented; zero research decisions altered.

---

## Standardized Status Taxonomy

- **`COMPLETED`** – All deliverables inspected on disk and verified complete with no open blockers.
- **`PARTIALLY COMPLETED`** – Substantial deliverables verified on disk, but explicit open sub-tasks or dependencies remain.
- **`NOT STARTED`** – Folder contains only `.gitkeep` placeholder(s); no deliverables or code exist yet.
- **`BLOCKED`** – Cannot proceed due to a missing external credential, file, or prerequisite dependency.
- **`NEEDS VERIFICATION`** – Artifact or dependency is declared/present but requires verification or synchronization before use.

---

## 1. Complete Workspace Folder & File Inventory

Excluding `.git/` and `.venv/`, the workspace currently contains **55 files** (of which **34** are `.gitkeep` placeholders and **21** are substantive files).

| Directory / Root | Substantive Files Present | Size (Bytes) | Placeholder-Only Subfolders |
|---|---|---|---|
| **Root (`/`)** | `.env.example`, `.gitignore`, `README.md`, `requirements.txt`, `IMDLO_RESEARCH.zip` *(gitignored)* | 736 – 71,402 | None |
| **`docs/`** | `APPROVED_RESEARCH_DECISIONS.md`, `DEVELOPMENT_GUIDELINES.md`, `PHASE_TRACKER.md`, `PROJECT_STRUCTURE.md`, `environment_test.py` | 3,355 – 12,082 | None |
| **`01_Research_Documents/Research_Papers/`** | `drones-10-00017-v3.pdf` *(official base paper, 36 pp.)* | 5,622,225 | None (missing W1, D1, W2, U1 PDFs) |
| **`01_Research_Documents/Literature_Review/`** | `BASE_PAPER_DETAILED_ANALYSIS.md`, `IMDLO_Literature_Comparison.pdf`, `Literature_Review.xlsx`, `Research_Gap_Table.xlsx` | 8,205 – 47,199 | None |
| **`01_Research_Documents/Project_Proposal/`** | `Scope_Approval.docx` *(preserved historical record)* | 11,624 | None |
| **`01_Research_Documents/Final_Methodology/`** | `DATASET_SPECIFICATION.md`, `PHASE1_RESEARCH_REPORT.md`, `RESEARCH_GAP_ANALYSIS.md`, `RESEARCH_REFERENCE_VERIFICATION.md`, `SYNTHETIC_DEMAND_SPECIFICATION.md` | 8,976 – 20,336 | None |
| **`02_Datasets/`** | *None* | 0 | `CMU_Drone_Dataset/`, `ERA5_Weather/`, `Synthetic_Demand/`, `Trichy_Geography/` |
| **`03_Data_Preprocessing/`** | *None* | 0 | `notebooks/`, `scripts/` |
| **`04_Energy_Prediction/`** | *None* | 0 | `models/`, `notebooks/`, `results/`, `scripts/` |
| **`05_Demand_Generation/`** | *None* | 0 | `configs/`, `results/`, `scripts/` |
| **`06_Base_Optimization/`** | *None* | 0 | `configs/`, `results/`, `scripts/` |
| **`07_Dynamic_Scheduling/`** | *None* | 0 | `configs/`, `results/`, `scripts/` |
| **`08_Simulation_Engine/`** | *None* | 0 | `configs/`, `results/`, `scripts/` |
| **`09_Experimental_Results/`** | *None* | 0 | `graphs/`, `logs/`, `tables/` |
| **`10_Dashboard/`** | *None* | 0 | Root `.gitkeep` only |
| **`11_Research_Paper/`** | *None* | 0 | `drafts/`, `figures/`, `references/` |
| **`tests/`** | *None* | 0 | Root `.gitkeep` only |

*Archive note:* `IMDLO_RESEARCH.zip` (71,402 bytes, ignored by `.gitignore`) contains the original Phase 1 literature review bundle (`IMDLO_Literature_Comparison.pdf`, `Literature_Review.xlsx`, `Research_Gap_Table.xlsx`, `Scope_Approval.docx`, 6 category `papers.md` files, and empty phase folders). Its four key review/proposal files are already extracted and SHA-256 verified inside `01_Research_Documents/`.

---

## 2. Git History & Recently Created / Modified Files

### Git Repository State
- **Branch:** `main` (tracks `origin/main` at `https://github.com/MIDHUN025/IMDLO-Intelligent-Medical-Drone-Logistics-Optimization.git`).
- **Commit History:** 1 commit total — `97ad071` (`Initial commit: IMDLO research project foundation`, 42 files, 629 insertions).
- **Uncommitted Changes:** **2 modified** tracked files and **12 untracked** files (all Phase 1 deliverables remain uncommitted in the working tree).

### Files Created or Modified Since Initial Commit (`97ad071`)

| File Path | Git Status | Last Modified Timestamp | Size / Lines |
|---|---|---|---|
| `01_Research_Documents/Literature_Review/IMDLO_Literature_Comparison.pdf` | Untracked (`??`) | `2026-12-27 23:18:16` | 47,199 B |
| `01_Research_Documents/Literature_Review/Literature_Review.xlsx` | Untracked (`??`) | `2026-12-27 23:18:16` | 18,252 B |
| `01_Research_Documents/Literature_Review/Research_Gap_Table.xlsx` | Untracked (`??`) | `2026-12-27 23:18:16` | 8,205 B |
| `01_Research_Documents/Project_Proposal/Scope_Approval.docx` | Untracked (`??`) | `2026-12-27 23:18:16` | 11,624 B |
| `IMDLO_RESEARCH.zip` | Gitignored | `2026-12-27 23:18:16` | 71,402 B |
| `requirements.txt` | Modified (`M`) | `2026-12-27 23:30:41` | 169 B (+7 packages) |
| `01_Research_Documents/Research_Papers/drones-10-00017-v3.pdf` | Untracked (`??`) | `2026-12-27 23:39:56` | 5,622,225 B (36 pp.) |
| `01_Research_Documents/Literature_Review/BASE_PAPER_DETAILED_ANALYSIS.md` | Untracked (`??`) | `2026-12-27 23:47:39` | 34,508 B (251 lines) |
| `01_Research_Documents/Final_Methodology/RESEARCH_REFERENCE_VERIFICATION.md` | Untracked (`??`) | `2026-12-27 23:47:39` | 20,336 B (150 lines) |
| `01_Research_Documents/Final_Methodology/RESEARCH_GAP_ANALYSIS.md` | Untracked (`??`) | `2026-12-27 23:47:39` | 15,972 B (102 lines) |
| `01_Research_Documents/Final_Methodology/DATASET_SPECIFICATION.md` | Untracked (`??`) | `2026-12-27 23:49:29` | 11,714 B (101 lines) |
| `01_Research_Documents/Final_Methodology/SYNTHETIC_DEMAND_SPECIFICATION.md` | Untracked (`??`) | `2026-12-27 23:49:29` | 8,976 B (81 lines) |
| `01_Research_Documents/Final_Methodology/PHASE1_RESEARCH_REPORT.md` | Untracked (`??`) | `2026-12-27 23:49:29` | 13,553 B (119 lines) |
| `docs/APPROVED_RESEARCH_DECISIONS.md` | Untracked (`??`) | `2026-12-27 23:49:29` | 12,082 B (90 lines) |
| `docs/PHASE_TRACKER.md` | Modified (`M`) | `2026-12-27 23:49:29` | 3,628 B (24 lines) |

*(No files have been modified on `2026-12-28` prior to this audit report.)*

---

## 3. Phase-by-Phase Completion Status

| Phase | Scope | Audit Status | Evidence from Actual Files |
|---|---|---|---|
| **Phase 0 / Setup** | Repository scaffolding, Git init, core Python 3.11 `.venv` | **`PARTIALLY COMPLETED`** | Core 13 packages pass `docs/environment_test.py` (`Python 3.11.9`, HiGHS via `appsi_highs` works). However, **6 of 7 newly approved D6 packages in `requirements.txt` are not yet installed in `.venv`**, and Phase 1 docs are uncommitted. |
| **Phase 1** | Research preparation, base-paper audit, decisions D1–D10, dataset/demand specs | **`PARTIALLY COMPLETED`** *(Tracker: `APPROVED WITH OPEN VERIFICATION DEPENDENCIES`)* | All 8 Phase 1 Markdown documents are complete and mutually consistent; `drones-10-00017-v3.pdf` full-text audit is verified; D1 author order & DOI verified. **Unresolved:** supporting full-text PDFs (W1, published D1, W2, U1) are not archived in `Research_Papers/`, and the wider 4-database systematic search (Scopus, IEEE Xplore, WoS, Google Scholar) is not executed. |
| **Phase 2.1** | Tiruchirappalli real geographical & healthcare facility data | **`NOT STARTED`** | `02_Datasets/Trichy_Geography/` contains only `.gitkeep`. All 10 required GIS/CSV/MD deliverables are absent. |
| **Phase 2.2** | CMU DJI Matrice 100 raw flight telemetry download | **`NOT STARTED`** | `02_Datasets/CMU_Drone_Dataset/` contains only `.gitkeep`. License & source are documented in `DATASET_SPECIFICATION.md`, but no raw data files exist locally. |
| **Phase 2.3** | ERA5 2-year historical weather data download | **`NOT STARTED`** | `02_Datasets/ERA5_Weather/` contains only `.gitkeep`. No NetCDF/GRIB weather files or download scripts exist; `cdsapi`, `xarray`, `netCDF4` are not yet installed in `.venv`; no `.env` exists in workspace. |
| **Phase 3** | Data preprocessing & weather-aware drone energy prediction | **`NOT STARTED`** | `03_Data_Preprocessing/` and `04_Energy_Prediction/` contain only `.gitkeep`. |
| **Phase 4** | Synthetic medical demand generation (blood + diagnostic return) | **`NOT STARTED`** | `05_Demand_Generation/` and `02_Datasets/Synthetic_Demand/` contain only `.gitkeep`. |
| **Phase 5** | Drone base location optimization & 3-way placement baselines (D7) | **`NOT STARTED`** | `06_Base_Optimization/` contains only `.gitkeep`. |
| **Phase 6** | Medical urgency-aware dynamic rolling scheduling | **`NOT STARTED`** | `07_Dynamic_Scheduling/` contains only `.gitkeep`. |
| **Phase 7** | Integrated medical logistics simulation engine (Year 1 → Year 2 replay) | **`NOT STARTED`** | `08_Simulation_Engine/` contains only `.gitkeep`. |
| **Phase 8** | Experimental evaluation, ablations, sensitivity & uncertainty analysis | **`NOT STARTED`** | `09_Experimental_Results/` contains only `.gitkeep`. |
| **Phase 9** | Interactive React + CesiumJS dashboard | **`NOT STARTED`** | `10_Dashboard/` contains only `.gitkeep`. |
| **Phase 10** | Research paper manuscript, figures, and references | **`NOT STARTED`** | `11_Research_Paper/` contains only `.gitkeep`. |

---

## 4. Dataset Availability & Validation Results

### 4.1 Phase 2.1 – Tiruchirappalli Geographical Data (`NOT STARTED`)

| Target File (`02_Datasets/Trichy_Geography/`) | Present? | Records | Missing / Duplicates | Coordinate Validity & Provenance | Reality / Hypothetical Labelling | Status |
|---|---|---|---|---|---|---|
| `district_boundary.geojson` | No | 0 | N/A | Not yet extracted | N/A (must be real GIS) | `NOT STARTED` |
| `medical_facilities.csv` | No | 0 | N/A | Not yet extracted | N/A (must be `VERIFIED_REAL_FACILITY`) | `NOT STARTED` |
| `blood_banks.csv` | No | 0 | N/A | Not yet extracted | N/A (must be `VERIFIED_REAL_FACILITY`) | `NOT STARTED` |
| `candidate_base_locations.csv` | No | 0 | N/A | Not yet generated | N/A (must be `HYPOTHETICAL_CANDIDATE_BASE`) | `NOT STARTED` |
| `population_data.csv` | No | 0 | N/A | Not yet extracted | N/A (real census/proxy) | `NOT STARTED` |
| `elevation_metadata.md` | No | 0 | N/A | Not yet created | N/A | `NOT STARTED` |
| `airspace_restrictions.md` | No | 0 | N/A | Not yet created | N/A | `NOT STARTED` |
| `DATA_SOURCE_REGISTER.md` | No | 0 | N/A | Not yet created | N/A | `NOT STARTED` |
| `GEOGRAPHICAL_DATA_VALIDATION.md` | No | 0 | N/A | Not yet created | N/A | `NOT STARTED` |
| `TRICHY_GEOGRAPHICAL_DATA_REPORT.md` | No | 0 | N/A | Not yet created | N/A | `NOT STARTED` |

### 4.2 Phase 2.2 – CMU DJI Matrice 100 Flight Dataset (`NOT STARTED`)
- **Raw data downloaded:** **No** (`02_Datasets/CMU_Drone_Dataset/` contains only `.gitkeep`).
- **Original data preserved:** Not applicable yet (no raw files exist).
- **License & source documented:** **Yes** in `01_Research_Documents/Final_Methodology/DATASET_SPECIFICATION.md` (CC BY 4.0, KiltHub DOI `10.1184/R1/12683453`, Rodrigues et al. 2021 DOI `10.1038/s41597-021-00930-x`), but no local `README.md` / checksum manifest exists in `02_Datasets/CMU_Drone_Dataset/`.

### 4.3 Phase 2.3 – ERA5 Weather Reanalysis Data (`NOT STARTED`)
- **Weather data downloaded:** **No** (`02_Datasets/ERA5_Weather/` contains only `.gitkeep`).
- **Required 7 variables documented:** **Yes** in `DATASET_SPECIFICATION.md` and `APPROVED_RESEARCH_DECISIONS.md` (`10m_u_component_of_wind`, `10m_v_component_of_wind`, `100m_u_component_of_wind`, `100m_v_component_of_wind`, `2m_temperature`, `total_precipitation`, `surface_pressure`), but not yet downloaded.
- **Years & temporal coverage:** Two complete calendar years approved under Decision D5 (Year 1 calibration/planning, Year 2 independent out-of-sample replay), with exact calendar year numbers (e.g., `2023` and `2024`) still to be locked in Phase 2.3 config.

### 4.4 Synthetic Medical Demand (`NOT STARTED`)
- **Demand files generated:** **No** (`02_Datasets/Synthetic_Demand/` contains only `.gitkeep`).
- **Real vs. Synthetic boundary:** Preserved cleanly in all Phase 1 documentation (`is_synthetic=True`, no PHI, real Trichy facility FKs required before generation).

---

## 5. Existing Code, Implementation & Environment Status

| Component | Inspection Result | Status |
|---|---|---|
| **Python Modules / Scripts** | Only **1** Python script exists in the workspace: `docs/environment_test.py` (231 lines). Zero scripts in `03_`–`08_`. | `NOT STARTED` (research code) |
| **Preprocessing Scripts** | None (`03_Data_Preprocessing/` empty). | `NOT STARTED` |
| **Energy Prediction Models** | None (`04_Energy_Prediction/` empty). | `NOT STARTED` |
| **Demand Generation Scripts** | None (`05_Demand_Generation/` empty). | `NOT STARTED` |
| **Base Optimization Code** | None (`06_Base_Optimization/` empty). | `NOT STARTED` |
| **Dynamic Scheduling Code** | None (`07_Dynamic_Scheduling/` empty). | `NOT STARTED` |
| **Simulation Engine** | None (`08_Simulation_Engine/` empty). | `NOT STARTED` |
| **Automated Tests (`tests/`)** | None (`tests/` empty). | `NOT STARTED` |
| **Dashboard (`10_Dashboard/`)** | None (`10_Dashboard/` empty). | `NOT STARTED` |
| **Virtual Environment (`.venv`)** | Python `3.11.9`; `docs/environment_test.py` **PASSES** for all 13 original packages (NumPy `2.4.6`, Pandas `3.1.2`, SciPy `1.17.1`, Scikit-learn `1.9.1`, XGBoost `3.2.0`, Pyomo `6.11.0`, `highspy 1.16.1` / `appsi_highs`, OR-Tools `9.15.6755`, Matplotlib `3.11.2`, Seaborn `0.13.2`, Jupyter `1.1.1`, `pytest 9.2.0`) plus `requests 2.34.2`. **Missing from `.venv`:** `cdsapi>=0.7.7`, `xarray`, `netCDF4`, `geopandas`, `shapely`, `pyproj` (listed in `requirements.txt` but not yet installed). | **`NEEDS VERIFICATION`** / `PARTIALLY COMPLETED` |

---

## 6. Missing Deliverables Summary

1. **Environment sync:** Install the 6 missing D6 packages (`cdsapi>=0.7.7`, `xarray`, `netCDF4`, `geopandas`, `shapely`, `pyproj`) into `.venv` and update `docs/environment_test.py`.
2. **Phase 1 open literature deliverables:** Local PDFs for **W1, published D1, W2, U1** in `01_Research_Documents/Research_Papers/`; execution log of the 4-database systematic search (Scopus, IEEE Xplore, WoS, Google Scholar).
3. **Phase 2.1 deliverables (10 files):** All Tiruchirappalli GIS, hospital, blood bank, population, elevation, airspace, candidate base, and validation files in `02_Datasets/Trichy_Geography/`.
4. **Phase 2.2 deliverables:** Raw CMU DJI Matrice 100 dataset files + provenance/checksum verification in `02_Datasets/CMU_Drone_Dataset/`.
5. **Phase 2.3 deliverables:** 2-year ERA5 NetCDF files (7 variables) + CDS download manifest in `02_Datasets/ERA5_Weather/`.
6. **Phases 3–10 deliverables:** All preprocessing, ML/physics energy modeling, synthetic demand generation, base optimization, dynamic scheduling, simulation engine, tests, experimental outputs, dashboard, and paper manuscript files.

---

## 7. Research Risks & Unresolved Issues

| # | Risk / Issue | Severity | Current Status | Mitigation / Action Required |
|---|---|---|---|---|
| **R1** | **Uninstalled Phase 2 packages in `.venv`** (`cdsapi`, `xarray`, `netCDF4`, `geopandas`, `shapely`, `pyproj`) | High (immediate Phase 2 blocker) | `NEEDS VERIFICATION` | Run `pip install -r requirements.txt` inside `.venv` and extend `docs/environment_test.py` at Phase 2 kickoff. |
| **R2** | **Unresolved Phase 1 supporting PDFs & 4-database search** | Medium (blocks novelty claims & Phase 1 closure, does not block Phase 2 data collection) | `PARTIALLY COMPLETED` / `NEEDS VERIFICATION` | Archive W1, published D1, W2, U1 PDFs and execute the documented 4-database search before making manuscript novelty claims. |
| **R3** | **Uncommitted Phase 1 changes & stale `README.md` status header** | Low–Medium (version control hygiene) | `NEEDS VERIFICATION` | Commit Phase 1 documentation baseline cleanly before starting Phase 2, and update `README.md` status line when approved. |
| **R4** | **Coordinate accuracy & geocoding risk for Tiruchirappalli facilities** | High (Phase 2.1 scientific validity) | `NOT STARTED` | Cross-verify facility coordinates across official directories (`tiruchirappalli.nic.in`, e-RaktKosh, ABDM HFR, OSM) and explicitly tag every coordinate as verified vs. approximate; never invent coordinates. |
| **R5** | **Copernicus CDS Personal Access Token & queue latency** | Medium (Phase 2.3 prerequisite) | `BLOCKED` (until user configures `.cdsapirc`) | User must register/accept ERA5 terms on CDS and configure `%USERPROFILE%\.cdsapirc` before Phase 2.3 download; confirm exact 2 calendar years (e.g., 2023 & 2024). |
| **R6** | **Gitignore interaction with Phase 2.1 documentation in `02_Datasets/`** | Low–Medium | `NEEDS VERIFICATION` | `.gitignore` currently ignores `02_Datasets/*/*` except `.gitkeep` and `README.md`. Phase 2.1 Markdown validation reports (`*.md`) and small verified CSV/GeoJSON metadata should have explicit tracking rules decided before committing. |
| **R7** | **CMU 500 g payload limit vs. 0.8–2.5 kg blood payloads (D4)** | High (Phase 3–8 scientific integrity) | Governed by D4 | Enforce strict separation of empirical ($\le 0.5\text{ kg}$) vs. physics-extrapolated ($> 0.5\text{ kg}$) results with uncertainty & sensitivity analysis. |

---

## 8. Exact Recommended Next Development Step

### Recommended Next Step: **Phase 2.1 – Virtual Environment Sync + Tiruchirappalli Real Geographical & Healthcare Data Collection and Validation**
*(Optionally preceded by committing the clean Phase 1 documentation checkpoint to Git.)*

### Exact Files to Create or Modify in the Next Step

| Action | File Path | Purpose |
|---|---|---|
| **Modify** | `docs/environment_test.py` | Add verification checks for the 7 approved D6 packages (`cdsapi`, `xarray`, `netCDF4`, `geopandas`, `shapely`, `pyproj`, `requests`) after installing `requirements.txt` into `.venv`. |
| **Modify** | `docs/PHASE_TRACKER.md` | Mark Phase 2 as `IN PROGRESS` (sub-phase 2.1 active) once authorized. |
| **Create** | `03_Data_Preprocessing/scripts/build_trichy_geography.py` *(or modular collection scripts)* | Reproducible script(s) using `pathlib`, `requests`, `geopandas`, `shapely`, `pyproj` to ingest and standardize Tiruchirappalli district boundary, hospitals, blood banks, population, airspace screening, and hypothetical candidate base generation. |
| **Create** | `03_Data_Preprocessing/scripts/validate_trichy_geography.py` | Automated audit checking record counts, missing values, duplicates, WGS84/UTM 44N coordinate bounds inside Tiruchirappalli polygon, provenance fields, and strict `VERIFIED_REAL_FACILITY` vs. `HYPOTHETICAL_CANDIDATE_BASE` labelling. |
| **Create** | `tests/test_trichy_geography.py` | `pytest` validation suite verifying all Phase 2.1 schemas, spatial containment, and zero fabricated/unlabelled candidate bases. |
| **Create** | `02_Datasets/Trichy_Geography/district_boundary.geojson` | Verified Tiruchirappalli district boundary polygon (`EPSG:4326`). |
| **Create** | `02_Datasets/Trichy_Geography/medical_facilities.csv` | Real hospitals, CHCs, and PHCs in Tiruchirappalli with provenance & coordinate verification status. |
| **Create** | `02_Datasets/Trichy_Geography/blood_banks.csv` | Real e-RaktKosh / state-directory blood banks in Tiruchirappalli with provenance & verification status. |
| **Create** | `02_Datasets/Trichy_Geography/candidate_base_locations.csv` | Explicitly hypothetical (`HYPOTHETICAL_CANDIDATE_BASE`) candidate drone bases weighted by real geographical/health proxies (D8) and screened against geography & DGCA airspace restrictions. |
| **Create** | `02_Datasets/Trichy_Geography/population_data.csv` | Official census / block-level population reference data for Tiruchirappalli (D8). |
| **Create** | `02_Datasets/Trichy_Geography/elevation_metadata.md` | Elevation data source documentation (Copernicus DEM GLO-30 / SRTM / Bhuvan) and summary statistics for facilities and candidate bases. |
| **Create** | `02_Datasets/Trichy_Geography/airspace_restrictions.md` | DGCA DigitalSky airspace screening documentation (especially Tiruchirappalli International Airport red/yellow zones and restricted areas). |
| **Create** | `02_Datasets/Trichy_Geography/DATA_SOURCE_REGISTER.md` | Complete register of source URLs, access dates, licences, and extraction methods for every Phase 2.1 file. |
| **Create** | `02_Datasets/Trichy_Geography/GEOGRAPHICAL_DATA_VALIDATION.md` | Quantitative validation audit (counts, nulls, duplicates, coordinate checks, verified vs. approximate tags). |
| **Create** | `02_Datasets/Trichy_Geography/TRICHY_GEOGRAPHICAL_DATA_REPORT.md` | Phase 2.1 summary report ready for researcher review before Phase 2.2 (CMU) and Phase 2.3 (ERA5). |

### Why This Step Comes Next

1. **Spatial Prerequisite for Every Subsequent Phase:**
   - **Phase 2.3 (ERA5)** requires the verified Tiruchirappalli `district_boundary.geojson` to lock the exact `[North, West, South, East]` bounding box before querying the Copernicus CDS API.
   - **Phase 4 (Synthetic Demand)** cannot generate valid `origin_facility` and `destination_facility` foreign keys or real facility/population demand weights (Decision D8) without verified `medical_facilities.csv`, `blood_banks.csv`, and `population_data.csv`.
   - **Phase 5 (Base Optimization & 3-Way Baselines D7)** requires airspace-screened `candidate_base_locations.csv` and verified facility distances in UTM Zone 44N (`EPSG:32644`).
2. **Zero External API Credential Blockers:** Unlike Phase 2.3 (which requires configuring a Copernicus CDS Personal Access Token), installing `requirements.txt` into `.venv` and executing Phase 2.1 can begin immediately once you approve moving into Phase 2.
3. **Strict Preserving of Research Integrity:** Completing and validating real Tiruchirappalli geography first locks down the real spatial network cleanly before any synthetic demand or weather-coupled modeling is built on top of it.

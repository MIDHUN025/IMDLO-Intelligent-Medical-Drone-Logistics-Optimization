# IMDLO – Python Environment Verification Report (Phase 2.1)

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Verification Date:** 2026-12-28  
**Virtual Environment:** `D:\IMDLO_Research_Project\.venv\Scripts\python.exe` *(preserved in place; not recreated or deleted)*  
**Verification Script:** `docs/environment_test.py`  
**Overall Status:** **`COMPLETED` / PASS**

---

## 1. Synchronization Summary (Decision D6)

Six missing approved Phase 2 dependencies from `requirements.txt` were installed into the existing Python `3.11.9` virtual environment using `--upgrade-strategy only-if-needed`, preserving all pre-existing package versions (`numpy 2.4.6`, `pandas 3.1.2`, `scipy 1.17.1`, `pyomo 6.11.0`, `highspy 1.16.1`, `ortools 9.15.6755`, `requests 2.34.2`, etc.).

- **Newly Installed Approved D6 Packages (6):**
  - `cdsapi 0.7.7`
  - `xarray 2026.9.0`
  - `netCDF4 1.7.6`
  - `geopandas 1.2.1`
  - `shapely 2.2.0`
  - `pyproj 3.7.2`
- **Transitive Dependencies Added Automatically:** `cftime 1.6.7`, `ecmwf-datastores-client 0.6.0`, `multiurl 0.3.10`, `pyogrio 0.13.0`, `pytz 2026.6`, `tqdm 4.70.2`.
- **Explicitly Deferred (Decision D6 — NOT Installed):** `osmnx`, `rasterio`.

---

## 2. Full Required Package Verification Table (20 / 20 Passed)

| # | Package (`requirements.txt`) | Import Module | Installed Version | Origin | Status |
|---|---|---|---|---|---|
| 1 | `numpy` | `numpy` | `2.4.6` | Preserved | `PASS` |
| 2 | `pandas` | `pandas` | `3.1.2` | Preserved | `PASS` |
| 3 | `scipy` | `scipy` | `1.17.1` | Preserved | `PASS` |
| 4 | `matplotlib` | `matplotlib` | `3.11.2` | Preserved | `PASS` |
| 5 | `seaborn` | `seaborn` | `0.13.2` | Preserved | `PASS` |
| 6 | `scikit-learn` | `sklearn` | `1.9.1` | Preserved | `PASS` |
| 7 | `xgboost` | `xgboost` | `3.2.0` | Preserved | `PASS` |
| 8 | `pyomo` | `pyomo` | `6.11.0` | Preserved | `PASS` |
| 9 | `highspy` | `highspy` | `1.16.1` | Preserved | `PASS` |
| 10 | `ortools` | `ortools` | `9.15.6755` | Preserved | `PASS` |
| 11 | `jupyter` | `jupyter` | `1.1.1` | Preserved | `PASS` |
| 12 | `ipykernel` | `ipykernel` | `7.4.0` | Preserved | `PASS` |
| 13 | `pytest` | `pytest` | `9.2.0` | Preserved | `PASS` |
| 14 | `cdsapi>=0.7.7` | `cdsapi` | `0.7.7` | Installed (Phase 2.1) | `PASS` |
| 15 | `xarray` | `xarray` | `2026.9.0` | Installed (Phase 2.1) | `PASS` |
| 16 | `netCDF4` | `netCDF4` | `1.7.6` | Installed (Phase 2.1) | `PASS` |
| 17 | `geopandas` | `geopandas` | `1.2.1` | Installed (Phase 2.1) | `PASS` |
| 18 | `shapely` | `shapely` | `2.2.0` | Installed (Phase 2.1) | `PASS` |
| 19 | `pyproj` | `pyproj` | `3.7.2` | Installed (Phase 2.1) | `PASS` |
| 20 | `requests` | `requests` | `2.34.2` | Preserved | `PASS` |

---

## 3. Functional Smoke Test Results (`docs/environment_test.py`)

| Check | Result | Output Evidence |
|---|---|---|
| Python 3.11 target | **`PASS`** | Python `3.11.9` (`D:\IMDLO_Research_Project\.venv\Scripts\python.exe`) |
| Package imports (20/20) | **`PASS`** | Zero missing or broken imports |
| Deterministic NumPy computation | **`PASS`** | Seed `42`: `trace=4.366443`, `det=0.572174` |
| HiGHS solver (`highspy` + Pyomo) | **`PASS`** | `highspy` sanity LP optimal `x=2.0000`; Pyomo `appsi_highs` available |
| Geospatial stack (`WGS84 → UTM 44N`) | **`PASS`** | Reference point `(78.7047, 10.7905)` → `E=249014.4 m, N=1193756.7 m` (`EPSG:32644`) |

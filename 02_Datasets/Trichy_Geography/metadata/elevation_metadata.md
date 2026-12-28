# Tiruchirappalli District – Elevation Metadata & Coverage (Phase 2.1)

**Study Area:** Tiruchirappalli District, Tamil Nadu, India  
**Bounding Box (WGS 84 / `EPSG:4326`):** `West = 78.16565° E`, `South = 10.29456° N`, `East = 79.01526° E`, `North = 11.40501° N`  
**Verification Date:** 2026-12-28  

---

## 1. Authoritative Elevation Dataset: Copernicus DEM GLO-30

| Attribute | Verified Specification |
|---|---|
| **Dataset Name** | Copernicus Digital Elevation Model – Global 30 m (`GLO-30 Public`) |
| **Sensor / Provenance** | European Space Agency (ESA) / Airbus TanDEM-X radar interferometry (Digital Surface Model, DSM) |
| **Spatial Resolution** | 1 arc-second (~30 m horizontal grid spacing at Tiruchirappalli's latitude ~10.8° N) |
| **Horizontal CRS** | WGS 84 (`EPSG:4326`) |
| **Vertical Datum & Units** | EGM2008 geoid (`EPSG:3855`), meters above mean sea level (`m AMSL`) |
| **Open Distribution** | AWS Open Data Registry: `s3://copernicus-dem-30m/` (`eu-central-1`, public HTTPS / `--no-sign-request`, Cloud Optimized GeoTIFF) |
| **License** | Copernicus DEM Open Data Licence (free public & academic reuse with attribution; small subset of globally restricted tiles excluded — **none of Tiruchirappalli's 4 tiles are restricted**) |

---

## 2. Verified GLO-30 Tile Coverage for Tiruchirappalli (HTTP `HEAD` Confirmed `2026-12-28`)

All four $1^\circ \times 1^\circ$ Copernicus DEM GLO-30 Cloud Optimized GeoTIFF (COG) tiles covering the Tiruchirappalli district bounding box (`10.29° N – 11.41° N`, `78.16° E – 79.02° E`) were directly verified via live HTTP `HEAD` requests (logged in `02_Datasets/Trichy_Geography/raw/fetch_manifest.json`). Raw GeoTIFF rasters (~162.4 MB combined) were **not** downloaded in Phase 2.1 because `rasterio` is deferred under Decision D6.

| Tile ID | Coverage Bounds | Official AWS Open Data URL | HTTP Status | File Size (Bytes) | Last Modified |
|---|---|---|---|---|---|
| `N10_00_E078_00` | 10°–11° N, 78°–79° E *(primary district core)* | `https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N10_00_E078_00_DEM/Copernicus_DSM_COG_10_N10_00_E078_00_DEM.tif` | `200 OK` | `44,814,126` (~42.7 MB) | 2022-05-09 |
| `N10_00_E079_00` | 10°–11° N, 79°–80° E *(eastern tip near 79.015° E)* | `https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N10_00_E079_00_DEM/Copernicus_DSM_COG_10_N10_00_E079_00_DEM.tif` | `200 OK` | `34,311,122` (~32.7 MB) | 2022-05-09 |
| `N11_00_E078_00` | 11°–12° N, 78°–79° E *(northern Thuraiyur / Pachamalai)* | `https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N11_00_E078_00_DEM/Copernicus_DSM_COG_10_N11_00_E078_00_DEM.tif` | `200 OK` | `44,046,827` (~42.0 MB) | 2022-05-09 |
| `N11_00_E079_00` | 11°–12° N, 79°–80° E *(north-eastern buffer)* | `https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N11_00_E079_00_DEM/Copernicus_DSM_COG_10_N11_00_E079_00_DEM.tif` | `200 OK` | `39,244,420` (~37.4 MB) | 2022-05-09 |

---

## 3. Verified Copernicus DEM Point Elevation Samples (`raw/copernicus_elevation_samples.json`)

Ten representative coordinates spanning Tiruchirappalli's plains, Cauvery basin, southern Manapparai uplands, and northern Thuraiyur foothills were queried via the Open-Meteo Elevation API (`https://api.open-meteo.com/v1/elevation`, backed by Copernicus DEM 90 m, CC BY 4.0):

| Sample Point | Latitude (°N) | Longitude (°E) | Approximate Sub-Region | Elevation (`m AMSL`) |
|---|---|---|---|---|
| 1 | `10.45000` | `78.42000` | Southern Marungapuri / Thuvarankurichi uplands | `264.0` |
| 2 | `10.60000` | `78.42000` | Manapparai taluk | `161.0` |
| 3 | `10.76556` | `78.71500` | Tiruchirappalli International Airport (VOTR ARP) | `86.0` |
| 4 | `10.80000` | `78.70000` | Central Tiruchirappalli urban plains | `79.0` |
| 5 | `10.95000` | `78.70000` | Manachanallur / northern plains | `98.0` |
| 6 | `11.10000` | `78.60000` | Southern Thuraiyur plains | `138.0` |
| 7 | `11.20000` | `78.60000` | Northern Thuraiyur / Pachamalai foothills | `153.0` |
| 8 | `10.60000` | `78.82000` | South-east margin | `115.0` |
| 9 | `10.87000` | `78.82000` | Lalgudi / Cauvery delta head | `63.0` |
| 10 | `11.15000` | `78.42000` | North-west Musiri / Thathaiyangarpet | `166.0` |

### Topographic Implications for UAV Energy & Flight Planning
- **Central & Cauvery Alluvial Plains:** Gently sloping terrain (~63–99 m AMSL) across Tiruchirappalli city, Srirangam, Lalgudi, Thiruverumbur, and Musiri — favorable for steady cruise altitudes (60–100 m AGL).
- **Southern Uplands (Manapparai / Marungapuri):** Gradually rises to ~160–265 m AMSL; modest climb energy penalty on southbound missions from central Trichy.
- **Northern Pachamalai Hills (Thuraiyur / Uppiliyapuram border):** Steep Eastern Ghats escarpment rising from ~150 m foothills to ~540–1,200+ m AMSL along the northern district boundary — requires explicit terrain-clearance and climb-energy modeling in Phases 3 & 7 if routing across northern Thuraiyur ridges.
- **Limitation:** Per-facility 30 m GLO-30 raster extraction is deferred until `rasterio` is approved (Decision D6) or point-batch elevation sampling is run in Phase 3/5.

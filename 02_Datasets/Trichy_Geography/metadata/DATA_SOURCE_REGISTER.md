# Tiruchirappalli Geographical Data – Authoritative Data Source Register (Phase 2.1)

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Study Area:** Tiruchirappalli District, Tamil Nadu, India  
**Audit & Retrieval Date:** 2026-12-28  
**Machine-Readable Raw Manifest:** `02_Datasets/Trichy_Geography/raw/fetch_manifest.json`  

---

## 1. Successfully Retrieved Primary & Supplementary Sources

| # | Dataset / Layer | Source Authority | Official URL | Retrieved (UTC) | License / Usage Terms | Local Raw File & SHA-256 | Usage in Phase 2.1 |
|---|---|---|---|---|---|---|---|
| 1 | **District Boundary (Primary)** | geoBoundaries gbOpen IND ADM2 (derived from Pathways Data Pvt. Ltd. & Government of India `lgdirectory.gov.in`, 2021) | `https://www.geoboundaries.org/api/current/gbOpen/IND/ADM2/` & simplified GeoJSON snapshot | `2026-12-28T12:01:53Z` | **ODbL 1.0** (Open Data Commons Open Database License) | `raw/trichy_boundary_geoboundaries.geojson` (`2C66C8EC...E89EF4`) | Primary polygon for `processed/district_boundary.geojson` (`4,511.28 km²`) |
| 2 | **District Boundary (Cross-Check)** | OpenStreetMap (Nominatim & Overpass API, `admin_level=5`) | `https://nominatim.openstreetmap.org/search` & `https://overpass-api.de/api/interpreter` | `2026-12-28T12:02:15Z` | **ODbL 1.0** | `raw/trichy_boundary_nominatim.geojson` (`726194C6...66959B1C`), `raw/osm_trichy_district_boundary.json` (`0F61C99B...35544E`) | Independent boundary cross-validation (`4,500.90 km²`; 0.23% diff) |
| 3 | **Official District Government Hospitals** | Tiruchirappalli District Administration (NIC Portal, Govt. of Tamil Nadu) | `https://tiruchirappalli.nic.in/public-utility-category/hospitals/` | `2026-12-28T12:02:25Z` | Government of India / NIC Public Utility Information | `raw/portal_nic_trichy_hospitals_page.html` (`578D2213...3925F0`) | Official institutional verification of 6 District/Taluk Government Hospitals (5 matched in OSM; 1 missing documented) |
| 4 | **District Statistical Handbook Index** | Tiruchirappalli District Administration (NIC Portal) | `https://tiruchirappalli.nic.in/document-category/statistical-hand-book/` | `2026-12-28T12:02:26Z` | Government of Tamil Nadu Public Statistical Document | `raw/portal_nic_trichy_stat_handbook_page.html` (`49F22F6A...3D897E`) | Official reference index (links to `s3waas.gov.in` handbook PDF) |
| 5 | **Medical Facilities, PHCs, CHCs & Blood Banks (Geocoded)** | OpenStreetMap Contributors via Overpass API | `https://overpass-api.de/api/interpreter` | `2026-12-28T12:02:21Z` | **ODbL 1.0** | `raw/osm_trichy_health_facilities.json` (`A1FFD308...88714F`, 469 elements) | Cleaned into `processed/medical_facilities.csv` (306 facilities) and `processed/blood_banks.csv` (13 blood banks) |
| 6 | **Blood Bank Institutional Cross-Check** | Tamil Nadu State AIDS Control Society (**TNSACS**) & MoHFW **e-RaktKosh** | `https://tnsacs.in/` & `https://eraktkosh.mohfw.gov.in/` | `2026-12-28T12:02:26Z` | Public Government Health Directories | `raw/portal_tnsacs_blood_bank_page.html`, `raw/portal_eraktkosh_portal_home.html` | Institutional cross-check confirming licensed status of all 13 geocoded Tiruchirappalli blood banks |
| 7 | **Airport (`VOTR`), Taluk Centroids & Towns** | OpenStreetMap Overpass API (`aeroway=aerodrome`, `admin_level=6`, `place=city|town`) | `https://overpass-api.de/api/interpreter` | `2026-12-28T12:02:25Z` | **ODbL 1.0** | `raw/osm_trichy_airport_and_towns.json` (`F6511130...22E107`, 24 elements) | Cross-check of VOTR Airport location, 9 taluk centroids, and urban accessibility nodes |
| 8 | **Taluk-Level Population Data (2011)** | Census of India 2011 (Office of the Registrar General & Census Commissioner, India — District Census Handbook: Tiruchirappalli) | `https://censusindia.gov.in/` | `2026-12-28` | Government of India Public Statistical Release | Compiled & verified in `processed/population_data.csv` (9 taluks, exact total `2,722,290`) | Population weighting & rural/urban distribution for Decision D8 |
| 9 | **Elevation Tiles (GLO-30 Metadata)** | Copernicus DEM GLO-30 Public (ESA / AWS Open Data) | `https://copernicus-dem-30m.s3.amazonaws.com/` | `2026-12-28T12:02:29Z` | Copernicus DEM Open Data Licence | HTTP `HEAD` verified for all 4 tiles (`N10_E078`, `N10_E079`, `N11_E078`, `N11_E079`) in `raw/fetch_manifest.json` | Documented in `metadata/elevation_metadata.md` (raw rasters deferred with `rasterio` per D6) |
| 10 | **Elevation Point Samples** | Open-Meteo Elevation API (Copernicus DEM 90 m backend) | `https://api.open-meteo.com/v1/elevation` | `2026-12-28T12:02:32Z` | **CC BY 4.0** | `raw/copernicus_elevation_samples.json` (`957B921D...C4EB82`) | Verified 10 real Tiruchirappalli terrain heights (`63–264 m AMSL`) |

---

## 2. Probed Authoritative Portals With Access / Export Limitations

| Portal | URL | Observed Result (`2026-12-28`) | Documented Limitation |
|---|---|---|---|
| **DGCA DigitalSky** | `https://digitalsky.dgca.gov.in/` | `SSLCertVerificationError` (expired TLS certificate) | Live Red/Yellow/Green vector polygons unavailable programmatically; substituted with **preliminary statutory VOTR buffers** per Drone Rules 2021 (never claimed as approved airspace). |
| **TNGIS (Tamil Nadu GIS)** | `https://tngis.tn.gov.in/` | `200 OK` (156,774 B landing page) | Interactive web GIS application without unauthenticated bulk GeoJSON download endpoint; geoBoundaries (LGD-sourced) + OSM used instead. |
| **e-RaktKosh (MoHFW)** | `https://eraktkosh.mohfw.gov.in/` | `200 OK` (interactive session/login UI) | Dynamic web portal without static unauthenticated CSV export; OSM geocoded blood banks cross-checked against TNSACS/e-RaktKosh institutional records. |
| **ISRO Bhuvan** | `https://bhuvan.nrsc.gov.in/` | Not scraped programmatically (interactive session/login required for bulk vector/CartoDEM download) | Superseded cleanly by open-access geoBoundaries (LGD) + Copernicus DEM GLO-30 AWS Open Data. |

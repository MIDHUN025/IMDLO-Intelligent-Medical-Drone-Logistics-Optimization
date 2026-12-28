# Tiruchirappalli Geographical Data – Validation & QA Audit (Phase 2.1)

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Validation Date:** 2026-12-28  
**Validation Scripts:** `03_Data_Preprocessing/scripts/process_and_validate_trichy_geography.py` & `tests/test_trichy_geography.py`  
**Machine-Readable Summary:** `02_Datasets/Trichy_Geography/validation/validation_summary.json`  
**QA Overview Map:** `02_Datasets/Trichy_Geography/maps/trichy_geography_overview.png`  

---

## 1. Automated Validation Scorecard

| Validation Check | Target Dataset(s) | Result | Quantitative Evidence |
|---|---|---|---|
| **1. Coordinate Reference Systems (CRS)** | All spatial files | **`PASS`** | Storage strictly in **WGS 84 (`EPSG:4326`)**; all area and distance computations performed in **WGS 84 / UTM Zone 44N (`EPSG:32644`)**. |
| **2. District Boundary Validity & Cross-Check** | `processed/district_boundary.geojson` | **`PASS`** | Valid single `Polygon`; UTM 44N area = **`4,511.28 km²`** vs. OSM Nominatim cross-check **`4,500.90 km²`** (difference **`0.23%`**) and Census 2011 **`4,509.0 km²`**. |
| **3. District Boundary Containment** | `medical_facilities.csv`, `blood_banks.csv`, `candidate_base_locations.csv` | **`PASS`** | **100% containment** (`0` records outside `district_boundary.geojson` across all 306 facilities, 13 blood banks, and 18 candidate bases). |
| **4. Missing Coordinates & Invalid Lat/Lon** | All processed CSVs | **`PASS`** | **0 missing coordinates**; 100% of coordinates lie within `[10.29456° N, 11.40501° N]` and `[78.16565° E, 79.01526° E]`. |
| **5. Duplicate Removal (Documented Rules)** | `medical_facilities.csv`, `blood_banks.csv` | **`PASS`** | **4 duplicates removed** from medical facilities (`310 → 306`); **0 duplicates** in blood banks (`13 → 13`). Every removed pair logged verbatim in `validation/removed_duplicates.csv`. |
| **6. Source Traceability & Licensing** | All processed datasets | **`PASS`** | 100% of rows include `source_name`, direct `source_url`, `verification_status`, and `data_license` (ODbL 1.0 / Govt. Open Data); all raw files SHA-256 archived in `raw/fetch_manifest.json`. |
| **7. Coordinate Verification Honesty** | `medical_facilities.csv`, `blood_banks.csv` | **`PASS`** | Strictly distinguishes `GOV_PORTAL_VERIFIED_OSM_GEOCODED` (`5` NIC-confirmed hospitals), `OSM_GEOCODED_CROSSCHECKED_TNSACS` (`13` blood banks), and `OSM_COMMUNITY_GEOCODED` (`301` facilities). **Zero approximate/OSM coordinates falsely labelled as GPS-surveyed government data.** |
| **8. Population Data Year & Resolution** | `processed/population_data.csv` | **`PASS` (with documented 2011 caveat)** | Official **Census of India 2011** at **Taluk (ADM3)** resolution (`9` taluks, exact district total **`2,722,290`**, Rural `1,384,257`, Urban `1,338,033`). Post-2011 taluk splits documented transparently. |
| **9. Candidate Base Hypothetical Labelling & Airspace Screening** | `processed/candidate_base_locations.csv` | **`PASS`** | All **18 candidates** labelled `hypothetical_status = HYPOTHETICAL_RESEARCH_CANDIDATE`; **0 inside 5 km VOTR Red Zone** (`min distance = 6.55 km`, `max = 55.85 km`); 15 Green, 2 Outer Yellow (8–12 km), 1 Inner Yellow (5–8 km). |
| **10. Airspace Data Limitations** | `metadata/airspace_restrictions.md` | **`DOCUMENTED LIMITATION`** | `digitalsky.dgca.gov.in` failed TLS verification (expired cert); statutory Drone Rules 2021 buffers around VOTR ARP used as preliminary screening only. |

---

## 2. Raw-to-Processed Filtering & Deduplication Audit

### Medical Facilities Filtering Funnel (`osm_trichy_health_facilities.json` → `medical_facilities.csv`)
1. **Raw OSM Overpass elements retrieved:** `469`
2. **Excluded non-healthcare regex false positives** (places/stations containing `chc` substring in `Tiruchchirappalli`, 1 school, 1 place of worship): `-139`
3. **Excluded non-delivery facility (`government hospital mortuary`):** `-1`
4. **Separated into `blood_banks.csv`:** `-13`
5. **Excluded unnamed OSM healthcare objects (no name tag — names NOT invented):** `-6`
6. **Excluded missing coordinates / outside district polygon:** `0`
7. **Pre-deduplication named medical facilities:** `310`
8. **Removed duplicates (logged in `validation/removed_duplicates.csv`):** `-4`
   - Rule (a): Exact normalized name match within `500 m` (`EPSG:32644`) — removed 2 node/way duplicates (`Mahatma Gandhi Memorial Government Hospital` at `39.8 m`; `Aishwarya Clinic` at `26.1 m`).
   - Rule (b): High core-token Jaccard similarity ($\ge 0.80$) within `250 m` — removed 2 co-located PHC/GH compound duplicates (`Manapparai PHC` vs. `Manapparai Government Hospital` at `30.7 m`; `Musiri PHC` vs. `Government Hospital, Musiri` at `18.1 m`).
9. **Final validated medical facilities (`medical_facilities.csv`):** **`306`**

### Official NIC Portal Cross-Check Gap (Honest Record)
- Official Tiruchirappalli NIC portal (`https://tiruchirappalli.nic.in/public-utility-category/hospitals/`) lists **6** major Government Hospitals.
- **5 matched directly in OSM (`GOV_PORTAL_VERIFIED_OSM_GEOCODED`):** Annal Gandhi Memorial (MGMGH) Trichy, GH Lalgudi, GH Manapparai, GH Manachanallur, GH Musiri.
- **1 missing from OSM (`NOT FABRICATED`):** `Government Hospital, Srirangam` did not appear as a tagged OSM hospital node/way in the Overpass extract. Its coordinates were **not** invented; this gap is preserved transparently for manual verification if needed in Phase 5.

---

## 3. Facility & Candidate Distribution Summary

- **Medical Facilities (`n = 306`):**
  - `Government_Medical_College_Hospital`: `2` (MGMGH + K.A.P. Viswanatham Govt Medical College)
  - `Government_Hospital`: `20` (Taluk/Sub-district/Block GHs, Railway Hospital, etc.)
  - `PHC_or_UPHC`: `51` (Rural Block PHCs & Urban PHCs across district)
  - `Private_or_General_Hospital`: `173`
  - `Clinic_or_Health_Centre`: `60`
- **Blood Banks (`n = 13`, all cross-checked with TNSACS / e-RaktKosh):**
  - `Government`: `2` (MGMGH Blood Bank, Govt. HQ Hospital Manapparai Blood Bank)
  - `Government_PSU_or_Railways`: `2` (BHEL Hospital Blood Bank, Southern Railway Hospital Blood Bank)
  - `Private_or_Hospital_Blood_Bank`: `5` (KMC/Kauvery, Apollo, Trichy SRM/Chennai Medical College, Bharath, Friends)
  - `Charitable_or_Trust`: `4` (Child Jesus, CSI Mission, Doctors Blood Bank, Victory Blood Bank)
- **Hypothetical Candidate Drone Bases (`n = 18`, zero optimization performed):**
  - `PRELIMINARY_GREEN_GT12KM`: `15` candidates (spanning Lalgudi, Pullambadi, Manachanallur, Irungalur, Musiri, Thottiyam, Thathaiyangarpet, Thuraiyur, Kannanur/Uppiliyapuram, Manapparai, Vaiyampatti, Puthanatham, Thuvarankurichi, Kulumani, Inamkulathur)
  - `PRELIMINARY_YELLOW_8_12KM_ATC_OR_60M_CEILING`: `2` candidates (`CAND_02` BHEL at `9.16 km`, `CAND_03` Srirangam at `10.41 km`)
  - `PRELIMINARY_YELLOW_5_8KM_ATC_REQUIRED`: `1` candidate (`CAND_01` MGMGH Central Hub at `6.55 km`)

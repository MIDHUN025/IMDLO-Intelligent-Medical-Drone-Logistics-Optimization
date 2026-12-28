# IMDLO – Approved Research Decisions (Phase 1 Final Register: D1–D10)

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Decision Register Updated:** 2026-12-27  
**Phase 1 Governance Status:** **`APPROVED WITH OPEN VERIFICATION DEPENDENCIES`** *(Base paper full-text audit is now `VERIFIED`; Phase 1 is NOT marked fully completed while supporting full-text PDFs and the wider 4-database novelty search remain outstanding. Phase 2 has NOT started.)*

---

## Decision Register Summary (D1–D10)

| ID | Decision Topic | Status | Approved Specification / Governance Constraint |
|---|---|---|---|
| **D1** | **Study Area** | **`APPROVED` (FINAL)** | **Tiruchirappalli district, Tamil Nadu, India.** Real geographical references and real medical facility locations; strictly synthetic medical emergency demand. Cuddalore is NOT the final study area (historical `Scope_Approval.docx` preserved unmodified). |
| **D2** | **Research References** | **`APPROVED`** *(Open supporting PDFs)* | **Zhang et al. (2026)** (*Drones* 10(1):17, DOI `10.3390/drones10010017`, online 28 Dec 2025) is the officially selected and full-text **`VERIFIED`** base paper (`drones-10-00017-v3.pdf`). **W1, D1, W2, U1** are supporting references with individual verification status maintained (`D1` published author order verified as Chagas, Coelho, Laganà & Beraldi, 2025). |
| **D3** | **Integrated Research Contribution** | **`APPROVED WITH CONDITIONS`** | 6-pillar integrated framework: (1) medical urgency-aware rolling scheduling, (2) weather-calibrated drone energy prediction, (3) correlated round-trip battery feasibility, (4) integrated drone base location optimization, (5) bidirectional blood delivery & diagnostic sample return, (6) out-of-sample historical weather replay. **No individual component claimed independently novel**; integrated novelty remains **`PROVISIONAL`** until the wider 4-database literature search completes. |
| **D4** | **Payload Regime & Validation Limits** | **`APPROVED WITH VALIDATION LIMITS`** | Diagnostic samples: **`0.2–0.8 kg`**; insulated blood units: **`0.8–2.5 kg`**. CMU DJI Matrice 100 dataset supports empirical calibration **only up to `500 g` (`0.50 kg`)**. Higher payloads require physics-informed extrapolation, explicit assumption documentation, uncertainty analysis, sensitivity analysis, and strict separation of empirical vs. extrapolated predictions. **Never claim CMU validates `2.5 kg` performance.** |
| **D5** | **Weather Dataset (ERA5)** | **`APPROVED`** | **Two complete calendar years** of ERA5 hourly single-level data: **Year 1** for calibration/planning; **Year 2** for independent out-of-sample weather replay with strict chronological separation (zero data leakage). **7 required variables:** `10m u/v`, `100m u/v`, `2m temperature`, `total precipitation`, `surface pressure`. Mandatory investigation of ERA5 regional wind vs. CMU onboard anemometer measurements. |
| **D6** | **Dependencies & Demand** | **`APPROVED`** | Approved `requirements.txt` additions: `cdsapi>=0.7.7`, `xarray`, `netCDF4`, `geopandas`, `shapely`, `pyproj`, `requests` (`osmnx` and `rasterio` deferred). Synthetic demand baseline **`30–60 req/day`**, including **low, medium, and high** demand scenarios, fixed random seeds, and mandatory `is_synthetic=True` on every record. |
| **D7** | **Placement Baseline Comparisons** | **`APPROVED`** | Include **three placement comparisons**: (1) **Zhang et al. (2026)-inspired placement baseline**, (2) **proposed integrated optimized placement**, and (3) **placement without optimization**. Explicitly distinguish an **adapted implementation** from an exact reproduction of Zhang et al. (2026). |
| **D8** | **Real Geographical Weighting** | **`APPROVED`** | Candidate drone bases remain explicitly hypothetical and MUST be informed by **real geographical & health proxies**: verified medical facility locations, blood-bank locations, population distribution (where available), geographic accessibility, and airspace restrictions. **Never claim synthetic demand hotspots represent real emergency hotspots.** |
| **D9** | **Demand Forecasting** | **`APPROVED`** | **Do NOT implement LSTM demand forecasting.** Use controlled synthetic demand generation because actual historical emergency medical demand records for Tiruchirappalli are unavailable. |
| **D10** | **Case Study Comparison Discipline** | **`APPROVED`** | Clearly distinguish **Guangzhou** (Zhang et al., 2026: megacity, 18.98M pop, 9,415 real commercial pharmaceutical orders, 10–30 kg heavy-lift drones) from **Tiruchirappalli** (Indian district, mixed urban–rural, real facility network + synthetic blood/sample demand, 0.2–2.5 kg payloads). **Never compare raw headline performance numbers directly without accounting for differing experimental conditions.** |

---

## Detailed Governance Specifications

### D1 – Final Study Area (`APPROVED`)
- **Final Active Study Area:** **Tiruchirappalli district, Tamil Nadu, India**.
- Use verified real geographical boundaries, terrain/elevation, road baselines, airspace zones, and verified real healthcare facilities (hospitals, PHCs/CHCs, blood banks).
- All medical emergency delivery requests remain **100% synthetic** (`is_synthetic = True`); zero patient records or PHI.
- Cuddalore is removed from all active specifications; historical `01_Research_Documents/Project_Proposal/Scope_Approval.docx` is preserved verbatim without modification.

### D2 – Research References & Artifact Provenance (`APPROVED` / Open Supporting PDFs)
- **Official Base Paper (`VERIFIED` full text):** Zhang, H., Zou, L., Yang, Y., Ma, J., Xiao, J., & Lin, P. (2026). *Urban Medical Emergency Logistics Drone Base Station Location Selection*. *Drones*, 10(1), 17. MDPI. DOI: `10.3390/drones10010017` (https://doi.org/10.3390/drones10010017). **Online publication date: 28 December 2025; journal volume year: 2026 (cite as 2026).** Archived locally at `01_Research_Documents/Research_Papers/drones-10-00017-v3.pdf` and audited in `01_Research_Documents/Literature_Review/BASE_PAPER_DETAILED_ANALYSIS.md`.
- **Supporting Papers:** W1 (Bahmani et al., 2026), D1 (Chagas, Coelho, Laganà & Beraldi, 2025 — published TRB author order & DOI `10.1016/j.trb.2025.103335` verified), W2 (Cheng, Adulyasak & Rousseau, 2024), and U1 (Shi, Lin, Li & Li, 2022). Individual verification statuses are preserved strictly without fabrication.
- **Verified Relocated Review Artifacts (SHA-256 confirmed, unmodified):**
  - `01_Research_Documents/Literature_Review/Literature_Review.xlsx` (`38D8992A750FEADB2AF38E6D4C25EA9562DD7B509FE97667A1A65B781A5721E5`)
  - `01_Research_Documents/Literature_Review/Research_Gap_Table.xlsx` (`0EAA87EC62A94FC3397E1A8CDB921B47878E1319E6D9D03B7AFDD4F0E5399EF2`)
  - `01_Research_Documents/Literature_Review/IMDLO_Literature_Comparison.pdf` (`378A74AED8B6BC4DE8C93C49C31624FAB871C15AE5419F88453BDAB9CDD9ACBF`)
  - `01_Research_Documents/Project_Proposal/Scope_Approval.docx` (`2B956C76E23B1043121AFA38BBA79C7B47BC2030439609B83611C389FBB97F86`)

### D3 – Six-Pillar Integrated Research Framework (`APPROVED WITH CONDITIONS`)
1. Medical urgency-aware rolling scheduling.
2. Weather-calibrated drone energy prediction.
3. Correlated round-trip battery feasibility.
4. Integrated drone base location optimization.
5. Bidirectional blood delivery and diagnostic sample return.
6. Out-of-sample historical weather replay.
- **Condition:** Never claim any individual pillar is independently novel; keep the integrated contribution **`PROVISIONAL`** until the wider 4-database literature search (Scopus, IEEE Xplore, Web of Science, Google Scholar) is executed and documented.

### D4 – Payload Regime & CMU Empirical Boundary (`APPROVED WITH VALIDATION LIMITS`)
- Diagnostic samples: `0.2–0.8 kg`; insulated blood units: `0.8–2.5 kg`.
- Empirical CMU DJI Matrice 100 calibration limit: **`<= 500 g` (`0.50 kg`)**.
- For payloads `> 0.50 kg`: mandatory physics-informed extrapolation, explicit assumption logging, uncertainty analysis, sensitivity experiments, and strict separation of empirically supported vs. extrapolated metrics in all outputs and text. Never claim CMU validates `2.5 kg` performance.

### D5 – ERA5 Two-Year Weather Split & Cross-Dataset Wind Analysis (`APPROVED`)
- Two full calendar years: **Year 1** (calibration & planning) vs. **Year 2** (independent out-of-sample weather replay) with strict chronological separation (zero leakage).
- 7 variables: `10m_u_component_of_wind`, `10m_v_component_of_wind`, `100m_u_component_of_wind`, `100m_v_component_of_wind`, `2m_temperature`, `total_precipitation`, `surface_pressure`.
- Mandatory Phase 3 investigation of scale, altitude, and measurement differences between ERA5 regional (~31 km) wind estimates and CMU onboard ultrasonic anemometer (~5–10 Hz) wind measurements.

### D6 – Dependencies & Synthetic Demand Governance (`APPROVED`)
- `requirements.txt` updated with `cdsapi>=0.7.7`, `xarray`, `netCDF4`, `geopandas`, `shapely`, `pyproj`, `requests`. `osmnx` and `rasterio` explicitly deferred.
- Synthetic demand: `30–60 requests/day` baseline + `low`, `medium`, and `high` scenarios; deterministic random seeds; `is_synthetic = True` required on every record.

### D7 – Three-Way Placement Baseline Comparisons (`APPROVED`)
Every base-placement evaluation (Phase 5 & Phase 8) must compare:
1. **Zhang et al. (2026)-inspired placement baseline** (multi-objective coverage / response time / cost under static/fixed-range assumptions, adapted cleanly to Tiruchirappalli's real geographical proxies and explicitly documented as an *adapted implementation*, NOT an exact reproduction of Zhang et al.'s Guangzhou LSTM/Sinopharm pipeline).
2. **Proposed integrated optimized placement** (base placement coupled with weather-calibrated correlated round-trip energy feasibility and dynamic rolling dispatch).
3. **Placement without optimization** (ablation baseline using unoptimized/heuristic depot placement such as default major hospital/blood-bank locations).

### D8 – Real Geographical Weighting of Candidate Bases (`APPROVED`)
- Candidate drone bases are strictly hypothetical (`HYPOTHETICAL_CANDIDATE_BASE`) and weighted/screened using **real spatial proxies**: verified hospital/PHC locations, verified blood-bank locations, population distribution (where available), geographic accessibility, and DGCA DigitalSky airspace restrictions.
- Do **not** run KDE/DBSCAN hotspot claims on synthetic demand to pretend synthetic hotspots are real urban emergency hotspots.

### D9 – Exclusion of LSTM Demand Forecasting (`APPROVED`)
- Do **not** implement Zhang et al.'s LSTM demand forecasting module. Because genuine historical emergency dispatch time series for Tiruchirappalli are unavailable, demand is generated via transparent, reproducible synthetic stochastic models (NHPP across low/medium/high scenarios).

### D10 – Contextual Separation: Guangzhou vs. Tiruchirappalli (`APPROVED`)
- Explicitly separate Guangzhou (Zhang et al., 2026) from Tiruchirappalli (IMDLO) across urban morphology, population density, fleet class (10–30 kg heavy-lift vs. 0.2–2.5 kg medical multirotor), cargo mix (commercial pharma orders vs. blood + diagnostic return), and demand data provenance (real 2023 commercial orders vs. synthetic district requests). Never compare raw headline numbers directly without controlling for experimental conditions.

---

## Remaining Open Dependencies & Phase 2 Gate

- **Phase 1 Status:** `APPROVED WITH OPEN VERIFICATION DEPENDENCIES` (NOT marked fully completed).
- **Remaining Blockers for Final Phase 1 Closure / Novelty Claims:**
  1. Local full-text PDF archiving & verification of supporting papers **W1**, **D1** (final published TRB version), **W2**, and **U1**.
  2. Execution of the **wider 4-database systematic literature search** (Scopus, IEEE Xplore, Web of Science, Google Scholar) documented in `RESEARCH_GAP_ANALYSIS.md`.
- **Phase 2 Gate:** Waiting for explicit researcher approval before beginning Phase 2 data downloads.

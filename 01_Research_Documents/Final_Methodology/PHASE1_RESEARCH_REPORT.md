# IMDLO – Final Phase 1 Research Audit & Verification Report

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization (PS 89)  
**Team:** AIML-B, Batch BB-21 — Midhun (Leader), Joe Austin Martin T | **Guide:** Dr. S. Lakshmanaprakash  
**Final Approved Study Area (D1):** **Tiruchirappalli District, Tamil Nadu, India**  
**Phase 1 Status:** **`APPROVED WITH OPEN VERIFICATION DEPENDENCIES`** *(Base paper full-text audit is now `VERIFIED`; Phase 1 is NOT marked fully completed because supporting paper full-text PDFs and the wider 4-database novelty search remain outstanding.)*  
**Date:** 2026-12-27  
**Phase 2 Gate:** **Waiting for explicit researcher approval before beginning Phase 2. Zero datasets downloaded; zero algorithms implemented.**

---

## Evidence Classification Taxonomy

- **`VERIFIED`** – Directly confirmed from inspected full-text PDF (`drones-10-00017-v3.pdf`), official publisher/DOI records, official repository/agency specifications, or SHA-256 verification.
- **`PROVISIONAL`** – Bibliographically confirmed, while internal details rely on abstract/excerpts/working-paper notes or design choices awaiting Phase 2 raw data inspection or wider literature confirmation.
- **`UNVERIFIED`** – Missing local full-text PDF or unextracted Phase 2 raw coordinates/database hits; zero fabricated information.

---

## 1. Base Paper Full-Text Verification (`VERIFIED`)

- **Local File Verified:** `01_Research_Documents/Research_Papers/drones-10-00017-v3.pdf` (36 pages, 5,622,225 bytes, readable, exact match).
- **Bibliographic Record (`VERIFIED`):**
  - **Title:** *Urban Medical Emergency Logistics Drone Base Station Location Selection*
  - **Authors:** Hongbin Zhang, Liang Zou, Yongxia Yang, Jiancong Ma, Jingguang Xiao, and Peiqun Lin
  - **Journal / Publisher:** *Drones* (MDPI, Open Access, CC BY 4.0)
  - **Volume / Issue / Article:** Vol. 10, Issue 1, Article 17
  - **Journal Volume Year (Citation Year):** **2026** (`Drones 2026, 10, 17`)
  - **Online Publication Date:** **28 December 2025** *(distinct from volume year 2026; Received 9 Nov 2025, Revised 25 Dec 2025, Accepted 26 Dec 2025)*
  - **DOI & Official URL:** `10.3390/drones10010017` — https://doi.org/10.3390/drones10010017
- **Detailed Audit Artifact:** `01_Research_Documents/Literature_Review/BASE_PAPER_DETAILED_ANALYSIS.md` (all 22 points, Eqs. 1–39, Tables 1–3 & A1, Figures 1–15).

---

## 2. Detailed Base Paper Methodology Summary (`VERIFIED` from Full Text)

- **Core Problem:** Strategic/tactical multi-period, multi-objective location-allocation of permanent **static base stations** ($B_{\text{static}}$) and pre-approved **dynamic temporary takeoff/landing zones (TZLs)** ($B_{\text{dynamic}}$) for urban hospital emergency logistics in **Guangzhou, China** (7,434.4 km², 18.978M population, 331 hospitals), paired with ground-vehicle fallback (USD 70–150/trip, 1.68 h avg).
- **Data & Spatiotemporal Analytics:** **11,973 raw → 9,415 cleaned** 2023 Guangzhou emergency pharmaceutical orders (Sinopharm distribution data; 42.3% injections, 70.24% $\le 5\text{ kg}$); 2D Gaussian **KDE** + 3D spatiotemporal **DBSCAN** (`Eps_spatial=1000 m`, `Eps_temporal=4 h`, `MinPts=10`); 2-layer stacked **LSTM** (128 units, 7-day input → next-day forecast); 2023 China National Meteorological Administration weather; Chinese UAV airspace rules (Order No. 761).
- **Optimization & Results:** Multi-objective model (coverage, response time, cost) solved via enhanced **NSGA-III** (`pymoo`, binary encoding, SBX 0.9, mutation 0.1, Das–Dennis reference points, dynamic weights $\alpha_0,\beta_0,\gamma_0=[0.4,0.4,0.2]$) with 3 heavy-lift drones (DJI FlyCart100 30 kg, Fengzhou 90 20 kg, Ark 40 10 kg). Achieved **11 static + 1 dynamic stations**, **96.18% drone coverage** (100% total with ground backup), **673.38 s (≈11.2 min)** average response time, USD 2.05M–2.24M system cost.
- **Crucial Verified Modeling Boundaries:**
  - **Energy (Assumption 5 & Eq. 16):** Payload-independent, wind-invariant deterministic endurance (`0.5 × air-range`; authors explicitly list omitted **payload energy consumption** as Limitation #3 on p. 30).
  - **Weather (Eqs. 14, 21–24):** Modeled as a scalar capacity warning index $\tau_t \in [0, 1]$ (logistic wind threshold $w_0 = 8.5\text{ m/s}$, power-law rain), tested on 5 simulated interference levels (coverage drops to 70.57% in extreme weather) — no directional wind energy physics or out-of-sample weather-year replay.
  - **Scope (Sec. 3.1.3, p. 9):** Explicitly strategic infrastructure siting ("where to place infrastructure"), not mission-level rolling scheduling or bidirectional sample return.
  - **Internal Notational Audit (`Derived from Paper`):** Symbol overloading ($\alpha, \beta, \gamma$), unit mismatch in Eq. (16) ($EP^m$ per-km multiplied by time $t_{ij}^m$), and continuous vs. binary $A_t$ (p. 14 vs. Eq. 25) noted so IMDLO's adapted Zhang-inspired baseline avoids them.

---

## 3. Supporting-Paper Audit (`W1`, `D1`, `W2`, `U1`)

- **W1 (`VERIFIED` bibliographics & team full-text notes; local PDF missing):** Bahmani et al. (2026), *TR Part C* 193:105920 (DOI `10.1016/j.trc.2026.105920`). Rural Illinois deterministic multi-modal MILP with forecast-driven linear energy ($R^2 \approx 0.30\text{–}0.58$); no wind uncertainty, no rolling replanning, no unseen-weather replay.
- **D1 (`VERIFIED` published author order & DOI; final published PDF missing — working-paper notes `PROVISIONAL`):** **Chagas, G. O., Coelho, L. C., Laganà, D., & Beraldi, P. (2025)**, *TR Part B* 202:103335 (DOI `10.1016/j.trb.2025.103335`, PII `S0191261525001845`). Published author order resolved across ORCID/RePEc/EconBiz/GERAD. MDP + chance-constrained battery + rolling epoch replanning on 300 synthetic parcel instances; assumed i.i.d. 2% normal speed noise (not real wind), delivery-only, non-medical, fixed depot.
- **W2 (`VERIFIED` bibliographics; content `PROVISIONAL` — no local PDF):** Cheng, Adulyasak & Rousseau (2024), *MSOM* 26:1402–1421 (DOI `10.1287/msom.2022.0339`). Data-driven adaptive DRO with wind clusters in a two-period static-demand parcel schedule focused on lateness.
- **U1 (`VERIFIED` bibliographics; content `PROVISIONAL` — no local PDF):** Shi, Lin, Li & Li (2022), *Computers & Industrial Engineering* 171:108389 (DOI `10.1016/j.cie.2022.108389`). Static offline bi-objective MILP + modified NSGA-II for joint medical drone location-routing with simultaneous pickup and delivery (COVID-19 setting); weather & dynamic replanning not seen.
- **Relocated Original Review Artifacts (`VERIFIED`, SHA-256 intact, unmodified):**
  - `01_Research_Documents/Literature_Review/Literature_Review.xlsx`
  - `01_Research_Documents/Literature_Review/Research_Gap_Table.xlsx`
  - `01_Research_Documents/Literature_Review/IMDLO_Literature_Comparison.pdf`
  - `01_Research_Documents/Project_Proposal/Scope_Approval.docx`

---

## 4. Research Gap Analysis Summary (`PROVISIONAL` Novelty)

- **Individual Pillars (`VERIFIED`):** None of the 6 individual components is independently novel (Zhang 2026 covers multi-objective medical base siting; W1 covers forecast weather medical routing; D1 covers chance-constrained battery + rolling replanning; W2 covers data-driven wind clusters; U1 covers bidirectional medical pickup/delivery + location).
- **Strongest Defensible Provisional Gap (`PROVISIONAL`):** Integrating strategic multi-objective medical base placement (with 3-way baseline comparison) and urgency-aware rolling dispatch for bidirectional blood delivery and diagnostic sample return using **correlated outbound/return ERA5 wind-calibrated round-trip battery reserve probabilities**, validated via **chronologically separated out-of-sample historical weather replay** (Year 1 → Year 2).
- **Wider Literature Search Plan (`UNVERIFIED` — Not Yet Executed):** Structured 4-database protocol covering **Scopus, IEEE Xplore, Web of Science, and Google Scholar** with exact Boolean queries and inclusion/exclusion criteria is documented in `RESEARCH_GAP_ANALYSIS.md` (Section 4). Novelty claims remain strictly **`PROVISIONAL`** until executed.

---

## 5. Approved Project Decisions Summary (`D1–D10`)

Fully recorded in `docs/APPROVED_RESEARCH_DECISIONS.md`:
- **D1 (`APPROVED`):** Final study area = **Tiruchirappalli district, Tamil Nadu, India** (real GIS/facilities + synthetic demand; Cuddalore removed from active specs).
- **D2 (`APPROVED`):** Zhang et al. (2026) official base paper (`VERIFIED` full text); W1, D1, W2, U1 supporting references.
- **D3 (`APPROVED WITH CONDITIONS`):** 6-pillar integrated framework; no standalone novelty claims; integrated novelty `PROVISIONAL`.
- **D4 (`APPROVED WITH VALIDATION LIMITS`):** Diagnostics `0.2–0.8 kg`, blood `0.8–2.5 kg`; CMU M100 empirical calibration strictly `<= 500 g`; physics-informed extrapolation + documented assumptions + uncertainty/sensitivity analysis + separate reporting for `> 500 g` (never claim CMU validates `2.5 kg`).
- **D5 (`APPROVED`):** 2 complete calendar years of ERA5 (Year 1 calibration/planning, Year 2 independent replay, zero leakage); 7 variables (`10m u/v`, `100m u/v`, `2m temperature`, `total precipitation`, `surface pressure`); mandatory ERA5 vs. CMU anemometer wind investigation.
- **D6 (`APPROVED`):** 7 dependencies added to `requirements.txt` (`osmnx` & `rasterio` deferred); synthetic demand `30–60 req/day` baseline + low/medium/high scenarios; fixed seeds; `is_synthetic=True`.
- **D7 (`APPROVED`):** 3 placement baselines: (1) Zhang-inspired adapted baseline, (2) proposed integrated optimized placement, (3) placement without optimization (clearly distinguishing adapted implementation from exact reproduction).
- **D8 (`APPROVED`):** Real geographical weighting for hypothetical candidate bases (verified facilities, blood banks, population, accessibility, airspace); never claim synthetic demand hotspots are real emergency hotspots.
- **D9 (`APPROVED`):** Do NOT implement LSTM demand forecasting; use controlled synthetic demand generation.
- **D10 (`APPROVED`):** Clearly distinguish Guangzhou from Tiruchirappalli; never compare raw headline metrics directly without accounting for experimental differences.

---

## 6. Dataset Specifications Summary

- **CMU DJI Matrice 100 (`VERIFIED` specs & Wh calculability; `PROVISIONAL` raw CSV headers):** 209 flights, CC BY 4.0, direct voltage/current/wind telemetry, hard `500 g` empirical cap (D4).
- **ERA5 Single Levels (`VERIFIED` specs; `APPROVED` D5 config):** CC BY 4.0, $0.25^\circ$ hourly UTC, 2 full calendar years, 7 approved variables, `cdsapi>=0.7.7` PAT authentication.
- **Tiruchirappalli GIS & Health (`VERIFIED` sources; `UNVERIFIED` geocoded coordinates; `APPROVED` D6/D8 candidate screening):** Real boundaries/hospitals/blood banks/DEM/DGCA airspace; strictly hypothetical candidate bases.
- **Synthetic Demand (`APPROVED WITH VALIDATION LIMITS`):** 10 core + 4 provenance/regime columns (`is_synthetic=True`, `payload_calibration_regime`), blood (`0.8–2.5 kg`) + diagnostic return (`0.2–0.8 kg`), low/medium/high scenarios.

---

## 7. Known Research Limitations (`VERIFIED` / `PROVISIONAL`)

1. CMU M100 empirical payload cap (`500 g`) requires physics-informed extrapolation for blood payloads (`0.8–2.5 kg`) — explicitly separated and sensitivity-tested (D4).
2. ERA5 ~31 km resolution misses street-level urban microscale gusts — cross-checked against CMU anemometer measurements (D5).
3. Absence of real historical Tiruchirappalli emergency dispatch logs necessitates controlled synthetic demand and excludes LSTM forecasting (D9).
4. Simulation-only software evaluation without physical drone flights or clinical/regulatory deployment claims.
5. Contextual non-comparability of raw headline numbers between Guangzhou (Zhang et al., 2026) and Tiruchirappalli (D10).

---

## 8. Remaining Research Blockers

| # | Remaining Blocker | Impact | Status |
|---|---|---|---|
| **B1** | Supporting full-text PDFs (`W1`, published `D1`, `W2`, `U1`) not yet archived in `01_Research_Documents/Research_Papers/` | Keeps `W2`/`U1` internals and final published `D1` numbers `PROVISIONAL` | `PROVISIONAL` |
| **B2** | Wider 4-database systematic search (Scopus, IEEE Xplore, Web of Science, Google Scholar) not yet executed | Blocks final manuscript novelty claims and full closure of Phase 1 | `UNVERIFIED` |
| **B3** | Geocoded Tiruchirappalli facility coordinates and raw CMU/ERA5 files not yet extracted | Expected Phase 2 deliverable (intentionally held pending Phase 2 approval) | `UNVERIFIED` |

---

## 9. Phase 2 Readiness Assessment

- **Technical Readiness for Phase 2 Data Collection (`VERIFIED`):** **READY.** Study area (Tiruchirappalli), official base paper full-text audit, 2-year chronological ERA5 configuration (7 variables), CMU dataset verification, authoritative Tamil Nadu/Trichy GIS sources, approved dependencies in `requirements.txt`, and all 10 architectural decisions (D1–D10) are finalized.
- **Academic Readiness for Final Novelty Claims (`PROVISIONAL`):** **NOT YET CLOSED.** Phase 1 remains explicitly at **`APPROVED WITH OPEN VERIFICATION DEPENDENCIES`** until B1 (supporting PDFs) and B2 (4-database search) are completed; these can be resolved in parallel with Phase 2 or prior to Phase 10 manuscript drafting, per researcher preference.
- **Awaiting Researcher Confirmation:** Phase 2 (`02_Datasets/` downloads and Tiruchirappalli GIS/ERA5/CMU collection scripts) will **not** start until you confirm.

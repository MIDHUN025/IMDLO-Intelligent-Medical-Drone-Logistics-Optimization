# IMDLO Development Phase Tracker

This document tracks the progress of the **IMDLO – Intelligent Medical Drone Logistics Optimization** research project.

| Phase | Description | Status | Notes |
|---|---|---|---|
| Phase 1 | Project initialization and research preparation | APPROVED WITH OPEN VERIFICATION DEPENDENCIES | Official base paper **Zhang et al. (2026)** (`drones-10-00017-v3.pdf`, DOI `10.3390/drones10010017`) full-text audited (`VERIFIED`); `D1` published author order verified; Decisions **D1–D10** locked in `docs/APPROVED_RESEARCH_DECISIONS.md`; review artifacts relocated & SHA-256 verified. **Remaining open items (phase not fully closed):** archive full-text PDFs of supporting papers (W1, published D1, W2, U1) and execute the wider 4-database literature search (Scopus, IEEE Xplore, WoS, Google Scholar) before final novelty claims. **Awaiting confirmation before starting Phase 2.** |
| Phase 2 | Geographical and weather data collection | IN PROGRESS (2.1 PARTIALLY COMPLETED; 2.2 + 2.2.1 COMPLETED; 2.3 NOT STARTED) | **Phase 2.1 (Trichy GIS):** `PARTIALLY COMPLETED` (reviewed & approved with documented portal limitations; 15/15 `pytest` passing). **Phase 2.2 (CMU M100):** `COMPLETED` — all 5 original KiltHub files (`DOI 10.1184/R1/12683453.v1`, CC BY 4.0) downloaded & MD5/SHA-256 verified verbatim in `raw/`; 209 flights audited (`195` usable operational `<=500 g`, `4` hover, `9` ancillary, `1` isolated `750 g` outlier) + leak-free Version 1 flight-level split (`train 143 / val 26 / test 26`). **Phase 2.2.1 (CMU Technical Refinement & Audit):** `COMPLETED` — Mauch PL-200 Hall drift & post-flight hysteresis (`+0.040 A` median, `184/184` non-negative) + energy offset sensitivity (`energy_offset_sensitivity.csv`, operational mean `+0.065%`, max `1.07%`); Version 1 split preserved unchanged + Version 2 route-generalization audit (`route_split_audit.csv`, OOD non-`R1` holdout + exploratory LORO-`R6`/`R5`); 3-leg wind kinematics audit proving ambient wind recovery is NOT defensible (`4.70 m/s` median inter-leg error; FT205 retained strictly as relative airflow); inconsistencies resolved (`Hover = 17.038 Wh`, *Scientific Data* 8, `155`); `pytest` passing. **Phase 2.3 (ERA5): NOT STARTED** (awaiting review). |
| Phase 3 | Drone energy prediction | NOT STARTED | Planned: weather-aware battery energy prediction (CMU M100 empirical calibration `<=500 g` + documented physics-informed extrapolation `>500 g` with uncertainty/sensitivity analysis + ERA5 vs. CMU wind investigation). |
| Phase 4 | Medical demand generation | NOT STARTED | Planned: controlled synthetic medical emergency demand (no LSTM per D9; `30–60 req/day` baseline + low/medium/high scenarios; diagnostics `0.2–0.8 kg`, blood `0.8–2.5 kg`; fixed seeds; `is_synthetic=True`). |
| Phase 5 | Drone base optimization | NOT STARTED | Planned: hypothetical drone base selection over Tiruchirappalli informed by real geographical/health proxies & airspace screening (D8), supporting 3-way placement comparison (D7: Zhang-inspired adapted baseline vs. integrated optimized vs. unoptimized). |
| Phase 6 | Dynamic scheduling | NOT STARTED | Planned: medical urgency-aware rolling mission scheduling with correlated round-trip battery reserve feasibility and bidirectional blood/diagnostic sample logistics. |
| Phase 7 | Simulation engine | NOT STARTED | Planned: integrated Tiruchirappalli medical drone logistics simulation with Year 1 calibration and chronologically separated Year 2 out-of-sample weather replay. |
| Phase 8 | Experimental evaluation | NOT STARTED | Planned: unseen-weather replay benchmarking, 3-way placement comparison (D7), payload sensitivity/uncertainty analysis (D4), and context-separated comparison against Guangzhou/Zhang et al. (D10). |
| Phase 9 | Dashboard | NOT STARTED | Planned: React + CesiumJS visualization. |
| Phase 10 | Research paper | NOT STARTED | Planned: manuscript, figures, and references (final novelty claims gated on completing supporting full-text audits and wider 4-database search). |

## Status Legend

- `NOT STARTED` – Work has not officially started/been signed off.
- `IN PROGRESS` – Active development underway.
- `APPROVED WITH OPEN VERIFICATION DEPENDENCIES` – Core Phase 1 specifications, base-paper full-text audit, and decisions (D1–D10) are finalized and technically ready for Phase 2 upon approval, while explicitly tracked secondary literature verification items (supporting full-text PDFs and wider 4-database novelty search) remain open; phase is not marked `COMPLETED`.
- `BLOCKED` – Waiting on external data, dependency, or decision.
- `COMPLETED` – Deliverables verified and accepted with zero open dependencies.

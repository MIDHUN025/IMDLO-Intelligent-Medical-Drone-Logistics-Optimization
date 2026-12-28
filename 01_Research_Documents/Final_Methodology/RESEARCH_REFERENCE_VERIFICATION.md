# IMDLO – Research Reference Verification

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Phase:** Phase 1 – Final Research Audit (`APPROVED WITH OPEN VERIFICATION DEPENDENCIES`)  
**Decision Reference:** `docs/APPROVED_RESEARCH_DECISIONS.md` (Decisions D2, D3, D7, D10)  
**Date Updated:** 2026-12-27  

---

## Evidence Classification Legend

- **`VERIFIED`** – Directly confirmed from full-text PDF inspection in this workspace, official publisher/DOI metadata records, or SHA-256 verification.
- **`PROVISIONAL`** – Bibliographic record confirmed from publisher metadata/DOI, while internal methodology, dataset details, or quantitative results rely on abstract/excerpts or working-paper notes because the local full-text PDF is not yet archived in `01_Research_Documents/Research_Papers/`.
- **`UNVERIFIED`** – Not disclosed in inspected abstracts/excerpts or local PDF unavailable; zero details fabricated.

---

## 1. Local Paper Archive & Relocated Artifact Audit (`VERIFIED`)

| Folder | Files Present | Verification Status |
|---|---|---|
| `01_Research_Documents/Research_Papers/` | `drones-10-00017-v3.pdf` (36 pages, 5,622,225 bytes) — **Official Base Paper Zhang et al. (2026)** | **`VERIFIED`** (Full-text audited) |
| `01_Research_Documents/Research_Papers/` | Supporting paper PDFs (`W1`, `D1`, `W2`, `U1`) | **Not yet archived locally** (`PROVISIONAL` / `UNVERIFIED` full-text gaps noted below) |
| `01_Research_Documents/Literature_Review/` | `BASE_PAPER_DETAILED_ANALYSIS.md`, `Literature_Review.xlsx`, `Research_Gap_Table.xlsx`, `IMDLO_Literature_Comparison.pdf` | **`VERIFIED`** (Original review artifacts SHA-256 verified & unmodified) |
| `01_Research_Documents/Project_Proposal/` | `Scope_Approval.docx` | **`VERIFIED`** (SHA-256 verified; preserved verbatim as historical record) |

### Summary Status of Base Paper and Four Supporting Papers

| Code | Role in IMDLO | Bibliographic Verification | Full-Text Verification | Local PDF |
|---|---|---|---|---|
| **Base (Zhang et al., 2026)** | **Officially Selected Base Paper** | **`VERIFIED`** (PDF + MDPI DOI) | **`VERIFIED`** (All 36 pages audited) | `drones-10-00017-v3.pdf` |
| **W1** (Bahmani et al., 2026) | Supporting Paper | **`VERIFIED`** (Elsevier DOI) | `VERIFIED` (team full-text notes in `Literature_Review.xlsx`); local PDF not archived (`PROVISIONAL` archive gap) | Missing |
| **D1** (Chagas, Coelho, Laganà & Beraldi, 2025) | Supporting Paper | **`VERIFIED`** (Published *TRB* Vol. 202, 103335, DOI `10.1016/j.trb.2025.103335`, author order resolved) | `PROVISIONAL` (team notes used working-paper full text; final published PDF not archived locally) | Missing |
| **W2** (Cheng, Adulyasak & Rousseau, 2024) | Supporting Paper | **`VERIFIED`** (INFORMS MSOM DOI) | **`PROVISIONAL`** (Abstract/excerpts only; full text not archived locally) | Missing |
| **U1** (Shi, Lin, Li & Li, 2022) | Supporting Paper | **`VERIFIED`** (Elsevier DOI) | **`PROVISIONAL`** (Abstract/excerpts only; full text not archived locally) | Missing |

---

## 2. Official Base Paper Full-Text Verification (`VERIFIED`)

*(Complete 22-point extraction with all 39 equations, Tables 1–3 & A1, and Figures 1–15 is archived in `01_Research_Documents/Literature_Review/BASE_PAPER_DETAILED_ANALYSIS.md`.)*

| Field | Verified Record (Directly from `drones-10-00017-v3.pdf`, pp. 1–36) | Status |
|---|---|---|
| **Local Filename** | `01_Research_Documents/Research_Papers/drones-10-00017-v3.pdf` | `VERIFIED` |
| **Full Title** | *Urban Medical Emergency Logistics Drone Base Station Location Selection* | `VERIFIED` |
| **Authors** | Hongbin Zhang, Liang Zou, Yongxia Yang, Jiancong Ma, Jingguang Xiao, and Peiqun Lin | `VERIFIED` |
| **Journal / Publisher** | *Drones*, MDPI (Open Access, CC BY 4.0) | `VERIFIED` |
| **Volume / Issue / Article** | Volume 10, Issue 1, Article 17 (36 pages) | `VERIFIED` |
| **Journal Volume Year (Citation Year)** | **2026** (`Drones 2026, 10, 17` — use `(2026)` in all citations) | `VERIFIED` |
| **Online Publication Date** | **28 December 2025** *(Received: 9 Nov 2025; Revised: 25 Dec 2025; Accepted: 26 Dec 2025; Published: 28 Dec 2025; Copyright © 2025)* | `VERIFIED` |
| **DOI / Official URL** | `10.3390/drones10010017` — https://doi.org/10.3390/drones10010017 | `VERIFIED` |
| **Research Problem** | Strategic/tactical multi-period, multi-objective location-allocation of static permanent hubs and dynamic temporary takeoff/landing zones (TZLs) for urban hospital emergency supply delivery under spatiotemporal demand fluctuations, airspace controls, and weather interference. | `VERIFIED` |
| **Study Area & Dataset** | Guangzhou, China (7,434.4 km², 18.978M pop, 331 hospitals); 11,973 raw → 9,415 cleaned 2023 emergency pharmaceutical orders (Sinopharm distribution data), open GIS, 2023 China National Meteorological Administration weather, Chinese UAV airspace regulations (Order No. 761). | `VERIFIED` |
| **Methodology** | GIS 2D Gaussian KDE + spatiotemporal DBSCAN (`Eps_spatial=1000 m`, `Eps_temporal=4 h`, `MinPts=10`); 2-layer stacked LSTM (128 units) for next-day demand; dual-layer dynamic-static multi-objective model (coverage, response time, cost) solved via enhanced **NSGA-III** (`pymoo`, SBX 0.9, mutation 0.1, Das–Dennis reference points, dynamic weights) + 3 heavy-lift drones (10–30 kg) & ground backup. | `VERIFIED` |
| **Main Findings** | 11 static + 1 dynamic stations; 100% total fulfillment (with ground backup), **96.18% drone coverage**, **673.38 s (≈11.2 min) avg response time** vs. 1.68 h ground vehicles, USD 2.05M–2.24M system cost; severe weather drops coverage to 70.57% (1,382.37 s). | `VERIFIED` |
| **Author-Stated Limitations (Section 6.2, pp. 30–31)** | (1) Single-source commercial 1-year (2023) data; (2) static airspace/weather constraints needing real-time data-driven dynamic risk assessment; (3) macro-level abstraction explicitly omitting **payload energy consumption** and micro-site factors; (4) fixed 3 drone models; (5) Guangzhou contextual specificity (not directly transferable); (6) simulation-only without real deployed validation. | `VERIFIED` |
| **Relevance to IMDLO** | Strategic base-placement anchor (Pillar 4) and Zhang-inspired baseline for Decision D7. IMDLO extends beyond its fixed-range payload-independent energy, static weather capacity factor, and non-dispatch strategic siting. | `VERIFIED` |

---

## 3. Supporting Papers Audit (`W1`, `D1`, `W2`, `U1`)

*(Local full-text PDFs for W1, D1, W2, and U1 are not yet present in `01_Research_Documents/Research_Papers/`. Entries combine verified publisher/DOI metadata with the project's verified team literature review `01_Research_Documents/Literature_Review/Literature_Review.xlsx`. All unavailable details are explicitly marked `PROVISIONAL` or `UNVERIFIED`.)*

### 3.1 Supporting Paper W1 – Bahmani et al. (2026)

| Dimension | Verification Record | Status |
|---|---|---|
| **Full Bibliographic Info** | P. Bahmani, S. Enayati, S. Ansari, S. Gururajan, Z. Wang (2026). *Drone-enhanced last-mile medical delivery in rural areas: A weather-aware optimization approach*. *Transportation Research Part C: Emerging Technologies*, Vol. 193, 105920. DOI: https://doi.org/10.1016/j.trc.2026.105920 | `VERIFIED` |
| **Research Problem** | Last-mile rural medical supply delivery across sparse networks where spatiotemporal wind conditions alter UAV energy consumption and feasibility. | `VERIFIED` |
| **Study Area** | Rural Illinois, USA — Shield Illinois medical sample sites and 6 weather stations over 4 days. | `VERIFIED` |
| **Methodology** | Multi-modal drone–ground vehicle routing, scheduling, transshipment, and battery recharging optimization incorporating forecast-driven departure-time-dependent energy. | `VERIFIED` |
| **Mathematical Model** | Deterministic Mixed-Integer Linear Program (MILP) solved with Gurobi + arc pruning; linear regression fit of energy consumption vs. departure time. | `VERIFIED` (team full-text reading); exact equations `PROVISIONAL` (no local PDF) |
| **Weather Treatment** | Deterministic weather forecasts from 6 local weather stations affecting departure-time energy; no stochastic wind uncertainty or forecast error modeling. | `VERIFIED` |
| **Energy Treatment** | Departure-time-dependent linear energy approximation ($R^2 \approx 0.30\text{–}0.58$ per team full-text review); deterministic (no probabilistic battery reserve constraint). | `VERIFIED` |
| **Demand Treatment** | Real operational Shield Illinois sample sites over 4 days with time windows (static/known in advance for offline planning). | `VERIFIED` |
| **Scheduling / Routing Strategy** | Offline deterministic coordinated car-and-drone routing and scheduling with recharging; no live rolling replanning. | `VERIFIED` |
| **Main Findings** | Drone–ground coordination cut total cost 38–62% beyond optimized ground routing; vs. fixed-range model on one instance, delivery time improved from 8.7 h to 7.7 h; weighted delivery time reduction up to 85% and $\text{CO}_2$ >99%. | `VERIFIED` |
| **Limitations** | Authors: strictly deterministic, no real-time updates, no explicit weather uncertainty. Team reading: weak linear energy fit ($R^2 \approx 0.30\text{–}0.58$); no separate out-of-sample unseen-weather replay reported. | `VERIFIED` |
| **Relevance to IMDLO** | Primary benchmark for forecast-only weather-aware medical drone routing; motivates IMDLO's probabilistic wind-calibrated energy risk, rolling replanning, and unseen-weather Year 2 replay. | `VERIFIED` |

### 3.2 Supporting Paper D1 – Chagas, Coelho, Laganà & Beraldi (2025)

> **Published Author-Order & DOI Verification Note (`VERIFIED`):** Cross-verification across **ORCID, RePEc, EconBiz, and GERAD** confirms the published *Transportation Research Part B: Methodological* (Vol. 202, December 2025, Article 103335, PII `S0191261525001845`, DOI `10.1016/j.trb.2025.103335`) author order is: **Guilherme O. Chagas, Leandro C. Coelho, Demetrio Laganà, and Patrizia Beraldi**. *(Earlier notes in `Literature_Review.xlsx` listed P. Beraldi alphabetically first from a working-paper citation; IMDLO cites the published TRB order.)*

| Dimension | Verification Record | Status |
|---|---|---|
| **Full Bibliographic Info** | G. O. Chagas, L. C. Coelho, D. Laganà, P. Beraldi (2025). *A dynamic drone routing problem with uncertain demand and energy consumption*. *Transportation Research Part B: Methodological*, Vol. 202, 103335 (December 2025). DOI: https://doi.org/10.1016/j.trb.2025.103335 (ScienceDirect PII: `S0191261525001845`). Code/instances: `github.com/Pigzaum/DRPUDEC`. | `VERIFIED` |
| **Research Problem** | Same-day dynamic drone routing with an identical fleet when requests arrive stochastically during the day and trip energy consumption is uncertain due to payload and weather fluctuations. | `VERIFIED` |
| **Study Area** | Abstract/synthetic urban service region — 300 benchmark instances adapted from Ulmer & Thomas (2018) (not a real medical district). | `VERIFIED` |
| **Methodology** | Dynamic decision-making under uncertainty via Markov Decision Process (MDP) and Approximate Dynamic Programming (ADP) / Cost Function Approximation (CFA). | `VERIFIED` |
| **Mathematical Model** | MDP with **energy chance constraints** ensuring high-probability safe trip completion; CFA solved via set-packing and assignment integer models at fixed decision epochs. | `VERIFIED` (publisher abstract + working-paper review); final published equations `PROVISIONAL` |
| **Weather Treatment** | Weather invoked conceptually as a source of energy uncertainty; in the working-paper version audited by the team, speed noise was modeled as assumed **independent Normal noise (2% SD)** rather than real historical wind data. | `PROVISIONAL` (confirm final TRB PDF vs. working paper) |
| **Energy Treatment** | Stochastic trip energy governed by **chance constraints** protecting battery safety; outbound/return leg wind correlation not tied to real directional weather in working paper. | `VERIFIED` (chance constraints); independence assumption `PROVISIONAL` (working paper) |
| **Demand Treatment** | Stochastic dynamic customer arrivals during the operating day with deadlines (parcel delivery only; no medical urgency classes, no pickup/sample return). | `VERIFIED` |
| **Scheduling / Routing Strategy** | Rolling fixed-epoch replanning (e.g., 20-min epochs) with CFA policy reserving depot capacity for future dynamic arrivals. | `VERIFIED` |
| **Main Findings** | Outperforms myopic policies and PFA benchmarks across 300 instances; in team working-paper notes (400 requests, 20-min epochs): 22% lower cost and 65% lower lateness vs. myopic policy. | `VERIFIED` (qualitative); exact numbers `PROVISIONAL` (confirm in final TRB PDF) |
| **Limitations** | Assumed synthetic i.i.d. 2% normal speed noise rather than real historical wind; no correlated outbound/return wind; commercial parcel setting (no clinical urgency tiers, no bidirectional sample return); fixed single depot; no out-of-sample unseen-weather replay. | `PROVISIONAL` (working-paper reading) |
| **Relevance to IMDLO** | Closest methodological anchor for rolling-horizon dynamic dispatching and chance-constrained battery feasibility; IMDLO extends D1 to real ERA5 regional wind calibration, correlated round-trip legs, clinical urgency tiers, bidirectional blood/sample missions, optimized multi-base placement, and unseen-weather replay. | `VERIFIED` |

### 3.3 Supporting Paper W2 – Cheng, Adulyasak & Rousseau (2024)

| Dimension | Verification Record | Status |
|---|---|---|
| **Full Bibliographic Info** | C. Cheng, Y. Adulyasak, L.-M. Rousseau (2024). *Robust Drone Delivery with Weather Information*. *Manufacturing & Service Operations Management (MSOM)*, Vol. 26, pp. 1402–1421. DOI: https://doi.org/10.1287/msom.2022.0339 (Preprint: `optimization-online.org/wp-content/uploads/2024/04/Drone.pdf`). | `VERIFIED` |
| **Research Problem** | Managing drone delivery lateness caused by uncertain wind conditions using updated weather observations. | `VERIFIED` |
| **Study Area** | Wind observation data (exact geographic region and instance scale not in inspected excerpts). | `UNVERIFIED` |
| **Methodology** | Data-driven adaptive Distributionally Robust Optimization (DRO) using empirical wind clusters within a two-period schedule adapting to updated weather observations. | `PROVISIONAL` (abstract/excerpts) |
| **Mathematical Model** | Two-stage/two-period adaptive DRO formulation (exact equations and solver details not in inspected excerpts). | `UNVERIFIED` |
| **Weather Treatment** | Empirical wind observation data grouped into wind clusters; uncertainty explicitly modeled. | `PROVISIONAL` |
| **Energy Treatment** | Not detailed in inspected excerpts; focus is reported as service lateness rather than probabilistic round-trip battery reserve violations. | `UNVERIFIED` |
| **Demand Treatment** | Deliveries known in advance (static demand; commercial parcel context, non-medical). | `PROVISIONAL` |
| **Scheduling / Routing Strategy** | Two-period adaptive schedule (not continuous multi-epoch rolling replanning for arriving emergencies). | `PROVISIONAL` |
| **Main Findings** | Reduces service lateness under wind uncertainty (exact numerical gain requires full-text PDF). | `PROVISIONAL` |
| **Limitations** | Static advance demand; two-period rather than rolling dynamic dispatch; lateness focus rather than battery reserve violation probability; non-medical. | `PROVISIONAL` |
| **Relevance to IMDLO** | Establishes data-driven wind modeling for drone delivery; proves wind-uncertainty scheduling alone is not novel and highlights why IMDLO targets live medical requests, correlated round-trip battery risk, and unseen-weather replay. | `VERIFIED` |

### 3.4 Supporting Paper U1 – Shi, Lin, Li & Li (2022)

| Dimension | Verification Record | Status |
|---|---|---|
| **Full Bibliographic Info** | Y. Shi, Y. Lin, B. Li, R. Y. M. Li (2022). *A bi-objective optimization model for the medical supplies' simultaneous pickup and delivery with drones*. *Computers & Industrial Engineering*, Vol. 171, 108389 (July 2022). DOI: https://doi.org/10.1016/j.cie.2022.108389 | `VERIFIED` |
| **Research Problem** | Prompt, safe simultaneous distribution of medical supplies and pickup of test samples/items during public health emergencies (COVID-19) via multi-trip drones. | `VERIFIED` |
| **Study Area** | COVID-19 emergency medical logistics case study (exact geographic region and real vs. synthetic provenance require full-text inspection). | `UNVERIFIED` |
| **Methodology** | Joint multi-trip drone location-routing model with simultaneous pickup and delivery, solved via a modified NSGA-II with double-layer encoding. | `VERIFIED` (publisher abstract) |
| **Mathematical Model** | Bi-objective Mixed-Integer Linear Programming (MILP) location-routing model (exact objective formulas and constraints require full-text PDF). | `PROVISIONAL` |
| **Weather Treatment** | Wind/weather uncertainty not seen in inspected excerpts. | `UNVERIFIED` |
| **Energy Treatment** | Battery/energy modeling details not seen in inspected excerpts. | `UNVERIFIED` |
| **Demand Treatment** | Medical supply delivery and sample pickup with time needs; planned statically in advance. | `PROVISIONAL` |
| **Scheduling / Routing Strategy** | Offline static multi-trip location-routing (no rolling live rescheduling). | `PROVISIONAL` |
| **Main Findings** | Produces Pareto fronts balancing two operational objectives for joint medical location and simultaneous pickup/delivery (exact numerical metrics require full-text PDF). | `PROVISIONAL` |
| **Limitations** | Offline static planning; wind uncertainty, probabilistic battery feasibility, dynamic replanning, and unseen-weather replay not seen. | `PROVISIONAL` |
| **Relevance to IMDLO** | Confirms that joint drone location and bidirectional medical pickup/delivery are established features (not standalone novelty); IMDLO extends U1 by embedding bidirectional blood/sample flows inside a rolling, weather-calibrated probabilistic risk dispatcher. | `VERIFIED` |

---

## 4. Complete Reference List (With DOIs & Official Publisher URLs)

### Official Base Paper
- **[Base] Zhang, H., Zou, L., Yang, Y., Ma, J., Xiao, J., & Lin, P. (2026).** Urban Medical Emergency Logistics Drone Base Station Location Selection. *Drones*, 10(1), 17. MDPI. *(Published online 28 December 2025; journal volume year 2026.)* DOI: `10.3390/drones10010017`. Official URL: https://doi.org/10.3390/drones10010017

### Supporting Papers
- **[W1] Bahmani, P., Enayati, S., Ansari, S., Gururajan, S., & Wang, Z. (2026).** Drone-enhanced last-mile medical delivery in rural areas: A weather-aware optimization approach. *Transportation Research Part C: Emerging Technologies*, 193, 105920. DOI: `10.1016/j.trc.2026.105920`. Official URL: https://doi.org/10.1016/j.trc.2026.105920
- **[D1] Chagas, G. O., Coelho, L. C., Laganà, D., & Beraldi, P. (2025).** A dynamic drone routing problem with uncertain demand and energy consumption. *Transportation Research Part B: Methodological*, 202, 103335. DOI: `10.1016/j.trb.2025.103335`. Official URL: https://doi.org/10.1016/j.trb.2025.103335 *(ScienceDirect: https://www.sciencedirect.com/science/article/pii/S0191261525001845)*
- **[W2] Cheng, C., Adulyasak, Y., & Rousseau, L.-M. (2024).** Robust Drone Delivery with Weather Information. *Manufacturing & Service Operations Management*, 26, 1402–1421. DOI: `10.1287/msom.2022.0339`. Official URL: https://doi.org/10.1287/msom.2022.0339
- **[U1] Shi, Y., Lin, Y., Li, B., & Li, R. Y. M. (2022).** A bi-objective optimization model for the medical supplies' simultaneous pickup and delivery with drones. *Computers & Industrial Engineering*, 171, 108389. DOI: `10.1016/j.cie.2022.108389`. Official URL: https://doi.org/10.1016/j.cie.2022.108389

### Primary Dataset Descriptor Reference
- **[B2] Rodrigues, T. A., Patrikar, J., Choudhry, A., et al. (2021).** In-flight positional and energy use data set of a DJI Matrice 100 quadcopter for small package delivery. *Scientific Data*, 8, 155. DOI: `10.1038/s41597-021-00930-x`. Official URL: https://doi.org/10.1038/s41597-021-00930-x *(Dataset Repository: https://doi.org/10.1184/R1/12683453)*

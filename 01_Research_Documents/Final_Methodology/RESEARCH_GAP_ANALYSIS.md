# IMDLO – Research Gap Analysis & Wider Literature Search Plan

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Phase:** Phase 1 – Final Research Audit (`APPROVED WITH OPEN VERIFICATION DEPENDENCIES`)  
**Decision Reference:** `docs/APPROVED_RESEARCH_DECISIONS.md` (Decisions D2, D3, D7, D10)  
**Evidence Base:**
- Full-text audit of official base paper **Zhang et al. (2026)** (`01_Research_Documents/Research_Papers/drones-10-00017-v3.pdf`, 36 pages — **`VERIFIED`**)
- Project 30-paper review (`01_Research_Documents/Literature_Review/Literature_Review.xlsx`, `IMDLO_Literature_Comparison.pdf`, `Research_Gap_Table.xlsx`)
- Official publisher/DOI verification of **W1, D1, W2, U1, B2**

**Date Updated:** 2026-12-27  
**Novelty Claim Status:** **`PROVISIONAL`** *(No individual component is claimed independently novel; integrated novelty remains provisional until supporting full-text PDFs and the wider 4-database literature search in Section 5 are completed.)*

---

## 1. Comparison Matrix: Base Paper & Supporting Papers vs. IMDLO Contributions

### Standardized Cell Labels (Strict Epistemic Discipline)
- **`Addressed`** – Explicitly formulated and evaluated in inspected full text or verified record.
- **`Partially addressed`** – Treated via simplifying assumptions (deterministic, fixed range, scalar index, non-medical, two-period, or independent noise).
- **`Not addressed in inspected text`** – Confirmed absent from the full text inspected (Zhang et al. 2026, W1, D1 working paper) or not present in inspected excerpts; *does not prove absence in uninspected sections of W2/U1*.
- **`Unverified`** – Source full text not yet inspected locally; cannot determine whether addressed.

| Proposed IMDLO Contribution (Decision D3) | **Base: Zhang et al. (2026)** *(Full text `VERIFIED`)* | **W1: Bahmani et al. (2026)** *(Team full text `VERIFIED`)* | **D1: Chagas et al. (2025)** *(Working-paper full text `PROVISIONAL`)* | **W2: Cheng et al. (2024)** *(Abstract/excerpts `PROVISIONAL`)* | **U1: Shi et al. (2022)** *(Abstract/excerpts `PROVISIONAL`)* |
|---|---|---|---|---|---|
| **1. Medical urgency-aware rolling scheduling** | **Partially addressed** — 2 urgency tiers ($P_i \in \{1,2\}$) & $T_{\max}$ in static/dynamic siting; *mission-level rolling dispatch not addressed in inspected text* (Sec. 3.1.3, p. 9). | **Partially addressed** — Rural medical delivery with time windows, but static offline MILP (no live rolling rescheduling). | **Partially addressed** — Rolling fixed-epoch MDP replanning with deadline urgency, but commercial parcels (non-medical). | **Partially addressed** — Two-period weather adaptation only; static advance demand; parcel lateness (urgency `Unverified`). | **Partially addressed** — COVID-19 medical time needs, but static offline planning (rolling dispatch `Not addressed in inspected text`). |
| **2. Weather-calibrated drone energy prediction** | **Not addressed in inspected text** — Weather modeled as scalar capacity warning $\tau_t$ (Eqs. 22–24); energy is payload-independent & weather-invariant (Assumption 5, Eq. 16, Sec. 6.2 #3). | **Partially addressed** — Deterministic forecast-driven linear energy fit ($R^2 \approx 0.30\text{–}0.58$); no wind-uncertainty calibration. | **Partially addressed** — Uncertain energy modeled via assumed i.i.d. 2% normal speed noise rather than real weather calibration (working paper). | **Partially addressed** — Data-driven empirical wind clusters for lateness; physical battery energy model `Unverified`. | **Unverified** — Weather & energy physics not described in inspected excerpts. |
| **3. Correlated round-trip battery feasibility (reserve probability)** | **Not addressed in inspected text** — Fixed deterministic endurance constraint ($2 \cdot EP^m \cdot t_{ij}^m \le E_{\max}^m$, Eq. 16; `0.5 × air-range`); no probabilistic reserve or wind correlation. | **Not addressed in inspected text** — Deterministic forecast energy; no probabilistic battery reserve chance constraint. | **Partially addressed** — Probabilistic chance-constrained battery feasibility **Addressed**, but leg noise assumed independent (no correlated directional wind). | **Unverified** — Focus reported on service lateness rather than battery reserve probability. | **Unverified** — Probabilistic battery feasibility not seen in inspected excerpts. |
| **4. Integrated drone base location optimization + dynamic scheduling** | **Partially addressed** — Multi-objective dynamic-static **base location Addressed** (core contribution), but explicitly separated from operational mission routing/scheduling (Sec. 3.1.3, p. 9). | **Not addressed in inspected text** — Fixed/given operational sites; static offline routing. | **Not addressed in inspected text** — Fixed single depot; dynamic routing only. | **Unverified** — Facility siting not seen in inspected excerpts. | **Partially addressed** — Joint location-routing **Addressed**, but purely static offline planning (no dynamic scheduling). |
| **5. Bidirectional blood delivery and diagnostic sample return** | **Not addressed in inspected text** — One-way inter-facility pharmaceutical delivery (warehouses/hubs → hospitals, Sec. 4.2, pp. 18–19); no sample-return reverse logistics. | **Partially addressed** — Rural sample collection/delivery (pickup to destination) in Illinois case; not mixed urgent blood outbound + diagnostic return. | **Not addressed in inspected text** — Delivery-only parcel trips; no reverse pickup/return. | **Unverified** — Delivery-only parcel focus in excerpts. | **Addressed** — Simultaneous medical supply delivery and pickup (COVID-19 setting), though static and weather-unaware. |
| **6. Out-of-sample historical weather replay** | **Not addressed in inspected text** — Robustness tested on 5 simulated interference levels (Sec. 5.4, p. 26) using 1-year (2023) data only; no separate unseen-weather-year replay. | **Not addressed in inspected text** — Evaluated on 4 historical Illinois days; no separate train-period → unseen-weather-period replay reported. | **Not addressed in inspected text** — Synthetic 300 benchmark instances; no historical weather replay. | **Unverified** — Empirical wind observations used, but unseen-weather battery-reserve replay not seen. | **Unverified** — No weather replay seen in inspected excerpts. |

---

## 2. Four-Way Literature Separation (Strict Attribution)

### 2.1 What the Official Base Paper (Zhang et al., 2026) Already Does (`VERIFIED` from Full Text)
- Multi-objective medical emergency drone base station siting balancing **coverage, response time, and cost** via **enhanced NSGA-III** (`pymoo`).
- Spatiotemporal hotspot detection (**2D Gaussian KDE** + **3D spatiotemporal DBSCAN**) and **2-layer LSTM** next-day demand forecasting on real 2023 Guangzhou pharmaceutical orders.
- **Dynamic-static collaborative siting** combining permanent hubs ($B_{\text{static}}$) with pre-approved temporary takeoff/landing zones ($B_{\text{dynamic}}$, TZLs) and ground-vehicle backup.
- Multi-model heavy-lift drone assignment (10–30 kg) with GIS airspace restrictions (no-fly + warning zones) and a scalar weather warning capacity factor ($\tau_t$) tested under 5 simulated interference levels.
- **Implication:** IMDLO **cannot** claim standalone novelty for multi-objective medical base siting, hotspot siting, airspace filtering, or scalar weather-constrained siting.

### 2.2 What Supporting Papers (`W1`, `D1`, `W2`, `U1` + Corpus) Already Do
- **W1 (Bahmani et al., 2026):** Forecast-driven weather-aware deterministic MILP for rural medical drone–ground routing (`VERIFIED`).
- **D1 (Chagas et al., 2025):** MDP + approximate dynamic programming with **chance-constrained battery feasibility** and **rolling fixed-epoch replanning** (`VERIFIED` / `PROVISIONAL`).
- **W2 (Cheng et al., 2024):** Data-driven adaptive DRO with empirical wind clusters for two-period drone scheduling (`PROVISIONAL`).
- **U1 (Shi et al., 2022):** Joint multi-trip medical drone location-routing with **simultaneous pickup and delivery** (`PROVISIONAL`).
- **Additional corpus (`Literature_Review.xlsx`):** Clinical priority-weighted routing with hard deadlines (`U5`, Ahmed et al., 2026), medical platform location (`M5`, Gentili et al., 2022), empirical M100 flight energy data & regime modeling (`B2/B3`, Rodrigues et al., 2021, 2022), and deep CVaR energy risk without routing (`B4`, Choudhry et al., 2021).
- **Implication:** **None of IMDLO's six individual components is independently novel (`VERIFIED`).**

### 2.3 What IMDLO Proposes to Extend (Six Specific Architectural Extensions)
1. **Correlated Outbound & Return Wind Conditions:** Projecting regional directional ERA5 wind vectors (`10m` & `100m u/v`) onto both outbound ($\theta$) and return ($\theta + \pi$) flight legs from the same weather realization, rather than assuming independent leg noise (D1) or wind-invariant range (Zhang et al.).
2. **Weather-Calibrated Round-Trip Battery Reserve Probability:** Coupling empirical CMU M100 flight energy calibration ($\le 500\text{ g}$) and documented physics-informed extrapolation ($> 500\text{ g}$ to $2.5\text{ kg}$, Decision D4) with Year 1 ERA5 historical wind distributions to evaluate whole-round-trip reserve safety probabilities (addressing Zhang et al.'s explicit Section 6.2 limitation on omitted payload energy consumption and static weather constraints).
3. **Medical Urgency-Aware Rolling Scheduling:** Embedding 4 clinical urgency tiers and hard/soft SLA deadlines inside a continuous rolling dispatcher (extending D1's parcel MDP to medical urgency and extending Zhang et al.'s strategic siting to operational dispatch).
4. **Integrated Base Placement + Operational Scheduling (with 3-Way Baseline Comparison — Decision D7):** Coupling strategic hypothetical base siting over Tiruchirappalli district (weighted by real facilities, blood banks, population, accessibility, and DGCA airspace — Decision D8) with operational rolling dispatch, quantified via a 3-way ablation: (i) Zhang-inspired placement baseline, (ii) integrated optimized placement, and (iii) placement without optimization.
5. **Bidirectional Blood Delivery + Diagnostic Sample Return:** Handling mixed outbound emergency blood transport (`0.8–2.5 kg`) and reverse-logistics rural PHC diagnostic sample returns (`0.2–0.8 kg`) with distinct clinical deadlines inside the same dynamic weather-risk dispatcher (extending static U1).
6. **Chronologically Separated Out-of-Sample Historical Weather Replay (Decision D5):** Calibrating/planning strictly on **Year 1** ERA5 weather and replaying operational dispatch plans on held-out **Year 2** unseen historical weather days to empirically measure observed vs. target battery reserve-violation rates, on-time urgency compliance, and safety overhead.

### 2.4 What Still Requires Literature Verification
1. Full-text PDF audits of **W1, D1 (final published TRB version), W2, and U1** archived locally in `01_Research_Documents/Research_Papers/`.
2. Execution of the **wider 4-database systematic search** (Section 5) including recent 2025–2026 articles and any work citing Zhang et al. (2026), W1, or D1.

---

## 3. Identification of the Strongest Defensible Research Gap (`PROVISIONAL`)

Within the audited base paper and 30-paper review corpus, the **strongest defensible (provisional) research gap** is:

> **Provisional Integrated Research Gap:**  
> *No inspected study integrates strategic multi-objective medical drone base placement with an urgency-aware rolling operational dispatcher for bidirectional blood delivery and diagnostic sample return where **correlated outbound/return round-trip battery reserve probabilities** are calibrated from empirical flight telemetry plus regional historical wind data (ERA5) and rigorously validated through **chronologically separated out-of-sample historical weather replay** measuring observed vs. target reserve-violation rates.*

Among the six focal dimensions, **#6 (Out-of-sample historical weather replay testing empirical reserve violations)** and **#1+#2 (Correlated outbound/return directional wind + real-wind-calibrated round-trip battery reserve probability)** represent the sharpest gaps relative to Zhang et al. (2026), W1, D1, W2, and U1. **This remains strictly `PROVISIONAL` until Section 5 searches are executed.**

---

## 4. Wider Systematic Literature Search Plan (`UNVERIFIED` — Not Yet Executed)

> **Integrity Notice:** The searches specified below have **NOT yet been executed**. IMDLO must **not** claim comprehensive literature novelty verification until this protocol is run, logged, and screened.

### 4.1 Target Bibliographic Databases (4 Databases)
1. **Scopus** (broad peer-reviewed engineering, transportation, and healthcare logistics indexing)
2. **IEEE Xplore** (UAV control, intelligent transportation systems, aerospace/energy modeling)
3. **Web of Science (Core Collection)** (OR/MS, transportation research, operations management)
4. **Google Scholar** (recent 2025–2026 publications, early-access articles, and forward citation tracking of Zhang et al. 2026, W1, and D1)

### 4.2 Planned Boolean Search Strings

| Query ID | Target Gap Focus | Exact Boolean Search String |
|---|---|---|
| **Q-S1** | Chance-constrained / probabilistic battery + wind + dynamic medical drone | `("drone" OR "UAV" OR "unmanned aerial") AND ("medical" OR "blood" OR "healthcare" OR "emergency") AND ("wind" OR "weather") AND ("battery" OR "energy") AND ("chance-constrained" OR "probabilistic" OR "stochastic" OR "risk") AND ("dynamic" OR "rolling" OR "replanning")` |
| **Q-S2** | Out-of-sample / unseen historical weather replay in UAV routing | `("drone" OR "UAV") AND ("routing" OR "scheduling" OR "dispatch") AND ("wind" OR "weather" OR "ERA5") AND ("out-of-sample" OR "unseen weather" OR "replay" OR "chronological")` |
| **Q-S3** | Correlated round-trip wind + battery reserve probability | `("drone" OR "UAV") AND ("round-trip" OR "round trip" OR "return leg" OR "headwind") AND ("correlated" OR "correlation") AND ("battery" OR "reserve" OR "energy") AND ("probability" OR "reliability")` |
| **Q-S4** | Integrated base location + dynamic scheduling + weather/bidirectional medical | `("drone" OR "UAV") AND ("base station" OR "vertiport" OR "depot location" OR "facility location") AND ("dynamic scheduling" OR "rolling horizon" OR "dispatch") AND ("medical" OR "blood" OR "sample") AND ("weather" OR "wind")` |
| **Q-S5** | Forward/backward citation snowballing | Forward citation check on `10.3390/drones10010017` (Zhang 2026), `10.1016/j.trc.2026.105920` (W1), `10.1016/j.trb.2025.103335` (D1), and `10.1016/j.cie.2022.108389` (U1). |

### 4.3 Inclusion and Exclusion Criteria
- **Time Window:** `2018–2026` (capturing modern UAV logistics optimization and recent 2025–2026 literature; earlier foundational VRP papers handled via snowballing).
- **Language & Venue:** English-language peer-reviewed journal articles and flagship conference proceedings (plus arXiv/SSRN preprints flagged explicitly as `PROVISIONAL`).
- **Inclusion Criteria:** Studies addressing at least two of: (a) medical/emergency UAV logistics (blood, pharmaceuticals, diagnostic specimens), (b) weather/wind-aware UAV energy modeling or battery risk, (c) dynamic/rolling drone scheduling or location-routing, (d) empirical/historical weather validation.
- **Exclusion Criteria:** Purely hardware/aerodynamics/flight-controller PID studies without logistics optimization; purely cellular/communication UAV base-station papers (5G/IoT relay); non-English texts without verified translation; unreviewed blogs/whitepapers.
- **Documentation Output:** Record search date, database hit counts, deduplicated count, title/abstract screening decisions, and full-text exclusions in a PRISMA-style log inside `01_Research_Documents/Literature_Review/`.

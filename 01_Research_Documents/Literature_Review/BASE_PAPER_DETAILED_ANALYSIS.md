# IMDLO – Base Paper Detailed Full-Text Analysis

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Audited Document:** `01_Research_Documents/Research_Papers/drones-10-00017-v3.pdf` (36 pages, 5,622,225 bytes)  
**Audit Basis:** Direct full-text inspection of all 36 pages (Sections 1–6, Equations 1–39, Tables 1–3 & A1, Figures 1–15, References 1–78)  
**Audit Date:** 2026-12-27  
**Overall Verification Status:** **`VERIFIED`** (Full-text audit completed)

---

## Epistemic Provenance & Evidence Tags

Every statement in this audit distinguishes its provenance and evidence status:
- **`[Directly Stated]`** – Explicitly written, tabulated, or formulated in `drones-10-00017-v3.pdf` (with page/section/equation citation).
- **`[Derived from Paper]`** – Logical or mathematical consequence directly inferred from inspected equations, tables, or parameters in the PDF (including internal notational inconsistencies).
- **`[IMDLO Interpretation]`** – Analytical comparison or design implication for IMDLO; not an author claim.
- Evidence levels: **`VERIFIED`** (directly confirmed in PDF), **`PROVISIONAL`** (requires external verification or design confirmation), **`UNVERIFIED`** (not disclosed in the paper).

---

## Part A – Bibliographic & File Verification (`VERIFIED`)

| Field | Verified Record from PDF (`drones-10-00017-v3.pdf`, p. 1) | Status |
|---|---|---|
| **Local Filename** | `01_Research_Documents/Research_Papers/drones-10-00017-v3.pdf` (36 pages, 5,622,225 bytes, readable, uncorrupted) | `VERIFIED` |
| **Title** | *Urban Medical Emergency Logistics Drone Base Station Location Selection* | `VERIFIED` |
| **Authors** | Hongbin Zhang$^{1,2}$, Liang Zou$^3$, Yongxia Yang$^4$, Jiancong Ma$^5$, Jingguang Xiao$^6$, and Peiqun Lin$^{1,2,*}$ | `VERIFIED` |
| **Affiliations** | $^1$School of Civil Engineering and Transportation, South China University of Technology (Guangzhou); $^2$China-Singapore International Joint Research Institute (Guangzhou); $^3$College of Civil and Transportation Engineering, Shenzhen University; $^4$Qianjin Street Community Hospital (Guangzhou); $^5$Sinopharm Group Pharmaceutical Logistics Co., Ltd. (Shanghai); $^6$School of Architecture, South China University of Technology | `VERIFIED` |
| **Journal** | *Drones* (MDPI, Basel, Switzerland; open access, CC BY 4.0) | `VERIFIED` |
| **Volume / Issue / Article** | Volume 10, Issue 1, Article 17 | `VERIFIED` |
| **Journal Volume Year (Citation Year)** | **2026** (`Drones 2026, 10, 17`) | `VERIFIED` |
| **Online Publication Date** | **28 December 2025** *(Received: 9 Nov 2025; Revised: 25 Dec 2025; Accepted: 26 Dec 2025; Published: 28 Dec 2025; Copyright © 2025 by the authors)* | `VERIFIED` |
| **DOI / Official URL** | `10.3390/drones10010017` — https://doi.org/10.3390/drones10010017 | `VERIFIED` |
| **Academic Editor** | Mumtaz Karatas | `VERIFIED` |
| **Funding** | National Natural Science Foundation of China (NO. 52072130); Guangdong Provincial Scientific and Technological Program (NO. 2023A1111120018) (p. 32) | `VERIFIED` |

---

## Part B – Complete 22-Point Full-Text Extraction

### 1. Research Problem `[Directly Stated]` (`VERIFIED`)
- **Academic phrasing (pp. 1–3, 8):** Strategic and tactical **multi-period, multi-objective facility location-allocation under uncertainty** for urban medical emergency logistics drone base stations in densely populated, traffic-congested megacities. Existing static location models ignore spatiotemporal demand heterogeneity, oversimplify multidimensional environmental constraints (weather and urban airspace restrictions), rely predominantly on single-model drones, and optimize single objectives rather than balancing coverage, response time, and budget.
- **Plain language:** Ground ambulances and delivery vans get stuck in heavy city traffic when hospitals urgently need medicines or blood. Placing permanent drone stations alone wastes money or misses sudden demand spikes, while placing stations without accounting for no-fly zones, wind/rain, or different drone types leads to impractical plans. The paper asks *where to build permanent drone hubs, where/when to activate temporary launch pads, and which drone models to assign* so hospitals are reached fast within budget.

### 2. Research Objectives `[Directly Stated]` (`VERIFIED`)
- Develop a data-driven decision-making framework integrating multi-source urban data and multi-objective optimization for scientific deployment of urban medical emergency drone base stations (p. 3).
- Simultaneously optimize three competing goals: **(i) maximize demand coverage**, **(ii) minimize average response time**, and **(iii) minimize total construction and operational cost within budget**, while enforcing hospital time windows, drone endurance, weather, and airspace constraints (pp. 8, 10, 12–13).
- Validate network efficiency, sensitivity, and robustness through a real megacity case study (Guangzhou) (pp. 4, 17–27).

### 3. Research Contributions `[Directly Stated]` (`VERIFIED`)
Explicitly claimed on pp. 3–4:
1. **Methodological:** A **"dynamic-static" dual-layer planning framework** pairing permanent static base stations (serving long-term stable hotspots) with dynamically activated temporary takeoff/landing zones (TZLs) driven by demand forecasting to cover short-term surges and static blind spots.
2. **Modeling:** Integration of multidimensional real-world constraints — drone endurance, budget, airspace control intensity, and meteorological warning levels (wind and rainfall) — embedded as dynamic interference parameters inside both constraints and objective weight updates.
3. **Application:** A multi-source data-driven workflow combining GIS KDE + spatiotemporal DBSCAN hotspot analysis, LSTM short-term demand forecasting, an enhanced NSGA-III multi-objective genetic algorithm with dynamic weights, and multi-model drone plus ground-vehicle backup coordination.

### 4. Study Area `[Directly Stated]` (`VERIFIED`)
- **Guangzhou, Guangdong Province, China** (pp. 17–18, 32–33):
  - 11 administrative districts (Liwan/Lai Wan, Yuexiu, Haizhu, Tianhe, Baiyun, Huangpu, Panyu, Huadu, Nansha, Conghua, Zengcheng).
  - Total area: **7,434.4 km²**; permanent population (end of 2024): **18.978 million**; urbanization rate: **87.24%**.
  - Medical institutions (end of 2023, Table A1, pp. 32–33): **6,677 total**, including **331 hospitals** (162 general, 44 TCM, 4 integrated TCM/Western, 103 special, 18 nursing homes), 6,132 primary health care institutions, 67 professional public health institutions (including **5 blood collection and supply institutions** and 8 emergency centers), and 147 other health institutions (37 clinical laboratories). Over 40% of hospitals are concentrated in core districts (Tianhe, Yuexiu, Baiyun).
  - Climate: Subtropical monsoon (frequent rainfall, summer typhoons, occasional winter cold waves).

### 5. Data Sources `[Directly Stated]` (`VERIFIED`)
Four multi-source datasets (Section 4.2, pp. 18–20):
1. **Historical Medical Emergency Logistics Orders (2023):** Obtained from a large pharmaceutical distribution company *(co-author affiliation: Sinopharm Group Pharmaceutical Logistics Co., Ltd.)* covering **1 January – 31 December 2023** in Guangzhou. **11,973 raw orders** → cleaned via temporal filtering ("emergency"/"urgent"), spatial filtering (within Guangzhou), completeness filtering, median weight imputation (<0.1% missing), and irreversible anonymization → **9,415 standardized emergency orders**.
2. **Urban Geographic Information Data:** Open-source GIS platforms providing road networks, population density, and building distributions, standardized to **WGS-84** and aggregated onto a spatial city grid.
3. **Meteorological Data (2023):** Historical Guangzhou weather data (temperature, wind speed, wind Beaufort force and direction, precipitation) from China's National Meteorological Administration (Figure 4, p. 20).
4. **Drone Airspace Restriction Data:** Derived from China's *Interim Regulations on the Management of Unmanned Aircraft Flight* (Order No. 761, Ref. [75], Table 2, p. 20) — delineating no-fly zones (airports, military, critical infrastructure, >120 m true altitude) and strengthened warning areas overlaid in GIS (Figure 5, p. 21).

### 6. Medical Demand Distribution `[Directly Stated]` (`VERIFIED`)
- **Cargo composition (9,415 orders, Section 4.2, p. 18, Fig. 3):**
  - Injections: **42.3%**; Tablets/capsules: **25.42%**; Other medications (antiviral, immune repair, cancer, cosmetic): **19.25%**; Implantable medical devices: **11.61%**; Biologics: **1.27%**. *(Note: Sum = 99.85% due to rounding; blood bags are mentioned conceptually in Sections 1–3, while the 2023 empirical dataset consists primarily of inter-facility pharmaceutical/medical supply deliveries from central warehouses/pharmacies to hospital pharmacies, pp. 18–19.)*
- **Weight distribution (Fig. 3c, pp. 18–19):** 0–5 kg = **70.24%**; 5–10 kg = **12.54%**; 10–20 kg = **9.96%** (total <20 kg = **92.74%**); 20–30 kg = **1.73%**; >30 kg = **5.53%**. Economic value was 7–8× higher than routine pharmaceutical shipments.
- **Urgency categories (pp. 12–13):** Two urgency tiers in the model: $P_i \in \{1, 2\}$ ("Urgent" vs. "Emergency", or "emergency" vs. "super emergency" in Constraint 14), both subject to hospital arrival limit $T_{\max}$.
- **Observed Spatiotemporal Pattern (Section 5.1, p. 22, Fig. 7):** Spatially clustered along transport corridors and urban–rural transitions (e.g., Tianhe CBD); temporally follows a **"winter–spring double peak, monthly start peak, midweek trough, and daytime double peak"** (sharp morning peak around 09:00–11:00 and secondary afternoon peak around 14:00–16:00, low weekend volume).

### 7. Geographic Hotspot Identification `[Directly Stated]` (`VERIFIED`)
- **Academic method (Sections 3.3 & 4.2, pp. 10, 19):**
  1. **2D Gaussian Kernel Density Estimation (KDE)** on rasterized demand points (Eqs. 1–2):
     $$f(w_{ci}) = \frac{1}{n h^2} \sum_{j=1}^{n} K\!\left(\frac{D(w_{ci}, w_{cj})}{h}\right), \qquad K(u) = \frac{1}{\sqrt{2\pi}} e^{-\frac{1}{2}u^2}$$
     Classifies spatial units into cold spots, warm spots, and hotspots; normalized KDE values feed demand weight $w_{\text{kenel}}$ in Eq. (6).
  2. **Spatiotemporal DBSCAN Clustering** on 3D coordinates `(latitude, longitude, time)`:
     - Tested ranges: spatial $\text{Eps} \in [500\text{ m}, 2000\text{ m}]$, temporal $\text{Eps} \in [2\text{ h}, 8\text{ h}]$, $\text{MinPts} \in [5, 20]$.
     - Selected parameters: **`Eps_spatial = 1000 m`**, **`Eps_temporal = 4 h`**, **`MinPts = 10`** (p. 19).
     - Cluster centers (filtered outside no-fly/height-restricted zones) form the static base station candidate set $B_{\text{static}}$ (Assumption 2, p. 11).
- **Plain language:** KDE creates a "heat map" showing where emergency orders happen most often; DBSCAN groups orders that happen close together in both place (within 1 km) and time (within 4 hours) into dense clusters of at least 10 orders, pinpointing reliable locations for permanent hubs.

### 8. Dynamic-Static Collaborative Base Station Concept `[Directly Stated]` (`VERIFIED`)
- **Static Layer ($B_{\text{static}}$ — Permanent Base Stations, pp. 8, 10–13):** Fixed permanent logistics hubs situated at long-term stable demand hotspots (DBSCAN centers near major hospitals), holding pre-positioned high-priority medical inventory and absorbing fraction $\lambda C_{\max}$ of the construction budget.
- **Dynamic Layer ($B_{\text{dynamic}}$ — Temporary Takeoff/Landing Zones, TZLs, pp. 8, 10–13):** Pre-negotiated, pre-approved temporary pads (hospital helipads, rooftops, parking lots) activated/deactivated in real time in response to LSTM demand forecasts and KDE hotspots. They do **not** store bulk inventory; instead they act as forward launch/retrieval nodes specifically supplementing static blind spots ($1 - y_{i_{\text{static}}}$ in Eq. 11) using budget share $(1 - \lambda) C_{\max}$.
- **Ground Vehicle Fallback (pp. 8, 13, 26):** When drone delivery is infeasible due to severe weather, airspace bans, capacity limits, or time limits, orders fall back to dedicated ground vehicles (costing USD 70–150/trip, averaging 1.68 h).
- **Plain language:** Think of static stations as permanent firehouses in busy downtown areas, and dynamic stations as pre-approved pop-up landing pads activated only when demand surges or in areas permanent hubs cannot reach. *(Correction from earlier abstract-only summaries: dynamic stations are **temporary landing pads (TZLs)**, NOT mobile trucks.)*

### 9. Demand Forecasting Method `[Directly Stated]` (`VERIFIED`)
- **Academic method (Section 3.4.5(ii), pp. 15–17, Eqs. 34–39):** Standard **2-layer stacked Long Short-Term Memory (LSTM)** recurrent neural network with gating equations:
  - Input gate $i_t = \sigma(\omega_i \cdot [h_{t-1}, x_t] + b_i)$ (Eq. 34), candidate cell $\tilde{C}_t = \tanh(\omega_c \cdot [h_{t-1}, x_t] + b_c)$ (Eq. 35), forget gate $f_t = \sigma(\omega_f \cdot [h_{t-1}, x_t] + b_f)$ (Eq. 36), cell update $C_t = i_t \odot \tilde{C}_t + f_t \odot C_{t-1}$ (Eq. 37), output gate $o_t = \sigma(W_O \cdot (h_{t-1} \cdot X_t) + b_O)$ (Eq. 38), hidden state $h_t = o_t \odot \tanh(C_t)$ (Eq. 39).
  - **Architecture & training hyperparameters (p. 17):** Two stacked LSTM layers (**128 units** each) + **Dropout (0.2)** + Dense output layer; **70% train / 15% validation / 15% test** chronological split; **Adam** optimizer (`lr = 0.001`), **MSE** loss, max **200 epochs** with early stopping; **7-day input sequence** predicting **next-day demand** $Q_t$ using lagged demand values and day-of-week indicators.
  - **Role:** Forecasted demand $Q_t$ enters Constraint (14) and demand fluctuation index $\Delta Q_t = |Q_t - \bar{Q}_h| / \sigma_h$ (Eq. 20) to update dynamic objective weights $(\alpha_t, \beta_t, \gamma_t)$ (Eqs. 28–31). *(Note `[Derived from Paper]`: No standalone LSTM forecast accuracy metrics such as RMSE/MAE/$R^2$ are reported in Section 5.)*
- **Plain language:** An LSTM neural network looks at the past 7 days of hospital orders (and what day of the week it is) to predict tomorrow's order volume so the optimizer can adjust weights and activate temporary landing pads ahead of busy days.

### 10. Weather Modeling `[Directly Stated]` (`VERIFIED`)
- **Academic formulation (Section 3.4.4, pp. 13–15, Eqs. 14, 21–24):**
  - Composite weather warning / interference index $\tau_t(WF, RF) \in [0, 1]$ (Eq. 22):
    $$\tau_t(WF, RF) = \varrho \cdot f(WF) + (1 - \varrho) g(RF)$$
  - **Wind effect function (Eq. 23, logistic sigmoid):**
    $$f(WF) = \frac{1}{1 + e^{-k_1(wf - w_0)}}, \quad k_1 = 0.5,\; w_0 = 8.5\text{ m/s (Beaufort Force 5 threshold)}$$
  - **Rainfall effect function (Eq. 24, clipped power law):**
    $$g(RF) = \min\!\left(1,\; c \cdot R^d\right), \quad c = 0.3,\; d = 1.5$$
    where $R$ is rainfall grade.
  - **How weather affects the model (pp. 13–14, 27):**
    1. Scales effective station service capacity $Q_j \cdot \tau_j(t)$ in Constraint (14) *(note: p. 27 explicitly confirms $\tau_t$ reduces effective service capacity $Q_j \cdot \tau_t$; `[Derived from Paper]`: higher $\tau_t$ denotes worse weather in Eqs. 22–24, meaning capacity reduction would logically require $(1-\tau_t)$ or an inverse mapping, though the text writes $Q_j * \tau_j(t)$)*.
    2. Combines with airspace intensity $A_t$ into $EA_t = \omega_{\text{weather}} \cdot \tau_t + \omega_{\text{air}} \cdot A_t$ ($\omega_{\text{weather}} = 0.7$, $\omega_{\text{air}} = 0.3$, Eq. 21), shifting dynamic weights $(\beta_t, \gamma_t)$ in Eqs. (29)–(30).
    3. Robustness testing (Section 5.4, p. 26) evaluates **5 discrete simulated weather interference levels**: clear, mild, moderate, severe, extremely severe.
- **Critical Finding for IMDLO `[Derived from Paper]` (`VERIFIED`):** Weather in Zhang et al. (2026) does **NOT** model aerodynamic headwind/tailwind/crosswind velocity vectors, air density ($\rho$), or weather-dependent battery energy consumption (Wh). Drone flight speed $V^m$, flight time $t_{ij}^m$, and energy consumption $EP^m$ remain weather-invariant in the equations!
- **Plain language:** Instead of calculating how headwinds drain a drone's battery on a specific trip, the paper turns wind speed and rain grade into a 0-to-1 "weather warning score" that shrinks station capacity and shifts optimization weights during bad weather.

### 11. Airspace Restrictions `[Directly Stated]` (`VERIFIED`)
- **Regulatory basis (Table 2 & Fig. 5, pp. 20–21):** Chinese national UAV regulations (Order No. 761) covering 8 controlled airspace categories (airports, borders, military zones, hazardous storage, major public utilities/expressways/railways, radar/observatories, cultural relics, >120 m altitude), mapped in GIS into **no-fly zones** and **strengthened warning areas**.
- **Mathematical integration (pp. 11, 14–16):**
  1. Hard candidate filtering: static candidates $B_{\text{static}}$ exclude no-fly and height-restricted zones (Assumption 2, p. 11).
  2. Social-environmental proximity cost: $\xi_j = \gamma \cdot \text{Proximity}(j, \text{Restricted areas})$ (Eq. 18, entering static cost Eq. 9) + flight prohibition zone distance penalty in NSGA-III fitness (Step 6, p. 16).
  3. Airspace control intensity $A_t$: assigned $A_t = 0.9$ (severe, near airports) or $A_t = 0.1$ (mild) in text on p. 14, and written as binary $A_t \in \{0, 1\}$ in Eq. (25) on p. 15, entering $EA_t$ (Eq. 21) and simulated across $[0.1, 0.9]$ in robustness tests (Section 5.4, p. 27).

### 12–15. Mathematical Formulation, Decision Variables, Objectives & Constraints `[Directly Stated]` (`VERIFIED`)

All notation below preserves the paper's exact symbols from Table 1 (pp. 11–12) and Equations (3)–(33) (pp. 12–16):

#### Decision Variables (Table 1 & Section 3.4.3–3.4.4)
- $x_j \in \{0, 1\}$: binary indicator equal to 1 if a drone base station is built/activated at candidate location $j \in B = B_{\text{static}} \cup B_{\text{dynamic}}$, 0 otherwise.
- $y_{i_{\text{static}}} \in \{0, 1\}$: binary coverage indicator equal to 1 if demand point $i \in D$ is covered by an active static base station within $T_{\max}$, 0 otherwise (Eq. 4).
- $y_{i_{\text{dynamic}}} \in \{0, 1\}$: binary coverage indicator equal to 1 if demand point $i \in D$ is covered by an active dynamic base station within $T_{\max}$, 0 otherwise (Eq. 12).
- $y_i^m \in \{0, 1\}$: binary indicator equal to 1 if drone type $m \in M$ serves demand point $i \in D$ (Eqs. 13, 32).

#### Demand Priority & Composite Weights (Eqs. 5–8)
- $P_i \in \{1, 2\}$ (written $p_i$ in Eq. 3 & 32): urgency priority factor ("Urgent" vs. "Emergency").
- $w_i = w_{\text{kenel}} \cdot w_{\text{demand}} \cdot w_{\text{time}}$ (Eq. 5), where:
  - $w_{\text{kenel}} = \text{KDE}(i) / \max(\text{KDE})$ (Eq. 6) *(exact paper spelling `w_kenel` preserved)*
  - $w_{\text{demand}} = \text{quantity demanded}_i / \max(\text{quantity demanded})$ (Eq. 7)
  - $w_{\text{time}} = 1 - \frac{\text{shipping interval}_i - \min(\text{shipping interval})}{\max(\text{shipping interval}) - \min(\text{shipping interval})}$ (Eq. 8)

#### Objective Functions (Section 3.4.3, pp. 12–13)
- **Static Layer Objective 1 – Maximize Weighted Static Coverage (Eq. 3):**
  $$\max \sum_{i \in D} p_i \cdot w_i \cdot y_{i_{\text{static}}}, \qquad y_{i_{\text{static}}} = \begin{cases} 1, & \exists j \in B_{\text{static}},\; t_{ij}^m \le T_{\max} \text{ and } x_j = 1 \\ 0, & \text{otherwise} \end{cases} \quad (4)$$
- **Static Layer Objective 2 – Minimize Static Layer Total Cost (Eq. 9):**
  $$\min \sum_{j \in B_{\text{static}}} (c_j x_j + \xi_j) + \sum_{i \in D} \sum_{j \in B_{\text{static}}} \sum_{m \in M} \eta^m t_{ij}^m$$
  where $c_j$ is capital + 1-year O&M cost, $\xi_j$ is social/permission/noise proxy cost, and $\eta^m$ is unit-time energy cost price of drone type $m$.
- **Dynamic Layer Objective 1 – Minimize Dynamic Weighted Response Time (Eq. 10):**
  $$\min \sum_{i \in D} \sum_{j \in B_{\text{dynamic}}} \sum_{m \in M} t_{ij}^m w_i x_j$$
- **Dynamic Layer Objective 2 – Maximize Dynamic Coverage Supplement Rate (Eq. 11):**
  $$\max \sum_{i \in D} (1 - y_{i_{\text{static}}}) \cdot y_{i_{\text{dynamic}}}, \qquad y_{i_{\text{dynamic}}} = \begin{cases} 1, & \exists j \in B_{\text{dynamic}},\; t_{ij}^m \le T_{\max} \text{ and } x_j = 1 \\ 0, & \text{otherwise} \end{cases} \quad (12)$$
- **Combined Normalized Scalar Fitness Used in Dynamic Weighting Step (Eq. 33, p. 16):**
  $$\text{Fitness} = \alpha\,\text{Coverage} + \beta\,\frac{1}{\text{responsetime}} + \gamma\,\frac{1}{\text{cost}}$$
  with time-varying normalized weights $(\alpha, \beta, \gamma)$ initialized at $[0.4, 0.4, 0.2]$ and updated via Eqs. (27)–(31) using time-sensitivity $S_t \in \{2, 1.5, 0.8\}$, demand fluctuation $\Delta Q_t$, and interference $EA_t$.

#### Constraints (Section 3.4.4, pp. 13–15)
1. **Single-Drone-Model Coverage / No Relay (Eq. 13):** $\sum_{m \in M} y_i^m \le 1, \; \forall i \in D$.
2. **Dynamic Demand Adaptation / Capacity (Eq. 14):** $\sum_{j \in B} x_j \cdot Q_j \cdot \tau_j(t) \ge \sum_{i \in D} \delta_i \cdot \alpha \cdot Q_t, \; \forall t \in T$.
3. **Response Time Limit (Eq. 15):** $t_{ij}^m \le T_{\max}, \; \forall i \in D, j \in B, m \in M$ *(ground vehicle fallback if violated)*.
4. **Drone Energy Endurance (Eq. 16):** $2 \cdot EP^m \cdot t_{ij}^m \le E_{\max}^m, \; \forall i \in D, j \in B, m \in M$ *(coupled with Assumption 5: $R \le \frac{V \cdot T_{\text{maxfly}}}{2}$, payload-independent energy)*.
5. **Redundancy / Robustness (Eq. 17):** $\sum_{j \in B} x_j \ge \beta \cdot \sum_{j \in B} x_j^{\text{nominal}}$.
6. **Social-Environmental Cost Coupling (Eq. 18):** $\xi_j = \gamma \cdot \text{Proximity}(j, \text{Restricted areas})$ *(subjected to budget limit $C_{\max}$, split $\lambda C_{\max}$ static and $(1-\lambda) C_{\max}$ dynamic per Assumption 4)*.
7. **Priority Layering Coverage (Eq. 32):** $y_i^m = 1$ if $p_i \ge 2$ and $t_{ij}^m \le T_{\max}$, else $0$.

#### Methodological Audit Notes on Mathematical Formulation `[Derived from Paper]` (`VERIFIED`)
Inspecting the exact equations reveals four internal notational issues in the published article (important to avoid repeating in IMDLO's adapted baseline):
1. **Symbol overloading:** $\alpha, \beta, \gamma$ represent seasonal factor / redundancy ratio / social-cost coefficient in Eqs. (14), (17), (18), and simultaneously represent dynamic objective weights in Eqs. (28)–(31) & (33).
2. **Energy unit mismatch:** Table 1 defines $EP^m$ as "energy consumption per kilometer", yet Eq. (16) writes $2 \cdot EP^m \cdot t_{ij}^m \le E_{\max}^m$ (multiplying by time $t_{ij}^m$ rather than distance).
3. **Airspace variable inconsistency:** $A_t$ is defined continuously in $[0,1]$ ($0.9$ severe / $0.1$ mild) on p. 14, then written as binary $\{0, 1\}$ in Eq. (25) on p. 15.
4. **Unstated explicit algebraic budget constraint & minor typos:** Budget cap $C_{\max}$ is stated in Assumption 4 (p. 11) and enforced via penalty in Step 6 (p. 16) rather than written as a numbered inequality; Eq. (12) narrative prints $y_{i_{\text{static}}}=1$ where it clearly means $y_{i_{\text{dynamic}}}=1$; Table 3 names `DJI FlyCart100` while Ref. [76] links `DJI FlyCart 30`.

### 16. Optimization Algorithm `[Directly Stated]` (`VERIFIED`)
- **Primary Solver (Section 3.4.5, pp. 15–16, Section 4.3, p. 21):** **Enhanced NSGA-III** (Non-Dominated Sorting Genetic Algorithm III, Deb & Jain 2014 [73]), implemented in Python 3.8 using **`pymoo`** (alongside NumPy, pandas, scikit-learn, GeoPandas, SciPy, TensorFlow on Windows 11).
- **Operators & Parameters:**
  - Encoding: Binary gene string ($x_j \in \{0, 1\}$); static candidates initialized from DBSCAN cluster centers outside no-fly zones; dynamic candidates initialized using real-time hotspot density.
  - Selection: Tournament selection favoring non-dominated and diverse solutions.
  - Crossover & Mutation: Simulated Binary Crossover (**SBX**, $p_c = 0.9$) and polynomial mutation ($p_m = 0.1$).
  - Reference Points: **Das and Dennis** uniform reference points in 3-objective space (coverage, response time, cost) with niching association.
  - Dynamic Weighting: Eqs. (28)–(31) & (33) adjust objective priorities dynamically.
  - Constraint Handling: Penalty functions for budget violations and flight-prohibition-zone distance penalties (Step 6, p. 16) + constraint dominance.
  - Termination: **100 iterations** max OR **50 consecutive generations** with no significant Pareto front change.
- **Plain language:** NSGA-III evolves a population of candidate base-station layouts over up to 100 generations, using evenly spaced target "reference points" in 3D (coverage vs. speed vs. cost) so the algorithm returns a balanced menu of best-possible trade-off plans rather than just one answer.

### 17. Experimental Setup `[Directly Stated]` (`VERIFIED`)
- **Software stack (p. 21):** Python 3.8, NumPy, pandas, scikit-learn, GeoPandas, SciPy, TensorFlow (LSTM), `pymoo` (NSGA-III), Windows 11.
- **Fleet parameters (Table 3, p. 21):** Three heavy-lift commercial logistics drones + 1 ground automobile fallback:
  - **DJI FlyCart100:** $V = 20\text{ m/s}$, air-range $12\text{ km}$, load $30\text{ kg}$, 6 packages/shipment, suitable transport distance $6\text{ km}$, wind resistance Level 6, IP55.
  - **Fengzhou 90:** $V = 30\text{ m/s}$, air-range $70\text{ km}$, load $20\text{ kg}$, 2 packages/shipment, suitable transport distance $35\text{ km}$, wind resistance Level 6, IP55.
  - **Ark 40:** $V = 14\text{ m/s}$, air-range $20\text{ km}$, load $10\text{ kg}$, 1 package/shipment, suitable transport distance $10\text{ km}$, wind resistance Level 7, IP54.
  - *(Note: Suitable transport distance = 0.5 × air-range to account for round-trip return.)*
- **Key baseline settings (p. 21):** Max coverage radius = **20 km**, total budget $C_{\max} =$ **USD 10 million**, hospital max response time $T_{\max} =$ **3,600 s (1 h)**.

### 18. Baselines Compared `[Directly Stated]` (`VERIFIED`)
1. **Traditional ground vehicle transportation:** Historical Guangzhou inter-hospital emergency vehicle delivery (average transport time **1.68 h**, cost **USD 70–150/trip**, pp. 22, 26, 28).
2. **NSGA-II multi-objective algorithm:** Compared against NSGA-III in Pareto solution distribution (Section 3.4.5, p. 15; Section 5.2, Fig. 9, p. 23).
3. **Fixed (non-reoptimized) scheme vs. Robust re-optimized scheme:** Compared across disturbance scenarios in Section 5.4 (pp. 26–27).
- *(`[Derived from Paper]`: No ablation against random/unoptimized base placement, no dynamic mission-level dispatcher comparison, and no unseen-weather-year baseline were tested.)*

### 19. Performance Metrics `[Directly Stated]` (`VERIFIED`)
1. **Demand coverage rate (%)** — drone coverage and total (drone + ground backup) fulfillment.
2. **Average response time (s / min / h)**.
3. **Total system cost (USD)** — capital + 1-year operational expenditure (plus ground-vehicle per-trip cost USD 70–150).
4. **Pareto solution distribution** (NSGA-III vs. NSGA-II spread/concentration).

### 20. Main Experimental Results `[Directly Stated]` (`VERIFIED`)
- **Primary Guangzhou Site Selection (Section 5.2 & 5.5, pp. 22–23, 28):**
  - Selected network: **11 static base stations + 1 dynamic base station** (Fig. 8, p. 23).
  - Fulfillment: **100% total coverage** (with ground backup); **96.18% drone coverage**.
  - Response time: **673.38 s (≈11.2 min)** average vs. **1.68 h** ground vehicle average (≈2/3 time reduction).
  - Average system cost: **USD 2.05 million – 2.24 million** (within USD 10M budget).
  - NSGA-III vs. NSGA-II (Fig. 9): Neither had a strong dominance advantage; NSGA-II produced a broader spread while NSGA-III produced a more concentrated Pareto front.
- **Sensitivity Analysis (Section 5.3, Figs. 10–15, pp. 23–26):**
  - $T_{\max} \in [2700, 4500]\text{ s}$: coverage stable at 96.18%; response time fluctuated (`329.54 s` at $T_{\max}=2880$ to `521.32 s` at $T_{\max}=3420$); cost USD 2.8M–4.8M.
  - Drone speed $V \in [16, 24]\text{ m/s}$: coverage stable at 96.18%; response time dropped **33.72%** (`495.90 s` at 16 m/s → `328.66 s` at 23 m/s) with little cost increase.
  - Static budget ratio $\lambda \in [0.3, 0.8]$: coverage rose `95.84% → 96.18%` (stabilizing for $\lambda \ge 0.4$); response time dropped **48.5%** (`749.31 s` at $\lambda=0.3$ → `385.96 s` at $\lambda=0.7$).
  - Total budget USD 6.8M–9.2M: coverage stable at 96.18%; response time 385–424 s; actual spend USD 2.8M–4.3M.
  - Static station radius `16 → 24 km`: coverage rose `94.13% → 97.26%`, response time improved `421.34 s → 330.03 s`, cost rose USD 4.05M → 4.55M. Dynamic radius `12–18 km` had minimal global impact (confirming supplementary role).
- **Robustness Testing (Section 5.4, pp. 26–27):**
  - **Demand ±30%:** Coverage stayed at `96.17%`; -30% demand reduced cost USD 4.8M → 3.3M; +30% demand slightly increased response time (`357.41 s → 399.83 s`).
  - **Weather interference (5 levels):** Clear `96.18%` → Mild `94.13%` (455.45 s) → Moderate `90.16%` → Extreme `70.57%` (1,382.37 s; re-optimization raised severe-weather coverage only modestly to `75.52%`, with frequent service failures and costly ground fallback).
  - **Airspace control intensity `0.1 → 0.9`:** Coverage fell `96.18% → 92.77%`, response time rose `357.41 s → 468.04 s`; re-optimization gains became limited once intensity $\ge 0.5$.
  - **Random base failures `5% → 40%`:** Below 20% failure, coverage stayed >`95.96%` (369.82 s); at 40% failure, coverage dropped to `95.27%` and response time jumped to `638.64 s`.

### 21. Author-Stated Limitations `[Directly Stated]` (`VERIFIED`, Section 6.2, pp. 30–31)
All six limitations are explicitly enumerated by Zhang et al.:
1. **Single-source & 1-year data bias:** Demand data came solely from large pharmaceutical logistics firms for **1 single year (2023)**, potentially underrepresenting community clinics and unable to capture multi-year trends or rare extreme events (epidemics, major disasters).
2. **Static airspace & weather modeling:** Does not fully incorporate real-time dynamic airspace adjustments or complex urban weather, risking overestimation of urban feasibility; calls for moving from static constraints to **real-time, data-driven dynamic risk assessments**.
3. **Macro-level abstraction (explicitly omits payload energy consumption!):** Lacks micro-level factors including building load-bearing capacity, **payload energy consumption** (p. 30, explicitly named!), power access, noise/privacy acceptance, property rights negotiations, and comprehensive social cost–benefit accounting (life-saving value & long-term O&M).
4. **Fixed vehicle fleet assumptions:** Assumes three static commercial drone models and one automobile type with fixed endurance and payload without modeling emerging drone technology evolution.
5. **Contextual specificity to Guangzhou:** Findings (optimal network, $\lambda$, constraint trade-offs) are inherent to Guangzhou's megacity form and **should not be directly extrapolated as universal blueprints** to other regions without local data and recalibration.
6. **Simulation-only external validity gap:** Sensitivity and robustness results come solely from computational simulation and lack validation against real deployed operational flight times and weather-induced delays.

### 22. Future Research Directions `[Directly Stated]` (`VERIFIED`, Section 6.3, pp. 31–32)
Seven explicit future directions from the authors:
1. Real-time dynamic drone optimization using edge computing and IoT-based demand sensing.
2. Collaborative delivery networks linking drones with autonomous vehicles and intelligent ground robots.
3. Public acceptance, privacy, and population-weighted noise exposure/cost modeling.
4. Multi-source data expansion (government 120 centers + community clinics + extreme epidemic/disaster scenarios).
5. Refined multi-dimensional constraints integrating dynamic airspace, meteorological risks, and social factors.
6. Comparative cross-city case studies testing how optimal parameters ($\lambda$, coverage radius) shift across distinct urban forms and demand patterns.
7. Pharmaceutical drone policy coordination, safety standardization, and "government–enterprise–community" partnership models.

---

## Part C – Strategic Bridge to IMDLO `[IMDLO Interpretation]` (`PROVISIONAL`)

1. **Direct Continuity:** Zhang et al. (2026) explicitly position their work as the **strategic "where to place infrastructure" foundation** (Section 3.1.3, p. 9) and explicitly list **payload energy consumption** and **moving from static weather constraints to data-driven dynamic risk assessment** as unresolved limitations (Section 6.2, p. 30).
2. **Exact Architectural Distinctions:**
   - **Energy:** Zhang et al. assume payload-independent, wind-invariant fixed range (`0.5 × air-range`, Eq. 16); IMDLO replaces this with empirical CMU M100 calibration ($\le 500\text{ g}$) + physics-informed extrapolation ($> 500\text{ g}$ to $2.5\text{ kg}$) + directional ERA5 wind energy modeling.
   - **Weather & Feasibility:** Zhang et al. use a scalar capacity penalty $\tau_t$ tested on 5 simulated interference levels; IMDLO computes **correlated round-trip battery reserve probabilities** from Year 1 ERA5 historical wind and validates via **chronologically separated Year 2 out-of-sample weather replay** (Decision D5).
   - **Operational Dispatch & Logistics Mode:** Zhang et al. perform one-way strategic siting for inter-facility pharmaceutical supply; IMDLO couples base placement with **urgency-aware rolling mission scheduling** and **bidirectional blood outbound + diagnostic sample return** (Decision D3), evaluated with a 3-way placement comparison (Zhang-inspired baseline vs. integrated optimized placement vs. non-optimized placement, Decision D7).
   - **Context & Demand:** Guangzhou (megacity, 9,415 real Sinopharm pharmaceutical orders, LSTM forecasting, 10–30 kg heavy-lift drones) vs. Tiruchirappalli district (mixed urban–rural Indian district, no real dispatch records → controlled synthetic demand, no LSTM per Decision D9, 0.2–2.5 kg medical payloads per Decision D4; never directly compare raw headline numbers per Decision D10).

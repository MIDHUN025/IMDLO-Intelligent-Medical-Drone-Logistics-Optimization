# IMDLO – Phase 2.2.1: CMU DJI Matrice 100 Technical Refinement & Independent Audit Report

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Phase:** Phase 2.2.1 – Targeted Technical Refinement and Independent Audit of Phase 2.2  
**Audit Date:** 2026-12-28  
**Reproducible Audit Script:** `03_Data_Preprocessing/scripts/refine_cmu_phase22_audit.py`  
**Preserved Original Phase 2.2 Reports (Unmodified):**
- `02_Datasets/CMU_Drone_Dataset/metadata/CMU_DATASET_SOURCE_REGISTER.md`
- `02_Datasets/CMU_Drone_Dataset/metadata/CMU_DATASET_INSPECTION_REPORT.md`
- `02_Datasets/CMU_Drone_Dataset/metadata/CMU_DATA_QUALITY_REPORT.md`
- `02_Datasets/CMU_Drone_Dataset/processed/flight_energy_summary.csv`
- `02_Datasets/CMU_Drone_Dataset/processed/flight_split_proposal.csv` (**Version 1 Split — Preserved Unchanged**, SHA-256: `4CF17F8AEFF20382CCB0FA98E428BAA28FCE83216C762FED812B39D7DA959184`)

**Newly Derived Phase 2.2.1 Outputs:**
- `02_Datasets/CMU_Drone_Dataset/processed/energy_offset_sensitivity.csv` (all 209 flights)
- `02_Datasets/CMU_Drone_Dataset/processed/route_split_audit.csv` (all 209 flights — Version 1 + Version 2 route-generalization splits)
- `02_Datasets/CMU_Drone_Dataset/metadata/route_generalization_evaluation_proposal.md`
- `02_Datasets/CMU_Drone_Dataset/processed/refinement_audit_summary.json`

> **Strict Boundary & Integrity Confirmation:**  
> - Original raw files in `02_Datasets/CMU_Drone_Dataset/raw/` were **NOT** re-downloaded or modified (verified via MD5 & SHA-256).  
> - Phase 1 research decisions (D1–D10) and Phase 2.1 deliverables remain unchanged.  
> - **Decision D4 Empirical Payload Ceiling (`<= 500 g`) remains strictly unchanged:** empirical CMU support covers only `0 g`, `250 g`, and `500 g` (`n = 195` operational flights); Flight `76` (`750 g`) remains an isolated diagnostic outlier (`n = 1`).  
> - No ML models, ERA5 downloads, or optimization/scheduling algorithms were executed.

---

## Executive Summary: Original Phase 2.2 Findings vs. Newly Derived Phase 2.2.1 Results

| Audit Area | Original Phase 2.2 Finding | Newly Derived Phase 2.2.1 Refinement |
|---|---|---|
| **1. Current-Offset & Energy Sensitivity** | Identified `29,031` negative current rows (`[-0.326, 0.0] A`) and `A1` mean `-0.132` to `-0.170 A`, noting an approximate `-0.15 A` Mauch PL-200 zero-offset. | **New finding:** Zero (`0`) negative currents occur mid-flight. The Hall-effect zero-point **drifts across dates (`-0.159 A` to `+0.139 A`)** and exhibits **strictly non-negative post-flight magnetic hysteresis (`+0.0398 A` median across `184/184` flights)**. Justified per-flight additive baseline correction shifts operational $\le 500\text{ g}$ mean energy by only **`+0.0165 Wh` (`+0.0654%`, max `1.0656%`)**, whereas blindly applying a constant `A1` `-0.1516 A` offset shifts all flights upward by **`+0.1785 Wh` (`+0.8518%`)**, and naive zero-clipping `max(I,0)` alters energy by only `+0.0076 Wh` (`+0.0352%`) without correcting in-flight bias. |
| **2. Flight Split & Route Generalization** | Version 1 (`flight_split_proposal.csv`) enforced leak-free flight-level stratification by `(payload_g, altitude)` (`143 / 26 / 26`), without auditing route imbalance. | **Version 1 preserved unchanged.** Route audit reveals `R1` dominates (`181/195 = 92.8%`); Version 1 puts `24/26` test and `26/26` val flights in `R1`. **Version 2** adds: (a) pooled OOD Route Holdout (`train/val` on `R1`, `test` on `R2–R7`, `n = 14`), and (b) limited exploratory LORO folds for `R6` (`n = 5`, extended ~836 m) and `R5` (`n = 4`, `0 g` only). Standalone LORO for `R1` (leaves only 14 training flights), `R7` (`n = 2`), and `R2–R4` (`n = 1` each) is explicitly declared statistically infeasible. |
| **3. Wind Measurement Methodology** | Noted `wind_speed` is relative airspeed from FT205 ultrasonic anemometer, not ambient wind. | **New kinematic audit (`n = 181` `R1` flights):** Confirmed `velocity_x/y/z` is body-frame (`vy` forward) rotating via `R(q)` into **ENU** (`median r = 0.931` vs. GPS derivatives). Attempting 2D ambient wind inversion yields **`4.70 m/s` median (`7.30 m/s` mean at `12 m/s`) 3-leg vector inconsistency** within the same 3-minute flight, with `100%` of flights showing positive closed-loop excess airspeed (`+1.373 m/s` mean) and cruise tilt up to `29.5°` p95 (`45.0°` max). **Ambient wind recovery is NOT defensible**; FT205 variables must be retained strictly as drone-relative airflow and never substituted for ERA5 ambient wind. |
| **4. Inconsistency Reconciliation** | Two discrepancies appeared in the Phase 2.2 conversational summary (`12.163 Wh` hover energy; *Scientific Data* article `150`). | **Both resolved (`VERIFIED`):** Authoritative Hover (`H`, `n = 4`) mean trapezoidal energy is **`17.0377 Wh` (`17.038 Wh`)** (`active`: `17.0113 Wh`, mean power `437.42 W`); Flight `76` (`750 g`) is **`25.8418 Wh`** (`381.97 W`). Authoritative Nature *Scientific Data* citation for DOI `10.1038/s41597-021-00930-x` is **Volume 8, Article `155` (2021)**. All workspace files already held the verified values; the discrepancies originated solely as transcription errors in the conversational summary. |

---

## Task 1 – Energy and Mauch PL-200 Current-Offset Sensitivity (`VERIFIED`)

### 1.1 Physical & Statistical Diagnosis of the Mauch PL-200 (`ACS758-200U`) Zero-Offset
Full-series inspection of all 209 flights (`257,896` rows) in `raw/flights.zip` reveals four key physical properties of the Mauch PL-200 Hall-effect current sensor (Allegro `ACS758-200U`, `200 A` full scale, `~0.007952 A/LSB` ADC quantization):

1. **Zero mid-flight negative current readings (`0` / `257,896` rows):** Every single negative `battery_current` observation (`29,031` rows, `11.26%` of dataset, range `[-0.3260 A, 0.0 A]`) occurs strictly during **motors-off ground standby** (before initial spin-up or after final touchdown) or during ground ancillary tests (`A1–A3`).
2. **The `-0.15 A` `A1` offset is NOT constant across the 7-month campaign:**
   - During the three `A1` motors-off ground tests on `2019-07-18` (Flights `211–213`), the time-weighted mean current is **`-0.15160 A`** (pooled median `-0.15108 A`; flight medians `-0.1670`, `-0.1352`, `-0.1511 A`).
   - Across all 195 usable operational flights spanning 17 test dates (`2019-04-07` to `2019-10-24`), the per-flight ground-standby baseline ($I < 0.25\text{ A}$, strictly below `A2` motor-idle current `~0.35 A`) drifts systematically by date from **`-0.15904 A`** (`2019-09-19`, tight within-day std `0.005 A`) to **`+0.13916 A`** (`2019-04-07`, `2019-06-05`, `2019-10-24`), with an overall campaign mean of **`-0.01015 A`**. This `±0.15 A` thermal/zero-point drift is well within the Allegro `ACS758-200U` datasheet's typical `±5–10 mV` (`±0.25–0.50 A`) zero-current offset specification.
3. **Systematic Post-Flight Magnetic Hysteresis (`184/184` flights strictly non-negative):**
   - Among all `184` flights with $\ge 5$ pre-takeoff AND $\ge 5$ post-landing ground-standby samples ($I < 0.25\text{ A}$), **`post_standby_median_a - pre_standby_median_a >= 0.0 A` in 100% (`184/184`) of flights** (min `0.0000 A`, median **`+0.03976 A`**, mean `+0.04609 A`, 75th percentile `+0.04771 A`, max `+0.29422 A`).
   - This is textbook **ferromagnetic flux-concentrator hysteresis** in an open-loop Hall-effect sensor after sustaining `20–30 A` flight discharge pulses.

### 1.2 Why Naive Zero-Clipping (`max(I, 0)`) Is Rejected & Choice of Sensor-Offset Correction
A Hall-effect current sensor obeys an **additive offset model**:
$$I_{\text{meas}}(t) = I_{\text{true}}(t) + b_{I,f} + \epsilon(t)$$
- **Why NOT clip negative values to zero (`max(I, 0)`):** Clipping only suppresses negative standby samples (altering operational energy by a cosmetic `+0.0076 Wh` / `+0.0352%`), while leaving the additive zero-point bias $b_{I,f}$ completely uncorrected during active airborne flight (`20–30 A`), and ignoring positive zero-point drift (`+0.06` to `+0.14 A`) on warm/early-campaign dates.
- **Chosen Justified Sensor-Offset Correction (Method 2a — Per-Flight Additive Standby Baseline):**
  $$I_{\text{corr},f}(t) = I_{\text{meas}}(t) - \hat{b}_{I,f}$$
  where $\hat{b}_{I,f}$ is the midpoint `0.5 * (pre_med + post_med)` of the flight's own verified motors-off ground standby samples ($I < 0.25\text{ A}$, $n \ge 5$; `182` flights), falling back to single-sided pre/post standby median (`17` flights), same-day `A1` median for `A2/A3` ground motor tests (`6` flights), own median for `A1` (`3` flights), or same-date median for Hover Flight `221` (`1` flight with `0` standby rows).
- **Explicit Physical Assumptions & Remaining Uncertainties:**
  1. **Quiescent avionics baseline assumption:** Setting $I_{\text{corr},f} = 0$ at powered-on motors-off ground standby (`A1` state) removes Hall zero-drift AND absorbs any constant quiescent avionics draw ($I_{\text{avionics}} \ge 0$) passing through the PL-200 shunt during idle. Because no independent bench clamp-meter calibration was recorded by CMU, total electrical draw relative to true `0.00 A` open-circuit is $I_{\text{corr},f}(t) + I_{\text{avionics}}$, where $I_{\text{avionics}}$ is unidentifiable from this dataset alone (though the campaign-mean standby reading of `-0.010 A` indicates either negligible quiescent load on the monitored rail or factory zeroing near powered-on idle).
  2. **Hysteresis midpoint approximation:** Using the pre/post midpoint splits the `+0.040 A` (~`0.05 Wh` / `0.2%`) magnetic hysteresis loop symmetrically across the flight.
  3. **Sensitivity bound (Method 2b — Fixed `A1` Global Offset `-0.1516 A`):** Computed alongside Method 2a to bound the worst-case impact if `-0.1516 A` were treated as a universal negative bias across every flight.

### 1.3 Quantitative Comparison Across Integration Methods (By Payload & Flight Group)
Full per-flight values (`n = 209`) are recorded in `02_Datasets/CMU_Drone_Dataset/processed/energy_offset_sensitivity.csv`. Group-level comparisons against **Method 1 (Original Signed-Current Trapezoidal Integration)** are:

| Flight / Payload Group | `n` | Mean $\hat{b}_{I,f}$ (`A`) | **M1:** Orig Signed (`Wh`) | **M2a:** Per-Flight Offset Corr (`Wh`) | $\Delta$ M2a vs M1 (`Wh` / `%`) | Max $|\Delta|$ M2a (`Wh` / `%`) | **M2b:** Fixed `A1` `-0.152 A` (`Wh`) | $\Delta$ M2b vs M1 (`Wh` / `%`) | **M2c (Diag):** Zero-Clipped (`Wh`) | **M3:** Active $I \ge 5\text{ A}$ (`Wh`) | $\Delta$ M3 vs M1 (`Wh` / `%`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Operational `0 g`** | 67 | `-0.0088` | `19.1493` | `19.1612` | `+0.0120` (`+0.0568%`) | `0.1825` (`0.9944%`) | `19.3289` | `+0.1796` (`+0.9406%`) | `19.1559` (`+0.035%`) | `19.1093` | `-0.0400` (`-0.2196%`) |
| **Operational `250 g`** | 62 | `-0.0087` | `21.4340` | `21.4548` | `+0.0208` (`+0.0674%`) | `0.4022` (`1.0656%`) | `21.6129` | `+0.1790` (`+0.8368%`) | `21.4425` (`+0.035%`) | `21.4000` | `-0.0339` (`-0.1754%`) |
| **Operational `500 g`** | 66 | `-0.0129` | `23.0799` | `23.0969` | `+0.0170` (`+0.0723%`) | `0.2135` (`0.9937%`) | `23.2568` | `+0.1769` (`+0.7758%`) | `23.0876` (`+0.035%`) | `23.0445` | `-0.0354` (`-0.1637%`) |
| **All Usable Op. ($\le 500\text{ g}$)** | **195** | **`-0.0102`** | **`21.2061`** | **`21.2225`** | **`+0.0165` (`+0.0654%`)** | **`0.4022` (`1.0656%`)** | **`21.3845`** | **`+0.1785` (`+0.8518%`)** | **`21.2137` (`+0.035%`)** | **`21.1696`** | **`-0.0365` (`-0.1866%`)** |
| **Hover (`H`, `0 g`)** | 4 | `+0.0852`* | `17.0377` | `16.9663` | `-0.0714` (`-0.4053%`) | `0.1676` (`0.8971%`) | `17.1691` | `+0.1314` (`+0.7698%`) | `17.0381` (`+0.002%`) | `17.0113` | `-0.0264` (`-0.1511%`) |
| **Ancillary `A1` (`0 g`)** | 3 | `-0.1511` | `-0.1115` | `0.0000` | `+0.1115` (baseline) | `0.1568` | `-0.0001` | `+0.1115` | `0.0000` | `0.0000` | `+0.1115` |
| **Ancillary `A2` (`0 g`)** | 3 | `-0.1516` | `0.2049` | `0.2945` | `+0.0896` (`+43.95%`) | `0.1448` (`45.74%`) | `0.2945` | `+0.0896` (`+43.95%`) | `0.2125` (`+3.78%`) | `0.0028` | `-0.2021` (`-98.05%`) |
| **Ancillary `A3` (`0 g`)** | 3 | `-0.1516` | `1.2410` | `1.3823` | `+0.1413` (`+11.38%`) | `0.1479` (`11.95%`) | `1.3823` | `+0.1413` (`+11.38%`) | `1.2490` (`+0.64%`) | `0.0045` | `-1.2365` (`-99.64%`) |
| **Outlier Flight `76` (`750 g`)** | 1 | `-0.0636` | `25.8418` | `25.9333` | `+0.0915` (`+0.3540%`) | `0.0915` (`0.3540%`) | `26.0599` | `+0.2180` (`+0.8437%`) | `25.8698` (`+0.108%`) | `25.8210` | `-0.0208` (`-0.0806%`) |

*\*Note on Hover (`H`):* Flights `222` (`post_n = 9`, `+0.191 A`) and `223` (`post_n = 31`, `+0.151 A`) lack pre-takeoff standby records and capture brief post-landing positive hysteresis/spin-down; Flight `224` (`post_n = 287`) settles to `0.000 A`, and Flight `221` (`0` standby rows) uses the same-date median fallback (`-0.001 A`).

**Largest Individual Operational Flights Affected (all recorded on `2019-09-19`, when Hall zero-drift reached `-0.135` to `-0.159 A`):**
- Flight `272` (`R6`, `250 g`, `428.3 s`): `37.7471` → `38.1493 Wh` (`+0.4022 Wh`, `+1.0656%`)
- Flight `271` (`R6`, `0 g`, `184.7 s`): `18.3529` → `18.5354 Wh` (`+0.1825 Wh`, `+0.9944%`)
- Flight `269` (`R6`, `500 g`, `201.5 s`): `19.9150` → `20.1128 Wh` (`+0.1979 Wh`, `+0.9937%`)
- Flight `267` (`R1`, `500 g`, `152.6 s`): `16.6564` → `16.8066 Wh` (`+0.1502 Wh`, `+0.9018%`)

**Engineering Takeaway for Phase 3:** For operational flights (`195` flights $\le 500\text{ g}$), current-offset sensitivity is small and well bounded: **mean shift `+0.065%` (max `1.07%`)** for per-flight baseline correction, **`+0.85%`** under the worst-case constant `A1` bound, and **`-0.19%`** for active motor-on trimming ($I \ge 5\text{ A}$). By contrast, for low-current ground ancillary tests (`A2`, `A3`), the `-0.1516 A` bias shifts measured energy by `+11.4%` to `+44.0%`, making same-day `A1` subtraction essential before citing `A2`/`A3` motor-idle baselines. Phase 3 should use **active motor-on per-flight offset-corrected energy** (`energy_active_per_flight_offset_corr_wh`, mean `21.1816 Wh`) as its primary target and include a $\pm 1\%$ sensor-offset sensitivity band.

---

## Task 2 – Flight Split Audit & Route-Generalization Proposal (Summary)

Full per-flight assignments and 4-factor distribution matrices (`route`, `payload`, `speed`, `altitude`) are provided in:
- `02_Datasets/CMU_Drone_Dataset/processed/route_split_audit.csv`
- `02_Datasets/CMU_Drone_Dataset/metadata/route_generalization_evaluation_proposal.md`

Key audit findings:
1. **Version 1 (`flight_split_proposal.csv`) preserved verbatim** (`train 143 / val 26 / test 26`; SHA-256 unchanged). Version 1 achieves clean payload (`0/250/500 g`) and altitude (`25/50/75/100 m`) stratification with zero flight-level leakage, **but cannot evaluate route generalization** because `R1` accounts for `181/195` (`92.8%`) of usable flights — placing `26/26` validation flights and `24/26` test flights inside `R1` (only 2 `R6` flights appear in `test`, and `0` from `R2–R5, R7`).
2. **Version 2 Route-Generalization Protocol (Complementary to Version 1 — never replaces it):**
   - **Protocol 2A (Primary Route-Transfer Stress Test — Pooled OOD Non-`R1` Holdout):** Train (`146`) and Validate (`35`) strictly on `R1` (`181` flights); Test strictly on all `14` unseen non-`R1` operational flights (`R2: 1`, `R3: 1`, `R4: 1`, `R5: 4`, `R6: 5`, `R7: 2`).
   - **Protocol 2B (Exploratory LORO Fold — `R6` Holdout, `n = 5`):** Tests generalization to an ~73% longer track (`~836 m` vs. `~483 m`) spanning all three payloads (`0/250/500 g`), explicitly caveated for small sample size (`n = 5`).
   - **Protocol 2C (Exploratory LORO Fold — `R5` Holdout, `n = 4`):** Tests altered starting-point geometry (`~547 m`), explicitly caveated as **`0 g` only** (`4–8 m/s`, `25–50 m`).
   - **Explicitly Infeasible Standalone LORO Folds (NOT manufactured):** Holding out `R1` (`181` flights) leaves only `14` heterogeneous training flights; `R7` has only `n = 2` (multi-altitude stepped profile `"25-50-100-25"`, Flight `278` has a `5.28 s` gap — case study only); `R2`, `R3`, `R4` have `n = 1` each (`0 g, 4 m/s, 25 m` — statistically unusable as standalone LORO folds).

---

## Task 3 – Wind Measurement Methodology & Ambient Wind Feasibility Audit (`VERIFIED`)

### 3.1 Conceptual & Telemetry Definitions (from `raw/README.txt` & Rodrigues et al. 2021)
In UAV aerodynamics, three distinct velocity vectors must never be conflated:
1. **Ambient Meteorological Wind ($\mathbf{w}_{\text{amb}}$):** Background atmospheric horizontal wind velocity relative to the Earth surface (e.g., ERA5 `u10/v10`, `u100/v100` in m/s at ~31 km / hourly grid resolution). **NOT directly measured in the CMU dataset.**
2. **Drone Ground Velocity ($\mathbf{v}_{\text{ground}}$):** Inertial velocity of the aircraft relative to the Earth surface, measured by the MicroStrain `3DM-GX5-45` GNSS/INS (`velocity_x`, `velocity_y`, `velocity_z`).
   - **Important Frame Audit Discovery:** Although `README.txt` mentions NED at takeoff, empirical verification against WGS84 GPS position derivatives across all `181` `R1` flights proves that CSV `velocity_x/y/z` is logged in the **aircraft body frame** (`velocity_y` is forward cruise velocity `+4` to `+10 m/s`; `velocity_x` is lateral velocity `~0 m/s`), and rotating `(velocity_x, velocity_y, velocity_z)` by the quaternion rotation matrix `R(orientation_x, y, z, w)` aligns with **world ENU** (`rx → East`, `ry → North`, median Pearson $r = 0.931$ across `181` flights — consistent with ROS REP-103 `nav_msgs/Odometry`).
3. **Drone-Relative Airflow ($\mathbf{v}_{\text{rel,air}}$):** Local airflow passing through the UAV-mounted FT Technologies `FT205` 2D ultrasonic anemometer (`wind_speed` in `m/s`, `wind_angle` in magnetic degrees `[0, 360]`), which physically combines:
   $$\mathbf{v}_{\text{anem,2D}} = \Pi_{\text{2D,tilted}(\phi,\theta)}\!\Big(\mathbf{w}_{\text{amb}} - \mathbf{v}_{\text{ground}} - \boldsymbol{\omega} \times \mathbf{r}_{\text{anem}} + \mathbf{v}_{\text{rotor\_wash}}(\text{thrust}, \mathbf{v})\Big)$$

### 3.2 Empirical Test: Can Ambient Wind Be Estimated Defensibly from CMU Telemetry?
**Conclusion: NO (`ambient_wind_recovery_defensible = False`).**

To test whether quaternion attitude, GNSS/INS ground velocity, and FT205 readings allow defensible recovery of $\mathbf{w}_{\text{amb}}$, we rotated body velocity to ENU via `R(q)`, applied Pittsburgh's 2019 magnetic declination (`-9.0° W`) to `wind_angle`, computed the 2D kinematic inversion $\hat{\mathbf{w}}_{\text{amb}} = \mathbf{u}_{\text{rel,from}} - \mathbf{v}_{\text{ground}}$, and measured **consistency across the 3 compass legs (`~63° ENE`, `~206° SSW`, `~343° NNW`) of each 3-minute triangular `R1` flight (`n = 181`)**. If ambient wind were recoverable, the 3 legs of the same 3-minute flight should agree closely. Instead, the raw data show severe systematic failure:

| Diagnostic Metric (Across `n = 181` `R1` Flights $\le 500\text{ g}$) | Observed Empirical Value | Physical Meaning |
|---|---|---|
| **Closed-loop cruise excess airspeed** `mean(wind_speed - ground_speed)` | **100.0% (`181/181`) strictly positive**; mean **`+1.373 m/s`** (median `+1.208`, range `+0.285` to `+4.621 m/s`) | Steady ambient wind cancels around a closed triangle; a universal `+1.37 m/s` positive bias proves unmodeled **rotor-induced inflow / fuselage flow speedup** (corroborating Rodrigues et al. 2021 usage notes). |
| **Hover (`H`, 3 m AGL, `gspd ≈ 0.1 m/s`) apparent `wind_speed`** | **`1.890–2.689 m/s`** (vs. `0.091–0.147 m/s` in `A1` motors-off ground tests, `0.228–0.303 m/s` in `A3` props-idle) | Direct proof of `~2 m/s` rotor-induced inflow contamination at zero horizontal ground speed. |
| **3-Leg Estimated Ambient Wind Max Discrepancy** (`max_leg_diff_ms`) | Median **`4.699 m/s`**, Mean **`5.169 m/s`** (min `1.760`, max **`18.982 m/s`**) | Within a single 3-minute flight, the inverted "ambient wind" shifts by `~5 m/s` depending on heading — larger than typical ambient winds themselves! |
| **Speed-Scaling of 3-Leg Discrepancy** (`4 → 12 m/s`) | `4 m/s`: `3.71 m/s` → `6 m/s`: `4.02` → `8 m/s`: `4.39` → `10 m/s`: `4.88` → **`12 m/s`: `6.25 m/s` median (`7.30 m/s` mean)** | Error grows monotonically with forward cruise speed and **forward pitch tilt** (median 95th-pct cruise tilt **`19.84°`**, max 95th-pct **`29.49°`**, peak **`45.01°`**). |

**Four Structural Reasons Ambient Wind Recovery Is Underdetermined:**
1. **2D sensor on a tilting 3D airframe (up to `30°–45°` tilt):** The FT205 measures only the 2D airflow projection in its tilted plane; vertical rotor downwash and climb/descent velocity ($v_z$) leak into the 2D reading via $\sin\theta$, while horizontal airspeed is attenuated by $\cos\theta$ (2 measured components for 3 unknown airflow axes).
2. **Uncharacterized rotor downwash & flow-distortion map:** Thrust-dependent induced inflow (`~2 m/s` in hover; `+1.08` to `+1.82 m/s` excess in cruise) has no wind-tunnel calibration table in the dataset.
3. **Missing mounting & alignment metadata:** `README.txt` omits the 3D lever arm $\mathbf{r}_{\text{anem}}$ (needed for $\boldsymbol{\omega} \times \mathbf{r}$), exact FT205-to-IMU angular alignment matrix, and magnetic declination / compass calibration handling.
4. **ROS `ApproximateTime` asynchronous pairing (~`0.12–0.21 s` jitter):** Merging filtered 10 Hz FT205 UART packets with 10 Hz MicroStrain Kalman states without synchronized hardware timestamps creates maneuver-dependent phase error.

### 3.3 Mandatory IMDLO Modeling Policy (Enforcing Decision D5)
- **Retain CMU `wind_speed` and `wind_angle` strictly as separate drone-relative airflow variables** (`rel_airflow_speed_ms`, `rel_airflow_angle_deg`) representing local aerodynamic inflow experienced by the airframe during empirical calibration.
- **DO NOT substitute CMU anemometer readings (or any inverted proxy) for ERA5 ambient meteorological wind (`u10/v10`, `u100/v100`).** In Phase 3, when projecting calibrated M100 power equations onto Tiruchirappalli ERA5 ambient wind fields, aerodynamic airspeed shall be computed forward from ERA5 ambient wind + planned mission ground velocity vector ($\mathbf{v}_{\text{air,planned}} = \mathbf{v}_{\text{ground,planned}} - \mathbf{w}_{\text{ERA5}}$), with explicit documentation of the domain-transfer uncertainty between onboard FT205 relative airflow and mesoscale ERA5 ambient wind.

---

## Task 4 – Reconciliation of Identified Inconsistencies (`VERIFIED`)

### 4.1 Hover Mean Energy: `12.163 Wh` vs. `17.038 Wh` (Plus Flight `76` Audit)
Reproducible re-integration directly from `raw/flights.zip` (`flights/221.csv`–`224.csv` and `flights/76.csv`) yields:

| Flight ID | Route | Payload (`g`) | Duration (`s`) | Active Duration (`s`) | Mean Power (`W`) | **Original Signed Trap. Energy (`Wh`)** | **Active $I \ge 5\text{ A}$ Energy (`Wh`)** | **Per-Flight Offset-Corr. Energy (`Wh`)** |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `221` | `H` | `0` | `121.20` | `121.20` | `460.74` | **`15.5084`** | `15.5084` | `15.5092` |
| `222` | `H` | `0` | `142.40` | `139.60` | `472.10` | **`18.6842`** | `18.6501` | `18.5166` |
| `223` | `H` | `0` | `128.40` | `122.10` | `457.00` | **`16.3119`** | `16.2734` | `16.1930` |
| `224` | `H` | `0` | `176.61` | `131.80` | `359.85` | **`17.6462`** | `17.6133` | `17.6462` |
| **Hover Mean (`n = 4`)** | **`H`** | **`0`** | **`142.15`** | **`128.68`** | **`437.42`** | **`17.0377` (`17.038`)** | **`17.0113`** | **`16.9663`** |
| `76` *(Outlier)* | `R1` | `750` | `243.30` | `160.39` | `381.97` | **`25.8418` (`25.842`)** | `25.8210` | `25.9333` |

- **Resolved Value (`VERIFIED`):** Hover (`H`, `n = 4`, all `0 g`) mean trapezoidal energy is **`17.0377 Wh` (`17.038 Wh`)** (`active`: `17.0113 Wh`, mean power `437.42 W`). Flight `76` (`750 g`) total energy is **`25.8418 Wh`** (`active`: `25.8210 Wh`, mean power `381.97 W`).
- **Root Cause & File Audit:** Both `02_Datasets/CMU_Drone_Dataset/processed/flight_energy_summary.csv` and `02_Datasets/CMU_Drone_Dataset/metadata/CMU_DATASET_INSPECTION_REPORT.md` already contained the exact verified values (`17.038 Wh` for Hover; `25.842 Wh` for Flight `76`; `0 g` payload for Hover and Ancillary). The erroneous numbers (`12.163 Wh` / `328.34 W` for Hover; `16.597 Wh` / `476.33 W` for Flight `76`; `0–500 g` payload label for Hover/Ancillary) appeared **solely as transcription errors in the Phase 2.2 conversational completion message** and exist nowhere in workspace files (`0` matches across all repository files).
- **Remaining Uncertainty:** None on the numerical integration; minor `~0.4%` (`-0.071 Wh`) offset-correction uncertainty on Hover Flights `222–223` due to absent pre-takeoff standby rows (documented in Section 1.3).

### 4.2 Accompanying Publication Article Number: `150` vs. `155`
- **Resolved Value (`VERIFIED`):** **Article number `155`** — Rodrigues, T. A., Patrikar, J., Choudhry, A., Feldgoise, J., Arcot, V., Gahlaut, A., Lau, S., Moon, B., Wagner, B., Matthews, H. S., Scherer, S., & Samaras, C. (2021). *In-flight positional and energy use data set of a DJI Matrice 100 quadcopter for small package delivery*. ***Scientific Data*, Volume 8, Article 155**. DOI: `https://doi.org/10.1038/s41597-021-00930-x`.
- **Verification Evidence:** Confirmed against publisher and indexing records (Nature *Scientific Data*, OSTI, ResearchGate, PubMed Central).
- **Root Cause & File Audit:** All repository documents (`CMU_DATASET_SOURCE_REGISTER.md`, `DATASET_SPECIFICATION.md`, `RESEARCH_REFERENCE_VERIFICATION.md`) already cite ***Scientific Data*, 8, 155** consistently. The string `150` occurred **solely as a typographical error in the Phase 2.2 conversational summary** (`0` occurrences in workspace files).
- **Remaining Uncertainty:** None (`VERIFIED`).

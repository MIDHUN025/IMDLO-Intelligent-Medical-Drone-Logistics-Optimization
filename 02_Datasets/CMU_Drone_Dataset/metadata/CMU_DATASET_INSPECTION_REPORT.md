# IMDLO – CMU DJI Matrice 100 Dataset Inspection Report (Phase 2.2)

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Inspection Date:** 2026-12-28  
**Inspection Script:** `03_Data_Preprocessing/scripts/inspect_cmu_drone_dataset.py`  
**Derived Summary Tables (`processed/`):**
- `02_Datasets/CMU_Drone_Dataset/processed/flight_energy_summary.csv` (all 209 flights)
- `02_Datasets/CMU_Drone_Dataset/processed/flight_split_proposal.csv` (leak-free flight-level train/val/test split)
- `02_Datasets/CMU_Drone_Dataset/processed/inspection_summary.json`

> **Strict Empirical Payload Boundary (Decision D4):**  
> This dataset supports **empirical payload evidence ONLY up to `500 g` (`0.50 kg`)** (`0 g`, `250 g`, `500 g` factorial design). A single isolated exploratory flight at `750 g` (Flight `76`) exists in `parameters.csv`, but one flight cannot provide empirical calibration or validation. **IMDLO NEVER claims that this dataset empirically validates medical payloads above `500 g` (such as `0.8–2.5 kg` insulated blood units); higher payloads in Phase 3+ must use explicitly documented physics-informed extrapolation with uncertainty and sensitivity analysis.**

---

## 1. File Formats, Folder Structure & Consistency Verification

| Raw File (`02_Datasets/CMU_Drone_Dataset/raw/`) | Format | Verified Structure & Record Counts |
|---|---|---|
| `parameters.csv` | CSV (7 columns) | **209 rows** (1 row per flight ID: `1` through `279`, non-contiguous numbering). Columns: `flight`, `speed`, `payload`, `altitude`, `date`, `local_time`, `route`. |
| `flights.zip` | ZIP archive of CSVs | Contains `flights/` folder with **209 individual CSV files** (`flights/<flight_id>.csv`), **21 columns** each, totaling **257,896 telemetry rows**. Exact 1-to-1 flight ID match with `parameters.csv` (`0` missing in either direction). |
| `flights.csv` | Merged master CSV (28 columns) | Exact merge of `flights.zip` + `parameters.csv`: **257,896 rows**, **209 unique flights**, **0 nulls**. *Schema difference caught:* `local_time` in `parameters.csv` is renamed **`time_day`** in `flights.csv`. |
| `raw_files.zip` | ZIP archive of ROS v2.0 `.bag` files | Contains **207 `.bag` files** (`raw/<flight_id>/raw.bag`, topics `/anemometer`, `/battery`, `/imu/data`, `/nav/odom`). Two flights (`278`, `279`, route `R7`) lack raw `.bag` archives but have complete CSV telemetry in `flights.zip` and `flights.csv`. |
| `README.txt` | Plain text codebook (524 lines) | Author documentation specifying sensor hardware, units, coordinate frames, route codes, and ROS message definitions. |

---

## 2. Verified Available vs. Unavailable Measurements

### 2.1 Available Telemetry Columns (21 Columns per Flight CSV — `VERIFIED`)

| Category | Exact Column Names | Verified Unit & Frame (from `README.txt` + Data Audit) |
|---|---|---|
| **Timestamp** | `time` | Elapsed seconds (`s`) from recording start (`t_0 = 0.0 s`) |
| **Electrical Power** | `battery_voltage`, `battery_current` | Volts (`V`, positive ~`21–25 V` 6S LiPo), Amperes (`A`, positive when discharging in CSV; note ROS `.bag` uses negative discharge) |
| **Onboard Airflow / Wind** | `wind_speed`, `wind_angle` | **Airspeed** (`m/s`) measured by FT205 ultrasonic anemometer; **magnetic angle** (`deg`, `[0, 360]`) of air flowing through anemometer relative to North *(not ambient meteorological wind speed directly — includes drone ground motion & rotor downwash!)* |
| **GNSS Position** | `position_x`, `position_y`, `position_z` | Longitude (`deg`, ~`-79.78°`), Latitude (`deg`, ~`40.46°`), Altitude (`m AMSL`, ~`269–370 m`) |
| **Attitude (Quaternion)** | `orientation_x`, `orientation_y`, `orientation_z`, `orientation_w` | Unit quaternion in NED frame |
| **Ground Velocity** | `velocity_x`, `velocity_y`, `velocity_z` | Ground velocity components (`m/s`, NED frame) |
| **IMU Angular Rates** | `angular_x`, `angular_y`, `angular_z` | Angular velocity (`rad/s`) |
| **IMU Linear Acceleration** | `linear_acceleration_x`, `linear_acceleration_y`, `linear_acceleration_z` | Linear acceleration (`m/s²`, `z ≈ -9.81 m/s²` at rest) |

### 2.2 Explicitly Absent Measurements (Confirmed NOT Present — Never Assumed)
- **No ambient meteorological variables:** Ambient air temperature ($T$), barometric/surface pressure ($p$), relative humidity, air density ($\rho$), and precipitation are **absent** from all CSV files and ROS bags.
- **No internal battery BMS states:** Battery State-of-Charge (`SoC %`), individual cell voltages, battery pack temperature, and battery cycle/age metadata are **absent**.
- **No motor/ESC signals:** Individual rotor RPM and ESC PWM commands are **absent**.

---

## 3. Flight Counts, Route Composition & Payload Distribution

### 3.1 Flight Breakdown by Route & Usability (All 209 Flights)

| Category / Route | Flight Count | Usability Classification | Modeling Role in Phase 3 |
|---|---:|---|---|
| **Operational Delivery Routes (`R1–R7`), `payload <= 500 g`** | **195** *(194 clean + 1 gap warning: Flight `278`)* | `USABLE_OPERATIONAL_LE500G` (194) + `USABLE_WITH_GAP_WARNING` (1) | **Primary empirical calibration & validation set** (`R1: 181`, `R2: 1`, `R3: 1`, `R4: 1`, `R5: 4`, `R6: 5`, `R7: 2`) |
| **Hover Tests (`H`, 3 m AGL, `0 g`)** | **4** *(Flights `221–224`)* | `USABLE_HOVER_TEST` | Dedicated hover-power baseline reference (separated from cruise delivery splits) |
| **Ancillary Ground Tests (`A1, A2, A3`, `0 g`)** | **9** *(Flights `211–219`)* | `ANCILLARY_GROUND_TEST` | Avionics/no-load ground power reference only (excluded from flight models) |
| **Single Exploratory Heavy Flight (`R1`, `750 g`)** | **1** *(Flight `76`)* | `OUTLIER_GT500G_DIAGNOSTIC_ONLY` | Isolated diagnostic check only (**strictly excluded from empirical training/validation per D4**) |
| **Total Flights** | **209** | — | `10.755` total recorded hours (`8.123` active motor-on hours), `94.805 km` 2D horizontal distance (`117.247 km` 3D path) |

### 3.2 Payload Distribution (`parameters.csv`)

| Payload Mass (`g`) | All Flights (`n = 209`) | Usable Operational Flights $\le 500\text{ g}$ (`n = 195`) | Empirical Status (Decision D4) |
|---:|---:|---:|---|
| `0 g` | 80 *(incl. 9 ancillary + 4 hover)* | **67** | Empirically supported |
| `250 g` | 62 | **62** | Empirically supported |
| `500 g` | 66 | **66** | Empirically supported (upper empirical boundary) |
| `750 g` | 1 *(Flight 76 only)* | **0** *(isolated)* | **Insufficient ($n=1$); NOT empirically validated** |

---

## 4. Measured Electrical Energy Calculation (Trapezoidal Integration in Wh)

### 4.1 Mathematical Formula & Units
For each flight with $N$ timestamped samples $(t_k, V_k, I_k)$ in seconds, Volts, and Amperes, instantaneous electrical power is $P_k = V_k \cdot I_k$ (Watts), and integrated electrical energy in Watt-hours (`Wh`) is computed via **trapezoidal numerical integration**:
$$E_{\text{trap}}\;(\text{Wh}) = \sum_{k=1}^{N-1} \frac{P_k + P_{k+1}}{2} \cdot \frac{t_{k+1} - t_k}{3600}$$
We also computed left-Riemann rectangular integration ($E_{\text{rect}}$) and active motor-on energy ($E_{\text{active}}$, intervals with $I \ge 5\text{ A}$ to separate ground-idle standby from airborne consumption).

### 4.2 Empirical Energy Results Across the 195 Usable Operational Flights ($\le 500\text{ g}$)

| Payload Group | Usable Flights | Mean Total Energy (`Wh`) | Mean Active Energy (`Wh`, $I \ge 5\text{ A}$) | Mean Power (`W`) | Mean 2D Distance (`m`) |
|---|---:|---:|---:|---:|---:|
| **`0 g`** | 67 | `19.149` | `19.109` | `363.34` | `482.6` |
| **`250 g`** | 62 | `21.434` *(+11.9%)* | `21.400` | `412.88` | `483.7` |
| **`500 g`** | 66 | `23.080` *(+20.5%)* | `23.045` | `437.48` | `483.7` |
| **All Usable $\le 500\text{ g}$** | **195** | **`21.206`** *(min `12.991`, median `20.682`, max `37.747`)* | **`21.170`** | — | ~`483` |
| *Reference: Hover (`H`, `0 g`)* | 4 | `17.038` *(range `15.51–18.68`)* | — | — | Stationary (3 m AGL) |
| *Diagnostic Outlier: Flight 76 (`750 g`)* | 1 | `25.842` | — | — | Single sample — NOT for calibration |

- **Trapezoidal vs. Rectangular Agreement:** Maximum relative difference across all 195 operational flights is **`0.5101%`**, confirming dense sampling stability while retaining trapezoidal integration for accuracy across irregular $\Delta t$.
- **Assumptions & Exclusions Documented:**
  1. Positive `battery_current` in CSV represents battery discharge (`V × A > 0`).
  2. Small negative standby current readings (`-0.33 A` to `0 A`, Mauch PL-200 Hall zero-offset) cause a negligible ~`0.036 Wh` (~0.17%) difference between raw total energy (`21.206 Wh`) and active motor-on energy (`21.170 Wh`); Phase 3 preprocessing will explicitly handle pre-takeoff/post-landing idle trimming and flight-phase segmentation (climb, cruise, hover, descent).
  3. Measured flight distances average only ~`483 m` (triangular test loop), confirming that Phase 3 must model **power rates (`W`) or energy per unit distance (`Wh/m`) by flight phase** rather than directly regressing whole-flight `Wh` for 5–35 km Tiruchirappalli missions.

---

## 5. Proposed Leak-Free Flight-Level Train / Validation / Test Split (`RANDOM_SEED = 42`)

Saved in `02_Datasets/CMU_Drone_Dataset/processed/flight_split_proposal.csv`:
- **Zero Data Leakage Rule:** Splits are assigned strictly at the **entire flight level** (`flight_id` is indivisible). No telemetry rows from any single flight ever appear in more than one split.
- **Stratification:** The 195 usable operational flights ($\le 500\text{ g}$) are stratified by `(payload_g, altitude_cmd_raw)` (~70% / 15% / 15%) using `RANDOM_SEED = 42`:

| Partition | Total Flights | `0 g` | `250 g` | `500 g` | `750 g` | Purpose |
|---|---:|---:|---:|---:|---:|---|
| **`train`** | **143** (73.3% of op.) | 49 | 46 | 48 | 0 | Phase 3 model calibration / training |
| **`val`** | **26** (13.3% of op.) | 9 | 8 | 9 | 0 | Hyperparameter / model selection |
| **`test`** | **26** (13.3% of op.) | 9 | 8 | 9 | 0 | Held-out empirical evaluation ($\le 500\text{ g}$) |
| `reference_hover_only` | **4** | 4 | 0 | 0 | 0 | Dedicated hover-power baseline check (`H`) |
| `reference_ancillary_only` | **9** | 9 | 0 | 0 | 0 | Avionics/Hall zero-offset reference (`A1–A3`) |
| `diagnostic_outlier_750g_only` | **1** | 0 | 0 | 0 | 1 | Out-of-range diagnostic check only (never in train/val/test) |
| **Total** | **209** | **80** | **62** | **66** | **1** | — |

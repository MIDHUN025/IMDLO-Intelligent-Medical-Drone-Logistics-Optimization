# IMDLO – CMU DJI Matrice 100 Data Quality Report (Phase 2.2)

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Audit Date:** 2026-12-28  
**Audited Scope:** All 209 flight CSVs (`257,896` rows) in `raw/flights.zip`, merged `raw/flights.csv`, `raw/parameters.csv`, `raw/raw_files.zip`, and `raw/README.txt`.  
**Raw Preservation Check:** 100% of raw files verified intact against Figshare MD5 and local SHA-256 (`0` modifications).

---

## 1. Global Data Quality Scorecard

| Quality Dimension | Observed Result | Severity | Impact & Phase 3 Handling Plan |
|---|---|---|---|
| **Missing values (`NaN`)** | **`0`** across all 21 telemetry columns (`flights.zip`) and all 28 columns (`flights.csv`) | None (`PASS`) | Zero imputation required for raw telemetry. |
| **Exact duplicate rows** | **`0`** across all 257,896 rows | None (`PASS`) | Clean time-series records. |
| **Duplicate timestamps (`dt == 0`)** | **`0`** across all 209 flights | None (`PASS`) | Strictly positive time increments throughout. |
| **Non-monotonic timestamps (`dt < 0`)** | **`0`** across all 209 flights | None (`PASS`) | All flights strictly chronologically ordered. |
| **Invalid battery voltage (`<= 0 V` or `> 33 V`)** | **`0`** across all 257,896 rows | None (`PASS`) | All voltages fall cleanly within 6S LiPo operating range (~`19–25.5 V`). |
| **Invalid wind bounds (`speed < 0` or `angle ∉ [0, 360]`)** | **`0`** across all 257,896 rows | None (`PASS`) | Sensor range clean (physical airspeed/downwash caveats noted below). |
| **GPS position jumps (`>= 200 m/step`)** | **`0`** across all 257,896 rows | None (`PASS`) | Smooth GNSS/INS trajectory integration. |
| **Sampling frequency & telemetry gaps** | Median `dt = 0.12 s` (**`8.33 Hz`**), Mean `dt = 0.1502 s` (`6.66 Hz`), p5–p95 `0.09–0.21 s`; **`10` gaps `> 1.0 s`**, **`1` gap `> 5.0 s`** (`max dt = 5.28 s` in Flight `278`, Route `R7`) | Low–Moderate (`WARN`) | Actual effective rate (~`6.7–8.3 Hz`) is slightly faster than the nominal "approx. 5 Hz" in `README.txt`, with irregular jitter. Flag Flight `278` (`USABLE_WITH_GAP_WARNING`) and apply gap-aware integration/segmentation in Phase 3. |
| **Negative `battery_current` rows (Hall sensor DC zero-offset)** | **`29,031` rows** (`11.26%` of all rows) across `185` flights have slightly negative current, **all strictly between `-0.326 A` and `0.0 A`** (`0` rows `< -1.0 A`) | **Moderate (`IMPORTANT FINDING`)** | Ground-idle `A1` tests (Flights `211–213`, motors off, no propellers) measure `-0.132 A` to `-0.170 A` mean current, proving a **`~-0.15 A` Hall-effect DC zero-offset** in the Mauch PL-200 (`ACS758-200U`) during ground standby. Phase 3 must trim ground-idle segments ($I < 5\text{ A}$) and evaluate zero-offset calibration sensitivity. |
| **Metadata schema & format inconsistencies** | (1) `parameters.csv` uses `local_time`, while `flights.csv` uses **`time_day`**.<br>(2) `altitude` mixes numeric values (`25, 50, 75, 100, 0, 3`) with string **`"25-50-100-25"`** (Flights `278–279`, Route `R7`).<br>(3) `local_time` anomalies on Flight `108` (`22:31` amid morning flights) and Flight `150` (`3:10` between `15:03` and `15:17` — 12h/24h typo).<br>(4) `README.txt` line 524 writes `20190704 - 20191024` instead of `2019-04-07` to `2019-10-24`. | Low (`DOCUMENTED`) | Parse `altitude` safely as string/categorical + numeric cruise altitude; never rely on `local_time` alone without cross-checking flight sequence; standardize column access to `flights.zip` + `parameters.csv`. |
| **Missing ROS `.bag` files** | `raw_files.zip` contains `207` `.bag` files; Flights **`278` and `279`** lack `.bag` archives (complete CSVs exist in `flights.zip` & `flights.csv`). | Low (`DOCUMENTED`) | No impact on CSV-based Phase 3 modeling. |

---

## 2. Critical Domain-Transfer & Physical Limitations (For Phase 3 & Decision D4/D5)

1. **Empirical Payload Ceiling (`500 g` — Decision D4):**
   - Only `0 g` (`n = 67`), `250 g` (`n = 62`), and `500 g` (`n = 66`) have statistical replication among operational flights.
   - Flight `76` (`750 g`) is a single exploratory outlier (`n = 1`) and is isolated in `diagnostic_outlier_750g_only`.
   - **Never claim CMU experimentally validates `0.8–2.5 kg` insulated blood delivery payloads.** Phase 3 must strictly separate empirically validated $\le 500\text{ g}$ results from physics-extrapolated $> 500\text{ g}$ results.
2. **Anemometer Measures Relative Airspeed, Not Ambient Wind (Decision D5):**
   - `README.txt` explicitly defines `wind_speed` as **airspeed** through the under-mounted FT205 ultrasonic anemometer and `wind_angle` as magnetic inflow angle relative to North — meaning measurements combine ambient wind, drone forward velocity, and rotor downwash turbulence.
   - This directly informs Decision D5's mandatory Phase 3 investigation comparing **CMU onboard anemometer readings** against **ERA5 regional (~31 km) ambient wind estimates**.
3. **Absent Environmental State Variables:**
   - No temperature, pressure, or precipitation telemetry was recorded in the Pittsburgh 2019 campaign; Phase 3 must introduce physics-based air-density ($\rho = p/(R_d T)$) adjustments when transferring M100 power calibration to hot tropical Tiruchirappalli conditions.
4. **Short Triangular Test Loops vs. District Medical Legs:**
   - Mean horizontal distance per CMU flight is `483 m` (~`3 min` duration), whereas Tiruchirappalli inter-facility medical trips span `2–35+ km`. Phase 3 must model **phase-segmented power draw (`W`)** (takeoff/climb, steady cruise, hover, descent/landing) rather than raw flight-level `Wh`.

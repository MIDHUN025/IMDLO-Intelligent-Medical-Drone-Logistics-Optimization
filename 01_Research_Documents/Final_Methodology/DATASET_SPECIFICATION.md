# IMDLO – Dataset Specification and Verification

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Phase:** Phase 1 – Final Research Audit (`APPROVED WITH OPEN VERIFICATION DEPENDENCIES`)  
**Decision Reference:** `docs/APPROVED_RESEARCH_DECISIONS.md` (Decisions D1, D4, D5, D6, D7, D8, D9, D10)  
**Final Approved Study Area (D1):** **Tiruchirappalli District, Tamil Nadu, India** *(Cuddalore is NOT the active study area; historical `01_Research_Documents/Project_Proposal/Scope_Approval.docx` preserved unmodified)*  
**Date Updated:** 2026-12-27  

> **Scope Note:** No raw datasets (CMU, ERA5, or Trichy GIS) have been downloaded in Phase 1. All findings are tagged as **`VERIFIED`**, **`PROVISIONAL`**, or **`UNVERIFIED`**.

---

## 1. CMU DJI Matrice 100 Flight Dataset

### 1.1 Official Source, Availability, and License

| Attribute | Specification | Status |
|---|---|---|
| **Dataset Title** | *Data Collected with Package Delivery Quadcopter Drone* | `VERIFIED` |
| **Accompanying Peer-Reviewed Paper** | Rodrigues, T. A., Patrikar, J., et al. (2021). *In-flight positional and energy use data set of a DJI Matrice 100 quadcopter for small package delivery*. *Scientific Data*, 8, 155. DOI: [10.1038/s41597-021-00930-x](https://doi.org/10.1038/s41597-021-00930-x) | `VERIFIED` |
| **Official Repository** | Carnegie Mellon University KiltHub (Figshare): DOI [10.1184/R1/12683453](https://doi.org/10.1184/R1/12683453) | `VERIFIED` |
| **Download Availability** | Public open-access download via KiltHub; distributed as `parameters.csv`, `flights.csv`, `flights.zip` (per-flight CSV logs), and `raw_files.zip` (raw ROS `.bag` archives). | `VERIFIED` |
| **License & Restrictions** | **Creative Commons Attribution 4.0 International (CC BY 4.0)** — permits sharing, copying, adaptation, and reuse with mandatory attribution. | `VERIFIED` |
| **UAV Platform & Battery** | DJI Matrice 100 (M100) quadcopter with Raspberry Pi Zero W running ROS; DJI TB47D / TB48D intelligent flight batteries. | `VERIFIED` |
| **Available Flight Records** | **209 total flights** (195 operational parameter-variation flights + 14 hover/ancillary power tests); ~10.7 flight hours, ~65 km cumulative distance. | `VERIFIED` |

### 1.2 Experimental Factors & Onboard Telemetry Variables

- **Controlled Factors (`VERIFIED`):** Payload mass `{0 g, 250 g, 500 g}` (**upper empirical limit = `500 g`**); cruise altitude `{25 m, 50 m, 75 m, 100 m}`; cruise ground speed `{4, 6, 8, 10, 12 m/s}`.
- **Power / Battery Measurements (`VERIFIED`):** Mauch Electronics PL-200 + 8-ch 17-bit ADC measuring **battery voltage ($V$)** and **battery current ($A$)** directly (~5 Hz ROS `ApproximateTime` synchronized output).
- **Kinematics, Speed & Altitude (`VERIFIED`):** `3DM-GX5-45` GNSS/INS logging 3D position, velocity, orientation, linear acceleration, angular rates (manufacturer accuracy: horizontal $\pm 2\text{ m}$, vertical $\pm 5\text{ m}$, velocity $\pm 0.1\text{ m/s}$, attitude $\pm 2.0^\circ$).
- **Onboard Wind (`VERIFIED`):** `FT Technologies FT205` ultrasonic anemometer (10 Hz native, $\pm 0.1\text{ m/s}$) beneath the airframe measuring relative wind speed and direction. No onboard ambient temperature, pressure, humidity, or precipitation sensors.
- **Exact CSV Header Spellings & Missing-Value Audit (`PROVISIONAL`):** To be audited programmatically after Phase 2 download.

### 1.3 Battery Energy Calculation Feasibility (`VERIFIED`)

Direct electrical energy consumption (Wh) is calculable from timestamped voltage $V_k$ and current $I_k$:
$$E_{\text{rect}}\;(\text{Wh}) = \sum_{k=1}^{N-1} V_k I_k \frac{t_{k+1} - t_k}{3600}, \qquad E_{\text{trap}}\;(\text{Wh}) = \sum_{k=1}^{N-1} \frac{V_k I_k + V_{k+1} I_{k+1}}{2} \cdot \frac{t_{k+1} - t_k}{3600}$$
Trapezoidal integration is preferred due to minor ~5 Hz ROS timestamp jitter; Phase 3 preprocessing will verify current sign conventions, strip ground-idle intervals, and model power rates by flight phase (climb, cruise, hover, descent).

### 1.4 Approved Payload Validation Limits (Decision D4 — `APPROVED WITH VALIDATION LIMITS`)

> **Hard Empirical Boundary:** CMU DJI Matrice 100 supports empirical calibration **only within its documented tested payload range of up to `500 g` (`0.50 kg`)**. **Never claim that CMU experimentally validates `2.5 kg` payload performance.**

- **Diagnostic samples (`0.2–0.8 kg`):** `0.2–0.5 kg` empirically supported; `0.5–0.8 kg` physics-extrapolated.
- **Insulated blood units (`0.8–2.5 kg`):** Entirely above 500 g — requires **physics-informed extrapolation** (momentum/blade-element induced-power mass scaling $P_{\text{induced}} \propto M^{3/2} \rho^{-1/2}$), **documented vehicle/aerodynamic assumptions**, **uncertainty analysis**, **sensitivity experiments**, and **explicit separation** of empirically supported vs. extrapolated predictions in all tables, figures, and conclusions.
- **Contrast with Base Paper (Zhang et al., 2026):** Zhang et al. (Assumption 5, Eq. 16, Sec. 6.2 #3) assumed payload-independent constant energy and explicitly acknowledged omitting payload energy consumption as a limitation, while modeling 10–30 kg heavy-lift urban drones (FlyCart100, Fengzhou 90, Ark 40). IMDLO explicitly models payload- and weather-dependent energy within documented validation boundaries (Decisions D4 & D10).

---

## 2. ERA5 Historical Weather Reanalysis Data (Decision D5 — `APPROVED`)

### 2.1 Official Source, Two-Year Split & Leakage Prevention

| Attribute | Approved Specification | Status |
|---|---|---|
| **Dataset / ID** | *ERA5 hourly data on single levels from 1940 to present* (`reanalysis-era5-single-levels`) | `VERIFIED` |
| **Publisher & Portal** | ECMWF / Copernicus C3S via [https://cds.climate.copernicus.eu](https://cds.climate.copernicus.eu) | `VERIFIED` |
| **Spatial / Temporal Resolution** | $0.25^\circ \times 0.25^\circ$ (~31 km; ~4–6 grid cells over Tiruchirappalli); **hourly UTC** | `VERIFIED` |
| **Historical Range & License** | Jan 1940 – present (~5-day latency; last ~3 months preliminary ERA5T); **CC BY 4.0** | `VERIFIED` |
| **Approved 2-Year Chronological Split (D5)** | **Two complete calendar years** (outside ERA5T latency):<br>• **Year 1:** Wind-uncertainty calibration & operational planning.<br>• **Year 2:** Independent **out-of-sample historical weather replay**.<br>• **Zero Leakage Rule:** Strict chronological boundary; zero Year 2 statistics may inform Year 1 calibration or base/scheduler parameters. | **`APPROVED`** (D5) |
| **Download Procedure** | CDS account + manual web license acceptance + `cdsapi>=0.7.7` with standalone Personal Access Token in `%USERPROFILE%\.cdsapirc` (no legacy UID), chunked monthly over Tiruchirappalli bounding box (`PROVISIONAL` `[11.6, 78.0, 10.2, 79.3]`). | `VERIFIED` |

### 2.2 Approved Required Variables (7 Variables — Decision D5)

| # | Variable | CDS API Name | Short Name | SI Unit | Role in IMDLO | Status |
|---|---|---|---|---|---|---|
| 1 | 10m u-component of wind | `10m_u_component_of_wind` | `u10` | $\text{m s}^{-1}$ | Lower boundary-layer wind vector | `VERIFIED` / `APPROVED` |
| 2 | 10m v-component of wind | `10m_v_component_of_wind` | `v10` | $\text{m s}^{-1}$ | Lower boundary-layer wind vector | `VERIFIED` / `APPROVED` |
| 3 | 100m u-component of wind | `100m_u_component_of_wind` | `u100` | $\text{m s}^{-1}$ | Cruise-altitude wind vector (10–100 m vertical interpolation) | `VERIFIED` / `APPROVED` |
| 4 | 100m v-component of wind | `100m_v_component_of_wind` | `v100` | $\text{m s}^{-1}$ | Cruise-altitude wind vector | `VERIFIED` / `APPROVED` |
| 5 | 2m temperature | `2m_temperature` | `t2m` | $\text{K}$ | Convert to $^\circ\text{C}$; air density $\rho$ & thermal derating | `VERIFIED` / `APPROVED` |
| 6 | Total precipitation | `total_precipitation` | `tp` | $\text{m}$/h | Convert to $\text{mm h}^{-1}$; rain fly/no-fly safety rules | `VERIFIED` / `APPROVED` |
| 7 | Surface pressure | `surface_pressure` | `sp` | $\text{Pa}$ | Air density $\rho = p / (R_d T)$ for multirotor lift power | `VERIFIED` / `APPROVED` |

### 2.3 Weather-to-Mission Alignment & Mandatory ERA5 vs. CMU Wind Investigation (D5)
- **Alignment (`PROVISIONAL`):** Convert IST (`UTC+05:30`) mission timestamps to UTC; linear temporal interpolation for instantaneous variables (`u10`, `v10`, `u100`, `v100`, `t2m`, `sp`), hourly bin lookup for `tp`; bilinear spatial interpolation over surrounding $0.25^\circ$ nodes; vertical interpolation to UAV cruise height $h_{\text{cruise}}$; vector projection onto both outbound ($\theta$) and return ($\theta + \pi$) bearings from the **same weather realization** to preserve round-trip wind correlation.
- **Mandatory Investigation (Decision D5):** Phase 3 must explicitly quantify and document differences between **ERA5 regional mesoscale (~31 km hourly) wind estimates** and **CMU onboard ultrasonic anemometer (~5–10 Hz point, rotor-affected) wind readings**, preventing silent domain-shift errors when transferring CMU energy models to ERA5-driven Tiruchirappalli missions.

---

## 3. Tiruchirappalli Geographical & Healthcare Infrastructure Data (D1, D6, D7, D8, D10)

- **Final Study Area (D1):** **Tiruchirappalli District, Tamil Nadu, India** (~10°47'N, 78°41'E; ~4,403.83 km² administrative reference; WGS84 `EPSG:4326` storage + UTM Zone 44N `EPSG:32644` metric calculations).
- **Contextual Separation (D10):** Explicitly distinct from Zhang et al.'s (2026) megacity testbed (Guangzhou: 7,434.4 km², 18.978M pop, 87.24% urbanized, 331 hospitals).

| Layer | Authoritative Sources | Reality Class | Role (Decisions D7 & D8) | Status |
|---|---|---|---|---|
| **District & Block Boundaries** | TNGIS (`tngis.org`), ISRO Bhuvan (`bhuvan.nrsc.gov.in`), Survey/Census of India, OSM | `VERIFIED_REAL_FACILITY` / Real GIS | Spatial boundary & accessibility framing | Sources `VERIFIED`; shapefile `PROVISIONAL` |
| **Hospitals, CHCs & PHCs** | `tiruchirappalli.nic.in`, `tnhealth.org`, ABDM HFR (`facility.abdm.gov.in`), `data.gov.in`, OSM | `VERIFIED_REAL_FACILITY` | Demand nodes & **real spatial weighting proxy (D8)** | Sources & anchor facilities `VERIFIED`; coordinates `UNVERIFIED` until Phase 2 |
| **Blood Banks** | e-RaktKosh (`eraktkosh.mohfw.gov.in`), TNSACS (`tnsacs.in`), TN Drugs Control | `VERIFIED_REAL_FACILITY` | Blood supply origins & **real weighting proxy (D8)** | Sources & anchor banks `VERIFIED`; coordinates `UNVERIFIED` until Phase 2 |
| **Population Distribution & Accessibility** | Census of India / block demographics, WorldPop (where available), OSM road network | Real Reference Proxy | **Real geographical weighting for candidate bases (D8)** — prevents circular hotspot fitting on synthetic demand | Sources `VERIFIED`; extraction `PROVISIONAL` |
| **Airspace Restrictions & Elevation** | **DGCA DigitalSky** airspace zones (Tiruchirappalli International Airport red/yellow zones, restricted areas); Copernicus DEM GLO-30 / SRTM / Bhuvan | Real Regulatory / Terrain | Hard screening of hypothetical bases & terrain clearance | Sources `VERIFIED`; extraction `PROVISIONAL` |
| **Candidate Drone Bases** | Rule-generated from real facility hubs, taluk centers, and screened spatial grid candidates | **`HYPOTHETICAL_CANDIDATE_BASE`** | Evaluated across the **3 placement baselines (D7)**: Zhang-inspired adapted baseline, integrated optimized placement, and unoptimized placement | Rule **`APPROVED`** (D6–D8); sites `PROVISIONAL` |

---

## 4. Approved Dependencies (`requirements.txt` — Decision D6)

- **Added & Approved:** `cdsapi>=0.7.7`, `xarray`, `netCDF4`, `geopandas`, `shapely`, `pyproj`, `requests`.
- **Deferred Until Necessary:** `osmnx`, `rasterio`.

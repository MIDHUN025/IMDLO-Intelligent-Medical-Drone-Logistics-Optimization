# IMDLO – Synthetic Medical Demand Specification

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Phase:** Phase 1 – Final Research Audit (`APPROVED WITH OPEN VERIFICATION DEPENDENCIES`)  
**Decision Reference:** `docs/APPROVED_RESEARCH_DECISIONS.md` (Decisions D1, D4, D6, D8, D9, D10)  
**Final Study Area (D1):** **Tiruchirappalli District, Tamil Nadu, India**  
**Status:** **`APPROVED WITH VALIDATION LIMITS`** *(Schema, payload limits, and low/medium/high scenario tiers locked; ready for Phase 4 implementation upon authorization)*  
**Date Updated:** 2026-12-27  

---

> ### Mandatory Scientific Integrity & Non-Forecasting Rules (Decisions D1, D6, D8, D9)
> 1. **100% Synthetic Non-Clinical Data:** Every medical delivery request is synthetically generated, MUST carry **`is_synthetic = True`** and deterministic `random_seed`, contains zero PHI/patient data, and **MUST NEVER be represented as actual patient or hospital dispatch records**.
> 2. **No Synthetic Hotspot Claims (D8):** Do **NOT** claim that spatial clusters/hotspots derived from synthetic demand represent real emergency demand hotspots. Candidate base weighting must rely on verified real facilities, blood banks, population, accessibility, and airspace constraints.
> 3. **No LSTM Demand Forecasting (D9):** Unlike Zhang et al. (2026) — which had 9,415 real 2023 commercial pharmaceutical orders in Guangzhou — actual historical emergency dispatch records for Tiruchirappalli are unavailable. Therefore, **IMDLO does NOT implement LSTM demand forecasting** and instead uses transparent, controlled synthetic stochastic demand generation.

---

## 1. Data Dictionary (10 Core Required Fields + Mandatory Provenance Columns)

| # | Field Name | Data Type | Units / Format | Allowed Values / Constraints | Nullable | Description |
|---|---|---|---|---|---|---|
| 1 | `request_id` | `string` | `REQ_YYYYMMDD_NNNNNN` | Unique primary key per scenario | No | Deterministic unique identifier for each synthetic request. |
| 2 | `origin_facility` | `string` | Verified real facility ID | FK to `VERIFIED_REAL_FACILITY` table; `origin_facility != destination_facility` | No | Pickup location (verified blood bank for blood delivery; rural PHC/clinic for diagnostic sample return). |
| 3 | `destination_facility` | `string` | Verified real facility ID | FK to `VERIFIED_REAL_FACILITY` table; `destination_facility != origin_facility` | No | Delivery target (hospital/PHC for blood; central district lab/hospital for diagnostic sample return). |
| 4 | `request_timestamp` | `datetime` (ISO 8601) | `YYYY-MM-DDTHH:MM:SS+05:30` (IST) | Within Year 1 or Year 2 ERA5 horizon; convertible to UTC | No | Simulated request arrival timestamp. |
| 5 | `medical_category` | `string` (enum) | Categorical code | **Blood:** `whole_blood`, `packed_rbc`, `platelets`, `plasma`<br>**Diagnostics:** `emergency_blood_sample`, `pathology_sample`, `microbiology_sample`, `infectious_swab` | No | Medical payload class governing urgency prior and weight range. |
| 6 | `urgency_level` | `string` (enum) | Ordered priority tier | `CRITICAL`, `HIGH`, `MEDIUM`, `ROUTINE` | No | Clinical priority tier driving rolling-scheduler weighting and deadline SLA. |
| 7 | `deadline` | `datetime` (ISO 8601) | `YYYY-MM-DDTHH:MM:SS+05:30` (IST) | Strictly `deadline > request_timestamp` | No | Clinical SLA target completion timestamp. |
| 8 | `payload_weight` | `float` | Kilograms (`kg`) | **Diagnostic samples:** `[0.2, 0.8]` kg<br>**Insulated blood units:** `[0.8, 2.5]` kg *(Decision D4)* | No | Gross payload mass including medical item(s) and required thermal/bio-hazard container. |
| 9 | `delivery_type` | `string` (enum) | Mission class | `blood_delivery`, `diagnostic_sample_return` | No | Distinguishes outbound blood delivery from reverse-logistics diagnostic sample return. |
| 10 | `return_requirement` | `boolean` | `true` / `false` | Boolean | No | Indicates whether a return payload leg is required (`True` for diagnostic sample return or reusable active blood container retrieval). |
| *11* | `is_synthetic` *(Mandatory — D6)* | `boolean` | Always `true` | Must equal `True` for 100% of records | No | Mandatory non-clinical provenance flag. |
| *12* | `scenario_id` *(Mandatory — D6)* | `string` | `low_demand` \| `medium_baseline` \| `high_demand` | Configured scenario identifier | No | Identifies demand-intensity scenario and weather-year split. |
| *13* | `random_seed` *(Mandatory — D6)* | `integer` | Fixed seed (e.g., `42`) | Non-negative integer | No | Fixed seed guaranteeing reproducible demand generation. |
| *14* | `payload_calibration_regime` *(Mandatory — D4)* | `string` (enum) | `EMPIRICAL_CMU_RANGE` ($\le 0.50\text{ kg}$) \| `PHYSICS_EXTRAPOLATED` ($> 0.50\text{ kg}$) | Strictly derived from `payload_weight <= 0.50` | No | Enforces D4 separation between empirically supported CMU range ($\le 500\text{ g}$) and physics-extrapolated range ($> 500\text{ g}$). |

---

## 2. Bidirectional Mission Classes & Approved Payload Regimes (D3, D4)

1. **Blood Delivery Missions (`delivery_type = "blood_delivery"`):**
   - Verified Tiruchirappalli blood bank (`origin_facility`) → requesting hospital/Taluk GH/CHC/PHC (`destination_facility`).
   - Categories: `whole_blood`, `packed_rbc`, `platelets`, `plasma`.
   - Approved payload range: **`0.8–2.5 kg`** (`PHYSICS_EXTRAPOLATED` — **never claim CMU validates `2.5 kg` performance**).
   - Default `return_requirement = False` (passive/exchangeable cold pouch; optional `True` sensitivity scenario for reusable active thermal box retrieval).
2. **Diagnostic Sample Return Missions (`delivery_type = "diagnostic_sample_return"`):**
   - Rural PHC/UPHC/peripheral clinic (`origin_facility`) → central diagnostic lab / district teaching hospital (`destination_facility`).
   - Categories: `emergency_blood_sample`, `pathology_sample`, `microbiology_sample`, `infectious_swab`.
   - Approved payload range: **`0.2–0.8 kg`** (`0.2–0.5 kg` tagged `EMPIRICAL_CMU_RANGE`; `>0.5–0.8 kg` tagged `PHYSICS_EXTRAPOLATED`).
   - `return_requirement = True` (reverse pickup-and-return transport).

---

## 3. Approved Demand Scenarios & Generation Rules (Decisions D6 & D9)

| Scenario ID | Daily Volume (Tiruchirappalli District) | Purpose | Status |
|---|---|---|---|
| **`low_demand`** | **15–25 requests/day** | Sparse-load benchmark testing base utilization and wind-risk overhead. | `APPROVED` tier (D6) / `PROVISIONAL` exact bounds |
| **`medium_baseline`** | **30–60 requests/day** *(Approved baseline)* | Primary evaluation across Year 1 calibration and Year 2 unseen weather replay. | **`APPROVED`** (D6) |
| **`high_demand`** | **75–110 requests/day** | High-load stress test (surge/monsoon peak) testing urgency preemption, rolling replanning, and 3-way base-placement comparisons (D7). | `APPROVED` tier (D6) / `PROVISIONAL` exact bounds |

- **Temporal Process (`PROVISIONAL`):** Non-Homogeneous Poisson Process (NHPP) with 24-h diurnal multipliers for emergency blood delivery (daytime/evening peak `08:00–22:00 IST`, nocturnal trauma/obstetric floor `22:00–08:00 IST`) and clinic-hour concentration (`08:00–17:00 IST`) for routine/medium diagnostic sample returns.
- **Spatial OD Rules (`PROVISIONAL`):** Weighted strictly by **real verified facility tiers and catchment/population proxies (Decision D8)**; enforce `origin_facility != destination_facility` and minimum Euclidean distance ($\ge 2.0\text{ km}$).
- **Urgency & Clinical SLA Windows (`PROVISIONAL`):**
  - `CRITICAL` (weight 10, ~15%): **20–30 min** (emergency blood).
  - `HIGH` (weight 5, ~25%): **40–60 min** (urgent blood / stat emergency blood sample).
  - `MEDIUM` (weight 2, ~35%): **90–120 min** (standard blood replenishment / pathology / swabs).
  - `ROUTINE` (weight 1, ~25%): **180–240 min** (routine PHC diagnostic batches).
- **Contextual Separation (Decision D10):** Synthetic Tiruchirappalli blood/diagnostic demand (`30–60 req/day`, `0.2–2.5 kg`) is structurally distinct from Zhang et al.'s Guangzhou commercial pharmaceutical dataset (`9,415 orders/year` ≈ `25.8/day`, `0–30+ kg`, 42.3% injections); raw headline figures must never be compared directly without contextual normalization.

---

## 4. Planned Phase 4 `pytest` Integrity Checks

1. Exact presence and non-null validity of all 14 columns (`10 core + 4 provenance/regime`).
2. `is_synthetic == True` for 100% of rows; 100% unique `request_id`.
3. Every `origin_facility` and `destination_facility` exists in `VERIFIED_REAL_FACILITY`, with `origin_facility != destination_facility`.
4. `deadline > request_timestamp` (ISO 8601 IST) for 100% of rows.
5. Payload bounds enforced (`[0.2, 0.8]` kg diagnostics; `[0.8, 2.5]` kg blood) and `payload_calibration_regime` matches `payload_weight <= 0.50`.
6. Deterministic byte-identical reproduction under fixed `random_seed` across `low_demand`, `medium_baseline`, and `high_demand`.

# Tiruchirappalli District – Airspace Restrictions & Preliminary Screening (Phase 2.1)

**Study Area:** Tiruchirappalli District, Tamil Nadu, India  
**Regulatory Framework Referenced:** India **Drone Rules, 2021** (Ministry of Civil Aviation / DGCA DigitalSky)  
**Verification Date:** 2026-12-28  

> ### Mandatory Regulatory Disclaimer
> **This document defines a PRELIMINARY research screening layer ONLY.**  
> **IMDLO does NOT claim operational flight approval, ATC clearance, or legal airspace authorization from DGCA or AAI.** All candidate drone bases are strictly hypothetical research test points. Any real-world UAV operation in Tiruchirappalli requires live verification on the official DGCA DigitalSky Airspace Map and statutory permissions under India's Drone Rules, 2021.

---

## 1. Live Portal Accessibility Finding (Documented Limitation)

- **DGCA DigitalSky Portal (`https://digitalsky.dgca.gov.in/`):** Direct automated HTTPS probe on `2026-12-28` failed TLS certificate verification (`SSLCertVerificationError: certificate has expired`, logged verbatim in `02_Datasets/Trichy_Geography/raw/fetch_manifest.json`). Per strict security and integrity rules, TLS verification was **not** disabled and no authentication/CAPTCHA bypass was attempted.
- **Consequence:** Live downloadable DigitalSky Red/Yellow/Green vector polygons could not be retrieved programmatically in Phase 2.1. Instead, IMDLO implements **preliminary statutory distance buffers** directly from India's **Drone Rules, 2021** around the verified Tiruchirappalli International Airport reference point, and flags this transparently as a Phase 2.1 limitation.

---

## 2. Primary Aviation Constraint: Tiruchirappalli International Airport (`VOTR` / `TRZ`)

| Parameter | Verified Value | Provenance |
|---|---|---|
| **Airport Name** | Tiruchirappalli International Airport | AAI / ICAO / OSM (`relation/18628624`) |
| **ICAO / IATA Codes** | `VOTR` / `TRZ` | Verified |
| **Official ARP Coordinates** | `10°45′56″ N, 078°42′54″ E` (`10.76556° N, 78.71500° E`) | Published AAI / ICAO reference |
| **OSM Aerodrome Centroid Cross-Check** | `10.7634454° N, 78.7209095° E` (`relation/18628624`, ~680 m offset from ARP due to full aerodrome boundary) | Verified (`raw/osm_trichy_airport_and_towns.json`) |
| **Elevation (Copernicus DEM sample at ARP)** | `86.0 m AMSL` | Verified (`raw/copernicus_elevation_samples.json`) |

---

## 3. Statutory Concentric Airspace Screening Rules Applied (India Drone Rules, 2021)

Using metric Euclidean buffers in `EPSG:32644` (WGS 84 / UTM Zone 44N) centered on the VOTR Airport Reference Point (`10.76556° N, 78.71500° E`):

| Distance Band from VOTR ARP | Preliminary Screening Tag | Regulatory Meaning (Drone Rules, 2021) | IMDLO Phase 2.1 Treatment |
|---|---|---|---|
| **0 – 5 km** | `PRELIMINARY_RED_0_5KM_EXCLUDED` | **Red Zone (No-Drone Zone):** Civil UAV flights prohibited without explicit Central Government permission. | **Hard exclusion** for hypothetical candidate drone bases (`0` candidates placed inside 5 km). |
| **5 – 8 km** | `PRELIMINARY_YELLOW_5_8KM_ATC_REQUIRED` | **Inner Yellow Zone:** Controlled airspace requiring prior ATC / DigitalSky permission for any flight. | Retained in candidate pool **only if flagged explicitly** (`CAND_01`: MGMGH at `6.55 km`) so Phase 5/6 can test green-only vs. ATC-authorized central-hub scenarios. |
| **8 – 12 km** | `PRELIMINARY_YELLOW_8_12KM_ATC_OR_60M_CEILING` | **Outer Yellow Zone:** Controlled airspace above 200 ft (~60 m) AGL; ATC permission required above 60 m AGL (and live DigitalSky check mandatory). | Retained with explicit yellow-zone flag (`CAND_02` BHEL at `9.16 km`, `CAND_03` Srirangam at `10.41 km`). |
| **> 12 km** | `PRELIMINARY_GREEN_GT12KM` | **Green Zone (outside airport control ring):** Permitted up to 400 ft (120 m) AGL subject to live DigitalSky verification and exclusion of local defense/strategic sites. | Primary unconstrained candidate base domain (`15` of `18` candidates). |

---

## 4. Known Airspace Data Limitations

1. **ARP Center vs. Airport Perimeter:** Statutory Drone Rules measure 5/8/12 km from the **airport perimeter boundary**, whereas the preliminary buffer uses the VOTR ARP point (adding ~1–1.5 km potential boundary margin near the runway ends; `CAND_01` at `6.55 km` may sit near the outer edge of the true perimeter-measured Red Zone and must be verified on live DigitalSky before any non-simulation use).
2. **Non-Airport Restricted Zones:** Military installations (e.g., Golden Rock / Ordnance Factory Tiruchirappalli [OFT] / Heavy Alloy Penetrator Project [HAPP] near Thiruverumbur), strategic power/water utilities, and temporary NOTAM/VIP no-fly zones are **not** encoded in the preliminary VOTR ring layer because live DigitalSky polygons were unreachable. Notably, `CAND_02` (BHEL Kailasapuram, Thiruverumbur) sits near industrial/defense corridors and requires manual DigitalSky verification in sensitivity analyses.
3. **Dynamic Airspace Changes:** Temporary flight restrictions (TFRs) and dynamic NOTAMs are not represented in static Phase 2.1 metadata.

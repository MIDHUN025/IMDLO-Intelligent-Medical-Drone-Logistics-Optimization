# IMDLO – CMU DJI Matrice 100 Dataset Source Register (Phase 2.2)

**Project:** IMDLO – Intelligent Medical Drone Logistics Optimization  
**Phase:** Phase 2.2 – CMU DJI Matrice 100 Dataset Acquisition and Inspection  
**Acquisition Date:** 2026-12-28  
**Machine-Readable Checksum Manifest:** `02_Datasets/CMU_Drone_Dataset/metadata/fetch_manifest.json`  
**Raw Archive Directory (Preserved Unmodified):** `02_Datasets/CMU_Drone_Dataset/raw/`  

---

## 1. Official Publication, Provenance & Licence (`VERIFIED`)

| Field | Verified Record (Directly from KiltHub API & `raw/README.txt`) |
|---|---|
| **Dataset Title** | *Data Collected with Package Delivery Quadcopter Drone* |
| **Dataset Repository** | Carnegie Mellon University **KiltHub** (Figshare Article ID `12683453`, Version `1`) |
| **Dataset DOI & Landing URL** | `10.1184/R1/12683453.v1` — https://doi.org/10.1184/R1/12683453.v1 (`https://kilthub.cmu.edu/articles/dataset/Data_Collected_with_Package_Delivery_Quadcopter_Drone/12683453`) |
| **Accompanying Peer-Reviewed Article** | Rodrigues, T. A., Patrikar, J., Choudhry, A., Feldgoise, J., Arcot, V., Gahlaut, A., Lau, S., Moon, B., Wagner, B., Matthews, H. S., Scherer, S., & Samaras, C. (2021). *In-flight positional and energy use data set of a DJI Matrice 100 quadcopter for small package delivery*. *Scientific Data*, 8, 155. DOI: https://doi.org/10.1038/s41597-021-00930-x |
| **Official Citation** | Rodrigues, Thiago A.; Patrikar, Jay; Choudhry, Arnav; Feldgoise, Jacob; Arcot, Vaibhav; Gahlaut, Aradhana; et al. (2020). *Data Collected with Package Delivery Quadcopter Drone*. Carnegie Mellon University. Dataset. https://doi.org/10.1184/R1/12683453.v1 |
| **Data Collection Dates** | `2019-04-07` through `2019-10-24` (verified from `parameters.csv`; *note:* `README.txt` line 524 contains a `DD/MM` typo writing `20190704 - 20191024`) |
| **Test Location** | Pittsburgh, Pennsylvania, USA (~`40.458° N, 79.782° W`, elevation ~`269 m AMSL`) |
| **Licence** | **Creative Commons Attribution 4.0 International (CC BY 4.0)** — https://creativecommons.org/licenses/by/4.0/ |
| **Permitted Usage** | Free sharing, copying, redistribution, adaptation, and academic/commercial reuse with mandatory attribution to the original authors and clear indication of any modifications/derived outputs. |
| **Funding Disclosure** | U.S. Department of Energy Vehicle Technologies Office, Award Number `DE-EE0008463`. |

---

## 2. Verified Downloaded Original Files & Cryptographic Checksums (`VERIFIED`)

All **5 of 5 original KiltHub files** (plus verbatim API metadata JSON) were downloaded directly from official Figshare endpoints (`ndownloader.figshare.com`), verified byte-for-byte against Figshare's published **MD5 checksums** (`5/5 match`), hashed with **SHA-256**, and preserved unmodified inside `02_Datasets/CMU_Drone_Dataset/raw/`:

| # | Original Filename | Figshare File ID | Download URL | Exact Size (Bytes) | Figshare MD5 Match | Local SHA-256 Checksum |
|---|---|---|---|---|---|---|
| 1 | `parameters.csv` | `26385034` | `https://ndownloader.figshare.com/files/26385034` | `7,867` (0.01 MB) | `True` (`7daa897a1af7847b592ccb7a459477ee`) | `568DFFAED11A4D335EF4F8A932B342C836907AF2F4AA54DA9B4A0E2FFEF2108A` |
| 2 | `README.txt` | `26405786` | `https://ndownloader.figshare.com/files/26405786` | `25,101` (0.02 MB) | `True` (`af6afbb550286df945c9ecaf4c5f72a4`) | `8601DD211D6C297C5411992DC34923BDB98B72CDC287517ED18E479F0E9540FD` |
| 3 | `flights.zip` | `26385070` | `https://ndownloader.figshare.com/files/26385070` | `41,274,360` (39.36 MB) | `True` (`cd1d267fd9b025219f9633b95158eea2`) | `98F65A1AB54A8B618C169FDF49311A53FF1FEFED86FDC3F440D6A0166CE49FB1` |
| 4 | `raw_files.zip` | `26405936` | `https://ndownloader.figshare.com/files/26405936` | `106,101,296` (101.19 MB) | `True` (`351de11d5e7db5521606a931ea10ce63`) | `29F9CD1E474EAE32C6B212CE1D843475A4D93A7CF98430222C99D36F96DCBEAD` |
| 5 | `flights.csv` | `26385151` | `https://ndownloader.figshare.com/files/26385151` | `107,068,831` (102.11 MB) | `True` (`93630afc334df8a4eafe4fd87e3c253f`) | `117843BE1846D4DB353C8961B9F947EE7E6A30FDF3D78C8F8DE92B477869F037` |
| *Meta* | `kilthub_article_12683453_metadata.json` | — | `https://api.figshare.com/v2/articles/12683453` | `9,604` (0.01 MB) | N/A | Recorded in `fetch_manifest.json` |

---

## 3. Hardware & Sensor Provenance (Directly from `raw/README.txt`)

- **Airframe:** DJI Matrice 100 (M100) quadrotor — max flight speed `17 m/s` (GPS mode), max takeoff weight **`3,600 g`**, standard battery capacity **`4,500 mAh`** (22 min no-payload flight time).
- **Power Sensor:** Mauch Electronics **PL-200** (Allegro `ACS758-200U` Hall-effect current sensor on positive LiPo rail; range up to `200 A`, `33 V`) digitized via Microchip `MCP3424` 8-channel 17-bit delta-sigma ADC.
- **GNSS / INS:** MicroStrain **3DM-GX5-45** (10 Hz max output, Kalman-filtered GPS+IMU in **NED** frame fixed at takeoff; accuracy $\pm 2\text{ m}$ RMS horizontal, $\pm 5\text{ m}$ RMS vertical).
- **Anemometer:** FT Technologies **FT205** UAV-mountable ultrasonic wind sensor ($\pm 0.1\text{ m/s}$ accuracy, 10 Hz refresh, UART).
- **Logging & Synchronization:** Robot Operating System (ROS) on Raspberry Pi Zero W using `ApproximateTime` message filter synchronization.

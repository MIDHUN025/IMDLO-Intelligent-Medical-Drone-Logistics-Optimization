# IMDLO – Intelligent Medical Drone Logistics Optimization

**Project Name:** IMDLO  
**Study Area:** Tiruchirappalli district, Tamil Nadu, India  
**Project Type:** Software-based research simulation  
**Current Status:** Phase 1 – Repository Initialization (algorithms and ML models not yet implemented)

---

## Overview

**Intelligent Medical Drone Logistics Optimization (IMDLO)** is an academic research project investigating simulation-based optimization for unmanned aerial vehicle (UAV) medical supply delivery across Tiruchirappalli district, Tamil Nadu, India. The project integrates weather-aware drone energy modeling, urgency-driven medical demand representation, strategic drone base placement, and dynamic mission scheduling within a reproducible software simulation environment.

## Primary Research Contributions

1. **Medical urgency-aware drone scheduling.**
2. **Weather-aware battery energy prediction.**
3. **Dynamic drone mission scheduling.**
4. **Optimized drone base selection.**
5. **Medical logistics simulation and evaluation.**

## Research Datasets

No datasets are currently downloaded or bundled in this repository. Planned datasets for later phases include:

- **CMU DJI Matrice 100 flight dataset** – real-world UAV flight telemetry and battery consumption logs.
- **ERA5 historical weather data** – meteorological reanalysis variables (e.g., wind speed, wind direction, temperature, pressure).
- **Real geographical reference data for Tiruchirappalli** – spatial reference data for hospitals, health facilities, candidate bases, and district boundaries.
- **Synthetically generated medical emergency demand data** – reproducible simulated delivery requests parameterized by urgency and spatial distribution.

Raw datasets are kept strictly separate from source code inside `02_Datasets/` and excluded from Git via `.gitignore`.

## Planned Technologies

> **Important:** The technologies listed below are **planned** tools for upcoming development phases, not yet implemented features.

| Category | Planned Technologies |
|---|---|
| Core Runtime | Python 3.11 |
| Scientific Computing | NumPy, Pandas, SciPy |
| Machine Learning | Scikit-learn, XGBoost |
| Mathematical Optimization | Pyomo, HiGHS (`highspy`), Google OR-Tools |
| Visualization & Analysis | Matplotlib, Seaborn, Jupyter Notebook |
| Testing | pytest |
| Dashboard (Planned) | React, CesiumJS |

## Project Structure

The repository is organized into numbered workflow directories covering research documentation, datasets, preprocessing, modeling, optimization, simulation, results, visualization, and manuscript preparation. See [docs/PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md) for a detailed explanation of every directory.

Additional project documentation:

- [docs/PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md) – Directory-by-directory architecture reference.
- [docs/DEVELOPMENT_GUIDELINES.md](docs/DEVELOPMENT_GUIDELINES.md) – Coding standards, naming conventions, and reproducibility rules.
- [docs/PHASE_TRACKER.md](docs/PHASE_TRACKER.md) – Development phase status tracker.
- [docs/environment_test.py](docs/environment_test.py) – Python environment and solver verification script.

## Environment Setup Instructions

### Prerequisites

- Python **3.11** (64-bit recommended)
- Git

### 1. Create and Activate the Virtual Environment

On **Windows (PowerShell)**:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
```

On **Linux / macOS**:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

### 2. Install Python Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure Local Environment Variables (Optional)

Copy `.env.example` to `.env` if local configuration values are needed in later phases. Do not commit `.env` or any real credentials to version control.

```powershell
Copy-Item .env.example .env
```

### 4. Verify the Environment

Run the environment verification script from the project root:

```bash
python docs/environment_test.py
```

The script verifies Python version compatibility, required package imports and versions, basic NumPy computation, and HiGHS solver availability.

## Reproducibility and Research Integrity

- Experiments must use fixed random seeds and relative paths via `pathlib`.
- Source code and datasets remain separated.
- No fabricated metrics, synthetic placeholder findings, or premature algorithm implementations are included in this repository.
- Progress through phases is tracked in [docs/PHASE_TRACKER.md](docs/PHASE_TRACKER.md).

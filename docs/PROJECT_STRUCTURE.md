# IMDLO Project Structure

This document describes the purpose of every directory and root-level starter file in the **IMDLO – Intelligent Medical Drone Logistics Optimization** repository.

Empty directories include `.gitkeep` placeholder files so Git preserves the complete architecture before implementation begins.

## Root Files

| File | Purpose |
|---|---|
| `README.md` | Project overview, research contributions, planned datasets/technologies, and environment setup instructions. |
| `requirements.txt` | Initial Python dependency specification for the research environment. |
| `.gitignore` | Excludes virtual environments, caches, secrets, IDE settings, large raw datasets, model binaries, and temporary outputs from Git. |
| `.env.example` | Safe environment configuration template containing placeholder keys only (never real credentials). |

## Directories

### `01_Research_Documents/`
Academic reference materials and foundational research documentation.
- `Research_Papers/` – Relevant peer-reviewed papers and reference PDFs.
- `Literature_Review/` – Literature matrices, summaries, and gap analysis notes.
- `Project_Proposal/` – Project proposal documents and scope definitions.
- `Final_Methodology/` – Finalized research methodology diagrams and specifications.

### `02_Datasets/`
Storage location for raw and reference datasets, kept strictly separate from source code (contents ignored by Git).
- `CMU_Drone_Dataset/` – CMU DJI Matrice 100 flight telemetry dataset (planned).
- `ERA5_Weather/` – ERA5 historical weather reanalysis data (planned).
- `Trichy_Geography/` – Geographical reference data for Tiruchirappalli district, Tamil Nadu, India (planned).
- `Synthetic_Demand/` – Generated synthetic medical emergency demand datasets (planned).

### `03_Data_Preprocessing/`
Cleaning, validation, harmonization, and feature preparation pipelines.
- `notebooks/` – Exploratory data analysis and preprocessing notebooks.
- `scripts/` – Reusable Python preprocessing scripts.

### `04_Energy_Prediction/`
Weather-aware UAV battery energy consumption modeling.
- `notebooks/` – Modeling experiments and diagnostic notebooks.
- `models/` – Serialized trained model artifacts (ignored by Git).
- `scripts/` – Training, evaluation, and inference Python scripts.
- `results/` – Model evaluation outputs and temporary artifacts (ignored by Git).

### `05_Demand_Generation/`
Synthetic medical emergency demand generation for simulation scenarios.
- `scripts/` – Demand generation scripts.
- `configs/` – Scenario parameter and configuration files.
- `results/` – Generated demand run outputs (ignored by Git).

### `06_Base_Optimization/`
Optimization models for drone base station selection and coverage.
- `scripts/` – Base placement optimization scripts (e.g., Pyomo / HiGHS / OR-Tools).
- `configs/` – Solver and optimization scenario configuration files.
- `results/` – Optimization output files (ignored by Git).

### `07_Dynamic_Scheduling/`
Medical urgency-aware dynamic drone mission scheduling and routing.
- `scripts/` – Scheduling algorithm and dispatching scripts.
- `configs/` – Scheduling constraint and objective configuration files.
- `results/` – Schedule output logs and intermediate results (ignored by Git).

### `08_Simulation_Engine/`
Integrated end-to-end discrete-event or time-stepped medical drone logistics simulation.
- `scripts/` – Simulation engine core modules and runner scripts.
- `configs/` – Experiment and scenario configuration files.
- `results/` – Raw simulation run outputs (ignored by Git).

### `09_Experimental_Results/`
Consolidated experimental outputs for analysis and reporting.
- `graphs/` – Generated plots and visual comparisons.
- `tables/` – Summary result tables and statistical comparisons.
- `logs/` – Execution logs from experimental runs (ignored by Git).

### `10_Dashboard/`
Reserved for the planned interactive visualization dashboard (React + CesiumJS).

### `11_Research_Paper/`
Manuscript preparation and publication assets.
- `drafts/` – Paper drafts and section manuscripts.
- `figures/` – Publication-ready figures and diagrams.
- `references/` – BibTeX files and citation management resources.

### `docs/`
Project architecture documentation, development standards, phase tracking, and environment verification tools.

### `tests/`
Automated unit and integration tests executed with `pytest`.

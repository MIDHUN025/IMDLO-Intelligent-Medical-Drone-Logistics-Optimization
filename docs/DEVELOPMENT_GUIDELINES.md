# IMDLO Development Guidelines

These guidelines ensure maintainability, collaboration readiness, and scientific reproducibility across all phases of the **IMDLO – Intelligent Medical Drone Logistics Optimization** project.

## 1. Architecture and Modularity

- Organize code strictly within its corresponding numbered phase directory (see `docs/PROJECT_STRUCTURE.md`).
- Write small, cohesive, reusable Python modules and functions with single responsibilities.
- Separate configuration parameters (`configs/`), executable code (`scripts/`), exploratory notebooks (`notebooks/`), datasets (`02_Datasets/`), and outputs (`results/`).
- Avoid implementing algorithms before their corresponding phase is active in `docs/PHASE_TRACKER.md`.

## 2. Naming Conventions

- **Directories:** Retain the existing numbered PascalCase/snake_case convention for top-level and subfolder names.
- **Python files & modules:** `snake_case.py` (e.g., `energy_features.py`, `base_solver.py`).
- **Functions & variables:** Descriptive `snake_case` names (avoid cryptic single-letter names outside standard math notation).
- **Classes:** `PascalCase` (e.g., `MissionScheduler`, `WeatherProfile`).
- **Constants:** `UPPER_SNAKE_CASE` (e.g., `DEFAULT_RANDOM_SEED = 42`).
- **Configuration files:** Descriptive `snake_case` names (e.g., `baseline_scenario.yaml` or `baseline_scenario.json`).

## 3. Code Quality and Path Handling

- Target **Python 3.11** compatibility.
- Use type hints for function signatures where practical.
- Provide clear docstrings for modules, classes, and public functions explaining inputs, outputs, and purpose.
- Add concise inline comments to explain non-obvious logic, assumptions, or physical/mathematical units.
- **Always use relative paths and `pathlib.Path`** anchored from the repository root. Never hardcode machine-specific absolute file paths.
- Handle missing dependencies or files with explicit, actionable error messages.
- Add automated unit tests in `tests/` as modules are implemented in later phases.

## 4. Data Hygiene and Security

- Keep all raw datasets inside `02_Datasets/` and separate from source code.
- Never commit large raw data files, trained model binaries, temporary outputs, or `.env` secrets to Git.
- Use `.env.example` strictly for placeholder templates; never store real API keys or tokens in tracked files.

## 5. Research Reproducibility Rules

- Set and record fixed random seeds (e.g., `RANDOM_SEED = 42`) for all stochastic operations, train/test splits, synthetic demand generation, and simulations.
- Record software/package versions (`requirements.txt`, `docs/environment_test.py`) alongside experimental configurations.
- Preserve units explicitly in variable names, comments, tables, and documentation (e.g., meters, seconds, m/s, Wh, kg).
- Never fabricate research results, performance metrics, or dataset statistics.
- Distinguish clearly between planned features, preliminary experiments, and validated results.

## 6. Documentation and Version Control

- Update `README.md`, `docs/PROJECT_STRUCTURE.md`, and `docs/PHASE_TRACKER.md` whenever architecture or phase status changes.
- Keep commits small, focused, and descriptive.
- Review `git status` and `git diff` before staging to avoid committing ignored or unintended files.
- Do not push to external repositories without explicit approval.

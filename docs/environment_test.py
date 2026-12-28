"""Environment verification script for the IMDLO research project.

Checks:
1. Python runtime version (targets Python 3.11).
2. Imports and installed versions for all packages listed in requirements.txt.
3. Basic deterministic NumPy computation.
4. HiGHS optimization solver availability (direct via highspy and via Pyomo).

Usage (from project root):
    python docs/environment_test.py
"""

from __future__ import annotations

import importlib
import importlib.metadata
import sys
from pathlib import Path
from typing import Dict, List, Tuple

# Mapping of (display/pip package name, import module name).
REQUIRED_PACKAGES: List[Tuple[str, str]] = [
    ("numpy", "numpy"),
    ("pandas", "pandas"),
    ("scipy", "scipy"),
    ("matplotlib", "matplotlib"),
    ("seaborn", "seaborn"),
    ("scikit-learn", "sklearn"),
    ("xgboost", "xgboost"),
    ("pyomo", "pyomo"),
    ("highspy", "highspy"),
    ("ortools", "ortools"),
    ("jupyter", "jupyter"),
    ("ipykernel", "ipykernel"),
    ("pytest", "pytest"),
    ("cdsapi", "cdsapi"),
    ("xarray", "xarray"),
    ("netCDF4", "netCDF4"),
    ("geopandas", "geopandas"),
    ("shapely", "shapely"),
    ("pyproj", "pyproj"),
    ("requests", "requests"),
]

TARGET_PYTHON: Tuple[int, int] = (3, 11)
RANDOM_SEED: int = 42


def get_project_root() -> Path:
    """Return the project root directory relative to this script."""
    return Path(__file__).resolve().parent.parent


def check_python_version() -> bool:
    """Verify the active Python interpreter matches the target version."""
    current = (sys.version_info.major, sys.version_info.minor)
    version_str = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    print(f"[Python] Executable : {sys.executable}")
    print(f"[Python] Version    : {version_str}")

    if current == TARGET_PYTHON:
        print("[PASS]   Python 3.11 detected.")
        return True

    print(
        f"[WARN]   Expected Python {TARGET_PYTHON[0]}.{TARGET_PYTHON[1]}, "
        f"but running {current[0]}.{current[1]}."
    )
    return False


def get_package_version(dist_name: str, module_obj: object) -> str:
    """Retrieve a package version safely via metadata or __version__."""
    try:
        return importlib.metadata.version(dist_name)
    except importlib.metadata.PackageNotFoundError:
        return str(getattr(module_obj, "__version__", "unknown"))


def check_package_imports() -> Tuple[Dict[str, str], List[str]]:
    """Attempt to import each required package and collect its version."""
    print("\n--- Checking Required Package Imports ---")
    installed: Dict[str, str] = {}
    missing: List[str] = []

    for dist_name, import_name in REQUIRED_PACKAGES:
        try:
            module = importlib.import_module(import_name)
            version = get_package_version(dist_name, module)
            installed[dist_name] = version
            print(f"[PASS]   {dist_name:<14} (import '{import_name}') : {version}")
        except ImportError as exc:
            missing.append(dist_name)
            print(
                f"[FAIL]   {dist_name:<14} (import '{import_name}') : "
                f"MISSING ({exc})"
            )
        except Exception as exc:  # pragma: no cover - defensive diagnostics
            missing.append(dist_name)
            print(
                f"[FAIL]   {dist_name:<14} (import '{import_name}') : "
                f"ERROR ({type(exc).__name__}: {exc})"
            )

    if missing:
        print(
            "\nMissing or broken dependencies detected:\n"
            f"  {', '.join(missing)}\n"
            "Install them using:\n"
            "  pip install -r requirements.txt"
        )

    return installed, missing


def check_numpy_computation() -> bool:
    """Run a small seeded linear-algebra sanity check using NumPy."""
    print("\n--- Checking NumPy Computation ---")
    try:
        import numpy as np
    except ImportError as exc:
        print(f"[FAIL]   NumPy is unavailable: {exc}. Run: pip install -r requirements.txt")
        return False

    try:
        rng = np.random.default_rng(RANDOM_SEED)
        matrix_a = rng.normal(size=(4, 4))
        matrix_b = rng.normal(size=(4, 4))
        product = matrix_a @ matrix_b
        determinant = float(np.linalg.det(matrix_a))
        trace_val = float(np.trace(product))
        if not np.isfinite(determinant) or not np.isfinite(trace_val):
            print("[FAIL]   NumPy produced non-finite values.")
            return False
        print(
            f"[PASS]   NumPy seeded matrix check succeeded "
            f"(seed={RANDOM_SEED}, trace={trace_val:.6f}, det={determinant:.6f})."
        )
        return True
    except Exception as exc:
        print(f"[FAIL]   NumPy computation error: {type(exc).__name__}: {exc}")
        return False


def check_highs_solver() -> bool:
    """Verify HiGHS solver availability directly via highspy and via Pyomo."""
    print("\n--- Checking HiGHS Solver Availability ---")
    highspy_ok = False
    pyomo_highs_ok = False

    try:
        import highspy

        solver = highspy.Highs()
        solver.setOptionValue("output_flag", False)
        # Solve a trivial LP: minimize x subject to x >= 2.0
        solver.addVar(2.0, 10.0)
        solver.changeColCost(0, 1.0)
        status = solver.run()
        sol = solver.getSolution()
        opt_x = sol.col_value[0] if sol.col_value else None

        if status == highspy.HighsStatus.kOk and opt_x is not None and abs(opt_x - 2.0) < 1e-6:
            print(f"[PASS]   highspy solved sanity LP (optimal x={opt_x:.4f}).")
            highspy_ok = True
        else:
            print(f"[FAIL]   highspy returned unexpected status/solution: {status}, x={opt_x}")
    except ImportError as exc:
        print(f"[FAIL]   highspy is not installed: {exc}. Run: pip install highspy")
    except Exception as exc:
        print(f"[FAIL]   highspy check error: {type(exc).__name__}: {exc}")

    try:
        from pyomo.environ import SolverFactory

        checked_names = ("appsi_highs", "highs")
        found_solver = None
        for name in checked_names:
            candidate = SolverFactory(name)
            if candidate is not None and candidate.available(exception_flag=False):
                found_solver = name
                break

        if found_solver is not None:
            print(f"[PASS]   Pyomo HiGHS interface available via '{found_solver}'.")
            pyomo_highs_ok = True
        else:
            print(
                "[FAIL]   Pyomo could not locate an available HiGHS solver "
                f"(checked: {', '.join(checked_names)}). "
                "Ensure both 'pyomo' and 'highspy' are installed."
            )
    except ImportError as exc:
        print(f"[FAIL]   Pyomo is not installed: {exc}. Run: pip install pyomo")
    except Exception as exc:
        print(f"[FAIL]   Pyomo HiGHS check error: {type(exc).__name__}: {exc}")

    return highspy_ok and pyomo_highs_ok


def check_geospatial_stack() -> bool:
    """Verify GeoPandas, Shapely, and PyProj WGS84 -> UTM Zone 44N transform."""
    print("\n--- Checking Geospatial Stack (WGS84 -> UTM 44N) ---")
    try:
        import geopandas as gpd
        from pyproj import Transformer
        from shapely.geometry import Point

        # Reference point in Tiruchirappalli city (EPSG:4326 -> EPSG:32644)
        trichy_pt = Point(78.7047, 10.7905)
        gdf = gpd.GeoDataFrame({"name": ["Trichy_Ref"]}, geometry=[trichy_pt], crs="EPSG:4326")
        gdf_utm = gdf.to_crs("EPSG:32644")
        transformer = Transformer.from_crs("EPSG:4326", "EPSG:32644", always_xy=True)
        easting, northing = transformer.transform(78.7047, 10.7905)
        if abs(gdf_utm.geometry.iloc[0].x - easting) < 1e-3 and abs(gdf_utm.geometry.iloc[0].y - northing) < 1e-3:
            print(
                f"[PASS]   GeoPandas/Shapely/PyProj UTM 44N transform succeeded "
                f"(E={easting:.1f} m, N={northing:.1f} m)."
            )
            return True
        print("[FAIL]   GeoPandas and PyProj UTM transforms disagreed.")
        return False
    except Exception as exc:
        print(f"[FAIL]   Geospatial stack error: {type(exc).__name__}: {exc}")
        return False


def main() -> int:
    """Execute all environment verification checks and return an exit status."""
    project_root = get_project_root()
    req_file = project_root / "requirements.txt"

    print("=" * 64)
    print("IMDLO Research Project - Environment Verification")
    print("=" * 64)
    print(f"[Path]   Project root     : {project_root}")
    print(f"[Path]   requirements.txt : {'found' if req_file.exists() else 'NOT FOUND'}")

    py_ok = check_python_version()
    _, missing = check_package_imports()
    numpy_ok = check_numpy_computation()
    highs_ok = check_highs_solver()
    geo_ok = check_geospatial_stack()

    print("\n" + "=" * 64)
    print("Summary")
    print("=" * 64)
    print(f"  Python 3.11 target : {'PASS' if py_ok else 'WARN'}")
    print(f"  Package imports    : {'PASS' if not missing else f'FAIL ({len(missing)} missing)'}")
    print(f"  NumPy computation  : {'PASS' if numpy_ok else 'FAIL'}")
    print(f"  HiGHS solver       : {'PASS' if highs_ok else 'FAIL'}")
    print(f"  Geospatial stack   : {'PASS' if geo_ok else 'FAIL'}")

    all_critical_ok = (not missing) and numpy_ok and highs_ok and geo_ok
    if all_critical_ok:
        print("\nEnvironment verification PASSED.")
        return 0

    print(
        "\nEnvironment verification INCOMPLETE. "
        "Please resolve the failed checks listed above."
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

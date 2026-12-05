"""Inspect the selected supporting tables; no fitting or simulation is performed."""

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_table(path, expected_fields):
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != expected_fields:
            raise ValueError(f"Unexpected columns in {path.name}")
        rows = list(reader)
    if not rows or any(None in row or any(value is None for value in row.values()) for row in rows):
        raise ValueError(f"Empty table or malformed row in {path.name}")
    return rows


def require_finite(value, label):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"Non-finite value in {label}")
    return number


def main():
    outlet = read_table(ROOT / "digitized_outlet_32.csv", ["time_s", "c_over_c0"])
    times = [require_finite(row["time_s"], "time_s") for row in outlet]
    ratios = [require_finite(row["c_over_c0"], "c_over_c0") for row in outlet]
    if any(right <= left for left, right in zip(times, times[1:])):
        raise ValueError("Outlet time coordinates are not strictly increasing")
    print(f"Digitized curve: {len(outlet)} points, {times[0]:g} to {times[-1]:g} s")
    print(f"Concentration-ratio range: {min(ratios):.6g} to {max(ratios):.6g}")
    print("Source type: figure-digitized points, not raw instrument records.")

    fields = [
        "target", "feature_set", "estimator", "folds", "repeats",
        "held_out_predictions", "latent_rmse", "latent_nrmse_sd",
        "latent_mae", "latent_r2",
    ]
    comparisons = read_table(ROOT / "methods" / "cv_model_selection.csv", fields)
    for row in comparisons:
        for field in fields[3:]:
            require_finite(row[field], field)
    print(f"Cross-validation summary: {len(comparisons)} comparison entries")
    print("Feature-set labels: " + ", ".join(sorted({row["feature_set"] for row in comparisons})))
    print("Repeated predictions are not additional physical cases.")

    simulation_tables = {
        "database_60.csv": 60,
        "accepted_44_responses.csv": 44,
        "independent_12_predictions.csv": 12,
        "selected_20_predictions_and_direct.csv": 20,
        "parameter_stress_20.csv": 20,
        "nominal_front_90.csv": 90,
        "paired_joint_32.csv": 32,
        "design_matrix.csv": 61,
        "derived_transport_coordinates.csv": 60,
    }
    for name, expected_rows in simulation_tables.items():
        with (ROOT / name).open("r", encoding="utf-8-sig", newline="") as stream:
            fields = next(csv.reader(stream))
        rows = read_table(ROOT / name, fields)
        if len(rows) != expected_rows or len(set(fields)) != len(fields):
            raise ValueError(f"Unexpected row count or duplicate column in {name}")
        print(f"{name}: {len(rows)} records, {len(fields)} columns")
    print("Simulation tables overlap; record counts are not independent-case counts.")


if __name__ == "__main__":
    main()

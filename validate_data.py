"""Arithmetic consistency checks for the 31 transcribed Aspen Plus sensitivity runs.

This checks the supplied table, not Aspen thermodynamic properties or physical
equipment performance. No proprietary software is required.
"""
import csv
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data/h2_whr_sensitivity_full.csv"
A = 0.05359
U_LEVELS = {850, 1020, 1190, 1360, 1530, 1700}
PRESSURES = {3.0, 3.25, 3.5, 3.75, 4.0}
with DATA.open(newline="") as src:
    rows = list(csv.DictReader(src))
assert len(rows) == 31
assert [int(r["case"]) for r in rows] == list(range(1, 32))
assert all(r["status"] == "OK" for r in rows)

grid = rows[:30]
reference = rows[30]
assert Counter((float(r["U_W_m2_K"]), float(r["cold_outlet_bar"])) for r in grid) == {
    (u, p): 1 for u in U_LEVELS for p in PRESSURES
}
assert float(reference["U_W_m2_K"]) == 850 and float(reference["cold_outlet_bar"]) == 4.0

# Absolute tolerances allow for the finite precision of the recorded Aspen output.
checks = {
    "net_power_kW": (lambda r: r["turbine_output_kW"] - r["compressor_kW"], 1e-6),
    "heater_kW": (lambda r: r["heater_cal_s"] * 0.004184, 1e-6),
    "efficiency_percent": (lambda r: 100 * r["net_power_kW"] / r["heater_kW"], 1.3e-4),
    "back_work_ratio": (lambda r: r["compressor_kW"] / r["turbine_output_kW"], 1e-6),
    "UA_W_K": (lambda r: r["U_W_m2_K"] * A, 1e-8),
    "cold_pressure_loss_bar": (lambda r: 4.0 - r["cold_outlet_bar"], 1e-8),
}
numeric = [{k: float(v) for k, v in r.items() if k != "status"} for r in rows]
for name, (formula, tolerance) in checks.items():
    residual = max(abs(r[name] - formula(r)) for r in numeric)
    print(f"{name:25s} maximum absolute residual = {residual:.8g}")
    assert residual <= tolerance, f"{name}: {residual} > {tolerance}"

best = max(numeric[:30], key=lambda r: r["efficiency_percent"])
ref = numeric[-1]
assert best["case"] == 30
reduction = 100 * (ref["heater_kW"] - best["heater_kW"]) / ref["heater_kW"]
increase = best["efficiency_percent"] - ref["efficiency_percent"]
g = sorted([r for r in numeric[:30] if r["U_W_m2_K"] == 850],
           key=lambda r: r["cold_pressure_loss_bar"])
a, b = g[-2:]
x0, x1 = a["cold_pressure_loss_bar"], b["cold_pressure_loss_bar"]
w0, w1 = a["net_power_kW"], b["net_power_kW"]
zero = x0 - w0 * (x1 - x0) / (w1 - w0)
print(f"Grid: {len(grid)} unique cases; reference: 1; all rows OK")
print(f"Best case {int(best['case'])}: {best['efficiency_percent']:.4f}%")
print(f"Reference: {ref['efficiency_percent']:.4f}%")
print(f"Efficiency gain: {increase:.4f} percentage points")
print(f"Heater input reduction: {reduction:.2f}%")
print(f"Interpolated zero net-power crossing: {zero:.4f} bar (not directly simulated)")
print("PASS: arithmetic consistency only.")

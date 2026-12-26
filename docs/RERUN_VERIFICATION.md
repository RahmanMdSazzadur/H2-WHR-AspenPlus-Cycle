# Aspen Plus V14 rerun verification — 26 December 2026

## Scope

The original reference project `H2WHR.apw` was reopened from the LUT virtual desktop and rerun in a separate local working copy. Original archived models were not overwritten. The model run summary stated **Calculations were completed normally**; input-translation warnings stated that the closed flowsheet has no external inlet or outlet streams. The following values were transcribed from the newly calculated Aspen results, not regenerated from the original CSV. This is a same-workflow reproducibility check, not an external independent review or experimental validation.

## Reference stream balance

| Stream | Connection | Molar flow (kmol/h) | Mass flow (kg/h) | Enthalpy flow (cal/s) |
|---|---|---:|---:|---:|
| 1 | COMP → RECUP | 1 | 2.01588 | 182.207 |
| 2 | RECUP → HEAT | 1 | 2.01588 | 616.870 |
| 3 | HEAT → TURB | 1 | 2.01588 | 922.794 |
| 4 | TURB → RECUP | 1 | 2.01588 | 694.427 |
| 5 | RECUP → COOL | 1 | 2.01588 | 259.764 |
| 6 | COOL → COMP | 1 | 2.01588 | 19.085 |

All six streams have identical displayed mass and molar flow. The recuperator stream enthalpy rise and fall both equal 434.663 cal/s (1.818630 kW), to displayed precision.

## Direct Aspen block duties and comparison

Use 1 cal/s = 0.004184 kW, with heat supplied and work produced positive in the cycle accounting. Aspen displays negative work for the turbine and negative duty for the cooler.

| Quantity | Newly rerun reference | Archived sensitivity reference (row 31) |
|---|---:|---:|
| Compressor demand (kW) | 0.682957 | 0.682957 |
| Turbine output (kW) | 0.956129 | 0.956105 |
| Net shaft power (kW) | 0.273172 | 0.273148 |
| Heater duty (cal/s) | 305.925 | 305.924 |
| Heater duty (kW) | 1.279990 | 1.279986 |
| Cooler duty magnitude (kW) | 1.007001 | 1.006838 (inferred from archived balance) |
| Net thermal efficiency (%) | 21.3417 | 21.3400 |

The rerun net shaft-power difference is +0.000024 kW. The calculated cooler duty is **directly reported by Aspen**, -240.679 cal/s; the archived cooler estimate was not an independent duty measurement.

The whole-cycle residual using the actual reported block duties and shaft powers is `1.2799902 − 1.007000936 − 0.273172 = −0.000182736 kW`, or **0.0143% of heater duty**. The residual is small but nonzero; its precise origin has not been determined. It is not presented as exact closure. Stream enthalpy differences imply compressor and turbine powers of 0.682502 kW and 0.955488 kW respectively; they differ slightly from Aspen's reported shaft powers. Further work should reconcile those differences with the rigorous block energy balances and property-model settings.

- [Aspen shaft work and isentropic/mechanical efficiencies](../screenshots/reference_rerun/01_shaft_work.jpg)
- [Aspen directly calculated heater and cooler duties](../screenshots/reference_rerun/02_heat_duties.jpg)

The original sensitivity dataset and published report retain the 23 December simulation results. This rerun is a separate verification record; it does not overwrite the original data.

## Sensitivity rerun (S-1)

The original sensitivity project `H2SENS.apw` was reopened from LUT Documents using Aspen's local-copy option and rerun. The S-1 status reports that **block calculations were completed normally** and **property calculations were completed normally**. All 31 rows (30 grid points plus separate reference) displayed `OK`. The table's displayed endpoints reproduce the archived values:

| Case | Heater duty (cal/s) | Net shaft power (kW) | Net efficiency (%) |
|---|---:|---:|---:|
| 1 — 1.0 bar loss, 850 W/(m² K) | 230.134 | −0.101146 | −10.5046 |
| 5 — zero loss, 850 W/(m² K) | 305.927 | 0.273148 | 21.3397 |
| 30 — zero loss, 1700 W/(m² K) | 270.279 | 0.273148 | 24.1543 |
| 31 — separate reference | 305.924 | 0.273148 | 21.34 |

- [S-1 block/property calculation status](../screenshots/reference_rerun/03_sensitivity_normal_status.jpg)
- [S-1 cases 1–16](../screenshots/reference_rerun/04_sensitivity_cases_01-16.jpg)
- [S-1 cases 16–31](../screenshots/reference_rerun/05_sensitivity_cases_16-31.jpg)

These screenshots support endpoint reproduction and all-case status verification. A fresh machine-readable 31-row export was not obtained; the archived full-precision CSV remains the dataset used for the numerical plots. Plant-scale and external independent validation remain outstanding.

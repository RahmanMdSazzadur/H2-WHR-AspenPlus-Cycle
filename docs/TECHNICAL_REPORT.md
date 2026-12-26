# Stationary Hydrogen Waste Heat Recovery — Complete Technical Documentation

**Thermodynamic Cycle Modelling and Recuperator Trade-off Analysis (Aspen Plus V14 Sensitivity Study)**  
**Author:** Md Sazzadur Rahman  
**Institution:** LUT University — Energy Technology  
**Date:** December 23, 2026  
**Corrected PDF (with original Aspen Plus V14 screenshots in Appendix B):** [../H2_WHR_Full_Report_All_Color.pdf](../H2_WHR_Full_Report_All_Color.pdf)  
**Dataset:** [Full precision CSV](../data/h2_whr_sensitivity_full.csv) · [Compact CSV](../data/h2_whr_sensitivity.csv) · [Data dictionary](../data/README.md)

---

## Nomenclature

| Symbol | Description | Unit |
|---|---|---|
| `A` | Recuperator heat transfer area | `m²` |
| `U` | Overall heat transfer coefficient | `W/(m²·K)` |
| `UA` | Thermal conductance | `W/K` |
| `Δp_c` | Cold-side pressure loss | `bar` |
| `Q̇_H`, `Q̇_C` | External heat input and rejection (magnitudes) | `kW` |
| `Ẇ_T`, `Ẇ_C` | Turbine output and compressor demand | `kW` |
| `Ẇ_net` | Net shaft power | `kW` |
| `η_net` | Net thermal efficiency | `%` |
| `BWR` | Back-work ratio | dimensionless |

---

## 1. Introduction

### 1.1 Engineering Background
A heat engine can recover part of the energy in a hot process stream as useful work. This project examines a stationary gas-phase hydrogen cycle in which an internal recuperator transfers heat from the turbine exhaust to the compressed hydrogen before the external heater, reducing the external heat required to reach the specified turbine inlet temperature.

The study was motivated by earlier lattice-filled cooling-channel work and its associated thermal-hydraulic trade-off: increasing internal heat transfer can reduce temperature differences or external heating requirements, while increased flow resistance imposes a shaft-power penalty.

### 1.2 Objective & Research Questions
1. How much external heater duty can be avoided by increasing recuperator conductance?
2. How does cold-side pressure loss affect turbine work, net output, and compressor back-work ratio?
3. Under the tested assumptions, at what pressure loss does the power-producing cycle become a net consumer of shaft work?

### 1.3 Scope & Distinction from Original Brief
This study covers the approved **stationary, ambient-cooled, gas-phase** alternative only. A compressor replaces the liquid-hydrogen pump and a gas cooler replaces the cryogenic condenser. No oxygen, combustion reaction, propellant pump, rocket performance, or cryogenic heat sink is included.

The conductance and pressure-loss ranges are independent sensitivity inputs — not values extracted from validated lattice CFD correlations. The model is not a supercritical-pressure cycle and does not claim to validate a specific BCC or gyroid lattice geometry.

---

## 2. Process Description & Simulation Layout

![Process flow diagram](../figures/figure_01_process_flow_diagram.png)

![Original Aspen Plus flowsheet capture](../screenshots/01_aspen_flowsheet.jpg)


The Aspen Plus V14 flowsheet (`H2SENS.apw`) contains five unit-operation blocks and six numbered streams:

| Block | Function |
|---|---|
| `COMP` | Compress circulating gaseous H₂ from `2` to `4 bar`. |
| `RECUP` | Transfer heat internally from turbine exhaust (hot side) to compressed gas (cold side). |
| `HEAT` | Supply external thermal energy to reach `500 °C`. |
| `TURB` | Expand the hot gas to `2 bar` to produce shaft work. |
| `COOL` | Reject remaining heat and return the gas to `35 °C`. |

**Stream connectivity:** `6 → COMP → 1 → RECUP (cold) → 2 → HEAT → 3 → TURB → 4 → RECUP (hot) → 5 → COOL → 6`.

---

## 3. Model Inputs & Aspen Implementation

### 3.1 Base Operating Conditions

| Parameter | Value |
|---|---|
| Working fluid | Pure H₂ (gas phase) |
| Thermodynamic property method | `PR-BM` |
| Circulating molar flow | `1 kmol/h` |
| Compressor inlet / outlet pressure | `2 / 4 bar` |
| Turbine discharge pressure | `2 bar` |
| Compressor / turbine isentropic efficiency | `0.80 / 0.85` |
| Mechanical efficiency | `1.00` (assumed) |
| Heater outlet temperature | `500 °C` |
| Cooler outlet temperature | `35 °C` |
| Recuperator arrangement | Countercurrent |
| Heat transfer area (`A`) | `0.05359 m²` |
| Reference `U` / `UA` / `Δp_c` | `850 W/(m²·K)` / `45.5515 W/K` / `0 bar` |

### 3.2 Model Assumptions
- Steady state with fixed circulation, specified heater and cooler outlet temperatures, and fixed compressor and turbine boundary pressures.
- Cold-side outlet pressure is the hydraulic variable; other pressure losses are held constant.
- Kinetic and potential energy changes are neglected.
- Heat source and cooling medium are represented as thermal boundary conditions rather than separate utility streams.
- Auxiliary power, generator/motor losses, equipment cost, and exchanger geometry are outside the calculation boundary.

### 3.3 Sensitivity Analysis Setup (`S-1`)

| Variable | Settings |
|---|---|
| Recuperator `U` | `850, 1020, 1190, 1360, 1530, 1700 W/(m²·K)` |
| Conductance `UA` | `45.55, 54.66, 63.77, 72.88, 81.99, 91.10 W/K` |
| Cold-side outlet pressure | `3.00, 3.25, 3.50, 3.75, 4.00 bar` |
| Cold-side pressure loss `Δp_c` | `1.00, 0.75, 0.50, 0.25, 0.00 bar` |
| Grid size | `6 × 5 = 30` cases |
| Reference run | Separate row `31` (same nominal inputs as row `5`) |

---

## 4. Thermodynamic Calculations

### 4.1 Conductance & Pressure Loss
- `UA = U · A`, with fixed `A = 0.05359 m²`:
  - `850 × 0.05359 = 45.5515 W/K`
  - `1700 × 0.05359 = 91.103 W/K`
- Aspen unit conversion: `1 cal/(s·cm²·K) = 41,840 W/(m²·K)` (`0.0406038 cal/(s·cm²·K) ≈ 1,700 W/(m²·K)`).
- Cold-side pressure loss: `Δp_c = p₁ − p₂ = 4 − p_out,c`.
- Turbine pressure ratio: `(4 − Δp_c) / 2` (`2.0` at `Δp_c = 0 bar` → `1.5` at `Δp_c = 1.0 bar`).

### 4.2 Shaft Work, Heat Input & Efficiency
Aspen reports turbine brake work as negative for produced power; defining `Ẇ_T` and `Ẇ_C` as positive magnitudes:
- `Ẇ_net = Ẇ_T − Ẇ_C`
- `Q̇_H = 0.004184 × Q_H,cal/s`
- `η_net = 100 × (Ẇ_net / Q̇_H)`
- `BWR = Ẇ_C / Ẇ_T`
- Whole-cycle balance: `Q̇_H − Q̇_C = Ẇ_net` *(inferred `Q̇_C` is not an independent Aspen cooler measurement).*

### 4.3 Worked Examples

**Reference operating point (Row 31: `U = 850 W/(m²·K)`, `Δp_c = 0 bar`):**
- `Ẇ_T = 0.956105 kW`, `Ẇ_C = 0.682957 kW`, `Q_H = 305.924 cal/s`
- `Ẇ_net = 0.956105 − 0.682957 = 0.273148 kW`
- `Q̇_H = 305.924 × 0.004184 = 1.279986 kW`
- `η_net = 100 × (0.273148 / 1.279986) = 21.34%`
- `BWR = 0.682957 / 0.956105 = 0.714312`
- `Q̇_C ≃ 1.279986 − 0.273148 = 1.006838 kW`

**Best tested grid point (Row 30: `U = 1,700 W/(m²·K)`, `Δp_c = 0 bar`):**
- `Ẇ_net = 0.273148 kW` (unchanged because boundary pressures, temperatures, and flow are fixed)
- `Q̇_H = 270.279 × 0.004184 = 1.130847 kW` (`−0.149139 kW`, or **`−11.65%`** relative)
- `η_net = 100 × (0.273148 / 1.130847) = 24.1543%` (**`+2.8143` percentage points**, **`+13.19%` relative**)
- `BWR = 0.714312`
- `Q̇_C ≃ 1.130847 − 0.273148 = 0.857699 kW`

---

## 5. Results & Discussion

### 5.1 Efficiency Trade-Off

![Efficiency trade-off across the sensitivity grid](../figures/01_efficiency_tradeoff.png)

At zero loss, higher conductance reduces external heat demand and separates the six curves (`21.34%` to `24.15%`). Near `0.75 bar`, all curves converge because net shaft power approaches zero. At `1.00 bar`, net power is negative at all conductances — lower heater duty then makes the negative efficiency ratio numerically *more* negative because the same negative power is divided by a smaller positive heat input.

### 5.2 Pressure Loss & Break-Even Crossing

![Net shaft power vs. cold-side pressure loss](../figures/02_net_power_vs_pressure_loss.png)

- At `Δp_c = 0.50 bar`, net power has already fallen by **`~62.2%`** from the zero-loss value.
- At `Δp_c = 0.75 bar`, the compressor absorbs **`~99.1%`** of turbine output (`BWR = 0.9912`).
- At `Δp_c = 1.00 bar`, the cycle requires external shaft power (`BWR = 1.1738`).
- Interpolated zero-power crossing: **`Δp_c,0 ≈ 0.764 bar`**.

### Reference vs. best tested case

![Reference and best case efficiencies](../figures/03_reference_vs_best_case.png)

### 5.3 Disclosure: Row 31 vs. Row 5
Reference row `31` is intentionally retained separately from grid row `5`. Nominal inputs match, with a minor numerical difference in reported heater duty (`305.924` vs. `305.927 cal/s`), transparently disclosed rather than treated as independent design points.

### 5.4 Interpretation for Compact Heat Exchangers
Even with doubled conductance (`91.10 W/K`), adding `0.25 bar` cold-side pressure loss drops efficiency to **`18.16%`** (below the `21.34%` zero-loss reference). Any physical exchanger comparison must evaluate paired `UA` and `Δp_c` correlations for the same geometry, flow rate, and thermal boundary conditions.

---

## 6. Verification, Limitations & Future Work

### 6.1 Arithmetic Consistency Residuals (All 31 Rows)

| Derived Quantity | Maximum Residual |
|---|---:|
| Net shaft power | `2.2 × 10⁻⁷ kW` |
| Heat input conversion | `4.64 × 10⁻⁷ kW` |
| Net thermal efficiency | `1.19 × 10⁻⁴` percentage points |
| Back-work ratio | `4.06 × 10⁻⁷` |
| Recuperator conductance | `0 W/K` |
| Cold-side pressure loss | `0 bar` |

### 6.2 Limitations
- Fixed flow and temperature boundary conditions are illustrative rather than measured plant data.
- External pumping, auxiliary loads, electrical conversion, cooling-system demand, heat leaks, and economics are not evaluated.
- Zero pressure loss is an idealized benchmark; real thermal and hydraulic exchanger characteristics are coupled.
- No CFD-to-Aspen correlation transfer, lattice validation, material analysis, or experimental testing is included.
- The original native `.apw` models were exported from the LUT virtual desktop and are now included in [models/](../models/README.md). A same-workflow rerun was completed on December 26; external independent rerun and experimental validation remain outstanding.

### 6.3 Future Work
1. Independently verify the Aspen Plus model, property package, and full mass/energy balances.
2. Validate recuperator `UA` and `Δp_c` predictions against CFD or experimental measurements, refining the sweep near `Δp_c ≈ 0.76 bar`.
3. Integrate realistic industrial waste-heat and cooling-medium streams with approach temperatures and auxiliary loads.
4. Assess equipment feasibility, safety, electrical conversion, and economics prior to industrial implementation.

---

## 7. Conclusion

Doubling recuperator conductance from `45.5515` to `91.103 W/K` at zero loss reduces external heater duty by **`11.65%`** and increases net thermal efficiency from **`21.34%` to `24.15%`** at constant net power (`0.273148 kW`). Increasing pressure loss directly erodes turbine output without reducing fixed compressor demand, driving net shaft output negative past **`~0.764 bar`**. Conductance and pressure loss must therefore be evaluated together.

---

## Appendix A — Complete 31-Run Sensitivity Dataset

See the [full-precision dataset](../data/h2_whr_sensitivity_full.csv) for the original reported heat duty in cal/s and more precise back-work ratios, or the [compact CSV](../data/h2_whr_sensitivity.csv).

| Case | `U` | `Δp_c` | `Ẇ_C` (kW) | `Ẇ_T` (kW) | `Q̇_H` (kW) | `Ẇ_net` (kW) | `η_net` (%) | `BWR` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 850 | 1.00 | 0.682957 | 0.581811 | 0.962881 | −0.101146 | −10.5046 | 1.1738 |
| 2 | 850 | 0.75 | 0.682957 | 0.689034 | 1.053740 | 0.006077 | 0.5767 | 0.9912 |
| 3 | 850 | 0.50 | 0.682957 | 0.786155 | 1.136010 | 0.103198 | 9.0842 | 0.8687 |
| 4 | 850 | 0.25 | 0.682957 | 0.874764 | 1.211080 | 0.191807 | 15.8377 | 0.7807 |
| 5 | 850 | 0.00 | 0.682957 | 0.956105 | 1.279999 | 0.273148 | 21.3397 | 0.7143 |
| 6 | 1020 | 1.00 | 0.682957 | 0.581811 | 0.907514 | −0.101146 | −11.1454 | 1.1738 |
| 7 | 1020 | 0.75 | 0.682957 | 0.689034 | 1.000691 | 0.006077 | 0.6073 | 0.9912 |
| 8 | 1020 | 0.50 | 0.682957 | 0.786155 | 1.085104 | 0.103198 | 9.5104 | 0.8687 |
| 9 | 1020 | 0.25 | 0.682957 | 0.874764 | 1.162131 | 0.191807 | 16.5048 | 0.7807 |
| 10 | 1020 | 0.00 | 0.682957 | 0.956105 | 1.232845 | 0.273148 | 22.1560 | 0.7143 |
| 11 | 1190 | 1.00 | 0.682957 | 0.581811 | 0.866159 | −0.101146 | −11.6775 | 1.1738 |
| 12 | 1190 | 0.75 | 0.682957 | 0.689034 | 0.961111 | 0.006077 | 0.6323 | 0.9912 |
| 13 | 1190 | 0.50 | 0.682957 | 0.786155 | 1.047121 | 0.103198 | 9.8554 | 0.8687 |
| 14 | 1190 | 0.25 | 0.682957 | 0.874764 | 1.125605 | 0.191807 | 17.0404 | 0.7807 |
| 15 | 1190 | 0.00 | 0.682957 | 0.956105 | 1.197649 | 0.273148 | 22.8070 | 0.7143 |
| 16 | 1360 | 1.00 | 0.682957 | 0.581811 | 0.834147 | −0.101146 | −12.1257 | 1.1738 |
| 17 | 1360 | 0.75 | 0.682957 | 0.689034 | 0.930459 | 0.006077 | 0.6531 | 0.9912 |
| 18 | 1360 | 0.50 | 0.682957 | 0.786155 | 1.017695 | 0.103198 | 10.1403 | 0.8687 |
| 19 | 1360 | 0.25 | 0.682957 | 0.874764 | 1.097300 | 0.191807 | 17.4799 | 0.7807 |
| 20 | 1360 | 0.00 | 0.682957 | 0.956105 | 1.170378 | 0.273148 | 23.3384 | 0.7143 |
| 21 | 1530 | 1.00 | 0.682957 | 0.581811 | 0.808550 | −0.101146 | −12.5096 | 1.1738 |
| 22 | 1530 | 0.75 | 0.682957 | 0.689034 | 0.905957 | 0.006077 | 0.6708 | 0.9912 |
| 23 | 1530 | 0.50 | 0.682957 | 0.786155 | 0.994194 | 0.103198 | 10.3801 | 0.8687 |
| 24 | 1530 | 0.25 | 0.682957 | 0.874764 | 1.074702 | 0.191807 | 17.8475 | 0.7807 |
| 25 | 1530 | 0.00 | 0.682957 | 0.956105 | 1.148613 | 0.273148 | 23.7808 | 0.7143 |
| 26 | 1700 | 1.00 | 0.682957 | 0.581811 | 0.787680 | −0.101146 | −12.8411 | 1.1738 |
| 27 | 1700 | 0.75 | 0.682957 | 0.689034 | 0.885987 | 0.006077 | 0.6859 | 0.9912 |
| 28 | 1700 | 0.50 | 0.682957 | 0.786155 | 0.975023 | 0.103198 | 10.5841 | 0.8687 |
| 29 | 1700 | 0.25 | 0.682957 | 0.874764 | 1.056263 | 0.191807 | 18.1590 | 0.7807 |
| 30 | 1700 | 0.00 | 0.682957 | 0.956105 | 1.130847 | 0.273148 | 24.1543 | 0.7143 |
| 31 | 850 | 0.00 | 0.682957 | 0.956105 | 1.279986 | 0.273148 | 21.3400 | 0.7143 |

---

## Appendix B — Aspen Plus evidence and reproducibility

All eight original software captures are separately available in the [screenshot index](../screenshots/README.md), including the flowsheet, convergence status and sensitivity results. The [reproduction guide](REPRODUCIBILITY.md) explains the Aspen settings and post-processing scripts. The source files and figures permit rebuilding the report; the original native Aspen models are now available in [models/](../models/README.md). The December 26 report revision and matching LaTeX source now identify the uploaded native models.

**December 26 same-workflow Aspen rerun:** See [rerun verification](RERUN_VERIFICATION.md) for normal reference and sensitivity calculations, six-stream mass and energy-flow checks, direct cooler duty, nonzero energy-balance residual, and new software screenshots. This does not constitute external independent or experimental validation.

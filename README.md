# Stationary Hydrogen Waste Heat Recovery — Aspen Plus V14

**Author:** Md Sazzadur Rahman  
**Institution:** LUT University — Energy Technology  
**Date:** December 23, 2026  
**Simulation Software:** Aspen Plus V14 (`PR-BM` property method, Sensitivity `S-1`)

---

## Quick Links

- **Full Technical Report (19 pages, PDF):** [H2_WHR_Full_Report_All_Color.pdf](./H2_WHR_Full_Report_All_Color.pdf)
- **Full Technical Documentation (Markdown):** [docs/TECHNICAL_REPORT.md](./docs/TECHNICAL_REPORT.md)
- **Complete 31-Run Sensitivity Dataset (CSV):** [data/h2_whr_sensitivity.csv](./data/h2_whr_sensitivity.csv)

---

## Abstract

This study evaluates a stationary recuperated **pure gaseous hydrogen (H₂)** power cycle for converting externally supplied waste heat into shaft work. Hydrogen circulates in a gas-phase closed loop and is **not burned**. The cycle consists of a compressor (`COMP`), countercurrent recuperator (`RECUP`), external heater (`HEAT`), turbine (`TURB`), and ambient cooler (`COOL`).

Using **Aspen Plus V14** (`PR-BM`), a two-variable sensitivity grid (`S-1`, 6 conductance levels × 5 pressure-loss levels = **30 grid cases + 1 separate reference run**, all returning **`OK`**) quantifies the competing effects of recuperator thermal conductance (`UA = 45.55–91.10 W/K`) and cold-side pressure drop (`Δp_c = 0.00–1.00 bar`).

- **At zero pressure loss (`Δp_c = 0 bar`):** Doubling conductance from `45.55 → 91.10 W/K` reduces external heater duty from `1.2800 → 1.1308 kW` (`−11.65%`) while maintaining net shaft output at `0.2731 kW`, raising net thermal efficiency from **`21.34% → 24.15%`** (**`+2.81` percentage points**, **`+13.19%` relative**).
- **Hydraulic penalty:** Even at doubled conductance (`91.10 W/K`), adding `0.25 bar` of cold-side pressure loss drops efficiency to **`18.16%`** — below the zero-loss reference (`21.34%`).
- **Break-even limit:** Interpolated zero net-power crossing occurs at **`Δp_c,0 ≈ 0.764 bar`**. At `1.00 bar`, net shaft output is negative (`−0.101146 kW`, `BWR = 1.1738`) at every conductance level.

---

## Process Flow Diagram

```mermaid
flowchart LR
    COMP["COMP\n2 to 4 bar\n(η_is = 0.80)"]
    RECUPC["RECUP\nCold Side\n(A = 0.05359 m²)"]
    HEAT["HEAT\n500 °C outlet"]
    TURB["TURB\n2 bar discharge\n(η_is = 0.85)"]
    RECUPH["RECUP\nHot Side"]
    COOL["COOL\n35 °C outlet"]

    COMP -->|"Stream 1"| RECUPC
    RECUPC -->|"Stream 2"| HEAT
    HEAT -->|"Stream 3"| TURB
    TURB -->|"Stream 4"| RECUPH
    RECUPH -->|"Stream 5"| COOL
    COOL -->|"Stream 6"| COMP
    RECUPH -.->|"Internal Heat Transfer"| RECUPC
```

---

## Base Operating Conditions

| Parameter | Value |
|---|---|
| Working fluid | Pure H₂ (gas phase, closed loop — not burned) |
| Thermodynamic property method | Peng–Robinson Boston–Mathias (`PR-BM`) |
| Circulating molar flow | `1 kmol/h` |
| Compressor inlet / outlet pressure | `2 / 4 bar` |
| Turbine discharge pressure | `2 bar` |
| Compressor / turbine isentropic efficiency | `0.80 / 0.85` |
| Mechanical efficiency | `1.00` (assumed) |
| Heater / cooler outlet temperature | `500 °C / 35 °C` |
| Recuperator arrangement & area | Countercurrent, fixed `A = 0.05359 m²` |
| Overall heat transfer coefficient (`U`) | `850, 1020, 1190, 1360, 1530, 1700 W/(m²·K)` |
| Conductance (`UA = U · A`) | `45.55, 54.66, 63.77, 72.88, 81.99, 91.10 W/K` |
| Cold-side outlet pressure (`p_out,c`) | `3.00, 3.25, 3.50, 3.75, 4.00 bar` (`Δp_c = 1.00 → 0.00 bar`) |

---

## Net Thermal Efficiency (`η_net`, %)

| `UA` (W/K) | `Δp_c = 0.00 bar` | `0.25 bar` | `0.50 bar` | `0.75 bar` | `1.00 bar` |
|---:|---:|---:|---:|---:|---:|
| **45.55** | 21.34 | 15.84 | 9.08 | 0.58 | −10.50 |
| **54.66** | 22.16 | 16.50 | 9.51 | 0.61 | −11.15 |
| **63.77** | 22.81 | 17.04 | 9.86 | 0.63 | −11.68 |
| **72.88** | 23.34 | 17.48 | 10.14 | 0.65 | −12.13 |
| **81.99** | 23.78 | 17.85 | 10.38 | 0.67 | −12.51 |
| **91.10** | **24.15** | 18.16 | 10.58 | 0.69 | −12.84 |

---

## Shaft Power & Back-Work Ratio (`Ẇ_C = 0.682957 kW`)

| `Δp_c` (bar) | `p_2` (bar) | `Ẇ_T` (kW) | `Ẇ_net` (kW) | `BWR` |
|---:|---:|---:|---:|---:|
| 0.00 | 4.00 | 0.956105 | 0.273148 | 0.7143 |
| 0.25 | 3.75 | 0.874764 | 0.191807 | 0.7807 |
| 0.50 | 3.50 | 0.786155 | 0.103198 | 0.8687 |
| 0.75 | 3.25 | 0.689034 | 0.006077 | 0.9912 |
| 1.00 | 3.00 | 0.581811 | −0.101146 | 1.1738 |

Linear interpolation of the zero-power crossing between `0.75` and `1.00 bar`:

$$\Delta p_{c,0} \simeq 0.75 + \frac{0.00607722}{0.00607722 + 0.101146}(1 - 0.75) = 0.764\ \mathrm{bar}$$

---

## Reference vs. Best Tested Grid Point

| Quantity | Reference (Row 31) | Best Tested (Row 30) |
|---|---:|---:|
| `U` (`W/(m²·K)`) | 850 | 1,700 |
| `UA` (`W/K`) | 45.5515 | 91.1030 |
| `Δp_c` (`bar`) | 0 | 0 |
| Turbine output `Ẇ_T` (`kW`) | 0.956105 | 0.956105 |
| Compressor demand `Ẇ_C` (`kW`) | 0.682957 | 0.682957 |
| External heat input `Q̇_H` (`kW`) | 1.279986 | 1.130847 |
| Net shaft power `Ẇ_net` (`kW`) | 0.273148 | 0.273148 |
| Back-work ratio (`BWR`) | 0.714312 | 0.714312 |
| Net thermal efficiency (`η_net`, `%`) | **21.3400** | **24.1543** |

---

## Verification Residuals (All 31 Runs)

| Derived Quantity | Maximum Residual |
|---|---:|
| Net shaft power (`Ẇ_net`) | `2.2 × 10⁻⁷ kW` |
| Heat input conversion (`Q̇_H`) | `4.64 × 10⁻⁷ kW` |
| Net thermal efficiency (`η_net`) | `1.19 × 10⁻⁴` percentage points |
| Back-work ratio (`BWR`) | `4.06 × 10⁻⁷` |
| Recuperator conductance (`UA`) | `0 W/K` |
| Cold-side pressure loss (`Δp_c`) | `0 bar` |

---

## Repository Structure

```text
H2-WHR-AspenPlus-Cycle/
├── README.md                          # Overview, PFD, key tables & links
├── H2_WHR_Full_Report_All_Color.pdf   # Full 19-page LUT University technical report (incl. Aspen screenshots)
├── docs/
│   └── TECHNICAL_REPORT.md            # Complete Markdown technical documentation (Sections 1–7 + Appendix A)
└── data/
    └── h2_whr_sensitivity.csv         # Complete 31-row Aspen Plus S-1 sensitivity dataset
```

---

## Author

**Md Sazzadur Rahman** — LUT University, Energy Technology

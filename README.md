# Stationary Hydrogen Waste Heat Recovery — Aspen Plus V14

**Author:** Md Sazzadur Rahman  
**Institution:** LUT University — Energy Technology  
**Full Report (19 pages):** [H2_WHR_Full_Report_All_Color.pdf](./H2_WHR_Full_Report_All_Color.pdf)

## Summary

Steady-state thermodynamic modelling and two-variable sensitivity study (`S-1`, 30 grid cases + separate reference run, all `OK`) of a closed-loop stationary **pure gaseous H₂** recuperated Brayton-type waste heat recovery cycle in **Aspen Plus V14** (`PR-BM`).

- **Cycle conditions:** `1 kmol/h` pure H₂ · `2 → 4 bar` compression (`η_is = 0.80`) · `500 °C` heater outlet · `2 bar` turbine discharge (`η_is = 0.85`) · `35 °C` cooler outlet
- **Recuperator grid:** Fixed area `A = 0.05359 m²`, `U = 850–1,700 W/(m²·K)` (`UA = 45.55–91.10 W/K`), cold-side pressure drop `Δp_c = 0.00–1.00 bar`

## Key Results

| Metric | Reference (`UA = 45.55 W/K`, `Δp_c = 0 bar`) | Best Tested (`UA = 91.10 W/K`, `Δp_c = 0 bar`) | Change |
|---|---:|---:|---|
| Net Shaft Power (`Ẇ_net`) | `0.273148 kW` | `0.273148 kW` | unchanged |
| External Heater Duty (`Q̇_H`) | `1.279986 kW` | `1.130847 kW` | `−11.65%` |
| Back-Work Ratio (`BWR`) | `0.7143` | `0.7143` | unchanged |
| Net Thermal Efficiency (`η_net`) | **`21.34%`** | **`24.15%`** | **`+2.81 pp` (`+13.19%` rel.)** |

- Even at doubled conductance (`91.10 W/K`), adding `0.25 bar` cold-side pressure loss drops efficiency to **`18.16%`** (below the zero-loss reference).
- Interpolated zero-power break-even crossing: **`Δp_c,0 ≈ 0.764 bar`**. At `1.00 bar`, net shaft output is negative (`BWR = 1.1738`) at every conductance level.
- Includes complete arithmetic consistency checks (residuals `≤ 2.2 × 10⁻⁷ kW`, `≤ 1.19 × 10⁻⁴` percentage points) and original Aspen Plus V14 screenshots covering all 31 rows.

# Sensitivity dataset

The original compact [h2_whr_sensitivity.csv](h2_whr_sensitivity.csv) is retained unchanged for compatibility. [h2_whr_sensitivity_full.csv](h2_whr_sensitivity_full.csv) preserves the extra reported precision and the native heater-duty column (cal/s) used in the report calculations. The plotting and verification scripts use the full table.

Both files represent the same Aspen Plus V14 S-1 data: 30 unique combinations (six overall heat transfer coefficients × five cold-side outlet pressures) and a separate reference run, case 31. Cases 5 and 31 have the same nominal inputs, not two independent design combinations. All were reported OK in Aspen; OK is a numerical convergence status, not experimental validation.

| Full CSV column | Unit | Explanation |
|---|---|---|
| case | — | Original case number (1–31) |
| status | — | Aspen status |
| U_W_m2_K | W/(m² K) | Overall heat transfer coefficient |
| UA_W_K | W/K | Conductance calculated as U × 0.05359 m² |
| cold_outlet_bar | bar | Recuperator cold-side outlet pressure |
| cold_pressure_loss_bar | bar | 4 bar minus the cold-side outlet pressure |
| compressor_kW | kW | Positive compressor work requirement |
| turbine_output_kW | kW | Positive turbine output magnitude; original Aspen WT sign is negative |
| heater_cal_s | cal/s | Native external heater duty |
| heater_kW | kW | Heat input, native duty × 0.004184 |
| net_power_kW | kW | Turbine output minus compressor demand |
| efficiency_percent | % | 100 × net power / external heat input |
| back_work_ratio | — | Compressor demand / turbine output |

Values are transcribed from the [original Aspen table screenshots](../screenshots/README.md), with derived columns and finite display precision. Negative efficiency is reported when the cycle consumes net shaft power rather than producing it. The approximately 0.764-bar zero crossing is interpolated, not an additional Aspen run.

# Native Aspen model files

The original Aspen models were saved in the LUT virtual desktop Documents folder on December 23, 2026, exported using Citrix Save To My Device and added to this repository on December 26, 2026.

| File | Purpose | Approximate size |
|---|---|---:|
| [H2WHR.apw](H2WHR.apw) | Reference cycle | 1.22 MB |
| [H2SENS.apw](H2SENS.apw) | Sensitivity study (object S-1) | 1.77 MB |

These are the original project files, not recreated or placeholder binaries. Open local copies with a licensed installation of Aspen Plus V14. Verify the property method, block inputs, stream results and run status before rerunning the sensitivity study. Save any modifications under a new filename so the archived originals remain intact.

The [reproduction guide](../docs/REPRODUCIBILITY.md), [full-precision dataset](../data/h2_whr_sensitivity_full.csv), [technical documentation](../docs/TECHNICAL_REPORT.md), and [original Aspen screenshots](../screenshots/README.md) provide the reported inputs, results and evidence.

The files' names and approximate sizes were checked after upload. Local copies were rerun in Aspen Plus V14 on December 26; this is same-workflow verification, not external independent or experimental validation. The December 26 report revision and matching LaTeX source now identify the uploaded native models.

**December 26 same-workflow Aspen rerun:** See [rerun verification](../docs/RERUN_VERIFICATION.md) for normal reference and sensitivity calculations, six-stream mass and energy-flow checks, direct cooler duty, nonzero energy-balance residual, and new software screenshots. This does not constitute external independent or experimental validation.

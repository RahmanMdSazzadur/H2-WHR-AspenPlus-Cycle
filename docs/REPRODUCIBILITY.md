# Reproduction and verification

## 1. Get the project

```bash
git clone https://github.com/RahmanMdSazzadur/H2-WHR-AspenPlus-Cycle.git
cd H2-WHR-AspenPlus-Cycle
```

## 2. Verify the numerical table

Run the standard-library Python check (Python 3):

```bash
python validate_data.py
```

It verifies consecutive case numbering, 30 unique sensitivity settings plus the separate reference, OK status, and arithmetic consistency of conductance, pressure loss, shaft power, heater conversion, efficiency and back-work ratio. It prints residuals and the interpolated break-even point. These are arithmetic checks using reported Aspen results, not independent thermodynamic model validation.

## 3. Reproduce the figures

```bash
python -m pip install -r requirements.txt
python reproduce_plots.py
```

The script generates PNG and vector PDF charts in `generated/` from the full dataset. The committed figures in [figures/](../figures/) are ready to view. They are data-derived plots rather than native Aspen plot screenshots. The separate [screenshots/](../screenshots/) directory contains the original Aspen visual evidence.

## 4. Build the LaTeX report

Install a normal TeX Live distribution (or use Overleaf). The source is in the repository root and expects the committed `figures/` and `screenshots/` folders.

```bash
pdflatex H2_WHR_Full_Report.tex
pdflatex H2_WHR_Full_Report.tex
```

Figure 1 is a clean standalone vector TikZ diagram; its source and compiled PDF are in `figures/`. To rebuild just that diagram:

```bash
cd figures
pdflatex figure_01_process_flow_diagram.tex
```

The corrected published PDF is [H2_WHR_Full_Report_All_Color.pdf](../H2_WHR_Full_Report_All_Color.pdf), including the explicit multiplication in Equation (1) and the clean vector process diagram.

## 5. Aspen Plus independent rerun

The original native models are available in [models/](../models/README.md): [H2WHR.apw](../models/H2WHR.apw) (reference) and [H2SENS.apw](../models/H2SENS.apw) (sensitivity). Download or clone the files, open copies using a licensed installation of Aspen Plus V14, verify the property method, streams, block specifications and convergence, then rerun the reference case and sensitivity object S-1. Compare the output against the archived 31-run CSV, accounting for reporting precision and the separate reference run. Preserve the originals and save any modified case under a new filename. The repository provides the original run evidence and calculation checks; an independent Aspen rerun is still required for independent simulation validation. The December 26 report revision and matching LaTeX source now identify the uploaded native models.

## 6. Scope and validation

The model is a stationary gas-phase recuperated cycle with pure gaseous H₂ as the working fluid, not a fuel. Boundary temperatures and flow are fixed; the ideal zero-pressure-loss comparison is not a manufacturable heat exchanger design. A real heat source, cooling medium, equipment geometry, auxiliary demand, experimental measurements and independent model verification remain future work.

**December 26 same-workflow Aspen rerun:** See [rerun verification](RERUN_VERIFICATION.md) for normal reference and sensitivity calculations, six-stream mass and energy-flow checks, direct cooler duty, nonzero energy-balance residual, and new software screenshots. This does not constitute external independent or experimental validation.

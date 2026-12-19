# Data and code for "A boiling correlation for one-dimensional simulation of cryogenic transfer line chilldown"

John Rising, Helogen Corporation, 9610 S La Cienega Blvd, Inglewood, CA 90301, United States.
Contact: johnrising@alum.mit.edu.
Replication archive of the paper, submitted to the *International Journal of Heat and Mass Transfer*. Version 1.1.0.

The archive holds what is needed to check and rerun every number, table and figure of the paper and its
supplement: the simulation and analysis code, the experimental data used (some digitized from published figures;
see "Third-party data"), and the stored OpenFLUME 0.5.2 runs from which the tables are computed. The measured data
of these and further tests, with the scoring rules and a standalone scorer, are also published as the chilldown
database (doi:10.5281/zenodo.25409340). Version 1.0.0 of this archive (doi:10.5281/zenodo.24122036) belongs to an
earlier version of the manuscript with a different correlation.

## Contents

The layout is that of the working directory of the study, so the scripts run unchanged from the root of the archive.

| Path | Content |
|---|---|
| `ofchill/` | Pipeline that builds OpenFLUME networks for each data set, applies the correlation, runs and scores the runs. Entry point `python -m ofchill.devset run`. `constants.py`: the UF meter delay (2.75 s); `lowg_window.py`, `lowg_score.py`: end of the low gravity window and the window scoring rule; `blind2.py`: prediction set 2. `NOTES.md`: solver behavior that matters; `tests/`: tests of the correlation expression |
| `analysis/paper_c16.py` | Every number, table and figure of the paper and supplement from the stored runs (no simulation) |
| `analysis/check_*.py`, `dev_*.py`, `compare_versions.py` | Checks reported in the supplement (statement of the correlation, transition exponent, KAIST boundary conditions, regimes, GRC rig) and the run-by-run comparison of two results folders |
| `analysis/apriori/` | Analysis of the low gravity data before simulation, with records cut at the end of the low gravity window (supplement S4). `REPORT.md` describes the scripts; `out/` holds their tables |
| `analysis/redesign/` | Data-implied film boiling coefficient (`db.py`, `out/*.pkl`), gravity analysis (`grav.py`), leave-one-data-set-out (`lodo.py`), and the run scripts (`run_paper052.sh` and the `run_paper050*.sh` scripts it calls) |
| `analysis/digitize_*.py`, `extract_kaist_vector.py` | Extraction of the published data in `data/` (the source PDFs are not included) |
| `data/` | Measured wall temperatures and boundary conditions of the data sets of the paper, one folder per experiment with a README on its source |
| `results_v052/` | Stored runs (OpenFLUME 0.5.2). `<tag>/index.json` maps each run to `_cache/<hash>.npz` (histories) and `.json` (metadata); `<tag>/summary_*.csv`, `stations_*.csv` are the scored tables. `c16n3_C_r=0.28,K0=10` is the correlation (c16f); the other tags are the C_r grid, ablations, the four published correlations, the coarse-resolution and K0 runs; `blind2/` prediction set 2; `grch2_rig/`, `kaist_bc_measured/` supplement S7 and S9; `lowg_window/` the C_r grid under the window rule; `paper16/` the tables written by `paper_c16.py` |
| `notes/` | `paper16/`: snapshot of the numbers quoted in the paper; `blind_results2_v052/` (with `window/`, the scoring used in the paper): prediction set 2 report; `blind_results2/`: the frozen first record of prediction set 2 (OpenFLUME 0.5.0); `preregistration_blind2.md`: its protocol and dated deviations; `lowg_window.md`, `lowg_window_results.md`: the low gravity window of each test and the data it excludes; `compare_v050_v052.csv`: every run on OpenFLUME 0.5.0 and 0.5.2 compared (all runs not affected by the meter delay are bit-identical); `grch2_rig/`: GRC rig analysis; development logs |
| `paper/figures/`, `paper/tables/` | Figures and generated tables as in the paper and supplement |

## Software

Python 3.12, OpenFLUME 0.5.2 (doi:10.5281/zenodo.25405833, `pip install openflume==0.5.2`, MIT license), CoolProp
7.2.0 (the version OpenFLUME's equations of state match; `ofchill` refuses to run with another), NumPy 2.5.5,
SciPy 1.18.1, pandas 3.1.2, Matplotlib 3.11.2; the full pinned list is `requirements-v052.txt`. Every simulation
used the unmodified OpenFLUME package, with the lagged closure state; the correlation is supplied to it as an
expression (`ofchill/closures.py`).

## Reproducing

From the archive root:

```bash
python3.12 -m venv .venv052 && .venv052/bin/pip install -r requirements-v052.txt
export OFCHILL_RESULTS=results_v052 OFCHILL_CLOSURE_STATE=lagged

# every number, table and figure from the stored runs (a few minutes; tables to paper/tables/, figures to paper/figures/,
# numbers to results_v052/paper16/numbers.md)
PYTHONPATH=analysis:. .venv052/bin/python analysis/paper_c16.py numbers suppfigs tables figs grid

# rerun every simulation (about an hour on 14 workers); runs are cached in results_v052/_cache/ by a hash of the
# network, the result format and the OpenFLUME version, so stored runs are reused unless removed
OFCHILL_WORKERS=14 zsh analysis/redesign/run_paper052.sh
```

The low gravity tests are scored up to the end of the low gravity window of each test (`notes/lowg_window.md`);
`OFCHILL_LOWG_WINDOW=0` scores whole records. Floating-point differences between platforms can move individual
numbers in the last digits.

## Third-party data

The experiments were not done by the author. The files in `data/` are the measurements of the original authors,
as distributed with their publications or extracted and digitized by the author from published figures. They are
included so that the paper can be checked and remain the work of the original authors: cite the original source
when using them. The license in `LICENSE-DATA.md` covers only the author's own files. No source figures, QC overlays
or source PDFs are included.

| Path | Source | Status |
|---|---|---|
| `data/uf2016/` | Darr et al., *npj Microgravity* 2, 16033 (2016), supplementary data file | CC BY 4.0 |
| `data/hartwig2022_F2/` | Hartwig et al., *npj Microgravity* 8, 33 (2022), digitized | CC BY 4.0 |
| `data/uf2017_npj/` | Chung et al., *npj Microgravity* 7, 21 (2021), digitized | CC BY 4.0 |
| `data/darr2016ijhmt_1g_vertical/` | Tests 31 and 40 of Darr et al., *Int. J. Heat Mass Transf.* 103 (2016), digitized from the replot in Kassemi et al., NASA NTRS 20240013323 | No licence granted; see the note below |
| `data/kaist_7m/` | Jin, PhD thesis, KAIST (2019), hdl:10203/283367, extracted from the thesis charts | Public full text; no data licence |
| `data/grc_lh2_upflow/` | Sakowski et al., AIAA 2018-4884 (NTRS 20180007316, 20180007083); LeClair et al. (2025) | NTRS records public use permitted; no data licence |
| `data/grc_ch4o2_horizontal/` | Hartwig et al., *Appl. Therm. Eng.* 205, 118042 (2022), accepted manuscript | Numerical values only; no data licence |
| `data/nbs9264/`, `data/nbs9264_fig09/` | Brennan et al., NBS Report 9264 (1966), NASA-CR-81338, digitized | US government work |
| `data/nbs_cr91256_length/` | Steward, Smith and Brennan, NASA-CR-91256 (1967), digitized | US government work |

**Tests 31 and 40.** These are not the original data files of Darr et al. (2016); no public data file for those tests
exists. The values were digitized from the plots in Kassemi et al. (NASA NTRS 20240013323; *Int. J. Heat Mass
Transf.* 2025, doi:10.1016/j.ijheatmasstransfer.2024.126385), which replot Darr's measurements. They are
approximations with digitization error (see the folder README), included only so that the results can be checked.
For any other use, obtain the data from the original authors.

## Citation

Cite the paper (Rising, J., "A boiling correlation for one-dimensional simulation of cryogenic transfer line
chilldown", submitted to the *International Journal of Heat and Mass Transfer*) and this archive. `CITATION.cff`
has the metadata.

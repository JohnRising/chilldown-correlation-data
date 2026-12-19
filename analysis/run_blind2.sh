#!/bin/zsh
# Blind prediction set 2 (notes/preregistration_blind2.md): frozen c16f, one production run per test, the grid check
# (N/2, 2N) on the first test of each set, and the result tables in notes/blind_results2/. Runs are cached by config
# hash in results_v050/, so rerunning this script does not re-solve finished runs.
cd "$(dirname $0)/.."
# OFCHILL_PY, OFCHILL_RESULTS_DIR: environment and results folder (default the 0.5.0 record; run_paper052.sh sets 0.5.2)
R=${OFCHILL_RESULTS_DIR:-results_v050}
export OFCHILL_RESULTS=$R OFCHILL_CLOSURE_STATE=lagged
PY=${OFCHILL_PY:-.venv050/bin/python}
W=${OFCHILL_WORKERS:-8}
echo "=== $(date) production"; $PY -m ofchill.blind2 run --workers $W
echo "=== $(date) grid check"; $PY -m ofchill.blind2 grid --workers $W
echo "=== $(date) report"; $PY -m ofchill.blind2 report
echo "=== $(date) window rule"; $PY -m ofchill.lowg_score blind2 --out ${OFCHILL_BLIND2_OUT:-notes/blind_results2}/window
echo "=== done $(date)"

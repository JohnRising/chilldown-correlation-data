#!/bin/zsh
# Supplement runs of the c16f paper on OpenFLUME 0.5.0, after run_paper050.sh: transition exponent (S2), KAIST
# measured boundary conditions (S6), regime activity, GRC-H2 rig networks (S7), expression and algorithm checks (S2).
cd "$(dirname $0)/../.."
# OFCHILL_PY, OFCHILL_RESULTS_DIR: environment and results folder (default the 0.5.0 record; run_paper052.sh sets 0.5.2)
R=${OFCHILL_RESULTS_DIR:-results_v050}
export OFCHILL_CLOSURE_STATE=lagged OFCHILL_MAX_WORKERS=${OFCHILL_WORKERS:-8}
PY=${OFCHILL_PY:-.venv050/bin/python}
W=${OFCHILL_WORKERS:-8}
V="c16n3:C_r=0.28,K0=10"
while pgrep -f "run_paper050.sh" > /dev/null; do sleep 30; done
echo "=== $(date) transition m=1"
OFCHILL_RESULTS=$R $PY -m ofchill.devset run --res devH --workers $W --no-plots --variant "$V,m=1" --sets uf f2 darr kaist
echo "=== $(date) KAIST measured BC"
OFCHILL_RESULTS=$R/kaist_bc_measured OFCHILL_RESULTS_BASE=$R OFCHILL_KAIST_BC=measured \
  $PY -m ofchill.devset run --res devH --workers $W --no-plots --variant "$V" --sets kaist --tier 1
echo "=== $(date) regimes"
PYTHONPATH=. OFCHILL_RESULTS=$R $PY analysis/dev_regimes.py --variant "$V" --res devH --sets uf f2 darr kaist nbs ch4o2 grch2sm
echo "=== $(date) GRC-H2 rig"
for c in run3b runrefs runall; do OFCHILL_RESULTS=$R $PY analysis/dev_grch2_rig.py $c $W; done
for c in data analyse summary sensor; do OFCHILL_RESULTS=$R $PY analysis/dev_grch2_rig.py $c; done
echo "=== $(date) checks"
# the network check compares the recorded h with the end-of-step state, so it runs with the current closure state
env -u OFCHILL_CLOSURE_STATE OFCHILL_RESULTS=$R $PY analysis/check_expr_c16.py
PYTHONPATH=. OFCHILL_RESULTS=$R $PY analysis/check_algorithm_table.py
echo "=== done $(date)"

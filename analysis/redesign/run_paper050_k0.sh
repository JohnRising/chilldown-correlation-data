#!/bin/zsh
# Design-resolution (coarse) runs behind the K_0 paragraph of supplement S5 on OpenFLUME 0.5.0 (as run_step6b/6c/7.sh):
# no non-equilibrium (c15, C_r 0.26) and K_0 = 5, 10, 20 (c16n3, C_r 0.26) on the hydrogen sets; the saturated vapor
# cp in Ja_w (c16n) and the term in two-phase nodes only (c16n2) on all sets, with c15 at the same C_r (0.28) for
# comparison.
cd "$(dirname $0)/../.."
# OFCHILL_PY, OFCHILL_RESULTS_DIR: environment and results folder (default the 0.5.0 record; run_paper052.sh sets 0.5.2)
R=${OFCHILL_RESULTS_DIR:-results_v050}
export OFCHILL_RESULTS=$R OFCHILL_CLOSURE_STATE=lagged OFCHILL_MAX_WORKERS=${OFCHILL_WORKERS:-8}
PY=${OFCHILL_PY:-.venv050/bin/python}
W=${OFCHILL_WORKERS:-8}
run() { echo "=== $(date) $1 [$2]"; $PY -m ofchill.devset run --res coarse --workers $W --no-plots --variant "$1" --sets ${=2}; }
for v in "c15" "c16n3:C_r=0.26,K0=5" "c16n3:C_r=0.26,K0=10" "c16n3:C_r=0.26,K0=20"; do run "$v" "grch2 nbs"; done
for v in "c16n:C_r=0.28,K0=10" "c16n2:C_r=0.28,K0=10" "c15:C_r=0.28"; do run "$v" "grch2 nbs ch4o2 kaist uf f2 darr"; done
echo "=== done $(date)"

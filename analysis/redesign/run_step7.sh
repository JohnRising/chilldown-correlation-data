#!/bin/zsh
# step 7: K0 sensitivity on the hydrogen discussion sets (coarse; NOT used for selection) and dev-resolution runs of the
# final closure (c16n3, C_r 0.26, K0 10) + UF long-horizon (devH) runs of c15 (C_r 0.28) for comparison
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
run() { echo "=== $(date) $*"; $PY -m ofchill.devset run --workers 4 --no-plots "$@"; }
run --res coarse --variant "c16n3:C_r=0.26,K0=5" --sets grch2 nbs
run --res coarse --variant "c16n3:C_r=0.26,K0=20" --sets grch2 nbs
run --res dev --variant "c16n3:C_r=0.26,K0=10"
run --res devH --variant "c16n3:C_r=0.26,K0=10" --sets uf f2 darr kaist
run --res devH --variant "c15:C_r=0.28" --sets uf f2 darr kaist
echo "=== done $(date)"

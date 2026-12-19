#!/bin/zsh
# step 6c: non-equilibrium with mean vapour cp (ne='ja3'), all sets; c15 (C_r 0.26) discussion sets for reference
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
while pgrep -f "run_step5d" > /dev/null; do sleep 30; done
v="c16n3:C_r=0.26,K0=10"
echo "=== $(date) $v"; $PY -m ofchill.devset run --res coarse --workers 4 --no-plots --variant "$v" --sets grch2 nbs ch4o2 kaist uf f2 darr
echo "=== $(date) $v coarseH"; $PY -m ofchill.devset run --res coarseH --workers 4 --no-plots --variant "$v" --sets uf f2 darr kaist
echo "=== done $(date)"

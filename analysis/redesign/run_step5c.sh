#!/bin/zsh
# step 6b: non-equilibrium in two-phase nodes only (ne='ja2'), all sets
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
while pgrep -f "run_step5b" > /dev/null; do sleep 30; done
v="c16n2:C_r=0.28,K0=10"
echo "=== $(date) $v"; $PY -m ofchill.devset run --res coarse --workers 4 --no-plots --variant "$v" --sets grch2 nbs ch4o2 kaist uf f2 darr
echo "=== done $(date)"

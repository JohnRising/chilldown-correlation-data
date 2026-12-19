#!/bin/zsh
# step 9: final closure (c16n3, C_r 0.28 = dev-resolution fitting-set optimum, K0 10) at dev on the discussion sets
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
while pgrep -f "run_step8" > /dev/null; do sleep 30; done
v="c16n3:C_r=0.28,K0=10"
echo "=== $(date) $v dev"; $PY -m ofchill.devset run --res dev --workers 4 --no-plots --variant "$v"
echo "=== done $(date)"

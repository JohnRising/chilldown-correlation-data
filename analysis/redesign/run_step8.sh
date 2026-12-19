#!/bin/zsh
# step 8: C_r grid of the final structure at the dev resolution, fitting set (devH); first 0.28, 0.27, then 0.30, 0.29
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
for v in "c16n3:C_r=0.30,K0=10" "c16n3:C_r=0.29,K0=10"; do
  echo "=== $(date) $v"; $PY -m ofchill.devset run --res devH --workers 4 --no-plots --variant "$v" --sets uf f2 darr kaist
done
echo "=== done $(date)"

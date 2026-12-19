#!/bin/zsh
# step 5d: refine C_r and the (C_r, F_g) grid on the fitting set (res coarseH)
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
while pgrep -f "run_step5c" > /dev/null; do sleep 30; done
for v in "c15:C_r=0.25" "c15:C_r=0.27" "c16g:C_r=0.25,F_g=1.21" "c16g:C_r=0.25,F_g=1.1" "c16g:C_r=0.23,F_g=1.3"; do
  echo "=== $(date) $v"; $PY -m ofchill.devset run --res coarseH --workers 4 --no-plots --variant "$v" --sets uf f2 darr kaist
done
echo "=== done $(date)"

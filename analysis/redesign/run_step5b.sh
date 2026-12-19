#!/bin/zsh
# step 5b: UF long-horizon scoring runs (res coarseH; other fitting sets reuse the coarse cache)
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
while pgrep -f run_step5.sh > /dev/null; do sleep 30; done
for v in "c15:C_r=0.22" "c15" "c15:C_r=0.28" "c15:C_r=0.30" "c16g:C_r=0.24,F_g=1.21" "c16g:C_r=0.26,F_g=1.21"; do
  echo "=== $(date) $v"; $PY -m ofchill.devset run --res coarseH --workers 4 --no-plots --variant "$v" --sets uf f2 darr kaist
done
echo "=== done $(date)"

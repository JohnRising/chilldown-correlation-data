#!/bin/zsh
# step 5f: UF c4 at coarseH with its end override (cached = coarse run) for every coarseH variant
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
while pgrep -f "run_step5[de]" > /dev/null; do sleep 30; done
for v in "c15:C_r=0.22" "c15" "c15:C_r=0.25" "c15:C_r=0.27" "c15:C_r=0.28" "c15:C_r=0.30" "c16g:C_r=0.24,F_g=1.21" "c16g:C_r=0.26,F_g=1.21" "c16g:C_r=0.25,F_g=1.21" "c16g:C_r=0.25,F_g=1.1" "c16g:C_r=0.23,F_g=1.3" "c16n3:C_r=0.26,K0=10"; do
  echo "=== $(date) $v"; $PY -m ofchill.devset run --res coarseH --workers 4 --no-plots --retry-failed --variant "$v" --sets uf f2 darr kaist
done
echo "=== done $(date)"

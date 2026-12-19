#!/bin/zsh
# Supporting runs for the c16f paper, part 3 (after part 2): ablation without vapour non-equilibrium (c15f) on all
# sets at devH (cache hits except the smoothed GRC-H2 BC)
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
while pgrep -f "run_paper16b.sh" > /dev/null; do sleep 60; done
echo "=== $(date) c15f"
$PY -m ofchill.devset run --res devH --workers 4 --no-plots --variant "c15:C_r=0.28" --sets uf f2 darr kaist nbs ch4o2 grch2sm
echo "=== done $(date)"

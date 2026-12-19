#!/bin/zsh
# closure redesign step 5/6 coarse batch (sequential; each devset call uses <= 4 workers)
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
FIT=(uf f2 darr kaist)
DISC=(grch2 ch4o2 nbs)
run() { echo "=== $(date) $*"; $PY -m ofchill.devset run --res coarse --workers 4 --no-plots "$@"; }
run --variant "c16g:C_r=0.26,F_g=1.21" --sets $FIT
run --variant "c16g:C_r=0.24,F_g=1.21" --sets $FIT
run --variant "c16n:C_r=0.28,K0=10" --sets $FIT $DISC
run --variant "c16g:C_r=0.26,F_g=1.21" --sets $DISC
echo "=== done $(date)"

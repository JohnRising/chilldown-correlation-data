#!/bin/zsh
# Design-resolution (coarseH) runs behind supplement Table S5 (gravity factor) and the coarse-grid C_r optimum quoted
# in Section 4, on OpenFLUME 0.5.0: the variants of run_step5b/5d/5f.sh plus the final structure (c16n3) grid.
cd "$(dirname $0)/../.."
# OFCHILL_PY, OFCHILL_RESULTS_DIR: environment and results folder (default the 0.5.0 record; run_paper052.sh sets 0.5.2)
R=${OFCHILL_RESULTS_DIR:-results_v050}
export OFCHILL_RESULTS=$R OFCHILL_CLOSURE_STATE=lagged OFCHILL_MAX_WORKERS=${OFCHILL_WORKERS:-8}
PY=${OFCHILL_PY:-.venv050/bin/python}
W=${OFCHILL_WORKERS:-8}
while pgrep -f "run_paper050_supp.sh" > /dev/null; do sleep 30; done
for v in "c15:C_r=0.22" "c15" "c15:C_r=0.25" "c15:C_r=0.27" "c15:C_r=0.28" "c15:C_r=0.30" \
         "c16g:C_r=0.24,F_g=1.21" "c16g:C_r=0.26,F_g=1.21" "c16g:C_r=0.25,F_g=1.21" "c16g:C_r=0.25,F_g=1.1" \
         "c16g:C_r=0.23,F_g=1.3" \
         "c16n3:C_r=0.24,K0=10" "c16n3:C_r=0.25,K0=10" "c16n3:C_r=0.26,K0=10" "c16n3:C_r=0.27,K0=10" \
         "c16n3:C_r=0.28,K0=10" "c16n3:C_r=0.30,K0=10"; do
  echo "=== $(date) $v"; $PY -m ofchill.devset run --res coarseH --workers $W --no-plots --variant "$v" --sets uf f2 darr kaist
done
echo "=== done $(date)"

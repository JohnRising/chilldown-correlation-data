#!/bin/zsh
# All simulations of the paper on OpenFLUME 0.5.2 (.venv052, results_v052/): the run_paper050*.sh scripts and the blind
# set 2 runs with the 0.5.2 environment and results folder, then the low-g window C_r grid. Blind set 2 tables go to
# notes/blind_results2_v052/ (notes/blind_results2/ keeps the frozen 0.5.0 record).
cd "$(dirname $0)/../.."
export OFCHILL_PY=.venv052/bin/python OFCHILL_RESULTS_DIR=results_v052 OFCHILL_BLIND2_OUT=notes/blind_results2_v052
mkdir -p results_v052 $OFCHILL_BLIND2_OUT
for s in run_paper050 run_paper050_supp run_paper050_coarse run_paper050_k0 run_paper050_db; do
  echo "##### $(date) $s"; zsh analysis/redesign/$s.sh
done
echo "##### $(date) blind set 2"; zsh analysis/run_blind2.sh
echo "##### $(date) low-g window C_r grid"
OFCHILL_RESULTS=results_v052 OFCHILL_CLOSURE_STATE=lagged $OFCHILL_PY -m ofchill.lowg_score grid --out results_v052/lowg_window
echo "##### done $(date)"

#!/bin/zsh
# Reference runs of the data-implied coefficient database (supplement S3; analysis/redesign/out/dba_c15.pkl) on
# OpenFLUME 0.5.0: c15 (C_r 0.28) at res dev on every good-data case, then db.py and apriori.py augment.
cd "$(dirname $0)/../.."
# OFCHILL_PY, OFCHILL_RESULTS_DIR: environment and results folder (default the 0.5.0 record; run_paper052.sh sets 0.5.2)
R=${OFCHILL_RESULTS_DIR:-results_v050}
export OFCHILL_RESULTS=$R OFCHILL_CLOSURE_STATE=lagged OFCHILL_MAX_WORKERS=${OFCHILL_WORKERS:-8}
PY=${OFCHILL_PY:-.venv050/bin/python}
W=${OFCHILL_WORKERS:-8}
V="c15:C_r=0.28"
while pgrep -f "run_paper050_coarse.sh" > /dev/null; do sleep 30; done
echo "=== $(date) $V dev"
$PY -m ofchill.devset run --res dev --workers $W --no-plots --variant "$V"
$PY -m ofchill.devset run --res dev --workers $W --no-plots --variant "$V" --sets grch2shape
echo "=== $(date) database"
PYTHONPATH=. $PY analysis/redesign/db.py --ref "$V" --res dev --out db.pkl
PYTHONPATH=. $PY analysis/redesign/apriori.py augment
cp analysis/redesign/out/dba.pkl analysis/redesign/out/dba_c15.pkl
echo "=== done $(date)"

#!/bin/zsh
# Supporting runs for the c16f paper, part 4 (after part 3): grid checks for the hydrogen lines with N halved
# (N doubled is not possible: the hydrogen expression is 10.4 MB per conductor and the N = 60 network exceeds the
# Node string limit of the OpenFLUME bridge)
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
while pgrep -f "run_paper16c.sh" > /dev/null; do sleep 60; done
V="c16n3:C_r=0.28,K0=10"
echo "=== $(date) grid N15 GRC"; $PY -m ofchill.devset run --res N15dt0.05 --workers 4 --no-plots --variant "$V" --sets grch2sm --only GRC-H2sm__3b
echo "=== $(date) grid N15 NBS"; $PY -m ofchill.devset run --res N15dt0.5 --workers 4 --no-plots --variant "$V" --sets nbs --only NBS-LH2__fig02
echo "=== done $(date)"

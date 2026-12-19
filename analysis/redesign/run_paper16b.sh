#!/bin/zsh
# Supporting runs for the c16f paper, part 2 (after run_paper16.sh):
#  1. ablation: no property-ratio factor on superheated-vapour nodes (Taylor exponent 0)
#  2. grid / time-step checks of c16f: N doubled and dt halved on one case of each geometry
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
while pgrep -f "run_paper16.sh" > /dev/null; do sleep 60; done
V="c16n3:C_r=0.28,K0=10"
echo "=== $(date) no Taylor"
$PY -m ofchill.devset run --res devH --workers 4 --no-plots --variant "$V,n_vp0=0,n_vp1=0" --sets uf f2 darr kaist nbs ch4o2 grch2sm
for r in N40dt0.05 N20dt0.025; do
  echo "=== $(date) grid $r UF/Darr"; $PY -m ofchill.devset run --res $r --workers 4 --no-plots --variant "$V" --sets uf darr --only UF__c7 Darr__t31
done
for r in N60dt0.05 N30dt0.025; do
  echo "=== $(date) grid $r GRC"; $PY -m ofchill.devset run --res $r --workers 4 --no-plots --variant "$V" --sets grch2sm ch4o2 --only GRC-H2sm__3b GRC-CH4O2
done
for r in N60dt0.5 N30dt0.25; do
  echo "=== $(date) grid $r NBS"; $PY -m ofchill.devset run --res $r --workers 4 --no-plots --variant "$V" --sets nbs --only NBS-LH2__fig02
done
for r in N56dt0.25 N28dt0.125; do
  echo "=== $(date) grid $r KAIST"; $PY -m ofchill.devset run --res $r --workers 4 --no-plots --variant "$V" --sets kaist --only KAIST__LN2_case6
done
echo "=== done $(date)"

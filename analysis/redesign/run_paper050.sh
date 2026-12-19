#!/bin/zsh
# All simulations of the c16f paper on OpenFLUME 0.5.0 (results_v050/): the runs of run_paper16{,b,c,d}.sh and the
# devH C_r grid of run_step7/8.sh, in one batch. New in 0.5.0: the hydrogen lines can be checked with N doubled
# (the 0.4.1 Node bridge string limit is gone), so the N60 GRC-H2 and NBS checks are added.
cd "$(dirname $0)/../.."
# OFCHILL_PY, OFCHILL_RESULTS_DIR: environment and results folder (default the 0.5.0 record; run_paper052.sh sets 0.5.2)
R=${OFCHILL_RESULTS_DIR:-results_v050}
export OFCHILL_RESULTS=$R OFCHILL_CLOSURE_STATE=lagged OFCHILL_MAX_WORKERS=${OFCHILL_WORKERS:-8}
PY=${OFCHILL_PY:-.venv050/bin/python}
W=${OFCHILL_WORKERS:-8}
ALL=(uf f2 darr kaist nbs ch4o2 grch2sm)
FIT=(uf f2 darr kaist)
HOR=(f2 kaist nbs ch4o2)
V="c16n3:C_r=0.28,K0=10"
run() { echo "=== $(date) $1 [$2]"; $PY -m ofchill.devset run --res devH --workers $W --no-plots --variant "$1" --sets ${=2}; }
grid() { echo "=== $(date) grid $1 $2"; $PY -m ofchill.devset run --res $1 --workers $W --no-plots --variant "$V" --sets ${=2} --only ${=3}; }
# correlation and C_r grid (fitting set)
run "$V" "$ALL"
for c in 0.26 0.27 0.29 0.30; do run "c16n3:C_r=$c,K0=10" "$FIT"; done
# published correlations
for v in miropolskii db_vapor darrHartwig jin2019; do run "$v" "$ALL"; done
# ablations
run "c15:C_r=0.28" "$ALL"
run "$V,n_vp0=0,n_vp1=0" "$ALL"
run "$V,floorT=1" "$ALL"
run "$V,chf=katto" "$ALL"
run "$V,grav=1" "$HOR"
run "$V,grav=1,strat=1" "$HOR"
# grid and time step checks
for r in N40dt0.05 N20dt0.025; do grid $r "uf darr" "UF__c7 Darr__t31"; done
for r in N60dt0.05 N30dt0.025 N15dt0.05; do grid $r "grch2sm ch4o2" "GRC-H2sm__3b GRC-CH4O2"; done
for r in N60dt0.5 N30dt0.25 N15dt0.5; do grid $r "nbs" "NBS-LH2__fig02"; done
for r in N56dt0.25 N28dt0.125; do grid $r "kaist" "KAIST__LN2_case6"; done
# GRC-H2 with the constant Re-derived flow and the measured 3b flow (res dev; Sections 6.2, S7)
$PY -m ofchill.devset run --res dev --workers $W --no-plots --variant "$V" --sets grch2
# resolution sensitivity of the 11 atm subcooled NBS run with and without the property ratio factor (S5)
for v in "$V" "$V,n_vp0=0,n_vp1=0"; do
  for r in N28dt0.5 N29dt0.5 N31dt0.5 N32dt0.5 N30dt0.45 N30dt0.48 N30dt0.52 N30dt0.55; do
    $PY -m ofchill.devset run --res $r --workers $W --no-plots --variant "$v" --sets nbs --only NBS-LH2sub__fig07
  done
done
echo "=== done $(date)"

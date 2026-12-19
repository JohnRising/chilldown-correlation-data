#!/bin/zsh
# Supporting runs for the c16f paper (2026-11-13), all at res devH (UF horizon 1.3 x record; other sets = dev,
# served from the cache where the model is unchanged):
#  1. c16f with the smoothed GRC-H2 flow BC (all 8 tests; set grch2sm) and all other sets
#  2. published correlations (Miropolskii as in GFSSP; vapour Dittus-Boelter at the full mass flux) with the
#     current BC rules (KAIST constant table-average BC, UF horizon, smoothed GRC-H2)
#  3. model-selection alternatives of c16f: property-ratio factor on the dispersed-flow vapour term (floorT),
#     Katto-Ohno heated-length CHF, horizontal Bromley term (full perimeter), stratified wetted fraction with the
#     Bromley term on the wetted part (horizontal sets only for the last two: vertical / low-g unchanged)
#  4. dedicated closures: Darr-Hartwig LH2 set, Jin 2019 set
cd "$(dirname $0)/../.."
export OFCHILL_RESULTS=results_dev OFCHILL_CLOSURE_STATE=lagged
PY=.venv041/bin/python
ALL=(uf f2 darr kaist nbs ch4o2 grch2sm)
HOR=(f2 kaist nbs ch4o2)
run() { echo "=== $(date) $1 [$2]"; $PY -m ofchill.devset run --res devH --workers 4 --no-plots --variant "$1" --sets ${=2}; }
run "c16n3:C_r=0.28,K0=10" "grch2sm"
run "c16n3:C_r=0.28,K0=10" "$ALL"
run "miropolskii" "$ALL"
run "db_vapor" "$ALL"
run "c16n3:C_r=0.28,K0=10,floorT=1" "$ALL"
run "c16n3:C_r=0.28,K0=10,chf=katto" "$ALL"
run "c16n3:C_r=0.28,K0=10,grav=1" "$HOR"
run "c16n3:C_r=0.28,K0=10,grav=1,strat=1" "$HOR"
run "darrHartwig" "$ALL"
run "jin2019" "$ALL"
echo "=== done $(date)"

#!/usr/bin/env bash
# Supplementary experiments (rubric/experiment_plan.md), strictly one process at
# a time: runs share runs/artifacts.json, and every config needs its own process.
#   bash scripts/run_extra.sh <stage>...   stages: baseline e1a e1b e2 e2b e3
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p logs

run() { # name, then CLI arguments
  local name=$1; shift
  echo "[$(date -u +%FT%TZ)] start $name"
  python3 -m mini_ever run "$@" --print-chars 0 >"logs/extra_$name.log" 2>&1 || { echo "FAILED $name"; exit 1; }
  echo "[$(date -u +%FT%TZ)] done  $name"
}

LITE=configs/celeba_v1_exp03_lite.json
E3=configs/celeba_v1_e3_canary50.json
for stage in "$@"; do
  case $stage in
    baseline) run baseline exp03 --config $LITE --methods neggrad_plus scrub ;;
    e1a)
      for seeds in "1" "2 3"; do
        for c in ng_a095 ng_a090 ng_a080 ng_ep1 ng_ep2 ng_ep5 scrub_max2 scrub_max3; do
          case $c in ng_*) m=neggrad_plus ;; *) m=scrub ;; esac
          run "e1a_${c}_s${seeds// /}" exp03 --config "configs/celeba_v1_e1_$c.json" --methods $m --seeds $seeds
        done
      done ;;
    e1b) run e1b exp03b --config $LITE ;;
    e2) run e2 exp03 --config configs/celeba_v1.json --groups 0 --seeds 1 --methods scrub ;;
    e2b) run e2b exp03 --config configs/celeba_v1_e2b_scrub_max3.json --groups 0 --seeds 1 --methods scrub ;;
    e3)
      run e3 exp03 --config $E3 --methods finetune neggrad_plus scrub
      python3 scripts/exp03_diagnostics.py --config $E3 --no-curves >logs/extra_e3_before.log 2>&1 ;;
    *) echo "unknown stage $stage" >&2; exit 2 ;;
  esac
done
echo ALL_DONE

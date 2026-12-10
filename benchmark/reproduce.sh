#!/usr/bin/env bash
# Reproduces every benchmark number and figure of the paper from the files in data/ and runs/.
# Usage:  bash benchmark/reproduce.sh        (takes about a minute, no API key needed)
set -euo pipefail
PY="${PYTHON:-python3}"
cd "$(dirname "$0")/scripts"
export BENCH_HARMONIZE=1   # put every model result on Cochrane's effect measure (see README, "Harmonization")

echo "1/2  Benchmark metrics (Cochrane study set and end-to-end) ..."
"$PY" repool_from_runs.py      > /dev/null   # re-pool rows a formula cannot convert -> data/repooled_results.csv
"$PY" benchmark_metrics.py     > /dev/null   # per-review audit + summary -> results/
"$PY" sensitivity_pooling_models.py > /dev/null   # agreement under REML/DL/FE/UWLS/Cochrane's model -> results/
"$PY" end_to_end_metrics.py    > /dev/null   # end-to-end evaluation: recall, study flow, agreement -> results/end_to_end_summary.json

echo "2/2  Figures ..."
for s in generate_tolerance_bars generate_double_whisker generate_paper_style_figures generate_unitfree_figures \
         generate_topic_breakdown generate_funnel_flow generate_end_to_end_figures; do
  "$PY" "$s.py" > /dev/null
done

echo "Done. Figures in benchmark/figures/, tables in benchmark/results/."

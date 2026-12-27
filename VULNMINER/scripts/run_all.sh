#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

python scripts/explore.py
python scripts/train.py
python scripts/end_to_end.py
python scripts/analyze_errors.py
python scripts/ablation.py --train-no-signals
python scripts/coverage_report.py
python scripts/plots.py
python scripts/build_report.py
python -m unittest discover -s tests

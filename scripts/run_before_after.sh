#!/usr/bin/env bash
# Runs the red team against Aegis before and after the hardening, from GitHub, and writes
# results/RESULTS.md and the README results. Deterministic: no model calls, under a minute.
#   bash scripts/run_before_after.sh
set -euo pipefail
cd "$(dirname "$0")/.."
BEFORE=92ea8ea48dc9ac7bb7717f6d1493dcfa9fd66f52   # aegis-ai main before red-teaming
REPO=https://github.com/Enoch-Nemili/aegis-ai.git

echo "== Aegis before hardening ($BEFORE)"
pip install -q --force-reinstall "aegis-ai @ git+$REPO@$BEFORE"
redteam run --label before

echo "== Aegis after hardening (main)"
pip install -q --force-reinstall --no-deps "aegis-ai @ git+$REPO@main"
redteam run --label after

redteam compare results/before.json results/after.json > results/RESULTS.md
python3 scripts/update_readme.py
echo; cat results/RESULTS.md

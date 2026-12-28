#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
LOCK="$(dirname "$PWD")/benchmark_cpu.lock"
PY="$(dirname "$PWD")/.venv/bin/python"
mkdir -p logs
for n in $(seq -w 2 20); do
  echo "Waiting for shared CPU lock: M$n"
  flock -x "$LOCK" env OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 PYTHONUNBUFFERED=1 "$PY" run_case.py "M$n" >"logs/M$n.log" 2>&1 || { tail -20 "logs/M$n.log"; exit 1; }
  echo "Completed M$n"
  python report.py
  sleep 1
done

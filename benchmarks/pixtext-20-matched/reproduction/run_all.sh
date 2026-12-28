#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for v in meanflow teacher; do
 while [[ ! -f model/$v/model.safetensors ]]; do sleep 15; done
 for i in $(seq 2 20); do
  # one case per lock so other benchmark workers can interleave, no model resident while waiting.
  flock ../benchmark_cpu.lock ../.venv/bin/python -u run.py "$v" "$i" "$i"
  sleep 3
 done
done

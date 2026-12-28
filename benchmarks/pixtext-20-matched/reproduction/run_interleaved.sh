#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for i in $(seq 2 20); do
 for v in meanflow teacher; do
  # Skip existing verified successful case before taking the lock.
  if python - "$v" "$i" <<'PY'
import sys,json,pathlib
p=pathlib.Path('evidence')/sys.argv[1]/f'E{int(sys.argv[2]):02}'/'result.json'
sys.exit(0 if p.exists() and json.loads(p.read_text()).get('status')=='generated' else 1)
PY
  then continue; fi
  flock ../benchmark_cpu.lock ../.venv/bin/python -u run.py "$v" "$i" "$i"
  sleep 3
 done
done

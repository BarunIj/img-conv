#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export TMPDIR="$PWD/tmp"
export PYTHONPATH="$PWD/pydeps:$PWD/code/src:$PWD/parser_code/src"
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1
PY="${FASHN_PYTHON:-../.venv/bin/python}"
LOCK="${FASHN_LOCK_FILE:-../benchmark_cpu.lock}"
mkdir -p logs tmp
for i in $(seq 1 180); do
 if grep -q '^download seconds' download.log; then break; fi
 sleep 5
done
grep '^download seconds' download.log || { echo 'Pinned downloads not verified in time'; exit 1; }
for n in $(seq -w 2 20); do
 id="V$n"
 if python - "$id" <<'PY'
import pathlib,json,hashlib,sys
case=sys.argv[1];p=pathlib.Path('results')/case
try:
 r=json.loads((p/'result.json').read_text())
 c=next(x for x in json.loads(pathlib.Path('cases.json').read_text()) if x['id']==case)
 def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
 good=r['status']=='generated' and r['output_sha256']==digest(p/'output.png') and r['person_sha256']==c['person_sha256']==digest(pathlib.Path('fixtures')/c['person']) and r['garment_sha256']==c['garment_sha256']==digest(pathlib.Path('fixtures')/c['garment'])
except (FileNotFoundError,KeyError,ValueError):good=False
sys.exit(0 if good else 1)
PY
 then echo "$id existing original verified; skip";continue;fi
 if [[ -f pause_after_current ]]; then echo "Coordinator pause at $id before lock; no failed inference";exit 0;fi
 echo "$(date -u '+%Y-%m-%d %T UTC') awaiting shared CPU lock $id"
 set +e
 flock -x "$LOCK" "$PY" -u run_single.py "$id" > "logs/$id.log" 2>&1
 rc=$?
 set -e
 if [[ "$rc" == 75 ]]; then echo "Coordinator pause at $id before model load; no failed inference";exit 0;fi
 if [[ "$rc" != 0 ]]; then echo "$id failed";python checkpoint.py;exit "$rc";fi
 python checkpoint.py
 echo "$(date -u '+%Y-%m-%d %T UTC') $id complete; yielded lock"
 sleep 4
done

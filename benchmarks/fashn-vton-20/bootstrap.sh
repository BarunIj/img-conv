#!/usr/bin/env bash
# Pinned source/model retrieval for reproducibility. Run from the evidence folder after extraction.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p weights/parser code parser_code tmp
if [[ ! -f code/src/fashn_vton/pipeline.py ]]; then
 curl --fail --location --retry 2 --connect-timeout 20 --max-time 100 'https://codeload.github.com/fashn-AI/fashn-vton-1.5/tar.gz/194a30deb69ebf9acc445a13a8695a0d85aa16ea' -o source.tar.gz
 tar -xzf source.tar.gz --strip-components=1 -C code
fi
if [[ ! -f parser_code/src/fashn_human_parser/parser.py ]]; then
 curl --fail --location --retry 2 --connect-timeout 20 --max-time 100 'https://codeload.github.com/fashn-AI/fashn-human-parser/tar.gz/f2771f2fb8655349e87e2869bbde7ace0bd06f2c' -o parser_source.tar.gz
 tar -xzf parser_source.tar.gz --strip-components=1 -C parser_code
fi
for conf in config.json preprocessor_config.json; do
 [[ -s weights/parser/"$conf" ]] || curl --fail --location --retry 2 --connect-timeout 20 --max-time 80 "https://huggingface.co/fashn-ai/fashn-human-parser/resolve/1f80c34dbab321c5730dda5c3fea279fd3e97498/$conf" -o weights/parser/"$conf"
done
# Prefer already shared pinned CPU environment. If not installed, create a local regular venv.
PY="${FASHN_PYTHON:-../.venv/bin/python}"
if [[ ! -x "$PY" ]]; then
 python -m venv .venv
 PY=.venv/bin/python
fi
if ! "$PY" -c 'import torch,torchvision;assert torch.__version__=="2.8.0+cpu";assert torchvision.__version__=="0.23.0+cpu"'; then
 "$PY" -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.8.0 torchvision==0.23.0
fi
"$PY" -m pip install --disable-pip-version-check --no-cache-dir --target pydeps transformers==4.57.6 onnxruntime==1.23.2 einops==0.8.1 pillow opencv-python-headless matplotlib
"$PY" -u download.py | tee download.log
echo "Run TMPDIR=$PWD/tmp PYTHONPATH=$PWD/pydeps $PY -u run_single.py V02 (one case at a time), using shared CPU lock when applicable."

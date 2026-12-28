#!/bin/bash
# Install in an isolated Python environment, Torch CPU2.8. Specify shared environment only when preinstalled.
set -euo pipefail
cd "$(dirname "$0")"
PY="${PYTHON:-python}"
"$PY" -m pip install torch==2.8.0 torchvision==0.23.0 --index-url https://download.pytorch.org/whl/cpu
"$PY" -m pip install diffusers==0.38.0 accelerate==1.16.0 transformers==4.57.6 timm==1.0.32 einops==0.8.2 opencv-python-headless pyyaml omegaconf scipy tqdm pillow
if [ ! -d upstream ];then git clone https://github.com/hustvl/Moebius.git upstream;fi
git -C upstream checkout aa1438078b4a04fb2028adf8651cae0cb93c330f
mkdir -p weights/vae
curl -fLsS --retry 2 -o weights/student.bin 'https://huggingface.co/hustvl/Moebius/resolve/084ddbf609ca74d06ed3e2552341c52825415a5b/ft_places2/diffusion_pytorch_model.bin'
curl -fLsS --retry 2 -o weights/vae/diffusion_pytorch_model.bin 'https://huggingface.co/hustvl/PixelHacker/resolve/b4d6c8e8fcb428b617c8d31c4be35dcd3bfeefe8/vae/diffusion_pytorch_model.bin'
curl -fLsS -o weights/vae/config.json 'https://huggingface.co/hustvl/PixelHacker/resolve/b4d6c8e8fcb428b617c8d31c4be35dcd3bfeefe8/vae/config.json'
echo '6525afb888e55f9b5c74fa0a5d19ca0762d720d6c716fb0f8422fbeb6868a09a  weights/student.bin'|sha256sum -c
echo 'a59d7ea697f2942d22002dc3469e8c53db807a6b78f7f5ec03bd4c1f70f98efe  weights/vae/diffusion_pytorch_model.bin'|sha256sum -c

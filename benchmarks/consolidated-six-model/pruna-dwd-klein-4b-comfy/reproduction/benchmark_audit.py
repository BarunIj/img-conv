"""Benchmark-only pass-through checks; no output substitution or model math changes."""
import os
import json
import time
from pathlib import Path
import torch

AUDIT=Path(os.environ["DWD_AUDIT_LOG"])
def event(**kwargs):
    with AUDIT.open("a",encoding="utf-8") as f:
        f.write(json.dumps({"timestamp":time.time(),**kwargs})+"\n")

class ModelAudit:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required":{"model":("MODEL",)}}
    RETURN_TYPES=("MODEL",)
    FUNCTION="validate"
    CATEGORY="benchmark"
    def validate(self,model):
        d=model.model.get_dtype_inference()
        assert d==torch.float16, f"Expected FP16 UNet compute, got {d}"
        head=model.get_attachment("pruna_dwd")
        assert head is not None and head.arch=="flux2-klein-4b", "Official Klein DWD head missing"
        layer=head.tail.head
        if not getattr(layer,"_benchmark_audit_installed",False):
            def before(module,inputs):
                x=inputs[0]
                assert x.device.type=="cuda" and x.dtype==torch.float16,(x.device,x.dtype)
                assert torch.isfinite(x).all().item(),"Non-finite official DWD head input"
                event(stage="head_input",dtype=str(x.dtype),device=str(x.device),shape=list(x.shape),finite=True)
            def after(module,inputs,output):
                assert output.device.type=="cuda" and output.dtype==torch.float16,(output.device,output.dtype)
                assert torch.isfinite(output).all().item(),"Non-finite official DWD head output"
                event(stage="head_output",dtype=str(output.dtype),shape=list(output.shape),finite=True)
            layer.register_forward_pre_hook(before)
            layer.register_forward_hook(after)
            layer._benchmark_audit_installed=True
        event(stage="model_loaded",unet_inference_dtype=str(d),head_storage_dtype=str(layer.weight.dtype),head_manual_cast=bool(layer.comfy_cast_weights))
        return (model,)

class ImageAudit:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required":{"image":("IMAGE",)}}
    RETURN_TYPES=("IMAGE",)
    FUNCTION="validate"
    CATEGORY="benchmark"
    def validate(self,image):
        assert tuple(image.shape)==(1,1024,1024,3),f"Unexpected dimensions: {image.shape}"
        assert torch.isfinite(image).all().item(),"Non-finite image before PNG encoding"
        f=image.float();lo=float(f.min());hi=float(f.max());std=float(f.std())
        assert lo>=0 and hi<=1 and std>0.01 and hi-lo>0.1,(lo,hi,std)
        event(stage="image",dtype=str(image.dtype),shape=list(image.shape),finite=True,min=lo,max=hi,std=std)
        return (image,)

NODE_CLASS_MAPPINGS={"BenchmarkDWDModelAudit":ModelAudit,"BenchmarkDWDImageAudit":ImageAudit}

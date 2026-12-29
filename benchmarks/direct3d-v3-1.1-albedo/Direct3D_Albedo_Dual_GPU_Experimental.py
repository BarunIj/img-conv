"""Experimental contiguous two-GPU partition for exact Direct3D-V3 1.1 albedo.
No weights, arithmetic, sampling, shape or camera path are changed. Not upstream.
Requires original source/pin and existing experimental T4 FP16 SDPA module.
"""
from pathlib import Path
import hashlib, inspect, types
import torch
from direct3d.models.sparse_dit import SparseDiT, calc_window_partition

EXPECTED_SOURCE_SHA='ff4fb6fe11d2949938aace7d2e7d7da99347b100b673e471efebc6d9601ea829'
def _move_partition(partition, device):
    fwd,bwd,lengths=partition
    return fwd.to(device),bwd.to(device),lengths

def _dual_forward(self, x, index, layout, t, cond, *, return_camera=False):
    if return_camera or self.cam_decoder is not None:
        raise ValueError('Albedo-only checkpoint required; no camera prediction.')
    d0,d1=self._dual_devices
    assert all(z.device==d0 for z in (x,index,t,cond))
    x,t=x.to(cond.dtype),t.to(cond.dtype)
    # Preserve the exact upstream operation order and U-shaped skip stack.
    first_trace=not self._dual_telemetry.get('first_forward_complete',False)
    if first_trace:
        e0a,e0b,e1a,e1b=(torch.cuda.Event(enable_timing=True) for _ in range(4))
        e0a.record(torch.cuda.current_stream(d0))
    with torch.cuda.device(d0):
        t=self.t_embedder(t*self.time_factor)
        s=self.x_embedder(x)
        c=t
        window0=calc_window_partition(index,self.window_size,0)
        window1=calc_window_partition(index,self.window_size,self.shift_window)
    skip_value_list=[]
    for layer,block in enumerate(self.blocks):
        # Split after the midpoint block, all original skip producers are on GPU0.
        if layer==self._dual_split:
            if first_trace:e0b.record(torch.cuda.current_stream(d0))
            s=s.to(d1);c=c.to(d1);cond=cond.to(d1);index=index.to(d1)
            window0=_move_partition(window0,d1)
            window1=_move_partition(window1,d1)
            if first_trace:e1a.record(torch.cuda.current_stream(d1))
        d=d0 if layer<self._dual_split else d1
        with torch.cuda.device(d):
            skip_value=None if layer<=self.depth//2 else skip_value_list.pop().to(d)
            s=block(s,c,cond,index,layout,skip_value=skip_value,
                    window_size=self.window_size,window_cache=(window0,window1))
            if layer<self.depth//2:skip_value_list.append(s)
        del skip_value
    # Original even-depth loop leaves one earliest skip unconsumed; never use it.
    if len(skip_value_list)!=1:raise AssertionError('Unexpected skip count after original U-shaped loop')
    del skip_value_list
    with torch.cuda.device(d1):
        x=x.to(d1).reshape(-1,self.patch_size**3,self.in_channels)
        x=self.decoder(x,s,index,window_cache=(window0,window1),window_size=self.window_size).squeeze(-1)
        sdf=x.clamp(-1.0,1.0)
        if first_trace:e1b.record(torch.cuda.current_stream(d1))
    result=sdf.to(d0) # original scheduler/generator/surface/bake remain CUDA0
    if first_trace:
        e0b.synchronize();e1b.synchronize()
        self._dual_telemetry.update(first_forward_complete=True,
            cuda0_stage_ms=float(e0a.elapsed_time(e0b)),cuda1_stage_ms=float(e1a.elapsed_time(e1b)),
            current_allocated_bytes=[torch.cuda.memory_allocated(d) for d in (d0,d1)],
            peak_allocated_bytes=[torch.cuda.max_memory_allocated(d) for d in (d0,d1)],
            peak_reserved_bytes=[torch.cuda.max_memory_reserved(d) for d in (d0,d1)])
    return result

def install_two_device_split(pipeline):
    if torch.cuda.device_count()!=2:raise RuntimeError('Exactly two visible CUDA GPUs required')
    if torch.cuda.get_device_capability(0)!=(7,5) or torch.cuda.get_device_capability(1)!=(7,5):raise RuntimeError('Expected two Turing T4 devices')
    src=Path(inspect.getsourcefile(SparseDiT)).read_bytes()
    if hashlib.sha256(src).hexdigest()!=EXPECTED_SOURCE_SHA:raise RuntimeError('Pinned SparseDiT source SHA mismatch')
    if pipeline.device!=torch.device('cuda:0'):raise RuntimeError('Original pipeline/sampler/bake must live on CUDA0')
    model=pipeline._texture_stage[1]
    if type(model) is not SparseDiT or model.cam_decoder is not None or len(model.blocks)!=model.depth or model.depth%2!=0:
        raise RuntimeError('Unsupported albedo architecture')
    d0,d1=torch.device('cuda:0'),torch.device('cuda:1')
    if any(p.device!=d0 for p in model.parameters()):raise RuntimeError('Expect loaded original single-device checkpoint')
    split=model.depth//2+1
    if not 0<split<model.depth:raise RuntimeError('Invalid split')
    model.x_embedder.to(d0);model.t_embedder.to(d0)
    for layer,block in enumerate(model.blocks):block.to(d0 if layer<split else d1)
    model.decoder.to(d1)
    counts=[0,0];byte_counts=[0,0]
    for name,p in list(model.named_parameters())+list(model.named_buffers()):
        if name.startswith(('x_embedder.','t_embedder.')):expected=d0
        elif name.startswith('blocks.'):expected=d0 if int(name.split('.')[1])<split else d1
        elif name.startswith('decoder.'):expected=d1
        else:raise RuntimeError('Unmapped checkpoint tensor: '+name)
        if p.device!=expected:raise AssertionError('Wrong device: '+name)
        counts[expected.index]+=p.numel();byte_counts[expected.index]+=p.numel()*p.element_size()
    if min(counts)==0:raise RuntimeError('Both cards must hold nonzero original checkpoint tensors')
    model._dual_devices=(d0,d1);model._dual_split=split;model._dual_telemetry={'first_forward_complete':False}
    model.forward=types.MethodType(_dual_forward,model)
    torch.cuda.empty_cache()
    for d in (d0,d1):torch.cuda.reset_peak_memory_stats(d)
    return {'depth':model.depth,'split_index':split,'param_buffer_elements':counts,'param_buffer_bytes':byte_counts,
      'cuda_visible_count':torch.cuda.device_count(),'gpu':[{'device':str(d),'name':torch.cuda.get_device_name(d),'free_total_bytes':list(torch.cuda.mem_get_info(d))} for d in (d0,d1)]}

def finish_two_device_telemetry(pipeline):
    model=pipeline._texture_stage[1]
    if not model._dual_telemetry.get('first_forward_complete'):raise RuntimeError('No measured actual forward across devices')
    out=dict(model._dual_telemetry)
    out['final_peak_allocated_bytes']=[torch.cuda.max_memory_allocated(d) for d in model._dual_devices]
    out['final_peak_reserved_bytes']=[torch.cuda.max_memory_reserved(d) for d in model._dual_devices]
    if min(out['cuda0_stage_ms'],out['cuda1_stage_ms'])<=0:raise RuntimeError('Both card stage measurements required')
    return out

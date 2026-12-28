# Run only after the successful one-AR original model smoke and fixture builder
# in the SAME Kaggle kernel: existing, unchanged pipe + cached exact CFG contexts.
import gc
from PIL import Image
assert len(short_manifest["cases"]) == 10 and len({r["conditioning_sha256"] for r in short_manifest["cases"]}) == 10
assert len({r["pose_sha256"] for r in short_manifest["cases"]}) == 10
assert len({str(r["target_pose_displacement_32_to_36_m"])+str(r["target_yaw_32_to_36_deg"]) for r in short_manifest["cases"]}) == 10
short_root=ROOT/"short_scene_evidence";short_root.mkdir(exist_ok=True)
def saved_progress():
    rows=[]
    for d in sorted(short_root.glob("WC*")):
        if (d/"result.json").is_file():rows.append(json.loads((d/"result.json").read_text()))
    (short_root/"progress.json").write_text(json.dumps({"scenario_count":10,"actual_complete":sum(r["status"]=="generated_unreviewed" for r in rows),"rows":rows,"note":"1 AR short horizon only; 33 retained decoded frames, 4 model-generated tail frames inside 65-frame input guide."},indent=2))
    tmp=Path(shutil.make_archive(str(ROOT/"short10_checkpoint_tmp"),"zip",short_root))
    dest=ROOT/"WorldCam_Short10_Checkpoint.zip";tmp.replace(dest)
    return sha(dest)
def color_centroid(im, color):
    a=im.astype(np.int16);red,green,blue=a[:,:,0],a[:,:,1],a[:,:,2]
    m=(green>red+35)&(blue>red+30) if color=="teal" else (red>green+25)&(green>blue+20)
    yy,xx=np.where(m)
    return [float(xx.mean()),float(yy.mean())] if len(xx)>200 else None
for case in short_manifest["cases"]:
    cid=case["id"];folder=short_root/cid;folder.mkdir(exist_ok=True)
    result_file=folder/"result.json"
    if result_file.exists():
        prev=json.loads(result_file.read_text())
        if prev["status"]=="generated_unreviewed":
            assert sha(folder/"output.mp4")==prev["video_sha256"]
            print("SKIP VERIFIED COMPLETE",cid,flush=True);continue
    row=dict(case);row.update({"ar_rollouts":1,"seed":42,"short_horizon":True,"text_encoding_seconds_shared":text_elapsed,"precision":"original CPU BF16 UMT5, original VAE/DiT experimental FP16 compute + upstream offload","note":"Native one AR yields frames 33–36, inside 65 supplied guide; 33 retained decoded frames excluded from generated count. Different scene/control immediately at pose33, not long-horizon continuation."})
    print("START",cid,case["scene"],case["trajectory"],flush=True)
    try:
        pp=short_fixture/case["pose_path"];kk=short_fixture/case["intrinsics_path"];iv=short_fixture/case["cond_video"]
        assert sha(pp)==case["pose_sha256"] and sha(kk)==case["intrinsics_sha256"] and sha(iv)==case["conditioning_sha256"]
        arr=np.load(pp);assert arr.shape==(233,4,4) and not np.array_equal(arr[32],arr[36])
        cond=VideoData(str(iv),height=480,width=832);cond.length=65
        intr=torch.from_numpy(np.load(kk)).to(pipe.device,dtype=torch.float32)[None];extr=torch.from_numpy(arr).to(pipe.device,dtype=torch.float32)[None]
        gc.collect();torch.cuda.empty_cache();torch.cuda.reset_peak_memory_stats();torch.cuda.synchronize();t=time.perf_counter()
        generated=pipe(prompt=case["prompt"],negative_prompt=NEGATIVE_PROMPT,input_video=cond,intrinsics=intr,extrinsics=extr,cfg_scale=4,seed=42,tiled=True,long_term_memory_start_step=30,long_term_memory_num_clips=4,num_ar_steps=1,attention_sink_inference=False)
        torch.cuda.synchronize();row["inference_seconds"]=time.perf_counter()-t;row["peak_allocated_gib"]=torch.cuda.max_memory_allocated()/1024**3
        dest=folder/"output.mp4";save_video(generated,str(dest),fps=30,quality=4);del generated,cond,intr,extr
        row.update(evidence(dest,folder));assert (row["frames"],row["width"],row["height"],row["fps"],row["audio_streams"])==(37,832,480,"30/1",0)
        row["new_generated_tail_frames"]=4;row["new_tail_frame_hashes"]={};row["guide_tail_frame_hashes"]={};guide=[];out=[]
        for i in range(33,37):
            for video,prefix,hashes,imgs in [(iv,"guide_input",row["guide_tail_frame_hashes"],guide),(dest,"new_generated",row["new_tail_frame_hashes"],out)]:
                fn=folder/f"{prefix}_{i:03}.png"
                run(["ffmpeg","-nostdin","-v","error","-y","-i",video,"-vf",f"select=eq(n\\,{i})","-frames:v","1","-threads","1",fn]);hashes[fn.name]=sha(fn);imgs.append(np.asarray(Image.open(fn).convert("RGB")))
        tail=folder/"generated_tail_4_frames_preview.mp4"
        run(["ffmpeg","-nostdin","-v","error","-y","-framerate","30","-start_number","33","-i",folder/"new_generated_%03d.png","-frames:v","4","-r","30","-an","-c:v","libx264","-crf","14","-pix_fmt","yuv420p","-threads","1",tail])
        p=json.loads(subprocess.check_output(["ffprobe","-v","error","-count_frames","-show_streams","-of","json",str(tail)],text=True))["streams"]
        assert len(p)==1 and p[0]["codec_type"]=="video" and int(p[0]["nb_read_frames"])==4 and p[0]["avg_frame_rate"]=="30/1"
        row["tail_preview_sha256"]=sha(tail)
        diff=lambda a,b:float(np.abs(a.astype(np.int16)-b.astype(np.int16)).mean())
        row["guide_vs_generated_mae_0_255"]=[diff(a,b) for a,b in zip(guide,out)]
        row["temporal_33_to_36_mae_generated"]=diff(out[0],out[3]);row["temporal_33_to_36_mae_guide"]=diff(guide[0],guide[3])
        row["centroid_measurements"]={}
        for color in ("teal","ochre"):
            row["centroid_measurements"][color]={"guide_f33":color_centroid(guide[0],color),"guide_f36":color_centroid(guide[3],color),"generated_f33":color_centroid(out[0],color),"generated_f36":color_centroid(out[3],color)}
        for f in (iv,pp,kk):shutil.copy2(f,folder/f.name)
        for f,h in case["decoded_reference_frames"].items():assert sha(short_fixture/f)==h;shutil.copy2(short_fixture/f,folder/f)
        row["status"]="generated_unreviewed";result_file.write_text(json.dumps(row,indent=2))
        digest=saved_progress();print("ACTUAL COMPLETE",cid,row["inference_seconds"],row["video_sha256"],row["new_tail_frame_hashes"],"CHECKPOINT SHA",digest,flush=True)
    except Exception as exc:
        row["status"]="failed";row["error_type"]=type(exc).__name__;row["error_detail"]=str(exc)[:400]
        result_file.write_text(json.dumps(row,indent=2));digest=saved_progress();print("FAILED",cid,row["error_type"],row["error_detail"],"CHECKPOINT SHA",digest,flush=True);break
print("SHORT10 FINAL STATUS",json.loads((short_root/"progress.json").read_text())["actual_complete"],"of 10",flush=True)

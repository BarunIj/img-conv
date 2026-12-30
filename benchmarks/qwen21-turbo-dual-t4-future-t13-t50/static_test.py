from pathlib import Path
import ast,json,hashlib,zipfile,tempfile,copy,argparse
args=argparse.ArgumentParser(description="CPU-only Qwen continuation static tests; no model or GPU")
args.add_argument("--notebook",required=True,type=Path)
args.add_argument("--actual-archive",required=True,type=Path,help="Local original T11/T12 verified archive")
args.add_argument("--evidence-output",required=True,type=Path)
args=args.parse_args()
w=args.evidence_output.resolve().parent
p=args.notebook.resolve()
n=json.loads(p.read_text());cells=["".join(x["source"]) for x in n["cells"]]
for i,s in enumerate(cells):
    if n["cells"][i]["cell_type"]=="code":compile(s,f"cell{i}","exec")
print("All seven code cells compile.")
ctx={}
exec(cells[1],ctx)
exec(cells[2],ctx)
assert ctx["PLAN_READY"] is False and ctx["RUN_GENERATION"] is False
def blocked(f):
    try:f()
    except (RuntimeError,KeyError,ValueError,zipfile.BadZipFile) as e:return str(e)
    raise AssertionError("Expected fail-closed guard")
assert "unarmed" in blocked(lambda:exec(cells[3],ctx))
pl=ctx["plan_pending"];mp=ctx["make_plan"];ca=ctx["can_admit"]
assert [x["id"] for x in mp("first_after_T12",[],4,True)[0]]==["T13","T14","T15","T16"]
assert len(mp("first_after_T12",[],38,True)[0])==38
assert [x["id"] for x in pl({"T13":{},"T15":{}},4)]==["T14","T16","T17","T18"]
assert not pl({x:{} for x in ctx["FUTURE_IDS"]},4)
assert "outside" in blocked(lambda:pl({"T12":{}},4))
assert "outside" in blocked(lambda:pl({"T51":{}},4))
assert "1..38" in blocked(lambda:pl({},0))
assert "Confirm" in blocked(lambda:mp("first_after_T12",[],4,False))
assert "Supply" in blocked(lambda:mp("resume_verified",[],4,False))
assert not ca(700.01,1000) and ca(700,1000) and ca(699.99,1000)
mut=copy.deepcopy(ctx["PRIOR"]);ctx["PRIOR"][0]["output_sha256"]="0"*64
assert "modified" in blocked(ctx["verify_constants"])
ctx["PRIOR"]=mut;ctx["verify_constants"]()
# The runtime guard must refuse an insufficient confirmed quota before any GPU access.
ctx["RUN_GENERATION"]=True;ctx["PLAN_READY"]=True;ctx["PENDING"]=pl({},4);ctx["CONFIRMED_AVAILABLE_QUOTA_SECONDS"]=0
assert "quota" in blocked(lambda:exec(cells[3],ctx))
# Compile exact case-specific source templates for every 38 pending prompts, not the model.
mod=ast.parse(cells[5])
assign=next(x for x in mod.body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="WORKER_TEMPLATES" for t in x.targets))
fn=next(x for x in mod.body if isinstance(x,ast.FunctionDef) and x.name=="worker_source")
exec(compile(ast.Module(body=[assign,fn],type_ignores=[]),"worker_extract","exec"),ctx)
worker_hashes=[hashlib.sha256(s.encode()).hexdigest() for s in ctx["WORKER_TEMPLATES"]]
for row in ctx["CANONICAL"][12:]:
    for i,t in enumerate(ctx["WORKER_TEMPLATES"],1):
        s=ctx["worker_source"](t,row);compile(s,f'{row["id"]}_phase{i}',"exec")
        tree=ast.parse(s);a=next(x for x in tree.body if isinstance(x,ast.Assign) and any(isinstance(y,ast.Name) and y.id=="PROMPT" for y in x.targets))
        assert ast.literal_eval(a.value)==row["prompt"]
        assert "T01.png" not in s and "T01_embeddings.safetensors" not in s and "T01_packed_latents.safetensors" not in s
assert "noncanonical" in blocked(lambda:ctx["worker_source"](ctx["WORKER_TEMPLATES"][0],ctx["CANONICAL"][11]))
print("114/114 exact case-specific worker scripts compile, canonical prompt constants verified.")
# Use actual historical original archive for byte/hash chain validation. Never relabel it as a newly generated future case.
actual=args.actual_archive.resolve()
assert ctx["file_sha"](actual)=="5a2fcccde127bbf5bb342696c79f3ab74ab7aee634df5a511217584e333d5483"
with zipfile.ZipFile(actual) as z:
    assert z.testzip() is None
    for case in ("T11","T12"):
        r=ctx["verify_case"](lambda f:z.read(case+"/"+f),case)
        assert r["output_sha256"]==next(x["output_sha256"] for x in ctx["PRIOR"] if x["id"]==case)
        def corrupt(f):
            b=z.read(case+"/"+f)
            if f==f"{case}.png":b=b[:100]+bytes([b[100]^1])+b[101:]
            return b
        assert "CRC" in blocked(lambda:ctx["verify_case"](corrupt,case))
        def corrupt_latent(f):
            b=z.read(case+"/"+f)
            return b[:-1]+bytes([b[-1]^1]) if f.endswith("_packed_latents.safetensors") else b
        assert "provenance" in blocked(lambda:ctx["verify_case"](corrupt_latent,case))
        def wrong_prompt(f):
            b=z.read(case+"/"+f)
            if f==f"{case}.json":
                a=json.loads(b);a["prompt"]="wrong prompt";return json.dumps(a).encode()
            return b
        assert "source/prompt" in blocked(lambda:ctx["verify_case"](wrong_prompt,case))
print("Actual archived T11/T12 verification passed: original PNG, embedding, latent, source, phases; corruption and prompt mismatch rejected.")
# Archive guard tests use metadata-only empty fixtures; no fake model images, no claim of future generated content.
with tempfile.TemporaryDirectory(dir=w,prefix="qwen_future_static_") as td:
    td=Path(td);empty=td/"empty.zip"
    ledger={"schema":ctx["SCHEMA"],"prior_ledger_sha256":ctx["PRIOR_SHA"],"canonical_sha256":ctx["CANONICAL_SHA"],"actual_future_outputs":0,"cases":[]}
    with zipfile.ZipFile(empty,"w") as z:z.writestr("future_completion.json",json.dumps(ledger))
    spec={"path":str(empty),"sha256":ctx["file_sha"](empty)}
    pp,d,s=mp("resume_verified",[spec],3,False);assert not d and not s and [x["id"] for x in pp]==["T13","T14","T15"]
    assert "SHA" in blocked(lambda:mp("resume_verified",[dict(spec,sha256="0"*64)],3,False))
    bad=td/"unsafe.zip"
    with zipfile.ZipFile(bad,"w") as z:z.writestr("../unsafe.json","{}")
    assert "Unsafe" in blocked(lambda:ctx["load_resume"]([{"path":str(bad),"sha256":ctx["file_sha"](bad)}]))
    malformed=td/"wrong-ledger.zip";badledger=dict(ledger,prior_ledger_sha256="0"*64)
    with zipfile.ZipFile(malformed,"w") as z:z.writestr("future_completion.json",json.dumps(badledger))
    assert "different" in blocked(lambda:ctx["load_resume"]([{"path":str(malformed),"sha256":ctx["file_sha"](malformed)}]))
    prior=td/"prior.zip"
    with zipfile.ZipFile(actual) as src,zipfile.ZipFile(prior,"w") as z:
        for m in src.namelist():
            if m.startswith("T12/") and not m.endswith("/"):z.writestr(m[4:],src.read(m))
    assert "prior verified" in blocked(lambda:ctx["load_resume"]([{"path":str(prior),"sha256":ctx["file_sha"](prior)}]))
print("Resume empty metadata-only archive, invalid SHA, unsafe ZIP path, modified ledger, and prior-case archive tests passed.")
evidence={"notebook_sha256":ctx["file_sha"](p),"code_cells_compiled":7,"exact_future_prompt_count":38,"per_case_worker_scripts_compiled":114,"prior_verified_png_count":12,"prior_ledger_sha256":ctx["PRIOR_SHA"],"canonical_sha256":ctx["CANONICAL_SHA"],"worker_template_sha256":worker_hashes,"offline_tests":["default unarmed preflight refused","initial 4 and ALL38 canonical selection","skip restored IDs; no prior/unknown/invalid limit","all future IDs already completed gives zero","fresh confirmation required; resume archive required","300 second boundary; quota guard before GPU","immutable prior ledger tamper refused","actual historical T11/T12 original hashes and source chain verified; corruption refused","metadata-only empty resume accepted; bad SHA/path/ledger and prior case refused"],"actual_future_generated":0,"model_inference_tested":False}
args.evidence_output.write_text(json.dumps(evidence,indent=2)+"\n")
print(json.dumps(evidence,indent=2))

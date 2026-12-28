import pathlib,json,statistics,csv,zipfile,hashlib,shutil
root=pathlib.Path(__file__).resolve().parent;pub=root/'publish';vs=['tiny','s','b','l']
cases=json.loads((root/'fixtures'/'cases.json').read_text());raw=[]
for c in cases:
 for v in vs:
  p=root/'evidence'/v/c['id']/'result.json';r=json.loads(p.read_text());assert r['status']=='generated' and r['input_sha256']==c['input_sha256']
  src=p.parent/'output.png';assert hashlib.sha256(src.read_bytes()).hexdigest()==r['output_sha256'];d=pub/v/(c['id']+'.png');d.parent.mkdir(exist_ok=True);shutil.copyfile(src,d)
  raw.append(r)
assert len(raw)==80
choices=json.loads((root/'visual_choices.json').read_text());assert set(choices)=={c['id'] for c in cases}
(pub/'results.json').write_text(json.dumps(raw,indent=2))
(pub/'visual_choices.json').write_text(json.dumps(choices,indent=2))
(pub/'official_model_manifest.json').write_text((root/'manifest.json').read_text())
fields=['id','label','category','variant','seed','omega','steps','inference_seconds','model_load_seconds','mean_ciede2000_vs_color_reference','mean_lab_delta_e76_vs_color_reference','mean_chroma_ab_error_vs_color_reference','mean_absolute_luminance_error_vs_gray','predicted_colorfulness','reference_colorfulness','peak_RSS_KiB','output_sha256','input_sha256','reference_sha256']
with (pub/'metrics.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(raw)
lines=['# ColorMF Tiny, S, B and L — 20 matched grayscale sources','', 'All four official ColorMF variants ran locally on CPU, 20/20 each. Each case uses the same untouched grayscale PNG bytes across variants, seed 42, omega=2, one native 256² chroma forward, FP32, 4 CPU threads. Output restored to source dimensions. Color reference images are evaluation-only, never model inputs. No text prompts or text conditioning. Official code MIT and weights CC BY-NC 4.0 for noncommercial research.','', 'Model: [official repository](https://huggingface.co/AdelZakirov/ColorMF/tree/26e1e6b96bc44fe7e691896b9d7d70005809c2fe), [pinned code](https://github.com/AdelZakirov/ColorMF/tree/015d782267e386d8004493c6d2ec12ba95446e98). Source provenance and license per image: [cases.json](cases.json). Chelsea is the exact archived source, re-inferred; the remaining references mix CC0/public-source images and explicitly synthetic prior/generated/procedural images.','', '| Model | Completed | Published active params | Actual loaded params incl training-only head | Mean CPU inference s | Mean ΔE00 ↓ | Mean ΔE76 ↓ | Mean L error ↓ |','|---|---:|---:|---:|---:|---:|---:|---:|']
for v in vs:
 r=[x for x in raw if x['variant']==v]
 def mean(k):return statistics.mean(x[k] for x in r)
 lines.append(f"| {v.upper()} | {len(r)}/20 | {r[0]['published_active_parameters']:,} | {r[0]['loaded_parameters']:,} | {mean('inference_seconds'):.3f} | {mean('mean_ciede2000_vs_color_reference'):.3f} | {mean('mean_lab_delta_e76_vs_color_reference'):.3f} | {mean('mean_absolute_luminance_error_vs_gray'):.4f} |")
lines+=['', 'Metrics: CIEDE2000 and ΔE76 compare each output to one RGB reference; lower is closer to that historical/synthetic source, not necessarily more aesthetically plausible. Colorfulness and chroma error are in [metrics.csv](metrics.csv). L error compares source grayscale lightness to output (quantization/gamut clipping may alter tiny values). Equal case weighting, separate model load timing, no timing claims across different equipment; CPU contention can vary. Model was trained on ImageNet photos; synthetic vector/scientific cases are diagnostic out-of-domain and not a representative ImageNet benchmark. Grayscale cannot disambiguate true color, so none of these generated colors should be treated as historical fact.','', 'Visual preference is based on coherent subject-specific color, region consistency, and reasonable appearance relative to known reference, not speed alone or blind reliance on ΔE. Where the reference color is inherently arbitrary, the explanation labels this uncertainty.']
wins={v:0 for v in vs+['tie']}
for c in cases:
 cid=c['id'];r={x['variant']:x for x in raw if x['id']==cid};choice=choices[cid];assert choice['winner'] in wins;wins[choice['winner']]+=1
 lines+=['',f'## {cid} — {c["label"]}', '',f'Provenance: {c["category"]}; {c["license"]}.', '', '| Grayscale input | Color reference | Tiny | S | B | L |','|---|---|---|---|---|---|', '| '+ ' | '.join([f'![Grayscale {cid}](inputs/{cid}.png)',f'![Reference {cid}](reference/{cid}.png)']+[f'![{v} {cid}]({v}/{cid}.png)' for v in vs])+' |','', '| Model | Inference s | ΔE00 | ΔE76 | L error |','|---|---:|---:|---:|---:|']
 for v in vs:
  x=r[v];lines.append(f"| {v.upper()} | {x['inference_seconds']:.3f} | {x['mean_ciede2000_vs_color_reference']:.3f} | {x['mean_lab_delta_e76_vs_color_reference']:.3f} | {x['mean_absolute_luminance_error_vs_gray']:.4f} |")
 lines+=['',f"**Visual choice: {choice['winner'].upper()}** — {choice['reason']}"]
lines+=['','## Preference totals','',str(wins),'','[Complete measured metrics CSV](metrics.csv) · [All raw metadata](results.json) · [Reproduction scripts](reproduction/README.md)']
(pub/'README.md').write_text('\n'.join(lines)+'\n')
assert len(list(pub.rglob('*.png')))==120
p=root/'ColorMF_20_Matched_Complete_Visual_Comparison.zip'
with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
 for f in pub.rglob('*'):
  if f.is_file():z.write(f,f.relative_to(pub))
with zipfile.ZipFile(p) as z:assert z.testzip() is None
print('FINAL',p,p.stat().st_size,wins)

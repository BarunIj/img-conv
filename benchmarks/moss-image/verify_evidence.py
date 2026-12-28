"""Audit original benchmark artifacts against recorded SHA-256 hashes."""
import json, hashlib, pathlib, collections
p=pathlib.Path(__file__).parent
r=json.loads((p/'metadata/results.json').read_text())
assert len(r)==62 and len({(x['variant'],x['id']) for x in r})==62
assert collections.Counter(x['variant'] for x in r)=={'sft':50,'base':12}
for x in r:
    b=(p/'outputs'/x['png']).read_bytes()
    assert b.startswith(b'\x89PNG\r\n\x1a\n') and hashlib.sha256(b).hexdigest()==x['sha256'],x['png']
    if 'input' in x:
        assert hashlib.sha256((p/'inputs'/x['input']).read_bytes()).hexdigest()==x['input_sha256'],x['input']
print('Verified all 62 original output PNGs and every used input fixture hash.')

"""Leave-one-out period LM: order-4 model on the claimed plaintexts of OTHER confirmed
targets in the same language, mixed 50/50 (probability space) with the Bible LM.
Writes <lmdir>/<name>.bin + lm_meta.json entry; same alphabet as the Bible LM."""
import json, os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit as A

def build(lang_iso, exclude, outdir, w=0.5, D=0.75):
    base = A.LM(A.ISO[lang_iso]); Al, N = base.A, base.N
    allr = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'results', 'audit_all.json')))['audited']
    ids = []
    for t, d in allr.items():
        if t == exclude or not d['verdict'].startswith('CONFIRMED') or d['language'] != lang_iso: continue
        j = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'targets', t + '.json')))
        ids += A.decrypt_ids(base, [x for x in j['tokens'] if x in j['key']],
                             {k: base.norm(v if v != '?' else '') for k, v in j['key'].items()})
    s = np.array(ids, dtype=np.int64)
    P = np.full(Al, 1.0 / Al)
    for k in range(1, N + 1):
        code = np.zeros(len(s) - k + 1, dtype=np.int64)
        for j in range(k): code = code * Al + s[j:len(s) - k + 1 + j]
        cnt = np.bincount(code, minlength=Al ** k).astype(float).reshape(-1, Al)
        ctx = cnt.sum(1, keepdims=True); types = (cnt > 0).sum(1, keepdims=True)
        lower = np.tile(P.reshape(-1, Al), (Al, 1)) if k > 1 else P.reshape(1, Al)
        lam = np.where(ctx > 0, D * types / np.maximum(ctx, 1), 1.0)
        P = (np.where(ctx > 0, np.maximum(cnt - D, 0) / np.maximum(ctx, 1), 0) + lam * lower).reshape(-1)
    mix = np.log(w * P + (1 - w) * np.exp(base.P.astype(float))).astype(np.float32)
    name = f'{base.name}_period_{exclude}'
    with open(os.path.join(outdir, name + '.bin'), 'wb') as f:
        np.array([Al, N], dtype=np.int32).tofile(f); mix.tofile(f)
    return name, len(s), base

if __name__ == '__main__':
    lang, target, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
    name, n, base = build(lang, target, outdir)
    meta_p = os.path.join(outdir, 'lm_meta.json')
    meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
    meta[name] = dict(alphabet=base.al, A=base.A, N=base.N)
    json.dump(meta, open(meta_p, 'w'))
    import shutil; shutil.copy(os.path.join(A.LMDIR, base.name + '.heldout.txt'), os.path.join(outdir, name + '.heldout.txt'))
    print(name, 'period chars', n)

"""Independent statistical audit of a claimed cipher decryption.

Input: targets/<t>.json (see SPEC.md): cipher tokens in reading order + claimed
key token -> plaintext string.  Tests:

T1  value-permutation null.  S = mean log P(char) of the decryption under an
    order-4 character LM of the claimed language (spaces removed).  We
    hill-climb the assignment of the claimed key's VALUES (same multiset)
    to the token types, (a) on the real token order and (b) on K shuffled
    token orders.  A genuine key should score far above anything the same
    key alphabet can be made to say about shuffled ciphertext.
    Reported: S_claim, S_real_best, distribution of S_shuffled_best, z and
    empirical p of S_claim against the shuffled maxima.
T3  (letter ciphers only) blind ciphertext-only re-solve with hsolve; report
    position agreement between the blind decryption and the claimed one.

Usage: python -I audit.py targets/<t>.json [--shuffles 40] [--restarts 4]
"""
import json, os, sys, random, math, subprocess, tempfile, unicodedata, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LMDIR = os.environ.get('LMDIR', os.path.join(HERE, '..', '..', 'voynich-testbench', 'data', 'lm'))
HSOLVE = os.environ.get('HSOLVE', os.path.join(HERE, '..', '..', 'voynich-testbench', 'src', 'hsolve'))
ISO = {'la': 'lat', 'it': 'ita', 'de': 'deu', 'fr': 'fra', 'es': 'spa', 'en': 'eng', 'pl': 'pol',
       'cs': 'ces', 'hu': 'hun', 'tr': 'tur'}

class LM:
    def __init__(self, name):
        meta = json.load(open(os.path.join(LMDIR, 'lm_meta.json')))[name]
        self.name, self.al, self.A, self.N = name, meta['alphabet'], meta['A'], meta['N']
        f = open(os.path.join(LMDIR, name + '.bin'), 'rb'); np.fromfile(f, np.int32, 2)
        self.P = np.fromfile(f, np.float32, self.A ** self.N)
        self.idx = {c: i for i, c in enumerate(self.al)}
    def norm(self, s):
        s = unicodedata.normalize('NFD', s.lower())
        s = ''.join(c for c in s if not unicodedata.combining(c))
        if self.name.startswith('lat'): s = s.replace('j', 'i').replace('v', 'u')
        return [self.idx[c] for c in s if c in self.idx]
    def score(self, ids):
        if len(ids) < self.N + 1: return float('nan')
        a = np.asarray(ids, dtype=np.int64); n = len(a) - self.N + 1
        code = np.zeros(n, dtype=np.int64)
        for j in range(self.N): code = code * self.A + a[j:j + n]
        return float(self.P[code].mean())

def decrypt_ids(lm, seq, vals):
    out = []
    for t in seq: out.extend(vals[t])
    return out

def hillclimb(lm, seq, types, values, rng, iters=3000):
    """assign values (multiset) to token types maximizing LM score of decryption."""
    v = values[:]; rng.shuffle(v)
    cur = {t: v[i] for i, t in enumerate(types)}
    best = lm.score(decrypt_ids(lm, seq, cur))
    n = len(types)
    for _ in range(iters):
        a, b = rng.randrange(n), rng.randrange(n)
        if a == b or cur[types[a]] == cur[types[b]]: continue
        ta, tb = types[a], types[b]
        cur[ta], cur[tb] = cur[tb], cur[ta]
        s = lm.score(decrypt_ids(lm, seq, cur))
        if s >= best: best = s
        else: cur[ta], cur[tb] = cur[tb], cur[ta]
    return best

def planted_tokens(lm, d, key, n, rng):
    """Encrypt genuine held-out text of the same language with the claimed key's
    own value set: greedy longest-match segmentation of the plaintext into key
    values; each value is emitted as a random token carrying it (homophones)."""
    byval = {}
    for t, v in key.items():
        vv = ''.join(chr(97 + 0) for _ in []) or v
        if v: byval.setdefault(lm.norm(v) and tuple(lm.norm(v)), []).append(t)
    byval.pop(None, None); byval.pop((), None)
    maxlen = max(len(k) for k in byval)
    text = lm.norm(open(os.path.join(LMDIR, lm.name + '.heldout.txt')).read())
    start = rng.randrange(0, max(1, len(text) - 20 * n))
    out, i = [], start
    while len(out) < n and i < len(text):
        for L in range(min(maxlen, len(text) - i), 0, -1):
            k = tuple(text[i:i + L])
            if k in byval:
                out.append(rng.choice(byval[k])); i += L; break
        else:
            i += 1
    return out

def null_test(lm, seq, vals, shuffles, restarts, iters, rng):
    types = sorted(set(seq), key=str)
    values = [vals[t] for t in types]
    S_claim = lm.score(decrypt_ids(lm, seq, vals))
    shuf = []
    for k in range(shuffles):
        s2 = seq[:]; rng.shuffle(s2)
        shuf.append(max(hillclimb(lm, s2, types, values, rng, iters) for _ in range(restarts)))
    mu, sd = float(np.mean(shuf)), float(np.std(shuf, ddof=1))
    return S_claim, mu, sd, max(shuf), ((S_claim - mu) / sd if sd > 0 else None)

def planted(path, shuffles=20, restarts=2, iters=3000, seed=7, reps=2):
    d = json.load(open(path))
    if 'skip' in d or d.get('language') not in ISO: return None
    lm = LM(ISO[d['language']])
    key = {t: (v if v != '?' else '') for t, v in d['key'].items()}
    vals = {t: lm.norm(v) for t, v in key.items()}
    n = len([t for t in d['tokens'] if t in key])
    rng = random.Random(seed); zs = []
    for r in range(reps):
        seq = planted_tokens(lm, d, key, n, rng)
        if len(seq) < 50: return dict(target=d['target'], planted='failed: value set cannot cover plaintext')
        zs.append(null_test(lm, seq, vals, shuffles, restarts, iters, rng)[4])
    return dict(target=d['target'], z_planted=zs, n_planted=len(seq))

def audit(path, shuffles=40, restarts=3, iters=3000, seed=1):
    d = json.load(open(path))
    if 'skip' in d: return dict(target=d.get('target'), skipped=d['skip'])
    lang = d.get('language', '')
    if lang not in ISO: return dict(target=d['target'], skipped=f'no LM for language {lang!r}')
    lm = LM(os.environ.get('LMNAME', ISO[lang]))
    key = {t: (v if v != '?' else '') for t, v in d['key'].items()}
    seq = [t for t in d['tokens'] if t in key]
    vals = {t: lm.norm(v) for t, v in key.items()}
    types = sorted(set(seq), key=str)
    values = [vals[t] for t in types]
    rng = random.Random(seed)
    S_claim = lm.score(decrypt_ids(lm, seq, vals))
    S_real = max(hillclimb(lm, seq, types, values, rng, iters) for _ in range(restarts))
    shuf = []
    for k in range(shuffles):
        s2 = seq[:]; rng.shuffle(s2)
        shuf.append(max(hillclimb(lm, s2, types, values, rng, iters) for _ in range(restarts)))
    mu, sd = float(np.mean(shuf)), float(np.std(shuf, ddof=1))
    res = dict(target=d['target'], language=lang, cipher_type=d.get('cipher_type'), n_tokens=len(seq),
               n_types=len(types), n_unread=d.get('n_tokens_unread', 0),
               plain_chars=len(decrypt_ids(lm, seq, vals)), S_claim=S_claim, S_real_best=S_real,
               S_shuf_mean=mu, S_shuf_sd=sd, S_shuf_max=max(shuf),
               z_claim=(S_claim - mu) / sd if sd > 0 else None,
               p_emp=(1 + sum(x >= S_claim for x in shuf)) / (1 + len(shuf)))
    # T3: blind letter-level re-solve
    if d.get('cipher_type') == 'letter' and os.path.exists(HSOLVE):
        lens = [len(vals[t]) for t in seq]
        if all(l <= 1 for l in lens):
            ids = {t: i for i, t in enumerate(types)}
            with tempfile.TemporaryDirectory() as tdir:
                fa = os.path.join(tdir, 'a'); fk = os.path.join(tdir, 'k')
                open(fa, 'w').write(' '.join(str(ids[t]) for t in seq))
                r = subprocess.run([HSOLVE, os.path.join(LMDIR, lm.name + '.bin'), fa, fa, '4', '1000000', str(seed), fk],
                                   capture_output=True, text=True)
                bk = dict(map(int, l.split()) for l in open(fk))
            blind = [bk[ids[t]] for t in seq]
            claim = [vals[t][0] if vals[t] else -1 for t in seq]
            agree = sum(1 for a, b in zip(blind, claim) if a == b) / len(seq)
            res.update(blind_agreement=agree, blind_S=json.loads(r.stdout)['train'])
    return res

if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument('paths', nargs='+')
    ap.add_argument('--shuffles', type=int, default=40); ap.add_argument('--restarts', type=int, default=3)
    ap.add_argument('--iters', type=int, default=3000); ap.add_argument('--out', default=None)
    ap.add_argument('--planted', action='store_true', help='run the per-target planted-cipher power control only')
    a = ap.parse_args()
    if a.planted:
        outs = []
        for p in a.paths:
            try: r = planted(p, a.shuffles, a.restarts, a.iters)
            except Exception as e: r = dict(target=os.path.basename(p), error=repr(e))
            if r: print(json.dumps(r), flush=True); outs.append(r)
        if a.out: json.dump(outs, open(a.out, 'w'), indent=1)
        sys.exit(0)
    outs = []
    for p in a.paths:
        try:
            r = audit(p, a.shuffles, a.restarts, a.iters)
        except Exception as e:
            r = dict(target=os.path.basename(p), error=repr(e))
        print(json.dumps(r), flush=True); outs.append(r)
    if a.out: json.dump(outs, open(a.out, 'w'), indent=1)

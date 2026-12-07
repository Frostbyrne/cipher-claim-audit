"""Collect audit logs -> results/audit_all.json and results/AUDIT.md with verdicts.

Verdict rules (fixed before looking at the batch-2/3 results):
  CONFIRMED-STAT   z_claim >= 5 against the shuffled-order value-permutation null
                   (and the claim beats every one of the 40 shuffled maxima)
  CONFIRMED-BLIND  blind ciphertext-only letter re-solve agrees with the claimed
                   decryption on >= 80% of positions
  INCONCLUSIVE     neither.  NOT a refutation: the order-4 LMs are trained on
                   modern-orthography Bibles, and syllabic / word-valued keys give
                   the null enough freedom that genuine early-modern plaintext can
                   score close to it (gonzaga1542 is fluent 16th-c. Spanish yet z=0.5).
"""
import json, glob, os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results')
rows = {}
for f in sorted(glob.glob(os.path.join(R, 'audit_batch*.log'))):
    for l in open(f):
        try: d = json.loads(l)
        except Exception: continue
        if 'error' in d or 'skipped' in d: continue
        rows[d['target']] = d
skips = {}
for f in glob.glob(os.path.join(R, '..', 'targets', '*.json')):
    d = json.load(open(f))
    if 'skip' in d: skips[d['target']] = d['skip']

def verdict(d):
    if d.get('z_claim') is not None and d['z_claim'] >= 5 and d['S_claim'] > d['S_shuf_max']:
        return 'CONFIRMED-STAT'
    if (d.get('blind_agreement') or 0) >= 0.8:
        return 'CONFIRMED-BLIND'
    return 'INCONCLUSIVE'

for d in rows.values(): d['verdict'] = verdict(d)
json.dump(dict(audited=rows, skipped=skips), open(os.path.join(R, 'audit_all.json'), 'w'), indent=1)
L = ['| target | lang | type | tokens | S claim | S shuffled (mean / max) | z | blind agreement | verdict |',
     '|---|---|---|---|---|---|---|---|---|']
for t, d in sorted(rows.items(), key=lambda kv: (kv[1]['verdict'], -(kv[1].get('z_claim') or -999))):
    ba = d.get('blind_agreement')
    L.append(f"| {t} | {d['language']} | {d.get('cipher_type')} | {d['n_tokens']} | {d['S_claim']:.2f} | "
             f"{d['S_shuf_mean']:.2f} / {d['S_shuf_max']:.2f} | {d['z_claim']:+.1f} | "
             f"{'' if ba is None else f'{ba:.0%}'} | **{d['verdict']}** |")
c = {v: sum(1 for d in rows.values() if d['verdict'] == v) for v in ('CONFIRMED-STAT', 'CONFIRMED-BLIND', 'INCONCLUSIVE')}
nb = sum(1 for d in rows.values() if (d.get('blind_agreement') or 0) >= 0.8)
md = (f"# Audit of cyphersolver 'complete, key from ciphertext alone' readings\n\n"
      f"{len(rows)} audited · {c['CONFIRMED-STAT']} confirmed statistically · {c['CONFIRMED-BLIND']} confirmed by blind re-solve only · "
      f"{nb} independently re-solved blind with at least 80% agreement · "
      f"{c['INCONCLUSIVE']} inconclusive · {len(skips)} not auditable from the repository's files\n\n" + '\n'.join(L) +
      '\n\n## Not auditable\n\n' + '\n'.join(f'- **{t}**: {r}' for t, r in sorted(skips.items())) + '\n')
open(os.path.join(R, 'AUDIT.md'), 'w').write(md)
print(md[:3000])

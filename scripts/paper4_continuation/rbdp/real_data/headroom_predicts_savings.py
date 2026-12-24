"""Does fitted-model headroom predict held-out savings? Spearman per longer-horizon configuration.
Headroom = (C0 - V_A)/C0 from the exact fitted-model values; savings = held-out relative saving of RB-DP over never promoting.
Gain over the best fit-selected comparator is reported alongside. Reads phase13/stage4.jsonl; writes results/headroom_predicts_savings_v1.json."""
import json, collections, numpy as np
from scipy.stats import spearmanr
ROOT = 'docs/paper4_continuation/rbdp/results/'
GR = ('CR-EB', 'CR-EB2', 'CR-E', 'HZ', 'SMT', 'WSR-aG', 'WSR-PE')
rows = [json.loads(l) for l in open(ROOT + 'phase13/stage4.jsonl')]
rows = [r for r in rows if r['status'] == 'replayed' and r['T'] >= 64]
def pick(ex, a):
    c = {k: v['cost'] for k, v in ex.items() if '/' in k and v['risk_causal'] <= a + 1e-12 and k.split('/')[0] in GR}
    return min(c, key=c.get)
g = collections.defaultdict(list)
for r in rows:
    ex = r['exact']; a = r['alpha']
    hd = (ex['never']['cost'] - ex['P7']['cost']) / ex['never']['cost']
    nv = np.mean(r['cost']['never']); rb = np.mean(r['cost']['P7']); best = np.mean(r['cost'][pick(ex, a)])
    g[(r['T'], r['B'], a)].append((hd, (nv - rb) / nv, (best - rb) / nv))
out = {}
for k, v in sorted(g.items()):
    v = np.array(v)
    s1 = spearmanr(v[:, 0], v[:, 1]); s2 = spearmanr(v[:, 0], v[:, 2])
    out['%d_%d_%g' % k] = dict(n=len(v), rho_savings=float(s1.statistic), p_savings=float(s1.pvalue),
                               rho_gain_over_best=float(s2.statistic), p_gain_over_best=float(s2.pvalue))
json.dump(out, open(ROOT + 'headroom_predicts_savings_v1.json', 'w'), indent=1)
for k, v in out.items(): print(k, v)

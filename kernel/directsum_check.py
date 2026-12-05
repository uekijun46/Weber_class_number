"""Consistency check: G_M^psi via the Mellin integral (GM_vals) vs direct summation of kernel values (kernel_vals)
over a toy monoid M' = <prime above 31, inert 2, the 31 primes above 229> in k_31."""
import sys, math, numpy as np
sys.path.insert(0, '/home/claude/kernel')
from kern import *
from scipy.special import comb
F0 = field_kp_file(31, '/home/claude/wcn-fl/first_layers/k31_1/span_primes.txt', hR=6.17365682741e34)
n = 31
F = Field('toy', n, F0.logD, [(math.log(31), 1), (31 * math.log(2), 1), (math.log(229), 31)], 2, [])
psis = [lambda u: np.ones_like(u), lambda u: 2.68246 - 10.6634 * u ** 2 + 15.7343 * u ** 4]
V, S, c = GM_vals(F, psis, c=0.45)
G = V * math.exp(S)
terms = []
for a in range(0, 60):
    for b in range(0, 8):
        for k in range(0, 40):
            lN = a * math.log(31) + 31 * b * math.log(2) + k * math.log(229)
            if lN > 75 * math.log(10): continue
            terms.append((lN, comb(k + 30, 30, exact=True)))
lNs = np.array([t[0] for t in terms]); mult = np.array([float(t[1]) for t in terms])
KV, KS = kernel_vals(F, lNs, psis)
direct = (KV * (mult * np.exp(KS))[:, None]).sum(axis=0)
for j in range(2):
    print(f"psi_{j}: Mellin {G[j]:.10e}  direct {direct[j]:.10e}  rel diff {abs(G[j]-direct[j])/abs(G[j]):.2e}")

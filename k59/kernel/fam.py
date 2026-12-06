"""Evaluate kernel families psi for a field: G_M^psi, sign profile, neg bound, h bound. Linear in psi."""
import sys, math, time, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from kern import *

SIGMAS = [0.501, 0.505, 0.51, 0.52, 0.55, 0.6, 0.65, 0.7, 0.8, 0.9, 1.0, 1.25, 1.5]


def make_basis(lams_cos, lams_cosh, lams_sinc, polydeg=6):
    B, names, at1 = [], [], []
    for k in range(0, polydeg + 1, 2):
        B.append(lambda u, k=k: u ** k); names.append(f"u^{k}"); at1.append(0.5 ** k)
    for l in lams_cos:
        B.append(lambda u, l=l: np.cos(l * u)); names.append(f"cos{l:g}"); at1.append(math.cos(l / 2))
    for l in lams_cosh:
        B.append(lambda u, l=l: np.cosh(l * u)); names.append(f"cosh{l:g}"); at1.append(math.cosh(l / 2))
    for l in lams_sinc:
        B.append(lambda u, l=l: np.sinc(l * u / math.pi) ** 2); names.append(f"sinc2_{l:g}"); at1.append(float(np.sinc(l / 2 / math.pi)) ** 2)
    return B, names, np.array(at1)


class Setup:
    def __init__(self, F, basis, names, at1, lam_max, step=1 / 64, lo10=0.0, cmax=25.0):
        self.F, self.names, self.at1 = F, names, at1
        t0 = time.time()
        G, GS, self.c = GM_vals(F, basis, lam_max=lam_max)
        self.Lsc = GS + math.log(abs(G[0]))  # all values below are in units of e^Lsc (avoids overflow, n = 256)
        self.G = G * math.exp(GS - self.Lsc)
        # upper end: saddle c = cmax  (n digamma(c) = Lx = n log pi + 2 log N - log D)
        from scipy.special import digamma as _dg
        hi10 = (F.n * _dg(cmax) - F.n * math.log(math.pi) + F.logD) / 2 / math.log(10)
        self.l10 = np.arange(lo10, hi10 + 1e-9, step)
        V, S = kernel_vals(F, self.l10 * math.log(10), basis, lam_max=lam_max)
        self.V, self.S = V, S - self.Lsc  # K_j(N) = V[i,j] e^{S[i]} (units e^Lsc)
        self.lzk = {s: math.log(F.zetaK(2 * s)) for s in SIGMAS}
        self.logY0 = math.log10(F.Y0)
        self.time = time.time() - t0

    def evaluate(self, coef, verbose=False):
        coef = np.asarray(coef, float)
        psi1 = float(self.at1 @ coef)
        G = float(self.G @ coef)
        K = self.V @ coef  # times e^S
        sgn = np.sign(K)
        lN = self.l10 * math.log(10)
        mask = self.l10 >= self.logY0 - 1e-12
        best = None
        for s in SIGMAS:
            # interval [l_i, l_{i+1}]: bound by max(-K_i,-K_{i+1},0) * N_{i+1}^{2s}
            negK = np.where(K < 0, -K, 0.0)
            idx = np.nonzero(mask)[0]
            lv = np.full(len(idx), -np.inf)
            # lower envelope on [l_i, l_{i+1}]: min(K_i, K_{i+1}) - max(0, second differences)/8
            Ka = K * np.exp(self.S - self.S.max())
            d2 = np.zeros_like(Ka); d2[1:-1] = Ka[2:] - 2 * Ka[1:-1] + Ka[:-2]
            env = np.minimum(Ka[:-1], Ka[1:]) - np.maximum(0, np.maximum(d2[:-1], d2[1:])) / 8
            envneg = np.where(env < 0, -env, 0.0)[idx[:-1]]
            a = negK[idx[:-1]]; b = negK[idx[1:]]
            la = np.where(a > 0, np.log(np.maximum(a, 1e-300)) + self.S[idx[:-1]], -np.inf)
            lb = np.where(b > 0, np.log(np.maximum(b, 1e-300)) + self.S[idx[1:]], -np.inf)
            le = np.where(envneg > 0, np.log(np.maximum(envneg, 1e-300)) + self.S.max(), -np.inf)
            lv = np.maximum(np.maximum(la, lb), le) + 2 * s * lN[idx[1:]]
            # also the very first point at exactly Y0 (grid starts at or below Y0)
            m = lv.max() + self.lzk[s]
            neg = (math.exp(m) if m < 700 else float("inf")) if np.isfinite(m) else 0.0
            if best is None or neg < best[0]: best = (neg, s)
        neg, s = best
        Rlow = 4 * (G - neg) / psi1  # units e^Lsc
        lB = (self.F.loghR() - math.log(Rlow) - self.Lsc) / math.log(10) if Rlow > 0 else float('inf')
        lBG = (self.F.loghR() - math.log(4 * G / psi1) - self.Lsc) / math.log(10) if G / psi1 > 0 else float('inf')
        return dict(G=G, neg=neg, sigma=s, psi1=psi1, Rlow=Rlow, B=10 ** lB if lB < 300 else float('inf'), log10B=lB, log10B_Gonly=lBG,
                    G_over_psi1=G / psi1, Lsc=self.Lsc)

    def sign_profile(self, coef):
        K = self.V @ np.asarray(coef, float)
        s = np.sign(K); out = []
        start = self.l10[0]; cur = s[0]
        for i in range(1, len(s)):
            if s[i] != cur:
                out.append((cur, start, self.l10[i])); start = self.l10[i]; cur = s[i]
        out.append((cur, start, self.l10[-1]))
        return [("-" if a < 0 else "+", round(b, 3), round(c, 3)) for a, b, c in out]

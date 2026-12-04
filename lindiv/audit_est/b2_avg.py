#!/usr/bin/env python3
"""B2: prime-weighted averages of the per-prime time over a decade from the window points of section 9
(piecewise linear interpolation in ell, linear or constant extrapolation to the ends; also a power-law fit)."""
import numpy as np
from math import log
pts7 = [(2e7, 11.9), (5e7, 22.5), (8e7, 31.8)]
pts8 = [(2e8, 39.8), (5e8, 75.0), (8e8, 103.8)]
def avg(pts, lo, hi, mode):
    x = np.linspace(lo, hi, 200001); w = 1 / np.log(x)
    X = np.array([a for a, _ in pts]); Y = np.array([b for _, b in pts])
    if mode == "const":
        y = np.interp(x, X, Y)
    elif mode == "lin":
        y = np.interp(x, X, Y)
        k0 = (Y[1] - Y[0]) / (X[1] - X[0]); k1 = (Y[-1] - Y[-2]) / (X[-1] - X[-2])
        y = np.where(x < X[0], Y[0] + k0 * (x - X[0]), y); y = np.where(x > X[-1], Y[-1] + k1 * (x - X[-1]), y)
    else:  # power law fit y = c x^e
        e, c = np.polyfit(np.log(X), np.log(Y), 1); y = np.exp(c) * x ** e
        print(f"   power-law exponent {e:.3f}")
    return float((y * w).sum() / w.sum())
for name, pts, lo, hi in (("10^7..10^8", pts7, 1e7, 1e8), ("10^8..10^9", pts8, 1e8, 1e9)):
    for mode in ("const", "lin", "pow"):
        print(name, mode, f"{avg(pts, lo, hi, mode):.1f} ms")
pts_all = pts7 + pts8
for name, lo, hi in (("10^7..10^8", 1e7, 1e8), ("10^8..10^9", 1e8, 1e9)):
    print(name, "pow fit on all 6 points", f"{avg(pts_all, lo, hi, 'pow'):.1f} ms")

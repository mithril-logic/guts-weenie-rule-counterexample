#!/usr/bin/env python3
"""Adversary lens: coalition attack on min_{t2..tn} alpha(3^(-1/(n-1)), t2,...,tn) for n=3..12 + MC check."""
import numpy as np
from scipy.optimize import minimize

def alpha_general_n(n, a_val, ts):
    ts = np.sort(np.clip(np.asarray(ts, dtype=np.float64), 0.0, 1.0))
    prod_all = a_val * float(np.prod(ts))
    term1 = (n - 2) - a_val - float(np.sum(ts)) + 3.0 * prod_all
    lo_ts = ts[ts <= a_val]
    hi_ts = ts[ts > a_val]
    segs_hi = np.concatenate(([a_val], hi_ts, [1.0]))
    int_max = 0.0
    m_hi = len(hi_ts)
    base_pow = len(lo_ts)
    for k in range(m_hi + 1):
        u, v = segs_hi[k], segs_hi[k + 1]
        if v <= u:
            continue
        p = base_pow + k
        const = float(np.prod(hi_ts[k:])) if k < m_hi else 1.0
        int_max += const * (v ** (p + 1) - u ** (p + 1)) / (p + 1)
    int_hi = 2.0 * int_max - (1.0 - a_val)
    segs_lo = np.concatenate(([0.0], lo_ts, [a_val]))
    int_lo = 0.0
    r_lo = len(lo_ts)
    for k in range(r_lo + 1):
        u, v = segs_lo[k], segs_lo[k + 1]
        if v <= u:
            continue
        const = float(np.prod(lo_ts[:k])) if k > 0 else 1.0
        p = m_hi + (r_lo - k)
        int_lo += const * (v ** (p + 1) - u ** (p + 1)) / (p + 1)
    return term1 + n * int_hi - n * int_lo

if __name__ == "__main__":
    rng = np.random.default_rng(20261219)
    print("Scanning n=3..10 for negative alpha(3^(-1/(n-1)), t2..tn):")
    for n in [3, 4, 5, 6, 7, 8, 9, 10]:
        a = 3.0 ** (-1.0 / (n - 1))
        best = 1e9
        best_desc = ""
        # 1 sacrificial holder at u=0, n-2 tight holders at v in (a, 1)
        for v in np.linspace(a, 0.999, 200):
            val = alpha_general_n(n, a, [0.0] + [v]*(n - 2))
            if val < best:
                best = val
                best_desc = f"(0, {v:.5f} x {n-2})"
        # General L-BFGS-B from 20 random starts
        for _ in range(20):
            x0 = rng.uniform(0, 1, n - 1)
            res = minimize(lambda z: alpha_general_n(n, a, z), x0, bounds=[(0, 1)]*(n - 1), method="L-BFGS-B")
            if res.fun < best:
                best = res.fun
                best_desc = f"L-BFGS-B {np.round(np.sort(res.x), 4).tolist()}"
        print(f"  n={n:2d} (a={a:.6f}): min_alpha = {best:+.10f} at {best_desc}")

    # Interior robustness check for n=6
    a6 = 3.0 ** (-1.0 / 5.0)
    print(f"\nRobustness check at n=6, v=12/13:")
    for t2 in [0.0, 0.01, 0.05, 0.1]:
        val = alpha_general_n(6, a6, [t2, 12/13, 12/13, 12/13, 12/13])
        print(f"  t2={t2:.2f}: alpha = {val:+.10f}")

    # Direct Monte Carlo verification for n=6, t=(3^(-1/5), 0, 12/13, 12/13, 12/13, 12/13)
    n = 6
    ts = np.array([a6, 0.0, 12/13, 12/13, 12/13, 12/13])
    batch = 2_000_000
    nb = 5 # 10M deals
    s1, s2 = 0.0, 0.0
    for _ in range(nb):
        X = rng.uniform(0.0, 1.0, size=(batch, n))
        holds = X > ts[None, :]
        h = holds.sum(axis=1)
        pay = np.zeros(batch, dtype=np.float64)
        m1 = h >= 1
        pay[m1] += h[m1] - 2
        Xh = np.where(holds, X, -1.0)
        w = np.argmax(Xh, axis=1)
        pay[m1 & holds[:, 0] & (w == 0)] += n
        pay[m1 & holds[:, 0] & (w != 0)] -= n
        m0 = h == 0
        pay[m0] += 1
        ww = np.argmax(X, axis=1)
        pay[m0 & (ww == 0)] -= n
        s1 += float(pay.sum())
        s2 += float((pay * pay).sum())
    N = batch * nb
    mean = s1 / N
    se = np.sqrt((s2 / N - mean * mean) / N)
    exact = alpha_general_n(6, a6, [0.0, 12/13, 12/13, 12/13, 12/13])
    print(f"\nDirect Monte Carlo (N={N}) at n=6, t=(3^(-1/5), 0, 12/13, 12/13, 12/13, 12/13):")
    print(f"  alpha_MC    = {mean:+.8f} +/- {se:.8f}")
    print(f"  alpha_exact = {exact:+.8f}")
    print(f"  z_vs_zero   = {mean/se:+.2f} sigma, diff_vs_exact = {(mean-exact)/se:+.2f} sigma")

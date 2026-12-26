#!/usr/bin/env python3
"""Reframe lens: exact general-n 1D-integral reduction of alpha(t_1,...,t_n), calibrated on Appendix B.1 (n=2,3)."""
import numpy as np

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
    rng = np.random.default_rng(12345)
    err2 = 0.0
    for _ in range(1000):
        p1, p2 = rng.uniform(0, 1, 2)
        ref = (1 - 2*p1 - p2)*(p1 - p2) if p2 <= p1 else (1 - 2*p2 - p1)*(p1 - p2)
        err2 = max(err2, abs(alpha_general_n(2, p1, [p2]) - ref))
    err3 = 0.0
    for _ in range(1000):
        p1, p2, p3 = rng.uniform(0, 1, 3)
        b, c = (p2, p3) if p2 <= p3 else (p3, p2)
        if p1 <= b:
            ref = 2*p1 - b - c + c**3 - p1**3 + 3*(b**2)*c - 3*p1*b*c
        elif p1 <= c:
            ref = 2*p1 - b - c + (b**3)/2 + c**3 - 3*(p1**2)*b/2 - 3*(p1**2)*c + 3*p1*b*c
        else:
            ref = 2*p1 - b - c - 2*(p1**3) + (b**3)/2 + 3*b*(c**2)/2
        err3 = max(err3, abs(alpha_general_n(3, p1, [p2, p3]) - ref))
    print(f"Calibration vs Appendix B.1 (1000 random points each):")
    print(f"  n=2 max abs error: {err2:.3e}")
    print(f"  n=3 max abs error: {err3:.3e}")
    for n in [2, 3, 4, 5, 6]:
        a = 3.0 ** (-1.0 / (n - 1))
        sym = alpha_general_n(n, a, [a] * (n - 1))
        print(f"  n={n} symmetric equilibrium alpha(a,...,a) = {sym:+.3e}")

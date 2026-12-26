#!/usr/bin/env python3
"""Certifier lens: exact rational 6D cell-by-cell integration + isolating interval + algebraic sign proof."""
from fractions import Fraction
from itertools import product

def poly_add(p, q):
    r = dict(p)
    for k, val in q.items():
        r[k] = r.get(k, Fraction(0)) + val
        if r[k] == 0:
            del r[k]
    return r

def poly_mul(p, q):
    r = {}
    for (a1, v1), c1 in p.items():
        for (a2, v2), c2 in q.items():
            k = (a1 + a2, v1 + v2)
            r[k] = r.get(k, Fraction(0)) + c1 * c2
            if r[k] == 0:
                del r[k]
    return r

def poly_scale(p, s):
    if s == 0:
        return {}
    return {k: val * s for k, val in p.items()}

if __name__ == "__main__":
    # Exact 729-cell integration over [0,1]^6 for t = (a, 0, v, v, v, v) with 0 < a < v < 1
    L = [
        {(1, 0): Fraction(1)},                        # [0, a]
        {(0, 1): Fraction(1), (1, 0): Fraction(-1)},  # [a, v]
        {(0, 0): Fraction(1), (0, 1): Fraction(-1)},  # [v, 1]
    ]
    alpha_poly = {}
    total_vol = {}
    for cell in product(range(3), repeat=6):
        vol = {(0, 0): Fraction(1)}
        for c in cell:
            vol = poly_mul(vol, L[c])
        total_vol = poly_add(total_vol, vol)
        holders = [1] # Player 2 (t2 = 0) always holds
        if cell[0] >= 1:
            holders.append(0)
        for j in range(2, 6):
            if cell[j] == 2:
                holders.append(j)
        h = len(holders)
        pay1 = Fraction(h - 2)
        if 0 in holders:
            max_c = max(cell[j] for j in holders)
            tied = [j for j in holders if cell[j] == max_c]
            if 0 in tied:
                p_win = Fraction(1, len(tied))
                pay1 += 6 * p_win - 6 * (1 - p_win)
            else:
                pay1 -= 6
        alpha_poly = poly_add(alpha_poly, poly_scale(vol, pay1))

    assert total_vol == {(0, 0): Fraction(1)}, f"Volume mismatch: {total_vol}"
    print("Total probability volume verified:", total_vol)
    print("Exact 6D integral polynomial alpha(a, 0, v, v, v, v):")
    for (da, dv), coeff in sorted(alpha_poly.items()):
        print(f"  {coeff:+} * a^{da} * v^{dv}")

    assert alpha_poly == {(0, 1): Fraction(-4), (0, 6): Fraction(4), (1, 0): Fraction(5), (2, 4): Fraction(-6)}

    # Certify at v = 12/13 with isolating interval a in [8027/10000, 8028/10000]
    v = Fraction(12, 13)
    a_lo = Fraction(8027, 10000)
    a_hi = Fraction(8028, 10000)
    assert Fraction(0) < a_lo < a_hi < v < Fraction(1)
    assert 3 * (a_lo ** 5) < 1 < 3 * (a_hi ** 5)

    # Rigorous interval enclosure for alpha(a) = 5a - 4v + 4v^6 - 6 v^4 a^2
    # Since a > 0, 5a <= 5*a_hi and -6*v^4*a^2 <= -6*v^4*a_lo^2
    alpha_ub = 5 * a_hi - 4 * v + 4 * (v ** 6) - 6 * (v ** 4) * (a_lo ** 2)
    alpha_lb = 5 * a_lo - 4 * v + 4 * (v ** 6) - 6 * (v ** 4) * (a_hi ** 2)
    assert alpha_ub < 0

    print(f"\nIsolating interval for a = 3^(-1/5): [{a_lo}, {a_hi}]")
    print(f"  3 * a_lo^5 = {float(3*a_lo**5):.10f} < 1")
    print(f"  3 * a_hi^5 = {float(3*a_hi**5):.10f} > 1")
    print(f"At v = {v}:")
    print(f"  alpha_lb = {alpha_lb} ({float(alpha_lb):+.12f})")
    print(f"  alpha_ub = {alpha_ub} ({float(alpha_ub):+.12f}) < 0  [CERTIFIED NEGATIVE]")

#!/usr/bin/env python3
"""Standalone exact verifier for the n=6 Guts Weenie-rule counterexample. Python 3 stdlib only."""
import json
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

def parse_frac(s: str) -> Fraction:
    return Fraction(s.strip())

def exact_alpha_general(n: int, a_lo: Fraction, a_hi: Fraction, opp: list[Fraction]):
    """Exact cell-by-cell n-dimensional integration over [0,1]^n from the literal game definition.
    Returns (alpha_poly, alpha_lb, alpha_ub) as exact Fractions over a in [a_lo, a_hi].
    """
    if len(opp) != n - 1:
        raise ValueError(f"Expected {n-1} opponent thresholds, got {len(opp)}")
    for t in opp:
        if not (Fraction(0) <= t <= Fraction(1)):
            raise ValueError(f"Opponent threshold out of [0,1]: {t}")
    if not (Fraction(0) < a_lo < a_hi < Fraction(1)):
        raise ValueError("Invalid isolating interval bounds")
    if not (3 * (a_lo ** (n - 1)) < 1 < 3 * (a_hi ** (n - 1))):
        raise ValueError("Isolating interval does not bracket 3*a^(n-1) - 1 = 0")
    for t in opp:
        if a_lo < t < a_hi:
            raise ValueError(f"Opponent threshold {t} falls inside isolating interval ({a_lo}, {a_hi})")

    a_mid = (a_lo + a_hi) / 2
    bps_set = {(Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(0), Fraction(1))}
    for t in opp:
        bps_set.add((t, Fraction(0)))
    bps = sorted(bps_set, key=lambda p: p[0] + p[1] * a_mid)
    m = len(bps) - 1

    def p_add(p, q):
        r = dict(p)
        for k, v in q.items():
            r[k] = r.get(k, Fraction(0)) + v
            if r[k] == 0:
                del r[k]
        return r

    def p_mul(p, q):
        r = {}
        for k1, v1 in p.items():
            for k2, v2 in q.items():
                k = k1 + k2
                r[k] = r.get(k, Fraction(0)) + v1 * v2
                if r[k] == 0:
                    del r[k]
        return r

    def p_scale(p, s):
        return {} if s == 0 else {k: v * s for k, v in p.items()}

    L = []
    for i in range(m):
        c0, a0 = bps[i]
        c1, a1 = bps[i + 1]
        seg = {}
        if c1 - c0 != 0:
            seg[0] = c1 - c0
        if a1 - a0 != 0:
            seg[1] = a1 - a0
        L.append(seg)

    thresh_idx = [bps.index((Fraction(0), Fraction(1)))]
    for t in opp:
        thresh_idx.append(bps.index((t, Fraction(0))))

    alpha_poly = {}
    vol_poly = {}
    for cell in product(range(m), repeat=n):
        vol = {0: Fraction(1)}
        for ci in cell:
            vol = p_mul(vol, L[ci])
        vol_poly = p_add(vol_poly, vol)

        holders = [i for i in range(n) if cell[i] >= thresh_idx[i]]
        h = len(holders)
        if h >= 1:
            pay1 = Fraction(h - 2)
            if 0 in holders:
                max_c = max(cell[i] for i in holders)
                tied = [i for i in holders if cell[i] == max_c]
                if 0 in tied:
                    p_win = Fraction(1, len(tied))
                    pay1 += n * p_win - n * (1 - p_win)
                else:
                    pay1 -= n
        else:
            pay1 = Fraction(1)
            max_c = max(cell)
            tied = [i for i in range(n) if cell[i] == max_c]
            if 0 in tied:
                pay1 -= Fraction(n, len(tied))
        alpha_poly = p_add(alpha_poly, p_scale(vol, pay1))

    if vol_poly != {0: Fraction(1)}:
        raise RuntimeError(f"Probability volume != 1: {vol_poly}")

    lb = Fraction(0)
    ub = Fraction(0)
    for deg, coeff in alpha_poly.items():
        lo_pow = a_lo ** deg
        hi_pow = a_hi ** deg
        if coeff >= 0:
            lb += coeff * lo_pow
            ub += coeff * hi_pow
        else:
            lb += coeff * hi_pow
            ub += coeff * lo_pow
    return alpha_poly, lb, ub

def main():
    obj_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("object/counterexample.json")
    data = json.loads(obj_path.read_text())
    n = int(data["n"])
    if n < 4:
        print(f"FAIL: n={n} < 4")
        sys.exit(1)
    a_lo = parse_frac(data["distinguished_threshold"]["isolating_interval"][0])
    a_hi = parse_frac(data["distinguished_threshold"]["isolating_interval"][1])
    opp = [parse_frac(x) for x in data["opponent_thresholds"]]

    alpha_poly, lb, ub = exact_alpha_general(n, a_lo, a_hi, opp)

    # Also verify exact match against claimed enclosure bounds in the object file
    enc = data.get("exact_rational_enclosure_at_v_12_over_13")
    if enc is not None:
        if parse_frac(enc["lower_bound"]) != lb or parse_frac(enc["upper_bound"]) != ub:
            print("FAIL: claimed rational enclosure does not match exact computed bounds")
            sys.exit(1)

    print(f"n = {n}")
    print(f"Isolating interval for 3*a^{n-1} - 1 = 0: [{a_lo}, {a_hi}]")
    print(f"Opponent thresholds: {[str(x) for x in opp]}")
    print(f"Exact alpha(a) polynomial coefficients: { {k: str(v) for k, v in sorted(alpha_poly.items())} }")
    print(f"Exact rational enclosure on [a_lo, a_hi]:")
    print(f"  lower_bound = {lb} ({float(lb):+.12f})")
    print(f"  upper_bound = {ub} ({float(ub):+.12f})")
    if ub < 0:
        print("PASS")
    else:
        print("FAIL")
        sys.exit(1)

if __name__ == "__main__":
    main()

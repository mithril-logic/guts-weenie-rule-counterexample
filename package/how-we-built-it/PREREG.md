# Preregistration: guts-weenie-rule-strong-equilibrium

- **Target ID**: `guts-weenie-rule-strong-equilibrium`
- **Claim type**: Full criterion (a) — explicit refutation for a single integer `n >= 4`.
- **Frozen success rule**:
  1. Specify one integer `n >= 4` and an explicit rational opponent threshold vector `(t_2, ..., t_n) in ([0, 1] cap Q)^(n-1)`.
  2. Specify `t_1 = a = 3^(-1/(n-1))` via its defining polynomial `3 a^(n-1) - 1 = 0` and an explicit rational isolating interval `[a_lo, a_hi] subset (0, 1)` satisfying `3 a_lo^(n-1) < 1 < 3 a_hi^(n-1)` in exact rational arithmetic.
  3. Prove `alpha(a, t_2, ..., t_n) < 0` in exact rational arithmetic by TWO independent derivations:
     - (i) Direct `n`-dimensional cell-by-cell integration of the literal game payoffs over `[0, 1]^n` in `fractions.Fraction`.
     - (ii) The general-`n` 1D-integral reduction, calibrated against Appendix B.1 (`n = 2, 3`).
  4. Cross-check with an independent direct Monte Carlo simulation from the literal game rules (`N >= 10^7` deals) confirming `alpha_MC < 0` and statistical consistency with the exact value.
- **Null test**: Not required (deterministic mathematical counterexample, category `graphs-games-automata`, not a cipher/statistical benchmark).
- **Single-object discipline**: Claim exactly ONE counterexample object (`n = 6`, one explicit rational vector).

null_test: not needed because this is a deterministic mathematical counterexample verified in exact rational arithmetic.

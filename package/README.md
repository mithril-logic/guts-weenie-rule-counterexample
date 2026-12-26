# Guts with the Weenie rule: n = 6 counterexample

## What
For n=6 with t_1 = 3^(-1/5), the unique positive root of 3*a^5 - 1 = 0 isolated in [8027/10000, 2007/2500], and (t_2,...,t_6) = (0,12/13,12/13,12/13,12/13), the exact value alpha(3^(-1/5), 0, 12/13, 12/13, 12/13, 12/13) is at most the certified upper bound -79903357869/7541889062500, which is strictly less than 0.

## Check it yourself
Run from this package folder (Python 3 standard library only, takes < 1 second on a laptop):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`.

## Compared to
- **Status source**: Buck, Lee, Platnick, Wheeler, and Zumbrun, *Continuous Guts Poker and Numerical Optimization of Generalized Recursive Games*, arXiv:2208.02788v3 (2022), Appendix B.3
- **Cell**: `min_{t2,...,tn in [0,1]} alpha(3^(-1/(n-1)), t2, ..., tn) >= 0` conjectured for all `n >= 2` (proved only for `n = 2, 3` in Appendix B.2; checked numerically for `n = 3, 4, 5` in Appendix B.3)
- **URL**: `https://arxiv.org/abs/2208.02788`
- **Fetch time (UTC)**: `2026-12-19T09:29:18Z`
- **Claimed value**: `alpha(3^(-1/5), 0, 12/13, 12/13, 12/13, 12/13) <= -79903357869/7541889062500 < -0.0105946 < 0` (exact value `-0.011177463165...`), refuting the Appendix B.3 conjecture under full criterion (a).

## Not claimed
- Nothing is claimed about `n = 4` or `n = 5` (where numerical optimization agrees with nonnegativity and open V3R1T4S PR #825 claims nonnegativity certificates).
- Nothing is claimed about infinite-play recursive-game value `V` beyond the bank's stated one-shot `alpha` inequality.
- Only the single explicit `n = 6` counterexample in `object/counterexample.json` is claimed.

## Credits
- Kevin Buck, Jae Hwan Lee, Jacob Platnick, Aric Wheeler, and Kevin Zumbrun, [arXiv:2208.02788](https://arxiv.org/abs/2208.02788) (Appendix B.3 conjecture and n = 2, 3 formulas).
- Babyak, Buck, Dichter, Jiang, and Zumbrun, [arXiv:2412.19855](https://arxiv.org/abs/2412.19855).

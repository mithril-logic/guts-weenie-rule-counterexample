# Guts with the Weenie rule: an n = 6 counterexample

**Author:** lordmaster (mithril-logic)

## Result

Buck, Lee, Platnick, Wheeler and Zumbrun, *Continuous Guts Poker and Numerical Optimization of Generalized Recursive Games*, [arXiv:2208.02788v3](https://arxiv.org/abs/2208.02788), Appendix B.3, conjecture that

> min over t2, ..., tn in [0, 1] of alpha(3^(-1/(n-1)), t2, ..., tn) >= 0

for every n >= 2. The inequality is proved for n = 2 and n = 3 in Appendix B.2, and checked numerically for n = 3, 4, 5 in Appendix B.3.

This repository gives an explicit counterexample at n = 6. With

- t1 = 3^(-1/5), the unique positive root of 3 a^5 - 1 = 0, isolated in [8027/10000, 2007/2500], and
- (t2, ..., t6) = (0, 12/13, 12/13, 12/13, 12/13),

the exact value satisfies

> alpha(3^(-1/5), 0, 12/13, 12/13, 12/13, 12/13) <= -79903357869/7541889062500 < 0.

The certified enclosure is [-355795791521/30167556250000, -79903357869/7541889062500], about -0.01117746. The exact polynomial on this slice is alpha(a, 0, v, v, v, v) = 5a - 4v + 4v^6 - 6a^2 v^4.

This is a confirmed solution of the stated refutation: three fresh-context reviews (reproduction, novelty, criterion) passed, and the honesty gate recorded `CONFIRMED_SOLUTION`.

## Check it yourself

Python 3, standard library only.

```sh
git clone https://github.com/mithril-logic/guts-weenie-rule-counterexample
cd guts-weenie-rule-counterexample/package
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`.

To rebuild the discovery and the exact certification:

```sh
python3 how-we-built-it/code/reframe_alpha.py
python3 how-we-built-it/code/adversary_search.py
python3 how-we-built-it/code/certify_n6.py
```

The counterexample is in [`package/object/counterexample.json`](package/object/counterexample.json). Review notes are in `package/panel/`.

## Not claimed

- Nothing is claimed about n = 4 or n = 5, where numerical optimization agrees with nonnegativity and open V3R1T4S PR #825 claims nonnegativity certificates.
- Nothing is claimed about the infinite-play recursive-game value beyond the stated one-shot alpha inequality.
- Only the single explicit n = 6 counterexample is claimed. Negative values observed for n = 7 through 10 were not panelled and are not part of this claim.

## Credits

- Kevin Buck, Jae Hwan Lee, Jacob Platnick, Aric Wheeler, and Kevin Zumbrun, [arXiv:2208.02788](https://arxiv.org/abs/2208.02788).
- Babyak, Buck, Dichter, Jiang, and Zumbrun, [arXiv:2412.19855](https://arxiv.org/abs/2412.19855).

## Layout

`package/` is the verified submission package: `README.md`, `object/`, `verify-it-yourself/`, `how-we-built-it/`, `panel/`, and `SHA256SUMS`.

## License

Code is MIT. Text and data are CC BY 4.0. See `LICENSE` and `LICENSE-CC-BY-4.0.txt`.

# Run it yourself

From this package folder in a fresh shell (Python 3.8+, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```text
n = 6
Isolating interval for 3*a^5 - 1 = 0: [8027/10000, 2007/2500]
Opponent thresholds: ['0', '12/13', '12/13', '12/13', '12/13']
Exact alpha(a) polynomial coefficients: {0: '-5878128/4826809', 1: '5', 2: '-124416/28561'}
Exact rational enclosure on [a_lo, a_hi]:
  lower_bound = -355795791521/30167556250000 (-0.011793987838)
  upper_bound = -79903357869/7541889062500 (-0.010594607957)
PASS
```

To rebuild the discovery and exact certification from scratch:

```sh
python3 how-we-built-it/code/reframe_alpha.py
python3 how-we-built-it/code/adversary_search.py
python3 how-we-built-it/code/certify_n6.py
```

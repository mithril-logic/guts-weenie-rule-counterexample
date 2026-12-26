# How we built it

- `code/reframe_alpha.py`: general-n 1D-integral evaluator calibrated against Appendix B.1 (n=2, 3) to < 8e-16.
- `code/adversary_search.py`: coalition scan for n=3..10 (requires numpy, scipy) plus 10M-deal direct Monte Carlo cross-check.
- `code/certify_n6.py`: Python stdlib exact 729-cell 6D integration and rational isolating-interval certification.
- `logs/`: saved stdout from each script.
- `PREREG.md`: preregistered verification protocol.

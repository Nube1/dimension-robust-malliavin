# Changelog

## v1.1.0 — 28 December 2026

- The reference list grows from 15 to 38. Every addition was checked against
  Crossref for exact title, authors, year, venue and DOI before being cited.
- The introduction now places the work among the classical derivative-estimation
  families, pathwise, likelihood-ratio and conditional Monte Carlo, and cites the
  quantile and conditional-value-at-risk sensitivity literature, which carries the
  closest estimands to the one studied here.
- Gaussian surface and Hausdorff measures on Wiener space are cited where the
  coarea representation is used, and the Feldman-Hajek dichotomy is now cited to
  the standard sources rather than to a review.
- Danskin's original paper, the second Fournie et al. paper, Malliavin weights
  derived without Malliavin calculus, preintegration of kinks and jumps, the
  applied active-subspace paper, optimal covariance shrinkage, sample splitting
  in semiparametric estimation, the HiGHS simplex method, NumPy and SciPy are
  cited at the points that use them.
- The compiled manuscript is rebuilt; it runs to 33 pages. No result, table,
  figure or number changes.

## v1.0.0 — 28 December 2026

First public release, matching the manuscript "Dimension-Robust Malliavin
Sensitivity Estimation for High-Dimensional Stochastic Optimisation" dated
28 December 2026.

- Synthetic analytic benchmarks: polyhedral triggers under ambient dimension
  growth, the curved trigger with a learned pilot frame, and the grazing
  truncated-moment diagnostic (`experiment.py`).
- Extended benchmarks in 43 configurations covering the half-space direction
  law, curvature, anisotropic ellipsoids, a growing constraint count, and the
  covariance and Poisson rate scores (`extended_benchmarks.py`).
- Public-data application calibrated on the Kenneth French 49 industry daily
  returns, with the capped-simplex worst-case loss, the common-shock
  sensitivity and the three-quadratic risk limits (`portfolio_benchmark.py`,
  `make_public_tables.py`).
- Explicit constraint scan timings against exact inversion (`scan_timing.py`).
- Mathematical, crease and Lean verification supplements, with the original
  Lean check logs. No fresh Lean compiler run was performed for this release.
- 20 Python tests, all passing; executed outputs retained under `results/`.

The upstream return archive is not redistributed. Its source, vintage and
SHA-256 are recorded in `data/SOURCE.md` and
`results/public_data_manifest.json`.

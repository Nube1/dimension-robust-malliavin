# Changelog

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

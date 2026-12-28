# Response to the two review notes

**Manuscript:** Dimension-Robust Malliavin Sensitivity Estimation for High-Dimensional Stochastic Optimisation  
**Revision:** v3 (28 December 2026)  
**Scope:** Both supplied reviews are addressed against the actual 13-page v2 manuscript. No claim of external peer review is made. The earlier “Paper 1” is mentioned in the reviews but was not supplied here; its statements are not represented as independently verified.

| Gap | Disposition | Implemented revision and remaining qualification |
|---|---|---|
| 1. Dimension-uniformity | Addressed under explicit structure | Common-margin theorem in Constructive uniformity section gives a bound uniform in n,d,M if threshold Lipschitz constant and normal margin are uniform. An active-rank-growing common-factor example and M=3 to 3000 benchmark substantiate it. Arbitrary growing-rank geometry remains open. |
| 2. Direction law | Addressed | Construct a frozen margin-screened direction in finite active span with acceptance probability >1/2 at the specified conservative margin; independent jitter bound. The reviewer proposed an invalid general normalisation bound and used the minimum of inverse slopes rather than the maximum; corrected. |
| 3. Derivative interchange | Addressed for quadratic example | Boundary-localised divergence proposition verifies locally uniform density convolution convergence for all finite positive-rank quadratic threshold events and a square-integrable localised field even at rank two. Not a general interchange theorem for arbitrary moving triggers. |
| 4. Full-score Rao–Blackwell identification | Addressed with counterexample and exact criterion | Residual flux identity proves E[T given Y] = q′(Y)+δ_Y(E[I Π_Yu given Y]). Equality iff flux divergence is zero. The projected score itself is not, in general, residual measurable. Linear Gaussian and quadratic examples show why the proposed identification cannot be presumed. |
| 5. Covariance changes | Addressed for defined subclass | Finite covariance score plus L² differentiability proof for square-summable diagonal variance changes; squared information bound uniform in dimension. Singular global scaling and non-diagonal families outside scope. |
| 6. Jumps | Addressed for defined subclass | Independent marked finite-activity Poisson frequency score, combination with Gaussian covariance score, conditional Gaussian smoothing and rate-score Rao–Blackwellisation. State-dependent intensity, mark parameters and infinite activity remain open. |
| 7. Compute-time | Partially addressed | Measured time for each benchmark, MSE×time CSV metric, equal-budget MSE expression, selector, and separate explicit Gaussian factor generation/maximum scan timing. Actual LP/MILP solving and general inequality-construction costs are not measured. No claim of solver speed. |
| 8. Wiener approximation | Addressed | Brownian deterministic step-integrand projections and Itô isometry verify divergence convergence and derivative interchange on a natural approximating sequence. |
| 9. Random frames | Addressed | Explicit E[(det B)^(-1)] second-moment assumption (not inverse square root). Uniform lower projected eigenvalues are sufficient. |
| 10. Grazing | Addressed with scope | Conditional Gaussian divergence-domain norm bound given; exact spherical singularity remains distinct from localised full score and from general surfaces. |
| 11. Missing experiments | Corrected and expanded | The actual v2 file did contain Table 1, Figure 1 and simulation design, contrary to the review of an incomplete copy. Retained these and added 43 new configurations, tables, figure, exact targets, timing, RMSE, SE and descriptive coverage. |
| 12. Adaptive selector | Addressed as proposed methodology | Geometry screening, score fallback, CRN finite differences with bias and crossing-probability conditions, equal-budget criterion. Not an externally validated optimal selector. |
| 13. Moving thresholds | Addressed | Explicit adjusted endpoint velocity, Malliavin field and coarea numerator. |
| 14. Max ties | Addressed for affine constraints | Min/max directional derivative rule, empty-slice Lipschitz mass and explicit nondifferentiability example. General nonsmooth boundary trace remains open. |
| 15. Fixed-rank test | Corrected premise | Existing design retained and independently auditable from original summary CSV; expanded common-cone growing-rank example. |
| 16. Pilot bias/cost | Partially addressed | Frozen independent selection, cross-fitting unbiasedness and dependent-fold SE caution, pilot budget accounting. No general finite-pilot excess-risk rate. |
| 17. Cameron–Martin comparison | Addressed | Uniform variance bound for bounded shifts; comparison with chord and CRN FD in growing-constraint benchmark, and compute-aware selection. |

## Corrections to the review's proposed formulas

1. For X1−θ ≤ 0 the derivative is +φ(θ), and the score is −X1 times the event indicator. A negative φ-weighted indicator is not the likelihood-ratio estimator.
2. T_z is not generally E[T given Y]; its own conditional expectation is q′(Y). A residual flux criterion, rather than an assumed equality of full and projected fields, resolves the exact identification.
3. For general independent jitter |a·h|≥(m−ε)/(1+ε), not the proposed denominator sqrt(1+ε²) without an orthogonality assumption.
4. Screening uses max_j |a_j·h|^(-2), not min_j.
5. Squaring the ellipsoid estimator bound requires an inverse determinant moment, rather than its square root. The upper bound is not the exact sensitivity.
6. Infinite population variance cannot be established by a small collection of sample standard errors or coverage estimates. The paper proves the relevant divergence and treats finite-run diagnostics descriptively.

## Verification

- Original 60×8192 experiments retained.
- Extended 43 configurations × 100 replications × 10,000 evaluations; synthetic, fixed seed 20261229.
- Exact or deterministic quadrature targets for each new configuration.
- Tests recorded in results/tests.log.
- Real-market data, confidential dispatch solver, and original Paper 1 not provided. No empirical validation or publication readiness is claimed.

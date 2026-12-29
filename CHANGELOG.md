# Changelog

## v1.3.2, 29 December 2026

- The article is cut to 24 pages before the references, to meet a 25-page limit.
  Long proofs, the full benchmark tables and the detailed protocol move to a new
  Supplement 4. Theorem numbers and numerical results do not change.
- The wording is plainer throughout, and the article states that AI tools were
  used for coding and language editing.
- Supplements 1 to 3 are renamed to match their numbers in the submission, and
  their references to article sections are updated.
- `make_article_tables.py` is added. It selects the rows printed in the article.
- The run logs and Lean check logs, which `.gitignore` had left out, are added.
- Working notes that are not needed for replication are removed.
- Corrected: the volume of Ambrosio et al. (28), the missing publication details
  of Stuart and Glynn, the `cff-version` field, and a README sentence that
  described the portfolio variances wrongly.

## v1.3.1 — 28 December 2026

- The abstract is cut from 326 words to 249, to fit a 250-word limit. Every
  result it named is still named; the two sentences that listed the additional
  results are merged into one, the experimental description is tightened, and
  no claim is added, dropped or weakened.

## v1.3.0 — 28 December 2026

- The title page carries the author's affiliation and correspondence address in
  place of the line saying that authorship and affiliation were to be
  confirmed. No other text changes.

## v1.2.2 — 28 December 2026

Three changes after an auditor withdrew four reported errors and narrowed the
rest. No result or number changes.

- The radial dilation paragraph no longer claims domination by a polynomial
  times the standard Gaussian density, which is false when the dilation factor
  is below one. It gives the majorant that actually justifies differentiating
  under the integral on an unbounded region, and says why the ratio to the
  standard density is the wrong thing to bound. The derivative formula is
  unchanged and was never in question.
- The crease obstruction now carries square integrability of the field and of
  its chamber divergence as explicit hypotheses, and says what follows when
  they fail at a vanishing gradient. It is a theorem about a stated object
  rather than a calculation whose scope the reader must infer.
- The pilot frame paragraph records that independence of frame and residual is
  imposed by the construction, the frame being fitted on a pilot or on training
  data alone, and that a frame recomputed from the same residual would need a
  different argument.

## v1.2.1 — 28 December 2026

Three preventive edits after two further external audits. No result or number
changes.

- The radial dilation field now writes its Gaussian divergence out in full and
  names the Euclidean divergence beside it. An auditor read the Euclidean
  divergence of a linear field and reported the line as a mathematical error;
  the term in question comes from the Gaussian factor in the adjoint.
- Dimension-robustness is now defined where the estimand is set up, as
  unbiasedness with a variance bounded uniformly over a stated family under
  stated hypotheses, and is distinguished from computational cost and from
  efficiency relative to an optimal estimator.
- The limitations section records that the crease obstruction presumes a square
  integrable field, which can fail where an active branch has vanishing
  gradient.

## v1.2.0 — 28 December 2026

Five scoping changes in response to an external gap analysis. No result, table,
figure or number changes; every edit narrows a claim or names an open case.

- The random-frame extension of the multi-ellipsoid theorem now says its inverse
  moment conditions are hypotheses on the frame law, verifies them in the one
  case where they follow (every quadratic form bounded below by a multiple of
  the identity), and says plainly that they can fail otherwise.
- The same theorem's tie condition is now named as an assumption on the model,
  with the transversality that would give it stated and not claimed.
- The abstract no longer says conditioning in two or more directions regularises
  the singularity. It says two, and disclaims both a general result above two and
  the optimality of two.
- The limitations section records that the crease result is an obstruction and
  not an admissibility criterion, that it is about cylindrical triggers, and that
  the apex case, where an active branch has vanishing gradient, is open.
- The anisotropic variance asymptotic is marked as the large-kappa leading term,
  with a note that it is not usable at moderate kappa and that the table is the
  exact evaluation.

## v1.1.2 — 28 December 2026

- The Reproducibility section of the manuscript now gives this repository's
  address and tells the reader to cite the version tag rather than the branch.
  The repository is also reference 39, a dataset citation with its tag, in
  place of a DOI.

## v1.1.1 — 28 December 2026

- The two mathematical supplements gain the Gaussian perimeter and Hausdorff
  measure references on Wiener space, Bogachev, Danskin's original paper and
  Nualart and Nualart, cited at the points that use them.
- Three errors in references that predate this release are corrected: the
  Constantine DOI pointed at one chapter rather than the book, the Giles DOI
  was malformed and did not resolve, and the Liu 2024 entry lacked its journal,
  volume and pages. The Glasserman year is corrected to 2003, as the publisher
  records it.
- Manuscript and both supplements rebuilt.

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

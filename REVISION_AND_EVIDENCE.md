# Revision and evidence ledger
| Item | Action and evidence |
|---|---|
| Incomplete battery benchmark | Replaced in the main text by the five-dimension portfolio stress application, not relabelled as a completed battery test. |
| Actual public data | French 49 industry portfolios daily, first value-weighted table; 5,031 training and 1,508 reserved rows; source, vintage and checksum in data/SOURCE.md and results/public_data_manifest.json. |
| Optimisation | Exact capped simplex top-four solution; 50 independent LP objective cross-checks with HiGHS. |
| Estimation | Aligned Gaussian chord, valid mean-shift score and two CRN FD steps; 48 independent batches per dimension, independent finite Monte Carlo reference. |
| Model adequacy | Reserved observed rates reported separately; Gaussian underprediction is explicit. No claim of empirical validation of the Gaussian derivative; no investment backtest. |
| Creases | Normal-jump theorem with regularity sufficient for local divergence, unequal norms, higher tie geometry with qualifications, complete-adjacency compatibility obstruction, boundary-localised radial construction under stated hypotheses. |
| Multi-ellipsoid extension | Uniform k=2 bound with controlled threshold perturbations; three empirical-covariance quadratic energy limits, 48 batches, reference and importance comparison. No universal improvement claimed. |
| Code | 20 Python tests passed (including 7 added tests). Older Lean supplements and their original logs included, not recompiled. |
| Limitations | The French archive is not redistributed. Upstream data are mutable; confirm source hash before exact reproduction. Gaussian working model is miscalibrated in reserved observations; no inference of historical sensitivity or causal financial effects. Authorship/affiliation to be confirmed. |

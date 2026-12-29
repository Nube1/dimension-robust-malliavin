# Dimension-robust Malliavin sensitivity estimation

Code, result tables, figures and supplements for a study of one question: when a
probability depends on a discontinuous trigger, which unbiased estimator of its
derivative keeps a bounded variance as the ambient dimension grows?

Conditioning on directions that cross the boundary at a good angle keeps the
variance bounded, and these can differ from the directions with the most
gradient energy. In the synthetic tests, with the active rank fixed, the RMSE of
the aligned chord stays at 0.00245 as the dimension grows from 50 to 5000, while
that of the full Gaussian score rises from 0.066 to 0.711. In the portfolio
study the aligned chord has the lower variance at each of the five dimensions;
at 49 industries it is 8.93 times smaller. The chord is a conditional
expectation of a valid score, so theory guarantees that its variance is no
larger.

These results need structural hypotheses. The package includes three
counterexamples: a randomly oriented half-space whose chord estimator has
infinite variance although almost every chord is transverse; a quadratic
boundary whose second moment diverges logarithmically when one direction is
conditioned on and is finite with two; and a complete-adjacency obstruction
under which no piecewise-constant field solves the integration-by-parts
equation.

## What is here

| Path | Contents |
|---|---|
| `main.tex` and the included modules | Manuscript source, with the geometry extensions and the empirical section |
| `Dimension_Robust_Malliavin.pdf` | Compiled manuscript, 29 December 2026 |
| `experiment.py` | Synthetic polyhedral and curved benchmarks, grazing diagnostic |
| `extended_benchmarks.py` | 43 analytic benchmark configurations, Cases A to F |
| `portfolio_benchmark.py`, `make_public_tables.py` | Public-data application and its tables |
| `make_article_tables.py` | Selects the rows printed in the article from the full tables |
| `scan_timing.py` | Explicit constraint scanning against exact inversion |
| `results/` | Executed outputs: summaries, diagnostics, LP checks, manifests, logs |
| `figures/` | Final numerical figures |
| `supplements/` | Supplements 1 to 4, Lean sources and original check logs |
| `data/SOURCE.md` | Where the return archive comes from and how it was processed |

## Reproduction

Python 3.12.16 in an isolated environment.

```bash
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python portfolio_benchmark.py
python make_public_tables.py
python make_article_tables.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m unittest -v
pdflatex main.tex && pdflatex main.tex
pdflatex -output-directory=supplements supplements/Supplement_4_Full_Proofs_Benchmarks_Protocol.tex
```

The benchmark downloads the official Dartmouth archive if it is absent. The
executed results and tables are committed, so the manuscript compiles without
downloading anything. Synthetic experiments regenerate with `experiment.py`,
`extended_benchmarks.py` and `scan_timing.py`; the original outputs are kept.
Runtime is hardware-dependent.

## Data

The Kenneth French 49 Industry Portfolios daily file is publicly downloadable
but is not redistributed here, because public access does not by itself grant
redistribution rights. `data/SOURCE.md` and
`results/public_data_manifest.json` record the source URL, the 202610 CRSP
vintage, the SHA-256 of the archive and the processing rules. The library
updates its historical records, so a changed checksum is a different
replication and must be disclosed as one. The derived Gaussian parameters and
every aggregate result are committed, so each reported number can be checked
without the archive.

## Scope

The Lean files verify selected algebraic and inequality steps. The
infinite-dimensional theorems have not been formally verified, and no fresh
compiler run was made for this release. The portfolio study is an ex-post stress
over an admissible portfolio set and could not be traded. The frozen Gaussian
model underpredicts the breach rate in the reserved period, 2.72% against 6.10%
at 49 industries. Nothing here is financial advice.

## Citation

Cite the repository and its version tag, listed in `CITATION.cff`, together
with the article.

## Licence

MIT, see `LICENSE`.

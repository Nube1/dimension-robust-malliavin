# Dimension-robust Malliavin sensitivity estimation

Code, result tables, figures and supplements for a study of one question: when a
probability depends on a discontinuous trigger, which unbiased estimator of its
derivative keeps a bounded variance as the ambient dimension grows?

**Conditioning on the right directions does, and the right directions are not
the ones that carry the most gradient energy.** Across five portfolio
dimensions the aligned chord estimator holds its variance while the full
Gaussian score degrades with dimension; at 49 industries the per-draw variance
is 8.93 times smaller. The gain is a conditional expectation of a valid score,
so the ordering is proved, not only measured. Dimension-robustness is
conditional on structural hypotheses, and the package includes the
counterexamples that show why: a randomly oriented half-space whose chord
estimator has infinite variance although almost every chord is transverse, a
quadratic boundary whose second moment diverges logarithmically under
one-dimensional conditioning and is regularised by conditioning in two, and a
complete-adjacency obstruction under which no piecewise-constant field solves
the integration-by-parts equation.

## What is here

| Path | Contents |
|---|---|
| `main.tex` and the included modules | Manuscript source, with the geometry extensions and the empirical section |
| `Dimension_Robust_Malliavin_Public_Data_Revised.pdf` | Compiled manuscript, 28 December 2026 |
| `experiment.py` | Synthetic polyhedral and curved benchmarks, grazing diagnostic |
| `extended_benchmarks.py` | 43 analytic benchmark configurations, Cases A to F |
| `portfolio_benchmark.py`, `make_public_tables.py` | Public-data application and its tables |
| `scan_timing.py` | Explicit constraint scanning against exact inversion |
| `results/` | Executed outputs: summaries, diagnostics, LP checks, manifests, logs |
| `figures/` | Final numerical figures |
| `supplements/` | Mathematical and crease supplements, Lean verification guide and original check logs |
| `data/SOURCE.md` | Where the return archive comes from and how it was processed |

## Reproduction

Python 3.12.16 in an isolated environment.

```bash
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python portfolio_benchmark.py
python make_public_tables.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m unittest -v
pdflatex main.tex && pdflatex main.tex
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

The Lean files verify selected algebraic and inequality steps. They are not a
formal verification of the infinite-dimensional theorems, and no fresh compiler
run was made for this release. The portfolio study is an ex-post stress over an
admissible portfolio set, not a trading rule and not a claim about realised
returns. The frozen Gaussian model underpredicts the reserved observed breach
rate, 2.72% against 6.10% at 49 industries, which is stated in the manuscript:
computing a derivative precisely does not validate the distribution it is
computed under. Nothing here is financial advice.

## Citation

Cite the repository and its version tag, listed in `CITATION.cff`, together
with the article.

## Licence

MIT, see `LICENSE`.

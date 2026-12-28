# Lean 4 companion to Dimension-Robust Malliavin Sensitivity Estimation

Tested with Lean 4.19.0 and mathlib v4.19.0, commit c44e0c8ee63ca166450922a373c7409c5d26b00b.

From this folder with elan installed:

    lake update
    lake exe cache get
    lake build
    lake env lean Sensitivity.lean

The local check was performed with the same pinned mathlib checkout using lake env lean and the source path. check.log records the actual output, not simulated output. Run the commands to independently reproduce it; the standalone project setup has not been downloaded and built a second time in this environment.

Fourteen propositions are checked, including two real derivative-chain statements. Hypotheses representing KKT feasibility, differentiability, probability moment identities, triangle bounds and conditional divergence are inputs, not formal proofs of those underlying analytic theorems. The scalar square-completion lemma is not a matrix formalisation. No claim of a fully formalised Malliavin calculus, coarea theorem, or stochastic convergence proof is made. The companion mathematical PDF supplies those analytical derivations and dependencies.

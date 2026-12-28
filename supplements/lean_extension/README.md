# Crease and multi-ellipsoid formal companion

Lean 4.19.0, mathlib v4.19.0 at commit c44e0c8ee63ca166450922a373c7409c5d26b00b.

Run with elan installed:
    lake update
    lake exe cache get
    lake build
    lake env lean CreaseExtension.lean

All eight statements were checked against the pinned installed mathlib checkout. The actual compiler/axiom output is check.log. No admitted placeholders or custom axioms. A fresh standalone dependency installation was not repeated. The statements verify algebraic steps and the three-ray incompatibility from inner-product identities, not the full measure-theoretic theorems. See main.tex for the analytic proofs.

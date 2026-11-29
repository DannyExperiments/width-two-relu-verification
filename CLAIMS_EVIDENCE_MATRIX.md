# Claims and evidence

| Claim | Status | Evidence |
|---|---|---|
| Polynomial bit-time existential output verification on a continuous interval, explicit width two | Proved, internally reviewed | [Manuscript](paper/main.pdf), including intersection encodings and polynomially many exact operations |
| At depth t the exact planar image uses at most 1+2t distinct support lines and 1+2t² total pieces | Proved, internally reviewed | Geometric induction and exact merging in the manuscript |
| A rational line maps pointwise onto two axes or the unmasked affine image; count recurrences imply the stated bounds | Formally verified at this scope | [Lean files](formalization/README.md) |
| Fraction-based implementation agrees with full input-mask enumeration | Computational | [Exact replay](verification/check.py), [output](receipts/exact-replay.txt) |
| No earlier identical theorem found in the bounded search | Literature assessment | [Source comparison](audits/PRIORITY_AND_MATHEMATICS.md), priority unestablished |

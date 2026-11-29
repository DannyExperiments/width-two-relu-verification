# Polynomial-time verification of width-two ReLU networks on an interval

[![Repository verification](https://github.com/DannyExperiments/width-two-relu-verification/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/width-two-relu-verification/actions/workflows/verify.yml)
[![Exact reachable-set replay](https://github.com/DannyExperiments/width-two-relu-verification/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/width-two-relu-verification/actions/workflows/diagnostics.yml)
[![Partial Lean verification](https://github.com/DannyExperiments/width-two-relu-verification/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/width-two-relu-verification/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/width-two-relu-verification/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/width-two-relu-verification/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24640240-blue)](https://doi.org/10.5281/zenodo.24640240)

A deep network with just two ReLU neurons per hidden layer can fold an interval into exponentially many input pieces. Can we still decide efficiently whether any input in [0,1] satisfies a specified output condition?

**Yes.** For explicitly listed width-two layers with binary rational weights and biases, scalar output verification on the continuous interval is in deterministic polynomial time. After t layers the reachable hidden states can be represented by at most 1 + 2t² closed segments or singleton points. The positive-length segments occupy at most 1 + 2t supporting lines.

[Read the paper (PDF)](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Full proof](proof/PROOF.md) · [Original question](https://arxiv.org/pdf/2610.06092v1#page=30)

## Explore the proof in 3D

![A teal input-labelled curve repeatedly folds while its orange two-coordinate projection remains one or two segments.](figures/guide.gif)

On the left, the animation remembers which input reached each hidden state. On the right, it shows the states the next layer can actually see. After four tent folds, sixteen input intervals cover one horizontal segment. [Illustrated guide and offline explorer](figures/README.md)

## Why the count stays small

A hidden layer cuts an incoming line wherever either of its two affine coordinates crosses zero. There are at most two cut points on that *entire line*, even when the reachable states on it form several separated intervals. Wherever both neurons are active, the layer maps the pieces onto one transformed line. Wherever one neuron is inactive, the image lies on a coordinate axis. A layer therefore introduces at most two new supporting lines. Merging overlapping intervals on the same line preserves the reachable set exactly. Gaps are retained.

The proof also bounds the sizes of the rational numbers at the intersections. This is what turns a bound on the number of pieces into an algorithm running in polynomial **bit** time. [Mathematical argument](proof/PROOF.md)

## Try an exact example

Run `python3 -IB verification/solve.py verification/tent.json`. For the single tent fold, the attained scalar interval is [0,1] and the output equality to 2/3 is feasible. The solver uses rational arithmetic throughout and requires only Python's standard library. [Network format and replay instructions](REPRODUCIBILITY.md)

## What was checked

One replay compared entire planar images with direct enumeration of original-input activation regions. Another compared output extrema across 800 rational networks. Lean checks the line-or-axes identity and the induction deriving the linear and quadratic size bounds from their one-layer estimates. The manuscript supplies the geometric, encoding-length and running-time arguments. The theorem concerns predicates on the output alone. Verification on a succinct discrete input set remains outside its scope. [Claims and evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Prior work](audits/PRIORITY_AND_MATHEMATICS.md) · [Research disclosure](AI_DISCLOSURE.md)

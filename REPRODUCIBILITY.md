# Reproducibility

Run the following from the repository root with Python 3 and Lean 4.30.0 available.

    python3 -IB verification/solve.py verification/tent.json
    python3 -IB verification/check.py > actual.txt
    diff -u receipts/exact-replay.txt actual.txt
    python3 -IB verification/candidate_replay.py > submitted.txt
    diff -u receipts/submitted-replay.txt submitted.txt
    (cd formalization && lean -DwarningAsError=true LineImage.lean && lean -DwarningAsError=true PieceCount.lean) > axioms.txt
    diff -u receipts/lean-axioms.txt axioms.txt
    sha256sum --check --strict SHA256SUMS.txt

The solver accepts a JSON object. The two rows in `lift` are [slope,bias] for the initial affine coordinates. Each hidden layer in `layers` has two rows [weight₁,weight₂,bias]. The `readout` uses one row in the same format. Choose `relation` among =, <, <=, >, >=, and specify the scalar `threshold`. Supply coefficients as integers or strings such as "2/7" for exact rational input. An affine condition on the scalar output can be incorporated into the readout and threshold. The solver prints the attained interval and an existential decision. [Example input](verification/tent.json)

The main replay compares the full planar unions at each layer with an independent oracle retaining input activation masks. Its deterministic sample covers 320 networks, five degeneracy controls and 300 repeated tent folds. The second program includes 800 extrema comparisons and 100 repeated folds. Both use exact rationals. The visual example draws explicit dyadic vertices; geometry in the PDF and Markdown supplies the proof for arbitrary depth. [Paper build](paper/BUILD.md) · [Lean coverage](formalization/README.md)

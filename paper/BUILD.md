# Manuscript build

From this directory with AMS-LaTeX and latexmk available, run

    latexmk -pdf -halt-on-error main.tex

A local Tectonic 0.17 build uses its pre-existing TeX bundle via

    tectonic -X compile --only-cached --bundle "$TEX_BUNDLE" main.tex

The bibliography source is references.bib. See [the local build receipt](../receipts/pdf-build.txt).

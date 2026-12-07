# Weighted Rational Reduction: Formulation and Validation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24915469.svg)](https://doi.org/10.5281/zenodo.24915469)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Preprint source, compiled PDF, diagram, and supporting materials for:

> **Jacob A. Boening**, *Weighted Rational Reduction: Formulation and Validation*, Zenodo Preprint (2026). DOI: [10.5281/zenodo.24915469](https://doi.org/10.5281/zenodo.24915469).

## Abstract

Weighted Rational Reduction (WRR) replaces repeated full-size harmonic solves with a basis built from a few shift factorizations, then answers frequency queries in reduced coordinates. It was developed for and implemented in [openCFS](https://opencfs.org/), an open-source finite-element multiphysics software framework. The specific proposed contribution is the use of a snapshot envelope of componentwise backward-error scales in residual-based basis construction. The surrounding reduction, greedy sampling, and QR machinery has prior art. This paper presents the formulation and its implementation, separates snapshot gates from training indicators and final diagnostics, and provides reproducible public comparisons, including negative weighting and small-model timing results.

## Repository Contents

- [`Weighted_Rational_Reduction_Preprint.pdf`](Weighted_Rational_Reduction_Preprint.pdf) — Compiled preprint PDF (13 pages)
- [`wrr_preprint.tex`](wrr_preprint.tex) — LaTeX source of the preprint
- [`wrr_refs.bib`](wrr_refs.bib) — BibTeX references
- [`workflow.svg`](workflow.svg) — Vector diagram (Figure 1)
- [`reproduce/make_ring.py`](reproduce/make_ring.py) — Public axisymmetric piezo-ring mesh generator
- [`Makefile`](Makefile) — Rebuilds the PDF from source (`rsvg-convert`, `pdflatex`, `bibtex`)
- [`CITATION.cff`](CITATION.cff) — Machine-readable citation metadata

## Building the PDF from Source

Requires `pdflatex`, `bibtex`, and `rsvg-convert` (from `librsvg`):

```sh
make
```

## Citation

```bibtex
@misc{boening2026wrr,
  author       = {Boening, Jacob A.},
  title        = {Weighted Rational Reduction: Formulation and Validation},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.24915469},
  url          = {https://doi.org/10.5281/zenodo.24915469}
}
```

## License

This work is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).

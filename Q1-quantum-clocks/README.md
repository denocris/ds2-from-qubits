# Quantum Clocks, Chiral Entanglement and Gravitational Time Dilation in AdS₃

**Cristiano De Nobili** · Critiqality · [cristiano@critiqality.ai](mailto:cristiano@critiqality.ai)  
Preprint · 21 December 2026

[Read the paper](paper.pdf) · [LaTeX source](manuscript/main.tex) · [Bibliography](manuscript/refs.bib) · [Lean proofs](lean/Clocks.lean) · [Proof inventory](lean/README.md) · [Reproduce the calculations](verification/README.md)

## What can a gravitational clock distinguish?

Two quantum sources can agree on the entire joint probability distribution of energy and angular momentum, and even on the boundary stress tensor at every point. Can an orbiting clock still tell them apart? Section 8 gives an example in global AdS₃. Off-diagonal matrix elements of the source state change the phase accumulated by the clock over an orbit.

For two distinct, minimally coupled scalar fields of dimensions $2$ and $a$, the projected first-order Einstein energy shift is $G\gamma^{\mathrm E}_{nm}$ in AdS units, where

$$
\gamma^{\mathrm E}_{nm}=-8(r+1)(a+r)
\left(1-\frac{\delta_{nm}}{a+2r+1}\right),\qquad r=\min(n,m).
$$

The correction at zero spin weakens the binding. In a degenerate sector the formula gives a projected matrix element. The paper derives the result at all descendant levels in Appendix C.

| Question | Where to read |
| --- | --- |
| Which measurements remove the two contact ambiguities? | Section 6, especially Eq. (6.3) |
| What does it take to certify entanglement between the left and right sectors of one particle? | Section 7, calibration and the separable bound in Eq. (7.3) |
| Which correlations are visible at fixed boundary stress? | Section 8, Eq. (8.2) and Fig. 1 |
| How can four interval Rényi-2 responses recover the measured statistic? | Section 9, Eq. (9.3) |
| When does a clock phase measure proper time? | Section 10 and Appendix D |

A nonzero phase contrast alone does not establish entanglement. Certification requires the stated preparation, calibration and error assumptions. At finite clock dimension the phase measures an interaction. Its redshift interpretation uses the point-probe limit after the perturbative expansion. The result does not imply a general law relating time dilation to entropy density.

## Reproduction

Run the following commands from the repository root. The LaTeX, Python and Lean tasks can be run separately. Each has a separate [GitHub Actions job](.github/workflows/checks.yml).

### Build the PDF

Use a TeX Live installation with pdfLaTeX, BibTeX, latexmk and the packages listed in [main.tex](manuscript/main.tex).

~~~sh
make paper
~~~

This builds `paper.pdf` with the bundled vector figure. An equivalent build inside `manuscript/` is `latexmk -pdf -halt-on-error main.tex`. The paper has ten sections, five appendices and a shared [metadata file](manuscript/metadata.tex).

### Reproduce the calculations

Use Python 3.12. The script versions are pinned in [requirements.txt](scripts/requirements.txt).

~~~sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
make verify PYTHON=python
~~~

The [verification guide](verification/README.md) maps the eight checks to the paper. New transcripts and a fresh vector plot appear in `build/`. Use `make figure` only to replace the manuscript figure.

### Check the formal statements

Install [elan](https://github.com/leanprover/elan) and Python 3. The pinned Lean version uses only the core library.

~~~sh
(cd lean && elan toolchain install "$(cat lean-toolchain)")
make lean
~~~

The [inventory](lean/README.md) distinguishes seven algebraic statements from seven finite tests. These cover parts of the derivation. The all-level analytic proof, the gravity calculation and the physical protocol remain arguments in the paper. `make check` runs all three tasks when their dependencies are installed.

## Journal version and citation

The optional [JHEP entry point](manuscript/jhep.tex) shares the source sections and bibliography. To use it, place `jheppub.sty` and `JHEP.bst` from [SISSA](https://jhep.sissa.it/jhep/help/JHEP_TeXclass.jsp) in `manuscript/` and run `make jhep`. The journal files are external dependencies. The preprint builds independently.

For the paper, see [CITATION.cff](CITATION.cff). When referring to a calculation, also identify the exact release or commit and the relevant script or Lean theorem.

## Preparing a release

1. Review the [acknowledgments](manuscript/acknowledgments.tex), attribution and reuse terms for the manuscript, scripts and formalization. Check the paper against the calculations, especially the scope of the formal tests.
2. Run `make check` on a fresh checkout. Compare the regenerated plot with the distributed figure and inspect the Lean dependency reports. Confirm the three workflow jobs on the commit intended for release.
3. For an archived release, enable [Zenodo archiving on GitHub](https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content) once the repository is public. Publish a GitHub Release from the verified commit. Keep its PDF and sources together.
4. In the next revision, use the actual version DOI in the code citation and update [CITATION.cff](CITATION.cff). The optional citation in [metadata.tex](manuscript/metadata.tex) accepts a `clockscode` entry in the bibliography. Set the arXiv identifier only after one is assigned.
5. For a self-contained preprint source archive use `make preprint-zip`. For JHEP use `make jhep-zip` after installing the journal files above. Each archive in `build/` has one driver at the root and contains its generated bibliography. The JHEP archive expects the journal's style files on the submission system. Select `jhep.tex` as master and check the [current author instructions](https://jhep.sissa.it/jhep/help/JHEP/JHEP_author.jsp) before submitting.

# Gravitational Time Dilation as a Probe of Quantum Entanglement in AdS₃

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25668652.svg)](https://doi.org/10.5281/zenodo.25668652)

**Cristiano De Nobili** · Critiqality · [cristiano@critiqality.ai](mailto:cristiano@critiqality.ai)  
Preprint · 21 December 2026

[Read the paper](paper.pdf) · [LaTeX source](manuscript/main.tex) · [Bibliography](manuscript/refs.bib) · [Python checks](verification/README.md) · [Lean proofs](lean/Clocks.lean) · [Citation](CITATION.cff)

**Can a gravitational clock distinguish two quantum states with identical energy and angular momentum statistics?**

Yes, in the holographic model studied here. Consider two ways of preparing a single scalar particle in three-dimensional anti-de Sitter space (AdS₃). One is a coherent superposition of four modes. The other is an incoherent mixture with the same probability for each mode. Even the expectation value of the boundary stress tensor agrees at every point.

An orbiting clock can still tell them apart. In the superposition, two interference terms cancel when we look at the left or right sector alone. The clock gives those terms different weights. We can see the effect by launching the clock from opposite points on the same orbit and comparing the gravitational phases it accumulates over one revolution.

## When does the clock certify entanglement?

A nonzero phase contrast alone is insufficient. To test for entanglement between the **left and right sectors of one particle**, repeat the comparison in the opposite direction and add the two normalized contrasts, $S_D=C_L+C_R$. Within the four-mode source space, every separable state obeys a sharp bound on $|S_D|$.

Section 7 tests a **different superposition** in the same four modes. For clock branches of dimensions 20 and 21 and orbital radius $R=1/2$ in AdS units, the first-order Einstein calculation gives the following dimensionless values.

| Quantity | Value |
| --- | ---: |
| Largest separable signal | 1.29361 |
| Predicted clock signal | 1.40643 |
| Excess above the bound | **0.11282** |

Certification requires a source confined to the four modes, calibrated clock responses and a violation larger than the combined measurement, calibration and perturbative uncertainties. Section 9 reconstructs the same statistic from four boundary Rényi-2 entropy derivatives and the calibrated responses.

**Where does time dilation enter?** At finite width, the clock measures an interaction phase. We first extract the term linear in Newton’s constant $G$ and then take the point-probe limit while keeping the clock’s own gravity weak. The contrast survives and acquires a proper-time interpretation over one orbit. Whether time itself emerges from entanglement remains open.

## Gravitational binding energies

For two distinct, minimally coupled scalar fields of dimensions $2$ and $a$, the projected first-order Einstein energy shift is $G\gamma^{\mathrm E}_{nm}$ in AdS units, where

$$
\gamma^{\mathrm E}_{nm}=-8(r+1)(a+r)
\left(1-\frac{\delta_{nm}}{a+2r+1}\right),\qquad r=\min(n,m).
$$

The spin is $n-m$. At zero spin, the correction weakens the binding by a fraction $1/(a+2r+1)$. In a degenerate sector the formula gives a projected matrix element. Appendix C derives the result at all descendant levels.

## Guide to the paper

| Question | Where to read |
| --- | --- |
| How do the two preparations differ? | Section 1.2 and Fig. 1 |
| How does the spin-zero correction arise? | Eq. (1.1), Section 4, Fig. 2 and Appendix C |
| How does the clock measure a phase? | Section 5, Fig. 3 and Eq. (5.2) |
| Which combination of readings removes both contact ambiguities? | Section 6, Eq. (6.3) |
| Which readings certify entanglement? | Section 7, Eqs. (7.2)–(7.4) and Fig. 4(b) |
| What can the clock detect at fixed boundary stress? | Section 8, Eq. (8.2) and Fig. 4(a) |
| How do four boundary intervals recover the clock statistic? | Section 9, Fig. 5 and Eq. (9.3) |
| When does the phase measure a proper-time shift? | Section 10 and Appendix D |
| What do the numerical and formal checks establish? | Appendix E and the [proof inventory](lean/README.md) |

## Reproduction

From the root of `ds2-from-qubits`, enter the Q1 directory once. If you already have this directory open, skip this step.

```sh
cd Q1-quantum-clocks
```

Run the commands below from the directory containing this README and the [Makefile](Makefile). The PDF, Python and Lean checks can run independently.

### Build the PDF

Install TeX Live with pdfLaTeX, BibTeX, latexmk and the packages listed in [main.tex](manuscript/main.tex).

```sh
make paper
```

This rebuilds [paper.pdf](paper.pdf) using the bundled [vector plot](manuscript/figures/signals.pdf). The paper has 11 sections and five appendices. The preprint and journal versions share the [title and author metadata](manuscript/metadata.tex).

### Reproduce the calculations

Use Python 3.12 and the pinned [dependencies](scripts/requirements.txt).

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
make verify PYTHON=python
```

The [verification guide](verification/README.md) maps the eight checks to the paper. The runner compares seven transcripts with the [reference outputs](verification/expected/) and applies numerical tolerances to the contour calculation. It writes the results and a regenerated copy of Fig. 4 to `build/`. Run `make figure` only if you intend to replace the bundled plot.

### Check the formal statements

Install [elan](https://github.com/leanprover/elan) and Python 3. The [toolchain file](lean/lean-toolchain) pins Lean 4.24.0.

```sh
(cd lean && elan toolchain install "$(cat lean-toolchain)")
make lean
```

[Clocks.lean](lean/Clocks.lean) contains seven algebraic statements and seven bounded tests. The [checker](verification/check_lean.py) saves the axiom reports in `build/lean.txt`. The all-level proof, contour arguments and physical interpretation remain analytical arguments in the paper.

With all dependencies installed, run `make check` to build the PDF and run both verification suites. The [standalone workflow](.github/workflows/checks.yml) shows the three jobs for Q1 as a separate project.

## Citation and release

Cite the paper using the preferred citation in [CITATION.cff](CITATION.cff). For a specific calculation or proof, include the commit or release and the script or theorem name.

For a Q1 release, run `make check` on a clean checkout, compare the regenerated plot with the published figure and inspect the Lean axiom reports. Archive the complete Q1 directory from the verified commit, including the PDF, scripts, reference outputs and proofs. For a separate Zenodo record, deposit the Q1 archive independently of the other projects in `ds2-from-qubits`.

### Manuscript source archives

| Command | Output | Entry point |
| --- | --- | --- |
| `make preprint-zip` | `build/main-source.zip` | [main.tex](manuscript/main.tex) |
| `make jhep-zip` | `build/jhep-source.zip` | [jhep.tex](manuscript/jhep.tex) |

Both archives include the generated bibliography. For the optional JHEP build, place `jheppub.sty` and `JHEP.bst` from [SISSA](https://jhep.sissa.it/jhep/help/JHEP_TeXclass.jsp) in `manuscript/` and run `make jhep`. The JHEP archive expects the journal style files on the submission system.

**These ZIPs contain manuscript sources only.** Keep the full Q1 directory when updating the paper so the scripts, Lean proofs and reference outputs stay with it.

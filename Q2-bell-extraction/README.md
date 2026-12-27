# Bell Extraction and the Limits of Holographic Entropy Constraints

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25685531.svg)](https://doi.org/10.5281/zenodo.25685531)

**Cristiano De Nobili** · Critiqality, Milan · [cristiano@critiqality.ai](mailto:cristiano@critiqality.ai)  
Q2 · Manuscript of 26 December 2026 · Version 1.0.0 · Proposed tag `Q2-v1.0.0`

[Paper](paper.pdf) · [LaTeX](manuscript/main.tex) · [Sections](manuscript/body.tex) · [References](manuscript/refs.bib) · [Programs](scripts/) · [Reproduction guide](verification/README.md) · [Proof inventory](verification/PROOFS.md) · [Lean proofs](lean/README.md) · [Citation](CITATION.cff)

## What do areas tell us about entanglement?

In static holography, a minimal surface assigns an entropy to each boundary region at leading order. A single weighted network can encode these entropies as minimum cuts. Suppose two observers have access to disjoint regions, and we know the entropy of every union of regions. Can we tell whether the observers can extract an entangled pair without communicating?

Consider three laboratories with two qubits each. Put a Bell pair on each side of a triangle, or distribute two copies of a three-qubit GHZ state. In either preparation every nontrivial cut has entropy two bits. When the third laboratory is inaccessible, the other two can recover a Bell pair from the triangle. In the GHZ preparation their marginal is separable. [Figure 1](manuscript/figures/triangle.tex) illustrates the distinction.

The paper asks which network entropy vectors admit a realization with complete Bell extraction, and which network constraints such extraction forces on a given state. The order of these quantifiers matters.

## Results

A terminal is an elementary subsystem. The count $n$ includes the purifier. For a finite pure state, $m(X:Y)$ is the largest $\log_2 d$ of a rank-$d$ maximally entangled factor that local isometries on $X,Y$ can isolate in one copy. The mutual information left over is

$$
\Delta(X:Y)=I(X:Y)-2m(X:Y)\geq 0.
$$

A state is Bell-reducible when this vanishes for all disjoint nonempty regions. In the following, $\mathcal H_n$ denotes the static holographic entropy cone.

### One state for every grouping

Each rational ray of $\mathcal H_n$ has a finite pure representative. For integral capacities with even internal weighted degrees, Theorem 1 works over any prime power $q>3^{n-1}-2^n+n+3$. Doubling handles general integral capacities. Write $x$ for the network cut vector in units of $\log_2 q$ bits. For each partition $\mathcal P$, Eq. (2.1) gives

$$
|\psi\rangle \simeq_{\mathcal P}
\bigotimes_{\{A,B\}\subseteq\mathcal P}
|\Phi_q\rangle_{AB}^{\otimes I_x(A:B)/2}\otimes|\eta_{\mathcal P}\rangle .
$$

Local basis changes can isolate all these pairs at once. The residual has zero mutual information between any two blocks. The state is fixed, while the bases can depend on the partition. Operations within a block can mix its terminals.

### Where the converse fails

Complete extraction forces cone membership through five terminals. On an eight-terminal network due to Ju and Czech, the construction isolates an independent rank-4096 pair. Removing it preserves complete extraction. For the residual vector $y=x-b_{AB}$, where $b_{AB}$ is a unit edge, Eq. (4.1) gives

$$
y+\lambda b_{AB}\in\mathcal H_8\quad\Longleftrightarrow\quad\lambda\geq1
\qquad(\lambda\geq0).
$$

A second experiment keeps the **original network entropies** fixed. Two 288-qubit states agree on all 127 nontrivial cuts up to complementation and have identical local register sizes. In either state $I(E:BCFG)=24$ bits, while each of $B,C,F,G$ individually has zero mutual information with $E$. One joint marginal yields twelve qubit Bell pairs. The other is separable. Both entropy vectors lie inside the cone. The state left after subtraction above is a distinct example.

### Bounds for general finite states

Split the purifier by an isometry $O\to PQ$. For a window $W_i$ of $k$ consecutive blocks on a cycle of length $2k+1$, let $R_i$ contain the remaining cycle blocks. The split cost adds the information about the window lost by discarding $Q$ and the information about the rest retained by $P$. Minimize over isometries to get $\Lambda$, and regularize over independent copies to get $D_i$. With $\mathcal C_{2k+1}$ denoting the cyclic slack in Eq. (6.4), Eq. (6.5) gives

$$
-\mathcal C_{2k+1}\leq D_i\leq
\Lambda(O\to W_i)\leq\Delta(O:W_i).
$$

The result holds at **each** window. It includes monogamy of mutual information at $k=1$. Theorem 3 bounds the same violation by the purification gap. Using successive prefixes instead leads to the proposed general-state inequality in Eq. (7.2). The [eight-qubit graph state in Figure 2](manuscript/figures/gates.tex) violates it by half a bit. The violation extends to all odd lengths from five. The geometric inequality for entanglement wedge cross sections is unaffected.

For five terminals, let $\delta$ be the largest positive monogamy excess, or zero when none is positive. The distance minimizes the worst absolute cut error over a single network. Theorem 5 gives sharp constants,

$$
\frac{\delta(s)}{7}\leq d_\infty(s,\mathcal H_5)\leq\frac{\delta(s)}{5}.
$$

If the three splits of $A,B,C$ toward the other two observed terminals each cost at most $\epsilon$ bits, every finite pure extension of $\rho_{ABC}$ to $ABCDO$ admits a fit within $\epsilon/5$ bits on every cut. The network may depend on the extension. These tests are sufficient. Cone membership alone does not force low costs.

## Reading and checking the paper

| Claim | Manuscript location | Computational and formal evidence |
|---|---|---|
| Common code and extraction | [Section 2](manuscript/sections/02-definitions.tex) and [Section 3](manuscript/sections/03-construction.tex), Theorem 1, Lemma 1, Corollary 1, Eqs. (2.1), (3.1)–(3.5) | [Exact encoders](scripts/network.py), [sampled networks](scripts/crosschecks/smallq.cpp), [partial transpose](scripts/crosschecks/neg.py) |
| Removal and matched states | [Section 4](manuscript/sections/04-removal.tex), [Section 5](manuscript/sections/05-matched-states.tex), Eq. (4.1), Tables 2–3, Appendices C–D | [Contraction](lean/Network.lean), [Table 2 and threshold](lean/NetworkExtra.lean), [finite checks](scripts/separation.py), [large code](scripts/crosschecks/gf4096.py), [small code](scripts/crosschecks/matched.py) |
| Cyclic and purification bounds | [Section 6](manuscript/sections/06-cyclic.tex), [Section 7](manuscript/sections/07-purification.tex), Theorems 2–3, Eqs. (6.5), (7.1) | [Entropy argument](lean/Cyclic.lean), [all windows](lean/CyclicExtra.lean), [specified splits](scripts/physical.py), [tightness identities](scripts/crosschecks/splits.py). The purification bound is analytical. |
| Prefix violation | Proposition 1, Eqs. (7.2)–(7.3), [Appendix F](manuscript/appendices/F-checks.tex) | [Amplitudes](scripts/physical.py), [enumeration](scripts/prefix.cpp), [second enumeration](scripts/crosschecks/enum.cpp) |
| Cone implications | [Section 8](manuscript/sections/08-cone.tex), Theorem 4, [Appendix A](manuscript/appendices/A-constraints.tex) | [Six-active-terminal patterns](scripts/physical.py), [stabilizer samples](scripts/crosschecks/stab.cpp) |
| Uniform approximation and extensions | [Section 9](manuscript/sections/09-distance.tex), Theorem 5, Corollary 2, Proposition 2, Eqs. (9.1)–(9.3), [Appendix B](manuscript/appendices/B-distance.tex) | [Split estimate for any block count](lean/CyclicExtra.lean), [layers](scripts/layers.py), [vertices](scripts/vertices.py), [test families](scripts/tests.py), [extensions](scripts/extensions.py) |
| Linear data criterion | [Appendix E](manuscript/appendices/E-linear-data.tex), Theorem 6 | Analytical proof. [Sample and finite checks](scripts/crosschecks/misc.py) include a star identity. |

## Physical scope and open questions

The construction makes complete extraction compatible with every rational network ray and explains why certain entropy inequalities follow from how information is shared. At eight terminals that principle ceases to be sufficient. Areas alone can leave an extensive difference in available entanglement undetermined.

The analysis concerns finite-dimensional states and static entropy data. It establishes neither typicality nor a semiclassical dual for the constructed states. Continuum regulator independence, time dependence and bulk reconstruction are outside its scope. The unrestricted converse remains open here at six and seven terminals. Proposition 4 gives a sufficient prime-by-prime rank condition. Theorem 6 concerns fixed linear functions of the entropy list on specified domains, with no measurement complexity claim. See [Discussion and conclusions](manuscript/sections/10-discussion.tex).

## Formal verification

The [Lean development](lean/README.md) proves the entropy inequality chain in Eq. (6.5) for every window of every odd cycle, given the entropy, extraction and optimization hypotheses in the formal statements. It includes a GHZ entropy table attaining the bound and the fixed-split estimate in Lemma 2 for any finite number of blocks. On the network side, Lean checks the contraction in Appendix D, computes the required minimum cuts of Table 2 and proves both directions of Eq. (4.1) in the weighted graph model. The construction and interpretation of the quantum states remain analytical.

## Reproduce from a clean checkout

Work inside `Q2-bell-extraction/`. The tested environment used CPython 3.12.16, GNU Make, GNU C++ 14.2.0 with OpenMP and pdfTeX 1.40.26 with BibTeX. On Debian or Ubuntu, install `make g++ python3-venv texlive-latex-extra texlive-pictures texlive-fonts-recommended lmodern` and use Python 3.12. The source uses standard article LaTeX with embedded TikZ figures. For the proof step, install Lean 4.24.0 directly or use the following command with Elan installed. See the [toolchain and scope](lean/README.md).

```sh
(cd lean && elan toolchain install "$(cat lean-toolchain)")  # skip for a direct installation
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
make check
```

| Target | Action |
|---|---|
| `make paper` | Run pdfLaTeX, BibTeX and two further passes, audit the build and update `paper.pdf`. |
| `make figure` | Rebuild both TikZ figures in the manuscript. |
| `make quick` | Run the seven core Python programs. |
| `make verify` | Run all computational checks and both C++ enumerations. Allow several minutes. |
| `make lean` | Compile four modules, compare the graph and certificate, and audit statements and axioms. |
| `make lean-regression` | Confirm rejection of two weakened statements in temporary copies. |
| `make check` | Rebuild the paper and run both computational and formal verification. |
| `make preprint-zip` | Write the standalone LaTeX ZIP under `build/`, including the generated bibliography. |
| `make archive` | Run the full check and create the complete project ZIP under `build/`. |
| `make clean` | Remove local build products, keeping the root PDF and reference data. |

The single [verification driver](verification/reproduce.py) also supports `python verification/reproduce.py --quick`. The [shell wrapper](verify.sh) preserves the two commands in Appendix F. The [Lean driver](verification/check_lean.py) runs independently of the numerical stack. The [inventory](verification/PROOFS.md) describes the evidence for every numbered statement.

## Citation and independent archival

Cite Cristiano De Nobili, *Bell Extraction and the Limits of Holographic Entropy Constraints*, manuscript dated 26 December 2026. Cite the computational supplement as Cristiano De Nobili, *Bell extraction verification data and code*, version 1.0.0 (2026). [CITATION.cff](CITATION.cff) records both.

For a separate Zenodo record, archive only this project using `make archive`. The release tag `Q2-v1.0.0` identifies the intended snapshot in the shared repository. Upload the Q2 archive manually, select the appropriate record type and retain the generated checksums. No public deposit or identifier is assumed. The [archiving notes](verification/README.md) explain the scope of the files and licence.

The [MIT licence](LICENSE) covers verification programs, generated check data and Lean proof texts to the extent that the author holds the rights to them. The manuscript, PDF and figures are excluded from that grant. See [proof provenance](lean/README.md) for the independent review contributions. See the [acknowledgments and data statement](manuscript/acknowledgments.tex) for the disclosure of AI assistance.

## Archived research materials

The manuscript, computational verification programs,
formal proofs and reference outputs are archived on Zenodo.

**Version:** 1.0.0  
**DOI:** https://doi.org/10.5281/zenodo.25685531

# Reproducing the verification supplement

From the [project root](../), install [pinned packages](../scripts/requirements.txt) into a Python 3.12 virtual environment. For the complete numerical run use GNU Make and GNU C++ with libstdc++ and OpenMP on Linux. Independent C++ programs use GNU headers. Set `CXX` to the path of a compatible compiler and `OMP_NUM_THREADS` to the worker count if desired. The default is four. The reference environment used CPython 3.12.16 and GCC 14.2.0. No external catalogue or network fetch is needed after setup.

```sh
# Check the unmodified distribution before rebuilding paper.pdf.
sha256sum -c SHA256SUMS
python3 verification/reproduce.py --quick
python3 verification/reproduce.py
```

The [driver](reproduce.py) is the entry point. The two calls correspond to `sh verify.sh` and `sh verify.sh --full` in Appendix F. The full command repeats the core tests and adds the separate implementations, including their SymPy dependency. Work takes place in a temporary directory. The driver expands the actual ordered LaTeX inputs in memory, then stages the two input layouts expected by the programs. This avoids a second editable manuscript and keeps the reference files untouched. Run individual programs only in the staged layout. The [packaging helper](package.py) audits the final LaTeX log and bibliography and builds both release archives.

## Core programs

| Program | Scope |
|---|---|
| [tests.py](../scripts/tests.py) | Corollary 2 and Appendix B.3. Reconstructs ten stabilizer examples, checks 90 unordered pairs on each and enumerates exact test covers. |
| [layers.py](../scripts/layers.py) | Theorem 5 and Proposition 5. Parses Tables 4–5, reconstructs all 243 labelled layers and verifies 7,776 cuts. |
| [vertices.py](../scripts/vertices.py) | Appendix B. Supplementary rational enumeration of 142,506 systems, checking 11 feasible candidates and their corrections. |
| [separation.py](../scripts/separation.py) | Sections 4 and 8, Appendices A and D. Checks the orbit 8 coefficients, computes cuts by shore enumeration and tests all 8,128 unordered contraction input pairs. |
| [network.py](../scripts/network.py) | Theorem 1 example, Sections 4–5 and Appendix C. Computes min cuts by augmenting paths. Regenerates the field and the large code, removes the pair, checks all 256 subsets and 966 tripartitions on either side of removal and repeats in binary coordinates. Also checks the smaller encoders. |
| [extensions.py](../scripts/extensions.py) | Section 9 and the reflected entropy example in Section 10. Tests finite extensions, extremal ratios and shared labels. |
| [physical.py](../scripts/physical.py) | Sections 6–7 and 9, Appendix A. Tests split identities, the graph amplitudes and edge deletion, odd-length embeddings through 2001, and 1,024 six-terminal patterns. |
| [prefix.cpp](../scripts/prefix.cpp) | Proposition 1 and Appendix F.1. Enumerates labelled graph states using the stabilizer codimension formula. |

The primary transcripts are [Python](expected/checks.txt), [through seven qubits](expected/small.txt) and [the fixed eight-qubit assignment](expected/eight.txt). The [network witness](data/network_witness.json) contains the ordered edges, check matrix and grouped rows. The [certificate data](data/certificates.json) contain the sign tables and contraction map. The [vertex file](data/vertices.json) stores rational corrections. Verification reads the latter directly. The original optional `--discover` mode of the vertex program and `--export` modes of the layer and network programs are development utilities that rewrite staged files. They are unnecessary for verification.

## Separate implementations

The additional [cross-checks](../scripts/crosschecks/) derive from the AI-assisted review programs supplied with the project. They provide distinct implementations of selected calculations. They have been adapted for this release with a common driver, failure checks and current table numbering. They provide no independent human review. See their [expected outputs](expected/crosschecks/).

| Files under `scripts/crosschecks/` | Calculation |
|---|---|
| `smallq.cpp`, `codes.cpp` | Theorem 1. Seeded searches at the smallest eligible primes for two to five terminals, random graphs and trials on the eight-terminal network. A failed trial below the field threshold has no implication for the theorem. |
| `gf4096.py`, `controls.py`, `splits_core.py` | Sections 4–5 and 9. Separate field construction, residual state, damaged checks and 600 perturbations near a GHZ state. |
| `g8.py`, `enc.py`, `matched.py` | Sections 4–5 and Appendices C–D. Shore enumeration, contraction, symbolic encoder coefficients, rank tests and matched register sizes. |
| `neg.py`, `resid.py` | Lemma 1 and Corollary 1. Amplitude-based partial transposes for 464 codes and a prime-field removal example. |
| `splits.py` | Theorem 2 and Corollary 2. Split and saturation identities, ten local searches and 180 ordered tests. |
| `dist.py` | Theorem 5 and Proposition 5. Both sign tables, sharp examples and 4,000 numerical trials. |
| `misc.py`, `stab.cpp` | Sections 6 and 9, Appendices A, B and E. Coverage, biased pairs, finite star identities, sampled networks and 1.5 million sampled stabilizer states. |
| `enum.cpp` | Appendix F.1. Second exhaustive enumeration for four through seven qubits and the fixed eight-qubit sizes using a commutation-rank formula. |

## Pass criteria and limits

- Nonzero process exits, failed assertions, missing inputs and transcript mismatches stop verification. Python optimization is disabled for the checks. The C++ programs run with assertions enabled. Counts and text are compared exactly. The decimal fields in the Python outputs use absolute tolerance `1e-8`, except for `dist.py` at `1e-7`. The comparison uses no relative tolerance. C++ output is compared exactly after newline normalization.
- The principal state-vector and linear-program examples use absolute tolerance `1e-8`. The separate distance diagnostic treats excess below `1e-9` as zero, uses `1e-7` for LP residuals and equality, and NumPy `allclose` for pattern classification (absolute `1e-8` and relative `1e-5`). Entropy calculations discard tiny spectral weights using the limits in each implementation, including `1e-14` in split tests and `1e-13` in `misc.py`. The latter uses `1e-9` in the negativity comparison. Seeded floating-point searches are diagnostics.
- The expected transcripts include deliberate failures. A duplicated row drops the check rank to 23. One-bit coefficients give rank 22. Omitting edge Ae changes the sign of the prefix comparison. Zeroing an isolated coefficient need not change cut entropies. The driver checks these outcomes.
- The exhaustive search finds no violation through seven qubits and 345,024 violations among 268,435,456 graphs at sizes (1,1,1,2,2,1). This is a statement about labelled qubit graph states with the specified assignments. It gives no lower bound for arbitrary nonstabilizer states.
- [Proof inventory](PROOFS.md) records the analytical dependencies. The numerical programs run separately from [Lean verification](../lean/README.md). Use `make lean` to compare the [axiom reports](expected/lean.txt) and the [elaborated statements](expected/statements/). The [regression tests](test_statements.py) check that adding a contradiction or assuming a conclusion is detected. Run them with `make lean-regression`.

## Rebuilding and archiving

Use `make paper` or run `pdflatex main.tex`, `bibtex main` and two more pdfLaTeX passes inside [manuscript](../manuscript/). The [bibliography style](../manuscript/q2.bst) retains the approved numbering and typography. Only the standalone submission ZIP carries the generated `main.bbl`. The normal project build regenerates it from [refs.bib](../manuscript/refs.bib). Timestamps, identifiers and font versions may change PDF bytes.

`make archive` creates a complete Q2 snapshot with its own `SHA256SUMS`. Check this manifest before rebuilding. The packaging helper selects project inputs explicitly. Extend its allowlist if adding other source types. It excludes the parent repository and all shared workflows. Preserve a deposited snapshot unchanged. For future releases update the project version, citation record, checks and proposed tag together.

For a separate Zenodo deposit use the Q2 ZIP only. The computational supplement is version 1.0.0. State the [licence scope](../README.md) explicitly in the deposit. Keep the manuscript, figures and any material outside the author's rights separate from the software grant. Add only an assigned persistent identifier to future metadata and the `checks` bibliography entry. Do not enable repository-wide archival for this purpose.

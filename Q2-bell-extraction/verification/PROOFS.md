# Proof inventory

The [paper](../paper.pdf) contains analytical arguments for the 18 numbered statements below. The [Lean inventory](../lean/README.md) separately identifies each formal argument, its explicit hypotheses and gaps to a physical theorem. No numbered statement is claimed to be formalized end to end from a model of quantum mechanics. Run `make lean` for the kernel checks and `make verify` for the separate computational checks. Both run under `make check`.

The statements use the assumptions in the manuscript. Among the external inputs are the graph characterization of the static cone, the low-dimensional facets, stabilizer normal forms and the integral free multiflow theorem. The programs do not verify those inputs. The [bibliography](../manuscript/refs.bib) identifies the cited sources.

| Statement | Location | Analytical content and computational scope |
|---|---|---|
| Theorem 1 | [Section 2](../manuscript/sections/02-definitions.tex), [Section 3](../manuscript/sections/03-construction.tex) | Simultaneous construction by rank conditions and common specialization. Exact example and sampled networks do not prove existence on all networks. |
| Lemma 1 | Section 3 | Code splitting and partial transpose. Sampled amplitudes test Eq. (3.2). |
| Corollary 1 | Section 3 | Removal preserves the splitting for the constructed states. Two example implementations test the residual. |
| Theorem 2 | [Section 6](../manuscript/sections/06-cyclic.tex) | Cyclic bound, regularization and sharpness. Lean proves the conditional chain at every window, the fixed-split equality criterion and saturation for a GHZ entropy table. The quantum interpretation, the full optimization domain and the limit argument remain analytical. Finite tests cover specific splits and saturation identities. |
| Theorem 3 | [Section 7](../manuscript/sections/07-purification.tex) | Purification and tensor-power bounds. Analytical. No numerical minimization over all purifications. |
| Proposition 1 | Section 7, [Appendix F](../manuscript/appendices/F-checks.tex) | Prefix violation and its extension by spacing. Explicit amplitudes, finite lengths and a restricted exhaustive size check. |
| Theorem 4 | [Section 8](../manuscript/sections/08-cone.tex) | Cone inclusions and converse through five terminals. Analytical, using known facets. |
| Theorem 5 | [Section 9](../manuscript/sections/09-distance.tex), [Appendix B](../manuscript/appendices/B-distance.tex) | Sharp distance bound. Exact finite sign certificates and numerical linear programs supplement the continuous argument. |
| Lemma 2 | Section 9 | Lean proves Eq. (9.2) for any number of blocks, given the two stated strong-subadditivity conditions. There are also numerical tests on specified inputs. |
| Corollary 2 | Section 9, Appendix B | Three tests and the predetermined-test lower bound. Exact coverage and counterexample checks. No claim for adaptive protocols. |
| Proposition 2 | Section 9 | Pure extensions of a two-terminal marginal. Numerical endpoint examples. |
| Proposition 3 | [Appendix A](../manuscript/appendices/A-constraints.tex) | Orbit 8 bound. Coefficient identity and sampled graph states. |
| Proposition 4 | Appendix A | Prime-by-prime rank criterion. Only the six-active-terminal pattern calculation is exhaustively tested. The algebra and general reduction are analytical. |
| Proposition 5 | Appendix B | Refined bound and equality cases. Exact layers and numerical samples. |
| Proposition 6 | [Appendix C](../manuscript/appendices/C-codes.tex) | Smaller encoders. Finite subset ranks, rational elimination and characteristic controls. |
| Corollary 3 | Appendix C | Conditional statement for extreme rays. Analytical, with no extremality assumption on the example in Section 4. |
| Theorem 6 | [Appendix E](../manuscript/appendices/E-linear-data.tex) | Linear data criterion. The robust code and exact arbitrary-pure-state domains differ. The full rank conclusion starts at eight terminals. Analytical. |
| Lemma 3 | Appendix E | Stars on a monogamy face. A finite star identity is checked for four through seven terminals. The spanning argument is analytical. |

[Appendix D](../manuscript/appendices/D-contraction.tex) also supplies an exact finite contraction certificate for Eq. (D.1). Two implementations check the metric inequalities. Lean checks the certificate, proves the cut argument and the expansion, and computes the required minima on the graph of Table 2. [NetworkExtra](../lean/NetworkExtra.lean) proves both directions of Eq. (4.1) for this graph with a signed AB shift. The quantum code and state remain separate. See the [program map and tolerances](README.md).

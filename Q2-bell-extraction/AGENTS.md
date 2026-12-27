# Q2 | Bell Extraction and the Limits of Holographic Entropy Constraints

**Version 1.0.0** · [Verification archive](https://doi.org/10.5281/zenodo.25685531)

**Read the [paper](paper.pdf) as a question about information.** Suppose we know the entropy of every union of terminals. Can two laboratories tell how much entanglement they can isolate by local isometries on one copy? The states are finite-dimensional. Count the purifier as a terminal. The network models static entropy data. It does not supply a semiclassical dual.

## Three places to start

1. **A fixed entropy vector need not fix the answer.** In [§5, Table 3](manuscript/sections/05-matched-states.tex), two states agree on all 127 nontrivial cuts up to complement and have the same local register sizes. For E versus BCFG, one gives twelve qubit Bell pairs and the other a separable marginal. Check the partition and inaccessible registers first. See [the finite comparison](scripts/crosschecks/matched.py).
2. **Existence and necessity differ.** [Theorem 1](manuscript/sections/02-definitions.tex) constructs one state under graph and field hypotheses. See [the proof](manuscript/sections/03-construction.tex) and [§8](manuscript/sections/08-cone.tex) for the rational-ray consequence. The state is fixed across groupings. The local bases may change. Complete extraction forces cone membership through five terminals and fails to do so at eight. [Section 4](manuscript/sections/04-removal.tex) removes a Bell factor. This is a different experiment from §5. Compare Eq. (4.1) with `threshold` in [NetworkExtra](lean/NetworkExtra.lean) and check the substitution $w=\lambda-1$ in unit weights.
3. **A quantitative bound survives.** In [§6, Eq. (6.5)](manuscript/sections/06-cyclic.tex), the extraction deficit at each window bounds cyclic violations. Compare the entropy assumptions in [the proof inventory](lean/README.md) with the paper. The formal proof assumes properties of entropy tables. The quantum justification is a separate step.

## Reproduce

Read [setup](README.md), [programs](verification/README.md) and [coverage by result](verification/PROOFS.md). Use the Q2 folder in a disposable copy. Before rebuilding, run `shasum -a 256 -c SHA256SUMS` on macOS or `sha256sum -c SHA256SUMS` on Linux. Investigate any mismatch.

- `make quick` runs seven core Python checks. Expect `PASS: core Python checks only.` It omits the independent implementations.
- `make verify` adds independent programs and both C++ enumerations.
- `make lean-regression` checks the pinned Lean proofs, statement baselines, axiom reports and two deliberately altered statements. Both alterations should be rejected.
- `make check` also rebuilds the PDF. Save the original first.

Report the snapshot, section, commands actually run and remaining uncertainty. For citation see [CITATION.cff](CITATION.cff). Keep the archived version intact.

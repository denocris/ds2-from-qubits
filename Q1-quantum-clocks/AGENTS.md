# Q1 | Gravitational Time Dilation as a Probe of Quantum Entanglement in AdS₃

**Version 1.0.0** · `Q1-v1.0.0` · [Preprint and supporting files](https://doi.org/10.5281/zenodo.25668652)

**Start with [Fig. 1 and §1 of the paper](paper.pdf).** Can an orbiting quantum clock distinguish two preparations of a single particle with identical joint energy and angular momentum probabilities? Even the boundary stress tensor has the same expectation value everywhere. What information survives in the relative phase accumulated over one orbit?

Read the [project README](README.md) for setup. Follow the input lines in [body.tex](manuscript/body.tex) to the [sections](manuscript/sections/) and [appendices](manuscript/appendices/). Use equation numbers rather than PDF pages. [main.tex](manuscript/main.tex) assembles the preprint.

## Three places to start

1. **What does the clock detect?** Compare the endpoints of Eq. (8.1). In Fig. 1 the coherences connecting 00 to 10 and 01 to 11 cancel when tracing out the right sector. The orbital reading weights them differently. Trace the gains in Eq. (7.2) through Eq. (8.2) to Fig. 4(a). As a quick check, setting either $g_0=g_1$ or $\lambda=0$ must erase the contrast. A nonzero contrast alone does not certify entanglement.

2. **When does the reading certify entanglement?** Follow the linear phase protocol in §5 and the gain calibration in §7. The partition is between left- and right-moving modes of one particle. Check the four-state support assumption and allow for calibration and perturbative errors before applying the sharp separable bound (7.3). The example in Eq. (7.4) and Fig. 4(b) uses a different state from §8. For the boundary reconstruction, use Fig. 5 and Eqs. (9.2)–(9.3). Four interval Rényi-2 derivatives recover the statistic with calibrated gains. The equal von Neumann entropy responses in §8 concern first variations about the vacuum.

3. **When does phase measure proper time?** Start with the projected Einstein binding shift (1.1), derived in §§2–4 and Appendices A–C. In a degenerate sector it is a projected expectation value. Follow the spin-zero correction into $g_0$ in §7. In §10 extract the coefficient of $G$ at fixed $D$ before shrinking the packet, with $1 \ll D$ and $GD \ll 1$ for the probe interpretation. Check the central lapse in Appendix D. In this point-probe limit for Einstein gravity $g_0$ vanishes while $g_1-g_0$ tends to one. The fixed-stress contrast survives. This does not establish a universal relation between entropy density and time dilation.

## Reproduce

Identify the tag or commit and inspect the untouched snapshot first. Run commands from `Q1-quantum-clocks/` in a disposable copy. See the [Makefile](Makefile) and Appendix E, especially Table 2.

- `make verify` runs [reproduce.py](verification/reproduce.py). Trace the [scripts](scripts/) to the [reference outputs](verification/expected/). Separate exact checks over finite ranges from numerical contour tests and the all-level argument in Appendix C.
- `make lean` runs [check_lean.py](verification/check_lean.py). Compare the [proof inventory](lean/README.md) with [Clocks.lean](lean/Clocks.lean). Appendix E lists seven algebraic statements and seven bounded tests. The contour arguments, all-level derivation and physical protocol remain outside the formalization.
- `make paper` rebuilds and replaces `paper.pdf`. `make check` combines the paper build, Python checks and Lean checks.

Report the snapshot, section or equation, commands actually run and remaining uncertainty. Use [CITATION.cff](CITATION.cff) for citation. Follow the [repository guide](../AGENTS.md) for research revisions and preserve the archived release.

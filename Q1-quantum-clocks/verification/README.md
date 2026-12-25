# Reproducing the calculations

[Paper](../paper.pdf) · [Environment and commands](../README.md#reproduction) · [Runner](reproduce.py) · [Reference outputs](expected/) · [Formal statements](../lean/README.md)

`make verify` runs each program in a separate Python process with assertions enabled. The reference environment is Python 3.12.16 with the packages in [requirements.txt](../scripts/requirements.txt). The runner compares seven transcripts to their stored text. For contour quadrature it checks the script's residual thresholds because floating-point errors depend on the platform. New outputs go in `build/`. No paper source is modified.

| Program | Part of the paper | What is tested |
| --- | --- | --- |
| [identities.py](../scripts/identities.py) | Sections 3, 4, 7, 9 and Appendices A, D | Symbolic substitutions, amplitude conventions and subtractions, gauge and contact algebra, witness spectrum, replica derivatives and lowest-family overlap. |
| [checks.py](../scripts/checks.py) | Sections 4–6 and Appendix E, Table 1 | Inversion of polynomial moments gives 1,690 projected Einstein entries and 3,380 contact entries. Also compares 270 radial integrals and 224 weighted phase sums. |
| [projection.py](../scripts/projection.py) | Eqs. (B.3), (C.3), (D.4) | Compares 20,970 individual Barnes factors after the lemma, the contact directions and 495 trajectory subtractions. |
| [clock.py](../scripts/clock.py) | Sections 7–8 and Appendix E | Compares 2,220 entries with Mellin extraction, using both columns, three contact choices, $k=0,\ldots,160$ for $a=20,21$ and $k=0,\ldots,11$ for $a=2,3,4,5$. Also evaluates the root bracket and tails. |
| [certify.py](../scripts/certify.py) | Sections 7–8 and Appendix E | Rational interval bounds on the gains and leading witness gap at $\xi=-1,0,1$. The argument by concavity in Section 8 extends the endpoint result to the stated family. |
| [radial_extension.py](../scripts/radial_extension.py) | Appendix D.2 | Compares 3,136 entries for 64 ordered dimension pairs through level 6. Eq. (D.6) remains conjectural when both dimensions exceed two and the radial level is positive. |
| [bounded.py](../scripts/bounded.py) | [Seven finite Lean statements](../lean/README.md#bounded-statements) | Replays the finite identities in rational arithmetic, including 2,660 individual block cancellations. |
| [contours.py](../scripts/contours.py) | Eqs. (A.3), (2.3) and Appendix E | Numerical comparison of representations, crossing, refinement and displaced contours. The two regression thresholds are $10^{-7}$. The observed residuals are in [contours.txt](expected/contours.txt). These are empirical checks without a uniform integration error bound. |
| [figure.py](../scripts/figure.py) | Section 8, Fig. 1 | Generates a vector PDF using 320 terms. At $R=0$ the normalized signal is a limit. The left panel shows the negative graph-state contrast. The signed phase has a further factor $-2\pi Gp$. |

The analytic derivation supplies the infinite-level claims. The series in Fig. 1 uses the analytic projection beyond the independently tested levels. The interval bounds concern coefficients at first order in $G$. No computation here bounds unknown higher-order corrections.

For a single calculation, run, for example, `python scripts/certify.py` from the repository root. To audit the proof file, use `make lean`. Review any change in the mathematical output before updating a stored transcript.

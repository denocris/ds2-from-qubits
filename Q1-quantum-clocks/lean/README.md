# Formal statements in Clocks.lean

[Paper](../paper.pdf) · [Lean source](Clocks.lean) · [Toolchain](lean-toolchain) · [Python replay](../scripts/bounded.py)

The file uses Lean 4.24.0 with the core library only. From the repository root with elan installed, run

~~~sh
(cd lean && elan toolchain install "$(cat lean-toolchain)")
make lean
~~~

For a direct check without the Python reporting wrapper, run `(cd lean && lean Clocks.lean)`. The file requests axiom reports for all 14 declarations. The [wrapper](../verification/check_lean.py) checks the version, runs Lean directly on the source and saves the log in `build/lean.txt`. It fails on Lean errors and dependencies on `sorryAx`. Inspect the reported dependencies along with the formal statements.

## Algebraic statements

The variables are unrestricted within the indicated domains subject to the stated hypotheses. Each name is in namespace `Clocks`.

| Theorem | Manuscript | Scope |
| --- | --- | --- |
| `eq_3_2_cleared` | Eq. (3.2) | Polynomial identity in integer $a,s,t$ after clearing denominators in the second equality. |
| `eq_3_2` | Eq. (3.2) | Second equality over the rationals for $t\ne0,1$. |
| `appA_TQ` | Appendix A | Cleared polynomial bracket for the shift of $Q$ over integer $a,t$. |
| `second_witness_core` | Section 9 | Sum of squares identity for two pairs of rational components. The Bloch-vector bound and convexity enter separately. |
| `eq_9_3` | Eq. (9.3) | Linear recombination over the rationals given the two interval expressions. |
| `stationarity` | Section 7.1 | Deduces $d(1-c^2)=(h+dc)c$ from $2dc^2+hc-d=0$ over the rationals. The paper uses $g_+,g_-$ for $h,d$. |
| `weights_D20` | Eqs. (6.2), (6.4) | Cleared polynomial in integer $t$ at $D=20$, $j=0$. |

## Bounded statements

These propositions quantify over the listed finite integer grids. Endpoints are inclusive.

| Theorem | Manuscript | Grid or inputs |
| --- | --- | --- |
| `pi_normalised` | Below Eq. (5.1) | $2\le a\le25$, $0\le k\le10$ |
| `casimir_C4` | Eq. (C.4) | $2\le a\le25$, $0\le j\le10$ |
| `examples_4_4` | Eq. (4.4) | $2\le a\le40$ at $(n,m)=(0,0),(1,1),(3,0),(5,1)$ using Eq. (1.1) |
| `sum_rule_einstein` | Eq. (6.3) | $2\le D\le20$, $0\le j\le4$ using the Einstein spectrum |
| `sum_rule_kills_low_blocks` | Section 6 | Same $D,j$, each $0\le n\le j+1$, $0\le m\le j$, on both branches $D,D+1$ |
| `weights_6_4` | Eq. (6.4) | Four weights at $D=20$, $j=0$, $0\le k\le3$ |
| `f_k0_closed` | Appendix E | $2\le D\le20$, $0\le k\le12$ for Einstein exchange |

## Interpretation and provenance

The formalization was supplied during preprint review. All definitions, theorem statements and proof bodies have been preserved. The header now describes the reduction mode accurately, and every theorem has a dependency report. The finite proofs use `decide +kernel`, which requests kernel reduction. See the [Lean reference on decision procedures](https://lean-lang.org/doc/reference/latest/Tactic-Proofs/Tactic-Reference/#decide).

The Python replay checks the finite identities independently. A passing replay says nothing about whether Lean accepted the proof terms. The code defines the spectrum as an input. Deriving it from graviton exchange, the analytic continuation and projection in Appendix C, and the operational assumptions about state preparation are outside the formalization.

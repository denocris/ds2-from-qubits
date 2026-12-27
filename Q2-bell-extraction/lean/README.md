# What Lean checks in Q2

This development covers two independent arguments in [the paper](../paper.pdf). The first starts with an entropy table. The second starts with weighted edges and the definition of a minimum cut. Neither formalization assumes the bound it sets out to prove. There is no claim of end-to-end verification of the quantum results.

## Reproduce

The pin in [lean-toolchain](lean-toolchain) is Lean 4.24.0, commit `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`. All four modules use Lean core, without Mathlib, Lake dependencies or a precompiled project. Use the official release on the path or install it through Elan. From the Q2 root with Elan available, run

```sh
(cd lean && elan toolchain install "$(cat lean-toolchain)")
make lean
```

The [driver](../verification/check_lean.py) needs Python 3.12 and its standard library. The numerical stack and TeX are unnecessary for this step. With a direct installation, skip the first command. The driver compiles the modules with warnings treated as errors in a fresh directory, using only the imports listed below.

| Module | Imports | Reviewed statements |
|---|---|---|
| [Cyclic](Cyclic.lean) | Lean core | [Definitions and theorem types](../verification/expected/statements/Cyclic.txt) |
| [Network](Network.lean) | Lean core | [Definitions and theorem types](../verification/expected/statements/Network.txt) |
| [CyclicExtra](CyclicExtra.lean) | Cyclic | [Definitions and theorem types](../verification/expected/statements/CyclicExtra.txt) |
| [NetworkExtra](NetworkExtra.lean) | Network | [Definitions and theorem types](../verification/expected/statements/NetworkExtra.txt) |

The driver compares the printed definitions, structure fields and theorem types with fixed transcripts. It also checks every named theorem's [axiom report](../verification/expected/lean.txt). The only allowed dependencies are propositional extensionality, classical choice and quotient soundness (`propext`, `Classical.choice`, `Quot.sound`). No custom axiom or native decision procedure is used. Closed finite computations use kernel reduction. A source scan checks for placeholders. The driver checks the encoded graph and contraction data against the TeX.

Axiom reports alone cannot detect an additional assumption. Run `make lean-regression` to test two changes in disposable copies. One inserts a contradiction into the entropy assumptions. The other supplies the desired estimate as a premise. Both must fail specifically at the statement comparison. The reference files are read-only inputs to the checker. A deliberate statement change requires human review of the diff and the connection with the manuscript before revising any baseline. These checks do not protect against coordinated edits to both sources and reference files.

## Entropy inequalities

[Cyclic.lean](Cyclic.lean) · [Section 6](../manuscript/sections/06-cyclic.tex) · [Section 9](../manuscript/sections/09-distance.tex)

A region is a predicate on the cycle of $2k+1$ blocks. Number from the chosen window, as in the paper. The result is parametric in $k$, including every $k\ge 1$. The argument works in a linearly ordered additive group. The two Boolean indices of $H$ specify inclusion of the registers $P$ and $Q$. For example, `H true false X` represents $S(PX)$. In the formal argument $O$ is represented by $PQ$. Identifying that register with the pre-isometry input is a physical step.

| Formal statement or group | What is proved |
|---|---|
| `W_spec`, `V_spec`, `left_sub`, `right_sub`, `last_sub`, `opposite_zero`, `opposite_V`, `opposite_W` | Cyclic indexing, nesting and complementary windows. |
| `chain`, `increments`, `monotone_bound` | Chain rule and the two-sided increment bound (6.3). |
| `total_add`, `one_step`, `sum_steps`, `channel_identity`, `sum_loss`, `slack_identity` | The telescoping sum, Eq. (6.4) in the split representation, and the exact slack decomposition. |
| `signs`, `sum_nonneg`, `sum_zero`, `endpoint_nonneg`, `channel_bound`, `split_bound`, `tight_iff` | The channel estimate in (6.6), $-\mathcal C_{2k+1}\le L_V$ and the equality condition including the endpoint term. |
| `extraction_bound`, `extracted_tight_iff`, `complete_implies_cyclic` | Deficit bound, equality condition and cyclic inequality under the specified extraction identities. |
| `scale_reflects`, `scale_neg`, `optimized` | Eq. (6.5) from the hypotheses on copies, costs, infima and the distinguished split. |
| `anchor` | The fixed-split estimate (9.2) in Lemma 2 on an odd index set, using the mutual-information expression for tripartite information and the indicated subset relations. |
| `window_shift`, `rotate_term`, `total_congr`, `total_shift`, `cyclic_rotate`, `rotate_pure`, `rot_cyclic`, `rot_pure`, `rotate_ssa`, `rot_ssa`, `rot_eq` | Relabeling preserves the cyclic sum, purity and the two entropy inequalities. |
| `split_bound_every`, `optimized_every` | Fixed-split estimate and the full order argument in (6.5) for every valid starting index of the original labels. |
| `g_nonneg`, `lost_nonneg`, `cost_nonneg`, `remote_redundant`, `extracted_tight_normalized`, `infima_nonneg`, `bad_ok` | With normalized empty entropy, the two costs are nonnegative and the remote endpoint follows. A counterexample shows that a split cost can be negative without normalization. |
| `anchor_any` | Eq. (9.2) for any finite block count, including the four external blocks in Section 9. |
| `ghz_pure`, `ghz_ssa`, `W_ne`, `V_ne`, `ghz_term`, `total_zero`, `ghz_cyclic`, `ghz_cost` | For every $k\ge1$ a GHZ entropy table has cyclic expression $-1$ and split cost $1$. |
| `scale_int`, `total_mul`, `optimized_satisfiable` | A family of scaled tables realizes the hypotheses for a singleton split family at each copy count. |

### Which inputs are assumed?

- `PureCuts` is the complementary entropy equality $S(PQX)=S(X^c)$ on the cycle. `SSA` supplies two strong-subadditivity inequalities for nested regions. The proof derives the signs of the increments from these inequalities.
- The extraction corollaries take $g(W_0)=2m$ and $g(R)=0$ as hypotheses, with $R$ the complement of the chosen window on the cycle. The exact equality statement also takes $g(W_k)=0$. To interpret $m$ as the maximum yield requires a maximal extraction. Lean does not construct that split. With $S(\varnothing)=0$, `extracted_tight_normalized` derives the latter endpoint from independence and the entropy inequalities.
- In `optimized` (index zero) and `optimized_every` (any index), index $n$ denotes $n+1$ independent copies. The split family and entropy tables are supplied. The cyclic expression scales by the copy count, and multiplying the per-copy cost by that count recovers the split cost. `IsInf` states the greatest lower bound property. The code **derives** $-\mathcal C_{2k+1}\le D_i\le\Lambda_i\le\Delta_i$ with $D_i$ represented by the joint infimum over copy counts and splits. It does not construct real infima, prove the regularized limit equals this infimum, or establish that a given family exhausts the physical isometries.
- Density operators, purification, invariance under isometries, strong subadditivity as a quantum theorem, independent-copy scaling and identifying the tables with quantum GHZ states are outside this development.

## The eight-terminal obstruction

[Network.lean](Network.lean) · [Section 4](../manuscript/sections/04-removal.tex) · [Appendix D](../manuscript/appendices/D-contraction.tex)

Terminal masks use bits 0 through 7 for A, B, C, D, E, F, G, O. The oriented expression represents a cut containing O by its complement. For instance, CO is represented by mask 123. A second integer encodes the tests applied to each vertex label. Each unit of a coefficient gives a separate tag. The 27 left tags read coordinates and the 34 right tags read threshold truth tables. For a column $j$ and threshold $h$, bit $u$ of that table is one exactly when $f_j(u)\ge h$. The Python driver compares these encodings and the vertex masks to the 128 printed words. This transcription check is separate from Lean's proof for the encoded constants.

| Formal statement or group | What is proved |
|---|---|
| `at_index`, `boundary_data`, `metric_data` | The eight terminal conditions and every single-bit step, by kernel computation on 128 labels and seven coordinates. Each of the 448 undirected cube edges occurs twice. |
| `bit_eq`, `triangle`, `flip_at`, `decompose`, `positive`, `has_col`, `contracts` | A flip of a disagreeing coordinate reduces the weighted input distance. Induction and the triangle inequality give contraction for all pairs. |
| `pack_bound`, `unpack`, `left_trace`, `right_trace` | The encoding is in range and the constructed cuts have the specified terminal traces. |
| `bill_nil`, `bill_cons`, `left_optimal`, `copies_mono`, `bill_bound`, `right_feasible`, `network_inequality` | Sum edge costs over an arbitrary finite edge list. Bound the total cost of the constructed right cuts by the total of the optimal left cuts, then use minimality. |
| `expansion`, `strengthened` | The expanded sum equals the oriented form of $\mathcal W$ in (D.1), and is nonnegative for a minimum-cut vector. |
| `ab_response`, `necessary_shift` | $\mathcal W(x+w b_{AB})=\mathcal W(x)+2w$. If $\mathcal W(x)=0$ and the shifted vector is realized by a network, then $w\ge0$. This gives the necessary sign in (4.1) on putting $w=\lambda-1$. |
| `G_explicit`, `count_append`, `count_level`, `nb_lt`, `bit_or`, `bit_top`, `mc_le`, `mc_attained`, `bit_mod` | The 36 edges, recursion for internal assignments, lower bound and attaining shore. |
| `x29`, `x46`, `x86`, `x101`, `x2`, `x25`, `x53`, `x62`, `x77`, `x97`, `x118`, `x1`, `x3`, `xCO`, `xDO`, `xGO` | Required minimum cuts and pair equalities of Table 2, by kernel computation. |
| `cost_edges`, `copies_add`, `saturated`, `threshold`, `complement` | Convert counts into weighted cut costs, prove witness saturation, both directions of (4.1) in the network model, and complement symmetry. |

The network theorem assumes nonnegative weights in a linearly ordered additive group and, for each mask, an attaining shore with the specified terminal trace and a proof of minimality against every feasible shore. The theorem quantifies over the network. The certificate is finite, while this lifting argument has no fixed limit on edge count.

The statement `threshold` uses nonnegative edge unit $u$ and a signed change $w$ in the AB direction. The graph in Table 2 with its cut counts scaled by $u$, shifted by $w b_{AB}$, is realizable exactly when $w\ge0$. Use $u=1$ and $w=\lambda-1$ for (4.1). The lower obstruction follows from `saturated` and `necessary_shift`. In the opposite direction one extra edge suffices. The construction uses a finite list of edges, with natural numbers as vertex names. The proof does not identify a continuum theory with a network or produce a quantum state. The state construction and extraction after removal depend on Theorem 1 and Corollary 1.

## Independent review

Read `optimized_every`, `anchor_any`, `strengthened` and `threshold` before their proofs. Compare the indexing, cut orientation and entropy inputs with the paper. The [full inventory](../verification/PROOFS.md) identifies the rest of the analytical results. The 118 named declarations include auxiliary lemmas.

## Provenance and licence

The two Extra modules and the statement comparison adapt material supplied in the independent AI-assisted review of 26 December 2026. The integration extends the argument to the infima at each starting window and records all named theorem dependencies. The [MIT licence](../LICENSE) applies to the programs, generated check data and Lean proof texts to the extent that the author controls the rights. It does not grant rights to the paper or to third-party material outside the author's control.

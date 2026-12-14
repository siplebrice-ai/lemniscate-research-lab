# Finite product audit and countable parallelization

**LRA-014 / LRA-016 | 2026-12-14 | Evidence:** finite-product identities independently checked internally by Applications; countable result is a coordinator deduction from elementary reductions. Not externally refereed; no originality claim.

Fix r≥2, k=r−1, α=ω^k. Let M_γ select the minimum of a nonempty positive enumeration of ordinals below γ. W maps a possibly empty enumeration A of lexicographic natural k-tuples to the discrete product stream whose N-th entry is the minimum among tuples with first coordinate ≤N, or ⊥ if none. Names are canonical discrete/product names; reductions are ordinary Weihrauch reductions. Under the specified Laurent representation [LRA-006](2026-12-14-LRA-006-window-minimum-roots.md), W describes zero-inclusive roots and M_α describes inversion.

## Independent finite-product audit

The [previous proof](2026-12-14-LRA-011-finite-parallel-roots.md) establishes for fixed n≥1:
\[
 W^{n-1}\times M_\alpha\equiv_W M_{\alpha n}<_W W^n<_W M_{\alpha n+1},\qquad {}^1(W^n)\equiv_W M_{\alpha n}.
\]
The independent Applications audit checked the following critical points. A natural sum of running minima, with α representing empty components, is strictly decreasing whenever any component changes. Although the sum is not globally injective on tuples, its final value identifies the final tuple by searching the actual finite-stage history. For a mixed product, at least one stream is promised nonempty, so after its witness the sum is strictly below αn. In the lower reduction, split the ordinal into n consecutive α-blocks, shift the first coordinate of each event by one, and insert zero in each query when an earlier block has a witness. Decode backward from the last query, which is promised nonempty, descending only when zero certifies an earlier occupied block.

For the first-order upper bound, race a witnessed event against a finite discrete output of the postprocessor on the fictional all-empty oracle. If the latter wins after reading windows with indices at most N, emit sentinel σ=α(n−1)+ω^(k−1)(N+1), and start emitting running sums only upon a witness in any accessed window (or a smaller-index window). From that point all sums are strictly below σ. The sentinel winning guarantees agreement on the finite transcript, not global emptiness. This works for multivalued output problems; the fictional postprocessor may diverge, in which case a real event must eventually win on a valid input. The strict upper bound uses the discontinuity rank of discrete M_γ, equal to γ; the strict lower bound uses the cylinder induction and idempotence of M_α. Applications reported 341,533 passing bounded assertion groups, not independently rerun for this note.

## Countable parallelization (LRA-016)

Let lim be the coordinatewise limit on sequences of Baire-space points that are eventually constant in each discrete coordinate. Write ^ for countable parallelization. Then
\[
 \widehat W\equiv_W\widehat{M_\alpha}\equiv_W\mathrm{lim}.
\]
Proof of upper bounds: for every input stream and every output window, produce at stage s the running minimum of events witnessed by s in that window, using ⊥ until the first. Each coordinate changes finitely often by well-foundedness of the lexicographic ordinal. Thus a single coordinatewise lim on the paired stream/window indices computes the entire countable collection of W answers. The same running minimum argument gives the upper bound for countably many promised-nonempty M_α inputs (use a temporary discrete sentinel before the first witness).

For the lower bound directly, LPO (whether a binary stream has a marked event) reduces to W by emitting the zero tuple exactly on marked events and reading window zero. It also reduces to M_α: emit ordinal 1 immediately and 0 if a marked event appears. This uses r≥2, so 0 and 1 lie below α. Given a coordinatewise eventually constant sequence p_s, prepare in parallel, for each pair (i,s), a marked-event stream that signals the existence of a later t>s with p_t(i)≠p_s(i). Countably many LPO answers determine, for each coordinate i, a stage with no later change. Search for such a stage and output p_s(i). This computes lim. All queries are prepared nonadaptively; output search uses original input and the countable answers.

Consequently the strict finite hierarchy does not separate the countably parallelized degrees of inversion and zero-inclusive root extraction. This is an application of the established theory of parallelization and limit computation, not a claim of a novel general principle. See Brattka and Gherardi, [Effective choice and boundedness principles in computable analysis](https://arxiv.org/abs/0905.4685), Proposition 2.5 and Theorem 2.7. The variable finite-power closure and adaptive composition hierarchy remain separate questions.

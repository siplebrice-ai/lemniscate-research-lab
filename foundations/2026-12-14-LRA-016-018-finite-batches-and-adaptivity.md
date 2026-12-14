# Finite batches, rank elevation and bounded adaptive depth

**LRA-016 / LRA-018 | 2026-12-14.** Finite batch and two-round proofs: Applications, independently reconstructed internally by the coordinator. Known-depth extension: coordinator deduction, independent review pending. All statements concern ordinary Weihrauch reducibility; no external refereeing or originality claim.

## Definitions and dependencies

Let (M_\gamma) output the least member of a promised nonempty positively enumerated subset of a computably coded ordinal \gamma. Repetitions and blanks are allowed. Use discrete ordinal codes. For fixed integer r>=2 put k=r-1 and alpha=omega^k. Let W_r map a possibly empty positive enumeration of N^k, lexicographic with first coordinate most significant, to the stream of minima in windows whose first coordinate is at most N, with bottom denoting an empty window. All output coordinates are discrete. Write F* for input-specified finite parallelization (including zero queries), F-hat for countable parallelization, and F ⋆ G for the compositional product. In particular, the number of queries in F* is given before any answer is obtained.

## Theorem 1: finite batches

W_r* ≡_W M_(omega^r).

Upper bound: on n enumerations keep running minima, initially the sentinel alpha in each component. Enumerate the natural sum of these n minima at every stage, including the initial state. In Cantor normal form its coefficient tuple is (number of empty sentinels, sums of occupied coordinates). Its value is at most alpha*n < omega^r. Every strict component update strictly decreases the sum, and no other update changes it. Thus all components stabilize and the minimum of the enumerated sums is attained. Replay the original input to the first occurrence of the returned minimum; its tuple must already be final. Each component minimum gives its complete window stream (bottom if the sentinel is retained or its first coordinate exceeds the window). This includes n=0. The sum need not be globally injective; strict decrease along this input history is sufficient.

Lower bound: enumerate a nonempty subset of omega^r=alpha*omega as pairs (j,a), where j is a natural number and a a lexicographic k-tuple. Wait for the first witness in block b. Submit b+1 W_r queries Q_i, 0<=i<=b. Each witness (j,a) emits a with its first coordinate increased by one into Q_j if j<=b; it also emits the all-zero tuple into each Q_i with j<i<=b. Replay the initial prefix. Start at b, where Q_b is nonempty. Scan its output windows to the first non-bottom answer; this is its global minimum because any later first coordinate is larger. If that answer is nonzero, undo the shift and return (i,a). If zero, some earlier block is occupied. Descend to i-1: its query is guaranteed nonempty because an earlier occupied block either equals i-1 (shifted witness) or is smaller (zero sentinel). At 0 the sentinel is impossible. This terminates, returns the minimum, and all queries were submitted nonadaptively.

Under the algebraic representation reductions in [LRA-006](2026-12-14-LRA-006-window-minimum-roots.md), an input-specified finite batch of zero-inclusive root extractions at rank r has the degree of one nonzero inversion at rank r+1. This conclusion depends on those separate Laurent reductions.

## Theorem 2: countable endpoint

W_r-hat ≡_W M_alpha-hat ≡_W lim, and W_r* <_W lim. For the upper reductions run minima in each window or each promised-nonempty enumeration and pair the countable coordinates; each coordinate stabilizes. For the lower, encode a marked-event test into W by emitting zero on a mark, or into M_alpha by initially emitting 1 and then 0 on a mark. For each coordinate i and stage s of a pointwise eventually constant sequence, ask in parallel whether a later stage differs from its stage-s value. Find a negative answer to recover the limit coordinate. Strictness: every computable input to M_(omega^r) has a computable discrete answer, whereas the computable finite-stage approximations to the halting set have a noncomputable limit. Ordinary Weihrauch reductions preserve existence of a computable answer for each computable input. This also independently checks the countable endpoint in [LRA-014](2026-12-14-LRA-014-audit-and-countable-parallelization.md).

## Theorem 3: two adaptive ordinal queries

For finite positive a,b, M_(omega^b) ⋆ M_(omega^a) ≡_W M_(omega^(a+b)).

More generally use computably coded blocks of type beta=omega^b indexed by alpha=omega^a: their lexicographic ordinal is beta*alpha. Lower: take the minimum block label x with one M_alpha call, restrict the original enumeration to that fiber, then use M_beta. Upper: for a two-call algorithm with these oracles, simulate the first enumeration, and whenever its running minimum x changes, restart the computation preparing the second query with the canonical discrete answer x and the original input. Dovetail until the next change; emit every well-formed second-query candidate y as (x,y). Provisional branches may be undefined or produce no valid witnesses; ignore malformed codes. Every provisional label is strictly above the true final label x*. The first enumeration stabilizes at x*, at which point the final second-query computation is valid and emits a nonempty enumeration. Therefore the least emitted pair is precisely (x*,y*), the two genuine answers. Replay or reconstruct the original postprocessing from the pair. The argument covers compositions reducible to the two oracle problems, not just direct oracle calls, since the canonical discrete outputs supply computable names for the oracle answers. Use the maximum characterization of the compositional product in Brattka–Pauly, Corollary 3.7.

## Candidate extension: known finite adaptive depth

By induction on d>=1, d successive M_(omega^r) calls (or d successive W_r* batches) have degree M_(omega^(rd)). Consider the disjoint union over d, with d supplied before oracle use. Its degree is M_(omega^omega).

Upper: the query ordinal omega^(rd) embeds effectively as an initial segment of omega^omega; decode the same minimum in the original notation. Lower: wait for the first ordinal witness xi<omega^omega, choose d>=1 with xi<omega^(rd), and filter the input enumeration to that initial segment. The filtered set is nonempty and has the original minimum. Apply the fixed-depth degree using that d. All choices of d occur before the adaptive computation begins. A finite but answer-dependent stopping rule with no supplied bound is a different problem and is not classified here.

As in Theorem 2, this known-depth closure is strictly below lim (discrete answers on computable inputs). Strict separation from any fixed finite depth uses the ordinal-minimum strictness theorem and should be cited from its precise source, not inferred solely from notation.

## Evidence and literature

The Applications track reported 468,582 passing bounded integer-tuple assertions for finite batch scoring, descent, window recovery, adaptive pairs and finite-stage limits; these tests were not independently rerun for this note and are not evidence for infinite-name convergence beyond the proofs. No claim that they execute a Laurent-root solver.

- Brattka and Gherardi, *Weihrauch degrees, omniscience principles and weak computability*, JSL 76 (2011), 143–176, [DOI 10.2178/jsl/1294170993](https://doi.org/10.2178/jsl/1294170993), [arXiv:0905.4679](https://arxiv.org/abs/0905.4679). This is the correct reference for that title; the previous note cites a different paper.
- Brattka and Pauly, *On the algebraic structure of Weihrauch degrees*, [DOI 10.23638/LMCS-14(4:4)2018](https://doi.org/10.23638/LMCS-14(4:4)2018).
- Dzhafarov, Solomon and Yokoyama, *On the first-order parts of problems in the Weihrauch degrees*, [DOI 10.3233/COM-230446](https://doi.org/10.3233/COM-230446).

The exact ordinal identities need comparison with established ordinal mind-change and finite-choice hierarchies; no originality claim is made.

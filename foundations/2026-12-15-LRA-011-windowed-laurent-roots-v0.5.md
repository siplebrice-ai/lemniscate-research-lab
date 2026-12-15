# Windowed positive ordinal minima and promised Laurent roots

Draft v0.5 | 2026-12-15 | LRA-006/011 (P1). Evidence: internally checked proofs, including independent cross-track audits of arithmetic realization, finite products and completion. The mixed-product, completion and representation clarifications have undergone independent internal cross-review. Supersedes v0.4, which is retained. This editorial revision does not establish external priority. No external refereeing or priority claim.

## Representation and statement

Fix integers \(r,d\ge2\). Let \(K_0=\mathbb Q\), \(K_j=K_{j-1}((t_j))\). A name for a series at each node supplies an integer lower support bound \(b\) and names for its coefficients indexed by integers \(\ge b\); rational leaves are exact. Bounds need not be sharp; the coefficients below the supplied bound are zero. No zero test or exact valuation is supplied. Finite sums and products are computable by recursive finite Laurent convolution. Unmarked comparisons use ordinary Weihrauch reducibility; sW denotes strong reducibility, with the postprocessor using only the oracle answer. Use an injective ordinal encoding c with decidable range and computable decoding. Ordinary legal names use only blank 0 and event c(a)+1; malformed symbols are outside their domain. A discrete answer name starts with the answer code.

Set \(\alpha=\omega^{r-1}\), presented by lexicographically ordered tuples in \(\mathbb N^{r-1}\), outermost exponent first. A positive enumeration allows blank stages and repeated tuples. \(M_\gamma\) selects the discrete minimum of a promised nonempty enumeration in the indicated computable ordinal order. The window operation \(W_r\) takes an enumeration of a possibly empty set \(A\) and returns a sequence of discrete symbols
\[
W_r(A)(N)=\begin{cases}
\min\{a\in A:a_0\le N\},&\text{if this set is nonempty},\\
\bot,&\text{otherwise}.
\end{cases}
\]
Use the ordinary computable product representation of the sequence of symbols.

Let \(I_r\) be nonzero inversion, \(Z_r\) inversion with zero mapped to zero, and \(R^0_{r,d}\) return any \(d\)-th root of a promised \(d\)-th power (zero included). Then
\[
 I_r\equiv_{\rm W}M_\alpha <_{\rm W} R^0_{r,d}\equiv_{\rm W}W_r
 <_{\rm W}Z_r\equiv_{\rm W}M_{\alpha+1}.
\]
Moreover \({}^{1}W_r\equiv_{\rm W} M_\alpha\), where \({}^{1}\) denotes the greatest degree below a given problem with natural-number output.

## Preliminary: inversion and leading paths

Normalize each of the \(r-1\) outer exponents by subtracting the lower bound at its node. A nonzero rational leaf witnesses occupation of an outer path; dovetail all such witnesses. The least occupied normalized path identifies the leading outer coefficients, with the remaining rank-one nonzero valuation obtainable by a finite search. Knowing this path makes inversion computable: recursively factor \(f=t_j^h a(1+U)\), where \(U\) has strictly positive outer valuation, and invert by geometric series. Each coefficient uses a finite sum. This proves \(I_r\le_{\rm W} M_\alpha\).

For the reverse, encode an enumeration by \(f=\sum_s t_r^{a_{s,0}}\cdots t_2^{a_{s,r-2}}t_1^s\), summing over nonblank stages \(s\ge0\). All supplied bounds can be zero. From \(f\ne0\) and its inverse \(g\), dovetail nonzero witnesses in pairs of outer coefficients \(f_i,g_j\) with \(i+j=0\). Such a pair exists, and any such pair must be the leading pair, since the actual leading valuations sum to zero. Their product is one. Iterate to recover the whole outer leading tuple. This also applies to a signed inverse, whose product with \(f\) is a nonzero constant. For zero-totalization the upper reduction adjoins a top element \(\alpha\); the lower reduction treats that top as a blank and determines whether \(f=0\) by reading the all-zero coefficient of \(fZ_r(f)\), which is exactly 0 or 1.

## Upper root reduction

Given a name of \(f\), enumerate its occupied normalized outer paths and call \(W_r\) once. If the supplied outer bound of \(f\) is \(b\), use \(\lceil b/d\rceil\) as the root's supplied outer bound. To compute the root coefficient at exponent \(k\), consult window \(dk-b\); a negative window or an empty window implies the coefficient is zero. Otherwise the returned least tuple is the global leading path. The remaining rank-one valuation and nonzero rational leading coefficient can be found by finite search. Recursively factor
\[
 f=t_j^h a(1+U),\qquad g=t_j^{h/d}a^{1/d}\sum_{n\ge0}{1/d\choose n}U^n.
\]
The power promise ensures divisibility of each leading valuation and existence of the rational leading root. For even \(d\), choose the positive rational leading root consistently. The geometric/binomial series is coefficientwise locally finite at each level. Nested coefficient arithmetic computes valid support bounds, and the known leading path supplies the inverses of the leading coefficients without further oracle queries. Thus the output is a legitimate name, even at zero, and \(R^0_{r,d}\le_{\rm W} W_r\).

## Root-to-window decoding without the input: a strong reduction

For fixed \(d\ge 2\), partition an input enumeration into fibers indexed by the first coordinate \(j\). In \(K_{r-1}\) let \(a_j\) encode the remaining coordinates of every event in its fiber, using distinct innermost exponents for its occurrence stage, with rational coefficient 1 and supplied bounds zero. Thus \(a_j=0\) precisely for an empty fiber; otherwise its leading outer tuple is the least tail in that fiber. With \(t=t_r\), construct
\[
 f=\sum_{j\ge 0}\left(a_j^d t^{3dj}+d a_j^{d-1}t^{3dj+1}\right).
\]
Each coefficient name is computable without a zero test. If all fibers are empty, \(f=0\); otherwise the first occupied fiber \(j\) gives leading monomial \(a_j^d t^{3dj}\), and the formal binomial series proves that \(f\) is a \(d\)-th power. For any returned root \(g\), let \(X=g_{3j},Y=g_{3j+1},Z=g_{3j+2}\). The equations at the first three exponents of \(g^d\) imply
\[
X=\epsilon a_j,\quad Y=\epsilon,\quad XZ=-(d-1)/2,\qquad \epsilon^d=1,\quad \epsilon\in\{1,-1\}.
\]
Indeed the third forcing coefficient is zero, so \(dX^{d-1}Z+\binom d2 X^{d-2}Y^2=0\). The only roots of unity in the Laurent tower are rational roots of unity: recursively the leading term must have valuation zero and root-of-unity coefficient, and a nonconstant correction would survive in the first nonzero term of its power.

To answer window \(N\), inspect the exact constant rational leaf of \(g_{3i+1}\) for \(0\le i\le N\), in order. All before the first occupied fiber vanish; its marker is \(\epsilon\ne0\). No condition is imposed on later markers. If no marker is found, return bottom. Otherwise \(X,Z\) have a nonzero constant product. At each lower rank their leading exponents sum to zero, so a dovetailed search for a pair of nonzero coefficients with complementary exponents recovers the leading pair (the supplied bounds b_X,b_Z restrict the first exponent to b_X <= i <= -b_Z); their product is again the same nonzero constant. Recurse to the rational leaves. The resulting leading outer tuple of \(X\) is the desired least tail. This decoder uses only a root name, not the original enumeration. It works for arbitrary valid loose bounds and either root sign.

Consequently \(W_r\le_{\rm sW} R^0_{r,d}\). The reverse ordinary reduction was established above. The reverse **strong** reduction is impossible: \(W_r\) has countable range (one stream per possible minimum, plus the empty stream). Fix ONE realizer choosing a canonical name for each such stream. A strong reduction must work for every realizer, in particular this one; no countability claim is made about arbitrary realizers. Any strong postprocessor then has only countably many possible output names. In contrast, the \(d\)-th powers of \(1+\sum_{i\ge1}b_it^i\), for binary sequences \(b\), are pairwise distinct by their first differing coefficient. Every root determines its input by raising it to the \(d\)-th power; therefore uncountably many distinct outputs are required. This proves \(W_r<_{\rm sW}R^0_{r,d}\), while \(W_r\equiv_{\rm W}R^0_{r,d}\).

The standard distinction between ordinary and strong reducibility is classical: Brattka and Gherardi, *Weihrauch degrees, omniscience principles and weak computability*, JSL 76 (2011), Definitions 2.1 and 2.3, [DOI](https://doi.org/10.2178/jsl/1294170993). The cardinality obstruction is elementary; the arithmetic marker construction is the particular contribution candidate.

## Finite products

Write W=W_r=W_alpha and M=M_alpha, with alpha=omega^(r-1), k=r-1. All unmarked reductions in this section are ordinary Weihrauch reductions.

### Statements

For every fixed positive integer \(n\),
\[
W^{n-1}\times M <_{\rm W} W^n <_{\rm W} W^n\times M,
\quad {}^1(W^n)\equiv_{\rm W} M_{\alpha n},
\]
where the superscript 1 means first-order part and \(\alpha n\) is ordinal multiplication. In fact the mixed product has a full discrete representative:
\[
 W^{n-1}\times M\equiv_{\rm sW} M_{\alpha n},
 \qquad M_{\alpha n}<_{\rm W}W^n<_{\rm W}M_{\alpha n+1}.
\]
Here \(W^0\) is the trivial computable problem. In particular \({}^1(W^2)>_{\rm W}({}^1W)^2\).

### Proof of strict interleaving

\(M^2\equiv M\): enumerate the componentwise sums of witnessed tuples from the two streams. The least sum is the sum of their minima, by strict monotonicity of natural sum in each argument. Search for a witnessed pair realizing it to recover the two minima. If \(W\le M\), the query on blank input must emit some \(a<\alpha\) in finite time. Restrict to that input cylinder; the oracle can be replaced by \(M_{a+1}\). On this cylinder a nonempty enumeration can be appended after the fixed blank prefix, and its minimum found by scanning the W output. Contradiction: the discontinuity level of discrete \(M_\gamma\) is \(\gamma\). Indeed its \(\xi\)-th derivative consists precisely of names whose minimum is at least \(\xi\), because a witness to \(\xi\) makes the answer locally constant there, whereas an appended \(\xi\) changes any larger minimum. The derivative sets are already relatively closed, so taking relative closure at successor stages does not change them. Levels are monotone under continuous reductions with canonical discrete answers by induction using continuity of the pre- and postprocessors.

Suppose inductively \(W^n\le W^{n-1}\times M\). On inputs \((p,\emptyset,\ldots,\emptyset)\), if any output W query emits a tuple, fix a finite cylinder witnessing this, choose a computable first input compatible with it, and append arbitrary enumerations to the remaining blank prefixes. The occupied W query is computable from one M query (its global minimum reconstructs its entire stream). Combine that query with the original M by idempotence, contradicting \(W^{n-1}\not\le W^{n-2}\times M\). If no output W query emits on this slice, all W answers are computable blank streams, yielding \(W\le M\), also impossible. For \(W^n\times M\not\le W^n\), take the slice with all n W inputs blank and arbitrary valid M input. If an output W query emits, fix a computable valid M input in its witnessing cylinder and vary the n blank streams, obtaining the already refuted \(W^n\le W^{n-1}\times M\). Otherwise the reduction computes M without an oracle. The forward inequalities follow from \(M\le W\) and fixed dummy inputs.

### First-order and mixed-product classifications

For a nonempty enumeration below \(\alpha n\), split its events into n blocks \(A_i\), \(0\le i<n\), each with ordinals below \(\alpha\). Prepare n queries \(Q_i\) in parallel: shift each event in \(A_i\) up by one in its first tuple coordinate; emit the zero tuple if any strictly earlier block has an event. Start at the last query, which is necessarily nonempty. Find its minimum by scanning its windows. If zero, descend to the preceding flag-augmented query (necessarily nonempty, even if its underlying block is empty); otherwise undo the shift and return the minimum in that ordinal block. At block zero no earlier flag is possible. This proves \(M_{\alpha n}\le W^n\), and the last query can be answered with M instead of W, proving \(M_{\alpha n}\le_{\rm sW} W^{n-1}\times M\), since the decoder uses only the answers.

For the strong converse, use running minima or sentinel alpha. Write e for the number of sentinels and B for their n-bit positional mask. For each coordinate of the occupied k-tuples (using zero for empty positions), interleave binary digits in fixed positions into an integer c_j. Replace the final c_j by 2^n c_j+B. Encode as ordinal alpha*e plus the tuple of these integers. Decode the mask modulo 2^n from the final coordinate, check its population equals e and 0 <= e < n, divide out 2^n, and deinterleave the remaining bits. Recover the labeled occupied minima and sentinel positions. The completed variant requires additional totality guards; see the [completion companion v0.4](2026-12-15-LRA-011a-L-finite-completion-powers-v0.4.md). A strict component decrease lowers the code strictly: replacing a sentinel decreases e, and otherwise the first changed coordinate is strictly decreased under digit interleaving, with the mask unchanged. Enumerate codes once the promised M component is occupied; all are below alpha*n. The least code determines the stabilized vector without input access. This proves the strong mixed-product equivalence. For the next argument, the natural sum S of running minima (counting empty as alpha) also decreases strictly on each strict component change. Its final value permits recovery of the vector by replaying the original input to its first occurrence.

For pure W products, consider any discrete natural-output problem reduced via H,K to \(W^n\). Race observing the first event in the n query streams against computing the first discrete answer code of K on canonical product names of the fictional all-\(\bot\) oracle output. At least one terminates: if all streams are truly empty, K must return a valid discrete answer. If an event wins, use the running sums below \(\alpha n\) as above and reconstruct the outputs. If K wins, let N bound every window index it read (N=0 if none). Emit to \(M_{\alpha n}\) the sentinel
\[
\sigma=\alpha(n-1)+\omega^{k-1}(N+1)<\alpha n.
\]
Only if an event in any query has first coordinate at most N, including events already observed before the race decision, start enumerating running sums S and continue thereafter, retaining all observed events. Every such sum is strictly below \(\sigma\): at most n-1 components are still \(\alpha\), and an occupied component is below \(\omega^{k-1}(N+1)\); if more components are occupied the coefficient of \(\alpha\) drops further. If the minimum is the sentinel, the actual oracle answers agree with the simulated transcript at every accessed window, so use the simulated answer. Otherwise the minimum is the stable true sum; replay the input to its first occurrence at or after sum enumeration began, recover actual streams and run K. This is an ordinary reduction using the input, not a strong first-order claim. This handles multivalued discrete problems as well, and never requires global emptiness detection. Thus \({}^1(W^n)\equiv M_{\alpha n}\).

Finally all sums, including the initial all-empty sentinel \(\alpha n\), can be enumerated below \(\alpha n+1\); the same stable-sum reconstruction proves \(W^n\le M_{\alpha n+1}\). Equality is impossible because the latter has a strictly higher discrete discontinuity level than the first-order part just calculated. Strictness at the lower endpoint follows from the interleaving and mixed-product equivalence. This locates each finite W power strictly between consecutive positive ordinal-minimum degrees, not merely between two mixed products.


## Completion and compactification

### Statement and representations
Fix k>=1 and alpha=omega^k, coded by lexicographic k-tuples of naturals, with a separate blank symbol. Inputs are streams of codes and blanks, repetitions allowed. M_alpha gives the discrete minimum of the enumerated set, promised nonempty. On possibly empty inputs define:
- K_alpha: output the one-hot binary sequence for the minimum in a computable bijection between codes and N, or all zeros if empty. This is the one-point compactification of the *discrete* set of codes, not the ordinal order topology.
- W_alpha: for each N, give the discrete minimum among tuples whose first coordinate is <=N, or a discrete bottom if none.
- TM_alpha: return the discrete minimum if nonempty, otherwise any ordinal code below alpha.
- overline(M_alpha): Brattka–Gherardi completion with padded names on both spaces. Use Baire enumeration names as inputs and discrete ordinal codes as outputs (first symbol codes the answer); delete zero padding and decrement retained symbols. If the decoded input does not belong to the original domain, any completed output is allowed. Completion padding is distinct from an ordinary blank event: padding 0 is deleted, retained symbol 1 decodes to ordinary blank 0, and retained symbols c(a)+2 decode to events c(a)+1. Validity requires an infinite retained sequence naming a legal original input, including the nonemptiness promise for M. A finite retained prefix, even one containing a legal event, is invalid; a malformed retained stream is also invalid. Define a total filter F on padded streams stage by stage: 0, 1 and malformed retained event symbols map to ordinary blank 0; c(a)+2 maps to c(a)+1. It preserves the event set on valid completed inputs but is not the definition of completion.

Then, in ordinary Weihrauch reducibility,

M_alpha < overline(M_alpha) < K_alpha <= W_alpha < TM_alpha == M_(alpha+1).

The K-to-W inequality is a strong equivalence at k=1 and strict at k>=2. The reductions M to its completion, completion to K, and K to W are strong. W < TM and TM == M_(alpha+1) are stated only for ordinary reducibility. The direct reduction W <=_sW M_(alpha+1) is strong. In particular promised zero-inclusive Laurent dth-root extraction at rank k+1 (exact rational leaves, supplied possibly loose local support bounds, d>=2) is not equivalent to either completion or continuation. The strong arithmetic separation was proved above; ordinary equivalence is not strong equivalence.

### Upper reductions
Lift input and decode the first retained answer symbol for M <=_sW overline(M). To compute the latter with K, query K on F(p), always a legal ordinary enumeration. Emit padding until a one is found, then emit a lifted discrete name of its ordinal; if none is found, emit padding forever. On valid completed inputs the unique one names the minimum. Invalid inputs permit any completed output, including a minimum of a filtered nonempty stream. For K <=_sW W, compute bit a by asking the window through the first coordinate of a: its value equals a precisely when a is the global minimum. For k=1, to compute window N from K inspect the finitely many bits corresponding to 0,...,N. W <=_sW M_(alpha+1) follows by adjoining a terminal sentinel; all windows are determined by the minimum or sentinel.

TM <=_W M_(alpha+1) is immediate with the same sentinel. Conversely, ignore a terminal sentinel in a query to M_(alpha+1); on the first ordinary event at stage s begin emitting the input tuples with s added to their last coordinate. This strictly order-preserving shift is computable and emits nothing if the ordinary enumeration is empty. From a discrete TM answer b, scan the original stream through stage b_last. If no ordinary event appeared, it must be empty (a nonempty query has correct b_last>=s); otherwise recover s and subtract it from b_last. The postprocessor uses the original input.

### Strictness
The discrete positive minimum M_gamma has iterated relative discontinuity level gamma: at derivative stage xi its names are exactly those with minimum >=xi. Witnessing minimum xi makes the answer locally constant in that set; at a larger minimum, append xi after any finite prefix. Intersections give the limit stages. The level is monotone for ordinary reductions between single-valued discrete problems, by induction using canonical discrete names of oracle answers. Thus M_gamma cannot reduce to M_delta for delta<gamma in these effective presentations.

Suppose overline(M_alpha) <= M_alpha. On the all-padding name of the extra input point, the M query must emit some a<alpha. A finite input prefix forces that event. Append a lifted arbitrary nonempty enumeration after that prefix. On the resulting valid inputs the completed output must decode to the exact minimum, while the M query can now be answered using M_(a+1) (filter out events >a). This contradicts the level calculation, since alpha is a limit.

Suppose K <= overline(M_alpha), via H and a postprocessor. On the blank input, if H names a point outside dom(M), choose the all-padding output. Computing any fixed bit a of K must halt with 0 after finitely many input and output symbols. Append a to the original input after that prefix. On the new query, a legal completed output can agree with the finite all-padding prefix, whether the query is valid or invalid. The bit remains 0, contradicting the required 1. If H(blank) instead names a point inside dom(M), its finite witness of an ordinal a persists on a cylinder about blank. On that cylinder M_(a+1) can simulate the completed oracle: apply F, retain events <=a and return the padded valid minimum. If the completed query is invalid the answer is still allowed. Restricting to appended nonempty original streams, one can recover their minimum by searching K for its one, again contradicting levels.

For k>=2 suppose W <= K. On blank, if the K query is nonempty, its witnessed ordinal a gives the same localization to M_(a+1) and contradiction. Otherwise its answer is all zeros. To compute window 0 on blank, the postprocessor inspects finitely many input symbols and a finite set F of K-bit indices. After this fixed blank prefix, append arbitrary nonempty streams in the first-coordinate-zero strip. Every such input has a nonempty window 0, so its query must have minimum in F; otherwise the inspected transcript is unchanged. If F is empty this is immediately impossible. Otherwise one M_|F| query on the enumerated events restricted to F, ordered by the ordinal codes, returns that true minimum and simulates K. The strip has order type omega^(k-1), so this would reduce M_(omega^(k-1)) to M_|F|, impossible.

Finally W < M_(alpha+1) follows from its first-order part M_alpha (proved in the finite-products note): any discrete-output reduction to W can be simulated by one M_alpha query using the race between a first event and termination on the fictional blank output, followed by the finite-window sentinel. Hence the strict level inequality for discrete minima rules out the reverse reduction.

### Additional benchmark consequences
For these interfaces, total on legal ordinary names, K and W are strongly complete: to solve their standard completions apply F, then the original operation, and lift its entire output name. Valid completed inputs preserve the enumerated set, and invalid inputs permit any completed output. Thus completion and compactification should not be conflated.

M_(alpha+1) <=_W C_N (closed choice on N, negative information): enumerate as excluded every stage invalidated by a later strict decrease of the running minimum, initially the sentinel alpha. A nonexcluded stage exists, and its recorded minimum is final. The same argument with sentinel alpha+1 gives M_(alpha+2) <=_W C_N. Strictness of discrete ordinal levels then shows M_(alpha+1) <_W C_N. Gherardi–Marcone–Pauly, Projection operators in the Weihrauch lattice, Proposition 3.2, establishes C_N <_W Sort. Hence W <_W C_N <_W Sort. These are benchmark comparisons, not independent novelty claims.


## Scope and prior art

Rank one with exact rational leaves permits finite scans for promised root coefficients. The strict hierarchy is only for rank at least two; Cauchy leaves and names supplying exact valuations are different representations. These are algebraic roots, not compositional roots of inversion.

- Pauly–Steinberg, [Comparing representations for function spaces in computable analysis](https://doi.org/10.1007/s00224-016-9745-6), Proposition 1: M_omega is LPO*.
- De Brecht, [Levels of discontinuity, limit-computability, and jump operators](https://arxiv.org/abs/1312.0697) (2013), Definition 18 and Theorems 20–21: ordinal-counter machinery. In the effective presentations used here M_gamma and j_gamma are ordinarily equivalent: select the least counter and replay its first occurrence to recover the stabilized guess; conversely use witnessed running minima and their discrete guesses. This is not a strong equivalence claim.
- Brattka–Gherardi, [Weihrauch goes Brouwerian](https://doi.org/10.1017/jsl.2020.76), Definitions 3.7 and 5.1: completion; Proposition 6.3(1), Lemma 6.14 and Corollary 6.16 establish the general product inequality, strictness examples and failure of preservation of idempotence/parallelizability. The particular ordinal finite-power formula in the companion is the scoped candidate, not general noncommutation.
- Dzhafarov–Solomon–Yokoyama, [On the first-order parts of problems in the Weihrauch degrees](https://doi.org/10.3233/COM-230446): Theorem 2.2: ordinary first-order maximum theorem. Its strong comparison concerns a specific representative, not every ordinarily equivalent representative. Soldà–Valenti, [Algebraic properties of the first-order part of a problem](https://doi.org/10.1016/j.apal.2023.103270), Proposition 4.1(3),(6): general product comparisons and strictness examples, not a direct derivation of the particular fixed window formula here.
- Gherardi–Marcone–Pauly, [Projection operators in the Weihrauch lattice](https://doi.org/10.3233/COM-180207), Propositions 3.1–3.2: negative-information closed-set minima and Sort, distinct from positive enumeration.

The candidate contribution is the exact nested Laurent realization, strong decoder and specific interface/product comparisons. Ordinary and strong reducibility, ordinal jumps and completion are established machinery. No assertion of originality or external review is made. Earlier versions and evidence are retained.


Revision provenance: [v0.4](2026-12-15-LRA-011-windowed-laurent-roots-v0.4.md) and [completion companion v0.4](2026-12-15-LRA-011a-L-finite-completion-powers-v0.4.md). This revision aligns legal-name conventions, the canonical-realizer argument, flag-augmented descent, first-order replay and prior-art scope. No new theorem or originality assertion.

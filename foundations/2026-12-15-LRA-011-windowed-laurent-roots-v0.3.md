# Windowed positive ordinal minima and promised Laurent roots

Draft v0.3 | 2026-12-15 | LRA-006/011 (P1). Evidence: internally reconstructed proofs, including independent symbolic review of the marker equations and countable-range obstruction; further adversarial review of completion and finite products remains open. Not externally refereed; originality unestablished. This version consolidates the prior root, finite-product and completion notes rather than introducing a new hierarchy.

## Representation and statement

Fix integers \(r,d\ge2\). Let \(K_0=\mathbb Q\), \(K_j=K_{j-1}((t_j))\). A name for a series at each node supplies an integer lower support bound \(b\) and names for its coefficients indexed by integers \(\ge b\); rational leaves are exact. Bounds need not be sharp; the coefficients below the supplied bound are zero. No zero test or exact valuation is supplied. Finite sums and products are computable by recursive finite Laurent convolution. All comparisons below are ordinary Weihrauch reducibility: a computable preprocessor makes one oracle query, and a computable postprocessor may also consult the original input.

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

To answer window \(N\), inspect the exact constant rational leaf of \(g_{3i+1}\) for \(0\le i\le N\), in order. All before the first occupied fiber vanish; its marker is \(\epsilon\ne0\). No condition is imposed on later markers. If no marker is found, return bottom. Otherwise \(X,Z\) have a nonzero constant product. At each lower rank their leading exponents sum to zero, so a dovetailed search for a pair of nonzero coefficients with complementary exponents recovers the leading pair; their product is again the same nonzero constant. Recurse to the rational leaves. The resulting leading outer tuple of \(X\) is the desired least tail. This decoder uses only a root name, not the original enumeration. It works for arbitrary valid loose bounds and either root sign.

Consequently \(W_r\le_{\rm sW} R^0_{r,d}\). The reverse ordinary reduction was established above. The reverse **strong** reduction is impossible: \(W_r\) has countable range (one stream per possible minimum, plus the empty stream). Fix a realizer choosing a canonical name for each such stream. Any strong postprocessor then has only countably many possible output names. In contrast, the \(d\)-th powers of \(1+\sum_{i\ge1}b_it^i\), for binary sequences \(b\), are pairwise distinct by their first differing coefficient. Every root determines its input by raising it to the \(d\)-th power; therefore uncountably many distinct outputs are required. This proves \(W_r<_{\rm sW}R^0_{r,d}\), while \(W_r\equiv_{\rm W}R^0_{r,d}\).

The standard distinction between ordinary and strong reducibility is classical: Brattka and Gherardi, *Weihrauch degrees, omniscience principles and weak computability*, JSL 76 (2011), Definition 3.4 and Proposition 3.5, [DOI](https://doi.org/10.2178/jsl/1294170993). The cardinality obstruction is elementary; the arithmetic marker construction is the particular contribution candidate.

## Discrete-output classification

The lower bound \(M_\alpha\le_{\rm W} W_r\) follows by scanning windows on a promised nonempty input. For the upper bound, let any natural-valued problem reduce to \(W_r\) by preprocessor \(H\) and postprocessor \(K\). Dovetail the search for an event in \(H(p)=A\) with the simulation of \(K\) using the canonical all-\(\bot\) stream. At least one finishes, since if \(A\) is empty the simulated oracle answer is valid.

If an event is seen first, query \(M_\alpha\) on \(A\) and reconstruct the entire actual stream. Otherwise the finished simulation accessed only finitely many windows, say through \(N\) (take \(N=0\) if none). Query \(M_\alpha\) on the enumeration of tuples with first coordinate \(\le N\) together with sentinel \((N+1,0,\dots,0)\). A genuine minimum is the global minimum, so reconstruct the whole stream. If the sentinel wins, the canonical actual stream agrees on every queried coordinate with the simulated answer, and the simulated natural output is valid. This is one computably prepared query, even for a multivalued natural-output problem. Therefore \({}^{1}W_r\equiv_{\rm W}M_\alpha\).

## Strictness

\(W_r\le_{\rm W}M_{\alpha+1}\) by adjoining a top element. For a discrete positive minimum on an ordinal \(\gamma\), the iterated relative discontinuity sets are exactly the names whose minimum is at least the iteration ordinal: within that set, witnessing its least allowed element makes the output locally constant, whereas any larger minimum can be changed by appending the least allowed element after any finite prefix. Thus the discontinuity level is \(\gamma\). These levels are monotone under continuous reductions between single-valued discrete problems (induct on the derivatives, using continuity of the preprocessor and postprocessor).

If \(W_r\le_{\rm W}M_\alpha\), the all-blank input must lead to an emitted query element \(a<\alpha\) on a finite cylinder. Restricting the input to that cylinder restricts the oracle minimum to \([0,a]\). But appending arbitrary nonempty enumerations after the fixed blank prefix recovers \(M_\alpha\), implying \(M_\alpha\le_{\rm W}M_{a+1}\), impossible by the derivative levels since \(\alpha\) is a limit. The reverse strictness \(M_{\alpha+1}\not\le_{\rm W}W_r\) follows from the discrete-output classification and the same levels.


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
 W^{n-1}\times M\equiv_{\rm W} M_{\alpha n},
 \qquad M_{\alpha n}<_{\rm W}W^n<_{\rm W}M_{\alpha n+1}.
\]
Here \(W^0\) is the trivial computable problem. In particular \({}^1(W^2)>_{\rm W}({}^1W)^2\).

### Proof of strict interleaving

\(M^2\equiv M\): enumerate the componentwise sums of witnessed tuples from the two streams. The least sum is the sum of their minima, by strict monotonicity of natural sum in each argument. Search for a witnessed pair realizing it to recover the two minima. If \(W\le M\), the query on blank input must emit some \(a<\alpha\) in finite time. Restrict to that input cylinder; the oracle can be replaced by \(M_{a+1}\). On this cylinder a nonempty enumeration can be appended after the fixed blank prefix, and its minimum found by scanning the W output. Contradiction: the discontinuity level of discrete \(M_\gamma\) is \(\gamma\). Indeed its \(\xi\)-th derivative consists precisely of names whose minimum is at least \(\xi\), because a witness to \(\xi\) makes the answer locally constant there, whereas an appended \(\xi\) changes any larger minimum. These levels are monotone under continuous reductions with discrete canonical answers.

Suppose inductively \(W^n\le W^{n-1}\times M\). On inputs \((p,\emptyset,\ldots,\emptyset)\), if any output W query emits a tuple, fix a finite cylinder witnessing this, choose a computable first input compatible with it, and append arbitrary enumerations to the remaining blank prefixes. The occupied W query is computable from one M query (its global minimum reconstructs its entire stream). Combine that query with the original M by idempotence, contradicting \(W^{n-1}\not\le W^{n-2}\times M\). If no output W query emits on this slice, all W answers are computable blank streams, yielding \(W\le M\), also impossible. For \(W^n\times M\not\le W^n\), take the slice with all n W inputs blank and arbitrary valid M input. If an output W query emits, fix a computable valid M input in its witnessing cylinder and vary the n blank streams, obtaining the already refuted \(W^n\le W^{n-1}\times M\). Otherwise the reduction computes M without an oracle. The forward inequalities follow from \(M\le W\) and fixed dummy inputs.

### First-order and mixed-product classifications

For a nonempty enumeration below \(\alpha n\), split its events into n blocks \(A_i\), \(0\le i<n\), each with ordinals below \(\alpha\). Prepare n queries \(Q_i\) in parallel: shift each event in \(A_i\) up by one in its first tuple coordinate; emit the zero tuple if any strictly earlier block has an event. Start at the last query, which is necessarily nonempty. Find its minimum by scanning its windows. If zero, descend to the preceding query (necessarily nonempty); otherwise undo the shift and return the minimum in that ordinal block. At block zero no earlier flag is possible. This proves \(M_{\alpha n}\le W^n\), and the last query can be answered with M instead of W, proving \(M_{\alpha n}\le W^{n-1}\times M\).

For the converse mixed product, let \(m_i(s)\) be each stream's running minimum at stage s, with sentinel \(\alpha\) for unoccupied streams. Their natural sum \(S(s)=\bigoplus_i m_i(s)\) decreases strictly whenever a component decreases, and stabilizes at the sum of the true minima/sentinels. At least one stream is promised nonempty in the mixed product. After its first event all sums are below \(\alpha n\). Enumerate these sums to \(M_{\alpha n}\), find a stage attaining the returned minimum, and recover the complete tuple of stabilized minima/sentinels from that stage. These determine every W output and the M output. Thus the full mixed product, not only its first-order part, is equivalent to \(M_{\alpha n}\).

For pure W products, consider any discrete natural-output problem reduced via H,K to \(W^n\). Race observing the first event in the n query streams against computing K on the fictional all-\(\bot\) oracle output. At least one terminates: if all streams are truly empty, K must return a valid discrete answer. If an event wins, use the running sums below \(\alpha n\) as above and reconstruct the outputs. If K wins, let N bound every window index it read (N=0 if none). Emit to \(M_{\alpha n}\) the sentinel
\[
\sigma=\alpha(n-1)+\omega^{k-1}(N+1)<\alpha n.
\]
Only if an event in any query has first coordinate at most N, start enumerating running sums S and continue thereafter. Every such sum is strictly below \(\sigma\): at most n-1 components are still \(\alpha\), and an occupied component is below \(\omega^{k-1}(N+1)\); if more components are occupied the coefficient of \(\alpha\) drops further. If the minimum is the sentinel, the actual oracle answers agree with the simulated transcript at every accessed window, so use the simulated answer. Otherwise the minimum is the stable true sum; recover actual streams and run K. This handles multivalued discrete problems as well, and never requires global emptiness detection. Thus \({}^1(W^n)\equiv M_{\alpha n}\).

Finally all sums, including the initial all-empty sentinel \(\alpha n\), can be enumerated below \(\alpha n+1\); the same stable-sum reconstruction proves \(W^n\le M_{\alpha n+1}\). Equality is impossible because the latter has a strictly higher discrete discontinuity level than the first-order part just calculated. Strictness at the lower endpoint follows from the interleaving and mixed-product equivalence. This locates each finite W power strictly between consecutive positive ordinal-minimum degrees, not merely between two mixed products.


## Completion and compactification

### Statement and representations
Fix k>=1 and alpha=omega^k, coded by lexicographic k-tuples of naturals, with a separate blank symbol. Inputs are streams of codes and blanks, repetitions allowed. M_alpha gives the discrete minimum of the enumerated set, promised nonempty. On possibly empty inputs define:
- K_alpha: output the one-hot binary sequence for the minimum in a computable bijection between codes and N, or all zeros if empty. This is the one-point compactification of the *discrete* set of codes, not the ordinal order topology.
- W_alpha: for each N, give the discrete minimum among tuples whose first coordinate is <=N, or a discrete bottom if none.
- TM_alpha: return the discrete minimum if nonempty, otherwise any ordinal code below alpha.
- overline(M_alpha): Brattka–Gherardi completion with padded names on both spaces. Use Baire enumeration names as inputs and discrete ordinal codes as outputs (first symbol codes the answer); delete zero padding and decrement retained symbols. If the decoded input does not belong to the original domain, any completed output is allowed. Completion padding is distinct from an ordinary blank event.

Then, in ordinary Weihrauch reducibility,

M_alpha < overline(M_alpha) < K_alpha <= W_alpha < TM_alpha == M_(alpha+1).

The K-to-W inequality is a strong equivalence at k=1 and strict at k>=2. Each displayed forward reduction before TM is strong. In particular promised zero-inclusive Laurent dth-root extraction at rank k+1 (exact rational leaves, supplied possibly loose local support bounds, d>=2) is not equivalent to either completion or continuation. The strong arithmetic separation was proved above; ordinary equivalence is not strong equivalence.

### Upper reductions
Lift input and decode the first retained answer symbol for M <=_sW overline(M). To compute the latter with K, filter input padding into blanks, decoding retained events; if the decoded name is valid and nonempty, K supplies its unique one. Emit padding until finding that one, then lift its code to a valid discrete name. If invalid or empty, any completed output is admissible. For K <=_sW W, compute bit a by asking the window through the first coordinate of a: its value equals a precisely when a is the global minimum. For k=1, to compute window N from K inspect the finitely many bits corresponding to 0,...,N. W <=_sW M_(alpha+1) follows by adjoining a terminal sentinel; all windows are determined by the minimum or sentinel.

TM <=_W M_(alpha+1) is immediate with the same sentinel. Conversely, ignore a terminal sentinel in a query to M_(alpha+1); on the first ordinary event at stage s begin emitting the input tuples with s added to their last coordinate. This strictly order-preserving shift is computable and emits nothing if the ordinary enumeration is empty. From a discrete TM answer b, scan the original stream through stage b_last. If no ordinary event appeared, it must be empty (a nonempty query has correct b_last>=s); otherwise recover s and subtract it from b_last. The postprocessor uses the original input.

### Strictness
The discrete positive minimum M_gamma has iterated relative discontinuity level gamma: at derivative stage xi its names are exactly those with minimum >=xi. Witnessing minimum xi makes the answer locally constant in that set; at a larger minimum, append xi after any finite prefix. Intersections give the limit stages. The level is monotone for ordinary reductions between single-valued discrete problems, by induction using canonical discrete names of oracle answers. Thus M_gamma cannot reduce to M_delta for delta<gamma in these effective presentations.

Suppose overline(M_alpha) <= M_alpha. On the all-padding name of the extra input point, the M query must emit some a<alpha. A finite input prefix forces that event. Append a lifted arbitrary nonempty enumeration after that prefix. On the resulting valid inputs the completed output must decode to the exact minimum, while the M query can now be answered using M_(a+1) (filter out events >a). This contradicts the level calculation, since alpha is a limit.

Suppose K <= overline(M_alpha), via H and a postprocessor. On the blank input, if H names a point outside dom(M), choose the all-padding output. Computing any fixed bit a of K must halt with 0 after finitely many input and output symbols. Append a to the original input after that prefix. On the new query, a legal completed output can agree with the finite all-padding prefix, whether the query is valid or invalid. The bit remains 0, contradicting the required 1. If H(blank) instead names a point inside dom(M), its finite witness of an ordinal a persists on a cylinder about blank. On that cylinder M_(a+1) can simulate the completed oracle: enumerate retained events <=a and return the padded valid minimum. If the completed query is invalid the answer is still allowed. Restricting to appended nonempty original streams, one can recover their minimum by searching K for its one, again contradicting levels.

For k>=2 suppose W <= K. On blank, if the K query is nonempty, its witnessed ordinal a gives the same localization to M_(a+1) and contradiction. Otherwise its answer is all zeros. To compute window 0 on blank, the postprocessor inspects finitely many input symbols and a finite set F of K-bit indices. After this fixed blank prefix, append arbitrary nonempty streams in the first-coordinate-zero strip. Every such input has a nonempty window 0, so its query must have minimum in F; otherwise the inspected transcript is unchanged. If F is empty this is immediately impossible. Otherwise one M_|F| query on the enumerated events restricted to F, ordered by the ordinal codes, returns that true minimum and simulates K. The strip has order type omega^(k-1), so this would reduce M_(omega^(k-1)) to M_|F|, impossible.

Finally W < M_(alpha+1) follows from its first-order part M_alpha (proved in the finite-products note): any discrete-output reduction to W can be simulated by one M_alpha query using the race between a first event and termination on the fictional blank output, followed by the finite-window sentinel. Hence the strict level inequality for discrete minima rules out the reverse reduction.

### Additional benchmark consequences
For these chosen total Baire enumeration interfaces K and W are strongly complete: to solve their standard completions, turn padding into blank events and decode retained events, then apply the original operation and lift its output name. Valid completed inputs preserve the enumerated set, and invalid inputs permit any completed output. Thus completion and compactification should not be conflated.

M_(alpha+1) <=_W C_N (closed choice on N, negative information): enumerate as excluded every stage invalidated by a later strict decrease of the running minimum, initially the sentinel alpha. A nonexcluded stage exists, and its recorded minimum is final. Conversely C_N <=_W Sort by marking each strict increase of the running least nonexcluded candidate as a zero in a binary stream, reading the finite count of zeros from the sorted output, and replaying that many changes. Sort is not reducible to C_R by Gherardi–Marcone–Pauly, Projection operators in the Weihrauch lattice, Prop. 3.5; C_N <= C_R by the closed discrete embedding. Therefore W <_W Sort. These are benchmark comparisons, not independent novelty claims.


## Scope and prior work

Rank one behaves differently: exact rational coefficients permit a root coefficient to be computed by inspecting finitely many input coefficients through exponent \(dk\). The stated strict hierarchy is only for rank at least two. A different representation, for example one supplying exact valuations, can change the degrees. These are algebraic roots of field elements, not compositional roots of inversion.

Relevant established background: Dzhafarov, Solomon and Yokoyama, *On the first-order parts of problems in the Weihrauch degrees*, Computability 13 (2024), 363–375, [DOI](https://doi.org/10.3233/COM-230446); Pauly and Steinberg, *Comparing representations for function spaces in computable analysis*, Theory of Computing Systems 62 (2018), 557–582, [DOI](https://doi.org/10.1007/s00224-016-9745-6), Proposition 1 (positive natural minimum is \(\mathrm{LPO}^*\)). The above note makes no identification with negatively presented closed-set minimum or Sort. Further specialist literature comparison and external review remain necessary.

## Prior art and limits
Brattka and Gherardi, Weihrauch goes Brouwerian, JSL 85 (2020), 1614–1653, [author text](https://arxiv.org/html/1809.00380), Definitions 3.7 and 5.1, Lemma 5.2 and Corollary 5.3 (completion). Dzhafarov, Solomon and Yokoyama, [On the first-order parts of problems in the Weihrauch degrees](https://doi.org/10.3233/COM-230446). Gherardi, Marcone and Pauly, [Projection operators in the Weihrauch lattice](https://cronfa.swan.ac.uk/Record/cronfa52223), Prop. 3.5. Pauly and Steinberg, [Comparing representations for function spaces in computable analysis](https://doi.org/10.1007/s00224-016-9745-6). Ordinal-counter jumps are de Brecht's established machinery; the retained candidate is the precise distinction among output interfaces and the Laurent arithmetic realization. No numerical test proves the nonreductions. No claim of priority, external review, or novel definition of completion.
Matthew de Brecht, [Levels of discontinuity, limit-computability, and jump operators](https://arxiv.org/abs/1312.0697), 2013 preprint, supplies the established ordinal-counter jump hierarchy. Running minimum and replay of the stage attaining the final counter give the ordinary equivalence with positive ordinal minima. This is prior art, not a novelty claim. See [ordinal-jump comparison](2026-12-14-LRA-011-ordinal-jumps-and-streaming-gap.md). The algebraic realization uses exact rational leaves and discrete supplied support bounds; no extension to Cauchy rational leaves or rank one is implied.

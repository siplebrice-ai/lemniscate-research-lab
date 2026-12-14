# Zero-inclusive roots in nested Laurent fields: a window-minimum degree

**Research note LRA-006 | 2026-12-14 | Evidence: internally independently reconstructed proof, not externally refereed.** The two root reductions originated in the Applications track and were reconstructed in Foundations. The discrete-output reduction was proposed by the coordinator and independently reconstructed in Foundations. No originality or priority claim is made.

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

## Lower root reduction: an encoding that exposes a finite deadline

Given an enumeration of tuples \((j,a_{r-2},\dots,a_1)\), put \(t=t_r,\ u=t_{r-1}\). Let \(a_j\in K_{r-1}\) be the sum of
\(t_{r-1}^{a_{r-2}}\cdots t_2^{a_1}t_1^s\)
over stages \(s\) listing a tuple whose first coordinate is \(j\) (for \(r=2\) the product is just \(t_1^s\)). Let \(w_j=u^{s_j}\) if the first such stage is \(s_j\), and \(0\) otherwise. Both names are computable with bounds zero: a coefficient of \(w_j\) at stage exponent \(s\) requires only the first \(s+1\) input symbols. Set
\[
 F=\sum_{j\ge0}\big[(a_jw_j^2)^d t^{dj}+w_j t^{dj+1}\big].
\]
There are no exponent overlaps. If the enumeration is empty, \(F=0\); otherwise the first occupied index \(j\) gives leading exponent \(dj\) and leading coefficient a \(d\)-th power. Formal binomial expansion shows \(F\) is in the promised domain.

Given any root \(G\) of \(F\), at the first occupied index \(j\),
\[
 G_j=\epsilon a_j w_j^2,\qquad dG_j^{d-1}G_{j+1}=w_j,
\]
where \(\epsilon=1\) for odd \(d\) and \(\epsilon=\pm1\) otherwise. Consequently
\[
 v_u(G_{j+1})=-(d-1)v_u(a_j)-(2d-3)s_j.
\]
Since \(v_u(a_j)\ge0\), any supplied lower bound \(B_j\) of the coefficient \(G_{j+1}\) gives the deadline \(s_j\le\lfloor-B_j/(2d-3)\rfloor\), conditional on \(j\) being first. If an outer bound already certifies the coefficient is zero, use \(B_j=0\); the first occupied index never has a zero \(G_{j+1}\).

To compute window \(N\), check \(j=0,\dots,N\) in order, reading the enumeration only through each finite deadline (including stage zero; a negative deadline means no stages). By induction after rejecting earlier indices, absence of an event by the deadline excludes this index. The first event found therefore identifies the true first index. If none is found return \(\bot\). Otherwise the identity
\[
 dG_{j+1}G_j^{d-2}w_j=\epsilon/a_j
\]
provides a signed inverse. Use the paired leading-witness procedure above to decode the remaining outer path of \(a_j\). This yields the minimum tuple. All arguments apply to arbitrarily loose bounds and either allowed root sign. No global emptiness test is used. Hence \(W_r\le_{\rm W}R^0_{r,d}\).

## Discrete-output classification

The lower bound \(M_\alpha\le_{\rm W} W_r\) follows by scanning windows on a promised nonempty input. For the upper bound, let any natural-valued problem reduce to \(W_r\) by preprocessor \(H\) and postprocessor \(K\). Dovetail the search for an event in \(H(p)=A\) with the simulation of \(K\) using the canonical all-\(\bot\) stream. At least one finishes, since if \(A\) is empty the simulated oracle answer is valid.

If an event is seen first, query \(M_\alpha\) on \(A\) and reconstruct the entire actual stream. Otherwise the finished simulation accessed only finitely many windows, say through \(N\) (take \(N=0\) if none). Query \(M_\alpha\) on the enumeration of tuples with first coordinate \(\le N\) together with sentinel \((N+1,0,\dots,0)\). A genuine minimum is the global minimum, so reconstruct the whole stream. If the sentinel wins, the canonical actual stream agrees on every queried coordinate with the simulated answer, and the simulated natural output is valid. This is one computably prepared query, even for a multivalued natural-output problem. Therefore \({}^{1}W_r\equiv_{\rm W}M_\alpha\).

## Strictness

\(W_r\le_{\rm W}M_{\alpha+1}\) by adjoining a top element. For a discrete positive minimum on an ordinal \(\gamma\), the iterated relative discontinuity sets are exactly the names whose minimum is at least the iteration ordinal: within that set, witnessing its least allowed element makes the output locally constant, whereas any larger minimum can be changed by appending the least allowed element after any finite prefix. Thus the discontinuity level is \(\gamma\). These levels are monotone under continuous reductions between single-valued discrete problems (induct on the derivatives, using continuity of the preprocessor and postprocessor).

If \(W_r\le_{\rm W}M_\alpha\), the all-blank input must lead to an emitted query element \(a<\alpha\) on a finite cylinder. Restricting the input to that cylinder restricts the oracle minimum to \([0,a]\). But appending arbitrary nonempty enumerations after the fixed blank prefix recovers \(M_\alpha\), implying \(M_\alpha\le_{\rm W}M_{a+1}\), impossible by the derivative levels since \(\alpha\) is a limit. The reverse strictness \(M_{\alpha+1}\not\le_{\rm W}W_r\) follows from the discrete-output classification and the same levels.

## Scope and prior work

Rank one behaves differently: exact rational coefficients permit a root coefficient to be computed by inspecting finitely many input coefficients through exponent \(dk\). The stated strict hierarchy is only for rank at least two. A different representation, for example one supplying exact valuations, can change the degrees. These are algebraic roots of field elements, not compositional roots of inversion.

Relevant established background: Dzhafarov, Solomon and Yokoyama, *On the first-order parts of problems in the Weihrauch degrees*, Computability 13 (2024), 363–375, [DOI](https://doi.org/10.3233/COM-230446); Pauly and Steinberg, *Comparing representations for function spaces in computable analysis*, Theory of Computing Systems 62 (2018), 557–582, [DOI](https://doi.org/10.1007/s00224-016-9745-6), Proposition 1 (positive natural minimum is \(\mathrm{LPO}^*\)). The above note makes no identification with negatively presented closed-set minimum or Sort. Further specialist literature comparison and external review remain necessary.

# Polynomial degree bounds for Gilbert–Steiner optimal flows

2026-12-18. Issue LRA-BRANCH100, consolidating BRANCH98 and BRANCH99-LOW. Evidence: internally independently reconstructed proofs for Theorems A and B; Theorem C is a new coordinator proof candidate awaiting cross-track review. Not peer reviewed. Originality is provisional, not established.

## Setting and statements

Fix \(1/2<p<1\). A finite Euclidean flow has prescribed signed terminal divergence and cost \(\sum_e |m_e|^p\ell_e\), with nonzero flows on edges of a finite simple graph in \(\mathbb R^d\). Let \(D_p(d)\) be the supremal degree at a nonterminal vertex in any minimizing flow, over finite data; let \(D_p^{eq}(d)\) restrict to optimal stars with one source and \(n\) equal unit sinks, degree \(n+1\). Set \(\alpha=1/(2(1-p))\).

**A.** \(D_p(d)\le C_p d^{1+\alpha}\) for all \(d\ge2\), including arbitrary mixtures of incoming and outgoing flow.

**B.** \(D_p^{eq}(d)=\Theta_p(d^\alpha)\) as \(d\to\infty\); consequently \(D_p(d)\ge c_p d^\alpha\). Constants depend on \(p\).

**C (candidate).** For any equal-mass single-source optimal star with \(n\ge2\) sinks and any \(1/2<p<1\),
\[
 n/2\le (1+2\sqrt{\log n})^d.
\]
Thus \(\sup_{1/2<p<1}D_p^{eq}(d)<\infty\) for each fixed \(d\). This does not resolve the unrestricted exponent-uniform question.

## A. General upper bound

At a vertex, take any subset \(I\) of edges of one flow sign, with outward unit directions \(e_i\) and absolute masses \(m_i>0\). Split this subset off to a new vertex \(\varepsilon u\), where \(u\) is unit, and connect it to the original vertex with flow of magnitude \(\sum_I m_i\). Divergence is unchanged. Differentiating the cost from the right at zero, optimality gives
\[
\left\|\sum_I m_i^p e_i\right\|\le(\sum_I m_i)^p. \tag{1}
\]
The argument is local and works for either sign. Choose the displacement small enough to avoid existing vertices; coincident subedges can be merged using subadditivity if necessary.

Within a sign class, group masses into dyadic bins \([2^j,2^{j+1})\). For a pair with ratio \(0<t\le1\), (1) implies
\[
 \langle e_i,e_l\rangle\le [(1+t)^{2p}-1-t^{2p}]/(2t^p)\le 2t^{1-p}.
\]
Choose one representative per occupied bin, with \(M\) representatives. Bin index gap \(k\ge1\) implies \(t\le2^{-(k-1)}\). The sum of positive off-diagonal entries in each Gram row is at most \(A_p=4/(1-2^{-(1-p)})\). If \(P\) and \(Q\) are the ordered positive and absolute negative off-diagonal sums, then \(P\le A_p M\), \(Q\le M+P\) by nonnegativity of the squared norm of the sum of representatives. Since every entry has modulus at most 1, \(\operatorname{tr}G^2\le (2+2A_p)M\). Trace-rank Cauchy–Schwarz gives \(M^2\le d\operatorname{tr}G^2\), hence \(M\le(2+2A_p)d\).

In any bin \([a,2a)\) containing \(B\) vectors, choose a random direction \(u=(\pm1,\ldots,\pm1)/\sqrt d\) with independent signs. For any fixed unit vector \(e\), \(Z=\sqrt d\langle u,e\rangle\) has second moment 1 and fourth moment at most 3. Paley–Zygmund and symmetry give \(\Pr(Z\ge1/\sqrt2)\ge1/24\). Some direction therefore selects \(k\ge B/24\) vectors with projection at least \(1/\sqrt{2d}\). By (1),
\[
ka^p/\sqrt{2d}\le (2ka)^p,
\quad B\le24(2^p\sqrt{2d})^{1/(1-p)}.
\]
Multiplying the two bounds and summing sign classes yields
\[
 D_p(d)\le48(2+2A_p)d(2^p\sqrt{2d})^{1/(1-p)}.
\]
For equal masses the same projection bound applies to the entire sink set with \(2^p\) omitted; this proves the upper half of B.

## B. Matching equal-mass lower bound

Write \(r=d-1,\ N=\lfloor\gamma r^\alpha\rfloor,\ n=2N\), for sufficiently small \(\gamma>0\) depending only on \(p\). For all sufficiently large \(r\), there exist unit vectors \(v_1,\ldots,v_N\in\mathbb R^r\) such that pairwise absolute inner products are at most any prescribed fixed \(\delta>0\) and, for every nonzero \(\sigma\in\{-1,0,1\}^N\) with support size \(\ell\),
\[
 \|\sum_j\sigma_jv_j\|\le8\sqrt{\ell(1+(\ell/r)\log(2eN/\ell))}. \tag{2}
\]
Indeed sample independent vectors with independent coordinates \(\pm1/\sqrt r\). For fixed \(\sigma\), each unit-direction projection is subgaussian with tail at most \(2\exp(-rt^2/(2\ell))\) by the Rademacher moment generating function. A \(1/2\)-net of size at most \(5^r\) bounds the norm by twice the maximum absolute projection. Union bounding over at most \((2eN/\ell)^\ell\) signs and supports, the failure probability at each \(\ell\) is at most \(2\exp(-(8-\log5)r-7\ell\log(2eN/\ell))\). Sum over \(N\) polynomially many values. Pair coherence fails with probability at most \(2N^2e^{-r\delta^2/2}\). The joint failure probability tends to zero.

Set \(a=n^{p-1}\), sink directions \(e_{j,\pm}=(\pm\sqrt{1-a^2}v_j,a)\), and source direction \(-e_d\) with mass \(n\). Place all terminals at unit distance from the origin. They are distinct if \(\delta<1\); balance is exact since the sink sum equals \(n^p e_d\).

By the single-source star criterion (references below), it remains to show \(\|\sum_{i\in I}e_i\|^2\le k^{2p}\) for every subset of \(k\) sinks. For the transverse signed sum its support satisfies \(\ell\le u=\min(k,n-k)\). It suffices that its squared norm is at most
\[
 G_n(k)=\frac{k^{2p}-k^2n^{2p-2}}{1-n^{2p-2}}.
\]
The endpoints are exact. Put \(\beta=2(1-p)\), \(b=\min(1-2^{-\beta},\beta2^{-2p})>0\). For \(k\le n/2\), \(G_n(k)\ge (1-2^{-\beta})k^{2p}\). For \(k\ge n/2\), use \(1-(k/n)^\beta\ge\beta(1-k/n)\) to get \(G_n(k)\ge\beta2^{-2p}n^{2p-1}u\). Both yield \(G_n(k)\ge b u^{2p}\).

By (2) and monotonicity of the bound in \(\ell\le N\), the transverse norm is at most \(8\sqrt u+8u\sqrt{\log(2eN/u)/r}\). For \(u\ge K(p)\), the first term is at most \(\sqrt b\,u^p/2\). The ratio of the second term to \(u^p\) is bounded by
\(8\gamma^{1-p}\sup_{0<t\le1}t^{1-p}\sqrt{\log(2e/t)}\),
which is at most \(\sqrt b/2\) after choosing \(\gamma\) small enough. For the finitely many \(2\le u<K\) with \(k=u\), choose \(\delta>0\) so that \(u+u(u-1)\delta<u^{2p}\). The squared norm is at most the left side, and \(G_n(u)\to u^{2p}\). The \(k=1\) case is equality. For \(k=n-u\) with \(1\le u<K\), the preceding lower bound grows without limit, whereas the squared norm is at most \(u^2\). This covers every subset. The star criterion proves global optimality and gives degree \(2N+1=\Omega_p(d^\alpha)\).

## C. Exponent-uniform equal-mass upper bound (new candidate)

For an optimal equal-unit-sink star, balance gives \(\sum_i e_i=n^p u\) for a unit vector \(u\). Put \(\varepsilon=1-p\in(0,1/2)\). Then
\[
 n^{-1}\sum_i\|e_i-u\|^2=2(1-n^{-\varepsilon})\le2\varepsilon\log n.
\]
At least \(n/2\) sink directions belong to the closed ball centered at \(u\) of radius \(2\sqrt{\varepsilon\log n}\), by Markov's inequality. By (1) on any pair of unit sinks, \(\|e_i+e_j\|^2\le 2^{2p}\), so
\[
 \|e_i-e_j\|^2\ge4-2^{2p}=4(1-2^{-2\varepsilon})\ge4\varepsilon.
\]
The last inequality follows from concavity of \(1-2^{-2x}\) on \([0,1/2]\) and its endpoint values 0 and \(1/2\). Open balls of radius \(\sqrt\varepsilon\) around the selected directions are disjoint and contained in the ball centered at \(u\) of radius \((1+2\sqrt{\log n})\sqrt\varepsilon\). Comparing Euclidean volumes gives C. The right side grows only as a power of \(\log n\) for fixed \(d\), hence bounds \(n\) independently of \(p\). No bound for arbitrary disparate masses or multiple sources follows from this argument.

## Antecedent map and limitations

* Y. Teplitskaya, *Open problems from the Length Optimization event at MDS 2026*, 2 Nov 2026, [arXiv:2611.03403](https://arxiv.org/abs/2611.03403), Question 1.2 asks for nontrivial dimensional bounds at fixed \(p>1/2\). Its discussion gives a spherical-code approach; Theorem 1.3 states the single-source star criterion. It also records the stronger exponent-uniform question. A and B improve the dimensional bounds described there, while C addresses the stronger question only for equal-mass stars.
* D. Cherkashin, *On branching points in the Gilbert–Steiner problem*, 17 Jul 2025, [arXiv:2507.13532](https://arxiv.org/abs/2507.13532), Theorem 5 is the star criterion, Example 2 gives the existing \(d+1\) construction, §6 poses the general exponent-uniform question. The equicorrelated linear lower bound is not a contribution here.
* M. G. Volz et al., *The Gilbert arborescence problem*, Networks 61 (2013), 238–247, [DOI:10.1002/net.21475](https://doi.org/10.1002/net.21475), supplies the underlying balance and splitting criterion.
* K. J. Swanepoel, *Sets of unit vectors with small subset sums*, [arXiv:1210.0366](https://arxiv.org/abs/1210.0366), Trans. AMS 368 (2016), 7153–7188, supplies related fixed-cardinality collapsing and rank methods. A theorem allowing all subset sizes with power thresholds and arbitrary unequal masses could anticipate A or B and must be checked.
* The probability, rank and packing techniques themselves are classical. The potential contribution is the combination of these with the mass-dependent splitting condition and exact star balance, yielding polynomial growth, a sharp equal-mass exponent and an exponent-uniform equal-mass bound. Search failure is not priority evidence. An earlier equivalent bound or a flaw in the proofs would invalidate the corresponding novelty claim. External mathematical and literature review remain required. No claim of a sharp unrestricted exponent, uniqueness, or a bound uniform in both arbitrary masses and \(p\).

# Sharp dimensional growth of Gilbert–Steiner branching degree

2026-12-18. LRA-BRANCH101. Analytical proof candidate, with coordinator reconstruction of upper and lower estimates; independent adversarial review of the multilayer construction and external literature review remain outstanding. No claim of priority or peer review. This strengthens Theorem A of [BRANCH100](2026-12-18-LRA-BRANCH100-polynomial-degree-and-uniform-equal-mass.md), preserving its earlier proofs and limitations.

## Statement

Fix \(1/2<p<1\), write \(\beta=2(1-p)\), \(\alpha=1/\beta\). Let \(D_p(d)\) be the supremal degree of a nonterminal vertex in a minimizing finite Euclidean Gilbert–Steiner flow, over all finite terminal data, with cost \(\sum_e |m_e|^p\ell_e\). Then the candidate theorem is
\[
D_p(d)=\Theta_p(d^\alpha\log d),\qquad d\to\infty.
\]
The lower bound is realized by single-source stars with unequal sink masses. Equal-unit-mass single-source stars have maximum degree \(\Theta_p(d^\alpha)\) by BRANCH100 B. All constants can depend on fixed \(p\); no uniform-in-\(p\) conclusion is asserted.

## Upper bound

At a nonterminal vertex, split any subset \(I\) of incident edges of the same flow sign to a nearby new vertex, reconnecting with mass \(\sum_I m_i\), where \(m_i>0\) are absolute masses and \(e_i\) outward unit directions. The one-sided first variation gives
\[
\|\sum_I m_i^p e_i\|\le(\sum_I m_i)^p. \tag{1}
\]
This holds separately for either sign. Group one sign into occupied mass bins \(B_b=[2^b,2^{b+1})\), with \(n_b\) vectors. For any unit \(u\), separate any \(k\) projections into their two signs and use (1): their absolute sum is at most \(2^p(k_+^p+k_-^p)\le2k^p\). The \(j\)-th largest absolute projection is therefore at most \(2j^{p-1}\). Set \(w_b=n_b^{\beta-1}\), \(q_b=n_b^\beta\), \(A_b=w_b\sum_{i\in B_b}e_i e_i^T\), \(s_b=w_b\sum_{i\in B_b}e_i\). Summing squared projections yields \(\|A_b\|\le K=4/(1-\beta)\); thus \(\operatorname{tr} A_b=q_b\le Kd\), \(\operatorname{tr}A_b^2\le Kq_b\). Applying (1) in the direction of the unweighted vector sum (or the projection bound) yields \(\|s_b\|^2\le4q_b\).

For a mass ratio \(t\le1\), (1) on pairs gives
\[
e_i\cdot e_j\le[(1+t)^{2p}-1-t^{2p}]/(2t^p)\le2t^{1-p}.
\]
Consequently positive correlations between bins decay as \(C_0\rho^{|b-c|}\), with \(\rho=2^{-(1-p)}\), \(C_0=2/\rho\). Partition bins into residue classes modulo \(H=\lceil\log(2Kd)/\log(1/\rho)\rceil\). In one class put \(Q=\sum q_b\), \(A=\sum A_b\). Let \(P,N\) be the sums of positive and absolute negative cross-bin correlations, counting ordered pairs with weights \(w_bw_c\). Then
\[
P\le C_0 Q(2Kd)\rho^H/(1-\rho^H)\le2C_0 Q.
\]
Since \(0\le\|\sum s_b\|^2=\sum\|s_b\|^2+P-N\), \(N\le P+4Q\). The square of a correlation is at most its absolute value, so \(\operatorname{tr}A^2\le(K+4C_0+4)Q\). Trace-rank Cauchy–Schwarz gives \(Q\le (K+4C_0+4)d\), hence \(\sum n_b=\sum q_b^\alpha\le Q^\alpha\). Summing over \(H=O_p(\log d)\) classes and both flow signs proves the upper bound, without a mass cutoff.

## Lower bound: many mass scales in shared transverse dimensions

Put \(r=d-1\), \(\eta=\min(1/8,\alpha(2p-1)/2)\), \(L=\lfloor\eta\log_2 r\rfloor\), \(N=\lfloor\gamma r^\alpha\rfloor\), \(n=2N\), with fixed sufficiently small \(\gamma>0\). For \(0\le b<L\) set \(m_b=2^b\), \(M=2^{L-1}\). Choose unit vectors \(v_{b,j}\in\mathbb R^r\), \(1\le j\le N\), with global pairwise absolute coherence at most \(\delta=r^{-1/3}\), and in each bin all signed sums of support \(\ell\) bounded by
\[
\|\sum_j\sigma_j v_{b,j}\|\le8\sqrt{\ell+(\ell^2/r)\log(2eN/\ell)}. \tag{2}
\]
Existence for large \(r\): sample independent Rademacher vectors divided by \(\sqrt r\). A fixed unit projection of a signed sum has tail \(2\exp(-rt^2/(2\ell))\). A \(1/2\)-net of at most \(5^r\) points bounds the norm by twice the largest absolute projection. Union over at most \((2eN/\ell)^\ell\) signed supports gives failure at most \(2\exp[-(8-\log5)r-7\ell\log(2eN/\ell)]\) per bin and support size; summing over \(LN\) polynomially many choices tends to zero. Pairwise coherence fails with probability at most \(2(LN)^2\exp(-r^{1/3}/2)\). Thus both properties hold simultaneously.

Let \(T=n(2^L-1)\), \(c=(2^p-1)T^{p-1}\), \(a_b=c m_b^{1-p}\). Place \(n\) small sinks in each bin on unit rays
\[
e_{b,j,\pm}=(\pm\sqrt{1-a_b^2}v_{b,j},a_b),
\]
each of mass \(m_b\). Add a heavy sink of mass \(T\) in direction \(+e_d\), and a source of mass \(2T\) in direction \(-e_d\). All terminal positions are distinct for large \(r\). Transverse components cancel in pairs, and the weighted axial sum is \(cT+T^p=(2T)^p\), giving exact balance.

For any subset of small sinks, write \(k_b\) for the selected count in bin \(b\), \(U=\sum_b m_b k_b\), and \(V\) for the weighted transverse sum. Cancellation and monotonicity in (2) give
\[
\|V\|\le8\sum_b m_b^p\sqrt{k_b}
 +8r^{-1/2}\sum_b m_b^p k_b\sqrt{\log(2en/k_b)}.
\]
Empty terms are zero. The first sum is at most \(C_p M^{p-1/2}U^{1/2}\) by Cauchy–Schwarz and the geometric series \(\sum m_b^{2p-1}\). For the second sum put \(m_0=U/n\). Below \(m_0\), use \(k\sqrt{\log(2en/k)}\le Cn\) and sum the increasing powers \(m_b^p\). Above \(m_0\), put \(\theta=(1-p)/2\) and use \(k\sqrt{\log(2en/k)}\le C_\theta n^\theta k^{1-\theta}\), \(k_b\le U/m_b\); sum the decreasing powers \(m_b^{p-1+\theta}\). Both contributions are bounded by \(C_p n^{1-p} U^p\), even if a range is empty. Hence
\[
\|V\|\le C_p[(M/U)^{p-1/2}+(2\gamma)^{1-p}]U^p. \tag{3}
\]
Given \(\epsilon>0\), choose \(\gamma\) sufficiently small and \(K_0\) sufficiently large (depending only on \(p,\epsilon\)); then \(\|V\|\le\epsilon U^p\) for \(U\ge K_0M\). Also \(\|V\|\le U\) for all \(U\), since masses are at least one. Both bounds hold for the complementary subset of mass \(T-U\), with transverse sum \(-V\).

### Subsets not containing the heavy sink

Their squared weighted norm is \(\|V\|^2+c^2U^2\), which must be at most \(U^{2p}\). For \(U\ge K_0M\) this follows from (3) and \(cU\le(2^p-1)U^p\), choosing \(\epsilon^2\le1-(2^p-1)^2\).

For \(0<U<K_0M\), distinct small directions have dot product at most \(\delta+a_{\max}^2\), including antipodal transverse partners. Since \(T\ge nM\), \(a_{\max}^2=O_{p,\gamma}(r^{-1})\). Their weighted squared norm is bounded by \(\sum_i m_i^{2p}+(\delta+a_{\max}^2)\sum_{i\ne j}m_im_j\). For \(q=2p\), the concave tangent inequality \(1-t^{q-1}\ge(q-1)(1-t)\) on \([0,1]\) gives
\[
U^q-\sum_i m_i^q\ge(q-1)U^{q-2}\sum_{i\ne j}m_im_j.
\]
Since \((\delta+a_{\max}^2)(K_0M)^\beta\to0\), the required bound holds for large \(r\), including singleton equality.

### Subsets containing the heavy sink

Their available squared transverse budget is \(G=(T+U)^{2p}-(T^p+cU)^2\). The line \(T^p+cU\) is the chord of \(f(U)=(T+U)^p\) for \(U\in[0,T]\). As \(-f''(U)\ge\kappa_p T^{p-2}\) with \(\kappa_p=p(1-p)2^{p-2}\), strong concavity gives
\[
G\ge\kappa_p T^{2p-2}U(T-U)
\ge(\kappa_p/2)T^{2p-1}u
\ge(\kappa_p/2)u^{2p},\quad u=\min(U,T-U).
\]
For \(u\ge K_0M\) use (3) on the smaller-mass subset or complement with \(\epsilon^2\le\kappa_p/2\). For \(0<u<K_0M\), use \(\|V\|\le u\) and \(T^{2p-1}/(K_0M)\to\infty\), since \(T\ge n\), \(M\le r^\eta\), \(\eta<\alpha(2p-1)\). At \(u=0\), exact cancellation suffices. All subsets therefore satisfy the splitting inequality. The single-source star optimality criterion below proves global optimality. Degree \(nL+2=\Omega_p(d^\alpha\log d)\), completing the candidate proof.

## Antecedents and evidence limitations

- D. Cherkashin's Question 1.2 in Y. Teplitskaya, *Open problems from the Length Optimization event at MDS 2026*, 2 Nov 2026, [arXiv:2611.03403v1](https://arxiv.org/html/2611.03403v1), requests nontrivial fixed-\(p\) dimensional bounds. Its Theorem 1.3 gives the exact single-source star criterion and its discussion describes a spherical-code upper bound. The candidate above supplies matching asymptotic bounds, if valid, and distinguishes equal from unequal masses.
- M. G. Volz et al., *The Gilbert arborescence problem*, Networks 61 (2013), 238–247, [DOI:10.1002/net.21475](https://doi.org/10.1002/net.21475), supplies the classical star criterion; not claimed new.
- D. Cherkashin, *On branching points in the Gilbert–Steiner problem*, [arXiv:2507.13532](https://arxiv.org/abs/2507.13532), 17 Jul 2025, studies degree and raises the stronger dimension-only question. See BRANCH100 for earlier comparisons.
- K. J. Swanepoel, *Sets of unit vectors with small subset sums*, [arXiv:1210.0366](https://arxiv.org/abs/1210.0366), is a related collapsing/rank antecedent; the fixed-cardinality setting must be distinguished from all-subset mass-weighted bounds. Standard nets, concentration, dyadic decomposition and trace inequalities are not original.

The prospective mathematical difference is the shared effective rank budget for the upper bound and a logarithmic number of unequal-mass layers certified simultaneously for every subset for the lower bound. An earlier equivalent theorem or a flaw in these weighted estimates would defeat the novelty or correctness claim respectively. The published question and star criterion were checked in the primary HTML; the other literature comparison is not exhaustive. Independent adversarial review of (3), small-mass and near-full-subset cases, and search for equivalent weighted collapsing results are required. No claim of a uniform bound as \(p\to1\), and no finite numerical experiment is used as proof.

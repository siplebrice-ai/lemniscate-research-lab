# No exponent-uniform branching-degree bound in three dimensions

2026-12-18 | LRA-BRANCH102. Analytical proof candidate; reconstructed and checked by a second internal reasoning pass. Independent Geometry review and exhaustive antecedent comparison remain pending. No priority or peer-review claim. Companion to [BRANCH101](2026-12-18-LRA-BRANCH101-sharp-logarithmic-degree.md), whose fixed-exponent statement does not imply the result below.

## Statement and model

For the finite Euclidean Gilbert–Steiner flow problem with cost \(\sum_e |m_e|^p\ell_e\), \(0<p<1\), let \(D_p(d)\) be the supremum of nonterminal vertex degrees among global minimizing flows over finite positive source and sink data with equal total masses. Then
\[
\lim_{p\uparrow1}D_p(3)=+\infty.
\]
In fact, for each integer \(n\ge2\), for every sufficiently large \(p<1\) (depending on \(n\)), a minimizing single-source star with \(n+1\) sinks has degree \(n+2\) in \(\mathbb R^3\). Only two distinct sink masses are needed. Embedding gives the same conclusion for \(d\ge3\). This is a statement about existence, not about all minimizers.

## Star criterion

For positive sink masses \(m_i\), unit outward sink directions \(e_i\), and total mass \(M\), the classical Volz–Brazil–Ras–Swanepoel–Thomas criterion says the star is globally optimal if the source unit direction is \(-\sum_i m_i^p e_i/M^p\) and
\[
\left\|\sum_{i\in I}m_i^p e_i\right\|\le(\sum_{i\in I}m_i)^p
\]
for every subset, with equality for the full set (making the source direction unit). See Cherkashin Theorem 5 or Teplitskaya Theorem 1.3 below. The sufficiency also follows by removing cycles from a competitor, rooting its tree at the source, and telescoping the terminal linear functionals \(m_i^p e_i\cdot x\) along the paths: each edge's resulting functional has norm bounded by the cost per unit length by the subset criterion.

## Entropy configuration

Fix \(n\ge2\). Choose real \(w_1,\ldots,w_n\) separated pairwise by at least \(\ell>\sqrt{8\log n}\), and put \(W=\max|w_i|\). In the transverse plane take one point \(v_0=0\) of mass 1 and \(n\) points \(v_i=(\sqrt{R^2-w_i^2},w_i)\) of equal mass \(a>0\), with \(R>W\). All logarithms are natural.

For nonempty \(I\) normalize the masses within it to probabilities \(q_i=m_i/\sum_{j\in I}m_j\). Write \(H_I=-\sum q_i\log q_i\) and \(V_I=\sum q_i\|v_i\|^2-\|\sum q_i v_i\|^2\). We will arrange \(V_I>2H_I\) for proper nonsingleton subsets, equality for the full set and singletons.

For a light-only subset of size \(k\ge2\), \(V_I=k^{-2}\sum_{i<j}\|v_i-v_j\|^2\ge\ell^2(k-1)/(2k)>2\log n\ge2H_I\).

Set \(t=na\), \(f(s)=(1+s)\log(1+s)/s\), and \(B=2f(t)-2\log a\). Choose \(a\) small enough that \(t<1\) and \(B>2nW^2\); this is possible since \(B\to\infty\) as \(a\downarrow0\). The function \(f\) increases strictly by \(f'(s)=(s-\log(1+s))/s^2>0\).

For a subset with the heavy point and \(k\) lights in \(J\), let \(s=ka\), \(\mu_J=k^{-1}\sum_{i\in J}v_i\). Direct calculation gives
\[
V_I=\frac{s}{1+s}\left(R^2-\frac{s}{1+s}\|\mu_J\|^2\right),
\quad H_I=\log(1+s)-\frac{s}{1+s}\log a.
\]
Hence the required inequality is equivalent to
\[
R^2-\frac{s}{1+s}\|\mu_J\|^2\ge2f(s)-2\log a.
\]
For all lights, the left side lies between \(R^2/(1+t)\) and \(R^2\). Continuity in \(R\) gives a radius with \(B\le R^2\le(1+t)B\) where it equals \(B\). Both endpoints are in the domain \(R>W\). This gives exact full equality.

For any proper nonempty light subset attached to the heavy point, subtract its required right side and use full equality. Since \(\|\mu_{\rm all}\|^2\ge R^2-W^2\) by the common positive first-coordinate bound, and \(\|\mu_J\|^2\le R^2\), the resulting slack is at least
\[
\frac{(t-s)R^2}{(1+t)(1+s)}-\frac{tW^2}{1+t}+2(f(t)-f(s))>0.
\]
Indeed \((t-s)/t\ge1/n\), \(1+s<2\), and \(R^2>2nW^2\). Singleton variances and entropies vanish. This certifies all subsets, not merely pairs or a finite sample.

## Lift to exact finite-exponent stars

Fix the masses and transverse points above before taking the exponent limit. Put \(\epsilon=1-p>0\), and for a scale \(\lambda\) near 1 take unit directions
\[
e_i=(\sqrt\epsilon\,\lambda v_i,\sqrt{1-\epsilon\lambda^2\|v_i\|^2})\in\mathbb R^3.
\]
For a nonempty subset the normalized squared resultant is
\[
A_I(\epsilon,\lambda)=\|\sum_{i\in I}q_i^{1-\epsilon}e_i\|^2
=1+\epsilon(2H_I-\lambda^2V_I)+O_I(\epsilon^2).
\]
For verification: expand \(q_i^{1-\epsilon}=q_i(1-\epsilon\log q_i+O(\epsilon^2))\). The last component of the sum is \(1+\epsilon(H_I-\lambda^2\sum q_i\|v_i\|^2/2)+O_I(\epsilon^2)\); the transverse part is \(\sqrt\epsilon\lambda\sum q_iv_i+O_I(\epsilon^{3/2})\). Squaring gives the displayed expansion. The remainders are uniform for \(\lambda\) in any fixed compact interval around 1 because all masses are fixed positive and the square-root arguments stay bounded away from zero for small \(\epsilon\).

Choose \(0<\delta<1\) with \((1-\delta)^2 V_I>2H_I\) for every proper nonsingleton subset; finitely many strictly positive margins allow this. For all sufficiently small positive \(\epsilon\), these subsets have \(A_I<1\) throughout \([1-\delta,1+\delta]\). Singletons have \(A_I=1\) exactly. On the full set \(V=2H>0\), so \(A_{\rm all}-1\) is positive at \(1-\delta\) and negative at \(1+\delta\). The intermediate value theorem gives \(\lambda_\epsilon\) between them with \(A_{\rm all}=1\).

Use sinks at the unit directions \(e_i\) and a source at \(-\sum_i m_i^p e_i/M^p\), with \(M=1+na\). The source is unit by full equality. The sink directions are distinct by the distinct transverse points and positive \(\lambda_\epsilon\); they have positive last coordinates, while the source has negative last coordinate. The origin is not a terminal. All subset bounds and exact force balance follow, so the star is globally minimizing by the criterion. There are \(n+2\) incident edges. The construction works for every sufficiently small positive \(\epsilon\) for each fixed \(n\), proving the asserted limit rather than only a subsequence. No claim of a uniform threshold in \(n\) is made.

## Antecedent comparison and limitations

- D. Cherkashin, *On branching points in the Gilbert–Steiner problem*, [arXiv:2507.13532](https://arxiv.org/pdf/2507.13532), PDF dated 6 Aug 2025, Theorem 5, Example 2 and Section 6 (pp. 5, 7). The star criterion and equal-mass dimensional example are established; the dimension-only bound is explicitly raised in Section 6.
- Y. Teplitskaya, *Open problems from the Length Optimization event at MDS 2026*, 2 Nov 2026, [arXiv:2611.03403v1](https://arxiv.org/html/2611.03403v1), Section 1, reiterates the dimension-only question and gives the star criterion. The present construction would answer that question negatively.
- M. G. Volz et al., *The Gilbert arborescence problem*, Networks 61 (2013), 238–247, [doi:10.1002/net.21475](https://doi.org/10.1002/net.21475): the balancing and all-subset optimality machinery is established.
- D. Cherkashin and F. Petrov, [arXiv:2309.04202](https://arxiv.org/abs/2309.04202), 8 Sep 2023: planar branching is triple. The construction therefore uses the first possible nonplanar dimension.

The potentially new step is the strict entropy configuration for arbitrarily many points in two transverse dimensions with a single heavy mass and a common-radius arc of light points, allowing exact finite-exponent lift. Entropy identities, Taylor expansion, IVT, and the classical criterion are not claimed novel. Focused searches and the primary problem text support relevance, but do not establish priority. Falsifiers include an earlier equivalent construction, a failure of any all-subset margin or the uniform Taylor argument, or a mismatch with the finite-flow model. The proof is analytical, not based on experiments. Independent cross-track review is outstanding.

# Metric growth and singular locus of the rational pair normalizer

2026-12-16 | LRA-034-P2-N3-REG59. Evidence: independent internal mathematical review of [REG58](2026-12-16-LRA-034-P2-N3-REG58-rotation-regularity.md), with explicit bounds below; no external review or originality claim. All norms are the standard Euclidean coordinate norms.

For V=R², define h(a,b)=(||a||² b+||b||² a)/(||a||²+||b||²), taking h(0,0)=0. For n nonanchor labels define Phi_n(a,z)=(a,z-H(a)), with H(a)_ij=h(a_i,a_j) for i<j. The inverse adds H(a). The identities h(a,0)=0, h(a,a)=a, and symmetry prove naturality under anchor hits, folds and distinct-pair substitutions, respectively. All pointed maps are exhausted by these cases. Rotation equivariance follows from the invariant norm.

## Quantitative bound

Let S=||a||²+||b||² and w=||a||²/S off the joint origin. Then h=(1-w)a+wb. Direct differentiation in the product Euclidean norm gives ||grad w||=2||a||||b||/S^(3/2)<=1/sqrt(S), while ||b-a||<=sqrt(2S). Consequently the operator norm of Dh is at most sqrt((1-w)^2+w^2)+sqrt(2)<=L=1+sqrt(2). Continuity at the origin and integration along line segments yield the same global Lipschitz bound. Summing the squared estimates for H gives Lip(H)<=L sqrt(n-1), since each coordinate occurs in n-1 pairs. The triangle inequality then gives Lip(Phi_n), Lip(Phi_n^-1)<=1+L sqrt(n-1) for n>=1.

For unit e in V, compare input (a_i=e for all i,z=0) against zero. Its squared norm is n; the image under either sign of H has squared norm n+n(n-1)/2. Hence BOTH Lipschitz constants are at least sqrt((n+1)/2). Indeed they are equal because the coordinate isometry J(a,z)=(a,-z) conjugates Phi_n to its inverse. Both grow as Theta(sqrt(n)) for these fixed norms. No optimal constant is claimed, nor a lower bound for arbitrary renormings.

## Exact singular locus

A positively degree-one homogeneous map differentiable at zero equals its derivative there everywhere, by evaluating h(tx)/t as t tends to zero. The two coordinate axes have zero correction but h(a,a)=a, excluding linearity. Thus h is not differentiable at its joint origin. At any point of the object space with a_i=a_j=0, vary just these two coordinates and project to the ij output coordinate. Differentiability of Phi_n would imply differentiability of h there, a contradiction. Away from the union of these pair-zero subspaces, each correction is rational with nonvanishing denominator and is smooth locally. The same reasoning holds for the inverse. For n<=1 there are no pair corrections.

This is the singular locus of this explicit normalizer, not a classification of all possible smooth natural maps. In particular the objectwise origin is not the only singular point for n>=2. The finite-PL obstruction in REG58 is independent of these bounds. Aiello, [Piecewise Linear Equivariant Maps for Compact Groups](https://arxiv.org/abs/2608.21645), supplies the broader connected-group rigidity antecedent; the compact example and explicit estimates are narrower consequences.

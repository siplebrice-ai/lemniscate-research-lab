# Scope of the colored metric and grid-polynomial bounds
2026-12-15 | LRA-034a/035 | Companion to [P2 v0.2](../geometry/2026-12-15-LRA-034-natural-fractional-inversion-v0.2.md).
Evidence: exact counterexamples to stronger statements outside the manuscript's scope; independently reconstructed symbolic calculations. Not a refutation of the scoped manuscript, not external peer review, and no originality claim.

## Arbitrary PL normalizers do not inherit the color-split metric bound
Use two finite pointed sets of nonanchor sizes n,m. The collision-free support functor has scalar support spaces at (1,0),(0,1),(1,1) only. Coordinates are (a_i,b_j,z_ij), with pullbacks given by label substitution and zero on anchor hits. Define
S(a,b,z)=(a,b,z+median(0,a_i,b_j)).
The inverse subtracts the same term. The median is odd, positively homogeneous and PL; it vanishes if either singleton is zero. Hence S and its inverse commute with every pair of pointed maps. S is a natural PL automorphism of the collision-free functor, and in particular a normalizer from this functor to itself.

Equip the coordinates with Euclidean norms. With n,m positive, set M=max(n,m). On each full-dimensional linearity chamber the Jacobian of S is a block shear [[I,0],[A,I]], with each row of A equal to zero or selecting exactly one singleton coordinate. Thus A^T A is diagonal, with entries at most M. This bound is attained by placing all singleton coordinates in one color strictly between zero and those of the other color (choose the color repeated M times). Using an orthogonal singular-value decomposition of A, the largest squared singular value of the shear with singular value s is (2+s^2+s sqrt(s^2+4))/2. For a finite PL map the global Lipschitz constant is the maximum chamber operator norm: subdivide any segment at chamber boundaries for the upper bound, and use arbitrarily small displacements inside a maximizing chamber for the lower bound. Changing the sign of A does not change its singular values. Therefore
  Lip(S)^2 = Lip(S^-1)^2 = (M+2+sqrt(M^2+4M))/2.
If exactly one color is empty, the surviving coordinates are unchanged.

This grows unboundedly although the support degrees in both colors are one, so the achievable color-split bound in P2 is O(1). Identity achieves that bound here. The theorem is an existence result for a specially constructed color-split normalizer, not a universal Lipschitz estimate for all natural PL normalizers.

## Limits of the grid-polynomial coefficient test
For a fixed common active color set with all support degrees one or two, after dividing by the product of positive grid sizes the cost difference is multiaffine in t_i=(n_i-1)/2. Its nonnegativity on the full nonnegative half-integer grid is equivalent to coefficientwise nonnegativity. Necessity follows by setting variables outside the chosen monomial to zero and sending those inside it together to infinity; its coefficient is the leading coefficient of the resulting one-variable polynomial. Sufficiency is immediate.

Neither hypothesis can simply be dropped. In degree three,
 n - binom(n,2) + binom(n,3) = n((n-3)^2+2)/6 >= 0
for every nonnegative integer n, despite the negative coefficient of binom(n,2). With mixed active sets even at degree at most two,
 n + n binom(m,2) - nm = n(m-1)(m-2)/2 >= 0
for every nonnegative integer grid (n,m), despite the negative coefficient of nm. These are polynomial counterexamples, not claims that the polynomials arise from a particular feasible stabilization diagram.

The common-active, degree-at-most-two decision rule in P2 is unchanged. General integer-grid comparison and a general executable fan construction remain open in this work. The categorical ingredients (cross-effects, absolute pushouts) and singular-value calculation are classical; the example illustrates the exact scope of the proposed quantitative normalization result.

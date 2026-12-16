# Polynomial natural normalization with sharp inverse regularity

2026-12-16 | LRA-034 (P2), N4 regularity appendix. Evidence: internally independently reconstructed mathematical proof; no external refereeing or priority determination. Companion to [v0.8](2026-12-16-LRA-034-natural-fractional-inversion-v0.8.md). Consolidates [HOLDER61](2026-12-16-LRA-034-P2-N3-HOLDER61-regularity-spectrum.md) and [GLOBAL62](2026-12-16-LRA-034-P2-N3-GLOBAL62-smooth-global-holder.md), retaining both as proof history. The polynomial construction below replaces the cutoff construction for this repeated-pair model.

## Theorem and diagram

Let V be a nonzero finite-dimensional real Euclidean space. On a pointed finite set with n nonanchor labels, the source has coordinates a_i in V and z_ij in V for unordered distinct nonanchor pairs. Contravariant pointed substitutions send anchor hits to zero; a pair folded onto one nonanchor label receives that label's singleton coordinate. The target has the same coordinates except that folded pairs receive zero. Norms are Euclidean product norms. A normalization is an objectwise homeomorphism natural for every pointed map.

There exists an odd O(V)-equivariant homogeneous cubic polynomial normalization whose inverse is globally two-point 1/3-Hölder on each object. Degree three is minimal among polynomial normalizations on the entire diagram. No C^3 natural normalization can attain a larger local two-point inverse exponent at the two-label origin. The result permits nonidentity singleton maps and constants depending on n.

## Construction and naturality

Put C(x)=||x||^2 x and H(a,b)=(||a||^2 b+||b||^2 a)/2. Define
```
s=||a||^2+||b||^2,
G(a,b,z)=C(z)+s z-3H(a,b),
F((a_i),(z_ij))=((C(a_i)),(G(a_i,a_j,z_ij))).
```
Every coordinate is homogeneous cubic. Symmetry and orthogonal equivariance hold termwise. The identities G(a,0,0)=G(0,a,0)=0 and G(a,a,a)=0 give the anchor and fold cases. For a pair with distinct nonanchor images the same symmetric formula is substituted. Singleton restrictions commute with C. These cases exhaust all pointed substitutions, proving naturality.

For each singleton C is a homeomorphism by its strictly increasing radial magnitude t^3. For fixed a,b solve C(z)+s z=w+3H(a,b). The radial magnitude t^3+s t is strictly increasing from zero to infinity, so the solution Z(a,b,w) is unique. The inequality ||z||^3 <= ||w+3H(a,b)|| bounds solutions for converging parameters. Every convergent subsequence solves the limiting equation; uniqueness therefore proves joint continuity. Thus F is an objectwise homeomorphism, and its inverse is natural by inversion of the naturality squares. Its inverse graph is semialgebraic.

The alternative singleton map S=I+C is also valid, since only S(0)=0 and singleton compatibility are needed; the same estimates below apply.

## Global estimate

With d=x-y and m=(x+y)/2, expansion gives
```
(C(x)-C(y))·d = ||d||^2||m||^2 + 2(m·d)^2 + ||d||^4/4.
```
Consequently C^{-1}, S^{-1}, and (C+sI)^{-1} for s>=0 satisfy the global two-point cubic inverse estimate with c=4^(1/3). For the last two maps the additional monotone linear term only strengthens the bound.

For X=(a,b) and fixed w, implicit differentiation of Z(X,w)=z is legitimate away from (a,b,z)=(0,0,0), since D_z(C+sI)=(s+||z||^2)I+2zz^T. Its inverse norm is at most 1/(s+||z||^2).

To control the numerator, write A=||a||, B=||b||. In direction (u,v),
```
DH[u,v]=(a·u)b+(B^2/2)u+(b·v)a+(A^2/2)v.
```
The first and third terms together have norm at most AB sqrt(2)||(u,v)|| <= s/sqrt(2)||(u,v)||. The other two together have norm at most sqrt(A^4+B^4)/2 ||(u,v)|| <= s/2 ||(u,v)||. Thus ||DH||<=3s/2. Also ||Ds||=2sqrt(s). It follows that
```
||D_X Z|| <= (2sqrt(s)||z||+(9/2)s)/(s+||z||^2) <= 11/2 = L.
```
The sole possible singular parameter at fixed w is X=0,w=0. Continuity and splitting a segment at that point extend the derivative estimate to a global Lipschitz bound in X for each fixed w. Combining the fixed-w and fixed-X estimates,
```
||Z(X,w)-Z(X',w')|| <= L||X-X'|| + c||w-w'||^(1/3).
```
If the output singleton pair changes by Euclidean distance eta, the recovered input singleton pair changes by at most c 2^(1/3) eta^(1/3), by concavity of t^(1/3) on squared component distances. On an n-label object let q=n(n-1)/2 and delta be the full output distance. Every singleton inverse displacement is at most c delta^(1/3); every pair displacement is at most c(1+L 2^(1/3)) delta^(1/3). A permissible global constant is therefore
```
K_n = c sqrt(n+q(1+L 2^(1/3))^2).
```
It is independent of dim V, not claimed optimal in n.

## Optimality and regularity spectrum

For any differentiable normalization, naturality at the two-label object forces its pair component g(a,b,z) to vanish at (a,0,0), (0,b,0) and (a,a,a). Differentiating these identities annihilates all three partial derivatives at zero. Singleton restrictions and objectwise bijectivity imply z -> g(0,0,z) is a homeomorphism fixing zero. For a polynomial of degree at most two this restriction is homogeneous quadratic (or zero), hence even and not injective. Degree three is necessary.

For a C^{1,alpha} map, the pure pair restriction has size O(t^(1+alpha)) on a ray. For a C^{2,alpha} map, antipodal outputs differ by O(t^(2+alpha)), because the linear term vanishes and the quadratic term cancels. The corresponding two-point inverse exponents are at most 1/(1+alpha) and 1/(2+alpha), respectively. C^3 gives 1/3. These arguments require no oddness of the competing normalization. On the constructed cubic pure pair fiber, C is exactly cubic, which also demonstrates the obstruction directly.

The local exponents are attained for r in (1,3] by taking C_r(x)=||x||^(r-1)x and using singleton identity with pair map
```
C_r(z) - [C_r(a+b)-C_r(a)-C_r(b)]/(2^r-2).
```
Anchor and fold cancellation follow by homogeneity. The radial map has C^{k,alpha} regularity for r=k+alpha (k=1 or 2, 0<alpha<=1): derivatives through k extend at zero by homogeneity, and the k-th derivative is alpha-Hölder by splitting into distances comparable to the larger radius and segments bounded away from zero. Integrating DC_r >= ||x||^(r-1) I along segments gives (C_r(x)-C_r(y))·(x-y) >= (2^(1-r)/r)||x-y||^(r+1). Hence its inverse is 1/r-Hölder. The correction is locally Lipschitz, giving local two-point attainment for the full array. The cubic above improves attainment to a global estimate for r=3. See HOLDER61 for the separate pointwise obstruction via local Brouwer degree.

If singleton maps are required to be identities, a global exponent beta<1 is impossible already on the singleton object: t<=K t^beta fails as t tends to infinity. Smooth maps also cannot have beta=1 locally on the two-label object. This does not contradict local attainment with identity singleton maps.

## Evidence and literature boundary

The proof uses standard radial monotonicity inequalities (Johan Byström, Sharp Constants for Some Inequalities Connected to the p-Laplace Operator, JIPAM 6(2), Art. 56, 2005, https://emis.de/ft/20445). Pirashvili's Dold-Kan type theorem for Gamma-groups (Math. Ann. 318, 277–298, 2000, https://doi.org/10.1007/s002080000120) supplies adjacent abelian cross-effect background. Kurdyka–Spodzieja–Szlachcińska, Metric Properties of Semialgebraic Mappings (Discrete Comput. Geom. 55, 786–800, 2016, https://doi.org/10.1007/s00454-016-9776-4), develops quantitative local and global Łojasiewicz estimates. Neither general background nor the radial inequality is claimed as new. The explicit natural homogeneous cubic map with sharp inverse exponent in this particular diagram is the candidate contribution. Full antecedent comparison and independent human refereeing remain outstanding. No arbitrary-functor extension, polynomial inverse, or uniform-in-object-size constant is asserted.

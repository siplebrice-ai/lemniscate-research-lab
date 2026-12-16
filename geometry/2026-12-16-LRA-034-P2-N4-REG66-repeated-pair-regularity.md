# Sharp inverse regularity of natural repeated-pair normalization

2026-12-16 | LRA-034-P2-N4-REG66 | Consolidated mathematical draft, internally independently reviewed, not externally refereed. This is a standalone statement of the repeated-pair part of P2, not a replacement for the general PL and fractional-root classification in [P2 v0.8](2026-12-16-LRA-034-natural-fractional-inversion-v0.8.md). It merges [HOLDER61](2026-12-16-LRA-034-P2-N3-HOLDER61-regularity-spectrum.md), [POLY63](2026-12-16-LRA-034-P2-N4-POLY63-polynomial-regularity-appendix.md), [SIZE64](2026-12-16-LRA-034-P2-N4-SIZE64-sharp-object-size-growth.md), and the verification in [GATE65](../manuscript/2026-12-16-LRA-038-N4-GATE65-proof-and-literature-addendum.md). Prior drafts are retained.

## Abstract

For the repeated-pair diagram of finite pointed sets, collision pullbacks can be transformed to collision-zero pullbacks by natural homeomorphisms. We establish a sharp local inverse Hölder spectrum as a function of forward smoothness, an explicit cubic polynomial normalization attaining the global inverse exponent 1/3, and the optimal order n^(5/6) of its inverse Hölder constant in the unweighted Euclidean product norm. The lower bound on object-size growth holds for every fixed natural family with a global 1/3 estimate, with a family-dependent prefactor.

## 1. Model and theorem

Fix a nonzero finite-dimensional real Euclidean space V. At an object with n nonanchor labels the source E and target E0 both have n singleton and q=n(n-1)/2 unordered distinct-pair coordinates in V. For every pointed map, contravariant pullback substitutes the image labels. Anchor hits give zero in both diagrams. A pair with distinct nonanchor images receives the corresponding pair coordinate; a pair folded to a single nonanchor label receives its singleton coordinate in E and zero in E0. These rules compose. A normalization F:E→E0 is one fixed natural family of objectwise homeomorphisms. Use unweighted Euclidean product norms.

For 0<alpha<=1 the best local inverse exponent at zero on the two-label object is 1/(1+alpha) among C^{1,alpha} normalizations, and 1/(2+alpha) among C^{2,alpha} normalizations. These exponents are sharp both for the estimate against zero and for the stronger local two-point estimate. Among C^3 (and smooth) normalizations the best exponent is 1/3. A local two-point estimate means that the inequality holds for all target points in a neighborhood of zero; a pointwise estimate compares only to zero. Attainment below is on every fixed finite object. The minimum polynomial degree on the whole diagram is three.

An odd, orthogonally equivariant homogeneous cubic normalization attains a global two-point estimate of exponent 1/3. For this explicit family, write K_n* for the least constant; c=4^(1/3), L=11/2. For n>=1,
```
c sqrt(n+q) n^(-1/6) <= K_n*
 <= c [n^(1/3) sqrt(1+L^2(n-1)) + q^(1/3)].
```
Hence K_n*=Theta(n^(5/6)). These sufficient constants are independent of dim V; exact numerical optimality is not claimed except at n=1. For every fixed natural family with finite global inverse 1/3 constants, the same necessary lower order holds, with its own positive prefactor. The zero-label object is trivial.

## 2. Local obstruction and polynomial degree

Naturality under singleton restrictions gives F_2(a,b,z)=(f(a),f(b),g(a,b,z)), where f=F_1 fixes zero. Anchor and fold maps force g(a,0,0)=g(0,b,0)=g(a,a,a)=0. Differentiation at zero annihilates the a and b partial derivatives and then the z partial derivative. The pure pair map h(z)=g(0,0,z) is a homeomorphism of V fixing zero: the inverse of F_2 restricts to the pure pair fiber because f is bijective. Thus Dh(0)=0 when differentiable. If F_2 were polynomial of degree <=2, h would be homogeneous quadratic or zero, contradicting injectivity by h(z)=h(-z).

For C^{1,alpha}, on any unit ray h(tv)=O(t^(1+alpha)). The inverse pointwise inequality with exponent beta would imply t<=K O(t^((1+alpha)beta)); hence beta<=1/(1+alpha). For C^{2,alpha}, write h(tv)=t^2 Q(v)+O(t^(2+alpha)), uniformly on the unit sphere, with Q homogeneous quadratic. Antipodal cancellation gives the two-point upper bound beta<=1/(2+alpha). To obtain the pointwise bound, suppose Q never vanishes on the sphere. Compactness and the uniform remainder imply that the normalized maps h(tv)/||h(tv)|| and Q(v)/||Q(v)|| are homotopic by straight-line interpolation for small positive t. The former induces an isomorphism on top reduced homology with F_2 coefficients: radius-t inclusion, the punctured-space homeomorphism h, and radial projection. Its mod-two degree is one. For dim V>=2 the even smooth quadratic sphere map has antipodally paired preimages of a regular value and mod-two degree zero, contradiction. For dim V=1 a nonzero quadratic has the same sign at opposite points, incompatible with strict monotonicity of a homeomorphism fixing zero. Thus Q(v)=0 on at least one unit ray, giving the same pointwise bound. C^3 implies the C^{2,1} bound locally. No equivariance or oddness is assumed of a competing normalization.

## 3. Local attainment

For 1<r<=3 set C_r(x)=||x||^(r-1)x and
```
H_r(a,b) = [C_r(a+b)-C_r(a)-C_r(b)]/(2^r-2).
```
Take singleton identity and pair output C_r(z)-H_r(a,b). The correction is symmetric, vanishes on anchor cases, and H_r(a,a)=C_r(a). These identities prove naturality on every pointed map by substitution. Inverse pair coordinates are obtained by adding H_r then applying the radial inverse. For r=k+alpha, k=1 or 2, derivatives of C_r through k are homogeneous of degree r-j at order j and extend to zero (successive difference quotients); the k-th derivative is alpha-Hölder. Indeed for R=max(||x||,||y||) and d=||x-y||, use homogeneity and the sphere bound if d>=R/2; otherwise the segment stays at radius >=R/2 and the next derivative is bounded by a constant times (R/2)^(alpha-1), giving O(d^alpha). Linear combinations with linear arguments preserve this regularity. At r=3 C_r is polynomial.

The derivative inequality DC_r(x)>=||x||^(r-1) I and integration along the segment from y to x, projected onto x-y, give
```
(C_r(x)-C_r(y))·(x-y) >= (2^(1-r)/r)||x-y||^(r+1).
```
Here the integral of |s+b|^(r-1) on [0,1] is minimized at b=-1/2. By Cauchy-Schwarz, C_r^{-1} is globally 1/r-Hölder. H_r is Lipschitz on bounded neighborhoods, so inversion of the full array has the local two-point estimate of exponent 1/r (unchanged singleton coordinates also obey it for distances <=1). This attains the local and pointwise bounds. It is not a global 1/r estimate on the full diagram with singleton identity.

## 4. Global cubic attainment

Set C=C_3, H(a,b)=(||a||^2 b+||b||^2 a)/2 and s=||a||^2+||b||^2. The preferred normalization is singleton C(a) and pair
```
G(a,b,z)=C(z)+sz-3H(a,b).
```
It is odd, homogeneous cubic and O(V)-equivariant. The anchor identities hold, and G(a,a,a)=0. Symmetry gives compatibility with unordered distinct pairs; these cases exhaust the pointed maps. Inversion first recovers the singleton coordinates. Then solve C(z)+sz=w+3H(a,b), uniquely because the radial magnitude t^3+st is strictly increasing from zero to infinity. The estimate ||z||^3<=||w+3H|| bounds solutions on bounded parameter sets, and subsequence uniqueness proves joint continuity. Thus the map is a natural homeomorphism.

For d=x-y, m=(x+y)/2,
```
(C(x)-C(y))·d = ||d||^2||m||^2 + 2(m·d)^2 + ||d||^4/4.
```
Cauchy-Schwarz shows the inverse of C+sI is globally 1/3-Hölder with c=4^(1/3), uniformly for s>=0. This is sharp for C at opposite vectors. Write Z(X,w) for the recovered pair, X=(a,b). Off the singular point the inverse norm of D_z(C+sI) is <=1/(s+||z||^2). From DH[u,v]=(a·u)b+||b||^2 u/2+(b·v)a+||a||^2 v/2, Cauchy-Schwarz gives ||DH||<= (1/sqrt(2)+1/2)s<=3s/2; ||Ds||=2sqrt(s). Implicit differentiation at fixed w yields
```
||D_X Z|| <= [2sqrt(s)||z||+(9/2)s]/[s+||z||^2] <= L.
```
For fixed w, singularity is possible only at X=0,w=0. Joint continuity and splitting line segments at that point give the uniform global Lipschitz estimate in X. Combining with the radial estimate at fixed X,
```
||Z(X,w)-Z(X',w')|| <= L||X-X'|| + c||w-w'||^(1/3).
```

## 5. Sharp object-size order

Let target arrays be (u,w),(u',w'), full distance delta, and recovered singleton arrays A,A'. By summing squares and using concavity of x^(1/3),
```
||A-A'|| <= c n^(1/3)||u-u'||^(1/3).
```
Use the inverse of the legal intermediate target (u',w). The change at fixed w contributes squared pair displacement <=L^2(n-1)||A-A'||^2, since each singleton is incident to n-1 pairs. Including singleton displacement gives the product norm bound sqrt(1+L^2(n-1))||A-A'||. The remaining change at fixed A' contributes <=c q^(1/3)||w-w'||^(1/3), with zero when q=0. The triangle inequality yields the advertised upper bound.

For any fixed natural family with singleton f, choose distinct x,y. Folding all n labels onto a singleton pulls x and y back to n+q equal coordinates each, while their target images have n copies of f(x), f(y), respectively, and q zeros. Hence
```
K_n >= sqrt(n+q) n^(-1/6) ||x-y||/||f(x)-f(y)||^(1/3).
```
The positive last factor is independent of n. For C with y=-x it equals c, yielding the stated lower bound and equality at n=1. The universal order concerns a fixed family in fixed norms; rescaling F by lambda>0 rescales K_n by lambda^(-1/3). It is not uniform over families or renormings.

Two scope consequences: (i) with singleton identity, the fold witness x=te,y=0 rules out any global inverse exponent beta<1 on every fixed positive-label object, by t^(1-beta) growth. Smoothness also precludes beta=1 locally at two labels. (ii) A homogeneous degree-three homeomorphism with a global estimate of any positive exponent beta must have beta=1/3: scaling a fixed distinct pair by t scales the source distance by t and target distance by t^3; t^(1-3beta) must stay bounded both as t→0 and as t→infinity. This is a scaling observation, not an additional novelty claim.

## 6. Scope and antecedents

The general PL natural-normalization theorem in P2 v0.8 uses finite pointed grids and finite natural symmetry groups. Its degree-one maps cannot satisfy the cubic global metric estimate; the special repeated-pair model above is essential for the smoothness obstruction. The singleton-only diagram already has a linear identity normalizer and inverse exponent one. We do not assert a polynomial normalization for arbitrary functors, a uniform bound in object size, or global attainment of the intermediate local exponents.

The radial estimates are classical; see J. Byström, Sharp Constants for Some Inequalities Connected to the p-Laplace Operator, JIPAM 6(2), Art. 56 (2005), Theorem 2.2, https://emis.de/ft/20445 . Brouwer degree and mod-two regular-value parity are standard topology. Adjacent algebraic and metric background includes Pirashvili, Dold-Kan type theorem for Gamma-groups, Math. Ann. 318 (2000), 277–298, https://doi.org/10.1007/s002080000120 ; Powell and Vespa, A Pirashvili-type theorem for functors on non-empty finite sets, https://arxiv.org/abs/2009.10966 (abstract checked; unpointed linear functor comparison, not direct anticipation of the nonlinear metric theorem); Kurdyka, Spodzieja and Szlachcińska, Metric Properties of Semialgebraic Mappings, https://doi.org/10.1007/s00454-016-9776-4 . Berger and Moerdijk, https://doi.org/10.1007/s00209-010-0770-x , is relevant to the general PL theorem's absolute quotient compatibility. These sources are not claimed to exhaust the literature.

Candidate contribution: the explicit natural repeated-pair normalization and matching diagram-specific regularity and object-size obstructions, not the radial inequality, homology, or established functor decompositions. Proofs are analytic; no fresh numerical experiment or formal certification is claimed. Independent internal mathematical review supports the constituent results; this consolidated wording requires final integration review. Originality and external peer review are not established.

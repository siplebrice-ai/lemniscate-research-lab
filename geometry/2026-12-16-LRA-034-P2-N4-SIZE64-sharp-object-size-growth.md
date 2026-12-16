# Sharp object-size growth of the inverse Hölder constant

2026-12-16 | LRA-034-P2-N4-SIZE64. Evidence: analytical proof candidate with explicit matching-order bounds; independent adversarial review pending. Companion to [the polynomial regularity appendix](2026-12-16-LRA-034-P2-N4-POLY63-polynomial-regularity-appendix.md), pinned at commit 2440b54abb327f4b1c405fca36c77bee7386e7c7. The earlier sufficient O(n) bound remains valid but is not sharp in object size.

## Model and claim

Let V be a nonzero finite-dimensional real Euclidean space. For n nonanchor labels, source and target coordinates are singleton vectors a_i and unordered pair vectors z_ij, with q=n(n-1)/2 pairs. Both use the Euclidean product norm. In the source pointed diagram a pair folded onto one nonanchor label inherits its singleton vector; in the target that pair becomes zero. Anchor hits are zero. A natural normalization F is an objectwise homeomorphism commuting with these contravariant substitutions.

For the explicit homogeneous cubic family
```
C(x)=||x||^2 x,
H(a,b)=(||a||^2 b+||b||^2 a)/2,
G(a,b,z)=C(z)+(||a||^2+||b||^2)z-3H(a,b),
F_n(a,z)=((C(a_i)),(G(a_i,a_j,z_ij))),
```
let K_n^* be its least global inverse 1/3-Hölder constant. With c=4^(1/3) and L=11/2, for n>=1,
```
c sqrt(n+q) n^(-1/6) <= K_n^*
 <= c [n^(1/3) sqrt(1+L^2(n-1)) + q^(1/3)].
```
Thus K_n^*=Theta(n^(5/6)), with constants independent of dim V. Moreover no fixed natural family on this entire diagram has global inverse 1/3-Hölder constants of order o(n^(5/6)) in these unweighted product norms, whenever such constants are finite.

## Upper bound for the explicit map

The companion appendix proves naturality and homeomorphism, and the following two-point estimate for the unique solution z=Z(X,w) to the pair equation, X=(a,b):
```
||Z(X,w)-Z(X',w')|| <= L||X-X'|| + c||w-w'||^(1/3).
```
For completeness the cubic monotonicity identity with d=x-y, m=(x+y)/2 is
```
(C(x)-C(y))·d = ||d||^2||m||^2 + 2(m·d)^2 + ||d||^4/4.
```
Adding sI, s>=0, preserves this lower bound. Cauchy-Schwarz therefore gives the inverse estimate with c. For fixed w the pair equation is (C+sI)z=w+3H, s=||a||^2+||b||^2. Its z derivative has inverse norm at most 1/(s+||z||^2) off the singularity; ||Ds||=2sqrt(s), ||DH||<=3s/2, by Cauchy-Schwarz applied to the four derivative terms. Consequently ||D_X Z|| <= [2sqrt(s)||z||+(9/2)s]/(s+||z||^2) <= L. Joint continuity follows from uniqueness of the strictly increasing radial solution and boundedness for bounded parameters. At fixed w, the only possible singularity is X=0,w=0; splitting segments there and taking limits extends the Lipschitz estimate. Combining changes in X and w gives the stated estimate.

Write two target arrays as (u,w),(u',w'), with output distance delta. Let A=(a_i) and A' be the recovered singleton arrays, and Z,Z' their recovered pair arrays. By the inverse cubic estimate and concavity of t^(1/3),
```
||A-A'|| <= c n^(1/3)||u-u'||^(1/3).
```
Compare pair inverses first at fixed w, changing A to A'. Summing squares of the fixed-w Lipschitz bounds counts each singleton exactly n-1 times:
```
sum_{i<j} L^2 (||a_i-a'_i||^2+||a_j-a'_j||^2)
 = L^2(n-1)||A-A'||^2.
```
Combine the singleton displacement and this pair displacement in one product norm. The remaining change, from w to w' at fixed A', affects only pair coordinates and is bounded by c q^(1/3)||w-w'||^(1/3), again by concavity (zero if q=0). The triangle inequality now gives
```
||(A,Z)-(A',Z')||
 <= sqrt(1+L^2(n-1)) ||A-A'|| + c q^(1/3)||w-w'||^(1/3)
 <= c [n^(1/3)sqrt(1+L^2(n-1))+q^(1/3)] delta^(1/3).
```
The first term is O(n^(5/6)); the second O(n^(2/3)).

## Fold lower bound, including arbitrary natural families

For any fixed natural family F, let f=F_1 be its singleton homeomorphism. Take distinct x,y in V. The pointed map from the n-label object to the one-label object that folds every nonanchor label onto its sole nonanchor label pulls x back in the source to the array having x in every singleton AND pair coordinate. Naturality pulls f(x) back in the target to f(x) in every singleton and zero in every pair. The same is true for y. Hence a global inverse 1/3-Hölder constant for F_n must satisfy
```
K_n >= sqrt(n+q) ||x-y|| / (sqrt(n)||f(x)-f(y)||)^(1/3).
```
The positive factor ||x-y||/||f(x)-f(y)||^(1/3) is independent of n. Since sqrt(n+q)n^(-1/6) is asymptotic to n^(5/6)/sqrt(2), the universal lower order follows. For the explicit cubic choose y=-x, x nonzero. Then that factor is 2^(2/3)=c, giving the advertised lower bound (also exact for n=1). This lower bound uses naturality alone, not differentiability or polynomiality. It rules out a dimension-free-in-n bound in the stated norm, but not a bound under different coordinate weights or an object-dependent singleton normalization lacking naturality.

## Evidence and prior art

The underlying radial monotonicity inequality is established (J. Byström, Sharp Constants for Some Inequalities Connected to the p-Laplace Operator, JIPAM 6(2), Art. 56, 2005, https://emis.de/ft/20445). The concavity estimate is elementary. The specific object-size exponent here follows from the fold maps and the repeated-pair incidence count; it is a quantitative refinement of the same P2 theorem, not a separate research family. No exact optimal numerical constant, new general radial inequality, general higher-arity extension or originality is asserted. Independent proof review and full literature comparison are outstanding.
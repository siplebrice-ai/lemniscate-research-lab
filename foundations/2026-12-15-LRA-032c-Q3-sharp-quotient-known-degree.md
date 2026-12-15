# Sharp quotient support with known indicial degree
2026-12-15 | LRA-032c-Q3 | Companion to [P3 v0.4](2026-12-15-LRA-032c-root-window-compiler-v0.4.md).

Evidence: proof candidate; lower reduction independently reconstructed symbolically from the preceding support investigation; matching upper reduction established below. Further adversarial review pending. No formal verification, external refereeing or priority claim. This is a scalar known-shift result, not an unknown-degree classification.

## Statement

Let V=Q((t)), E=t d/dt, T=sum_{i=0}^N a_i(t)E^i with a_i in Q[[t]], rational fast Cauchy coefficient names, and P(z)=sum_i a_i(0)z^i nonzero. Suppose d=deg P>=1 is supplied and P has an integer root. Define sharp quotient support as the largest integer B such that t^B Q[[t]] maps onto V/im T. Use ordinary Weihrauch reducibility; M_d denotes positive minimum on the d-element set {0,...,d-1}. For fixed d the sharp quotient support problem has degree M_d, even restricted to actual differential order N=d, with supplied K=dim ker T+N-d=1 and dim ker T=1. In particular for d>=3 it is strictly harder on this restricted class than the problem of finding an arbitrary sufficient quotient support bound, whose uniform upper bound with supplied K=1 is M_2 (the P3 v0.4 theorem). No claim is made for unknown d or for the exact homogeneous optimum.

## Sharp bound formula

Put r=min{n in Z:P(n)=0}. The scalar recurrence at exponent n has diagonal P(n), and earlier coefficients enter by finite lag sums. By solving all rows strictly below r using their nonzero diagonal pivots, any forcing can be reduced modulo im T to support >=r. Conversely t^r cannot be congruent to a series supported strictly above r. A Laurent solution of Tx=t^r-h with v(h)>r would have no coefficient below r: its first nonzero coefficient there would give a nonzero row of Tx below r. Then row r has zero diagonal and no preceding terms, a contradiction. Thus the sharp bound is exactly r. If P has no integer root, the operator is bijective by recurrence and no largest bound exists, hence the stated promise.

## Upper reduction (known d)

A computable finite integer candidate interval containing all roots follows from the Cauchy root bound 1+max_{i<d}|p_i/p_d|. Because p_d is promised nonzero, a certified rational lower bound on |p_d| and rational upper bounds on all other coefficient magnitudes can be found by finite approximation. Test every integer in the finite interval for P(n)!=0 by dovetailing semidecisions using rational Cauchy approximations. Delete certified nonroots until at most d candidates remain. This terminates because a degree-d nonzero polynomial has at most d distinct roots. At least one candidate remains forever by the integer-root promise. Freeze the surviving sorted list c_0<...<c_{m-1}, with 1<=m<=d. Continue the nonroot tests; enumerate m-1-i whenever the least currently surviving candidate is c_i (include the initial value). The indices i are nondecreasing and eventually equal the index of the least integer root. A single M_d query returns the smallest enumerated reversed index, from which the original candidate list recovers r. No root equality test, polynomial factorization, or computable exact degree discovery is used. This upper reduction works with or without the additional K=1 restriction.

## Matching lower reduction with K=1

Fix d=N>=2 and a nonempty positive enumeration of a subset of {0,...,N-1}, with minimum k. For j=1,...,N-1, let s_j be the first stage at which an enumerated value less than j appears, if any; set epsilon_j=2^(-s_j-2) in that case and zero otherwise. Define
```
P(z)=z product_{j=1}^{N-1}(z+j+epsilon_j),
T=P(E)+t E^N.
```
All coefficient names are computable uniformly. After reading through stage q>=-1, replacing unobserved epsilons by zero changes any one factor in coefficient l1 norm by at most 2^(-q-3). Each factor norm is bounded by N+2; telescoping bounds the polynomial coefficient error by (N-1)(N+2)^(N-2)2^(-q-3). Thus an effective finite prefix suffices for every requested approximation. The operator and P both have degree/order N, and the integer roots are exactly 0,-1,...,-k. They are simple. In the homogeneous recurrence P(n)x_n+(n-1)^N x_{n-1}=0, the first possible nonzero coefficient is at -k. At every subsequent integer root through zero the nonzero preceding multiplier forces the previous free coefficient to vanish. At zero a single free coefficient remains, yielding the constant solutions (the coefficient at n=1 is forced zero). Consequently dim ker T=1 and K=1 uniformly. The sharp quotient bound is -k, so its value alone recovers the M_N answer. For d=1 both the upper algorithm and M_1 are computable, and the promised subclass is nonempty (T=E+tE).

The separation from arbitrary sufficient bounds uses the established finite minimum/LPO hierarchy, not a comparison of numerical support magnitudes. Known indicial degree is crucial to the upper argument. The exact homogeneous support problem may differ because the smallest integer root need not extend to a homogeneous solution.

## Literature boundary

Classical indicial polynomial methods already constrain possible valuations of formal Laurent solutions: S. A. Abramov, [On the multiplicative property of indicial polynomials](https://doi.org/10.1134/S0965542524700969) (2024). Rank-sensitive computability is treated by Ziegler and Brattka, [Computability in linear algebra](https://doi.org/10.1016/j.tcs.2004.06.022). The proposed contribution is the sharp information degree on this represented class and its contrast with sufficient certificates; not the Cauchy root bound or indicial recurrence. A targeted priority comparison and independent proof audit are still required.

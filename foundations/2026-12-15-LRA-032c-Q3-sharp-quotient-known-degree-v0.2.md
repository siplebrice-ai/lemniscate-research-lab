# Sharp quotient support with supplied degree and nullity
2026-12-15 | LRA-032c-Q3 | v0.2. Supersedes the [earlier companion](2026-12-15-LRA-032c-Q3-sharp-quotient-known-degree.md); depends on [P3 v0.4](2026-12-15-LRA-032c-root-window-compiler-v0.4.md).
Evidence: original known-degree theorem independently reconstructed; dimension-refined and tagged variants have internal symbolic checks and finite exact-matrix corroboration (336 independent rank/boundary assertions), not yet a separate cross-track review. No originality, peer review or formal certification claim.

## Setting and correction
Let V=Q((t)), E=t d/dt, T=sum_{i=0}^N a_i(t) E^i, a_i in Q[[t]], with rational-valued fast Cauchy coefficient names, supplied normalized shift and nonzero indicial P(z)=sum a_i(0)z^i. Fix supplied d=deg P. The sharp quotient bound is the largest integer B for which t^B Q[[t]] maps onto V/im T. Write M_j for positive minimum on {0,...,j-1}, ordinarily Weihrauch equivalent to j-1 parallel LPO calls.

**Correction:** With d supplied, arbitrary sufficient common homogeneous and quotient support bounds are computable, even without the structural certificate K. The preceding companion's M_2 upper bound for sufficient support at K=1 was valid but not sharp on this subclass. Thus strict separation from the sharp quotient problem holds already at d=2.

If P has an integer root, write r for its least one. The recurrence diagonal is P(n); below r all pivots are nonzero. Eliminate any finite forcing prefix below r by these pivots, leaving a representative supported at or above r. Conversely if Tx=t^r-g with v(g)>r, the first nonzero coefficient of x cannot be below r, and the row r then gives zero, a contradiction. Thus the optimum equals r. No integer roots imply bijectivity by recurrence; an integer root implies nonzero kernel by initializing at the largest integer root and recursing above it. The zero-nullity case has no largest bound.

For known degree, use a certified positive lower bound L on |p_d|, and rational upper bounds U_i on the other coefficients. Choose integer R>1+max_{i<d} U_i/L (constant nonzero P is handled separately). This computable Cauchy root bound gives sufficient support -R: a nonzero homogeneous leading coefficient must have a root exponent. This is classical root-bound machinery.

## Exact degrees
For fixed d>=1 and positive-nullity promise, the degree is M_d. For supplied fixed nullity h with 1<=h<=d, it is M_(d-h+1), even restricted to actual differential order N=d (and hence K=h). With zero nullity allowed and a discrete TOP tag for the absence of a maximum, with no supplied nullity, it is M_(d+1) for d>=0.

Upper: semidecide P(n)!=0 for integers in [-R,R], by approximating coefficients with error 2^(-p) and checking |P_p(n)|>2^(-p) sum_{i=0}^d |n|^i. Freeze the surviving sorted list c_0<...<c_(m-1) once m<=d. Every nonroot is eventually eliminated, and no root is lost. A homogeneous solution is uniquely determined by its coefficients at distinct integer zero pivots, so at least h candidates survive forever when nullity h is supplied. The index i of the least remaining candidate is nondecreasing, with i<=m-h. Enumerate m-h-i at each change, including the initial value. Its minimum decodes the final r using the frozen list. This is a valid M_(d-h+1) query. The positive-nullity case uses h=1. For the tagged variant allow i=m if the candidate list is empty, enumerate m-i and decode 0 as TOP, positive j as c_(m-j). Constant nonzero P gives TOP directly.

Lower for fixed h: set m0=d-h, and let k be the minimum of a nonempty positive M_(m0+1) enumeration. For j=1,...,m0, let epsilon_j=2^(-s_j-2) if an event less than j is first observed at stage s_j, and zero if no such event occurs. Define
```
A(z)=product_{a=0}^{h-1}(z-a)
P(z)=A(z) product_{j=1}^{m0}(z+j+epsilon_j)
T=P(E)+t A(E).
```
All integer roots are -k,...,-1,0,...,h-1, simple. For each consecutive negative integer zero pivot, the recurrence P(n)x_n+A(n-1)x_(n-1)=0 forces the preceding free negative coefficient to vanish at the next zero pivot, including at zero: A(n-1) is nonzero for n<=0. At each anchor 0,...,h-1 the preceding anchor's lag coefficient is zero, allowing a free coefficient there; beyond the last anchor the homogeneous tail vanishes. Thus ker T=span{1,t,...,t^(h-1)}, nullity h and actual order and degree d. The sharp quotient answer is -k and decodes the original minimum without input replay. The case h=d uses an empty product and is computable. For the tagged lower bound take P(z)=product_{j=1}^d(z+j+epsilon_j), T=P(E) and k in {0,...,d}; TOP decodes 0, and -r decodes positive k. For d=0 the tagged problem is computable.

Uniform names: after prefix q>=-1, any as-yet unseen shift is at most 2^(-q-3); each linear factor has coefficient l1 norm <=d+2. Telescoping gives error at most d(d+2)^(d-1)2^(-q-3) for d>=1, yielding a computable precision-to-prefix schedule.

## Finite check and scope
Independent finite exact-matrix corroboration: for d=1,...,6, h=1,...,d, k=0,...,d-h and epsilon in {1/4,2^-50}, set epsilon_j=0 for j<=k and epsilon otherwise. Form lower bidiagonal matrix on indices -d-1,...,d+1 with diagonal P(n) and subdiagonal A(n-1). Its nullity was h in all 112 fixtures; augment with identity columns of exponent >=B for B=-k,-k+1, and verify full rank iff B<=-k. All 336 assertions passed. Finite ranks corroborate the symbolic proof, not arbitrary infinite-name computability. The sharper homogeneous optimum and the unknown-degree sharp problem are not classified here.

## Literature
Indicial recurrences and polynomial root bounds are established. Pauly and Steinberg, [Comparing representations for function spaces in computable analysis](https://doi.org/10.1007/s00224-016-9745-6), study degree and zero representations and LPO*. Ziegler and Brattka, [Computability in linear algebra](https://doi.org/10.1016/j.tcs.2004.06.022), establish rank-sensitive algorithms. Abramov, [On the multiplicative property of indicial polynomials](https://doi.org/10.1134/S0965542524700969), treats classical indicial structure. The candidate contribution is the precise sharp integer-root support degree under the stated differential promises. Priority and comprehensive comparison remain open.

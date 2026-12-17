# Exact prolongation degrees for the system a'=a²+b², b'=-ab

2026-12-17 | LRA-DISC-B02-EX2-78 | Proof candidate, independently reconstructed internally. No external refereeing or priority assertion.

## Statement and antecedent

Work over C. Set D=(a²+b²)∂a-ab∂b, A_j=D^j a, B_j=D^j b, and let X_m be the affine graph of the jets (A_j,B_j) for 0<=j<=m+1, with A_0=a, B_0=b. Then

    deg X_m=(m+2)^2 - 1_{m≡2 (mod 4)}.

This is the particular formula left conditional in Deep Bhattacharjee, *Degrees of Prolongation Varieties of Monomial and Weighted Homogeneous Planar Systems*, version 2, December 3, 2026, §7.2 Example 2, https://doi.org/10.20944/preprints202611.1142.v2 (https://www.preprints.org/manuscript/202611.1142). The author established the support inclusions at [0:1] by symmetry, and gave computations suggesting exact supports and absence of additional common projective roots. The argument below proves those remaining conditions. It does not resolve the general quasi-polynomial question in G. Pogudin, https://www.lix.polytechnique.fr/~pogudin/files/da_problems.pdf.

## 1. Homogeneous jets and a real-rooted recurrence

Every nonzero jet at order j is homogeneous of degree j+1. In the chart b=1 write A_j=b^(j+1)p_j(u), B_j=b^(j+1)q_j(u), u=a/b. Since Du=b(2u²+1) and Db=-ub², each polynomial sequence satisfies

    R_(j+1)=(2u²+1)R'_j-(j+1)uR_j,

with p_0=u and q_0=1. In particular q_j has parity (-1)^j under u↦-u.

We prove by induction that q_j is nonzero with all roots real and simple, and that s_j=2 deg q_j-(j+1) belongs to {-3,-2,-1,0}. Initially s_0=-1. Suppose n=deg q_j>=1, and order its roots r_1<...<r_n. At each root q_(j+1)(r_i)=(2r_i²+1)q'_j(r_i). These values are nonzero and alternate in sign. Thus there is a root in each of the n-1 disjoint interior intervals.

If s_j<0, the next degree is n+1 with leading coefficient s_j times the old one. Its signs at the two infinities are opposite to the signs at the nearest old roots (compare the leading coefficient and the signs of the derivatives at the extreme roots). Thus two additional roots occur outside the extreme roots. All n+1 roots are distinct and simple by the degree bound; s_(j+1)=s_j+1. If n=0 the next polynomial is directly a nonzero linear polynomial, with the same update of s.

If s_j=0, the leading term cancels. The opposite parity of the next polynomial gives degree at most n-1. The interior roots force exactly n-1 simple real roots, and nonzeroness follows from its nonzero value at any old root (n>=1 here). Now s_(j+1)=-3. This closes the induction, including constant polynomials. Consequently q_j(0) is nonzero for even j and is zero of multiplicity one for odd j.

## 2. Exclusion of other common roots and exact supports

Put v=Da=a²+b². Direct differentiation gives Dv=2a³. The induced derivation on polynomials in a,v is v∂a+2a³∂v. Iterating it on a gives nonzero polynomials with nonnegative integer coefficients: every monomial of positive weighted degree differentiates to at least one monomial with positive coefficient, and the weight (a of weight 1, v of weight 2) increases by one. Substituting (a,v)=(u,u²+1) makes p_j(u)>0 for u>0. The recurrence gives p_j(-u)=(-1)^(j+1)p_j(u), so p_j has no nonzero real root. By the preceding real-rootedness of q_j there can be no common root away from u=0, even over C. In the remaining chart b=0, A_j(a,0)=j!a^(j+1) (the invariant axis solves a'=a²), which is nonzero at its projective point.

For the formal solution through (0,1), a''=2a³ with a(0)=0, a'(0)=1. The Taylor recurrence forces the support of a to be exactly 1+4N (N includes zero): the coefficient c_(k+2) is 2 times the coefficient of t^k in a³ divided by (k+2)(k+1). By induction only k≡3 mod 4 contributes, and the coefficients c_(4h+1) are positive for all h>=1 since the triple of indices 1,1,4h-3 contributes positively. The base coefficient c_1=1. The b Taylor support is exactly 2N by q_j(0) and the preceding induction. Hence the only possible common projective jet zero is [0:1], and it occurs exactly for j≡3 mod 4. There q_j has order one, so gcd(A_j,B_j) is a scalar multiple of a in this residue class and of 1 otherwise.

## 3. Projective intersection and degree

Let l=m+1 and L=l+1. Two generic affine hyperplanes in the jet ambient space pull back to two polynomials in a,b of degree L. Their coefficient matrix on the two highest-order jets is invertible on a nonempty Zariski-open set, so row normalization makes the leading forms A_l,B_l. This is legitimate because A_l and B_l are nonzero and linearly independent by parity. Homogenize with z; at z=0 common zeros are just the common projective roots from section 2. A generic pair has finite transverse affine intersection, by the definition of geometric degree for this smooth affine graph, and at most one point at infinity; therefore there is no common curve component and Bézout applies.

When l is not 3 mod 4 there is no point at infinity, giving degree L². In the remaining case take b=1 with local coordinates (u,z) at infinity. The normalized first equation has leading term p_l(u), whose constant and linear terms vanish: p_l(0)=0 and p'_l(0)=p_(l+1)(0)=0 by the recurrence and exact support. The second leading term q_l(u) has a simple zero. In the first equation the coefficient of z at u=0 is generically nonzero because the previous jet B_(l-1) contributes q_(l-1)(0) != 0, and its coefficient is free after fixing the invertible top coefficient matrix. Hence the local Jacobian determinant is nonzero, and the infinity intersection multiplicity is exactly one. Subtracting it from L² proves the claimed degree formula.

## 4. Scope, evidence and novelty limits

The sign-change/interlacing method and Bézout are classical (compare Liu and Wang, *A unified approach to polynomial sequences with only real zeros*, https://doi.org/10.1016/j.aam.2006.02.003). The specific contribution candidate is the all-orders common-root exclusion and exact supports that complete the conditional Example 2 calculation, not the general weighted Bézout framework, the symmetry, or the conjectured numerical formula. The proof above is analytic/algebraic and does not extrapolate finite tests. The original preprint's exact conditional statement was inspected; independent internal reconstruction supports the proof. Literature search is bounded, current global priority remains unestablished, and no general claim for other differential systems follows.

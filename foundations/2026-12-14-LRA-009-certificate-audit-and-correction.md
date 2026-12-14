# Differential solver: certificate audit and rank-one correction

**LRA-009 | 2026-12-14 | Evidence:** independent internal proof audit (Foundations), following the Applications splitting proof. Not externally refereed; originality not established.

## Setting and final certificate audit

Let K_r = Q((t_1))...((t_r)), with rational coefficient leaves and supplied valid, potentially loose lower support bounds at each node. Let D = ∂_{t_1} + Σ_{j=2}^r q_j(t_1)t_j∂_{t_j}, where the q_j have strictly increasing pole orders 2 ≤ p_2 < ... < p_r. For a nonzero finite coefficient list L = Σ a_i D^i of actual order n, the internal audit supports a computable split presentation of kernel and cokernel from one nonzero inversion call. Both rational dimensions coincide and are at most n. See the [preceding splitting proof](2026-12-14-LRA-009-split-differential-solver.md) for the global finite rational defect matrix.

To obtain the common outer valuation prefix of the list, invert S = Σ a_i². The ordered iterated field has v(S)=2 min_i v(a_i). Write S=M U with M its leading monomial and U a valuation-zero unit. The constant coefficient of E_j(S)S⁻¹, E_j=t_j∂_{t_j}, gives the j-th exponent of M: E_j(U) has positive valuation or is zero. Divide by two to recover the corresponding common exponent. At each outer layer, translation D→D+c for a rank-one c is an automorphism of the differential Ore polynomial algebra, since it preserves the commutation rule with coefficients and has inverse translation by −c. Its unit triangular coefficient matrix and inverse preserve the filtration by outer valuation and hence the common remaining prefix, even at exceptional modes.

At layer s let c_i be the innermost coefficients at this common prefix. Find μ=min_i(v(c_i)−p_s i) by witnessing one nonzero rational coefficient and examining the finitely many potentially earlier exponents using the supplied support bounds. The pole order and leading coefficient of each nonzero q_s are computable in the same way. At outer mode j≠0 the innermost derivative operator T=∂_{t_1}+j q_s+Σ_{2≤l<s}k_l q_l has leading multiplication A=j lc(q_s)t_1^(−p_s). T−A lowers valuation by at most p_s−1. Induction on i gives the leading term of T^i(t_1^h), namely (j lc(q_s))^i t_1^(h−p_s i). Thus the coefficient of t_1^(h+μ) in the diagonal is the nonzero polynomial P(j)=Σ_{v(c_i)−p_si=μ}lc(c_i)(j lc(q_s))^i, independent of h and lower outer modes. Outside the finite set consisting of zero and the integer roots of P, the triangular diagonal is invertible with a known support shift. At the exceptional j, use the translated list and the inherited prefix to recurse in lower rank. The rank-one base uses the falling-factorial indicial polynomial, which is nonzero because its leading-degree summands cannot cancel identically. Rational polynomial root bounds give finite candidate sets. The finite defect-matrix construction then yields the split solver; the Wronskian bound uses the constant field Q. Actual order n need not itself be computed from the finite list.

## Correction: positive-order reciprocal compiler

The earlier choice of shift N=j_0+1 fails in rank one: with a=1 and order n=1, the operator ∂_t+t⁻¹ annihilates t⁻¹, so is not bijective. This invalidates that particular construction, not the equivalence.

For any fixed n≥1 and nonzero a, choose a witnessed nonzero coefficient with outer exponent j_0. Set N=j_0+n+1, b=t_r^(−N)a. Then v_outer(b)≤−n−1. The operator B=b⁻¹D^n raises outer valuation by at least one: D preserves outer exponents for r≥2, and lowers the exponent by at most n for r=1. Hence D^n+b=b(id+B) is formally bijective by the Neumann series for id+B. The oracle input needs only a and b, not b⁻¹. Its unique solution X to (D^n+b)X=1 has outer valuation ≥n+1. Therefore D^nX has outer valuation ≥1 and
\[
 a^{-1}=t_r^{-N}X\sum_{k\ge0}(D^nX)^k .
\]
All coefficients of the sum can be computed with finite truncation from X; no second inversion call is necessary. This proves the lower reduction for fixed positive order, including rank one, under the specified names.

## Regression and scope

A rank-three example uses q_2=2t⁻²+3t⁻¹+t², q_3=−3t⁻⁴+t⁻³+2t⁻¹, c_2=1, c_1=t⁻³, c_0=−9t⁻⁸+9t⁻⁷−2t⁻⁶. For L=v⁻²u³(c_0+c_1D+D²)+v⁻²u⁴t⁻¹⁰⁰+v⁻¹t⁻²⁰⁰ the common prefix is (−2,3). On mode (j,k) substitute T=∂_t+kq_2+jq_3 and test h from −8 through 8 and j,k from −6 through 6. The leading coefficient at h−8 is 9(j²−1); at j=1 the coefficients at h−7 and h−6 are respectively 0 and −12k; at j=1,k=0 the coefficient at h−5 is −6h. Independent expansion uses T²x=x″+2qx′+(q′+q²)x. These checks test the nonmonomial filtration, not the full theorem. The test specification is provided for replication; no new execution is claimed in this note.

Classical formal index theory is established: Loday-Richaud and Pourcin, [On index theorems for linear ordinary differential operators](https://doi.org/10.5802/aif.1604); Abramov, [On the multiplicative property of indicial polynomials](https://doi.org/10.1134/S0965542524700969). A comprehensive comparison of the nested representation and single-certificate complexity theorem remains open. Preserve the earlier note and this correction together.

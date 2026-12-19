# Sharp numerical modulus bound for affine lattice obstructions

Date: 2026-12-18. Issue LRA-HEIS121-SHARP. Evidence: analytical proof candidate, independently reconstructed within the research program. Companion to HEIS119 and HEIS120; no new complexity classification or originality certification is claimed.

## Theorem

Let k>=1 be fixed, W>=2 an integer, A an integer k-by-r matrix, B an integer 1-by-r matrix, u an integer k-vector and v an integer. All entries have magnitude at most W. Suppose for some integer x and m>=2, Ax+u=0 (mod m) but Bx+v!=0 (mod m). Then such an x and a prime-power m exist with m=O_k(W^k), independent of r. The exponent k is worst-case optimal.

By the Chinese remainder theorem any witness gives a witness at some prime power dividing m. Define J=[A u], M=[A;B] and K=[A u;B v]. For each prime p let f_X(e)=log_p |im(X mod p^e)|. Smith normal form gives f_X(e)=sum_i max(0,e-v_p(s_i(X))) over the nonzero invariant factors. The obstruction criterion at p^e is exactly
    f_J(e)=f_A(e) and (f_K(e)>f_M(e) or f_M(e)>f_A(e)).
Indeed the first equality gives a nonempty affine fiber above zero in the first k coordinates. Its size is p^(f_M-f_A). If the fiber has at least two points one has last coordinate nonzero. If it is a singleton, the point is zero precisely when (u,v) is in im M, equivalently f_K=f_M. This argument includes rank zero.

Let ranks mean rational ranks. Always rank J>=rank A, rank M>=rank A, and rank K>=rank M. If rank J=rank A and either rank K>rank M or rank M>rank A, choose a prime p not dividing the product of the nonzero Smith factors across the four matrices (empty product 1). Each such product is a gcd of maximal nonzero minors and is bounded by (k+1)!W^(k+1), independently of r. The classical Chebyshev bound on the product of primes up to a given threshold gives an available prime p=O_k(log W). At e=1 each f_X is its rational rank, yielding a witness.

If rank J>rank A, fix a witness prime and let h be the maximum valuation of a nonzero invariant factor of A or J, with maximum of an empty set zero. For e>=h the difference f_J-f_A is affine with positive slope and nonnegative intercept at h. Thus a witness has e<=h. Every relevant invariant factor divides a nonzero maximal-rank minor of a matrix with at most k rows, so p^e<=p^h<=k!W^k.

Otherwise all four ranks equal rank A<=k. Take h the maximum valuation across the four matrices. For e>=h all three differences in the criterion are constant. A witness with e>h can be replaced by one at h. If h=0 those differences vanish and there is no witness in this case, so the replacement never needs modulus 1. The relevant ranks are at most k; the same minor bound gives p^e<=k!W^k.

## Matching lower bound

For arbitrarily large even W choose a prime p between W^k/2 and W^k by Bertrand's postulate. Write p=sum_{i=0}^{k-1} d_i W^i in base W, with digits 0<=d_i<W. For k>=2 use k-1 integer variables and affine forms
    a_1 = W x_1+d_0,
    a_i = W x_i-x_{i-1}+d_{i-1}  (2<=i<=k-1),
    a_k = d_{k-1}-x_{k-1},
    b = 1.
For k=1 use a_1=p and b=1, with no variables. All coefficients satisfy the bound. The identity sum_{i=1}^k W^(i-1) a_i=p forces any common divisor m>=2 of the a_i to equal p. Solving backwards from a_k=0 gives integral variables with a_i=0 for i>=2 and a_1=p. Thus p is a witness and is the least possible modulus. This gives Omega_k(W^k), and monotonicity in W extends the worst-case order to all sufficiently large W. In particular k=2 gives Theta(W^2).

## Application and scope

In HEIS119/120 the synchronized Heisenberg group path image is an affine lattice only after projection into each finite additive quotient, with a common integer route matrix. The theorem applies to that route matrix. It improves the numerical modulus bound in terms of the maximum entry W of the constructed route matrix, not necessarily in terms of the maximum original edge weight or total transducer input length. The NL and coNP classifications are unchanged. The lower bound here concerns arbitrary affine matrices; it does not assert a matching bound in every transducer encoding.

## Antecedents and limitations

Lipshitz, Some Remarks on the Diophantine Problem for Addition and Divisibility (1981), establishes fixed-constraint arithmetic complexity bounds (the full original text was not inspected in this review). The nonconjugacy certificate for a route reduces to three linear divisibilities m|a(x), m|b(x), m|d(x)-z with 1<=z<m. Hence the compressed polynomial-bit witness is closely related to existing fixed-constraint results and should not be promoted as an independently original arithmetic theorem. See also Defossez, Haase, Mansutti and Perez, Integer Programming with GCD Constraints (2023/2024), https://arxiv.org/abs/2308.13609, and Haase and Mansutti, On Deciding Linear Arithmetic Constraints Over p-adic Integers for All Primes (2021), https://doi.org/10.4230/LIPIcs.MFCS.2021.55.

The distinction is polynomial *numerical magnitude*, rather than polynomial bit length, with a matching exponent for this restricted affine obstruction. Smith normal form, the rank argument, and the prime estimates are classical. Whether the sharp bound is explicitly known or follows from existing quantitative lattice results remains unresolved. Preserve as supporting mathematics, not an independent originality claim.
# Polynomial-input persistence of the windowed Laurent degrees

2026-12-15 | LRA-011-P1-POS. Evidence: internally checked corollary of the arithmetic reductions in [P1 v0.5](2026-12-15-LRA-011-windowed-laurent-roots-v0.5.md), with independent reconstruction of the record-minimum filter and marker decoder. Not externally refereed; novelty unestablished.

## Statement and representation

Fix rank r >= 2 and root order d >= 2. Let K_r = Q((t_1))...((t_r)) with exact rational leaves and arbitrary valid local lower support bounds. Put alpha = omega^(r-1). Let S = Q[[t_1,...,t_r]] carry its exact nonnegative coefficient-array representation, and let P = Q[t_1,...,t_r] carry the represented subspace of S: finite support is promised, not supplied as a list or degree bound.

For either input restriction S or P, the ordinary Weihrauch degrees of nonzero inversion I, zero-totalized inversion Z, and promised d-th roots R (zero included) remain M_alpha, M_(alpha+1), and W_r respectively. Outputs retain the ORIGINAL locally bounded K_r representation; roots need not lie in S or P. In both cases W_r <=_sW R. For S the reverse strong reduction fails as in P1 v0.5. No reverse strong separation for P is asserted.

## Proof

The upper reductions restrict along the computable inclusion S -> K_r, supplying zero bounds at every node. To obtain polynomial lower inputs, first filter any positive enumeration of ordinal tuples: keep its first event and each subsequent strict record minimum, replace other stages by blanks, and retain the stage indices. This is computable from finite prefixes. Lexicographic order on N^(r-1) is a well-order, so there can only be finitely many strict record decreases. The output is empty iff the original is empty, and otherwise has the same least tuple. In particular it preserves every W_r window: a first-coordinate cutoff admits a tuple iff it admits the global minimum. For M_(alpha+1), remove top events first.

For inversion, encode each retained stage s with tuple a by the monomial t_r^(a_0) ... t_2^(a_(r-2)) t_1^s. Each coefficient is decided by a single stage, and no two stages collide. The finite record set yields a polynomial without a supplied degree bound. The published leading-pair decoder recovers the tuple from f and 1/f: dovetail nonzero coefficients with complementary exponents, necessarily leading because the valuations sum to zero; recurse to the outer tuple. For Z, the constant leaf of f Z(f) is exactly 0 or 1, distinguishing the top-only case.

For roots, in each first-coordinate fiber j encode the retained tails by a_j in the lower-rank nonnegative power series ring, with the same stage exponent. Construct
f = sum_j [a_j^d t_r^(3dj) + d a_j^(d-1) t_r^(3dj+1)].
Finite records make each a_j polynomial and only finitely many fibers nonzero. The coefficient of any requested nonnegative vector in a_j^m is a finite convolution over nonnegative summands, with m >= 1, so the name is uniformly computable without knowing the final record. All supplied lower bounds are zero. If j is the first occupied fiber, the leading term is a_j^d t_r^(3dj); the formal binomial series proves the power promise. If no fiber is occupied, f=0.

In any root g, compare its first three coefficients X=g_(3j), Y=g_(3j+1), Z=g_(3j+2). They obey X=epsilon a_j, Y=epsilon and XZ=-(d-1)/2. Indeed the coefficient at outer exponent 3dj+2 of f vanishes, so d X^(d-1) Z + binom(d,2) X^(d-2) Y^2=0. The only possible root-of-unity factors epsilon are rational, with epsilon=1 for odd d and epsilon=+/-1 for even d. Earlier markers vanish. The root-only decoder scans the constant rational leaf of g_(3i+1), i=0,...,N; no marker means an empty window. Otherwise complementary leading pairs of X,Z recover the least tail of the first occupied fiber. Loose local bounds suffice for the finite complementary-exponent intervals. This is a strong reduction and works with polynomial input.

For S, the uncountably many distinct dth powers of 1+sum_{i>=1} b_i t_r^i (binary b_i) still belong to S, while W_r has a countable range and a canonical-name realizer. A strong postprocessor cannot return roots of all these distinct inputs. The same argument does not apply to countable P.

## Boundaries

A complete finite support list or a supplied global coordinatewise upper bound instead makes the finite input coefficients inspectable, allowing zero testing, valuation and the factor/binomial algorithms without the ordinal oracle. Finite support as a promise is not such metadata.

Neither output polynomiality nor globally coordinatewise bounded Laurent output is generally possible. In rank two, (x+y)^(-1) = sum_{n>=0} (-1)^n x^(-n-1)y^n, and every dth root of x^d+y is a rational root-of-unity multiple of x sum_{n>=0} binom(1/d,n)x^(-dn)y^n. Their inner exponents are unbounded below. The examples embed at higher rank. A unit with nonzero constant rational coefficient is a more restrictive, computable case. Bare bilateral arrays without lower bounds are different: 1+t^m and 1+t^(-m) converge coefficientwise to 1, but their product's constant coefficient is 2.

## Attribution

Pauly and Steinberg, *Comparing Representations for Function Spaces in Computable Analysis*, Theory Comput. Syst. 62 (2018), [DOI](https://doi.org/10.1007/s00224-016-9745-6), already distinguish subspace and explicit polynomial representations and classify degree/zero information. J. van der Hoeven, *On the complexity of polynomial reduction* (2012 manuscript), [section 3.2](https://www.texmacs.org/joris/sparsered/sparsered.html), gives effective iterated Laurent arithmetic with coefficient-field zero tests. The narrower corollary here is persistence of the P1 ordinal and window degrees for finite-support promises via record filtering. No claim that polynomial representation effects, ordinal well-foundedness, or the underlying Laurent operations are novel.

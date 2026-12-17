# Degree metadata for exact promised polynomial powers

2026-12-16 | LRA-011-P1-N4-BOUND71. Evidence: elementary proof candidate, ordinary equivalence independently reconstructed; strong refinement awaits independent review. Companion to [P1 v1.0](2026-12-16-LRA-011-P1-N4-CHAIN70-windowed-laurent-roots-v1.0.md), pinned at commit 34de78c57d0d7f2c13586e9483a532178d52c6b4. No external refereeing or originality claim.

## Statement and interfaces

Fix an integer d>=2. D_d takes an exact rational coefficient stream of a nonzero univariate polynomial F promised to be a dth power in Q[t], with no supplied upper degree bound, and returns any natural B>=deg F. Bound takes a positive enumeration (blanks and repetitions allowed) of a finite subset U of N, possibly empty, and returns any natural upper bound on U. Discrete outputs have canonical names. C_N denotes negative-information closed choice on N.

Then D_d equiv_sW Bound equiv_W C_N, and D_d <_sW C_N (the latter inequality is strong strictness, not ordinary strictness). For the R_P and W_r of P1 v1.0 with r,d>=2, R_P equiv_W W_r <_W D_d, but D_d and R_P are strongly incomparable; likewise D_d and W_r are strongly incomparable.

## Strong equivalence

For D_d <=_sW Bound, enumerate the exponents of nonzero coefficients of F, using exact rational access. Any returned bound is a degree bound; the decoder need not see F.

For Bound <=_sW D_d, filter the enumeration to strictly increasing record maxima, including the first nonblank event even if its value is zero. At every retained event a at stage s>=0 put a coefficient 1 at exponent s+a+1 in P, with P's constant coefficient 1. Set all other coefficients to zero. These exponents are strictly increasing, and there are finitely many because U is finite. At exponent j>0 inspect only stages 0,...,j-1, checking record status and s+a+1=j. Thus each coefficient is computable, without knowing when the final record arrives. The empty enumeration gives P=1. Supply F=P^d by finite convolution. If U is nonempty its largest value occurs as a record, and deg P>=max U. Since deg F=d deg P, floor(B/d) bounds U, including the empty case. This decoder is independent of the enumeration.

## Ordinary degree and strong separation

Bound equiv_W C_N is established; for completeness, exclude every candidate smaller than a witnessed member of U to reduce Bound to C_N (in fact strongly). Conversely, for a negative enumeration of a nonempty S subset N, let a_s be the least natural not yet excluded after s stages. The sequence stabilizes at min S. Enumerate the positive stages at which a_s changes, a finite set. A bound B on these stages permits replay through B and returns a_B in S, using the original input. This proves ordinary equivalence.

C_N cannot strongly reduce to Bound: every pair of finite sets has a common valid upper bound. Choose input instances S={0} and S={1}; for any two queries a realizer can use a common canonical bound answer, which would force the same output from an input-free decoder. The contradiction also proves C_N not<=_sW D_d.

P1's W_r <_W M_(alpha+1), alpha=omega^(r-1), is a theorem dependency, not proved anew here. The latter minimum problem is ordinarily reducible to C_N: start from an initial sentinel, update at strict decreases of witnessed minima, enumerate the finite set of update stages and bound them; replay the input to that stage (including the sentinel when appropriate). Hence W_r <_W C_N, and P1's R_P equiv_W W_r gives R_P <_W D_d. The reverse strong reduction D_d <=_sW R_P is impossible by this ordinary comparison. In the forward direction two distinct promised polynomial powers (e.g. 1 and 2^d) have disjoint sets of roots, and any two D_d queries have a common bound answer. The same common-answer argument rules out R_P <=_sW D_d. For W_r use the all-blank stream and one with a zero tuple event, which have distinct unique outputs. This proves the two incomparabilities.

## Interpretation and limitations

Supplying a degree bound is not a harmless preprocessing operation on a finite-support promise. The standard boundedness problem is already enough to characterize the missing metadata, even with exact coefficients and the perfect-power promise. Ordinary comparisons must not be substituted for strong ones. This note does not classify changed root-output representations, multivariate box metadata, or polynomial roots supplied as finite lists.

Prior art: Pauly and Steinberg, *Comparing Representations for Function Spaces in Computable Analysis*, Theory of Computing Systems 62 (2018), 557–582, [DOI](https://doi.org/10.1007/s00224-016-9745-6), Lemma 1 (Bound and closed choice) and Theorem 5 (degree bounds of polynomials under analytic-function representation). Their boundedness equivalence is established background. The exact-stream promised-power reduction is an elementary specialization; the strong comparisons use standard common-answer obstructions. No independent originality is claimed. The P1 ordinary strict comparison is conditional on the cited internally checked manuscript. No computational tests are necessary for these elementary reductions.

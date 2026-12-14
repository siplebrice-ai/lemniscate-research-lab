# Cauchy leaves and the output-representation boundary
LRA-028 | 2026-12-14 | Cauchy-to-Cauchy result internally reconstructed; mixed-output result new proof candidate, awaiting adversarial audit. Ordinary Weihrauch reducibility. No originality claim.

Let K_0=Q and K_r=K_(r-1)((t_r)), r>=1, with the independent integer lower bounds and recursive coefficient queries of [manuscript v1.1](../manuscript/2026-12-14-LRA-004-information-valued-arithmetic-v1.1.tex), §2. Change only the rank-zero representation: a fast real Cauchy name is promised to denote a rational, but its exact rational code is not given. Write I_r^C and Z_r^C for reciprocal on nonzero elements and reciprocal extended by zero, with Cauchy names on both sides. Write M_gamma for the minimum of a nonempty positive enumeration below gamma, with discrete ordinal output.

## Cauchy input and Cauchy output
I_r^C =_W M_(omega^r), and Z_r^C =_W M_(omega^r+1).

Upper: dovetail every legal leaf and semidecide nonzero via a certified positive distance from zero. Enumerate the full r-tuple of exponents, normalized by subtracting the supplied bound at each node. This preserves lexicographic order since the first differing coordinate shares its parent. Its least tuple recovers the entire valuation. Given that path, inversion uses the usual recursive leading-coefficient inversion and finite convolution, now computable on Cauchy leaves with promised nonzero leading rational. For totalization add the terminal ordinal omega^r; it wins exactly when the input is zero.

Lower: for each tuple b in N^r, put coefficient 2^(-s-1) if b first appears at stage s>=0, otherwise zero. A precision-n leaf query examines the first n stages; an unseen later witness is at most 2^(-n-1). All coefficients are rational and all bounds zero. The valuation is the least tuple. From A and reciprocal B compute ct((t_j partial_j A)B), equal to the integer valuation coordinate by the manuscript's Euler derivative identity. Cauchy arithmetic, differentiation and coefficient extraction are computable because all convolutions at a requested leaf are finite recursively. Round with error <1/3. In the zero extension ignore the terminal candidate in A and distinguish ct(AZ(A))=0 from 1 before decoding the valuation.

## Cauchy input and exact discrete rational output
Let I_r^(C,disc), Z_r^(C,disc) require exact rational codes at every output leaf. Candidate theorem, for every fixed r>=1:
I_r^(C,disc) =_W Z_r^(C,disc) =_W lim,
where lim takes a sequence of Baire-space points eventually constant in each discrete coordinate.

Upper: in one parallel limit request, determine the exact rational code of every input leaf and the full valuation (with a temporary top sentinel). For each leaf enumerate rational candidates without repetition and eliminate a candidate whenever a Cauchy approximation certifies inequality; the smallest-index uneliminated candidate stabilizes to the true rational. For the valuation use the running least witnessed nonzero normalized tuple, initially the sentinel; it stabilizes by well-foundedness. For a zero input it stays at the sentinel. These coordinates are prepared independently from the original names, not by sequential limit calls. Once the outputs of this single lim are known, the exact-leaf input name and its valuation are available, and the manuscript's finite recursive inverse computes an exact output name. In the zero case return zero.

Lower: given countably many binary streams p_n, define c_n=2^(-s-1) for the first marked event s, or 0 if none. Set B=1+sum_(n>=0)c_n t_r^(n+1), with constant inner coefficients. Its valuation is identically zero, so A=B^(-1) has a computable Cauchy name by the inverse recurrence. Either inverse oracle, even on its nonzero domain, returns B with exact discrete rational leaves. Test each c_n for zero to obtain all LPO answers. Countable parallel LPO is lim (see [LRA-016](2026-12-14-LRA-014-audit-and-countable-parallelization.md) for the direct reduction).

The Cauchy-to-Cauchy result raises the ordinal exponent by one relative to the original exact-leaf inversion theorem. Requiring exact output from approximate input instead reaches the countable limit degree, already at rank one. The mixed-output result has not yet been independently checked. Neither result classifies the differential solver with Cauchy leaves: finding exact rational matrix ranks, roots or consistency remains a separate problem.

## Context
Pauly and Steinberg, [Comparing representations for function spaces in computable analysis](https://doi.org/10.1007/s00224-016-9745-6), Theory Comput Syst 62 (2018), 557–582, provides the general representation comparison framework. Brattka and Gherardi, [Effective choice and boundedness principles](https://arxiv.org/abs/0905.4685), provides the parallel LPO/limit context. These references do not establish priority for the present Laurent-specific deductions. External review outstanding.

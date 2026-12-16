# Scoped post-release errata and clarifications

2026-12-16 | LRA-038-N3-ERR58. Evidence: exact source inspection of the pinned manuscripts; internal proof review. No change to theorem degrees or existence criteria. Preserve prior versions.

## P1 v0.7

Source: [pinned v0.7](https://github.com/siplebrice-ai/lemniscate-research-lab/blob/e14c68eada7eb9363d9a8561e3a157fdd2d450a5/foundations/2026-12-16-LRA-011-windowed-laurent-roots-v0.7.md).

* In Scope and prior art, Additional references, the correct title of Brattka–Gherardi arXiv:1809.00380 is [Weihrauch goes Brouwerian](https://arxiv.org/abs/1809.00380), v3, 6 August 2020, not “Completion of choice”. The URL remains correct.
* In Polynomial-input restriction and strong separation (v0.6), replace “exact nonnegative rational coefficient arrays and zero lower bounds” by “exact rational coefficient arrays indexed by nonnegative exponents, with zero lower bounds”. The domain is Q[[t_1,...,t_r]], which allows negative rational coefficients. This clarification restores the intended ring domain, not a positivity restriction. It was already identified in an earlier release erratum; it recurs because this section was carried forward verbatim.
* The notation C_delta in the completion section is completed ordinal minimum; the conventional C_N benchmark is negative-information closed choice on the naturals, not C_omega in that notation.

## P2 v0.8

Source: [pinned v0.8](https://github.com/siplebrice-ai/lemniscate-research-lab/blob/aa0b34e1f6f53a63d6ba9bc1b4f89613de338b5f/geometry/2026-12-16-LRA-034-natural-fractional-inversion-v0.8.md).

In the necessity proof of the compact finite-PL criterion, the displayed restriction L_B C_q|_{M(A)} must be read as L_B C_q|_{W_A intersect M(A)} since C_q has domain W_A. The criterion's intended scope is unchanged. The moving identity refers to canonical identification of corresponding support coordinates, not equality of the original pullbacks before the collision hypothesis. For the final all-arrow step of the normalization lemma, it suffices to factor f:B→X through its pointed image and compose the two verified whole-arrow naturality identities; any equal-total-size quotient or inclusion is a bijection. Representative objects are transported by relabelings, with independence of chosen isomorphism guaranteed by relabeling equivariance.

## P3 scalar v0.7

Source: [pinned scalar v0.7](https://github.com/siplebrice-ai/lemniscate-research-lab/blob/8dc2d264a4e48e3afc952bfb3bafd1cd454e15b6/foundations/2026-12-16-LRA-032c-P3-N3-REL57-scalar-sharp-support-v0.7.md).

Clarifying the existing reserved-annulus proof: fair rounds advance pointwise tests for reserved and live labels as well as square jobs; a cached deletion may be emitted only after its insertion; a zero-length batch commits immediately after its gate passes. No equality or stabilization oracle is used. At most N historical insertions occur, so prioritizing insertion batches cannot starve a pending deletion indefinitely, provided the implementation advances all tests fairly and drains the finite deletion queue when eligible.

These are corrections of wording, notation and proof presentation, not new classifications. No external review or originality claim.

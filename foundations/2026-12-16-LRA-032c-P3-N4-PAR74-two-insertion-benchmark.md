# Two historical insertions: a binary benchmark for scalar quotient support

2026-12-16 | LRA-032c-P3-N4-PAR74. Evidence: explicit effective reductions and continuous separation arguments, independently internally reconstructed; not peer reviewed. No priority claim. Supplement to [scalar v0.7](2026-12-16-LRA-032c-P3-N3-REL57-scalar-sharp-support-v0.7.md) (commit 8dc2d264a4e48e3afc952bfb3bafd1cd454e15b6). The arithmetic equivalence used below is a dependency, not reproved here.

## Definitions and theorem

A_2 takes an infinite event stream with at most two historical insertions (labels 1,2 in insertion order), at either historical extreme, permanent deletions, blanks and a nonempty final live set. Intermediate empty sets are permitted. Its discrete answer is the final leftmost live label. Each stage carries at most one event. Par_2 takes a binary stream containing at most two ones and returns their parity. LPO returns 1 if a binary stream contains a one, 0 otherwise. XorLPO returns the XOR of the two LPO answers, not the pair. M_3 returns the minimum of a nonempty positive enumeration of {0,1,2}, with blanks. All discrete answers use the usual natural-number representation.

Then A_2 ≡sW Par_2 ≡sW XorLPO, and LPO <W A_2 <W M_3 ≡W LPO × LPO. By scalar v0.7, QSharp at fixed N=2 is ordinarily equivalent to Par_2, but Par_2 <sW QSharp. No assertion is made for N>=3.

## Effective reductions

Maintain guess 1 initially, update to the leftmost live label when nonempty, and hold during emptiness. The only possible nontrivial successive guesses are 1,2,1: label 2 can become leftmost once, and returning to 1 requires deletion of 2 while 1 survives. If 1 has already been deleted, the final-nonempty promise prohibits deleting the remaining label 2. Emit one on a change and zero otherwise. The final label is one plus parity. Conversely insert 1, on the first one insert 2 on its left, on the second delete 2; buffer events and serialize them. Label minus one recovers parity. For the two independent LPO inputs, emit one per first witnessed one, buffering simultaneous witnesses. Conversely flag the first and second witnessed ones in separate streams. All four postprocessors need only the oracle answer.

LPO reduces strongly to Par_2 by emitting just the first witnessed one. Par_2 reduces strongly to M_3 by enumerating 2 initially, then 1 on the first one and 0 on the second, taking parity of 2 minus the result. M_3 reduces ordinarily (indeed strongly) to LPO × LPO via the threshold flags for an entry <=1 and an entry 0. Conversely enumerate 2 minus the running number of witnessed flags; given its minimum, replay the original inputs to determine the positive flag if the count is one. This last decoder is ordinary, not claimed strong.

## Continuous strictness

Fix canonical discrete answer names, even when processors may depend on input names. Suppose Par_2 reduces ordinarily and continuously to LPO. At the zero stream the target bit must be zero: otherwise preserve its finite positive witness and the finite input prefix of the decoder, then append a late one, forcing a wrong answer. Preserve the decoder prefix for bit zero, append one late one, and the target bit must now be one. Preserve this positive witness and the decoder prefix for bit one, then append a second late one; parity is now zero but the decoder still returns one.

For M_3, suppose a continuous ordinary reduction to any single-valued binary-output problem exists. Start with an enumeration of 2 only. Fix the finite decoder prefix for its actual oracle bit b, which returns 2. Extend with a late 1, forcing bit 1-b and decoder value 1; preserve both finite prefixes and append a late 0. Neither bit can return 0. This is a contradiction. These arguments use legal source names and no extensionality assumption about name processors.

Both Par_2 and M_3 have discontinuity level three: the successive nonempty derivatives for parity are the full legal domain, streams with at most one one, then the zero stream; for minimum they are the full domain, minima >=1, then minima >=2. Thus equal levels do not imply ordinary equivalence.

For the strong comparison with the arithmetic output, scalar v0.7 proves A_2 <=sW QSharp. A canonical realizer of A_2 has two possible answer names, so no input-independent decoder can recover every integer QSharp value (already realized by P(z)=z-B under the stated lag construction). This also excludes the reverse reduction to Par_2.

## Attribution and limits

The binary benchmark is an elementary specialization of established finite mind-change and difference-hierarchy machinery. On the promised event domain, label 2 is the difference U minus V, where U witnesses 2 becoming leftmost and V witnesses its subsequent deletion, so V is contained in U and both are effectively open. See de Brecht, *Levels of discontinuity, limit-computability, and jump operators*, arXiv:1312.0697 (2013), Definition 22 and Proposition 23, p.11, https://arxiv.org/pdf/1312.0697 (attributing the connection to Hertling and Selivanov). That proposition is a topological characterization, not itself an effective reduction for this arithmetic oracle. The representation-sensitive scalar realization, rather than the abstract binary classification, is the candidate contribution.

The historical insertion cap cannot be replaced by a cap on simultaneous live labels: deleting a sole label and inserting a fresh one can repeat arbitrarily often under a live cap of one. No new numerical experiment is needed for these proofs. This supplement does not replace the canonical scalar manuscript or settle literature priority.

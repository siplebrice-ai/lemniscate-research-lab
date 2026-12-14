# Variable-rank ordinal minima and order asymmetry

**LRA-020, 2026-12-14.** Independently reconstructed internal proof of the candidate in [LRA-018](2026-12-14-LRA-018-finite-stopping-and-rank-choice.md); unrefereed, priority unestablished. Algebraic interpretations depend on the specified Laurent coefficient-name reductions.

## Definitions and theorem

For an effectively coded ordinal gamma, M_gamma takes a positive enumeration (allowing blanks and repetitions) of a nonempty subset of gamma and returns its least member as a discrete code. All reductions are ordinary Weihrauch; F ⋆ G uses G first. Put U equal to the tagged coproduct of M_(omega^k), k >= 1.

Then U ≡ M_(omega^omega). For each positive finite a,

- U ⋆ M_(omega^a) ≡ M_(omega^(omega+a));
- M_(omega^a) ⋆ U ≡ U.

The first degree is strictly larger than the second. For d positive fixed universal rounds the degree is M_(omega^(omega*d)); for positive finite d supplied as part of the input it is M_(omega^(omega^2)). In contrast, if all finite rank tags and the number of rounds are supplied before any oracle call, the uniform problem has degree U. Arbitrary answer-dependent terminating dialogue has degree C_N, strictly above all these ordinal minima.

## Effective product proof

For positive exponents lambda, mu < omega^2, write beta=omega^lambda and alpha=omega^mu. Encode exponents as pairs (k,n) for omega*k+n and an ordinal below omega^(omega^2) as a descending finite sequence of triples (k,n,c), with positive coefficient c. Zero is the empty sequence. Comparison is lexicographic. Encode x<alpha, y<beta as beta*x+y by replacing each exponent xi in x by lambda+xi, then appending the terms of y. If lambda=(k,n), xi=(l,m), their sum is (k+l,m) for l>0, otherwise (k,n+m). Decode by splitting at lambda and reversing the shifts: (h,j) maps to (h-k,j) for h>k, else (0,j-n). Thus the lexicographic product is effectively isomorphic to beta*alpha=omega^(lambda+mu).

M_beta ⋆ M_alpha ≡ M_(beta*alpha): for the lower reduction first enumerate occupied first-coordinate blocks, select the least, then restrict the original enumeration to its fiber and select the least second coordinate. For the upper reduction simulate the second query at each successive strict running minimum x of the first query; dovetail the branches, emitting (x,y) only when a valid y is witnessed. Incorrect provisional branches may diverge, emit malformed codes or have no witnesses. The first minimum stabilizes after finitely many strict decreases; its final branch is valid and nonempty by the domain promise. Its least pair precedes all earlier branch pairs. Decode and replay the final postprocessing. No computable stabilization time is assumed.

The tagged union reduction in the forward direction embeds initial segments. Conversely wait for the first witness z, choose k with z<omega^k, then replay and filter. For supplied depth choose d so z<omega^(omega*d): if z=0 take d=1, otherwise its leading exponent omega*k+n gives d=k+1. Iterating the product proves the stated formulas, including noncommutativity because a+omega=omega but omega+a>omega. Predeclared finite tags have computable finite sum; one call at that summed exponent suffices, and a single arbitrary tagged rank supplies the lower bound. These statements are about uniform tagged problems, not arbitrary lattice suprema.

## Strictness and stopping

For a discrete single-valued map on its valid name space, repeatedly take the discontinuity set of its restriction, intersecting at limits. For M_gamma the xi-th derivative consists precisely of names with minimum >=xi, for xi<=gamma: at equality a witness guarantees local constancy on the restriction, while at larger minimum one can append xi after any finite prefix. The first empty derivative is gamma. Continuous ordinary reductions to discrete single-valued problems preserve this rank: inductively the preprocessor maps the xi-th derivative into the target's xi-th derivative, since relative continuity there and continuity of postprocessing would force continuity on the source restriction. Initial segment embeddings give the other direction. This establishes all strict comparisons.

For the finite stopping classification, the transcript argument in LRA-018 applies to U. A finite candidate transcript records each proposed answer, finite membership witness and terminal computation, not an entire infinite name. Enumerate failed bounded checks and transcripts later contradicted by a smaller witness. Closed choice on N supplies a surviving transcript, which is correct by induction on its queries. Conversely LPO reduces to U and finitely many adaptive LPO calls find the first natural never excluded from a negative enumeration. The eventual constant discrete limit is equivalent to C_N and is nowhere continuous on its name domain, whereas every M_gamma here has an empty derivative at gamma. Every M_gamma reduces to C_N by its eventually constant running minimum. C_N is strictly below pointwise Baire limit since a computable input to the latter can have a unique noncomputable output.

## Evidence and literature

The accompanying [exact Python fixture](../experiments/2026-12-14-LRA-020-ordinal-coding.py) was reported to pass 64,016 assertions, covering coding, order, filtering and provisional branches; these finite tests do not prove the infinite-name argument. Related established frameworks: Brattka–Pauly, [On the algebraic structure of Weihrauch degrees](https://doi.org/10.23638/LMCS-14(4:4)2018); Westrick, [A note on the diamond operator](https://arxiv.org/abs/2001.09372); de Brecht, [Levels of discontinuity, limit-computability, and jump operators](https://arxiv.org/abs/1312.0697). The latter specifically studies ordinal mind-change bounds; compare its jump operators before making any priority claim.

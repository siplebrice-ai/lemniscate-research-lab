# Certified contraction does not make unary stochasticity decidable

**Date:** 2026-12-18. **Issue:** LRA-DISC112-CONTRACT.
**Evidence status:** analytical proof candidate, reconstructed independently by a second internal reasoning pass; not externally reviewed or certified original. Depends on the homogeneous quadratic comparison theorem of Moosbrugger (2026), not on the disputed discrete exact-target simulation of Agarwal–Thakkar.

## Theorem

There exist a fixed rational polynomial map F:[0,1]^m → [0,1]^m of degree at most two, with nonnegative coefficients and sup-norm Lipschitz constant at most 1/2, a fixed rational linear functional h (signed coefficients allowed), and an effective family of rational initial points y, such that deciding whether the unary weights w_n=h(F^n(y)), n≥0, form a probability distribution is Π^0_1-hard. On the effective input encoding below the decision set is Π^0_1-complete. Every input in that encoding has signed sum exactly 1 and a uniform computable absolute-convergence bound.

## Proof

Moosbrugger, arXiv:2612.22225v1, Corollary 2 and section 4, constructs comparison-undecidable polynomial iteration for a fixed universal counter machine. The homogeneous degree-16 construction followed by its four-stage quadratic pipeline gives a fixed homogeneous quadratic P with nonnegative integer coefficients, fixed coordinates i,j, and a computable nonnegative integer initial vector x(c) from a machine configuration c. The machine halts precisely if (P^n(x(c)))_i>(P^n(x(c)))_j for some n≥0. The pipeline is initialized with the successive intermediate stages as in the cited proof; its first block samples the original sequence without missing any comparison. Write g(u)=u_j-u_i.

Let S=max(1,max_i sum of coefficients of P_i), and λ=1/(4S). On the unit cube each quadratic monomial has sup-norm Lipschitz bound 2, so λP has bound 1/2 and vanishes at 0. Define, for two d-dimensional blocks u,v and scalar blocks r,s,

    F(u,v,r,s) = (λP(v), u/2, s/2, r/2),
    h(u,v,r,s) = g(u) + 2s - 2g(v).
    y(c) = ( x(c)/(4 max(1,||x(c)||∞)), 0, 3/4, 0 ).

All coefficients and inputs are rational, F preserves the cube and its Lipschitz bound is 1/2. The output is linear but not nonnegative by syntax. At time 2n the state is (u_n,0,r_n,0), where r_n=(3/4)4^{-n}; at time 2n+1 it is (0,u_n/2,0,r_n/2). Hence u_{n+1}=(λ/4)P(u_n), so u_n is a positive scalar multiple of P^n(x(c)) by homogeneity. Its norm is at most (1/4)4^{-n} (apply the two Lipschitz steps to the vector blocks). Consequently |g(u_n)|≤(1/2)4^{-n}<r_n.

The successive outputs are

    w_{2n}=g(u_n),    w_{2n+1}=r_n-g(u_n).

The odd output is strictly positive. All even outputs are nonnegative exactly when the machine never halts. Every pair sums to r_n; Σ r_n=1. Moreover |w_{2n}|+|w_{2n+1}|≤(7/4)4^{-n}, so the absolute tail after the first 2N outputs is at most (7/3)4^{-N}. The signed normalization and convergence promises thus hold on both halting and nonhalting inputs. Exact rational evaluation enumerates negative hits, making nonnegativity co-r.e.; composed with the computable configuration encoding this gives Π^0_1-completeness. ∎

## Literature and scope

- Marcel Moosbrugger, *Positivity Is Undecidable for Polynomial Maps*, 14 Dec 2026, https://arxiv.org/abs/2612.22225, §4 (pp. 12–13): provides the decisive homogeneous comparison mechanism. Scaling that mechanism into a contracting cube alone is a direct corollary, not an independent originality claim.
- Smayan Agarwal and Aalok Thakkar, *Stochastic Languages at Sub-stochastic Cost*, 22 Oct 2025, https://arxiv.org/html/2510.19276v1, Definition 5 and §7 Problem 1: asks whether contraction may give a decidable nonlinear fragment. Their model allows real-valued signed output; their efficient affine result imposes nonnegative syntax. The theorem above negates contraction alone on a forward-invariant compact domain even with certified exact total mass. It does not settle every possible strengthening of the question (e.g. globally contractive maps on all of R^m, or nonnegative-by-construction output with exact normalization as the only test).
- Laure Daviaud and Andrew Ryzhikov, MFCS 2023, https://doi.org/10.4230/LIPIcs.MFCS.2023.40: universality for certain small-register linear automata; not a unary, exactly normalized contractive comparison result in the stated form.

The proposed novelty delta is the simultaneous unary, single-map, quadratic, strict-contraction and exact signed mass-one constraints, supplied by an alternating pair construction. This is a short reduction from the recent comparison theorem, not a claim to have invented polynomial undecidability. A prior equivalent normalized unary reduction, or a direct antecedent covering all these constraints, defeats the novelty hypothesis. Searches were targeted, not exhaustive; independent external proof and literature review remain necessary. No claim about exact-zero orbit hitting is made.

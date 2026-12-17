# Commutative polynomial realization for binary alphabets at finite observation degree

2026-12-17 | LRA-DISC-001-BINARY80 | Analytic proof candidate, independently reconstructed internally. No external refereeing or priority claim. Extends [FINITE79](2026-12-17-LRA-DISC-001-FINITE79-dynamic-quotients-and-prime-degree.md); its prime-degree construction (section 3) has also passed a separate internal proof review, with held-out blocks preceding residues as specified there.

## Theorem and conventions

Let R=Q[x_1,...,x_d], K=Frac(R), q in Q^d, F in R. Let a finite alphabet act by dominant polynomial maps with injective pullbacks alpha_a:K->K preserving R. Write alpha_uv=alpha_u alpha_v; the output is f(w)=alpha_w(F)(q). Assume the reachable orbit of q is Zariski dense and f is invariant under permutations of the input. Put A=Q[alpha_w(F):w in Sigma*] and L=Frac(A), and assume N=[K:L] is finite. If the alphabet has at most two letters, an equivalent finite rational polynomial realization exists in which each register is permutation invariant. No finiteness of the transition morphisms or prime-degree assumption is required.

Density implies same-Parikh pullbacks agree on A: for a prefix p and suffix t, their difference applied to alpha_t(F) vanishes at the state reached by p, by invariance of f. Extend to L by injectivity. Each pullback preserves L. For any count vector there are at most N different word embeddings of K, since all extend the same embedding of L and K/L is finite separable.

## Stabilized relative images (arbitrary finite alphabet)

Define J_a=L alpha_a^k(K) for k sufficiently large, inside K. The fields descend; equality of two successive fields persists by applying L alpha_a(-), since alpha_a(L) is contained in L. Finite extension degree forces eventual equality. In particular L alpha_a^m(J_a)=J_a for every positive m.

For distinct a,b, let S(i,j) be the set of distinct word embeddings with i copies of a and j copies of b and no other letters. Prepending a fixed word injects any such fiber into the translated fiber: left cancellation holds by injectivity. Thus the integer cardinality is nondecreasing in each coordinate and at most N. It reaches its maximum at some (i0,j0), and is constant on the upper orthant. Fix p with L alpha_a^p(K)=J_a. Choose m beyond the stabilization thresholds such that both (m,m) and (m-p,m) are in this orthant. The injection t -> alpha_a^p t between these fibers is bijective. Hence alpha_b^m alpha_a^m = alpha_a^p t for some t. Taking relative images, using alpha_b^m(L) subset L, gives L alpha_b^m(J_a) subset J_a and also subset J_b. Interchange a,b and take one common sufficiently large m for all ordered pairs in the finite alphabet.

Write U_a=alpha_a^m. We have U_b(J_a) subset J_a intersect J_b (including a=b), and L U_a(J_a)=J_a.

## Commuting block restrictions

Set P=lcm(1,...,N). On J_a, the N+1 maps U_a^i U_b^P U_a^(P-i), i=0,...,N, agree on L and there are at most [J_a:L] possible extensions. Two coincide, i<j. Cancel the common left U_a^i by injectivity. Cancel the common right U_a^(P-j) on J_a: its image generates J_a over L, and the two remaining maps agree on L. Hence U_b^P U_a^(j-i)=U_a^(j-i) U_b^P on J_a. Since j-i divides P, B_a=U_a^P and B_b=U_b^P commute on J_a. The symmetric proof gives commutation on J_b, and therefore on the compositum J_a J_b. The restrictions are well-defined because the relevant fields are invariant. This does NOT assert global commutation on K.

## Binary finite algebra and realization

For Sigma={a,b}, put D=Q[B_a(x_i),B_b(x_i):1<=i<=d]. Both block maps preserve D because B_c(D) is contained in B_c(R), itself contained in D. Moreover D is contained in J_a J_b, so the restrictions commute. This is an explicit finite stable algebra, not an assumption that R intersect L is finitely generated.

Let M=mP. Maintain the values of the displayed generators h_i of D, initialized at h_i(q), and one-hot modulo-M residue counters and Boolean first-block flags for both letters. On a wrap, apply the polynomial update expressing B_c(h_i) in the generators only if the old flag for c is set. Otherwise set it and skip the update. Rotate counters on each corresponding input. All updates are polynomial: a conditional change from y to P_c(y) uses y'=y+e(P_c(y)-y) with e the product of the old flag and wrap indicator. Simultaneously rotate the counter and set the flag on a wrap.

For n_c occurrences of letter c, the generator state is evaluation at q after commuting restricted block pullbacks with exponents max(floor(n_c/M)-1,0). Thus each coordinate is a commutative series. For each fixed flag/residue pattern with at least one set flag choose a word v consisting FIRST of one M-block for each set flag in a fixed order, THEN the residual word. Its first block c forces alpha_v(F) into B_c(R) subset D, so it is polynomial in h_i. Evaluate this polynomial in the stored generator state; the result equals f(w) by Parikh invariance. If no flag is set, the word has bounded counts, and one selects the rational constant alpha_v(F)(q). Finite selectors use products of matching one-hot counter entries and flag/complement factors. The output can be appended as a designated register with update obtained by substitution of next-state polynomials. The construction includes the empty word and does not require polynomial updates to commute off the reachable state variety.

The unary case follows immediately from the definition of commutativity.

## Boundaries and antecedents

For three or more letters the pairwise result only guarantees commutation on J_a J_b, not on every J_c. Thus the binary choice of D is not generally justified. The full problem also includes nondominant transitions, nondense reachable orbits and observation fields of smaller transcendence degree. No algorithm to find a uniform block length or decide the hypotheses is asserted.

- Lorenzo Clemente, [Open Problem 25.5](https://automata.exchange/25.5-commutative-polynomial-automata-series/), July 1, 2025: the commutative-register realization problem.
- Clemente, [The commutativity problem for effective varieties of formal series](https://arxiv.org/abs/2503.21697), March 27, 2025: decision of commutativity, not the stated realization.
- Eduardo Sontag, [Discrete-time polynomial systems with inputs and outputs](https://arxiv.org/abs/2609.36423), September 29, 2026: established observation-field and realization theory; FINITE79 and ATTR78 discuss Lemma 7.3 and Proposition 7.3 of the author manuscript.
- Shigeru Kuroda, [Hilbert's fourteenth problem and algebraic extensions](https://arxiv.org/abs/1803.08002), 2018: established finite-generation obstructions, including quadratic extensions.

Finite separable embedding counts and composita are classical. The contribution candidate is their use with stabilization of Parikh fibers by left cancellation to construct commuting restricted blocks and an explicit finite polynomial realization at arbitrary finite observation degree for binary alphabets. A limited literature search has not established priority or excluded an equivalent known semigroup construction. Independent internal proof reconstruction is not human specialist refereeing. No finite computational tests are used as proof.

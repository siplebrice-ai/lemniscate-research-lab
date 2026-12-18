# Uniform six-dimensional trace separation of positive free-group words

Date: 2026-12-18. Issue: LRA-DISC117-TRACE6. Evidence: analytical proof candidate, independently reconstructed from the cyclic-gap method; originality and external review pending. Companion to [DISC117-DECK6](2026-12-18-LRA-DISC117-DECK6-coordinator-reconstruction.md) and [DISC117-SST](2026-12-18-LRA-DISC117-SST-coordinator.md). The new representation-theoretic application arose in the geometry track's DISC117 originality investigation.

## Theorem

Let A be a finite alphabet and F(A) the free group on A. For positive words u,v in A*, including the empty word, the following are equivalent:
1. u and v differ by a cyclic shift (equivalently they are conjugate in F(A)).
2. tr rho(u) = tr rho(v) for every homomorphism rho:F(A) -> SL_6(C).

Moreover there exists one homomorphism rho:F(A) -> SL_6(C) simultaneously separating every pair of distinct positive-word cyclic classes. The same statements hold in every dimension d >= 6. No assertion is made for arbitrary signed words or dimensions 3 through 5.

## Proof

Encode symbols by distinct positive integers b(a). For a positive composition m=(m_1,...,m_r) of total size at most six, use r commuting indeterminates z_1,...,z_r and t. Set
  C_m(a) = diag(z_1,...,z_r) + t sum_{j=1}^r binom(b(a),m_{j+1}) z_{j+1} E_{j,j+1},
where indices are cyclic. At r=1 the two contributions are added in the single diagonal entry. Write C_m(w) for the ordered product of letter matrices, with empty product I.

For a word w of length n>0, the coefficient of t^r in tr C_m(w) is exactly
  P_m(w;z) = sum_{g_1+...+g_r=n, all g_i>=1} (product_j z_j^{g_j})
              sum_{a in Z/nZ} product_j binom(b(w_{a+s_j}),m_j),
where s_j=g_1+...+g_{j-1}. Indeed a trace term is a closed walk on a directed r-cycle with optional loops. Its t-degree counts advancing steps. Exactly r advancing steps make one circuit; the position advancing into state j is the marked position of label j. Each marked position contributes z_j and each subsequent loop in state j also contributes z_j, up to the next mark. The initial state is uniquely determined by the first marked label in the ordinary linear scan. This is a bijection, including periodic words, repeated gaps and r=1. For n<r there are no such terms. For the empty word the coefficient is zero.

The family of P_m separates positive cyclic classes. The case m=(1) detects length and emptiness using the positive sum of encoded letters. For equal length, each coefficient is a cyclic translated sum of products of binomial polynomials at specified distinct positions. Given a cyclic statistic of order at most six with repetitions, group repeated positions and expand each power x^k in the basis binom(x,j), 1<=j<=k. Order the resulting distinct positions around the circle and use the positive cyclic gaps. Consequently equality of all P_m implies equality of all cyclic statistics through order six. Burudgunte, Valiant and Wang, Lemma 19, proves that integer sequences of a given length with these statistics identical are translates. Injectivity of the encoding recovers the letters. Thus some trace polynomial difference is nonzero for any nonconjugate positive pair.

First suppose u and v have the same multiplicity of each letter. Choose a pattern m with nonzero trace difference. For each letter a, det C_m(a) is a nonzero polynomial, as can be seen at t=0 with all z_j=1. Over C the product of these finitely many determinant polynomials and the trace difference is nonzero. Hence choose a common specialization where every C_m(a) is invertible and the difference is nonzero. For any d>=6 pad by I_{d-r}, obtaining D(a). Padding adds the same d-r to both traces. Choose a nonzero scalar lambda_a satisfying lambda_a^d det D(a)=1. Set rho(a)=lambda_a D(a). This extends uniquely to the free group and lies in SL_d(C). Because the letter multiplicities agree, both evaluated word traces acquire exactly the same nonzero scalar factor; their inequality survives normalization.

If letter multiplicities differ, choose a letter a with different multiplicities and map all other generators to I. Map a to diag(2,...,2,2^{-(d-1)}), with d-1 copies of 2. The trace at multiplicity j>=0 is (d-1)2^j + 2^{-(d-1)j}, which strictly increases for j>=0 when d>=2 (the positive increment is at least d-1 and the magnitude of the negative increment is less than 1). Therefore these words are also separated, including the case of the empty word. Cyclic rotations always have identical traces by the trace identity tr(AB)=tr(BA).

For simultaneous separation, the representation space is the finite product SL_d(C)^|A|. It is a connected complex manifold and a Baire space. Each distinct cyclic pair defines a proper closed analytic zero set of the trace difference, with empty interior by the identity theorem; properness follows from the pairwise proof. There are countably many pairs. Their union cannot cover the representation space. Any point outside it gives the required homomorphism. QED.

## Significance and exact boundary

Lawton, Louder and McReynolds, Decision problems, complexity, traces, and representations, Groups Geom. Dyn. 11 (2017), 165-188, https://doi.org/10.4171/GGD/393, Section 4.3, Conjecture 2 (also https://arxiv.org/abs/1312.1261, v3 pp. 12-13), propose that nonconjugate SL_d-trace-equivalent pairs exist if and only if such pairs exist among positive words. The theorem above would rule out the positive-word side for all d>=6. In these dimensions their conjecture would therefore be equivalent to the absence of arbitrary signed trace-equivalent pairs, not proved by the present argument. Their heuristic for removing inverse letters using Cayley-Hamilton does not establish that the leading positive trace terms coincide. In particular the trace polynomial of a product involving inverse letter matrices is not given by the positive-word coefficient argument: inverse matrices introduce terms of multiple t-degrees at a single word position. No uniform separation of all free-group conjugacy classes is claimed.

The central dependency is Burudgunte, Valiant and Wang, New Bounds for Circular Trace Reconstruction, ITCS 2026, Lemma 19, https://doi.org/10.4230/LIPIcs.ITCS.2026.30 (published 2026-01-23), with antecedent Pebody, The Reconstructibility of Finite Abelian Groups, 2004, https://doi.org/10.1017/S0963548303005807. Cyclic reconstruction and generic avoidance arguments are established mathematics. The prospective novelty is the bridge to fixed-dimension trace separation of all positive words, with a dimension independent of length and alphabet size, and its consequence for the positive-pair conjecture. An equivalent result already in matrix-invariant or free-group trace literature would defeat the originality claim. The conjecture and six-statistic lemma have been inspected; a targeted search is not a proof of priority. Independent scrutiny of the trace coefficient identity, normalization, and closest invariant-theoretic antecedents remains necessary.

## Supporting computational consequence

Using the same r-by-r polynomial matrices (rather than enlarged block matrices) in the copyless SST argument gives the block-multilinear lift dimension (1+r^2)^k <=37^k, and hence a counterexample of at most S*37^k-1 transitions, for S product control states and k total registers, under global copylessness and individually copyless final outputs. Work over Q(z_1,...,z_r,t); all entries are effective polynomials. The terminal tests are differences of traces, linear in the lift, and the reachable-span proof in the SST companion applies unchanged. This is a supporting bound, not a separate claim to a new complexity class. The original companion's 1765^k bound remains valid.

# Elementary folds suffice for the compact PL collision test

LRA-034-P2-FOLD49 | 2026-12-15. Evidence: independently internally reconstructed proof, conditional on the compact criterion and triangular normalization lemma in [P2 v0.7](2026-12-15-LRA-034-natural-fractional-inversion-v0.7.md) (blob 63b033029cc49e10e14c4e34903f13df4ca3da6b). No claim of originality, external review or arbitrary equivariant root classification.

Let E be a reduced contravariant finite-dimensional real linear functor on a finite product of categories of finite pointed sets, with continuous natural linear action of a compact Hausdorff group G. For each nonanchor label b in B, let e_b:B→B collapse b to its anchor. The commuting idempotents E(e_b) define the full-support projector P_B = product_b (1-E(e_b)), with image W_B. Write M(B) for the kernel of the Haar projector for G's identity component. Naturality makes all support projectors and arrows equivariant, hence preserves the moving summands. For an anchor-free surjection q:B→A define C_q=P_B E(q)|_{W_A}; for bijections this is ordinary support transport.

**Lemma.** For every such q, P_B E(q)=P_B E(q)P_A.

Proof. Decompose the input into its full-support and proper-support summands via the commuting idempotents. An input supported on a proper pointed subset S of A is in the image of E(r_S), where r_S:A→S collapses absent labels to the anchors. Select a missing label a and a preimage b of a under q. Then r_S q e_b=r_S q. By contravariance, E(e_b) fixes every vector in the image of E(q)E(r_S), and P_B kills that image. All proper-support summands are thus killed. If a pointed map has an anchor hit at b, the simpler identity q e_b=q shows directly that its entire full output support vanishes.

**Proposition.** For anchor-free surjections u:B→C and v:C→A, C_(v u)=C_u C_v, including bijections.

Proof. On W_A, use contravariance and the lemma:
P_B E(v u)=P_B E(u)E(v)=P_B E(u)P_C E(v).
The right side is exactly the composite of the two collision maps. These maps send W∩M into W∩M by equivariance.

Every nonbijective anchor-free pointed surjection in this product category factors into single-pair elementary folds within individual colors and pointed bijections. At least one fold occurs. Consequently if every elementary fold q annihilates W_A∩M(A), any nonbijective anchor-free surjection does so: in its contravariant product the preceding factors send moving full-support vectors into the corresponding moving full-support space, and the first fold encountered kills them. The converse follows because elementary folds are among the specified surjections.

By the P2 compact finite-PL criterion, under its stated normalization hypotheses, checking only elementary folds is equivalent to checking all nonbijective anchor-free surjections for existence of the specified equivariant natural normalization. This reduces the kind of arrow that must be tested, not the potentially unbounded set of objects. Anchor-hit maps are already dealt with by the projector identity. No inference about a global finite quotient or uniform Lipschitz bound is made.

Background: Aiello, Piecewise Linear Equivariant Maps for Compact Groups (21 August 2026), [arXiv:2608.21645](https://arxiv.org/abs/2608.21645), establishes objectwise fixed/moving PL rigidity; elementary factorization of finite surjections and support projectors are standard machinery. The diagram-level criterion and this generator formulation are scoped contributions to the existing draft, not a new claim of mathematical priority.

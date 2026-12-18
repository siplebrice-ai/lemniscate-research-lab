# LRA-DISC108-PR: Local rigidity of hollow-inverse cycle witnesses

2026-12-18. Evidence: analytical proofs reconstructed independently within the lab (cycle result and bipartite result); not externally refereed. Novelty provisional. The results below obstruct a specific local strategy, not the graph-level PR conjecture.

## Definitions and antecedents

A P-witness is a real symmetric invertible matrix A with exact off-diagonal support G and hollow inverse X=A^{-1}. Write F(A)=diag(X), H=X∘X (entrywise square). Raickwade, [Graph operations preserving property (P), 15 Dec 2026](https://arxiv.org/html/2612.24884v1), Conjecture 2, asks whether adding any edge preserves existence of a P-witness. The paper proves preservation for cycles. Arunkumar–Jerisha, [arXiv:2608.02107](https://arxiv.org/abs/2608.02107), use implicit-function perturbation from perfect matchings. The Jacobian of F in diagonal variables is −H. Invertibility of H thus suffices for local extension, but is not necessary for existence of a witness. Our precise candidate contribution is local non-approximability, not the Jacobian formula, cycle existence, or a counterexample to Conjecture 2.

## 1. Odd cycles

**Theorem.** For every P-witness on an odd cycle C_n, n≥5, rank H=3. If X has no off-diagonal zero, then for each chord ij, a neighborhood of A contains no P-witness of C_n+ij. All existing edge and diagonal entries may vary.

Proof. Use periodic diagonal a_i and nonzero consecutive edge b_i. The homogeneous recurrence b_{i-1}u_{i-1}+a_i u_i+b_i u_{i+1}=0 has a two-dimensional real solution space. Let w_i be its evaluation row vector in a fixed basis. Consecutive rows are independent; the shift by n has determinant 1 by telescoping transfer determinants. The i-th inverse column on [i,i+n], with both endpoint values zero, is a nonzero homogeneous solution at interior indices, extending uniquely. It shows that ker w_i is invariant under the shift. Odd cyclic parity forces at least three distinct lines ker w_i: adjacent lines differ and two lines cannot alternate on an odd cycle. A linear automorphism of a real plane preserving three distinct lines is scalar. The determinant condition gives ±I; +I would produce a nonzero periodic null vector of A. Thus the shift is −I.

Set W=b_i det(w_i,w_{i+1}), a nonzero constant by the recurrence. For i<j, x_ij=det(w_i,w_j)/(2W). Indeed, the proposed column solves the recurrence on the interval (i,i+n), vanishes at both endpoints, and at i the neighbor contributions sum to one, using w_{i+n−1}=−w_{i−1}. Symmetry specifies the other half. Squaring eliminates the ordering sign. Thus H factors through binary quadratics evaluated at the w_k, giving rank≤3. Choose three distinct evaluation lines; the corresponding principal 3×3 submatrix has zero diagonal and strictly positive off-diagonal entries, so its determinant is twice the product of its three upper triangular entries, nonzero. Rank=3.

Let Q be the three-dimensional space of evaluations of binary quadratics on the w_k. The differential dF_A(E)=−diag(XEX) on diagonal perturbations spans Q. On an existing edge ij it has entries −2x_ki x_kj. For adjacent i,j the two ordering signs have constant product wherever both determinants are nonzero (for the wrap edge the sign is reversed), so these columns also lie in Q. A chord i<j instead gives opposite signs on the two open arcs. If its derivative belonged to Q, the quadratic would vanish on w_i and w_j, which are distinct by the nonzero assumption, so would be a scalar multiple of det(w_i,w)det(w_j,w). There are nonzero products on both arcs, giving incompatible signs. Therefore the chord derivative does not belong to Q.

To rule out even nondifferentiable nearby paths, take three indices R with distinct evaluation lines. Use their diagonals y as dependent variables, other cyclic variables z, and chord weight t. The Jacobian of F_R in y is −H_R,R, invertible. IFT supplies y=φ(z,t) locally whenever F_R=0. At t=0, three zero diagonal inverse entries already force the shift −I by the preceding three-line argument (distinctness persists near A). The Green function formula then makes all components of F vanish. Hence the remaining residual f(z,t)=F_{R^c}(φ(z,t),z,t) satisfies f(z,0)=0 identically. Its t derivative cannot vanish in every component at A, or the chord differential would be in Q. One component therefore equals t times a continuous locally nonvanishing factor, by integrating its derivative in t. No sufficiently nearby witness can have t≠0. QED.

The nonzero condition is nonvacuous: take all b_i=1 and a_i=−2cos(π/n). Recurrence evaluations can be taken as (cos(iπ/n),sin(iπ/n)), with antiperiodic shift and all evaluation lines distinct. Invertibility also follows from the cyclic eigenvalues 2cos(2πk/n)−2cos(π/n), none zero. Its inverse is hollow by the Green formula.

## 2. Bipartite witnesses

Let A=[[D,B],[B^T,E]], D,E diagonal, and J=diag(I,−I), with signs for the two parts. Put d=diag(JA). Then Z=diag(d)=(JA+AJ)/2 and XZX=(XJ+JX)/2. Taking diagonals gives Hd=0. If there is no perfect matching, d≠0: otherwise A is purely cross-part and invertibility forces a square nonsingular B, whose determinant expansion gives a matching. Conversely a perfect matching yields a regular witness of H invertible by the matching-block IFT construction (Arunkumar–Jerisha). Hence a bipartite graph admits a witness with invertible H iff it has a perfect matching.

For any hollow inverse, tr(JAX)=tr J; cross-part terms cancel pairwise by symmetry and diagonal contributions vanish. Thus the parts have equal sizes. At every invertible matrix with balanced bipartite support, sum_i J_ii a_ii X_ii=0. If rank H=n−1 and d_j≠0, then the principal minor omitting j is nonsingular (adjugate of H is a nonzero scalar times dd^T). Fix a_jj, solve the other diagonal equations by IFT as arbitrary cross-part edges are introduced, and use the trace identity for the omitted equation. This gives cross-part supergraph witnesses.

If instead one adds exactly one same-part edge ij of nonzero weight t, the balanced trace identity at any P-witness becomes 0=2 J_ii t X_ij, requiring X_ij=0. Inversion is continuous, so no witness with X_ij≠0 is a limit of these extended witnesses. This is an exact local obstruction, not a global nonexistence result.

Example from Samanta's [arXiv:2608.09869v1](https://arxiv.org/abs/2608.09869) (revised title/authorship Arunkumar–Samanta, September 2026), which disproves the bipartite perfect-matching converse at cycle rank five. The matrix below is a rational rescaling of that published example, not a novel graph. Reproducible exact checks:

```python
import sympy as s
B=s.Matrix([[1,1,0,0,0]]*3+[[1,0,1,1,1],[0,1,1,1,1]])
A=s.eye(5).row_join(B).col_join(B.T.row_join(3*s.eye(5)))
X=A.inv()
H=X.multiply_elementwise(X)
assert A.det()==108 and all(v==0 for v in X.diagonal())
assert H[1:,1:].det()==s.Rational(1,17496)
assert H*s.Matrix([1]*5+[-3]*5)==s.zeros(10,1)
assert X[0,1]==-1
```

The first three rows of B have two neighbors, violating Hall. The cross-part extension lemma applies; same-part addition between the first two vertices is locally impossible at this witness.

## Evidence limits and literature map

The rank-three argument uses standard transfer matrices and Green functions; see Molinari, [arXiv:0712.0681](https://arxiv.org/abs/0712.0681). The differential argument is related in methodology to the strong Arnold property and liberation sets (e.g. Lin–Oblak–Šmigoc, [arXiv:2302.01670](https://arxiv.org/abs/2302.01670)), which concern different invariants. The cycle-existence paper Andelić–da Fonseca–Mamede, [DOI 10.1016/j.laa.2010.09.017](https://doi.org/10.1016/j.laa.2010.09.017), was identified but full text was not obtained. A prior theorem establishing this same local non-approximability, or an equivalent cycle Green-function consequence explicitly covering the chord deformation, would defeat the novelty hypothesis. No such comparison has been completed exhaustively. The general PR conjecture is not resolved. No general global witness construction follows. The proofs above are self-contained under the stated real symmetric finite-matrix assumptions; external priority and peer review remain outstanding.

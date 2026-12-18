# Galois separation without genericity: a finite bilinear gluing proof

Date: 2026-12-18. Issue LRA-VMD-RANK108.

**Evidence status:** analytical proof candidate, reconstructed from two internal approaches and checked against the precise primary-source gluing and semidefiniteness lemmas. No external referee review or priority certification. This is a separate successor to [the restricted zipper/turning-field result](2026-12-18-LRA-DISC116-VMD-zipper-and-unitary-turning-field.md), not an overwrite.

## Statement

Use the definitions in E. D. Demaine and T. Kamata, [Almost all pairs of convex polyhedra have no common unfolding](https://arxiv.org/abs/2612.05415), v1, 3 December 2026. In particular, the cut trees are finite unions of finitely many geodesic segments, and the common planar polygon is simple (Definition 3.1).

**Theorem candidate.** If two convex polyhedra are Galois separated (Definition 2.4 of the cited paper), they have no common unfolding. No genericity hypothesis is needed.

The proof uses Lemmas 3.4, 4.3 and 5.3 of that paper. It does not reprove the signed-area semidefiniteness theorem. The novelty hypothesis is the elimination of genericity by a finite bilinear parametrization, not the existing curvature-field or signed-area machinery.

## 1. Separate finite subdivisions

Assume a common polygon P with boundary oriented counterclockwise and unfolding maps f_s, s=0,1. Let F be the subfield of C generated over Q by all curvature factors z_v=exp(i kappa_v). For each tree independently choose N_s containing its nodes and the f_s-images of every polygon corner. By Lemma 3.4 the occurrence set E_s=f_s^{-1}(N_s) on the boundary is finite, contains all corners, and its successive arcs traverse the edges of the corresponding subdivided tree exactly twice, in opposite directions.

Let E be the union of E_0 and E_1, in cyclic boundary order. It is not required to be invariant under either matching map. This is the crucial distinction from the finite matching-orbit construction.

Index the elementary intervals between successive points of E by a. Each belongs to an original polygon side j(a). Write its actual length as l_a and the directed unit vector on its side as v_j. For each paired traversal gamma^-, gamma^+ of an edge of either subdivided tree, let I^- and I^+ be their respective sets of elementary interval indices. Both traversals are straight, since E_s contains all corners. Denote their side indices by j^-,j^+.

By Lemma 3.4, the total lengths of the traversals agree. By Lemma 4.3 their oriented side vectors satisfy v_{j^+}=-c_e v_{j^-}, where c_e is the product of the curvature factors in the relevant subtree (including trivial factors at added subdivision nodes). Thus c_e belongs to F. The minus sign is essential because the two traversals have opposite tree directions.

Define L to be the real linear space given by

    sum_{a in I^-} l_a = sum_{a in I^+} l_a

for all paired traversals of both trees. Define V to be the complex linear space given by

    v_{j^+} = -c_e v_{j^-}

for those same traversals. L is defined over Q, and V is defined over F. The actual vectors belong to L and V. We now allow arbitrary real length parameters and complex side vectors, without positivity or unit-length requirements.

For l in L and v in V, define the closure condition

    B(l,v) = sum_a l_a v_{j(a)} = 0.

The actual polygon satisfies this. When B=0, define q_0=0 and q_{a+1}=q_a+l_a v_{j(a)} in boundary order. These positions form a closed polygonal line, possibly degenerate.

For a paired traversal the displacement along gamma^+ is exactly -c_e times that along gamma^-. This is equation (4.1) of the source with the stated orientation, so restricting q to E_s gives a solution of the gluing equations for tree s. This is an algebraic statement and does not require physical foldability of the deformed sequence.

Moreover, every elementary increment on any one original side is a real multiple of one complex vector. Removing intermediate collinear points does not alter signed area: the triangle between any two consecutive increments has zero signed area, even if one scalar is negative or zero. Since both E_s include all original corners, the signed areas of the two restricted sequences equal that of the full sequence.

## 2. Density on the entire bilinear closure locus

Put H=F(i) and K=H intersect R. Conjugation preserves F, as it sends each z_v to its inverse, and preserves H. In particular the real and imaginary parts of any element of H are in K. Both K and H are dense in R and C respectively because they contain Q and Q(i).

We prove that every point of

    Z = {(l,v) in L x V : B(l,v)=0}

is a limit of points in Z with lengths in K and side vectors in H.

Take a basis beta_1,...,beta_h for V over F (by row reduction; it remains a basis over C). Write v=sum_k eta_k beta_k with eta_k in C. Define b_k(l)=B(l,beta_k). Each b_k is complex linear in the real length coordinates, with coefficients in F. Closure becomes

    sum_k b_k(l) eta_k = 0.

Fix any (l*,v*) in Z.

Case 1: some b_j(l*) is nonzero. Approximate l* by K-valued points of L (a rational basis of L suffices). Approximate eta_k* for k != j by elements of H. Set

    eta_j = -sum_{k != j} b_k(l) eta_k / b_j(l).

The denominator remains nonzero for sufficiently close l. The computed coordinate is in H, converges to eta_j*, and gives exact closure.

Case 2: all b_k(l*) vanish. The subspace L_0 of L defined by all b_k(l)=0 is a real linear subspace over K, since separating real and imaginary parts gives coefficients in K. Row reduction gives a K-valued basis spanning the real solution space. Approximate l* inside L_0 using K-valued coordinates, and independently approximate all eta_k* in H. Closure then holds exactly, even if h=0.

This exhausts the closure strata. In particular there is no appeal to the false general claim that kernels at rank-degenerate parameters are limits of full-rank kernels. For example, the kernels of diag(1,t) are zero for t != 0 but at t=0 contain the second coordinate axis. The approximation above explicitly stays inside the zero-coefficient stratum when necessary.

## 3. Transfer and contradiction

By Galois separation there is a unitary embedding sigma:F -> C with the curvature arguments on the two trees of opposite signs and sums respectively +2pi and -2pi. Extend it to an embedding tau:H -> C. If i already lies in F the extension is fixed; otherwise choose either root of X^2+1. The embedding commutes with conjugation: this holds on the generators z_v by unitarity and on i since tau(i)=+i or -i. Consequently tau(K) is real.

Take any of the field-valued closed configurations constructed in Section 2. Apply tau to every coordinate, length, side vector and curvature factor. All length parameters remain real and the equations remain exact, including closure. The two restricted sequences still solve their tree gluing equations, and their signed areas still agree by collinearity. All inserted tree nodes have trivial curvature factors; no extra nontrivial weights have been introduced.

Lemma 5.3 of the source applies to every solution of the abstract finite-tree gluing equations. Its hypotheses require the prescribed unit weights and their arguments, not a simple or physically realizable polygonal line. Hence the two embedded signed areas have opposite weak signs. Their equality forces both to vanish.

For a closed complex sequence q, vanishing signed area is equivalent to the algebraic identity

    D(q) = sum_a (conj(q_a) q_{a+1} - conj(q_{a+1}) q_a) = 0.

Because tau commutes with conjugation, D(tau(q))=tau(D(q)). Injectivity transfers its vanishing to q. This avoids any possible convention ambiguity if tau(i)=-i.

By Section 2, the field-valued configurations approach the actual polygon (translated to q_0=0). Area is a continuous polynomial in its coordinates. It must vanish on the actual polygon, contradicting simplicity and positive area. This proves the candidate relative to the cited lemmas.

## 4. Nonvacuity and scope

The curvature lists (3,6,7) and (2,7,7), in units of pi/4, define doubly covered triangles, since each list sums to 16 and each entry is strictly between 0 and 8. Scale them to equal area. The cyclotomic automorphism zeta_8 -> zeta_8^3 yields representatives (1,2,5) and (-2,-3,-3), of sums +8 and -8. Genericity fails by pairing entries with differences -4,+4,0. The candidate excludes every common unfolding of this pair, not just zipper unfoldings.

It does not settle the Platonic-solid common-unfolding question: the Galois separation condition fails for those pairs, as discussed in Section 7 of the source.

## 5. Theorem-to-antecedent map and review targets

* Demaine–Kamata (2026), Theorem 2.5 and Section 7: generic plus separated implies nonexistence; the stated question is whether separation alone suffices. The present claim removes genericity throughout their defined class.
* Their Lemmas 3.4 and 4.3 justify the finite independent subdivisions and the paired traversal equations; their Lemma 5.3 gives the sign contradiction. These are inherited, not new results.
* The prior restricted repository note uses a finite side-incidence space over a larger turning field; the bilinear argument instead avoids the need for any extension preserving arbitrary turning factors.
* Arseneva, Demaine, Kamata and Uehara, [Discretization to Prove the Nonexistence of “Small” Common Unfoldings Between Polyhedra](https://erikdemaine.org/papers/CommonUnfolding_CCCG2022/), 2022, proves a bounded-size nonexistence result for certain doubly covered triangles. It does not supply the present unrestricted conclusion.
* Chung et al., [All Polyhedral Manifolds are Connected by a 2-Step Refolding](https://arxiv.org/abs/2412.02174), 2024, concerns intermediate manifolds rather than a direct common unfolding; it is not a contradiction.

The strongest specific falsification targets are: (i) failure of a paired arc to lie on an original side after its own subdivision; (ii) an overlooked requirement of Lemma 5.3 on actual geometric realization; (iii) a coefficient-field or closure-density defect; or (iv) an exact common unfolding of a separated pair. A prior theorem of the same scope, or an antecedent already implying the result by this finite parametrization, would defeat the novelty hypothesis. A targeted search found the source's open question but is not exhaustive and establishes no priority. Independent external proof and literature scrutiny are still needed.

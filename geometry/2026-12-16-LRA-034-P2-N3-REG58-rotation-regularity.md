# Rotation-equivariant normalization: a concrete regularity boundary

2026-12-16 | LRA-034-P2-N3-REG58. Evidence: internally reconstructed elementary proof; independent review of the rational correction below pending. This is a scoped example of the compact criterion in [P2 v0.8](2026-12-16-LRA-034-natural-fractional-inversion-v0.8.md), not a new classification or priority claim.

## Diagram and explicit normalization

Let V = R² with its standard SO(2) action. For a finite pointed set X, E(X) has one V coordinate a_i for each nonanchor repeated pair (i,i), and z_ij for each unordered distinct nonanchor pair. A pointed map pulls back by substitution of the indices, returning zero if either image is the anchor. In the collision-zero diagram E0, the distinct-pair coordinate also returns zero when two distinct indices have equal images. Both diagrams carry the diagonal rotation action.

Define, for a,b in V,
```
h(a,b) = (||a||² b + ||b||² a)/(||a||²+||b||²)   if (a,b) != (0,0),
h(0,0) = 0.
```
This rational correction is a variant of the norm/min correction min(||a||,||b||)(a+b)/(||a||+||b||), with zero at the origin. Both are symmetric, odd, homogeneous of degree one, rotation-equivariant, h(a,a)=a and h(a,0)=0. For the rational variant these identities follow directly by substitution. Its norm is at most max(||a||,||b||) by the convex-combination formula. It is smooth away from the joint origin; its derivative there is homogeneous of degree zero, hence bounded by compactness of the unit sphere in V×V. Subdivide a line segment at the origin if necessary and integrate along each piece; continuity at zero gives a global Lipschitz bound.

Set Phi_X(a,z)=(a,z_ij-h(a_i,a_j)). The inverse adds the same correction. These maps are objectwise bi-Lipschitz since there are finitely many coordinates. They intertwine E and E0: on injective nonanchor pairs this follows by substitution and symmetry; on a collapsed distinct pair the two repeated inputs coincide and h(a,a)=a cancels the original folded coordinate; on anchor hits h(a,0)=0. Repeated coordinates are unchanged. Thus Phi is a natural odd homogeneous equivariant bi-Lipschitz isomorphism. The scalar correction h is smooth off its own joint origin, not a claim that Phi is smooth away from the global origin of E(X).

## Why finite PL is impossible

For completeness, in this example the objectwise rigidity can be proved without invoking a general compact-group theorem. Let F be any continuous finite piecewise-affine equivariant map between finite direct sums of standard rotation representations. Its finite set of full-dimensional cell derivatives is invariant under conjugation by rotations (differentiate equivariance on open cells). Connectedness of SO(2) implies each derivative is an intertwiner. Refine the finite polyhedral subdivision by its defining hyperplanes. On adjacent full-dimensional chambers, continuity implies their linear parts differ by a map of rank at most one, because their difference vanishes on the direction space of a common facet. A nonzero rank-one intertwiner is impossible: its image would be a rotation-invariant real line, but a quarter-turn has square -Id. Hence adjacent derivatives agree, and the chamber adjacency graph is connected (a generic segment crosses facets one at a time). Continuity makes affine constants agree too; F(0)=0 by equivariance, so F is linear. This uses finite PL, not arbitrary continuous maps.

An invertible linear natural map L:E→E0 would preserve the full-support subspaces (intersections of deletion kernels), and its inverse would do the same. For the fold q:{1,2}→{1}, both labels mapping to the sole nonanchor label, the singleton full-support V maps under E(q) to repeated entries a,a and distinct entry a. In E0(q) the distinct entry is zero. Naturality of L with the support projections (products of pullbacks of single-label collapses and their complements) gives L on the distinct-pair V composed with the identity collision equal to zero. This contradicts invertibility on that V. Consequently no rotation-equivariant finite PL natural normalizer exists.

Nevertheless the coordinatewise quarter-turn is already a natural equivariant linear square root of -Id in E itself. Obstruction to normalization does not imply obstruction to fractional roots.

## Scope and literature

Aiello, [Piecewise Linear Equivariant Maps for Compact Groups](https://arxiv.org/abs/2608.21645), 21 August 2026, establishes the much broader identity-component rigidity result; the primary abstract was checked. This special-case argument and explicit rational correction explain the manuscript's compact boundary, and do not assert novelty of compact rigidity, homogeneous Lipschitz constructions, or equivariant roots. No external referee review. The formula and proof are exact; no numerical testing is necessary for the identities. Earlier P2 drafts and proofs are unchanged.

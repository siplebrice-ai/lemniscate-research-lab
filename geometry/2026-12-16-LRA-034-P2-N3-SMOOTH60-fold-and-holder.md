# Smooth forward natural normalization and a sharp inverse Hölder boundary

2026-12-16 | LRA-034-P2-N3-SMOOTH60. Evidence: elementary local derivative obstruction and polynomial example independently reconstructed internally; the sharp Hölder refinement is a proof candidate pending separate adversarial review. No external review or originality claim. Dependencies: [P2 v0.8](2026-12-16-LRA-034-natural-fractional-inversion-v0.8.md), [REG58](2026-12-16-LRA-034-P2-N3-REG58-rotation-regularity.md), [REG59](2026-12-16-LRA-034-P2-N3-REG59-metric-and-singular-locus.md).

Let V be a nonzero finite-dimensional Euclidean real space. E is the repeated-pair array functor on finite pointed sets, with repeated coordinates a_i and symmetric distinct coordinates z_ij in V, pulled back by substitution, zero on anchor hits. E0 additionally sets distinct coordinates to zero on a fold. Reducedness forces any natural isomorphism F to fix the origin.

## Local obstruction
Write G(a,b,z) for the pair output of F on the two-nonanchor object. Naturality with collapses from the singleton gives G(a,0,0)=G(0,b,0)=0; naturality with the fold gives G(a,a,a)=0. If F is Fréchet differentiable at zero, linearity of DG(0) forces all three partial restrictions to vanish, hence DG(0)=0. Singleton restrictions force the repeated outputs to depend only on a and b respectively. Therefore DF(0) kills every pure pair direction v=(0,0,z). In particular a locally Lipschitz inverse at zero would imply t||v|| <= C||F(tv)||, contradicting F(tv)=o(t). No differentiable-at-zero bi-Lipschitz natural normalizer exists, without requiring compact equivariance. This is a derivative refinement of the existing linear fold obstruction, not an obstruction to smooth forward homeomorphisms.

## Explicit polynomial homeomorphism
Keep repeated coordinates and set
```
w_ij = ||z_ij||² z_ij - (||a_i||² a_j + ||a_j||² a_i)/2.
```
The cubic C(z)=||z||²z is a homeomorphism with inverse C^-1(u)=u/||u||^(2/3) off zero and zero at zero. Inverting each pair after adding back the correction gives a continuous inverse. For distinct nonanchor images, naturality follows by substitution and symmetry. On anchor hits both terms vanish, and on folds both equal ||a||²a. Thus the polynomial homeomorphism is natural, odd and equivariant under orthogonal actions. Its inverse is not locally Lipschitz on the pure pair line at the origin.

## Candidate sharp inverse Hölder exponent within the odd C³ class
Assume F is odd and C³ near zero on the two-label object. Along any pure pair direction, the first derivative vanishes by the preceding argument and the quadratic Taylor term vanishes by oddness. Thus ||F(tv)||=O(|t|³). If the inverse were locally Hölder with exponent beta>1/3 at zero, then |t| ||v|| <= C'||F(tv)||^beta = O(|t|^(3 beta)), impossible. This bound is attained by the cubic example: for d=x-y,
```
(C(x)-C(y))·d
 = integral_0^1 [||y+sd||²||d||² + 2((y+sd)·d)²] ds
 >= ||d||⁴/12.
```
The last inequality follows by centering the segment at s=1/2 and integrating the squared norm. Cauchy–Schwarz gives ||C(x)-C(y)|| >= ||x-y||³/12, hence C^-1 is globally 1/3-Hölder. Adding the polynomial correction is locally Lipschitz on bounded coordinate sets, and finitely many pair estimates give local 1/3-Hölder continuity of the full inverse in each object. The singleton is the identity; the two-label object suffices for optimality in this class. No dimension-uniform constants or general nonodd regularity theorem are asserted. No numerical experiment is required for these inequalities.

Aiello, [Piecewise Linear Equivariant Maps for Compact Groups](https://arxiv.org/abs/2608.21645), 21 August 2026, concerns the established compact-group finite PL rigidity antecedent; the above is a separate local regularity example. Neither standard cubic inverse estimates nor general rigidity are claimed as original.

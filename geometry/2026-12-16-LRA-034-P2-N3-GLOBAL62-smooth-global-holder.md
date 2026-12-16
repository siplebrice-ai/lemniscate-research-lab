# Smooth repeated-pair normalization with a global sharp Hölder inverse

2026-12-16 | LRA-034-P2-N3-GLOBAL62. Evidence: proof candidate (new global smooth construction); the local exponent obstruction and intermediate regularity spectrum of [HOLDER61](2026-12-16-LRA-034-P2-N3-HOLDER61-regularity-spectrum.md) have received a separate internal proof review. No external review or priority claim.

## Statement and scope

Use the repeated-pair diagram of HOLDER61: V is a nonzero finite-dimensional real Euclidean space; singleton coordinates a_i and symmetric distinct-pair coordinates z_ij take values in V. Pointed substitutions send anchor hits to zero; a fold sends a distinct pair to the corresponding singleton a. The target diagram instead sends a folded pair to zero. At each finite object use the Euclidean product norm.

There is a smooth, orthogonally equivariant natural homeomorphism to the collision-zero diagram whose inverse is globally two-point 1/3-Hölder on each finite object, with constants permitted to depend on object size. The exponent is optimal by the local obstruction in HOLDER61. In contrast to the earlier local construction, the singleton map is not required to be the identity.

## Construction

Write C(x)=||x||^2 x and S(x)=x+C(x). S is a smooth diffeomorphism: its radial magnitude is t+t^3, strictly increasing onto [0,infinity), and its derivative is I+||x||^2 I+2xx^T, positive definite everywhere. Define T(u)=C(S^{-1}(u))=u-S^{-1}(u).

Let h(u,v)=(||u||^2 v+||v||^2 u)/(||u||^2+||v||^2), extended by zero at (0,0). It is symmetric, orthogonally equivariant, smooth off the joint origin, degree-one homogeneous, globally Lipschitz (bounded derivative on the unit sphere, then on the complement of zero by homogeneity; split line segments through zero). It has h(u,0)=0 and h(u,u)=u.

Let H0(a,b)=(||a||^2 b+||b||^2 a)/2. Choose a smooth scalar cutoff chi equal to 1 for s<=1 and 0 for s>=2, with 0<=chi<=1. Put s=||a||^2+||b||^2 and
```
H(a,b) = chi(s) H0(a,b) + (1-chi(s)) h(C(a),C(b)).
F(a_i,z_ij) = (S(a_i), C(z_ij)-H(a_i,a_j)).
```
The second term is identically zero near the joint origin, so H and F are smooth. H is symmetric, orthogonally equivariant, vanishes when one input is zero, and H(a,a)=C(a). Thus every pointed substitution respects F: anchor hits vanish, distinct nonanchor images substitute symmetrically, and folds cancel to zero. Singleton restrictions commute by definition. The coordinatewise inverse first recovers a_i=S^{-1}(u_i), then z_ij=C^{-1}(w_ij+H(a_i,a_j)), and is continuous. This proves naturality and the homeomorphism claim.

## Global inverse estimate

For d=x-y, m=(x+y)/2, direct expansion gives
```
(C(x)-C(y))·d = ||d||^2||m||^2 + 2(m·d)^2 + ||d||^4/4.
```
Consequently C^{-1} is globally 1/3-Hölder with constant 4^(1/3). Adding ||d||^2 to this identity shows S^{-1} is both globally 1-Lipschitz and globally 1/3-Hölder with the same permissible cubic constant. In particular T is globally Lipschitz.

In the output singleton variables u=S(a), v=S(b), define J(u,v)=H(S^{-1}(u),S^{-1}(v)). The term chi(s)H0 is smooth with compact support after substitution, hence globally Lipschitz. The uncut term h(T(u),T(v)) is globally Lipschitz. Multiplication by 1-chi(s) preserves global Lipschitz continuity here: subtract the compactly supported Lipschitz product chi(s)h(T(u),T(v)); on its compact support and a bounded neighborhood the uncut factor is bounded and Lipschitz, and outside the support the product vanishes. Equivalently, J is smooth and its derivative is bounded outside a compact set by the Lipschitz bound for the uncut term. Thus J is globally Lipschitz.

Each pair inverse is C^{-1}(w_ij+J(u_i,u_j)), a globally 1/3-Hölder function. Each singleton inverse has the same exponent. Combining finitely many estimates in the product norm gives a finite global constant for every object.

## Why the previous local construction is not global

For r>1, C_r(a)=||a||^(r-1)a and H_r(a,b)=[C_r(a+b)-C_r(a)-C_r(b)]/(2^r-2). In the earlier triangular normalization with unchanged singletons, take a=b=t e, z=0 for unit e, and change only the output singleton a to (t+1)e. Output distance is 1; the reconstructed pair has norm asymptotic to (r t^(r-1)/2)^(1/r), unbounded as t grows. Indeed the correction increment is the scalar finite difference [(2t+1)^r-(2t)^r-(t+1)^r+t^r]/(2^r-2). This is not a defect in the local theorem. The new smooth singleton map and blended correction avoid this large-coordinate obstruction.

## Limitations

The result is specific to the repeated-pair diagram, permits nonidentity singleton maps, and is not a claim about global inverse constants uniform in the number of labels. Smooth does not mean analytic or polynomial here. Optimality uses the local pointwise obstruction, not a proof of a sharp numerical constant for the full array. The radial inequalities themselves are established; see Johan Byström, Sharp Constants for Some Inequalities Connected to the p-Laplace Operator, JIPAM 6(2), Art. 56 (2005), https://emis.de/ft/20445. The diagram-level construction and global regularity claim await independent adversarial and literature review.
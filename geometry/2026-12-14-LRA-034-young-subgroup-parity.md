# Even roots of inversion for products of symmetric groups
2026-12-14 | LRA-034 (depends on LRA-010/033 for the functorial corollary only)
Evidence: internally derived proof using classical representation theory; independent adversarial review outstanding. No originality or priority claim.

## Local theorem
Let G be a finite product of symmetric groups S_n (S_0 and S_1 are trivial), V a finite-dimensional real G-module, and a>=1 an integer. There exists a continuous G-equivariant map H:V->V with H^(2a)=-Id if and only if every irreducible real multiplicity in V is even. In that case a linear orthogonal root exists for a suitable invariant inner product.

Proof. Such H is a homeomorphism (its 4a-th power is the identity). For every subgroup K of G, H and its inverse restrict to the fixed vector space V^K. The orientation character of H|V^K has even power +1, whereas the orientation character of minus identity is (-1)^dim(V^K). Hence dim(V^K) is even, including the harmless zero-dimensional case.

First consider S_n. For each partition mu of n let Y_mu=S_(mu_1) x ... x S_(mu_l) be a Young subgroup. All real irreducibles are the real Specht modules S^lambda; their complexifications are irreducible. By Frobenius reciprocity and Young's rule, dim((S^lambda)^Y_mu)=K_(lambda,mu), the Kostka number. The Kostka matrix indexed by partitions is unitriangular in a total ordering extending dominance (K_(lambda,lambda)=1, and nonzero requires lambda to dominate mu). It is therefore invertible modulo two. Writing m_lambda for the multiplicities, evenness of all fixed dimensions is the linear system K^T m=0 over F_2; hence every m_lambda is even.

For a product of symmetric groups the irreducibles are external tensor products of these real Specht modules, as can be checked by complexification and the complex product classification. Use products of Young subgroups. The fixed-space dimension matrix is the Kronecker product of the individual Kostka matrices, still invertible modulo two. The same conclusion follows.

Conversely, pair copies of each irreducible and rotate the two-copy multiplicity coordinates through angle pi/(2a), tensored with the identity of that irreducible. Their direct sum commutes with G, and its 2a-th power is -Id. This proves the local theorem. No differentiability, invariant sphere, or equivariant triangulation of H is needed.

## Consequence for natural roots
Assume E is a reduced contravariant functor on a finite product of finite pointed-set categories with all pointed maps and finite-dimensional real vector spaces as values, all maps linear. The cross-effect W_k at profile k is the intersection of the kernels of deletion restrictions. Its symmetry group is the product G_k of the symmetric groups on the nonanchor labels of each color.

Necessity does not require normalization: naturality with maps from the all-anchor object forces a natural root to fix zero; restriction naturality then preserves W_k, as does its inverse. The local theorem forces every Specht tensor multiplicity in every W_k to be even.

For sufficiency use the nonlinear normalization theorem of LRA-010 and its colored extension LRA-033 (separate proof dependency). It identifies E naturally, via triangular homeomorphisms, with E0 having the same support modules and permutation actions and zero transition on each support where a pointed map identifies two nonanchor labels or hits the anchor. On E0 use the above rotations supportwise and transport back. Thus the multiplicity criterion is exact conditional on the colored normalization theorem. The resulting roots can be objectwise bi-Lipschitz, and if the rational PL normalization is established for the colored case, objectwise PL as well. Neither a linear root in the original functor nor uniform Lipschitz constants across objects follows.

## Literature and limits
Young's rule and the Kostka unitriangularity are classical; see the statement at https://alphabetamath.cc/item/thm-youngs-rule-for-permutation-modules and the standard reference B. E. Sagan, The Symmetric Group, 2nd ed., Springer (2001). The cross-effect framework is T. Pirashvili, Dold-Kan type theorem for Gamma-groups, Math. Ann. 318 (2000), 277-298, https://doi.org/10.1007/s002080000120. The local proof uses only standard facts and orientation. It does not classify roots of arbitrary dihedral representations or general finite groups (Young subgroup parity detection need not be available there). A literature search specific to equivariant even roots and the nonlinear natural corollary remains necessary.

# Sharp Lipschitz growth for colored natural normalization
2026-12-14 · LRA-035
Evidence: independent internal verification of the one-color theorem in LRA-033; colored extension internally checked, independent cross-track audit pending. No originality claim.

Let E be a reduced finite-dimensional real contravariant linear functor on a finite product of finite pointed-set categories. Assume its full-support modules vanish outside profiles |A_i|<=k_i. Equip support coordinates with orthogonal direct-sum Euclidean norms from fixed relabeling-invariant representative norms. Let E0 be the collision-zero support functor and Phi the odd homogeneous PL natural normalizer constructed in LRA-033.

For an object with n_i nonanchor labels in color i, the output at support A of Phi or its inverse depends only on input coordinates at supports B contained in A, by naturality for restrictions. There are finitely many relevant local types and their coordinate Lipschitz constants have a common bound C. Consequently
||Phi(x)-Phi(y)||^2 <= C^2 sum_B ||x_B-y_B||^2 N(B),
where N(B)=product_i sum_{a=0}^{min(k_i-|B_i|,n_i-|B_i|)} binom(n_i-|B_i|,a).
The same argument applies to the inverse. In one color B is nonempty by reducedness, so this establishes O(n^((k-1)/2)) in both directions, as claimed in the earlier note.

## Colored improvement
For each color let Q_i be the linear natural idempotent induced by collapsing every label of that color to the anchor. It acts as the identity on supports empty in color i and as zero on all others. The commuting Q_i split the functor naturally and orthogonally by active color sets S, using product_i in S (1-Q_i) product_i not in S Q_i. The empty active set vanishes. The S summand ignores all inactive colors by the inclusion/collapse identities and is reduced separately in each active color. Any finite group of natural linear symmetries preserves these summands.

Apply LRA-033 separately to each active summand, then take the direct sum of these normalizers. For a nonzero support of a summand every active |B_i|>=1. Thus the incidence bound is at most product_{i in S} sum_{a=0}^{min(k_i-1,n_i-1)} binom(n_i-1,a). The norm bound for the direct sum is the maximum over nonzero summands. For fixed E and positive k_i this yields
Lip(Phi_X), Lip(Phi_X^{-1}) = O(product_i max(1,n_i)^((k_i-1)/2)).
Colors with k_i=0 are inactive; n_i=0 makes any summand active in that color vanish. This is an existence bound for the color-split normalizer, not a bound for every natural homeomorphism.

## Matching lower bound
Use real arrays indexed by tuples of unordered multisets of size k_i of nonanchor labels in each active color, with substitution pullbacks and zero on anchor hits. The dimension on a full grid is product_i binom(n_i+k_i-1,k_i). Collapse every active color to a singleton. The singleton value 1 pulls back to the all-one array, while any natural homeomorphism into E0 maps it to a singleton-support-only array with constant entry c!=0. Reducedness fixes zero. Hence the inverse Lipschitz constant is at least
|c|^{-1} product_i sqrt(binom(n_i+k_i-1,k_i)/n_i)
for positive n_i. This is of precisely the asserted order in independently growing cardinalities. Inactive colors may be omitted. The lower bound is a worst-case example with the specified fixed norms, not a statement about arbitrary renormings.

## Explicit cubic example
For a symmetric degree-three multiset array put d_i=x_iii and m(a,b)=median(0,a,b). Fix singleton coordinates and subtract m(d_i,d_j) from each repeated-pair entry x_iij,x_ijj, obtaining normalized pairs y. For distinct i,j,k subtract from x_ijk the sum of g(d_i,d_j,d_k) and the three terms m(y_iik,y_jjk) indexed by the singled-out label k. Here g is the common signed minimum (min if all nonnegative, max if all nonpositive, zero otherwise). If i=j under a pullback, the g term reduces to the required pair correction and exactly one pair term survives. If a label hits the anchor all terms vanish. Injective restrictions and relabelings preserve the formulas. The inverse adds the corrections using the normalized pairs. This gives a rational PL normalizer.

Finite exact regression evidence: 126820 successful assertions were reported, covering incidence formulas, dimension counts, cubic inverse/naturality, and colored lower bounds. This is not proof of the general theorem. The source has not been independently executed in this review. Dependencies: LRA-033 colored PL normalization; Pirashvili, Dold-Kan type theorem for Gamma-groups, Math. Ann. 318 (2000), DOI 10.1007/s002080000120 for classical cross-effect background. Specific metric novelty remains unassessed.

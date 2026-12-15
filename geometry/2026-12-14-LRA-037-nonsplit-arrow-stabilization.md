# Nonsplit stabilization of a real collision arrow
2026-12-14 · LRA-037
Evidence: proof candidate, internally derived; independent review pending. Dependency: LRA-036 differentiable roots criterion, elementary rank decomposition. No novelty claim.

Let D:U->V be a linear map of finite-dimensional real spaces of dimensions u,v and rank r. Consider an arrow embedding into D':U'->V': injective linear maps i,j satisfying D'i=jD. Require commuting complex structures on U',V', i.e. J_U^2=J_V^2=-I and D'J_U=J_V D'. No requirement that the complex structures preserve the embedded spaces. Write e(n)=2 ceil(n/2).

The componentwise minimum dimensions among all such arrow embeddings are
  u'=e(r)+e(u-r),   v'=e(v).
Both minima can be attained by a single extension. If the embedding must be a split monomorphism of arrow diagrams, the minima instead are
  u'=e(r)+e(u-r),   v'=e(r)+e(v-r).

Proof. Any D' with these complex structures has even rank R, even nullity K, and even cokernel dimension C, since the image, kernel and quotient inherit complex structures. Conversely these three parities suffice: split source into kernel and a complement, target into image and a complement, pair dimensions, and transport the complex structure on the complement via D'. An embedding implies R>=r, K>=u-r, and R+C>=v. Hence U' has dimension >=e(r)+e(u-r), and V' has dimension >=e(v).

For attainment set R=e(r), K=e(u-r), V'=e(v), C=V'-R (even and nonnegative). Take the target arrow to be a rank-R identity on a complement to its K-dimensional kernel. Embed the original rank-r isomorphism part into r of the R rank coordinates and its kernel into the K kernel coordinates. In the target codomain embed the original r-dimensional image using the same r coordinates; embed a complement to the original image in any v-r independent directions among the remaining V'-r coordinates. They need not avoid the new image, which is exactly the flexibility allowed by a nonsplit embedding. This produces an arrow embedding attaining both minima. For split extensions all three indecomposable multiplicities r,u-r,v-r must separately be made even by additions. This gives the second formula and is attainable by adding at most one of each arrow type.

For D=diag(1,0) on R^2 -> R^2, the unrestricted minimum is (4,2), while the split minimum is (4,4). The original two dimensions at each vertex permit continuous natural roots in the one-color degree-two trivial permutation functor (LRA-034) but not differentiable roots (LRA-036). Explicitly extend the source to R^4 and take D'(x1,x2,x3,x4)=(x1,x3); embed the original source in the first two coordinates, leave the target unchanged. Pair source coordinates (1,3) and (2,4) and target coordinates (1,2). This yields a differentiable root. The arrow injection is not split: the original target contains a vector outside the original image that belongs to the extended image.

For the associated one-color pointed functors with trivial support actions and no support degrees above two, the extra dimensions of this example at a grid with n nonanchor labels are 2n (arbitrary embedding), versus 2n+2 binom(n,2) (split extension). This uses the cross-effect equivalence and support direct-sum dimension formula; it must not be generalized to arbitrary multi-arrow diagrams without proof.

Reproducible finite check: for all integers 0<=u,v<=12 and 0<=r<=min(u,v), enumerate even R,K,C between 0 and 18 satisfying R>=r, K>=u-r, R+C>=v. Minimize R+K and R+C separately and check a common attaining triple. All 819 cases matched the formula; 182 have a strictly smaller codomain than the split minimum. This is a check of the integer constraints, not a proof of categorical equivalence.

Background: Etingof et al., Introduction to Representation Theory, Example 5.8 (A2 quiver); https://math.uchicago.edu/~margalit/repthy/Etingof%20et%20al.pdf . The rank decomposition is classical. General optimal embeddings in larger diagrams and originality remain open.

# Auxiliary-free linear loops for high-dimensional cubic invariants

2026-12-17 | LRA-DISC-B03-CUBIC83 | Scoped analytic proof candidate, independently reconstructed by the coordinator from the initial derivation; separate adversarial review pending. No verified originality or external refereeing. Companion to [QUARTIC82](2026-12-17-LRA-DISC-B03-QUARTIC82-sharp-exponential-loop-dimension.md).

## Theorem

Let d >= 31 and P in Q[X_1,...,X_d] have total degree three. The following are equivalent:

1. P=0 has at least two distinct rational affine points.
2. Some rational d-by-d matrix M and v in Q^d satisfy P(M^n v)=0 for every n>=0, and the orbit contains infinitely many distinct points.
3. Such a rational homogeneous linear loop exists in some finite state dimension s>=d, with the first d coordinates observed and infinitely many distinct observed tuples.

Thus every realizable cubic in this dimension range has minimum total state dimension exactly d. There is no smoothness or irreducibility assumption. This concerns a single invariant and infinite observed orbits, not strongest invariant ideals, prescribed initial points, global invariance of P under M, or Zariski-dense sampling of the whole hypersurface.

## Proof

Implications 2=>3=>1 are immediate. For the converse, write P=P_3+P_2+P_1+P_0, with homogeneous parts, and let F denote its cubic homogenization.

First suppose F is geometrically irreducible and not a projective cone. Brandes, Dietmann and Leep, Rational lines on cubic hypersurfaces II, arXiv:2307.09449v2 (21 Nov 2025), Theorem 2(c), gives a rational two-dimensional linear subspace W=span(u,v) on which P_3 vanishes, because d>=31. This theorem applies to singular forms as well. Kollár, Unirationality of cubic hypersurfaces (2002), Theorem 2, gives unirationality from the existence of a rational point, since Q is perfect and the projective dimension is at least two. Rational points are consequently Zariski dense.

Choose u nonzero in W. The directional derivative D_u P is not identically zero: otherwise D_(0,u)F=0, which after a rational linear change of homogeneous coordinates makes F independent of one coordinate, a cone in characteristic zero. Its degree is at most two, so it cannot vanish identically on the irreducible affine cubic. The affine locus outside W and outside V(D_u P) is a nonempty open subset, since d-1>2. Choose a rational point p there.

Set q(s,t)=P(p+s u+t v). It has degree at most two, because the top-degree part is P_3(su+tv)=0. Also q(0,0)=0 and its s derivative there is nonzero. Thus the residual affine curve has a smooth rational point. We need an infinite rational orbit on it under a rational affine update.

If q is linear, its line admits a nontrivial rational translation. If q has degree two and is geometrically reducible, exactly one component passes through the smooth rational point: otherwise the gradient vanishes. That line is fixed by Galois and descends to Q. It too admits rational translation. In the remaining case the projective closure is a smooth conic with a rational point, hence isomorphic to P^1 over Q. Let H be its hyperplane divisor at infinity, pulled back to P^1. H has degree two; 1,s,t form a basis for L(H) by genus-zero Riemann–Roch and the absence of a linear relation on a geometrically irreducible conic.

Choose an infinite-order rational projective transformation fixing the support of H pointwise. For a doubled rational point use translation after moving it to infinity; for two distinct rational points use dilation by 2 after moving them to zero and infinity. For a conjugate pair use a rational matrix with those eigenlines: in coordinates with the points roots rho of T^2-bT+c, take [[k+b,-c],[1,k]]. Its eigenvalues k+rho and k+rho_bar have ratio not a root of unity for some integer k (distinct k yield distinct ratios, and a quadratic field contains finitely many roots of unity). Avoid determinant zero. All three transformations preserve H including multiplicities and have no periodic points outside its support. Pullback therefore acts on L(H) fixing 1, giving a rational affine update w -> Aw+b on w=(s,t). Start at a rational point off H. Its orbit is infinite and lies on q=0.

Since p is not in W, the rational map J:Q^3 -> Q^d with columns p,u,v is injective. The affine update is the homogeneous update on (1,s,t) with matrix C=[[1,0,0],[b_1,A_11,A_12],[b_2,A_21,A_22]]. Define M on im J by MJ=JC and extend linearly on a rational complement. The first and only d coordinates are the observed p+s u+t v. Every iterate satisfies P=0 and the orbit is infinite. The affine constant is represented inside the observed coordinates, not by an added state variable.

It remains to treat exceptional cases. If P is reducible over Q, it has a rational affine linear factor because its degree is three. Its hyperplane contains a rational affine line. If P is irreducible over Q but not geometrically irreducible, its factors over the algebraic closure are three Galois-conjugate affine linear factors (characteristic zero and transitivity). Each rational zero lies on all three hyperplanes. Two distinct such points yield the entire rational affine line joining them.

If F is geometrically irreducible but a projective cone, the nonzero vector space of homogeneous directions a with D_a F=0 is defined over Q, so there is a rational vertex point. In characteristic zero the polynomial is constant along the vector direction a. Choose one of the two rational affine points distinct from this vertex. The joining projective line lies on F=0, is not entirely at infinity, and has a rational affine line as its affine part.

In all line cases write the affine line as p+Q u with u nonzero. If p,u are independent define Mp=p+u and Mu=u, extending on a complement; starting at p gives p+n u. Otherwise the line passes through the origin: take Mu=2u and start at u. Both give infinite observed orbits in exactly d coordinates. This completes the proof.

## Scope and contribution boundary

Varonka's [Open Problem 23.8](https://automata.exchange/23.08-linear-loop-synthesis/), July 1, 2023, concerns auxiliary-state bounds for rational linear-loop synthesis. Hitarth, Kenison, Kovács and Varonka, [Linear Loop Synthesis for Quadratic Invariants](https://arxiv.org/html/2310.05120v2), STACS 2024, Theorem 23, Corollary 26 and section 6.2, establish quadratic affine synthesis and a d+1 homogeneous bound and pose a general upper-bound question. Varonka, [Algebraic Analysis of Loop Programs](https://doi.org/10.34726/hss.2026.145064), submitted June 3, 2026, printed p.129, reiterates the state-dimension problem according to the prior source review. The exact high-dimensional cubic conclusion here is a candidate contribution to that question, not a new theorem about arithmetic of cubic forms or unirationality.

Arithmetic and geometric dependencies: Brandes–Dietmann–Leep [Theorem 2(c), version 2](https://arxiv.org/html/2307.09449v2) (the older version has different bounds); Kollár [Theorem 2](https://arxiv.org/abs/math/0005146), JIMJ 2002, DOI 10.1017/S1474748002000117; genus-zero Riemann–Roch and standard conic dynamics. The line at infinity is not itself an affine solution: the essential reduction is to a transverse residual conic with a rational point, followed by embedding the affine constant. The same argument works whenever P_3 admits a rational two-dimensional linear zero space and the noncone case has d>=4. No optimality of the threshold 31 is claimed.

Together with QUARTIC82 this distinguishes degrees three and four asymptotically: in sufficiently high observed dimension, realizable cubics need no additional state; certain fixed-degree quartics require exponentially many states. The quartic upper bound applies only to the specified quadratic-residual curve class. No decision procedure for rational-point nonexistence, coefficient-height bound, general quartic upper bound, or claim for d<31 is supplied. No numerical extrapolation is used. The primary arithmetic statements were checked in the v2 HTML and Kollár's original preprint; the direct v2 PDF was unavailable on this review. The full specialist literature has not been exhausted. No priority claim.

# Sharp local analytic gradient factorization in dimension at least three

2026-12-17 | LRA-DISC-G07-GRAD89. Evidence: analytic proof candidate, independently reconstructed internally; not peer reviewed. Originality remains provisional. The result concerns germs, not compact-domain maps or arbitrary smooth maps.

## Theorem

Let n >= 3 and F be a real-analytic diffeomorphism germ of R^n fixing 0 with DF(0)=I. Then F=G_n o ... o G_1, where each G_i is the gradient of a real-analytic potential with positive definite diagonal Hessian at 0 (hence strictly convex near 0). The worst-case minimum length in this class is n, even if nonconvex gradient diffeomorphisms are allowed. The existence and lower-bound arguments also work over C with the complex bilinear dot product, without a convexity assertion.

## Closed-form formulation

Let C_0=C_n=I and C_i=diag(2^((a-1)2^(i-1))) for a=1,...,n and 1<=i<n. Seek intermediate maps H_0=x, H_n=F and H_i(0)=0, DH_i(0)=C_i. Define the closed two-forms beta_i=sum_a dH_i^a wedge dH_(i-1)^a, i=1,...,n. If beta_i=0 then H_i dot dH_(i-1) is closed. By local invertibility, this is the pullback of the one-form G_i(y) dot dy for G_i=H_i o H_(i-1)^(-1). The analytic Poincare lemma produces the potential; its Hessian at 0 is C_i C_(i-1)^(-1), positive diagonal. Composition telescopes.

## Invertible symbol

Let xi=(1,...,1), and choose a basis e_1,...,e_n with e_1,...,e_(n-1) spanning the kernel of xi (regarded as a covector). Write x=sum_j t_j e_j. For unknown velocities v_1,...,v_(n-1) in R^n put v_0=v_n=0. The square n(n-1) by n(n-1) linear map L has rows
L_(i,j)(v)=v_i dot C_(i-1)e_j - v_(i-1) dot C_i e_j,
i=1,...,n, j=1,...,n-1.
If L(v)=0 then C_(i-1)v_i-C_i v_(i-1)=c_i xi for scalars c_i. Multiplication by the inverse of the product of the two diagonal matrices and telescoping give
0=sum_i c_i C_i^(-1) C_(i-1)^(-1) xi.
The n columns here have entries z_i^(a-1) with z_i=2^(-b_i) and b_i=s_i+s_(i-1), s_0=s_n=0, s_i=2^(i-1) otherwise. The exponents b_i are 1, 3, 6, ..., 3*2^(n-3), 2^(n-2), all distinct for n>=3. The Vandermonde determinant is nonzero. Thus c_i=0, and recursively v_i=0. In particular L is invertible.

## Analytic flag construction

Induct on k=1,...,n, working on E_k=span(e_1,...,e_k). Start with all H_i(0)=0. Suppose H_i have been constructed analytically on E_(k-1), with prescribed derivatives there at 0 and all beta_i restricted to E_(k-1) zero. The endpoints H_0,H_n are always prescribed.

On E_k impose beta_i(partial_k,partial_j)=0 for j<k. These equations are linear affine in the normal derivatives of the intermediate maps. At the prescribed jet their rows on variations of these derivatives are L_(i,j). Complete the system by the fixed linear gauge equations
L_(i,j)(partial_k H)=L_(i,j)((C_1 e_k,...,C_(n-1)e_k)), k<=j<n.
There are n(k-1)+n(n-k)=n(n-1) equations. The coefficient matrix at the prescribed jet is precisely L, so it has an analytic inverse near that jet. The normal derivatives can therefore be expressed as analytic functions of t and the unknown maps and tangential derivatives. Cauchy--Kowalevski, with initial data on t_k=0, produces a local analytic solution. At the origin the prescribed velocities satisfy both the mixed equations (commuting symmetric C_i) and the gauges; uniqueness in the linear solve forces the prescribed derivative. The first step k=1 has only gauges.

Compatibility is not assumed: d beta_i=0 and the imposed mixed components imply partial_k beta_i(partial_j,partial_l)=0 for j,l<k. These components vanish on the initial hypersurface and hence everywhere in the germ. Consequently all forms vanish on E_k, and induction reaches E_n. This is an actual analytic solution, not an assertion about convergence of a chosen formal factorization.

## Sharpness

Center each intermediate image at the origin by translations, which preserve the gradient property. For r>=1 a centered gradient r-jet is described by coefficients of potential degrees 2 through r+1, at most binom(n+r+1,n)-1-n parameters. The identity-linear target r-jets have n[binom(n+r,n)-1-n] free parameters. Composition of centered jets is polynomial in the coefficients. For any m<n, sufficiently large r gives
m[binom(n+r+1,n)-1-n] < n[binom(n+r,n)-1-n].
The semialgebraic image of the composition map, even allowing all centered gradient jets, has dimension at most the parameter dimension; it cannot contain the identity-linear affine target space. A missing jet can be realized by its polynomial Taylor representative, whose derivative is I and hence is locally invertible. The same dimension argument is algebraic over C. This proves worst-case sharpness.

## Literature, dependencies and scope

- A. Plakhov, S. Tabachnikov, D. Treschev, *Billiard transformations of parallel flows: a periscope theorem*, J. Geom. Phys. 115 (2017), 157--166, https://doi.org/10.1016/j.geomphys.2016.04.006 ; preprint dated 25 February 2016, https://arxiv.org/abs/1602.07961. Section 3 treats planar maps; Question 4 concerns the minimum gradient-factorization length on compact domains. The present theorem answers a local analytic identity-linear version in dimensions at least three, not the full Question 4.
- M. S. Baouendi, P. Ebenfelt, D. Zaitsev, *A Cauchy--Kowalevsky theorem for overdetermined systems of nonlinear PDEs and geometric applications*, 2009, https://doi.org/10.1080/03605300902910220. General analytic compatibility machinery is antecedent, not a novelty claim. The proof above uses ordinary CK, explicit gauges and closedness.
- C. Croke and R. Hicks, *Solution to the bundle-to-bundle mapping problem of geometric optics using four freeform reflectors*, JOSA A 31 (2014), 2097--2104, related exterior differential systems for a different factor class. Full theorem-level comparison remains necessary.

The proposed nonroutine contribution is the sharp analytic n-factor realization via an explicit full-rank symbol and compatible flag extension. Equivalent earlier local realization theorems would invalidate the novelty hypothesis. A defect in the gauge, closed-form propagation, or jet dimension proof would invalidate correctness. Classical CK, Poincare lemma and jet dimension estimates are credited dependencies. No external priority, smooth lifting, global factorization, or unrestricted optical realization is asserted.

# Sharp inverse Hölder regularity for repeated-pair normalization

2026-12-16 | LRA-034-P2-N3-HOLDER61. Evidence: the nonodd C³ obstruction and radial cubic constant have two internal proof reconstructions; the intermediate Hölder spectrum below is a new proof candidate pending independent adversarial review. No external review or originality claim. Dependency: [SMOOTH60](2026-12-16-LRA-034-P2-N3-SMOOTH60-fold-and-holder.md), whose valid but nonoptimal constant and oddness restriction are strengthened here.

Let V be a nonzero finite-dimensional Euclidean real space. On finite pointed sets, E assigns singleton coordinates a_i and symmetric distinct-pair coordinates z_ij in V. Pullback is substitution, with zero for anchor hits and z_ij=a when the two labels fold to the same singleton with value a. E0 instead sets a folded distinct-pair coordinate to zero. A natural normalization F:E→E0 is an objectwise homeomorphism.

## Obstruction

At the two-label object singleton restrictions imply F(a,b,z)=(F_1(a),F_1(b),G(a,b,z)), with F_1(0)=0 by reducedness. Naturality forces G(a,0,0)=G(0,b,0)=G(a,a,a)=0. Differentiating at zero forces all three partial derivatives of G to vanish. The restriction g(z)=G(0,0,z) is a homeomorphism of V fixing zero: bijectivity follows from F and F_1 being bijections, and its inverse is a restriction of F^{-1}.

For 0<α≤1, if F is C^{1,α} near zero, g(tv)=O(t^{1+α}) for a fixed unit v, by integration of the derivative. Hence a pointwise inverse estimate at zero with exponent β>1/(1+α) is impossible.

If F is C^{2,α}, Taylor gives g(tv)=t²Q(v)+O(t^{2+α}), uniformly on the unit sphere, with Q homogeneous quadratic. For a two-point inverse estimate, antipodal cancellation immediately gives g(tv)-g(-tv)=O(t^{2+α}). For a pointwise estimate we need a direction where Q(v)=0. If Q had no such direction, compactness and straight-line homotopy would identify the degree of its normalized sphere map with that of g on a sufficiently small sphere. The latter has degree ±1 by local homeomorphism. The former is even modulo 2: a regular value of the smooth even sphere map has paired antipodal preimages, hence even cardinality. Contradiction. In dimension one, strict monotonicity forces opposite signs at ±t, whereas nonzero Q would have the same sign. Thus Q vanishes in some direction, ruling out β>1/(2+α) even pointwise. This includes C^{2,1} and C³, without oddness or rotation equivariance. The restriction to equal-dimensional homeomorphic fibers is essential to this proof.

## Attainment at every exponent (candidate extension)

For r in (1,3], put C_r(z)=||z||^{r-1}z, C_r(0)=0. Define the symmetric correction
H_r(a,b)=[C_r(a+b)-C_r(a)-C_r(b)]/(2^r-2).
Set F_r(a_i,z_ij)=(a_i, C_r(z_ij)-H_r(a_i,a_j)). The denominator is positive. H_r(a,0)=0 and H_r(a,a)=C_r(a), so all anchor hits and folds respect the formula; distinct images respect it by substitution and symmetry. Inversion uses C_r^{-1} after adding H_r. This gives a natural homeomorphism on every finite pointed set.

For r=k+α, k=1 or 2, 0<α≤1, C_r is C^{k,α}. Indeed it is smooth off zero and its j-th derivatives are homogeneous of degree r-j, bounded on the sphere. For j≤k these extend to zero with value zero by successive difference quotients. For the k-th derivative A, take x,y with d=||x-y||>0 and R=max(||x||,||y||). If d≥R/2 then ||A(x)-A(y)||≤2 M R^α≤2^{1+α}M d^α. Otherwise the connecting segment has norm ≥R/2 and the derivative of A is bounded there by M' (R/2)^{α-1}; the mean value estimate is at most M' d^α since d<R/2. The correction H_r is a linear combination of compositions with linear maps, so F_r has the same regularity. For r=3 the map is polynomial, hence smooth.

For completeness a nonoptimal global inverse bound follows from DC_r(z)≥||z||^{r-1}I as quadratic forms (also at zero). With d=x-y nonzero, projecting the segment y+sd onto the d direction gives
(C_r(x)-C_r(y))·d ≥ ||d||^{r+1} ∫_0^1 |s+c|^{r-1} ds ≥ (2^{1-r}/r)||d||^{r+1},
where c=(y·d)/||d||² and the integral is minimized at c=-1/2 by differentiation of its endpoints. Cauchy–Schwarz yields a global 1/r-Hölder inverse. On bounded output neighborhoods H_r is Lipschitz, so the reconstructed pair coordinates satisfy a two-point local 1/r estimate, as do unchanged singleton coordinates (for distances ≤1); summing finitely many coordinates preserves the exponent. Thus the obstruction is attained for each C^{1,α} and C^{2,α} class. For smooth maps the cubic attains 1/3 and the C³ obstruction applies.

For r=3 the better exact constant follows by direct expansion: with d=x-y and m=(x+y)/2,
(C_3(x)-C_3(y))·d=||d||²||m||²+2(m·d)²+||d||⁴/4.
Consequently ||C_3^{-1}(u)-C_3^{-1}(v)||≤4^{1/3}||u-v||^{1/3}, sharp for opposite nonzero vectors. This constant pertains to the radial inverse, not the full array normalizer.

## Literature and limitations

Classical Brouwer degree and mod-2 regular-value counting are established tools; see Golasiński and Gómez Ruiz, [Brouwer degree of polynomial maps](https://doi.org/10.1007/s40062-013-0050-7), J. Homotopy Relat. Struct. 9 (2014), 95–108, for adjacent degree machinery. The radial inequality is standard; see Lindqvist, [Notes on the p-Laplace Equation](https://jyx.jyu.fi/bitstream/handle/123456789/54658/Lindqvistplaplacenotes.pdf?sequence=1), 2nd ed., §12, with p=r+1. The derivation here does not require that reference. The proposed contribution is the application to the repeated-pair naturality obstruction and matching regularity spectrum; priority not established. No dimension-uniform estimates or arbitrary functor classification are claimed. No computational tests are needed for the argument.

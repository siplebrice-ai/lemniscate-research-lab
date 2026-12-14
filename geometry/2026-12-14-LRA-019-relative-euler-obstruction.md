# Complementary-stratum Euler obstruction for continuous dihedral roots

**LRA-019 / 2026-12-14.** Internally reconstructed proof from the Geometry track; external specialist review and originality assessment outstanding. This replaces the mixed-scalar open case in the [earlier note](2026-12-14-LRA-019-conductor-parity-and-ancillary-cost.md), without deleting it. No knot classification or smoothness assumption is needed.

Let p≥3 be odd, D_(2p)=<r,s | r^p=s²=1,srs=r^(-1)>. W_a is the real plane C with rotation by 2πa/p and reflection by complex conjugation. Let V=1^d⊕epsilon^e⊕W_a⊕W_b with a,b nonzero modulo p. For positive even n, a continuous D-equivariant H with H^n=−I exists exactly when a=±b modulo p and d,e are even.

## Relative degree lemma

Let Z be a finite-dimensional manifold homotopy equivalent to S^(m−1), m positive even, with a free C4 action. Its Borel fibration has total space homotopy equivalent to the quotient manifold Z/C4, whose integral cohomology vanishes above its dimension. Its integral Serre spectral sequence has only rows 0 and m−1, with sole possible differential d_m. If the generator acts by −1 on the upper cohomology, the even columns of the upper row vanish (cyclic group resolution with alternating maps −2 and 0). The positive even lower columns Z/4 cannot then be killed, contradiction. Thus the action on that row is trivial. With t in degree two, H*(BC4;Z)=Z[t]/(4t). Multiplicativity implies d_m(t^k u)=t^k d_m(u) for a top generator u. Unless d_m(u) is a generator of H^m(BC4;Z)=Z/4, nonzero classes survive in arbitrarily high even lower columns, contradiction. For an equivariant map f:Z→Z' between two such spaces, naturality gives e_Z'=deg(f)e_Z, with e_Z=d_m(u). In particular two equivariant maps between the same spaces over the same BC4 cannot have degrees +1 and −1.

## Application

Replace H by H^(n/2); it is now a square root of T=−I, hence a homeomorphism and generates a free C4 action off 0. It commutes with r,s,T. Orientation on the full-group fixed space and rotation-fixed space implies d,e even. Define P=V^s and Q_j=r^j V^(Ts). These are invariant under H and complementary (odd p makes all relevant cosines nonzero). E=V minus P and Q_0 minus 0 are manifolds homotopy equivalent to S^(e+1), via ordinary linear projection along P for E. Both carry free C4 actions. The maps f_j:Q_0 minus 0→E, x↦r^j x, are equivariant for the same generator. Choose orientations so f_0 has degree +1. Projecting f_j along P computes its ordinary degree as sign(cos(2πaj/p)cos(2πbj/p)). By the lemma these signs must all be +1. No equivariance of the projection is needed.

For unit weights normalize a=1, q=b/a modulo p. The positive-cosine set I=[−floor(p/4),floor(p/4)] modulo p must satisfy qI=I. For p=3 the conclusion q=±1 is automatic. Otherwise its length l is at most (p+1)/2, and for nonzero h at cyclic distance δ from 0 the intersection |I∩(I+h)|=max(0,l−δ); the other wrap term vanishes. Hence the intersection is l−1 exactly for h=±1. Multiplication by q preserves intersection counts, giving q=±1. If conductors differ, the fixed-space parity argument in the previous note rules out a root: for each divisor j of p, dim V^<r^j,s>=d+sum_(c|j,c>1) M_c, forcing every conductor multiplicity M_c even. Equal conductors reduce to the effective odd order and unit weights. Conversely pair the equal planes (conjugating one when the weights differ by sign), and pair scalar lines of each type; rotate every pair by π/n with real coefficients. Odd n admits T itself.

## More than two planes

For V=1^d⊕epsilon^e⊕sum W_a^(m_a), the same proof (m=e+sum m_a positive even by orientation) requires sum m_a χ_a(j)=0 mod 2 for each j, with χ_a(j)=1 iff 4 min(aj mod p,−aj mod p)>p. Combine with conductor parity. For p=5 the two weight columns are independent, giving a full classification: all irreducible multiplicities even is necessary and sufficient.

This linear test is NOT sufficient in general. An independent exact integer enumeration finds first rank deficiency at p=15 among odd orders 3..201: weights 1,2,4,7 each once satisfy every sign and conductor parity constraint. At prime p=17 all eight weights 1..8 once also satisfy them. These are counterexamples to completeness of the tests, not constructions of nonlinear roots. The first unresolved examples should be investigated with additional complementary strata or stronger invariants.

## References and status

Adem and Smith, [Periodic complexes and group actions](https://doi.org/10.2307/3062102), Ann. Math. 154 (2001), 407–435, provides the general spherical-fibration/periodicity context. The two-row proof is given explicitly above. The Geometry track reports 949,540 exact sign-vector comparisons; those were not independently rerun. The coordinator independently reconstructed the transgression and degree argument and ran the combined parity-rank enumeration, not a computational proof of the topology. No external peer review or novelty claim.

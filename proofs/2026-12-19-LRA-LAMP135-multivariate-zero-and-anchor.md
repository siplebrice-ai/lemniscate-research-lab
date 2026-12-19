# Sharp zero-versus-nonzero conjugacy depth in fixed spatial rank, with anchored translation separation

2026-12-19 | LRA-LAMP135. Evidence: analytical proof candidate, independently reconstructed from the LAMP133 multivariate and LAMP134 aperiodicity results, with a multivariate anchored synchronization extension. Not peer reviewed; novelty unverified. Assumptions: fixed prime p, fixed k>=2, standard finite generating set for the restricted wreath product F_p wr Z^k. No assertion about the sharp unrestricted growth rate.

## 1. Statements and scope

Let D_0(n) be the maximum, over equal-displacement pairs of word lengths <=n with exactly one folded lamp function zero, of the minimum order of a finite quotient separating their conjugacy classes. Then

    D_0(n) = exp(Theta_{p,k}(n sqrt(log(2+n)))).

In particular, changing direction, prime-to-p displacement or spatial rank cannot improve the lower bound by a zero-versus-nonzero construction. This is stronger than the previously restricted barriers in LAMP127–128. The second result below gives the same upper bound for a specified family of two-nonzero pairs with exact leading-layer translation anchors. It does not cover unanchored leading layers.

## 2. Bounded coordinate change and folding

A pair (f,w),(g,w) is conjugate precisely if its folded lamps on Z^k/<w> are translates. The kernel of summation over w-orbits is (X^w-1) times the finitely supported lamp module, by finite telescoping; for w=0 the kernel is zero. Thus separation is obtained by an equivariant lamp map that annihilates w and detects a nonzero folded lamp, or excludes every common translation of two folded lamps. Restrict the resulting finite semidirect product to the actual homomorphic image.

For w!=0 write w=ebv, v primitive, b=p^j, e prime to p, L=||v||_infty, ebL<=n. There is a matrix T in GL_k(Z) with Tv=e_1 and entries O_k(L). To see this, Lambda=v^perp intersect Z^k has covolume ||v||_2 in its real span: choose any integer row rho with rho.v=1, append a lattice basis of Lambda, and the resulting rows are an integer basis of Z^k. Its determinant has magnitude covol(Lambda)/||v||_2=1. All successive minima of Lambda are >=1, so Minkowski's second theorem bounds its largest minimum by O_k(L). Short independent vectors of length O_k(L) give a lattice basis of length O_k(L): use their successive rational spans, choose a generator of each rank-one successive lattice quotient, and subtract integer multiples of the earlier independent vectors so its coefficients in the earlier directions lie in [0,1); the new leading coefficient has magnitude <=1. This generates the saturated flag lattices successively. Reduce the perpendicular component of rho in the parallelepiped of that basis. Its norm is now O_k(L), with parallel component of length 1/||v||_2. These k rows give T. The original cursor walk maps to a walk of length N=O_k(nL), with coordinate magnitudes O(N). All packing estimates below use this transformed metric, not an unsupported bound on T^{-1}.

Let K0=F_(p^d0), d0=ord_e(p)<=e (d0=1 for e=1). Folding and splitting X^(eb)-1 over K0 yields components

    K0[U,Y_1^+-1,...,Y_r^+-1]/(U^b),   r=k-1,
    X=zeta(1+U), zeta^e=1.

The component coordinates in the cyclic variable W=1+U, W^b=1, are sums of original coefficients weighted by zeta^x, supported in the projection of the transformed walk onto C_b x Z^r. At least one component of a nonzero folded lamp is nonzero, by Chinese remaindering and scalar extension.

## 3. Packing the leading residues

Write a nonzero component P=U^a C(U,Y), a<b, h=b-a, A(Y)=C(0,Y)!=0. Let g be the largest p-power <=h and P0=min(pg,b). Since P0>=h, U^P0 P=0 and W^P0 P=P. In every nonempty transverse row, the support contains a full W^P0-orbit of b/P0 points. Decompose

    A(Y)=sum_{0<=rho_i<g} Y^rho H_rho(Y_1^g,...,Y_r^g).

For a fixed residue vector rho, each nonzero term of H_rho corresponds to a distinct nonempty row in rho+g Z^r. Select an axial orbit in each. The selected points are pairwise at cylinder l1 distance >=g (if an orbit is a singleton there is nothing to check within that row). A cursor walk of length N visits them, so

    (|supp H_rho| b/P0 - 1) g <= N,
    |supp H_rho| <= p N/b + 1 = O_{p,k}(nL/b).

The same packing holds for component differences of translated lamps whenever the representative axial shift is <=eb and transverse shift has coordinate magnitude O(N), by concatenating the two translated walks with a connector of length O_k(N). It also holds for a single translated component. Exponents have magnitudes O(N).

## 4. Sparse multivariate detection and aperiodicity

Let P_i (a fixed number) be nonzero Laurent polynomials over K0, with <=s terms each and exponents bounded in magnitude by M. Choose one exponent a_i of each. For every other exponent a, include in J each nonzero coordinate of a-a_i in absolute value; also include lcm(1,...,s). Optionally multiply J by finitely many prescribed nonzero integers of magnitude O(M). Then log J=O_r(s log(2+M)) for a bounded number of polynomials. Choose D with m=q^D-1 not dividing J, q=p^d0. The standard identity lcm_{j<=T}(q^j-1)=prod_{j<=T} Phi_j(q) implies log lcm=Theta(T^2 log q) uniformly in q>=2. For example log Phi_j(q)=phi(j) log q+O(1), by the Mobius product and sum_{i>=1}|log(1-q^-i)|<infinity uniformly. Thus we may choose K=F_(p^d), d=d0 D, with

    d=O_{p,r}(d0+sqrt(d0 s log(2+M))).

Reduce the exponents coordinatewise modulo m. The chosen term survives: a collision would force m to divide a nonzero coordinate difference and hence J. Thus the polynomial is nonzero on some point of (K^*)^r, since evaluation on this torus is an invertible finite Fourier transform of the group algebra.

In fact each reduced support has trivial translation stabilizer. If a nontrivial stabilizer exists, select an element t of prime order ell. Its free action on the support gives ell<=s. Some coordinate t_j has order ell modulo m, hence is a nonzero residue multiple of m/ell. The translate of the surviving anchor term is another support term, arising from an exponent a of the original polynomial. Therefore m divides ell(a-a_i)_j, where the integer difference is nonzero, and ell(a-a_i)_j divides J. Contradiction. (The bound uses a constant number of protected polynomials, not an unbounded family.)

Consequently the set E of torus evaluation points where a protected polynomial is nonzero collectively separates all exponent translations modulo m: if alpha^delta=1 for every alpha in E, then (Y^delta-1)P vanishes at every torus point. Fourier invertibility implies translation by delta stabilizes the reduced polynomial and its support, hence delta=0 mod m in every coordinate. In dimension one this says the least common multiple of the orders of nonzero evaluation points is m. It does NOT assert a primitive evaluation point exists. Nor does it require different sparse polynomials to have a common nonzero evaluation.

For a leading residue H_rho, take its coefficientwise g-th root Htilde_rho in K0. If Htilde_rho(alpha)!=0, then H_rho(alpha_1^g,...,alpha_r^g)!=0. The expansion of A(alpha+z) modulo (z_1^g,...,z_r^g) is nonzero because the products (alpha+z)^rho form a basis of this quotient. In particular it has a nonzero term of total degree <=r(g-1)<rh. With s=O(nL/b), M=O(N), the bound just obtained is

    d=O_{p,k}(e+sqrt((e n L/b) log(2+n))).

## 5. Shared-parameter precision compression

Work in K[[t]]. For a univariate polynomial of degree <=D use units u_i=1+t sum_l i_l t^l, 0<=i<=D, where i_l are the base-p digits of i. The Lagrange denominator at i has valuation sum_{j!=i}(1+v_p(i-j))<=D+sum_{l>=1} floor(D/p^l)<=2D (count multiples on each side, or use the factorial valuation). Numerator coefficients are integral. Thus if all grid values of a polynomial are divisible by t^B, all coefficients are divisible by t^(B-2D). Tensoring grids for degrees D_0,...,D_r loses at most 2 sum D_i in valuation. This is coefficient extraction, not a claim that a finite base field contains arbitrarily many distinct constants.

For a component P=U^a C(U,Y), assume C(0,alpha+z) has a nonzero coefficient z^beta with |beta|<=r(h-1). Put D=2rh, S=8(r+1), R=Sr+3+4r^2. Substitute U=t^R u_0, Y_i=alpha_i+t^S u_i, where each u is from its grid of degree h-1 in U and D in each transverse coordinate. After factoring t^(Ra) u_0^a, truncate the formal Laurent Taylor expansion of C to transverse degrees <=D in each variable. Omitted terms have valuation >=S(D+1)>S rh+2(h-1+rD). The coefficient of the U-degree-zero, beta term in the substituted polynomial has valuation S|beta|<=Srh. The tensor interpolation estimate guarantees a grid value of valuation <=Srh+2(h-1+rD)<Rh. Omitted terms cannot cancel it. Hence some substitution detects P modulo t^(Rb). Every substitution is well defined for Laurent variables (Y_i are units), and X^(eb)=1.

Each ring has order p^(d R b) and the acting image of Z^k has order at most (eb) [(p^d-1) p^ceil(log_p(Rb))]^r. The resulting separating quotient for zero versus nonzero has

    log |Q| = O_{p,k}(bd+log(2+n))
            = O_{p,k}(be+sqrt(benL log(2+n)))
            = O_{p,k}(n sqrt(log(2+n))).

For w=0 choose a field of degree O_k(log(2+n)) with multiplicative order greater than the exponent span in every coordinate, and detect the nonzero lamp directly on its torus. A one-dimensional additive field module with the k coordinate scalars gives a polynomial-sized quotient. These proofs do not assume that the original finite separating quotients are split.

## 6. Multivariate anchored translation separation

This subsection is a conditional extension to two-nonzero folded lamps. For each axial shift i modulo eb in the split components, absorb X^i into the first lamp. Suppose at least one component has unequal U-orders (including one zero), or else, in every nonzero component, the leading polynomials admit an exact transverse shift. In the latter case ignore zero-zero components. This hypothesis is required for each i; no claim is made when some leading polynomials are unanchored.

Unequal orders are excluded by the detector in Section 5, since multiplication by any transverse monomial is a unit and does not change the leading total Taylor order. Suppose instead that a nonzero component has leading polynomials A and B=Y^j0 A. The vector j0 is unique, with coordinates O(N), because A has finite nonempty support. Let h=b-a for the common leading order. Let Pstar be the least p-power >=16rh, set S=32(r+1), R=floor(S Pstar/h). Then R is bounded solely in terms of p,r and

    R h <= S Pstar,   R h >= S Pstar-h.

Choose a nonzero Frobenius-root residue of A and, if the component discrepancy D=G-Y^j0 F is nonzero, one of its leading coefficient. By Section 4 these two polynomials can share a field of the stated degree bound, without requiring a common nonzero torus evaluation. For each point alpha at which the anchor residue is nonzero, take the full tensor grid of degree h-1 in U and Pstar in each transverse coordinate with U=t^R u_0 and Y_l=alpha_l+t^S u_l. If a proposed j survives all these nodes modulo t^(Rb), factor U^a as in Section 5. Truncate transverse Taylor terms beyond Pstar in any coordinate; omitted terms have valuation >=S(Pstar+1)>Rh. Interpolation forces all coefficients of the truncated substituted difference to have valuation >=Rh-E, E=2(h-1+r Pstar).

In particular the leading polynomial A(alpha+z)[(alpha+z)^j0-(alpha+z)^j] has total Taylor order at least (Rh-E)/S: if its order exceeded Pstar this is automatic; otherwise a coefficient of its lowest degree is in the tensor truncation. The anchor polynomial has order <rh. Since h<=Pstar/(16r) and S=32(r+1),

    (Rh-E)/S - rh > Pstar/p.

The total Taylor order of 1-(alpha+z)^delta, delta=j-j0, is zero if alpha^delta!=1, infinity if delta=0, and otherwise exactly min_{delta_l!=0} p^v_p(delta_l): expand each factor by Frobenius, noting that the lowest nonconstant terms in distinct variables cannot cancel. This also holds for negative exponents. Total order is additive for products in a power series domain. Therefore each anchor point forces alpha^delta=1 and every delta_l divisible by Pstar. The collective Fourier property forces delta=0 mod m in each coordinate.

For any detector point beta in the same field, beta^delta=1 follows from this modular condition. The detector evaluations of (Y^delta-1)F then vanish modulo t^(Rb), since each transverse variable has perturbation of valuation S, each delta_l is divisible by Pstar, S Pstar>=Rh and F is divisible by t^(Ra). If D is nonzero, its leading order a_D>=a, h_D=b-a_D<=h. Choose beta detecting its residue. A subgrid with U-degree h_D-1 and transverse degrees 2rh_D detects D by the Section 5 argument: R is larger than the constant required there, the same S is larger, and the inequalities still hold. Explicitly the coefficient bound is S r h_D+2(h_D-1+2r^2 h_D)<R h_D because R>=16Sr-1; the omitted valuation S(2rh_D+1) exceeds it. This contradicts a common matching translation. (The detector grid may be taken separately, with the same R,S, field and alpha-independent choice of interpolation nodes.) Thus a nonzero discrepancy after its leading anchor excludes all translations for that fixed i.

If instead every component is exactly translated, but two components have different exact shift vectors j1,j2, protect their anchor residues in one common field, and include in J one nonzero coordinate of j1-j2. The anchor grids for each component, with their own h,R, enforce j=j1 and j=j2 modulo m coordinatewise. This is impossible since m does not divide the protected coordinate. This handles incompatible shifts without forcing the two anchor polynomials to be nonzero at the same torus point.

Take the union of finite families over all i. For each fixed i the preceding alternatives exclude every transverse translation; if all components had an identical exact shift the original folded lamps would have been conjugate. The union is finite although potentially large. The common acting image H of Z^k is finite abelian of generator rank at most k. Each evaluation's matching set in H is empty or a coset of its stabilizer. At most k+1 such cosets have empty intersection: take a primary component where inconsistency occurs, choose at most k generators for the sum of annihilator subgroups in its dual from the union of those subgroups (choose a basis modulo the primary prime and lift), and add one inconsistent coset if the corresponding selected cosets meet. This retains an empty intersection. Passing to the image of H on the selected rings cannot create a match, as every element lifts. Their semidirect product, restricted to the actual image, gives log |Q|=O_{p,k}(n sqrt(log(2+n))). The argument does not bound the number of field evaluations by a constant before coset compression. It also does not infer a common exact shift from modular aperiodicity alone.

## 7. Lower bound and exact restricted growth

For b=p^j, s=floor(sqrt j), take m=p^ceil(log_p s) lcm_{d<=s}(p^d-1), for large j. Then m<=b. The lamps (X-1)^(b-1)(Y^m-1) consist of two full rows at distance m, with common displacement b e_1. The word length is O(b) and the folded lamp is nonzero.

In any finite separating quotient, let V be the elementary abelian p-group image of the lamp subgroup, with commuting invertible actions X,Y. In W=V/(X^b-I)V, the image of (X-I)^(b-1)(Y^m-I) applied to the origin lamp must be nonzero (otherwise a lamp conjugator exists). Write U=X-I, U^b=0. On S0=U^(b-1)W, Y^m is not identity. Every invertible operator of dimension <=s over F_p has order dividing m: its eigenvalues have degrees <=s, and its unipotent part has order dividing p^ceil(log_p s). Hence dim S0>=s+1. Each filtration quotient U^i W/U^(i+1)W surjects onto S0 via U^(b-1-i), so dim V>=b(s+1). The quotient order is at least p^(b(s+1)). Monotonicity and bounded ratios of consecutive b imply the lower bound exp(Omega(n sqrt(log n))) for all large n, for every fixed k>=2. This proves the sharp D_0 classification with Section 5. The lower-bound argument does not require a split quotient.

## 8. Antecedents and limits

* Ferov–Pengitore, Bounding conjugacy depth functions for wreath products of finitely generated abelian groups, JGCC 15 (2023), DOI 10.46298/jgcc.2023.15.1.11728, https://gcc.episciences.org/11728/pdf, Questions 6.1–6.2 at printed pp. 2:31–32. They ask about the unrestricted growth, not D_0. The prospective quantitative advance is a sharp bound for the entire zero-versus-nonzero class and a further anchored class, not the full unrestricted question.
* Arnold–Giesbrecht–Roche, Sparse interpolation over finite fields via low-order roots of unity, https://arxiv.org/abs/1401.4744; Arnold–Roche, multivariate sparse interpolation via randomized Kronecker substitution, https://arxiv.org/abs/1401.6694. Modular collision avoidance and sparse substitution are background. The use of aperiodic support to enforce all translation congruences collectively avoids multiplying two sparse polynomials.
* Minkowski's second theorem and elementary lattice basis reduction, tensor Lagrange interpolation, and Domokos–Szabo, Helly dimension of algebraic groups (2011), DOI 10.1112/jlms/jdq101, are established tools. No novelty claimed for them individually.
* Internal dependencies and provenance: LAMP126 lower-bound construction (4506d55e48bb4e7fca919d7aedd7750bd08a4474), LAMP130 interpolation and packing (c1e960d08be2ab747e450eb17bcc089920bdb2e9), LAMP132 mixed-component setup (ca743db7d60c381519a7f2e7fc0c2b35687f6de5). All mathematical arguments needed here are restated. No reliance on the asserted correctness of the unrestricted LAMP132 upper bound.

Falsification criteria: a counterexample to the bounded coordinate transform, the row packing, tensor coefficient extraction, collective translation constraints, or the filtration lower bound invalidates the corresponding claim. Independent referee-level proof reconstruction and primary-literature comparison are needed; a known equivalent theorem or immediate corollary defeats originality. The remaining substantive obstacle is unanchored leading-layer translation exclusion at linear rather than quadratic sparsity cost. No conclusion on the general sharp rate follows from the present note.

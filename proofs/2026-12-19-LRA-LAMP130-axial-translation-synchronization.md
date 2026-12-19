# Sharp conjugacy depth with prime-power axial displacement in rank two

2026-12-19 | LRA-LAMP130-AXIAL. Evidence: analytical proof candidate, combining the Foundations sparse simultaneous-translation argument and Geometry's nonseparable packing approach with an independent completion of the equal-leading-layer case using a p-power-aligned precision threshold. Not peer reviewed; no priority assertion. Historical LAMP126–128 files remain unchanged.

## Statement and scope

Fix p prime and the standard generators of G=F_p wr Z^2. Let D_ax(n) maximize the least order of a finite separating quotient over nonconjugate pairs of words of length <=n whose common displacement is b e_1, b=p^j, j>=0. Then

    D_ax(n)=exp(Theta_p(n sqrt(log(2+n)))).

This is a restricted sharp classification. Arbitrary displacement (including a varying primitive direction or prime-to-p part) is not covered. The lower bound is LAMP126; the proof below independently supplies an upper bound for arbitrary pairs, including nonzero/nonseparable configurations. The standard generators allow each word to be represented by a cursor walk of length <=n; all implicit constants depend on p.

## 1. Fold and pack

Folding sums lamps along cosets of b e_1. Finite telescoping shows the kernel of this operation is (X^b-1) times the Laurent lamp module. Consequently the pair is conjugate iff its folded lamps F,G in S=F_p[U,Y^±1]/(U^b), U=X-1, satisfy G=X^i Y^j F for integers i,j. Here X=1+U, X^b=1. Folded coordinates lie on a cylinder of circumference b and transverse coordinate magnitude <=n.

For any nonzero folded P of U-order a, let h=b-a, g the largest p-power <=h, and P0=min(pg,b). Then U^P0 P=0, so X^P0 P=P. Its leading coefficient A(Y)=[U^a]P has decomposition A=sum_{r=0}^{g-1}Y^r H_r(Y^g). Each nonzero coefficient of H_r identifies a transverse row with nonzero lamps; one axial orbit of length b/P0 lies in that row. For a fixed r, choose such an orbit in each of its nonzero rows. Distinct selected points have cylinder distance >=g (within a row the separation is P0, between rows at least g). If a walk of length N visits the support, then (|supp H_r| b/P0-1)g<=N, hence |supp H_r|<=pN/b+P0/b. For N=O(n), b<=n, this is O_p(n/b). This argument applies to differences of translates by shifts of length O(n): concatenate the translated original walks using connectors of length O(n). It does not require separability of P.

## 2. Sparse detection and simultaneous shift obstruction

For a nonzero t-term Laurent polynomial with exponent span M, choose a protected exponent e. If its evaluation vanishes on all F_(p^d)^*, then reduction modulo Y^(p^d-1)-1 is zero and p^d-1 divides at least one nonzero difference from e to another exponent. Therefore p^d-1 divides their product Delta. The standard identity log lcm_{1<=d<=D}(p^d-1)=Theta_p(D^2) (cyclotomic product, see LAMP127) implies some alpha in F_(p^d)^* has nonzero evaluation with d=O_p(1+sqrt(t log(2+M))). A monomial needs only d=1. If H_r(alpha)!=0 for some residue polynomial then v_t(A(alpha+t))<g: divisibility by the minimal polynomial q of alpha to power g would force every H_r divisible by q, by q(Y)^g=q(Y^g) and the unique residue decomposition. To find a common such alpha for two leading coefficients, apply detection to the product of one nonzero residue polynomial of each. Its term count is O_p((n/b)^2), span O(n), so d=O_p((n/b)sqrt(log(2+n))).

We also need the following simultaneous shift lemma. Suppose two finite indexed families of Laurent polynomials each have at most s terms per polynomial and exponents of magnitude O(n), and there is no common integer q with B_l=Z^q A_l for all indices l. Assume at least one is nonzero. If one corresponding pair is zero versus nonzero, sparse detection supplies a modulus m=p^d-1 preserving that mismatch. Otherwise choose a nonzero anchor pair. Protect all internal exponent differences of its two polynomials from collision modulo m. Fix one exponent of the first anchor; matching it to an exponent of the second yields <=s integer candidate shifts. For each candidate choose one mismatching polynomial pair and protect one nonzero exponent in its difference against collision with the other terms. The product of all protected nonzero differences has log magnitude O(s^2 log(2+n)). The lcm bound gives d=O_p(1+s sqrt(log(2+n))) such that m does not divide that product (empty product treated as 1; choose m>1). In particular no protected difference vanishes modulo m. Any modular shift aligning the anchor must be congruent to a candidate, yet that candidate's protected term survives. Hence no shift aligns all pairs modulo Z^m-1. This holds regardless of the number of indexed polynomials.

## 3. Finite family of ramified evaluations

For K a finite field of characteristic p, v_t the t-adic valuation, and polynomial C(z) in K[[t]][z] of degree <=D, use nodes u_i=1+t sum_h i_h t^h, 0<=i<=D, where i_h are base-p digits. These are units, and v_t(u_i-u_j)=1+v_p(i-j). Thus each Lagrange denominator has valuation <=D+sum_{h>=1} floor(D/p^h)<=2D. Evaluation of the Lagrange identity at zero shows

    min_i v_t(C(u_i)) <= v_t(C(0))+2D

when C(0)!=0. Equivalently, if all values have valuation >=L, then the constant coefficient has valuation >=L-2D, also allowing zero constant coefficient.

For P=U^a(A(Y)+higher U terms) choose alpha in K^* and let c=v_t(A(alpha+t))<h=b-a. Substitute U=t^R u_i, Y=alpha+t into K[t]/(t^(Rb)), with D=h-1 and R>=4. This respects X^b=1 in characteristic p. Some node gives a value of valuation <=Ra+c+2(h-1)<Rb, so detects P. Conversely, if all nodes vanish modulo t^(Rb), factoring out t^(Ra)u_i^a and using the same interpolation gives c>=Rh-2(h-1). The nodes are fixed independently of P once the degree bound, field and R are chosen; this is necessary for translation synchronization. Negative Laurent exponents are valid since Y is a unit.

Each resulting ring has size p^(d R b); the order of multiplication by X divides b and that by Y divides (p^d-1) times the least p-power >=Rb. For bounded R and d=O_p((n/b)sqrt(log(2+n))), the logarithm of the size of the ring and its acting group is O_p(n sqrt(log(2+n))).

## 4. Excluding all translations

It suffices to produce a finite family of such small ring evaluations for which no translation (i,j) matches all images. We will compress the family in Section 5, so the number of evaluations is not a size cost.

Case I. One lamp is zero, or F and G have different U-orders. Every translated difference has the same leading coefficient up to multiplication by a unit Laurent monomial, and the same order a. Choose alpha using Section 2 and R=4. For every i,j the leading coefficient has valuation c<h, so at least one of the fixed nodes in Section 3 excludes that translation.

Case II. Both have U-order a, leading coefficients A,B, and there is no j with B=Y^j A. For each r modulo g (g as in Section 1), compare B with Y^r A using the decomposition by residues modulo g. Shifting by Y^r permutes residue polynomials and multiplies some by Z=Y^g, preserving sparsity and O(n) exponent bounds. There is no common shift q of these families. Apply the simultaneous shift lemma with s=O_p(n/b) to find m_r=p^d-1, d=O_p((n/b)sqrt(log(2+n))). For every j congruent to r modulo g, B-Y^j A is nonzero modulo Y^(gm_r)-1=(Y^m_r-1)^g. Thus some alpha in F_(p^d)^* gives valuation <g<=h. Include all these alpha and the Section 3 nodes with R=4. At least one evaluation detects the full difference G-X^iY^jF for every i,j, since X^i has constant U-coefficient 1 and the leading coefficient at that alpha is B-Y^j A.

Case III. Both have U-order a and B=Y^j0 A for a unique j0 (finite support, nonzero). We have |j0|<=2n. For each i modulo b put D_i=G-X^iY^j0 F. Every D_i is nonzero, of order a_i>=a, and its support admits an O(n)-length cursor walk (Section 1). By the common-alpha construction in Section 2 find K_i and alpha_i such that the multiplicities of A and of the leading coefficient of D_i at alpha_i are respectively c<h and c_i<b-a_i. The degree d_i is O_p((n/b)sqrt(log(2+n))).

Here a precision choice is essential: merely detecting D_i and restricting a proposed j modulo the residue-field order need not exclude its p-primary part. Choose the smallest p-power Pstar>=16h and set R=floor(Pstar/h). Then 16<=R<16p+1, Rh<=Pstar, and

    Rh-2(h-1)-c > Pstar-4h >= 3 Pstar/4 > Pstar/p.

Include the nodes of degree h-1 in the ring K_i[t]/t^(Rb), with U=t^R u and Y=alpha_i+t. Suppose for this fixed i a proposed j matches all its nodes. Interpolation applied to G-X^i Y^jF implies

    v_t(A(alpha_i+t) (Y^j0-Y^j)) >= Rh-2(h-1).

Therefore v_t(1-Y^(j-j0))>Pstar/p. For any nonzero integer delta, this valuation is zero if alpha_i^delta!=1, and otherwise it equals p^v_p(delta); this follows by Frobenius and the nonzero first-order coefficient of the prime-to-p power, also for negative delta. For delta=0 it is infinity. Hence the valuation is at least Pstar>=Rh. Since every evaluated F is divisible by t^(Ra), the term (Y^j-Y^j0)F vanishes modulo t^(Rb) at every node. Equality at all nodes would now imply that D_i vanishes at all nodes. But applying interpolation to D_i with degree b-a_i-1 and c_i<b-a_i yields a nonzero evaluation: the first b-a_i nodes are a subset of those included. Contradiction. This rules out every translation with this i; repeating for the finitely many i modulo b excludes all translations.

This p-power-aligned precision argument independently completes the equal-leading-layer case. No assertion is made that this was the missing conclusion of any earlier report.

## 5. Compress to a small finite quotient

For the whole finite evaluation family let Q be the image of Z^2 acting by multiplication by X,Y across all rings. It is finite abelian of generator rank at most two; b e_1 is in the kernel. Each ring's matching translations form an empty set or a coset of a subgroup of Q. Their intersection is empty by Section 4.

At most three constraints suffice: if none is empty, pass to a primary component with inconsistent cosets. In its dual, the sum of the annihilator subgroups is generated by at most two elements chosen from their union (choose a basis modulo the primary prime, and lift using finite p-group generation). The corresponding at most two subgroups have the same intersection as all subgroups. If the chosen cosets have a common point, their intersection is one coset of this common subgroup; at least one other original coset excludes it entirely. The primary inconsistency suffices for the full Q. This is the usual finite abelian coset Helly argument.

Keep only the selected rings and replace Q by its image in their acting groups. No matching translation can appear, because each element of the smaller image lifts to Q. Its order is bounded by the product of the selected acting-group orders, not by that of the original large family. Form the semidirect product of their additive groups by this smaller acting group. The equivariant lamp evaluation is a homomorphism from G, sending common displacement to identity. The images of the two lamps are not conjugate, since conjugacy within the abelian lamp subgroup is precisely an acting-group orbit. Restrict to the actual homomorphic image. Section 3 bounds the quotient order by exp(O_p(n sqrt(log(2+n)))). This proves the claimed upper bound.

## 6. Matching lower bound and limits

For b=p^j, s=floor(sqrt j), m=p^ceil(log_p s) lcm_{d<=s}(p^d-1), use zero versus (X-1)^(b-1)(Y^m-1) at displacement b e_1. For large j, m<=b by the bound lcm<=p^(s(s+1)/2). The two rows of b lamps give word length O(b). In any separating quotient, fold the image of the lamp group by X^b-I to get W, where U^b=0. Separation forces (Y^m-I) nonzero on U^(b-1)W. Every invertible operator over F_p of dimension <=s has order dividing m by its eigenvalue degrees and unipotent part; hence dim U^(b-1)W>=s+1. Every successive U-filtration quotient surjects onto U^(b-1)W. The quotient order is at least p^(b(s+1)). This holds without assuming a split quotient and establishes the lower bound at all large lengths by monotonicity and bounded ratios of successive powers b. See LAMP126 for the earlier proof.

## 7. Literature and falsification

The closest identified quantitative antecedent is Ferov–Pengitore, Bounding Conjugacy Depth Functions for Wreath Products of Finitely Generated Abelian Groups, JGCC 15 (2023), DOI 10.46298/jgcc.2023.15.1.11728, https://gcc.episciences.org/11728/pdf, Questions 6.1–6.2 (printed pp. 2:31–32). The restricted sharp bound here is stronger on its specified subfamily than the published general upper bound, not a solution of the unrestricted sharp-growth problem. Bhargava, P-orderings (1997), DOI 10.1515/crll.1997.490.101, is a primary antecedent for valuation interpolation; Arnold–Giesbrecht–Roche, https://arxiv.org/abs/1401.4744, for sparse modular interpolation; Domokos–Szabo, DOI 10.1112/jlms/jdq101, for coset Helly. These methods are background individually. The prospective novelty is the sharp quantitative conjugacy result through travel-cost packing, simultaneous shift exclusion and p-power-aligned ramification. An existing equivalent restricted upper bound or a theorem immediately implying it defeats the novelty hypothesis; searches are not certification. A counterexample to metric packing, the simultaneous shift lemma, or the finite evaluation synchronization (especially Case III) defeats the proof. An independent review of these obligations and a full literature comparison remain necessary. Do not infer unrestricted growth from this note.

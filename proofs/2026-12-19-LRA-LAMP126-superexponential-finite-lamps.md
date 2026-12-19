# Superexponential conjugacy depth for higher-rank finite lamplighters

2026-12-19. LRA-LAMP126-LOWER / LAMP126-MODULAR. Evidence: analytical proof candidate, reconstructed from independent internal mathematical reports (lower bound from Foundations, upper bound from Geometry); neither peer review nor novelty certification. This is a self-contained companion to LAMP125, not a replacement of historical files. No dependence on TRACE12 or previous automata results.

## Statement

Fix a prime p and k>=2. Let G=F_p wr Z^k be the restricted wreath product with standard acting generators and the lamp at the origin. Write D(n) for conjugacy depth (maximum, over nonconjugate pairs of word length at most n, of the smallest order of a separating finite quotient). There exist positive constants c,C depending on p,k such that, for sufficiently large n,

    exp(c n sqrt(log n)) <= D(n) <= exp(C n log n).

This is a proposed affirmative answer to the qualitative finite-lamp part of Ferov–Pengitore (2023), Question 6.1, and negative answer to the specific proposed lower bound exp(n^k). It gives an affirmative answer to the finite-lamp inequality in Question 6.2 for k>=2; rank one has the previously known exponential classification. Exact asymptotic growth in higher rank remains unresolved.

## Lower bound: coupled commuting operators

Use two independent acting generators X,Y. Identify the lamp module with the Laurent polynomial algebra over F_p in k variables. Set b=p^j, s=floor(sqrt(j)), L=lcm_{1<=d<=s}(p^d-1), and choose a minimal with p^a>=s. Put m=p^a L. For all sufficiently large j, m<=b: L<=p^{s(s+1)/2}, and a=O(log s).

Define F=(X-1)^{b-1}(Y^m-1) and consider u=(0,b e_1), v=(F,b e_1). Since (X-1)^{b-1}=1+X+...+X^{b-1} in characteristic p, F has two rows of b nonzero lamps, at second coordinate 0 and m. A path traversing the two rows and returning to cursor b e_1 has length O(b+m), and uses at most 2b lamp updates (up to fixed generator costs). Thus both lengths are O(b). Folding along b e_1 leaves the two rows distinct and nonzero; u and v are not conjugate.

Consider ANY finite quotient separating u and v. Let V be the image of the lamp subgroup, an elementary abelian p-group written as a finite vector space. Let X,Y also denote conjugation by the images of the two acting generators; they commute on V. Let w be the image of the lamp at the origin. In W=V/(X^b-I)V the element (X-I)^{b-1}(Y^m-I)w must be nonzero. Otherwise the difference of the two elements is in (X^b-I)V and conjugation by an element of V would make the two quotient images conjugate. This necessity holds even when the finite quotient is not a split semidirect product.

Put U=X-I on W. Then U^b=0 and S=U^{b-1}W is Y-invariant; (Y^m-I) acts nontrivially on S. We claim dim S>s. Indeed, every invertible linear operator T on a space of dimension t<=s over F_p has order dividing m. Over an algebraic closure its eigenvalues have degrees d<=t, so their orders divide p^d-1 and hence L. T^L is unipotent with nilpotence index at most t, and (T^L)^{p^a}=I since p^a>=s. Apply this to Y restricted to S, which is invertible, to obtain a contradiction if dim S<=s.

For every i=0,...,b-1, multiplication by U^{b-1-i} induces a surjection U^i W/U^{i+1}W -> S; it kills U^{i+1}W because U^b=0. Therefore dim V>=dim W>=b dim S>=b(s+1). Every separating quotient consequently has size at least p^{b(s+1)}. Since the sequence b=p^j has bounded consecutive ratios and word lengths are at most a fixed multiple of b, monotonicity of D gives the asserted lower bound for all sufficiently large n. This proves a superexponential lower bound, not merely an exponential one.

## Upper bound: rank-independent partial Fourier compression

For a pair (f,v),(g,w) with different displacements in Z^k, reduction modulo an integer larger than all coordinate differences suffices, with polynomial quotient size. Assume common displacement v. The folded functions F,G on C=Z^k/<v> are not translates: the kernel of summing along v-orbits equals (1-tau_v) times the finitely supported lamp module (finite telescoping on each orbit). Each folded support has O(n) points represented by vectors of coordinate magnitude <=n.

We construct a map of C to a finite abelian group Q that separates every nonzero difference of two support differences (also include all nonzero differences within each support, so singleton and empty cases are covered). Each tested class has a representative z with coordinates bounded by 4n. This condition ensures that if the projected functions are translates, one can match a fixed support point x0 with y0, then lift all other matches y-x=y0-x0 to C. Values are preserved by injectivity on each support. Thus no false translation can arise.

If v is nonzero choose j maximizing |v_j|. The map z -> z_j mod |v_j| separates all nonzero classes represented by rational multiples of v: a vanishing j-coordinate modulo |v_j| forces an integer multiple of v. For the remaining classes let M be an integer greater than 16n^2+1 and put
    lambda(z)=sum_{i!=j} (v_j z_i-v_i z_j) M^{r_i}
with r_i running consecutively from 0 to k-2. Each coefficient has magnitude <=8n^2. By reduction modulo M followed by division, a balanced digit sum of this type can vanish only if all coefficients vanish. Thus lambda(z)!=0 for nonparallel z, and lambda(v)=0. For fixed k, all these tested lambda values are bounded by O(n^{2(k-1)}). Choose d=O(log n) with q=p^d-1 greater than this bound. For v=0 instead use a balanced positional encoding of all coordinates z_i, with M>8n+1 and q larger than the resulting polynomial bound; omit the first cyclic factor.

In the nonzero case the combined map lands in H=D0 x C_q with D0=C_{|v_j|}; in the zero case D0 is trivial. It annihilates v and preserves every tested nonzero class. Take Q to be its image, or retain H as a target. The group H has generator rank at most two and |D0|=O(n); q is polynomial in n. The images F',G' of the folded configurations on H are still not translates by H: both supports lie in Q, and any translating element between nonempty supports must lie in Q. Empty cases follow from preserved support cardinality.

Let K=F_{p^d}. Since q is prime to p and divides |K^*|, Fourier transform along C_q is invertible over K, with blocks in K^{D0}. Specifically each character chi of C_q gives the H-equivariant map E_chi(F')(x)=sum_y F'(x,y)chi(y); H acts on the block by translation in D0 and multiplication by chi on the cyclic coordinate. This retains the potentially nonsemisimple D0 direction in full, never diagonalizing a p-primary action.

For each block the set of translations matching its two vectors is empty or a coset of its stabilizer in H. The intersection over blocks is empty by invertibility. At most three constraints suffice by the finite abelian coset Helly lemma: restrict to a primary component where inconsistency occurs, choose at most two of the subgroup annihilators whose union generates the same dual subgroup (a generating basis modulo p exists by the rank bound), and add one inconsistent coset if the chosen ones meet. The corresponding subgroups already have the full intersection. An empty constraint alone also suffices.

Retain the selected at most three blocks, obtaining an equivariant lamp map into a module V0 of dimension at most 3|D0| over K. It defines a homomorphism of the original wreath product into V0 semidirect H, in which the common displacement vanishes. The images are nonconjugate because conjugacy of elements in the abelian base is precisely the H-orbit relation, and the retained blocks exclude every translation. Restrict to the actual image to obtain a finite quotient. Its order is bounded by |H| p^{3d|D0|}=exp(O(n log n)). This proves the upper bound without a primitive-root conjecture or a number-theoretic assumption.

## Relation to the integer-lamp correction

LAMP125 established a proposed polynomial upper bound for torsion-free lamps via Fourier/Helly compression over a splitting prime. Its explicit counterexample to Proposition 3.3 is independent of the new lower bound: at the published parameters q=5, alpha=12, b=16, evaluate x at 3 in F_17, where 3^8=-1, 3^16=1. The two published elements map to identity and (10,0) in F_17 semidirect C_16, of order 272. The asserted lower estimate 5^16 is false for that pair; the general Linnik construction in LAMP125 addresses the entire sequence. The page 2:16 inference that a faithful cyclic action by multiplication forces the quotient ring to have cardinality d^b is not valid. Retain the earlier withdrawal of LAMP124's sharp integer-lamp classification.

## Antecedents, novelty limits and falsification

- M. Ferov and M. Pengitore, Bounding conjugacy depth functions for wreath products of finitely generated abelian groups, JGCC 15 (2023), DOI 10.46298/jgcc.2023.15.1.11728, https://gcc.episciences.org/11728/pdf. Proposition 3.1 and Question 6.1 (pp. 2:31–32) supply the exponential benchmark and explicit qualitative higher-rank problem. Question 6.2 asks for upper bounds. The difference is the product of two independent dimension obstructions in the lower bound and the compression of the spatial quotient in the upper bound.
- M. Ferov and M. Pengitore, Quantifying conjugacy separability in wreath products of groups, QJM 73 (2022), DOI 10.1093/qmath/haac031. Existing general separation methods; not claimed as new.
- M. Domokos and E. Szabó, Helly dimension of algebraic groups, JLMS 84 (2011), DOI 10.1112/jlms/jdq101. Coset Helly is background, not original.
- The finite-field Jordan/order calculation, balanced positional encoding and partial Fourier transform are standard separately. The proposed novelty is their application to obtain the displayed bounds, particularly the superexponential lower bound for all fixed k>=2.

No claim of first discovery follows from a limited literature search. An equivalent published lower bound or a known theorem directly implying it defeats the novelty hypothesis. A finite separating quotient for the constructed pairs with dimension below b(s+1) would refute the lower-bound argument; a false translation surviving the specified short-class tests or failure of the block-equivariant construction would defeat the upper proof. Independent referee-level review remains required. The interval between the two exponents is a substantive unresolved problem; the present note makes no claim of a matching bound.

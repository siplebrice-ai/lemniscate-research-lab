# Universal conjugacy and quantitative separation in virtually free groups

Date: 2026-12-18. Issue: LRA-TRACE12-VFREE116.
Evidence: conditional analytical proof candidate. Depends on the [TRACE12 signed-word separation theorem](2026-12-18-LRA-DISC117-TRACE12-signed-and-NL.md). This extension has not undergone independent adversarial review. No originality or priority certification is claimed.

## 1. Statements

Assume TRACE12: for each finite-rank free group H, any two nonconjugate elements have distinct traces under some representation into SL_12(C).

Let G be a fixed nontrivial finitely generated virtually free group. Choose a normal free subgroup H of finite index m, and write Q=G/H. Then:

1. Universal conjugacy of rational relations over G, supplied by finite-state transducers with explicit word labels in a fixed generating set, is NL-complete.
2. A nonconjugate accepting path has a witness of at most C_G N-1 edges, where N is the number of states and C_G is a group-dependent constant specified below.
3. The conjugacy separability growth of G satisfies Conj_G(n)=O((n+1)^(144m)).

These are conditional on TRACE12. The bound is not asserted optimal. G, its finite-index subgroup and all finite auxiliary groups are fixed; this is not a uniform complexity claim over presentations of variable groups.

## 2. Coset-compatible power lemma

Let pi:G->Q be the quotient and choose representatives t_q for q in Q. Every g^m belongs to H. Suppose at least one of g,h has infinite order. Then g and h are conjugate in G if and only if there exists q in Q such that

    q pi(g) q^-1 = pi(h)
    and t_q g^m t_q^-1 is H-conjugate to h^m.

Necessity follows by writing a conjugator as k t_q with k in H. Conversely, choose such a k and put x=k t_q g (k t_q)^-1. Then x^m=h^m=z and pi(x)=pi(h). Since at least one element has infinite order, z is nonidentity. Both x and h centralize z, and normalize H. The free-group centralizer C_H(z) is infinite cyclic, say <r>. Conjugation by x or h preserves <r> and fixes its nonzero power z, hence fixes r. Since x h^-1 belongs to H and centralizes z, it equals r^j. Now x=r^j h and h commutes with r, so x^m=r^(jm)h^m=h^m. Thus j=0 and x=h.

The restriction z!=1 is essential. Torsion is handled separately: a finitely generated virtually free group acts on a tree with finite quotient and finite vertex stabilizers, so every finite-order element is conjugate into one of finitely many finite vertex groups. There are finitely many torsion conjugacy classes. By qualitative conjugacy separability of virtually free groups (Dyer 1979), a fixed finite quotient pi_0:G->Q_0 separates all distinct torsion classes: take the product of finitely many separating quotients. No bound depending on input length is needed for Q_0.

## 3. Algebraic nonconjugacy certificate

Use one generic GL_d representation rho of H over K=Q(X), d=12, with independent matrix entries for each free generator; inverses use determinant denominators. By TRACE12, trace differences of any two nonconjugate elements are nonzero in K. Conjugate elements always have equal traces. This generic construction has fixed variables and matrices because H is fixed.

Induce rho to G, obtaining Psi:G->GL_(dm)(K). With basis indexed by left cosets of H, the diagonal block of Psi(y), y in H, corresponding to t_q is rho(t_q^-1 y t_q). This follows by the standard coset action: y t_q=t_q(t_q^-1 y t_q). Choose t_1=1. Representatives t_(q^-1)^-1 and t_q have the same image q and differ by H; thus their conjugations give the same H-conjugacy class of y.

For p,r in Q let S(p,r)={q: q p q^-1=r}. With U=Psi(g), V=Psi(h), define

    P_(p,r)(U,V) =
      product over q in S(p,r) of
      (tr of the (q^-1,q^-1) block of U^m
       - tr of the (1,1) block of V^m).

An empty product is 1. The total polynomial degree in entries of U,V is at most m^2. The first trace is precisely the trace of rho(t_q g^m t_q^-1) by the representative observation above. The second is the trace of rho(h^m).

The coset-compatible power lemma proves the following exact decision predicate:

    g and h are nonconjugate
    iff pi_0(g),pi_0(h) are nonconjugate in Q_0
        OR P_(pi(g),pi(h))(Psi(g),Psi(h)) != 0 in K.

For nonconjugate pairs with at least one infinite-order element every factor is nonzero by TRACE12. For pairs of torsion elements, Q_0 suffices. Soundness holds even on specialization: conjugate elements have conjugate finite quotient images, and the actual conjugator supplies a factor zero for every representation of H. This statement does not require the induced representation's own ordinary trace to separate all classes.

## 4. Linear witness bound

Track the transducer state and the pair of cosets p,r. This multiplies the state count by m^2. Track the two matrices U,V by all monomials in their 2(dm)^2 entries of degree at most m^2, including the constant 1. Right multiplication by fixed edge-label matrices induces a linear map on this monomial vector, since every resulting coordinate of U,V is a linear form in the old coordinates. The vector dimension is

    B = binomial(2(dm)^2+m^2, m^2).

The polynomial P_(p,r) is a linear functional on this lift, selected by the terminal coset pair. Use edge identifiers as the input alphabet, so invalid paths map to zero and accepted paths are evaluated individually. For each initial state separately, standard reachable-span stabilization gives a witness of at most N m^2 B-1 edges if the polynomial is ever nonzero on an accepting path. The Q_0 test, tracking two finite group elements, has a witness of at most N |Q_0|^2-1 edges by ordinary graph reachability. Therefore take

    C_G = max(m^2 B, |Q_0|^2).

Initial matrices are identities and the empty accepting path never witnesses nonconjugacy. The bound counts edges, not symbols in a word-labelled transition.

## 5. NL certificates and quantitative separation

On a path with at most C_G N-1 edges the total explicit label length L is polynomial in the input size. Since Psi uses fixed-size matrices over a rational function field with fixed generators and denominators, the numerator of the nonzero polynomial P has degree O(L+1) and logarithmic integer coefficient l1 norm O(L+1). To see this, clear a fixed common polynomial denominator of the signed generator matrices, multiply the resulting polynomial matrices along the path, and clear denominators in the fixed-degree terminal polynomial. Products add logarithmic coefficient norms, up to a fixed matrix-size factor per multiplication. Include all needed denominators in the nonvanishing polynomial. A nonzero coefficient of this polynomial can have at most O(L/log(L+2)) prime divisors larger than K_0(L+1). The prime number theorem, with a sufficiently large fixed K_0, yields a prime p=O(L+1) above the degree which does not divide this coefficient. Interpolation on F_p then gives a specialization preserving nonvanishing and invertibility. This is an actual representation of H and its induced representation of G.

A nondeterministic logspace verifier guesses a path and such a prime and specialization, tracks the cosets and two constant-size matrices, and tests the product of trace differences. Primality and determinant nonvanishing can be checked using logspace arithmetic. Generator matrices for G under Psi have fixed rational-function entries given by the precomputed Schreier cocycle. Alternatively the verifier uses the fixed finite quotient Q_0. This recognizes the existence of a nonconjugate pair in NL; by NL=coNL it recognizes universal conjugacy in NL. For hardness use directed reachability with all edge labels (1,1) and an added target-to-final edge (1,a) for a fixed nonidentity a in G. This gives NL-hardness of nonconjugacy and hence also universal conjugacy.

For pairs of word length <=n, the same finite-field argument directly applies with L<=2n and p=O(n+1). If the polynomial test distinguishes g,h, the homomorphism Psi_p into GL_(dm)(F_p) distinguishes them as elements of its image: conjugacy within that image would lift to a conjugator in G and force a zero factor provided the quotient coset is retained. More explicitly, use the homomorphism (pi,Psi_p) into Q times GL_(dm)(F_p). If images were conjugate, some conjugator from G would have the appropriate coset q, and the corresponding diagonal block trace difference of the m-th powers would vanish, by the induced block action, contradicting the nonzero product. The induced representation lies in the group of block monomial matrices with m nonzero d-by-d blocks and permutation given by Q. Thus its image together with pi has size at most m |GL_d(F_p)|^m < m p^(d^2 m); each coset determines the block permutation and each block has at most |GL_d| choices. This gives O((n+1)^(144m)). If Q_0 distinguishes, its size is fixed. This proves the stated conditional growth bound.

## 6. Other group transfer (supporting observation)

A related sufficient condition, not dependent on the virtually-free power lemma, is uniform pairwise trace separation in fixed dimension d for a fixed finitely presented nontrivial group G. Its reduced rational representation coordinate algebra has finitely many minimal primes. Their fraction fields supply finitely many generic representations, at least one separating each pair. For each component the reachable-span argument on two d-by-d matrices gives the short witness 2d^2 N-1. To justify finite-field certificates when the fraction field is not purely transcendental, choose a transcendence basis and a finite field extension L/K of degree h over the rational-function field K. Use the determinant of multiplication by a nonzero trace difference (its field norm). Its numerator has polynomial degree and logarithmic coefficient height linear in label length, because multiplication structure constants are fixed. Include denominators for the structure constants and generator matrices. Specializing to a small prime and a grid point yields a finite-dimensional commutative unital algebra B over F_p in which the trace difference is invertible. Any maximal-ideal quotient is F_(p^j), j<=h, and preserves the distinction. Verify guessed generator matrices and defining relations in that field in logarithmic space (G,d,h fixed). Thus uniform pairwise trace separation implies NL-completeness by the same reachability reduction. Ordinary restriction-of-scalars trace would not suffice: multiplication by sqrt(2) on Q(sqrt(2)) has trace zero but nonzero norm.

Louder–Touikan (2018), Theorem B, supplies finite-collection conjugacy-discriminating retractions of towers over free groups. Under TRACE12, these give uniform pairwise trace separation in dimension 12 for fixed such towers, hence NL-completeness, including closed orientable surface groups of genus >=2. For the latter, G embeds as a retract of F_2 * G, a regular quadratic extension of F_2 by Definition 4.1: map the first two handle pairs to (a,b) and (b,a) and remaining pairs to identities. The retraction has nonabelian surface image. Restriction to G preserves the requisite distinction. This avoids assuming all limit groups admit the required conjugacy-discriminating maps; Louder–Touikan provide counterexamples to that assumption.

## 7. Literature and verification boundary

- Dyer, Separating Conjugates in Free-by-Finite Groups, J. London Math. Soc. 20 (1979), 215–221, https://doi.org/10.1112/jlms/s2-20.2.215. Qualitative separability is established, not new.
- Ladra and Silva, The generalized conjugacy problem for virtually free groups, https://doi.org/10.1515/form.2011.015. Their problem fixes one element and asks whether a rational set contains a conjugate, with further twisted-conjugacy results. This is distinct from universally testing two varying outputs of a rational relation. A complete comparison of their power-reduction machinery remains due.
- Lawton, Louder and McReynolds, Decision problems, complexity, traces, and representations (2017), https://doi.org/10.4171/GGD/393. Property (A), uniform pairwise property (D), generic avoidance and quantitative reduction are antecedents. Their Theorem 1.4 treats polynomial growth under property (A).
- Louder and Touikan, Magnus pairs in, and free conjugacy separability of, limit groups (2018), https://doi.org/10.1007/s10711-017-0314-1, Theorem B and Definition 4.1.
- Tzeng (1992), probabilistic automata equivalence, https://doi.org/10.1137/0221017. Reachable-span method is established.
- Burudgunte, Valiant and Wang (2026), Lemma 19, https://doi.org/10.4230/LIPIcs.ITCS.2026.30, the underlying six-statistic reconstruction.

Prospective delta: a coset-compatible power criterion coupled to a bounded-degree invariant yielding a linear witness and NL algorithm for the whole fixed virtually free class. This is not the assertion that qualitative conjugacy separability is new. The quantitative bound may be subsumed by prior finite-extension estimates; the algorithmic theorem needs a distinct literature check. Exact counterexamples to the power criterion, induced-block product, witness bound or finite-field argument would defeat the corresponding proof. All applications remain conditional on TRACE12; no external review has occurred. The fixed torsion quotient, fixed group, and explicit input hypotheses are material. Do not extrapolate the power lemma to arbitrary finite extensions whose normal subgroup has noncyclic centralizers.

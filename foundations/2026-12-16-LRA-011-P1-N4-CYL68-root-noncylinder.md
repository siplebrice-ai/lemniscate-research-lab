# The zero-inclusive Laurent root is not a cylinder

2026-12-16 | LRA-011-P1-N4-CYL68 | Proof candidate, coordinator analytic derivation; independent adversarial review pending. No external priority claim. Dependency: [P1 v0.9](2026-12-16-LRA-011-P1-N4-ATTR67-windowed-laurent-roots-v0.9.md), pinned commit a353571a765510abf124ff8ba198c8df2db07d4a, especially the upper root reduction, marker decoder and strict ordinary window separation. This note strengthens the strong-degree comparison within that family, not a new research branch.

## Statement

Fix integers r,d >= 2, K_0=Q, K_i=K_(i-1)((t_i)), with names giving a possibly loose integer lower support bound at each node and exact rational leaves. R denotes any d-th root of a promised d-th power, including zero. W denotes the possibly empty positive-enumeration window problem on alpha=omega^(r-1) with discrete bottom and the ordinary sequence representation. M denotes discrete minimum of a promised nonempty positive enumeration below alpha. Write id for Baire-space identity.

Under these representations,

    W <_sW R <_sW (id x W).

In particular R is not a cylinder, despite R being strictly stronger than W under strong reducibility and ordinarily equivalent to W.

## Proof

The left strict inequality and ordinary equivalence R equiv_W W are the marker and cardinality results of P1 v0.9. The upper strong reduction R <=_sW id x W follows directly from the ordinary upper reduction: send a copy of the original input name as the identity component and the window query as the other component, then use both answers in the original ordinary postprocessor.

For the converse, suppose computable H,K strongly reduce id x W to R. Let e be the all-blank enumeration name. Fix a realizer of R that returns one fixed valid name of zero on every input naming zero. Take two distinct computable Baire sequences p0,p1 (for example constant 0 and constant 1). If H(p0,e) and H(p1,e) both name zero, K receives the same oracle answer on both and cannot return both distinct identity coordinates. Hence for at least one fixed computable p, H(p,e) names a nonzero power.

Nonzeroness of a named Laurent series is semidecidable: search its finite-depth coefficient tree for a nonzero exact rational leaf. Such a witness only reads finitely many symbols of the input name. Continuity of H therefore gives a finite all-blank prefix of length L such that H(p,E) names a nonzero power for every legal enumeration E extending that prefix. This includes E obtained by prepending L blanks to ANY legal enumeration A. Delaying an enumeration in this way does not change W(A).

On nonzero promised powers R is ordinarily reducible to M: enumerate occupied normalized outer paths, find their least tuple with M, find the remaining rank-one valuation and rational leading coefficient, and use the formal binomial expansion with the appropriate root sign (P1 v0.9 upper root reduction). This algorithm works for arbitrary valid loose lower bounds and needs no zero test once the nonzero promise holds.

Thus, for every A, preprocess to H(p, delay_L(A)), solve its nonzero root instance with M, then apply K and project to the window component. This gives W <=_W M, contradicting the strict ordinary separation in P1 v0.9. The choice of p,L is nonuniform in the hypothetical reduction but they are fixed computable constants, which is sufficient to disprove existence of a reduction. The same reasoning is valid for continuous processors and the continuous strict separation.

Consequently id x W is not strongly reducible to R. Since R equiv_W W, their products with id are strongly equivalent (lift either ordinary reduction by retaining the original name in the identity component). If R were a cylinder, id x W <=_sW id x R <=_sW R, a contradiction.

## Scope and antecedents

No claim about the exact strong degree beyond this strict sandwich, or about polynomial-input variants or different representations, is made here. The argument uses the singleton root output at zero, open nonzero-name locus, and the lower ordinary degree off zero. It does not require a canonical realizer on nonzero inputs. Cylinder terminology and the ordinary/strong distinction are established: Brattka and Gherardi, JSL 76 (2011), DOI https://doi.org/10.2178/jsl/1294170993; see also the cylinder discussion in https://doi.org/10.23638/LMCS-15(3:11)2019 . The specific Laurent-root application is a candidate refinement; a targeted prior-art search and independent name-level adversarial proof are still required. No numerical experiment is asserted.

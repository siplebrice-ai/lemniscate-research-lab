# Rational endpoints need not lift to rational paths (DISC107-ENDPOINT)

Date: 2026-12-18. Evidence: explicit analytical counterexample, independently reconstructed within the lab; not externally refereed. Priority unverified. Scope: the geometric endpoint reading of Theorems 1.1 and 4.9 of Trevor Hyde, *Rational Orbits Under Correspondences*, arXiv:2605.04391v1 (6 May 2026), https://arxiv.org/html/2605.04391v1. No claim against a formulation requiring rational full-path witnesses.

## Two inequivalent iterate curves

Over Q consider the correspondence y^2=x^2+1 on P^1, taking the projective closure and normalization for the full path construction. Both coordinate projections have degree two. Write X_n for the smooth projective normalization of the n-step full path, with affine equations x_j^2=x_0^2+j for j=1,...,n. Write Y_n for the normalization of the endpoint image, with equation y^2=x^2+n. The projection X_n -> Y_n forgets intermediate coordinates.

Over C(x_0), the n square classes x_0^2+j are independent: any nonempty product has an odd valuation at a simple zero of one factor, because these zero sets are pairwise disjoint. Thus the full path is geometrically irreducible, its function field is multiquadratic of degree 2^n over C(x_0), and its Galois group is (Z/2Z)^n. The endpoint function field is the degree-two subextension C(x_0,sqrt(x_0^2+n)), so the forgetful map has generic degree 2^(n-1).

Exactly 2n finite branch values occur, the simple zeros of the radicands; each has inertia two, since all other radicands are local units with square roots. Infinity is unramified since in the coordinate u=1/x_0 the radicands are u^(-2)(1+j u^2). Riemann-Hurwitz gives

    2g(X_n)-2 = -2*2^n + 2n*2^(n-1)
    g(X_n) = 1+(n-2)*2^(n-1).

In particular X_2 has genus one, and X_12 has genus 20481. Thus under the full-path convention the correspondence is stable but not exceptional in Hyde §4.2, which requires genus zero of the irreducible second iterate.

In contrast, Y_n is a rational conic. For every t in Q minus {0},

    x=(t-n/t)/2,   y=(t+n/t)/2

satisfy y^2-x^2=n. Infinitely many distinct rational x occur for every n>=1. Each pair lies in the geometric endpoint relation, since all intermediate square roots exist over the algebraic closure. At n=12 and t=1, the rational endpoints are -11/2 and 13/2, but x_1^2=125/4, so there is no rational full path between them. More generally Faltings gives finiteness of X_n(Q) for n>=3, despite infinitude of rational endpoints.

## Consequence and scope of repair

Section 4 of Hyde v1 identifies the normalized endpoint image and normalized fiber product, although the example above shows that they need not be birational. In the proof of Theorem 4.9 the rationality of the endpoints is used to infer a rational point on the full path curve. Under geometric endpoint semantics that inference fails, and the stated finite-or-exceptional dichotomy with full-path irreducibility and exceptionality fails for the displayed example. If instead only endpoint-image curves are intended, the genus and degree calculations for full fiber products cannot simply be transferred to them. We do not assert nonexceptionality under that different convention.

A restricted repair of the rationality argument is to assume infinitely many distinct initial rational points with a rational witness on X_n itself (or to require all intermediate points rational, outside the finite singular locus). For Q, Faltings then applies to a component of X_n, and a nonconstant projection to the irreducible X_12 gives genus at most one there. The geometric classification requires its own hypotheses, in particular both initial projection degrees at least two as in Proposition 4.8 and Theorem 1.1. This note does not reprove that classification.

When the original projection degrees d,e are coprime, the full path curves are irreducible by repeated coprime-degree fiber products and their endpoint degrees are d^n,e^n. The generic degree of the map to the normalized endpoint image divides both, hence is one. In that restricted case rational endpoints lift away from finitely many exceptional points. No novelty claimed for this elementary argument.

## Antecedents and limitations

The closest source is Hyde v1, §§4 and 4.2, specifically the composition definition, Proposition 4.8, and Theorem 4.9. Related path-space machinery is Patrick Ingram, *Canonical heights for correspondences*, https://arxiv.org/abs/1411.1041. Related genus estimates: F. Pakovich, *Lower bounds for genera of fiber products*, Israel J. Math. 269 (2025), 475–500, https://doi.org/10.1007/s11856-025-2765-7 (abstract-level comparison). Multiquadratic Kummer theory, the conic parametrization and Riemann-Hurwitz are standard; the contribution is a concrete diagnosis of the endpoint-versus-path ambiguity for this particular recent preprint. A later clarified rational-path statement would not be refuted by the example; an earlier equivalent correction defeats any priority claim. The literature search is targeted and nonexhaustive; no claim of priority, journal acceptance, or author agreement.

## Elementary ancillary correction

Hyde v1 Lemma 4.2 also requires a restriction: for R=k[x,y] and I=J=(x,y), (I+J)(I intersect J)=IJ holds tautologically, although I is noninvertible. Indeed I^(-1)=R by coprimality of x and y. Its claimed unconditional identity I intersect J=IJ(I+J)^(-1) fails here as well. For nonzero principal fractional ideals I=aR,J=bR the identity holds directly: z is in their intersection iff z/a and z/b belong to R, equivalently z/(ab) belongs to (I+J)^(-1). Multiplication and cancellation of ab yield the advertised equivalence in that restricted case. The displayed applications in the proof of Theorem 4.6 use principal fractional ideals, so this particular defect does not itself refute those applications. No separate originality claim.

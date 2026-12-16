# Release errata: exact coefficient domain and collision restriction

LRA-038-REL49 | 2026-12-15. Evidence: independent internal release review and exact source inspection. No external refereeing or originality claim. These are clarifications of existing hypotheses, not new degree or fractional-root classifications.

## P1 — Windowed Laurent roots v0.6

Source: [v0.6](../foundations/2026-12-15-LRA-011-windowed-laurent-roots-v0.6.md), blob `5d844df803a2941043550ad5abe3a0e80901d686`.

In the polynomial-restriction statement replace “exact nonnegative rational coefficient arrays and zero lower bounds” with “exact rational coefficient arrays indexed by nonnegative exponents, with supplied lower bounds zero.” The nonnegativity is of the **exponents**, not of coefficient values: Q[[t1,...,tr]] permits negative rational coefficients. The polynomial subspace retains the promise of finite support but supplies no upper bound. Output names still use the original Laurent representation with loose local lower bounds. In the lower reduction the retained events have finite support by well-founded strict ordinal descent; this does not reveal a last event. The polynomial restriction does not change that representation distinction. The strong-separation witness subspace can even use powers g^d with g a rational polynomial with nonnegative coefficients and g(0)=1; a sufficiently late positive monomial changes the power without changing finitely inspected coefficients. This observation does not replace the declared input domain.

The revision-provenance sentence “No new theorem” describes the earlier alignment of representation and completion conventions. The polynomial restriction and strong separation in the integrated section are results incorporated from the subsequent supplements, not claims already in v0.4. No new originality assertion follows.

Prior art: Pauly and Steinberg, Comparing representations for function spaces in computable analysis, Theory Comput. Syst. 62 (2018), 557–582, [DOI](https://doi.org/10.1007/s00224-016-9745-6). Their representation comparisons motivate but do not establish the precise nested Laurent root statement.

## P2 — Natural fractional inversion v0.7

Source: [v0.7](../geometry/2026-12-15-LRA-034-natural-fractional-inversion-v0.7.md), blob `63b033029cc49e10e14c4e34903f13df4ca3da6b`.

In the compact criterion necessity proof replace the restriction of C_q to M(A) alone by its restriction to W_A intersect M(A). C_q is defined on the full-support space W_A, not all of E(A). The theorem statement already has the correct domain.

In sufficiency, “identity between corresponding moving support summands” is the canonical identification furnished by the support projectors and restriction/retraction maps of E and E0. It is not an arbitrary identification between unrelated representations. No global uniform bound or extra-symmetry fractional-root existence result is implied.

Both manuscript versions are retained. The clarified hypotheses govern their interpretation; a future consolidated revision should incorporate these changes. The mathematical results remain conditional on the precise existing assumptions and proof dependencies.

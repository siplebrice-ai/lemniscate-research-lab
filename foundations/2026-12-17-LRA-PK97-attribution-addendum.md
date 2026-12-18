# Attribution addendum to the perfect-kernel compositional product note

2026-12-17 · LRA-PK97-ATTR

**Evidence:** independent internal mathematical reconstruction of the [PK96 proof](2026-12-17-LRA-DISC-B14-PK96-perfect-kernel-compositional-product.md); not externally refereed. This addendum supersedes the earlier literature-access limitation, not the proof. No claim of original jump-inversion machinery or priority for the exact equality.

The result remains the affirmative reduction lim * PK_B ≤_W PK in Problem 6.1 of Cipriani–Marcone–Valenti, JSL 90 (2025), 752–790, https://doi.org/10.1017/jsl.2024.72, using their representations. Their converse is Theorem 4.11.

The full author manuscript of I. N. Soskov, *A jump inversion theorem for the enumeration jump*, AML 39 (2000), 417–437, https://doi.org/10.1007/s001530050156, is available at https://store.fmi.uni-sofia.bg/fmi/logic/soskov/regular.pdf . Theorem 1.2, its construction in Section 3, and Propositions 2.8 and 2.12 supply the classical total enumeration-jump inversion mechanism.

To see the connection, let A be the uniformly Pi^1_1(x) set of true well-foundedness answers. Encode A and the total graph of x in a tagged set B. Every finite positive-information enumeration-operator test on B is Pi^1_1(x) uniformly, so a single characteristic hyperjump computes the total enumeration jump J_e(B), which records both truth values of every such test. Soskov's constructive total-enumeration machinery uses finite positive-information extensions and jump decisions of this kind. In particular the low-jump enumeration argument in PK96 is a direct special-case adaptation: given a finite admissible prefix sigma, the existence of an admissible extension permitting a finite-use halting computation is just such a positive-information test; decide it, select a witness if possible, and append the next known positive element (or padding). This constructs a total enumeration q of A and decides (x join q)' from the same hyperjump. The PK96 proof explicitly provides the uniform relative computation rather than relying on uniformity of a degree-level existential statement. Encoding q as the Sierpinski name and applying the limit witness gives the stated Weihrauch reduction.

This comparison attributes the proof mechanism to established mathematics. An explicit prior statement of the exact Weihrauch equality has not been established; that is not evidence of priority. The original proof remains useful as a self-contained application to the published question. No further general jump-inversion theorem is claimed.

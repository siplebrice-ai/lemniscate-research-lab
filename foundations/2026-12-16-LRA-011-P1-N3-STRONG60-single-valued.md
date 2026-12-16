# Single-valued strong reductions to total ordinal-minimum continuation

2026-12-16 | LRA-011-P1-N3-STRONG60. Evidence: independently reconstructed elementary name-level argument, following [STRONG59](2026-12-16-LRA-011-P1-N3-STRONG59-total-continuation.md); no external review or originality claim.

For nonzero alpha=omega^k, k>=1, let M_alpha map a nonempty positive enumeration of ordinal codes below alpha to its discrete minimum. TM_alpha extends it to the empty enumeration, on which any ordinal below alpha is permitted. Representations are the same on both problems' common domain. For every single-valued represented problem f,
```
f <=_sW TM_alpha   iff   f <=_sW M_alpha.
```
This includes constant problems and arbitrary legal names, not only canonical output names.

Proof. Let H,K be strong reduction processors. For any legal source name p and any legal answer name q at H(p), the universal quantifier over realizers forces K(q) to name f(delta(p)): a realizer can select that q at that input name and any permissible answers elsewhere. If some source query is empty, every legal ordinal answer name is allowed there. Thus K must return the same represented value on every such name, and all other legal queries also produce that value. A computable name of ordinal zero then provides a computable name of the constant f value via K. The constant problem strongly reduces to M_alpha by a fixed nonempty query and a decoder ignoring its answer. If no query is empty, H,K already reduce to M_alpha. The converse uses the common nonempty domain. The case split is a proof of existence, not a decision procedure for query emptiness. An empty source domain is vacuous.

For multivalued f the conclusion need not hold: TM_alpha itself is ordinarily strictly above M_alpha for the stated interface, by the ordinary hierarchy in [P1 v0.7](2026-12-16-LRA-011-windowed-laurent-roots-v0.7.md). The observation is not a characterization of ordinary deterministic parts or padded completion. See Brattka–Gherardi, [Weihrauch goes Brouwerian](https://arxiv.org/abs/1809.00380), for the distinct completion construction, and Dzhafarov–Solomon–Yokoyama, [On the first-order parts of problems in the Weihrauch degrees](https://doi.org/10.3233/COM-230446), for the ordinary first-order framework.

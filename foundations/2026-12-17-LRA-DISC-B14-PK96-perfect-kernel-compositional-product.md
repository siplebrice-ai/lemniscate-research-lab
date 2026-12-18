# A uniform enumeration argument for the perfect-kernel compositional product

2026-12-17 · LRA-DISC-B14-PK96

**Evidence status:** Complete proof candidate, internally reconstructed twice; not peer reviewed. The proposed answer to Problem 6.1 of Cipriani–Marcone–Valenti is explicit. Priority is not established. The finite-extension technique is classical enumeration-jump machinery, not claimed original.

## Statement and conventions

Use the tree, closed-set and Sierpiński representations of Cipriani, Marcone and Valenti [1]. Write WF for well-foundedness of a tree with discrete binary output and WF_S for the same predicate with Sierpiński output (a name for true contains a nonzero entry; the unique name of false is all zero). A hat means countable parallelization; * denotes ordinary Weihrauch compositional product. PK gives the characteristic-function representation of the perfect kernel of a tree; PK_B gives the perfect kernel of a closed subset of Baire space with negative information.

**Theorem candidate.** lim * PK_B ≡_W PK ≡_W widehat(WF).

By [1], Theorems 4.2, 4.9 and 4.11, the only missing direction is lim * widehat(WF_S) ≤_W widehat(WF). Problem 6.1 explicitly asks whether this reduction holds.

## A uniform name-selection lemma

Fix an input oracle x in Baire space and a uniformly Pi^1_1(x) predicate A(i). There is a uniform computation from x and its characteristic hyperjump HJ(x) of a sequence q in Baire space with
- range(q) minus {0} = {i+1 : i belongs to A};
- the ordinary Turing jump (x join q)' computable uniformly from x join HJ(x).

Here HJ(x) decides the well-foundedness of all x-recursive trees in a fixed uniform normal form. One call to widehat(WF) suffices: use the standard relativized tree normal form to supply all of these tree queries in parallel, before seeing any answers. The hyperjump decides all uniformly Pi^1_1(x) predicates on integers.

**Proof.** Call a finite string admissible if each positive entry i+1 satisfies A(i). Starting with the empty string sigma, at stage e ask whether some finite admissible extension tau of sigma permits the computation Phi_e^(x join tau)(e) to halt, without reading any unspecified q-coordinates. The predicate is Pi^1_1(x), uniformly in e and sigma: the halting test with finite q-use is arithmetic in x, admissibility uses only finitely many positive Pi^1_1(x) tests, and quantification over natural-number codes preserves Pi^1_1(x).

If yes, search for such a tau using HJ(x), replace sigma by tau, and record bit 1. Otherwise record bit 0 and leave sigma unchanged. Append e+1 if A(e), and 0 otherwise. Every stage increases length; all positive entries are admissible, and every member of A is eventually enumerated. The union q is thus total. A recorded 1 persists by finite oracle use. A recorded 0 cannot become 1 in the limit, since every halting computation would have a finite admissible witnessing extension. The recorded bits are precisely (x join q)'. Every test is an instance of the same precomputed characteristic hyperjump, even when its numerical parameters depend on earlier answers. This gives uniform computations of q and its relative jump. QED.

## Application to arbitrary compositional witnesses

Let g ≤_W widehat(WF_S), f ≤_W lim, and consider f composed with g on its domain. Fix computable witnesses for both reductions. Given an original input name x, the first forward functional yields trees T_i with characteristic functions uniformly computable from x. Set A(i) iff T_i is well-founded. This is uniformly Pi^1_1(x).

Use the lemma to compute q and (x join q)' from a single parallel discrete WF call. The array r_i(n) = 1 if q(n)=i+1, and 0 otherwise, is a valid Sierpiński name of all the well-foundedness answers, including a completely zero row for each ill-founded tree. Feed this array and x into the first backward functional. Its result is a valid name y of an intermediate answer of g, computable from x join q. By the domain condition for composition, this answer is an admissible input to f.

The forward functional for f produces a convergent sequence of Baire names computable from x join q. Its coordinatewise limit is computable uniformly in (x join q)' (for each coordinate, use the jump to decide whether the current value ever changes again). The second backward functional then yields a valid final answer. Both the forward construction of the family of hyperjump queries and the backward computation from its discrete answers are computable. Thus every such composition reduces to widehat(WF); by the definition of the compositional product, lim * widehat(WF_S) ≤_W widehat(WF). The reverse inequality and the theorem follow from [1], Theorems 4.9 and 4.11. QED.

## Scope, antecedents and verification

The choice is of a valid *name* of a fixed Sierpiński output, not of a different well-foundedness truth sequence. The argument does not work for discrete WF: Proposition 4.4 of [1] explicitly excludes lim * widehat(WF) ≤_W widehat(WF).

The closest published result is [1], Theorem 4.11 and Problem 6.1; the prospective contribution is the missing uniform reduction for the ordinary compositional product. The name-selection lemma is closely related to Soskov's enumeration-jump inversion [2]. In particular, its finite-extension construction is not new as a forcing method. A degree-level existence theorem alone does not supply the uniform Weihrauch witnesses; an existing uniform relativized formulation that implies the present reduction would substantially reduce the novelty claim. The full original proof of [2] was not recovered in the focused literature check, and the absence of an explicit solution in search results is not evidence of priority. Independent adversarial review should check the relativized tree normal form, the closure under number quantification, uniformity of the finite-use halting predicate, and the compositional domain condition. No assertion is made about iterated limit products or other open questions in [1].

## References

[1] V. Cipriani, A. Marcone, M. Valenti, *The Weihrauch lattice at the level of Pi^1_1-CA_0: the Cantor–Bendixson theorem*, Journal of Symbolic Logic 90(2) (2025), 752–790. https://doi.org/10.1017/jsl.2024.72 ; https://arxiv.org/abs/2210.15556 . Definition 4.7, Theorems 4.2, 4.9, 4.11, Proposition 4.4 and Problem 6.1.

[2] I. N. Soskov, *A jump inversion theorem for the enumeration jump*, Archive for Mathematical Logic 39 (2000), 417–437. https://doi.org/10.1007/s001530050156 .

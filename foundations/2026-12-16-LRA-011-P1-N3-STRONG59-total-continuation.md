# Strong reducibility at the empty-enumeration boundary

2026-12-16 | LRA-011-P1-N3-STRONG59. Evidence: internally independently reconstructed elementary proof, conditional on the ordinary strict hierarchy in [P1 v0.7](2026-12-16-LRA-011-windowed-laurent-roots-v0.7.md). No originality or external review claim.

## Interface and statements

Fix k,n>=1, alpha=omega^k and gamma=alpha*n. Ordinal codes below alpha are k-tuples of naturals in lexicographic order; codes below gamma additionally have a block index. Positive enumerations are legal infinite streams of blanks and event codes. M_delta returns the discrete least event on a nonempty enumeration. W_alpha returns a window (canonical minimum-determined stream) for nonempty inputs and the bottom window for empty inputs. TM_alpha agrees with M_alpha on nonempty inputs but permits every ordinary discrete ordinal below alpha on empty inputs. This is not the padded-name completion of M_alpha. Strong Weihrauch postprocessors have no access to the source input.

Using the ordinary strict inequalities M_gamma <_W W_alpha^n <_W M_(gamma+1) and W_alpha <_W TM_alpha ==_W M_(alpha+1) from P1 v0.7, we obtain:

1. W_alpha^n <_sW M_(gamma+1).
2. TM_alpha <_sW M_(alpha+1).
3. W_alpha and TM_alpha are incomparable under strong Weihrauch reducibility.

## Output-only packing

For n streams maintain each running minimum, or sentinel alpha if no event has appeared. Let e be the number of sentinels and B their n-bit mask. Emit gamma for the all-sentinel state. Otherwise replace sentinel tuples by zeros, interleave the binary digits in each tuple coordinate across all n slots to give c_0,...,c_(k-1), and encode the state by alpha*e plus the tuple (c_0,...,c_(k-2),2^n*c_(k-1)+B). For k=1 only the final modified coordinate occurs.

The code is below gamma whenever e<n. A first occupation decreases the ordinal block, including the transition from gamma. If e stays fixed, the mask is unchanged. Each first differing tuple coordinate decreases under digit interleaving: interleaving is order-preserving separately in every slot, and the most significant changed bit establishes strict decrease for a decreased slot. For simultaneous updates, apply this one slot at a time. Thus every strict state change decreases the code. Each individual running minimum changes finitely many times by well-foundedness; the least emitted code is precisely the final state. From gamma return all bottom windows; otherwise decode block, mask and tuple by division and deinterleaving and return the corresponding windows. No source replay is needed. The ordinary reverse nonreducibility implies the strong strict inequality. This also applies to n=1.

## Unrestricted output on a single input

General observation: if a multivalued represented problem g permits its entire output space at some input x0, then a strong reduction of a nonconstant single-valued problem f to g cannot send any source name to a name of x0. Indeed the strong postprocessor would have to turn EVERY legal output name of g into a name of f's value at that source input, by the quantifier over all realizers. For every other source input all admissible g outputs have names among those same legal names, forcing f to have that value everywhere. This reasoning does not assume canonical names or an injective representation.

Apply the observation to g=TM_alpha at the all-blank input. A hypothetical strong reduction of either M_(alpha+1) or W_alpha must always query a nonempty enumeration, and hence the same processors would reduce it to M_alpha. The ordinary strict hierarchy rules out both. Conversely TM_alpha <=_sW M_(alpha+1) by adding the top event alpha and translating its answer to a fixed legal ordinal (e.g. zero); the other answers are unchanged. TM_alpha <=_sW W_alpha fails already ordinarily. This proves (2) and (3).

The observation relies on full unrestricted output at one input and single-valued nonconstant source problems. It does not apply to arbitrary completed or multivalued sources without checking their output representations.

## Scope and related work

The ordinary hierarchy and arithmetic realization are dependencies, not reproved here. This is a refinement of the discrete positive-event interface, not a new claim about standard total Weihrauch reducibility or the completion operation. See Brattka and Gherardi, [Weihrauch goes Brouwerian](https://arxiv.org/abs/1809.00380), and Pauly and Steinberg, [Comparing Representations for Function Spaces in Computable Analysis](https://doi.org/10.1007/s00224-016-9745-6), for established completion and representation-sensitive degree machinery. Exact novelty of these elementary interface consequences is unestablished. In P1 v0.7's final representation boundary, “nonnegative polynomial inputs” means polynomials supported on nonnegative exponent tuples, with arbitrary signed rational coefficients, consistent with [ERR58](../manuscript/2026-12-16-LRA-038-N3-ERR58-post-release-errata.md).

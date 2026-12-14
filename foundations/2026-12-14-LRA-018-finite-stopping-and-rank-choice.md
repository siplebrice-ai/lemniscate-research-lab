# Finite adaptive stopping and ordinal-minimum information

**LRA-018 | 2026-12-14.** Foundations proof, independently reviewed internally by the coordinator. The final section is a new candidate extension requiring independent review. Not peer-reviewed; no originality claim.

## Setting

For a computably coded ordinal gamma, M_gamma returns the least member of a promised nonempty positively enumerated subset of gamma, with blanks/repetition allowed and discrete outputs. Ordinal order on codes is decidable. Use canonical finite Cantor normal forms at the ordinals considered here. Reductions are ordinary Weihrauch reductions, retaining the original input. The compositional product F ⋆ G uses G first. The diamond F^◇ is finite oracle dialogue with no bound supplied, termination promised on valid inputs. C_N is closed choice from a nonempty negatively enumerated subset of the naturals; lim is pointwise eventually constant limit on Baire space.

The [finite-batch theorem](2026-12-14-LRA-016-018-finite-batches-and-adaptivity.md) gives W_r* ≡ M_(omega^r) for fixed r≥2; the separate Laurent representations in LRA-006 give the algebraic interpretation. The following proofs are at the ordinal interface.

## Known depth

For positive finite a,b, M_(omega^b) ⋆ M_(omega^a) ≡ M_(omega^(a+b)). In fact the argument uses lexicographic blocks of order type beta indexed by alpha, giving beta*alpha whenever the relevant product codes and projections are effective.

Lower: select the least occupied block x with M_alpha, then filter the original enumeration and select the least y in that block with M_beta. Upper: whenever the running minimum of the first query changes, simulate the second query using that provisional discrete answer and the original input. Enumerate its valid witnessed pairs (x,y), discarding malformed codes. Provisional branches may be partial or empty. The first minimum stabilizes at x*, and the final branch is valid and nonempty. Its least pair (x*,y*) precedes every pair emitted from an incorrect earlier branch. Replay the postprocessing with both correct answers. Canonical discrete names make this uniform in machine indices.

Induction yields M_(omega^(rd)) for d fixed rounds of W_r*. With d supplied in advance but unbounded, the tagged coproduct is M_(omega^omega): embed each fixed-depth ordinal as an initial segment; in the reverse direction, wait for the first witness xi, choose d with xi<omega^(rd), and retain witnesses in that segment. This is a tagged input problem, not an assertion about arbitrary lattice suprema.

## Finite stopping without a supplied bound

For any effective nontrivial ordinal minimum interface above, M_gamma^◇ ≡ C_N.

Upper: encode a proposed finite terminating transcript by a natural number, recording each discrete proposed minimum, bounded machine simulations producing the successive query names and terminal state, and a finite witness time for membership of each proposed minimum in its query. Here a query name is an enumeration procedure; the bounded checks need not generate an infinite name. Discard codes failing the finite checks. For each remaining transcript, dovetail the query procedures with its proposed answers and exclude the code if a smaller witness ever appears. This negatively enumerates the invalid codes relative to the input. A genuine finite transcript exists by the domain and termination promise. Conversely every surviving transcript is correct: induct on the calls, using witnessed membership and absence of smaller witnesses; only then invoke the promise of validity for the next actual query. The recorded terminal computation determines the output procedure, even if the output itself is infinite. One C_N call chooses a surviving code, which is replayed to produce the output.

Lower: LPO reduces to M_gamma by initially emitting 1 and emitting 0 on a marked event. Given a negatively enumerated nonempty subset of N, ask LPO successively whether 0,1,... are eventually excluded, and stop at the first nonexcluded integer. This finite dialogue terminates, though no number of calls is supplied in advance.

Since W_r* and M_(omega^r) are uniformly equivalent, and a supplied finite batch can be simulated by a finite sequential dialogue, W_r^◇ ≡ (W_r*)^◇ ≡ C_N. The finite-choice principle is established, not claimed as a new general theorem.

## Strictness

For a single-valued discrete-output map on its valid name space define D^0=domain, D^(xi+1) as the discontinuity points of the restriction to D^xi, and intersect at limits. For M_gamma, D^xi={p:min(p)≥xi} for xi≤gamma. At min=xi a witness makes the answer locally constant in that restricted space; at min>xi append xi after any finite prefix to produce a valid name still in the restricted space with a different answer. Thus the first empty derivative is gamma. Continuous ordinary reductions between single-valued maps with canonical discrete outputs preserve this rank: the preprocessor sends D_f^xi into D_g^xi inductively; relative continuity of g there would imply continuity of the reduction's postprocessor at the corresponding input. Limit stages follow by intersection. Initial segment embeddings supply the forward reductions.

C_N ≡ lim_N, the limit of an eventually constant natural sequence. For one direction exclude candidate stages when a later term differs and select a stable stage; conversely take the running least integer not yet excluded. The latter limit map is nowhere continuous on its domain, since any finite prefix allows different constant tails. Its derivative never empties. Therefore every M_gamma here is strictly below C_N (the upper reduction uses the stable running minimum, encoded as a natural). C_N is strictly below lim: every computable C_N input admits a computable individual answer, whereas a computable approximation to the halting set has noncomputable pointwise limit. Consequently M_(omega^r) < M_(omega^(2r)) < ... < M_(omega^omega) < C_N < lim.

## Candidate extension: variable rank with bounded round count

Let U be the tagged union of M_(omega^k) over positive integers k, where each query specifies its own finite rank. The witness/filter argument above gives U ≡ M_(omega^omega). A fixed d-round dialogue using U at each round therefore appears to have degree M_(omega^(omega*d)), using the same block argument and effective Cantor normal form codes. With d supplied but unbounded, the predicted degree is M_(omega^(omega^2)); first-witness filtering works because omega^(omega*d) is cofinal there. In particular if the first call has fixed rank a and the second can select an arbitrary finite rank from its answer and original input, the universal degree is predicted to be M_(omega^(omega+a)). These are candidates for independent verification, not claims that every specific adaptive program attains that degree. They require uniform rank selection, effective ordinal product codes and the universal dialogue interpretation. Unbounded stopping still collapses to C_N.

## Evidence and references

The Foundations track reported 4,000 passing finite mixed-rank provisional-branch checks; these were not independently rerun and do not prove infinite-name convergence. The transcript and derivative arguments were independently reviewed internally. Compare Brattka–Pauly, [On the algebraic structure of Weihrauch degrees](https://doi.org/10.23638/LMCS-14(4:4)2018); Westrick, [A note on the diamond operator](https://arxiv.org/abs/2001.09372) (2021); de Brecht, [Levels of discontinuity, limit-computability, and jump operators](https://arxiv.org/abs/1312.0697); and Pauly–Steinberg, [Comparing representations for function spaces in computable analysis](https://doi.org/10.1007/s00224-016-9745-6). A precise priority comparison with existing ordinal mind-change hierarchies remains outstanding.

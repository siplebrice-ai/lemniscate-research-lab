# Finite parallel window minima and discrete information

**LRA-011 | 2026-12-14 | Evidence:** finite interleaving independently reconstructed internally; first-order formula independently reviewed by the coordinator, with further adversarial review requested. The final degree identifications below are new deductions from that formula within this project. Not externally refereed; no originality claim.

## Setting

Fix \(r\ge2\), \(k=r-1\), \(\alpha=\omega^k\). Identify ordinals below \(\alpha\) with lexicographically ordered tuples in \(\mathbb N^k\). \(M_\gamma\) returns the minimum of a nonempty positive enumeration of ordinals below \(\gamma\); blank stages and repeats are allowed. \(W=W_r\) accepts possibly empty enumerations \(A\subseteq\alpha\) and returns the product stream \(W(A)(N)=\min\{a\in A:a_0\le N\}\), or a discrete symbol \(\bot\) when that window is empty. Write \(M=M_\alpha\). Reductions are ordinary Weihrauch reductions, with canonical discrete output names and computable product names. See [LRA-006](2026-12-14-LRA-006-window-minimum-roots.md) for the exact nested Laurent names under which \(M\) represents inversion and \(W\) represents promised zero-inclusive root extraction. No extension to other representations is asserted.

## Theorems

For every fixed positive integer \(n\),
\[
W^{n-1}\times M <_{\rm W} W^n <_{\rm W} W^n\times M,
\quad {}^1(W^n)\equiv_{\rm W} M_{\alpha n},
\]
where the superscript 1 means first-order part and \(\alpha n\) is ordinal multiplication. In fact the mixed product has a full discrete representative:
\[
 W^{n-1}\times M\equiv_{\rm W} M_{\alpha n},
 \qquad M_{\alpha n}<_{\rm W}W^n<_{\rm W}M_{\alpha n+1}.
\]
Here \(W^0\) is the trivial computable problem. In particular \({}^1(W^2)>_{\rm W}({}^1W)^2\).

## Proof of strict interleaving

\(M^2\equiv M\): enumerate the componentwise sums of witnessed tuples from the two streams. The least sum is the sum of their minima, by strict monotonicity of natural sum in each argument. Search for a witnessed pair realizing it to recover the two minima. If \(W\le M\), the query on blank input must emit some \(a<\alpha\) in finite time. Restrict to that input cylinder; the oracle can be replaced by \(M_{a+1}\). On this cylinder a nonempty enumeration can be appended after the fixed blank prefix, and its minimum found by scanning the W output. Contradiction: the discontinuity level of discrete \(M_\gamma\) is \(\gamma\). Indeed its \(\xi\)-th derivative consists precisely of names whose minimum is at least \(\xi\), because a witness to \(\xi\) makes the answer locally constant there, whereas an appended \(\xi\) changes any larger minimum. These levels are monotone under continuous reductions with discrete canonical answers.

Suppose inductively \(W^n\le W^{n-1}\times M\). On inputs \((p,\emptyset,\ldots,\emptyset)\), if any output W query emits a tuple, fix a finite cylinder witnessing this, choose a computable first input compatible with it, and append arbitrary enumerations to the remaining blank prefixes. The occupied W query is computable from one M query (its global minimum reconstructs its entire stream). Combine that query with the original M by idempotence, contradicting \(W^{n-1}\not\le W^{n-2}\times M\). If no output W query emits on this slice, all W answers are computable blank streams, yielding \(W\le M\), also impossible. For \(W^n\times M\not\le W^n\), take the slice with all n W inputs blank and arbitrary valid M input. If an output W query emits, fix a computable valid M input in its witnessing cylinder and vary the n blank streams, obtaining the already refuted \(W^n\le W^{n-1}\times M\). Otherwise the reduction computes M without an oracle. The forward inequalities follow from \(M\le W\) and fixed dummy inputs.

## First-order and mixed-product classifications

For a nonempty enumeration below \(\alpha n\), split its events into n blocks \(A_i\), \(0\le i<n\), each with ordinals below \(\alpha\). Prepare n queries \(Q_i\) in parallel: shift each event in \(A_i\) up by one in its first tuple coordinate; emit the zero tuple if any strictly earlier block has an event. Start at the last query, which is necessarily nonempty. Find its minimum by scanning its windows. If zero, descend to the preceding query (necessarily nonempty); otherwise undo the shift and return the minimum in that ordinal block. At block zero no earlier flag is possible. This proves \(M_{\alpha n}\le W^n\), and the last query can be answered with M instead of W, proving \(M_{\alpha n}\le W^{n-1}\times M\).

For the converse mixed product, let \(m_i(s)\) be each stream's running minimum at stage s, with sentinel \(\alpha\) for unoccupied streams. Their natural sum \(S(s)=\bigoplus_i m_i(s)\) decreases strictly whenever a component decreases, and stabilizes at the sum of the true minima/sentinels. At least one stream is promised nonempty in the mixed product. After its first event all sums are below \(\alpha n\). Enumerate these sums to \(M_{\alpha n}\), find a stage attaining the returned minimum, and recover the complete tuple of stabilized minima/sentinels from that stage. These determine every W output and the M output. Thus the full mixed product, not only its first-order part, is equivalent to \(M_{\alpha n}\).

For pure W products, consider any discrete natural-output problem reduced via H,K to \(W^n\). Race observing the first event in the n query streams against computing K on the fictional all-\(\bot\) oracle output. At least one terminates: if all streams are truly empty, K must return a valid discrete answer. If an event wins, use the running sums below \(\alpha n\) as above and reconstruct the outputs. If K wins, let N bound every window index it read (N=0 if none). Emit to \(M_{\alpha n}\) the sentinel
\[
\sigma=\alpha(n-1)+\omega^{k-1}(N+1)<\alpha n.
\]
Only if an event in any query has first coordinate at most N, start enumerating running sums S and continue thereafter. Every such sum is strictly below \(\sigma\): at most n-1 components are still \(\alpha\), and an occupied component is below \(\omega^{k-1}(N+1)\); if more components are occupied the coefficient of \(\alpha\) drops further. If the minimum is the sentinel, the actual oracle answers agree with the simulated transcript at every accessed window, so use the simulated answer. Otherwise the minimum is the stable true sum; recover actual streams and run K. This handles multivalued discrete problems as well, and never requires global emptiness detection. Thus \({}^1(W^n)\equiv M_{\alpha n}\).

Finally all sums, including the initial all-empty sentinel \(\alpha n\), can be enumerated below \(\alpha n+1\); the same stable-sum reconstruction proves \(W^n\le M_{\alpha n+1}\). Equality is impossible because the latter has a strictly higher discrete discontinuity level than the first-order part just calculated. Strictness at the lower endpoint follows from the interleaving and mixed-product equivalence. This locates each finite W power strictly between consecutive positive ordinal-minimum degrees, not merely between two mixed products.

## Evidence and references

An internal bounded test of the lower decoder (12,992 cases) and sentinel bound (38,058 checks) was reported by Foundations; these checks are not a proof and have not been independently rerun for this note. The arguments above are symbolic; independent external verification is outstanding. First-order parts and their algebraic properties are established notions: Dzhafarov, Solomon and Yokoyama, [On the first-order parts of problems in the Weihrauch degrees](https://doi.org/10.3233/COM-230446); Soldà and Valenti, [Algebraic properties of the first-order part of a problem](https://doi.org/10.1016/j.apal.2023.103270). A comprehensive comparison of the exact degrees here with existing named problems remains necessary.

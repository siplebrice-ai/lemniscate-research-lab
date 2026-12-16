# A uniform prefix bound for the sharp-support encoder

2026-12-16 | LRA-032c-P3-N3-PREC54. Evidence: internally reconstructed proof, with independent exact rational arithmetic checks; further independent review of the sharpened prefix convention is requested. Companion to [scalar sharp support](2026-12-16-LRA-032c-P3-N3-SCOPE52-scalar-sharp-support.md). No new degree or originality claim.

## Proposition

Use the legal event-stream domain of A_N from the scoped paper: N >= 1, at most N historical insertion labels in insertion order, permanent deletions, nonempty final live set, one event or blank at each stage s >= 0. The existing strong reduction to QSharp has a uniform coefficient-name implementation requiring only the first p event symbols at precision p >= 0 (no symbols when p = 0), independently of N. No waiting for the first insertion is necessary.

Assign H_1=0 and H_i=sign*(N*2^(s+2)+i) for i>1 inserted at stage s, with sign encoding the historical extreme. A deleted label has offset epsilon_i=2^(-u-2) for deletion stage u; a survivor has offset zero. Put

    P(z)=(z-epsilon_1) product_{i>1 inserted}(1-z/(H_i+epsilon_i)),
    T=P(E)+t(E^N+1/2), E=t d/dt.

For the partial polynomial P_q after stages 0 through q, use z as the first factor even if no insertion has been observed; change its constant term only on a witnessed first-label deletion. Include other factors only upon insertion and update them on deletion. Set P_{-1}=z. The first insertion is guaranteed on the promised domain and does not itself change the polynomial.

## Proof

Write ||.||_1 for the sum of absolute rational coefficients. It is submultiplicative by convolution and the triangle inequality. The first factor has norm at most 5/4. Every later insertion occurs at a distinct stage s>=1; its anchor, even after deletion, satisfies |H_i+epsilon_i|>=2^(s+2). Thus the sum of all the increments to the norms of later factors is at most sum_{s>=1} 2^(-s-2)=1/4. For nonnegative increments with sum S<1 the product of (1+increment) is bounded by sum_{j>=0} S^j=1/(1-S), by expansion. Consequently every partial or final product, including any subproduct, has norm at most 5/3.

At stage v a blank or first insertion makes no change. A first deletion changes one factor by norm 2^(-v-2). Any later insertion changes a previously absent factor (treated as 1) by at most 2^(-v-2). Any later deletion changes a factor by norm |epsilon_i/(H_i*(H_i+epsilon_i))| <= epsilon_i=2^(-v-2). With the other factors held fixed, the change to the entire product is therefore at most (5/3)*2^(-v-2). The stream has only finitely many nonblank events, although their last stage is not computably known. Telescoping, for every q>=-1,

    ||P-P_q||_1 <= (5/3)*2^(-q-2).

Take q=p-1. The error is at most (5/6)*2^(-p)<2^(-p). Pad the coefficients with zeros up to degree N; compute the desired coefficient of P_{p-1} as the rational approximation. All nonconstant-in-t coefficients of T are given exactly. This supplies a uniform fast Cauchy name on the legal domain. The slightly weaker bound q=p also follows. The improvement concerns the prefix used to compute a name, not a bound on bit operations, the precision needed by a later solver, or discovery of all events.

The resulting exact operator is the same as in the earlier construction. Its surviving integer roots are the surviving anchors; the nonzero lag n^N+1/2 gives nullity one by the recurrence, and the least surviving anchor decodes the desired label by the modulo-N rule. Thus the original strong reduction and ordinary equivalence are unchanged.

## Scope and verification

One event per stage and the stated anchor scaling are important for the geometric-series bound; do not apply it unchanged to an arbitrarily batched input. No exact rational-code extraction or computable stopping rule is inferred. This is a quantitative refinement of the arithmetic realization, not a separate theorem family. Independent finite checks used exact rational polynomial convolution with delayed and interleaved insertions/deletions, checking coefficient norms, tail differences, ordering and the decoder; the general argument above does not depend on those checks. The more general classification, root-count machinery and prior-art limitations are recorded in the scoped paper.
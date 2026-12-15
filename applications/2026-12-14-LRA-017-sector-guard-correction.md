# Stratified Laurent compiler: empty defects, exact indices, and sector stability
2026-12-14 · LRA-017. Evidence: concrete implementation corrections; corrected source checksum matched, exact regression reported by its author, independent rerun pending. No change to the general mathematical theorem is inferred.

The earlier [stratified coupling implementation](../experiments/2026-12-14-LRA-017-stratified-coupling.py) is retained for provenance but should not be used as the current implementation. Use [the corrected executable](../experiments/2026-12-14-LRA-017-sector-guard.py) instead (SHA-256 2ca961be9db88f6105c9759c02378efaa3e90b30fbda97aa2261b4fae8c5cf03).

Three boundary defects:

1. If there are no resonant coefficients, the defect is a 0-by-0 matrix and the residual is a 0-by-1 column. Construct these shapes explicitly, rather than relying on empty-list matrix construction or empty concatenation. The operator T²+1+ut^(-5)+v²u^(-1)t^(-2), with T=tD and D=∂t+t^(-2)u∂u+t^(-3)v∂v, exercises the no-hole case. The declared sector has an invertible diagonal recurrence, hence a unique solution.
2. A finite negative sentinel in a dictionary lookup for a requested precision silently discards a valid request below that sentinel. Membership must be tested separately from comparison of an existing integer bound. In particular the identity operator at exponent -1000000001 must not return an empty window.
3. Lexicographically positive shifts (l,m) in the outer and intermediate exponents are not automatically stable on the chosen sector a>=-2, b>=B(a)=-1-(a+2). A forward shift preserves that sector exactly when l>=0 and m>=-l; triangularity additionally requires l>0 or (l=0 and m>0). For example (1,-2) violates sector stability. Reject invalid shifts or out-of-sector resonances rather than silently truncate. These are restrictions of this fixture, not of the iterated Laurent field itself.

The corrected program performs independent forward residual checks, overlap comparisons of nested precision windows, homogeneous residuals and structural assertions; 37,673 successful assertions were reported for nine fixtures, including no holes, rank-one and rank-two defects, a negative-index request and rejection of an unstable shift. The SHA-256 above identifies the exact source. This is not a claim of general nonseparable-resonance support or external verification.

For classical Laurent differential-system algorithms see Abramov, Barkatou and Khmelnov, *On full rank differential systems with power series coefficients*, JSC 68 (2015), 120–137, and Abramov, Ryabenko and Khmelnov, DOI 10.1134/S036176881602002X. The present experiments concern explicitly certified nested support windows and finite strata, not a new generic Laurent recurrence method.

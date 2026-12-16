# Scalar quotient support: scope and reproducibility appendix

2026-12-16 | LRA-032c (P3). Companion to [scalar v0.7](../foundations/2026-12-16-LRA-032c-P3-N3-REL57-scalar-sharp-support-v0.7.md) and [ERR58](../manuscript/2026-12-16-LRA-038-N3-ERR58-post-release-errata.md). Evidence: internally reviewed scope arguments, previous exact finite independent reproductions, and current repository blob verification. Not external refereeing. No new degree assertion or implementation is introduced.

## Mathematical scope

For F=Q((t)), E=t d/dt and T=sum_i a_i(t)E^i with a_i in Q[[t]], let P(z)=sum_i a_i(0)z^i be nonzero. On the promised nullity-one domain the manuscript proves QSharp(T)=max{B:F=im(T)+t^B Q[[t]]} equals the least integer resonance of P. Its computational classification uses rational fast Cauchy names (no equality test), a fixed order bound and discrete integer output. The extreme-insertion event model has at most N historical insertions and nonempty final live set.

Three exact scope checks:
* T=E+t has P(z)=z and one-dimensional kernel spanned by exp(-t). QSharp=0, but t^(-1) is not in im T. Coefficient comparison at rows -1 and 0 forces incompatible values for the coefficient of t^(-1) in any preimage. Indeed T(-t^(-1))=t^(-1)-1. More generally [t^(-k)]=[1]/k! in F/im T, by T(t^(-k))=-k t^(-k)+t^(-k+1). The invariant is an optimal residual filtration threshold, not a bound on poles of arbitrary nonsolvable forcing.
* T=E(E-1) has nonzero indicial polynomial and two-dimensional kernel Q+Qt. Thus the nullity-one promise is not automatic.
* T=E+1/2 is invertible coefficientwise, and the defining set of integers B has no maximum. Nonzero indicial polynomial alone is not enough to define the promised output.

For P(z)=(z+4)^2(z-1) and T=P(E)+t(E^4+1), coefficient row n reads P(n)y_n+((n-1)^4+1)y_(n-1)=0. The least possible nonzero exponent is -4 or 1. At -4 a coefficient is released; rows -3 through 0 propagate it by nonzero factors, and row 1 forces it to vanish and releases y_1. Subsequent rows determine the tail uniquely. Nullity is one and QSharp=-4. This is an analytic recurrence calculation for an operator with the fixture polynomial; the NEG root-counting code does not calculate a Laurent kernel.

## Proof obligations and evidence

The sharp-support proof eliminates all forcing below the least integer resonance b by triangular coefficient division, and proves that t^b cannot be eliminated modulo higher terms. The upper computational reduction uses certified root-free square boundaries, root multiplicities and pointwise nonroot certificates. Its infinite productivity argument uses fair advancement of every eligible test, frozen reservations, empty-batch commitment and a historical insertion bound obtained by telescoping committed counts. These are mathematical arguments, not consequences of the finite fixtures. The strong lower reduction uses a uniform fast Cauchy polynomial encoder, an extreme-label residue decoder and a lag recurrence ensuring nullity one. The reverse strong failure compares a finite output range with unbounded integer outputs. The N=1 ordinary case relies on the specified integer promise. No full-system or arbitrary higher-nullity classification is asserted.

## Reproduction manifest

Paths below are relative to repository root. All six source and stdout Git blob IDs were confirmed by current path reads against the previous reproduction records. SHA256 values are recorded in the linked reproduction instructions, not freshly calculated here. Use Python 3 with assertions enabled and standard library only:
```sh
python3 -I -B path/to/fixture.py > actual.stdout
cmp path/to/fixture.stdout actual.stdout
```

| Fixture instructions (same stem .py and .stdout) | Source Git blob | Output Git blob | Evidence |
|---|---|---|---|
| [MAP58](../experiments/2026-12-16-LRA-032c-P3-N3-MAP58-reserved-annulus-fixture.md) | 25c80a09b02ee4465a463627cceb1a0c169b4355 | d0d1e56bc8f8b10d33699d5725b289d25399931e | 6544 assertions; bounded exclusion orders; gate counts supplied by factorization |
| [GATE59](../experiments/2026-12-16-LRA-032c-P3-N3-GATE59.md) | 0a16800ef67d4c33554c91ba35b5897920f0d9e3 | ac98450a371f58ab30badaaaf6ea7ef23cb1f2ff | 96 assertions; four certificate-driven paths; reused uniform mesh |
| [GATE60-NEG](2026-12-16-LRA-032c-P3-N3-GATE60-NEG.md) | d587c7dcdf3aaacf007bebc5121a0aaf755873ca | 90ef0425c004645f800fed2066955e44cba90294 | Four paths; adaptive Taylor certificate; negative surviving minimum |

The [PREC55 independent encoder replay](2026-12-16-LRA-032c-P3-N3-PREC55-independent-replay.md) separately reports 50033 assertions across 1123 legal histories and maximum observed scaled norm error 7/22. That observation does not prove optimality of the theoretical 5/6 bound. Do not sum assertion counts as independent proofs. Predetermined probe sequences, finite radii, bounded precision and batch-end deletion order mean the fixtures do not execute the arbitrary infinite scheduler.

## Literature boundary

Abramov, Barkatou and Khmelnov, On full rank differential systems with power series coefficients, J. Symbolic Computation 68 (2015), 120–137, https://doi.org/10.1016/j.jsc.2014.08.010, studies Laurent-solution algorithms and dimension-preserving truncations under algorithmic coefficient access. Exact rational access would permit finite polynomial integer-root extraction after clearing denominators; the rational-limit input representation in the present paper does not provide equality or exact rational extraction. The final typeset comparison with the algorithmic model remains outstanding. The present theorem concerns a quotient threshold, not the same homogeneous truncation problem. Pauly and Steinberg, https://doi.org/10.1007/s00224-016-9745-6, supply established representation-sensitive polynomial results. Li and Paulson, https://doi.org/10.1007/s10817-019-09521-3, supply established formally verified rectangular root counting. The fixtures are neither Isabelle proofs nor new root-counting algorithms. The precise scalar invariant and arithmetic realization are contribution candidates; originality and external peer review are unestablished.

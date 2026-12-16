# Identical homogeneous kernels do not determine sharp quotient support
2026-12-16 | LRA-032c-P3-N3-LIT53. Evidence: independently reconstructed scalar proof and independently executed exact finite matrix checks. Companion to [scoped P3](2026-12-16-LRA-032c-P3-N3-SCOPE52-scalar-sharp-support.md) and [v0.6](2026-12-15-LRA-032c-root-window-compiler-v0.6.md). No new degree classification or originality claim.

## Proposition
Let F=Q((t)), E=t d/dt, and e be rational with 0<=e<=1/2. Put T_e=E(E+1+e)+tE. All these operators have order two, indicial degree two, full scalar rank, width zero (every nonnegative coefficient truncation retains the E^2 term), homogeneous kernel Q*1, and smallest dimension-preserving homogeneous truncation exponent zero. Nevertheless the sharp quotient support B=max{b:F=im(T_e)+t^b Q[[t]]} equals -1 for e=0 and 0 for e>0.

Proof. The coefficient at integer n of T_e y is n(n+1+e)y_n+(n-1)y_(n-1). All homogeneous coefficients below the first integer indicial root vanish by finite lower support. If e=0 the root -1 introduces a free coefficient, but row zero forces y_(-1)=0. Otherwise zero is the first integer root. In both cases y_0 is free, row one has zero lag, and all positive homogeneous coefficients vanish. Thus the kernel consists precisely of constants. Its truncation to exponent zero is injective, whereas every negative truncation is zero.

For arbitrary forcing f, eliminate rows below the first integer root b by increasing recursion from the finite lower support of f. The remaining residual is in t^b Q[[t]]. The monomial t^b cannot belong to im(T_e)+t^(b+1)Q[[t]]: rows below b force every preimage coefficient below b to vanish, while row b has zero diagonal. Hence B=b. This argument uses formal Laurent series, not analytic convergence. The two possible first integer roots give the stated values.

Under coefficientwise rational approximations of error <=2^(-p), any finite transcript for e=0 with exact replies at the varying coefficient is shared by e=2^(-M-1)>0, where M bounds queried precision. Reply 1 through precision M for the varying coefficient 1+e, exactly thereafter; other coefficients agree. These are legal names, and the outputs differ. No continuous discrete-output solver exists at the zero parameter. In particular the entire homogeneous kernel, width, order and minimal homogeneous cutoff together do not determine B. This does not preclude calculating B using the indicial polynomial with exact coefficient access.

## Literature boundary
Abramov, Barkatou and Khmelnov, *On full rank differential systems with power series coefficients*, JSC 68 (2015), 120–137, [DOI](https://doi.org/10.1016/j.jsc.2014.08.010), [author preprint (3 October 2014)](https://www.researchgate.net/publication/264560328_On_full_rank_differential_systems_with_power_series_coefficients), pp. 2–3 and 17–18: coefficient access returns field elements; their problems concern a dimension-preserving homogeneous truncation, its basis, and eventual full rank of coefficient truncations. Their §7 uses extreme integer roots of a normalized indicial determinant, so the indicial approach is established. For Q, exact coefficient access differs from rational-limit names; we do not attribute a general Type-2 representation to the authors. Their sufficient input truncation formula (27) is not the quotient optimum. The final typeset version was not inspected.

Abramov, Ryabenko and Khmelnov, *Searching for Laurent Solutions of Systems of Linear Differential Equations with Truncated Power Series in the Role of Coefficients* (2023), [DOI](https://doi.org/10.31857/S0132347423020036), concern homogeneous solution terms invariant under prolongations of specified coefficients. Changing an already specified constant coefficient is not such a prolongation. See also Ryabenko and Khmelnov (2024), [DOI](https://doi.org/10.31857/S0132347424020145), which extends that approach to singular leading matrices. Neither abstract asserts our Cauchy-name quotient optimum classification. The example separates outputs, not all possible algorithms or prior art. Full literature coverage and external refereeing remain open.

## Independent exact verification
The following SymPy program checks 18 finite windows, with 54 assertions, including the entire finite nullspace, not just its dimension. Finite tests corroborate the recurrence proof, not replace it.

```python
from sympy import Matrix, Rational, eye
checks=0
for e in [0]+[Rational(1,2**p) for p in (1,2,8,32,128)]:
    for lo,hi in [(-2,1),(-5,4),(-9,8)]:
        ns=list(range(lo,hi+1)); m=len(ns)
        A=Matrix(m,m,lambda i,j: ns[j]*(ns[j]+1+e) if i==j else ns[j] if i==j+1 else 0)
        I=eye(m); B=-1 if e==0 else 0
        assert A.nullspace()==[I[:,ns.index(0)]]; checks+=1
        assert A.row_join(I[:,ns.index(B):]).rank()==m; checks+=1
        assert A.row_join(I[:,ns.index(B+1):]).rank()==m-1; checks+=1
print(checks,'independent exact checks on 18 matrices')
```

Observed output: `54 independent exact checks on 18 matrices`.

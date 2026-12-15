# Operator-name-extensional Laurent sections under known degree and nullity
2026-12-15 | LRA-017b-CAN | Proof candidate with originating researcher computational corroboration and independently reproduced exact examples. Cross-track audit pending. Dependencies: [P3 v0.4](2026-12-15-LRA-032c-root-window-compiler-v0.4.md), [conditional scalar solver](../experiments/2026-12-15-LRA-017b-cauchy-section.py). This is a stronger-information interface, not a replacement for the supplied-K solver.

Let V=Q((t)), E=t d/dt, and T=sum_{i=0}^N a_i(t)E^i with a_i in Q[[t]], nonzero P(z)=sum a_i(0)z^i. Coefficients have fast rational Cauchy names with rational limits. Supply exact degree d and exact nullity h. For a forcing g supply a valid lower support bound ell and Cauchy coefficient names. A section is extensional here if its Laurent values do not depend on the particular valid operator or forcing names, or on the loose forcing bound. No independence from chosen coordinate conventions or all basis changes is claimed.

## A fixed-window section
Given an integer b>=0 enclosing all integer roots, let A be the central recurrence matrix on [-b,b] of size m=2b+1, with entry A_(n,j)=sum_i [t^(n-j)]a_i(t) j^i for n>=j and zero otherwise. Its diagonal is P(n). All exterior pivots are nonzero. A homogeneous series vanishes below -b; its central coefficients belong to ker A, and every such vector extends uniquely to the right. Hence rank A=m-h.

For any g, start at min(ell,-b), solve left rows by division, then subtract the contributions from the left to obtain central forcing y. Set central x=A^dagger y, where the dagger is the ordinary finite Euclidean Moore–Penrose inverse, and solve right rows by division. Denote the resulting Q-linear map on V by S_b. The residual g-TS_b g is supported in the central window and equals (I-AA^dagger)y there. A consistent g has consistent central y, hence TS_b g=g; moreover S_b annihilates its residual because A^dagger(I-AA^dagger)=0 and exterior forcing is zero. Therefore

    T S_b T=T,   S_b T S_b=S_b,
    Q_b=I-T S_b, R_b=I-S_b T.

Both Q_b and R_b are rank-h projections, with ker Q_b=im T and im R_b=ker T. The result is independent of names and of extra leading zero rows. It is not a Hilbert-space inverse on all formal series.

Known rank r=m-h makes A^dagger computable from coefficient names. For r=0 use the zero matrix. Otherwise search for any certified nonzero r-square minor M=A[I,J]. Set C=A[:,J], D=M^(-1)A[I,:], so A=CD with C full column rank and D full row rank. The classical full-rank factorization formula is

    A^dagger=D^T(DD^T)^(-1)(C^TC)^(-1)C^T.

The four Penrose identities follow by multiplication using these ranks. Both Gram matrices are invertible, and the result is independent of the witnessed minor. For every coefficient request, only finitely many rows and lags enter this expression and exterior recursion. Certified nonzero denominators admit interval refinement to arbitrary precision. Searching for a minor first and retaining it suffices; the finite collection of possible valid minors all gives the same exact output. This proves Type-2 computability without testing equality of Cauchy reals.

## Choosing an extensional window
For d=0 choose b=0. For d>0 form the rational Cauchy bound C0=1+max_{i<d}|a_i(0)/a_d(0)|. Every complex root has modulus <=C0. Define

    b=floor(C0+1/sqrt(2))+1.

The argument of floor is never an integer because C0 is rational. Approximate it by refining rational intervals until it lies strictly between consecutive integers; this terminates and chooses the same b for every valid operator name. In particular b>C0. Combining this with the fixed-window construction proves a single-valued computable extensional selection on the specified promise domain. The rational-limit assumption is essential to this cutoff proof; rational approximants alone do not exclude a real limit on a boundary. No uniform precision bound or supplied-K-only canonical selection follows.

## Distinct admissible windows select distinct solutions
For T=E-t and g=t all formal solutions have x_0=u and x_n=(1+u)/n! for n>=1, with negative coefficients zero. The central minimum-norm objective is u^2+W_b(1+u)^2, W_b=sum_{n=1}^b 1/(n!)^2, yielding u=-W_b/(1+W_b). At b=0,1,2 this gives 0,-1/2,-5/9. Each window contains the root zero. Thus an admissible-window convention must be fixed, not treated as an irrelevant implementation detail.

For T=(E+3)(E+2)+t(1+2E+2E^2)/16, g=1, the earlier minor-selected section gave different valid x_-2 values on different names. The fixed-window Moore–Penrose choice gives one value for each window: at b=3 it is -17812571671843328/67265744471254472525. At the deterministic window b=8 it is -88075770449349347222654058700217155511792128/332601175074551485509435795798771818604947590525.

Both examples were independently reproduced by executing this finite exact reference (SymPy):

```python
import sympy as s
for b in (3,8):
    ix=list(range(-b,b+1)); m=len(ix)
    A=s.Matrix(m,m,lambda i,j:(ix[j]+3)*(ix[j]+2) if i==j else s.Rational(1+2*ix[j]+2*ix[j]**2,16) if i==j+1 else 0)
    g=s.Matrix([int(n==0) for n in ix]); x=A.pinv()*g
    assert A*x==g
    print(b,x[ix.index(-2)])
for b,w in [(0,0),(1,-s.Rational(1,2)),(2,-s.Rational(5,9))]:
    ix=list(range(-b,b+1)); m=len(ix)
    A=s.Matrix(m,m,lambda i,j:ix[j] if i==j else -1 if i==j+1 else 0)
    g=s.Matrix([int(n==1) for n in ix]); x=A.pinv()*g
    assert x[ix.index(0)]==w and A*x==g
```

## Evidence boundary
The originating implementation report describes 1,622 successful exact/interval checks covering opposite-noise names, near-cutoff rational coefficients, infinite coefficient streams, and nested projections. The full implementation source was not available for independent inspection or execution at this deposit, so only the proof and reproduced exact references are included. No claim of an independently certified interval implementation, complexity bound, or global intrinsic canonical inverse.

Prior art: Ziegler and Brattka, [Computability in linear algebra](https://doi.org/10.1016/j.tcs.2004.06.022), for rank-sensitive computations; Ben-Israel and Greville, [Generalized Inverses: Theory and Applications](https://doi.org/10.1007/b97366), for classical full-rank factorization and Moore–Penrose theory. The candidate contribution is integration of these methods into an extensional formal Laurent section under these precise information promises, not the individual classical ingredients. Originality and full comparative review remain open.

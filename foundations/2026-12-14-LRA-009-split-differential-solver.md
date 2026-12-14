# Split triangular differential operators on nested Laurent fields

**LRA-009 | 2026-12-14 | Evidence:** independent internal audit of the differential solver, with explicit split recursion. The abstract triangular lemma and rank-two example have been reviewed by the coordinator; the general nested coefficient/one-oracle application is an internally supported proof candidate pending a further representation audit. No external refereeing or novelty claim.

## Effective triangular splitting lemma

Let E be a rational vector space with effective addition, rational scalar multiplication, and the representations needed by the following routines. Work with formal Laurent streams in an outer variable u, with supplied lower bounds (not necessarily tight). Suppose the coefficient of u^(j+m) in Lx is
\[
 L_j x_j+\sum_{i<j}T_{ji}x_i,
\]
where m is fixed, the sum is effective and finite on bounded-below input, and a known finite set J contains all exceptional indices. Suppose each diagonal block has rational split data: an injective kernel parametrization \(K_j:\mathbb Q^{d_j}\to E\), a surjective \(C_j:E\to\mathbb Q^{d_j}\) with kernel equal to im \(L_j\), a section \(S_j\) with \(C_j S_j=1\), and a right inverse modulo defects \(R_j\) with \(L_jR_j=1-S_j C_j\). Outside J, \(d_j=0\) and \(R_j=L_j^{-1}\).

Given forcing A with lower bound b, start at \(\min(b-m,\min J)\) (omit the second argument if J is empty). Any genuine solution starts no earlier: a nonzero earlier leading coefficient would lie in the kernel of a generic diagonal block. With prior coefficients zero, recurse
\[
 y_j=A_{j+m}-\sum_{i<j}T_{ji}x_i,\qquad
 x_j=R_j y_j+K_j c_j,\qquad h_j=C_j y_j.
\]
The rational parameters \(c_j\) occur only at exceptional indices. Stack them into \(c\in\mathbb Q^d\), \(d=\sum d_j\). The actual residual is the finite-support series with exceptional coefficients \(S_j h_j\); linearity yields \(h=h_0(A)-Mc\) for a finite rational matrix M computed by applying the recursion to zero forcing and each coordinate vector. Necessity and sufficiency of \(Mc=h_0(A)\) follow by the block parametrization.

Importantly, \(h_0\) is onto. For arbitrary \(z=(z_j)\in\mathbb Q^d\), put c=0 and set the forcing at each exceptional j to \(\sum_{i<j}T_{ji}x_i+S_jz_j\); all other forcing coefficients are zero. Running the recursion between the first and last exceptions gives a computable finite-outer-support right inverse B of \(h_0\). There is no requirement to detect whether a nested coefficient is zero.

Put \(e=d-\operatorname{rank}M\). Choose by rational elimination a surjection \(Q_0:\mathbb Q^d\to\mathbb Q^e\) with kernel im M, a section J_0, and a right inverse U of M on its image. Then \(C=Q_0h_0\), \(S=BJ_0\) satisfy \(CS=1\), \(\ker C=\operatorname{im}L\). For arbitrary A replace A by \(A'=A-SC(A)\) and run the recursion with \(c=Uh_0(A')\). This produces a map R satisfying \(LR=1-SC\). The zero-forcing recursions for a rational basis of ker M produce a kernel basis; injectivity follows from the first nonzero parameter. Therefore
\[
 \dim_{\mathbb Q}\ker L=\dim_{\mathbb Q}\operatorname{coker}L=e.
\]

Effectiveness requires bounds for each returned coefficient name and finite access to all data needed for that coefficient. It does not require a single uniform inner support bound across all outer coefficients. In a nested recursive implementation the rank decreases at each inner call. Affine parameter families can be represented by separate constant and rational-coordinate basis series, using the minimum of their supplied bounds.

## Rank-two example with resonance coupling

Take \(K=\mathbb Q((t))((u))\), \(D=\partial_t+t^{-2}u\partial_u\), and
\[
 L=D^2-t^{-4}+\lambda u^2t^{-3}+\beta u^3t^{-2}D,\qquad\lambda,\beta\in\mathbb Q.
\]
At outer mode j, the diagonal on \(t^h\) is
\[
(j^2-1)t^{h-4}+2j(h-1)t^{h-3}+h(h-1)t^{h-2}.
\]
For \(j\ne\pm1\) the leading factor is a nonzero constant and the block is invertible. For \(j=\pm1\) the kernel is exactly \(\mathbb Qt\) and the only defect is \([t^{-2}]f\); set the free coefficient at h=1, where the indicial factor vanishes. The lower-order contribution to the defect coefficient vanishes because it is proportional to \(h(h-1)\) at h=0. This gives the required sections \(S_j(z)=zt^{-2}\) and normalized inverses.

The lower-mode coupling at j is
\[
\lambda t^{-3}x_{j-2}+\beta t^{-2}(\partial_t+(j-3)t^{-2})x_{j-3}.
\]
In the zero-forcing recursion \(x_{-1}=c_-t\) and all earlier modes vanish; hence the two defects are \(0,-\lambda c_-\). The finite matrix is \(\begin{pmatrix}0&0\\\lambda&0\end{pmatrix}\). For \(\lambda\ne0\), both kernel and cokernel dimensions are one; for \(\lambda=0\), both are two. The forcing monomials \(u^{-1}t^{-2}\) and \(ut^{-2}\) witness the two provisional defect coordinates at c=0. Thus merely counting isolated diagonal resonances can overestimate the global kernel. For general forcing earlier than the first exception, the compatibility condition is the corrected triangular defect, not simply a bare coefficient.

## Application to higher rank (candidate, further audit requested)

For \(K_r=\mathbb Q((t_1))\cdots((t_r))\), take \(D=\partial_{t_1}+\sum_{j=2}^r q_j(t_1)t_j\partial_{t_j}\), with rank-one q_j of strictly increasing pole orders \(2\le p_2<\dots<p_r\). Given a nonzero finite list \(L=\sum_i a_iD^i\), use the exact rational-leaf representation and valid, potentially noncanonical support bounds from [LRA-006](2026-12-14-LRA-006-window-minimum-roots.md). A common leading outer prefix of the coefficient vector is obtainable by one inversion certificate for \(\sum_i a_i^2\), whose valuation is twice the minimum valuation by the ordered-field property. Extract outer exponents using constant coefficients of logarithmic Euler derivatives of this sum (not the differential residue).

At an outer layer m the diagonal at mode j is \(\sum_i b_i(D_{r-1}+j q_r)^i\), where \(b_i=[t_r^m]a_i\). Translation by a rank-one multiplier induces an invertible triangular transformation of the finite list of coefficients, preserving their common remaining outer prefix. At its final rank-one coefficients c_i, put \(\nu=\min_i(v(c_i)-p_ri)\). For \(j\ne0\) the dominant polynomial is
\[
P(j)=\sum_{v(c_i)-p_ri=\nu}\operatorname{lc}(c_i)(j\operatorname{lc}(q_r))^i.
\]
It is nonzero by distinct powers of j. Away from its finitely many integer zeros the highest-pole multiplication term dominates derivative and lower-pole terms, giving a nonzero constant leading diagonal through the inner recursions. The candidate exceptional set includes 0 and every integer root of P; expand the shifted operator at each and recurse with the inherited prefix. At rank one the indicial polynomial is \(\sum_{v(a_i)-i=\mu}\operatorname{lc}(a_i)(h)_i\), where \(\mu=\min_i(v(a_i)-i)\), and has finitely many integer roots. Finite minima at rational leaves are computed from supplied lower bounds after finding a witness; a rational polynomial root bound permits exact integer-root enumeration. The proposed full solver follows from recursively applying the splitting lemma. The actual order n need not be computable from an arbitrary finite coefficient list; it is used only in the mathematical kernel bound (the constant field is Q for these D, so the differential Wronskian criterion bounds the kernel by n).

The exact representation and generic-mode support argument must be preserved in any manuscript revision. This note makes no claim about unrestricted derivations, convergence, or an algorithm for analytic solutions.

## Reproducibility and literature

An independent internal implementation reported 67,950 exact bounded checks of the rank-two residual, corrected solutions, kernel, matrix and witnesses, over 15 pairs of rational parameters and 180 seeded sparse forcings. These counts were not independently rerun by the coordinator. Reconstruct the experiment by recursing in j then h: subtract the displayed lower-mode terms and the two subleading diagonal terms, divide by the leading diagonal at generic indices, and at exceptional h=1 record the defect and assign the kernel coefficient. Check the residual directly by applying D twice and the remaining terms of L. Finite tests do not establish the general theorem.

Classical index theory provides important context, e.g. Loday-Richaud and Pourcin, [On index theorems for linear ordinary differential operators](https://doi.org/10.5802/aif.1604), 1997. Comparison with established formal Laurent and differential algebraic algorithms, including the exact oracle representation, remains necessary before any novelty assertion.

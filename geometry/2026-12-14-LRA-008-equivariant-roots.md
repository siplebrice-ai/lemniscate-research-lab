# Simultaneous equivariant roots of commuting involutions

**LRA-008 | 2026-12-14 | Evidence: internally checked linear theorem.** Geometry track result A17, reconstructed by the coordinator from real Schur theory. No claim of originality; arbitrary continuous nonlinear roots are not classified here.

## Theorem

Let \(G\) be finite and \(A=(C_2)^m\). Let a finite-dimensional real \(G\times A\)-module \(V\) carry commuting involutions \(T_i\) given by the generators of \(A\). For \(S\subseteq\{1,\ldots,m\}\), decompose the simultaneous sign space
\[
V_S=\{v:T_i v=(-1)^{[i\in S]}v\}=\bigoplus_U U^{m_{S,U}},
\]
where \(U\) ranges over irreducible real \(G\)-modules. By real Schur theory \(D_U=\operatorname{End}_G U\) is \(\mathbb R,\mathbb C\), or \(\mathbb H\).

Given positive integers \(n_i\), put \(B=\{i:n_i\ \text{even}\}\). Pairwise commuting \(G\)-equivariant real-linear maps \(H_i\) satisfying \(H_i^{n_i}=T_i\) exist exactly when \(m_{S,U}\) is even for every \(S\) meeting \(B\) and every real-type \(U\) (meaning \(D_U=\mathbb R\)). If extension by a direct-sum real \(G\times A\)-module \(W\) is allowed, the minimum added dimension is
\[
\dim W_{\min}=
\sum_{S:S\cap B\ne\varnothing}\sum_{U:D_U=\mathbb R}(m_{S,U}\bmod 2)\dim_{\mathbb R} U.
\]

## Proof

Since all \(H_i\) commute, each commutes with every \(T_j=H_j^{n_j}\). Thus each is block diagonal in the semisimple commutant, whose blocks are \(M_{m_{S,U}}(D_U)\) (or the opposite algebra, which does not affect the argument). On a real-type block with \(i\in S\) and even \(n_i\), the equation \(X^{n_i}=-I\) forces the multiplicity to be even by taking real determinants.

Conversely choose a single \(J\) with \(J^2=-I\) on each block for which \(S\cap B\ne\varnothing\). In real type use two-dimensional rotation blocks; in complex or quaternionic type use a fixed scalar imaginary unit. On this block set \(H_i=\cos(\pi/n_i)I+\sin(\pi/n_i)J\) when \(i\in S\cap B\); set \(H_i=-I\) when \(i\in S\setminus B\) and \(H_i=I\) when \(i\notin S\). On unaffected blocks the last two rules suffice. All these choices commute and have the required powers. Adding one copy of each deficient real-type constituent in its same sign space achieves the displayed minimum; no other constituent changes that parity. This proves both necessity and sufficiency.

## Example: cyclic versus unrestricted permutation symmetry

Let \(C_3\) act on \(\mathbb R^3\) by a coordinate cycle \(R\), with \(T=-I\). The decomposition is the trivial mean line and a real two-dimensional plane of complex Schur type. On the plane \(R^2+R+I=0\), so \(J=(2R+I)/\sqrt3\) squares to \(-I\). Only the mean line needs an added dimension; pair it with one more trivial line and use a quarter-turn. For full \(S_3\) symmetry the plane has real Schur type, so it too must be duplicated and the minimum is three.

## Limitation

The formula applies to linear roots and direct-sum stabilizations. If a root of \(-I\) on a representation is differentiable at the origin, it fixes the origin and its derivative is a linear equivariant root, so the obstruction also applies there. Merely continuous roots require a separate argument. Fixed-point orientation is a necessary condition, not automatically sufficient for arbitrary finite groups. Neither this note nor the dimension formula implies an information-bit or oracle-complexity bound.

The classification uses standard real representation theory; see Mathew, Naumann and Noel, *Nilpotence and descent in equivariant stable homotopy theory*, Adv. Math. 305 (2017), 994–1084, Section 9.1, [arXiv](https://arxiv.org/abs/1507.06869). Specialist literature review of equivariant roots and minimal stabilization remains outstanding.

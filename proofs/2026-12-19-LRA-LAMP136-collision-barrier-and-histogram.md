# Collision-free extension-degree barrier and collision-tolerant translation detection

2026-12-19 | LRA-LAMP136-COLLISION. Evidence: elementary analytical proofs reconstructed and checked; not externally refereed. Novelty unverified. This note addresses the specific unanchored translation-separation gap in LAMP135, not a new unrestricted conjugacy-depth bound.

## 1. Setup and counterexample to a proposed method

Let q=p^f be a prime power. Reduce Laurent polynomials coordinatewise modulo Y_i^(q^d-1)-1. Complete collision avoidance means that distinct original exponents within each support remain distinct after reduction. The target relative extension degree in the translation problem is O(1+sqrt(s log_q(2M))), where s is the support-size bound and M bounds absolute exponents.

For integer r>=2 put E={0,...,r-1} union {r,2r,...,r^2} and P=sum_{a in E} Y^(q^a). There are s=2r distinct terms and M=q^(r^2). For each 1<=d<=r^2 choose j=ceil(d/r), i=jr-d, so 0<=i<r and 1<=j<=r. Then q^(jr)-q^i=q^i(q^d-1). The two terms indexed by jr and i collide modulo q^d-1. At d=r^2+1 the modulus exceeds the support diameter, so there are no collisions. Thus the first collision-free relative degree is exactly r^2+1, of order s sqrt(log_q M), whereas the target is of order r^(3/2). The ratio tends to infinity. This is a barrier for complete collision avoidance, not a lower bound for arbitrary separating representations or a counterexample to the translation-separation conjecture.

## 2. Realization at the relevant lamplighter word-length scale

The obstruction is not confined to sparse supports incompatible with cursor-walk geometry. Fix q=p. Let b=p^(r^2-floor(log_p r)); then M/r <= b < p M/r. In F_p wr Z^2 use common displacement b e_1 and folded lamp (X-1)^(b-1) P(Y). Over F_p, (X-1)^(b-1)=1+X+...+X^(b-1) because b is a p-power. The configuration therefore consists of 2r full rows of b lamps at heights p^a, a in E. It can be realized by visiting the rows in increasing height, traversing each row in alternating directions, making one lamp operation per point, and finally returning the cursor to b e_1. The total horizontal travel and lamp operations are O(rb), and the transverse travel is O(M). Its word length n is Theta_p(M) (at least M to reach the largest height). The compressed full-row support is precisely P, with s=Theta_p(n/b) and log M=Theta(log n).

In this family complete collision avoidance of the compressed support forces extension degree Omega(log n), rather than O(sqrt((n/b) log n))=O((log n)^(3/4)). For a construction allocating b times the extension degree in module dimension, that mandatory collision-free step costs Omega(b log n). This is only a limitation of that construction; nonzero detection already works without complete avoidance by LAMP135. No conjugacy-depth lower bound follows from this argument alone.

## 3. A collision-tolerant bound for coefficient histograms

Let A,B be Laurent polynomials in a fixed number of variables over F_q, each with at most s terms and exponents in [-M,M]^k, M>=1. For nonzero c let h_A(c) count terms of coefficient c and define H=sum_{c!=0}|h_A(c)-h_B(c)|. If H>0, some cyclic reduction with absolute extension degree
    f d = O(f+s sqrt(f log(2M)/H))
is not a monomial translate. In particular, H>=epsilon s gives the desired linear-sparsity degree O_epsilon(f+sqrt(f s log(2M))).

Proof. Let C_d count unordered within-support pairs, summed over both supports, that coincide coordinatewise modulo q^d-1. A bucket of k>=2 terms changes the coefficient histogram by at most k+1<=3 binom(k,2) in l1 norm, including when its sum vanishes. If the two reduced polynomials are translates, their histograms agree and the triangle inequality yields H<=3 C_d.

Give degree d weight w_d=log Phi_d(q), where Phi_d is the d-th cyclotomic polynomial. For any nonzero integer Delta, sum_{d:q^d-1 divides Delta} w_d <= log|Delta|. Indeed for each prime ell not dividing q, v_ell(Phi_d(q)) counts the positive a with ord_(ell^a)(q)=d: this follows by Mobius inversion of v_ell(q^d-1)=sum_a 1_{ord_(ell^a)(q) divides d}. Each such a counted in the indicated sum is <=v_ell(Delta), and is counted for just one d. Summing over ell proves the weighted inequality. For multivariate exponent differences use any nonzero coordinate. Consequently sum_{d<=D} w_d C_d <= 2 binom(s,2) log(2M).

Also log Phi_d(q)=phi(d) log q+O(1) uniformly q>=2, by the Mobius product and the convergent sum of |log(1-q^-j)|. Summing and using the standard quadratic totient-sum estimate gives sum_{d<=D} w_d=Theta(D^2 log q) for sufficiently large D, uniformly q>=2. If all reductions through D were translates, H/3 times this sum would be bounded by s^2 log(2M). Taking D larger than a suitable constant times 1+s sqrt(log(2M)/(H log q)) gives a contradiction. Multiplying by f proves the claim (log q=f log p; constants can be chosen for fixed p).

The conclusion also gives a finite-field character witness: reduction is the group algebra of (Z/(q^d-1)Z)^k. Fourier evaluation on the entire multiplicative torus over F_(q^d) is injective. For each torus point the set of translating group elements giving equality is empty or a coset of a subgroup. If the reduced polynomials are not translates, the intersection of those cosets is empty; fixed-rank finite abelian coset Helly compression may then retain a bounded number of character constraints. This does not by itself supply all the ramified precision and synchronization needed for LAMP135's group problem.

## 4. Remaining difficulty

For equal-size supports, the labeled centered exponents s a - sum(S_A) and s b - sum(S_B) distinguish exact translation over Z^k. Choose one unmatched labeled centered exponent and multiply one nonzero coordinate difference against each candidate of matching label in the other support. If there are no candidates take the product to be 1. Every collision-free false-translation modulus divides this nonzero integer J, with log|J|=O_k(s log(2sM)). This follows by summing the modular translation identities; it does not divide by s modulo the modulus. The argument is insufficient when collisions modify the supports. In particular, the explicit barrier in Section 1 prevents simply insisting on complete collision avoidance at the target degree.

The open objective is to exclude false modular translations at absolute degree O(f+sqrt(f s log(2M))) for arbitrary nontranslated sparse labeled supports, including equal histograms and few collisions, or show that such a statement is false. A positive solution must also be integrated with axial and ramified synchronization to obtain an unrestricted group bound.

## 5. Antecedents and evidence

- Ferov and Pengitore, Bounding conjugacy depth functions for wreath products of finitely generated abelian groups, JGCC 15 (2023), Questions 6.1 and 6.2, pp. 2:31–32, https://gcc.episciences.org/11728/pdf. The remaining group question concerns unrestricted growth; the present barrier concerns only a proposed proof method.
- Bernshteyn and Tait, Improved Lower Bound for Difference Bases, 2019, https://arxiv.org/abs/1901.09411. Difference bases are classical; the elementary basis used here is not asserted new.
- Arnold, Giesbrecht and Roche, Faster sparse interpolation of straight-line programs, 2013, https://arxiv.org/abs/1304.3483; Sparse interpolation over finite fields via low-order roots of unity, 2014, https://arxiv.org/abs/1401.4744. Collision-tolerant interpolation is established methodology. The potentially useful difference is the explicit obstruction for consecutive extension degrees and its realization at the relevant group metric scale, together with a histogram-based translation criterion, not a general interpolation advance.
- Internal dependency: LAMP135, proofs/2026-12-19-LRA-LAMP135-multivariate-zero-and-anchor.md, commit bfb83573e1449c1e47b256db22914e659d9ddb10. Its group claims remain proof candidates. Sections 1–3 here are standalone.

Falsification: a collision-free degree <=r^2 contradicts Section 1; a histogram-discrepant pair admitting translations for all degrees beyond the stated asymptotic threshold contradicts Section 3. An equivalent prior finite-field obstruction or histogram theorem defeats the corresponding novelty hypothesis. No claim of priority or full resolution of the group problem is made.
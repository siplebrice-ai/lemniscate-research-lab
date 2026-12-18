# Uniform trace separation for free groups and logarithmic-space rational-relation conjugacy

Date: 2026-12-18. Issues: LRA-DISC117-TRACE12 / TRACE12-NL.
Evidence: analytical proof candidate, reconstructed from the signed-projector construction and its independent Foundations review. External refereeing and originality verification outstanding. The finite-field bound below is an explicit additional consequence. No minimal dimension is claimed.

## 1. Statements

Let F(A) be the free group on a finite alphabet A. For every two nonconjugate elements there is a homomorphism F(A) -> SL_12(C) distinguishing their traces. A single such homomorphism simultaneously separates all conjugacy classes.

Let T be a finite-state transducer with N states and explicitly represented pairs of signed-word labels. Interpret the concatenations along accepting paths as elements of F(A). Universal conjugacy of these pairs is NL-complete (hardness already for two generators). If universal conjugacy fails there is a witnessing accepting path with at most 288N-1 edges. For word-labelled edges this is not a bound on the number of individual symbols. Empty labels and empty paths are allowed.

For each fixed finite-rank free group the conjugacy separability growth function is O(n^144), with a constant depending on the generating set. This explicit exponent is not claimed optimal; polynomial growth is already a consequence of property (A) by Lawton–Louder–McReynolds, Theorem 1.4.

## 2. Positive-word separation and an effective family

We recall the proof in [TRACE6](2026-12-18-LRA-DISC117-TRACE6-positive-word-separation.md). For a finite alphabet S encode its symbols by distinct positive integers b(s). For a composition m=(m_1,...,m_r) of an integer between 1 and 6 define the r-by-r polynomial matrices over Q(z_1,...,z_r,t):

    C_m(s)=diag(z_1,...,z_r)+t sum_{j=1}^r binom(b(s),m_{j+1}) z_{j+1} E_{j,j+1},

with indices cyclic (for r=1 add both terms on the diagonal). All these matrices specialize to I at t=0, all z_j=1, and are invertible over the rational-function field.

For a word w of length n>0, the coefficient of t^r in tr C_m(w) is

    sum_{g_1+...+g_r=n, g_j>=1} prod_j z_j^{g_j}
      * sum_{a in Z/nZ} prod_j binom(b(w_{a+s_j}),m_j),
    s_j=g_1+...+g_{j-1}.

To see this, expand the trace as a sum over closed walks on the directed r-cycle with optional loops. Exactly r advancing steps give one circuit. The j-th marked position is the advance into state j, and z_j counts that position and subsequent loops up to the next advance. Each anchored labelled cyclic configuration corresponds to exactly one walk in the linear scan, including periodic words. For r=1 use the ordinary coefficient expansion. For the empty word the displayed coefficient is zero.

The composition (1) distinguishes unequal lengths, including empty versus nonempty, since its nonzero coefficient has degree n in z_1. For equal lengths, expand products of powers at repeated positions in the binomial-polynomial basis and order the distinct positions cyclically. Equality of all displayed polynomials then gives equality of every cyclic translated product statistic of total order <=6. By Burudgunte–Valiant–Wang (2026), Lemma 19, integer sequences of the same length with these statistics equal are cyclic translates. Thus the family of rational trace functions separates positive cyclic classes. Rotation always preserves trace.

To obtain SL_6(C) separation, for words with identical multiplicities choose a distinguishing specialization with invertible letter matrices, pad each by I_(6-r), then normalize each padded determinant by a scalar sixth root. Both word traces acquire the same nonzero multiplicative factor. For unequal multiplicities map one differing letter to diag(2,2,2,2,2,2^-5) and the others to I; the trace of its j-th power is strictly increasing for integers j>=0. This also handles the empty word. This positive-word result is needed below for the special-linear claim; the rational-function family itself requires no determinant normalization.

## 3. Signed-word doubling lemma

Let S=A union A^{-1} be the signed alphabet with its involution s -> bar(s). Choose distinct rational numbers x_s. Define

    v_s=(1,x_s)^T,
    lambda_s=(-x_bar(s),1)/(x_s-x_bar(s)),
    P_s=v_s lambda_s.

The vectors v_s and v_bar(s) are a basis; P_s acts as identity on the first and zero on the second. Thus P_s+P_bar(s)=I and their two products vanish.

For each signed symbol choose independently C_s in SL_d(C). For every generator a define, using a nonzero indeterminate T,

    A_a=T P_a tensor C_a + T^-1 P_bar(a) tensor C_bar(a)^(-1).

The complementary decomposition gives exactly

    A_a^(-1)=T^-1 P_a tensor C_a^(-1)+T P_bar(a) tensor C_bar(a).

In the projector basis A_a is block diagonal and has determinant T^d T^-d det(C_a)/det(C_bar(a))=1. Consequently this is an actual free-group representation, not an assignment of unrelated matrices to inverse letters.

For a nonempty cyclically reduced word w=s_1...s_n, the only possible contribution of Laurent degree n selects the T term at every signed letter. Therefore

    [T^n] tr A_w = gamma_w tr(C_s1 ... C_sn),
    gamma_w=tr(P_s1 ... P_sn)
           =prod_j (x_s(j+1)-x_bar(s_j))/(x_sj-x_bar(s_j)),

with cyclic indexing. All factors are nonzero precisely because no cyclic adjacency is an inverse pair. The last factor is essential: a reduced but not cyclically reduced word need not satisfy this property.

Every free-group conjugacy class has a cyclically reduced representative, unique up to rotation. Take distinct classes u,v in this form. If their lengths differ, choose all C_s=I; their trace Laurent polynomials then have different highest degrees (the identity has constant trace 2d). If their positive lengths agree but gamma_u != gamma_v, the same identity specialization distinguishes the leading coefficients. Otherwise the common gamma is nonzero, and the positive-word separation theorem over the signed alphabet provides independently chosen C_s in SL_6(C) for which those coefficients differ. A nonzero Laurent polynomial is nonzero at some T in C*. Taking d=6 proves pairwise SL_12 trace separation.

The representation space SL_12(C)^|A| is a connected complex manifold and a Baire space. Each distinct pair of conjugacy classes defines a proper closed analytic zero set of a trace difference, with empty interior by the identity theorem. There are countably many pairs; their union does not cover this space. This proves simultaneous trace separation. The argument establishes property (A) as defined by Lawton–Louder–McReynolds, and hence would refute their Conjecture 1. The generic avoidance argument is their established methodology, not a novelty claim.

## 4. Effective signed representations and short witnesses

Use the same projectors with distinct integer slopes x_s in {1,...,2|A|}, and substitute C_s=C_m(s) from Section 2, now over the signed alphabet and with common variables. Invertibility is established by the identity specialization. No determinant normalization is necessary for GL. The signed construction gives a finite family of homomorphisms

    H_m:F(A)->GL_(2r)(Q(z_1,...,z_r,t,T)), r<=6.

This family separates all conjugacy classes: in the different-length or different-gamma cases specialize C_m(s)=I; in the equal-length, equal-gamma case the positive trace family separates signed cyclic words. The leading-degree argument takes place over the field Q(z,t), and the resulting nonzero Laurent polynomial remains nonzero as a rational function of all variables. There are at most eight variables and 63 composition patterns, independent of input size. On arbitrary unreduced labels the matrices already obey inverse cancellation exactly.

For each fixed m, store the pair of accumulated 2r-by-2r matrices as a row of length 2(2r)^2=8r^2. Right multiplication by the two matrices of an edge is linear. Tensor with the N-state path automaton over individual edge identifiers; use initial identities and final difference of traces. Invalid edge sequences give zero, and accepted sequences give the corresponding trace difference. This edge alphabet avoids cancellation between different runs. The total dimension is <=288N. Starting with the initial row, spans of products of length <=j stabilize by j=D-1 in dimension D, since equality of successive spans implies invariance under every edge matrix. A nonzero final functional must therefore be nonzero on some edge sequence of length <=288N-1.

## 5. Logarithmic-space verification

The field operations in Section 4 alone do not imply an NL upper bound. Here is a finite-field certificate with polynomial-sized numerical values.

Let M be the explicit input length. The number of signed letters on a path of at most 288N-1 edges is polynomial in M. The generator matrices and inverses have rational-function entries with constant-degree numerators and denominators and polynomial coefficient bit lengths (binomial weights of order <=6, integer slope differences, T, and determinants of matrices of size <=6). Take a common nonzero polynomial denominator D for all signed generator matrices, including all needed determinant and scalar denominator factors. There are polynomially many factors, each of bounded degree and polynomial logarithmic coefficient norm. Thus D and all entries of D H_m(s) have polynomial degree and polynomial logarithmic l1 coefficient norm. Multiplication of polynomials increases the logarithm of l1 norm at most additively; matrix multiplication adds at most log(12). Hence after clearing denominators along the short path the nonzero trace difference has a numerator F of polynomial degree and polynomial logarithmic coefficient norm. Multiply F by D to exclude denominator zeros.

There is a prime p of polynomial numerical size such that FD remains nonzero mod p and its total degree is <p. Indeed a nonzero coefficient has polynomial bit length and therefore at most polynomially many distinct prime divisors; the prime number theorem supplies polynomially many candidate primes above the degree bound in a sufficiently large polynomial interval. Over F_p a nonzero polynomial of individual degrees <p does not vanish everywhere on the grid F_p^k (successive univariate interpolation). Thus there is a specialization with all denominator factors nonzero and unequal traces. Conversely any such specialization is an actual group homomorphism, so unequal traces certify nonconjugacy without false positives.

A nondeterministic logspace machine guesses the composition, a polynomial-sized prime p, at most eight field elements, and a path of <=288N-1 edges. It can check primality by trial division with logarithmic counters and scan the input alphabet/labels to check the required determinant and scalar denominators; the generator matrices and inverses are computed by constant-size arithmetic mod p. It maintains two constant-size accumulated matrices, a state and a path counter. Symbols can be indexed by input position with equality checked by rescanning, or assumed explicitly numbered; either convention costs logspace. It accepts only at an accepting state with different traces. If an empty accepting path is chosen its two traces agree, as required. This proves NONCONJ_F in NL. Immerman–Szelepcsényi gives CONJ_F in NL.

For hardness, take a directed reachability instance and label original edges by (a,a). From the target add one edge labelled (a,b) to a new sole accepting state, with a,b distinct generators. A path reaches that state exactly when the target is reachable; every such pair differs in abelianization and cannot be conjugate. This is a logspace reduction to NONCONJ_F. Since NL=coNL it also gives NL-hardness of universal conjugacy. All labels are positive and letter-to-letter, so the same hardness applies to the monoid problem over at least two letters. The same logspace membership proof applies to positive words, since positive conjugacy in the free group is exactly cyclic rotation.

## 6. Explicit polynomial conjugacy-separability bound

Fix A and the finite rational-function family in Section 4. For nonconjugate elements represented by words of length <=n, choose a distinguishing family member. With A fixed, the common denominator D and matrices B_s=D H_m(s) are fixed integer polynomials (include scalar integer factors by clearing rational coefficients). The trace numerator at common denominator D^n is

    F= D^(n-|u|) tr(prod B_s over u) - D^(n-|v|) tr(prod B_s over v).

It is nonzero and FD has total degree <=c_1(n+1) and l1 coefficient norm <=exp(c_2(n+1)) for fixed constants c_1,c_2. A nonzero integer coefficient of FD has at most c_2(n+1)/log(K(n+1)) prime divisors greater than K(n+1). Choose fixed K sufficiently large compared with c_1 and c_2. By the prime number theorem the interval [K(n+1),2K(n+1)] contains asymptotically K(n+1)/log(K(n+1)) primes. For all sufficiently large n at least one is not a divisor of the coefficient and exceeds the degree bound. For small n enlarge the constants. Interpolation again produces a valid specialization with distinct traces. Its image is a finite quotient of F(A) inside GL_(2r)(F_p), of size <p^(4r^2)<=p^144. Since p=O(n+1), the maximum minimal distinguishing quotient size is O(n^144). This explicit bound uses GL rather than SL and makes no claim to improve the conditional exponent in the original paper's Theorem 1.4 proof.

## 7. Antecedents and evidence boundary

* Lawton, Louder, McReynolds, Decision problems, complexity, traces, and representations, Groups Geom. Dyn. 11 (2017), 165–188, https://doi.org/10.4171/GGD/393, https://arxiv.org/abs/1312.1261. Conjecture 1 denies property (A) for finitely generated free groups; Theorems 1.1 and 1.4 give the generic separation and polynomial-growth context. The statements of Conjecture 1 and Theorem 1.4 were checked directly in the paper.
* Burudgunte, Valiant, Wang, New Bounds for Circular Trace Reconstruction, ITCS 2026, Lemma 19, https://doi.org/10.4230/LIPIcs.ITCS.2026.30: integer cyclic statistics through order six determine the cyclic sequence. See also Pebody, The Reconstructibility of Finite Abelian Groups, 2004, https://doi.org/10.1017/S0963548303005807. The reconstruction theorem is not claimed novel.
* Tzeng, A Polynomial-Time Algorithm for the Equivalence of Probabilistic Automata, SIAM J. Comput. 21 (1992), 216–227, https://doi.org/10.1137/0221017. Reachable-span reasoning is established.
* Aiswarya, Manuel, Sunny, Deciding Conjugacy of a Rational Relation, https://arxiv.org/abs/2307.06777, and Jecker, Open Problem 25.23, July 1, 2025, https://automata.exchange/25.23-complexity-of-deciding-conjugacy-of-rational-relations/: the monoid decision problem and the direct-transducer complexity question.

The proposed novelty is the positive-to-signed projector doubling construction, the uniform bounded-dimensional trace theorem, and its direct exact-complexity consequence. Prior equivalent fixed-dimensional trace separation or a prior NL algorithm would defeat the respective originality claim. A counterexample to the six-statistic coefficient correspondence, the leading Laurent coefficient identity, or the finite-field certificate would defeat the relevant correctness claim. Independent internal reconstructions support the signed construction, but no external review or exhaustive prior-art comparison has been obtained. The conditional published conjecture refutation is a proof candidate, not a certified priority claim. No claim is made about surface groups, arbitrary hyperbolic groups, optimal matrix dimension, or succinctly compressed transition labels.

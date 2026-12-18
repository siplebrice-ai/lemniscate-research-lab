# Polynomial-time conjugacy of finite-state transducers via cyclic six-decks

Date: 2026-12-18. Issue: LRA-DISC117-DECK6.
Evidence: proof candidate, analytically reconstructed from the circular-gap construction; external review and priority verification pending. This note supplies an explicit representation, including boundary weights, and extends the argument to explicitly word-labelled edges. It does not certify the separate earlier periodic-compression argument.

## Statement

Let T be a finite automaton with N states whose edges are labelled by pairs of explicitly represented words over a finite alphabet. For each accepting path concatenate each coordinate's labels to obtain (u,v). Whether every such pair is related by a cyclic rotation is decidable in deterministic polynomial time in the explicit description size. If not, there is a bad accepting path of at most 84N-1 edges. In the letter-to-letter case this is a word-length bound. Empty words are allowed, and two empty words are conjugate. The bound for word-labelled edges is on edges, not necessarily letters.

## 1. Complete polynomial invariants

Fix an injective encoding b of the alphabet into {1,...,s}. For each composition m=(m_1,...,m_r) of an integer from 1 through 6, define, for a word w of length n>0,

P_m(w;z)=sum_{g_1+...+g_r=n, g_i>=1} z_1^{g_1}...z_r^{g_r}
  * sum_{a in Z/nZ} product_{j=1}^r binom(b(w_{a+s_j}),m_j),

where s_j=g_1+...+g_{j-1} and subscripts are cyclic. Define all these polynomials to be zero on the empty word. There are 63 compositions. A cyclic shift preserves each coefficient.

Conversely, equality of these polynomials forces equal lengths: the composition (1) gives z_1^n times the positive sum of letter weights for any nonempty word. It distinguishes the empty word as well. For equal positive lengths, each coefficient is the translated sum of binomial products at a specified collection of distinct cyclic positions. Every correlation of total order at most six, allowing repeated positions, is a linear combination of these sums: expand each power x^k into binomial polynomials via x^k=sum_{j=1}^k j! S(k,j) binom(x,j), with S Stirling numbers of the second kind. Order the distinct positions around the oriented circle and use their positive cyclic gaps; for one position the gap is n. Thus equality of the P_m implies equality of all multiset correlations of order at most six. Equivalently, the usual submultiset decks agree (the anchored counts differ from orbit-counted decks only by known stabilizer factors). The cyclic multiset reconstruction theorem of Pebody then says the multiplicity functions are translates. Injectivity of b recovers the original letters. This proves the invariant characterization.

Dependency: Luke Pebody, The Reconstructibility of Finite Abelian Groups, Combinatorics, Probability and Computing 13 (2004), 867–892, DOI https://doi.org/10.1017/S0963548303005807. The cyclic multiset statement is explicitly restated as Theorem 1 in Pebody, Radcliffe and Scott, Finite subsets of the plane are 18-reconstructible, https://people.maths.ox.ac.uk/scott/Papers/plane.pdf. The primary paper's complete text has not been checked in this reconstruction.

## 2. Linear representation with at most r(r+1) states

Fix m, and use indices on m and z cyclically modulo r. For each possible label k in {1,...,r} of the first marked position encountered in the ordinary linear scan, create a separate block of states t=0,...,r recording the number of marks chosen. Start in state 0 and finish only in state r, with initial and terminal weights 1 in every block. At a letter c in state t:

* An unmarked letter keeps t unchanged and has weight z_{k+t-1} (indices modulo r).
* If t<r, a marked letter advances t to t+1 with weight binom(b(c),m_{k+t}) z_{k+t}.

Both transitions consume one letter. No mark is allowed after t=r. Sum the weights of all paths from initial to terminal states. A path chooses r distinct positions in increasing scan order and assigns labels k,k+1,... cyclically. Each label's variable counts its marked position and all subsequent unmarked positions up to the next mark. The gap crossing the scan boundary gets the same variable at both ends: before the first mark and after the final mark it is z_{k-1}. Therefore the product's exponents are exactly the cyclic gaps, and its numeric factor is the required binomial product. Every anchored cyclic configuration in P_m has precisely one such path, with k determined by which labelled mark occurs first in the scan. This includes repeated gaps, repeated m entries, rotational symmetry, and r=1. The empty word has no accepting marked path. The representation has r(r+1) states, at most 42.

Denote this representation by row alpha, letter matrices M(c), column beta over the field Q(z_1,...,z_r). For a word x put M(x)=the ordered product of its letter matrices (identity for empty x).

## 3. Pathwise comparison and a linear witness bound

For each edge e of T labelled (x,y), apply the block diagonal matrix diag(M(x),M(y)) to compare P_m(u) and P_m(v), using initial row (alpha,alpha) and terminal column (beta,-beta). Restrict to actual accepting paths by tensoring with the N-state automaton over the alphabet of individual edge identifiers: the transition for identifier e goes only from its source to its target. This ensures that different accepting paths cannot cancel one another. Use all initial and final states as appropriate. The resulting linear representation has dimension D=2N r(r+1)<=84N. Its scalar value on an edge sequence is zero for invalid paths and otherwise exactly P_m(u)-P_m(v).

For a linear representation of dimension D over any field, the span of rows reachable by products of length at most D-1 already contains all reachable rows. Indeed, the nested spans start with dimension at most one (zero is trivial); if a span ceases growing then it is invariant under every letter matrix. A nonzero terminal evaluation therefore occurs on an edge sequence of length at most D-1. Applying the invariant characterization proves the stated witness bound, without any assumption of a common conjugacy witness or periodic restoration.

## 4. Deterministic bit complexity

Let L>=1 be the maximum length of a coordinate label on an edge, and B=(84N-1)L. If a polynomial difference is nonzero at all, one is nonzero on a path of at most 84N-1 edges; its total degree is at most B. A nonzero polynomial of individual degree <=B over Q cannot vanish on the entire grid {0,...,B}^r, by successive univariate interpolation. For each of the 63 compositions and each grid point, specialize the matrices to integers and perform reachable-row span saturation over Q, testing the terminal column on the basis. Accept exactly when all tests give zero. The grid contains at most (B+1)^6 points, polynomial in the explicit input size because r<=6. All selected independent rows can be retained as actual matrix products of length at most D-1 (breadth-first expansion). Each edge matrix is a product of at most L small integer matrices; binomial weights have polynomial bit length because m_j<=6, b<=s, and grid values are polynomial in the input size. The rows consequently have polynomial bit length, and exact rational rank testing has polynomial bit complexity. No regular-expression conversion is involved.

This is an existence proof of polynomial runtime; the exponent and constants are not optimized. Succinctly compressed edge labels are not covered.

## 5. Theorem-to-antecedent map and remaining checks

* Pebody (2004): cyclic six-deck reconstruction is entirely established mathematics.
* W.-G. Tzeng, A Polynomial-Time Algorithm for the Equivalence of Probabilistic Automata, SIAM J. Comput. 21 (1992), 216–227, https://doi.org/10.1137/0221017: reachable-space methodology is established. The elementary dimension argument is included above.
* C. Aiswarya, A. Manuel and S. Sunny, Deciding Conjugacy of a Rational Relation, https://arxiv.org/abs/2307.06777: decidability and a polynomial algorithm for sumfree expressions, with exponential expression expansion in the general procedure, as stated in the accessible abstract.
* I. Jecker, Open Problems in Automata Theory 25.23, July 1, 2025, https://automata.exchange/25.23-complexity-of-deciding-conjugacy-of-rational-relations/: explicitly asks for a more efficient direct algorithm on letter-to-letter transducers.

The prospective delta is a constant-size weighted representation of a complete cyclic reconstruction invariant and its use to obtain a direct deterministic polynomial-time algorithm and linear edge-witness bound. Neither reconstruction nor linear span saturation is claimed novel in isolation. An equivalent existing direct algorithm, or an existing finite-dimensional invariant construction implying it, would defeat the priority hypothesis. A mismatch between the cyclic multiset reconstruction theorem and the deck used here, or a counterexample to the explicit scan representation, would defeat correctness. Targeted independent review of these exact steps and literature on automata and reconstruction is required. No external originality or peer-review claim is made. The construction also makes earlier tentative coNP and bounded-order approaches unnecessary if it withstands review.

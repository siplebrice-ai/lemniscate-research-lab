# Exact two-layer crossing number of the hypercube

2026-12-17 | LRA-DISC-G05-SPAN86 | Analytic proof candidate, independently reconstructed internally. No external refereeing or verified priority. The upper construction is established prior art; the prospective contribution is the matching exact lower bound.

## Statement

Let Q_d be the binary d-cube, d >= 2. Place its even and odd parity classes on two parallel lines in arbitrary orders, with straight edges. Count unordered pairs of independent edges that cross. The candidate exact minimum is

bcr(Q_d) = 2^(d-2)[(2d-3)2^(d-1) - d^2 + d + 1].

Equivalently, the maximum crossing count among strictly convex cyclic orders in which each parity class is consecutive is

C_d = 2^(d-2)[2^(d-1)(d^2-2d+3) - d^2 - 1].

These statements do not address arbitrary interleaved convex orders or general rectilinear drawings.

## Proof of the lower bound

In a separated convex order, two independent edges cross precisely when their endpoints have the same relative order in the two parity classes, each read in the same cyclic direction. Reversing either class complements the crossing indicator of every independent edge pair. Thus it suffices to prove the maximum bound C_d.

Call an independent edge pair full-span in Q_k if its endpoints collectively vary in all k coordinates. Write N=2^(k-1), and bar(u)=u+1^k over F_2. For k>=3, full-span pairs are of exactly two types: antipodal parallel pairs P, and distinct-direction pairs D incident to antipodal vertices. Indeed, outside the one or two directions of the two edges, their fixed coordinates must be opposite. There are Nk/2 candidates of type P and Nk(k-1) of type D; each D pair has a unique antipodal endpoint pair. We bound the number of noncrossing candidates.

### Odd k

Identify the odd vertices with the antipodes of the even vertices. On the even vertices form a Cayley graph with generators g_i=1^k+e_i. Each cube edge is then represented by an ordered adjacent pair a->j (even a to odd bar(j)). Type D pairs correspond to ordered wedges a->j->c, a != c. Let A be the even order, B the order induced on even labels by the odd antipodes, and C the reverse of B. The wedge crosses exactly when the comparison of a with j in A agrees with the comparison of c with j in C.

The sum of all k generators is zero, and no proper nonempty subset sums to zero: its sum is (|S| mod 2)1^k+1_S. Therefore any permutation of the generators traces a simple k-cycle. Along such a cycle, index vertices modulo k and set a_j,c_j to +1 if vertex j precedes j+1 in orders A,C, respectively, and -1 otherwise. The two ordered wedges through j cross exactly when a_(j-1)=-c_j and -a_j=c_(j-1), respectively.

Across these 2k comparisons, the product of the left signs equals the product of the right signs, since both orders have each edge compared in both orientations. Thus the number of failed comparisons is even. Zero failures would imply a_(j-1)=a_(j+1) for all j. Since k is odd this makes all a_j equal, contradicting the fact that A is a total order on a cycle. Every generator-permutation cycle consequently has at least two missing D crossings. Translation by even vertices and coordinate permutations act transitively on ordered wedges and preserve the cycle family. Counting incidences between wedges and cycles gives missing fraction at least 2/(2k)=1/k, so at least N(k-1) missing D crossings.

### Even k >= 4

Antipodes preserve parity. Set s(u)=+1 if u precedes bar(u) in its part and -1 otherwise. Then s(bar(u))=-s(u). A type P pair uv,bar(u)bar(v) crosses iff s(u)=s(v). Every path from u to bar(u) flipping each coordinate exactly once traverses an edge of the sign cut. Take a uniformly random starting vertex and coordinate permutation. Each of the k steps is uniformly distributed over directed cube edges. By linearity of expectation, the sign cut contains at least 1/k of the Nk cube edges. Pairing antipodal cut edges gives at least N/2 missing P crossings.

For type D, fix the parity part X containing the antipodal endpoints and let Y be the other part. Form the distance-two graph on X. An unordered pair {a,b} in Y at Hamming distance k-2 gives exactly two possible D pairs: a and bar(b) have exactly two common neighbors u,u' in X, and the candidates are (u,a),(bar(u),b) and (u',a),(bar(u'),b). Their crossing conditions demand that the sign of a versus b agree with s(u) and s(u'), respectively. If these signs differ, at least one candidate fails. This statement is invariant under swapping a,b, which replaces both central vertices by their antipodes.

Conversely each sign-cut edge {u,u'} in the distance-two graph, with common cube neighbors a,c, gives two distinct endpoint pairs {a,bar(c)} and {c,bar(a)}. Its antipodal edge gives exactly the same two pairs, and no other cut edge does, since the two common neighbors of a and bar(b) are determined uniquely. Hence missing D crossings with center in X number at least the number of cut edges in the distance-two graph. Every path flipping a permutation of all k coordinates two at a time runs from a vertex to its antipode, so meets the cut. Uniform starting point in X and uniform permutation make each step uniform on directed distance-two edges. The cut thus contains at least 2/k of the N*binom(k,2)/2 edges, namely N(k-1)/2. Sum over both parity parts (disjoint D types) to get at least N(k-1) missing D crossings, plus N/2 missing P crossings.

### Sum over subcubes

Subtracting the missing counts from Nk/2+Nk(k-1) yields

H_k <= h_k = 2^(k-3)(4k^2-6k+3-(-1)^k), k>=3,

where H_k is the full-span crossing count. For k=2, h_2=1, since Q_2 is K_(2,2). Every independent edge pair lies in precisely one minimal coordinate subcube. A separated order restricts to a separated order on each. Therefore the total number of crossings is bounded by sum_(k=2)^d binom(d,k)2^(d-k)h_k. The binomial moment identities give C_d: extend the expression for h_k to k=0,1,2, where its values are 1/4,1/2,3, then subtract the excess relative to 0,0,1. The extended sum is 2^(2d-3)(d^2-2d+3), and the correction is 2^(d-2)(d^2+1).

There are M=binom(d*2^(d-1),2)-2^d*binom(d,2) independent edge pairs. By order reversal the minimum two-layer count is at least M-C_d, which is the displayed formula.

## Attainment and antecedents

The separated construction of Alpert, Feder, Harborth and Klein (2009) attains C_d, as also demonstrated by Antić et al., arXiv:2603.04665v2 (11 Dec 2026), Corollary 15 and Proposition 29. Alternatively the recursive bipartite drawing of Shahrokhi et al. (2000), Theorem 3.3, attains the complementary bound: place two disjoint copies of Q_(d-1) left and right, reverse the parity layers of the right copy, and connect corresponding vertices. The new matching contributes 2^(2d-4) crossings; for each new edge, each old edge of the left copy not incident to its corresponding vertex contributes exactly one crossing across that old edge and its mirrored copy. Incident old edges contribute none. Thus b_d=2b_(d-1)+2^(2d-4)+2^(d-1)(d-1)(2^(d-2)-1), b_2=1. This is the known upper construction, not a novelty claim.

## Evidence and limitations

The analytic lower-bound argument uses antipodal order comparisons, cycle parity and cut incidence counting. It was internally reconstructed; it has not been externally reviewed. For d=2,3,4,5,6 the formula gives 1,14,116,744,4144. These examples are sanity checks, not a proof. The odd-cycle argument requires separated orders; dropping that condition is not justified. No general maximum rectilinear crossing claim follows.

Closest comparators:
- F. Shahrokhi, O. Sýkora, L. A. Székely, I. Vrt'o, *Bipartite crossing numbers of meshes and hypercubes*, Graph Drawing 1997, https://doi.org/10.1007/3-540-63938-1_48.
- Same authors, *A new lower bound for the bipartite crossing number with applications*, TCS 245 (2000), 281–294, Theorem 3.3, https://doi.org/10.1016/S0304-3975(99)00285-6. Its lower bound is asymptotic, and its recursive construction supplies the upper expression above.
- H. Alpert, E. Feder, H. Harborth, M. Klein, 2009, https://academicworks.cuny.edu/kb_pubs/87/ (original full text not examined).
- T. Antić, N. Fuladi, A. M. Limbach, P. Valtr, *Extremal problems for drawings of the hypercube graph*, https://arxiv.org/abs/2603.04665v2. Theorem 8 bounds length-regular drawings, not arbitrary independent parity orders; Corollary 15 and Proposition 29 establish the attainment construction.
- M. Chimani et al., *On the Maximum Crossing Number*, JGAA 22 (2018), Lemma 2, https://doi.org/10.7155/jgaa.00458, gives the known complementarity for separated drawings.

The exact all-dimensional lower bound is the specific novelty hypothesis. A prior exact bcr formula or an antecedent implying the lower bound for arbitrary parity orders would falsify it. Focused searches are not exhaustive; the 2009 full text and additional equivalent formulations require review.

# Universal conjugacy in finite abelian lamplighter groups via circular regularity

Date: 2026-12-18. Issue LRA-LAMP121. Evidence: analytical proof candidate; independent coordinator reconstruction of the circular-circulation argument. External review and priority assessment remain outstanding. No dependency on TRACE12, HEIS119 or NILRING. This is a mathematical note, not an operational record.

## Theorem candidate

Fix a finite abelian group A (additive notation). In G = A wr Z, given a finite automaton with edge labels in G x G, decide whether the products of the two components are conjugate along every accepting walk. The labels may be arbitrary finite words in a fixed generating set. The algorithm is effective; no complexity bound is claimed.

## 1. Conjugacy and finite circles

Write elements as (f,n), where f:Z -> A has finite support and n is an integer. With tau denoting shift by one, multiplication is (f,n)(g,m)=(f+tau^n g,n+m). Conjugation by (h,k) sends (f,n) to (tau^k f+(1-tau^n)h,n).

For n != 0, define F_d(f)(i)=sum_{j congruent to i mod d} f(j), with d=|n|. The kernel of F_d on finitely supported configurations is exactly (1-tau^n) times the configuration module: on each residue class, a finite sequence of zero total sum is a difference of a finitely supported sequence and its shift, by cumulative summation (valid over any abelian group). Thus (f,n) and (g,n) are conjugate iff F_d(f) and F_d(g) are rotations. For n=0, conjugacy means translation of the original configurations.

For each positive d the homomorphism G -> A wr (Z/dZ) folds the configurations modulo d and reduces the displacement modulo d. When d divides n, both outputs have displacement zero in this finite group, where conjugacy is exactly rotation of their folded configurations. Conjugacy upstairs implies rotation for every such d. Conversely for n != 0 take d=|n|. For n=0 take d larger than twice both support diameters (and positive). Folding is then injective on each support. If one support is empty and the other is not, their folds cannot match. If both are nonempty, any rotation matching the folds matches a chosen anchor a in supp(f) to an anchor b in supp(g). For every matched support pair x,y, x-a and y-b are congruent modulo d, both have absolute value less than d/2, hence are equal. Values also match. Therefore a rotation in this sufficiently large circle implies translation upstairs. The all-zero case is immediate.

Consequently, for equal displacements n, nonconjugacy holds iff some d >= 1 dividing n (every d divides zero) gives nonrotational folded configurations.

## 2. Synchronizing correlated cursors

Add identity edges to create a unique initial s and final t; trim to vertices on accepting walks. Ignore the vacuous empty-relation case. Let the difference of the two displacements on edge e be D_e. Decide whether all accepting walks have difference zero: choose a simple prefix to every vertex, compute its weight delta_v, then check delta_s=delta_t=0 and D_e=delta_v-delta_u on every retained edge u->v. These tests are necessary because a fixed accepting suffix from v makes every prefix weight equal; sufficient by telescoping. If any test fails some accepted pair has different displacement and is nonconjugate.

Otherwise put t_v=(0,delta_v), and replace the second label b_e by t_u^{-1} b_e t_v. Products along s-to-t walks are unchanged, since t_s=t_t=1. On each edge the new second displacement is n_2(e)+delta_v-delta_u=n_1(e). Denote the common displacement by n_e and the two finite lamp patterns by f_e,g_e. The two cursors now coincide on every prefix, not merely at acceptance.

## 3. A finite graph lemma

Let D be a finite directed multigraph, with weights in a finite abelian group B of exponent r. For fixed endpoints s,t, a weight is realizable by a walk iff it is the sum of the weight of a simple directed s-to-t path P (empty if s=t) and the weight of a modular circulation c:E(D)->Z/rZ supported on internal edges of strongly connected components meeting P. A modular circulation has equal incoming and outgoing coefficient sums at every vertex, modulo r. When B is trivial use r=1.

Necessity: successively delete closed subwalks to produce P. Deleted edge multiplicities give a circulation. Every deleted edge belongs to an SCC on the original condensation route. That route cannot revisit a component after leaving it; deleting a closed subwalk cannot remove an entire visited component. Thus each such SCC meets P.

Sufficiency: work separately in each SCC C meeting P and choose an anchor o on P. For every v in C choose directed paths R_v:o->v, S_v:v->o. For an internal edge e:u->v, the formal edge vector R_u+e-R_v is the difference of the based closed walks R_u+e+S_v and R_v+S_v. In the sum over e with coefficients c_e, the R terms cancel modulo r by flow conservation. Every negative closed-walk multiplicity can be replaced modulo r by a nonnegative multiplicity. The resulting based walks can be inserted at o in P and realize the required weight. This also covers parallel edges, loops, singleton SCCs and disconnected circulations inside a visited SCC. Merely guessing an arbitrary circulation without the SCC condition would be unsound.

## 4. Uniform regularity over all circle sizes

For d>=1 use the graph D_d with vertices (q,i), q an automaton state and i a position in Z/dZ. For each original edge e:u->v, there is a distinct lifted edge (e,i) from (u,i) to (v,i+n_e mod d), whose weight in B_d=(A x A)^d is the pair of folded patterns F_d(f_e), F_d(g_e) translated by i. All B_d have the same exponent r=exp(A). Walks from (s,0) to (t,0) correspond exactly to accepting walks with common displacement divisible by d; their B_d weights are precisely the folded output pairs.

Claim: the language L of words of length d over A x A whose two coordinate tracks occur as such a folded pair is regular and effectively constructible, uniformly in d.

Here are details of the monadic second-order (MSO) interpretation, to make the claim independent of any unbounded path quantification. Use nonempty finite words with linear successor and first/last positions; circular successor is linear successor plus last-to-first. Each fixed offset n_e or lamp offset is expressible by finitely many successor or predecessor steps. The graph vertices and edges are a finite disjoint union of copies of positions, indexed by q and e. Quantifying a vertex or an edge is a finite disjunction over types and a position variable; quantifying a set of them is a finite tuple of monadic set variables. Incidence and weights are definable via fixed offsets. No relation on two freely varying cursor coordinates is required.

Directed reachability along a chosen edge set E' is MSO-definable: every vertex set containing the starting vertex and closed under E' contains the target. Mutual reachability defines SCC membership in the full graph. Guess the edge set of a simple path P. For distinct endpoints require initial indegree 0/outdegree 1, terminal indegree 1/outdegree 0, every other used vertex indegree=outdegree=1, and every used vertex reachable from the start along the chosen edges. For equal endpoints use the empty path and mark that endpoint as visited. Degrees here count edges of distinct types, including loops. These conditions exclude extraneous cycles. Guess a partition of each edge-copy into r residue sets defining c_e. Require conservation at each vertex, and c_e != 0 only for internal SCC edges whose SCC contains a visited vertex. Degree/conservation conditions are finite local tests: for every edge type there is exactly one possible incoming and outgoing position at a given vertex. The number of incident edge types is fixed.

At each position j require the input letter to equal the sum in A x A of contributions from the path edges and circulation. More explicitly for every original e and each offset l in the finite support of either pattern, the source position i=j-l mod d is unique. Its coefficient is 1 if (e,i) is a path edge, plus its guessed residue c_(e,i), interpreted modulo r. Multiply by (f_e(l),g_e(l)) and sum over the fixed finite list (e,l). Offsets that collide modulo a small d are counted separately. Since A and this list are finite, the equality is a finite disjunction of allowed local residue/letter assignments. This works also for d=1, identity edges, negative offsets, and empty patterns.

By the finite graph lemma these existential guesses characterize exactly the weights of accepting walks ending at cursor zero. The Büchi–Elgot–Trakhtenbrot MSO/regular-language theorem effectively constructs a finite automaton over A x A recognizing L.

## 5. Decision

Read the automaton for L as a synchronous transducer over A x A (the zero lamp is a letter, not an empty word). By Aiswarya, Manuel and Sunny's decidability theorem for conjugacy of rational word relations, decide whether the two tracks of every word of L are cyclic rotations. Sections 1–4 show this holds iff every original accepted pair is conjugate in G. Neither the enumeration of circle lengths nor the enumeration of accepting walks is necessary.

## 6. Antecedents, scope and falsification

- Lohrey, Steinberg and Zetzsche, Rational Subsets and Submonoids of Wreath Products (2013), https://arxiv.org/abs/1302.2455: rational subset membership for finite lamp groups over virtually free acting groups. The quantification in that result is membership of a specified element, not universal conjugacy of correlated outputs.
- Ferov and Pengitore, Bounding conjugacy depth functions for wreath products of finitely generated abelian groups (2023), https://doi.org/10.46298/jgcc.2023.15.1.11728: pointwise conjugacy separability and quantitative finite-quotient bounds, not a uniform regular representation of all correlated circular configurations.
- Aiswarya, Manuel and Sunny, Deciding Conjugacy of a Rational Relation, https://arxiv.org/abs/2307.06777 (2023, revised 2026): the final word-relation decision procedure; it is used as a black box.
- The finite-word MSO theorem, abelian group conjugacy calculation, and finite-group modular flow are established techniques. The prospective contribution is their effective uniform combination for correlated accepted paths with variable circular quotient and zero residue displacement. It remains possible that an antecedent in graph-walking automata, wreath-product algorithms or logical transductions implies the same reduction.

The result is restricted to finite abelian lamps and a single infinite cyclic acting group. No extension to nonabelian lamps or two independent cursor coordinates is justified. No priority claim follows from the literature search. A counterexample to exact circular language regularity or an antecedent giving an equivalent effective reduction would invalidate or narrow the contribution. Independent checks should reconstruct the MSO path/circulation characterization and the synchronization step without assuming the claimed result.

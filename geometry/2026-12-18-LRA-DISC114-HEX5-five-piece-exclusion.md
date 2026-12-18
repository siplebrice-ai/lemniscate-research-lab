# Five pieces cannot give a perfect convex polyiamond partition of a regular hexagon

Date: 2026-12-18. Issue LRA-DISC114-HEX5.

**Evidence:** computer-assisted proof candidate, independently reconstructed analytically and computationally by two internal research tracks. The finite algebraic classification uses exact rational arithmetic in SymPy, not a search through hexagon sizes. Not formally verified in a proof assistant or externally refereed. Priority not certified.

## Statement and relation to prior work

Let H_n be the regular hexagon of integer side n on the triangular lattice. Measure area in unit triangles. A convex polyiamond is a convex union of these triangles. A perfect partition has pairwise disjoint interiors, covers H_n, and consists of at least two pairwise noncongruent convex polyiamonds of identical area.

**Theorem candidate.** No perfect partition consists of exactly five pieces. Consequently, using Roldán's Corollary 7.5, a perfect partition must have at least six pieces, if it exists.

The immediate antecedent is Érika Roldán, [The Sophie Taeuber-Arp Problem](https://arxiv.org/html/2612.12915v1), arXiv:2612.12915, 8 December 2026, in particular Lemmas 2.2, 3.1, 4.7, Proposition 4.3, Corollary 7.5 and §10. That preprint proves the all-scale exclusion of 2–4 pieces and suggests rational classification of networks in §10. The proposed advance is completion of the five-piece exclusion, not invention of rational classification, reciprocal diagrams, or Gröbner bases. The proof below uses those source lemmas and classical prescribed-area power-diagram uniqueness. Targeted literature searches did not identify another five-piece theorem; this is not evidence of definitive priority. No assertion about existence of six-piece partitions or the general perfect-partition question is made.

## 1. Reduction to a few networks

Suppose there are five pieces of common area K=6n²/5. A complete straight lattice chord in the interface graph (possibly a chain of edges) cuts off a smaller cap of area jK, with j=1 or 2. By Roldán's cap-area formula the cap has area (n+m)²−n² for an integer m. Thus ((n+m)/n)² is 11/5 or 17/5, neither a rational square. A triangular cell is also impossible: a lattice-aligned triangle must be equilateral, so its area divided by n² is a rational square, unlike 6/5.

Take the internal interface graph with degree-two collinear points suppressed. Write ν for the number of boundary ray ends counted with multiplicity, V for interior junctions, and E for edges joining interior junctions. An interior junction has degree at least three, with angular sectors at most 180°. The angle count in Roldán Lemma 3.1 for five cells is ν+Σ(deg(v)−2)=8. The handshaking identity yields E=V+4−ν and V≤8−ν.

Every component requires at least three boundary ends: every extreme point of its convex hull must lie on the boundary of H_n, since a noncollinear interior extreme point has a ray gap greater than 180°. A collinear component would be a complete chord. If disconnected, the identities force two components each with one trivalent vertex and three leaves. Each vertex must be a Y (120° gaps), because a T (with opposite rays) would create a chord. One Y subdivides a sector of the other, leaving two unchanged sectors of the latter equal in area and hence congruent by Roldán Lemma 4.7 (or rotation at the center).

For a connected network its cycle rank is E−V+1=5−ν, so ν=3,4,5. If ν=3, there are two bounded faces, each with at least four edges. They share at most one edge: convex cells share at most a straight segment, and a third ray cannot enter its relative interior. Thus E≥7, contrary to E≤6. If ν=4, a bounded face has at least four edges and V≤4. Necessarily there is one central quadrilateral with four trivalent vertices, each having one spoke to the boundary. The ν=5 case is a tree with at most three junctions.

## 2. Tree case

A degree-five singleton has opposite rays and gives a chord. For two junctions of degrees 3 and 4, the opposite pair at the degree-four vertex must include the internal edge to avoid a chord. The trivalent vertex must be Y: a T either has its two leaf rays opposite or extends the opposite pair to a full chord. All three rays of the Y extend to the boundary.

For three junctions the internal graph is a path of trivalent vertices. An end T must use its internal edge as part of its straight bar, not its stem, or its two leaf edges form a chord. Three Ts are impossible since the middle T uses at least one internal edge as bar, extending through an end T into a chord. If exactly one junction is Y, all three Y rays extend to the boundary: for a middle Y this follows at both end Ts; for an end Y the middle T cannot have the Y-edge as stem, as its bar would then extend through the other end T into a chord.

Whenever a full Y survives, the other two rays subdivide either one or two sectors. If only one, the other two congruent equal-area sectors violate perfection. If two, the Y sectors have areas K,2K,2K. In the ordered sector formulas of Roldán Proposition 4.3, the difference of the two larger areas is 2p(3n+q), p,q≥0, d=p+q<n. Equality forces p=0; the smallest area is then 2(n−d)²=K, requiring 3/5 to be a rational square.

For two Ys and one T, if the T is terminal or its two internal edges are opposite, delete its boundary stem: the two cells adjacent to the stem merge convexly (their angles sum to 180° at the T and at most the hexagon angle on its boundary). The result is a two-Y partition with four areas 2K,K,K,K. In the remaining case a middle T has an internal stem: the Y attached to the bar has three full boundary-reaching rays, and the other Y subdivides one sector, leaving two equal congruent sectors. It remains to treat all-Y trees with two or three vertices, including the merged four-cell case.

### Reciprocal slopes and symmetry

Assign each cell an affine function. Across an interface from cell i to j with unit normal u pointing into j, prescribe the gradient increment u and constant increment −u·v for any point v on the interface. Three such normal increments around a Y sum to zero, as do the constants. The dual adjacency graph of an all-Y tree with v=2 or 3 junctions has v+2 vertices and 2v+1 edges, hence cycle rank v. Its v junction triangles have private edges (from boundary leaves) and form a cycle basis, so the increments integrate consistently. The affine functions agree on each interface. Their continuous piecewise-affine union is convex, since slopes along a generic line increase at crossings, and consequently is the maximum of the affine functions.

The gradients are distinct: equal gradients and differing intercepts prevent the smaller function from being active, while equal intercepts would give a single affine active region extending across two cells, inconsistent with the positive interface jumps. The junction triangles of gradients are unit equilateral triangles. Two Ys give a rhombus; three Ys give a central equilateral triangle with two triangles attached on different sides. Each new triangle lies on the opposite side of the common edge from its neighbor. The resulting site sets admit reflection axes parallel to symmetry axes of H_n (multiples of 30°), up to translation of all gradients.

For fixed distinct gradients and fixed positive cell areas, a max-affine partition is unique up to measure zero: it maximizes the integral of the assigned gradient dotted with position among measurable assignments having these areas. The intercept integrals cancel; ties between distinct affine functions occur on measure-zero lines, so any different assignment on positive measure is strictly worse. Reflect H_n through its center along a site symmetry axis, with matching permutation of gradients. If the areas are preserved by that permutation, the reflected assignment has the same objective up to an assignment-independent term from the common gradient translation and is therefore the original assignment. The closed cells are correspondingly congruent. In the rhombus choose the diagonal through the doubled-area site and its opposite, swapping the other two equal-area cells. In the five-site configuration with all equal areas use the mirror exchanging the attached triangles. In either case perfection is impossible.

This uses classical reciprocal-figure geometry (J. C. Maxwell, 1872, [doi:10.1017/S0370164600041699](https://doi.org/10.1017/S0370164600041699)) and the prescribed-area uniqueness principle of F. Aurenhammer, F. Hoffmann and B. Aronov, *Minkowski-type theorems and least-squares clusterings*, Algorithmica 20 (1998), 61–76. The preceding integral proof spells out the needed special case.

## 3. Central quadrilateral classification

Scale to n=1. Use axial coordinates with unit basis vectors at angles 0° and 60°. The boundary vertices and side normals (linear forms) are
D=((1,0),(0,1),(−1,1),(−1,0),(0,−1),(1,−1)),
N=((1,1),(0,1),(−1,0),(−1,−1),(0,−1),(1,0)).
The hexagon is N_j·v≤1 for all j. Triangle-count area is the signed shoelace sum (without factor 1/2). A strict convex lattice quadrilateral has positive exterior turns of 60° or 120°, two each. Up to rotations, cyclic vertex relabeling and reflections there are two types: parallelogram with cyclic edge directions (0,1,3,4), and trapezoid (0,1,2,4). Closure gives the vertices used in the code, with a,b>0 and rational x,y,a,b.

At each vertex enumerate its remaining spoke direction r from the six possibilities, retaining triples of distinct rays with gaps ≤180°. Disallow the two opposite extensions of any quadrilateral edge, which together form a full chord. For a spoke from v, every possible endpoint on side j has N_j·D_r>0 and equals v+D_r(1−N_j·v)/(N_j·D_r). The denominator is 1.

**Boundary order.** The spokes have disjoint relative interiors and lie outside the central cell. Shrink the centered hexagon slightly, leaving the quadrilateral inside; truncated spokes have distinct endpoints. Disjoint arcs in the resulting annulus preserve cyclic order (cut along one arc and use separation in the disk). Taking the limit gives weak cyclic order on the original boundary. Not all endpoints lie on a single closed side: the convex hull of the whole network has all extreme vertices on the boundary, so the central quadrilateral could not lie in that hull if all endpoints were on one line. If adjacent endpoints coincide, their zero-length intervening boundary arc makes the outer cell triangular, already forbidden. Thus endpoints are distinct. A corner endpoint may be assigned to the outgoing half-open side; both adjoining side normals have positive dot product with its spoke, since the originating vertex is strictly inside. Assign the side indices j_i using these half-open sides. Cyclic order implies the modular differences S_i=(j_(i+1)−j_i) mod 6 sum to six (not zero, since not all indices agree). The outer cell at edge i is represented in counterclockwise order by V_(i+1), V_i, endpoint i, successive hexagon corners from j_i+1 through j_i+S_i, and endpoint i+1. Repeated corner vertices do not affect its area.

These necessary conditions permit harmless extraneous configurations. Set the central cell and three successive outer-cell areas to 6/5, producing four quadratic equations in four rational variables. For valid partitions the remaining area follows from total area. Every actual lattice partition, after division by n, is represented by at least one of the generated systems; there is no restriction on rational denominators.

## 4. Exact algebraic certificate

The following self-contained Python 3 / SymPy script generates and solves the 400 systems. All polynomial elimination is over QQ; grevlex followed by exact FGLM conversion to lex produces a triangular basis. Each rational coordinate must be a rational root of a nonzero univariate polynomial after substitution of the later coordinates. Recursive enumeration is exhaustive, and unresolved fibers raise an error rather than being ignored. The program checks zero-dimensionality, original-equation substitution, positive lengths and strict central containment, all five areas, and congruence by the canonical six-direction side tuple. For any actual convex polygon that tuple determines it up to translation, cyclic rotation and reflection. Only necessary geometric filters are used, so including spurious nonconvex configurations cannot eliminate an actual partition erroneously.

Reported results from the two internally independent exact implementations (one using rational factor gcds rather than a single univariate polynomial): 208 parallelogram and 192 trapezoid systems; 368 with no rational root, 32 with a rational root, 12 with positive lengths and strictly interior central vertices. Every one of those 12 has at least two pieces with canonical side tuple (0,3/5,1,0,3/5,1). All 400 systems are zero-dimensional and each has at most one rational root. Thus every geometrically admissible configuration violates pairwise noncongruence.

Save the following code as hex5.py, install SymPy 1.14.0, and execute python hex5.py. This consolidated executable is adapted from the exact enumeration certificate; the independent runs were on separate implementations, not on a byte-identical copy of this formatted note.

```python
import itertools as it
import sympy as s
from collections import Counter
x,y,a,b=s.symbols('x y a b')
vs=(x,y,a,b)
D=H=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
N=[(1,1),(0,1),(-1,0),(-1,-1),(0,-1),(1,0)]
def dot(v,w): return sum(i*j for i,j in zip(v,w))
def det(v,w): return v[0]*w[1]-v[1]*w[0]
def add(v,w,t=1): return tuple(i+t*j for i,j in zip(v,w))
def sub(v,w): return tuple(i-j for i,j in zip(v,w))
def area(P): return s.expand(sum(det(P[i],P[(i+1)%len(P)]) for i in range(len(P))))
def legal(ds):
    ds=sorted(ds)
    return len(set(ds))==len(ds) and max((ds[(i+1)%len(ds)]-ds[i])%6 for i in range(len(ds)))<=3
def systems():
    for typ,ds,V in [('P',[0,1,3,4],[(x,y),(x+a,y),(x+a,y+b),(x,y+b)]),
                     ('T',[0,1,2,4],[(x,y),(x+a,y),(x+a,y+b),(x,y+b+a)])]:
        opts=[[r for r in range(6) if legal([ds[i],(ds[i-1]+3)%6,r])] for i in range(4)]
        for R in it.product(*opts):
            if any(R[i]==(ds[i]+3)%6 and R[(i+1)%4]==ds[i] for i in range(4)): continue
            for J in it.product(*[[j for j,n in enumerate(N) if dot(n,D[r])>0] for r in R]):
                S=[(J[(i+1)%4]-J[i])%6 for i in range(4)]
                if sum(S)!=6: continue
                E=[add(v,D[r],(1-dot(N[j],v))/dot(N[j],D[r])) for v,r,j in zip(V,R,J)]
                P=[V]+[[V[(i+1)%4],V[i],E[i]]+[H[(J[i]+k)%6] for k in range(1,S[i]+1)]+[E[(i+1)%4]] for i in range(4)]
                yield typ,V,E,P,[5*area(poly)-6 for poly in P[:4]]
def rational_solutions(G,W,ss=None):
    if ss is None: ss={}
    cur=[s.expand(p.subs(ss)) for p in G]
    cur=[p for p in cur if p!=0]
    if any(not p.free_symbols for p in cur): return []
    if not W: return [ss]
    v=W[-1]
    uni=[p for p in cur if p.free_symbols=={v}]
    if not uni: raise RuntimeError('unresolved fiber')
    out=[]
    for r in s.polys.polytools.ground_roots(min(uni,key=lambda p:s.degree(p,v)),v):
        if r.is_Rational: out+=rational_solutions(cur,W[:-1],{**ss,v:r})
    return out
def ev(v,r): return tuple(s.sympify(t).subs(r) for t in v)
def canon(P):
    p=list(P)
    while len(p)>=3:
        for i in range(len(p)):
            if det(sub(p[i],p[i-1]),sub(p[(i+1)%len(p)],p[i]))==0:
                p.pop(i); break
        else: break
    assert len(p)>=3
    t=[s.S(0)]*6
    for i in range(len(p)):
        e=sub(p[(i+1)%len(p)],p[i])
        for j,d in enumerate(D):
            if det(e,d)==0 and dot(e,d)>0:
                t[j]=abs(e[0]) if d[0] else abs(e[1]); break
        else: raise ValueError(e)
    return min(tuple(u[i:]+u[:i]) for u in [t,t[::-1]] for i in range(6))
C=Counter(); types=Counter(); seen=set()
for typ,V,E,P,F in systems():
    types[typ]+=1
    assert tuple(F) not in seen
    seen.add(tuple(F))
    G=s.groebner(F,vs,domain=s.QQ,order='grevlex')
    assert G.is_zero_dimensional
    G=G.fglm('lex')
    roots=rational_solutions(list(G),vs)
    C['rational' if roots else 'no_rational']+=1
    assert len(roots)<=1
    for r in roots:
        assert all(f.subs(r)==0 for f in F)
        if not (r[a]>0 and r[b]>0 and all(abs(dot(n,ev(v,r)))<1 for v in V for n in N)): continue
        C['inside']+=1
        assert all(dot(n,ev(e,r))<=1 for e in E for n in N)
        Q=[[ev(v,r) for v in poly] for poly in P]
        assert all(area(poly)==s.Rational(6,5) for poly in Q)
        forms=[canon(poly) for poly in Q]
        assert forms.count(tuple(map(s.Rational,['0','3/5','1','0','3/5','1'])))>=2
assert types=={'P':208,'T':192}
assert C=={'no_rational':368,'rational':32,'inside':12}
print(types,C)
```

Together the arithmetic, topology, tree symmetry and finite exact elimination exclude all five-piece perfect partitions. QED conditional on the stated exact algebra computation.

## 5. Limits and verification

The principal ways to refute the result are a missed topological case, a failure of convex merging or reciprocal symmetry, an omitted rational solution, or an explicit valid five-piece lattice partition. The rational elimination relies on the correctness of the CAS and is not a formally checked certificate. Independent external review of the proof and the antecedent comparison remains needed. The proof does not settle the existence question or bounded-defect question. 

# Sharp four-step walk bounds at prescribed mean degree (WALK4-92)

Date: 2026-12-17. Evidence status: analytical proof, independently reconstructed within the research lab; not externally refereed. Priority unverified. Dependencies: elementary degree counting, integer quadratic inequalities and regular/biregular graph constructions. No connectedness or prescribed-order assumption.

## Theorem
For a nonempty finite simple undirected graph H write k_v=deg(v), S_v=sum_{u~v} k_u, a=mean(k_v), and W=mean(S_v^2). Thus W=1^T A^4 1/|V| counts ordered walks, with repetitions permitted.

Fix an integer d>=1. For maximum degree at most d and any rational a in [0,d], the exact minimum W is F_d(a), the polygonal interpolation of (0,0),(1,1) and, for each l=1,...,d-1 with h=l+1, the knots
    X=l+i/(i+j), Y=[j(l^2+i)^2+i(h^2-j)^2]/(i+j).
Use the ordered pairs (0,h),(1,h),...,(l,h),(l,h-1),...,(l,0), identifying repeated endpoints. F_d has exactly d^2 distinct affine pieces. Each supporting line is valid even without an upper degree bound.

## Proof: local certificates
For l>=1 put B=lh. For a facet choose an integer T, c=2T+1 and an affine function L(k). For positive degrees choose an antisymmetric q(k,j)=c(j-k)+r(k,j). A local vertex of degree k has a list M of k positive neighbor degrees and sum S. Its residual is
    C = S^2-L(k)-sum_{j in M}q(k,j)
      = (S-T)(S-T-1)+R(k)-sum_{j in M}r(k,j),
    R(k)=ck^2-T(T+1)-L(k).
The consecutive-integer product is nonnegative; isolates have empty neighbor lists. If C>=0 for every type, the sum over vertices cancels q on every edge and proves W>=L(a).

### Lower half of the interval
For i=0,...,l-1 choose T=l^2+i and D=B-T (1<=D<=l). Specify L(l)=cl^2-T(T+1) and L(h)=B^2+hc. Expansion gives R(k)=(k-l)[c(k-h)-D(D-1)]. Define r(h,j)=-(2D-1)(l-j) for 1<=j<l, extend antisymmetrically, and set all other entries to zero.

At k=l both correction terms vanish. At k=h, the product plus R equals (S-B)(S-B+2D-1). For S>=B this is nonnegative and -sum r>=0. For S<B, B-S=sum(l-j)<=sum_{j<l}(l-j), so the correction gives residual at least (B-S)^2. At k<l, the residual is at least
    (l-k)[c(h-k)+D(D-1)-(2D-1)k]>0,
since c>=2l^2+1>(2D-1)k. This includes k=0. At k>h it is at least (k-l)[c(k-h)-D(D-1)]>0. Thus every local type is covered.

### Upper half of the interval
For E=0,...,l set T=B+E, c=2T+1. Specify L(l)=B^2-lc and L(h)=ch^2-T(T+1). Now R(k)=(k-h)[c(k-l)+E(E+1)]. Set r(l,j)=-(2E+1)(j-h) for j>h, extend antisymmetrically and use zero otherwise.

At k=h the corrections vanish. At k=l the product plus R equals (S-B)(S-B-2E-1); for S<=B it is nonnegative, and for S>B use S-B<=sum_{j>h}(j-h) to obtain residual at least (S-B)^2. For k<l, R>0 since c>E(E+1); r=0. For k>h the correction costs at most (2E+1)k(k-h), whereas R>=(k-h)c(k-l). The difference is strictly positive because
    c(k-l)-(2E+1)k = 2B(k-l)-(2E+1)l >= 4B-(2l+1)l >0.
The initial facet L(k)=k follows from S>=k and k^2>=k.

## Attainment, slopes and equality
For i,j>0 take classes of degrees l,h, of sizes Nj,Ni with N sufficiently large and even. Join them by N copies of K_{j,i}, then add simple regular graphs of degrees l-i,h-j within the respective classes (for instance circulants, including an opposite matching when necessary). The neighbor sums are l^2+i and h^2-j. This realizes the displayed knot exactly. At i=0 or j=0 take a regular graph. Disjoint unions with suitable numbers of copies realize every rational interpolation between adjacent knots.

For the lower-half facet the two consecutive knots have parameters (i,h),(i+1,h). All their degree-l vertices have S=T or T+1 and all degree-h vertices have S=B, so the certificate vanishes. For the upper-half facet the parameters are (l,h-E),(l,h-E-1); now S=B at degree l and S=T or T+1 at degree h. Thus each line is attained throughout its indicated rational interval. Since all lines globally support, the interpolation is convex. Their slopes are 1 initially, then c(2l+1)+D(D-1) on the lower half and c(2l+1)-E(E+1) on the upper half. They increase strictly within each half (successive increments 2(2l+1)-2(D-1) and 2(2l+1)-2(E+1), respectively), by 2(2l+1) across the middle, and strictly across consecutive integer intervals: the last slope before h is (2h^2-1)(2h-1)-h(h-1), while the next is (2h^2+1)(2h+1)+h(h-1). The first increase is from 1 to 9. There are 1+sum_{l=1}^{d-1}(2l+1)=d^2 pieces.

The strict off-band inequalities prove that equality on any facet between l and h requires every vertex degree to be l or h. With those degrees r vanishes; equality is precisely the respective neighbor-sum conditions above. This includes a quantitative bound: every off-band vertex contributes an integer residual at least 1, so its fraction is at most W-L(a). At an interior integer knot the intersection of adjacent facet equality conditions forces regularity; the initial segment requires degrees zero and one.

## Corollary: balanced regular-graph random walks
Partition a finite simple d-regular graph into equal-sized red and blue classes. Let P_R and P_B be the respective four-step survival probabilities when starting uniformly in that class, and x=max(P_R,P_B), y=min(P_R,P_B). The attainable pairs, allowing arbitrary finite order, are precisely the rational points satisfying
    0<=x<=1, F_d(dx)/d^4 <= y <= x
and their reflections in the diagonal (in coordinates P_R,P_B).

The induced graphs in the two classes have the same mean internal degree a by counting cross edges. Survival for four steps is bounded by survival for one, so x<=a/d. The theorem and the positive slopes give y>=F_d(a)/d^4>=F_d(dx)/d^4. Conversely, at rational x take a=dx, one induced graph attaining F_d(a), and the other a disjoint mixture of d-regular components and isolates with fraction x of vertices in the regular components. Scale by replication to equal orders. Pair the cross-degree deficit stubs; totals agree. To eliminate any parallel cross edges, take L sheets of each vertex with L at least the largest multiplicity, keep internal edges within sheets, and assign distinct cyclic shifts to parallel cross edges. This yields a simple d-regular graph, preserving normalized internal counts. The diagonal at x is obtained using the mixture on both sides. Replicate and take disjoint unions at fixed x to realize each rational intermediate y.

## Literature and limitations
* Kada Williams, On Two Questions of Gray and Johnson, arXiv:2612.19418v1, submitted 11 Dec 2026, https://arxiv.org/abs/2612.19418. The paper solves the three-step case and treats longer walks only partially. The present claim supplies explicit sharp four-step facets, not merely abstract polyhedrality.
* Mondal, Ali, De and Pal, Bounds for neighborhood Zagreb index and its explicit expressions under some graph operations, Proyecciones 39 (2020), 799-819, https://doi.org/10.22199/issn.0717-6279-2020-04-0050. The objective is their neighborhood Zagreb index divided by order. Moment bounds do not by themselves give the displayed facets: at a=16/5 the sharp value is 544/5, whereas integer interpolation of S^2 at the minimum possible mean S=52/5 gives 542/5.
* Bordenave and Coste, Graphs with prescribed local neighborhoods of their universal coverings, arXiv:1712.03520 (2017), https://arxiv.org/abs/1712.03520, gives general local-type realizability. This accounts for abstract finite-dimensional polyhedrality but not the specific certificates and extremizers.
* Hemmecke et al., Inequalities for the Number of Walks in Graphs (ANALCO 2012), https://www.uni-konstanz.de/algo/members/kosub/ANALCO-2012.pdf, concerns walk-moment inequalities; classical Blakley-Roy/Mulholland-Smith gives W>=a^4, not generally sharp at noninteger a.
* Dehgardi and Shang, A study of neighborhood Zagreb indices of trees (2026), https://doi.org/10.1007/s13226-026-01017-2, treats fixed-order trees with prescribed maximum degree, a different extremal domain; only abstract-level comparison completed.

The exact antecedent search is incomplete, in particular the complete Williams text and the wider Zagreb-index literature. No claim of priority, connected-host attainment, fixed-order attainment, or formula for t>=5. An earlier equivalent all-mean-degree envelope would defeat the novelty hypothesis regardless of correctness. A graph below a facet or a failed local residual inequality would refute the corresponding proof claim.

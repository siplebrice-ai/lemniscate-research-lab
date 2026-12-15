from collections import defaultdict, Counter
from fractions import Fraction as Q
from functools import lru_cache
import sympy as S
j,k,h=S.symbols('j k h', integer=True)
# left coefficients (power of T, t shift, coefficient)
terms=[(2,0,1),(0,-4,-1),(0,-2,2)]
couplings=[(0,1,-5,1),(2,-1,-2,1)]
def expand(terms):
    ans=defaultdict(lambda: S.S.Zero)
    for power,s,c in terms:
        a={0:S.S.One}
        for _ in range(power):
            b=defaultdict(lambda:S.S.Zero)
            for d,x in a.items():
                b[d]+=(h+d)*x; b[d-1]+=k*x; b[d-2]+=j*x
            a={d:S.expand(x) for d,x in b.items()}
        for d,x in a.items(): ans[d+s]+=c*x
    return {d:S.expand(x) for d,x in sorted(ans.items()) if S.expand(x)!=0}
P=expand(terms)
def strata(sub,variables):
    for d,p in P.items():
        p=S.expand(p.subs(sub))
        if p!=0: break
    else: raise ValueError('zero diagonal')
    v,*rest=variables
    if p.free_symbols-{v}: raise ValueError('nonseparable stratum')
    roots=sorted(int(r) for r in S.polys.polytools.ground_roots(S.Poly(p,v)) if r.is_Integer)
    return -d,p,roots
p0,g,J=strata({},[j,k,h]); p1={}; p2={}; holes=[]
for a in J:
    p1[a]=strata({j:a},[k,h]);
    for b in p1[a][2]:
        p2[a,b]=strata({j:a,k:b},[h]); holes.extend((a,b,c) for c in p2[a,b][2])
print('polynomials',P,'strata',p0,g,J,p1,p2,'holes',holes)
def pole(a,b): return p2[a,b][0] if (a,b) in p2 else p1[a][0] if a in p1 else p0
@lru_cache(None)
def diag(a,b,c): return {c+d:Q(p.subs({j:a,k:b,h:c})) for d,p in P.items()}
# Input bounds for all modes; chosen stable under both directed couplings.
o=-2
B=lambda a:-1-(a-o)
def valid(a,b): return a>=o and b>=B(a)
def compile(f,bound,J,K,H):
    hi={}
    def require(a,b,c):
        if not valid(a,b) or hi.get((a,b),-10**9)>=c: return
        hi[a,b]=c
        for l,m,s,z in couplings: require(a-l,b-m,c-pole(a,b)-s)
    for a in range(o,J+1):
        for b in range(B(a),K+1): require(a,b,H)
    for a,b,c in holes: require(a,b,c)
    lo={}; F={}
    for a,b in sorted(hi):
        p=pole(a,b); opts=[bound(a,b)+p]+[c for x,y,c in holes if (x,y)==(a,b)]
        for l,m,s,z in couplings:
            if (a-l,b-m) in lo: opts.append(lo[a-l,b-m]+s+p)
        lo[a,b]=min(opts)
        for n in range(bound(a,b),hi[a,b]-p+1): F[a,b,n]=f(a,b,n)
    def sweep(params):
        X={}; R={}
        def x(a,b,c):
            if not valid(a,b): return Q(0)
            assert (a,b) in lo
            if c<lo[a,b]: return Q(0)
            assert c<=hi[a,b]
            return X[a,b,c]
        for a,b in sorted(hi):
            p=pole(a,b)
            for c in range(lo[a,b],hi[a,b]+1):
                n=c-p
                rhs=F.get((a,b,n),0)-sum(z*x(a-l,b-m,n-s) for l,m,s,z in couplings)
                rhs-=sum(diag(a,b,i).get(n,0)*x(a,b,i) for i in range(max(lo[a,b],n-max(P)),c))
                pivot=diag(a,b,c).get(n,0)
                if (a,b,c) in holes:
                    assert not pivot; R[a,b,c]=rhs; X[a,b,c]=Q(params[holes.index((a,b,c))])
                else:
                    assert pivot; X[a,b,c]=rhs/pivot
        return X,S.Matrix([R[q] for q in holes])
    X,r=sweep([0]*len(holes)); M=S.Matrix.hstack(*(r-sweep([int(i==z) for i in range(len(holes))])[1] for z in range(len(holes))))
    assert M==S.Matrix([[0,0],[1,0]])
    Y,rem=sweep([r[1],0]); Z,_=sweep([0,1]); ker={q:Z[q]-X[q] for q in Z}
    return Y,ker,rem,M,lo,hi,F
# Independent sparse polynomial evaluation, no symbolic expansion used.
def apply(X):
    def T(A):
        B=defaultdict(Q)
        for (a,b,c),v in A.items():
            B[a,b,c]+=c*v; B[a,b,c-1]+=b*v; B[a,b,c-2]+=a*v
        return B
    Y=T(T(X))
    for (a,b,c),v in X.items():
        Y[a,b,c-4]-=v; Y[a,b,c-2]+=2*v
        Y[a,b+1,c-5]+=v; Y[a+2,b-1,c-2]+=v
    return Y
counts=Counter()
def ck(t,v):
    assert v,t; counts[t]+=1
for a in range(-3,4):
    for b in range(-3,4):
        for c in range(-6,7):
            d=diag(a,b,c); p=pole(a,b)
            ck('strata',all(n>=c-p or not v for n,v in d.items()) and (not d.get(c-p,0))==((a,b,c) in holes))
for seed in range(4):
    bound=lambda a,b:-5-a*a-b*b-seed
    f=lambda a,b,c:Q((a*11+b*7+c*3+seed)%11-5,1+c%3)
    X,K,r,M,lo,hi,F=compile(f,bound,2,1,5)
    Y,_,s,N,*_=compile(f,bound,3,2,8)
    ck('matrix and obstruction nesting',M==N and r==s)
    R=apply(X); W=apply(K); correction={(a,b,c-pole(a,b)):Q(r[i]) for i,(a,b,c) in enumerate(holes)}
    for q,v in X.items(): ck('nested',v==Y[q])
    for (a,b),l in lo.items():
        for n in range(l-pole(a,b),hi[a,b]-pole(a,b)+1):
            q=(a,b,n); ck('residual',R.get(q,0)==F.get(q,0)-correction.get(q,0)); ck('kernel',W.get(q,0)==0)
    print('seed',seed,'matrix',M.tolist(),'obstruction',list(r),'modes',len(hi),'max hi',max(hi.values()))
print(dict(counts)); print('TOTAL',sum(counts.values()))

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
def configure(ts,cs):
    global terms,couplings,P,p0,g,J,p1,p2,holes
    terms,couplings=ts,cs; P=expand(terms)
    if any(l<0 or (l==0 and m<=0) for l,m,s,z in cs): raise ValueError("nonpositive coupling")
    if any(m < -l for l,m,s,z in cs): raise ValueError("coupling leaves supported sector")
    p0,g,J=strata({},[j,k,h]); p1={}; p2={}; holes=[]
    for a in J:
        p1[a]=strata({j:a},[k,h])
        for b in p1[a][2]:
            p2[a,b]=strata({j:a,k:b},[h]); holes.extend((a,b,c) for c in p2[a,b][2])
    if any(not valid(a,b) for a,b,c in holes): raise ValueError("resonance outside supported sector")
    diag.cache_clear()
    print('strata',p0,g,J,p1,p2,'holes',holes)
def strata(sub,variables):
    for d,p in P.items():
        p=S.expand(p.subs(sub))
        if p!=0: break
    else: raise ValueError('zero diagonal')
    v,*rest=variables
    if p.free_symbols-{v}: raise ValueError('nonseparable stratum')
    roots=sorted(int(r) for r in S.polys.polytools.ground_roots(S.Poly(p,v)) if r.is_Integer)
    return -d,p,roots
def pole(a,b): return p2[a,b][0] if (a,b) in p2 else p1[a][0] if a in p1 else p0
@lru_cache(None)
def diag(a,b,c): return {c+d:Q(p.subs({j:a,k:b,h:c})) for d,p in P.items()}
# Input bounds for all modes; chosen stable under both directed couplings.
o=-2
B=lambda a:-1-(a-o)
def valid(a,b): return a>=o and b>=B(a)
def compile(f,bound,J,K,H):
    if J<o: raise ValueError("empty outer target")
    hi={}
    def require(a,b,c):
        if not valid(a,b) or ((a,b) in hi and hi[a,b]>=c): return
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
        return X,S.Matrix(len(holes),1,[R[q] for q in holes])
    X,r=sweep([0]*len(holes))
    M=S.Matrix.hstack(*(r-sweep([int(i==z) for i in range(len(holes))])[1] for z in range(len(holes)))) if holes else S.zeros(0,0)
    a,rem,basis=defect(M,r)
    Y,check=sweep(a); assert check==rem
    kernels=[]
    for v in basis:
        Z,_=sweep(v); kernels.append({q:Z[q]-X[q] for q in Z})
    return Y,kernels,rem,M,lo,hi,F

def defect(M,r):
    # Pick independent columns C and independent rows I of C.
    _,cols=M.rref(); C=M[:,list(cols)]; _,rows=C.T.rref()
    a=S.zeros(M.cols,1)
    if cols:
        vals=C[list(rows),:].inv()*r[list(rows),:]
        for i,v in zip(cols,vals): a[i]=v
    rem=r-M*a
    assert all(rem[i]==0 for i in rows)
    return a,rem,M.nullspace()
# Independent sparse polynomial evaluation, no symbolic expansion used.
def apply(X):
    def T(A):
        B=defaultdict(Q)
        for (a,b,c),v in A.items():
            B[a,b,c]+=c*v; B[a,b,c-1]+=b*v; B[a,b,c-2]+=a*v
        return B
    Y=defaultdict(Q)
    for power,s,c in terms:
        A=X
        for _ in range(power): A=T(A)
        for (a,b,h),v in A.items(): Y[a,b,h+s]+=c*v
    for l,m,s,z in couplings:
        for (a,b,h),v in X.items(): Y[a+l,b+m,h+s]+=z*v
    return Y

def product_terms(ms):
    # Rewrite product of (T-m t^-2) into left coefficients via T t^s=t^s T+s t^s.
    A={(0,0):1}
    for m in ms:
        B=defaultdict(int)
        for (p,s),c in A.items():
            B[p+1,s]+=c; B[p,s]+=s*c; B[p,s-2]-=m*c
        A={q:c for q,c in B.items() if c}
    return [(p,s,c) for (p,s),c in sorted(A.items())]

if __name__=='__main__':
    counts=Counter()
    def ck(t,v):
        assert v,t; counts[t]+=1
    cases=[([(2,0,1),(0,0,1)],[(0,1,-5,1),(2,-1,-2,1)],0),([(2,0,1),(0,-4,-1),(0,-2,2)],[(0,1,-5,1),(2,-1,-2,1)],1),
           (product_terms([0,1,2,3]),[(0,1,-5,1),(2,0,-2,1),(3,0,0,1)],2)]
    for ts,cs,expected in cases:
        configure(ts,cs)
        for seed in range(3):
            bound=lambda a,b:-10-a*a-b*b-seed
            # The isolated first obstruction is nonzero because the first defect row is zero.
            target=(*holes[0][:2],holes[0][2]-pole(*holes[0][:2])) if holes else (0,0,0)
            ck("target support",valid(*target[:2]) and target[2]>=bound(*target[:2]))
            f=lambda a,b,h: Q(int((a,b,h)==target)) if seed==0 else Q((11*a+7*b+3*h+seed)%11-5,1+h%3)
            X,K,r,M,lo,hi,F=compile(f,bound,3,1,8)
            Y,_,s,N,*_=compile(f,bound,4,2,10)
            ck('rank',M.rank()==expected); ck('nesting matrix',M==N and r==s)
            if seed==0:
                ck("target materialized",F.get(target)==1)
                ck("fixture consistency",bool(any(r))==bool(holes))
            if not holes: ck("empty matrix shapes",M.shape==(0,0) and r.shape==(0,1) and K==[])
            ck('kernel dimension',len(K)==len(holes)-M.rank())
            ck('kernel independence',S.Matrix(len(holes),len(K),[v.get(q,0) for q in holes for v in K]).rank()==len(K))
            R=apply(X); W=[apply(v) for v in K]
            correction={(a,b,c-pole(a,b)):Q(r[i]) for i,(a,b,c) in enumerate(holes)}
            for q,v in X.items(): ck('nested',v==Y[q])
            for (a,b),l in lo.items():
                for n in range(l-pole(a,b),hi[a,b]-pole(a,b)+1):
                    q=(a,b,n); ck('residual',R.get(q,0)==F.get(q,0)-correction.get(q,0))
                    for w in W: ck('kernel',w.get(q,0)==0)
            print('rank',M.rank(),'matrix',M.tolist(),'correction',list(r))
    # Regression for a finite sentinel masquerading as minus infinity.
    configure([(0,0,1)],[])
    tiny=-10**9-1
    X,K,r,M,lo,hi,F=compile(lambda a,b,h:Q(7),lambda a,b:tiny,o,B(o),tiny)
    ck('unbounded negative precision',X=={(o,B(o),tiny):Q(7)})
    try:
        configure([(0,0,1)],[(1,-2,0,1)])
    except ValueError as e:
        ck('sector escape rejected',str(e)=='coupling leaves supported sector')
    else:
        raise AssertionError('sector escape accepted')
    print(dict(counts)); print('TOTAL',sum(counts.values()))

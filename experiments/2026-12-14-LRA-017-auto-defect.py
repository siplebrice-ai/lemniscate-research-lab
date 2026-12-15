"""LRA-017b: finite factorized rank-three operators; exact, SymPy for finite matrices."""
from collections import defaultdict, Counter
from functools import lru_cache
from fractions import Fraction as Q
from math import inf
import sympy as S

class Operator:
    # factors in application order; coupling terms (outer lag, t shift, coefficient)
    def __init__(self,factors,coupling):
        self.factors=tuple(factors); self.coupling=tuple(coupling)
        assert self.factors and all(l>0 for l,s,c in coupling)
        self.holes=tuple(sorted({(j,0,2*sum(m!=j for m,c in self.factors[:i])-c)
                               for i,(j,c) in enumerate(self.factors)}))
    def pole(self,j,k):
        return sum(2 if m!=j else int(k!=0) for m,c in self.factors)
    @lru_cache(None)
    def diag(self,j,k,h):
        a={h:1}
        for m,c in self.factors:
            b=defaultdict(int)
            for n,x in a.items():
                b[n]+=(n+c)*x; b[n-1]+=k*x; b[n-2]+=(j-m)*x
            a={n:x for n,x in b.items() if x}
        return a
    def apply(self,X):
        # Separate sparse polynomial implementation, not the recurrence.
        a=dict(X)
        for m,c in self.factors:
            b=defaultdict(Q)
            for (j,k,h),x in a.items():
                b[j,k,h]+=(h+c)*x; b[j,k,h-1]+=k*x; b[j,k,h-2]+=(j-m)*x
            a={q:x for q,x in b.items() if x}
        for l,s,c in self.coupling:
            for (j,k,h),x in X.items():
                q=(j+l,k,h+s); a[q]=a.get(q,0)+c*x
        return a
    def compile(self,f,o,B,b,J,K,H):
        holes=self.holes; start=min(o,min(j for j,k,h in holes)); J=max(J,max(j for j,k,h in holes)); K=max(K,0)
        # Include ALL holes even when they lie outside the requested output window.
        hi={j:max([H]+[h for a,k,h in holes if a==j]) for j in range(start,J+1)}
        for j in range(J,start-1,-1):
            for l,s,c in self.coupling:
                if j-l>=start and c: hi[j-l]=max(hi[j-l],hi[j]-self.pole(j,0)-s)
        low={}; F={}; hs=set(holes)
        for j in range(start,J+1):
            kl=min([0]+[B(i) for i in range(o,j+1)])
            for k in range(kl,K+1):
                p=self.pole(j,k); opts=[]
                if j>=o and k>=B(j):
                    opts.append(b(j,k)+p)
                    for n in range(b(j,k),hi[j]-p+1): F[j,k,n]=Q(f(j,k,n))
                for l,s,c in self.coupling:
                    if c and (j-l,k) in low: opts.append(low[j-l,k]+s+p)
                opts += [h for a,z,h in holes if (a,z)==(j,k)]
                if opts: low[j,k]=min(opts)
        def sweep(a):
            X={}; R={}
            def x(j,k,h):
                if (j,k) not in low or h<low[j,k]: return Q(0)
                assert h<=hi[j],('uncertified solution access',j,k,h,hi[j])
                return X[j,k,h]
            for (j,k),lo in low.items():
                p=self.pole(j,k)
                for h in range(lo,hi[j]+1):
                    n=h-p
                    rhs=F.get((j,k,n),0)-sum(c*x(j-l,k,n-s) for l,s,c in self.coupling if c)
                    rhs-=sum(self.diag(j,k,i).get(n,0)*x(j,k,i) for i in range(max(lo,n),h))
                    lead=self.diag(j,k,h).get(n,0)
                    if (j,k,h) in hs:
                        assert lead==0; R[j,k,h]=rhs; X[j,k,h]=Q(a[holes.index((j,k,h))])
                    else:
                        assert lead; X[j,k,h]=rhs/lead
            return X,S.Matrix([R[q] for q in holes])
        zero=[0]*len(holes); X,r=sweep(zero)
        M=S.Matrix.hstack(*(r-sweep([int(i==z) for i in range(len(holes))])[1] for z in range(len(holes))))
        # r-Ma lies in a chosen complement of im M.  Pick coordinate columns greedily.
        cols=M.columnspace(); E=S.eye(len(holes)); section=[]
        for i in range(len(holes)):
            if S.Matrix.hstack(*(cols+section+[E[:,i]])).rank()>len(cols)+len(section): section.append(E[:,i])
        A=M.row_join(S.Matrix.hstack(*section) if section else S.zeros(len(holes),0))
        sol,params=A.gauss_jordan_solve(r); sol=sol.subs({p:0 for p in params}); a=sol[:len(holes)]
        X,rem=sweep(a); assert rem==A[:,len(holes):]*sol[len(holes):,:]
        # Homogeneous modes are obtained from the same recurrence with zero forcing
        # by subtracting the particular solution's sweep at zero parameters.
        base,_=sweep(zero); kernels=[]
        for v in M.nullspace():
            Y,_=sweep(v); kernels.append({q:Y[q]-base[q] for q in Y})
        return X,rem,M,kernels,low,hi,F

def audit():
    counts=Counter()
    def ck(k,c):
        assert c,k; counts[k]+=1
    cases=[(Operator([(0,0),(1,0),(2,0)],[(1,-2,1)]),S.Matrix([[0,0,0],[1,0,0],[0,1,0]])),
           (Operator([(0,0),(1,0),(2,0),(3,0)],[(2,-2,1),(3,0,1)]),S.Matrix([[0,0,0,0],[0,0,0,0],[1,0,0,0],[1,1,0,0]])),
           (Operator([(-1,2),(0,0),(0,-1),(2,-2)],[(1,-9,2),(2,1,-3)]),None)]
    for idx,(op,expected) in enumerate(cases):
        for j in range(-3,6):
            for k in range(-2,3):
                for h in range(-10,14):
                    p=op.pole(j,k); d=op.diag(j,k,h)
                    ck('pole and holes',all(n>=h-p for n in d) and ((d.get(h-p,0)==0)==((j,k,h) in op.holes)))
        for seed in range(3):
            o=-2; B=lambda j:-1-j*j%3; b=lambda j,k:-8-j*j-k*k-seed
            f=lambda j,k,h:Q((j*17+k*11+h*7+seed)%13-6,1+(h%5))
            X,r,M,ker,low,hi,F=op.compile(f,o,B,b,4,2,8)
            Y,s,N,_,_,_,_=op.compile(f,o,B,b,5,3,11)
            ck('matrix nesting',M==N and r==s)
            if expected is not None: ck('target matrix',M==expected)
            ck('kernel count',len(ker)==len(op.holes)-M.rank())
            R=op.apply(X); KR=[op.apply(K) for K in ker]
            corrections={(j,k,h-op.pole(j,k)):Q(r[i]) for i,(j,k,h) in enumerate(op.holes)}
            for q,val in X.items(): ck('nested',val==Y[q])
            for (j,k),lo in low.items():
                p=op.pole(j,k)
                for n in range(min(lo-p,b(j,k) if j>=o and k>=B(j) else lo-p),hi[j]-p+1):
                    q=(j,k,n); ck('residual',R.get(q,0)==F.get(q,0)-corrections.get(q,0))
                    for K in KR: ck('kernel residual',K.get(q,0)==0)
            print('case',idx,'seed',seed,'holes',op.holes,'rank',M.rank(),'correction',list(r),'matrix',M.tolist())
    print(dict(counts)); print('TOTAL',sum(counts.values()))
if __name__=='__main__': audit()

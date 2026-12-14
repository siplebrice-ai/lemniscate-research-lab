"""General finite Laurent-polynomial rank-two differential solver.
Requires SymPy. Exact coefficients. Forcing may have separately bounded infinite
inner series. Output windows inclusive; internally extended by certificates.
"""
from collections import defaultdict
from dataclasses import dataclass
import sympy as S
from random import Random
J,H=S.symbols('J H')
Q=S.Rational

def clean(d): return {k:S.expand(v) for k,v in d.items() if S.expand(v)!=0}
def add(d,k,v): d[k]=d.get(k,0)+v

def roots(p,z):
    p=S.Poly(p,z,domain=S.QQ)
    if p.is_zero: raise ValueError('zero indicial polynomial')
    return sorted(int(x) for x in p.ground_roots() if x.q==1)

def horner(p,z):
    cs=S.Poly(p,z,domain=S.QQ).all_coeffs()
    def ev(x):
        v=0
        for c in cs: v=v*x+c
        return v
    return ev

@dataclass
class Forcing:
    outer: int
    bound: object # bound(j) valid inner lower bound for every j >= outer
    coeff: object # exact rational coefficient function (j,h)

def finite_forcing(f):
    f=clean(f); bounds={}
    for j,h in f: bounds[j]=min(h,bounds.get(j,h))
    return Forcing(min(bounds,default=0),lambda j:bounds.get(j,0),lambda j,h:f.get((j,h),0))

class Solver:
    def __init__(self,a,q):
        # a[(i,j,h)] = coefficient of u^j t^h D^i; q[h] = t^h coeff
        a=clean({k:Q(v) for k,v in a.items()}); q=clean({k:Q(v) for k,v in q.items()})
        if not a or not q or min(q)>-2 or min(i for i,j,h in a)<0:
            raise ValueError('need nonzero finite operator, nonnegative differential powers and q pole >=2')
        self.a=a; self.q=q; self.m=min(j for i,j,h in a); self.n=max(i for i,j,h in a)
        powers=[{0:S.Integer(1)}]
        for _ in range(self.n):
            nxt={}
            for d,p in powers[-1].items():
                add(nxt,d-1,(H+d)*p)
                for h,c in q.items(): add(nxt,d+h,J*c*p)
            powers.append(clean(nxt))
        A=defaultdict(dict)
        for (i,j,h),c in a.items():
            for d,p in powers[i].items(): add(A[j-self.m],h+d,c*p)
        self.A={s:clean(v) for s,v in A.items() if clean(v)}
        delta=min(self.A[0]); generic=self.A[0][delta]
        assert H not in generic.free_symbols
        self.outer_roots=roots(generic,J)
        self.cache={}
    def action(self,s,j):
        k=(s,j)
        if k not in self.cache:
            p=clean({d:v.subs(J,j) for d,v in self.A.get(s,{}).items()})
            self.cache[k]=p,{d:horner(v,H) for d,v in p.items()}
        return self.cache[k]
    def solve(self,f,U,T):
        # solve after dividing operator and forcing by u^m
        U=max([U]+self.outer_roots)
        B=min([f.outer-self.m]+self.outer_roots)
        if U<B: U=B
        js=range(B,U+1); diag={}; holes=[]; lo={}; hi={}
        for j in js:
            p,ev=self.action(0,j); delta=min(p); rr=roots(p[delta],H)
            diag[j]=(delta,rr,ev); holes.extend((j,h) for h in rr)
            b=[f.bound(j+self.m)] if j+self.m>=f.outer else []
            for s in self.A:
                if s>0 and j-s>=B:
                    c,_=self.action(s,j-s)
                    if c: b.append(lo[j-s]+min(c))
            lo[j]=min(([min(b)-delta] if b else [])+rr+[0]) # deliberately loose
            hi[j]=max([T]+rr)
        for j in reversed(js):
            delta,rr,ev=diag[j]
            for s in self.A:
                if s>0 and j-s>=B:
                    c,_=self.action(s,j-s)
                    if c: hi[j-s]=max(hi[j-s],hi[j]+delta-min(c))
        keys={k:i for i,k in enumerate(holes)}; d=len(holes)
        def run(force,free):
            x={}; defects=[S.Integer(0)]*d
            for j in js:
                delta,rr,ev=diag[j]
                for h in range(lo[j],hi[j]+1):
                    k=h+delta; y=force(j,k)
                    for shift,fun in ev.items():
                        if shift>delta: y-=fun(k-shift)*x.get((j,k-shift),0)
                    for s in self.A:
                        if s>0 and j-s>=B:
                            _,acts=self.action(s,j-s)
                            for shift,fun in acts.items(): y-=fun(k-shift)*x.get((j-s,k-shift),0)
                    if h in rr:
                        defects[keys[j,h]]=y; v=free[keys[j,h]]
                    else: v=y/ev[delta](h)
                    if v: x[j,h]=v
            return x,S.Matrix(d,1,defects)
        z=[S.Integer(0)]*d
        force=lambda j,h: Q(f.coeff(j+self.m,h)) if j+self.m>=f.outer and h>=f.bound(j+self.m) else S.Integer(0)
        _,b=run(force,z)
        zero=lambda j,h:S.Integer(0)
        unit=lambda i:[S.Integer(k==i) for k in range(d)]
        M=S.Matrix.hstack(*(run(zero,unit(i))[1] for i in range(d))) if d else S.zeros(0,0)
        # Monomial force probes may have h below f.bound. The recurrence's lo includes all holes;
        # hence every such probe is in the computed window and lo propagation remains valid.
        probes=[(j,h+diag[j][0]) for j,h in holes]
        F=S.Matrix.hstack(*(run(lambda j,h,p=p:S.Integer((j,h)==p),z)[1] for p in probes)) if d else S.zeros(0,0)
        assert F.det()==1 if d else True
        P=M.row_join(F); piv=P.rref()[1]; cols=P[:,list(piv)] if d else S.zeros(0,0)
        vals=cols.inv()*(-b) if d else S.zeros(0,1)
        free=z.copy(); corrections={}
        for i,v in zip(piv,vals):
            if i<d: free[i]=v
            else: corrections[probes[i-d]]=-v # subtract correction from f
        x,err=run(lambda j,h:force(j,h)-corrections.get((j,h),0),free)
        assert err==S.zeros(d,1)
        ker=[]
        for v in M.nullspace():
            xx,ee=run(zero,list(v)); assert ee==S.zeros(d,1); ker.append(xx)
        return {'x':x,'kernel':ker,'correction':{(j+self.m,h):v for (j,h),v in corrections.items() if v},'lo':lo,'hi':hi,'delta':{j:diag[j][0] for j in js},'holes':holes,'M':M,'consistent':not any(corrections.values()),'B':B,'U':U}

def apply(a,q,x):
    # independent direct derivative then multiplication; no indicial code
    powers=[x]
    for _ in range(max(i for i,j,h in a)):
        y={}
        for (j,h),v in powers[-1].items():
            add(y,(j,h-1),h*v)
            for k,c in q.items(): add(y,(j,h+k),j*c*v)
        powers.append(clean(y))
    y={}
    for (i,j,h),c in a.items():
        for (k,l),v in powers[i].items(): add(y,(j+k,h+l),c*v)
    return clean(y)

def main():
    rng=Random(20261214); counts=defaultdict(int)
    def check(k,c): assert c,k; counts[k]+=1
    # Generic first/second order, order zero, coupled resonances, arbitrary shifts.
    cases=[]
    for lam in [-2,0,3]:
        for beta in [-1,0,2]:
            cases.append(({(2,0,0):1,(0,0,-4):-1,(0,2,-3):lam,(1,3,-2):beta},{-2:1}))
    for _ in range(24):
        n=rng.randrange(3); m=rng.randrange(-2,3); p=rng.randrange(2,4)
        a={(n,m,rng.randrange(-3,4)):rng.choice([-2,-1,1,2])}
        for __ in range(5): a[rng.randrange(n+1),m+rng.randrange(4),rng.randrange(-4,5)]=rng.choice([-2,-1,1,2])
        cases.append((a,{-p:rng.choice([-2,1,2]),-1:1,0:-1}))
    for a,q in cases:
        a=clean(a); sol=Solver(a,q)
        for _ in range(3):
            X={(rng.randrange(-3,4),rng.randrange(-4,4)):Q(rng.randrange(-3,4)) for __ in range(6)}
            f=apply(a,q,X) if _==0 else {(rng.randrange(-3,4),rng.randrange(-5,4)):Q(rng.randrange(-3,4)) for __ in range(6)}
            f=clean(f); ff=finite_forcing(f); out=sol.solve(ff,5,5)
            if _==0: check('manufactured consistent',out['consistent'])
            check('dimension bound',len(out['kernel'])<=sol.n)
            d=len(out['holes']); basis=S.Matrix(d,len(out['kernel']),lambda i,k:out['kernel'][k].get(out['holes'][i],0))
            check('kernel pivot independence',basis.rank()==len(out['kernel']))
            check('index zero',len(out['kernel'])==d-out['M'].rank())
            for x,forcing in [(out['x'],{k:f.get(k,0)-out['correction'].get(k,0) for k in f.keys()|out['correction'].keys()})]+[(v,{}) for v in out['kernel']]:
                y=apply(a,q,x)
                for j in range(out['B'],out['U']+1):
                    for h in range(out['lo'][j]+out['delta'][j],out['hi'][j]+out['delta'][j]+1):
                        check('independent exact residual',y.get((j+sol.m,h),0)==forcing.get((j+sol.m,h),0))
            bigger=sol.solve(ff,6,7)
            # same canonical free coordinates and defect projection, independent window
            check('precision-independent correction',bigger['correction']==out['correction'])
            for j in range(out['B'],out['U']+1):
                for h in range(out['lo'][j],out['hi'][j]+1):
                    if h<=5:
                        check('nested precision',bigger['x'].get((j,h),0)==out['x'].get((j,h),0))
    # infinite forcing, independently supplied nonrectangular bounds
    sol=Solver({(2,0,0):1,(0,0,-4):-1,(0,2,-3):2,(1,3,-2):1},{-2:1})
    ff=Forcing(0,lambda j:-j*j,lambda j,h:Q(1,2)**(h+j*j) if j>=0 and h>=-j*j else 0)
    for U in [2,4,6]:
        out=sol.solve(ff,U,4); y=apply(sol.a,sol.q,out['x'])
        for j in range(out['B'],out['U']+1):
            for h in range(out['lo'][j]+out['delta'][j],out['hi'][j]+out['delta'][j]+1):
                check('infinite forcing residual',y.get((j,h),0)==ff.coeff(j,h)-out['correction'].get((j,h),0))
    for a,q in [({}, {-2:1}), ({(1,0,0):1}, {-1:1}), ({(-1,0,0):1}, {-2:1})]:
        try: Solver(a,q)
        except ValueError: check('unsupported input rejection',True)
        else: raise AssertionError('unsupported input accepted')
    print(dict(counts));print('TOTAL',sum(counts.values()))
if __name__=='__main__': main()

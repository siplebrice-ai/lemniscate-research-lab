"""LRA-017b, Track C, 2026-12-14. Python 3 + SymPy.
Run beside public lra017_general_rank2.py (blob 56608b2ff9d02b0f1bb4f11f6f89ba37fe06e2a9).
Exact factorwise residual oracle independent of solver's indicial expansion.
"""
from collections import Counter
import sympy as S
from lra017_general_rank2 import Solver, Forcing, finite_forcing
Q=S.Rational
counts=Counter()
def check(k, ok):
    assert ok,k
    counts[k]+=1

def add(d,k,v): d[k]=d.get(k,0)+v
def clean(d): return {k:v for k,v in d.items() if v}
# T=tD, q=t^-2; factor T-k*t*q+c acts on u^j t^h as
# (h+c) u^j t^h + (j-k) u^j t^(h-1).
def factor(x,k,c):
    y={}
    for (j,h),v in x.items():
        add(y,(j,h),(h+c)*v)
        add(y,(j,h-1),(j-k)*v)
    return clean(y)
def direct(x,factors,m,couplings):
    y=x
    for k,c in factors:y=factor(y,k,c)
    y=y.copy()
    for s,d,b in couplings:
        for (j,h),v in x.items():add(y,(j+s,h+d),b*v)
    return clean({(j+m,h):v for (j,h),v in y.items()})
def expand(factors,m,couplings):
    # Left multiply by tD-k/t+c using Leibniz on inner Laurent coefficients.
    a={(0,0,0):Q(1)}
    for k,c in factors:
        b={}
        for (i,j,h),v in a.items():
            assert j==0
            add(b,(i+1,j,h+1),v)
            add(b,(i,j,h),(h+c)*v)
            add(b,(i,j,h-1),-k*v)
        a=clean(b)
    a={(i,j+m,h):v for (i,j,h),v in a.items()}
    for s,d,b in couplings:add(a,(0,m+s,d),Q(b))
    return clean(a)

def run(factors,m,couplings):
    a=expand(factors,m,couplings); q={-2:1}; sol=Solver(a,q)
    check('order',sol.n==len(factors))
    expected=[]
    for j in sorted(set(k for k,c in factors)):
        expected.extend((j,h) for h in sorted(set(-c+sum(k0!=j for k0,c0 in factors[:i]) for i,(k,c) in enumerate(factors) if k==j)))
    truth={(0,-3):Q(2,3),(1,1):Q(-2),(2,-1):Q(3),(3,2):Q(1,5),(4,-4):Q(3,7)}
    forcing=direct(truth,factors,m,couplings)
    infinite=Forcing(m,lambda j:-(j-m)**2,
        lambda j,h:Q(1,2)**(h+(j-m)**2) if j>=m and h>=-(j-m)**2 else 0)
    for name,ff in [('manufactured',finite_forcing(forcing)),('nonrectangular',infinite)]:
        o=sol.solve(ff,4,3); p=sol.solve(ff,5,5)
        check('holes',o['holes']==expected)
        check('stable compatibility matrix',o['M']==p['M'])
        check('stable correction',o['correction']==p['correction'])
        d=len(expected)
        check('nullity',len(o['kernel'])==d-o['M'].rank()<=sol.n)
        check('basis independence',S.Matrix(d,len(o['kernel']),lambda i,k:o['kernel'][k].get(expected[i],0)).rank()==len(o['kernel']))
        if name=='manufactured':check('manufactured consistency',o['consistent'])
        check('basis count nesting',len(o['kernel'])==len(p['kernel']))
        for idx,(x,y) in enumerate(zip([o['x']]+o['kernel'],[p['x']]+p['kernel'])):
            residual=direct(x,factors,m,couplings)
            for j in range(o['B'],o['U']+1):
                for h in range(o['lo'][j],o['hi'][j]+1):
                    k=(j+m,h+o['delta'][j])
                    wanted=0 if idx else (ff.coeff(*k) if k[0]>=ff.outer and k[1]>=ff.bound(k[0]) else 0)-o['correction'].get(k,0)
                    check('factorwise residual',residual.get(k,0)==wanted)
                    if h<=3:check('nested coefficients',x.get((j,h),0)==y.get((j,h),0))
        print('order',sol.n,name,'holes',o['holes'],'M',o['M'].tolist(),'correction',o['correction'],'nullity',len(o['kernel']),flush=True)

if __name__=='__main__':
    run([(1,-1),(1,-1),(2,1),(3,-2)],-2,[(1,-3,1),(2,0,-1)])
    run([(1,-1),(1,-1),(2,1),(3,-2),(3,0)],-3,[(1,-2,2),(2,-1,-1)])
    print(dict(counts));print('TOTAL',sum(counts.values()))

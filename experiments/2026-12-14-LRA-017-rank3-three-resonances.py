from fractions import Fraction as Q
from functools import lru_cache
from collections import defaultdict, Counter
from random import Random

# L=(T-2t^-2)(T-t^-2)T+v t^-2, T=tD.
@lru_cache(None)
def diagonal(j,k,h):
    a={h:1}
    for m in (0,1,2):
        b=defaultdict(int)
        for n,c in a.items():
            b[n]+=n*c; b[n-1]+=k*c; b[n-2]+=(j-m)*c
        a={n:c for n,c in b.items() if c}
    return a

def pole(j,k): return 6 if j not in (0,1,2) else 5 if k else 4
HOLES=((0,0,0),(1,0,2),(2,0,4))

def apply(x):
    a=dict(x)
    for m in (0,1,2):
        b=defaultdict(Q)
        for (j,k,h),c in a.items():
            b[j,k,h]+=h*c; b[j,k,h-1]+=k*c; b[j,k,h-2]+=(j-m)*c
        a={q:c for q,c in b.items() if c}
    for (j,k,h),c in x.items(): a[j+1,k,h-2]=a.get((j+1,k,h-2),0)+c
    return a

def solve(f,outer,B,b,J,K,H,free=None):
    # All endpoints inclusive; f supplied with valid nested lower bounds.
    assert J>=2 and K>=0 and H>=4
    start=min(outer,0); lo={}; lows={}; F={}
    for j in range(start,J+1):
        lo[j]=min([0]+[B(i) for i in range(outer,j+1)])
        for k in range(lo[j],K+1):
            p=pole(j,k); options=[]
            if j>=outer and k>=B(j):
                options.append(b(j,k)+p)
                for n in range(b(j,k),H-p+1): F[j,k,n]=Q(f(j,k,n))
            if (j-1,k) in lows: options.append(lows[j-1,k]+p-2)
            if (j,k,2*j) in HOLES: options.append(2*j)
            if options: lows[j,k]=min(options)
    def run(a):
        @lru_cache(None)
        def x(j,k,h):
            if (j,k) not in lows or h<lows[j,k]: return Q(0)
            assert j<=J and k<=K and h<=H
            p=pole(j,k); n=h-p
            if (j,k,h) in HOLES: return Q(a[j])
            lead=diagonal(j,k,h).get(n,0); assert lead
            return remainder(j,k,h)/lead
        def remainder(j,k,h):
            p=pole(j,k); n=h-p
            assert n<=H-p
            return F.get((j,k,n),0)-x(j-1,k,n+2)-sum(diagonal(j,k,i).get(n,0)*x(j,k,i) for i in range(max(lows.get((j,k),h),n),h))
        return x, lambda j: remainder(j,0,2*j)
    if free is None:
        x,r=run((0,0,0)); c0=r(0); a0=r(1)
        x,r=run((a0,0,0)); a1=r(2)
        free=(a0,a1,0)
    else: c0=run(free)[1](0)
    x,r=run(free)
    assert r(1)==r(2)==0
    X={(j,k,h):x(j,k,h) for (j,k),l in lows.items() for h in range(l,H+1)}
    return X,c0,free,lows

def main():
    counts=Counter(); rng=Random(3217)
    for j in range(-4,7):
        for k in range(-4,5):
            for h in range(-8,9):
                p=pole(j,k); d=diagonal(j,k,h)
                assert all(n>=h-p for n in d)
                assert (d.get(h-p,0)==0)==((j,k,h) in HOLES)
                counts['leading']+=1
    z=lambda j,k,h:0
    # Defect matrix from raw diagonal modes: manufacture first two columns by
    # driving only their free hole, with later compatibility enforced by solver.
    # For raw columns the first nonzero coupling is 1; verify via factor application.
    assert apply({(0,0,0):Q(1)})[1,0,-2]==1
    assert apply({(1,0,2):Q(1)})[2,0,0]==1
    counts['coupling']+=2
    ker,_,_,_=solve(z,0,lambda j:0,lambda j,k:0,5,3,12,(0,0,1))
    for trial in range(8):
        outer=-2; B=lambda j:-j*j-1; b=lambda j,k:-j*j-k*k-3
        seed=rng.randrange(10000)
        def f(j,k,h): return Q(((j*17+k*11+h*7+seed)%13)-6,1+((h-b(j,k))%5))
        X,c,a,lo=solve(f,outer,B,b,4,2,8)
        Y,c2,a2,_=solve(f,outer,B,b,5,3,12)
        assert (c,a)==(c2,a2); counts['defect']+=1
        R=apply(X); KR=apply(ker)
        for (j,k),l in lo.items():
            p=pole(j,k)
            for n in range(min(l-p,b(j,k) if j>=outer and k>=B(j) else l-p),8-p+1):
                expected=f(j,k,n) if j>=outer and k>=B(j) and n>=b(j,k) else 0
                if (j,k,n)==(0,0,-4): expected-=c
                assert R.get((j,k,n),0)==expected,(j,k,n,R.get((j,k,n),0),expected)
                counts['residual']+=1
                assert KR.get((j,k,n),0)==0; counts['kernel']+=1
            for h in range(l,9):
                assert X[j,k,h]==Y.get((j,k,h),0); counts['nested']+=1
        print('trial',trial,'defect',c,'free',a)
    for rhs,expected in [({(0,0,-4):Q(7)},(7,0,0)),
                         ({(1,0,-2):Q(3),(2,0,0):Q(5)},(0,3,5))]:
        X,c,a,_=solve(lambda j,k,h:rhs.get((j,k,h),0),0,lambda j:0,lambda j,k:-4,3,1,8)
        assert (c,a[0],a[1])==expected; counts['targeted']+=1
        R=apply(X)
        for j in range(4):
            for k in range(2):
                for n in range(-4,9-pole(j,k)):
                    assert R.get((j,k,n),0)==rhs.get((j,k,n),0)-(c if (j,k,n)==(0,0,-4) else 0)
                    counts['targeted_residual']+=1
    print(dict(counts), 'total',sum(counts.values()))
if __name__=='__main__': main()

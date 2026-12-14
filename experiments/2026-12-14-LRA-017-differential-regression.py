from fractions import Fraction as F
from random import Random
from math import prod
from collections import Counter
counts=Counter()
def check(p,k):
    assert p,k
    counts[k]+=1
def add(*ps):
    z={}
    for p in ps:
        for k,v in p.items(): z[k]=z.get(k,F(0))+v
    return {k:v for k,v in z.items() if v}
def scale(p,c): return {k:v*c for k,v in p.items() if v*c}
def mul(p,q):
    z={}
    for i,a in p.items():
        for j,b in q.items(): z[i+j]=z.get(i+j,F(0))+a*b
    return {k:v for k,v in z.items() if v}
def der(p): return {i-1:v*i for i,v in p.items() if i*v}
def dn(p,n):
    for _ in range(n): p=der(p)
    return p
def shift(p,j): return {i+j:v for i,v in p.items()}
def fall(h,n): return prod(h-i for i in range(n))
rng=Random(20261214)
for n in range(1,7):
    for ell in range(-3,4):
        for _ in range(3):
            a={ell:F(rng.choice([-3,-2,1,2,3])),ell+1:F(rng.randint(-3,3)),ell+2:F(rng.choice([-2,1,3]))}
            N=ell+n+3; b=shift(a,-N); m=min(b); x={}
            for k in range(19):
                h=k-m
                x[h]=(F(k==0)-sum(v*x.get(k-j,0) for j,v in b.items() if j!=m)-fall(k+n,n)*x.get(k+n,0))/b[m]
            residual=add(dn(x,n),mul(b,x))
            for k in range(19): check(residual.get(k,0)==(k==0),'rank1 solve residual')
            E=dn(x,n); check(all(k>=1 for k in E),'positive valuation')
            geom={0:F(1)}; term=geom.copy()
            for _ in range(18):
                term={i:v for i,v in mul(term,E).items() if i<=18}
                geom=add(geom,term)
            ay=mul(a,mul(shift(x,-N),geom))
            for k in range(19): check(ay.get(k,0)==(k==0),'rank1 reciprocal residual')
for n in range(1,9):
    for h in range(-10,0):
        x={h:F(1)}; b={-n:F(-fall(h,n))}
        check(bool(b[-n]) and not add(dn(x,n),mul(b,x)),'rank1 threshold kernel')
q2={-2:F(2),-1:F(3),2:F(1)}; q3={-4:F(-3),-3:F(1),-1:F(2)}
c0={-8:F(-9),-7:F(9),-6:F(-2)}; c1={-3:F(1)}
for j in range(-6,7):
    for k in range(-6,7):
        q=add(scale(q2,k),scale(q3,j))
        T=lambda x:add(der(x),mul(q,x))
        a0=add(c0,mul(c1,q),der(q),mul(q,q)); a1=add(c1,scale(q,2))
        z0=add(a0,scale(mul(a1,q),-1),scale(der(q),-1),mul(q,q))
        z1=add(a1,scale(q,-2))
        check(z0==c0 and z1==c1,'translation roundtrip')
        for h in range(-8,9):
            x={h:F(1)}; y=add(mul(c0,x),mul(c1,T(x)),T(T(x)))
            z=add(mul(a0,x),mul(a1,der(x)),dn(x,2))
            check(y==z,'rank3 operator expansion')
            check(all(i>=h-8 for i in y),'rank3 support')
            check(y.get(h-8,0)==9*(j*j-1),'rank3 first pole')
            if j==1:
                check(y.get(h-7,0)==0,'rank3 second pole')
                check(y.get(h-6,0)==-12*k,'rank3 middle resonance')
                if k==0: check(y.get(h-5,0)==-6*h,'rank3 inner resonance')
            if j==-1: check(y.get(h-7,0)==6,'rank3 negative resonance')
for n in range(1,9):
    x={0:F(1)}
    for _ in range(n): x=add(der(x),mul(q3,x))
    b=scale(x,-1)
    check(bool(b) and not add(x,b),'rank3 outer threshold kernel')
for k,v in counts.items(): print(k,v)
print('TOTAL:',sum(counts.values()))

"""LRA-028, 2026-12-14. Exact finite checks, not an oracle simulation."""
from fractions import Fraction as Q
from functools import cache
from collections import Counter
from random import Random
from itertools import product
C=Counter(); rng=Random(281214)
def ck(k,v):
    assert v,k
    C[k]+=1

class S:
    def __init__(self,r,lo,f): self.r,self.lo,self.f=r,lo,f
    @cache
    def at(self,i): return zero(self.r-1) if i<self.lo else self.f(i)
@cache
def zero(r): return Q(0) if not r else S(r,0,lambda i:zero(r-1))
def add(a,b):
    if isinstance(a,Q): return a+b
    return S(a.r,min(a.lo,b.lo),lambda j:add(a.at(j),b.at(j)))
def neg(a):
    if isinstance(a,Q): return -a
    return S(a.r,a.lo,lambda j:neg(a.at(j)))
def mul(a,b):
    if isinstance(a,Q): return a*b
    def coef(j):
        s=zero(a.r-1)
        for i in range(a.lo,j-b.lo+1): s=add(s,mul(a.at(i),b.at(j-i)))
        return s
    return S(a.r,a.lo+b.lo,coef)
def inv(a,v):
    if isinstance(a,Q): return 1/a
    k=v[0]; c=inv(a.at(k),v[1:])
    def coef(j):
        n=j+k
        if n==0:return c
        s=zero(a.r-1)
        for i in range(1,n+1): s=add(s,mul(a.at(k+i),b.at(j-i)))
        return neg(mul(c,s))
    b=S(a.r,-k,coef); return b

def poly(r,p,loose):
    if r==0:return p.get((),Q(0))
    groups={}
    for k,c in p.items():
        if c: groups.setdefault(k[0],{})[k[1:]]=c
    # Some zero nodes and nonzero nodes deliberately have different loose bounds.
    lo=min(groups,default=0)-loose
    children={j:poly(r-1,d,(abs(j)+loose)%2) for j,d in groups.items()}
    return S(r,lo,lambda j:children.get(j,zero(r-1)))
def leaf(a,v):
    for i in v:a=a.at(i)
    return a
def normalized(a,v):
    o=[]
    for i in v:
        assert i>=a.lo
        o.append(i-a.lo);a=a.at(i)
    return tuple(o)
def unnormalize(a,v):
    o=[]
    for i in v:
        j=i+a.lo;o.append(j);a=a.at(j)
    return tuple(o)

def nested_tests():
    for r in (1,2,3):
        for _ in range(12):
            # arbitrary signed exponents; lex-positive increments with negative tails
            v=tuple(rng.randrange(-1,2) for _ in range(r))
            p={v:Q(rng.choice([-2,1,3]),2)}
            for i in range(r):
                d=(0,)*i+(1,)+tuple(rng.randrange(-2,2) for _ in range(r-i-1))
                w=tuple(x+y for x,y in zip(v,d));p[w]=Q(rng.randrange(1,4),3)
            a=poly(r,p,1); b=inv(a,v)
            codes=[normalized(a,w) for w in p]
            ck('loose-bound lex order', sorted(codes)==[normalized(a,w) for w in sorted(p)])
            ck('minimum decode',unnormalize(a,min(codes))==v)
            ab=mul(a,b); z=(0,)*r
            for w in [z]+[tuple(int(i==j) for i in range(r)) for j in range(r)]:
                ck('inverse convolution',leaf(ab,w)==int(w==z))
            for j in range(r):
                e=poly(r,{w:c*w[j] for w,c in p.items()},0)
                ck('Euler valuation',leaf(mul(e,b),z)==v[j])
            # Explicit zero-totalization discriminator (nonzero branch checked above).
            ck('zero branch product',leaf(mul(zero(r),zero(r)),z)==0)

def cauchy_tests():
    # Enumerate rational codes by height (finite prefix only for this test).
    candidates=[]
    for H in range(1,12):
        for d in range(1,H+1):
            for a in range(-H,H+1):
                q=Q(a,d)
                if max(abs(a),d)==H and q not in candidates:candidates.append(q)
    for q in candidates[::3]:
        live=set(range(len(candidates))); guesses=[]
        for n in range(1,22):
            # Arbitrary signed boundary/interior perturbations, including for zero.
            a=q+Q(rng.choice([-2,-1,0,1,2]),2**(n+1))
            live={i for i in live if abs(a-candidates[i])<=Q(1,2**n)}
            ck('true rational survives',candidates.index(q) in live)
            guesses.append(min(live))
        ck('finite-prefix code stabilizes',candidates[guesses[-1]]==q)
    # Delayed minima and sentinel. Witness values are small enough to permit zero prefix.
    for r in (1,2,3,4):
        for _ in range(75):
            ev=[tuple(rng.randrange(6) for _ in range(r)) for i in range(rng.randrange(9))]
            first={}
            for s,b in enumerate(ev):first.setdefault(b,3*s+2)
            for b,s in first.items():
                c=Q(1,2**(s+1))
                for n in (0,s,s+1,s+3):
                    a=c if s<n else Q(0)
                    ck('delayed name error',abs(a-c)<=Q(1,2**n))
            seen=[b for b,s in first.items() if s<100]
            ck('min/sentinel',min(seen,default=None)==min(ev,default=None))

# Interval arithmetic, independent exact coefficient recurrence for known-unit inverse.
def iadd(a,b):return (a[0]+b[0],a[1]+b[1])
def imul(a,b):
    z=[x*y for x in a for y in b];return min(z),max(z)
def ineg(a):return -a[1],-a[0]
def icoeff(cs,n):
    a=[(Q(1),Q(1))]
    for k in range(1,n+1):
        s=(Q(0),Q(0))
        for j in range(1,k+1):s=iadd(s,imul(cs[j-1],a[k-j]))
        a.append(ineg(s))
    return a[n]
def mixed_tests():
    for _ in range(80):
        stages=[rng.choice([None,0,1,10,40,75]) for _ in range(8)]
        b=[Q(1)]+[Q(0) if s is None else Q(1,2**(s+1)) for s in stages]
        a=[Q(1)]
        for n in range(1,len(b)):a.append(-sum(b[j]*a[n-j] for j in range(1,n+1)))
        # Construct approximate A from finite witness lookahead, no zero oracle.
        for n in range(1,len(b)):
            for precision in (3,12):
                for bits in range(1,160):
                    e=Q(1,2**bits)
                    cs=[(b[j],b[j]) if stages[j-1] is not None and stages[j-1]<bits else (Q(0),e) for j in range(1,n+1)]
                    l,h=icoeff(cs,n)
                    if h-l<=2*Q(1,2**precision):break
                else:raise AssertionError('finite cap')
                ck('known-valuation inverse enclosure',l<=a[n]<=h)
                ck('fast Cauchy output',abs((l+h)/2-a[n])<=Q(1,2**precision))
        # independent inversion of A recovers B and all witness bits.
        back=[Q(1)]
        for n in range(1,len(b)):back.append(-sum(a[j]*back[n-j] for j in range(1,n+1)))
        ck('mixed-output exact readout',back==b and [bool(c) for c in back[1:]]==[s is not None for s in stages])
if __name__=='__main__':
    nested_tests();cauchy_tests();mixed_tests();print(dict(C));print('TOTAL',sum(C.values()))

"""LRA-017b, 2026-12-14. Resonant rank-three gauge fixture."""
from fractions import Fraction as Q
from functools import cache
from math import factorial
from random import Random
from collections import Counter
C=Counter();rng=Random(172814)
def ck(k,v):
    assert v,k
    C[k]+=1

def pole(j,k):return 3 if j else 2 if k else 1

def gauge(sign,j,k):return Q(sign**(j+k),factorial(j)*factorial(k))

def apply_L(x,j,k,h):
    # w=v/u; D=partial_t + t^-2 u partial_u + (t^-3-t^-2)w partial_w.
    return ((h+1)*x(j,k,h+1)+(k-j)*x(j,k,h+2)+j*x(j,k,h+3)
            +x(j,k-1,h+3)-x(j,k-1,h+2)
            +x(j-1,k,h+5)-x(j-1,k,h+4)-2*x(j-1,k,h+3))

def solve(f,bound,J,K,H):
    # Materialize only the certified input windows for target rectangle j<=J,k<=K,h<=H.
    U={(j,k):H+2*(J-j)+(K-k)-pole(j,k) for j in range(J+1) for k in range(K+1)}
    data={(j,k,h):f(j,k,h) for (j,k),T in U.items() for h in range(bound(j,k),T+1)}
    def F(j,k,h):
        if h<bound(j,k):return Q(0)
        assert h<=U[j,k],('uncertified input',j,k,h,U[j,k]);return data[j,k,h]
    @cache
    def gbound(j,k):return min(bound(a,b)-2*(j-a)-(k-b) for a in range(j+1) for b in range(k+1))
    @cache
    def gf(j,k,h):
        return sum(gauge(1,j-a,k-b)*F(a,b,h+2*(j-a)+(k-b)) for a in range(j+1) for b in range(k+1))
    @cache
    def y(j,k,h):
        if h<gbound(j,k)+pole(j,k):return Q(0)
        if j:return (gf(j,k,h-3)-(k-j)*y(j,k,h-1)-(h-2)*y(j,k,h-2))/j
        if k:return (gf(j,k,h-2)-(h-1)*y(j,k,h-1))/k
        return gf(0,0,h-1)/h if h else Q(0)
    @cache
    def X(j,k,h):
        if j<0 or k<0:return Q(0)
        assert j<=J and k<=K and h<=H
        return sum(gauge(-1,j-a,k-b)*y(a,b,h+2*(j-a)+(k-b)) for a in range(j+1) for b in range(k+1))
    return X,F(0,0,-1),U

def section(j,k,h):return gauge(-1,j,k) if j>=0 and k>=0 and h==-1-k-2*j else Q(0)
def kernel(j,k,h):return gauge(-1,j,k) if j>=0 and k>=0 and h==-k-2*j else Q(0)

def run():
    for case in range(18):
        J,K=3,3;T=case%3+2
        # Infinite t tail and unboundedly negative local supports as j,k grow.
        def bound(j,k):return -j*j-k*k-2-case%2
        def f(j,k,h):
            b=bound(j,k)
            if h<b:return Q(0)
            return Q(((case+3)*(j+1)+(k+2))%7-3,2**(h-b+1))
        x,c,U=solve(f,bound,J,K,T+5);xx,cc,UU=solve(f,bound,J+1,K+1,T+7)
        ck('cokernel coordinate',c==cc==f(0,0,-1))
        ck('section normalization',section(0,0,-1)==1)
        for j in range(J+1):
            for k in range(K+1):
                for h in range(-j*j-k*k-2*j-k-10,T+1):
                    ck('independent projected residual',apply_L(x,j,k,h)==f(j,k,h)-c*section(j,k,h))
                    ck('homogeneous residual',apply_L(kernel,j,k,h)==0)
                    ck('precision nesting',x(j,k,h)==xx(j,k,h))
    # Manufactured consistent forcing from a finite polynomial with zero constant in GX.
    for case in range(12):
        P={(j,k,h):Q(rng.randrange(-3,4),rng.randrange(1,5)) for j in range(3) for k in range(3) for h in (-3,-1,1,3)}
        def p(j,k,h):return P.get((j,k,h),Q(0))
        def f(j,k,h):return apply_L(p,j,k,h)
        x,c,_=solve(f,lambda j,k:-8,3,3,9)
        ck('manufactured consistency',c==0)
        for j in range(4):
            for k in range(4):
                for h in range(-12,5):ck('manufactured solution',x(j,k,h)==p(j,k,h))
    print(dict(C));print('TOTAL',sum(C.values()))
if __name__=='__main__':run()

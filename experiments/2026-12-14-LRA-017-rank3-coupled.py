"""LRA-017b exact rank-three fixture; Python 3 standard library."""
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter
from math import inf
Z=Q(0)

def poly(j,k,h):
    return (h*h,k*(2*h-1),(2*j-1)*h-2*j+k*k,k*(2*j-1),j*(j-1))
def pole(j,k): return 4 if j not in (0,1) else 3 if k else 2
def E(x,j,k,h):
    return h*x(j,k,h)+k*x(j,k,h+1)+j*x(j,k,h+2)
def L(x,j,k,h):
    def y(a,b,c): return E(x,a,b,c)
    return E(y,j,k,h)-y(j,k,h+2)+x(j-1,k,h)

def solve(f,B,b,outer,J,K,H):
    assert J>=1 and K>=0 and H>=2
    j0=min(outer,0)
    @lru_cache(None)
    def lo(j): return min([0]+[B(i) for i in range(outer,j+1)])
    def present(j,k): return j>=outer and k>=B(j)
    # Forcing windows are inclusive and local, not rectangular.
    data={(j,k,h):f(j,k,h) for j in range(outer,J+1)
          for k in range(B(j),K+1) for h in range(b(j,k),H-pole(j,k)+1)}
    def F(j,k,h):
        if not present(j,k) or h<b(j,k): return Z
        assert j<=J and k<=K and h<=H-pole(j,k),(j,k,h)
        return data[j,k,h]
    @lru_cache(None)
    def lb(j,k):
        if j<j0 or k<lo(j): return inf
        l=min(b(j,k) if present(j,k) else inf,lb(j-1,k))+pole(j,k)
        if j in (0,1) and k==0: l=min(l,2*j)
        return l
    def run(a=Z,z=Z):
        @lru_cache(None)
        def x(j,k,h):
            if h<lb(j,k): return Z
            assert j<=J and k<=K and h<=H
            p=pole(j,k); c=poly(j,k,h)[p]
            if c==0:
                assert k==0 and j in (0,1) and h==2*j
                return a if j==0 else z
            return defect(j,k,h)/c
        def defect(j,k,h):
            p=pole(j,k); out=h-p
            return F(j,k,out)-x(j-1,k,out)-sum((poly(j,k,out+i)[i]*x(j,k,out+i) for i in range(p)),Z)
        return x,defect
    x0,g0=run(); c0=g0(0,0,0); c1=g0(1,0,2)
    x,g=run(c1,Z)
    assert g(0,0,0)==c0 and g(1,0,2)==0
    return x,c0,c1,lo,lb,j0

def audit():
    counts=Counter()
    def ck(name,cond):
        assert cond,name
        counts[name]+=1
    # Kernel from a manufactured independent diagonal recurrence, j>=1,k=0.
    # Set the second resonance x(1,0,2)=1; first free coordinate forced zero.
    @lru_cache(None)
    def ker(j,k,h):
        if j<1 or k!=0 or h<2+2*(j-1): return Z
        if (j,h)==(1,2): return Q(1)
        p=pole(j,k); o=h-p
        return (-ker(j-1,k,o)-sum((poly(j,k,o+i)[i]*ker(j,k,o+i) for i in range(p)),Z))/poly(j,k,h)[p]
    # independent monomial factor expansion, including generic/exceptional shifts
    for j in range(-3,5):
      for k in range(-3,4):
       for h in range(-5,6):
        m=lambda a,b,c:Q((a,b,c)==(j,k,h))
        for i in range(5): ck('factor expansion',L(m,j,k,h-i)==poly(j,k,h)[i])
        ck('coupling',L(m,j+1,k,h)==1)
    results=[]
    def check(name,f,B,b,outer,expected=None,truth=None):
        J,K,T=3,2,4
        x,c,a,lo,lb,j0=solve(f,B,b,outer,J,K,T+4)
        y,d,aa,_,_,_=solve(f,B,b,outer,J+1,K+1,T+7)
        ck('defect nesting',(c,a)==(d,aa))
        if expected is not None: ck('specified defect',c==expected)
        for j in range(j0,J+1):
          for k in range(lo(j),K+1):
            lower=min(b(j,k) if j>=outer and k>=B(j) else inf,lb(j,k)-pole(j,k),lb(j-1,k),0)
            for h in range(lower,T+1):
                ck('independent residual',L(x,j,k,h)==f(j,k,h)-c*((j,k,h)==(0,0,-2)))
                ck('kernel residual',L(ker,j,k,h)==0)
                ck('nested solution',x(j,k,h)==y(j,k,h))
                if truth is not None: ck('manufactured solution',x(j,k,h)==truth(j,k,h))
        ck('normalization',x(1,0,2)==0)
        results.append((name,str(c),str(a)))
    for n in range(4):
        B=lambda j:-j*j-2
        b=lambda j,k:-j*j-k*k-4-n%2
        def f(j,k,h):
            if j<-2 or k<B(j) or h<b(j,k): return Z
            return Q((3*j+5*k+n+h)%9-4,2**(h-b(j,k)+1))
        check('infinite '+str(n),f,B,b,-2)
    check('first obstruction',lambda j,k,h:Q((j,k,h)==(0,0,-2)),lambda j:0,lambda j,k:-2,0,Q(1))
    check('second hole absorbed',lambda j,k,h:Q((j,k,h)==(1,0,0)),lambda j:0,lambda j,k:0,0,Q(0))
    p=lambda j,k,h:Q({(-1,0,-3):2,(0,0,0):3,(1,0,2):5,(2,-2,-1):7}.get((j,k,h),0))
    truth=lambda j,k,h:p(j,k,h)-5*ker(j,k,h)
    check('manufactured coupled negative',lambda j,k,h:L(p,j,k,h),lambda j:-2,lambda j,k:-8,-1,Q(0),truth)
    ck('kernel free coordinate',ker(1,0,2)==1)
    print(dict(counts)); print('TOTAL',sum(counts.values())); print(results)
if __name__=='__main__': audit()

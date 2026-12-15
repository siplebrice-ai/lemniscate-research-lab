"""LRA-017b-CAN, 2026-12-15. Rank/degree-promised scalar section.
Research prototype, not a replacement for supplied-K solver. Rational limits
(not merely rational approximants) needed for automatic extensional window.
Declared window must contain all integer roots; exact d and h supplied.
No runtime guarantee. Standard-library implementation; SymPy audit only.
"""
from fractions import Fraction as F
from itertools import count
from math import isqrt
from functools import lru_cache, wraps
from contextvars import ContextVar

_scale=ContextVar("dyadic_scale",default=1)
def scale():return _scale.get()
def scoped(fn):
    @wraps(fn)
    def wrapped(*args,**kwargs):
        token=_scale.set(scale())
        try:return fn(*args,**kwargs)
        finally:_scale.reset(token)
    return wrapped

class Uncertain(Exception): pass

class I:
    # Fixed-scale outward dyadic interval. Objects are used only at their scale.
    def __init__(self,x=0,y=None):
        x,y=F(x),F(x if y is None else y)
        self.a=(x.numerator*scale())//x.denominator
        self.b=-((-y.numerator*scale())//y.denominator)
    @classmethod
    def endpoints(cls,a,b):
        v=object.__new__(cls);v.a=a;v.b=b;return v
    def __add__(x,y):
        if not isinstance(y,I): y=I(y)
        return I.endpoints(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x): return I.endpoints(-x.b,-x.a)
    def __sub__(x,y): return x+-y
    def __mul__(x,y):
        if not isinstance(y,I): y=I(y)
        v=[a*b for a in (x.a,x.b) for b in (y.a,y.b)]
        return I.endpoints(min(v)//scale(),-((-max(v))//scale()))
    __rmul__=__mul__
    def maglow(x): return max(0,x.a,-x.b)
    def __truediv__(x,y):
        if not isinstance(y,I): y=I(y)
        if not y.maglow(): raise Uncertain()
        pairs=[(a*scale(),b) for a in (x.a,x.b) for b in (y.a,y.b)]
        return I.endpoints(min(a//b for a,b in pairs),max(-((-a)//b) for a,b in pairs))
    def __abs__(x):return I.endpoints(x.maglow(),max(abs(x.a),abs(x.b)))
    def bounds(x):return F(x.a,scale()),F(x.b,scale())

def ball(q,p):
    q=F(q);e=F(1,2**p);return I(q-e,q+e)
def tr(A):return list(map(list,zip(*A)))
def mm(A,B):return [[sum((x*y for x,y in zip(row,col)),I()) for col in tr(B)] for row in A]
def ev(a,z):
    v=I()
    for c in reversed(a):v=v*z+c
    return v

def witness(A,r):
    B=[row[:] for row in A];rs=list(range(len(B)));cs=list(range(len(B[0])))
    for k in range(r):
        i,j=max(((i,j) for i in range(k,len(rs)) for j in range(k,len(cs))),key=lambda ij:B[ij[0]][ij[1]].maglow())
        if not B[i][j].maglow():raise Uncertain()
        B[k],B[i]=B[i],B[k];rs[k],rs[i]=rs[i],rs[k]
        for row in B:row[k],row[j]=row[j],row[k]
        cs[k],cs[j]=cs[j],cs[k]
        for i in range(k+1,len(rs)):
            q=B[i][k]/B[k][k]
            for j in range(k+1,len(cs)):B[i][j]=B[i][j]-q*B[k][j]
            B[i][k]=I()
    return rs[:r],cs[:r]

def solve(A,B):
    n=len(A);k=len(B[0]);U=[row[:]+rhs[:] for row,rhs in zip(A,B)]
    for j in range(n):
        i=max(range(j,n),key=lambda i:U[i][j].maglow())
        if not U[i][j].maglow():raise Uncertain()
        U[j],U[i]=U[i],U[j]
        pivot=U[j][j]
        U[j][j:]=[x/pivot for x in U[j][j:]];U[j][j]=I(1)
        for i in range(n):
            if i==j:continue
            q=U[i][j]
            for l in range(j+1,n+k):U[i][l]=U[i][l]-q*U[j][l]
            U[i][j]=I()
    return [row[n:] for row in U]

def mp(A,r):
    if not r:return [[I() for _ in A] for _ in A[0]]
    rs,cs=witness(A,r)
    C=[[row[j] for j in cs] for row in A]
    D=solve([[A[i][j] for j in cs] for i in rs],[A[i] for i in rs])
    Ct,Dt=tr(C),tr(D)
    return mm(Dt,solve(mm(D,Dt),solve(mm(Ct,C),Ct)))

class CanonicalSection:
    def __init__(self,N,d,h,a,b=None):
        assert 0<=h<=d<=N
        self.N,self.d,self.h=N,d,h;self.a=lru_cache(None)(a)
        self.b=self.window() if b is None else b
        assert self.b>=0 and 2*self.b+1>=h
        self.r=2*self.b+1-h;self.cache={};self.maxp=0
    @scoped
    def window(self):
        if self.d==0:return 0
        # R=1+max |a_i/a_d| rational; choose b=floor(R+1/sqrt(2))+1.
        # The irrational boundary cannot equal R+1/sqrt(2).
        for p in count(8,8):
            _scale.set(2**p)
            coeff=[ball(self.a(0,j,p),p) for j in range(self.d+1)]
            try:ratios=[abs(x/coeff[-1]) for x in coeff[:-1]]
            except Uncertain:continue
            R=I(1)+I.endpoints(max(x.a for x in ratios),max(x.b for x in ratios))
            s=isqrt(scale()**2//2)
            Z=R+I.endpoints(s,s+1)
            if Z.a//scale()==Z.b//scale():return Z.a//scale()+1
    def entry(self,i,j,p):
        return ev([ball(self.a(i-j,k,p),p) for k in range(self.N+1)],j) if i>=j else I()
    def central(self,p):
        if p not in self.cache:
            ns=range(-self.b,self.b+1)
            self.cache[p]=mp([[self.entry(i,j,p) for j in ns] for i in ns],self.r)
        return self.cache[p]
    @scoped
    def apply(self,ell,g,n,bits,kind='S'):
        assert kind in ('S','Q','R')
        b=self.b;lo=min(ell,-b)
        if n<lo:return F(0),F(0)
        for p in count(max(16,8*((bits+7)//8)),16):
            _scale.set(2**p);self.maxp=max(self.maxp,p)
            @lru_cache(None)
            def A(i,j):return self.entry(i,j,p)
            @lru_cache(None)
            def raw(j):return ball(g(j,p),p) if j>=ell else I()
            def T(x,j):return sum((A(j,k)*x(k) for k in range(lo,j+1)),I())
            def f(j):return T(raw,j) if kind=='R' else raw(j)
            x={}
            def value(j):return x.get(j,I())
            def step(j):x[j]=(f(j)-sum((A(j,k)*value(k) for k in range(lo,j)),I()))/A(j,j)
            try:
                for j in range(lo,min(n,-b-1)+1):step(j)
                if n>=-b:
                    rhs=[[f(i)-sum((A(i,j)*value(j) for j in range(lo,-b)),I())] for i in range(-b,b+1)]
                    x.update(zip(range(-b,b+1),(row[0] for row in mm(self.central(p),rhs))))
                    for j in range(b+1,n+1):step(j)
                ans=value(n) if kind=='S' else raw(n)-T(value,n) if kind=='Q' else raw(n)-value(n)
                l,u=ans.bounds()
                if u-l<=F(2,2**bits):return l,u
            except Uncertain:pass
    def name(self,ell,g,kind='S'):
        def coefficient(n,p):
            a,b=self.apply(ell,g,n,p,kind);return (a+b)/2
        return min(ell,-self.b),lru_cache(None)(coefficient)

# Minimal standalone audit (no third-party packages).
def audit_fragment():
    tests=0
    def check(ok):
        nonlocal tests
        assert ok
        tests+=1
    for p in (10,50,100):
        den=2**p;u=isqrt(den*den//2)
        for x,b in ((F(2)-F(u,den),4),(F(2)-F(u+1,den),3)):
            a=lambda l,j:F(x) if (l,j)==(0,0) else F(1) if (l,j)==(0,1) else F(0)
            for s in (-1,1):
                sec=CanonicalSection(1,1,0,lambda l,j,q:a(l,j)+s*F(1,2**q))
                check(sec.b==b)
    # E-t with window 1, forcing t: exact x[0]=-1/2, x[n]=1/(2*n!) for n>=1.
    a=lambda l,j:F(1) if (l,j)==(0,1) else F(-1) if (l,j)==(1,0) else F(0)
    for s in (-1,1):
        sec=CanonicalSection(1,1,1,lambda l,j,p:a(l,j)+s*F(1,2**p),1)
        g=lambda n,p:F(n==1)-s*F(1,2**p)
        for n,v in ((-1,F(0)),(0,F(-1,2)),(1,F(1,2)),(2,F(1,4))):
            lo,hi=sec.apply(1,g,n,8,'S');check(lo<=v<=hi);check(hi-lo<=F(2,256))
        # T has image precisely the Laurent forcings whose transformed central residual vanishes.
        # For g=1, Q=(-t**(-1)+1)/2; R(g)=exp(t)/2 for window 1.
        g=lambda n,p:F(n==0)-s*F(1,2**p)
        for inner,outer in (('Q','S'),('Q','Q'),('R','R')):
            ell,name=sec.name(0,g,inner)
            for n in (-1,0,1,2):
                if inner=='Q' and outer=='S':v=F(0)
                elif inner=='Q':v={-1:F(-1,2),0:F(1,2),1:F(0),2:F(0)}[n]
                else:v={-1:F(0),0:F(1,2),1:F(1,2),2:F(1,4)}[n]
                lo,hi=sec.apply(ell,name,n,8,outer);check(lo<=v<=hi);check(hi-lo<=F(2,256))
    print('PASS',tests)
if __name__=='__main__':audit_fragment()

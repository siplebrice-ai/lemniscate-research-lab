"""LRA-017b, 2026-12-15: scalar Cauchy-name generalized inverse.
Research prototype; independent finite regression of the extracted core, not a
complete arbitrary-system solver or an originality claim. Dependency:
foundations/2026-12-15-LRA-032c-root-window-compiler-v0.3.md, global splitting.

Inputs: N bounds differential order; T=sum a_i(t) E^i, E=t*d/dt,
a_i in Q[[t]], nonzero indicial P. Supply EXACT K=nullity(T)+N-deg(P).
a(lag,i,bits) and g(n,bits) return rational approximants within 2**(-bits);
ell is a valid integer lower support bound for g. Valid promises required.
Section.name returns a lower bound and coefficient Cauchy name, for S,
Q=1-TS or R=1-ST. Section.apply returns a containing rational interval.
No exact zero or root oracle used; K is supplied, not inferred. Unbounded
search can fail to terminate for invalid promises; no runtime guarantee.
This core was extracted and independently tested; not the entire original
test artifact. See companion audit for reproducibility and prior art.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import count

class Uncertain(Exception): pass
class I:
    def __init__(self,a=0,b=None): self.a=F(a); self.b=F(a if b is None else b)
    def __add__(x,y):
        if not isinstance(y,I): y=I(y)
        return I(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x): return I(-x.b,-x.a)
    def __sub__(x,y): return x+-y
    def __mul__(x,y):
        if not isinstance(y,I): y=I(y)
        v=[x.a*y.a,x.a*y.b,x.b*y.a,x.b*y.b];return I(min(v),max(v))
    __rmul__=__mul__
    def sign(x): return 1 if x.a>0 else -1 if x.b<0 else 0
    def __truediv__(x,y):
        if not y.sign(): raise Uncertain
        return x*I(1/y.b,1/y.a)
    def contains(x,y): return x.a<=y<=x.b

def ball(q,bits):
    e=F(1,2**bits);return I(q-e,q+e)
def ev(a,z):
    v=0
    for c in reversed(a): v=v*z+c
    return v
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def norm1(a): return abs(a[0])+abs(a[1])
def norminf(a): return max(abs(a[0]),abs(a[1]))
def point(R,k,t):
    z=(R*(1-t*t)/(1+t*t),2*R*t/(1+t*t))
    for _ in range(k): z=(-z[1],z[0])
    return z
def taylor(a,z):
    b=[(F(0),F(0))]
    for c in reversed(a):
        new=[mul(z,b[0])]+[add(mul(z,b[i]),b[i-1]) for i in range(1,len(b))]+[b[-1]]
        new[0]=add(new[0],(c,F(0)));b=new
    return b[:-1]
def winding(v):
    w=0
    for a,b in zip(v,v[1:]+v[:1]):
        cross=a[0]*b[1]-a[1]*b[0]
        if a[1]<=0<b[1] and cross>0: w+=1
        if b[1]<=0<a[1] and cross<0: w-=1
    return w
def certify(name,N,R,bits,depth):
    a=name(bits); assert len(a)==N+1
    eps=F(1,2**bits)*sum(R**i for i in range(N+1))
    vertices=[]; margins=[]
    def visit(k,l,r,d):
        b=taylor(a,point(R,k,l)); delta=2*R*(r-l)
        variation=sum(norm1(b[i])*delta**i for i in range(1,len(b)))
        margin=norminf(b[0])-variation-eps
        if margin>0:
            vertices.append(b[0]); margins.append(margin);return True
        if d==0:return False
        mid=(l+r)/2
        return visit(k,l,mid,d-1) and visit(k,mid,r,d-1)
    for k in range(4):
        if not visit(k,F(0),F(1),depth):return None
    return winding(vertices),len(vertices),min(margins)
def minor(A):
    B=[row[:] for row in A]; rows=list(range(len(B))); cols=rows[:]; k=0
    while k<len(B):
        pos=next(((i,j) for i in range(k,len(B)) for j in range(k,len(B)) if B[i][j].sign()),None)
        if pos is None: break
        i,j=pos; B[k],B[i]=B[i],B[k]; rows[k],rows[i]=rows[i],rows[k]
        for row in B: row[k],row[j]=row[j],row[k]
        cols[k],cols[j]=cols[j],cols[k]
        for i in range(k+1,len(B)):
            q=B[i][k]/B[k][k]
            for j in range(k+1,len(B)): B[i][j]=B[i][j]-q*B[k][j]
            B[i][k]=I()
        k+=1
    return rows[:k],cols[:k]
def solve(A,g):
    B=[r[:]+[v] for r,v in zip(A,g)];n=len(B)
    for k in range(n):
        for i in range(k+1,n):
            q=B[i][k]/B[k][k]
            for j in range(k+1,n+1): B[i][j]=B[i][j]-q*B[k][j]
    x=[I() for _ in B]
    for k in reversed(range(n)):
        x[k]=(B[k][-1]-sum((B[k][j]*x[j] for j in range(k+1,n)),I()))/B[k][k]
    return x
class Section:
    def __init__(self,N,K,a):
        assert 0<=K<=N
        self.N=N;self.K=K;self.a=lru_cache(None)(a);self.roots={};self.trace=[]
        self.b,self.rows,self.cols,self.r,self.bits=self.search()
    def p(self,lag,z,bits):
        return ev([ball(self.a(lag,j,bits),bits) for j in range(self.N+1)],z)
    def entry(self,i,j,bits): return self.p(i-j,j,bits) if i>=j else I()
    def search(self):
        known={}
        for stage in count():
            for b in range(stage+1):
                effort=stage-b; bits=4+2*effort; depth=2+effort
                if b not in known:
                    cert=certify(lambda p:[self.a(0,j,p) for j in range(self.N+1)],self.N,F(2*b+1,2),bits,depth)
                    if cert is None: continue
                    known[b]=cert
                r=known[b][0]; m=2*b+1; needed=m+self.N-r-self.K
                if not 0<=needed<=m: continue
                indices=list(range(-b,b+1)); A=[[self.entry(i,j,bits) for j in indices] for i in indices]
                rows,cols=minor(A); self.trace.append((b,bits,r,len(rows),needed))
                if len(rows)==needed:
                    return b,[indices[i] for i in rows],[indices[j] for j in cols],r,bits
    def isroot(self,n):
        assert abs(n)>self.b
        if n not in self.roots:
            for bits in count(4):
                if self.p(0,n,bits).sign(): self.roots[n]=False;break
                if self.p(0,F(n)-F(1,4),bits).sign()*self.p(0,F(n)+F(1,4),bits).sign()==-1:
                    self.roots[n]=True;break
        return self.roots[n]
    def apply(self,ell,g,n,bits,kind='S'):
        if kind not in ('S','Q','R'): raise ValueError(kind)
        lo=min(ell,-self.b)
        if n<lo: return I()
        g=lru_cache(None)(g)
        for p in count(max(bits, self.bits)):
            def raw(j): return ball(g(j,p),p) if j>=ell else I()
            def T(x,j): return sum((self.entry(j,k,p)*x(k) for k in range(lo,j+1)),I())
            def f(j): return T(raw,j) if kind=='R' else raw(j)
            x={}
            def value(j): return x.get(j,I())
            def previous(j): return sum((self.entry(j,k,p)*value(k) for k in range(lo,j)),I())
            def step(j): x[j]=I() if self.isroot(j) else (f(j)-previous(j))/self.p(0,j,p)
            try:
                for j in range(lo,min(n,-self.b-1)+1): step(j)
                if n>=-self.b:
                    A=[[self.entry(i,j,p) for j in self.cols] for i in self.rows]
                    rhs=[f(i)-sum((self.entry(i,j,p)*value(j) for j in range(lo,-self.b)),I()) for i in self.rows]
                    x.update(zip(self.cols,solve(A,rhs)))
                    for j in range(self.b+1,n+1): step(j)
                ans=value(n) if kind=='S' else raw(n)-T(value,n) if kind=='Q' else raw(n)-value(n)
                if ans.b-ans.a<=F(2,2**bits): return ans
            except Uncertain: pass
    def name(self,ell,g,kind):
        def f(n,bits):
            v=self.apply(ell,g,n,bits,kind);return (v.a+v.b)/2
        return min(ell,-self.b),lru_cache(None)(f)

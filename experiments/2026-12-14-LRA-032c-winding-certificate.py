"""LRA-032c: exact rational winding certificates for a Cauchy-named polynomial.
Reference extraction, not the full solver or worker audit suite.
Assumes valid names: abs(a_i(bits)-P_i)<=2**(-bits), R>0, N>=0.
None means no certificate at supplied limits, not a root-on-circle decision.
Classical argument principle. See ../verification/2026-12-14-LRA-032c-root-window-independent-audit.md.
"""
from fractions import Fraction as Q
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def norm1(a): return abs(a[0])+abs(a[1])
def norminf(a): return max(abs(a[0]),abs(a[1]))
def point(R,k,t):
    z=(R*(1-t*t)/(1+t*t),2*R*t/(1+t*t))
    for _ in range(k): z=(-z[1],z[0])
    return z
def taylor(a,z):
    b=[(Q(0),Q(0))]
    for c in reversed(a):
        new=[mul(z,b[0])]+[add(mul(z,b[i]),b[i-1]) for i in range(1,len(b))]+[b[-1]]
        new[0]=add(new[0],(c,Q(0)));b=new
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
    eps=Q(1,2**bits)*sum(R**i for i in range(N+1))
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
        if not visit(k,Q(0),Q(1),depth):return None
    return winding(vertices),len(vertices),min(margins)

from random import Random
def conv(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def test():
    rng=Random(260214)
    ok=reject=arcs=0
    fixtures=[([Q(9,4),Q(0),Q(1)],[Q(9,4),Q(9,4)]),([Q(1)],[]),([Q(0),Q(0),Q(1)],[Q(0),Q(0)]),([Q(-100),Q(1)],[Q(10000)])]
    for _ in range(20):
        p=[Q(1)]; rs=[]
        for _ in range(rng.randint(1,4)):
            x=Q(rng.randint(-4,4),2)
            if rng.randrange(2):
                y=Q(rng.randint(1,4),2); p=conv(p,[x*x+y*y,-2*x,Q(1)]); rs += [x*x+y*y]*2
            else:
                p=conv(p,[-x,Q(1)]);rs.append(x*x)
        fixtures.append((p,rs))
    for p,rs in fixtures:
        p=p+[Q(0)]*(max(8,len(p))-len(p));N=len(p)-1
        def name(bits):
            D=2**bits
            return [Q((x*D).__floor__()+((i+bits)%2),D) for i,x in enumerate(p)]
        for R in (Q(1,2),Q(3,2),Q(7,2)):
            r=None
            for bits,depth in ((12,8),(24,12),(48,16)):
                r=certify(name,N,R,bits,depth)
                if r is not None:break
            if R*R in rs:
                assert r is None,(p,R,r);reject+=1
            else:
                assert r is not None and r[0]==sum(x<R*R for x in rs),(p,R,r,rs);ok+=1;arcs+=r[1]
    print(dict(fixtures=len(fixtures),certified=ok,through_root_rejected=reject,arcs=arcs))
if __name__=='__main__':test()

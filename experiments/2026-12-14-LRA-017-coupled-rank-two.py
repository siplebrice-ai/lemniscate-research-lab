# LRA-017: compact coupled rank-two Laurent coefficient-window solver.
# Exact rational lambda and beta. Geometry of windows: H_j=T+U-j.
# Compact research fixture, not the worker's full 3,003-group test suite.
# Run without -O. See companion note for precision and scope.
from fractions import Fraction as Q
from collections import defaultdict
# f is a nested name with outer_lower, lower(j), coefficient(j,h).
class Zero:
    outer_lower=0
    def lower(self,j): return 0
    def coefficient(self,j,h): return Q(0)
def provisional(f,lam,beta,J,U,T,free=(0,0)):
    assert J<=min(-1,f.outer_lower) and U>=1 and T>=1
    x={}; defects={}; rows={}
    for j in range(J,U+1):
        top=T+U-j
        ex=j in (-1,1); s=3 if ex else 4
        y={h:Q(f.coefficient(j,h)) for h in range(f.lower(j),top-s+1)} if j>=f.outer_lower else {}
        def add(h,v): y[h]=y.get(h,Q(0))+v
        for h,v in rows.get(j-2,{}).items(): add(h-3,-lam*v)
        for h,v in rows.get(j-3,{}).items():
            add(h-3,-beta*h*v); add(h-4,-beta*(j-3)*v)
        y={h:v for h,v in y.items() if v and h<=top-s}
        lo=min([h+s for h in y]+([1] if ex else [top+1]))
        row={}
        def get(h): return row.get(h,Q(0))
        for h in range(lo,top+1):
            if ex and h==1:
                defects[j]=y.get(-2,Q(0)); v=Q(free[(j+1)//2])
            elif ex:
                v=(y.get(h-3,0)-(h-1)*(h-2)*get(h-1))/Q(2*j*(h-1))
            else:
                v=(y.get(h-4,0)-2*j*(h-2)*get(h-1)-(h-2)*(h-3)*get(h-2))/Q(j*j-1)
            if v: row[h]=v
        rows[j]=row
        x.update({(j,h):v for h,v in row.items()})
    return x,(defects[-1],defects[1])
def solve(f,lam,beta,U=8,T=10):
    J=min(-1,f.outer_lower)
    x,c=provisional(f,lam,beta,J,U,T)
    km,dm=provisional(Zero(),lam,beta,J,U,T,(1,0))
    kp,dp=provisional(Zero(),lam,beta,J,U,T,(0,1))
    assert dm==(0,-lam) and dp==(0,0)
    S=[{(-1,-2):Q(1)}]
    if lam:
        for k,v in km.items(): x[k]=x.get(k,Q(0))+v*c[1]/Q(lam)
        return {k:v for k,v in x.items() if v},(c[0],),[kp],S
    return x,c,[km,kp],S+[{(1,-2):Q(1)}]
# independent residual operator for any finite sparse window
def apply(x,lam,beta):
    def D(p):
        z=defaultdict(Q)
        for (j,h),v in p.items(): z[j,h-1]+=h*v; z[j,h-2]+=j*v
        return z
    z=D(D(x))
    for (j,h),v in x.items():
        z[j,h-4]-=v; z[j+2,h-3]+=lam*v
    for (j,h),v in D(x).items(): z[j+3,h-2]+=beta*v
    return {k:v for k,v in z.items() if v}
class Infinite(Zero):
    outer_lower=-3
    def lower(self,j): return -j*j-5
    def coefficient(self,j,h):
        return Q(1,2**(h+j*j)) if j>=0 and h>=-j*j else Q(j==-1 and h==-2)
if __name__=='__main__':
    f=Infinite(); U,T=9,7
    for lam in [-3,0,4]:
        for beta in [-2,0,3]:
            x,c,K,S=solve(f,lam,beta,U,T)
            y=apply(x,lam,beta)
            for j in range(-3,U+1):
                cap=T+U-j-4
                lo=min([f.lower(j)]+[h for k,h in y if k==j])
                for h in range(lo,cap+1):
                    defect=sum(a*s.get((j,h),0) for a,s in zip(c,S))
                    assert f.coefficient(j,h)-y.get((j,h),0)==defect
            assert c[0]==1
    print("infinite forcing residual checks passed")

"""LRA-017b: independent positive-mode rank-three recurrence reproduction.
2026-12-14. Python standard library. Exact rational arithmetic.
Operator D+u*t^-5+v*u^-1*t^-6, D=dt+t^-2*u*du+t^-3*v*dv.
Forcing f[j,k,h]=2^(-h-j*j-k*k) if j>=1, k>=-j*j, h>=-j*j-k*k.
The diagonal j is nonzero on this subspace. No claim for resonant j=0.
The recurrence solves coefficientwise; backward precision propagation
ensures all predecessor windows are available. The separate sparse
forward operator checks residuals and overlapping windows. This is
bounded computational corroboration, not a general rank-three solver.
"""
from fractions import Fraction as F
from collections import defaultdict

def solve(J,K,T):
    x={}; lo={}; hi={}; L={}
    for j in range(1,J+1):
        L[j]=min(-j*j,L[j-1]-1) if j>1 else -1
        for k in range(L[j],K+J-j+1):
            bounds=[0]
            if k>=-j*j: bounds.append(3-j*j-k*k)
            if (j,k-1) in lo: bounds.append(lo[j,k-1]-2)
            if (j-1,k+1) in lo: bounds.append(lo[j-1,k+1]-3)
            lo[j,k]=min(bounds);hi[j,k]=T
    for j,k in reversed(list(lo)):
        for dj,dk,offset in [(0,-1,2),(-1,1,3)]:
            p=j+dj,k+dk
            if p in hi: hi[p]=max(hi[p],hi[j,k]+offset)
    def f(j,k,h):
        return F(1,2)**(h+j*j+k*k) if j>=1 and k>=-j*j and h>=-j*j-k*k else F(0)
    for j,k in lo:
        for h in range(lo[j,k],hi[j,k]+1):
            x[j,k,h]=(f(j,k,h-3)-k*x.get((j,k,h-1),0)-(h-2)*x.get((j,k,h-2),0)-x.get((j,k-1,h+2),0)-x.get((j-1,k+1,h+3),0))/j
    y=defaultdict(F)
    for (j,k,h),z in x.items():
        for idx,coef in [((j,k,h-1),h),((j,k,h-2),k),((j,k,h-3),j),((j,k+1,h-5),1),((j+1,k-1,h-6),1)]:
            y[idx]+=coef*z
    count=0
    for j,k in lo:
        for h in range(lo[j,k]-3,hi[j,k]-2):
            assert y[j,k,h]==f(j,k,h),(j,k,h)
            count+=1
    return x,lo,count

if __name__=="__main__":
    A,L,a=solve(3,2,2); B,_,b=solve(4,3,4)
    c=0
    for (j,k),l in L.items():
        for h in range(l,3):
            assert A[j,k,h]==B[j,k,h]
            c+=1
    print({'residual':a+b,'nesting':c,'total':a+b+c})

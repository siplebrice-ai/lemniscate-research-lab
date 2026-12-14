from lra017_general_rank2 import Solver,Forcing,finite_forcing,clean,add
from collections import Counter
import sympy as S
Q=S.Rational
# B73 factorized order-3 fixture; normal-order via Leibniz rule, verify by direct factor application.
q={-2:1,-1:2}
def E(x,k,c):
    y={}
    for (j,h),v in x.items():
        add(y,(j,h),v*(h+2*(j-k)+c));add(y,(j,h-1),v*(j-k))
    return clean(y)
def direct(x):
    y=E(E(E(x,2,-3),1,2),1,2)
    for (j,h),v in x.items():add(y,(j+1,h+2),v);add(y,(j+1,h-8),v)
    return clean({(j-3,h):v for (j,h),v in y.items()})
def left_factor(a,k,c):
    y={}
    for (i,j,h),v in a.items():
        assert j==0
        add(y,(i+1,j,h+1),v);add(y,(i,j,h),(h-2*k+c)*v);add(y,(i,j,h-1),-k*v)
    return clean(y)
a={(0,0,0):S.Integer(1)}
for k,c in [(2,-3),(1,2),(1,2)]:a=left_factor(a,k,c)
a={(i,j-3,h):v for (i,j,h),v in a.items()};a[0,-2,2]=1;a[0,-2,-8]=1
sol=Solver(a,q); checks=Counter()
def check(k,c):assert c,k;checks[k]+=1
f=Forcing(-3,lambda j:-(j+3)**2,lambda j,h:Q(1,2)**(h+(j+3)**2) if j>=-3 and h>=-(j+3)**2 else 0)
truth={(0,-5):Q(3,7),(1,-1):Q(2),(2,3):Q(-3),(3,-9):Q(1,5)}
for ff in [f,finite_forcing(direct(truth))]:
    o=sol.solve(ff,5,8);p=sol.solve(ff,7,12)
    check('holes',o['holes']==[(1,-1),(2,3)])
    check('matrix',o['M']==S.Matrix([[0,0],[-2229121,0]]))
    check('dimension',len(o['kernel'])==1)
    check('correction nesting',o['correction']==p['correction'])
    for xx,yy,forcing in [(o['x'],p['x'],lambda j,h:ff.coeff(j,h)-o['correction'].get((j,h),0)),(o['kernel'][0],p['kernel'][0],lambda j,h:0)]:
        actual=direct(xx)
        for j in range(o['B'],o['U']+1):
            for h in range(o['lo'][j],o['hi'][j]+1):
                k=h+o['delta'][j]
                check('direct residual',actual.get((j-3,k),0)==forcing(j-3,k))
                if h<=8:check('nested coefficients',xx.get((j,h),0)==yy.get((j,h),0))
    if ff is f:check('correction',o['correction']=={(-2,-2):Q(427,16)})
    else:check('manufactured consistent',o['consistent'])
print(dict(checks));print('total',sum(checks.values()))

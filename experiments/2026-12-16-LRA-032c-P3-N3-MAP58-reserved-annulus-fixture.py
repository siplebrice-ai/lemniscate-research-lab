from fractions import Fraction as Q
from itertools import permutations
P=[Q(-1,2),Q(9,4),Q(-3),Q(1),Q(0)]
N=4
checks=0
def check(x):
    global checks
    assert x
    checks+=1
def coeff(p,phase):
    return [a+(-1)**(i+p+phase)*Q(1,2**p) for i,a in enumerate(P)]
def val(a,z):
    w=(Q(0),Q(0))
    for c in reversed(a):
        x,y=w; u,v=z
        w=(x*u-y*v+c,x*v+y*u)
    return w
def certificate(a,p,R,k):
    eps=Q(1,2**p)
    e=eps*sum((2*R)**i for i in range(N+1))
    M=sum(i*(abs(a[i])+eps)*(2*R)**(i-1) for i in range(1,N+1))
    threshold=2*e+M*2*R/k
    corners=[(-R,-R),(R,-R),(R,R),(-R,R)]
    w=[]
    for (x,y),(u,v) in zip(corners,corners[1:]+corners[:1]):
        for j in range(k):
            a0,b0=val(a,(x+(u-x)*Q(j,k),y+(v-y)*Q(j,k)))
            if a0*a0+b0*b0<=threshold**2: return None
            w.append((2*a0-b0,a0+2*b0))
    count=0
    for (x,y),(u,v) in zip(w,w[1:]+w[:1]):
        det=x*v-u*y
        if y<=0<v and det>0: count+=1
        if v<=0<y and det<0: count-=1
    return count
def nonzero(a,p,j):
    return abs(val(a,(Q(j),Q(0)))[0])>Q(1,2**p)*sum(abs(j)**i for i in range(N+1))
for phase in range(2):
    for p in [0,2,1,5,3,9,6,18,12,24]:
        a=coeff(p,phase)
        check(all(abs(x-y)<=Q(1,2**p) for x,y in zip(a,P)))
        for j in range(-5,6):
            if nonzero(a,p,j): check(j!=2)
        check(not nonzero(a,p,2))
        check(certificate(a,p,Q(1,2),16) is None)
    for R,expected in [(Q(3,2),2),(Q(5,2),3),(Q(7,2),3)]:
        a=coeff(24,phase)
        for k in [64,128,256,512,1024,2048,4096]:
            result=certificate(a,24,R,k)
            if result is not None: break
        check(result==expected)
        print(phase,R,result,k)
for radii in [(1,2,3),(1,3),(2,3),(3,)]:
    prior=-1; cprev=0; states=[((),())]
    for m in radii:
        c=2+int(m>=2); v=c-cprev
        new=set(range(-m,m+1))-set(range(-prior,prior+1)) if prior>=0 else set(range(-m,m+1))
        false=sorted(new-{2})
        next_states=[]
        for order in permutations(false):
            unknown=set(new)
            for j in order:
                if len(unknown)<=v: break
                unknown.remove(j)
            check(len(unknown)<=v)
            check(2 not in new or 2 in unknown)
            seq=sorted(unknown) if prior<0 else sorted((j for j in unknown if j< -prior),reverse=True)+sorted(j for j in unknown if j>prior)
            for hist,live in states:
                h=list(hist); l=list(live)
                for j in seq:
                    check(not h or j<min(h) or j>max(h))
                    h.append(j); l.append(j)
                check(len(h)<=c)
                l=[j for j in l if j==2]
                next_states.append((tuple(h),tuple(l)))
        states=next_states; prior=m; cprev=c
    for h,l in states:
        check(l==(2,)); check(len(h)<=3)
print(f'PASS {checks} exact assertions')

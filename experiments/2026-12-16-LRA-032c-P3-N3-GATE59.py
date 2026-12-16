from fractions import Fraction as Q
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
# The count and pointwise routines above are MAP58's unchanged arithmetic.
# A finite integration driver; no infinite scheduler or stabilization claim.
def run(phase, windows):
    history=[]; live={}; prior=-1; cprev=0
    def square(m):
        for k in (64,128,256,512,1024,2048,4096):
            c=certificate(coeff(24,phase),24,Q(2*m+1,2),k)
            if c is not None: return c,k
        raise AssertionError("fixture budget exhausted")
    def exclude(unknown,j,p):
        if nonzero(coeff(p,phase),p,j): unknown.discard(j)
    def drain():
        for label,j in list(live.items()):
            if nonzero(coeff(24,phase),24,j): del live[label]
    check(certificate(coeff(24,phase),24,Q(1,2),64) is None)
    print("phase",phase,"windows",windows,"boundary rejected")
    for m in windows:
        c,k=square(m) # actual certificate output; no factorization count injected
        v=c-cprev
        check(0<=v<=N)
        unknown=set(range(-m,m+1))-{j for j in range(-prior,prior+1)} if prior>=0 else set(range(-m,m+1))
        if prior<0:
            # j=1 is genuinely inconclusive at precision zero in both names.
            for j in ([0] if m==2 else []): exclude(unknown,j,24)
            before=unknown.copy(); exclude(unknown,1,0)
            check(unknown==before and len(unknown)>v)
            print("blocked",m,"capacity",v,"unknown",sorted(unknown),"p=0")
            exclude(unknown,1,24)
        elif v==0:
            # Explicitly delay the last probe of the zero-increment annulus.
            exclude(unknown,-m,24)
            check(len(unknown)==1 and len(unknown)>v)
            print("blocked",m,"capacity",v,"unknown",sorted(unknown),"withheld probe")
            exclude(unknown,m,24)
        else:
            exclude(unknown,-m,24)
        check(len(unknown)<=v)
        seq=sorted(unknown) if prior<0 else sorted((j for j in unknown if j< -prior),reverse=True)+sorted(j for j in unknown if j>prior)
        check(set(seq)==unknown and len(seq)==len(unknown))
        for j in seq:
            check(not history or j<min(history) or j>max(history))
            history.append(j); live[len(history)]=j
        check(len(history)<=c<=N)
        drain()
        print("commit",m,"count",c,"mesh",k,"increment",v,"insert",seq,"live",sorted(live.items()))
        prior=m; cprev=c
        # External oracle assertions only, after the gate has committed.
        check(c==2+int(m>=2))
        check(all(j!=2 for j in history if j not in live.values()))
    check(cprev==3 and len(history)==3)
    check(list(live.values())==[2])
    check(history==([-1,0,2] if windows==(1,2,3) else [-2,-1,2]))
for phase in range(2):
    for windows in ((1,2,3),(2,3)):
        run(phase,windows)
print(f"PASS {checks} exact assertions")

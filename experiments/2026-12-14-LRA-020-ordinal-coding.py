from random import Random
from collections import Counter
R=Random(20261214); C=Counter()
def add_exp(a,b):
    k,n=a; l,m=b
    return (k+l,m) if l else (k,n+m)
def unshift(a,e):
    k,n=a; l,m=e
    assert e>=a
    return (l-k,m) if l>k else (0,m-n)
def pack(lam,x,y):
    assert all((k,n)<lam for k,n,c in y)
    return tuple((*add_exp(lam,(k,n)),c) for k,n,c in x)+y
def unpack(lam,z):
    return (tuple((*unshift(lam,(k,n)),c) for k,n,c in z if (k,n)>=lam),
            tuple((k,n,c) for k,n,c in z if (k,n)<lam))
def big():
    return R.choice([1,R.randrange(1,20),10**50+R.randrange(100)])
def cnf(bound):
    k,n=bound; es=set()
    for _ in range(R.randrange(7)):
        if k and R.randrange(2): es.add((R.randrange(k),big()))
        elif n: es.add((k,R.randrange(n)))
    return tuple((*e,big()) for e in sorted(es,reverse=True))
def cutoff(z): return z[0][0]+1 if z else 1
def in_bound(z,b): return not z or z[0][:2]<b
for _ in range(12000):
    lam=R.choice([(0,1),(0,7),(1,0),(2,0),(3,5),(10**30,0)])
    mu=R.choice([(0,1),(0,9),(1,0),(5,0),(2,3),(10**30,4)])
    x,y=cnf(mu),cnf(lam); z=pack(lam,x,y)
    assert unpack(lam,z)==(x,y); C['roundtrip']+=1
    assert in_bound(z,add_exp(lam,mu)); C['product bound']+=1
    xx,yy=cnf(mu),cnf(lam)
    assert ((x,y)<(xx,yy))==(z<pack(lam,xx,yy)); C['order']+=1
    d=cutoff(z)
    assert in_bound(z,(d,0)) and (d==1 or not in_bound(z,(d-1,0))); C['cutoff']+=1
    stream=[z]+[cnf((d+2,1)) for _ in range(5)]
    assert min(stream)==min(v for v in stream if in_bound(v,(d,0))); C['filter']+=1
for _ in range(4000):
    lam,mu=(1,0),R.choice([(0,1),(0,5),(1,0),(4,0)])
    xs=[cnf(mu) for _ in range(8)]; truth=min(xs)
    ys=[cnf(lam) for _ in range(5)]; emitted=[]; current=None
    for a in xs:
        if current is None or a<current:
            current=a
            if a!=truth: emitted.extend(pack(lam,a,cnf(lam)) for _ in range(R.randrange(5)))
    emitted.extend(pack(lam,truth,b) for b in ys)
    assert unpack(lam,min(emitted))==(truth,min(ys)); C['provisional branches']+=1
for a in [1,2,10,10**50]:
    assert add_exp((1,0),(0,a))==(1,a); C['order asymmetry']+=1
    assert add_exp((0,a),(1,0))==(1,0); C['order asymmetry']+=1
    assert pack((1,0),((0,a,1),),())==((1,a,1),); C['boundary']+=1
    assert unpack((0,a),((1,0,1),(0,a,1)))==(((1,0,1),(0,0,1)),()); C['boundary']+=1
print(dict(C)); print('TOTAL',sum(C.values()))

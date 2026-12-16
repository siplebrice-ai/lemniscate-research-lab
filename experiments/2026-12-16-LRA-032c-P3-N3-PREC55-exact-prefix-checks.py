from fractions import Fraction as F
from itertools import product

def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def norm(a): return sum(map(abs,a),F(0))
def dist(a,b): return norm([x-y for x,y in zip(a,b)])
def poly(N,H,D):
    a=[-D.get(1,F(0)),F(1)]
    for i,h in H.items():
        if i>1: a=mul(a,[F(1),-1/(h+D.get(i,F(0)))])
    return a+[F(0)]*(N+1-len(a))

def histories(N,L,seq=(),k=0,live=()):
    if len(seq)==L:
        if live: yield seq
        return
    yield from histories(N,L,seq+(0,),k,live)
    if k<N:
        for sign in ((1,) if k==0 else (-1,1)):
            yield from histories(N,L,seq+(sign,),k+1,live+(k+1,))
    for i in live:
        yield from histories(N,L,seq+(i+1,),k,tuple(j for j in live if j!=i))

checks=cases=0
worst=F(0)
def check(ok):
    global checks
    assert ok
    checks+=1

def run(N,seq):
    global cases,worst
    H={}; D={}; order=[]; states=[poly(N,H,D)]
    for s,e in enumerate(seq):
        if e in (-1,1):
            i=len(H)+1; H[i]=0 if i==1 else e*(N*2**(s+2)+i)
            if e==-1: order.insert(0,i)
            else: order.append(i)
        elif e: D[e-1]=F(1,2**(s+2))
        a=poly(N,H,D)
        check(len(a)==N+1)
        check(a[max(1,len(H))]!=0 and all(x==0 for x in a[max(1,len(H))+1:]))
        check(norm(a)<=F(5,3))
        check(dist(a,states[-1])<=F(5,3)*F(1,2**(s+2)))
        states.append(a)
    final=states[-1]
    check(sorted(H,key=H.get)==order)
    check(all((H[i]+D.get(i,F(0))).denominator==(1 if i not in D else 2**(seq.index(i+1)+2)) for i in H))
    live=[i for i in order if i not in D]
    b=H[live[0]]
    check((1 if b==0 else 1+(abs(b)-1)%N)==live[0])
    for p,a in enumerate(states):
        err=dist(final,a)*2**p
        check(err<=F(5,6)); worst=max(worst,err)
        check(all(x==0 for x in a[len(H)+1:]))
    cases+=1

for N in range(1,4):
    for seq in histories(N,6): run(N,seq)
# Late first insertion; empty then repopulate; negative deleted anchor;
# positive late anchor; degree padding at N=64.
for N in (3,64):
    run(N,(0,)*128+(1,2)+(0,)*17+(-1,3,1))
    run(N,(1,-1,3,1)+(0,)*64+(2,))
run(1,(0,)*256+(1,))
print('PASS',checks,'assertions;',cases,'histories')
print('maximum scaled l1 error:',worst,'< 5/6')

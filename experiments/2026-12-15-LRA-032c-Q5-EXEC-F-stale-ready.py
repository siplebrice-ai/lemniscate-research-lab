"""LRA-032c-Q5-EXEC-F: out-of-order ready jobs and obsolete snapshots."""
from collections import deque
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import prod
from pathlib import Path
from zipfile import ZipFile
import lra032c_C_Q5_exec as b

BASE='823e5c80056a96bedb29ffab41f9b6845a143be5f2cc2fee118e7e5e38d20f0d'
assert sha256(Path(b.__file__).read_bytes()).hexdigest()==BASE
N=6; HORIZON=10000; SPACING=350
roots=tuple(map(F,('1/2','97/64','-2','-2','3')))
d=len(roots)
# Independent elementary symmetric coefficient formula; no base convolution.
a=tuple((-1)**(d-j)*sum((prod(s) for s in combinations(roots,d-j)), F(0))
        for j in range(d+1))+(F(0),)*(N-d)
rs=tuple(map(F,('1/2','3/2','7/2','11/2','15/2')))
integers={int(r) for r in roots if r.denominator==1}
checks=0

def ck(ok):
    global checks
    assert ok
    checks+=1

def count(R):
    assert R not in set(map(abs,roots))
    return sum(abs(r)<R for r in roots)

def run(mode):
    queries=[]; completions=[]
    @lru_cache(None)
    def name(p):
        q=tuple(c+F((-1)**(p+i+mode if mode<2 else i)*(1+i%3),3*2**p)
                for i,c in enumerate(a))
        ck(len(q)==N+1 and all(abs(x-y)<=F(1,2**p) for x,y in zip(q,a)))
        queries.append(p)
        return q
    original=b.square
    def trace(*args):
        R=args[2]; g=original(*args); steps=0
        while True:
            try: next(g); steps+=1; yield
            except StopIteration as e:
                c,p,edges,margin=e.value
                completions.append((R,rs.index(R)*SPACING+steps,c,p,edges,margin))
                return e.value
    b.square=trace
    try: events,squares,live,hist=b.compile_prefix(name,N,rs,HORIZON,SPACING)
    finally: b.square=original
    ck(set(r for r,*_ in completions)=={F(3,2),F(11,2),F(15,2)})
    ck(all(c==count(r) and margin>0 for r,t,c,p,e,margin in completions))
    ck([r for r,*_ in completions]==[F(11,2),F(3,2),F(15,2)])
    ck([r for _,r,*_ in squares]==[F(11,2),F(15,2)])
    ck([c for _,r,c,*_ in squares]==[5,5])
    first_insert=min(t for t,op,*_ in events if op=='I')
    ck(completions[0][1]<completions[1][1]<first_insert)
    # Small square completes during the pending larger batch, not after cancellation.
    ck(all((r,t,c,p,e,m) in completions for t,r,c,p,e,m in squares))
    ck(completions[2][1]>first_insert)
    seen={}; remaining={}
    for t,op,i,x in events:
        zero=prod(F(x)-r for r in roots)==0
        ck(zero==(x in integers))
        if op=='I':
            ck(i==len(seen)+1 and x not in seen.values())
            ck(not seen or x<min(seen.values()) or x>max(seen.values()))
            seen[i]=remaining[i]=x
        else:
            ck(not zero and remaining.pop(i)==x)
    ck(seen==hist and remaining==live)
    ck(len(hist)==d and d<N)
    ck(set(live.values())==integers)
    ck(hist[b.survivor(b.serialize(events,HORIZON))]==min(integers))
    ck(all(next(v for t,op,i,v in events if op=='I' and i==j)==x for j,x in live.items()))
    # A hypothetical stale-ready consumer would compute a negative budget.
    obsolete=F(3,2); prev=F(11,2)
    stale_budget=count(obsolete)-count(prev)
    q=deque(x for x in range(-int(obsolete),int(obsolete)+1) if abs(x)>prev)
    ck(stale_budget==-4 and len(q)==0 and len(q)>stale_budget)
    print('mode',mode,'completed',[(str(r),t,c) for r,t,c,*_ in completions],
          'first_batch',first_insert,'selected',[(str(r),t,c) for t,r,c,*_ in squares],
          'events',events,'survivors',sorted(live.values()),'max_p',max(queries),flush=True)

if __name__=='__main__':
    print('base_sha256',BASE,'factors',roots,'coefficients',a)
    for mode in range(3): run(mode)
    print('PASS',checks,'assertions')

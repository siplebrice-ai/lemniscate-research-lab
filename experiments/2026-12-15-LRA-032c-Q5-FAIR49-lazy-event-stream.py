"""FAIR49: lazy non-resetting event compiler. Requires pinned Q5-EXEC base."""
from fractions import Fraction as F
from collections import deque
from itertools import count, islice
from hashlib import sha1
from pathlib import Path
import lra032c_C_Q5_exec as b

BASE='a1464623b84e0c430073189a607db284fc281a52'

def stream(name,N,spacing=128,observe=lambda *args: None):
    """Infinite iterator; observe is optional diagnostic, not an oracle.
    name(p) is a total fast-Cauchy name of N+1 real rational coefficients.
    Requires nonzero limit polynomial, with at least one integer root for
    the survivor problem. No degree, root bound or horizon required.
    """
    if N<1 or spacing<1: raise ValueError('positive N and spacing required')
    jobs={}; ready={}; previous=None; total=0; pending=None
    live={}; old=deque(); left=right=None; label=0
    radii=(F(2*k+1,2) for k in count())
    for tick in count():
        out=[]
        if tick%spacing==0:
            R=next(radii)
            assert R not in jobs and R not in ready
            jobs[R]=b.square(name,N,R)
            observe('launch',tick,R)
        # Each eligible unfinished job gets one cooperative step every tick.
        for R,g in list(jobs.items()):
            if previous is not None and R<previous+1:
                del jobs[R]; continue
            try: next(g)
            except StopIteration as stop:
                ready[R]=stop.value; del jobs[R]
                observe('ready',tick,R,*stop.value)
        # Persistent round-robin nonzero tests, independently of pending batch.
        if old:
            i,p=old.popleft(); x=live[i]
            # Throttle precision growth for true zeros, without a ceiling.
            if tick<4*p*p: old.append((i,p))
            elif b.nonzero(name,N,x,p):
                del live[i]; out.append(('D',i)); observe('delete',tick,i,x)
            else: old.append((i,p+1))
        if pending is None and ready:
            R=min(ready); c,p,edges,margin=ready.pop(R)
            assert previous is None or R>=previous+1
            assert total<=c<=N and margin>0
            # Lazy enumeration of a finite annulus; no blocking search.
            q=deque((x,0) for x in range(-int(R),int(R)+1)
                    if previous is None or abs(x)>previous)
            pending=(R,c,c-total,q)
        if pending is not None:
            R,c,budget,q=pending
            if len(q)>budget:
                x,p=q.popleft()
                if not b.nonzero(name,N,x,p): q.append((x,p+1))
            if len(q)<=budget:
                xs=[x for x,p in q]
                xs=sorted(xs) if previous is None else sorted((x for x in xs if x<0),reverse=True)+sorted(x for x in xs if x>=0)
                for x in xs:
                    side='L' if left is not None and x<left else 'R'
                    assert left is None or x<left or x>right
                    left=x if left is None else min(left,x)
                    right=x if right is None else max(right,x)
                    label+=1; live[label]=x; old.append((label,0))
                    out.append(('I',label,side)); observe('insert',tick,label,x)
                previous,total,pending=R,c,None
                for S in list(ready):
                    if S<previous+1: del ready[S]
                observe('commit',tick,R,c)
        # Every finite batch drains before the next internal tick, and before
        # any of its labels can be deleted. Old labels may be deleted first.
        yield from out or [('blank',)]


def main():
    data=Path(b.__file__).read_bytes()
    assert sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==BASE
    fixtures=[('duplicate-reset',[-1,1],1,[(1,0)],0,2500),
              ('blocked-boundary',b.multiply([F(-1,2),1],[-1,1]),2,[(F(1,2),0),(1,0)],0,4000),
              ('temporary-empty',[-5,1,-5,1],3,[(0,1),(0,-1),(5,0)],0,8000),
              ('far-delayed',[0,1,F(1,33)],3,[(0,0),(-33,0)],12,14000)]
    checks=0
    def ck(test):
        nonlocal checks
        assert test; checks+=1
    for tag,a,N,roots,delay,horizon in fixtures:
        for bias in (-1,0,1):
            trace=[]; name=b.fixture_name(a,N,bias,delay)
            output=list(islice(stream(name,N,observe=lambda *x:trace.append(x)),horizon))
            cut=next(i+1 for i,v in enumerate(output) if v[0]=='I')
            ck(list(islice(stream(b.fixture_name(a,N,bias,delay),N),cut+1))==output[:cut+1])
            launches=[r for op,t,r,*_ in trace if op=='launch']
            ck(launches==[F(2*k+1,2) for k in range(len(launches))])
            certs=[(r,c,m) for op,t,r,c,p,e,m in (x for x in trace if x[0]=='ready')]
            for r,c,m in certs: ck(c==sum(max(abs(x),abs(y))<r for x,y in roots) and m>0)
            commits=[(r,c) for op,t,r,c in (x for x in trace if x[0]=='commit')]
            ck(all(S>=R+1 and d>=c for (R,c),(S,d) in zip(commits,commits[1:])))
            ck(commits and commits[-1][0]>max(max(abs(x),abs(y)) for x,y in roots))
            known={}; live={}; empty=False
            ints=sorted(set(int(x) for x,y in roots if y==0 and int(x)==x))
            events=[x for x in trace if x[0] in ('insert','delete')]
            # The last internal tick can have a partially consumed output batch;
            # compare against only emitted events, not the diagnostic tail.
            symbols=[x for x in output if x[0]!='blank']
            for sym,(op,t,i,x) in zip(symbols,events):
                if op=='insert':
                    ck(sym==('I',i,'L' if known and x<min(known.values()) else 'R'))
                    ck(i==len(known)+1 and (not known or x<min(known.values()) or x>max(known.values())))
                    known[i]=live[i]=x
                else:
                    ck(sym==('D',i) and live.pop(i)==x and x not in ints)
                    empty |= not live
            ck(len(symbols)==len(events)); ck(sorted(live.values())==ints)
            ck(len(known)<=len(a)-1)
            ck(known[b.survivor(output)]==min(ints))
            if tag=='blocked-boundary': ck(all(r!=F(1,2) for r,c,m in certs))
            if tag=='temporary-empty': ck(empty)
            if tag=='duplicate-reset':
                bad=b.compile_prefix(name,N,(F(3,2),)*100,100,1)
                ck(not bad[2] and live)
            print(tag,bias,'launches',len(launches),'commits',len(commits),'last',commits[-1], 'events',events,'empty',empty,flush=True)
    print('PASS',checks,'exact assertions')

if __name__=='__main__': main()

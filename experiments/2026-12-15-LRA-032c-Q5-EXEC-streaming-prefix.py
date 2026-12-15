"""LRA-032c-Q5-EXEC: bounded deterministic event compiler; stdlib only."""
from fractions import Fraction as F
from collections import deque
from functools import lru_cache


def value(a,z):
    x,y=z; u=v=F(0)
    for c in reversed(a): u,v=u*x-v*y+c,u*y+v*x
    return u,v

def norm(z): return max(map(abs,z))

def cross(a,b):
    x,y=a; X,Y=b; k=x*Y-X*y
    return int(y<=0<Y and k>0)-int(Y<=0<y and k<0)

def square(name,N,R):
    """Cooperative search, one adaptive edge test per yield."""
    corners=[(-R,-R),(R,-R),(R,R),(-R,R),(-R,-R)]
    p=2
    while True:
        a=name(p); err=F(1,2**p); e=err*sum((2*R)**i for i in range(N+1))
        M=sum(i*(abs(c)+err)*(2*R)**(i-1) for i,c in enumerate(a) if i)
        todo=[(x,y,0) for x,y in reversed(list(zip(corners,corners[1:])))]
        cache={}; w=0; edges=0; margin=None
        def ev(z):
            if z not in cache: cache[z]=value(a,z)
            return cache[z]
        while todo:
            x,y,depth=todo.pop(); u,v=ev(x),ev(y)
            gap=norm(u)-2*e-M*norm((x[0]-y[0],x[1]-y[1]))
            yield None
            if gap>0:
                w+=cross(u,v); edges+=1
                margin=gap if margin is None else min(margin,gap)
            elif norm(u)<=2*e or norm(v)<=2*e or depth>=p+2:
                break
            else:
                m=tuple((j+k)/2 for j,k in zip(x,y))
                todo.extend([(m,y,depth+1),(x,m,depth+1)])
        else:
            return (w,p,edges,margin)
        p+=1

def nonzero(name,N,x,p):
    a=name(p); u=value(a,(x,0))[0]
    return abs(u)>F(1,2**p)*sum(abs(x)**i for i in range(N+1))

def compile_prefix(name,N,radii,horizon,spacing=256):
    """No access to degree, true roots, or oracle. Finite supplied radii/horizon."""
    jobs={}; ready={}; previous=None; count=0; pending=None
    live={}; old=deque(); history={}; events=[]; squares=[]
    for tick in range(horizon):
        if tick%spacing==0 and tick//spacing<len(radii):
            R=radii[tick//spacing]; jobs[R]=square(name,N,R)
        for R,g in list(jobs.items()):
            if previous is not None and R<previous+1:
                del jobs[R]; continue
            try: next(g)
            except StopIteration as stop:
                ready[R]=stop.value
                del jobs[R]
        # Old tests continue even while an annulus is pending.
        if old:
            label,p=old.popleft(); x=live[label]
            if tick<4*p*p: old.append((label,p))
            elif nonzero(name,N,x,p):
                del live[label]; events.append((tick,'D',label,x))
            else: old.append((label,p+1))
        if pending is None:
            candidates=[R for R in ready if previous is None or R>=previous+1]
            if candidates:
                R=min(candidates); c,p,edges,margin=ready.pop(R)
                ints=[x for x in range(-int(R),int(R)+1) if previous is None or abs(x)>previous]
                pending=(R,c,c-count,deque((x,0) for x in ints))
                squares.append((tick,R,c,p,edges,margin))
        if pending is not None:
            R,c,budget,q=pending
            if len(q)>budget:
                x,p=q.popleft()
                if not nonzero(name,N,x,p): q.append((x,p+1))
            if len(q)<=budget:
                # The batch is atomically queued here, before any of its deletions.
                xs=[x for x,p in q]
                xs=sorted(xs) if previous is None else sorted((x for x in xs if x<0),reverse=True)+sorted(x for x in xs if x>=0)
                for x in xs:
                    label=len(history)+1; history[label]=live[label]=x
                    old.append((label,0)); events.append((tick,'I',label,x))
                previous,count,pending=R,c,None
        # Fixture optimization: once every supplied radius is obsolete, stop square work;
        # old tests still run through the entire finite horizon.
    return events,squares,live,history

def serialize(events,horizon):
    """One symbol per output position; batch commits expand into ordered symbols."""
    seen=[]; k=0
    for tick in range(horizon):
        if k==len(events) or events[k][0]!=tick:
            yield ('blank',); continue
        while k<len(events) and events[k][0]==tick:
            _,op,i,x=events[k]; k+=1
            if op=='I':
                side='L' if seen and x<min(seen) else 'R'
                seen.append(x); yield ('I',i,side)
            else: yield ('D',i)

def survivor(stream):
    order=[]; live=set()
    for event in stream:
        if event[0]=='I':
            _,i,side=event
            assert i==len(order)+1
            order.insert(0 if side=='L' else len(order),i); live.add(i)
        elif event[0]=='D': live.remove(event[1])
    return next(i for i in order if i in live)

def multiply(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def fixture_name(a,N,bias,delay=0):
    a=tuple(map(F,a))+tuple(F(0) for _ in range(N+1-len(a)))
    @lru_cache(None)
    def name(p):
        e=F(1,2**p); out=[]
        for i,c in enumerate(a):
            # Hide sufficiently small coefficients early; alternating opposite noise later.
            out.append(F(0) if p<delay and abs(c)<=e else c+bias*(-1)**(p+i)*e)
        return tuple(out)
    return name

def main():
    radii=tuple(F(x,2) for x in (1,3,7,11,19,35,67,131))
    fixtures=[('temporary-empty',[-5,1,-5,1],3,[5],[(0,1),(0,-1),(5,0)],0),
              ('repeated-complex',multiply(multiply([1,0,1],[1,0,1]),[0,1]),5,[0],[(0,1)]*2+[(0,-1)]*2+[(0,0)],0),
              ('far-delayed',[0,1,F(1,33)],3,[-33,0],[(0,0),(-33,0)],12),
              ('blocked-square',multiply([F(-1,2),1],[-1,1]),2,[1],[(F(1,2),0),(1,0)],0)]
    checks=0
    def ck(b):
        nonlocal checks
        assert b; checks+=1
    for tag,a,N,roots,complex_roots,delay in fixtures:
        for bias in (-1,0,1):
            name=fixture_name(a,N,bias,delay)
            for p in range(61): ck(all(abs(x-y)<=F(1,2**p) for x,y in zip(name(p),list(a)+[0]*(N+1-len(a)))))
            rs=(F(1,2),F(3,2),F(99,2)) if tag=='far-delayed' else radii[:4]
            events,squares,live,hist=compile_prefix(name,N,rs,10000)
            replay=compile_prefix(name,N,rs,10000)
            ck(replay==(events,squares,live,hist))
            ck(all(c==sum(max(abs(x),abs(y))<R for x,y in complex_roots) and margin>0 for _,R,c,p,e,margin in squares))
            ck(all(B>=A+1 for (_,A,*_),(_,B,*__) in zip(squares,squares[1:])))
            known={}; L={}; empty=False
            for tick,op,i,x in events:
                if op=='I':
                    ck(i==len(known)+1 and x not in known.values())
                    ck(not known or x<min(known.values()) or x>max(known.values()))
                    known[i]=L[i]=x
                else:
                    ck(L.pop(i)==x and x not in roots)
                    empty |= not L
            ck(len(known)<=len(a)-1); ck(known==hist and L==live)
            ck(sorted(live.values())==sorted(roots))
            label=survivor(serialize(events,10000)); ck(label==min(live,key=live.get))
            ck(next(x for _,op,i,x in replay[0] if op=='I' and i==label)==min(roots))
            if tag=='temporary-empty': ck(empty)
            if tag=='blocked-square': ck(all(R!=F(1,2) for _,R,*_ in squares))
            print(tag,bias,'squares',[(t,str(R),c,p,e) for t,R,c,p,e,m in squares], 'events',events,'empty',empty,'answer',min(roots),flush=True)
    print('PASS',checks,'assertions')
if __name__=='__main__': main()

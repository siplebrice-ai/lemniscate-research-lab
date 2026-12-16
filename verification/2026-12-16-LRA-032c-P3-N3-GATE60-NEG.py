from fractions import Fraction as F
from math import comb

N = 4
# Oracle coefficients only accessed by the name provider.
def name(p, phase):
    return tuple(F(c) + phase*(-1)**(i+p)*F(1,2**(p+1))
                 for i,c in enumerate((-16,8,7,1,0)))

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def scale(a,s): return (a[0]*s,a[1]*s)
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def norm(a): return abs(a[0])+abs(a[1])
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def val(q,z):
    v=(F(0),F(0))
    for c in reversed(q): v=add(mul(v,z),(c,F(0)))
    return v

def count(q,p,R,depth=14):
    # Independently implemented adaptive local Taylor half-plane certificate.
    eps=F(1,2**p)
    def edge(a,b,d):
        m=scale(add(a,b),F(1,2))
        h=norm(add(b,scale(m,-1)))
        M=max(norm(a),norm(b))
        err=eps*sum(M**i for i in range(N+1))
        v=val(q,m)
        variation=sum(norm(val([q[i]*comb(i,k) for i in range(k,N+1)],m))*h**k
                      for k in range(1,N+1))
        if max(map(abs,v))>err+variation:
            return [val(q,a),val(q,b)]
        if not d: return None
        left=edge(a,m,d-1)
        if left is None: return None
        right=edge(m,b,d-1)
        return None if right is None else left[:-1]+right
    corners=[(-R,-R),(R,-R),(R,R),(-R,R),(-R,-R)]
    vertices=[]
    for a,b in zip(corners,corners[1:]):
        path=edge(a,b,depth)
        if path is None: return None
        vertices.extend(path[:-1])
    w=0
    for a,b in zip(vertices,vertices[1:]+vertices[:1]):
        cross=det(a,b)
        if a[1]<=0<b[1] and cross>0: w+=1
        if b[1]<=0<a[1] and cross<0: w-=1
    return w,len(vertices)

def excludes(q,p,j):
    return abs(val(q,(F(j),F(0)))[0])>F(1,2**p)*sum(abs(j)**i for i in range(N+1))

def gate(unknown,budget):
    return None if len(unknown)>budget else tuple(sorted(unknown))

def run(phase,windows):
    p=24; q=name(p,phase)
    assert count(q,p,F(1),10) is None
    assert not excludes(name(0,phase),0,-3)
    old=set(); previous=0; history=[]; live={}; trace=[]; counts=[]
    for m in windows:
        result=count(q,p,F(2*m+1,2))
        assert result is not None
        c,segments=result; budget=c-previous
        assert 0<=budget<=N
        new=set(range(-m,m+1))-old
        unknown=set(new)
        if m==1:
            probes=[-1,0]  # leave true +1
        elif m==4:
            probes=sorted(new-{-4,4})  # leave one true and one false
        else:
            probes=sorted(new)
        blocked=gate(unknown,budget) is None
        for j in probes:
            assert (gate(unknown,budget) is None)==(len(unknown)>budget)
            assert excludes(q,p,j)
            unknown.remove(j)
        assert blocked == (len(new)>budget)
        batch=gate(unknown,budget)
        assert batch is not None
        for j in batch:
            assert not history or j<min(history) or j>max(history)
            history.append(j); live[len(history)]=j
            trace.append(('insert',len(history),j))
        for k,j in list(live.items()):
            if excludes(q,p,j):
                del live[k]; trace.append(('delete',k,j))
        assert len(history)<=c<=N
        counts.append((m,c,segments))
        old.update(new); previous=c
    # Factorization is used only here as a separate expected-result oracle.
    assert [c for m,c,s in counts]==[sum(mult for root,mult in [(-4,2),(1,1)] if abs(root)<=m) for m,c,s in counts]
    assert history==[1,-4,4]
    assert live=={1:1,2:-4}
    assert min(live,key=live.get)==2
    print('phase',phase,'windows',windows,'counts (m,c,segments)',counts,'events',trace,'leftmost label',min(live,key=live.get))

if __name__=='__main__':
    for phase in (-1,1):
        for windows in [(1,2,3,4,5),(1,4,5)]: run(phase,windows)
    print('PASS four exact certificate-to-gate executions')

"""LRA-017b-CAN-K-S, 2026-12-15. Standard-library release audit.
Run beside pinned 2026-12-15-LRA-017b-cauchy-section.py, or pass its path.
Only exact rational limits and supplied exact K are supported.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import count
from runpy import run_path
from pathlib import Path
from collections import Counter
import hashlib, sys

BLOB='5f70a2e683fe4eafb96a4f3c5c9e5e9617796cf7'

def load_core(path):
    data=Path(path).read_bytes()
    assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==BLOB
    return run_path(str(path))['Section']

def shifted_floor(y):
    k=y.numerator//y.denominator
    return k+int((1-(y-k))**2<F(1,2))

def canonical(a):
    @lru_cache(None)
    def out(*args):
        *coord,p=args
        for j in count(p):
            q=F(a(*coord,j)); e=F(1,2**j)
            lo=shifted_floor(2**p*(q-e)); hi=shifted_floor(2**p*(q+e))
            if lo==hi:return F(lo,2**p)
    return out

def canonical_section(Section,N,K,a):return Section(N,K,canonical(a))
def sig(s):return s.b,s.r,tuple(s.rows),tuple(s.cols),s.bits,tuple(s.trace)
def noisy(a,mode):
    return lambda *args: a(*args[:-1])+[0,-1,1,(-1)**args[-1]][mode]*F(1,2**args[-1])

# Independent reference: a single full selected finite matrix, solved by
# pivoting Gauss-Jordan (not the core's block recurrence or pivot order).
def gj(A,g):
    B=[list(row)+[v] for row,v in zip(A,g)]; n=len(B)
    for k in range(n):
        i=next(i for i in range(k,n) if B[i][k]);B[k],B[i]=B[i],B[k]
        q=B[k][k];B[k]=[v/q for v in B[k]]
        for i in range(n):
            if i!=k:
                q=B[i][k];B[i]=[v-q*w for v,w in zip(B[i],B[k])]
    return [row[-1] for row in B]

def reference(sec,N,a,g,lo,hi):
    ns=list(range(lo,hi+1)); b=sec.b
    def e(i,j):return sum((a(i-j,k)*j**k for k in range(N+1)),F(0)) if i>=j else F(0)
    outside=[i for i in ns if abs(i)>b and e(i,i)]
    rows=sorted(outside+sec.rows);cols=sorted(outside+sec.cols)
    def T(x):return {i:sum((e(i,j)*x.get(j,0) for j in ns),F(0)) for i in ns}
    def S(x):return dict(zip(cols,gj([[e(i,j) for j in cols] for i in rows],[x.get(i,F(0)) for i in rows])))
    sg=S(g);ts=T(sg);st=S(T(g))
    return {'S':sg,'Q':{i:g.get(i,0)-ts[i] for i in ns},'R':{i:g.get(i,0)-st.get(i,0) for i in ns}}

def audit(Section):
    C=Counter()
    def ck(k,v):assert v,k;C[k]+=1
    def enclosure(x,v,p):
        ck('exact containment',x.contains(v));ck('diameter',x.b-x.a<=F(2,2**p))
    def fixture(N,K,a,g,ell,ns):
        secs=[canonical_section(Section,N,K,noisy(a,m)) for m in range(4)]
        s=secs[0]; print('certificate',sig(s),flush=True)
        ref=reference(s,N,a,g,min(ell-2,-s.b),max(s.b,max(ns)))
        for m,sec in enumerate(secs):
            ck('same certificate',sig(sec)==sig(s))
            for kind in 'SQR':
                for n in ns:
                    target=ref[kind].get(n,F(0))
                    for start in (ell,ell-2):
                        name=canonical(noisy(lambda i:g.get(i,F(0)),m))
                        out=sec.apply(start,name,n,7,kind);enclosure(out,target,7)
                        if start==ell:
                            baseline=s.apply(start,canonical(noisy(lambda i:g.get(i,F(0)),0)),n,7,kind)
                            ck('same canonical interval',(out.a,out.b)==(baseline.a,baseline.b))
        # Check composition on actual nested names against exact references.
        for inner,outer in [('Q','S'),('Q','Q'),('R','R')]:
            start,name=s.name(ell,noisy(lambda i:g.get(i,F(0)),3),inner)
            for n in ns[:2]:
                target=0 if outer=='S' else ref[inner].get(n,F(0))
                enclosure(s.apply(start,name,n,4,outer),target,4)
                C['nested checks']+=1
    a=lambda l,j:F({(0,0):6,(0,1):5,(0,2):1,(1,0):F(1,16),(1,1):F(1,8),(1,2):F(1,8)}.get((l,j),0))
    for m,v in ((1,F(-512,5)),(2,F(0))):enclosure(Section(2,1,noisy(a,m)).apply(0,lambda n,p:F(n==0),-2,7),v,7)
    fixture(2,1,a,{0:F(1)},0,[-2,-1,0,1])
    # infinite nonzero tail, independently computed matrix entries on demand
    a=lambda l,j:(F(-1,3) if j==0 else F(1)) if l==0 else F((-1)**l,3**l) if j==0 else F(0)
    fixture(1,0,a,{-2:F(2,3),0:F(-1,7)},-2,[-2,0,3,5])
    a=lambda l,j:F(j==2 and l==0)
    fixture(2,1,a,{0:F(1)},0,[-1,0,1])
    for stage in (8,40,100):
        H=2**(stage+1)+1
        for present in (False,True):
            a=lambda l,j:F(1) if (l,j) in ((0,0),(1,1)) else F(1,H) if present and (l,j)==(0,1) else F(0)
            def delayed(l,j,p):return F(0) if (l,j)==(0,1) and p<stage else a(l,j)
            sec=canonical_section(Section,1,1,delayed)
            for m in (1,2,3):ck('remote certificate',sig(sec)==sig(canonical_section(Section,1,1,noisy(a,m))))
            ck('remote root',sec.isroot(-H)==present)
            for kind,v in [('S',int(not present)),('Q',int(present)),('R',int(present))]:
                enclosure(sec.apply(-H,lambda n,p:F(n==-H),-H,7,kind),v,7)
            print('remote stage',stage,'present',present,'checked',-H,flush=True)
    # Rational straddles of irrational boundary, constructed by bisection.
    for L in (8,32,100,256):
        lo,hi=F(0),F(1)
        for _ in range(L+2):
            mid=(lo+hi)/2
            if shifted_floor(mid)==0:lo=mid
            else:hi=mid
        common=(lo+hi)/2
        calls=[]
        for x,v in ((lo,0),(hi,1)):
            seen=[]
            def name(p):seen.append(p);return common if p<=L else x
            ck('boundary correct',canonical(name)(0)==v)
            ck('boundary reading',max(seen)>L);calls.append(max(seen))
        print('boundary common prefix',L,'last queries',calls,flush=True)
    print('PASS',dict(C),'assertions',sum(C.values())-C['nested checks'],'nested cases',C['nested checks'],flush=True)

if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('2026-12-15-LRA-017b-cauchy-section.py')
    audit(load_core(path))

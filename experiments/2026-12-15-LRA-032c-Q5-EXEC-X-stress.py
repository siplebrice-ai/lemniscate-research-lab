"""LRA-032c-Q5-EXEC-X; independent bounded-prefix stress audit (stdlib)."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from functools import lru_cache
import importlib.util

BASE=Path(__file__).with_name('lra032c_C_Q5_exec.py')
assert sha256(BASE.read_bytes()).hexdigest()=='823e5c80056a96bedb29ffab41f9b6845a143be5f2cc2fee118e7e5e38d20f0d'
spec=importlib.util.spec_from_file_location('base',BASE)
b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
checks=0
def ck(ok):
    global checks
    assert ok
    checks+=1

def audit(a, factors, irr, radii, bias, horizon=10000):
    # factors: integer roots with multiplicity; irr: positive nonsquare radicands,
    # each contributes two real roots. Independent count uses R^2, no floats.
    N=len(a)-1
    name=b.fixture_name(a,N,bias)
    def counted(p):
        v=name(p)
        ck(all(abs(x-y)<=F(1,2**p) for x,y in zip(v,a)))
        return v
    out=b.compile_prefix(counted,N,radii,horizon)
    ev,sq,live,hist=out
    ck(out==b.compile_prefix(name,N,radii,horizon))
    for _,R,c,p,edges,margin in sq:
        ck(all(abs(x)!=R for x in factors) and all(R*R!=d for d in irr))
        ck(c==sum(abs(x)<R for x in factors)+2*sum(d<R*R for d in irr))
        ck(margin>0 and edges>0)
    ck(all(y[1]>=x[1]+1 for x,y in zip(sq,sq[1:])))
    seen={}; active={}
    for tick,op,i,x in ev:
        if op=='I':
            ck(i==len(seen)+1 and x not in seen.values())
            ck(not seen or x<min(seen.values()) or x>max(seen.values()))
            seen[i]=active[i]=x
        else:
            ck(active.pop(i)==x and x not in factors)
        ck(len(seen)<=N)
        ck(all(x not in factors or x in active.values() for x in seen.values()))
    ck(seen==hist and active==live)
    ck(set(live.values())==set(factors))
    stream=list(b.serialize(ev,horizon))
    label=b.survivor(stream)
    ck(hist[label]==min(factors))
    ck(all(x in hist.values() for x in factors))
    print('fixture',a,'bias',bias,'squares',[(t,str(R),c) for t,R,c,*_ in sq], 'events',ev,'answer',hist[label],flush=True)
    return ev

def main():
    # For repeated integer and two-sided delayed roots use factored input.
    for bias in (-1,1):
        audit([0,-2,0,1],[0],[2],(F(1,2),F(3,2),F(7,2)),bias)
        audit(b.multiply(b.multiply([1,1],[1,1]),[-4,1]),[-1,-1,4],[],(F(1,2),F(3,2),F(11,2)),bias)
        a=b.multiply(b.multiply([7,1],[0,1]),[-9,1])
        ev=audit(a,[-7,0,9],[],(F(1,2),F(3,2),F(23,2)),bias)
        times={x:t for t,op,i,x in ev if op=='I'}
        ck(times[-7]>times[0] and times[9]>times[0])
    # Fixed horizon indistinguishability, adaptive maximum observed precision.
    radii=(F(1,2),F(3,2),F(7,2))
    for bias in (-1,1):
        queries=set(); base=b.fixture_name([0,1],2,bias)
        def observed(p):
            queries.add(p); return base(p)
        # Use unbiased zero in leading coefficient to leave room for far perturbation.
        def name0(p):
            v=observed(p); return (v[0],v[1],F(0))
        out=b.compile_prefix(name0,2,radii,2000)
        M=max(queries); H=2**(M+2)
        ck(H>max(radii)); ck(set(out[2].values())=={0})
        queries2=set()
        def nameH(p):
            queries2.add(p)
            v=base(p)
            return (v[0],v[1],F(0) if p<=M else F(1,H))
        ck(all(abs(nameH(p)[2]-F(1,H))<=F(1,2**p) for p in range(M+5)))
        queries2.clear()
        alt=b.compile_prefix(nameH,2,radii,2000)
        ck(alt==out and queries2==queries)
        ck(H>0 and F(-H)+F(H*H,H)==0)
        print('indistinguishable',bias,'horizon',2000,'max_precision',M,'far_root',-H,'events',out[0],flush=True)
    print('PASS',checks,'assertions')
if __name__=='__main__': main()

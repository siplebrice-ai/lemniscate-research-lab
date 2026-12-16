"""EXEC-F-R: check exact bounded-scheduler equivalence under stale-ready cleanup."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from functools import lru_cache
import inspect
import lra032c_C_Q5_exec as b
import lra032c_C_Q5_exec_f as f

def git_blob(path):
    s=Path(path).read_bytes()
    from hashlib import sha1
    return sha1(f'blob {len(s)}\0'.encode()+s).hexdigest()

assert git_blob(b.__file__)=='a1464623b84e0c430073189a607db284fc281a52'
assert git_blob(f.__file__)=='f97828a1769f92616f7ca1c23b78237ee1ebd06f'
base=b.compile_prefix
source=inspect.getsource(base)
needle='                previous,count,pending=R,c,None\n'
assert source.count(needle)==1
# Purge completed obsolete jobs only at commit. Running jobs retain original
# cancellation rule at next tick. No extra oracle calls or changed job order.
patch=needle+'''                for obsolete in list(ready):
                    if obsolete < previous+1:
                        purged.append((tick,obsolete,ready[obsolete][0]))
                        del ready[obsolete]
'''
purged=[]
ns=dict(vars(b),purged=purged)
exec(compile(source.replace(needle,patch),'<purged-scheduler>','exec'),ns)
clean=ns['compile_prefix']
checks=0

def ck(x):
    global checks
    assert x
    checks+=1

for mode in range(3):
    @lru_cache(None)
    def coeff(p):
        return tuple(c+F((-1)**(p+i+mode if mode<2 else i)*(1+i%3),3*2**p)
                     for i,c in enumerate(f.a))
    def run(compiler):
        queries=[]
        def name(p):
            queries.append(p)
            return coeff(p)
        return compiler(name,f.N,f.rs,f.HORIZON,f.SPACING),queries
    purged.clear()
    a,qa=run(base)
    c,qc=run(clean)
    ck(a==c)  # includes certificates, margins, ticks, live and historical labels
    ck(qa==qc)  # ordered query trace, not just set
    ck(len(purged)==1)
    tick,r,count=purged[0]
    ck((r,count)==(F(3,2),1))
    ck(tick==min(t for t,op,*_ in a[0] if op=='I'))
    ck(sorted(c[2].values())==[-2,3])
    ck(list(b.serialize(a[0],f.HORIZON))==list(b.serialize(c[0],f.HORIZON)))
    print('mode',mode,'purged',[(t,str(r),v) for t,r,v in purged],
          'queries',len(qa),'events',len(a[0]),'accepted',len(a[1]),flush=True)
print('PASS',checks,'cleanup assertions')

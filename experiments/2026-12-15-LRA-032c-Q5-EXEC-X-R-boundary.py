"""LRA-032c-Q5-EXEC-X-R: exact Cauchy-prefix threshold audit."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import lra032c_C_Q5_exec as b
assert sha256(Path(b.__file__).read_bytes()).hexdigest() == '823e5c80056a96bedb29ffab41f9b6845a143be5f2cc2fee118e7e5e38d20f0d'
checks=0
def ck(ok):
    global checks
    assert ok
    checks+=1

def run(mode,horizon):
    radii=(F(1,2),F(3,2),F(7,2))
    queries=[]
    def base(p):
        queries.append(p)
        return (F(0),F(1),F(mode,2**p))
    out=b.compile_prefix(base,2,radii,horizon)
    M=max(queries); threshold=2**(M-mode)
    ck(M>=2 and threshold>max(radii))
    ck(set(out[2].values())=={0})
    # A common reply 0 (mode=0) permits delta<=e; reply e (mode=1)
    # permits delta<=2e. Check threshold-1, equality, threshold+1.
    for H in (threshold-1,threshold,threshold+1):
        delta=F(1,H)
        legal=all(abs(F(mode,2**p)-delta)<=F(1,2**p) for p in range(M+1))
        ck(legal==(H>=threshold))
        ck(F(-H)+delta*H**2==0)
        if not legal:
            ck(abs(F(mode,2**M)-delta)>F(1,2**M))
            continue
        seen=[]
        def perturbed(p):
            seen.append(p)
            return (F(0),F(1),F(mode,2**p) if p<=M else delta)
        alt=b.compile_prefix(perturbed,2,radii,horizon)
        ck(alt==out); ck(seen==queries)
        ck(all(abs(F(mode,2**p)-delta)<=F(1,2**p) for p in set(seen)))
        ck(abs(F(mode,2**(M+1))-delta)>F(1,2**(M+1)))
    print('mode',mode,'horizon',horizon,'M',M,'threshold_H',threshold,'events',out[0])

for mode in (0,1):
    for horizon in (256,512,1024,2000):
        run(mode,horizon)
print('PASS',checks,'assertions')

"""Independent finite regression for the companion scalar Cauchy section.
2026-12-15, LRA-017b. Requires Python 3 and SymPy. Run with python <this file>.
Exact matrices are used only as an independent reference and to supply the
promised K; the section itself receives noisy rational coefficient names.
Finite tests do not prove Type-2 uniformity. No originality claim.
"""
from pathlib import Path
import runpy
from random import Random
import sympy as s
core=runpy.run_path(str(Path(__file__).with_name("2026-12-15-LRA-017b-cauchy-section.py")))
Section,F,ev=core["Section"],core["F"],core["ev"]

def audit():
    z=s.Symbol('z'); rng=Random(3317); checks=0
    cases=[(2,(z+3)*z,{1:z*z}), (2,z*(z-2),{2:1}), (2,(z+3)*(z-2),{}), (2,z**2,{1:z}), (2,1,{1:z*z}), (1,z-s.Rational(1,2),{}), (2,(z+2)*(z-s.Rational(1,3)),{1:z+1}), (3,z*(z+1)*(z-2),{1:z**3,2:z+1})]
    for N,P,lags in cases:
        P=s.sympify(P)
        pp={0:P,**lags}
        a=lambda l,j:F(s.expand(pp.get(l,0)).coeff(z,j))
        def named(l,j,p):
            q=a(l,j); u=2**p
            return F((q*u).__floor__()+((l+j+p)%2),u)
        indices=list(range(-4,5))
        A=s.Matrix([[ev([a(i-j,k) for k in range(N+1)],j) if i>=j else 0 for j in indices] for i in indices])
        K=int(len(indices)-A.rank()+N-s.degree(P,z))
        sec=Section(N,K,named)
        assert sec.b<=4
        rows=[i for i in indices if (i in sec.rows if abs(i)<=sec.b else P.subs(z,i)!=0)]
        cols=[i for i in indices if (i in sec.cols if abs(i)<=sec.b else P.subs(z,i)!=0)]
        rr=[indices.index(i) for i in rows]; cc=[indices.index(i) for i in cols]
        S=s.zeros(len(indices)); sub=A.extract(rr,cc).inv()
        for i,c in enumerate(cc):
            for j,r in enumerate(rr): S[c,r]=sub[i,j]
        Q=s.eye(len(indices))-A*S; R=s.eye(len(indices))-S*A
        for test in [A*S*A==A,S*A*S==S,Q*Q==Q,R*R==R,A*R==s.zeros(len(indices)),S*Q==s.zeros(len(indices))]:
            assert test; checks+=1
        for ell in (-4,-1,2):
            g={n:F(rng.randint(-3,3),3) if n>=ell else F(0) for n in indices}
            G=s.Matrix([g[n] for n in indices])
            def gn(n,p):
                q=g.get(n,F(0)); u=2**p
                return F((q*u).__floor__()+((n+p)%2),u)
            for kind,M in [('S',S),('Q',Q),('R',R)]:
                ref=M*G
                for n,v in zip(indices,ref):
                    for bits in (5,11):
                        box=sec.apply(ell,gn,n,bits,kind)
                        assert box.contains(F(v)) and box.b-box.a<=F(2,2**bits),(P,kind,n,box.a,box.b,v)
                        checks+=1
        print('case',str(P),'K',K,'b',sec.b,'minor',len(sec.rows),flush=True)
    for stage in (8,24,64):
        H=2**(stage+1)+1
        for present in (False,True):
            def a(l,j,p): return F(1) if (l,j)==(0,0) else (F(1,H) if present and p>=stage and (l,j)==(0,1) else F(0))
            sec=Section(1,1,a); g=lambda n,p:F(n==-H)
            for kind,v in [('S',0 if present else 1),('Q',1 if present else 0)]:
                box=sec.apply(-H,g,-H,12,kind)
                assert box.contains(v);checks+=1
    print('PASS',checks,'checks')
if __name__=='__main__':audit()

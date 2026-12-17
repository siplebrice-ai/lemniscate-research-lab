# Exact polynomial metadata and Laurent marker decoder: verification companion

2026-12-16 | LRA-011-P1-N4-REPRO72. Evidence: internally independently checked elementary metadata proofs; exact finite computational reproduction, not proof of the general decoder. Dependencies: [P1 v1.0](../foundations/2026-12-16-LRA-011-P1-N4-CHAIN70-windowed-laurent-roots-v1.0.md) and [BOUND71](../foundations/2026-12-16-LRA-011-P1-N4-BOUND71-degree-metadata.md). No external referee or originality claim.

## Degree metadata clarification

For exact rational streams representing nonzero F=P^d in Q[t], d>=2, write D_d for an arbitrary degree upper bound, E_d for exact degree, and J_d for the pair (B,g) of arbitrary B>=deg F and a Laurent root g^d=F, with P1's recursive loose lower-bound names. R_P is the P1 polynomial-input root operation (including multivariate inputs and zero). Then

D_d <_sW E_d equiv_sW J_d equiv_sW (D_d x R_P) equiv_sW C_N.

The earlier BOUND71 strong incomparability of D_d and R_P survives independent review. The ordinary strictness of R_P below C_N depends on P1 v1.0; the strong comparisons are not inferred merely from ordinary equivalence.

Proof: for a negative enumeration of nonempty S subset N, put a_0=0 and a_s equal to the least not excluded after s symbols. It stabilizes at min S. Set pi(s,a)=(s+a)(s+a+1)/2+a and P=1+sum t^pi(s,a_s) over positive change stages s. Markers strictly increase and pi>=s, so every coefficient is computed from a finite prefix. F=P^d is a legal nonzero perfect power. From E_d divide by d, invert pi and return its second coordinate (zero decodes to zero). From J_d, alternatively compute g^d by recursive finite convolution and scan F through B at zero inner indices to get the exact degree. This latter decoder avoids needing a separate polynomial-root promise. J_d reduces strongly to D_d x R_P using F twice. For the upper bound on the product, enumerate every canonical finite-list code for the two polynomials and eliminate codes on exact coefficient mismatch. The unique correct code exists; negative closed choice returns it. It supplies the first degree and, by P1's known-leading-path binomial algorithm, a root of the second polynomial; handle zero separately. The same technique proves the upper bound for E_d. D_d cannot strongly solve C_N since all pairs of D_d instances share a valid canonical upper-bound answer. This is a specialization of standard finite-information/closed-choice machinery, not an independent priority claim. See Pauly–Steinberg (2018), Lemma 1 and Theorem 5, https://doi.org/10.1007/s00224-016-9745-6.

## Reproducible decoder experiment

Save the following code as lra011_REPRO71.py with LF line endings and one final newline. Run python -B lra011_REPRO71.py without optimization. Python standard library only. It constructs legal root names by independent multinomial expansion from known leading data and checks them using separate recursive convolution. The decoder receives only the root name and fixed shift/window. This is not an implementation of an arbitrary root oracle. Tests cover three cases, two ranks, both signs for even degree, loose and varying local bounds, a later occupied fiber and nonzero coefficient targets.

The source as reproduced here has SHA-256 05cb92df5554a55f03997f8fea14a180d51901f1f9d8463604c09d97143d0b9f. The exact stdout below has SHA-256 d3f6c2137dc4c0c206b9465f38315033e25376fd9b9b71507f2e868644f0a850. A separately reported earlier source checksum differed; the reproduced source and output are the evidence for this version, not a claim of byte-identical recovery of the earlier file. The general field operations are established (Aparicio Monforte–Kauers, 2013, https://doi.org/10.1016/j.exmath.2013.01.004).

```python
"""REPRO71: independent binomial root-name fixture, not a root oracle."""
from fractions import Fraction as Q
from functools import lru_cache as cache
from math import factorial
from itertools import product

class Node:
    def __init__(self, rank, bound, getter):
        self.rank, self.bound, self.get = rank, bound, cache(None)(getter)
    def at(self, i):
        return zero(self.rank-1) if i < self.bound else self.get(i)

@cache(None)
def zero(r):
    return Q(0) if not r else Node(r, 0, lambda i: zero(r-1))

def leaf(a, path):
    for i in path:
        a = a.at(i)
    return a

def add(a, b):
    if isinstance(a, Q): return a+b
    return Node(a.rank, min(a.bound,b.bound), lambda i: add(a.at(i),b.at(i)))

def mul(a, b):
    if isinstance(a, Q): return a*b
    def get(i):
        z = zero(a.rank-1)
        for j in range(a.bound, i-b.bound+1):
            z = add(z, mul(a.at(j),b.at(i-j)))
        return z
    return Node(a.rank, a.bound+b.bound, get)

def power(a,d):
    z=a
    for _ in range(d-1): z=mul(z,a)
    return z

def choose(p,k):
    z=Q(1)
    for i in range(k): z=z*(p-i)/(i+1)
    return z
def name(r, terms, B, slack):
    # terms (coefficient, exponent of a, exponent of b); b=x^B.
    # rank 1: a=x^2. rank 2: a=y*x^2*(1+y^2/x^2).
    if r==1:
        vals={}
        for c,p,q in terms:
            i=2*p+B*q
            vals[i]=vals.get(i,Q(0))+c
        return Node(1,min(vals,default=0)-slack,lambda i: vals.get(i,Q(0)))
    def child(y):
        vals={}
        for c,p,q in terms:
            delta=y-p
            if delta<0 or delta%2: continue
            k=delta//2
            x=2*p-2*k+B*q
            vals[x]=vals.get(x,Q(0))+c*choose(p,k)
        # Vary bounds by y, including on empty fibers.
        return Node(1,min(vals,default=0)-(abs(y)%3+1),lambda x: vals.get(x,Q(0)))
    return Node(2,min((p for c,p,q in terms),default=0)-slack,child)

def fixture(r,d,m,sign,slack):
    # Known leading fiber j0=2, later fiber j=3. This manufactures a legal
    # root name using external leading information, not arbitrary input solving.
    h=m+6; B=5 if r==2 else 4
    def rootcoef(i):
        n=i-h; terms=[]
        if n>=0:
            for v in range(n//(3*d)+1):
                for w in range(n//(3*d+1)+1):
                    u=n-3*d*v-(3*d+1)*w
                    if u<0: continue
                    L=u+v+w
                    c=sign*choose(Q(1,d),L)*Q(factorial(L),factorial(u)*factorial(v)*factorial(w))*d**(u+w)
                    terms.append((c,1-u-d*v-d*w,d*v+(d-1)*w))
        return name(r-1,terms,B,slack if n>=0 else 1)
    g=Node(r,h-slack,rootcoef)
    # Independently specified input F from its four outer coefficients.
    fs={d*h:[(Q(1),d,0)],d*h+1:[(Q(d),d-1,0)],
        d*(h+3):[(Q(1),0,d)],d*(h+3)+1:[(Q(d),0,d-1)]}
    f=Node(r,d*m,lambda i:name(r-1,fs.get(i,[]),B,0))
    return f,g,h

def witness(a,budget):
    if isinstance(a,Q): return a!=0
    return any(witness(a.at(a.bound+j),budget-j) for j in range(budget+1))

def pair(a,b):
    path=[]; budgets=[]
    while isinstance(a,Node):
        n=0
        while True:
            candidates=[i for i in range(a.bound,-b.bound+1)
                        if witness(a.at(i),n) and witness(b.at(-i),n)]
            if candidates: break
            n+=1
        assert len(candidates)==1
        i=candidates[0]; path.append(i); budgets.append(n)
        a,b=a.at(i),b.at(-i)
    assert a*b!=0
    return tuple(path),tuple(budgets)

def decode(g,m,N):
    for j in range(N+1):
        h=m+3*j
        if leaf(g,(h+1,)+(0,)*(g.rank-1)):
            p,b=pair(g.at(h),g.at(h+2))
            return (j,)+p[:-1],b
    return None,()

def main():
    count=0
    for r,d,m,sign,slack in [(2,2,-8,-1,3),(2,2,-8,1,1),(3,3,-11,1,1)]:
        f,g,h=fixture(r,d,m,sign,slack)
        assert decode(g,m,1)==(None,())
        target=(2,) if r==2 else (2,1)
        ans,budgets=decode(g,m,2)
        assert ans==target and decode(g,m,3)[0]==target
        p=power(g,d)
        # Small independent finite convolution box, including the later fiber.
        paths=list(product(range(-1,3),repeat=r-1))
        for k in [d*h-1,d*h,d*h+1,d*h+2,d*h+3*d,d*h+3*d+1]:
            for path in paths:
                assert leaf(p,(k,)+path)==leaf(f,(k,)+path),(r,k,path)
                count+=1
        # Require nonzero targets, not only cancellation/zero checks.
        targets = ([(d*h,4),(d*h+1,2),(d*h+6,10),(d*h+7,5)] if r==2 else
                   [(d*h,3,6),(d*h+1,2,4),(d*h+9,0,12),(d*h+10,0,8)])
        for path in targets:
            assert leaf(f,path)!=0 and leaf(p,path)==leaf(f,path),path
            count+=1
        if r==3:
            X,Z=g.at(h),g.at(h+2)
            assert X.at(1).bound!=X.at(3).bound
            assert pair(X,Z)[0]==(1,2)
            # A witness at offset 2 in one inner name is invisible at budget 1.
            assert not witness(X.at(1),1) and witness(X.at(1),2)
        print(f'r={r} d={d} sign={sign} bound={g.bound} decoded={ans} budgets={budgets}')
    # Below-bound getter must never be called.
    def forbidden(i): raise AssertionError('invalid getter call')
    assert Node(1,3,forbidden).at(2)==0
    print(f'PASS {count} exact power-leaf checks; 3 decoder cases; varying-bound and getter guards')

if __name__=='__main__': main()
```

Expected and independently observed stdout:

```text
r=2 d=2 sign=-1 bound=-5 decoded=(2,) budgets=(0,)
r=2 d=2 sign=1 bound=-3 decoded=(2,) budgets=(0,)
r=3 d=3 sign=1 bound=-6 decoded=(2, 1) budgets=(2, 0)
PASS 156 exact power-leaf checks; 3 decoder cases; varying-bound and getter guards
```

All 156 power-leaf comparisons (including 12 nonzero targets), three decoder cases and bound guards passed. These finite tests corroborate the example, not universal termination, complexity or novelty.

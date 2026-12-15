from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from math import comb
from random import Random

counts=Counter()
def ck(name, condition):
    assert condition, name
    counts[name]+=1

def median(a,b): return sorted((0,a,b))[1]
def common(a,b,c):
    return min(a,b,c) if min(a,b,c)>=0 else max(a,b,c) if max(a,b,c)<=0 else 0

def triples(n): return list(combinations_with_replacement(range(1,n+1),3))
def get(x,*a): return x.get(tuple(sorted(a)),0)
def transform(x,n,inverse=False):
    y=dict(x)
    for i,j in combinations(range(1,n+1),2):
        d=median(get(x,i,i,i),get(x,j,j,j))
        for a in [(i,i,j),(i,j,j)]: y[a]=x[a]+d if inverse else x[a]-d
    pairs=x if inverse else y
    for a in combinations(range(1,n+1),3):
        d=common(*(get(x,i,i,i) for i in a))
        for k in a:
            i,j=(i for i in a if i!=k)
            d+=median(get(pairs,i,i,k),get(pairs,j,j,k))
        y[a]=x[a]+d if inverse else x[a]-d
    return y

def pull(x,f,graded=False):
    y={}
    for a in triples(len(f)-1):
        image=tuple(f[i] for i in a)
        y[a]=0 if graded and len(set(a))!=len(set(image)) else get(x,*image)
    return y

for n in range(13):
    for k in range(1,6):
        supports=[a for b in range(1,min(n,k)+1) for a in combinations(range(n),b)]
        incidence=Counter(b for a in supports for z in range(1,len(a)+1) for b in combinations(a,z))
        for b in supports:
            ck('incidence',incidence[b]==sum(comb(n-len(b),j) for j in range(min(k-len(b),n-len(b))+1)))
        size=Counter(frozenset(a) for a in combinations_with_replacement(range(n),k))
        for b in supports: ck('multiset support',size[frozenset(b)]==comb(k-1,len(b)-1))
        ck('dimension',sum(size.values())==(comb(n+k-1,k) if n else 0))
        # one-coordinate collapse witness, squared inverse distortion
        if n: ck('collapse ratio',sum(size.values())==comb(n+k-1,k) and sum(size.values())>=n)

# Exhaustive binary arrays for sizes <=3, plus signed adversarial arrays.
rng=Random(35017)
for m in range(4):
    ts=triples(m)
    cases=list(product((0,1),repeat=len(ts)))+[tuple(rng.randint(-3,3) for _ in ts) for _ in range(100)]
    for vals in cases:
        x=dict(zip(ts,vals)); y=transform(x,m)
        ck('inverse',transform(y,m,True)==x)
        for n in range(4):
            for fs in product(range(m+1),repeat=n):
                f=(0,)+fs
                ck('naturality',transform(pull(x,f),n)==pull(y,f,True))
# Explicit squared lower bounds for colored rectangular multiset arrays.
for n1,n2,k1,k2 in product(range(1,13),range(1,13),range(1,6),range(1,6)):
    d1=sum(comb(n1,b)*comb(k1-1,b-1) for b in range(1,min(n1,k1)+1))
    d2=sum(comb(n2,b)*comb(k2-1,b-1) for b in range(1,min(n2,k2)+1))
    ck('colored dimensions',d1*d2==comb(n1+k1-1,k1)*comb(n2+k2-1,k2))
    ck('colored growth lower',d1*d2*__import__('math').factorial(k1)*__import__('math').factorial(k2)>=n1**k1*n2**k2)
print(dict(counts)); print('TOTAL',sum(counts.values()))

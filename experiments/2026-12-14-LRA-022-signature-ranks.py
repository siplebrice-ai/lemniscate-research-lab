"""Exact binary rank regression for LRA-022. Python standard library only."""
from math import isqrt

def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            k = row.bit_length() - 1
            if k in pivots:
                row ^= pivots[k]
            else:
                pivots[k] = row
                break
    return len(pivots)

def matrices(p, weights):
    def mask(predicate):
        return sum(1 << i for i, a in enumerate(weights) if predicate(a))
    total = [(1 << len(weights)) - 1]
    cosine = [mask(lambda a: 4*min(a*j % p, -a*j % p) > p) for j in range(p)]
    sine = [mask(lambda a: 2*(a*j % p) > p) for j in range(1,p)
            if all(a*j % p for a in weights)]
    return total, cosine, sine

def main():
    primes = [p for p in range(3,202,2)
              if all(p%d for d in range(2,isqrt(p)+1))]
    full_cos = full_sin = 0
    deficient = []
    for p in primes:
        weights = list(range(1,(p+1)//2))
        b,c,s = matrices(p,weights)
        rc,rs = rank(b+c),rank(b+s)
        assert rs == rank(b+c+s)
        full_cos += rc == len(weights)
        full_sin += rs == len(weights)
        if rs < len(weights):
            deficient.append((p,len(weights)-rs))
    assert (len(primes),full_cos,full_sin) == (45,28,41)
    assert deficient == [(29,3),(113,3),(163,2),(197,3)]
    for p,w in [(15,[1,2,4,7]),(17,list(range(1,9)))]:
        b,c,s = matrices(p,w)
        n=len(w)
        assert rank(b+c)==n-1
        assert rank(b+s)==n
        assert sum(2*(a*3 % p)>p for a in w)%2==1
    print(len(primes), full_cos, full_sin, deficient)

if __name__ == '__main__':
    main()

"""Finite dynamic check against all allowed prefix-weight sets. Standard library."""
from itertools import combinations
from math import comb


def arbitrary_sets(n, d):
    counts = {(1,) + (0,)*n}
    for t in range(1,n+1):
        new = set()
        for v in counts:
            w = [v[j]+(v[j-1] if j else 0) for j in range(t+1)]
            for S in combinations(range(t+1), min(d,t+1)):
                new.add(tuple(w[j] if j in S else 0 for j in range(n+1)))
        counts = new
    return max(v[n//2] for v in counts)


def interval(n, d):
    v = {0:1}
    for t in range(n):
        v = {y:v.get(y-1,0)+v.get(y+1,0) for y in range(1-d,d+1)}
    return v[0]


def modulo(n,d):
    v = [1]+[0]*(d-1)
    for t in range(n):
        v = [v[j]+v[j-1] for j in range(d)]
    return comb(n,n//2)/v[(n//2)%d]


if __name__ == "__main__":
    for n in (2,4,6,8):
        for d in (1,2,3):
            actual = arbitrary_sets(n,d)
            assert actual == interval(n,d)
            print(n,d,actual,round(actual/comb(n,n//2),6),round(modulo(n,d),6))
    assert interval(8,2) == 34
    assert interval(8,1) == 1 < comb(4,2)**2
    assert abs(modulo(8,2)-70/128) < 1e-12

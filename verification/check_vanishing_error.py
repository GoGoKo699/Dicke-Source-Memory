"""Independent exact walk and Schmidt counts for small balanced strings."""

from collections import Counter
from math import comb


def walks(n, memory):
    counts = Counter({0: 1})
    for _ in range(n):
        counts = Counter({j: counts[j-1] + counts[j+1]
                          for j in range(1 - memory, memory + 1)})
    return counts[0]


cases = 0
for n in range(2, 62, 2):
    m = n // 2
    total = comb(n, m)
    spectrum = sorted((comb(m, j)**2 for j in range(m + 1)), reverse=True)
    assert sum(spectrum) == total
    for d in range(1, m + 1):
        discarded = total - walks(n, d)
        lower = sum(spectrum[d:])
        upper = comb(n, m+d) + comb(n, m+d+1)
        assert lower <= discarded <= upper
        if d == m:
            assert lower == discarded == upper == 1
            assert comb(n, m+d+1) == 0
        cases += 1
    assert walks(n, m + 1) == total
print(f"{cases} memory sizes checked, endpoint loss one string. OK")

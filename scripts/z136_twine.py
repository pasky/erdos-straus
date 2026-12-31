"""TWINE §3: trial division for 4 ≤ e ≤ 11, including multiples of ord_R(2).

uv run --offline --no-project python -B scripts/z136_twine.py
"""
from math import isqrt

hits = set()
for j in range(1, 31):
    n = 2**j - 1
    for d in range(1, isqrt(n) + 1):
        if n % d:
            continue
        for R in {d, n // d}:
            if R % 4 != 3:
                continue
            e = ((7 * R - 1) & (1 - 7 * R)).bit_length() - 1
            if 4 <= e <= 11 and j <= 3 * e - 3:
                hits.add((R, e, j))
assert hits == {(7, 4, 3), (7, 4, 6), (7, 4, 9), (23, 5, 11)}
print(sorted(hits))

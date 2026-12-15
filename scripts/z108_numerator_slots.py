"""Full numerator-4/5 paired-denominator controls; run from repo root."""
import sys
sys.dont_write_bytecode = True
from itertools import combinations
from z108_numerator import prime, triples


def pair(p4, p5):
    n = min(p4, p5)
    delta = 5*p4 - 4*p5
    assert n >= 10**6 and 100*delta**2 <= n
    pools = []
    counts = []
    for m, n in [(4, p4), (5, p5)]:
        answers = list(triples(m, n))
        assert answers
        pools.append({pair for t in answers for pair in combinations(t, 2)})
        counts.append(len(answers))
    shared = pools[0] & pools[1]
    print('p4 p5 delta counts common sample', p4, p5, delta, *counts, len(shared), min(shared, default=None), flush=True)
    assert bool(shared) == (delta == -1)


def main():
    for delta, cls in [(1, 1), (-39, 1), (-1, 7)]:
        for p4 in range(1000*1008 + cls, 2_000_000, 840 if cls == 1 else 8):
            if not prime(p4):
                continue
            p5 = (5*p4-delta)//4
            if prime(p5):
                pair(p4, p5)
                break
        else:
            raise AssertionError('no pair')


if __name__ == '__main__':
    main()

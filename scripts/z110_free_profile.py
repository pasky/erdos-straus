"""Finite part of the q-line calculation in notes/z110/FREE.md. Exact arithmetic."""
from collections import Counter
from fractions import Fraction
from math import isqrt


def prime(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n) + 1))


def bad(q, a):
    # k*l*M-k-l=Q, k<=l, so k<=1+sqrt(Q+1) and l divides Q+k.
    Q = q**a
    ans = set()
    for k in range(1, isqrt(Q + 1) + 2):
        for d in range(1, isqrt(Q + k) + 1):
            if (Q + k) % d:
                continue
            for ell in (d, (Q+k)//d):
                if ell < k:
                    continue
                M, rem = divmod(Q+k+ell, k*ell)
                if rem == 0 and M % q:
                    ans.update((1 - t*M) % Q for t in (k, ell))
    return ans


def tail(q, a):
    # (q-1) times Haar mass from a,a+2,..., using log(q)<bit_length(q).
    l = q.bit_length()
    g = Fraction(q, q-1)
    return 3 * g * (a*l+4+2*l*g/q) / (q**((a-3)//2) * isqrt(q))


def verify(q):
    left = {t for t in range(1, q) if pow(t, (q-1)//2, q) == q-1} - bad(q, 1)
    lower = Fraction(len(left))
    for a in (3, 5, 7):
        if lower > tail(q, a):
            return a-2, (lower-tail(q, a))/(q-1)
        assert a < 7 and q <= 100
        lower -= Fraction(sum(t % q in left for t in bad(q, a)), q**(a-1))
    raise AssertionError(q)


if __name__ == '__main__':
    depth = Counter()
    margins = []
    for q in range(11, 10000, 2):
        if prime(q):
            a, margin = verify(q)
            depth[a] += 1
            margins.append((margin, q))
    print('primes', len(margins), 'depths', sorted(depth.items()), 'minimum bound, q', min(margins))

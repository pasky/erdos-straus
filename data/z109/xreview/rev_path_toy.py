"""Opus reviewer toy replay of PATH §§4-6 selected-prime mechanism (independent of scripts/z109_path.py).

Builds K triples (a,b,r) per (3) at Y=10**7 (no diagonal restriction), a cyclic permutation with
(r_i/a_i)=(r_i/a_j)=sigma avoiding (4) for t<=sqrt(Y) and t=e^l (l<=Y^(1/5)), then a prime p by CRT
(p=1 mod 840; NO sterile point: unedited endpoints are not tested). Verifies exactly: least labels,
forced unique continuation over all m,l through Y, signs, rows (a,b,d,4), two-step errors h,
the gcd identity, no Type I payment with a selected endpoint <=Y, and (2) directly for those t.
"""
import random
from math import gcd, isqrt

Y = 10**7
random.seed(109)


def isprime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        x = pow(q, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def leg(a, q):
    t = pow(a % q, (q - 1) // 2, q)
    return -1 if t == q - 1 else t


# all triples (3)
trip = []
for a in range(int(.649 * Y) + 1, int(.650 * Y)):
    if a % 8 != 5 or not isprime(a):
        continue
    for r in range((5 * a + int(.680 * Y)) // 8, (5 * a + int(.681 * Y)) // 8 + 2):
        b = 8 * r - 5 * a
        if r % 4 == 1 and .680 * Y < b < .681 * Y and isprime(r) and isprime(b):
            trip.append((a, b, r))
print('triples', len(trip))
# most populated diagonal
from collections import Counter
D = sorted(trip)  # toy: no diagonal/square restriction (h-size is trivial arithmetic)
sig = Counter(leg(r, a) for a, b, r in D).most_common(1)[0][0]
D = [t for t in D if leg(t[2], t[0]) == sig]
K = 8
E = 10**9
best = None
for attempt in range(4000):
    T = [random.choice(D[:len(D) // 4])]
    while len(T) < K:
        nxt = [t for t in D if t[0] > T[-1][0] and t[1] > T[-1][1] and not set(t) & set(x for u in T for x in u)]
        if not nxt:
            break
        T.append(random.choice(nxt[:6]))
    if len(T) < K:
        continue
    a = [t[0] for t in T]; b = [t[1] for t in T]; r = [t[2] for t in T]
    if len(set(a + b + r)) < 3 * K or b != sorted(b) or len(set(b)) < K:
        continue  # (3): distinct primes, a and b strictly increasing together

    def ok(i, j):
        if i == j or leg(r[i], a[j]) != sig:
            return False
        ri = r[i]
        # (4): a_i t a_j = 1 mod r_i, t<=sqrt Y, or t=(2r_i+a_j)^l
        tinv = pow(a[i] * a[j], -1, ri)
        if tinv <= isqrt(Y):
            return False
        e = 2 * ri + a[j]
        for l in range(1, int(Y ** .2) + 1):
            if a[i] * pow(e, l, ri) * a[j] % ri == 1:
                return False
        return True
    # Hamiltonian cycle via DFS
    def dfs(path, used):
        if len(path) == K:
            return path if ok(path[-1], path[0]) else None
        for j in range(K):
            if not used[j] and ok(path[-1], j):
                used[j] = True
                res = dfs(path + [j], used)
                if res:
                    return res
                used[j] = False
        return None
    used = [False] * K; used[0] = True
    cyc = dfs([0], used)
    if cyc:
        best = (T, cyc)
        break
assert best, 'no cycle'
T, cyc = best
a = [t[0] for t in T]; b = [t[1] for t in T]; r = [t[2] for t in T]
succ = {cyc[i]: cyc[(i + 1) % K] for i in range(K)}
print('sigma', sig, 'triples', T, 'cycle', cyc)
# CRT
mods, res = [840 * 8 // gcd(840, 8)], [1]
for i in range(K):
    S = a[i] + b[i]
    for q in (a[i], b[i]):
        mods.append(q); res.append(-4 * pow(S, -1, q) % q)
    mods.append(r[i]); res.append(-pow(a[succ[i]], -1, r[i]) % r[i])
Mod = 1
for m in mods:
    Mod *= m
p0 = 0
for m, x in zip(mods, res):
    Mi = Mod // m
    p0 += x * Mi * pow(Mi, -1, m)
p0 %= Mod
p = p0
while not isprime(p):
    p += Mod
assert p % 840 == 1
print('p digits', len(str(p)))


def Z(x):
    return pow(-p, -1, 4 * x)


def chi(x):
    return leg(x, p)


sel = {}
for i in range(K):
    sel[a[i]] = ('a', i); sel[b[i]] = ('b', i); sel[r[i]] = ('r', i); sel[2 * r[i]] = ('2r', i)


def steps(x):
    out = []
    z, l = Z(x), 0
    while z + 4 * x * l - x <= Y:
        e = z + 4 * x * l
        m = 1
        while m * e - x <= Y:
            if m * e - x > 0:
                out.append((m * e - x, m, l, e))
            m += 1
        l += 1
    return out


for i in range(K):
    j = succ[i]; S = a[i] + b[i]
    assert Z(a[i]) == a[i] + 2 * r[i] == 2 * a[i] + S // 4
    assert Z(b[i]) == 2 * b[i] + S // 4
    assert Z(r[i]) == Z(2 * r[i]) == 2 * r[i] + a[j]
    assert steps(b[i]) == [] and steps(r[i]) == []
    assert steps(a[i]) == [(2 * r[i], 1, 0, a[i] + 2 * r[i])]
    assert steps(2 * r[i]) == [(a[j], 1, 0, 2 * r[i] + a[j])]
    d, n = (p * S // 4 + 1) // (a[i] * b[i]), 4
    assert (p * S // 4 + 1) % (a[i] * b[i]) == 0 and 4 * d * a[i] * b[i] - p * S == 4 and d % 4 == 2
    assert chi(a[i] * b[i]) == -1
    assert chi(a[i]) == -leg(r[i], a[i]) and chi(2 * r[i]) == leg(r[i], a[j])
    assert chi(a[i]) * chi(2 * r[i]) == -1 and chi(2 * r[i]) * chi(a[j]) == -1
    # two-step errors and gcd identity
    for (x, y, zz) in ((a[i], 2 * r[i], a[j]), (2 * r[i], a[j], 2 * r[j])):
        h = (zz - x) // 4
        assert (zz - x) % 4 == 0 and h == (Z(y) - Z(x)) // 4 and h != 0 and h % y
        assert gcd(h, y) == gcd((p * Z(x) + 1) // (4 * x), y)
    # (2) directly at x=2r_i (pred a_i), and x=a_j (pred 2r_i)
    for (v, x) in ((a[i], 2 * r[i]), (2 * r[i], a[j])):
        assert (p * x + 1) % v == 0
        Q = (p * x + 1) // v
        e = Z(x)
        ts = list(range(1, isqrt(Y) + 1)) + [e ** l for l in range(1, int(Y ** .2) + 1)]
        for t in ts:
            assert not (Q % t == 0 and (v * t + p) % (4 * x) == 0)
# labels distinct
labs = [a[i] + 2 * r[i] for i in range(K)] + [2 * r[i] + a[succ[i]] for i in range(K)]
assert len(set(labs)) == 2 * K
# Type I with a selected endpoint <=Y: every primitive payment is a step x->y with 4y|pe+1
pay = 0
for x in sel:
    for (y, m, l, e) in steps(x):
        if (p * e + 1) % (4 * y) == 0 and gcd(x, y) == 1:
            pay += 1
assert pay == 0
# Type II diagnostic (toy has NO §§5-6 deletions): A selected, k = k0 mod A, B<=Y, k|A+B, 4AB|p+k
hits = []
for A in sel:
    k = (-p) % A
    while k <= 2 * Y:
        if k > 0:
            f = 1
            while f * k - A <= Y:
                B = f * k - A
                if B > 0 and gcd(A, B) == 1 and (p + k) % (4 * A * B) == 0:
                    hits.append((A, sel[A], B, k))
                f += 1
        k += A
print('TypeII hits with a selected endpoint (no deletions in toy):', hits)
print('h values', [(a[succ[i]] - a[i]) // 4 for i in range(K)], [(r[succ[i]] - r[i]) // 2 for i in range(K)])
print('ALL selected-prime assertions passed')

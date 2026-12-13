"""The exact first-mark return rays, plus Type I and II level tests."""
from fractions import Fraction
from math import gcd
from sympy import divisors, isprime


def negative(p, x):
    return pow(x, p//2, p) == p-1


def height(p, x):
    y = pow(x, -1, p)
    g = (x*y-1)//p
    d = gcd(g, x+1)
    return y, d, g//d


def rays(p, q):
    y, d, h = height(p, q)
    for i in range(1, h):
        b, a = divmod(p*d*i, q)
        assert 0 < a < q and 0 < b < y and negative(p, b)
        w, D, H = height(p, b)
        S, r = divmod(q+w*a, p)
        assert r == 0 and (S+d*i) % D == 0
        K = D//gcd(D, S)
        J = min((b-1)//(K*a), (w-1)//(K*q), (D*H-1)//(K*S))
        assert J >= (p-3*q)//(2*q**3)
        yield a, K, J, w, D, H


def targets(p, q, row):
    a, K, J, w, D, H = row
    for n in range(1, J+1):
        L = K*n
        i, r = divmod(L*(q+w*a), p*D)
        assert r == 0 and 1 <= i < H and divmod(p*D*i, w) == (L*a, L*q)
        m = L*(a if negative(p, L) else q)
        assert negative(p, m)
        yield n, m


def heads(p, q, row):
    a, K, J, w, D, H = row
    b = pow(w, -1, p)
    R = (q*b+a)//p
    S = (q+w*a)//p
    F = gcd(S, D)
    for ell in range(-S+F, R, F):
        # q c - a e = p ell, e = c mod D.  Step (Kq, Ka).
        e = -p*ell*pow(a, -1, q) % q
        c = (p*ell+a*e)//q
        assert (e-c) % F == 0
        t = ((c-e)//F * pow((q-a)//F, -1, K)) % K
        t += K*max((-e-t*q)//(K*q)+1, (-c-t*a)//(K*a)+1)
        e += t*q
        c += t*a
        if e >= w or c >= b or e+w*c >= p*D*H:
            continue
        j, r = divmod(e+w*c, p*D)
        assert not r and 1 <= j < H and (e <= K*q or c <= K*a)
        yield ell, j, e, c, e if negative(p, e) else c


def pay(p, m):
    y, _, h = height(p, m)
    if h == 1:
        return ('boundary', m)
    for k in (m, y):
        if k % 4 != 3:
            continue
        for name, M in (('II', (p+k)//4), ('I', (p*k+1)//4)):
            seen = {}
            for r in divisors(M):
                s = seen.get((-r) % k)
                if s:
                    g = gcd(r, s)
                    u, v = r//g, s//g
                    assert M % (u*v) == 0 and (u+v) % k == 0
                    t, z = (u+v)//k, M//(u*v)
                    triple = ((M, p*z*u*t, p*z*v*t) if name == 'II'
                              else (z*u*t, z*v*t, p*M))
                    assert sum(Fraction(1, j) for j in triple) == Fraction(4, p)
                    return name, k, M, u, v
                seen[r % k] = r
    return None


def first(p, expand=False):
    q = next(a for a in range(2, p) if negative(p, a))
    if height(p, q)[2] == 1:
        return 'initial'
    for row in rays(p, q):
        if expand:
            for ell, j, e, c, m in heads(p, q, row):
                paid = pay(p, m)
                if paid:
                    return 'head', ell, j, e, c, m, paid
        for n, m in targets(p, q, row):
            paid = pay(p, m)
            if paid:
                return row[:3], n, m, paid
    return None


def last_test(p):
    assert isprime(p)
    q = next(a for a in range(2, p) if negative(p, a))
    a, K, J, w, D, H = list(rays(p, q))[-1]
    b = pow(w, -1, p)
    print('last', p, q, a, b, w, D, H, pay(p, q), pay(p, b))
    offsets = {}
    for j in range(1, H):
        c, e = divmod(p*D*j, w)
        ell, r = divmod(q*c-a*e, p)
        assert r == 0
        m = e if negative(p, e) else c
        attempts, hits = offsets.get(ell, (0, 0))
        offsets[ell] = attempts+1, hits+int(pay(p, m) is not None)
    print('offsets (tried, paid)', sorted(offsets.items()))


if __name__ == '__main__':
    last_test(2521)
    for p in (2521, 3361, 5569, 21841, 229849):
        q = next(a for a in range(2, p) if negative(p, a))
        print(p, first(p), [(row[:3], next((n for n, m in targets(p, q, row)
                     if height(p, m)[2] == 1), None)) for row in rays(p, q)])
    for p in (529489, 1714729):
        q = next(a for a in range(2, p) if negative(p, a))
        assert isprime(p) and p % 840 == 289 and q == 17
        row, = rays(p, q)
        a, K, J, w, D, H = row
        b = pow(w, -1, p)
        print(p, 'initial', pay(p, q), 'child', pay(p, b))
        print('ray', first(p), row)
        print('heads', list(heads(p, q, row)))
        print('expanded', first(p, True))
        S = (q+w*a)//p
        F = gcd(S, D)
        checked = 0
        for j in range(1, H):
            c, e = divmod(p*D*j, w)
            if q*c-a*e != p*F:
                continue
            checked += 1
            m = e if negative(p, e) else c
            hit = pay(p, m)
            if hit:
                break
        print('forced offset', checked, hit if checked else None)
        for j in range(1, H):
            c, e = divmod(p*D*j, w)
            ell, r = divmod(q*c-a*e, p)
            assert r == 0
            m = e if negative(p, e) else c
            hit = pay(p, m)
            if hit:
                print('exit', j, ell, e, c, m, hit)
                break

"""R1b: full shared-gap test at 2521, then two a priori donor rays."""
from math import isqrt


def gaps(p):
    # Generate every answer with k = 3 mod 4 at q <= p, up to a,b swap.
    rows = [set() for _ in range(p+1)]
    for a in range(1, isqrt((p+1)//3)+1):
        for b in range(a, (p+1)//(3*a)+1):
            for k in range(3, a+b+1, 4):
                if (a+b) % k == 0:
                    for q in range(4*a*b-k, p+1, 4*a*b):
                        rows[q].add(k)
    assert rows[p] == {23, 31, 55}
    assert all(rows[q] - rows[p] for q in range(5, p, 4) if isqrt(q)**2 != q)


def ray(p, lam):
    step = 2 if lam == 2 else 1
    for g in range(step, (2*p-1)//(lam*lam-1)+1, step):
        t = lam*g
        S = (p+isqrt(p*p + 4*t*t))//2 + 1
        if (S-t) % 2:
            continue
        D = S*(S-p)-t*t
        E, rem = divmod(S, D)
        if rem or E % 4 != 3:
            continue
        q = (lam*lam-1)*g//2
        a, b = lam*(lam-1)*g//2, lam*(lam+1)*g//2
        assert 1 < q < p and 2*a*b == q*(a+b)
        x, y, z = (S-t)//2, (S+t)//2, p*((p*E+1)//4)
        assert min(x, y, z) > 0 and x-a == y-b
        assert 4*x*y*z == p*(x*y + x*z + y*z)
        return q, a, b, x, y, z, D, E


def donor_failure():
    from z96_conv import targets
    p = 1801
    gaps_i = []
    for triple in targets(p):
        pair = [x for x in triple if x % p]
        if len(pair) == 2:
            x, y = pair
            t = y - x
            gaps_i.append(t)
            assert all(isqrt(t*t + q*q)**2 != t*t + q*q for q in range(1, p))
    assert len(gaps_i) == 12
    print('Type I gaps at 1801:', sorted(gaps_i))


if __name__ == '__main__':
    donor_failure()
    gaps(2521)
    assert not (ray(1009, 2) or ray(1009, 3))
    p, q, a, b = 1009, 600, 372, 1550
    x, y = a-68, b-68
    z = p*((1 + 47*p)//4)
    assert 2*a*b == q*(a+b) and 4*x*y*z == p*(x*y + x*z + y*z)
    for p in (193, 2521, 3361, 3529, 409, 577, 5569, 9601, 23929, 83449,
              102001, 329617, 712321, 8813281):
        print(p, ray(p, 2) or ray(p, 3))

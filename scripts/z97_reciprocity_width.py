"""Exact endpoint search for selected h and p. No asymptotic inference."""
from sympy import divisors, isprime


def test(p, h):
    assert isprime(p) and p % 4 == 1
    u = p//4
    v = p*u
    upper = 4*h*u*u
    es = [e for e in divisors(h*v*v) if e < upper]
    best = [upper, upper]
    hits = []
    for d in divisors(h*u*u):
        U = h*u+d
        x = u+h*u*u//d
        for e in es:
            V = h*v-e
            g = V-U
            if g <= 0:
                break
            z = h*v*v//e-v
            best[int(z%p == 0)] = min(best[int(z%p == 0)],g)
            if z%p == 0:
                assert 8*g*g >= h*u
            elif h*4 <= u:
                assert 4*g*h >= u
            if U*V%(h*g):
                continue
            y = U*V//(h*g)
            assert p*(x*y+y*z+x*z) == 4*x*y*z
            hits.append((x,y,z))
    return len(hits),hits[:1],best


if __name__ == '__main__':
    for p in (73,409,20521,21529,48409):
        for h in (1,2,4,5):
            print(p,h,test(p,h))

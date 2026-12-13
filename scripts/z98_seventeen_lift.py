"""Finite falsifiers for the half-integral price, not a prime census."""
from math import isqrt
from scripts.z98_seventeen_mix import rows, prime


def divisors(n):
    ds = [1]
    q = 2
    while q*q <= n:
        if n%q == 0:
            base = ds[:]
            t = q
            while n%q == 0:
                ds.extend(d*t for d in base)
                t *= q
                n //= q
        q += 1 if q==2 else 2
    if n > 1:
        ds += [n*d for d in ds]
    return ds


def sources(p,m):
    for b,w,e,f in rows(p):
        for k in (b,w):
            D = 4*e*f*k-1
            for s in divisors(e):
                if e%(s*s):
                    continue
                F = s*f
                H = m*m*F
                N = m*m*s*(p*f+k)
                for a in divisors(N):
                    if a*a > N or (a+N//a)%2:
                        continue
                    A = (a+N//a)//2
                    if A*A > 3*p*H:
                        continue
                    for v in range(isqrt(H-1)+1):
                        t,r = divmod(A*A-p*H,H-v*v)
                        if not r and t<=2*p and t%4==3 and prime(t):
                            yield m,t,A,A-a,v,F,s*k,D


if __name__ == '__main__':
    for p in (2521,68209,96769,14401):
        assert prime(p) and p%840 in {1,121,169,289,361,529}
        assert all(t%3 == 1 for t in divisors((p+3)//4))
        print(p, len(list(rows(p))), next(sources(p,2),None))

"""Finite diagnostics for z97 LOWER §11. Standard library only."""
from bisect import bisect_right
from cmath import exp
from math import ceil, gcd, isqrt, log, pi, sin
from z97_lower import divs, jacobi, screen


def dual_check(p):
    # Independent check of signs and zero-frequency conventions in (14).
    phase = [exp(2j*pi*i/p) for i in range(p)]
    roots = [0j]*p
    for z in range(p):
        roots[z*z % p] += phase[z]
    for r in range(p):
        for s in range(p):
            direct = sum(jacobi(x,p)*phase[(r*x+s*pow(x,-1,p)) % p] for x in range(1,p))
            root_form = jacobi(s,p)*roots[4*r*s % p] if s else jacobi(r,p)
            assert abs(direct-p**.5*root_form) < 1e-8


def first_j(p, P):
    for j in range(3, P+1, 4):
        x = (p+j)//4
        # All divisors of x^2 are products of two divisors of x.
        D = {i % j for i in divs(x)}
        if any((u*v+x) % j == 0 for u in D for v in D):
            return j
    return 0


def first_u(p, P):
    for m in range(1, P+1):
        for u in divs(m):
            if any((d+1) % (4*m) == 0 for d in divs(p+4*u*m)):
                return m
    return 0


def bounds(p, P):
    start = [3]
    while start[-1] <= 4*p*P:
        start.append(start[-1]*101//100 + 1)
    return start


def eligible(p, P, starts, d, g, M):
    if max(d, g) > 4*p*P or not 1 <= M <= 2*p or M % p == 0:
        return 0
    D = starts[bisect_right(starts, d)-1]
    G = starts[bisect_right(starts, g)-1]
    Qnum = max(4*p, D*G-1)
    if min(M*M, M*P)*4*p < Qnum:
        return 0
    return min(33*P//32, isqrt(33**2*Qnum//(32**2*4*p)))


def records(p, P, starts):
    # n<=33P/32, M>=32n/33, pn>=2Mab, hence a<=sqrt(33p/64) in a<=b orientation.
    for n in range(1, 33*P//32+1):
        for a in range(1, isqrt(33*p//64)+1):
            for d in divs(p*n+a):
                b = (p*n+a)//d
                if b < a or (d+1) % (4*a):
                    continue
                M = (d+1)//(4*a)
                g = 4*M*b-1
                H = eligible(p, P, starts, d, g, M)
                if H:
                    assert n <= H and d*g == 4*p*n*M+1
                    yield d, g, M, H
                    if g != d:
                        yield g, d, M, H


def brute(p, P, starts):
    for M in range(1, 2*p+1):
        for d in range(4*M-1, 4*p*P+1, 4*M):
            if gcd(p, d) != 1 or M % p == 0:
                continue
            b0 = (d+1)//(4*M)*pow(d, -1, p) % p
            for b in range(b0 or p, (4*p*P+1)//(4*M)+1, p):
                g = 4*M*b-1
                H = eligible(p, P, starts, d, g, M)
                if H:
                    yield d, g, M, H


def test(p):
    P = 1
    while (P+1)**3 <= p:
        P += 1
    starts = bounds(p, P)
    if p <= 577:
        assert sorted(records(p,P,starts)) == sorted(brute(p,P,starts)), p
    R = ceil(8*log(p))
    N = hits = Nopen = hopen = 0
    S1 = S2 = SR = T = Lopen = 0.
    for d, g, M, H in records(p, P, starts):
        C = (d*g-1)//(4*p)
        n = C//M
        a, b = (d+1)//(4*M), (g+1)//(4*M)
        r = (M*a*b) % n
        if 2*r > n:
            r -= n
        # h*(t-theta) is evaluated before reducing the angular variable.
        theta = r/n - (2+1/d+1/g)/(16*C)
        F = (sin(2*H*pi*theta)/(2*H*sin(pi*theta)))**2
        chi = jacobi(d, p)
        if not r:
            assert F > .6 and chi == -1 and (C*p+(d+g+2)//4) % (4*C) == 0
            hits += 1
        else:
            assert F < .1
        N += 1
        D = starts[bisect_right(starts, d)-1]
        G = starts[bisect_right(starts, g)-1]
        if p*min(D+G+2, M*(D+1), M*(G+1)) >= (P+1)*(D*G-1):
            Nopen += 1
            hopen += int(not r)
            Lopen += -chi*F**2 - F/10
        T += F
        S1 -= chi*F
        S2 -= chi*F**2
        SR -= chi*(2*F)**R
    assert (SR > .5) == bool(hits)
    assert S2 - T/10 <= .9*hits+1e-8
    print(p, P, first_j(p,P), first_u(p,P), N, hits, f'{S1:.6f}', f'{S2:.6f}',
          f'{T:.6f}', f'{S2-T/10:.6f}', f'{SR:.6g}', Nopen, hopen, f'{Lopen:.7g}')


if __name__ == '__main__':
    for p in (17, 41):
        dual_check(p)
    print('p P firstJ firstU records central S1 S2 T S2-T/10 scaledSR Nopen hopen Lopen')
    for p in (17, 41, 73, 97, 193, 241, 2521, 3361, 4201, 23041, *screen('star_prime_zeros')):
        if p <= 102001:
            test(p)

"""One-sided isolation test, finite diagnostics only; no primality claims."""
from array import array
from math import gcd, isqrt, pi, sin
from z97_lower import jacobi, screen


def spf(n):
    t = array('I', [0]) * (n + 1)
    for i in range(2, isqrt(n) + 1):
        if not t[i]:
            for k in range(i*i, n+1, i):
                if not t[k]:
                    t[k] = i
    return t


def split(C, table):
    A, qs = 1, []
    while C > 1:
        q = table[C] or C
        C //= q
        if C % q:
            qs.append(q)
        else:
            C //= q
            A *= q
    return A, qs


def radius(A, h, qs, d, cap):
    # Ignore 2 in the discriminant. For sign on even h we may use the
    # actual d mod 8 of the inverse pair. Jacobi tests require units.
    odd = h // 2 if h % 2 == 0 else h
    sign = jacobi(2, d) if h % 2 == 0 else 1
    both = cap
    disc = cap
    for k in range(1, cap + 1):
        for r in (-k, k):
            z = 4*A*A*r - 1
            if any(q != 2 and pow(r*z, (q-1)//2, q) == q-1 for q in qs):
                continue
            disc = min(disc, k-1)
            if all(gcd(u, odd) != 1 or jacobi(u, odd) == sign for u in (-r, -z)):
                return disc, k-1
    return disc, both


def kernel(h, B, r, d, g, A):
    # Real arithmetic diagnostic only; reduce the phase before taking sine.
    H = 1 << (h.bit_length()-1)
    rho = B/(2*H)
    K = (4*H+B-1)//B
    theta = (r - (2+1/d+1/g)/(16*A*A))/h
    u = sin(pi*theta)
    ratio = sin(pi*K*theta)/(K*u)
    return (1-(u/sin(pi*rho))**2)*ratio**4


def panel(p, table, bands=(1, 3, 8)):
    # ordered counts; each part is streamed, no pair list
    counts = [[0, 0, 0, 0, 0.0, 0.0] for _ in bands]
    for d in range(3, p, 4):
        if gcd(p, d) != 1:
            continue
        g = pow(d, -1, p)
        if g < d or g % 4 != 3 or jacobi(p, d) != -1:
            continue
        C = (d*g - 1)//(4*p)
        A, qs = split(C, table)
        if (d+1) % (4*A) or (g+1) % (4*A):
            continue
        h = C // (A*A)
        if h < 4:
            continue
        a, b = (d+1)//(4*A), (g+1)//(4*A)
        assert 4*A*a*b-a-b == p*A*h
        r = (a*b) % h
        if 2*r > h:
            r -= h
        disc, both = radius(A, h, qs, d, bands[-1])
        w = 1 if d == g else 2
        for B, row in zip(bands, counts):
            if h < 4*B:
                continue
            row[0] += w*(r == 0)
            row[1] += w*(r == 0 and disc >= B)
            if both < B:
                continue
            assert not r or abs(r) > B
            row[2] += w*(r == 0)
            row[3] += w
            value = kernel(h, B, r, d, g, A)
            assert (value <= 0 if r else 0 < value <= 1.00001)
            row[4] += w*value
            row[5] += w/h
    for B, (raw, dc, both, total, W, mass) in zip(bands, counts):
        print(p, B, raw, dc, both, total, f'{W:.7g}', f'{mass:.7g}', flush=True)


if __name__ == '__main__':
    numbers = [121, 105, 4545, 241, 2521, 3361, *screen('star_prime_zeros'), 17401609]
    lookup = spf(max(numbers)//4)
    print('n B raw_cent disc_cent both_cent isolated kernel_sum sum_inv_h')
    for n in numbers:
        panel(n, lookup)

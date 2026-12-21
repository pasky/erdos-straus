"""WINDSEMI §20: signed extremal pairs and path transfer; integer checks."""
from math import gcd, isqrt
from z114_eisen_theta import jacobi
from z116_windsemi_parabolic import readings
from z116_windsemi_peak import path


def screen(p):
    seen = even = odd = negative = 0
    top = -p
    winners = []
    for y in range(1, p):
        if gcd(p, y) != 1:
            continue
        x = pow(4*y, -1, p)
        h = (4*y*x-1)//p
        H, j, _ = readings(p, y)
        K, k, _ = readings(p, x)
        assert H == K and H % 4 == jacobi(y, p) % 4
        z = -2*y % h
        u, v = path(h, z)
        assert (u, v) == (2*(h*(j+1)-y), 2*(h*(k+H+2)-x))
        seen += 1
        peak = min(u, v) > 0 and 16*u*v > 9*(h+1)**3
        assert peak == ((h+1) % (2*z) == 0)
        if peak:
            assert u*v == (h+1)**3
            if z % 2 == 0:
                even += 1
                a, b = z//2, (h+1)//(2*z)
                t, w = (x+b)//h, (y+a)//h
                assert H == -1 and x == h*t-b and y == h*w-a
                assert p == 4*t*y-4*b*w+1
            else:
                odd += 1
                a, b = z, (h+1)//(4*z)
                m, t = (2*y+a)//h, (x+2*b)//h
                s = 2*a*t-1
                assert (H, j, k) == (2*b-1, (m+a-2)//2, t-1)
                assert s*(4*b*m-1)-2*m*t == p and 2*m*x == p+s and 2*s*y == a*p+m
                if b % 2 == 0:
                    if b % (2*t) == 0:
                        assert p+s+2*m*t == 4*s*(2*m*t)*(b//(2*t))
                    if j == 0:
                        assert p+1+(4*t-2) == 4*(4*t-2)*(b//2)
                    if m == 1 and t % 2 == 0:
                        assert p*a+1+2*y == 4*(2*y)*a*(t//2)
        if H % 4 == 3:
            negative += peak
            if H > top:
                top = H
                winners = []
            if H == top:
                winners.append((y, int(peak)))
    q = next((r for r in range(1, p) if jacobi(r, p) == -1), None)
    predicted = []
    if q is not None:
        y = (p+q)//2
        predicted = sorted({y, pow(4*y, -1, p)})
    print(p, seen, even, odd, negative, top if winners else None, winners, predicted)
    return [y for y, _ in winners] == predicted


if __name__ == '__main__':
    print('p units even odd negative_peaks H_max (y,peak) predicted_pair')
    misses = []
    for p in (25, 49, 105, 4545, 3361, 5569):
        screen(p)
    for p in range(17, 1000, 8):
        if all(p % d for d in range(2, isqrt(p)+1)) and not screen(p):
            misses.append(p)
    print('prime maximizer exceptions below 1000:', misses)

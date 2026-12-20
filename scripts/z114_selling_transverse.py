"""All-bases transverse path moves on the 53 price-three inputs. Exact integers."""
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path

from z114_selling_lift import add, determinant, inner, reduced, times, unkey


@lru_cache(maxsize=4096)
def roots_of_square_divisors(n):
    return [d for d in range(1, isqrt(n)+1) if n % (d*d) == 0]


def possible_pairs(G, p):
    (a, w, v), (_, b, u), (_, _, c) = G
    # Minimum nontrivial cut in this obtuse superbase.
    least = min(a, b, c, a+b+2*w, a+c+2*v, b+c+2*u, a+b+c+2*(u+v+w))
    limit = (2*p+2)//least
    X, Y, Z = (isqrt(j*limit//p) for j in (a, b, c))
    for i in range(X+1):
        for j in range(-Y if i else 0, Y+1):
            for k in range(-Z if i or j else 0, Z+1):
                if gcd(i, j, k) != 1:
                    continue
                q = ((b*c-u*u)*i*i+(a*c-v*v)*j*j+(a*b-w*w)*k*k
                     + 2*((u*v-c*w)*i*j+(w*u-b*v)*i*k+(w*v-a*u)*j*k))
                if q > limit:
                    continue
                x, y, z, A, B, C = reduced(G, (i, j, k))
                assert A*B-C*C == q
                f, g = -inner(G, x, z), -inner(G, y, z)
                r, s = B*f-C*g, A*g-C*f
                # The in-plane projection of z+I x+J y has norm <= (p+2)/q.
                h, l = isqrt(B*(p+2)), isqrt(A*(p+2))
                for I in range((r-h+q-1)//q, (r+h)//q+1):
                    for J in range((s-l+q-1)//q, (s+l)//q+1):
                        t = add(add(z, x, I), y, J)
                        length = inner(G, t, t)
                        S = q*length-p
                        if 1 <= S <= p+2:
                            yield x, y, t, A, B, C, q, length, S


def moves(G, p):
    assert determinant(*G) == p
    for x, y, z, a, b, k, q, c, S in possible_pairs(G, p):
        for m in roots_of_square_divisors(c):
            for n in roots_of_square_divisors(q):
                if gcd(m, n) != 1:
                    continue
                Q = q//(n*n)*m*m
                if (Q+1) % S:
                    continue
                T, C = (Q+1)//S, c//(m*m)*n*n
                assert S*T*C-S-C == p
                u, v = -inner(G, x, z), -inner(G, y, z)
                W = add(times(x, v), y, -u)
                R = add(times(x, b*u-k*v), y, a*v-k*u)
                choices = []
                for sign in (-1, 1):
                    M = add(times(R, m), W, -sign*n)
                    raw = [times(W, sign*m*n*S), times(M, m), times(z, n*n*S)]
                    g = gcd(m*n*S, *sum(raw, []))
                    index = m*n*S//g
                    cols = [[j//g for j in row] for row in raw]
                    assert abs(determinant(*cols)) == index**3
                    target = [[S, -1, 0], [-1, T, -1], [0, -1, C]]
                    for r in range(3):
                        for s in range(3):
                            assert inner(G, cols[r], cols[s]) == index**2*target[r][s]
                    minors = [V[i]*U[j]-V[j]*U[i] for U in cols for V in cols
                              for i in range(3) for j in range(3)]
                    assert gcd(*minors) == index
                    choices.append((index, cols))
                index, cols = min(choices)
                assert index**2 <= m*m*n*n*S
                yield index, (S, T, C), (q, c, m, n), cols


def main():
    print('p src index path q,c,m,n numerator_columns')
    for line in Path('data/z114/selling/planes.txt').read_text().splitlines():
        kind, p, src, *_ = line.split()
        if kind != 'move':
            continue
        best = min(moves(unkey(src), int(p)), default=None)
        if best is None:
            print(p, src, 'none')
        else:
            index, path, pars, cols = best
            print(p, src, index, ','.join(map(str, path)), ','.join(map(str, pars)),
                  ';'.join(','.join(map(str, col)) for col in cols))


if __name__ == '__main__':
    main()

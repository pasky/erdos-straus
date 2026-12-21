"""Check the seven and five deformations (VOJTAINV §6) at ordinary prime rows.

Use integer polynomial arguments on an auxiliary progression, not giant powers.
The script does not prove completeness on curves or test a height inequality.
"""

from math import gcd, isqrt

from z116_vojtainv_mixed import triples


def div(n, d):
    z, rem = divmod(n, d)
    assert rem == 0 and z > 0
    return z


def lift(h, p, row):
    X, Y, Z = sorted(row, key=lambda a: a % p == 0)
    assert len(set(row)) == 3 and X % p and Z % p == 0
    first_type = (Y % p != 0)
    y, z = (Y if first_type else Y//p), Z//p
    g = gcd(y, z)
    a, b = y//g, z//g
    e = div(X, a*b)
    f = div(g, e)
    k = h*X - p
    denom = h*a*b*e*f*k
    if first_type:
        w = div(b+f, a)
        K = h*e*a*f - p
        denom *= w*K
    else:
        denom *= (h*e*f*a-1) * (h*e*f*b-1)
    assert denom % p
    # No power hypothesis is used in evaluation beyond congruences.
    P = p + p*denom**6
    answers = set()

    def record(E, A, B, F):
        L, C = (P,1) if first_type else (1,P)
        assert gcd(A, B) == gcd(p, E*A*B*F) == 1
        shift = h*E*A*B-P
        assert shift > 0 and shift*F == A+L*B
        assert div(h*E*F*B-1, L) % p
        U, V, W = E*A*B, C*E*F*A, P*E*F*B
        assert h*U*V*W == P*(U*V+V*W+W*U)
        answers.add(tuple(sorted((U,V,W))))

    if first_type:
        record(div(1+P*w, h*b*f), a, b, f)
        for shift, anchor in ((K, f), (k, b)):
            for i in range(3):
                values = [e,a,anchor]
                values[i] = div(P+shift, h*div(e*a*anchor, values[i]))
                E, A, F = values
                record(E, A, div(A+P*F,shift), F)
    else:
        record(div(P+k, h*a*b), a, b, f)
        for B in (a, b):
            A = div(P+k, h*e*B)
            record(e,A,B,div(A+B,k))
            record(e,div(P*f+B, h*e*f*B-1),B,f)
    assert len(answers) == (7 if first_type else 5)
    return first_type


if __name__ == '__main__':
    for h in (4,8):
        n = n1 = n2 = 0
        for p in range(5, 600, 4):
            if any(p % t == 0 for t in range(2, isqrt(p)+1)):
                continue
            n += 1
            for row in triples(h,p):
                if lift(h,p,row):
                    n1 += 1
                else:
                    n2 += 1
        print('h, primes, Type I, Type II, lifts:', h, n, n1, n2, 7*n1 + 5*n2)

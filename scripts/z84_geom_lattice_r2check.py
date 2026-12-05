#!/usr/bin/env python3
"""z84 GEOM_LATTICE R2: exact checks of Props 7, 10, 11 (notes/z84/GEOM_LATTICE.md).
  auto   : Prop 7  - explicit witnesses outside M u C7 for all primes p == 1 (4) below a bound
  marked : Prop 10 - stability of the (sign-unrestricted) marked forms under Gamma_theta ∩ Gamma^0(e) (odd e), on
                     random samples; and the substitution [[1,0],[-2f,1]] : [4fb-1,4b,s] -> [4fd-1,-4d,s] on II_1 rows
  bridge : Prop 11 - index-r dictionary for the CAP_TO_ZERO root equation; (e/p) = -1 on every packet found; the
                     packets with r > 1 whose triple is already integral are counted (r^2 need not be the exact denominator)
"""
import sys, random
from fractions import Fraction as F
from math import gcd
sys.path.insert(0, "scripts")
from z84_geom_lattice_probe import is_prime, jacobi, least_qnr

M = (1, 121, 169, 289, 361, 529)

def auto(P):
    n = 0; cls = {}
    for p in range(5, P, 4):
        if not is_prime(p): continue
        r = p % 840
        inC7 = (p % 24 == 1 and p % 5 in (1, 4) and p % 7 == 6)
        if r in M or inC7: continue
        n += 1
        if p % 8 == 5:                                   # I_2, b=1, m=3
            assert least_qnr(p) == 2 and 9 % 3 == 0 and (3 + p) % 8 == 0; k = "I_2"
        elif p % 3 == 2:                                 # II_1, b=1, A=3
            assert (p + 4) % 3 == 0; k = "II_1(A=3)"
        elif p % 5 in (2, 3):                            # I_5, b=1, m in {3,7}
            m = 3 if p % 5 == 2 else 7
            assert least_qnr(p) == 5 and 21 % m == 0 and (m + p) % 20 == 0; k = "I_5"
        elif p % 7 == 3:                                 # II_1, b=1, A=7
            assert (p + 4) % 7 == 0; k = "II_1(A=7,b=1)"
        elif p % 7 == 5:                                 # II_1, b=2, A=7
            assert (p + 16) % 7 == 0 and (7 + 1) % 8 == 0; k = "II_1(A=7,b=2)"
        else:
            raise AssertionError(p)
        cls[k] = cls.get(k, 0) + 1
    print(f"auto: {n} primes p==1(4) < {P} outside M u C7, all with the explicit witness of Prop 7: {cls}")
    c7 = [r for r in range(840) if r % 24 == 1 and r % 5 in (1, 4) and r % 7 == 6]
    print("auto: C7 classes mod 840:", c7, "; least non-residue is 7 on C7:",
          all(least_qnr(p) == 7 for p in range(5, 200000, 4) if is_prime(p) and p % 840 in c7))

def marked(trials):
    random.seed(9); ok = 0
    for _ in range(trials):
        e = random.choice([1, 3, 5, 7, 9, 11, 15])
        p = random.choice([13, 17, 29, 37, 41, 409, 3361])
        b = random.randrange(1, 40)
        N = e * p + 4 * e * e * b * b                    # A * (e C1) = e p + (B/2)^2 with B = 4eb  =>  A*C1 = p + 4 e b^2
        A = random.choice([d for d in range(1, p + 4 * e * b * b + 1) if (p + 4 * e * b * b) % d == 0])
        C = e * ((p + 4 * e * b * b) // A); B = 4 * e * b
        assert B * B - 4 * A * C == -4 * e * p
        # random element of Gamma_theta ∩ Gamma^0(e): (alpha,beta;gamma,delta), e | beta, == I or S (mod 2)
        while True:
            al, be, ga, de = [random.randrange(-30, 31) for _ in range(4)]
            be *= e
            if al * de - be * ga != 1: continue
            par = (al % 2, be % 2, ga % 2, de % 2)
            if par in ((1, 0, 0, 1), (0, 1, 1, 0)): break
        A2 = A * al * al + B * al * ga + C * ga * ga
        B2 = 2 * A * al * be + B * (al * de + be * ga) + 2 * C * ga * de
        C2 = A * be * be + B * be * de + C * de * de
        assert B2 * B2 - 4 * A2 * C2 == -4 * e * p and B2 % (4 * e) == 0 and C2 % e == 0, (e, p, A, B, C, al, be, ga, de)
        ok += 1
    print(f"marked: {ok} random (form, substitution) pairs: marking 4e|B, e|C preserved by Gamma_theta ∩ Gamma^0(e)")
    # the swap b <-> d: pull back [A,B,C] = [4fb-1, 4b, s] by (X,Y) -> (X, -2fX + Y), i.e. the matrix [[1,0],[-2f,1]]
    from z84_geom_lattice_dict import crit_II
    nsw = 0
    for p in (13, 17, 29, 37, 41, 409, 2521):
        for (e, b, A) in crit_II(p):
            if e != 1: continue
            fpar = (A + 1) // (4 * b); sq = (p + 4 * b * b) // A; d = fpar * sq - b
            al, be, ga, de = 1, 0, -2 * fpar, 1
            B, C = 4 * b, sq
            A2 = A * al * al + B * al * ga + C * ga * ga
            B2 = 2 * A * al * be + B * (al * de + be * ga) + 2 * C * ga * de
            C2 = A * be * be + B * be * de + C * de * de
            assert (A2, B2, C2) == (4 * fpar * d - 1, -4 * d, sq), (p, b, A)
            nsw += 1
    print(f"marked: {nsw} II_1 rows: pull-back by [[1,0],[-2f,1]] sends [4fb-1,4b,s] to [4fd-1,-4d,s]")

def bridge(P):
    """enumerate packets r^2 + 4 e b^2 + p l = 4 e b l t r (gcd(r,2p)=1) for small parameters; check the form, the sum, (e/p)"""
    n = 0; nint = 0; nred = 0
    for p in [q for q in range(13, P, 4) if is_prime(q)]:
        for e in range(1, 40):
            for b in range(1, 25):
                if (e * b) % p == 0: continue
                for r in range(1, 60, 2):
                    if r % p == 0: continue
                    for t in range(1, 30):
                        A = 4 * e * b * t * r - p
                        if A <= 0: continue
                        num = 4 * e * b * b + r * r
                        if num % A: continue
                        l = num // A
                        assert r * r + 4 * e * b * b + p * l == 4 * e * b * l * t * r
                        B, C = 4 * e * b, e * l
                        assert B * B - 4 * A * C == -4 * e * r * r and (A + p) % B == 0 and ((A + p) // B) % r == 0
                        b2 = l * t * r - b
                        assert b2 >= 1
                        assert F(1, e * t * r * b) + F(1, e * t * r * b2) + F(r * r, p * e * b * b2) == F(4, p)
                        assert jacobi(e % p, p) == -1, (p, e, b, r, l, t)
                        # exchange: r' = (4 e b^2 + p l)/r is an integer and gives another packet with the same (e,b,l,t)
                        assert (4 * e * b * b + p * l) % r == 0 and (4 * e * b * b + p * l) // r == 4 * e * b * l * t - r
                        n += 1; nint += (r == 1)
                        if r > 1 and (p * e * b * b2) % (r * r) == 0: nred += 1   # triple already integral
    print(f"bridge: {n} packets (primes p==1(4) < {P}), {nint} with r=1, {nred} with r>1 but an integral triple; "
          f"form [4ebtr-p, 4eb, el] has disc -4e r^2, r | (A+p)/B, the triple sums to 4/p, r' = 4eblt - r, and (e/p) = -1 in every case")
    # R2 review counterexample: r = 3 but the triple is integral
    p, e, b, r, l, t = 173, 5, 3, 3, 27, 1
    assert r * r + 4 * e * b * b + p * l == 4 * e * b * l * t * r
    b2 = l * t * r - b
    assert (e * t * r * b, e * t * r * b2, F(p * e * b * b2, r * r)) == (45, 1170, 22490)
    print("bridge: (p,e,b,r,l,t) = (173,5,3,3,27,1) satisfies (i) with r = 3 and gives the integral triple (45, 1170, 22490)")
    # the two CAP_TO_ZERO examples
    for (p, e, l, t, b, r) in ((2521, 38, 7, 1, 1, 17), (26881, 11, 15, 611, 15 * 611 - 1, 1)):
        assert r * r + 4 * e * b * b + p * l == 4 * e * b * l * t * r and jacobi(e % p, p) == -1
    print("bridge: CAP_TO_ZERO examples 2521 (k=38,l=7,t=a=1,r=17) and 26881 (k=11,l=15,t=611,a=15t-1,r=1) satisfy (1); (k/p) = -1 at both")

if __name__ == "__main__":
    {"auto": lambda: auto(int(sys.argv[2])), "marked": lambda: marked(int(sys.argv[2])), "bridge": lambda: bridge(int(sys.argv[2]))}[sys.argv[1]]()

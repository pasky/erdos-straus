"""Independent replay for REVIEW_MODEL_OPUS2 (z109 MODEL at 4b5acd88e).

A. Ordinary brute force of the two exclusions (EVIDENCE in Z only; says nothing about U):
   (G): n,d odd >0, n+d=4tu (t,u>0), (d,t)=1, -t square mod d.
   R1 §3: then -t is NOT a square mod n (no coprimality of n,d imposed).
   R2 §6: if n≡1 (4) then t is NOT a square mod n (no coprimality imposed).
B. Exact rational identity check of the §3 and §6 gluing Grams (closed forms of entries,
   determinants, characteristic squares) for random parameters, WITHOUT the congruences.
C. Actual integral instances of the §6 construction in Z with n≡3 (4) (where (G)+root can
   exist), including g=(n,d)>1: Gram integral, det -1, char square ≡ signature (8).
   This tests that the §6 gluing needs no (n,d)=1 normalization.
"""
from fractions import Fraction as Fr
from math import gcd
import random, itertools

def sqset(m):
    return {(x * x) % m for x in range(m)} if m > 1 else {0}

LIM = 600
SQ = {m: sqset(m) for m in range(1, LIM + 1)}

def issq(a, m):
    return (a % m) in SQ[m]

# ---------- A
hyp = viol3 = viol6 = hyp6 = hypg = 0
for n in range(1, LIM + 1, 2):
    for d in range(1, LIM + 1, 2):
        s = n + d
        if s % 4:
            continue
        q = s // 4
        for t in range(1, q + 1):
            if q % t or gcd(d, t) != 1:
                continue
            if not issq(-t, d):
                continue
            hyp += 1
            if gcd(n, d) > 1:
                hypg += 1
            if issq(-t, n):
                viol3 += 1
            if n % 4 == 1:
                hyp6 += 1
                if issq(t, n):
                    viol6 += 1
print(f"A: (G) instances n,d<={LIM}: {hyp} (with gcd(n,d)>1: {hypg}); n≡1(4): {hyp6}")
print(f"A: violations of §3 (-t square mod n): {viol3}; of §6 (t square mod n, n≡1(4)): {viol6}")

# ---------- B
def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

def T(A):
    return [list(r) for r in zip(*A)]

def det(M):
    M = [[Fr(x) for x in r] for r in M]
    n = len(M); D = Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            M[c], M[p] = M[p], M[c]; D = -D
        D *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            M[r] = [M[r][j] - f * M[c][j] for j in range(n)]
    return D

def sig(M):
    # signature via LDL over Q (generic random inputs; pivots nonzero checked)
    M = [[Fr(x) for x in r] for r in M]
    n = len(M); pos = neg = 0
    for c in range(n):
        if M[c][c] == 0:
            j = next((j for j in range(c + 1, n) if M[j][j] != 0), None)
            if j is not None:  # symmetric swap c<->j
                M[c], M[j] = M[j], M[c]
                for r in M:
                    r[c], r[j] = r[j], r[c]
            else:
                j = next((j for j in range(c + 1, n) if M[c][j] != 0), None)
                if j is None:
                    continue  # zero row/col: contributes 0
                # x_c += x_j (congruence), new M[c][c] = 2 M[c][j] + M[j][j] = 2 M[c][j] != 0
                M[c] = [M[c][i] + M[j][i] for i in range(n)]
                for r in M:
                    r[c] = r[c] + r[j]
        piv = M[c][c]
        assert piv != 0
        pos += piv > 0; neg += piv < 0
        for r in range(c + 1, n):
            f = M[r][c] / piv
            M[r] = [M[r][j] - f * M[c][j] for j in range(n)]
    return pos - neg

random.seed(109)
okB = 0
for _ in range(3000):
    t = random.randint(1, 40); u = random.randint(1, 40)
    n = random.randrange(1, 4 * t * u, 2)
    d = 4 * t * u - n
    h = random.randint(-50, 50); k = random.randint(-50, 50); z = random.randint(-50, 50)
    # §6
    A = [[n, 0, 0, 0], [0, -d, 0, 0], [0, 0, -n * t, -n], [0, 0, -n, -4 * u]]
    v = [0, 0, -1, t]
    X = [Fr(1, n), 0, Fr(h, n), 0]
    Y = [0, Fr(1, d), Fr(-k, d), Fr(k * t, d)]
    P = T([X, Y, [0, 0, 1, 0], [0, 0, 0, 1]])
    G = mat_mul(mat_mul(T(P), A), P)
    exp = [[Fr(1 - t * h * h, n), 0, -h * t, -h], [0, Fr(-(1 + t * k * k), d), 0, -k],
           [-h * t, 0, -n * t, -n], [-h, -k, -n, -4 * u]]
    assert G == [[Fr(x) for x in r] for r in exp], (n, d, t, u)
    assert det(P) == Fr(1, n * d) and det(A) == -(n * d) ** 2 and sig(A) == -2
    w = [1, 1, 0, t]
    Aw = [sum(A[i][j] * w[j] for j in range(4)) for i in range(4)]
    assert all((Aw[i] - A[i][i]) % 2 == 0 for i in range(4))
    Aww = sum(w[i] * Aw[i] for i in range(4))
    assert Aww == n - d - 4 * u * t * t and (Aww - (-2 * d)) % 8 == 0
    # §3
    B3 = [[4 * t, n, 0], [n, n * u, 0], [0, 0, n * d]]
    if gcd(n, 4 * t) == 1:
        vv = [-n, 4 * t, 0]
        Gv = [Fr(vv[0], n * d), Fr(vv[1], n * d), Fr(2 * z, n * d)]
        a, b = 1, 0  # f=(a,b,0) with -n*b-4t*a = ±1 via ext gcd
        def eg(x, y):
            if y == 0:
                return (x, 1, 0)
            g_, s_, t_ = eg(y, x % y); return (g_, t_, s_ - (x // y) * t_)
        g_, s_, t_ = eg(n, 4 * t)  # s n + t_ 4t = 1 ; det[[−n,s'],[4t,t'']] = −n t'' − 4t s'
        f = [-t_, -s_, 0]
        assert -n * f[1] - 4 * t * f[0] in (1, -1)
        P3 = T([Gv, f, [0, 0, 1]])
        G3 = mat_mul(mat_mul(T(P3), B3), P3)
        assert G3[0][0] == Fr(4 * (t + z * z), n * d) and G3[0][2] == 2 * z
        assert G3[0][1] == f[1]
        assert abs(det(P3)) == Fr(1, n * d) and det(B3) == (n * d) ** 2
        w3 = [u, 0, 1]
        Bw = [sum(B3[i][j] * w3[j] for j in range(3)) for i in range(3)]
        assert all((Bw[i] - B3[i][i]) % 2 == 0 for i in range(3))
        assert (sum(w3[i] * Bw[i] for i in range(3)) - 7) % 8 == 0
    okB += 1
print(f"B: closed forms / det / char squares verified on {okB} random parameter sets")

# ---------- C: real integral §6 instances in Z (necessarily n≡3 (4)); include gcd(n,d)>1
def inv(a, m):
    return pow(a, -1, m) if m > 1 else 0

cnt = cntg = 0
for n in range(1, 200, 2):
    for d in range(1, 200, 2):
        if (n + d) % 4:
            continue
        q = (n + d) // 4
        for t in range(1, q + 1):
            if q % t or gcd(d, t) != 1:
                continue
            u = q // t
            if not issq(-t, d) or not issq(t, n):
                continue
            assert n % 4 == 3 or n == 1 and False
            s = next(x for x in range(n) if (x * x - t) % n == 0) if n > 1 else 0
            r = next(x for x in range(d) if (x * x + t) % d == 0) if d > 1 else 0
            h = inv(s, n) if n > 1 else 0
            k = (r * inv(t, d)) % d if d > 1 else 0
            assert (t * h * h - 1) % n == 0 and (t * k * k + 1) % d == 0
            G = [[(1 - t * h * h) // n, 0, -h * t, -h], [0, -(1 + t * k * k) // d, 0, -k],
                 [-h * t, 0, -n * t, -n], [-h, -k, -n, -4 * u]]
            assert det(G) == -1 and sig(G) == -2
            # characteristic vector of G itself: solve over F2 by brute force, then check square ≡ sig (8)
            diag = [G[i][i] % 2 for i in range(4)]
            for cvec in itertools.product((0, 1), repeat=4):
                if all((sum(G[i][j] * cvec[j] for j in range(4)) - diag[i]) % 2 == 0 for i in range(4)):
                    sq = sum(cvec[i] * G[i][j] * cvec[j] for i in range(4) for j in range(4))
                    assert (sq - (-2)) % 8 == 0, (n, d, t, u, sq)
                    break
            else:
                raise AssertionError("no characteristic vector")
            cnt += 1; cntg += gcd(n, d) > 1
print(f"C: integral §6 gluings in Z (n≡3 (4)): {cnt}, of which gcd(n,d)>1: {cntg}; all unimodular, sig -2, char square ≡ -2 (8)")

# ---------- D: reviewer's extension (not claimed by MODEL): diag(p,q,-pq) gluing.
# If a^2 q ≡ 1 (p) and b^2 p ≡ 1 (q) (i.e. q square mod p, p square mod q; p,q odd coprime),
# X=(e1+a e3)/p, Y=(e2+b e3)/q, e3 is unimodular, signature 1, char w=(1,1,1) with w^2=p+q-pq.
# p+q-pq ≡ 1 (8) iff not p≡q≡3 (4). Check: integral instances all have char square ≡ 1 (8); none with p≡q≡3 (4).
cntD = bad = 0
for p in range(3, 300, 2):
    for q in range(3, 300, 2):
        if gcd(p, q) != 1 or not issq(q, p) or not issq(p, q):
            continue
        if p % 4 == 3 and q % 4 == 3:
            bad += 1
            continue
        s = next(x for x in range(p) if (x * x - q) % p == 0); a = inv(s, p)
        s2 = next(x for x in range(q) if (x * x - p) % q == 0); b = inv(s2, q)
        G = [[(1 - a * a * q) // p, -a * b, -a * q], [-a * b, (1 - b * b * p) // q, -b * p], [-a * q, -b * p, -p * q]]
        Aold = [[p, 0, 0], [0, q, 0], [0, 0, -p * q]]
        P = T([[Fr(1, p), 0, Fr(a, p)], [0, Fr(1, q), Fr(b, q)], [0, 0, 1]])
        assert mat_mul(mat_mul(T(P), Aold), P) == [[Fr(x) for x in r] for r in G]
        assert det(G) == -1 and sig(G) == 1 and (p + q - p * q - 1) % 8 == 0
        cntD += 1
print(f"D: diag(p,q,-pq) gluings p,q<300 with mutual squares: {cntD}, all sig 1 and char square ≡ 1 (8); p≡q≡3(4) mutual-square pairs: {bad}")

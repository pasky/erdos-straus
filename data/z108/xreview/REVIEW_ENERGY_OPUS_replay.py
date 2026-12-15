"""Independent reviewer replay for notes/z108/ENERGY.md (6869f0d8b).

Written without reusing scripts/z108_energy.py.  Checks ordinary arithmetic only:
(a) Gauss/Jacobi split step by brute-force 4p=T^2+3V^2 enumeration,
(b) the factorial floor, (c) the gcd(X,s!) step dichotomy by valuations,
(d) Pell clock: every bounded Pell solution is a power (brute force), residue (4),
(e) the 3-adic wrong-power residues of §5, (f) the elliptic sub-power register on
y^2=x^3-2 with generator (3,5) and the resulting effective onset of the cutoff m.
"""
from fractions import Fraction
from math import comb, factorial, gcd, isqrt, log, sqrt


def primes(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b'\0\0'
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]


def check_split(P):
    cnt = 0
    for p in P:
        if p % 3 != 1:
            continue
        h = (p - 1) // 3
        b = 1
        for i in range(h + 1, 2*h + 1):
            b = b * i % p
        b = b * pow(factorial(h) % p, -1, p) % p  # binom(2h,h) mod p
        reps = [T for T in range(-2*isqrt(p) - 1, 2*isqrt(p) + 2)
                if (4*p - T*T) > 0 and (4*p - T*T) % 3 == 0
                and isqrt((4*p - T*T)//3)**2 == (4*p - T*T)//3]
        good = [T for T in reps if (T + b) % p == 0]
        assert good, p
        # the program's two representatives of -b in (-p,p]
        cand = {(-b) % p, (-b) % p - p}
        assert any(T in cand for T in good), p
        for T in good:
            V = isqrt((4*p - T*T)//3)
            assert 0 < V < p
            z = T * pow(V, -1, p) % p
            assert (z*z + 3) % p == 0
        cnt += 1
    return cnt


def check_factorial():
    cnt = 0
    for i in range(1, 11):
        t0 = i**(i + 3)
        for t in (t0, t0 + 1, 2*t0 + 7, 3*t0 + 1, 10*t0 + 3):
            assert t**i // comb(t, i) == factorial(i)
            B = 1 << (t + 1) if t < 2000 else None
            if B:
                assert (B + 1)**t // B**i % B == comb(t, i)
            cnt += 1
    return cnt


def vq(n, q):
    k = 0
    while n % q == 0:
        n //= q; k += 1
    return k


def check_gcd_steps(Xmax, smax):
    """For X odd, 3 not| X: e=gcd(X,s!), d=gcd(X,(s-1)!) -> e|d^2, or s prime, s|X, e=s*d."""
    cnt = 0
    PS = primes(smax)
    for X in range(1, Xmax, 2):
        if X % 3 == 0:
            continue
        d = 1; f = 1
        for s in range(2, smax + 1):
            f *= s
            e = gcd(X, f)
            if (d*d) % e:
                assert s in PS and X % s == 0 and e == s*d and gcd(s, d) == 1, (X, s)
            elif e != d:
                assert s not in PS or X % s, (X, s)  # nontrivial change only at composite s
            d = e
            cnt += 1
    return cnt


def check_pell():
    cnt = 0
    for c in range(3, 40):
        D = c*c - 1
        N = 10**12
        sols = []
        # brute force over y: all (x,y), y>=0 with x^2-Dy^2=1, x<=N
        ymax = isqrt((N*N - 1)//D) + 1
        if ymax > 3 * 10**5:
            ymax = 3 * 10**5
        for y in range(ymax):
            x2 = D*y*y + 1
            x = isqrt(x2)
            if x*x == x2 and x <= N:
                sols.append((x, y))
        # recurrence powers
        pw = []; x, y = 1, 0
        while x <= N and y < ymax:
            pw.append((x, y)); x, y = c*x + D*y, x + c*y
        assert sols == pw, c
        for r, (x, y) in enumerate(pw):
            assert x % (c - 1) == 1 % (c - 1) and y % (c - 1) == r % (c - 1)
        cnt += len(pw)
    # residue (4): odd M, b coprime, 2bc=b^2+1 mod M
    for M in (15, 21, 35, 45, 77, 81, 243):
        for b in range(1, 60):
            if gcd(b, M) != 1:
                continue
            c0 = (b*b + 1) * pow(2*b, -1, M) % M
            c = M + c0
            D = c*c - 1
            x, y = 1, 0
            for k in range(12):
                assert (x + (b - c)*y) % M == pow(b, k, M)
                x, y = c*x + D*y, x + c*y
                cnt += 1
    return cnt


def check_wrong_power():
    out = []
    for v in range(2, 13):
        M = 3**v
        c = M + 5 * pow(4, -1, M) % M
        assert M <= c < 2*M and (4*c - 5) % M == 0 and (c - 1) % 3
        g = pow(4, c - 1, M)
        orb = set(); a = 1
        for _ in range(3**(v - 1)):
            orb.add(32 * a % M); a = a * g % M
        assert orb == {u for u in range(M) if u % 3 == 2}, v
        w = next(w for w in range(3**(v-1)) if pow(2, 5 + 2*(c-1)*w, M) == M - 1)
        r = 5 + 2*(c - 1)*w
        # the B-power (c+sqrt D)^r mod L=M(c-1) has y=5, x=1 mod c-1 and residue M-1
        L = M*(c - 1); D = c*c - 1
        def mul(p, q):
            return ((p[0]*q[0] + D*p[1]*q[1]) % L, (p[0]*q[1] + p[1]*q[0]) % L)
        res, base, e = (1, 0), (c, 1), r
        while e:
            if e & 1:
                res = mul(res, base)
            base = mul(base, base); e >>= 1
        rx, ry = res
        assert rx % (c - 1) == 1 and ry % (c - 1) == 5 and (rx + (2 - c)*ry) % M == M - 1
        out.append((v, w))
    return out


# --- elliptic register on E: y^2 = x^3 - 2 ---
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2:
        if y1 + y2 == 0:
            return None
        lam = 3*x1*x1 / (2*y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam*lam - x1 - x2
    return (x3, lam*(x1 - x3) - y1)


def H(P):
    if P is None:
        return 1
    return max(abs(P[0].numerator), P[0].denominator)


def check_elliptic(K=70):
    G = (Fraction(3), Fraction(5)); Gm = (G[0], -G[1])
    pts = [None, G]
    for k in range(2, K + 2):
        pts.append(add(pts[-1], G))
    rows = []
    for k in range(2, K + 1):
        Q = pts[k]
        lh = log(H(Q))
        A = max(2, max(H(add(Q, G)), H(add(Q, Gm))) // H(Q))
        rows.append((k, lh, log(A), log(A) / sqrt(lh)))
    kappa = rows[-1][1] / rows[-1][0]**2
    return rows, kappa


def onset(kappa, ratio):
    """log A ~ ratio*sqrt(log n); r ~ log n / log(2A); t=r^(1/4). Return log n needed for t>=T."""
    res = {}
    for m, T in ((1, 2), (2, 2**5), (5, 5**8), (11, 11**14)):
        # r = L/(ratio*sqrt(L)+log2) >= T^4 ; solve roughly L = (ratio*T^4)^2
        L = (ratio * T**4)**2
        res[m] = L
    return res


if __name__ == '__main__':
    P = primes(30000)
    print('split primes p=1 mod 3 <=30000 (brute-force T,V):', check_split(P))
    print('factorial/binomial floors:', check_factorial())
    print('gcd(X,s!) dichotomy cells (X<60000 odd, 3 not|X, s<=40):', check_gcd_steps(60000, 40))
    print('Pell clock checks:', check_pell())
    print('wrong-power (v,w):', check_wrong_power())
    rows, kappa = check_elliptic()
    print('E: y^2=x^3-2, log H(kP)/k^2 at k=70: %.5f' % kappa)
    for k, lh, la, q in rows[::10] + [rows[-1]]:
        print('  k=%3d logH=%9.2f logA=%7.2f logA/sqrt(logH)=%.4f' % (k, lh, la, q))
    ratio = rows[-1][3]
    for m, L in onset(kappa, ratio).items():
        print('cutoff m>=%d needs t>=..., log n ~ %.3g' % (m, L))

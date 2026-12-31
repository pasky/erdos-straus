# REVIEW — z136 GAUGE (`notes/z136/GAUGE.md` at `034fae348`), Opus hostile cross-lab review

Reviewer: Claude Opus (Pi side agent z136-rgauge). Author: Astra. Target: `git show 034fae348:notes/z136/GAUGE.md`
(292 lines, the whole diff `fe0055107..034fae348`; no scripts or data in that diff). Scope assigned: §§0–4 and §8
(short-word tests, affine trichotomy, endpoint labels, record scope), main deductions line by line, plus replays.

**Verdict: ACCEPT-WITH-FIXES** (form and labelling fixes only; no substantive flaw found in §§0–4, 8).
**Triage agreed:** BARRIER-SCOPED, STATUS delta none. No CLAIMED proof of ES; the note is correctly scoped as a
method obstruction on constructed soluble primes.

## 1. Coverage (exactly what was and was not checked)

Checked by hand, line by line:
* §1 exit: the three budgets `Z`, their integrality at `p≡1 (8)`, `R≡3 (4)`; sufficiency of `w≡−1 (R)`, `B(w)|Z`, and the
  converse (`R d i j = Z(i+j)` ⇒ `ij|Z`, `R|i+j`). The converse needs `(R,Z)=1`; this holds on all three faces since
  `0<R<p` (`(R,p+R)=(R,pR+1)=(R,(R+1)/4)=1`). The repeated-root form `r²≡−M`, `B(r)²B(M)|Z` ⇒ `B(w)|Z` for `w=r²/M`.
* §2 in full: X without p (`R|4dAu²−B`, size `O(H³)`, `D/A=4dut−1`), X and S with p (the two ET substitutions
  `R(u+t)=v(4du²+1)`, `R(v+t)=u(p+4dv²)` and the resulting Type I / Type II equations), the `Av=Bu` branch and
  `(u,v,t)=(A,B,D)/j` (needs `B>0`, automatic there), the four "large u / large v" congruences
  (`4du²+1`, `B²+4dA²v²`, `A−4dBu²`, `4dAv²−B`) including their signs and sizes, the II2 (other orientation) and II3
  periods (`4dve=BD/(A²v)` divides `BD`). Y: `k=(4du²+1)/R`, identity (2), the vanishing branch
  (`Ak²−Bk+D=0`, `u|A`, `t|D/k`, I2 period `4utk|4AD`), `k≤p+2/R`, `t/u≪H/k`, `u≫√X/H`, `dt≪H√X`, the identity
  `Ad(u−v)²=ER²+BR−A`, `E<0` impossible, `E=0` count, the Pell-type identity `(2ER+B)²−4AdE(u−v)²=B²+4AE` and the
  ideal/unit count giving `X^{1/2+o(1)}H⁴`. The Consequence paragraph (`R>H(R)` ⇒ (1) with `1≤A≤D`; small `R≤H` on S
  gives II2 at period R). Period sizes `≤4H²` and prime support in `2ABD` for every forced case.
* §3: splitting formula (3), the block identity `uvR=v′u′p+v′u′(iu+vj)−uv(i′u′+v′j′)`, coefficient bound `4T⁴`, the
  derivation of (3a), `0<B/A<2uv` via `iv′−vi′=K(P₀⁻)` (I re-derived this from the minus-continuant determinant
  identity `K(P)K(⁻P⁻)−K(P⁻)K(⁻P)=−1`), `Y≥p/T`, `h≤T`, `w≤2T²`, `hw<2T³`; (3b) both branches, including
  `K(P₀⁻)/K(P₀)≤n/(n+1)` (induction with digits ≥2), the contradiction `v≥ℓ²/(1+T^.03)>T`, and `ℓ²|B`, `ℓ∥A`;
  consecutive-record cross products (`x_{k+1}y_k−x_ky_{k+1}=p`), the off-b case (multiply (3a) by a factor ≤T), the
  across-b labels `iu`, `vj`, `iu+vj=buv−p` and their membership in 𝓡 via `ℓ|R` or `ℓ|p+R`.
* §4 (hand, at exponent/interface level): choice of ℓ (`∑N(n)/n≤T^.1`: constant `2^1.05(ζ(1.05)−1)≈40.5`, so the
  word sum is `T^{.05+.0185}`), uniqueness of the ℓ-divisor, the length-`≤r` union bound, the `hw<T^.8` exclusion and
  its consequences `R≥T^.8`, `hw≥T^.8`; the length-`≤T^.03` argument (convergent bound `|ik−hv|<v/(Mk)`, count
  `O(v log v/M)`); the form count `≤L^.08`; the τ-moment (6); pin compatibility (f-multiples in D,P have both variables
  in classes with least representative `≫f`; `2w=3h`, `w=2h` only at `hw=6,2<T^.8`); the energy exponents
  (ET: `t=log 4f²≈2L^a`, weighted `t⁴=o(L)` iff `a<1/4`; D,P: `t=2L^b`, weighted `t³=o(L)` iff `b<1/3`);
  probe sums (`k^{−.98}≤f^{−.784}`; `k≥s/(2T)` whether `s|dc` or `s|k`; `max(d,c)≥s^{.3}`; pinned cost
  `L^{O(1)}r₀s^{−1.28}≤f^{−.2}` in all three pin patterns); `log W≪T+o(L)`.
* §8 in full: `d=(f+1)/24`, `4|d`, the Type II tuple `a=3,c=2` with `e=(3+b′)/2` and II2 period exactly f, the label
  `R=8b′d−1=((2(f+1)/3)p+1)/f`, `R≡7 (8)`, `χ(R)=χ(f)=(−3/2 | f)=−1` (f≡7 (8), f≡2 (3)), `2p+b′=3R`, the S payment
  `w=2p/b′`, `M=2b′/p≡−4 (R)`, `4B(M)=8b′p | Z=2pb′d`, the HJ digits of `p/f` and their reversal for `p/R`, the g
  word `[(p+2)/g,(g+1)/2,2]`, `χ(g)=−1`, and the (★) witness. Also: the planted label has **intrinsic** signed height
  exactly f (a representation with `|u|,v<f` would give `v=fu` from `|v−fu|<p`, impossible), so "exactly f" is the
  lower bound of Thm part 3 plus a trivial upper bound.

Not checked (assumed at interface): §§5–7 (multiscale/Bonferroni sieve, (8), switch bound (9), §6 split counting and
probe removal, §7 CLASP coincidences), the internal BYPASS §§6–8 energy machinery (multiscale lemma, (10)–(13)), the
BLIND safe law, STEER §4 transfer, CLASP §§1–2.4, the cylinder estimate (5) beyond its statement, and the ET
"seven charts" list of z78 WILD_ES §6 beyond the five rows used. Hence Thm part 1 at small labels `R≤T` on X,Y and all
of part 4's gcd conclusion are verified here only as far as their §3–4 inputs go.

## 2. Independent replays (EVIDENCE only; all `mktemp -d`, `ulimit -v 2000000`, one process, ≤40 s each)

1. **§2 affine trichotomy, exhaustive on small instances** (script A below). For each prime `p≡1 (8)` in the range,
   every label `R≡B/D (p)`, `1≤D≤H`, `0<|B|≤H`, `(B,D)=1`, `R≡3 (4)`, `R>H`: all coprime `(i,j)`, `ij|Z`, `R|i+j` on
   X, S, Y were enumerated from the full factorization of Z, each hit classified by §2's case split and the predicted
   identity, ET congruence, period `≤4H²` and prime support `⊂ primes(2ABD)` checked.
   * `H=5`, 150 primes from `10^7`: 1,250 labels; X 190 hits (83 II2, 107 I4), S 260 (177 II1, 83 II3), Y 83 (all
     I2 vanishing branch). 0 violations.
   * `H=8`, 1,500 primes `10^9…1.000123·10^9`: 30,074 labels; X 3,233 (1,231 II2, 2,002 I4), S 4,367 (2,872 II1,
     264 II2, 1,231 II3), Y 981 (all I2). **0 violations, 0 Y-exceptional hits**, no S hit without p, no X-with-p hit
     outside `Av=Bu`. Identity (2) asserted at every Y hit. (This tests the pointwise X/S lemma and the Y vanishing
     branch; it cannot test the `O(X^.56)` exceptional count, of which no instance occurred.)
2. **§3 identities** (script B): 3,000 random digit words (length 2–12, digits ≥2, some up to 50), every pivot and
   every proper block containing it (351,932 blocks): (3), the block identity, `0<B<2uvA`, `iv′−vi′=K(P₀⁻)`,
   `v(1+n)≥K(P₀)v′`, `K(P₀⁻)(n+1)≤nK(P₀)`, consecutive cross products `=p`. All pass. On 40 random primes
   `3000<p<20000` and random Q: `Qx≡y (p)` at every cut, and every reduced positive `Q≡u/v`, `uv<p` (267 pairs) is a
   cut (FREE §1). HJ length `≤1+` ordinary CF digit sum on 36,600 pairs (§4's DEDEKIND input): 0 violations.
3. **§8 endpoint** (script B): `f=191≡−1 (96)`, `g=199≡7 (8)`, `p=114,599,521≡1 (840)` by CRT with (4).
   `χ(R)=χ(f)=χ(g)=−1`; exact rational check of `4/p=1/(p(R+1)/4)+1/y+1/z` with `w=2p/b′`; `M≡−4`, `8b′p|Z`;
   `p/f=[599998,2,33,2,2]`, `p/R=[2,2,33,2,599998]` (reversal), `p/g=[575877,100,2]`, `100≡0 (4)`, (★) witness
   `4·2·B·C−2−B=p` with `C=(g+1)/8`. This is an illustration of the planted identities only; the small p does **not**
   satisfy the base exclusions, so minimality is not tested.

## 3. Findings

No mathematical error found in §§0–4, 8. Every sharp numeric condition I tested holds; several hypotheses are
stronger than used (harmless). Points of challenge and the author's position on each:

* **Record scope (part 2) is right and well-pinned.** All blocks of a word with a positive record `u,v≤T` either
  contain the pivot b (then affine with coefficients `≤4T⁴<f`) or lie inside P or W (continuant `≤T`). Hence "no
  bound on intermediate lengths" is genuine. The note correctly does **not** extend this to `−u/v` (signed height)
  records, nor to small positive integer labels on X,Y below f (part 3 says so).
* **Y is not pointwise.** Parts 1 and 3 on Y hold only after deleting `O(X^.56)` primes (§2) — stated correctly in §2
  and §6. The §0 Result sentence "No negative label ... pays on X,Y,S" is true *on the constructed primes* (they are
  chosen after the deletion); fine as is.
* **"Least H on S is exactly f"** rests on the base exclusion of every ET atom of period `≤4f²` supported below f;
  the planted label has intrinsic height exactly f (my hand proof in §1). Correct. The "least seven-chart period f"
  is consistent (every period `<f` is supported below f).
* **"Least H₊ of a negative word of length ≤3 is g"** imports BYPASS §7's D,P menus with the Jacobi filter. With the
  GAUGE sign profile (all primes `≤2T` except ℓ positive), D,P atoms whose odd part avoids ℓ are automatically false,
  so there is no forced conflict with the profile; the f pin is reversed relative to BYPASS (`−3/2` instead of
  `−2/3`) and the compatible f-multiple mass `≪(log g)²/f²` is re-derived correctly.
* **(3b) and the length ceiling.** The case `ℓ|A` really needs the `T^.03` length bound (to get `v≥ℓ²/(n+1)>T`); the
  note arranges it in §4 with probability `1−o(1)`. Correct.
* **Dependence on internal unrefereed machinery.** Everything quantitative in §4 is BYPASS §§6–8 + BLIND + STEER at
  interface level, with *modifications* (ET menu extended from "period `<f`" to "period `≤4f²` supported below f",
  extra form-avoidance at `2T<l≤Y₀`, deeper fixed precision, new probes). The exponent budget survives these changes
  (checked above), but the BYPASS reviews B–D did not cover them; the Label should say the modifications are new and
  covered only by this note's own argument.

## 4. Required fixes (by location)

1. **§1 Theorem, §8 (★ undefined).** "with ★" is never defined in GAUGE. Add: "(★) = `R(p)≥1`, the `c=1` Type II
   line (FRONTIER §2.1); here supplied by the g pin at `(a,c,d)=(2,1,(g+1)/8)` (BYPASS §7)".
2. **§0 Label (missing inputs).** Add the inputs actually used: [Z68_SIGN](../../Z68_SIGN.md) Lemma 1 (§3),
   [DEDEKIND_ES](../../DEDEKIND_ES.md) §2 (§4 length bound), [TRYHARD](../z113/TRYHARD.md) §2 (NF1, §6),
   [MESHES](../z135/MESHES.md) §§1–3, 5 (upper square, elimination table, §§5–6) and z122 WILD2 §4. Say explicitly
   that the §2 Y count is self-contained and does **not** use LOGJAM §6, which lies in LOGJAM's (HL)-conditional
   part — replace "This uses the inverse-face count of … LOGJAM §6" by "compare …", to protect "No GRH or prime tuple
   hypothesis". Also note in the Label that the BYPASS §4 modifications (extended ET menu, form avoidance, probes)
   are argued only here.
3. **§3, "This proves the block assertions from parts 1 and 3."** Should read "the block assertions of part 2 (using
   parts 1 and 3)".
4. **§2 first paragraph, "Here `B≠0` by eligibility."** The reason is `0<R<p` and `1≤D<p` (`p∤DR`), not
   eligibility.
5. **§4 parameters, `a>.18`.** Unexplained; the only stated use (§6, `L f^{−.1}/V=o(1)` with
   `log(1/V)≪L^{.08}log L`) needs only `a>.08`. Either cite the step needing .18 or relax/annotate.
6. **Thm part 4, "Such Y are `≥p/(2T)`".** §3 proves `Y≥p/T`; harmless, but align.
7. **§0 Review** must be updated with this and any companion review (§§5–7 still need their own hostile check).

Optional: in §8 add the one-line proof that the planted label has intrinsic height exactly f (§1 above), so the
reader sees which half of "exactly f" is the construction.

## 5. Falsifier screens

F1–F4 table read and agreed: no statement at squares, 8/131, 8/241, 105, 4545, 409, 2521, 3361; all conclusions are
at constructed primes. Gap paragraph (§8) is honest: small pieces of large cut entries, words without short positive
records, unforced small integer X/Y labels remain open. Ordinary ES remains open.

## Appendix: replay scripts (copy to a fresh `mktemp -d`)

Run: `ulimit -v 2000000; timeout 45 uv run --offline --no-project --with sympy python s2.py 8 1000000000 1500`
(script A) and `timeout 45 uv run --offline --no-project --with sympy python s38.py` (script B).

### Script A (`s2.py`)
```python
import sys, math, itertools
from sympy import factorint, isprime, nextprime, primefactors

def pairs(fac):
    # all coprime ordered (i,j) with ij | Z, fac = dict prime->exp
    items = list(fac.items())
    res = [(1, 1)]
    for q, e in items:
        new = []
        for (i, j) in res:
            new.append((i, j))
            for a in range(1, e + 1):
                new.append((i * q**a, j))
                new.append((i, j * q**a))
        res = new
    return res

def supp_ok(m, A, B, D):
    allowed = set(primefactors(2 * A * abs(B) * D))
    return set(primefactors(m)) <= allowed

stats = {}
def bump(k):
    stats[k] = stats.get(k, 0) + 1

viol = []
Hm = int(sys.argv[1]); p0 = int(sys.argv[2]); np_ = int(sys.argv[3])
p = p0; cnt = 0
while cnt < np_:
    p = nextprime(p)
    if p % 8 != 1:
        continue
    cnt += 1
    for D in range(1, Hm + 1):
        Dinv = pow(D, -1, p)
        for B in range(-Hm, Hm + 1):
            if B == 0 or math.gcd(abs(B), D) != 1:
                continue
            R = B * Dinv % p
            if R % 4 != 3 or R <= Hm:
                continue
            A = (D * R - B) // p
            assert D * R == A * p + B and 1 <= A <= D
            bump('labels')
            H = Hm; per_bound = 4 * H * H
            # face X
            N = (p + R) // 4
            fac = factorint(N); fac[p] = 1
            seen = set()
            for (i, j) in pairs(fac):
                if (i + j) % R or frozenset((i, j)) in seen:
                    continue
                seen.add(frozenset((i, j)))
                bump('X hits')
                if i % p and j % p:
                    u, v = min(i, j), max(i, j); d = N // (u * v); t = (u + v) // R
                    m = 4 * d * u * t - 1
                    ok = (B == 4 * d * A * u * u and D == A * m and (p * t + u) % m == 0
                          and m <= per_bound and supp_ok(m, A, B, D))
                    bump('X noP II2 ok' if ok else 'X noP VIOL')
                    if not ok: viol.append(('X0', p, R, A, B, D, i, j))
                else:
                    if i % p == 0: u, v = i // p, j
                    else: u, v = j // p, i
                    d = N // (u * v); t = (p * u + v) // R
                    g = math.gcd(A, B)
                    ok = A * v == B * u and (u, v, t) == (A // g, B // g, D // g)
                    a, b, c = u, t, v
                    e = (a + b) // c
                    ok = ok and (a + b) % c == 0 and (p * e + 1) % (4 * a * b) == 0 and 4 * a * b <= per_bound and supp_ok(4 * a * b, A, B, D)
                    bump('X P I4 ok' if ok else 'X P VIOL')
                    if not ok: viol.append(('XP', p, R, A, B, D, i, j))
            # face S
            N = (R + 1) // 4
            fac = factorint(N); fac[p] = 1
            seen = set()
            for (i, j) in pairs(fac):
                if (i + j) % R or frozenset((i, j)) in seen:
                    continue
                seen.add(frozenset((i, j)))
                bump('S hits')
                if i % p and j % p:
                    bump('S noP VIOL'); viol.append(('S0', p, R)); continue
                if i % p == 0: u, v = i // p, j
                else: u, v = j // p, i
                d = N // (u * v); t = (p * u + v) // R
                if A * v == B * u:
                    a, b, c = v, t, u; e = (a + b) // c; m = 4 * a * b
                    ok = (a + b) % c == 0 and (p + e) % m == 0; kind = 'S II1'
                elif A == 4 * d * B * u * u:
                    m = 4 * d * t * u - 1; ok = m * B == D and (p * u + t) % m == 0; kind = 'S II2'
                elif B == 4 * d * A * v * v:
                    e = (p + 4 * d * v * v) // R; m = 4 * d * v * e
                    ok = e * A == D and (p + 4 * d * v * v + e) % m == 0; kind = 'S II3'
                else:
                    ok = False; kind = 'S none'; m = 0
                ok = ok and 0 < m <= per_bound and supp_ok(m, A, B, D)
                bump(kind + (' ok' if ok else ' VIOL'))
                if not ok: viol.append((kind, p, R, A, B, D, i, j))
            # face Y
            N = (p * R + 1) // 4
            fac = factorint(N)
            seen = set()
            for (i, j) in pairs(fac):
                if (i + j) % R or frozenset((i, j)) in seen:
                    continue
                seen.add(frozenset((i, j)))
                bump('Y hits')
                u, v = min(i, j), max(i, j); d = N // (u * v); t = (u + v) // R
                k = 4 * d * u * t - p
                assert k * R == 4 * d * u * u + 1
                assert (A * t * k - D * u) * p == D * (u * k + t) - B * t * k
                if A * t * k == D * u:
                    m = 4 * u * t * k
                    ok = (p + k) % (4 * u * t) == 0 and (u * p + t) % k == 0 and m <= 4 * A * D and supp_ok(m, A, B, D)
                    bump('Y I2 ok' if ok else 'Y I2 VIOL')
                    if not ok: viol.append(('Y', p, R))
                else:
                    bump('Y exceptional'); viol.append(('Yexc', p, R, A, B, D, i, j))
print('Hm', Hm, 'p from', p0, 'primes', cnt, 'last p', p)
for k in sorted(stats): print(k, stats[k])
print('violations/exceptional (first 10):', viol[:10])
```

### Script B (`s38.py`; the HJ-length check was a separate 15-line loop comparing `len(hj(v,i))` with `1+sum(cf(i,v))`)
```python
import math, random
from fractions import Fraction as Fr
from sympy import isprime, legendre_symbol as leg

def K(w):
    a, b = 1, 0  # K(w), K(w minus last)
    for c in w:
        a, b = c * a - b, a
    return a
def Km(w):  # continuant after deleting last; 0 for empty
    return K(w[:-1]) if w else 0
def Kf(w):  # deleting first
    return K(w[1:]) if w else 0
def hj(p, q):
    out = []
    while q:
        c = -(-p // q); out.append(c); p, q = q, c * q - p
    return out

# ---- §8 example
f = 191; g = 199
assert isprime(f) and f % 96 == 95 and isprime(g) and g % 8 == 7
M = 840 * f * g
r = None
for s in range(M):
    pass_ = False
    break
# CRT
def crt(rs, ms):
    x, m = 0, 1
    for r_, m_ in zip(rs, ms):
        t = ((r_ - x) * pow(m, -1, m_)) % m_
        x, m = x + m * t, m * m_
    return x % m, m
r0, M = crt([1, (-3 * pow(2, -1, f)) % f, (-2) % g], [840, f, g])
p = r0
while not (isprime(p) and p > 2 * g * g):
    p += M
print('§8 example f,g,p =', f, g, p)
d = (f + 1) // 24; assert d % 4 == 0
bp = (2 * p + 3) // f; assert (2 * p + 3) % f == 0 and bp % 2 == 1
assert 4 * 3 * bp * 2 * d == 2 * p + 3 + bp
e = (3 + bp) // 2; assert 4 * d * 3 * bp == p + e and 3 + bp == 2 * e and 4 * d * 3 * 2 - 1 == f
R = 8 * bp * d - 1
assert R * f == (2 * (f + 1) // 3) * p + 1 and R % 4 == 3 and R < p and R * R > p and (R * f) % p == 1
print('chi(R) =', leg(R, p), ' chi(f) =', leg(f, p), ' chi(g) =', leg(g, p))
assert 2 * p + bp == 3 * R
Z = p * (R + 1) // 4; assert Z == 2 * p * bp * d
w = Fr(2 * p, bp); assert (w.numerator + w.denominator) % R == 0 and Z % (w.numerator * w.denominator) == 0
y = Fr(Z) * (1 + w) / R; z = Fr(Z) * (1 + 1 / w) / R
assert y.denominator == 1 and z.denominator == 1
assert Fr(4, p) == Fr(4, p * (R + 1)) + 1 / y + 1 / z
Mm = Fr(2 * bp, p); assert (2 * bp + 4 * p) % R == 0 and Z % (4 * 2 * bp * p) == 0 and (-4) % R != (-1) % R
wf = hj(p, f); wR = hj(p, R)
print('HJ p/f =', wf, ' expect tail', [2, (f + 7) // 6, 2, 2], ' ceil', -(-p // f))
print('HJ p/R =', wR, ' reversed?', wR == wf[::-1])
wg = hj(p, g); print('HJ p/g =', wg, ' expect', [(p + 2) // g, (g + 1) // 2, 2], ' mid%4 =', wg[1] % 4)
u_, C_, B_ = 2, (g + 1) // 8, (p + 2) // g
print('(★) witness 4uBC-u-B == p :', 4 * u_ * B_ * C_ - u_ - B_ == p)
print('S triple ok; R=', R)

# ---- §3 identities on random words
random.seed(1)
nchk = 0; nblk = 0
for trial in range(3000):
    n = random.randint(2, 12)
    word = [random.choice([2, 2, 2, 3, 4, 5, random.randint(2, 50)]) for _ in range(n)]
    P_ = K(word)
    # cross products of consecutive cuts
    xs = [K(word[:k]) for k in range(n)]; ys = [K(word[k + 1:]) for k in range(n)]
    for k in range(n - 1):
        assert xs[k + 1] * ys[k] - xs[k] * ys[k + 1] == P_
    for bpos in range(n):
        P, b, W = word[:bpos], word[bpos], word[bpos + 1:]
        v, u, i, j = K(P), K(W), Km(P), Kf(W)
        assert P_ == b * v * u - i * u - v * j
        for s in range(len(P) + 1):
            for t in range(len(W) + 1):
                Pp, Wp = P[s:], W[:len(W) - t]
                if s == 0 and t == 0: continue
                vp, up, ip, jp = K(Pp), K(Wp), Km(Pp), Kf(Wp)
                Rb = K(Pp + [b] + Wp)
                A = vp * up
                B = u * up * (i * vp - v * ip) + v * vp * (j * up - u * jp)
                assert u * v * Rb == A * P_ + B
                assert 0 < B < 2 * u * v * A
                if s > 0:
                    P0 = P[:s]
                    assert i * vp - v * ip == K(P0[:-1])
                    assert v * (1 + len(P0)) >= K(P0) * vp
                    assert K(P0[:-1]) * (len(P0) + 1) <= len(P0) * K(P0)
                nblk += 1
    nchk += 1
print('§3 identity checks: words', nchk, 'blocks', nblk, 'all ok')

# Qx == y mod p at cuts, and FREE records
random.seed(2)
nrec = 0
for trial in range(40):
    p = random.randrange(3000, 20000)
    while not isprime(p): p += 1
    Q = random.randrange(2, p - 1)
    wd = hj(p, Q); n = len(wd)
    assert K(wd) == p and K(wd[1:]) == Q
    cuts = set()
    for k in range(n):
        x, yv = K(wd[:k]), K(wd[k + 1:])
        assert (Q * x - yv) % p == 0, (p, Q, k)
        cuts.add((x, yv))
    for vv in range(1, p):
        uu = Q * vv % p
        if uu * vv < p and math.gcd(uu, vv) == 1 and uu > 0:
            assert (vv, uu) in cuts, (p, Q, vv, uu)
            nrec += 1
print('Qx==y at all cuts ok; FREE records found as cuts:', nrec)

# §4 numeric: N(n)/n envelope constant
z105 = sum(j ** -1.05 for j in range(2, 2000000)) + (2000000 ** -0.05) / 0.05
c = 2 ** 1.05 * z105
print('2^1.05*(zeta(1.05)-1) ~', round(c, 2), ' exponent .005*ln c =', round(0.005 * math.log(c), 4), '(+.05 <= .1 ok)')
```

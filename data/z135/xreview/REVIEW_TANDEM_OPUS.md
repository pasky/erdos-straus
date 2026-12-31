# Hostile cross-lab review: z135 TANDEM (Opus, reviewing Astra)

Target: `notes/z135/TANDEM.md` and `scripts/z135_tandem.py` at `b25d5c05d` (diff `f5a0ead89..b25d5c05d`, these two files only).
Reviewer: Claude Opus (side agent z135-rtandem). Internal review only, not refereed.

**Verdict: ACCEPT-WITH-FIXES** (minor: form and scope wording, plus a label upgrade). I found no mathematical error.
No CLAIMED proof of ES. Nothing here touches STATUS. **Triage: METHOD-CX** as proposed (the analytic §§3–4 parts count as
BARRIER-SCOPED). Proposed: one FRONTIER §6 line, merged with the VEER supply line; a WAVES line. STATUS delta: none (agree).

## 1. Independent replay of the finite claims (§1)

Scratch dir from `mktemp -d`, `uv run --offline --no-project`, `ulimit -v` 2–3 GB, one process. Wall times: author script 2.4 s
(35 MB RSS); my engine 2 s (p=2521) and 14 s (p=295201); Y direct cross-check 11 s.

**Author script** replays as committed. It prints X 23/31 and Y 27/83 with no integral solution, rational nontrivial
solutions only at Y 27 (=3³, not prime). At 295201 it reports `rows: 129`, X 21, S 17, Y 8.

**My engine** (Appendix A) is written independently and avoids the author's k-inversion wherever that is feasible:
* **X (Z=N and Z=pN) and S, both primes:** a direct loop over **every** prime power R≡3 (4), R<p. Z is factored by an SPF
  sieve. The engine tests whether any payment exists (coprime U,V with UV|Z and R|U+V, enumerated by unitary splits of every
  divisor). Then it enumerates (1) by brute force over the divisors: integral M, r≤s with Mrs|Z and r²≡s²≡−M. For rational
  M, r, s it uses all (a,c) coprime with ac|Z and the product budget. Restricting to rows that pay is lossless: a solution
  gives the payment r/s or rs/M, by s≡±r at a prime power, which I checked by hand.
* **Y at 2521:** a direct loop over **all** prime powers R≡3 (4) with R≤530881 (21,991 values). Y is factored by trial
  division. The cap is complete. A Y payment u<v gives k=4Aut−p∈[3,p), Rk=4Au²+1, and Au²≤((p+k)/4)². Hence
  R≤((p+k)²/4+1)/k≤((p+3)²/4+1)/3, since the function decreases on k<p. I derived this by hand; it is the note's (5)
  computation without ℓ.
* **Y at 295201:** the direct cap (~7.3·10⁹) is infeasible. I used two routes: (a) my own reimplementation of the
  k-inversion over all k<p, with asserts that 4Y=pR+1 and R|u+v; (b) a **direct** sieve over the progression Y=pm+(3p+1)/4,
  for all prime powers R≤2·10⁶, as a cross-check of (a).

**Results, all matching the note:**

| claim | independent result |
|---|---|
| 2521, Z=N, X paid prime-power rows | {23, 31}. No integral solution; no nontrivial rational one (both are prime) |
| 2521, Y, all prime powers ≤ the complete cap | paid rows {27, 83}. No integral solution. Rational nontrivial only at 27: (M,r,s)=(1/11,7,17/13) and its inverse. Prime 83: none |
| 2521, all-R Y labels (inversion) | {15, 27, 35, 83} ✓. X Z=N labels 23, 31 (55 composite) ✓ |
| 295201, full budgets, prime-power rows | X 21, S 17, Y 8 ✓; all-R full-budget rows 129 ✓ |
| 295201, integral M,r,s with r,s>1 (repetitions allowed), full X/S/Y | none ✓ |
| 295201, Z=N on X,Y, rational, two distinct roots ≠1 | none ✓ |
| Y direct sieve R≤2·10⁶ vs inversion | identical set {239, 439, 1103, 7523, 9319, 22639, 450599, 1593239}. All 8 inversion rows lie below 2·10⁶, so the direct and inversion engines agree on the whole Y list |

**Rescue table and F4 examples:** I checked all eight by exact substitution (Fraction arithmetic, budget divisibility,
both congruences): the 2521 rows Y/27, X/55, full X/23 and S/47; the 295201 rows Y/143 (999≡−2, globally opposite) and full
X/11; and 409 (Y, 23, 7, 4, 4) and 3361 (Y, 11, 13, 3, 3). All hold. The X/23 remark also checks: N=636=4·3·53,
−53≡16=4² (mod 23), 4|12, and no s|3 has s²≡16.

**Proposed CERTIFIED coverage line.** §1 is CERTIFIED by two engines: the author's Python k-inversion, and this review's
direct per-R Python engine.
* At 2521: independent of the inversion on all faces claimed (X Z=N, Y up to the hand-proved complete cap).
* At 295201: direct on X (Z=N and Z=pN) and S for all R<p. On Y it uses an independent reimplementation of the
  hand-checked inversion lemma, plus a direct sieve over R≤2·10⁶ that covers every row found.
* Not covered by a second engine: Y at 295201 for R>2·10⁶ (relies on the inversion lemma alone). Both engines are Python by
  Claude/GPT agents; there is no C/Lean replay.

## 2. Line-by-line check of the deductions

* **Exit (1) ⇒ payment.** At an odd prime power R, the unit square roots of −M are ±r, so s≡±r. In the opposite case
  r/s≡−1 with B|rs. In the equal case rs/M≡r²/M≡−1 with B|Mrs. r=s is impossible in the opposite case (2r≢0). Then VEER §6
  applies with b=1. ✓ The composite caveat is correct, as the 55 and 143 rescues show.
* **§1 completeness (inversion).** I re-derived it by hand. X is immediate, including the p-letter orientation (both
  orders of (u,t) are enumerated). Y: R(4Aut−p)=4Au²+1; k<p⇔4Au²+2<4Auv, which holds since u<v. Also kv=pu+t. Conversely,
  k|pu+t ⇒ k|p(4Au²+1) ⇒ k|4Au²+1, using (k,p)=1, and v=(pu+t)/k>u. S: Rk=4Au²+p, k<p from 4Au²≤(R+1)²/4<p(R−1), and
  kv=u+t. ✓ Also k≡3 (4) on every face. The pricing of a reduced product or quotient is ✓.
* **(2).** With d=gcd(r²,M), budget Mr²=d²UV|AUV⇔d²|A. Here r²=dU forces ker(U)|d, and d=ker(U) suffices. For U=1 and r>1,
  d=r² is a square >1 and r⁴|A. The rational q²|U rule checks. ✓ (Wording nit: say d=gcd(r²,M).)
* **(3).** At odd l|N, (p/l)=(−R/l)=(l/R) by Jacobi reciprocity with R≡3 (4). At 2, R≡7 (8). This covers both X and Y. The
  multiplicativity then gives χ(M)=−1, and χ(L)=−1 on Y equal sign via −4LM²≡1. ✓ On S the statement (−R/l)=1 is trivially
  true and gives no χ information. That is harmless, but the sentence reads as if it were a constraint.
* **(4).** For distinct integral X roots, s≥R/2, so LMr≤p/(2R)+1/2<p/R. Then M≥ℓ gives r<p/(ℓR). ✓
* **X label bound.** Rq=p+4AU² ✓; χ(q)=−1 via (−A/q) with q≡−1 (4A), at even A too (q≡7 (8)) ✓;
  qq′=4AK²p+1 ✓; q+q′=4AK²R−2 ✓; R≤p/ℓ+(ℓ+1)²/(4AK²ℓ) ✓. Numerically this holds for every X payment at 10 Mordell-class
  primes from 1009 to 14401. It is nearly tight, e.g. p=4729: max R=431 against p/ℓ=429.9.
* **(5).** p+k=4LKU and R=(p+k)²/(4LK²k)+1/k ✓; U<V since M=r² is impossible. The ℓ-bound uses χ(L)=−1 ✓. LK²k<2B holds
  for all B≥1 (it is trivial when B≥1.5p², since R≥3).
* **(7).** Both identities ✓ by expansion. W≡3/1 (4) ✓. Minus, W square ⇒ (p/l)=(W/l)=1 at the primes of M, with (W,M)=1,
  so χ(M)=1: contradiction ✓.
* **(8).** Minus with L square: R divides one of the coprime odd factors 2√L·M±1, and likewise 2√L·r²±1. Then
  LMr≥((R−1)/2)^{3/2}, so R≪p^{2/3} ✓. Minus with L nonsquare and LW<33: W∈{5,13}. At 13 only L=2, a nonresidue mod 13. At 5,
  L∈{2,3,5,6} leaves L=6, and then p≡5 (8) ✓. Plus: L≥ℓ≥11 needs exactly the Mordell classes, where 2,3,5,7 are residues ✓.
* **(6).** Take B>2√33 fixed. If M≥R/2 then Ljr≤2B and R≤4Lr⁴+1=O(B⁴), which is impossible for large p. If M<R/2 then
  j²LWK≤16B² (a finite tuple list), and the asymptotic p/R=2j√(LWK)+O_B(R^{−1/2}) checks. R→∞, so the o(1) is genuine ✓.
  Numerically (7), (8), (9), χ(M)=−1 and χ(L)=−1 were asserted on every integral Y solution at prime-power R, at the same 10
  primes. The observed max distinct-pair R/p is ≤0.0056, against 1/(2√33)≈0.087. This is consistent, but a weak test of an
  asymptotic claim.
* **§4.** (9) is (7) squared ✓ (verified on instances). Its constant term at p=0 is W³≠0 ✓. M≢0 (mod p), and M has
  χ(M)=−1. Splitting p completely in the splitting field of F₀(x²), avoiding finitely many bad primes, makes every root a
  square: contradiction ✓. Adding ℓ>2B from p≡1 mod all q≤2B and mod 8 kills the diagonal at R>p²/B ✓. The f-trick is
  right: a subfield of ℚ(ζ_f) unramified at f is ℚ, so Chebotarev applies jointly. The identity p=4·1·b·C−1−b=bf−1 is
  exactly the (★) form 4uBC−u−B with u=1, giving 4/p=1/(bC)+1/(pC)+1/(pbC) ✓. The count O(B²log²B) ✓ (×2 for ε).

## 3. Critique, falsifiers and scope

* The results are honest METHOD-CX. The two finite guards kill universal supply of (1) on prime-power rows, and §§3–4 show
  the long-R tail cannot rescue it for structural reasons. The note correctly declines any ES or eventual claim and keeps
  the short-shift gap explicit. The F1–F4 screens pass (F1: Jacobi at a square makes all (a/R)=1, contradicting
  (M/R)=−1).
* Plausible failure points I stressed, all of which held: completeness of the Y face at unbounded R (proved cap plus direct
  scan at 2521; the inversion lemma plus direct ≤2·10⁶ at 295201); the p-letter orientation on full X; the rational pricing
  through cancellation; the L-square minus branch of (8); the uniformity of o(1).
* Not checked: whether 1/(2√33) is attained or sharp (none is claimed); any priority search; whether 295201 is the least
  such p (none is claimed); composite-R rows (out of scope); full-budget X/S at 2521 beyond the table rows (no claim is made
  for them; my engine lists full-X rows 23, 31, 1583 and S rows 47, 1931).

## 4. Required fixes (all minor)

1. **§0 Result, 2521 clause:** state the budget. The claim is for Z=N on X (no p-letter) and on Y, at every prime-power R.
   The table's full-X/23 and S/47 rows show that it fails on the full budgets. Also replace "reciprocal label" with "the Y
   shift R" or define it.
2. **§0 Label and Review:** upgrade §1 to CERTIFIED (two engines) with the coverage line from §1 above, including the stated
   gap (Y at 295201 for R>2·10⁶ rests on the inversion alone). Set Review to this file. Label §§2–4 as PROVED (rel. QR;
   Chebotarev for §4's family), internal.
3. **§1, first bullet:** insert "at every prime-power R" after "(1) has no solution". "Even r=s=1" is clear, but say that
   this is the integral case.
4. **§2 (2):** write d=gcd(r²,M). For U=1, state d=r² (so r⁴|A).
5. **§2, S sentence after (3):** say explicitly that it gives no constraint on χ on S. Otherwise readers may infer an S
   analogue of χ(M)=−1.
6. **Script:** assert the printed label sets ({23,31,55}, {15,27,35,83}) and the counts (129; 21/17/8), and add
   substitution asserts for the six rescue-table rows and the two F4 examples. Only counts are printed now; nothing asserts
   them.

## Appendix A: reviewer engine (scratch, not committed as a script; sha256 of indep.py 828e87a0…, ydirect.py bd3cdf00…)

`indep.py` (run `python -B indep.py 2521` / `295201`):
```python
"""Independent engine for TANDEM §1 (reviewer). Direct per-R enumeration where feasible.
X, S: all prime-power R=3 mod 4, R<p, direct.  Y at 2521: all prime-power R<=530881 (bound
from Y-payment inversion, hand-proved), Y values factored by a progression sieve.
Y at 295201: candidate rows from my own reimplementation of the k-inversion, then direct test.
"""
import sys
from math import gcd, isqrt
from itertools import product

def spf_sieve(n):
    s = list(range(n + 1))
    for i in range(2, isqrt(n) + 1):
        if s[i] == i:
            for j in range(i * i, n + 1, i):
                if s[j] == j:
                    s[j] = i
    return s

def fac_spf(n, s):
    f = {}
    while n > 1:
        q = s[n]; f[q] = f.get(q, 0) + 1; n //= q
    return f

def is_pp(q):
    for l in range(2, isqrt(q) + 1):
        if q % l == 0:
            while q % l == 0: q //= l
            return q == 1
    return q > 1

def is_prime(q):
    return q > 1 and all(q % l for l in range(2, isqrt(q) + 1))

def divs(f):
    ds = [1]
    for l, e in f.items():
        ds = [d * l**k for d in ds for k in range(e + 1)]
    return ds

def rationals(f):
    # all (a,c) coprime with a*c | Z ; yields (a, c, cost)
    items = list(f.items())
    for ex in product(*[range(-e, e + 1) for _, e in items]):
        a = c = 1
        for (l, _), x in zip(items, ex):
            if x > 0: a *= l**x
            elif x < 0: c *= l**(-x)
        yield a, c, a * c

def has_payment(Z, f, R):
    for d in divs(f):
        # unitary splits of d into coprime U,V
        fd = {l: e for l, e in f.items() if d % l == 0}
        # restrict exponents exactly to those of d
        fd = {}
        x = d
        for l in f:
            e = 0
            while x % l == 0: x //= l; e += 1
            if e: fd[l] = e
        ls = list(fd)
        for mask in range(1 << len(ls)):
            U = 1
            for i, l in enumerate(ls):
                if mask >> i & 1: U *= l**fd[l]
            if (U + d // U) % R == 0:
                return True
    return False

def int_sols(Z, f, R):
    out = []
    D = divs(f)
    for M in D:
        rest = Z // M
        roots = [r for r in D if rest % r == 0 and (r * r + M) % R == 0]
        for i, r in enumerate(roots):
            for s in roots[i:]:
                if rest % (r * s) == 0:
                    out.append((M, r, s))
    return out

def rat_sols(Z, f, R):
    out = []
    pool = [(a, c, k, a * pow(c, -1, R) % R) for a, c, k in rationals(f)]
    for a, c, m, w in pool:
        rest = Z // m
        roots = [(x, y, k) for x, y, k, v in pool if rest % k == 0 and (v * v + w) % R == 0]
        for i, (x, y, k) in enumerate(roots):
            for (x2, y2, k2) in roots[i:]:
                if rest % (k * k2) == 0:
                    out.append(((a, c), (x, y), (x2, y2)))
    return out

def merge(f, l):
    g = dict(f); g[l] = g.get(l, 0) + 1; return g

def run(p, rational_prime_only):
    assert is_prime(p)
    s = spf_sieve(p + 10)
    res = {}
    # X and S direct
    pp = [R for R in range(3, p, 4) if is_pp(R)]
    for R in pp:
        N = (p + R) // 4; fN = fac_spf(N, s)
        for face, Z, f in (('X0', N, fN), ('Xf', p * N, merge(fN, p))):
            if has_payment(Z, f, R):
                res.setdefault(face, {})[R] = Z
        T = (R + 1) // 4; fT = merge(fac_spf(T, s), p)
        if has_payment(p * T, fT, R):
            res.setdefault('S', {})[R] = p * T
    return res, s

def y_rows_inversion(p):
    # my own re-derivation: Y payment u<v coprime, Y=A u v, u+v=R t  <=>  k=4Aut-p in (0,p), k|pu+t
    s = spf_sieve(p + 10)
    rows = {}
    for k in range(3, p, 4):
        x = (p + k) // 4
        for u in divs(fac_spf(x, s)):
            for t in divs(fac_spf(x // u, s)):
                A = x // (u * t)
                if (p * u + t) % k: continue
                v = (p * u + t) // k
                R, rem = divmod(4 * A * u * u + 1, k)
                assert rem == 0
                Y = A * u * v
                assert 4 * Y == p * R + 1 and (u + v) % R == 0
                rows[R] = Y
    return rows

def factor_trial(n, primes):
    f = {}
    for l in primes:
        if l * l > n: break
        while n % l == 0:
            f[l] = f.get(l, 0) + 1; n //= l
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

if __name__ == '__main__':
    which = sys.argv[1]
    if which == '2521':
        p = 2521
        res, s = run(p, True)
        print('X0 paid rows', sorted(res['X0'])); print('Xf paid rows', sorted(res['Xf'])); print('S paid rows', sorted(res['S']))
        for R, Z in sorted(res['X0'].items()):
            f = fac_spf(Z, s)
            print('X0', R, Z, 'int', int_sols(Z, f, R), 'rat-nontriv', [x for x in rat_sols(Z, f, R) if x[1:] != ((1, 1), (1, 1))])
        # Y direct, all prime-power R <= bound, via progression
        Rmax = ((p + 3) ** 2 // 4 + 1) // 3
        lim = isqrt((p * Rmax + 1) // 4) + 2; primes = [l for l in range(2, lim) if is_prime(l)]
        cnt = 0; yrows = []
        for R in range(3, Rmax + 1, 4):
            if not is_pp(R): continue
            Y = (p * R + 1) // 4
            f = factor_trial(Y, primes)
            cnt += 1
            if has_payment(Y, f, R):
                yrows.append(R)
                print('Y', R, Y, f, 'int', int_sols(Y, f, R), 'rat-nontriv', [x for x in rat_sols(Y, f, R) if x[1:] != ((1, 1), (1, 1))])
        print('Y prime powers scanned', cnt, 'paid', yrows)
        inv = y_rows_inversion(p)
        print('inversion Y rows (all R)', sorted(inv))
    else:
        p = 295201
        res, s = run(p, False)
        for face in ('X0', 'Xf', 'S'):
            print(face, 'paid prime-power rows', len(res[face]), sorted(res[face]))
        bad = []
        for face in ('Xf', 'S'):
            for R, Z in res[face].items():
                f = fac_spf(Z // p, s); f = merge(f, p)
                for M, r, t in int_sols(Z, f, R):
                    if min(r, t) > 1: bad.append((face, R, M, r, t))
        for R, Z in res['X0'].items():
            f = fac_spf(Z, s)
            for sol in rat_sols(Z, f, R):
                if sol[1] != (1, 1) and sol[2] != (1, 1) and sol[1] != sol[2]: bad.append(('X0rat', R, sol))
        inv = y_rows_inversion(p)
        ypp = {R: Y for R, Y in inv.items() if is_pp(R)}
        print('Y rows (inversion) all', len(inv), 'prime powers', len(ypp), sorted(ypp))
        primes = [l for l in range(2, 200000) if s[l] == l]
        for R, Y in ypp.items():
            f = factor_trial(Y, primes)
            assert has_payment(Y, f, R)
            for M, r, t in int_sols(Y, f, R):
                if min(r, t) > 1: bad.append(('Y', R, M, r, t))
            for sol in rat_sols(Y, f, R):
                if sol[1] != (1, 1) and sol[2] != (1, 1) and sol[1] != sol[2]: bad.append(('Yrat', R, sol))
        print('violations', bad)
        # union count of rows with payment (any R) to compare 129
        allrows = set()
        for R in range(3, p, 4):
            N = (p + R) // 4; fN = fac_spf(N, s)
            if has_payment(p * N, merge(fN, p), R): allrows.add(('X', R))
            T = (R + 1) // 4
            if has_payment(p * T, merge(fac_spf(T, s), p), R): allrows.add(('S', R))
        for R in inv: allrows.add(('Y', R))
        print('total full-budget rows any R', len(allrows))
```

`ydirect.py`:
```python
# Direct Y cross-check of the inversion at p=295201 for all prime-power R=3 mod 4, R<=2e6.
from indep import *
p=295201; Rmax=2_000_000
mmax=(Rmax-3)//4
c=(3*p+1)//4
vals=[p*m+c for m in range(mmax+1)]
fac=[dict() for _ in range(mmax+1)]
lim=isqrt(p*mmax+c)+2
sv=bytearray([1])*(lim+1); sv[0]=sv[1]=0
for i in range(2,isqrt(lim)+1):
    if sv[i]: sv[i*i::i]=bytearray(len(sv[i*i::i]))
for l in range(2,lim+1):
    if not sv[l] or p%l==0: continue
    m0=(-c*pow(p,-1,l))%l
    for m in range(m0,mmax+1,l):
        v=vals[m]; e=0
        while v%l==0: v//=l; e+=1
        vals[m]=v; fac[m][l]=e
paid=[]; bad=[]
for m in range(mmax+1):
    R=4*m+3
    if not is_pp(R): continue
    f=fac[m]
    if vals[m]>1: f[vals[m]]=f.get(vals[m],0)+1
    Y=(p*R+1)//4
    if has_payment(Y,f,R):
        paid.append(R)
        for M,r,t in int_sols(Y,f,R):
            if min(r,t)>1: bad.append((R,M,r,t))
print('direct paid prime-power Y rows R<=2e6:',paid,'violations',bad)
```

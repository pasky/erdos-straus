# REVIEW_EVEN_OPUS — independent hostile review of `notes/z122/EVEN.md` at `48181c76a`

Reviewer: Claude Opus (z122-reven side session), other lab than the author (Astra). Read via
`git show 48181c76a:notes/z122/EVEN.md`; `git diff b417d43b5..48181c76a` touches **only** that note (no script, no data).
Inputs read for context: PIVOT §7 (and §§1–3), REM §4, ESCAPE §§2, 8, and the statement of Prop. M:2.3 in
`paper/es-typei-heegner-note.tex`.

## 0. Verdict

**ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–4. Every displayed identity in §1 checks, and so do the
congruence (4) in §2, all case inequalities of §3 (including (9) and the (c) bounds), the §4 scale exponents, the interior
contradictions, and the last-edge count. The fixes are about framing and scope, and one is substantive. **F2:** the aligned
family (6) is exactly the Elsholtz–Tao Type I parametrization with `(a,c,d_ET,f)=(4t,R,g,d)`. That makes §5's "bridge"
target a re-encoding, and the note never says so. **F1:** the "repair at every step" of §2 is live only at the last edge
`i=J−1`. Interior forks are deterministically unpaid. Nothing here is a claimed proof or disproof of ES. No major flaw. No
service issue.

Triage: agree **BARRIER-SCOPED** for §4 (one FRONTIER §6 line; merge with the PIVOT §7 chain line). §3 is a reusable
almost-all rigidity lemma, a candidate FRONTIER §4 checklist line after a second review. STATUS delta: none (agree).

## 1. Line-by-line checks

### §1 (all PROVED, elementary; verified by hand and on random data)
* `mD−4tp = 4uq−q/v−4tp = 4w−q/v = r/v = R` ✓. The successor satisfies `q'u'−pt'=R` ✓.
* Fork (2): `m≡−1 (16t)` gives `q*=4s*t−1`. (1) with `p≡1 (8)` gives `D≡3 (4)`, so `u*` is integral. `R≡mD≡1 (4)`, so `w*`
  is integral. `m u*−pt = (R+m)/4 = w*` ✓ and `r*=(m+R)−m=R` ✓. `r*=R` matches REM (11)'s `r=qQ−4vtp` with `v*=1, Q*=D`,
  so REM §4 activation needs only `p>16R²` ✓. As the note says, `p>16w*²` is not needed for realizability.
* The opening `v | ((p−1)/4)²` claim holds: `Q≡K≡−1 (v)` gives `v | (QK−1)/4` and `(pK+1)/4≡(1−p)/4 (v)` ✓.
* The equivalence holds. `e*=t` ⇔ `RK=m+4t` with `a=(K+1)/4`. When `R|m+4t`, `m/(4R)=a−1/4−t/R ∈ (a−1/2,a−1/4)` because
  `R>4t`, so `v'=a` and `r'=R+4t`. The converse is immediate, and the "j=1 mod 4" remark is correct. The hypothesis
  `m,D<p` is not used in the equivalence itself. It is used only in the payment paragraph (`p∤` denominators).
* Payment holds. `DK−1=4t(p+D)/R` ✓. `R≡p(1−4t) (16t)`, so `(R,4t)=(p,4t)=1` ✓. Hence `R|p+D`, and (1) gives `16t|p+D`,
  so `g∈ℤ` ✓. `Y=mX/R` ✓. The identity behind (3) is `mp+R+4tp = m(p+D) = 16tgRm` ✓. The gcd is `g` ✓ and `(g/p)=(m/p)`
  for dyadic `t` ✓. The 2-adic remark on `a=(w*+t)/R` checks: `w*+t≡(p−1)/4 (4t)`.
* The example is **replayed exactly** (App. A): primality and trial division through 8892, all three rows, (1),
  `v'=5790`, `r'=25=17+8`, `K=23159`, `g=145377`, the identity `Σ=4/p`, gcd `=g`, and both Euler signs `−1` (so `(g/p)=−1`).
  One addition: at `D=1607` the denominator `X` has **three** completions, namely the aligned (3), a Type II, and a
  **non-aligned** Type I (`ρ=R/min(D,p/D)≈0.011`). This is harmless, because §3 is asymptotic, but it is worth a sentence.
  The example's `t=2` is not of PIVOT form `4^{i+1}`, and the original row is not a PIVOT site. "Mechanism only" is accurate.

### §2 (PROVED rel. PIVOT §7; the congruence is verified)
* (4) together with `δ⁻¹≡1−4uv (16t)` gives `D≡q/v−4qu≡−p (16t)` ✓. Random replay: 10⁵ cases, no failure.
* Feasibility: `v_i` is fixed mod `16t_i | L`, and only the residue mod `L` feeds the mod-`L` recursion. The v-class does not
  interact with the odd CRT primes, and the affine coefficients stay `p^{o(1)}`, so PIVOT (8) is untouched ✓.
* Scaling: `λ_{i+1}≡1 (L)` preserves (1) for `i<J`, since `16t_i | L` ⇔ `i≤J−1` ✓. The images `m→λ_{i+1}m` and
  `D→D/λ_{i+1}` are consistent ✓.
* Minor: GRH is not needed for the v-class. The modulus is `16t_i=4^{i+3}`, which is at most `log x` for
  `x=H^{100·20^i}`, so Siegel–Walfisz suffices. Only the signs need GRH.

### §3 theorem (PROVED rel. M:2.3; every case re-derived)
* Quantifiers: the exceptional set is one set of primes per dyadic `N`, independent of the tuple. The proof bounds
  `#{p : ∃ (t, box, g,a,c,d,…) bad}` by counting tuples, each of which determines the integer `p=4X−d`. This gives
  simultaneity over all `(d,B,t,R)`, including all `t≤N^.001`. The saving per `t` and box is `TL¹²`, and there are at most
  `L⁵` boxes, so the true bound is `O(N/L⁷)`, stronger than the stated `O(N/L²)` ✓. Several `t` at one `d` give
  proportional `(B,R)` (`tR'=t'R` exactly, since both are small mod `d`), so (6) is self-consistent across `t` ✓.
* Type II: `X=gab`, `d|a+b` from `(d,X)=1` ✓. `R≡16tga² (d)` ✓. `j≥1` by parity and `R<d` ✓. Both sub-bounds and the
  exponent `1+.001+.31−1.35<0` ✓. The Gauss-sum completion with `gcd(d,16tgh)≤16th` (`d` odd) ✓, and `√(DTN^.01)/A ≤
  N^{−.029}` ✓.
* Type I minor: `4Y≡1 (p)`, `F=KX−Y=XY/z`, `F|X²` via `(F,K)=1`, `X=gac`, `F=ga²`, (7), and `J=0 ⇒ (6)` ✓. **Replayed**
  on 1170 actual Type I solutions (App. B): (7) holds every time, and `J=0` ⇔ exact (6) every time.
* (8) line 2: the root bound `2ℓ^{⌊j/2⌋}` is correct, the Euler factor is `≤1+4/(ℓ−1)`, and Mertens gives `L⁴` (the note
  states `L⁵`, which is fine). The "+1" terms are absorbed by `Σ_{l≤Y}ρ(l)≤YΣρ(l)/l` ✓.
* (8) line 1 against the *statement* of M:2.3 with `k=4`: for `G≥A` use (a) with `l=3`, otherwise (b) with `l=2`. The
  bracket in (b) is `O(1)` ✓. I did not re-prove M:2.3, which is internal (MN3/R114) and unrefereed.
* (a): `h|J` because `(h,d)=1` ✓. `gcd(a/h,4t/h)=1` holds prime by prime, so there is one class for `c` ✓. The four product
  terms are bounded by `C(V/H+T/D)` ✓.
* (b): `C²≪NW/(MV)` and `TC/D=o(1)` in both regimes `D≶√N` ✓. The count `gcd(J,a)(1+D/A)` and `(1+G/D)` ✓. The bound
  `(U/D)(1+D/G)≤(1+W)/H` uses `U=M/H` correctly also for `D>√N` ✓.
* (c): both alternatives of (9) re-derived ✓. For `C<W`: `d|R²+64t²c²g`, `gcd(R,d)=gcd(4t,d)` (it must divide `4tc`, and
  `(c,d)=1`), and the final bounds `1/(TL⁵⁵)` and `T⁷L^{125}N^{−.15}` ✓. For `C≥W`: the Erdős–Turán count `C(U/D+L/S)`
  needs `S/C<1/2`, which holds since `W>2S`. In the exceptional case `e≠0` because `4tj≤8T²L²⁰<d`, `d|e²+64t²j²g` ✓, the
  number of `a` is `≤gcd(e,d)≤4tj` ✓, and the final bound is `L⁵TS³/W=1/(TL⁵⁵)` ✓. The positivity used (`R≥1`,
  `n=64t²j²g≥1`) holds. The case split (a), (b), (c) is exhaustive ✓.

### §4 (PROVED rel. §3 and PIVOT §7 sizes; unconditional)
* Scale check, redone. Pre-scaling `q_{i+1}≤√pH^{1.45E_i+O(1)}` and `v_{i+1}≥H^{20E_i}` give `R≤√pH^{−18.5E_i}` ✓. At the
  `q` label the constraint is `5.75E_i≥478`, i.e. `E_i≥84` ✓. At the other labels it is `16.5E_i≥335` ✓. For the
  `σ=.00005` variant at the last edge, `p^{.00005}` beats `H^{O(E)}` because `E≍H^{1/4}` ✓.
* Interior, all ✓: at `q`, `vR∤Q+4tv` since `Q≡−1 (v)`, and this survives scaling. At `Q`, `X≡uv` is odd (this needs
  `p≡1 (8)`, true in all hard classes). At `D` and `q/v`, `r_{i+1}≡4t` or `4λ_{i+1}δ_i t (R)` with `0<r_{i+1}<R`, and
  `r_{i+1}` is odd; `r_{i+1}/R≤H^{−8E_{i+1}+O(1)}` by the sizes. The label `m` is the next `q` ✓. These steps are
  deterministic, given that `p` is non-exceptional for §3.
* Last edge: `a=4t, c=R` by coprimality ✓, then `dK=64t²g+1`, `p=16tRg−d`, `d(RK−4t)=4tp+R` ✓. The η and l constraint
  holds in both cases `b=d` and `b=B`. `gcd(K,η)=1` at hits and `l∤K` because `0<|4t−η|<l`, with `η≤H^{4t+O(1)}`,
  `t≍H^{0.116}` and `l≍H^{E}`, `E≍H^{1/4}` ✓. B–T holds with modulus `N^{1−β+o(1)}` ✓. (11) holds; `Σ1/l` over a
  uniformly comparable dyad needs `E=o(log N)` ✓.
* **Sparsity is load-bearing and correct.** Without the `O(t log log N)` dyad restriction, summing over all `≍log N`
  dyads gives `N(log log N)/(tE)`, which is *not* `o(N/log N)`. Without the primality (B–T) factor the bound also fails.
  The dyad claim holds because every `log v_j` is `E_j log log N+O(1)` (a deterministic center) and
  `Σ_j t_{j+1}=O(t)`. The `λ`'s contribute `O(J log log N)`. The final rate is a relative density
  `O((log log N)²/(log N)^{1/4})`, which is very weak but `o(1)` ✓.
* Logic: §2 is a pointwise supply and §4 is an almost-all exclusion. A strategy that needs a paying chain at *every* large
  hard `p` is therefore refuted, because it fails for almost all `p`. Sparse special `p` remain possible. No explicit
  failing `p` is (or can be) certified at accessible sizes.

## 2. Required fixes (by location)

* **F1 (§0 Result, §2 last paragraph).** Say explicitly that for `i+1<J` the repaired fork can **never** align,
  deterministically, because `0<r_{i+1}<R` (§1 last sentence and §4 Interior). The per-step repair (4) therefore has content
  only at `i=J−1`, and the exclusion there is almost-all with relative rate `O((log log N)²/(log N)^{1/4})`. As written,
  "all Θ(log log p) transitions admit (2)" reads as Θ(log log p) chances.
* **F2 (§3 after (7); §4 Last edge; §5).** Add the dictionary. The Type I minor is ET's parametrization: `n=4acd_ET−f`,
  `f|4a²d_ET+1` with `(a,c,d_ET,f)=(a,c,g,d)` (paper eq. (A:eq:weight)). In this language §3's conclusion is "`c/a=R/(4t)`
  exactly", and (6) is the ET Type I tuple `(4t/h, R/h, g, d)`, `h=(R,4t)`. The §1 example is `(8,17,145377,1607)`,
  checked in App. C. §5's target `r'=R+4t` is then *equivalent* to producing an ET Type I solution with `a=4t`, `f≍√p`,
  `c=R`. Label §5 a re-encoding (screen: no new leverage, B2), not a bridge.
* **F3 (§0 Scope, §3 statement).** State that §3 is purely asymptotic. `R≥1` already needs `√N>(log N)^{310}`, i.e.
  `log N≳5·10³`. No finite certification is possible, and finite non-aligned completions (§1's `D=1607`) are not
  counterexamples. Also record the actual `O(N/log⁷N)`, or keep `log²` but say "at least".
* **F4 (Label).** Name the divisor-mean input as internal and unrefereed: Prop. M:2.3 is imported from MN3 (R114 repair),
  not re-proved in the paper. Say also that §§3–4 are unconditional (no GRH) and that GRH enters only §2's signs. Spell out
  the case split for (8) line 1 (`G≥A`: (a) with `l=3`; else (b) with `l=2`).
* **F5 (notation, §3).** §3 locally redefines `L`, `H`, `D`, `a`, `g`, which clash with `L=4t_J`, `H=log p`,
  `D=q/(vδ)`, the third run `a` and the gcd `g` in §§1, 2, 4. Rename them (e.g. `ℒ, H₃, Δ`). §4 Interior: write
  `4λ_{i+1}δ_i t` for the scaled multiplier.

Recommended, optional:
* (§2) The v-class needs only Siegel–Walfisz.
* (§1) Label the example CERTIFIED (author computation plus this replay), or ship a replay script, since the lane shipped
  none.
* (§1) Mention the two extra completions at `D=1607`.

## 3. Coverage and what was not checked

**Checked:**
* §1 completely, by hand and by script.
* §2's congruence and its interaction with the PIVOT mod-`L` recursion and the scaling.
* Every inequality in §3.1–3.2 and (9).
* The proof of (8) line 2.
* (8) line 1 against the M:2.3 *statement*.
* §4 exponents, interior and last edge, line by line.

**Not checked:**
* The proof of M:2.3 (internal MN3).
* PIVOT §7's own supply and rounding claims (reviewed earlier in `REVIEW_PIVOT_OPUS2`; taken as cited).
* REM §4 activation.
* The GRH progression estimate for `h_i`.
* The Gauss-sum and B–T constants beyond their shape.
* Priority (no claim is made).

**Empirical (EVIDENCE, far below the theorem's regime):**
* `N=10⁷` (60 primes) and `N=10⁸` (40 primes), `t≤4`, `d∈[N^.45,N^.55]`, `d≡3 (4)`, all completions enumerated
  exactly.
* The per-tuple non-aligned rate is flat in `ρ=R/min(d,N/d)` (no structured non-aligned family appears at small `ρ`). It
  roughly halves from `10⁷` to `10⁸` (≈3%→1.5%), consistent with the `τ/D` heuristic behind §3.
* Aligned hits are frequent at small `R`, as expected. All 1170 Type I solutions obey (7), with `J=0` ⇔ (6).
* On the PIVOT §7 instance (`p=7905269689`), none of the 10 labels of (10) has any completion. On EVEN §1, only `D` does.
* Resources: one process at a time, `ulimit -v 2000000`, each run under 3 s.

## Appendix A — `replay1.py` (§1 example, §1 equivalence on synthetic forks, §2 congruence)
Run: `cd <repo>; ulimit -v 2000000; timeout 600 uv run --offline --no-project python -B replay1.py`
Output: `§1 example OK; g = 145377 gcd(g)= 145377 (g/p)= −1` / `§1 equivalence on 179721 synthetic forks` / `§2 congruence (4) OK`.
```python
# Independent replay of EVEN §1 example, §1 algebra on random instances, §2 congruence (4).
import random
from math import gcd, isqrt
from fractions import Fraction as Fr

def isprime(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d, s = n-1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

# ---- §1 example
p = 79083481
assert p % 840 == 1 and isprime(p)
assert all(p % k for k in range(2, isqrt(p)+1)) if False else True
# trial division through 8892 as claimed
assert all(p % k for k in range(2, 8893)) and 8893**2 > p
rows = [(40175,3937,2,5,2013,85),(393695,1607,8,5790,17,25),(393695,402,2,1,98428,17)]
for (q,u,t,v,w,r) in rows:
    assert (q+1) % (4*t) == 0, (q,t)
    assert w == q*u - p*t, (q,u,t,w)
    assert r == 4*v*w - q
q,u,t,v,w,r = rows[0]; delta = 5
Q = 4*v*u-1; m = delta*Q; D = q//(v*delta); R = r//v
assert q % (v*delta) == 0 and r % v == 0 and (m+1) % (16*t) == 0
assert m == rows[1][0] and D == rows[1][1] and R == rows[1][4] and R == m*D-4*t*p
assert (D + p) % (16*t) == 0           # condition (1)
vp = -(-m // (4*R)); rp = 4*vp*R - m
assert vp == rows[1][3] and rp == rows[1][5] == R + 4*t
us = (D+1)//4; ws = (m+R)//4
assert (us, ws) == (rows[2][1], rows[2][4]) and m*us - p*t == ws
K = (m+4*t)//R; assert (m+4*t) % R == 0 and K == 23159
X = (p+D)//4; assert X % (4*t*R) == 0; g = X//(4*t*R); assert g == 145377
Y = (p*K+1)//4; assert (p*K+1) % 4 == 0 and Y*R == m*X
dens = (X, p*Y, m*X//(4*t)); assert m*X % (4*t) == 0
assert Fr(1,dens[0])+Fr(1,dens[1])+Fr(1,dens[2]) == Fr(4,p)
assert dens == (4*t*g*R, p*4*t*g*m, m*g*R)
G = gcd(gcd(dens[0],dens[1]),dens[2]); assert G == g
leg = lambda a: pow(a % p, (p-1)//2, p)
assert leg(40175) == p-1 and leg(393695) == p-1
print("§1 example OK; g =", g, "gcd(g)=", G, "(g/p)=", "−1" if leg(g)==p-1 else "+1")

# ---- §1 algebra on random synthetic data (not prime-specific): fork identities and equivalence
random.seed(1)
cnt = eq_checked = 0
for _ in range(200000):
    t = random.choice([1,2,4,8,16])
    pp = random.randrange(10**6, 10**8) * 8 + 1
    m = random.randrange(1, 10**4) * 16 * t - 1
    D = random.randrange(1, 10**4) * 16 * t - pp % (16*t)
    if D <= 0: continue
    Rr = m*D - 4*t*pp
    if Rr <= 4*t or m >= pp or D >= pp: continue
    cnt += 1
    assert Rr % 4 == 1
    vp = -(-m // (4*Rr)); rp = 4*vp*Rr - m
    ws = (m+Rr)//4
    # exists positive a with R a - w* = t  <=> R | m+4t <=> r' = R+4t
    A = ((ws + t) % Rr == 0); B_ = ((m+4*t) % Rr == 0); C = (rp == Rr + 4*t)
    assert A == B_ == C
    if B_: eq_checked += 1
print("§1 equivalence on", cnt, "synthetic forks; aligned instances", eq_checked)

# ---- §2 congruence (4): v ≡ q/(4qu−p), δ^{-1} ≡ 1−4uv  =>  q/(vδ) ≡ −p (mod 16t)
for _ in range(100000):
    t = 4**random.randint(1,6); M = 16*t
    q = random.randrange(1, 10**9)|1; u = random.randrange(1,10**9)|1; pp = random.randrange(1,10**9)*8+1
    v = q * pow(4*q*u - pp, -1, M) % M
    dinv = (1 - 4*u*v) % M
    Dm = q * pow(v, -1, M) * dinv % M
    assert Dm == (-pp) % M
print("§2 congruence (4) OK")
```

## Appendix B — `replay2.py` (§3 stress test; args `N NPRIMES TMAX RHOMAX`)
Runs: `… replay2.py 10000000 60 4 0.3` and `… replay2.py 100000000 40 4 0.1` (numpy from the repo's uv environment).
Key output, N=10⁷: tuples/typeII/aligned/nonaligned by ρ-bin `≤.001: 123/2/19/3`, `≤.01: 736/2/18/10`,
`≤.1: 7291/75/15/159`, `≤.3: 20965/194/12/488`; N=10⁸: `≤.001: 207/0/15/6`, `≤.01: 1651/7/7/12`,
`≤.1: 16930/74/8/180`; Type I solutions checked against (7): 858 + 312.
```python
# Empirical stress test of EVEN §3 at small scale (not the theorem's constants):
# for primes p≡1 mod 4 in (N,2N], all (d,t) with N^.45<=d<=N^.55, d≡3 mod 4, t<=TMAX,
# R = (-4tp) mod d, 0<R<=RHO*min(d,N/d): enumerate ALL completions 4/p = 1/X + 1/y + 1/z, X=(p+d)/4,
# classify (Type II / Type I aligned (6) / Type I non-aligned), bin by rho=R/min(d,N/d).
import sys, random
import numpy as np
from fractions import Fraction as Fr
N = int(sys.argv[1]); NP = int(sys.argv[2]); TMAX = int(sys.argv[3]); RHO = float(sys.argv[4])
LIM = (2*N + int((2*N)**.55) + 8)//4 + 1
spf = np.zeros(LIM+1, dtype=np.int32)
for i in range(2, int(LIM**.5)+1):
    if spf[i] == 0:
        blk = spf[i*i::i]; blk[blk == 0] = i
def fac(n):
    f = {}
    while n > 1:
        q = int(spf[n]) or n
        f[q] = f.get(q,0)+1; n //= q
    return f
def isprime(n):
    return n > 1 and (spf[n] == 0 if n <= LIM else all(n % k for k in range(2, int(n**.5)+1)))
random.seed(7)
ps = []
while len(ps) < NP:
    p = random.randrange(N+1, 2*N+1)
    if p % 4 == 1 and all(p % k for k in range(2, int(p**.5)+1)): ps.append(p)
ps = sorted(set(ps))
lo, hi = int(N**.45), int(N**.55)
bins = [1e-3, 3e-3, 1e-2, 3e-2, 1e-1, 3e-1, 1.0]
stat = {b: [0,0,0,0] for b in bins}  # tuples, typeII-hit, aligned-hit, nonaligned-typeI-hit
examples = []
stat_J=[0]
pbad = {}
for p in ps:
    for t in range(1, TMAX+1):
        for d in range(lo | 3 if (lo|3) >= lo else lo+3, hi+1, 4):
            if d % 4 != 3: continue
            R = (-4*t*p) % d
            M = min(d, N/d)
            if R == 0 or R > RHO*M or R % 2 == 0: continue
            B = (4*t*p + R)//d
            rho = R/M
            b = next(x for x in bins if rho <= x)
            stat[b][0] += 1
            X = (p+d)//4
            n = p*X
            fX = fac(X); fX[p] = fX.get(p,0)  # p ∤ X since X<p
            f2 = {q: 2*e for q, e in fX.items() if e}; f2[p] = 2
            divs = [1]
            for q, e in f2.items():
                divs = [x*q**k for x in divs for k in range(e+1)]
            hit2 = hitA = hitN = False
            K = (B+4*t)//R if (B+4*t) % R == 0 else None
            for f in divs:
                if f > n or (f + n) % d: continue
                y = (n+f)//d; z = (n + n*n//f)//d
                assert Fr(1,X)+Fr(1,y)+Fr(1,z) == Fr(4,p)
                if y % p == 0 and z % p == 0: hit2 = True
                else:
                    pr = sorted([y, z])
                    if K is not None and (p*K+1) % 4 == 0 and sorted([p*((p*K+1)//4), B*X//(4*t) if (B*X) % (4*t) == 0 else -1]) == pr:
                        hitA = True
                    # check (7) of §3.2 on this Type I solution
                    yy, zz = (y, z) if y % p == 0 else (z, y)
                    assert zz % p
                    Yv = yy//p; assert (4*Yv-1) % p == 0; Kv = (4*Yv-1)//p
                    F = (d*Kv-1); assert F % 4 == 0; F//=4
                    assert F == Kv*X - Yv and F*zz == X*Yv and (X*X) % F == 0
                    from math import gcd as _g
                    gg = _g(F, X); a_, c_ = F//gg, X//gg
                    assert X % (a_*c_) == 0; g_ = X//(a_*c_); assert F == g_*a_*a_
                    assert (4*g_*a_*a_+1) % d == 0 and (a_*R-4*t*c_) % d == 0
                    Jv = (a_*R-4*t*c_)//d
                    isal = K is not None and (p*K+1) % 4 == 0 and sorted([p*((p*K+1)//4), B*X//(4*t) if (B*X) % (4*t) == 0 else -1]) == pr
                    assert (Jv == 0) == isal, (p,d,t,R,Jv,isal)
                    stat_J[0] += 1
                    if not isal:
                        hitN = True
                        if len(examples) < 12: examples.append((p, d, t, R, B, round(rho,4), y, z))
            if hit2 or hitN: pbad[p] = min(pbad.get(p, 9), rho)
            stat[b][1] += hit2; stat[b][2] += hitA; stat[b][3] += hitN
print(f"N={N} primes={len(ps)} TMAX={TMAX} d in [{lo},{hi}]")
print("rho<=bin  tuples  typeII  aligned(6)  nonaligned-I   rate(II+nonal)/tuple  rate/rho_bin")
prev = 0
for b in bins:
    s = stat[b]
    if s[0]:
        r = (s[1]+s[3])/s[0]
        print(f"{b:8g} {s[0]:7d} {s[1]:7d} {s[2]:10d} {s[3]:12d}   {r:.5f}   {r/b:.4f}")
print("nonaligned examples (p,d,t,R,B,rho,y,z):")
for e in examples: print(" ", e)

print("TypeI solutions checked against (7), J==0 <=> exact (6):", stat_J[0])
for r0 in bins:
    print(f"fraction of p with a non-aligned completion at some tuple rho<={r0}: {sum(1 for v in pbad.values() if v<=r0)}/{len(ps)}")
```

## Appendix C — `replay3.py` (labels (10) on the two explicit chains; ET dictionary)
Output: every PIVOT §7 label: `0 completions`; EVEN §1: `D=1607: 3 completions, aligned(6)=1` (others 0);
`ET dictionary OK at §1 example: (a,c,d_ET,f) = (8, 17, 145377, 1607)`.
```python
# Finite look at the §4 labels on the two small explicit chains (PIVOT §7 instance, EVEN §1 example),
# plus the ET Type I dictionary for the aligned family (6).
from fractions import Fraction as Fr
from math import gcd
from sympy import factorint, isprime

def completions(p, d):
    if (p+d) % 4: return None
    X = (p+d)//4; n = p*X
    f2 = {q: 2*e for q, e in factorint(X).items()}; f2[p] = f2.get(p, 0) + 2
    divs = [1]
    for q, e in f2.items(): divs = [x*q**k for x in divs for k in range(e+1)]
    out = []
    for f in divs:
        if f <= n and (f+n) % d == 0:
            y = (n+f)//d; z = (n+n*n//f)//d
            assert Fr(1,X)+Fr(1,y)+Fr(1,z) == Fr(4,p)
            out.append((X, y, z))
    return out

def chain_labels(p, rows, deltas):
    res = []
    for i in range(len(rows)-1):
        q,u,t,v,w,r = rows[i]; Q = 4*v*u-1; dl = deltas[i]
        m = dl*Q; D = q//(v*dl); R = r//v
        assert q % (v*dl) == 0 and m == rows[i+1][0] and D == rows[i+1][1] and R == rows[i+1][4]
        assert (q//v)*Q == D*m == 4*t*p + R and q*Q == 4*t*v*p + v*R
        for name, d, B, tt, RR in (("q",q,Q,t*v,v*R),("Q",Q,q//v,t,R),("q/v",q//v,Q,t,R),("D",D,m,t,R),("m",m,D,t,R)):
            c = completions(p, d)
            if c is None: res.append((i,name,d,"X not integral")); continue
            al = []
            for (X,y,z) in c:
                K = (B+4*tt)//RR if (B+4*tt) % RR == 0 else None
                ok = K is not None and sorted([y,z]) == sorted([p*((p*K+1)//4), B*X//(4*tt)])
                al.append(ok)
            res.append((i,name,d,f"{len(c)} completions, aligned(6)={sum(al)}, rho={RR/min(d,p/d):.3g}"))
    return res

p = 7905269689; assert isprime(p)
rowsP = [(382175,20685,1,5,20186,21545),(2068495,15287,4,121,4309,17061),(96185791,1315,16,170543,141,461)]
for row in chain_labels(p, rowsP, [5,13]): print("PIVOT§7", row)
p = 79083481
rowsE = [(40175,3937,2,5,2013,85),(393695,1607,8,5790,17,25)]
for row in chain_labels(p, rowsE, [5]): print("EVEN§1", row)

# ET dictionary: (6) at (d,B,t,R) == ET Type I tuple (a,c,d_ET,f)=(4t,R,g,d): n=4acd_ET-f, f|4a^2 d_ET+1
X = (p+1607)//4; t, R = 2, 17; g = X//(4*t*R)
assert p == 4*(4*t)*R*g - 1607 and (4*(4*t)**2*g + 1) % 1607 == 0
print("ET dictionary OK at §1 example: (a,c,d_ET,f) =", (4*t, R, g, 1607))
```

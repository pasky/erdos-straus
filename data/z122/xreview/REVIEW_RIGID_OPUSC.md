# REVIEW — z122 RIGID round two (§§8–9 at `3d0b8e824`), hostile cross-lab review (Opus, round C)

Reviewer: Claude Opus (author lab: Astra/GPT). Object: `git show 3d0b8e824:notes/z122/RIGID.md`. Scope is **only** the
round-two delta `899722b1e..3d0b8e824`: new §§8–9, the new §0 "Round two" paragraph, the new Review line and the
rewritten F1–F4 screen rows. The diff touches only that note; there are no lane scripts or data. §§0–7 were taken as
stated (earlier reports `REVIEW_RIGID_OPUS.md`, recheck `0c5f45fed`). Interface source: `3c564d073:notes/z122/MINIMUM.md`
§§7–10. I made no change to the note.

## Verdict

**ACCEPT-WITH-FIXES** (all fixes are form or scope wording; no mathematical error found). Every displayed identity,
inequality, sign step and the unit exit of §§8–9 checks by hand and by an exact replay on 2.46M cases (below). No
CLAIMED proof of ES, no major flaw and no service issue.

Proposed triage for §§8–9: **NULL/DATA-level method lemma (WAVES line only)**. It is a sufficient criterion
("reduced shift ±1 ⇒ ★") plus a sign law, with no consequence for ES at any prime. It is not a BARRIER, so §0's single
`Triage: BARRIER-SCOPED` should be marked as applying to §§1–7. STATUS delta: none (agree).

## Line-by-line check of §8

* Setup. `u<p/4 ⇔ S≥2`, `w>3p/4 ⇒ Z=1`; `χ(w)=χ(−u)=χ(u)` uses p≡1 (4). `R,V<p` are the inverses of `4u,4w`, and
  `4w≡−4u` gives `V=p−R`. ✓
* `A=1−3S`: from MINIMUM (8), `pA=(R+V−p)EW−SW−ZE=−S(4w−p)−(4Su−p)=p(1−3S)`. ✓
* `ν=(S−1)p²−S(2u−p)²=4Suw−p²`. ✓ This is in fact **≡−1 mod 8**, not just mod 4: one of u,w is even since `u+w=p`
  is odd. (Replay: all 232,193 cases at p≤12000 have ν≡7 mod 8.)
* `D=ν−ν′=B+2S−1` and `νν′−b²=−S(S−1)`: checked exactly in every replay case. Then
  `(2ν−D)²−4b²=(ν+ν′)²−4b²=D²+4(νν′−b²)=D²−4S(S−1)=:M`, and `M≠0` because `(2S−2)²<4S(S−1)<(2S−1)²` for S≥2. ✓
* (6). `Γ≥|A|=3S−1`, so `2S−1≤2Γ/3−1/3` and `|D|≤Γ+2S−1≤5Γ/3`, and also `2S≤5Γ/3`. Two integer factors with product
  `M` satisfy `|f₁+f₂|≤|M|+1`, and `|M|≤max(D²,4S(S−1))≤(5Γ/3)²`. So `4|ν|≤|M|+1+2|D|≤(5Γ/3+1)²`. ✓ The nonvanishing
  `ν≠0` follows from ν odd.
* L. `det L=(2S−1)²−4S(S−1)=1`. Expanding `Q(L(P,T))` gives a PT coefficient of 0, a P² coefficient of
  `(S−1)[(2S−1)²−4S(S−1)]=S−1` and a T² coefficient of `−S`, so L preserves Q. ✓ `L≡I mod 2` gives odd entries.
  `gcd(p,t)=gcd(p,2u)=1` and det 1 give coprime entries. ✓
* (7). `L^{−1}` maps `P+T` to `P−T`, so `x_{i−1}=(P_i−T_i)/2`. This gives `P_i=x_{i−1}+x_i`, `T_i=x_i−x_{i−1}`,
  `x_{−1}=(p−t)/2=w`, `x_0=u`. The first row gives `P_{i+1}=(2S−1)P_i+2ST_i=4Sx_i−P_i`, which yields the x recurrence and
  `P_i≡(−1)^i mod 4`. ✓ `P_1=4Su−p=E∈(0,4u)⊂(0,p)`. ✓
* Existence of m and the monotonicity. P obeys `P_{i+1}+P_{i−1}=(4S−2)P_i` with `4S−2≥6`. The eigenvalues are real and
  irrational, because `S(S−1)` is not a square, so the coefficient on the expanding eigenvector is nonzero and `|P_i|→∞`.
  The two "once … then" claims follow from `P_{i+1}≥(c−1)P_i` and `|P_{i+1}|>c|P_i|−|P_{i−1}|`. ✓
  The positivity of `x_{m−1}` follows from `x_{m−1}=(P_{m−1}+P_m)/(4S)` and the strict inequality `|P_m|<P_{m−1}` (m is the
  *first* minimizer). The note asserts this without giving the formula; adding it is suggested (fix 4).
  *Stress point:* the first negative entry can **tie** the preceding positive one. There were 12 cases at p≤40000, e.g.
  `p=41,u=6: 41,7,1,−1,−7`. "First minimizer" handles this, and the tie does not contradict the text. Still, the sentence
  "after a first negative entry … strictly increasing magnitude" refers to entries *after* that entry, and a reader might
  read it as including the jump itself.
* (8). The neighbours are `(2S−1)P_m±2ST_m`. Both have absolute value at least `|P_m|` (m−1≥0 is in the index range), and
  this gives the dichotomy `|r|≥1` or `|r|≤1−1/S` for `r=T_m/P_m`. These give `|ν|≥P_m²` or `ν≥(1−1/S)P_m²` respectively,
  hence `P_m²≤2|ν|`. ✓ The constant √2 is essentially sharp: the maximum observed `P_m²/|ν|` was 1.99989.
  *Consequence the note could state:* with ν≡−1 (8), `|ν|<9(1−1/S)` forces `|P_m|=1`. In particular `ν=−1` (MINIMUM §9's
  `p²−1` exit) is the special case that RIGID's unit exit subsumes. Replay: all 12 cases with `ν=−1` had `|P_m|=1`. This
  makes a clean interface with MINIMUM, and I recommend saying so (fix 3).

## Line-by-line check of §9

* (9). Start: `(u|p)=χ(u)=−1=−(−1)^0`. Step 1: `P_{i+1}≡−P_i mod 4x_i`. For positive a, `n↦(a|n)` is the even Kronecker
  character mod 4a, so `(x_i|P_{i+1})=(x_i|P_i)` needs `x_i>0` (true for i≤m−1) and `P_{i+1}>0`. Step 2:
  `x_{i+1}≡−x_i mod P_{i+1}` costs `(−1|P_{i+1})=(−1)^{i+1}`, by `P_{i+1}≡(−1)^{i+1} mod 4`. The product telescopes to
  `−(−1)^{i(i+1)/2}`. Nonvanishing: `gcd(x_i,P_i)=gcd(x_i,x_{i−1})=gcd(u,w)=1`. ✓ For negative `P_m`:
  `|P_m|=P_{m−1}−4Sx_{m−1}≡P_{m−1} mod 4x_{m−1}`. ✓ Replay: (9) held at every i≤m with `P_i>0`, and the negative-end
  comparison held in every case.
* f, a, h, c. Cayley–Hamilton gives `L^i=f_iL−f_{i−1}I`, so the diagonal is `(2S−1)f_i−f_{i−1}=f_{i+1}−(2S−1)f_i=a_i`
  and the off-diagonals are `2Sf_i,2(S−1)f_i`. ✓ The structure of (10): `L^{−i}±L^i` is `2a_iI` or `[[0,−4Sf_i],[·,0]]`.
  The first rows of `I+L` and `I−L` at `(P_i,T_i)` are `4Sx_i` and `P_i−P_{i+1}`. ✓ The four product identities of (10)
  were checked exactly at every available index in every replay case, as were `T_i=2(S−1)f_ip+a_it` and `c_i≡(−1)^i (4)`.
* **Unit exit.** `P_m=1` forces m even, and `(x_m|1)=1` forces `m(m+1)/2` odd, i.e. m≡2 (4). Then `p+1=2a_{m/2}P_{m/2}`
  with `P_{m/2}>0` and `≡3 mod 4`. For `P_m=−1`, m is odd, and `1=(x_{m−1}|P_{m−1})` forces m≡3 (4). Then
  `p+1=c_i(P_i−P_{i+1})` with i odd and `c_i≡3 (4)`, and the difference is positive because i+1<m. ✓ ★ identity:
  `1/(Cz₀)+1/(pCz₀)+1/(pC)=(p+1+z₀)/(pCz₀)=4/p`. ✓ A divisor ≡3 (4) suffices directly; primality of the divisor is not
  needed. The sign law is **essential**: without it, (10) at even `m/2` gives `p+1=2a_iP_i` with `P_i≡1 (4)`, and there is
  no exit.
  Replay: there were 450 unit cases at p≤40000 (389 with `P_m=+1`, all with m≡2 mod 4; 61 with `P_m=−1`, all with
  m≡3 mod 4). Each one produced the stated divisor and an explicit ★ triple, which I verified exactly. **Falsifier
  screen:** at all 287 ★-zero primes p≡1 mod 8 below 40000 (no divisor ≡3 mod 4 of p+1), and the 25 such primes in the
  large sample, *no* negative u<p/4 has `|P_m|=1`. This is consistent with F4's new row.
* **Paired supply.** Positivity and the bounds hold: `a_i=(p+P_{2i})/(2P_i)<p`; `−T_i=(p−P_{2i})/(4Sf_i)<p/2`;
  `x_i=(P_i+P_{i+1})/(4S)<p`; `c_i≤(p−P_{2i+1})/2<p`. The congruences `T_i≡a_it`, `x_i≡c_iu (p)` hold, the latter because
  c and x/u share the recurrence and the initial pair (−1,1). The step `χ(t)=χ(2u)=χ(u)` uses **p≡1 (8)**. The gcd of the
  two shifts is 2 since `0<|P_j|<p`. ✓ All of this was replayed for every 1≤j≤m.
  *Observation on content:* because p≡1 (4), the full shifts satisfy `χ(p+P_j)=χ(P_j)=χ(p−P_j)`. The opposite signs live
  only on the cofactor split of (10), and at j=1 the statement is the triviality `u | p+E`. The note's closing caveat
  ("cannot pool … different integers") is accurate. I would add the equal-sign remark so that nobody reads "a negative
  prime in one shift" as a sign asymmetry between the shifts themselves.

## Scope and labels

* **The hypothesis is weaker than stated (fix 1).** Nothing in §§8–9 except the *size bounds* (6) and (8) uses the
  optimizer or the Γ hypothesis. The other results — the reduction, (9), (10), the unit exit and the paired supply — hold
  at **every** u<p/4 with χ(u)=−1, w=p−u, p≡1 (8). The replay ran exactly over all such u. The unit exit and (9) need
  only p≡1 (4). §0's "PROVED, elementary at a supplied unbalanced complementary optimizer" is therefore correct but
  mis-scoped: it suggests the exit depends on optimality. In fact it is an unconditional sufficient criterion, and
  optimality only buys `|P_m|≤(5Γ/3+1)/√2`.
* **Interface with MINIMUM §§7–9.** The objects (`E,K,R,F`, their w-mates, A, B, t, z, j, ν, ν′, b₀) agree with
  MINIMUM §9, with C there equal to D here. RIGID does not re-prove MINIMUM's stability alternative (that a far optimizer
  is complementary), and it correctly says it uses no assertion that this branch is supplied. Its claim that the
  hypotheses are "specified and rederived in §8" is true of `A=1−3S` and the ν identities only. That is acceptable.
* "small nonzero shift" in §0 is small only relative to Γ (≤`min(q₀²−3,8q₀−3)` by MINIMUM), not absolutely.
  Data: away from the optimizer branch, m=1 (`P_m=E`) dominates. In the actual far branch, `E>√(p(Γ+9))` exceeds the
  bound (8), so m≥2 there.
* F1–F4. F1 is correct: Jacobi `(u|n²)=1`. F2 and F3 are fine. Note that the unit exit and (9) are formally valid for
  composite n≡1 (4) with Jacobi `(u|n)=−1`, and the ★ identity works for any n. This is harmless, because a composite
  ★ zero simply never reaches `|P_m|=1`. F4's new sentence is correct and was tested above.

## Required fixes (by location)

1. **§0 Round two paragraph:** state that the reduction, (9), (10), the unit exit and the paired supply hold for every
   negative `u<p/4`, `w=p−u` (p≡1 mod 8; the exit needs only p≡1 mod 4). Only (6) and (8) use the gap bound Γ. Keep
   "not a reduction to a smaller ES input or a general payment".
2. **§0 Triage:** mark `BARRIER-SCOPED` as applying to §§1–7. For §§8–9 use a WAVES-line-only class (a sufficient
   criterion with no ES consequence). Update the Review line ("§§8–9 none") to cite this report.
3. **§8 after (6)/(8)** (recommended): record `ν≡−1 mod 8`, and record that `|ν|<9(1−1/S)` (in particular MINIMUM's
   `ν=−1`) forces `|P_m|=1`, hence ★ by §9. This is the explicit interface with MINIMUM §9's `p²−1` exit.
4. **§8 monotonicity paragraph** (minor): give `x_{m−1}=(P_{m−1}+P_m)/(4S)>0` explicitly, and note the possible tie
   `P_{m+1}=−P_m` (e.g. p=41, u=6), which the first-minimizer convention resolves.
5. **§9 paired supply** (minor): add that `χ(p±P_j)` are equal (p≡1 mod 4), so the opposite signs are on the (10)
   cofactors only, and that j=1 is trivial.
6. **Form nits:** §§8–9 reuse `C,H,L,D,E,N,h_i` from §2 (Linnik constant, log X, modulus, auxiliary primes). "Notation
   … is local" covers this, but naming `C` and `h_i` there would help. The parenthetical "stronger version of a Vieta
   restriction I obtained independently" has no content in this note: cite it or drop it.

## Replay (exact integer arithmetic, Python via `uv`, `ulimit -v 2000000`, single process, about 60 s)

Script `/tmp/rigid_r2_replay.py`, reproduced below; it is not committed, per the brief. Coverage:
**(a)** every prime p≡1 (8), p≤40000, and every u<p/4 with χ(u)=−1: 2,402,316 cases. **(b)** 40 Mordell-class primes in
(2·10⁶, 3·10⁶), each with 3000 random u (seed 1), of which about 60k were negative. Asserted in every case: all §8
identities, (6), the monotone structure, (8), (9) at every positive index ≤m, the negative-end comparison, all four
(10) identities, the congruences `T_i≡a_it`, `x_i≡c_iu`, `c_i≡(−1)^i mod 4`, the bounds and opposite signs of the
paired supply for all 1≤j≤m, `gcd(p+P_j,p−P_j)=2`, ν=−1 ⇒ |P_m|=1, and the unit exit with explicit ★ verification and
no unit at ★ zeros. **Zero failures.** Supplementary tally at p≤12000: m is mostly 1–3. Positive `P_m≡1 (4)` occurred
only with m≡2 (4), and negative `P_m≡3 (4)` only with m≡3 (4).

**Not checked:** MINIMUM §§7–10 itself, including the stability alternative that supplies this branch and the bound
Γ≤min(q₀²−3,8q₀−3); whether actual global optimizers are ever unbalanced-complementary at a given p (no optimizer
census was run); §§0–7 (prior reviews); Lean (none exists).

```python
import sys
from math import isqrt

def jac(a, n):
    assert n > 0 and n % 2 == 1
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

def primes(N):
    s = bytearray([1]) * (N + 1); s[0] = s[1] = 0
    for i in range(2, isqrt(N) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(N + 1) if s[i]]

def has3mod4(n):
    while n % 2 == 0: n //= 2
    d = 3
    while d * d <= n:
        while n % d == 0:
            if d % 4 == 3: return True
            n //= d
        d += 2
    return n > 1 and n % 4 == 3

def labels(p, u):
    a = 4 * u
    S = -(-p // a); E = a * S - p
    K = (-pow(p, -1, a)) % a
    R = (p * K + 1) // a; F = S * K - R
    assert (p * K + 1) % a == 0
    return S, E, K, R, F

stats = dict(cases=0, unit=0, unitp=0, unitm=0, star_zero_primes=0, ratio_max=0.0, nu_m1_or_3=0, minus_m=0, Pm_hist={})
fail = []
def check(p, full=True, us=None):
    starzero = not has3mod4(p + 1)
    if starzero: stats['star_zero_primes'] += 1
    rng = us if us is not None else range(1, (p - 1) // 4 + 1)
    for u in rng:
        if 4 * u >= p or jac(u, p) != -1: continue
        w = p - u
        S, E, K, R, F = labels(p, u)
        Z, W, H, V, Gp = labels(p, w)
        G = Z * H - V
        assert Z == 1 and S >= 2 and jac(w, p) == -1
        assert V == p - R
        A = F * W + G * E - E * W; B = F * H + G * K - K * H
        assert A == 1 - 3 * S, (p, u)
        assert B == S * K * H - R * H - V * K
        t = 2 * u - p; z = 2 * R - p
        assert (t * z - 1) % p == 0
        j = (t * z - 1) // p
        assert K == p + t + z + j and H == p - t - z + j
        Q = lambda P, T: (S - 1) * P * P - S * T * T
        nu = Q(p, t); nup = Q(z, j); b = (S - 1) * p * z - S * t * j
        assert nu == 4 * S * u * w - p * p and nu % 4 == 3
        D = nu - nup; assert D == B + 2 * S - 1
        assert nu * nup - b * b == -S * (S - 1)
        M = D * D - 4 * S * (S - 1); assert M != 0
        assert (2 * nu - D - 2 * b) * (2 * nu - D + 2 * b) == M
        Gam = max(abs(A), abs(B))
        assert 3 * abs(D) <= 5 * Gam and 6 * S <= 5 * Gam
        assert 36 * 4 * abs(nu) <= (5 * Gam + 3) ** 2
        # reduction
        Ps = [p]; Ts = [t]; xs = {-1: w, 0: u}
        P, T = p, t
        while True:
            P, T = (2*S-1)*P + 2*S*T, 2*(S-1)*P + (2*S-1)*T
            Ps.append(P); Ts.append(T)
            if len(Ps) > 4 and abs(Ps[-1]) > abs(Ps[-2]) > abs(Ps[-3]): break
        n = len(Ps)
        for i in range(n):
            x = (Ps[i] + Ts[i]) // 2; assert (Ps[i] + Ts[i]) % 2 == 0
            xs[i] = x
            assert Ps[i] % 4 == (1 if i % 2 == 0 else 3)
            if i >= 0: assert Ps[i] == xs[i-1] + xs[i] and Ts[i] == xs[i] - xs[i-1]
        absP = [abs(v) for v in Ps]
        mn = min(absP); m = absP.index(mn)
        assert m >= 1 and Ps[1] == E
        assert all(Ps[i] > 0 for i in range(m)) and all(Ps[i] > Ps[i+1] for i in range(m-1))
        if not all(absP[i] < absP[i+1] for i in range(m, n-1)): print("tie", p, u, Ps[:m+3]); stats["tie"]=stats.get("tie",0)+1
        assert all(absP[i] <= absP[i+1] for i in range(m, n-1)) and all(absP[i] < absP[i+1] for i in range(m+1, n-1))
        assert all(xs[i] > 0 for i in range(m))
        Pm = Ps[m]
        assert Pm * Pm <= 2 * abs(nu)
        assert 2 * 9 * Pm * Pm <= (5 * Gam + 3) ** 2
        stats['ratio_max'] = max(stats['ratio_max'], Pm * Pm / abs(nu))
        stats['Pm_hist'][abs(Pm)] = stats['Pm_hist'].get(abs(Pm), 0) + 1
        if Pm < 0: stats['minus_m'] += 1
        # (9)
        for i in range(m + 1):
            if Ps[i] > 0:
                assert jac(xs[i], Ps[i]) == -(-1) ** (i * (i + 1) // 2), (p, u, i)
        if Pm < 0:
            assert jac(xs[m-1], -Pm) == jac(xs[m-1], Ps[m-1])
        # f, a, h, c
        f = [0, 1]
        while len(f) < n + 2: f.append((4*S-2) * f[-1] - f[-2])
        for i in range(0, (m + 1) // 2 + 1):
            ai = f[i+1] - (2*S-1) * f[i]; hi = f[i+1] - f[i]; ci = f[i+1] + f[i]
            assert ci % 4 == (1 if i % 2 == 0 else 3)
            if 2 * i <= n - 1:
                assert p + Ps[2*i] == 2 * ai * Ps[i] and p - Ps[2*i] == -4 * S * f[i] * Ts[i]
                assert Ts[i] == 2*(S-1)*f[i]*p + ai*t
            if 2 * i + 1 <= n - 1:
                assert p + Ps[2*i+1] == 4 * S * hi * xs[i] and p - Ps[2*i+1] == ci * (Ps[i] - Ps[i+1])
            # paired supply at j=2i, 2i+1 <= m
            if 1 <= 2 * i <= m:
                X, Y = ai, -Ts[i]
                assert 0 < X < p and 0 < Y < p and jac(X, p) * jac(Y, p) == -1
            if 2 * i + 1 <= m:
                X, Y = xs[i], ci
                assert 0 < X < p and 0 < Y < p and jac(X, p) * jac(Y, p) == -1
                assert (xs[i] - ci * u) % p == 0
        for jj in range(1, m + 1):
            from math import gcd
            assert gcd(p + Ps[jj], p - Ps[jj]) == 2
        if nu in (-1, 3): stats['nu_m1_or_3'] += 1; assert abs(Pm) == 1
        if abs(Pm) == 1:
            stats['unit'] += 1
            if Pm == 1:
                stats['unitp'] += 1; assert m % 4 == 2
                d = Ps[m // 2]; assert d % 4 == 3 and (p + 1) % d == 0
            else:
                stats['unitm'] += 1; assert m % 4 == 3
                i = (m - 1) // 2; ci = f[i+1] + f[i]; assert ci % 4 == 3 and (p + 1) % ci == 0
            assert not starzero
            # explicit star solution
            C_ = None
            for q in range(3, p + 2, 4):
                if (p + 1) % q == 0: C_ = (q + 1) // 4; z0 = (p + 1) // q; break
            x1, x2, x3 = C_ * z0, p * C_ * z0, p * C_
            assert 4 * x1 * x2 * x3 == p * (x2 * x3 + x1 * x3 + x1 * x2)
        stats['cases'] += 1

N = int(sys.argv[1])
for p in primes(N):
    if p % 8 == 1: check(p)
print('full range p<=%d, p=1 mod 8' % N, {k: v for k, v in stats.items() if k != 'Pm_hist'})
print('|P_m| hist (first 12):', sorted(stats['Pm_hist'].items())[:12])
# large Mordell primes with sampled u
import random
random.seed(1)
big = [p for p in primes(3 * 10**6) if p > 2 * 10**6 and p % 840 in (1, 121, 169, 289, 361, 529)][:40]
for p in big:
    us = [random.randrange(1, p // 4) for _ in range(3000)]
    check(p, us=us)
print('after big Mordell sample', {k: v for k, v in stats.items() if k != 'Pm_hist'})
```

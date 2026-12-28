# REVIEW_DUAL_OPUS — independent hostile review of z122 `notes/z122/DUAL.md` at `fb324cb9e`

Reviewer: Claude Opus 5.5 (side agent `z122-rdual`), cross-lab review of Astra (GPT) work. Read the note via
`git show fb324cb9e:notes/z122/DUAL.md`. The diff `b417d43b5..fb324cb9e` touches only that note: no lane scripts or data,
and no finite-computation claim. Dependencies read: `notes/z121/REM.md` §§1–7.1, `notes/z121/ESCAPE.md` §§1–2,5,8,
`notes/z121/CROSS.md` §§2–4.

## 0. Verdict

**ACCEPT-WITH-FIXES** (minor: wording, scope and labelling only). I found no mathematical error in §§1–9 at the level I
checked (§2 below). No CLAIMED proof or disproof of ES. No major flaw. No service issue.

Triage: agree with **BARRIER-SCOPED**, to be merged into the existing REM/PIVOT defect-reset line in FRONTIER §6. §4, the
positive inverse exits on the same small data, belongs in the same line as a METHOD-CX remark. STATUS delta: none (agree).
Label: agree with PROVED rel. Dirichlet GRH, which is the campaign convention for the Lean-checked, unrefereed
Dirichlet GRH (z84 `LIT_SCOUT` §2). It needs the additions in fix F2.

## 1. Required fixes (by location)

* **F1 (§0 Scope, required).** State the regime. `v,t≍X^{1/5000}`, `q≍X^{.008}` and `H=V^{1/20}` describe a thin
  constructed family, not typical primes and not the `q≍p^.49` regime of REM §2. The theorem is asymptotic, has no
  effective onset, and is numerically vacuous at testable sizes. For example, H≥2 already needs `log₂X≥10⁵`, and §8
  needs `H₀≥16`. REM §2 carries this kind of disclaimer.
* **F2 (§0 Label, required).** Add the internal results that are used:
  * ESCAPE §2/CROSS §2, the three-pivot opposite-divisor criterion;
  * ESCAPE §8 (9), used for "the ESCAPE §8 pair still fails" in §§1,4,8;
  * CROSS §4, the spacing argument that §7 re-proves;
  * fixed-AP PNT, used for L.
* **F3 (§2, wording).** The letter `a` is used for both `(w+σ)/5` and `(w+t)/5` in consecutive sentences. Rename them
  (e.g. `a_σ`, `a_t`) and state that `k₁=4va_σ−1=(q+4vσ)/5` and `k₂=4va_t−1=(q+b)/5`, the labels used in §§4,8. Also
  say explicitly that `k₁` for σ=−1 is the floor run, so its label is not the least activating one; §2 says this only
  parenthetically.
* **F4 (§8 proof, required one-liner).** "For σ=1 even `4v|Y_ki`" uses `16|p−1`, not only `p≡1 mod 8`. That holds
  because `16|lcm(1,…,H₀)` once `H₀≥16`, but the note does not say so. My toy replay with `H₀=8`, which gives only
  `p≡1 mod 8`, fails exactly this claim. With `p≡1 mod 16` it passes; see §3.
* **F5 (§2 or §6 intro, clarity).** Say explicitly that the §2 theorem is existential in `(v,t,q)`. §6.1 bounds the
  progression labels only *on average over* v (or t), whereas §8 ("for any of the small data") holds per pair because
  its short list is reduced to `O(H²)` labels. The note implies this in §5 ("also if obtained on average") but never
  states it in the theorem.
* **F6 (§0 Result, optional).** The Result sentence omits the §8 corollary (pins at both centres, separate choice of p)
  and the §9 supplement (supply of candidates only). Either mention them or point to them.
* **F7 (notation, optional).** Several letters are redefined locally without warning:
  * A,B,C,D in (2), the §5 table and §6;
  * c in (1) and the X-resonance c in §6.2;
  * X both as the scale and in `X_k`;
  * V for the scale, while REM (1)'s V is different.

  One sentence at §5 and §6 would remove the ambiguity.
* **F8.** Fill the `Review:` line with this file.

## 2. Line-by-line checks of the main deductions

**§1.** I checked the following and found them correct:
* (1), by reducing `qQ=bp+5` mod q; `c≡1 mod 4`;
* `5K=q+4ve`, so `q|Y_K` iff `e≡t mod q`.

I re-derived the private-factor bound:
* Case `A+B≡0`: `4bDA²≡1` gives `DA²≥(k+1)/(4b)`, and `AB≥k/2`.
* Case `B≡bA`: `4b²DA²≡−1` and `4DB²≡−1`. Also `B≠bA` because `t∤Y_k`, so `max(B,bA)≥k`.
* All pair products are therefore `≥√(k−1)/(2b)`. The bound is weak but correct. Brute force found no violation; see §3.

**§§2–3, construction.** I checked every congruence consequence by hand and numerically:
* `vw−st=1`, `M|s`, `2Mw<q`, w odd;
* `w≡−σ`, `W≡σ`, `Q≡−1 mod 5`; `(w+t)/5` and `(W+v)/5` are integral; `tW−vu=1`;
* `χ(q)=−1`, from REM (2) with `(w/5)=1`; `χ(Q)=−1`, from `χ(5)=1`;
* `(w,t)=1`, so the bottom is at the REM (3) floor;
* `bp+5≡1` at every pinned odd prime `≤H₀` except 5 and at L. This explains the choice `v≡t≡1 mod L`. At 5 the value is
  `≡−4`.
* The (15) exclusion: q fails mod v and mod t; Q is `≡−1 mod v`, `≡−5 mod t`; the trivial divisors are `≢−1,−5 mod 4b`.
  There are 8 classes for the proper divisors, and the deletion sum is dominated by the sieve supply because
  `b≫(log X)^{C+1}`.
* The induction with REM (12) exhaustivity: `m≥Z=V^40≫b²H₀⁴`. The small case `m|λ` has `W_new≥(3m−1)/4`, and both
  output signs are positive.

The GRH/sieve bookkeeping is plausible: level `X^.2`, sifting limit `X^.02`, total remainder `X^.7`, against main terms
`≥X^.94/log X`. I did not redo it in detail.

**§4.** I checked:
* `k₁,k₂` integral and `≡3 mod 4`; `k_i≡−1 mod v`, so `p≡1 mod v` gives `v|Y`;
* the opposite pairs `(v,d₁)` and `(q,d₂)`; `q|Y_{k₂}` because `e=t`;
* `d_i∤Q` because `0<|5k_i−b|<d_i`;
* the ESCAPE (9) failure from `t∤Y`;
* the p modulus is `≈V^{282}=X^{.0564}`.

I built explicit ES triples numerically for both signs (§3).

**§5.**
* The reset at listed k depends only on `(k,R,p)`, so it is state-independent. This is essential for "from any state",
  and it holds.
* The equivalence between the static pivot and the R=1 reset holds, including the valuation shape `z=DA²` of divisors of
  `C_k²`. Brute force confirmed it.
* Short case `k=mq`: I re-derived `ij=5bm²`, `(Ri−5m)(i−5m)=0`, and the mod-v and mod-t contradictions.
* Long table: all four rows are right (`qF=p+4sw`, `b·4sw=(q+1)(q+5)`).
* Long case: I checked `(Ri−C)(i−C)=0`. The `i=0` branch needs the existence of a split `d|k+1`, `N/d|k+R`, which holds
  prime by prime. The `C=5` case at Q reduces to `4b∤Q+1` (`4t∤u`) and `4b∤Q+5` (`Q≡−1 mod v`).

**§6.**
* The harmonic lemma is fine since `log X=V^{o(1)}`.
* 6.1: Y is fixed mod `qk` even when `q|k`. The reduction to (4) holds in every role assignment. For X, the
  `A+pB` test reduces to `4DB²≡−1`, whichever letter is largest; I checked this by substituting `p=4X_k−k`.
* The averaging over v or t is legitimate. For fixed `(x,y)` there are `V^{o(1)}` choices of k, then `V^{o(1)}` of
  `v_i|k+1−d`, and `i,v_i` determine v. Every pair has the same lower bound on supply, so some pair survives (cf. F5).
* 6.2: I checked `0<c≪H` for Y. For X, `c≡1 mod v` and `c≡5 mod t`, so `c>V`. All substituted values are smaller than
  k. Quadratics cannot vanish (positivity, or c odd at power one). The linear equalities `cB=bA` and `cB=5A` force
  `v|Y` and `c/(c,5)|X` respectively, each deleted at cost `O(X/(qV))`.
* 6.3: the six residue conditions mod q are right; the only possible equality is `bA=5B`, which forces `v|X`.

**§7.**
* Additive II: comparing coefficients is exact. `B|A` happens only for `F+h`. At `h=0`, `w∤(su)²`. At `h≠0`, the
  bound `(q+1,C)≤b|h|` holds.
* Additive I: comparing the polynomial identity gives `j=(A+B)/C`, which survives only at Q. There
  `D=b(p+Q)/20`, which needs `v|X_Q`; I verified this numerically.
* Inverse: (5) is re-derived correctly. When the right side vanishes, the case analysis is complete:
  * line 1: `j∈{1,q}`;
  * line 2: `j∈{1,5,q,5q}`;
  * only `j=q, h=b` survives. It gives `Y=Q(p+q)/20` (verified), which needs `p≡−q mod v`.
* In the spacing argument: `J′>0`, the fractions are distinct, `O(1+J′)` per `(D,l)`, and the total is `≪X^{.71}` per
  label. The `n=0` branch is bounded by `√(|C|X)`.

**§8.**
* `p≡1 mod v` makes `p≢−q mod v` automatic, and the deletion is correctly replaced by `p≢5 mod t`, since
  `Q≡−5 mod t`.
* The reduced labels are all `≫q/b`, including the residues `±p, ±1/p mod q`, because `5∤b`.
* The per-pair gain of `1/v`: Y is fixed mod `kqv` even when `v|k`, and stripping one v when `v|k+1` is right.
* In the linear-equality cases t or c must divide a letter below `V^.5`, which is impossible.
* Labels `≡3 mod 4` near `k_i` cannot have `v|k`.
* Gap: F4.

**§9.**
* Local identities: `4qu≡q+1` and `4qW≡−(1+5q)` modulo the pinned primes.
* Signs: `χ(u)=−χ(w)` and `χ(W)=−χ(s)`. Since `χ(s)=χ(w)=1` is forced at primes above U, p is 1 below U, and
  `χ(2)=1`, both arms are negative. The role of `q≡2 mod L` is to keep `L∤sw`.
* `q∤uW` is needed because q itself is negative.
* Each divisor in the construction is proper, thanks to the spare 7 or 3.
* The bridge identities `tp+w=qu` and `vp+5s=qW` hold. "Gap and bridge" is labelled as an assessment, correctly.

**Screens and scope.**
* F1: correct.
* F2: in my toy §4 instances all three denominators are even (`v₂(Y)=1`, j even), consistent with "can pay eight". This
  is an existence remark only.
* F3, F4: fine.
* Scope is otherwise accurate: no all-starts claim, ★ elsewhere, and §8 is a separate choice of p.

## 3. Independent replay (Python and sympy, one process, `ulimit -v 3000000`, `timeout ≤900`, `<1 GB`)

The scripts, inlined in the Appendix, were run from `/tmp`. They check identities and the deterministic sub-claims at
toy and moderate scale, with all §3 classes at `M=16, H₀=8, L=11`:

1. **§3 instance, σ=±1.** The instances have `v≈10⁴`, `q≈2·10¹²`, `p≈10⁴⁰`. All §3 identities listed in §2 hold, as do
   the four long-table rows, `X_F=su`, (1) at `c=1,5,9`, `5K=q+4ve`, `Y_{(Q+b)/5}=Q(p+q)/20` and `4D=jQ−1 ⇒
   D=b(p+Q)/20`. **PASS.**
2. **§4, explicit payments, σ=±1.** I used `d_i≈q³` with the CRT pins and `p≈10¹⁰⁰`. The following hold at both
   `k₁,k₂`:
   * the opposite pair divides Y, with `v|Y` and `t∤Y`, and `q|Y` only at `k₂`;
   * the triple `4/p=1/(pY)+1/(jY/A)+1/(jY/B)` holds exactly (Fractions);
   * `d_i∤Q`;
   * the ESCAPE §8 pair fails at `k₂` (`D∤Y²`, with `Dq=4vtY`).

   **PASS.**
3. **§8, σ=1, `4v|Y_ki`.** Both labels have `k_i≡15 mod 16`. With `p≡1 mod 8` only, the claim **FAILS** (toy artifact,
   F4). With `p≡1 mod 16` it **PASSES**.
4. **Three-pivot criterion and static/R=1 equivalence.** I compared brute-force two-term completions after `X_k, pC_k,
   pY_k` with opposite-divisor tests, and the static test with `∃z|C_k², 4z≡−p mod k`. This covered 639 pairs (p<400
   prime `≡1 mod 4`, k<80). **0 mismatches.**
5. **§5 deterministic resets.** Solutions of (3) were enumerated by full factorization of `(k+1)(k+R)`:
   * at `k=mq` with `m∈{1,5,9,13}`, four p lifts each, and `R≤41`;
   * at `k=Q` with `R≤41`;
   * at scale `q≈10¹⁴`, `p≈10³⁴`.

   Every solution found (5–7 per sign) preserves `5/b`, so `j=0`. **PASS.**
6. **§1 private-factor bound.** 3300 primes in the `c=1` progression with `t∤Y` and `(b,k)∈{(12,20003),(28,40023),
   (12,2023)}` gave 35 opposite pairs. No pair product was below the bound (minimum ratio 65). **PASS** (weak test).
7. **§9 toy, lists {13} and {17}, with `7²` and `3²`.** The following hold:
   * `13·49|u` and `17·9|W`;
   * `χ(s)=χ(w)=1` and `χ(u)=χ(W)=−1`;
   * both arms are prime to `qQ`, and `tW−vu=1`;
   * the bridge identities;
   * the constructed divisors are `≡3 mod 4`, negative, proper and prime to `bp+5`.

   **PASS.**

**Not checked:**
* any replay of the asymptotic regime, which is vacuous at feasible sizes;
* the GRH/sieve constants and remainder sums in detail;
* uniformity of the sieve lower bound across pairs, beyond plausibility;
* the GRH supply of `d_i` in §4 and of v,t,q under the extended §9 moduli;
* the PNT count of the §9 lists;
* any reproof of REM/ESCAPE/CROSS results beyond reading the cited sections;
* literature and priority.

## Appendix: replay code
```python
# Opus replay of z122 DUAL (fb324cb9e): identities and deterministic sub-claims at small/moderate scale.
from fractions import Fraction as Fr
from math import gcd
from sympy import isprime, divisors, factorint, nextprime
from sympy.ntheory.modular import crt
from sympy.functions.combinatorial.numbers import legendre_symbol, jacobi_symbol
import random, sys, itertools

random.seed(1)
fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg); print("FAIL:", msg)

def chi(a, p):
    a %= p
    return jacobi_symbol(a, p)

def find_prime_in(mods_res, lo, extra=lambda x: True, step_limit=10**7):
    ms = [m for m, r in mods_res]; rs = [r for m, r in mods_res]
    r, m = crt(ms, rs)
    r, m = int(r), int(m)
    x = r + ((lo - r) // m + 1) * m
    for _ in range(step_limit):
        if isprime(x) and extra(x):
            return x
        x += m
    raise RuntimeError("no prime")

def build(sigma, Vlo=60, Zexp=12, Xexp=40, M=16, H0=8, L=11, extra_p=None, start_p=None):
    """Section 3 planting at toy scale. Primes <=H0 odd except 5: 3,7."""
    small = [3, 7]
    v = find_prime_in([(M, (-(M - 1) // 3) % M), (5, (-sigma) % 5), (3, 1), (7, 1), (L, 1)], Vlo)
    t = find_prime_in([(4, sigma % 4), (5, sigma % 5), (3, 2), (7, 6), (L, 1)], 2 * v)
    b = 4 * v * t
    q = find_prime_in([(8 * M * t, -1 % (8 * M * t)), (v, (-5) % v), (5, (-4 * v * sigma) % 5)], 10 ** Zexp)
    # 4v | q+5 : q = -5 mod v and q = 3 mod 4 (from -1 mod 8)
    assert (q + 5) % (4 * v) == 0
    s = (q + 1) // (4 * t); w = (q + 5) // (4 * v)
    pmods = [(840, 1), (L, L - 1), (q, (-5 * pow(b, -1, q)) % q)]
    if extra_p: pmods += extra_p
    p = find_prime_in(pmods, start_p or 10 ** Xexp)
    return dict(v=v, t=t, b=b, q=q, s=s, w=w, p=p, sigma=sigma, M=M)

def site(d):
    v, t, b, q, s, w, p = (d[k] for k in "v t b q s w p".split())
    assert (p * t + w) % q == 0
    u = (p * t + w) // q
    Q = 4 * v * u - 1
    W = (Q + 5) // (4 * t)
    F = 4 * s * u - p
    d.update(u=u, Q=Q, W=W, F=F)
    return d

def check_section3(d):
    v, t, b, q, s, w, p, u, Q, W, F, sg, M = (d[k] for k in "v t b q s w p u Q W F sigma M".split())
    check(q * Q == b * p + 5, "qQ=bp+5")
    check(v * w - s * t == 1, "vw-st=1")
    check(s % M == 0, "M|s")
    check(2 * M * w < q, "2Mw<q")
    check(w % 2 == 1, "w odd")
    check((w + sg) % 5 == 0 and (5 * ((w + sg) // 5) - w) == sg, "a=(w+sigma)/5 excess sigma")
    check((w + t) % 5 == 0, "(w+t)/5 integral")
    check((Q + 5) % (4 * t) == 0 and (W + v) % 5 == 0, "W integral,(W+v)/5 integral")
    check(W % 5 == sg % 5, "W=sigma mod 5")
    check(Q % 5 == 4, "Q=-1 mod 5")
    check(chi(q, p) == -1 and chi(Q, p) == -1, "chi(q)=chi(Q)=-1")
    check(gcd(w, t) == 1 and u % t != 0, "(w,t)=1, t not| u")
    check(Q % v == v - 1 and Q % t == (-5) % t, "Q=-1 mod v, -5 mod t")
    check(t * W - v * u == 1, "tW-vu=1")
    check(q * F == p + 4 * s * w and 4 * s * w * b == (q + 1) * (q + 5), "qF=p+4sw, b*4sw=(q+1)(q+5)")
    check((p + F) % 4 == 0 and (p + F) // 4 == s * u, "X_F=su")
    check(gcd(s, w) == 1 and gcd(w, u) == 1, "(s,w)=(w,u)=1")
    # no divisor of qQ in -1,-5 mod 4b among q,Q,1,qQ
    for m in (1, q, Q, q * Q):
        check(m % (4 * b) not in ((-1) % (4 * b), (-5) % (4 * b)), "trivial divisors not -1,-5 mod 4b")
    # bp+5 is unit at small pinned primes and L
    for l in (2, 3, 5, 7, 11):
        check((b * p + 5) % l != 0, f"bp+5 unit mod {l}")
    # long table A k = B p + C for some h
    for h in (-4, 0, 4, 8):
        k = Q + h; check(q * k == b * p + 5 + h * q, "line Q+h")
        k = F + h; check(q * k == p + 4 * s * w + h * q, "line F+h")
        k = 5 * F + h; check(q * k == 5 * p + 20 * s * w + h * q, "line 5F+h")
    # reverse alignment (Q+b)/5
    k = (Q + b) // 5; check((Q + b) % 5 == 0, "(Q+b)/5 integral")
    Yk = (p * k + 1) // 4
    check(4 * Yk == p * k + 1 and 20 * Yk == Q * (p + q), "Y_(Q+b)/5 = Q(p+q)/20")
    # additive I at Q: j=(q+b)/5, 4D=jQ-1 -> D=b(p+Q)/20
    j = (q + b) // 5
    check((j * Q - 1) * 5 == b * (p + Q) and (q + b) % 5 == 0, "4D=jQ-1, D=b(p+Q)/20")
    # (1): labels forcing q|Y_k: 5k=cq+b, 20R=cp+Q
    for c in (1, 5, 9):
        if (c * q + b) % 5 == 0:
            k = (c * q + b) // 5
            if k % 4 == 3:
                Yk = (p * k + 1) // 4
                check(Yk % q == 0 and 20 * (Yk // q) == c * p + Q, f"(1) at c={c}")
    # K=4va-1 relation 5K=q+4ve
    for a in ((w + sg) // 5, (w + t) // 5):
        K = 4 * v * a - 1; e = 5 * a - w
        check(5 * K == q + 4 * v * e, "5K=q+4ve")
    return True

def ytest_pairs(Y, k):
    """all opposite pairs (A,B) coprime, A*B|Y, A+B=0 mod k  (Y factored)."""
    out = []
    ds = divisors(Y)
    S = set()
    for A in ds:
        for B in ds:
            if A <= B and gcd(A, B) == 1 and (Y // A) % B == 0 and (A + B) % k == 0:
                out.append((A, B))
    return out

def check_section4(sigma):
    # choose small data then p with extra pins; keep sizes small enough for factoring Y (we only check constructed pair)
    d = build(sigma, Vlo=60, Zexp=8, Xexp=30)
    v, t, b, q, s, w = (d[k] for k in "v t b q s w".split())
    k1 = (q + 4 * v * sigma) // 5; k2 = (q + b) // 5
    check((q + 4 * v * sigma) % 5 == 0 and k1 % 4 == 3 and k2 % 4 == 3, "k1,k2 integral 3 mod 4")
    Z = q
    d1 = find_prime_in([(k1, (-v) % k1)], Z ** 3)
    d2 = find_prime_in([(k2, (-q) % k2)], Z ** 3)
    # class mod t avoiding p k_i = -1
    bad = {(-pow(k1, -1, t)) % t, (-pow(k2, -1, t)) % t, 0}
    ct = next(c for c in range(1, t) if c not in bad)
    extra = [(v, 1), (t, ct), (d1, (-pow(k1, -1, d1)) % d1), (d2, (-pow(k2, -1, d2)) % d2)]
    d = build(sigma, Vlo=60, Zexp=8, Xexp=30, extra_p=extra, start_p=10 ** 30)
    site(d); check_section3(d)
    p, Q = d["p"], d["Q"]
    for (k, A, B, name, needq) in ((k1, v, d1, "k1", False), (k2, q, d2, "k2", True)):
        Y = (p * k + 1) // 4
        check(Y % A == 0 and Y % B == 0 and (A + B) % k == 0 and gcd(A, B) == 1, f"{name}: opposite pair divides Y")
        check(Y % v == 0 and Y % t != 0, f"{name}: v|Y, t not|Y")
        check((Y % q == 0) == needq, f"{name}: q|Y iff k2")
        jj = (A + B) // k
        x, y = jj * Y // A, jj * Y // B
        check(Fr(4, p) == Fr(1, p * Y) + Fr(1, x) + Fr(1, y), f"{name}: explicit ES triple")
        check(5 * k - b != 0 and abs(5 * k - b) < B and (Q % B) != 0, f"{name}: d_i not| Q")
    # ESCAPE section 8 pair at k2 (e=t): D=(Q K -1)/4 must divide Y^2 -- should FAIL since t not| Y
    K = k2; Y = (p * K + 1) // 4; D = (Q * K - 1) // 4
    check((Y * Y) % D != 0, "ESCAPE s8 pair fails at k2")
    check(D * q == 4 * v * t * Y, "D = 4vtY/q at e=t")
    if sigma == 1:
        check(((p * k1 + 1) // 4) % (4 * v) == 0 and ((p * k2 + 1) // 4) % (4 * v) == 0, "sigma=1: 4v|Y_ki (s8)")
    return d

def three_pivot_bruteforce(p, k):
    """Brute-force: does 4/p - 1/D split as 1/x+1/y for D in {X_k, pC_k, pY_k}?"""
    res = []
    for D in ((p + k) // 4, p * ((k + 1) // 4), p * ((p * k + 1) // 4)):
        r = Fr(4, p) - Fr(1, D)
        n, dd = r.numerator, r.denominator
        ok = False
        x = dd // n + 1
        while x * n <= 2 * dd:
            rem = r - Fr(1, x)
            if rem > 0 and rem.numerator == 1: ok = True; break
            x += 1
        res.append(ok)
    return res

def three_pivot_divisor(p, k):
    X = (p + k) // 4; C = (k + 1) // 4; Y = (p * k + 1) // 4
    def opp(N):
        ds = divisors(N)
        return any(gcd(a, b) == 1 and (N // a) % b == 0 and (a + b) % k == 0 for a in ds for b in ds)
    return [opp(p * X), opp(p * C), opp(Y)]

def static_vs_reset(p, k):
    C = (k + 1) // 4
    reset = any((4 * z + p) % k == 0 for z in divisors(C * C))
    return reset

def check_pivots():
    n = 0
    for p in (x for x in range(13, 400) if isprime(x) and x % 4 == 1):
        for k in range(3, min(p, 80), 4):
            if gcd(k, p) != 1: continue
            bf = three_pivot_bruteforce(p, k); dv = three_pivot_divisor(p, k)
            check(bf == dv, f"pivot criterion p={p} k={k} {bf} {dv}")
            check(dv[1] == static_vs_reset(p, k), f"static<->R=1 reset p={p} k={k}")
            n += 1
    return n

def reset_sols(p, k, R, fac_k1=None, fac_kR=None):
    Uv = (k + 1) * (k + R)
    assert Uv % 16 == 0
    N = Uv // 16
    f = dict(factorint((k + 1)))
    for pr, e in factorint(k + R).items(): f[pr] = f.get(pr, 0) + e
    f[2] -= 4
    if f[2] == 0: del f[2]
    sols = []
    primes = list(f.items())
    def rec(i, cur):
        if i == len(primes):
            if (4 * cur + p) % k == 0: sols.append(cur)
            return
        pr, e = primes[i]
        x = 1
        for _ in range(e + 1):
            rec(i + 1, cur * x); x *= pr
    rec(0, 1)
    return [(z, N // z) for z in sols]

def check_section5(sigma):
    # moderate scale: q >> b^2 m^2 H0
    d = build(sigma, Vlo=40, Zexp=14, Xexp=34); site(d); check_section3(d)
    v, t, b, q, p, Q = (d[k] for k in "v t b q p Q".split())
    tested = 0; ratio_pres = 0
    for m in (1, 5, 9):
        k = m * q
        if k % 4 != 3: continue
        # vary p mod m-part freely: test several primes p' = p + j*q*840*11 (same mod q)
        for j in range(0, 6):
            pp = p + j * q * 840 * 11
            for R in range(1, 9, 4):
                for (z, zs) in reset_sols(pp, k, R):
                    tested += 1
                    if Fr(R, 4 * zs) == Fr(5, b): ratio_pres += 1
                    else: check(False, f"k=mq reset changes ratio m={m} R={R}")
    # k = Q, C=5 : deterministic claim, all solutions preserve 5/b
    for R in (1, 5):
        for (z, zs) in reset_sols(p, Q, R):
            tested += 1
            check(Fr(R, 4 * zs) == Fr(5, b), f"k=Q reset R={R} changes ratio")
    return tested, ratio_pres

def check_section9():
    # toy: first list {13}, second list {17}; precision 7^2 (u side), 3^2 (W side); L=11 -> q=2 mod L
    sigma = 1; M = 16
    v = find_prime_in([(M, (-(M - 1) // 3) % M), (5, (-sigma) % 5), (9, 1), (49, 1), (11, 1), (13, 1), (17, 1)], 60)
    t = find_prime_in([(4, sigma % 4), (5, sigma % 5), (9, 8), (49, 48), (11, 1), (13, 12), (17, 16)], 2 * v)
    b = 4 * v * t
    inv5_9 = pow(5, -1, 9); inv5_17 = pow(5, -1, 17)
    q = find_prime_in([(8 * M * t, -1 % (8 * M * t)), (v, (-5) % v), (5, (-4 * v * sigma) % 5),
                       (11, 2), (13, 12), (49, 48), (17, (-inv5_17) % 17), (9, (-inv5_9) % 9)], 10 ** 10)
    s = (q + 1) // (4 * t); w = (q + 5) // (4 * v)
    big = [l for l in factorint(s * w) if l > 17 and l != 5]
    def extra(p):
        if not all(legendre_symbol(p % l, l) == 1 and (b * p + 5) % l != 0 for l in big): return False
        u = (p * t + w) // q
        Q = 4 * v * u - 1; W = (Q + 5) // (4 * t)
        return u % q != 0 and W % q != 0 and Q % q != 0
    p = find_prime_in([(840 * 3 * 7 * 13 * 17, 1), (11, 10), (q, (-5 * pow(b, -1, q)) % q)], 10 ** 36, extra)
    d = site(dict(v=v, t=t, b=b, q=q, s=s, w=w, p=p, sigma=sigma, M=M))
    u, W, Q = d["u"], d["W"], d["Q"]
    check(p % 49 == 1 and p % 9 == 1 and p % 13 == 1 and p % 17 == 1, "s9 p pins")
    check(u % (13 * 49) == 0, "s9: 13*49 | u")
    check(W % (17 * 9) == 0, "s9: 17*9 | W")
    check(chi(s, p) == 1 and chi(w, p) == 1, "s9: chi(s)=chi(w)=1")
    check(chi(u, p) == -1 and chi(W, p) == -1, "s9: chi(u)=chi(W)=-1")
    check(gcd(u, Q) == 1 and gcd(W, Q) == 1 and gcd(u * W, q) == 1, "s9: arms prime to qQ")
    check(t * W - v * u == 1, "s9: tW-vu=1")
    check(q * W == v * p + 5 * s and q * u == t * p + w, "s9: bridge pairs cp+a")
    # construct one divisor d of u: negative prime factor times 7 if needed times 13
    fu = factorint(u)
    neg = [l for l in fu if l > 2 and chi(l, p) == -1]
    check(len(neg) > 0, "s9: u has a negative prime factor")
    l0 = neg[0]; dd = l0 * (7 if l0 % 4 == 1 else 1)
    for dsub in (dd, dd * 13):
        check(dsub % 4 == 3 and chi(dsub, p) == -1 and u % dsub == 0 and dsub < u and gcd(dsub, b * p + 5) == 1,
              "s9: divisor d of u is 3 mod 4, negative, proper, prime to bp+5")
    return d

if __name__ == "__main__":
    for sg in (1, -1):
        d = site(build(sg)); check_section3(d)
        print("s3 ok sigma", sg, {k: d[k] for k in "v t q".split()}, "p digits", len(str(d["p"])))
    for sg in (1, -1):
        d = check_section4(sg)
        print("s4/s8 explicit payments ok sigma", sg, "p digits", len(str(d["p"])))
    print("pivot criterion & static<->R=1 reset pairs tested:", check_pivots())
    for sg in (1, -1):
        print("s5 k=mq,Q resets tested (solutions, ratio-preserving):", check_section5(sg))
    d = check_section9(); print("s9 ok", {k: d[k] for k in "v t q".split()})
    print("FAILS:", len(fails))
```

```python
# extra.py (F4 check, R<=41 stress)
import warnings; warnings.filterwarnings("ignore")
from replay import *
from math import isqrt
# (a) s8 sigma=1 with p = 1 mod 16
d = build(1, Vlo=60, Zexp=8, Xexp=30, extra_p=None)
v,t,b,q = d['v'],d['t'],d['b'],d['q']
k1=(q+4*v)//5; k2=(q+b)//5
print("k1,k2 mod 16:", k1%16, k2%16, "v mod 16", v%16, "q mod 16", q%16)
p = find_prime_in([(840*2,1),(11,10),(q,(-5*pow(b,-1,q))%q),(v,1)], 10**30)
for k in (k1,k2):
    Y=(p*k+1)//4; print(" p=1 mod 16,v:", Y%(4*v)==0)
# (b) s5 stress, R up to 41
fails0=len(fails)
for sg in (1,-1):
    d = build(sg, Vlo=40, Zexp=14, Xexp=34); site(d)
    v,t,b,q,p,Q = (d[x] for x in "v t b q p Q".split())
    n=0; pres=0
    for m in (1,5,9,13):
        k=m*q
        if k%4!=3: continue
        for j in range(4):
            pp=p+j*q*840*11
            for R in range(1,42,4):
                for z,zs in reset_sols(pp,k,R):
                    n+=1; ok = Fr(R,4*zs)==Fr(5,b); pres+=ok
                    check(ok, f"mq stress m={m} R={R}")
    for R in range(1,42,4):
        for z,zs in reset_sols(p,Q,R):
            n+=1; ok=Fr(R,4*zs)==Fr(5,b); pres+=ok; check(ok,f"Q stress R={R}")
    print("s5 stress sigma",sg,"solutions",n,"ratio-preserving",pres)
# (c) private-factor bound (2) at k2 (c=1), t not| Y
def pf_test(trials=300):
    sg=1
    v = find_prime_in([(16,11),(5,4),(3,1),(7,1),(11,1)], 40)
    t = find_prime_in([(4,1),(5,1),(3,2),(7,6),(11,1)], 2*v)
    b=4*v*t
    q = find_prime_in([(128*t,128*t-1),(v,(-5)%v),(5,(-4*v)%5)], b*b//50)
    k=(q+b)//5; assert k%4==3
    bound = isqrt(k-1)/(2*b)
    p0=(-5*pow(b,-1,q))%q
    cnt=pay=viol=0; x=p0
    while cnt<trials:
        x+=q
        if not (x%4==1 and isprime(x)): continue
        Y=(x*k+1)//4
        if Y%t==0: continue
        assert Y%q==0
        cnt+=1
        f=factorint(Y)
        ds=divisors(Y)
        for A1 in ds:
            for B1 in ds:
                if A1<B1 and gcd(A1,B1)==1 and (Y//A1)%B1==0 and (A1+B1)%k==0:
                    pay+=1
                    # place marked q: strip one q from whichever member contains it, else from D
                    if A1%q==0: A,B=A1//q,B1
                    elif B1%q==0: A,B=B1//q,A1
                    else: A,B=A1,B1
                    D=Y//q//(A*B) if (A1%q==0 or B1%q==0) else Y//(A1*B1)//q
                    prods=(D*A,D*B,A*B)
                    if min(prods)<bound: viol+=1; print("viol",x,A1,B1,prods,bound)
    return dict(v=v,t=t,q=q,k=k,bound=bound,primes=cnt,pairs=pay,violations=viol, kgt4b2=k>4*b*b+1)
print("private-factor bound:", pf_test())
print("new FAILS", len(fails)-fails0)
```

```python
# pf.py (private-factor bound, last three runs used)
import warnings; warnings.filterwarnings("ignore")
from sympy import isprime, divisors, nextprime
from math import gcd, isqrt
def run(v,t,qlo,trials):
    b=4*v*t
    q=qlo
    while True:
        q=nextprime(q)
        if (q+b)%5==0 and ((q+b)//5)%4==3 and gcd(q,b)==1: break
    k=(q+b)//5; bound=isqrt(k-1)/(2*b)
    p=(-5*pow(b,-1,q))%q; cnt=pay=viol=0; minratio=1e99
    while cnt<trials:
        p+=q
        if p%4!=1 or not isprime(p): continue
        Y=(p*k+1)//4
        if Y%t==0: continue
        assert Y%q==0
        cnt+=1
        ds=divisors(Y)
        for A1 in ds:
            for B1 in ds:
                if A1<B1 and gcd(A1,B1)==1 and (Y//A1)%B1==0 and (A1+B1)%k==0:
                    pay+=1
                    if A1%q==0: A,B=A1//q,B1
                    elif B1%q==0: A,B=B1//q,A1
                    else: A,B=A1,B1
                    D=(Y//q)//(A*B)
                    m=min(D*A,D*B,A*B); minratio=min(minratio,m/bound)
                    if m<bound: viol+=1
    return dict(b=b,q=q,k=k,bound=round(bound,2),primes=cnt,pairs=pay,viol=viol,min_ratio=round(minratio,3))
#
#
#
print(run(1,3,10**5,1500))
print(run(1,7,2*10**5,1500))
print(run(1,3,10**4,1500))
```

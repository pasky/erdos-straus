# Hostile cross-lab review (Opus) of z133 BUNDLE at `0686421dd`

Reviewed: `git show 0686421dd:notes/z133/BUNDLE.md`, which is the whole diff `64dabdfcc..0686421dd` (one file, 107 lines; no
scripts or data in the lane). Interfaces read at the same commit: CHARGE §3 (z129), KIT §0–§1 (z132), CUT §5 (z132),
MICRO §5 (z131), LIT_SCOUT §2 (z84; label convention for Dirichlet GRH).

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL** agreed. No CLAIMED proof and no major flaw. Every displayed identity and
every main deduction (§1 rows, §2 construction, sieve and distinctness counts, §3 collision, Kneser and union bound)
checks out line by line at the stated scales. The fixes concern scope wording (one implicit-minimality phrasing) and minor
precision.

## 1. What is actually proved (restated)

For a prescribed bundle of at most `n/l^25` banks, there is a prime `y∈(Y,2Y]` together with:
* a lift at the small level t (G=1, u=x, debt x), **not minimal** (the note says so);
* a lift at level `k=(1+dy²)/(2h)` with credit exactly x and debt y, **not shown minimal**;
* for **each** bank separately, an odd subset S with `m≡−1 mod y`, and a level-K lift with credit H (`y|H`) and debt b.
  This lift **is** a minimizer by the CHARGE §3 lock.

Only the third row carries minimum information. The first two rows are exhibited lifts. Row 1 is essentially arbitrary,
since any root class of `4u²≡−p mod t` gives a lift. The real content is therefore twofold. (i) §2: a set of
`≥Y/l^15` distinct primes y, each `≡3 mod 4` with `(y−1)/2` free of primes `≤L³`, each the debt of an exhibited
full-credit lift. (ii) §3: a CUT §5-type covering whose exception set is **absolute** in the dyad and of size
`O(YlV/n)` per bank. That is small enough to subtract from the polylog-dense population (i), which CUT §5 could not do
for its sparse arrivals. The note's NULL triage and its §4 disclaimers are accurate.

## 2. Line-by-line checks (all by hand unless marked toy)

**§1 rows.**
* Row 1 (level t): `4x=p+k≡p+α≡±2√−p mod t` gives `4x²≡−p`, so `t|p+4x²`. Also `a=(x,x_t)=1` by (2).
  Hence credit 1 and debt x. ✔
* Row 2 (level k): `G=x/d|x`, and `p+4(x/d)d²y² = p+4xdy² ≡ p(1+dy²) ≡ 0 mod k`. Then `a=(dy,d)=d`, credit x,
  debt y. ✔
* Row 3:
  * Odd |S| with `Pq≡−1 mod 4g` gives `m≡−P^{1−|S|}≡−1 mod 4g`, because `(ℤ/4g)^×` has exponent 2. So `g|H`, and
    `y|H` since y is odd. ✔
  * The q's are distinct primes `>X^.9>P`, so `m|b²+4pg`. ✔
  * `p+K=4H(p+Hb²/g)/m`, so `x_K=HJ`. A common prime of J and b would divide p, which is impossible since `b<p`. Hence
    `a=(Hb/g,HJ/g)=H/g`, credit H and debt b. ✔
  * `Km≡1 mod 4` (for g=2 use `2|H`) with `m≡3 mod 4` gives `K≡3 mod 4`. ✔
* CHARGE §3 mapping: `R=g(Hb/g)²`, `U=Hb/g`, `D=H/g`, `W=b>1`; `x_K/K≈m/4`, `R`, `b` are `p^{o(1)}` and `K=p^{1−o(1)}`.
  Both inequalities of CHARGE (2) hold, so the exhibited lift is a minimizer and every minimizer has credit divisible by
  `gD=H`. ✔
* Parameters: `n=exp((log l)^1.2)` is superpolynomial in l but `L^{o(1)}`. So `log m≤(n+1)log(64X)=o(L)`, `J≤n<L³`,
  and `n/l^25→∞`. Only for astronomically large p, which is fine since no onset is claimed. ✔

**§2.**
* Pools:
  * The d conditions are a character mod 8 times `(·/p)`; the t conditions are a character mod 24 times `(·/p)` (via
    `(−p/t)=−(t/p)` for `t≡3 mod 4`). These twists are nonprincipal. The GRH error `O(L^6)≪L^8/l`. ✔
  * `t≡19 mod 24` makes `x_t≡5 mod 6`. At most two t per d have `d|p+t`. ✔
* `(−d/h)=−(d/h)=−(h/d)=−(−1/d)(2/d)(p/d)=1`. ✔
* h count: `2αh−1` is a bijection on residues mod t when `α≠0`. As h runs over units it omits only −1, so there are
  `≥(t−3)/2` admissible classes. Per class the main term is `≍L^52/(t·l)` against a GRH error `O(L^32)`. ✔
* k: `1+dy²≡2 mod 8`, so `k≡h^{-1}≡3 mod 4`. `k≡−p mod d` gives `d|x`; `k≡α mod t`. ✔
* Gcd sieve: `8hx=2ph+1+dy²`. Primes `r|x_t` satisfy `r∤6dth` (the condition `h∤x_t` is exactly what makes `r∤8h`
  usable). There are `≤3` classes per r, and 1 at r=3.
  * For r=5 three classes still leave a positive density.
  * Case `r=y` (y may divide `x_t`): `r|x` then forces `y|2ph+1`. This is at most one y per r and is absorbed by the
    "+1" in `O(L(Y/(htL³)+1))`. ✔ (worth one clause, Fix 5.)
* Sieve: κ≤3, `V(z)≫l^{−3}` by Mertens, even if all small primes divide `x_t`. Level `L^w` against cutoff `L³`. The
  remainders sum to `O(L^{3w}√YV²)`, negligible since `√Y=L^{5·10^{10}w}`. ✔
* (5):
  * `ΣR≫(Y/V l³)·Σ1/t·Σ1/d·Σ_h 1/h ≫ Y/(Vl⁶)`. ✔
  * `ΣR²`: equal h forces equal d, since `h|(d−d′)y²` and `h∤y`. The off-diagonal moduli `≤L^{136}=o(Y)` give `ΣR²≪Y`
    (in fact much smaller). ✔
  * Cauchy gives `≫Y/(V²l^{12})≥Y/l^{15}`. ✔

**§3.**
* Pair test: for nonempty T the product `∏_{i∈T}π_i` is a non-square, so `(·/y)` is a nonprincipal character of
  conductor `≤4(64X)^{2r}` (by reciprocity). The `2^{−r}`-weighted GRH sum gives `O(√Y(V+rl)²)`. Also
  `2^r≈n^{6.93}`. ✔
* Collisions: block products `≤(64X)^{2V}`, so a nonzero difference has `O(l)` prime divisors `>Y`. Then:
  * `O(YN+lN²)=O(lN²)` collisions per block, since `N=2^{⌈2V⌉−1}>e^V`;
  * `O(Yl/J)` bad y per block;
  * `O(Yl/J)` y with half the blocks bad. ✔
* Kneser:
  * If `|Stab|<2Y/J`, the good blocks contribute `≥(J/2)(6Y/J)=3Y>y−1`, a contradiction.
  * The index divides `y−1=2·(odd, L³-rough)`, so it is 1, 2 or `>L³>J`. Hence `Stab⊇` the squares.
  * The nonsquare pair supplies the other coset. Multiplying by `Pq₀` gives an odd S with `m≡−1 mod y`, without
    repetition. ✔
* Union: `(n/l^25)(Y/2^r+√Yl^C+2YlV/n)=o(Y/l^16)` against `≥Y/l^15` arrivals. The exception set is absolute over all
  primes in the dyad, so the subtraction is legitimate. ✔

**No implicit minimality in the deductions.** No step uses minimality of rows 1–2. The lock at K is unrestricted
(CHARGE §3 needs no property of the incoming lift). One **wording** issue remains in Scope (Fix 1).

## 3. Toy replays (`mktemp -d`, uv, `ulimit -v 1e6`, each run `<45 s`; the scripts are not committed by instruction)

* **Chain toy:**
  * Setup: 8 random hard primes `p∈[10⁹,10^{10})`. Small d, t, h are chosen to satisfy all of the §2 congruence and
    symbol conditions (not the asymptotic ranges). y is a prime in the CRT class with `gcd(x,x_t)=1`.
  * All row 1/row 2 identities, `(−d/h)=1`, `k≡3 mod 4`, `d|x`, `k≡α mod t` and `t|p+4x²` were asserted, with 0
    failures.
  * Brute-force minimum debt over both types, all G and all a: row 1 was non-minimal in 8/8.
  * **Row 2 was non-minimal in 1/8.** Example: p=9446190961, k=1033580691, y=257903. The lift T=p, G=1811,
    u=8594488406 has `a=85099` and debt 100994<y (re-verified independently). This supports the note's refusal to infer
    row-2 minimality.
* **Row-3 lock toy:**
  * Setup: 640 levels K over random hard `p∈[10^{11},10^{12})`, `b∈[2,12)`, g∈{1,2}. P and the q's come from small prime
    factors of `b²+4pg`; |S|∈{1,3}.
  * All §1 row-3 identities held (`mJ=p+Hb²/g`, `x_K=HJ`, `(J,b)=1`, `a=H/g`, credit H, debt b, `K≡3 mod 4`, `0<K<p`).
  * CHARGE (2) held at 73 levels. There the brute-force minimum debt equalled b at 73/73, and every debt-b minimizer was
    Type II with `Gu²=R` and credit divisible by H (73/73).
  * The minimum also equalled b at the 567 levels outside (2). Not needed; noted only.

## 4. Coverage

**Checked:** every displayed identity; the §1 lift algebra and the CHARGE §3 interface; the §2 class and symbol logic,
sieve bookkeeping, error budgets at exponent level, and (5) with Cauchy; the §3 collision, pair-character, Kneser and
union-bound arithmetic; parameter compatibility (`n`, `V`, `Y`, `J`, `r`) and the comparison with KIT §1 banks
(q-range `(32X/P,64X/P]⊂(X^.9,64X]`).

**Not checked:**
* independent reproof of the GRH prime-in-AP bound, the fundamental lemma constants (κ=3 with the r=5 density 3/4) or
  Kneser;
* CHARGE §3 itself beyond toys (it was previously reviewed);
* whether KIT banks exist (hypothesized);
* effective onset, priority, or the asymptotic ranges numerically.

## 5. Required fixes

1. **Scope, "permits CUT §5's absolute collision bound to work on real arrivals"** (implicit minimality). CUT §5's
   application (z132 CUT §5, ¶"For the application") requires B′ to be "the debt of a preceding exhibited
   **unrestricted minimizer**". BUNDLE's y is the debt of a lift **not shown minimal**, and the toy above has row 2
   non-minimal. Replace "real arrivals" with "exhibited (not necessarily minimizing) arrivals". State explicitly that
   CUT §5's minimizer premise is not met.
2. **§0 Result, "The receiving lift minimizes at its level".** This is ambiguous, because row 2 also "receives" x.
   Write "the level-K (third-row) lift minimizes".
3. **§0/Scope, bundle size.** Say that `n/l^25=L^{o(1)}` banks is a vanishing fraction of KIT's family
   (`≥X^{.999−o(1)}` distinct b), so one y serves only a prescribed small bundle. Say also that the arrivals have only
   polylog density `≍V/l^15` among the primes of the dyad.
4. **§1, "All denominators may be refit."** This is undefined. Define it or delete it.
5. **§2, minor precision.**
   * "(neither is 1)" and "not equal to 1" are not needed, since `h,t>L³`. Drop them or give the reason.
   * "and `Y/L^60→∞`" is not what gives `k∈(0,p)`.
   * Add the case `r=y` (handled by the +1).
   * State why `h∤x_t` is imposed (`r∤8h`).
6. **§1, "Both decreases are strict".** Spell out the chain `x>p/4>2Y≥y>Y>2X>b`.

There are no label changes. "PROVED relative to …" is correct given the bank hypothesis, which is stated. The list of
inputs is complete (GRH prime estimates also serve as the upper pool bounds). The F1–F4 screens are correct: at an odd
square, `(p/d)=1` and `(−p/t)=−1` kill both pools.

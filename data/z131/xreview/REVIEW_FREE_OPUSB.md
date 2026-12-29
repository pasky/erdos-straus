# Hostile cross-lab review B of z131 FREE at `99b41bc0e`

Reviewer: Claude Opus (author of FREE: Astra). Read via `git show 99b41bc0e:notes/z131/FREE.md`. COSINE was read at
`daab2c924`. Commit `99b41bc0e` touches only `notes/z131/FREE.md`. FREE has no scripts or data. The rest of
`a0563abc2..99b41bc0e` is other notes and other reviews, which I did not review.

**Verdict: ACCEPT-WITH-FIXES.** Triage **BARRIER-SCOPED** confirmed. STATUS delta none confirmed. No CLAIMED proof of
ES, and no major flaw. Every deduction in §§2–5 checks line by line. The fixes concern labels and statements; they need
no mathematical repair.

## 1. What was checked, and how

Everything in §§1–5 was checked by hand. A brute-force replay of the algebraic steps then passed (§4 below). I did not
re-review COSINE §1, which FREE uses only as a supply (see F1). I did not audit F1–F4 beyond confirming that they are
consistent with the text.

### §2 lock lemma (checked in full)
* Units. `(x,k) | (4x,k) = (p+k,k) = 1`. p is a unit because `0<k<p`. h is a unit because h|u and `k | T+4Gu²` with
  `T∈{1,p}`: a common prime of u and k would divide T, which is impossible since `k<p`. The note just asserts "so are p and
  h"; see F4.
* (3). Multiply the congruence by v and use `4Gd²h²v = 4xdh² ≡ pdh² (mod k)`. This gives I: `k | v+pdh²`, and II:
  `k | p(v+dh²)`, hence `k | v+dh²`. ✓
* The dichotomy. In I, `m | B(v+pdh²) ≡ Bv−Adh²`. If this is nonzero, then `max(Bv,Adh²) ≥ m`, which is stronger than
  the stated `m/(2B)`, `m/(2Ah²)`. In II, positivity gives `v+dh² ≥ k ≥ m`. ✓
* Large v, using `x<p/2`. `Gd² ≤ (Gd)² = (x/v)² ≤ p²B²/m²`.
  * In I, `1+4Gd²h²` is a positive multiple of k and below m, so this case is impossible.
  * In II, `m | B(p+4Gd²h²) ≡ 4BGd²h²−A`, and both terms are below m, so equality holds.

  The relevant exponent is `p²B³h²`. The note never states it, but it is dominated by `p²A²h⁴` (A ≥ 1), so the stated
  size check covers it.
* Large d. `Gv² ≤ (x/d)² ≤ p²A²h⁴/m²`. Multiplying (3) by `4Gv` gives `4Gv²+p²h²` (I) and `4Gv²+ph²` (II), using
  `4Gv·d = 4x ≡ p`. Multiplying by `B²` (resp. `B`) and substituting `Bp≡−A`:
  * in I, the result is a positive quantity below m, so this case is impossible;
  * in II, equality holds. ✓
* Exponents. `A²h⁴p²` has exponent 2.40 in regime 1 (`A=c²≈p^.10`, `h≤c≈p^.05`). In regime 2 it is `2.40+4θ`
  (`A=4R`, where `R=F²c²/g≤p^{.20+o(1)}`). In regime 3 it is 2.60. The corresponding `m³` exponents are `2.55+3ε`,
  `2.55+6θ+3ε` and `2.70+3ε`. All margins are strict. ✓
* Back-substitution.
  * In I, B·(3) gives `dh²(Bp+A)`.
  * In IIa, B times the original congruence gives `Bp+A`.
  * In IIb, B·`(4Gv²+ph²)` gives `h²(Bp+A)`.

  All the multipliers are units, so `k | Bp+A`. ✓

### §3, item 1 (checked in full)
* Parity. IIa, `16gGd²h²=c²`, is impossible for odd c. IIb with h=1 is impossible too. So a lift of debt one can only be
  type I, and type I works at any credit. ✓
* `d₀ | x`.
  * In I, `c² | 4gv`. Since `(c²,4g) | e`, we get `d₀ | v | x`.
  * In IIb, using c|C: `v_ℓ(x) ≥ max(a+z, 2a−z−b₀) ≥ ⌈3a/2⌉−b₀`, and `v_ℓ(d₀) = max(0, 2a−b₀−⌊a/2⌋)`. These are equal
    because `v_ℓ(s₀)=⌊a/2⌋`. I checked the integer minimisation over z (`⌊3a/2⌋+1 ≥ ⌈3a/2⌉`). ✓
* (4). `4Nx = Np+P = p(N+4g)+c²`. Since `p∤d₀`, `d₀ | N+4g`. ✓
* The bound on j. `j = (N+4g)e/c² ≤ p^{.15−ε+o(1)}·16g s₀/Y² = p^{.05−ε+o(1)}`. ✓
* The count. Sum `τ(pj+e)` over `(j,g,e)`. There are `p^{o(1)}` squarefree `g≤G_*` and `p^{o(1)}` values of e. Then c is
  fixed by `c²=e(N+4g)/j`. Total: `X p^{−ε+o(1)}`. ✓

### §4, item 2 (checked in full)
* `gU | hx` in all three equality cases, using that g is squarefree. For example, IIa gives `G=ga², adh=U`. ✓
* `Fc | R` because `R = U·Fc`. Hence `4Fc | hp(N+1)`, and so `4Fc | h(N+1)`.
* (5). `16F²c²=16gR≡−4gp (mod N)` because `N | K`. ✓
* The bound on j. `j ≤ p^{θ+.15−2θ−ε}/(XY) = p^{.05−θ−ε+o(1)}`. ✓
* The count. Sum over h, j and g; N is a divisor of a fixed nonzero integer, and c | h(N+1). Total: `X p^{−ε+o(1)}`. ✓
  Type I and credit are never used. ✓

### §5, items 3 and 4 (checked in full)
* `w | P` and `4cj≡1 (mod w)` give `w | 1+64pgj²`. ✓ `(w,4j)=1` holds. ✓
* The class count. A residue class mod w meets `(Y,2Y)` in at most `1+X/(jp^ε)` points. The total is `X p^{−ε/2+o(1)}`.
  ✓
* The extension to all j for `w|n` uses `n<8XL`. ✓
* The type II complementary label. `t'k = p+4Gu²`, with `4c | 4Gd·dh²` and `k≡−p (mod 4c)`, so `t' ≡ −1 (mod 4c)`.
  For type I the same computation gives `−p^{-1}`, so the restriction to "II" is correct.
* Item 3.
  * `k | K` by regime 3. `t=K/k ≡ −1 (mod 4c)` because `c|x` and `c|R`.
  * Then `na = tb'` with `(a,b')=1`, so `b' | n` and `t = a·(n/b')`.
  * `a ≤ k₂/p^{.9+ε}`, where `k₂ < p^{1+o(1)}/(4X)`.
  * Hence `j ≤ 2aw/(4c) ≤ w p^{−ε+o(1)}`, so `(t,n) ≥ w > j p^{ε/2}`. This contradicts item 4 at ε/2. ✓ The lower
    bound `j≥1` is automatic.
* The debt-one ⟺ ES-at-x statement. I re-derived it: from `k/(px)=1/y+1/z`, use coprime `y',z'` with
  `y'z' | px` and `k | y'+z'`, since `(k,px)=1`. It agrees with CHARGE §3 at `99b41bc0e`. ✓

### Quantifiers and exceptional sets
* Every deleted set is defined purely from p and the enumerated parameters `(j,g,e,N)`, `(h,j,g,N)`, `(g,j,w)` and `s₀`.
  None depends on a realization. So "simultaneously for every realization of each remaining c" is sound, and in fact
  stronger than stated (F1).
* The total deletion is `O(X exp(−2L^.60)) + X p^{−ε/2+o(1)}`. The `s₀` discard dominates. The total is
  `o(X exp(−L^.60))` ✓, so FREE's deletion is small compared with COSINE's distinct lower bound.
* θ is fixed. No claim is made uniformly in θ, and the note does not claim one. ✓

## 2. Independent replay

I wrote a scratch script (`mktemp -d`; uv with sympy; `ulimit -v 2000000`; 120 s cap; it exited 0 after a few seconds).
It asserted the following with exact integers:
* **Lemma algebra.** On 150 primes `p≡1 (4)` in `[1000,40000]`, all `k≤400` with `k≡3 (mod 4)`, all lifts with `h≤4`
  and `B≤3`:
  * (3), `(x,k)=1` and `(h,k)=1` hold on 31,039 lifts;
  * each of the three equalities implies `k | Bp+A` (6,231 I, 49,383 IIa and 31,958 IIb instances).
* **Realizations.** On 12 Mordell-class primes in `[20000,60000]`, with `b<40`, `s≤3`, squarefree `g|b`, odd `c<4n` and
  `n | c²+4pg`, I checked:
  * `d₀ | x`, `d₀ | N+4g` and identity (4), on all 296 I/IIb equality lifts at levels `k|P`;
  * `Fc | hx`, `4Fc | h(N+1)` and (5), on all 258 equality lifts at levels `k|K`;
  * `t=K/k ≡ −1 (mod 4c)` and `t = a·(n/b')`, `b'|n`, on 1,062 type II lifts paying c at levels `k|K`;
  * `w=(P,4cj−1) | 1+64pgj²` on 250,096 pairs (j ≤ 29).

No assertion failed. The asymptotic size steps cannot be meaningfully replayed at small p, so they rest on the hand check
above. A non-trivial large-p test, a lift forced at `m<k`, would be vacuous because lifts of small debt are too rare to
occur at random.

## 3. Debate and challenges

* **Is it vacuous?** No. The hypotheses are about common divisors with *specified* integers P and K, and the conclusions
  are honest exclusions. But they bite only for levels sharing at least `p^{.85}` with `P` or `K` (≈p^1). A reuse of
  q "in part", say `(k,q)≈p^{.5}`, is untouched. The scope and the Limit paragraph say so. ✓
* **Overreach in §0 Result.** "Cannot pay c cheaply" leaves "cheaply" undefined. It means debt `h≤c` (items 1 and 3).
  The thresholds also differ between q (via P, `p^{.85+ε}`) and k₂ (`p^{.90+ε}`).
* **COSINE dependence is overstated, and COSINE is unreviewed.** None of items 1–4 uses minimality, the arrival chain,
  GRH or Hughes. They use only:
  * c odd in `(Y,2Y)`;
  * `X<b<2X`, `s≤L`;
  * g | b squarefree, `g≤G_*`;
  * `n | c²+4pg`.

  The only role of COSINE is that the deleted set is negligible relative to its supply. COSINE at `daab2c924` still has
  `Review: none`, and `data/z131/xreview/` at `99b41bc0e` contains no COSINE review. So the strong core is
  **elementary-PROVED**. The "almost all of the COSINE supply" reading is PROVED **rel. an unreviewed COSINE §1**, which
  was pinned at `51ae2e9cb`. I verified that §1 is unchanged at `daab2c924`; only §0 and the new §5 differ.
* **Stretched-exponential deletion is avoidable.** In §3, discard `s₀>p^{ε/4}` instead, at cost `O(X p^{−ε/4})`. Then
  `e≤16g p^{ε/4}` and `j≤p^{.05−3ε/4+o(1)}`, and the total stays `X p^{−ε/2+o(1)}`. The whole theorem then becomes
  power-saving. That makes it valid against *any* candidate set of size `≥X p^{−ε/4+δ}`, not only COSINE's. Optional, but
  it strengthens and decouples the result.
* **Parity is essential and correctly sourced.** Only `D₀=2` makes c odd. Without it, IIa and h=1 IIb would survive
  item 1. The side effect `2 | s` is harmless.
* **Priority and novelty.** The lock is a gcd-forcing variant of CHARGE §3, used in the same way as ONE and BACK. The
  note credits this. Its root cause is close to the FRONTIER §6 z129 `BRIDGE.md` §6 METHOD-CX line, where the
  common-divisor transfer needs exactly a divisor of k.

## 4. Required fixes, by location

* **F1 (§0 Label/Scope, §1 Theorem).** State that items 1–4 are elementary. They hold off an explicit set of c defined
  from p alone, for *every* tuple `(b,s,g,k, lift)` with the listed size and divisibility properties. Minimality and the
  path are not used. Then mark the "almost all of the COSINE supply" sentence as rel. COSINE §1 `51ae2e9cb` (unchanged
  at `daab2c924`) **which is itself unreviewed**. Do not fold GRH or Hughes into FREE's own label without that caveat.
* **F2 (§0 Result).** Replace "cannot pay c cheaply" with "no lift with debt ≤c pays c". Give the two thresholds:
  `(k,P)>p^{.85+ε}`, which covers large factors of q, and `(k,k₂)>p^{.90+ε}`.
* **F3 (§1 Theorem, "o(X exp(−L^.60))").** Give the actual deletion size, `O(X exp(−2L^.60)) + X p^{−ε/2+o(1)}`, or
  `X p^{−ε/4+o(1)}` after the optional `s₀` change in §3 above.
* **F4 (§2, "so are p and h").** Add the one-line reason. A common prime of h|u and k would divide T∈{1,p}, and `k<p`.
  Also note that the large-v exponents `p²B³h²` are dominated by the stated ones.
* **F5 (§0 Review).** Update the field to cite this review and any companion reviews.

## 5. Triage

* **BARRIER-SCOPED (cofactor recycling).** One FRONTIER §6 line, preferably merged with the z129 CHARGE/BRIDGE
  common-divisor lock line.
* **STATUS delta: none.** A reader of STATUS alone is not misled without it.
* Not HEADLINE or RECORD, no ES claim.

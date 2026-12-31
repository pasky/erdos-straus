# Hostile cross-lab review: `notes/z136/CARRY.md` at fb77b64b8 (Astra author, Opus reviewer)

Reviewer: Claude Opus (side agent z136-rcarryb). Read with `git show fb77b64b8:notes/z136/CARRY.md`. The diff
fe0055107..fb77b64b8 touches only this note (226 lines): no scripts and no data were committed.

## Verdict: **ACCEPT-WITH-FIXES** (only form, scope wording and rigour clarifications). Triage **NULL** agreed. STATUS delta **none** agreed.

No CLAIMED proof. The note makes no ES claim and correctly says the terminal numerators stay at size `p^{δ−o(1)}`. I
found no major flaw in §§1–5. Every deduction I checked line by line holds. Several places compress standard
analytic steps to a sentence (fixes F4 and F6 below).

## 1. What was checked, and how

### 1.1 Hand checks (line by line)
* **(1).** `4/p−1/(mH)−1/(pH) = (m(4H−1)−p)/(pmH) = ac/(pmH)`. ✔. `P(mH)=c` needs `(c,pmH/a)=1`. `(c,m)=1` holds
  automatically, since a common prime would divide p. ✔
* **(3) and (5).** `k=m+aE` and `k*=E(m+a)` come from `sm=p+aE`. `a|H,H*` holds because `s≡−1 mod U` and `E≡1 mod W`.
  For (5), `1/(m₀V)+1/(pm₀)=t/(pV)` and `t+n=4V`. Also `(n,V)=(t,aE)`, which divides p, so `(n,V)=1` is automatic. ✔
* **§2 lock (A)/(B).** I re-derived both cases.
  * The remainder `k/(px)` is reduced: `(k,m)|(V,m)|p` and `(k,H)|p`.
  * The bounds are `l≥p^{.9}`, `J₀≤p^{.1}`, and `x/l ≤ λH ≤ p^{.10}` (via `k≥m`).
  * α=1: the bound `Fb²≤F²b²=(J₀x/d)²≤(2J₀x/l)²` uses F≥1 integral. Then `l | uFb²−J₀VH` and the dividend is
    `O(p^{.45})`, so `b/d=V/(um)`, which gives (A). ✔
  * α=p: `l|ud−4VHb`. Both branches are right: `l|x(4Fb²+J₀)` with `(x,l)=1`, and `4u²pJ₀x ≡ 16J₀(ux)² ≡ 16J₀V²H²`.
    The dividends are at most `≈256p^{.7}+16p^{.4}`, which is below `p^{.9}` once `p^{.2}>300`. ✔
  * `pu+4VH=sk` gives exactly (B). ✔
  * Uniqueness: (B) costs `4V·u` against `V·u` for (A). ✔
  * Companion slot `x*` (route 1): `(c,H*)=1` because a prime dividing c and `H*` would divide s and hence p. (B) costs
    `4ac²`. ✔
* **(6).** `gcd(ki,Q(i+j)) = (k,i+j)(i,Q)`, so the cost is `λ²·ij/(ij,Q)` because `(i,j)=1`. ✔
* **(7).** Write `i=αbr`, `j=dw` with `b=(i,H)` and `d=(j,H)`. The modulus `4Fbd−1` divides `λ(αbr+dw)`. Multiplying
  by `4Fb` (resp. `4Fd`) eliminates d (resp. b). Each case leaves a positive known dividend of size `p^{O(1)}`, which has
  `p^{o(1)}` divisors. The total count is `Y^{2/3}·Z log Z·p^{o(1)}`. ✔
  The exponent `(4/3)(2/3)+1/12 = 35/36` is correct. ✔
* **§3 launch.**
  * The signs check out: `(s/p)=(y/p)=−1`. `(−p/l)=+1` for every prime of s by reciprocity (`p≡1 mod 4`, `l≡±1 mod 4`).
  * Congruences: `t≡−1`, `j≡1 mod U`, and `V≡a mod U`.
  * The n-range from (8) is `(1.12N,1.728N]`, inside `(N,2N]`. ✔
  * (9): Cauchy in y gives diagonal `T^{1.5}`. Off the diagonal the amplitude is `lp|z−z′|/(K T^{1.5})`, and the final
    bound is `T^{1−κ/4}`. ✔
  * (10): the error budget is `2^{ω(b)}N₀T^{−8ω} + b²2^{ω(b)}T^{1−σ₀}`, which is below `T^{1−5ω}` when `ω<σ₀/100`. ✔
  * Sieve: the main term `N/(ArL⁴)` (at least `T^{1−2ω−o(1)}`) beats the error `T^{1−4ω}`. ✔
  * The mass `∑1/A ≥ L^{−C₀(B,q)}` follows from `(c·log L)^{j₀}/j₀!` with `j₀≍log L`. ✔
  * The GRH error at A-scale `L^{10}` is `L^5·L²`, against a main term of `L^{10}`. ✔ GRH is genuinely needed: the
    character `(·/p)` has conductor p but the intervals have length `p^{δ/2}`.
  * Multiplicity, the removal of `O(1)` divisors d (via `d(s+1)=rAt+d` and `l∤M`), and the deletion cost
    `T^{3/4+2ω/3}` for `H=(s+1)/4`: ✔
* **§4.1.**
  * Mean: `P_{h,1}=aN′/(Us_h)=N′/(Ws_h)`. ✔
  * Class: `r|c ⟺ m≡−p mod r`, since `s_h≡−1 mod r`. ✔ The Möbius identity gives `(c,H)=1`, and `(c,U)=1` comes free
    from `c≡1 mod W`.
  * Main term (12): `∑1/h=(γ log N)/U`. The `τ(h)>L³` tail is `(log N)²/L³`. ✔
  * Truncation: `(p+m)/r` differs from `4bp/(4br−1)` by less than `1/r`. The phase `lp/r` has `Y≤F≤Y^{O(1/(δη))}`.
  * The bad-n count is `N^{1+γ−η} + N^{1+γ−ηη₂}`, times `N^{o(1)}`. With `γ<ηη₂/4` this is `N^{1−η₁}`. ✔ The O(1)
    term per b, which the note does not mention, also costs `N^{1+γ−η}` and is harmless.
* **§4.2 high moment.**
  * Joint indicators at the same h: at most one integer m lies in the interval and the classes are compatible, so the
    mean is `P_{h,1}/lcm`. ✔
  * `E|S_h|^i ≤ ∑_{r's} E∏(I+P) ≤ 2^i ∑ P_{h,1}/lcm(r) = 2^i P_{h,1}∏_{l|hn}(1+(2^i−1)/l)`. ✔ Odd i needs this
    absolute-value route (fix F4).
  * Even j, independence across h in the model, blocks of size at least 2, and at most j/2 blocks of mass `√L` each give
    `L^{j/4+o(1)}`. ✔
  * Chebyshev against `(√L/log L)^j` gives `L^{−j/4+o(1)}`, which is at most `L^{−D−2}` when `j>4D+8`. ✔
* **§4.2 comparison.**
  * Restricting to the progression of step `d≤N^{jη}` is right. ✔
  * Expansion: `1/(4hn−1)=∑_i(4h)^{−i}n^{−i}`. The Vandermonde argument on distinct `1/(4h)` puts the first nonzero
    `b_i` at some `i≤#h≤j`, and its denominator is `U∏R_h(4h)^i`. ✔
  * Tail terms are smaller by `N^{−.89}`, so the first term dominates.
  * `F≥p^{1−δ(j+.1)}≥Y` and `F≤pN^{.01}≤Y^{O(1/δ)}`, so ξ depends only on (δ,j,q) and not on η or γ. ✔
  * The counts are at most `∏R_h ≤ N^{jη}` boxes per term and `N^{j(γ+η)}` terms.
  * Bracketing: the endpoints move by `|α_h′| ≈ 1/(ΔNh)`, so `N^{ξ/3}` blocks give `N^{1−ξ/3}` per box. ✔
  * The parameter order (ξ, then η, then η₂, then γ) is consistent with §4.1. ✔
* **§5 iteration.**
  * Incoming pairs: at most `τ(p+ac)·τ(nh)`, and `τ(nh) ≤ τ(n)τ(h) ≤ L^{A_i+6}` for any allowed factorisation. ✔
  * Shiu: `τ²` on an arithmetic progression of length `aN′ ≥ p^{δ/3}` gives `(log p)^{4−1}=L³`. ✔
  * Cauchy exponent: `A_i+7.5−(4A_i+24)/2 = −A_i−4.5`. Multiplied by `N′=N/Δ` this is `N/L^{A_i+5}`, which is
    `o(N/L^{A_i})`. ✔
  * The set `τ(n)>L^{A_i+3}` costs `N/L^{A_i+2}`, and `D>A_J+2` covers the failures of (11). ✔
  * Final step: `N^{35/36}` is `o(N/L^{A_J})`. ✔
  * Launch accounting: `A₀>C₀+10` absorbs the extra Δ and the bounded multiplicity. ✔
  * In the power version only n is deleted, which is consistent with the parenthesis in §1. ✔
  * Distinct h give distinct slots, because the unique numerator-1 summand `1/(pH)` recovers H. ✔
  * Scales: everything stays inside `[p^{δ/2},2T]` for fixed J. ✔
* **Gap paragraph.** At `x=(p+3)/4` (x is odd for `p≡1 mod 8`), the split `3/(px)=1/(px)+2/(px)` gives P≤2. ✔ For
  `p≡5 mod 8` the same slot would give P=1, i.e. an ES solution, so the restriction to `p≡1 mod 8` is essential to the
  remark. This is correctly scoped.

### 1.2 Independent replay of §5 (Python, exact integers and `Fraction`; one process, under 1 GB, under 45 s; scratch `/tmp/tmp.vU7vjv5aFE`)
* The given p has 1032 bits, `p≡1 mod 840`, `K<2^896` (a Proth form), and `11^{(p−1)/2}≡−1`. ✔
* E=1281281 is **prime** and `E≡1 mod 256`. t=81997823 is **prime**, `t≡−1 mod 4096`, and `(t/p)=−1`.
  61441 and 65537 are prime, `≡1 mod 4096`, and `(·/p)=+1`. `−p` is a square modulo all three primes. ✔
* `t | p+16E`. For both j, `s=jt | p+16E`, `(s/p)=−1`, `16|H,H*`, `(E,H)=(E,H*)=(m+a,E)=1`, and m is odd. ✔
* Slots (3): `k=m+aE` with (A) numerators (1,E). `k*=E(m+a)` with (A) numerators (E,E). The (B) numerators are
  (1,64E) and (E,64E). The guard sizes are `log_p s≈.042` and `log_p H*≈.040`, both below `.05`. ✔
* (5): n=4161, `(n,V)=1`, the row identity holds, `k=nm₀+V`, and the (A) numerators are (4161,1). ✔
* Route 1: `(4·4096E−1) | p+16·769` and `(4·4096·4161−1) | p+16·257`. `c≡1 mod 256`, `(c,H)=1`, and the (A)
  numerators are (1,c). The companions satisfy `k*=c(m+a)` and have numerators (c,c). ✔
* Static test: I re-implemented the D/−D/−pD disjointness test independently and got **377 tests, 0 failures**. The
  count 324+32+9+6+6 matches the note's 377. The test is not vacuous: 15 values of `H<400` fail it at r=1. The
  reduction is valid: legs coprime to s, `c₀≤b^{1/12}` covered by every `r^{12}≤b`, and `λ≥2` gives cost at least 4,
  which exceeds `b^{1/12}` for all four b.

### 1.3 Not checked
* The details of the iterated van der Corput "reciprocal estimate". It is standard, and I checked it at the level of
  the sketch.
* The exact constants in the fundamental lemma.
* The exact form of the GRH prime-count error with the sign twist.
* The fine print of Shiu's hypotheses (I checked only `y≥x^ε`, `(p,a)=1` and growth).
* The claims comparing CARRY with RECUR ("independent of RECUR, fewer simultaneous divisors"), and any priority question.
* Asymptotic behaviour: no computation can reach the regime.

## 2. Critique and challenges

**C1. Content and value.** The drops are by a factor of `√L` per step. After any fixed J the numerator is still
`p^{δ−o(1)}`. The core of §4 is an almost-all-n moment statement for the near-integrality of `p/(4nh−1)`, with expected
count `≍√L`. The core of §5 is a standard Cauchy/Shiu exceptional-set induction. Both are correct and both are routine in
kind. Together with the Gap remark (P≤2 globally, and the unit-length comparison mass tends to zero), this confirms that
the result is NULL. The static exclusion (7) is a small scoped barrier: short slots `pH` with `n|H` and `H≤n^{4/3}`
cost more than `n^{1/12}` except for `N^{35/36}` values of n. At most this merits one FRONTIER §6 line (BARRIER-SCOPED),
merged with the OPPOSITE/FRESH guard line. It does not belong in STATUS.

**C2. Effectivity.** The main term (12) carries the constant `≈γ/(4WU)`, which is `≲10^{−9}` for q=2 and γ<.01. So
"sufficiently large p" means roughly `L≳10^{20}`. The illustration (L≈715) is therefore far outside the regime. The note
says it is "not an asymptotic-scale instance", which is honest, but it should also say that the result is ineffective
or astronomical in practice.

**C3. Does the illustration match the construction?** It exercises the algebra and the locks, not the construction.
* t is a single prime, not `t=yz` with `y,z∼√T`.
* The two j share no common `rA/d` structure.
* c/n is 1/1666 and 1/16, not within the factor `(1/(2Δ),2/Δ)≈(1/53,1/13)`.
* `h=4096` gives `H=4096n`, which is greater than `n^{1.01}` and outside the static range `H≤n^{4/3}`.

The note discloses only the size-range point.

**C4. Rigour level.** The label "PROVED" stands for a proof sketch at research-note density. ETK with moving endpoints,
the iterated differencing and the sieve step are each one sentence. I found nothing wrong in them, but the label should
signal the sketch level until a second review.

## 3. Required fixes (by location)
* **F1 (§0, Label).** Add "proof at sketch level (standard analytic steps compressed)". Make explicit that δ, ω and C
  depend on (J,B,q). Update Review when reviews land.
* **F2 (§2, first paragraph after (6)).** "Since p∤x, at most one copy of p can occur in ij" should read "in a split of
  product ≤p^{.10}". If `p²|ij`, the cost is at least p.
* **F3 (§2, (7)).** The letter Z is the budget in (7) but `Z=px` in (6). Rename one of them. Also say that "split at pH"
  means a two-rational split of `4/p−1/(pH)`.
* **F4 (§4.2, the i-th moment).** "Expand the centered factors" is literal only for even i. State
  `E|S_h|^i ≤ E(∑_r|I_{h,r}−P_{h,r}|)^i` and `|I−P|≤I+P`; each of the `2^i` products is then at most
  `P_{h,1}/lcm(r₁…r_i)`.
* **F5 (§5, illustration).** State that E and t are primes, so t is not of the `yz` shape. State that the c values and
  `H=4096n` lie outside the ranges of (4), (11) and the static range. Rephrase "the three j,t prime factors" as "j∈{61441,
  65537} and t are prime".
* **F6 (§§3–5, recommended).** Add one line giving the order in which parameters are chosen:
  (J,B,q) → C₀ → A_i → D → j → δ → σ₀ → ω → λ₀, and separately ξ(δ,j) → η → η₂(δ,η) → γ. Also note the
  ineffective/astronomical threshold (C2).
* **F7 (form, recommended).** Reduce symbol overloading.
  * `j`: moment exponent, ratio denominator, `s`-cofactor `rA/d` and differencing shift.
  * `r`: prime, Möbius variable and leg cofactor.
  * `d`: divisor of A, leg and progression step.
  * `F`: amplitude and `J₀x/(bd)`.

## 4. Triage
NULL. FRONTIER §6 may get an optional BARRIER-SCOPED line for (7), merged by root cause with the guard of OPPOSITE §1 and
FRESH §§1–2. STATUS delta: none. Cross-lab review: this file, with one Opus review. The label stays "PROVED rel. …
(internal)". The scope is right as written: prescribed `p≡1 mod 8`, fixed slots, ordinary numerators, and no ES
conclusion.

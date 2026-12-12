# REVIEW_DIRECT_R2B_OPUS: hostile cross-lab review of `notes/z93/DIRECT.md`, `754b53b9d..ccfccad87` (R2b §10 and the R2a fixes)

**Range:** exactly one commit, `ccfccad87`. It changes only `notes/z93/DIRECT.md`, adding §10 and the R2a review fixes in
§0, §8 and §9. I read it only through `git diff` and `git show`.

**Reviewer:** Claude Opus. The author is GPT (Astra), so this is a cross-lab review.

**Inputs:**
* the previous review `REVIEW_DIRECT_R2_OPUS.md`, read on branch `side-agent/es-director` at `a61988828`, as instructed;
* `notes/z78/WILD_ES.md` §6 Lemma E, at `ccfccad87`.

No other reviews were used.

## Verdict

* **ACCEPT as scoped:** METHOD-CX, STATUS delta none.
  * §10 correctly proves what it labels PROVED: the sample reconstruction, its applicability through ET, and the
    sign-mass balance.
  * It honestly reports that the argument ends without a bridge from minimality to ES.
  * I found no mathematical error.
* **R2a fixes:** all required items are applied correctly. One earlier optional item (p≡1 (4) at the start of §9) is
  still implicit, which is acceptable.
* Nothing here is ES, eventual ES, or a candidate proof or disproof, so there is no CLAIMED item and no ALERT.

## 1. R2a fixes, checked against `REVIEW_DIRECT_R2_OPUS.md`

* **R1 (labels).**
  * The §0 R2a line now says "CERTIFIED, §8 independent Opus enumeration and projective collision test; positive
    stress panel EVIDENCE". ✔
  * The §8 text says the two zero-collision results are CERTIFIED. ✔
  * §0 R2a pivot and §9: "CERTIFIED at 3361 with the independent Opus method"; other numerics remain EVIDENCE. ✔
* **W1.** The text now reads: "For squarefree h no lift is needed: h|(2a−σ)² implies h|2a−σ, so divisors with the two
  specified signs are opposite."
  * Correct: `a≡σ/2` and `a′≡−σ/2 (mod h)` give `a+a′≡0`. ✔
  * The parameter sentence is also corrected to "d,u,v,w positive and odd; e positive even", which agrees with (3). ✔
* **W2.** The Result line now includes the R2 clause: "strict chords fail at two primes and common-level critical traces
  require e+f≥2d and fail at 3361". ✔
* **Review line.** It cites `a61988828`, and says "none for §10". ✔
* **Optional (not applied):** "p≡1 (4)" is still stated only through p≡1 (8). This is not required.

## 2. §10: first failure and signed interpolation

**Setup.**
* A first failing integer must be prime, by scaling the triple of any proper divisor. Restricting to large p≡1 (8) is
  harmless, since identities cover the other classes. ✔
* `F(n) = Σ_{m≤T} 1[n ∈ U_m]`, where `U_m` is the union of the unit I1 classes (`m=4ad`, `−f` with `f|4a²d+1`) and II1
  classes (`m=4ab`, `−e` with `e|a+b`). These are as in Lemma E. Each term is m-periodic, so F lies in the span of
  `e(nθ)` with θ in Ω = {r/m : m≤T}. ✔
* **A hit gives ES.**
  * I1: `c=(p+f)/(4ad)`, `e=(4a²d+1)/f`, `b=ce−a`, giving the denominators `acd`, `bcd`, `pabd`.
  * II1: `4abd=p+e` gives `abd`, `pacd`, `pbcd`.
  * So `F(p)≥1 ⇒ ES(p)`, and minimality forces `F(p)=0`.
* **Squares.** F vanishes on squares, because odd squares are excluded by the ET square-class obstruction and even
  squares are not units. ✔
* **Induction input** (`q ≤ T/4` an odd prime): ES(q) holds by minimality. ET's prime parametrisation splits it into
  Type I or Type II.
  * Type I: the denominators are `acd`, `bcd` and `qabd`. Orient so that `x=acd` is the smaller q-free slot. Then
    `4/q ≤ 2/x+1/q`, so `x ≤ 2q/3`, and the I1 period `4ad ≤ 4x ≤ 8q/3 ≤ 2T/3`.
  * Type II: `x=abd ≤ q/2`, so the II1 period `4ab ≤ 2q ≤ T/2`.
  * Unit conditions: in I1, f is coprime to `4ad` since `f|4a²d+1`. In II1, any common divisor of e and `4ab` divides
    `p=4abd−e`.
  * Both rows are symmetric in a and b, so the orientation can be chosen freely. ✔
  * **Replay:** for every odd prime `q<260`, some I1 or II1 class at period `≤8q/3` contains q (0 failures), using an
    independent class enumerator.
* The note correctly declines to infer `F(n)≥1` at composite n.

**Simultaneous quadrature (elementary).**
* Ω has at most `T²` elements, and distinct fractions with denominators ≤T are at least `1/T²` apart modulo 1.
* μ is the law of `1+i+j` with `i,j` uniform on `[0,M)`, `M=⌊p/3⌋`. Its support is `[1,2M−1] ⊂ [1,p)`.
* Gram entries satisfy `|Ĝ(α)| = |sin πMα/(M sin πα)|² ≤ 1/(4M²‖α‖²)`.
* Ordering neighbours on each side gives an off-diagonal row sum `≤ ζ(2)T⁴/(2M²) ≈ 0.82·T⁴/M²`. With `T≤√p/8` this is
  `≈0.0018 < 1/2`.
* By Gershgorin the eigenvalues lie in `[1/2,3/2]`. The evaluation functional at p therefore has norm `≤√(2K)`, and the
  Riesz weights have total mass `≤√(2K) ≤ √2·T`.
* Taking real parts is legitimate because F is real. ✔

**Replay (numpy).** At `p=40009` (`T=25`, `K=200`):
* the maximum off-diagonal row sum is `2·10⁻⁴`;
* the evaluation identity holds at all 200 frequencies to `1.3·10⁻¹⁴`;
* the mass is `10.2 ≤ √(2K) = 20`;
* `Σw_nF(n) = F(p) = 0`;
* the nonsquare masses are `W₊=5.53` and `W₋=4.59`. Their difference of 0.94 agrees with the balance identity
  `W₊−W₋≈1`.

**Sign masses (rel. Burgess r=2, fundamental lemma, Mertens).** The statement is for *any* weights that are exact only on
unit nonsquare classes at the periods m≤T, so it covers the displayed simultaneous quadrature, not necessarily a rule tailored only to ET atoms (director scope clarification).
* For a non-perfect-square `n≤p`, take the character χ of ℚ(√n), which has conductor `≤4p`.
* For `m∈B`, which is z-rough and hence odd, with `(m,n)=1`, the Jacobi symbol `(n/m)` equals `χ(m)`. Any m sharing a
  prime with the square part of n also has `(m,n)>1`. Such m number `O_s(T/z)`, because n has at most `16s` prime
  factors above `z=p^{1/(16s)}`.
* Burgess r=2 holds for arbitrary moduli. It gives errors `(T/d)^{1/2}p^{3/16+ε}`, and their sum over `d≤D=p^{1/16}` is
  `p^{15/32+ε}`. That is a power below `T≍p^{1/2}`. ✔
* The fundamental lemma applies with nonnegative weights `1±χ`. It gives `Σ_{m∈B}χ(m) = O(η(s)+o_s(1))|B|` and
  `|B| ≫_s T/log p`. ✔
* **Lower bound.** For `m∈B` with `(p/m)=−1`, exactness on the single class `p mod m` (a unit nonsquare class) forces
  positive mass `≥1` there. The class contains only nonsquares.
  * Each `n<p` lies in `O_s(1)` such classes: m divides `p−n` and is built from its at most `16s` prime factors above z.
  * Hence `W₊ ≫ T/log p`. ✔
* **Balance.** Average the exact identities for `[(n/m)=−1]` over B. These are unions of unit nonsquare classes and
  vanish on perfect squares.
  * This gives `|W₊−W₋−1| ≤ (O(η)+o(1))(1+W₊+W₋)`.
  * Take p→∞ first, then s→∞. Since `W₊→∞`, this yields `W₋=(1+o(1))W₊`. ✔
* **Odd variant.** Use B in `(T/8,T/4]` with classes mod 4m. This is correct, and changes only constants.

**The closing paragraph.**
* The sufficient inequality `Σ_{q≤T/4 prime, w_q>0} w_q > Σ_{w_n<0}|w_n|F(n)` would indeed give `F(p)>0`, a
  contradiction. ✔
* "A uniform allowance of two per negative nonsquare costs more than the positive nonsquare mass" is correct:
  `2W₋ = (2+o(1))W₊ > W₊ ≥` the left side.
* The other closing statements are honest scope statements, not claims:
  * the possibility of concentration at low-count sites is not excluded;
  * enlarging T leaves the separated range: `T²≪p` is needed, while an input from every earlier prime would need
    `T≳p`.
* The screens F1–F4 and B1–B6 are consistent: p is fixed, there is no averaging over p, and there is no
  density-to-pointwise step.

## 3. Scope and triage

* §0 has: R2b "PROVED (sample reconstruction elementary; applicability rel. ET; variation bound rel. Burgess r=2,
  fundamental lemma of the sieve and Mertens). The signs leave an open gap, not an induction proof." The label matches
  the content.
* Triage METHOD-CX, STATUS delta none: **agreed**.
* At most one FRONTIER §6 line, merged with any existing "minimality/induction" dead end if there is one. Suggested:
  "first-failure periodic quadrature on ET I1/II1 classes: exact signed reconstruction with mass ≪T, but negative
  nonsquare mass ∼ positive ≫T/log p, so induction lower bounds alone cannot pay; DIRECT §10".

## 4. Items

**Required:** none.

**Optional:**
* **O1.** "Nonsquares" is used in two senses: non-perfect-square integers (`W±`) and Jacobi nonsquare classes. Say
  "non-perfect-square n" for `W±`.
* **O2.** Add that even an allowance of **one** gives no conclusion, since `W₋ = W₊−1+o(W₊)`. This strengthens the
  stated point.
* **O3.** State that Burgess r=2 is used in its arbitrary-modulus form, and give the conductor bound `≤4n ≤ 4p`.
* **O4.** In §9, state p≡1 (4) explicitly. This is the earlier optional item.

## 5. Replays (each under 90 s, scratch scripts)

* An independent I1/II1 class enumerator:
  * every odd prime below 260 has a hit at period `≤8q/3`;
  * no square below `200²` hits any class with period `≤700`.
* Quadrature at `p=40009`, as in §2.

## 6. Not checked

* ET's prime parametrisation and the square-class obstruction beyond the repository statements.
* The explicit `η(s)` in the fundamental lemma.
* Primes other than 40009 in the quadrature replay.
* External priority; no claim is made.
* The brief asks for a check of explicit-formula claims. The range contains none: §10 uses Burgess, the sieve and ET,
  not an explicit formula. So nothing of that kind needed checking here.

# REVIEW_GLUE_Q_OPUS2: independent hostile audit of `notes/z93/GLUE.md` §10 (the arbitrary-q fallback) and of the P1–P3 edits to §9

**Range audited:** `eaa7f0896..50c1e8a90`, which consists of two commits:
* `748cf3e59` adds §10 and the new §0 Scope and STATUS-delta text;
* `50c1e8a90` adds P1–P3 in §9.1 and §9.3.

I read the range only through `git diff` and `git show`. The old §10 "Screens" becomes §11 with its text unchanged.

**Reviewer:** Claude Opus. The author is GPT-6.3 Astra (deep mode), so this is a **cross-lab** review. **Inputs:** I used no
other review report. In particular I did not open `REVIEW_GLUE_R2_OPUS.md`, which is cited in the new §0. My own §9 audit
`REVIEW_GLUE_LAMBDA_OPUS2.md` was done at `eaa7f0896`. **Dependencies re-read:** `GLUE` §§9.1–9.3 at `50c1e8a90`;
`notes/z86/WILD.md` §§2, 2.1 and 3–3.3; `ZAREMBA_TRANSFER.md` §2 for the ABH-at-p bound.

## Verdict

* **§10, (18):** `λ(p) ≤ (42/π²+o(1)) log q log₂ q` holds uniformly as the odd prime q→∞, over primes `p≡1 (4)` with
  `(q/p)=−1`. Verdict: **SOUND**. The result is PROVED relative to:
  * the published inputs ABH (Thms 1 and 6, Barkan–Hickerson), Weil–Estermann (through §9.1), Mertens, quadratic
    reciprocity and the dimension-one lower linear sieve;
  * the internal inputs `WILD` §2 (transfer) and `Z68_SIGN` Lemma 1.

  It needs no Burgess and no GRH. The constant is exactly right:
  `(6/π²)[(4+δ)+(3+δ)] = (42+12δ)/π² → 42/π² ≈ 4.2555`.
* **P1, P2, P3 (§9):** all correct. Each closes the point it addresses, and none of them changes any statement.
* I found **no FATAL, MAJOR or required mathematical fix.**
* **Scope and STATUS.** §10 makes the existing z86 clause explicit: the order is the same and z86 gave no constant. The
  note says this correctly. Following the AGENTS §3 test, the right STATUS edit is **to fold it into the existing z86 q
  line** of §1B, for example "(explicit `(42/π²+o(1)) log q log₂ q` as q→∞, `GLUE` §10)". It should not become a separate
  row. Promotion of that parenthetical is warranted as a repository comparison, with no external priority claim.
* No candidate ES proof or disproof, so no ALERT.

## 1. §10, step by step

**Parameters.**
* `U=⌊q^{3+δ}⌋`, `N=q^{4+δ}`, `α=(3+δ)/(4+δ)`.
* This gives `ξ=α−3/4=δ/(4(4+δ))>0`, so every §9.1 power saving survives, with γ now depending on δ.
* `X=qu` with `u∈(U/2,U]` lies in `[N/3,N]` for large q. ✓

**Small p, `p≤2NU`.**
* ABH at p gives `λ(p) ≤ (6/π²)log p log₂p + O(log p)`. With `log p ≤ (7+2δ)log q + O(1)` this is at most
  `((42+12δ)/π²+o(1)) log q log₂ q`, uniformly.
* This branch includes the case `q>p`. When p is bounded the claim is trivial. ✓

**Large p, `p>2NU`: gluing without uniqueness.**
* `b=(p+X′Y+XY′)/(XY) > p/(XY) > 2`, so the word is a valid HJ word with continuant p, and `χ(A)=χ(X)χ(Y)` (`Z68_SIGN`).
* In `WILD` §2 the hypothesis `N³<p` is used **only** for distinctness of the words, through the uniquely largest middle
  letter. The ABH multiplicity count `N/X+1` does not depend on p. So `p>2J²` suffices for the length conclusion of the
  mixed-prefix transfer at every `J≤U`.
* Signs are defined for all `n≤U<p`. ✓

**Contradiction setup and prefix property.**
* A mixed prefix `J≤U` gives coefficient `12(3+δ)/π² < (42+12δ)/π²`, which yields the o(J)-negative prefix property by
  the §9.3 interpolation. That interpolation needs only `1*χ≥0` for `J<p`.
* (19) follows from the w second-moment argument. For `ℓ≤q^{1.3}`, `U/ℓ ≥ q^{1.7+δ} ≥ U^{.5}`, so the positive m up to
  `U/ℓ` carry harmonic mass `≥(½−o(1))log U`, and Cauchy against the negative mass `o(log U)` (P3) gives `H=o(1)`. ✓

**Single slope at modulus qz** (z a prime in `[q^{1.1},q^{1.2}]`).
* For two violations, `|cl′−c′l| ≤ 2max(|cl′|,|c′l|) ≤ 2|cl||c′l′| ≤ 2q^{2.02} < qz`. The second inequality holds
  because every factor is ≥1, and the last one holds for `q > 2^{12.5}`. Since `qz | cl′−c′l`, all violations share
  one slope. ✓
* Write the reduced slope as `a/b` and set `t=ab`. Then `|t| ≤ |cl| ≤ q^{1.01}`.
* q divides neither coordinate. If `q|c` then `q|l`, because `p≠q` is a unit mod q, and then `q²>q^{1.01}`.
* So `a≡pb (q)` and `(t/q)=(p/q)=(q/p)=−1` by reciprocity, which needs `p≡1 (4)`.

**Killing the slope with D.**
* Suppose X is a multiple of `qzD`. Any violation at X is a violation at qz, so `c=ma`, `l=mb` with `|m|≤q^{.505}`, and
  `X | m(a−pb)`.
* Take `ℓ|D`. If `ℓ|pb−a` then `ℓ∤b` (otherwise ℓ would divide both a and b), so `p≡a/b (ℓ)`. Reciprocity, again using
  `p≡1 (4)`, then gives `χ(ℓ)=(p/ℓ)=(t/ℓ)=−1`, contradicting `χ(ℓ)=+1`.
* Hence `ℓ^e‖D ⇒ ℓ^e|m`. This also holds when D has repeated primes, which can happen because factors are drawn with
  replacement. So `D|m`, which is impossible since `D>q^{.51}`. ✓
* The case `D=1`, when z has no violation, is fine.

**The sieve for (20).** I checked the following uniformly in t with `|t|≤q^{1.01}` and `(t/q)=−1`.
* Setup:
  * On odd `n>0`, `n↦(t/n)` is periodic mod `4|t|` and nonprincipal, since its value at q is −1.
  * The density is `φ(4|t|)/(8|t|)`, and `g(d)=1/d` for squarefree `(d,2t)=1`, because CRT is uniform mod `4|t|`.
  * Other d contribute 0, and `|r_d|≤2|t|`.
* Sieve parameters:
  * Level `q^{.08}`, sieving limit `q^{.01}`, so `s=8` and `f(8)>0`.
  * The remainder is `O(q^{1.09})`, against a main term `≫V/log q` with `V≥q^{1.2}`.
  * In the main term the density factors at `ℓ|2t, ℓ≤q^{.01}` cancel exactly. At most 101 primes of 2t exceed
    `q^{.01}`, so their product is `1−o(1)`.
  * The dimension condition follows from `g(ℓ)≤1/ℓ` and Mertens.
* Summing over `≍log q` dyadic intervals gives reciprocal mass `≫1`. ✓
* Extracting a prime: every such n has a prime `ℓ|n` with `(t/ℓ)=−1`. The rough cofactors have reciprocal sum
  `≤∏_{q^{.01}<ℓ′≤q^{1.3}}(1−1/ℓ′)^{−1}=O(1)`, so these primes carry mass `≫1`.
* Deleting the primes with `χ(ℓ)=−1` costs `o(1)` by (19), which covers exactly `ℓ≤q^{1.3}`. Deleting q and z costs
  `O(q^{−1})`. ✓
* Stopped words:
  * Each factor exceeds `q^{.01}`, so at most 52 factors are needed and the product is `≤q^{1.02}`.
  * The total prime mass M in `(q^{.01},q^{.51}]` is at most `log 51+o(1)`.
  * Each stopped word has weight `∏1/ℓ_i = prob·M^k ≥ prob·min(1,M^{52})`, and the probabilities sum to 1.
  * Each product arises from at most 52! orderings. So the mass is `≫1`. ✓

**Supply of u.**
* With `u=zDw`, `zD≤q^{2.5}` and `U/(zD)≥q^{.5}→∞`, giving count `≫U·Σ1/z·Σ1/D ≫ U`.
* Multiplicity is bounded: u has at most two prime factors in `[q^{1.1},q^{1.2}]` and `O(1)` prime factors above
  `q^{.01}`, counted with multiplicity.
* The new separation threshold `q^{1.01}` enters §9.1 **only** through `J_max`:
  `J² ≤ 2UX/(Td²q^{1.01}) ≤ 2U²q^{−.01}`, so `J≪Uq^{−.005}=UN^{−.005/(4+δ)}`.
* Nothing else in §9.1 uses (13). I re-checked that, including both the small-k and the large-k parts. ✓

**Joining.**
* Discard the o(U) negative u, so `χ(X)=χ(q)χ(u)=−1`.
* `φ(qu)/(qu) ≥ (1−1/q)φ(u)/u`, and averaging `u/φ(u)` keeps `≫U` of the u.
* For each such X, (14) gives `≫_εU` values of Y. Discard the negative Y and those with `Y≤c₁U`.
* Y-wing: `(Y,X)=1` gives `q∤Y`. The map `u↦−p/(qu) mod Y` has multiplicity `≤1+U/(2Y)=O(1)`, and the ABH
  exceptions number `≪U²/t`.
* The length is `(6/π²+ε)(4+δ)+(6/π²)(3+δ)` in units of `log q log₂ q`, which gives the contradiction. Letting δ↓0
  diagonally gives (18). ✓

**Uniformity.**
* The argument runs along sequences of pairs (p,q).
* Every bound in §9.1, the transfer, the sieve and ABH depends only on q, or on `N=q^{4+δ}`. None depends on p beyond
  `p>2NU`, `p≡1 (4)` and `(q/p)=−1`.

## 2. P1–P3 (edits to §9)

* **P1 (rounding).** Reduce `v₂` along `v₁`: the parallel component is `≤λ₁/2` and `|v₂|≥λ₁`, so the perpendicular
  component is `≥(√3/2)λ₁` and `Δ≫λ₁²`. The number of lines meeting the unit square is `O(1+λ₁/Δ)`, and
  `λ₁/Δ ≪ 1/λ₁`. ✓
* **P2 (triangulation).**
  * Triangulate the hull vertices first (`h′−2` triangles), then insert each remaining point. A point interior to a
    triangle or an interior edge adds ≥2 triangles; one on a boundary edge adds 1. So n points give `≥n−2` lattice
    triangles of area `≥X/2`, matching the standard count `2n−h−2`.
  * The wording omits points outside the current hull. That does not matter if the hull vertices are inserted first.
    Optional: say so.
* **P3 (prefix uniformity).**
  * The sequential-to-uniform equivalence holds on `[cN^κ,√N]` and equally on `[N^{α−1/2}/2,U]`, the range used in the
    Cauchy step. The statement covers both, since any `J→∞` is covered by the sequential assertion.
  * Partial summation with the cut `J≤U^δ` gives negative mass `≤(δ+o(1))log U+O(1)`. ✓

## 3. Items

**Required:** none on the mathematics. Bookkeeping: §0's Review line for §10 reads "none". It should cite this report once
committed, and STATUS should take §10 only as a parenthetical on the existing z86 q line, as above.

**Optional:**
* **Q1.** The Corollary header of §10 lists "§9.1, WILD §2, Mertens, reciprocity, lower linear sieve". ABH is also used
  **directly**, on the Y-wing and for `p≤2NU`, and Weil–Estermann enters through §9.1. Name both, as §0's STATUS delta
  already does.
* **Q2.** Note that the single-slope inequality `2q^{2.02}<qz` needs `q>2^{12.5}`. This is absorbed by "q→∞", but the
  note should state it.
* **Q3.** In P2, add "insert the hull vertices first".
* **Q4.** In §10, state that D may repeat primes, and that the argument `ℓ^e‖D ⇒ ℓ^e|m` covers this case.

## 4. Replays (bounded, under 90 s)

* **Reciprocity step.** I took 400 random instances with small reduced `a/b` (`|a|,b≤20`), `q∈[50,500]`,
  `z∈(q,10q)` and p prime `≡1 (4)` with `p≡a/b (qz)`, built so that `(ab/q)=−1`.
  * In every instance `(q/p)=−1` (0 failures).
  * Over 13,772 primes `ℓ<3000` with `(ℓ/p)=1` and `(ab/ℓ)=−1`, none divides `pb−a`.
* **Constants.** `42/π² = (6/π²)·7 = 4.25549`. The bound of 52 stopped factors and the single-slope threshold
  `2q^{2.02}<q^{2.1}` hold for `q ≥ 10⁶`; the latter fails at `q=10³`, which is asymptotically irrelevant (Q2).

## 5. Not checked

* The sieve's `f(s)` beyond its positivity at `s=8`.
* The ABH originals, which I took from the repository quotation.
* The internal `WILD` §2 proof beyond the role of `N³<p`.
* External priority.
* §§1–8 and §11 of GLUE.

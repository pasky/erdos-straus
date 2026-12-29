# Hostile cross-model review — z127 CONTACT at `50ccbc450` (Opus B)

Reviewer: Claude Opus (side agent z127-rcontactb). Author lane: Astra. Object: `git show 50ccbc450:notes/z127/CONTACT.md`
(124 lines; the diff `446540a69..50ccbc450` adds only that note, with no scripts or data). Compared against ORDER at `8708ace59`
and the cited DIAMOND §7, TIES §§1 and 9, and FREEFORM §0 in the current tree.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL (structural) is correct. STATUS delta none is correct. No ES, Type I, Type II or
winding-one claim is made, and none is implied. Nothing here is a CLAIMED proof, and I found no major flaw.

## 1. What was checked and how

All replays were exact integer and `Fraction` arithmetic. They used `uv run --offline --no-project python`, `ulimit -v 2000000`,
one process at a time, each run under 120 s, in the scratch directory `mktemp -d /tmp/contactrev.XXXXXX`. The scratch scripts
are not committed; the formulas below are enough to rebuild them.

**Reconstruction of the §2 frames.** I took the A frame to be the identity lift of O, with `θ = A^l U⁻¹`. I took the B frame
to be `M_E = [1,(p−1)/2; 2,p]`. This is the unique Θ-coset in Γ(2) whose bottom row is `[1:0]` mod p, using `p ≡ 1 (4)`. Its
`θ = M_E B^l U⁻¹`. The note's index formulas `c/(2d₀)` and `−d₀/(2c)` are exactly the conditions `θ₂₁ ≡ 0 (p)`; this was
asserted on every run. I also checked by hand that `H M_E [0,p;1,0]⁻¹ = [1,2;(p−1)/2,p] ∈ Γ(2)`, so the normalized g chart in
the E frame is `p/f`, as (5) says.

The witnesses then have closed forms:

* B runs: `pX = 2l + U₁₂/U₁₁` and `pY = 2(l+k) − R′₁₂/R′₂₂`.
* A runs: `pX = 2l − U₁₁/U₁₂` and `pY = 2(l+k) + R′₂₂/R′₁₂`.

Here U is the prefix before the run and R′ is the suffix after it. The sign is χ, the Legendre symbol of `θ₂₂` mod p.

**Samples.**

* **(a)** Every winding-one return at all 36 primes `p ≡ 1 (4)` with `13 ≤ p < 400`, found by solving `4xyz−x−z = pv` with
  `v | xy` and `v | yz`. These are all actual global odd minima.
* **(b)** Exhaustive two-B-run returns at 13, 17 and 29, and three-B-run returns at 13 (exponents at most 18 and 7). G was
  decomposed by ping-pong on `D=(−∞,−1)∪(0,1)`.
* **(c)** Random two- and three-B-run returns at 101, 157, 229, 277 and 389, with 0.3–1.5M samples each.

For (b) and (c) I kept only returns in which no proper prefix of either tape has `U₂₁` or `U₂₂ ≡ 0 (p)`, i.e. no internal
projected O or E. That left about 1,100 returns, all of them non-minimal.

| claim (location) | result |
|---|---|
| (6) bounds on `pX`, `pY` (§2) | holds on all ≈1.2×10⁵ interior runs, (a)+(b)+(c) |
| witnesses not colour 1 (§2) | holds on 13,704 witnesses (101, random) |
| Capacity: X in middle child, Y in the child at `c/d` (§2) | holds on all ≈1.2×10⁵ runs. In the reflected case `c/d<a/b` it is the other way round: X is in the child at `c/d` and Y in the middle one |
| Forced meeting: same slot and common t ⇒ equal charts `V₂ = H θ₂⁻¹θ₁ H⁻¹ V₁` for some g prefixes (§2) | holds on all ≈8,000 same-slot pairs at a common gap (≈1,500 at true minima) |
| Exact test: meeting ⇔ no strictly separating g slit (§2) | ≈8,000 agreements, 0 disagreements. Only about 60 pairs were cross-slot: 56 met, and 4 (at 229) were separated with no meeting |
| Sheet: same χ ⇒ both splice outputs ≡ r (mod 2) with sum 2r | 914/914 same-sign hits pass; 776/776 opposite-sign chart coincidences fail. So the sign in the slot is essential and correctly normalized |
| τ overlap `min(h,h′)−max(l,l′)−1 < √p` (§3) | holds on every same-slot P–τP pair at the true r=1 minima (36 primes; pairs not tallied separately). **It fails on non-minimal returns**, e.g. p=101, F=(7,27,3,9,1), overlap 11 > √101. So the minimality behind TIES §9 is load-bearing, as the proof says |
| Direction test (§3) | at the r=1 minima (p<260), every genuine hit with strictly interlaced witnesses lowered J (32/32). Every strictly nested one raised J in at least one output (80/80). Every non-strict configuration was a trivial (non-genuine) hit (156) |
| Multiplicity 8 in (1); (4) | the inventory argument was checked by hand. Numerically, `W(n) − (8 log 3/π²) log n` is 0.6295, 0.6237, 0.6228 and 0.6227 at n = 10³…10⁶, and `W(4) = 4/3` |
| Examples (§3) | word equations, J values 14→18 and 704→368, the charts `[−3,2;−2,−35]` at `(15,7)` and `[−3,10;−10,−303]` at `(255,87)`, the index intervals, the agreeing signs (7 and 253 are squares) and winding one: all reproduced. **The parents are misstated** (F1) |
| Arithmetic in (2)–(3) | `B₀ = 2(L_int−(4r−2))` under four distinct exterior powers: each prefix contains an initial `A^e B` that identifies its tape. The slot count is at most 8r−4. Charging gives at most 4r−2 intersecting pairs, because a later left end `l` forces `l+1` into the earlier run's gap set. The rest of the bookkeeping in (3) also checks |

**Hand-checks of the deductions.**

* The E-visit exclusion: `HX = X[0,p;1,0]` forces `X₁₂ = X₂₁`, which contradicts the opposite column signs.
* The capacity length: `c/d − (2a+c)/(2b+d) = 2/(d(2b+d))`, which is at least the slot bound with `b₀`.
* The interlacing ⇒ no-separator corollary: with interlaced witnesses `X < X′ < Y < Y′`, every slit containing one pair
  contains a point of the other.
* The τ overlap proof:
  * trace zero at the meet or join, by TIES §9's rectangle;
  * `(cx−a)(cy−a) = p`, so a fixed point lies between corresponding points;
  * entrance and exit arcs give `φ_in < 2(max l − t)+1 ≤ 2(min h − t)−1 < φ_out`;
  * the fixed-point separation `2√p/|c|`.
* The DIAMOND §7 → "strictly smaller J at a maximum-J minimizer" step.

All of these hold.

**What was not checked.**

* The upstream proofs: ORDER §§1–2, TIES §§1, 9 and 10, DIAMOND §7, SWITCH §2, CURL §3 and FREEFORM.
* Physicality of the cuts found: I tested chart equality and the sheet, not open tile overlap.
* Any odd minimum with `r ≥ 3`: none is known, and the length test (2) is vacuous on all data. At r=1 the largest
  `L_int/p` is 0.235, against the threshold of 2/3.
* The "only if" side of the exact test was barely exercised, on 4 separated cases.
* I did not prove the capacity or forced-meeting geometry independently. I followed the argument, and the numerics support
  every step.

## 2. Assessment of substance

The new mechanism has three parts. First, slot each complete interior run by its two moving witnesses in the opposite
Farey-quadrangle tree. Second, show that a common index in one slot forces a physical, same-sheet meeting. Third, pack the
gap intervals near the colour-1 pole. The mechanism is sound as far as I can test it, and its two hypotheses (sign and
minimality) are both demonstrably necessary. The length bound `L = O(p log 2r + r√p)` improves the trivial `O(rp)` at a
hypothetical odd minimum. The four-distinct halving and the slotwise contact test are correctly scoped as tests, not forcing
results. The note's own **Gap** paragraph is accurate: nothing forces overflow below (2), and an exchange that improves J does
not shorten the winding.

## 3. Required fixes

* **F1 (§3, Examples; required).**
  * At 109, both B runs have parent `[−1,−1/2]` (b=2), not `[−1,0]`. Their common slot is (B, χ=−1, pole −1, right side).
  * At 1009, the F run `[336,344]` has parent `[1/2,1]` and the G run `[252,340]` has parent `[0,1]`. So "same parent `[0,1]`"
    is false. They share the **slot** (B, +, pole 1, left), which is all the illustration needs. Say "same slot".
  * Define "pole" as `c/d`.
* **F2 (§2, Capacity).** Spell out the reflected case: for `c/d<a/b`, X lies in the child at `c/d` and Y in the middle child.
  This was verified on all runs.
* **F3 (§0 Result).** Put the FREEFORM dependence (`r≪_ε p^ε`, ineffective) into the Result sentence itself. Also state the
  effective form `L ≤ pW(4r−2) + 2p + (4r−2)(1+√p) + (exterior powers < 2p)`.
* **F4 (Label/Review).**
  * Record the review status of the dependencies. ORDER §1 is cited at `17595a827`, but the Opus A cross-review covered only
    `15512fde2` §§0–1. ORDER §2 (four-product law and prefix incomparability), on which the direction test rests, has no
    cross-model review.
  * Add the non-minimal √p-overlap failure (p=101, F=(7,27,3,9,1)) as the falsifier showing that TIES §9 minimality is needed.
* **F5 (§0).** The drop/rise dichotomy holds only for **strict** interlacing or nesting of the witnesses. Say so; coincident
  endpoints occurred only at trivial hits here.
* **F6 (optional).**
  * Name the E lift (for example `M_E` above) so the slots can be replayed.
  * Clarify the sentence beginning "The threshold in (2) is not of order √p".
  * Clean up the "d≤√n" sketch for (4). The numerics confirm (4).
* **Review line.** Update it to cite this review.

Triage: NULL (structural). STATUS delta: none. No master-file change is needed.

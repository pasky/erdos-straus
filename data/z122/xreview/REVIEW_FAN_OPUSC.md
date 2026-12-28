# REVIEW_FAN_OPUSC — hostile cross-lab review of FAN round two (§§5–7)

Reviewer: Claude Opus (the side-agent session z122-rfanc), independent of the Astra author.
Object: `notes/z122/FAN.md` at `1a422b1d5`. Scope: only the new second-round material, `git diff ec359c309..1a422b1d5`.
That diff touches one file. It adds the §0 "Round two" block and updates the triage line and the screens F1–F4. It also
adds §§5–7. No scripts or data were added. The material of §§1–4 is taken as stated by the earlier reports
(REVIEW_FAN_OPUS and S1). It is unchanged in this range, except that the §0 screens were rewritten to mention §§5–7.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof. No major flaw. One required correctness fix (R1, a mod-4 condition
that is dropped in both existence proofs), one required triage and scope fix (R2), and form fixes R3–R5. I propose
triage **NULL** (a re-encoding that ends at B2). It is not a "scoped positive supply". STATUS delta: none.

## 1. What I checked, and how

* **§5 algebra, line by line.** I checked these steps by hand:
  * the roots: 4q+1 and 36q+1 are coprime, and the roots 1 and 3 are simple because gcd(8q, 4q+1) = 1;
  * the condition `d₂|m`, which comes from `b≡z` and `W≡−pb (d₂)`;
  * the step `16qbd₁ < F/(2m)`, which is equivalent to `8md₁ < b`, and the positivity of H and g;
  * (11), including `g ≡ −b (d₁)` and `(bg/p) = −1`;
  * `(−q/m) = (−q/H) = +1` for q ≡ 1 and for q ≡ 3 mod 4;
  * `J ≡ 0 mod 4D` and the steps of j (each is s);
  * `|j| < s/2`, with no tie because s is odd;
  * `|J| < 2d₁m < b/4 < H`;
  * the chain (12). This uses `(s, 16qbD) = 1` (q∤s since m≡−p mod q; b∤… since m≡−p mod b) and `4qW²F ≡ p²+4qW² (s)`;
  * the exact identity `4/p − 1/(qbW) − 1/(qgW) − 1/(pqbg) = J/(qbgW)`. Multiplied through, it gives `pJ`, using
    `4qbg = pH+1`.

  All of these are correct, subject to R1.
* **§5 is classical.** (12) is exactly [GEOM_LATTICE](../../notes/z84/GEOM_LATTICE.md) Thm 1 (I.b)/(I.d) with
  `e=q, j=W`. The test m | 4qb²+1 with m ≡ −p mod 4qb is that statement with the d₂-part of m and the d₁-part of
  H = F/m pre-paid. See R2.
* **§6, line by line.**
  * The sizes: T ≥ p^{β−34η−o(1)}, where L₀L₁ ≤ p^{14η}·q² and |I| ≍ p^{−20η}/q.
  * The k-th derivative `p/(qPL₁lN^k) = p^{−θ+O(η)}`, with θ ∈ [β, 2β) for k = ⌈(1−β)/β⌉+1. At β = 1/2 this gives
    k = 2 and θ = 1/2.
  * σ and the window [p^{−2β+20σ}, p^{−20σ}] for the second derivative after k−2 differencings, which uses
    σ ≤ min(θ, 2β−θ)/(100(k+1)).
  * The second-derivative test √λ + 1/(N√λ) ≪ p^{−8σ}. Van der Corput then gives p^{−σ/2^{k−2}}, which is stronger than
    the stated p^{−σ/2^k}, and Erdős–Turán follows.
  * The sieve: the 2l−1 bad pairs (b ≡ 0, or 4qbW ≡ p), dimension 2, and the remainder sum
    ∑_{d≤p^{100η}} d²·Pp^{−500η} ≤ Pp^{−200η}. The excluded support 2qD is automatic.
  * The squares (≤2l² classes mod l⁴), and the large squares via `b | p+d₂s` and the divisor bound.
  * The consistency of (13) with (9): `8md₁ < 16bp^{−18η}`, and `|J|/b ≤ 4p^{−18η}`.

  All of these are correct, subject to R1.
* **§7, line by line.**
  * The W classes and the s class: the compatibility at d₂ via the root, the right side ≡ 2p at d₁, a unit class mod
    8q²Wd₁, and the modulus p^{.032+o(1)}, compared with the GRH error √x at x = p^{.1}. s is coprime to d₂ because
    it is a prime above d₂.
  * `b ≡ z' mod 2qD`, `(−q/s) = 1`, and h₀ ∈ [p^{1.836}, p^{1.838}].
  * `(−q/v) = 1`, the GRH prime A, and the form R with det q. R is primitive because A∤q.
  * The box: R = h₀(1+O(p^{−κ}/log²⁶p)) and V < b.
  * The level-set count. The Fourier bound is b^{1/2+o(1)}gcd^{1/2}. I re-derived the prime-power contribution
    l^{(a+e)/2}: Gauss sums times a Kloosterman sum mod l^{a−e} with unit coefficient −v.
  * The completion error: the sum of normalized interval coefficients is O(log b/e), and the zero mode is ≤ 1.
  * M₀ ≥ p^{.864}, and the total error p^{.525}.
  * The sieve, and the p^{o(1)} representations per value (`AR = (Ax+By)² + qy²`).
  * The square-divisor losses: h₀/(bp^c) against M₀ needs κ < c/4, which is imposed. The other loss is
    h₀^{2/3}/b + h₀^{1/3}.
  * Squarefree implies that every prime of h is split.

  All of these are correct, subject to R1.
* **Replays.** I used uv, sympy and exact `Fraction` arithmetic, under `ulimit -v` 2–3 GB, with one process of about
  1 minute. The scripts are in /tmp and are not committed. Their logic is described below.
  * **The two example rows of §5.** Both are confirmed exactly:
    * p, H/3 and the q = 11 least nonresidue (prime, least nonresidue, p ≡ 1 mod 840, p ≡ 9 mod 16, (p/11) = −1);
    * the centered H, the values of g and j, (9)–(12), and `m = 5·31`, `H = 3·1359901` and `3·1367117`, all of them
      split in ℚ(√−11);
    * row 1 is an ES solution `4/1501081 = 1/375309 + 1/3634640064 + 1/2298141748553079616`, and row 2 has
      `p²+4qW² ≡ 15 mod 31`.
  * **A stress test of §5.** 300 random hard primes p ~ 10⁹, with q the least nonresidue and coprime pieces d₁, d₂
    of the factorizations of 4q+1 and 36q+1 (d₁d₂ < 400). Instances were generated via s ≡ −p/d₂ mod 4qW. There were
    **234 valid instances**. Every one satisfies:
    * `J ≡ 0 (4D)`, `|j| < s/2`;
    * all four conditions of (12) agree;
    * `(−q/m) = (−q/H) = 1`, `(bg/p) = −1`, `4 | g`, `H > b`, `|J| < b/4`;
    * the exact identity.

    No zero j occurred, as expected at a rate of about 1/s.
  * **The mod-4 test (R1).** 238 further instances satisfied every condition except `W ≡ −pb mod 4`. All of them had
    `J ≡ 2 mod 4`.
  * **§7's prescription, replayed literally.** I took p = 1501081, q = 11, d = (3,5), z' = 1 mod 2qD and W = 199. Of
    the prime s in the class `p+d₂s ≡ 4qWz' mod 8q²WD`, **87 of 201** give a b with `W ≢ −pb mod 4`. For these,
    `J ≡ 2 mod 4` for **every** lift H.

**Not checked.**
* The standard inputs, taken as cited: the GRH consequences (Ankeny's q ≪ log²p, and PNT in progressions with error
  √x log²), the lower fundamental lemma in dimension 2, the Estermann bound at prime powers beyond the derivation
  sketched above, and Weyl–van der Corput.
* The aside about EVEN §1 (`mD = 4tp+R`, "16tR | p+D"). EVEN.md is not in this commit's tree. I verified only the
  one-line implication `R | m+4t ⇒ R | 4t(p+D)`.
* The comparison with LIULIFT §10 G.
* Priority.
* No effective ranges.
* No asymptotic regime was replayed, because the exponents are far out of reach. The replays cover the exact algebra
  only.

## 2. Required fixes

**R1 (correctness, §6 proof and §7 "The ordinary label").**
* **The problem.** (9) demands `W ≡ −pb mod 4d₂`, and its mod-4 part is load-bearing. With `H ≡ −1 (4)` and `4 | g`,
  `J ≡ −(W+b) mod 4`. If `W ≢ −b mod 4`, then `J ≡ 2 mod 4`, so `J ≡ 0 mod 4D` fails, j is not an integer, and (12)
  can never pay. Both existence proofs fix b only mod 2:
  * §6 fixes b in a class mod `L₀ = 2qD²` but W mod `L₁ = 4d₂D`. So for half the b in the class, the prescribed W
    class violates (9).
  * §7 takes `z' mod 2qD` and the s class mod `8q²WD`. This gives `b ≡ z' mod 2qD` only. The replay above shows
    87/201 prime s failing.
* **The fix.** Use `L₀ = 4qD²` in §6, and in §7 use z' mod 4qD and the modulus `16q²WD`. The s modulus becomes
  `16q²Wd₁ ≤ p^{.032+o(1)}`. This changes the counts by a constant factor, and the theorems survive verbatim.

**R2 (triage, scope and the falsifier, §0 lines 13 and 15, §6 statement, "What is still missing").**
* **The triage class.** "Scoped positive supply" is not an AGENTS triage class. More importantly, it oversells. (12)
  is the classical Type I criterion (GEOM_LATTICE (I.b)/(I.d), e = q, j = W). The §§5–7 work pre-pays a d₂ factor of
  m and a d₁ factor of H = F/m, and then leaves exactly the classical tied-modulus divisor event. That event is
  s | p²+4qW² with s ≡ −p/d₂ mod 4qW tied to W, which is B2 in FRONTIER.
* **The heuristic yield.** It should be stated, since it is the natural falsifier for "supply":
  * **§6.** Only one j out of s pays. Summed over all lifts of the data, the family has size
    ≈ P·p^{−20η}/(16q·D·d₂): the factor 1/D comes from b ≡ z (D), 1/(4d₂) from the class of W = ⌈p/4qb⌉, and
    p^{−20η}/(4q) from the fractional-part window. Meanwhile s ≈ P·p^{−20η}/d₂. So the expected number of payments is
    ≈ 2^{ω(s)}/(16qD) ≤ p^{−2η+o(1)} → 0. That holds even after taking the union over the polylogarithmically many
    choices of d-data.
  * **The structural reason.** The prescribed parts cost their size in the density of b and W (factor 1/(D·d₂)) and
    save only d₂ in the residual test. The net heuristic loss is a factor ≍ D against the unprescribed Type I search at
    charge q.
  * **§7.** For a fixed W, p²+4qW² is fixed. A prime divisor in the band lands in the s class mod p^{.032} with
    probability about p^{−.032}, and there are only about p^{.026} admissible W. The expected yield is again p^{−Ω(1)}.
    The note itself says the j-test "occupies one point out of s". It should add this quantitative comparison.
* **The fix.** Triage NULL ("re-encoding of (I.b)/(I.d) with pre-paid d-parts; ends at B2; heuristic yield → 0"), as a
  WAVES line only. In "What is still missing", say that both families have expected payment count o(1), so a
  progression or sieve theorem on these families *cannot* by itself give ES even heuristically.

**R3 (label precision, §0 line 13 and §5 first paragraph).** The algebra of §5, (9)–(12) and the identity, is
unconditional. GRH enters only through q = p^{o(1)} (in §6 sizes such as T ≥ p^{β−34η−o(1)}, and in §7 moduli) and
through §7's prime s and prime A. Say so, so that the reader does not think §5's dictionary is conditional.

**R4 (notation, §§5–7).**
* **Symbols reused from §§1–4.** Round two silently reuses X, Y (§2: the input dyad and a product bound), J (§2: the
  schedule length), H (§2.1: log p; §4: the I quotient), W, m, D (EVEN's "other factor" in the same paragraph as
  D = d₁d₂), v, A (§4's exponent), and R (the defect).
* **The fix.** Add a one-line notation reset at the head of §5, and rename D in the EVEN aside.
* **Unclear wording.** In §6, "at a negative charge" is unclear. Presumably it means "at the nonresidue charge q",
  so write that.

**R5 (pointers, §5 first paragraph and the closing paragraph).** EVEN and BACK are cited without paths. EVEN.md is not
in this tree. Give repository paths, or drop the aside, which the note does not use ("We use no theorem of the sibling
lanes").

## 3. Things that are fine and should stay

* The §0 round-two block scopes correctly: there is no forced solution, the split lifts need not be centered, and the
  two ranges differ. The final paragraph ("Ordinary ES remains open") is honest.
* The screens F1–F4 are updated appropriately. On F4, nothing is asserted at 3361. On F2, q·b·W is odd, which I
  checked.
* The example row 1 is a genuine ES solution outside the eligible I test (trivially, since p < 4g). It is correctly
  presented as a direct check outside the asymptotic ranges.

## 4. Summary for the director

ACCEPT-WITH-FIXES. Required:
* **R1:** b mod 4 is unfixed in §6 (L₀ = 2qD² → 4qD²) and in §7 (z' mod 2qD, 8q²WD → 4qD, 16q²WD). The replay shows
  about 43% of §7's primes s give `J ≡ 2 mod 4`, so the payment can never occur for them. The fix is a constant
  factor.
* **R2:** triage NULL. (12) is GEOM_LATTICE (I.b)/(I.d), ending at B2, and both families have heuristic expected
  payment count o(1). State this.
* **R3–R5:** GRH scope, the notation reset, and the sibling paths.

Everything else in §§5–7 checks line by line, and the §5 algebra is replayed on 234 random instances plus both examples.
No CLAIMED proof, no major flaw, STATUS delta none.

## Supplement S1 — recheck of `4c2716a54` (diff `1a422b1d5..4c2716a54`)

Scope: I rechecked only the corrections for R1–R5. The diff touches only `notes/z122/FAN.md`: the §0 round-two block,
the Review and Triage lines, the head of §5, the §6 statement and proof, §7 "The ordinary label", and the closing
paragraphs.

* **R1 (the mod-4 pins): FIXED.**
  * **§6.** It now uses `L₀ = 4qD²`, which fixes b mod 4, and W mod `4d₂D` extends `W ≡ −pb mod 4d₂`. This is
    consistent for every b in the class. The counts change only by constant factors in T, so (14) and the theorem stand.
  * **§7.** It now takes `z' mod 4qD` and the s-class `p+d₂s ≡ 4qWz' mod 16q²WD`. This gives `b ≡ z' mod 4qD`, so
    with `W ≡ −pz' mod 4d₂` we get `W ≡ −pb mod 4d₂`. The s modulus `16q²Wd₁` is still `≤ p^{.032+o(1)}`, so the GRH
    step is unchanged.
  * **Replay.** I replayed the corrected prescription at the same data as §1 (p = 1501081, q = 11, d = (3,5),
    z' = 1, W = 199). **200 of 200** prime s now satisfy `W ≡ −pb mod 4`, against 87/201 failures before the fix. A
    wider sweep over all z' roots hit my timeout and was not completed. That coverage is excluded, and it is not needed:
    the CRT argument is immediate.
* **R2 (triage and heuristics): FIXED.**
  * Triage is now NULL for §§5–7 (a re-encoding with pre-paid factors that ends at B2), and §5 identifies (12) with
    GEOM_LATTICE Thm 1 (I.b)/(I.d), e = q, j = W.
  * The heuristic paragraph agrees with my estimates. In §6 it is `p^{−2η+o(1)}`. In §7 it is
    `p^o(1)/(Dd₁) ≤ p^{−.003+o(1)}`, using d_i ≥ p^{.001}.
  * The §7 estimate is a sharper version of my "p^{−Ω(1)}", and I checked its arithmetic: about `p^.03/(4qD)` choices
    of W, times about `1/(Wd₁)` each.
  * It is correctly labelled "heuristic only", and it is correctly scoped to fixed data and polylogarithmically many
    choices.
* **R3 (GRH scope): FIXED.** The §5 algebra is labelled unconditional, and GRH is confined to the size of q and to §7's
  primes s and A.
* **R4 (notation): FIXED.** A notation-reset paragraph was added, and "negative charge" now reads "nonresidue
  charge q".
* **R5 (pointers): FIXED.** The EVEN aside and the BACK/EVEN mentions are removed. I checked with grep that none
  remain.
* **The Review line.** The Review line in §0 states that the corrected pins were "not covered by that review". This
  supplement now covers them, so the line may cite S1.

**Exclusions** (in addition to §1's list): I did not re-examine anything outside the corrected locations. The all-roots
sweep for §7 was not completed, as noted under R1.

**Final verdict on `4c2716a54`: ACCEPT.** This supersedes the ACCEPT-WITH-FIXES verdict on `1a422b1d5`. No unresolved
mathematical issues remain within the scope reviewed. No CLAIMED proof. Triage NULL for §§5–7, WAVES only. STATUS
delta: none.

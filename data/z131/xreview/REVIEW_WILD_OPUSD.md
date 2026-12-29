# Hostile cross-lab review D of z131 WILD §5 and §0 (Opus) at `f6c790e39`

**Object.** `git show f6c790e39:notes/z131/WILD.md`, new §5 ("Using a second short list") and the changed §0 lines.
The diff `41333c8d9..f6c790e39` touches only `notes/z131/WILD.md` (+35/−2). There are no lane scripts or data.
I compared it against `f6c790e39:notes/z128/WILD.md` §§1–5 and against z131 §§2–4 as they are used in §5.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form and scope. I found no mathematical gap in §5. I did not
re-audit the black-box inputs (z128 §2, the internals of z131 §2), so read this as "§5 is a correct assembly of
those inputs".

**Triage:** RECORD (repository q-coefficient only). This review counts as one other-lab hostile review of §5. It
improves a repository record, not a published one, so under AGENTS §3 one review suffices.

**No CLAIMED proof.** Nothing here concerns length three or ES. The scope line is correct on that.

## 1. What §5 does, restated

The new section keeps the architecture of z128 §§3–5:
* a long modulus `X=qu` with a first-moment list in v;
* a short modulus `Y=rv` with a screening prime r;
* the concentration lemma of z128 §2 at Y, with list u;
* the join of z86/Z68.

It makes one replacement. z128 §1's first moment at X needs `V ≥ X^{.75+η}`. §5 uses z131 §2's pooled estimate
instead, which needs only `V ≈ (X/V)^{2.5+δ}`. That shortens both lists, and the screening prime becomes cheaper.

| quantity | z128 (5) | z131 §5 |
|---|---|---|
| U = u-list | q^2.77 | q^2.3115 |
| V = v-list | q^2.8285 | q^2.3655 |
| r band | q^.060…q^.0605 | q^.0543…q^.0544 |
| screening S | q^.1195 | q^.1085 |
| X, Y exponents | 3.77, 2.889 | 3.3115, 2.4199 |
| coefficient ×π² | 6·6.659 = 39.954 | 6·5.7314 = 34.3884 (stated as 34.4) |
| unconditional range | q ≥ (log p)^17 | q ≥ (log p)^19 |
| X-side input | z128 §1 (V ≥ X^{.75+η}) | z131 §2 with Q = q^.946 |
| X separation | q^.95 vs X/V = q^.9415 | q^.95 vs Q = q^.946 |
| z factor | prime in (q^.97, q^.99) | R·z′, R ∈ q^{.473±.000002}, z′ ∈ (q^.50, q^.51) |

## 2. Line-by-line checks of §5 (all pass unless noted)

**Exponents.** I replayed every exponent below with exact rationals (script in §4).

1. **Scale of §2.** `Q = X/V = q^{1+2.3115−2.3655} = q^{.946}`.
   * `b = 2.3655/.946`. The resulting `δ = 1/1892 = .0005/.946` is exactly as stated, and `δ < .01`.
   * `τ = δ/100`, so in q-units `.946τ = 5·10⁻⁶`.
   * The R band in q-exponents is `.473 ± 2·10⁻⁶`, which lies strictly inside `.946(.5±τ) = .473 ± 5·10⁻⁶`. ✓
2. **The (8) exponents of z131 §2 at this scale** (Q-units, using the extreme values of R, M, H and J):
   * first term `−.000248`, which equals `−δ/2+3τ`;
   * second term `−.5004 < −.49`;
   * third term `−.000123 ≤ −δ/4+2τ = −.000122`.

   So all three terms save a fixed (tiny) power, which absorbs the `X^{o(1)}` and `O(log X/η)` cell factors.

   Other savings at this scale:
   * small-k short lines: `Q^{−2τ/3} ≈ Q^{−3.5·10⁻⁶}`;
   * long lines: `J ≪ V Q^{−ξ/2}`;
   * axes: `≪ X^{o(1)}Q^{2τ} = o(V)`.

   All three save a power. ✓
3. **"The q of §2 need not be prime".** I traced every place where §2's q enters:
   * `k₀ = UQ^{−τ}`;
   * `H = X/K ≪ Q^{1+τ}`;
   * `J = 2Q^{1+τ}`;
   * the small-k bound `J ≪ √(VX/Q^{1+ξ}) ≪ VQ^{−ξ/2}`;
   * (8), with `X ≍ Q^{3.5+δ}` and `M ≍ Q^{3+δ±τ}`.

   Each uses q only as a scale. Primality of q and `q | X` are used only in z131 §3's separation, which §5 replaces
   by (10). The claim that `QV/3 ≤ X ≤ 2QV` suffices is consistent with these lines. Here `X ≤ q⌊q^{2.3115}⌋ ≤ QV`,
   and `X ≥ QV/2` up to the floor. ✓ (I did not re-read §2's GLUE small-k citation in full.)
4. **Separation (10) feeds (3).** `q^.95 = Q^{1+ξ}` with `ξ = .00423 > 0`. ✓
5. **Half interval and the `(v,F)=1` sieve.** Writing `v = dv′` turns the label into `−v′/(g/d)`, with list `V/d`.
   * `dc ≡ gl` gives separation `≥ q^.95/d`.
   * The effective scale becomes `Qd`, a fixed factor, so every exponent inequality survives.
   * Terms with `(d,X) > 1` are empty because `(v,X) = 1`.
   * The inclusion-exclusion main terms give `ρ(V/2)∏_{s|F,s∤X}(1−1/s)`. This is exactly the number of unit v in V₀,
     so the normalized mean keeps the `6/π²` coefficient. ✓
   * c₀ is independent of B, since the unit fraction in V₀ is `≥ φ(X)/X − o(1)`. ✓
6. **Screening (9).**
   * `2S² = 2q^.217 < V/2`.
   * `S < q`, so `q ∤ AB`.
   * `√S = q^.05425 < q^.0543 < r`.
   * Slope uniqueness modulo v holds because cross determinants are at most `2S²`.
   * Persistence at `Y = rv` forces `pB ≡ qA (r)`, since the common multiplier is at most `√S < r`.
   * Heavy slopes are killed by prescribing `(qAB/r) = −1` and `χ(r) = +1`. Then `(p/r) = χ(r) = 1` by reciprocity,
     which contradicts `(qAB/r) = (pB²/r) = 1`.
   * The prescribed signs are consistent: a subset product of the characters `(qAB/·)` can be principal only for an
     even subset, by the q-valuation, and every even subset has sign product `+1`.
   * Light slopes: a prime r > q^.0543 dividing a nonzero determinant of size at most `2q^.217` can occur at most 4
     times. At bad r one has `W_r(W_r−τ) > 2τ²`, so there are `O(τ⁻²)` bad r. ✓
7. **The unconditional threshold.**
   * Excluding prime divisors of `pB − qA` (nonzero since `p > q^5.73`) loses `O_τ(q^{1/19−.0543}/log q)`, and
     `1/19 − .0543 = −.00167 < 0`. ✓
   * `1/18 − .0543 = +.00126 > 0`, so 19 is the least integer exponent this r band allows.
   * The D exclusion `q^{1/19−.51}` is harmless.
   * The z128 threshold was 17 because there `1/17 < .060`.
8. **(9) gives z128 (1) at m=Y with list U.**
   * `(Y/U)Y^{ξ}` with `ξ = 2·10⁻⁵` has exponent `.1084484 < .1085`. ✓
   * `.955·2.4199 = 2.3110045 < 2.3115`, which gives `U ≥ Y^.955`.
   * `U ≤ Y` holds because `Y ≥ q^{2.4198}/2`. ✓
9. **Supply (10).**
   * `z = Rz′ ∈ (q^.97, q^.99)` and `qz > 2q^{1.9}`. Cross determinants of pairs with `|cl| ≤ q^.95` are at most
     `q^1.9 + 1`, so the violating slope is unique. Composite z does no harm.
   * `(rAB/q) = −1` follows from `pB ≡ rA (q)`, `(p/q) = (q/p) = −1` and `q ∤ AB`.
   * D lies in `(q^.51, q^.52)` with `(rAB/D) = −1` and `χ(D) = 1`. Because `D > q^.475 ≥` the common multiplier, this
     contradicts `pB ≡ rA (D)`. ✓
   * `zD ≤ q^1.51`, so w has size about `q^.80`.
   * The bands are disjoint from each other and from r and q. Multiplicity is bounded.
   * The reciprocal masses are fixed and positive: about `8.5·10⁻⁶` for R, `.0198` for z′ and `.0194` for D. ✓
10. **Ordering and losses.**
    * The order is ε → c₀ → ε′ < min(ε, c₀/8), with ξ = 2·10⁻⁵ → κ → B → V₀ → r(V₀,p,q) → u-set(r) → pairs.
    * Row losses are below `c₀/8 + c₀/8 + o(1)` of |V₀|. Each row has at most U/2 pairs, so this costs at most
      `c₀U|V₀|/8` pairs.
    * The lemma costs `< c₀U/8` per row, absolutely, since it bounds exceptions over all `u ≤ U`.
    * The remaining pairs are `≥ (3/4)c₀U|V₀| > 0`. ✓
    * The prime reciprocal sum of Y is `1/r + (v's sum restricted to primes > B)`. The average is
      `O(log B/B) → 0` relative to V₀. ✓
11. **Join.**
    * `X ≤ q^3.3115` and `Y ≤ q^.0544 q^2.3655 = q^2.4199`.
    * The coefficient is `6·5.7314 = 34.3884 < 34.4`.
    * The reduction to `p ≥ q^{34.4/6} = q^{5.7333}` covers the following needs:
      * `p > 2XY` (`5.7314`), so the middle digit is at least 2;
      * `p > 2(q^{2.5})²`, for the mixed prefix (`12·2.5 = 30 < 34.4`);
      * `pB ≠ qA` and `pB ≠ rA`. ✓
    * Signs: `χ(X) = −1` (q negative, u positive) and `χ(Y) = +1` give `χ(A) = −1`. ✓
12. **Comparisons.**
    * `21/(8√e·34.4) = .046283` and `21/34.4 = .610465`. Both use the same normalization as z128 §0 against GLUE
      (11) and (12). ✓
    * Within this architecture the parameters are close to optimal. A boundary scan of `u ≥ .955(ρ+v)`,
      `ρ > v−u`, `3.5v ≥ 2.5+2.5u` gives a minimum of about `34.368`. No claim depends on this.

**Stress points I tried and could not break:**
* composite z in the slope-uniqueness step;
* even subsets in GRH sign consistency;
* `r < S`, so r could divide AB (excluded because a sign of `−1` forces `r ∤ AB`);
* the B-dependence of c₀;
* list subset versus full list in the lemma;
* the p-exponent margin `5.7333` versus `5.7314`.

## 3. Required fixes (by location)

1. **§0 Result** still states only `36/π²`. Make the one-sentence Result include the §5 clause: `34.4/π²+o(1)`
   without GRH for `q ≥ (log p)^19`, and for all q relative to Dirichlet GRH. As written, a reader of the Result
   alone misses the headline of the commit.
2. **§0 Scope** still says "also below 39.954 in both ranges of z128". Restate it as follows:
   * 34.4 holds on a *smaller* unconditional range than z128's (`19` vs `17`);
   * on `(log p)^17 ≤ q < (log p)^19` without GRH the note gives 36;
   * hence z128's 39.954 is superseded everywhere.

   Give the numeric crossovers `.0463` and `.6105`, as z128 §0 does.
3. **STATUS delta** should say that it replaces the whole z128 RECORD bracket in §1B (the `39.954…(log p)^17…` text),
   not only "the coefficient". Otherwise an orchestrator may leave a stale second row for the same quantity, which
   AGENTS §3 forbids.
4. **§5 notation clashes.** Rename one member of each pair:
   * B is both the slope denominator `A/B` and the sieve bound "primes through B" (also in the choice order);
   * τ is both §2's `δ/100` and the screening weight threshold;
   * d is both the primitivity divisor in (6) and the F-divisor;
   * r is both the screening prime and the index in §2's `∏_{r≤B}`.

   Also add "division is modular" for `(p/q)` and `(p/r)` in (9) and (10). These sit next to Legendre symbols
   `(qAB/r)` written in the same font (z128 has this remark).
5. **§5 opening sentence** ("We apply exactly the same pooling on the long modulus…") is ambiguous. Say instead that
   §5 runs z128 §§3–5 with its long-modulus first moment (z128 §1, which needs `V ≥ X^{.75+η}`) replaced by z131 §2
   at scale `Q = X/V`, keeping z128 §2 at Y unchanged.

## 4. Recommended, not required

* State the abstracted form of §2 as a displayed lemma: parameter Q, `QV/3 ≤ X ≤ 2QV`, `R ∈ Q^{.5±τ}`, separation
  `Q^{1+ξ}`. List the four places where q enters (item 2.3 above) instead of "replace … with any necessary constant
  factors".
* Make the final pair arithmetic explicit, because "Thus both bounds hold on one pair" is terse. The arithmetic is:
  rows lost `< c₀|V₀|/4 + o`, at most U/2 pairs per row, then the lemma loses `< c₀U/8` per row.
* Optionally record that the proof gives `34.3884…`, which rounds up to 34.4.
* Review line: list the §§1–4 audits and this one.

## 5. Replays (scratch `mktemp -d`, uv, `ulimit -v 2000000`, `timeout ≤ 90`, one process)

* **Exponent script.** Exact `Fraction` arithmetic for items 2.1, 2.2, 2.4 and 2.6–2.12 above. Every assertion
  passed.

  Outputs:
  * `δ = 1/1892` and `.946τ = 5e−6`;
  * (8) gives `−.000248`, `−.50038` and `−.000123`;
  * `ξ_X = .004228`, `.955Y = 2.3110045` and `(Y/U)Y^ξ` exponent `.1084484`;
  * `1/19−.0543 = −.00167` and `1/18−.0543 = +.00126`;
  * the total is `5.7314`, which gives `34.3884`;
  * the minimum p exponent is `5.7333`;
  * the crossovers are `.046283` and `.610465`.
* **Toy reciprocity/screen script.** Random primes `q ∈ [10⁴, 10⁵]` and `p ∈ [10¹², 10¹³]` with `p ≡ 1 (4)` and
  `(q/p) = −1`. Bands are widened for toy size, but the same inequalities hold (`qz > 2q^{1.9}`, `D > q^.475`,
  `2S² < v`, `r > √S`).
  * **Supply part.** I planted 224 slopes at modulus qz with composite z.
    * The reciprocity criterion `(q/p) = −1 ⇔ (rAB/q) = −1` held 224 times out of 224.
    * Non-proportional violators appeared 0 times.
    * Choosing D by the rule left 0 violations modulo qzD, in 133 of 133 cases.
  * **Screening part.**
    * In 12,716 (v, r) cases, persistence at `rv` agreed with `pB ≡ qA (r)` every time (0 mismatches).
    * 3187 cases had sign-killed r (`χ(r) = 1`, `(qAB/r) = −1`), and none had a surviving violation.
  * **Without planting.** 131 natural instances had no violating slope, as expected from the density.

## 6. Coverage pin, and what was not checked

**Checked:** §5 in full, line by line, and the §0 changes, at `f6c790e39`; the z128 §§3–5 counterparts, side by side.

**Not checked:**
* z131 §§1–4 (separately audited) beyond the q-dependent lines of §2 listed in item 2.3;
* the internal proof of z128 §2's concentration lemma (taken as reviewed, z128 audits A–F);
* GLUE §§9–10 and the z86/Z68 join lemmas;
* the GRH explicit-formula input and its Lean provenance;
* ABH and Barkan–Hickerson;
* any asymptotic numerics beyond exponent arithmetic;
* external priority.

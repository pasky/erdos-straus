# Review C of z132 OPEN at `79fe7641d` (independent hostile Opus review of Astra work)

**Verdict: ACCEPT-WITH-FIXES.** The required fixes are small and editorial. I found no mathematical error in the text
changed since `bf65f51ed`, in the new §5 table, or in `scripts/z132_open.py`. The fixes requested by reviews A
(`REVIEW_OPEN_OPUS.md`) and B (`REVIEW_OPEN_OPUSB.md`) are essentially all applied. The label CONDITIONAL on qualitative
Dickson, plus Dirichlet, CRT, Mertens and reciprocity, is right. §5 is correctly marked EVIDENCE. Triage
BARRIER-SCOPED (or METHOD-CX, as A suggested) is fine, with one FRONTIER §6 line merged into the z127 WILD §4 walk
entry. STATUS delta: none. This is not a claimed proof or disproof of ES, so no alert was needed.

Scope of this review: the diff `bf65f51ed..79fe7641d` (only `notes/z132/OPEN.md` and `scripts/z132_open.py` changed),
with §§2–4 re-read for consistency with the new wording. As instructed, I did not re-derive the finiteness argument in
§2 or the density argument in §3 from scratch. I did spot-check their new or changed lines (see §2 below).

## 1. Replays (all exact integer arithmetic, `uv run --offline --no-project`, `ulimit -v` ≤1.5 GB, one process, scratch `mktemp -d`)

| # | check | result |
|---|---|---|
| 1 | The note's own command on the committed script: 0.17 s, 36 MB RSS | output matches §5 exactly. It gives the 10 rows, 40 specialized labels, 36 reached (8/8/20 at lengths 4/5/6), and the unsigned excluded arrivals: constants 2,3,4,5,6 at lengths 2–6, and `κZW` for κ=1..4 at lengths 6,4,4,6 |
| 2 | **Independent definitional enumeration** of (3). It does not use the §2 normalization `U=5a, V=b, h=ea, j=fb` or (4)–(5). It uses only: blocks with digits ≥2 and total length ≤4, `UV=5C`, `h·j=6C` over all divisors h, and integrality of `A=(hZ+iC+Ut)/(UC)` and `B=(jW+kC+Vz)/(VC)` at the profile in both dyadic orientations. It covers all blocks with continuant ≤2500, hence all `C≤500` completely and larger C partially (136813 blocks, 44 s) | exactly 40 (word, orientation) solutions. These are the 10 table rows, their reversals (5 on the V side), each in both orientations. Max C=24, lengths 4–6. **PASS.** It agrees with the table at an independent cutoff |
| 3 | The §5 example `[[5,(Z+29)/120,24,(W+1)/4,5,5]]`: `K=6ZW−5` and `5·label=p+144W` on a Z×W grid in the progressions (bilinear, so the identity is exact) | PASS. The odd-profile value is `(1+144)/5=29`, which confirms the stated need for 29 ∈ N₀ |
| 4 | §1 start lengths at the script's representatives: `HJ(p/hZ)`, `HJ(p/hW)` for h=1,2,3,6 | 6,4,4,6 for both. PASS |
| 5 | §4 shape claim "every mixed factor has `r₂r₃=0, r₁r₀≠0`". I interpolated all 216 bilinear polynomials (every label and every proper prefix continuant of all 40 specialized words, both orientations) | zero violations. Every mixed form also has nonnegative `r₁,r₂,r₃`, and every linear form has nonnegative coefficients. PASS. This directly checks review A's F6 on the actual finite list |
| 6 | ★: `K(v,(f+1)/7,7)=vf−7` and label f, at f=83,139,251,307,419 (all ≡27 mod 56); middle digit ≡4 mod 8. By hand: `χ(f)=(p/f)=(−7/f)=(f/7)=(6/7)=−1` | PASS |
| 7 | By hand: `χ(Z)=(p/Z)=(−5/Z)=−(Z/5)=−1` for Z≡11 mod 20. `χ(6)=+1` at p≡1 mod 24, so the negative divisors of `p+5=6ZW` are exactly the 8 `hZ,hW`. For the shift constants `k+1∈{2,…,6}`, all prime factors are positive at p≡1 mod 840 | PASS |
| 8 | z127 escape at `1423321`. Factorizations, χ, and each move recomputed via (1): `302→906` at cut 2 (prefix `4713=3·1571`), `906→111` at cut 6 (prefix `1138971=3·31·37·331`, χ(37)=−1), `111→5604` at cut 5; lengths 4,6,5,3. All nine shifts through price five other than `p+5` are positive | PASS, but see fix R3: `1423321≡361 mod 840` |

## 2. Line-by-line on the changed text

* **§0 Result.** "hard" is replaced by the precise condition: `p≡1 mod 840`, H=5, `p+5` the only active shift, and all
  prime factors of `(p+5)/6=ZW` ≡1 mod 5. That last condition holds since Z,W≡11 mod 20, and it is the exact miss
  condition of z127 WILD §2 (line "unless every prime factor of m is 1 mod 5"). Correct.
* **§0 Scope.** The new exclusions (the `5p+1` branch, the z126 R=5 prefix, NF1 at W, ceilings above six, no explicit
  instance) are accurate and honest. Note that §4 makes `5p+1` inactive. So "not the inverse branch" means the
  construction says nothing about primes where `5p+1` is the active price-five shift. That reading is correct.
* **§1 profile.** It is now a target point in ∏ℤ_ℓ, matched to fixed precision at the primes of N₀, with the swapped
  dyadic pair for interchange. This is the fix review B asked for (B4). Correct.
* **§2 valuation step.** The new sentence giving `a|h, b|j` from `gcd(U,C)=a, gcd(V,C)=b` (using `5∤b`) is right. It
  also implies `gcd(e,b)=gcd(f,a)=1`, which the script uses as a filter.
* **§2 end.** "The ceiling six enters through `len(P)+len(M)+len(T)≤4`" is accurate. The finiteness proof uses the
  block-length case split.
* **§3 item 1.** The ceiling-slack sentence is right: for `W>5`, `5/(UjW)<1/(Uj)`, so A depends only on `Z mod Uj`.
  "`BV−D′` is fixed" is right.
* **§3 item 2.** The renames `L→J`, `a,c→x,y` and `log⁵→log⁴` are correct. The count `O(R^{5/6}log⁴R)` follows from
  five free digits with product `≤2⁶R^{5/6}`. (6) could even say length ≤5, because `HJ(x/y)` contributes at least
  one digit before `HJ(D/R)`. This is harmless.
* **§3 sign paragraph.** The new caveat (sign exclusion is essential; 2 and 3 would be terminals) matches replay 1.
  This is review A's F5.
* **§4 N₀ bullets.** These list the digit denominators, the item-1 moduli `Uj` and `CV`, the coefficient primes and
  29, and they state that the candidate lists are fixed before N₀. This is A's F2. The order of dependence is sound:
  the finite set from §2, then the forms and `c_F` at the profile, then the candidate lists, then N₀.
* **§4 Z step.** The `r₂r₃=0` sentence now makes the "either/or" a proof (A's F6), and replay 5 confirms it on the
  real list. With the moving modulus N, the union bound needs no uniformity of the bad set within the N₀ class. The
  surviving density `≫(log N)^{−O(1)}`, which carries a fixed N₀ factor, beats the bad density `O(W^{−1/6}log⁴W)`
  measured over all residues. The bound holds even when small primes outside N₀ divide R, because those primes
  exceed the number of forms.
* **§4 ★.** The new sentence "Its label f is negative" is correct (replay 6). On the hyperbola `6ZW≡−2 mod f`, the
  shifts reduce to `k−7` and `1−7k`, and p reduces to −7. All are nonzero mod a large f, as claimed.

## 3. Script audit (`scripts/z132_open.py`)

* `hj` truncates at 7 digits. That is safe because every use either tests `>6` or compares with words of length ≤6.
* `profile` is a correct CRT: 1 on the odd part and 3 or 3⁻¹ on the 2-part. The degenerate `two=1` case returns 1.
* `words()`: t comes from CRT of `t≡−(fW)⁻¹ mod a` and `t≡−eZ/5 mod b`. Then `i≡(−eZ−5t)/b mod 5a` and
  `k≡(−fW−z)/a mod b` need only `Z,W mod 5C`. This matches (4), with `A=(eZ+ib+5t)/(5ab)` and `B=(fW+ka+z)/(ab)`.
  The gcd filters are necessary conditions. `specialize` re-asserts integrality at the actual representatives, and
  `main` asserts `K=p` and `HJ(p/q)=word`.
* **Limitation, to be disclosed (R4).** `words()` presupposes the §2 normalization and (4)–(5). It therefore checks
  the table but not §2's reduction. Replay 2 (and A's and B's enumerations) supply that independently.
* Simulation: the starts are the 8 `hZ,hW`. The moves are reversal via `K(w[:-1])` plus all divisors of `q·K(w₁…w_{i−1})`
  at cuts `i=2..len`. The script asserts the (1) identity at each cut. Only small-prime constants and multiples of ZW
  are excluded. Every popped label is asserted to lie in the pool. The stated limitation (cofactors treated as prime,
  no primality of Z, W, p) is disclosed in §5.

## 4. Status of the earlier fixes

* **Review A.**
  * F1–F4 and F6–F10 are applied.
  * F5 is applied, in §3 (the sign caveat) and §5 (the list of unsigned arrivals).
  * The minor point log⁴ is applied. The motivation for "+7" is applied, but only partly: any bound above the number
    of forms works, and the "+7" itself stays unexplained. This is harmless.
* **Review B.**
  * 1, 2, 4 and 5 are applied.
  * 3 (notation) is applied for L, M, the coefficient letters and h, but two collisions remain (R2).
  * The recommended additions (the table, the replay script, 29, and the Label line) are applied.

## 5. Required fixes, by location

* **R1 (§0 Review).** Record this review. It replays the script, the table (by an independent definitional
  enumeration up to block continuant 2500), the §4 shape claim on all 216 forms, ★, the start lengths and the z127
  escape. Drop "§5 and the new lane script not re-reviewed".
* **R2 (§4 ★, §2).** The ★ prime `f≡27 mod 56` collides with `f=6/e` of §2, which is also the script's `f`. Rename the
  ★ prime (for example `ℓ★`). Likewise, `k` is the T-neighbor in §2 but the shift index in `p+k`, `kp+1` in §4.
  Rename one of the two.
* **R3 (§5, last paragraph).** Say that `1423321≡361 mod 840` (in particular `p≢1 mod 7`). It is therefore outside
  the §1/§4 family on congruence grounds, and not only because of primality of the prefix factors. As written, the
  contrast reads as if a family member escapes.
* **R4 (§5, script paragraph).** Say that the script's enumeration presupposes the §2 normalization `(4)–(5)`, so it
  checks the table, not §2. Cite the definitional enumerations in the reviews.

Optional:
* In (6), "length ≤5" suffices.
* `D` and `R` each have two or three meanings across §3 item 1, item 2 and the prefix shapes. Subscripts would help.

## 6. Not checked

* Dickson itself, and any explicit trapped prime (none is known).
* The §2 finiteness proof and the §3 item-2 density estimate, re-read but not re-derived (A and B did that).
* That the z127 WILD §4 search uses exactly rule (1). I recomputed the moves of the 1423321 path under (1), and
  review B reports an engine sanity check, but I did not re-read WILD §4's move definition.
* The enumeration beyond block continuant 2500.
* Real-prime instances (A and B: all escape).
* Priority.

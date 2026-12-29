# REVIEW_BYPASS_OPUSC — hostile cross-lab review of BYPASS R2 (§§8–11) at `bf773f574`

Reviewer: Claude Opus (Pi side agent z126-rbypassc), reviewing Astra-authored work. Object:
`git show bf773f574:notes/z126/BYPASS.md`, §0 R2 lines and §§8–11; diff `eb9b6ad05..bf773f574` (one file, the note;
**no script or data was committed for R2**). The emphasis was §§8–9 and how §§10–11 use them. §§1–7 (R1) were already
cross-reviewed (OPUS, OPUSB). I re-read them only where R2 cites them: §2's dichotomy, (5), (11), the (12)
append-and-reverse construction and §5.2 row 2.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in any R2 statement. Every main deduction in §§8–11
survived a line-by-line hand check, and every finite claim I could replay replayed exactly, with each constructed return
verified as a genuine pair by direct matrix multiplication `D F = (J G J) D`. The fixes concern scope wording, one
over-stated hypothesis, unexplained prescriptions, citations and replayability. I found **no CLAIMED proof**: the note
correctly says that ordinary ES stays open.

Triage agreed: NULL (structural necessary conditions on unbroken minima, §§8–10) plus METHOD-CX (§11: static windows
at old labels miss while the labels of an equal-cost wrap pay). STATUS delta: none.

## 1. What I replayed

Everything ran in scratch `mktemp -d` (`/tmp/tmp.K2LcdFQPep`) with `uv run --offline --no-project python`. Each run took
under 90 s in a single process using well under 100 MB. Pure Python was used: Miller–Rabin and Pollard rho for factoring
`N ≤ ~10^10`.

The core engine:
* `word(list)` is `A^{a1} B^{a2} A^{a3}…` with `A=[1,0;2,1]` and `B=[1,−2;0,1]`.
* `is_pair` checks `D F = (J G J) D` exactly.
* `build(L,M,p)` is the construction below (12): append `(pY+X′)/(2q)` to L and `(pX+Y′)/(2q)` to M, then reverse. It
  asserts integrality and positivity.
* `negcf` is the ceiling negative continued fraction.

I validated the engine on the §11 control `p=62253361`: the stated new pair, the original `(3927,1,1,1,1,1,3964)` and
its reverse are all pairs, and `build` reproduces the stated lists exactly.

| claim | replay | result |
|---|---|---|
| (16): `D≡1 (t)` gives `f_t=t`; `D≡−1 (t)` gives `f_t=1`; otherwise success gives `5f_t≤t+4`; on success `f_t` is odd; the test depends only on `D mod 4t`; `D<2t` fails | all odd `t≤401`, every class `D≡3 (4)` coprime to 2t (32,765 classes), each at three lifts | no failures; sharpness `5f=t+4, f>1` is attained in 80 classes |
| §8 refit, for every `tv=M` with `t,v∣L` and every `D∣N`, `D≡3 (4)` | 400 random unbroken pairs at random primes `p∈[10^5,10^8]` with `h≤15, k≤21` (3,494 successful refits) | every refit is a matrix-verified pair. Its price equals (lengths)/4. Every `D≢1 (L)` at `t=h, v=k` drops strictly |
| (15): `q=1+2hU=1+2kV′` and `N/q=1+2hU′=1+2kV` on the constructed unbroken pairs | 30 pairs for each of six shapes `(h,k)` | exact |
| (17)/(18), case `s≡1 (4)` | 45 firing instances inside the 400 pairs | `D=s·(opposite)≡3 (4)`; (18) gives `f_t` exactly; the refit drops (matrix-verified) |
| (17), cases `s≡3 (4)` | `s∣4p+1` via `t=v=1, D=s` (16,412 instances, `p<2·10^5`); `s∣p+1` via ★ `u=1`, which is `t=1, v=(s+1)/4, D=s` (19,226 instances, `p<3·10^5`) | every one is a matrix-verified winding-one pair |
| §9 joint restriction | shapes (5,5), (7,7), (3,7), (1,9), (9,9), (5,9), all `p≡1 (4)` below `3·10^6` that carry an unbroken pair of that shape and no F-hit (17,141 / 17,348 / 7,634 / 13,685 / 14,158 / 3,148 primes). I computed the stabiliser H by brute force in `(ℤ/4L)^×` | `H̄∩F=∅` always; the exceptions outside H are at most 4/6/6/6/6/7, against the bounds 6/10/22/10/10/46 |
| §9 at `h=k=3` | all `p≡1 (12)` below `3·10^6` with a tie (24,079 primes, 8,845 without a `D≡11 (12)` exit) | in every exit-free case all primes of `36p+1` are `1 mod 3`, and no refit at `t=v=3` is cheaper |
| §10 table rows `151+240j` and `211+240j` | `j<50` | `K(L)=K(M)=3D`, `X=40`, `Y=5(D+1)/2` |
| §10: (3,7) drop, the 3D table, §5.2 row 2 at `D≡31 (400)`, and every tied factorization in the `{11,15}` mod-16 classes when no cheaper construction exists | all prime `p≡1 (120)` below `4·10^6` (8,802 primes; 1,023 with a (3,7) pair; 2,351 symmetric; 404 row-2 hits; 794 with none of the listed cheaper constructions) | all constructions are matrix-verified at price 3. The (3,7) divisor is always `47 mod 84`. In the 794 "clean" cases, exceptions to `ℓ≡1 (25), ±1 (16)` number at most 5 (bound 15) |
| §10 hypothesis "only `p≡1 mod 24`" | `p≡5 (8)`, `p≡1 (3)`, `p<2·10^6` | the mod-16 tie dichotomy and the 3D table still hold (1,753 table builds, 11,522 tie checks). **Mod 12 suffices** (fix F3) |
| §11 continuants | all `1≤a,c<40` | `K(L)=K(M)=48da−108c+7`, `X=24d`, `2dY=15q+3`, together with the stated partial continuants `108c−7`, `72c−4`, `2d`, `16c−1` |
| §11 control | `p=62253361` | the pair is valid at price 3. `E(6,4)=31` by TILT (1) directly, and also as `E(0,2)` of the reversed pair. `q=47119` and `Q=47563` are prime. `16p+1=19·31·1691093`. All three payments are exact as Fractions (`S=15563348`): ★ `(4cB,4cp,4Bp)`, Type II (two p-multiples), Type I (one) |

## 2. Line-by-line findings

### §8
* Oddness of h and k: from (5), `v₂(h)=v₂(k)`, and `h+k=2R≡2 (4)`. This holds. `M≡1 (4)` holds since `h≡k (4)`.
* Proof of (16): I checked the step that adding 4t shifts the first digit by two. The all-twos tail occurs exactly for
  `D≡2t+1 (4t)`, which is the CRT class of `(3 mod 4, 1 mod t)`. The representative `4t−1` gives `[2,2t]`. The
  tridiagonal-increment lower bound holds: the coefficients are products of principal minors at the all-twos matrix, and
  digit i gives `i(m−i)`. The parity exclusion of a single +2 at an end holds (`2t=3m−2≡0 (4)`). The parity of the
  length comes from `D≡(−1)^{m/2} (4)`. All of this was confirmed numerically (§1).
* Positivity of the appended powers is automatic and is not argued in the note. The congruence `pY+X′≡0 (2D)` (from
  `det=1`, which gives `XX′≡1 (D)`) combines with `pY+X′>0` to give an integer quotient ≥1. The note inherits this
  silently from (12). The gap is harmless, but deserves a clause.
* **Wording (fix F1).** "this either replaces the pair by another unbroken one at price R, or strictly drops if
  `D≢1 mod L`" is true only inside the preceding conditional: both expansions succeed and `f_t≡f_v (4)`. Read alone, it
  suggests that every `D≢1 (L)` drops. Most such D simply fail the expansion test.
* **The test set is not exhaustive (fix F2; no claim depends on exhaustiveness).**
  1. *The `D≡1 mod 4` sheet.* A successful all-even expansion with `D≡1 (4)` has length `≡0 (4)`, so `f_t` is even. The
     lift signs still agree (§10's own 3D table uses lengths 4 and 8 at `3D≡1 (4)`). The half-sum is odd when
     `f_t≢f_v (4)`. Counterexample to completeness: at `p=5814673`, `h=11`, `k=19`, the divisor `D=69` (≡1 mod 4) of
     `N=1+836p` gives `69/22=[4,2,2,2,2,2,2,4]` and `69/38=[2,6,2,4]`. Their price `(8+4)/4=3` is a matrix-verified
     drop from 15 that the §8 rule cannot see.
  2. *The restriction `t∣L`.* Any `tv=M` works in the construction, since `D∣1+p(2t)(2v)`. In my 600 random unbroken
     pairs, 59 have an odd drop from a factorization with `t∤L` or `v∤L`, and in 12 of them it is the only drop found.
     The restriction makes the test depend on `D mod L` only, which §9 needs, but the note should say it is a choice.

  The words "all such strict tests must miss" stay correct as written. But §9's F and §10's accounting are therefore
  *partial* screens, which is consistent with their wording "necessary".
* Redistribution: `t=ge`, `v=gf` with `ef=ab` gives `t≡v (4)` from `tv≡1 (4)`, so the price `g(e+f)/2` is odd. If `hk`
  is a square then `h=k`. Both hold.

### §9
* (17) and (18). Every step holds:
  * `s∣N` in both gcd cases.
  * `D=s·(opposite)` is `3 mod 4` and `s mod L`.
  * `D=2tw+s` with w odd, because `D−s≡2 (4)` and `t∣D−s`.
  * The digit pattern is `[w+1, 2^{n−1}, …]`, ending in `[(s+3)/2,2]` or `[s+1]`; both are even since `s≡1 (4)`.
  * `f_t` is odd in both cases, `f_h≡f_k (4)` follows from `h≡k (mod 4s)`, and `f_t≤t` with strict inequality for
    `t>1`.

  The `s≡3 (4)` branches are winding one: I replayed them as `t=v=1` and as `t=1, v=(s+1)/4` (★ with `u=1`). Here the
  note relies on EISEN for "winding one = ES payment" in the direction Type II/★ ⇒ return. This is within its Label.
* Joint restriction:
  * H ⊂ C because 1 ∈ C.
  * `q≡3 (4)` and `q≡1 (L)` pair each `h∈H` with `qh`, which has the opposite sign mod 4 and the same residue mod L.
    Some divisor in that class is therefore `≡3 (4)`, so `H̄∩F=∅`.
  * The image `C̄` has trivial stabiliser and `C≠G`, because `−1∈F` rules out `H=G`.
  * Each prime outside H strictly enlarges the running set, by a persistence argument I checked.
  * Hence at most `|G/H|−2≤2φ(L)−2` exceptions, counted with multiplicity. The prime factors of N are prime to 4L,
    since `N≡1 (4L)`.
  * For odd prime powers the order is odd.

  All of this holds, and the brute-force replay agrees. The note's bound could be sharpened to `|G/H|−2`; this is
  optional.
* `h=k=3` "no exceptions" and the `7·7 (12)` remark both hold.
* The use with §2: (6) is exactly the symmetric unit branch, so a firing screen at `R=r` forces both tapes to break.
  This correctly inherits §2's FREEFORM dependence, which the R2 Label already flags.

### §10
* The allocations `(1,9),(3,7),(5,5)` are complete. `(1,9)→(3,3)` holds. For (3,7):
  * `5∣1+84p` needs `p≡1 (5)`.
  * The transfer gives `D≡47 (84)`.
  * `t=1, v=21` gives prices `1, 5` by (18) (`2·21=8·5+2`), so the half-sum is 3.
  * `D/14` fails at the ceiling of `9/4`.

  All of this holds.
* Symmetric case:
  * `N≡5 (16)` needs only `p≡1 (4)`, and the mod-16 pairs `(3,7)/(11,15)` are complete (I checked all products).
  * `N≡2 (3)` needs `p≡1 (3)`.
  * The 3D rows hold, and so does the necessity of the factor 3 (`3∣D′+100p`).
  * Hence **`p≡1 mod 12` suffices** for both symmetric conditions, rather than mod 24 (fix F3; nothing wrong, just
    over-stated).
* Exception counting:
  * Step 1: four exceptions. The squares of 2 and 3 are `−1 mod 5`, and `5∤N`.
  * Step 2: three. The allowed classes are `{1,5,11,15}` on the q-side and `{1,13,11,15}` on the Q-side; `5²,11²,55`
    are excluded on the q-side and `13²,11²` on the Q-side, while `13·11≡15` is allowed. This gives 1+2.
  * Step 3: eight. The forbidden multiplier `31Q⁻¹ (400)` lies in the order-5 subgroup `1 (16)`. Every multiplier with
    a nontrivial mod-25 part generates a group containing that subgroup, so the set either grows or would contain the
    forbidden element. The set has at most nine elements.

  All of this holds. Row 2's use needs only `D∣1+100p` and `D≡31 (400)`, not the tie itself, and that is how I replayed
  it. §10 relies on §5.2 row 2, which is R1 and cross-replayed, but the R2 Label does not cite §5.2 (fix F4).
* Scope: the theorem lists *necessary* conditions and makes no claim that a usable factor exists. This is honestly
  stated. The second bullet's "two classes mod 400" are `1` and `351`.

### §11
* `q=(12d(20a−3)−1)/5=48da−108c+7` holds by algebra, and `Y=18(20a−3)` is even. `XY=36+180q` gives the diagonals
  `q, Q+180p`. The rectangle claim holds: `E(6,4)=k` is a boundary label. The absence of k from the old rectangle
  follows from the coefficients `i(1−j/6)` and `j(1−i/6)` (minimum `min(i,6−i)≥1` off the corners). All of this
  replayed.
* Payments: `k∣16p+1` gives `B=(p+c)/k` and ★. Under `p≡1 (8c)` the identities `b≡−2c`, `A=2b∣S` and `4A≡−1` all hold,
  and both pairs are `≡−pS (k)` with product `(pS)²`. The p-multiple counts need `S<p` and `k<p`. All of this holds and
  was replayed exactly at the control.
* Realization:
  * `m≡3 (100)` is equivalent to `q≡7 (240)`.
  * `d_i≡−1 (20)` gives `m/d_i≡−3 (20)`, hence `a≥1`.
  * The moduli have logarithm `O(B₀²)=O(log log X)`, so they are polylogarithmic with a fixed exponent.
  * `d∣` the q-modulus, `(q,36)=1`, and the p-class `1 mod 8c_{B₀}` lies inside the hard class `1 mod 840`.

  I did not re-derive the ABL statement; I read it as in §6 (OPUSB checked that statement). **Unexplained
  prescriptions (fix F5):** the factors `7` and `K_*` in `Z∣m` play no role I can find. `k_i∤N` holds anyway, since
  `1+36p≡−5/4 (k_i)`. They are harmless unit-class conditions; either justify them or drop them.

### §0 and form
* The R2 Result, Scope and Label match the body. "Review (R2): none" should now point here (fix F7).
* **Notation overload (fix F6).** In §§8–11 the following letters are reused for new objects:
  * k: a half-switch count in §8, a label in §5.3 and §11;
  * L and M: an lcm and a product in §8, lists in §§5.2/11;
  * F: a residue set, also the tape F;
  * G and H: a group and a stabiliser, against tape G and §4's radius H;
  * C: a set of subset-products, against §4's C.

  §8 warns about h,k but about none of the others. Rename the §9 objects, e.g. `Γ`, `Stab`, `𝒞`, `𝔉`.
* **Replayability (fix F7).** As in R1 (OPUSB A1), R2 adds no script. Either add a short replay (the engine of §1 is
  about 60 lines) or cite this review as the independent replay.

## 3. Required fixes by location

* **F1 (§8, "For fixed t=h,v=k…").** Insert "when both tests succeed with the parity proviso" before "strictly drops".
* **F2 (§8 price rule; §9 definition of F).** State that the `D≡3 (4)`, `t,v∣L` tests are a sufficient subfamily, not an
  exhaustive one. The `D≡1 (4)` sheet with `f_t≢f_v (4)` and factorizations with `t∤L` also give odd refits (example:
  `p=5814673, (h,k)=(11,19), D=69`, price 3). Optionally add them as extra screens.
* **F3 (§10, after the theorem).** Replace "require only `p≡1 mod 24`" with "mod 12", or justify 24.
* **F4 (§0 Label R2).** Cite §5.2 (row 2, R1, cross-replayed) for §10. Cite EISEN existence for §9's winding-one exits
  (★ with `u=1`, `s∣4p+1`).
* **F5 (§11 proof).** Explain the roles of `7` and `K_*` in `Z`, or remove them.
* **F6 (§§8–11).** Disambiguate the overloaded symbols.
* **F7 (§0 Review; scripts).** Record this review, and add a replay script or cite this file.
* Optional: the positivity clause for the appended powers in §8, and the sharper `|G/H|−2` in §9.

## 4. Coverage and what I did not check

**Checked:** every R2 deduction in §§8–11 by hand, with the finite replays of §1, and the R2 §0 consistency.

**Not checked:**
* the EISEN dictionary in either direction (that matrix pairs are returns, and that winding one decodes ES), beyond
  consistency with known ★ solutions;
* §2's FREEFORM-dependent dichotomy (R1-reviewed);
* the ABL theorem and its uniformity in the §11 moduli (read only);
* the §5.3 counts;
* §5.2 rows other than row 2;
* priority and literature.

No sweep was exhaustive beyond the stated ranges. The §9 subgroup bound was tested only for `L≤45`.

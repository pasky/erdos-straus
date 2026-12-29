# Hostile cross-lab review: z126 CONTROL (Opus, of Astra work at f6bf5b9ce)

Object: `git show f6bf5b9ce:notes/z126/CONTROL.md`, `scripts/z126_control.py` (the whole diff c284767f2..f6bf5b9ce). Reviewer: Opus 5.5 (Claude). This review is independent and hostile. It does not edit the work.

**Verdict: ACCEPT-WITH-FIXES.** The proofs I could check line by line (§1, §2, §3 necessity and forced digits, §6 algebra and lower bound, §7 cut test and strict-crossing lemma) are correct. All finite claims replay, and I replayed them with independent code. The fixes are a **missing falsifier** (F1 below), labels and scope, and some clarity. No claim of a proof of ES, nothing to alert.

**One finding matters more than the rest.** The turn-unit test does not repair the composite-control gap; it only moves it. `n=3537=3³·131` has a primitive, unit, **turn-unit** formal return of winding three: `F=(2,4,4,4,28,58,4,94,2)`, `G=(2042,142,4,58,1778)`. It has **no** unit (Type II) formal winding-one return. It also passes every local necessary test in the note: the §3 rule accepts at all 45 cuts, λ>0 and (8)/(12) hold at every cut with d>1, and on the minimum shuffle `μ≤n` holds and the steps are `<√n`. So 3537 is exactly the kind of control that 141, 561 and 4545 used to be, and it survives everything in CONTROL that is valid at composites.

## 1. What I replayed (scratch `mktemp -d`, `ulimit -v ≤3 GB`, each run <130 s, one process)

| item | method | outcome |
|---|---|---|
| author script | `scripts/z126_control.py` as in the note | `ok` in 0.6 s. Every printed set size, gcd list, winding-one list and the count 23,576 with positives `57,…,204` match the note |
| §2 extinction (141/561/4545) | **my own** walk code, written from the note text | sizes `2 2 0`, `4 3 3 2 2 0`, `10 12 8 4 1 1 0`, identical. Adding the mixed inequality `b²≤ac+n` gives the same result (561: `…2 1 0`). **Controls:** dropping the mod-3 filter, or dropping the unit-label filter, reaches 1 at every n. So both filters are needed and the walk is not vacuous |
| table certificates | own matrix product `D_nF=JGJD_n` | 141/561/4545 winding 3: unit, not turn-unit. 4545 winding 5: unit, not turn-unit. EISEN §9 three: not unit. All agree |
| 129 family | own check, `t=0…39`, `17∤n` | each `n≡1 (4)`, `3|n`, return, turn-unit |
| winding-one completeness at 3537 and 141 | brute force over `F=(2u,2v,2w)`, `u,v≤n`, `w<2n` (141: `<4n`), G decoded | 38 (17) formal returns, **0 unit**. This agrees with the parametrisation `one()` |
| **independent formal-return database** | every F of length 3 with digits ≤min(2n+4,260), length 5 with digits ≤30 and length 7 with digits ≤10. G is obtained by an exact positive-word decoder from the matrix equation; decoder self-test 20,000/20,000. **No use of the VERIFY graph** | 12,028 returns at the 13 primes `5…109` (winding up to 54). See below |
| on that database | every cut and every minimum shuffle | at primes: all returns unit **and turn-unit**. The §3 rule accepts at every cut and its forced digits equal the actual next digits. Centered λ>0, (8) forwards and (12) backwards at every cut with d>1. Raw (8) on about 980k raw cuts with λ_raw>0. `ab<p<4us` for the first powers. `μ≤p` on every minimum shuffle, and `μ<p` strictly when `ν≤√p/2−1` (24k cuts). Step `<√n` on every minimum shuffle, also at 141 (496 returns, 9 unit, 0 turn-unit) and at 129 |
| §3 sufficiency | 3,000 prescriptions per prime, primes 5…109 (2,500 sampled from lists of length ≤3 with digits ≤8 and from all single powers, plus 500 random longer or larger ones). For each **accepted** one I apply the forced digits and then run the TILT §1 closure BFS (labels ≤2p) until it finds an explicit formal return, which is checked against the matrix equation | 1,514 of 1,514 accepted prescriptions are completed by an explicit formal return. None of the rejected ones completes within the bound. This is consistency only: a bounded search cannot certify a rejection, and the trap proof (§3 below) is what does that |
| (10) | 3,000 random formal states | `d′` and the factor identity are exact |
| (8)/(11) sharpness | exact BFS minimum by runs at `p=101,197,401`, `u=(p−h)/2`, `s=1`, `h=1,3,5` | least ν found (an upper bound): 15/9/5, 29/16/11, 55/29/20 (taking the better parity). Bound (8): ν>14.5/6.9/4.3, 27.5/13.4/8.7, 54.5/26.9/17.7. Within 1–2 of the bound, so (11) is consistent |
| §5 example 231961 | direct computation | prime, `X=57997` with divisors `1,59,983,57997`, residues `{1,5,11}`, `p≡4 (27)`. No pair passes either test |
| 3361 | own matrix product | `(2,580,58),(1682,20,58)` and its reverse are returns, turn-unit |
| **new control 3537** | own BFS with path-local exact filters (see the next paragraph), then the matrix equation; also the author's own `check(3537,F,G,3,True,True,simple=True)` and `one(3537)` | primitive (no based factorisation; both mixed gcds 1), unit, all turn gcds 1, winding 3. Every winding-one formal return has `gcd(n,X)>1` |

Why the filters are exact: modulo n, `E_ij≡K_f(i)K_g(j)`. Every row and column index occurs on any monotone path, and each f or g index has exactly one step on the path. So "all labels units" and "turn-unit" are equivalent to conditions **on the path**. A state BFS is therefore exact up to its label bound.

Composite scan, for the record (EVIDENCE, bounded): I took the non-square composites `n≡1 (4)`, `n<6000`, that have **no** unit winding one, 36 of them, and ran this BFS with labels ≤2n and a cap of 2.5·10⁵ states. Exactly one has a turn-unit odd return: 3537. Two hit the cap and are undecided: 3985 and 4585. 141, 561 and 4545 complete with none, which is consistent with §2. Separately, 553 has a unit winding one but no turn-unit winding one, and it does have turn-unit odd returns. This is a weaker kind of control.

**Not checked:** the geometry behind the necessity of turn-unit at primes (EISEN §8 ideal ends; I have only the 12k-return evidence), the realisation half of the §3 crossing supply ((4), THREE §8), and all of §4 and §5 beyond reading the logic, including FREEFORM (14), the arms (6) and the clearance. The same goes for the upper halves of (9) and (13), which rest on §4. I did not try the VERIFY graph oracle on a wider set, and I did not search composites above 6000.

## 2. Line-by-line checks of the main deductions

* **§1.** The recurrence and the labels agree with TILT §1. "Ratios decrease" gives the positivity of the rectangle: `K/K′` is increasing in each digit, and appending a digit lowers the last partial quotient. Parities follow from (1). Fine.
* **§2.**
  * The unit condition is equivalent to unit prefix continuants. Turn-unit is equivalent to one more integer per run, because `E_ij−E_{i−1,j}≡K_g(j)(K_f(i)−K_f(i−1))`. Correct.
  * Shuffle constraints: the straight condition comes from `c=Lb−a`. The mixed condition comes from the diamond identity `b·b′=ac+n`, and b′ has the parity of b, which gives `2b|ac+n` when b is even. Minimality gives `b²≤ac+n`.
  * Step bound: in the mixed case `c≥b+δ+(δ²−n)/a`. Correct.
  * The walk filters are necessary and the start set is right (`E_10=L₁`, even, difference `L₁−1`).
  * Winding one: `(4uv−1)(4st−1)=1+4nvt` checked symbolically. Note that `gcd(n,X)=gcd(n,e)` always holds because `n=4X−e`, so the stated "full condition" is just one condition. Harmless, but say so.
* **§3, necessity.** I re-derived the whole proof: `δ≡r (2d)`; `s′=(es−p)/d` together with its integrality; the trap-1 invariance `δ(es−p)/d−p=e(δs−p)/d`; trap 2 by reversal, using the fact that the neighbors are negated mod 2d; in the case `r>d>s`, that g moves alone keep `s′<e`, `0<r′<2e`, both products `≥p`, and the labels rising (the second product is `(e+d)(e(2d−r)+p)/d>p`); and the forced `δ=r−2d` with the digit `(r−d+x)/d` positive and even. The 37 example is right by hand: `(24,1,37,0)→(11,2,24,1)`, `r=s=9`, `81≥37`. The claim "`d<√p` extends" follows from AM–GM. Sound.
* **§6.** The bilinear form (10) is exact. The sign of the extended label is that of `(dP−X)(dQ−Y)−p`; the case analysis that replaces every digit by 2 and the argument that both factors are positive are correct. AM–GM then gives (8). The upper-bound grid choice (deficit `≤2λ√(S²/4−p)+λ²`, `i,j≥1` from `U,V≥−λ`) is correct, given §4.
* **§6 specialization.** I re-derived `λ=p−ab`, `U=a−λ` and `V=b−λ`. At `u=(p−h)/2`, `s=1` the exact main term is `(p−h+2√p)/(4(h+1))`; the note's `(p+2√p)/…` differs by less than 1/4, which is absorbed.
* **§7.** Centered λ>0 at every cut follows from the two traps. (12) follows from (8) in both directions; the backward depth is `4ν−H`, which is where the `H+2` comes from. Adding the two gives `λ>√p/(ν+1)`. The proof that `μ>p` never occurs is sound: the incoming rise forces `s>d`; the mixed alternative label gives `d²−(d−a)(d−b)=[rs+(2d−r)(2d−s)]/2>p`; and the straight rise propagates with both products growing. The peak bound `d≤(p+1)/2` and the case `μ=p⇒λ=2` are right. In (13), the construction reads the backward grid using only residues; this is legitimate by (3), and the index parities carry over because `N,M` are even.

## 3. Required fixes (by location)

1. **§0 Result, the F3 screen row, and §2 "Thus the input 'unit odd winding >1' …" (substantive).** Add the 3537 control. Turn-unit, primitive and unit at winding 3, with no unit winding one, and accepted by §3 at every cut, with (12) and `μ≤n` everywhere. State plainly that "one extra unit per turn" is **not** an F3 pass: it removes three controls and creates no implication from odd to one. Replace "use the unit three, not the five" with a sentence that covers both the unit and the turn-unit inputs.
2. **§0 Triage.** Make it a single, clear class. Suggested: METHOD-CX (§2: the turn-unit refinement kills 141/561/4545 but not 3537 or the 129 family), with §§3–7 as a tool-level BARRIER-SCOPED/NULL. That means one FRONTIER §6 line, and at most a §7 sentence for the exact head-pair extension test. Keep "STATUS delta: none". "Forcing in one turn" is undefined; drop it or define it.
3. **§0 Label and Scope.** Scope says "at primes" only, but §2 is about composites: add that. The parity remark in §3 ("there is an odd one by concatenating an odd return") needs an input giving an odd return at **every** prime `p≡1 (4)` (EISEN (5) or FREEFORM/MINWIND as in STATUS). Cite it; at present FREEFORM is cited only for §§4–7. Also record that the necessity of turn-unit at primes is PROVED rel. EISEN §8, plus my evidence: 12,028 formal returns at 13 primes, all turn-unit.
4. **§0 Review / CERTIFIED line.** Update it: the extinction computation now has an independent replay (this file §1).
5. **§7 (12).** State that the backward depth is `N−i+M−j=4ν−H`, since the free next run is excluded on both sides. I first mis-replayed this with `4ν+2−H`, and the inequality then fails.
6. **§2 winding one.** Note that `gcd(n,X)=gcd(n,e)` holds identically.
7. **F2 row.** "Widths two give 4, not a payment for 8 at 241; 131 outside the prime class" cannot be parsed. Rewrite it or point to its source.
8. **§§4–5 labels.** These depend wholly on FREEFORM (14) and the unreviewed arm and clearance construction. Mark them "PROVED rel. FREEFORM (14); cross-review owed" until someone reviews §4 itself. This review read §4 only for logic. One point to clarify: in (6), varying t moves `Re f` only by `O(L²/T)`, so it avoids sides but gives no clearance. Clearance is needed only on g, so state that explicitly.

## 4. Scope, labels, falsifiers

* No overclaim of ES. The "What remains" paragraph is appropriately negative.
* The constrained prices (11) and (13) are explicitly not global lower bounds, which is correct.
* The main **falsifier gap** was the absence of any composite scan *after* the new test was introduced. Fix 1 closes it.
* Suggested next falsifier for the lane: finish the composite scan to 10⁴ with a larger cap, deciding 3985 and 4585. Also check whether any prime-only input used in §3/§7 (connectivity, realisation) separates 3537 from primes. The algebraic tests do not.

Triage of this review: the note is acceptable as METHOD-CX + scoped tools once the fixes above are made. STATUS delta none.

# Hostile review: z126 CONTROL (Opus C)

Target: `notes/z126/CONTROL.md` and `scripts/z126_control.py` at `f6bf5b9ce` (diff `c284767f2..f6bf5b9ce`: these two files only).
Reviewer: Claude Opus (other lab than the Astra author), independent. No changes were made to the work.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3 or §§5–7, and no counterexample to any claim in
replays at small and moderate primes. The fixes are about framing and scope (F1–F3 required), plus clarity (F4–F7).
There is **no CLAIMED proof of ES** and no major flaw. Triage: BARRIER-SCOPED (method results about prescribed heads)
plus NULL for the composite controls. STATUS delta none: I agree.

## 1. What was checked, and how

### 1.1 By hand, line by line
* **§1.** Recurrence (1), the invariant `xy−dz=n`, the parities, the bilinear 2-digit grid (10) (also checked
  `E(1,1)=4d−2x−2y+z=d+U+V−λ`), and the ratio-monotonicity argument for positive prefix rectangles.
* **§2.**
  * The equivalence "unit ⇔ prefix continuants through the penultimate digit are units" and the reduction of the turn
    test to `K_i−K_{i−1}`, via `E_ij≡K_iK'_j (mod n)`.
  * The winding-one reduction. The two non-initial continuants are automatically units since their product is
    `≡1 (mod n)`, and `gcd(n,e)=gcd(n,X)` since `e=4X−n`. So "precisely gcd(n,X)=gcd(n,e)=1" is correct, but the
    second condition is redundant.
  * The shuffle triple constraints. In the mixed case the other diamond corner is `w=(ac+n)/b`, which has b's parity;
    minimality gives `b≤w`. The step bound `<√n` (rise ⇒ `c≥b+δ+(δ²−n)/a`) and the reversal for falls also check.
* **§3.**
  * The trap. If `r,s<d` and `rs≥p`, every move has `δ≥r`, and `δ(es−p)/d−p=e(δs−p)/d≥0`. Both residues stay below the
    label, and the labels strictly increase.
  * In the case `r>d>s` with `μ≥p`, g-only moves increase the labels forever; strict increase alone suffices, and the
    product clause is not needed. The only decreasing f option is `δ=r−2d`; every other option lands in the trap, since
    `r's'−p≥e(rs−p)/d≥0` and `0<s'<e`. Hence the digits are compulsory.
  * `μ≤d²` whenever `d<√p`.
  * Crossing supply:
    * the integrality and parity of `z₀`;
    * `det C=p`;
    * `(df+x₀)(dg−y₀)=−p`;
    * the exit loci: `Re w=−R` against the circle on `[0,−p/S₀]`, which cross transversally iff `0<RS₀<p` with both
      representatives of the same sign;
    * the row-line integrality of `Y=D_pXM⁻¹`, which is integral iff the bottom row of X lies on the row line of M
      mod p, the left kernel of `adj M`;
    * the sign bookkeeping at the join: reversal negates the neighbours mod 2d, so the central digits `(x+X)/d` are
      positive and even.
* **§§4–5.** The algebra of the arms:
  * `g=b−T/(f+a)` from C;
  * (6) gives `g=2l−ω+it` and `Im f≍L`;
  * `2k=a+T/h+O(1)`;
  * the row test via bad approximation of `2l−ω`.

  This construction is a reflected copy of [FREEFORM](../../../notes/z123/FREEFORM.md) §13. The absence of common
  slits on positive reduced itineraries is what EISEN §10 states ("all crossings directed and no common slit
  traversed") and FREEFORM §4 states ("required orientations incompatible").

  For §5.1, the seam argument holds: any internal O visit merges an interior A run on each tape, one of them with power
  `>√p/2` by `E_11>0` on the second return. Neither seam run can be a prescribed exterior run, because both returns
  contain B. For §5.2, the padding gives a common winding equal to the sum of the distinct windings. Then
  `D·Sym·D*` is symmetric with ends `u,s`, and its winding `2W+o` is odd.
* **§6.**
  * The full proof of (8): the sign identity `(dP−X)(dQ−Y)−p`, the three-case monotonicity argument after replacement
    by 2s, both factors in (10) positive, then AM–GM.
  * Positivity after subtracting the centred increments: `L'd−X=Ld−x≥0` with `X>0`.
  * The upper bound (9): the deficit is `≤2λ√(S²/4−p)+λ²`, so `0<d'≪√(λ√p)+λ`, and `i,j≥1` follows from `U,V≥−λ`.
  * The specialization (11), including `λ=p−ab`, `U=a−λ`, the extreme start `u=(p−1)/2 ⇒ s=1, λ=2`, and the price
    `(p−1+2√p)/8`.
* **§7.**
  * `λ>0` at every cut `d>1`. Same-sign centred `U,V` with `UV≥p` is a forward or backward trap.
  * (12) from (8) applied in both directions. λ is invariant under negation.
  * The (13) construction. Corner positivity of the bilinear grid; why the detour through `d'<√p` is needed (for
    opposite-sign `U,V`, `μ` at d can be `≥p`); and the two applications of (9) with data `±U,±V`, which both satisfy
    `≥−λ`.
  * The strict-crossing proof. A g move from a bad state would violate mixed optimality, via
    `d²−(d−a)(d−b)=[rs+(2d−r)(2d−s)]/2>p`. Under straight f moves the rise persists with `μ` increasing. The peak bound
    gives `d≤(p+1)/2`, so `μ=p` forces `λ=2`.

### 1.2 Independent replays
All replays use my own code (scratch `mktemp -d` at `/tmp/z126revC.A2qS`; not committed). They ran under `uv`,
`ulimit -v ≤2.5 GB`, `timeout ≤85 s`, one process each, and each took a few seconds or less. The formal engines do not
use the VERIFY letter graph, and they do not use the author's `extension`/`exit_layers`.

| # | replay | result |
|---|---|---|
| R0 | the author script, as prescribed | passes (0.5 s); its numbers match the note (set sizes, 23,576 prescriptions, positives per p) |
| RA | §2 extinction, own layer code with the **stronger** filters added (`a+c≥2b`, `b²≤ac+n`) | 141: `2 2 0`; 561: `4 3 3 2 1 0`; 4545: `10 12 8 4 1 1 0`. Controls: without the difference condition, walks reach 1 at all three n; at primes 37, 269, 3361, 4549 with the unit-difference test, walks reach 1 |
| RH | a **different** exclusion certificate, using the reformulation in F3: formal residue BFS over `(d, x mod 6d, y mod 6d, parities, started-flags)`, cap `(n+1)/2` (the peak bound only, no step bound) | 141, 561, 4545: no return (74, 398 and 4031 states). Controls: n=129 turn-unit is found; the unit-only search finds returns at all three |
| RB | all formal winding-one returns from the matrix equation (`4uvw−u−w=tn`, `s=vw/t`, `z=uv/t`, full bound `u,w≤(n+1)/3`) | 17, 10 and 0 returns, none unit. This matches the note's `(a,b,c,D;e)` lists after expanding the orders and coprime splits (8+2+4+2+1=17, 4+4+2=10) |
| RC | the family `n=19e−4` for `t=0..39`, `17∤n`; and the §2 certificates with my own matrix and label code | all are turn-unit winding-one returns, and all n are multiples of 3. 141/561/4545 winding three: unit, not turn-unit; 4545 five: unit; EISEN §9's three: not unit; 3361 F4 example `(2,580,58),(1682,20,58)`: a turn-unit return |
| RD | the §3 rule (my reimplementation) against **formal** completability. Exact BFS over residue states `(d, r, s, i mod 2, j mod 2)` with cap `max(d₀,(p+1)/2)`, which is exact by the peak bound on a label-sum-minimizing sub-shuffle | 20 primes `5…193`; 1,095,419 prescriptions, of which 610,305 have `d>0` and `p∤d`; 11,348 accepted; **0 mismatches** (the empty–empty pair is excluded as a key artefact). Every `d=1` endpoint with even indices that the BFS reached (p≤113) is a genuine return under the matrix test |
| RE | §6 prices: the exact least `4ν−H` for every start pair `(2u),(2s)` with `0<d<p`, via origin BFS and reversal | p=409: 196 pairs; p=1009: 423. **0 violations of (8)** (raw and centred). For `λ≤√p`, the excess over the bound is ≤6.9 and ≤9.5. Extreme start at p=1009: `4ν−H=538` against main term 533.8 (ν=135 vs 133.9), confirming the ≈p/8 price |
| RF | (13) at p=1009 for every even `λ≤31`, every admissible `(U,V)` with `|U|,|V|≤λ`, and both parity choices | all states are realized. Least ν per λ: 18, 10, 7, 6, 4, … against √p/λ = 15.9, 7.9, 5.3, 4.0, 3.2, …; (12) never violated |
| RG | returns built by the §1 join (BFS prefix to σ + central digits + reversed prefix to σ*), all cuts tested | p=101: 2047 returns, 236,024 cuts with `d>1`; p=409: 316 and 98,325; p=1009: 64 and 60,542. **0 violations** of: `λ>0`, both sides of (12), turn-unit at every switch, and on the min-label-sum shuffle `μ≤p` (`<p` when `ν≤√p/2−1`). RI: `ab<p<4us` and full extended label `=−p` on 456 returns |
| — | the §5 example | 231961 is prime and ≡1 (4); `X=57997=59·983`; divisor residues mod 27 are `{1,5,11}`; `p≡4 (27)`; no II or mixed-I hit |

### 1.3 Not checked
* The upstream geometry is cited and was not re-derived: [EISEN](../../../notes/z114/EISEN.md) §8 (strong
  connectivity of the dual graph on Z), THREE §8, and TILT §1. That includes the S-rotation parity bookkeeping
  ("undo the right S when i is even…"), which is covered only empirically (R0's actual-graph agreement and RD).
* The FREEFORM hierarchy, (14), and the §4 compactness and ordinary-clearance argument were checked for consistency
  with FREEFORM §13, not reproved.
* The prime-level ideal-end computation in "Necessity at primes" was checked only empirically (RG).
* §§4–5 are asymptotic and ineffective (`T₀(ε)`, `c_ε`, `b_ε`), so they are not numerically testable. RE/RF test only
  the elementary side of (9) and (13) at moderate p.
* The forced digits are compulsory by the hand proof; I did not enumerate all completions to confirm it.

## 2. Substance: challenges and outcomes

1. **Are the §2 controls a real test of the turn condition? Partly.** All three controls are divisible by 3, and the
   exclusion works already modulo 3. When `3|n`, the mod-3 turn condition is **equivalent** to a digit pattern:
   * the label units force `K_i≢0`, and the distinct-neighbour condition then forces `K_i≡(−1)^i (mod 3)`;
   * the recurrence then gives first digit `≡2 (mod 3)` and every later non-final digit `≡1 (mod 3)`;
   * in particular no interior digit 2.

   RH certifies the exclusion through this pattern independently. So "one extra unit per turn eliminates 141, 561 and
   4545 at every winding" is true, but it is a mod-3 digit-pattern obstruction special to `3|n`. It says nothing about
   the turn condition at prime divisors ≥5. The `19e−4` family (also `3|n`) shows the pattern can be satisfied. → F3.
2. **§3 decision procedure.** Correct as far as I can test. Both directions hold up: necessity by hand, sufficiency by
   the crossing construction plus the cited realization and connectivity. RD gives an independent confirmation on a
   formal engine. Sufficiency relies on both exits being **private** slits, which is not said explicitly. It holds: a
   common slit would be a side in both tessellations, and two sides of one tessellation cannot cross transversally.
   → F5.
3. **§6 sharpness.** (8) is a clean elementary inequality valid at every complete-run cut with `λ>0`. The matching
   (9) needs `λ≤b_ε√p` and `U,V≥−λ`, and the note states both. The extreme price `≈p/8` for the start
   `u=(p−1)/2,s=1` is real (RE). It is a constrained minimum, as the note says.
4. **§7 all-cuts bound.** `λ>√p/(ν+1)` at every cut `d>1` of any prime return is correct, and (13) shows it is sharp up
   to `O(p^ε)` at formal states. The strict-crossing statement is correctly scoped as realizability on *some* word.
5. **"What remains" and §5 framing.** This is the main framing problem. With §5.2's full simultaneous divisor pools,
   the displayed "specific sufficient next test" (`u+w≡0` or `u+pw≡0 mod e` for starts `us=wz=X`) **is exactly the
   classical opposite-divisor Type II / Type I criterion** at `X=(p+e)/4`. CORNERS §2 itself says that without a
   minimality input it is "the old opposite-divisors criterion, not new leverage". The note does say that the supply
   has no minimum property. But presenting the test as a "next test" invites a reader to count §5.2 as progress
   towards it, when the test merely restates ES Type II/I at one X. → F2.
6. **Integration of the earlier existence claims is sufficient** for every stated conclusion:
   * §3 uses EISEN §8 (directed paths from and to O through any open overlap in Z) and THREE §8 row-line realization;
   * §4 uses FREEFORM (14) between ordinary compact cells, plus EISEN §10's reduced-itinerary argument for directed,
     non-common crossings;
   * §5 uses FREEFORM's symmetric odd `O(p^{ε/3})` minimum;
   * §7's application to the global minimum uses FREEFORM's `ν≪p^ε`.

   I found no step that needs an uncited existence claim. The one place where FREEFORM §13 adds an explicit
   determinant check, which CONTROL §4 omits, is covered by the EISEN §10 orientation argument.
7. **Breaking abstract prescriptions.** In (13) the abstract state at d has `x=d−U, y=d−V, z=d−U−V−λ`, all positive
   for large d, with the parities consistent. RF realizes every admissible abstract state at p=1009. For
   opposite-sign `U,V` the state is forced, not accepted directly, by §3. This is consistent with the construction's
   detour via `d'<√p`. I could not construct an abstract prescription that breaks any statement.

## 3. Required and recommended fixes

* **F1 (required, §0 Label/Review).** Replace "no independent replay of the extinction computation yet" and
  "Review: none" with a pointer to this review: RA/RH replay the extinction, RB the winding-one lists. State that the
  upstream EISEN/THREE/TILT/FREEFORM geometry was not re-audited.
* **F2 (required, §5 last paragraph and §7 "What remains").** Say plainly that with full pools the displayed test is
  the classical Type II/I divisor criterion at `X=(p+e)/4`, so §5.2 adds no constraint towards it (CORNERS §2). Any
  leverage must come from a minimum-cost restriction, which §§3–5 do not supply. Drop or requalify "a specific
  sufficient next test".
* **F3 (required, §0 Result and §2).** Scope the exclusion as "already modulo 3; all three controls have `3|n`". Add
  the equivalence above (for `3|n`: first digit ≡2 and interior non-final digits ≡1 mod 3, so no interior 2). Note
  that the controls do not exercise the turn condition at prime divisors ≥5.
* **F4 (§2).** Reword "the input 'unit odd winding >1' does not force any smaller odd formal winding: use the unit
  three, not the five". Intended meaning: 4545 has a unit winding-three return but no formal winding-one return, so a
  unit odd winding >1 does not force winding one.
* **F5 (§3 crossing supply).** Add one sentence on why both exits are private slits (see §2.2 above), so that the
  crossing cell lies in Z and EISEN §8 applies.
* **F6 (§0 Triage).** Name one class: BARRIER-SCOPED (one FRONTIER §6 line on the prices of prescribed heads, with
  `λ>√p/(ν+1)` at all cuts and sharp up to `p^ε`) + NULL for the controls. No STATUS row.
* **F7 (optional, notation).** The same symbols mean different things in different sections:

  | symbol | meanings |
  |---|---|
  | e | offset in §2/§5, new label in §3 |
  | a, b | (a,b,c,D) in §2, `x/d,y/d` in §4, `2u−1,2s−1` in §6 |
  | R | `⌊√(n−1)⌋` in §2, representative of r in §3 |
  | r | residue here, winding elsewhere |

  Also note in §2 that `gcd(n,e)=gcd(n,X)`, so one condition suffices. §2's set sizes for 561 are those of the
  author's weaker filter. That is fine, but it is worth saying, since stronger filters give `…2 1 0`.

## 4. Labels, scope and falsifiers
* **Labels.** PROVED rel. the cited notes (§§1, 3, 6 lower bound, 7 lower bound) is appropriate. §§4–5, (9), (11) and
  (13) are PROVED rel. FREEFORM (14), ineffective, which §0 states. CERTIFIED for §2 is now independently replayed.
* **Scope.** One prime throughout. These are constrained minima, not the global odd minimum, except for the explicit
  `λ` lower bound at the global minimum (correct).
* **F-screens.** F1–F4 in the table are adequate. For F3 (composites), the honest statement is that the controls
  exclude via mod 3 (F3 fix).
* **No ES claim.** I see no step that could be read as ES for any family. §7 correctly ends with "Neither a uniform
  contradiction nor a paying row is proved here."

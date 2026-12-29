# Hostile cross-model review: z128 ORBIT (Opus 5.5)

Target: `notes/z128/ORBIT.md` at `45117117d` (sole file in `752b47eba..45117117d`; no scripts or data in the lane diff).
Author lab: Astra (GPT). Reviewer: Claude Opus 5.5, side agent z128-rorbit. Scope reviewed: the entire note (§0, §1, §2),
by hand line by line, plus independent bounded integer replays (below). No edits to the note.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL (structural) is right; STATUS delta none is right. No CLAIMED proof, no
major flaw found. All checkable numerical consequences of (1)–(4), the orbit theorem and the count (3) held in every
case tested (0 failures). The fixes are about exposition of the E-portal extension, a name clash, and scope wording.

## 1. What the note claims (restated so the checks can be pinned)

* **§1.** For directed legs from O ending at O (`HF=GH`) **or** at E (`HF=GH′`), TILT's rectangle `E(i,j)` has corner 1,
  positive unit labels, and reversal symmetry. A label list `d₀…d_L` (units, alternating parity, endpoints 1) comes
  from a shuffle of a leg iff at every internal depth one of S: `2b|a+c`, M: `b|p+ac` (and `2b|p+ac` if b is even)
  holds. The endpoint is E iff the number of M's at odd depths is odd, (2). A depth is free iff `x≡y mod 2b`.
* **§2.** Orbit theorem: two directed legs lie in one W₂ orbit iff they have the same antidiagonal-minimum profile.
  The orbit has exactly `2^(1+f−t)` ordered word pairs (3), all with the same letter length. There are both portal
  types, half each, iff some free depth is odd. Fold positions are exactly the cells with `x≡y mod 2d`, which are
  unique antidiagonal minima with `u²<p`. At aligned runs the fixed-chart condition is `x−2Id=y−2Jd`, (4). Every
  separating fold of ORDER's reduction is such a cell and just renames the tapes after that depth.

## 2. Hand audit (line by line)

**§1 recursion and local test.** Checked by hand. After an F step the state is `(td−x, d, ty−z, y)`, so `x=a`. For
step G, `xy−dz=p` gives `ay≡p (mod b)`. `gcd(a,b)|p` and `p∤b` give `gcd(a,b)=1`. Parities are as follows: at odd
depth d is even, x,y are odd and z is even; at even depth d is odd, x,y are even and z is odd. So `ay≡p (mod 2b)` when
b is even, and the residue class is automatic when b is odd. Hence S ⇔ `c≡−x (2b)` and M ⇔ `c≡−y (2b)` exactly as
stated. The digit `(c+neighbor)/b` is positive because the neighbor is ≥0. The neighbor is 0 only on the axes, where
the digit is `c/b`. The "exchange x,y for G" convention reproduces TILT (2)'s g rule. The freeness test
`x≡y ⇔ a²≡p (mod b, or 2b)` is correct.

**(2).** If every step were F, G would have 0 steps (O). A tape change at depth s renames the remaining `L−s` steps.
`L−s` is odd iff s is odd (L is even), so the parity of the G count flips exactly at odd-depth M's. This is
independent of the initial name. Correct.

**E extension of TILT §1 (corner, positivity, units, reversal).** This is the genuinely new input. The argument is
correct but compressed to one line each:
* "Positivity follows by the same decreasing continuant ratios."
* "one may first complete the E leg to an O return via its color translate."

The second means: concatenate the leg with its `U=W₄` image, as in ORDER §4's price paragraph, to get an actual O
return, then apply SWITCH no-wrap at its internal complete-run prefixes. That works, but it should be said. See fix
F1. All of these points held numerically for E legs (§3).

**Converse / closure.** For odd/odd arrival at `d=1`, appending `x,y` gives `HF=GH′` exactly. In every test the exact
sign came out right, with no ± needed. That both tapes are used (x,y>0) is inherited from TILT §1 ("a nonempty axis
continuant exceeds 1"); the note does not restate it. Fine.

**"L=4ν".** The note restricts to `L=4ν`, which is correct for both portal types (EISEN §6; MINWIND §1 for cross legs,
`2i+2j−2≡0 (4)`). The "exactly" characterization is stated only for `L≡0 (4)`. Lists of length `≡2 (4)` satisfying (1)
cannot reach 1, since they would be legs. By hand at L=2: S needs b=1 and M needs `b|(p+1)/2` with b even, which is
impossible since `(p+1)/2` is odd. None were found at L=6,10 either (§3). Optional remark (F7).

**§2 minimal shuffles, ties, local flip criterion.** The note imports MIN §1 and DIAMOND §1 and asserts that they extend
to E "by the same rectangle algebra and end conditions". DIAMOND §1's Monge argument uses "the two opposite boundaries
are positive continuants in opposite directions"; for E that is TILT-reversal with A↔B exchange. Correct, but the
reason should be cited (F1). Verified numerically, including the equivalence *local flip criterion ⇔ pointwise
minimizing* on **all** shuffles (§3, check e).

**Fold depths: uniqueness and `u²<p`.** Checked by hand.
* Both next labels are `≡−X (mod 2d)` and positive, so they are ≥`2d−X=d+u`.
* A rise ≥√p persists on a min-sum shuffle of the sub-rectangle. Straight steps give `c≥2b−a`; mixed steps give
  `c≥(b²−p)/a≥b+δ`. This contradicts the terminal 1.
* For the competitor `d′`: `dd′=p+UV` with `U≥d+u` and `V≥X=d−u` (V>0, `V≡X`), so `UV>d²−p` and `d′>d`.
* `X=0` forces `d|p`, hence `d=1`. Correct.
* Small wording issue: "X is nonzero since d∤p" in the `−u≥√p` branch is not needed there; the branch already has
  `X>d`.

**(4).** The derivation is via `[y,z;d,x]` and the letters subtracting `2Jd, 2Id`. Checked numerically in both
directions on 29,968 fixed-chart cuts (§3); I did not redo the chart rotation by hand. `I,J` lie within the runs by the
"next label ≥0" argument. Checked by hand and numerically.

**Sentinel argument ("every separating fold is of this form").** Checked by hand. With left letters `l₁,l₂` and right
letters `r₁,r₂`, white exchange changes the seam switch count from `[l₁≠r₁]+[l₂≠r₂]` to `[l₁≠r₂]+[l₂≠r₁]`. If
`l₂=¬l₁` and `r₂=¬r₁`, the change is ±2. That is impossible, because both outputs are legs (ORDER §§4–5) with switch
totals `≡0 (4)`. So one side is aligned. Black is the same after renaming. Correct.

There is a logical dependency to note. The step "output is a leg, so its switch total is ≡0 mod 4" uses ORDER's
theorem that a separating fold yields a directed leg. That is an accepted input, so no circularity. Numerically every
fixed-chart cut had an aligned representation: 0 non-aligned out of 29,968.

**Orbit theorem and (3), logic.**
* Invariance: profile is unchanged under crossing folds and τ, and ORDER §5 reduces every directed member to C up to τ.
* Transitivity: toggling a free depth is a fold, by (4) at a free cell.
* Count: there are `2^(1+f)` admissible name sequences on the profile. Each is a minimizing shuffle of its own pair,
  and each pair has exactly `2^t` minimizing shuffles (MIN §1).

This is sound. The count also needs F≠G, which the note does not mention. It follows from MIN §1: if F=G the rectangle
is symmetric, and every odd antidiagonal would then have a tie off the diagonal. That contradicts isolated ties.
Optional remark (F6). No F=G leg occurred numerically, and no Pell matrix `[α,β;pβ,α]` decoded to a positive A-to-A
word for all 37 primes `p≡1 (4)` below 400, Pell powers 1–6.

**"ORDER's one-fold existence test may be used on any input … at every cost".** True, and confirmed numerically on all
1,748 enumerated legs (§3, check d):
* a leg has a black fixed-chart letter cut ⇔ its profile has a black free depth ⇔ its orbit contains the other
  portal type.

But the sentence comes *before* the fold-depth argument that proves it, and it never names the chain of implications:
black fixed cut ⇒ aligned ⇒ (4) ⇒ `x≡y (2d)` at an odd-depth cell ⇒ unique minimum ⇒ black free depth on the
profile, and back. This generalizes ORDER §5's cost-one "sharpening", which should be cited and is consistent with this
result (F4).

## 3. Independent replays (bounded; one process, `ulimit -v` ≤3 GB, `timeout` ≤88 s each)

Engine: my own Python. It shares no code with the lane, which shipped no script.
* Decoding of words is by free-group reduction in `⟨[1,2;0,1],[1,0;2,1]⟩`, with `A=b`, `B=a⁻¹`, and exact SL₂ checks.
* The rectangle comes from continuants via TILT (1). It is not computed with the recursion under test.
* ORDER's mirrors (4) and folds use `X′=[a₀,l;−pl,m]HXH⁻¹`. The reduction folds at any strict separator until none
  remains. The canonical key is C up to τ.

Scratch dir `/tmp/orbitrev.lsgzxy` (ephemeral, not committed).

**a. Completeness by brute force on matrices.** I enumerated every F word up to total letter length Λ, set G = H F H⁻¹
or H F H′⁻¹, and decoded it. Coverage: p=5,13,17,29 at Λ=20 and p=37 at Λ=19, giving 18,522 legs.
* Every leg had `L≡0 (4)`, for both O and E.
* Every leg with L≤8 (574 of them) also appears among the label-DFS legs of (b). 0 missing.

**b. Label DFS (necessity/sufficiency, profile = orbit, (2), (3)).** I enumerated all shuffles satisfying (1) and the
local flip criterion, with labels ≤ the TILT (10) bound and steps <√p. Coverage: p∈{5,13,17,29,37} at L=4,8; every
prime `≡1 (4)` in 41…397 at L=4; and p=5 at L=12. That is 387 profile classes and 2,382 ordered pairs. For every
class:
* the reconstructed words satisfy the **exact** matrix equation for the type predicted by (2);
* corner 1, positive unit rectangle, and `n+m=L` hold (O and E);
* the rectangle profile equals the DFS label list;
* the member count is exactly `2^(1+f−t)`, and each pair is realized by exactly `2^t` shuffles;
* the portal split is half O / half E iff there is a black free depth, otherwise a single type;
* all members have the same total letter length;
* ORDER reduction sends all members of a class to one C up to τ, and distinct classes to distinct C
  (orbit = profile);
* every single ORDER fold (≥1,293 white+black tallied, on members with `cd≤10⁶`) preserves the profile.

0 failures. Each reduction fold strictly dropped `bc/p` and stayed directed.

**c. Sufficiency on non-minimizing paths.** All 5,141 admissible lists satisfying (1) with labels ≤ CAP reconstruct to
exact legs. These are not required to be minimizing and have no step bound. Coverage: p∈{5,…,37}, L=4,8,10.
* No list of length 2, 6 or 10 reaches 1.
* Dropping the unit filter adds no paths.

**d. Letter cuts, (4) and the any-input (6) test.** I scanned all letter cuts on 1,748 legs (p=5,13,17,29,37,41,
Λ≤14–16).
* There are 15,664 white and 14,304 black fixed-chart cuts. 2,584 cuts are fixed for both colors, at run boundaries
  (`M=[a,b;−b,a]`, `a²+b²=p`).
* Every one of them has an aligned run representation satisfying (4). The converse holds at every aligned (I,J):
  0 failures.
* All 14,904 cells with `x≡y (2d)` are unique antidiagonal minima with `u²<p`, and the `I,J` from (4) lie inside
  their runs.
* "Black fixed cut exists" ⇔ "profile has a black free depth", on all 1,748 legs. 14 legs at 29, 37, 41 have neither.

**e. Local flip criterion ⇔ minimizing.** I checked all 52,524 shuffles of every leg at p≤37, L≤8: 1,400 satisfy the
criterion, and exactly those equal the profile.

**Not checked:**
* no full W₂ orbit enumeration beyond ORDER's crossing-fold reduction (orbit membership = same reduced C up to τ, as
  ORDER §5 proves);
* no L≥12 except at p=5, and no L=8 at p≥41;
* the single-fold test is skipped on members with `cd>10⁶`;
* no independent audit of the chart-rotation derivation of (4) beyond its numerical replay;
* no audit of ORDER, EISEN, SWITCH or MINWIND themselves;
* no prime with unrestricted odd minimum >1 (none known);
* no priority check.

## 4. Upstream observation (not an ORBIT defect)

ORDER (4), as written, admits `l=0, m=1` (T's own mirror) whenever `v<1/√p`. At p=5 the cost-one cross leg
`F=(2,2), G=(1,1,1,1)` has `X=[4,1;15,4]` with `u=1/4`, `v=4/15<1/√5`. It therefore registers a white "hit". The
"fold" is just τ (`[4,3;5,4]`, i.e. `(1,1,1,1),(2,2)`), with no price drop. This contradicts "any white hit gives a
strictly smaller J". ORDER's text says "the case l=0 gives T itself", but (4) should state `l≠0` (`l>0`). My engine
excludes `l=0`. Suggest an erratum to ORDER (4). ORBIT does not use (4) directly.

## 5. Required fixes (by location)

* **F1 (§1 ¶2–3, §2 ¶1). Spell out the E extension.** It is the only new input beyond the cited lemmas, which are
  scoped A-to-A. Give 3–6 lines covering:
  * the positivity ratio argument with B-ending axes;
  * the unit argument via the concrete O return (leg followed by its U image), with SWITCH no-wrap at its prefixes;
  * the reversal with A↔B exchange as the reason MIN §1, DIAMOND §§1–2 and TILT §4 carry over.

  Alternatively, label that extension as relying on this sketch.
* **F2 (file name). Rename the file.** `notes/z128/ORBIT.md` clashes with the existing `notes/z123/ORBIT.md`, which TILT
  §2 cites as "ORBIT". Rename it (e.g. `notes/z128/PROFILE.md`) before any master-file pointer, or always path-qualify.
* **F3 (§0 Result, Scope).**
  * "A single bit on the odd positions decides whether a shortening works at O" is vague. Say instead that (2), the
    parity of tape changes at odd depths, decides whether a label path closes at O or at E.
  * Scope's "unrestricted odd minimum for assertions explicitly about that minimum" is vestigial: no assertion in the
    note concerns that minimum. Delete it, or say so.
  * Add "at every positive cost ν".
* **F4 (§2 ¶2, "In particular ORDER's one-fold existence test…").**
  * Move this sentence after the fold-depth/(4) paragraphs, or forward-reference them.
  * State it precisely: for any directed leg, at any ν, the W₂ orbit contains an O return iff the leg is one or has a
    black fixed-chart letter cut (6).
  * Name the implication chain.
  * Cite ORDER §5's cost-one sharpening as the special case.
* **F5 (Review line).** Update it with this review (pin, coverage, "no full W₂ enumeration").

**Optional:**
* **F6.** One line noting that (3) presumes F≠G, which follows from MIN §1 because ties are isolated.
* **F7.** Remark that lists of length `≡2 (4)` satisfying (1) cannot end at 1 (switch counts; by hand at L=2).
* **F8.** Delete the superfluous "X is nonzero since d∤p".

## 6. Falsifier/screen table

The F1–F4 entries are accurate and appropriately scoped:
* the odd character is not supplied by local identities;
* there is no 8-claim;
* the prime-input dependence is stated, with 4545 correctly cited to MIN §4;
* 409 (★ miss) and 3361 (`II₁` miss) are correct per FRONTIER and MIN.

The note makes no ES-level claim. The label PROVED (rel. the listed inputs) is acceptable after F1.

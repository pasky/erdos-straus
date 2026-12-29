# REVIEW — `notes/z128/CORNERS.md` at `5ddf090d1` (cross-lab hostile, Opus 5.5)

Target: `git show 5ddf090d1:notes/z128/CORNERS.md`, the only file in `752b47eba..5ddf090d1`. No scripts or data were
committed with it. Author: Astra. Reviewer: Opus 5.5. Upstream inputs read at `5ddf090d1`: MIDDLE §§1–5, TILT §§1–3,
DIAMOND §§1–4. Re-audited here: none of them.

**Verdict: ACCEPT-WITH-FIXES.** §§1–3 are correct as stated, relative to the cited inputs. I checked every algebraic step
by hand, independently replayed all eight table rows and the 56-pair coverage, and built **1,031 complete nonflat
winding-three returns** at actual primes, each verified by the two-tape matrix identity itself rather than by the note's
own formulas. Nothing here is a CLAIMED proof, and I found no major flaw. The fixes concern form, plus one unstated and
strictly stronger consequence (R1). **Triage NULL agreed. STATUS delta none agreed.**

## 1. What was checked, and how

All scratch work was done in a `mktemp -d` directory with `uv run --offline --no-project python`, in a single process,
each run under 100 s and well under 1 GB. Exact integers only.

**Convention anchor.** Undoubled power lists F,G, read as `F=A^{f1}B^{f2}A^{f3}⋯`, satisfy `diag(p,1)F = J G J diag(p,1)`.
I validated this first on two known returns: MIDDLE §5 at `257604601` and DIAMOND §5 at `62253361`. Every built word below
was then checked with **this identity**, and also with TILT (1): every entry positive and prime to p, `E(n,m)=1`.

### §1 (the transfer, four steps) — by hand, all correct
* **(1)⇔(2).** Forward: `nd=(an+mn)/k=ab+1` uses `mn=ac+k`, and `(4ab−1)k=4a(c+n)−k=p+4an`. Converse:
  `c=bk−n=(bp+n)/(4ab−1)`, `4ac−p=k`, and `mn=(ab+1)k−an=ac+k`. Note that `k≡3 mod 4` is automatic in (2). `n` is a unit
  mod k, because a common prime of n and k divides `4mn−5k=p`.
* **Four steps** from `(1,0,0,−p)`: `E(1,1)=4ac−p=k`, `E(2,1)=2(c(4ab−1)−bp)=2(bk−c)=2n`, `E(1,2)=2(dk−a)=2m`. The square
  relation `E(2,1)E(1,2)=p+E(1,1)E(2,2)` gives `E(2,2)=(4mn−p)/k=5`. All nine entries are positive.
* **Residues.** `p≡1 mod 5` because a factor 5 of `36p+1` is excluded by MIDDLE §4. Hence `mn≡4`, and `n≡3` forces
  `m≡3 mod 5`, so both neighbours are `6 mod 10`. The all-ones axis has `(4p,4)≡(4,4) mod 10`, as claimed.
* **D₄.** The g digit `(4+2n)/5` is even because `2n≡6 mod 10`. The new state is `(4, ·, 5, 2m)`. `5x′−4·2m=p` gives
  `x′≡5 mod 8`.

### §2 (the bridge) — by hand and numerically
* **Free digits.** The straight recurrence gives `σ=t₁ud−Ud−ux`, which is line 1 of (4).
* **Backward reading.** I first derived the backward expression with the wrong continuant and corrected it. Reading back
  along f, the coefficient of e is `K(F without last)`, so `τ=ux*−U′e` as written. The coefficient of x* is `K(F)`.
  Line 2 of (4) therefore matches TILT (3).
* **Corner identity.** `(στ−puv)/d=e` follows from the DIAMOND §3 gap minor, with gap continuant `K(F)`. In the
  constructions below the computed corner never differed from e.
* **Parities.** The requirement of even total counts is exactly TILT (3)'s matching of parities.
* **Table data.** For all eight rows I recomputed u, v and the step counts: `(n,m)` = `(6,6),(4,8),(4,8),(4,8),(6,6),(2,10),(8,4),(8,4)`.
  In every row `uv=36de`, `ij=de`, a break in F, and 12 steps.
* **Residue classes.** I solved the four congruences of each row by brute force over the full moduli. Each solution set
  is **exactly** the stated class `(q,Q) mod M`; no extra classes are dropped and no wrong ones added. The worked `D₅`
  data `(90,17,53)`, `(2,1,1)`, `Q≡163`, `q≡19 mod 180` also check.

**Coverage.** All 112 values t mod 4320 with `t mod 432∈S`, `5∤t` give exactly 56 unordered pairs. In all of them
**both** members lie in S. The deletion counts are reproduced exactly: donors first gives `20,8,20,4,1,1,1,1`; table order
gives `20,4,3,2,4,1,17,5`. Nothing survives.

**Constructions at actual p (not p=1).**
* Rows 1–6: every prime `p≡1 mod 120` below `4·10⁵` (1,041 primes), with **every** ordered divisor pair `qQ=36p+1`, so
  composite factors and both orientations are included. The construction succeeds **iff** `(q,Q) mod M` is the row
  class: 0 mismatches. That gives 123 successes, all verified.
* Donor rows: 799 primes below `3·10⁵`, with up to four splits (1) at `k<80` per prime. There were 908 predicted
  attempts and 908 successes. No success occurred outside the predicted class.
* End-to-end screening: six primes up to `3118081` that pass every earlier screen, each built through `D₅` and verified.
  One example is `p=282241`, `(q,Q)=(2179,4663)`, `k=3`, with
  `F=(26,3,1,1,2,1,626,8,70561)` and `G=(2724,1,238,24543,1)`.
* Every built word: positive even digits, `n,m` even, `n+m=12`, all E positive and prime to p, an internal break, and the
  matrix identity holds.

### §3 — by hand and numerically
* **k=7.** `3|p+35`, and `3≡3 mod 5`. `X=(p+7)/4≡2p mod 7` gives `X≡4` at `p≡2`, and `X/2≡4` at `p≡4`. `p≡9 mod 16`
  gives `4|X`. At `p≡17 mod 32`, `8|(p+15)/4`, and `c+n=9≡0 mod 3`. Together these force `p≡1 mod 32,3,5,7`, i.e.
  `p≡1 mod 3360`.
* **Numerical check.** All 3,031 Mordell primes below `3·10⁶` with `p≢1 mod 3360` receive the stated split: 0 failures.
* **Prime factors of `(p+7)/8`.** For `p≡1 mod 3360` this number is odd. The Type II identity
  `1/X+A/(ptX)+B/(ptX)=4/p` holds with the three listed divisor pairs; I checked it exactly at 497 primes. The c branch
  was checked at 525 primes.
* **Upstream link.** The Type II exclusion under (6) is MIDDLE §3's concatenation remark, so it is correctly relative.

## 2. Findings and required fixes (by location)

**R1 (substance; §0 Result and §2 end). An unstated and strictly stronger consequence.** Rows 1–6 do not use (1) at all.
Their prefixes are formal g-only lists. So under (6), with p≡1 mod 120, they already exclude **34 of the 56** pair
classes mod 4320 **unconditionally**. The deletion counts are `20,4,3,2,4,1`, and I confirmed them by constructions at
actual p.
* The 22 surviving pair classes project to only 7 unordered pair types mod 432: `(7,67)`, `(19,343)`, `(55,307)`,
  `(127,235)`, `(163,199)`, `(211,295)`, `(379,415)`.
* The full list is (unordered, mod 4320): `(7,3091),(19,2503),(199,2323),(211,2887),(343,2179),(379,2143),(559,1963),(739,1783),(883,1639),(1063,1459),(1099,1423),(1159,2803),(1243,1279),(1363,2599),(2539,4303),(2719,4123),(2899,3943),(3079,3763),(3223,3619),(3259,3583),(3403,3439),(3667,3751)`.
* The donor rows are needed only for these 22 classes.
* Fix: state this in §0 and at the end of §2, as a statement independent of (1). Otherwise the reader assumes every
  exclusion depends on (1).

**R2 (form; §§1–2). Symbol collisions.**
* The split uses `c,n,m` and the four-step powers are `(a,b),(c,d)`. §2 then reuses d for the left label, and §3 reuses
  X for `(p+7)/4`.
* Upstream, MIDDLE and TILT use n,m for switch counts and q for the central factor.
* §1 never says which donor neighbour is f and which is g. In fact `x=E(1,2)=2m` (f) and `y=E(2,1)=2n` (g); D₄ uses the
  latter.
* Fix: rename the split variables, for example `(γ,ν,μ)` and powers `(a₁,a₂;b₁,b₂)`, and state the f/g assignment.

**R3 (form; §0).** Define "Mordell prime", i.e. the six classes mod 840, in §0. Quantify k in §0: positive, `k≡3 mod 4`,
prime to p.

**R4 (reproducibility; §2 coverage, Label).** The 8-row/56-pair check is a finite computation, but no script is committed.
AGENTS §2 and §6 put scripts in `scripts/`.
* Either commit a replay script, or keep "elementary" in the Label and point to this review's replay.
* The p=1 substitution is valid, since `2d,2e|120` holds in every row; I checked this directly against actual-p
  constructions. It should still say that `x=pK′` enters only modulo `2d`.

**R5 (optional, Gap paragraph). Two falsifier facts worth recording.**
* **No finite congruence menu suffices.** In (2) the set of p admitting (1) is the union of the classes
  `p≡−4an mod (4ab−1)` over triples with `n|ab+1`, `n≡3 mod 5`. The class of 1 is **never** hit. It would need
  `4ab−1 | 4a(n+b)`, hence `4ab−1 | n+b`. But `n+b≤ab+b+1<4ab−1` unless `a=b=1`, and then `n|2` is impossible. So
  proving (1) for every p needs prime- or divisor-specific input, not a covering.
* **Squares do not block (1).** All 532 odd squares `≡1 mod 120` below `4000²` have a split with `k<400`. The F1 screen
  is therefore carried entirely by the `36p+1=qQ` input, as the note's table says, not by (1).
* **EVIDENCE.** All 21,103 primes `p≡1 mod 3360` below `3·10⁸` fail (6) at three, relative to MIDDLE and CORNERS. The
  cascade of screens is:

  | stage | primes left |
  |---|---|
  | all prime factors of `(p+7)/8` are `1 mod 7` | 6,909 |
  | `36p+1=qQ`, both primes `7 mod 12` | 677 |
  | both in S | 297 |
  | survive rows 1–6 | 172 |
  | survive the donor rows | 0 |

  Every one of the 172 has a split (1) with `k≤27`. This is not a proof of the Gap.

**R6 (Label/Review).** Cite DIAMOND §3 in the Label, or drop the "or use" clause. Replace "Review: none" with this review.

## 3. Scope and consequences

**Scope.** The scope statement is accurate. The result:
* lives inside MIDDLE's hypothetical (6) branch at **exact** winding three;
* is relative to MIDDLE §§3–5, TILT §1 and EISEN realization;
* covers one prescribed prime, with no averaging;
* gives competitors that need not pay either Type.

The "in particular" route via a narrow cut and `√p≥300` matches MIDDLE's corollary at `r=3`.

**Consequences are narrow.**
* Nothing forces (6), nothing forces a narrow cut, and nothing forces the global odd minimum to be three.
* Odd `r≥5` is untouched.
* Even a full proof that (1) always exists would only empty the (6) branch at three. That still gives no ES conclusion.

NULL is the right triage. No master-file edit is needed.

**Screens.**
* F1: correct. Reduction mod q of `36s²+1` gives `q≡1 mod 4`, which contradicts `7 mod 12`.
* F2: 241 is not among the six classes, and 131 is not `1 mod 4`.
* F3 and F4: fine.

**Priority.** Internal machinery only. The k=7 Type II identity in §3 is classical, and the note does not claim it. No
external priority search was done.

## 4. Not checked

* The upstream proofs: MIDDLE's comparison and width lemma, TILT's ratio and closure arguments, EISEN §10 realization,
  SWITCH no-wrap. I relied on their prior reviews.
* That (6) or a narrow cut ever occurs.
* Odd `r≥5`.
* Any asymptotic statement.
* External priority.
* The BANK §8 comparison sentence in the Gap.
* That the constructed words are realized as cells. I verified only the algebraic two-tape identity and the TILT
  positivity and closure.

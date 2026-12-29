# REVIEW_MIDDLE_OPUSC — independent hostile review of `notes/z127/MIDDLE.md` at `8622303bd`

Reviewer: Opus 5.5 (Claude), side agent z127-rmiddlec. Author: Astra (GPT). Scope of review: the 34-line delta
`596b23d00..8622303bd` (§0 Result clause, §5 "Move off both corners", the `3D` exclusions and families, (10), the
refit example at `p=257604601`, the rewritten Gap). Earlier text (§§1–4) is used as an input and was only spot-checked.

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL** agreed; STATUS delta none agreed. No CLAIMED proof, no major flaw.
Every new finite deduction replays exactly; the only required fix is a self-contradictory sentence in the Gap.

## 1. What was replayed (exact integer arithmetic, uv Python, `ulimit -v 1e6`, each <90 s, scratch `mktemp -d`)

1. **(9) construction, general r, by hand.** `K(1^{b−1},k)=2kb−(b−1)=D` needs `D≡τ mod 4r`; `K(l,W)=2l·b³−H`;
   `X′=((b−1)D+1)/b`, `Y′=b³`, `X′Y′≡b²`, so `pX′Y′≡pb²≡−1 mod D` for **any** divisor `D|N` (not only corners).
   Also `K(1^{b−2},1+r(2r+1))=b³` for all r (`(2r²+r+1)(2r−1)=4r³+r−1`). Correct.
2. **"Move off both corners", general r, by hand.** `K(r,j,1^{r−1})=r(4rj−2r+1)`, so `j=(D+2r−1)/(4r)` is integral
   exactly by `D≡τ`. `K(1^{r−1},k,W)=(2rk−r+1)b³−rH` (via `K(1^h,Z)=(h+1)K(Z)−hK(Z′)`), giving the stated k and the
   shifted class. `X′=(D+1)/2`, `Y′=(r−1)D+b³/r`; `X′Y′≡(1/2)·8r²=b² mod D`; `X′≡1, Y′≡−1 mod r` from `D≡1 mod r`;
   hence `pX′Y′≡−1 mod rD` iff `p≡1 mod r` (CRT, `gcd(D,r)=1`). Allocation `r+1,3r−1` is even (r odd) and gives
   `R²≤(3r²+2r−1)/4≤r²−1` exactly for `r≥3`, so §3's unequal-width discount applies. Correct.
3. **Tables at r=3 (mod 432).** All six W have `K(W)=216`; D column `259,283,319,367,403,427` and opposite column
   (`37·D⁻¹`, valid since `N≡37 mod 432` for `p≡1 mod 12`) `247,223,187,139,103,79` reproduce. `3D` shift `D−144`
   gives `115,139,175,223,259,283`; new ones `115,175` with opposites `391,331`. Correct.
4. **Three affine families**, checked for `i=0..299`: full continuants `3D`; first-deleted `2D+2,2D+18` (rows 1–2) and
   `(D+9)/2,2D+8` (row 3); product `≡36 mod D` and `≡2 mod 3`; list lengths 4 and 8. Classes mod 432:
   `{31,139,247,355}`, `{43,151,259,367}`, `{271}`; opposites `{43,151,259,367}`, `{31,139,247,355}`, `{91}`. New:
   `31,43,151,355,271,91`, as stated.
5. **Count and (10).** Union = 22 of the 36 classes `7 mod 12`; survivors
   `7,19,55,67,127,163,199,211,235,295,307,343,379,415`. For `p≡1 mod 24`: `L≡22 mod 24` iff `3|a`, else 14 (unique even
   solution mod 24, checked for every odd a mod 72); with corners `1+18L∓6a` both outside the excluded set iff
   `a ≡ ±3,±7,±9,±15,±27,±31,±33 mod 72`. (10) exactly.
6. **End-to-end realization** (the real failure point: does EISEN §9's completion give a *positive return*?). For the
   first 400 primes `p≡1 mod 24` above `10⁶` and every divisor `D≥500`, `D≡7 mod 12` of `36p+1` hitting a class, I
   built the (9), `3D` and family lists, completed them by `(pY′+B)/(2M)`, `(pX′+C)/(2M)` (second list reversed), and
   checked `D·F=(J G J)·D` with TILT's A,B, positivity of the whole rectangle (1), `E(n,m)=1`, even switch counts
   summing to 12: **178/178** pass (46 (9), 43 `3D`, 89 family). Integrality of the appended powers also holds in
   general (M odd, `Y′,B` even, `B≡X′⁻¹`).
7. **Refit example.** `p=257604601` prime, `≡121 mod 840`, `≡1 mod 24`; `9L²+L−a²=p`; `a²=3249<5350`; `57≡−15 mod 72`;
   `36p+1=95959·96643`, both prime, classes `55,307` (survivors, consistent with (10)); corners `1+6Y,1+6X` match; (8)
   gives 48094, equal to both flat layer minima `h₅=h₇`; (6) threshold ≈ 47081.2 < 48094. Lists `(1,40,1,459)`,
   `(1,1,2,1,81,1,7,2)` have continuant `M=289929`, first-deleted `145882,204662`, product `=36+308936·96643`,
   `pX′Y′≡−1 mod M`. The stated F,G satisfy the two-tape equation (with G as printed, not reversed), rectangle positive,
   terminal 1, `n,m=4,8`, `E(3,2)=3560`, `E(4,3)=2744`, half-sum 3152; layer minima
   `1,2,159,316,969,3560,5471,2744,17,10,3,2,1`. All exact.

## 2. Substance and debate

* **Logic of the exclusion.** Under (6) at r=3, §4 makes both corners prime, so N has a single τ-split with `Y>0`;
  any *other* positive exact-3 return is either nonflat (break or unequal widths) and beats P via (5), or flat with
  other corners, which is impossible. So each verified construction is a valid contradiction, not just a candidate.
  The construction needs only `D|N` and the class, not that D is a corner or prime. The argument is sound.
* **Hypotheses actually used.** The 22-class exclusion needs only `p≡1 mod 12` (`N≡37 mod 432` for the opposite
  column, `p≡1 mod 3` for `3D` and the families). Only the translation to a in (10) uses `p≡1 mod 24`. The note
  states the weaker result, which is fine; broadening it is optional (O1).
* **What the refit example shows.** It is a hit of the Gap's own search (`M=3Q`, widths 4,8) at a prime where the flat
  pair passes the narrow cut, (6)-size and (10). So (10) is a finite-modulus shadow of that search, not a stable
  obstruction: at a prescribed prime, survivors of (10) can still be refit. The note says this honestly ("from a
  nonoptimizer"), and it tells against hoping for a purely congruential end. The note could say so explicitly (O2).
* **Label and scope.** PROVED rel. EISEN §§8–10 is correct for the new parts; the only external input is the
  positive completion, which item 6 supports numerically (EVIDENCE for the realization, not a proof). Scope: all
  of §5's new claims are conditional on (6), r=3, `T≥100r`. §0 states them after "then", which reads correctly, but
  could name (6) (O3).
* **Falsifiers.** A prime satisfying the narrow-cut hypothesis with a corner in an excluded class would refute; none
  can exist by the replayed constructions. No density or averaging is used. The F1–F4 screens are unaffected.

## 3. Required fixes

* **R1 (Gap, last paragraph).** "A single hit with `M` different from both corners or with widths other than the two
  sixes forces a strict middle-sum drop" contradicts §5's own (9) construction, which has `M=D` (a corner) and widths
  6,6 yet forces a drop through its break. It also makes the proposed `k=1` search useless. Replace it with: "any hit
  other than the flat pair's own two lists (equivalently, any hit with a break, unequal widths, or `M` not a corner)
  forces …".
* **R2 (§0 Review line).** Update it to cite this review and the other cross-model reviews when exporting.

## 4. Optional

* **O1.** Say that the 22-class avoidance holds for `p≡1 mod 12`, and that (10) is its form at `p≡1 mod 24`.
* **O2.** After the refit example, add one sentence: it is a positive instance of the Gap test, so (10) is not closed
  under the prescribed-prime search.
* **O3.** In §0, write "under (6) (in particular in the narrow-cut case)" for the r=3 restrictions.
* **O4.** "(these three primes …)": p needs trial division only to 16050; harmless.

## 5. Coverage and what was not checked

Checked: every new arithmetic identity, both by hand for general r and numerically; both tables, both `3D` lists, all
three families (`i<300`), the 22-class union, (10), and the full refit example including the two-tape matrix equation;
178 end-to-end EISEN completions at 400 primes `p≡1 mod 24` in `[1.000009·10⁶, 1.042·10⁶]`.

Not checked: §§1–4 proofs beyond spot checks of the §3 constants (`R+1/(4R)≤r−1/(5r)` at `R=√8` and `R=r−1/6`, r=3) and
of §4's "both corners prime" (taken as input); EISEN §§9–10 realization theory (only numerical); BYPASS §§10–11
comparisons; the FREEFORM application; priority. No search was made for a prime that actually has an optimizer
with a narrow cut. Scripts were in scratch only and are not committed, per the task.

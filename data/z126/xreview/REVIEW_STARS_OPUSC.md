# REVIEW_STARS_OPUSC — hostile cross-lab review of STARS R2 (§§6–8)

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Target: `notes/z126/STARS.md` and
`scripts/z126_stars_lifts.py` at `f51d0a3414` (diff `a3c39ad9f..f51d0a3414`: R2 §§6–8 plus the §0, screen and R1-gap edits).
R1 §§1–5 were reviewed earlier (`REVIEW_STARS_OPUS.md`, `REVIEW_STARS_OPUSB.md`) and are not re-audited here.

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof and no major flaw. Every main deduction in §§6–7 checks out
line by line by hand, and every §8 number replays with independent code. The fixes below are about scope and wording,
the missing attribution to TILT §1, and one sufficient criterion, (13), which has no exhibited instance.
Proposed triage for R2: **NULL (structural lemma) + METHOD-CX examples**. STATUS delta: none (agree).

## 1. What was checked, and how

The hand checks are line by line.
* **(10)/(11) completeness, shape 3+2.**
  * `E11=4us−p=e`.
  * `E12=2(ey−u)=2d` (expand TILT (1)).
  * `E21·E12−E11·E22=p` gives `4ad=p+eR`.
  * The tip step `E32=2W·R−2d=2` forces `WR−d=1`.
  * Converse integrality: `4ad≡4us mod e` and `gcd(e,M)=1` give `a≡−s`, so `v=(s+a)/e≥1` and `y=(u+d)/e≥1`.
  * `R=1` gives `X=M` and `d+u≡0`, hence II at e.
* **Shape 1+4.** `E14≥2E13−E12≥3E12−2E11=6d−2e`. This is ≥6 at e=3 (d≥2) and ≥4 at e=7 (d≥3).
* **Residue lists.** u≡1 mod 3 at a failed row 3. At a failed row 7, u is 1–4 mod 7: u≡6 pays II; u≡5 pays I, since
  `s+p≡s(1+4u)≡21s`. The lower bounds on a and d follow.
* **Finiteness.** `p=4a(RW−1)−eR` gives `R≤(p+8)/5` (e=3) and `R≤(p+12)/5` (e=7).
* **Global exchange.**
  * *Residue lemma.* Every label at depth ≡0 mod 4 is ≡1 mod 4, and every label at depth ≡2 mod 4 is ≡3 mod 4. This
    holds for arbitrary even digits:
    * even/even: `K_iK_j` with `i≡j mod 4`, and the correction is a product of two even continuants;
    * odd/odd: −p times `K_{i−1}K_{j−1}` with `i−1≢j−1 mod 4`.

    So every label 2 at depth 4k+1 with i odd has neighbors ≡(1,1) mod 4. This is exactly the state of the one-step arm
    `(1),()`, which is `(2;1,p)`, and of (11), which is `(2;R,L)` with `L≡−e≡1`.
  * *Join and parities.* TILT (3) applies against the complementary neighbors `≡−x,−y`. The parities match, the
    central digits are positive, and the depth count `1+(4r−4k−1)=4(r−k)` or `5+(4r−4k−1)=4(r−k+1)` is right.
  * *The case analysis.* Even k ≥2 saves k; odd k ≥3 saves k−1. Depths 3 mod 4 go by reversal. The corollary "middle
    2 ⇒ r=3" is correct.
* **"Forcing a three".** Checked for general t, not only the three tabulated values.
  * D arm, p+1 variant: `K(2l,2,2,2)=8l−3=t`, `E14=4(p+1)−4p=4`, `y=(p+1)/t+3≡5 mod 8`.
  * D arm, p+16 variant: `E14=2(p(3l−1)+2)−p(6l−2)=4`, `y=(p+16)/t≡5 mod 8`.
  * A-side extension by powers `(R+3)/4,1`: labels `2→3→4`, neighbors `3` and `p+2L≡1−2e≡3 mod 8` (p≡1 mod 8).
* **§7, the h=1 bridge.**
  * `Δ=Wa−k=(e−J)/4`, `B=WR−d=1`, `4A=p+JR`, `N=X`.
  * `e|W` and `e|k`.
  * `J≤d+1≤X+1⇒J<p`.
* **§7, the order of h.**
  * If e|R, h is a nontrivial element of the order-e kernel of `U(eR)→U(R)`. If e∤R, `ord_e(u)`.
  * Hence 3|R and m=3 at an unpaid row 3, and m∈{3,6,7} at an unpaid row 7.
* **(12).** The cyclic ratios `p b_i/b_{i+1}∈H₀` telescope to `pⁿ≠1`, so one ratio is `h^{±1}`. This gives
  `p b_i+d b_{i+1}≡0` or `pd b_i+b_{i+1}≡0`, both as divisors of X. The II variant with `c|a` is also correct.
  * The R=9 example is correct: any x≡4 mod 9 has `x³≡10 mod 27`, and any x≡7 has `x³≡19`. So the order really
    triples.
* **(13).**
  * On a miss, `S∩hS=∅`, with p cancelled when it occurs on both sides. So `|S|≤⌊m/2⌋φ(J)/m` (an independent set
    on each h-cycle).
  * Each counted step strictly grows T, since `qT=T` would make T h-invariant. This needs only `cnt≥bound`.
  * The `R=9`/U(27) specialisation and "−1 pays directly" (II via q|a, or I via q=p) are correct.

Independent replay, in `mktemp -d`, my own code: 2×2 matrices for `HF=GH`, labels from the TILT (1) continuant
formula rather than the author's state recurrence, trial-division divisors, and all-pairs payment tests. Each run took
<1 GB and one process.
* **A.** The mod-4 residue lemma on 3000 random formal prefixes.
* **C.** Completeness of (10) for shape 3+2 against a brute force over `(u,v,y)`, with `v,y≤p` and W forced by the tip.
  This used 8 primes `97…673` at `e=3,7`, with no failure filter and R=1 included. The sets agree exactly.
* **B.** Every §8 row:
  * p is prime and ≡1 mod 24;
  * rows 3 and 7 fail both types;
  * p+4 has no divisor ≡3 mod 4;
  * `4ad=p+eR` and `d≡−1 mod R`;
  * the compatible-u lists are `[1,57991]`, `[1,43,6091,261913]`, `[4,412822]`, `[1,631]`, `[1,8,316]`;
  * the full tip data (11) and positivity of the 4×3 rectangle hold;
  * the general D arm has tip `(4;t,5 mod 8)`;
  * the joined 12-switch words satisfy `HF=GH` for every u.
* **Bridge.** Both 231961 lists (u=1 and u=57991) satisfy `HF=GH`, and h=1 there.
* **Cycle exits.** Exact rational identities `4/p=1/X+1/y+1/z` at J=27 (1047649) and J=35 (3302569). II misses at
  both raised rows, and both types miss at 99 and 539 (2521). II holds at 39, 11, 11, 23.
* **Splice.** For the five constructed threes, every interior label-2 cut with i odd and depth ≡1 mod 4 was replaced
  by the one-step arm and by every (10) arm. All 65 results are `HF=GH` words of the predicted winding.
* **Lemma sweep, p≡1 mod 24, p<40000, e=3,7, all (10) entries (6406).**
  * h=1 always pays II.
  * Under failure of row e (577 entries with h≠1), the m claims hold.
  * On all 3682 misses at J, `S∩hS=∅`, `|S|≤bound` and `cnt<bound` hold.
  * (12) holds 82 times and always pays I.
  * **(13)'s threshold was never met.**
* **Author script.** `scripts/z126_stars_lifts.py` replays green at f51d0a3414 in a temp copy, with the R1 helper
  modules.

**Not checked:**
* EISEN §10 realization, SWITCH no-wrap, and the TILT §1 join theorem itself (used as stated);
* MIN's state and walk dictionary beyond the A/D correspondence;
* the R1 sections;
* completeness of (10) at primes above 673;
* shapes other than 3+2 and 1+4 by brute force (the hand proof covers them by exchange);
* priority against the literature.

There is no prime with global r>1 to test, so the global exchange is verified only as a mechanism.

## 2. Substantive critique

1. **The global exchange is TILT §1's "coincidence at depths differing by a multiple of eight" remark.** That remark
   says to substitute the shallower prefix and save an even winding. Here it is applied with two specific shallow
   prefixes: the depth-1 arm `(1),()` and the depth-5 arm (11). The mod-4 residue match is automatic for every label 2
   (§1 above), so only the depth arithmetic matters.
   * The note says "we give the exchange argument explicitly", but it cites MIN/CORE, not this TILT remark.
   * The new content is the explicit (10) classification of the depth-5 supply at failed rows 3 and 7, plus the
     cofactor tests of §7. The exchange step itself is not new.
2. **Vacuous scope at all tested primes.**
   * The exchange needs `r>1`, i.e. a prime with no Type II at any offset.
   * Every §8 prime has r=1 (checked), so the theorem is vacuous there.
   * §0's R2 sentence omits the `r>1` hypothesis.
3. **An unconditional half is stated only conditionally.** For even k the one-step arm always exists. So at r>1 every
   label 2 is barred, with no (10) entry needed, at:
   * depths ≡1 mod 8 that are ≥9;
   * depth 3;
   * the mirror depths `4r−3`, and `4r−1−8j`.

   The note's "if even one entry of (10) exists" hypothesis is needed only for odd k≥3.
4. **Narrow classification.** (10) classifies depth-5 label-2 arms whose E11 lies on a failed row 3 or 7. It is not a
   classification of MIN's depth-5 A states, which could arise with any E11.
   * The 3+2 formula holds for any e; my brute force shows it is not specific to failed rows.
   * The 1+4 exclusion is what uses e≤7 and the failure.
   * So "(10) must fail identically" at a hypothetical r>3 is correct but weaker than what the argument gives: every
     depth-5 label-2 arm must fail.
5. **(13) is a correct sufficient condition with no instance.** At R=9 it needs ≥6 prime factors of `pa` other than ±1
   mod 27, and at general J it needs about φ(R) of them. In the sweep its threshold was never met. The §0 sentence
   ("a specific residue defect …") does not overclaim, but the note should say that no instance of (13) is exhibited.
   (12), by contrast, fires regularly (82 of 6406 entries below 40000).
6. **The "least at exact winding three" sentence (§6 end) is garbled.** The correct statement: on a winding-three
   return, the middle (5,5) split's half-label sum 3 is the least possible, because sum 2 (two labels 2) would need a
   TILT (7) hit `q≡3 mod 4` dividing `N=2` or `P=p+4`. As written it reads like a claim that r=3, which is false at
   all four §8 primes.
7. **The §7 h=1 bullet.**
   * "an actual step from a three using (11), then a one" is confusing. The 5+5 lists form a cost-two return
     extending (11) and need no three.
   * h=1 already pays II at J, so at r>1 this case never occurs.
   * "Every unpaid 3 approach" means "h≠1 at a row-3 failure"; the note should say so.
8. **Labels and dependencies.**
   * "R2 §§6–8 PROVED rel. TILT §§1,3" is accurate: TILT (7) is §3, and the realization goes through TILT's
     EISEN/SWITCH inputs.
   * §8 can now say "CERTIFIED; independently replayed by Opus C".
   * The F1–F4 screen additions are accurate (p≡1 mod 24, and the type change at 27 and 35 is real).

There are no falsifier hits:
* the arguments use actual divisors of X, not generated subgroups (the (12) proof uses actual representatives);
* nothing is averaged;
* the composite 4545 is excluded by primality and the prime-level realization.

## 3. Required fixes (by location)

* **F1 — §0 Result (R2 sentence) and §6 "Global exchange".** Add "at a hypothetical prime with r>1 (no Type II
  anywhere); vacuous at every tested prime (all r=1)". Credit the mechanism to TILT §1's coincidence remark
  (depth difference a multiple of 8), applied with the arms `(1),()` and (11). Note that residue matching at label 2 is
  automatic (labels at depth 4k are ≡1 mod 4).
* **F2 — §6 "Global exchange".** State the unconditional half: the even-k replacement needs no (10) entry, which bars
  label 2 at depth 3 and at depths ≡1 mod 8 that are ≥9 (and their mirrors). The (10) hypothesis is used only for
  odd k≥3.
* **F3 — §6, the last sentences of "Forcing a three".** Replace "this is least at exact winding three" by the
  middle-split half-sum statement of §2.6. Say that it does not assert r=3. Add the two-line general D-arm check
  (`y=(p+1)/t+3`, `y=(p+16)/t`), since the script checks only t=229, 5, 13.
* **F4 — §6 "Terminal test" scope.** Say that (10) classifies depth-5 label-2 arms only with E11∈{3,7} at failed rows,
  not all depth-5 A states. Accordingly, at r>3 with such a t, *every* depth-5 label-2 arm must fail, not just (10).
* **F5 — §7, the h=1 bullet and the "unpaid" phrase.** Rewrite as in §2.7.
* **F6 — §7 (13).** Add "no instance exhibited; threshold ≈φ(R) prime factors; never met for p<40000 (Opus C sweep)".
* **F7 — §0 Review line.** Record this review in place of "R2 §§6–8: none yet", with coverage as in §1 above and the
  remaining gaps: no r>1 prime exists to test; EISEN and TILT are used as stated.

## 4. Triage

R2 does not change any ES statement and makes no claim. The R1 class METHOD-CX / BARRIER-SCOPED and "STATUS delta:
none" stand. R2 adds:
* a structural lemma (NULL): the positions of interior label 2, given via the TILT §1 coincidence;
* conditional Type I exits at the raised row J, with replayed examples (METHOD-CX/DATA).

At most a WAVES line is warranted. There is no FRONTIER §3 barrier and no STATUS row.

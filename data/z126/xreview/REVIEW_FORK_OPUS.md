# Hostile cross-model review — z126 FORK §§1–3 (Opus 5.5)

Target: `notes/z126/FORK.md` and `scripts/z126_fork.py` at `c4f2f524b` (diff `c284767f2..c4f2f524b`; there are no data files).
Reviewer: Claude Opus 5.5. The author is Astra (GPT). Scope: **§§1–3 and §0** only. §§4–5 (norm division, twins, the joint cofactor test, the 974089 example) are reviewed separately. Here I only ran the script's assertions for them, and they pass.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3. Every algebraic step I checked by hand holds. Every finite claim in §3 replays under an independent engine. The fixes concern labels, regime and scope wording, and one real overstatement in §0/§3: the "three roles" claim and the content of (3)–(4) in unnormalized mode. No CLAIMED proof. Nothing touches ES or any STATUS row.

Triage: agree with **METHOD-CX / NULL**. STATUS delta: agree with **none**.

## 1. What was checked

### 1a. By hand (line by line)
* **(2) and the parity of the continuant.** Removing disjoint adjacent pairs from an alternating list removes one digit of each group. So for even length every nonempty monomial contains digits of both groups and is ≡0 mod 4gh. For odd length every monomial contains a majority-group digit. Both tapes start with an A-power, so `a₂…` begins in group 2 and `b₂…` in group 1. The two odd-length deleted factors at `(i−1,j)` therefore have opposite majorities, as the note says.
  * The undeleted sign is `(−1)^{(s−1)/2}=+1`. The deleted sign at `(i,j−1)` is `(−1)^{(s−3)/2}=−1`. This needs `s=2r−1` with **r odd**. That is true, but the note does not say it (see Fix 6).
  * The boundary cases `i=1` (the deleted prefix of an empty list is zero) and `j=0` (`y=pK(a₂…a_i)`) are correct.
  * The proof of `g|A` via TILT (6) is valid: the extreme scale gives an integral prefix, and its odd-depth label `2A/g` must be even.
* **The erasure rule.** The depth-one state `(2A/α;1,p)` agrees with `(2A;x,y)` modulo `4A/α` iff `A/α | d_A`. The straight test is equivalent to `q | A/α+C/β` (that is, `α≡β mod q`), because q is a unit against A and C. The crossed test is `αβ≡1` mod q or mod R, and R hits on the second selector.
  * The cost `r−j(r−1)/2` is right: the depth sums are 4r−2, 2r and 2. Odd output occurs exactly for j=0, for j=2, and for j=1 when `r≡1 (4)`.
  * The consequences `A/d_A>1` or `C/d_C>1` (for j=2), and both of them at `r≡1 (4)`, are correct.
* **The crossed-only boundary.** I rechecked each step:
  * (1,1) erases on both sides.
  * In (1,2), `X≡5 (8)` makes 3 a straight hit on the first selector.
  * At `r≡1 (4)`, height 2 with `x≡5 (8)` joins a fresh `(2;1,p)` by a straight 3 at odd cost `(r+1)/2`.
  * In (1,3), `X≡5 (12)` and `Y≡5 (12)` give central factors `≡7 (12)`. Here "hard p" should be stated as `p≡1 (24)`.
  * In (2,2), compatibility forces `x≡X (8)`, so both are 5 (otherwise both erase). Then `y≡5p≡5 (8)` needs `p≡1 (8)`, which is the only place that hypothesis is used. A height-one state at this depth would give a straight 3 with sum 3.
  * All correct.
* **The Type I payment (4)–(6).** `b∈ℤ` follows from the third test, given k|P′ and the second test. `4ak(a+b)≡4a²k+1≡0 (h)`. The unit fractions sum to 4/p. `p∤kab`. The equivalence with (5) under `a²≡L (h)` is checked. (4) is necessary for the given `(h,k,a)` in the parametrization.
* **(7).** The numerator of z is `4Mh−4Jk−1≡3 (4)`, which is nonzero. If z≥1 then `hk<4Mh`, so `k<4M`. If z≤−1 then `hk<4Jk`, so `h<4J`. The max bound needs J,M≥1 and holds.
* **(8).** `(k/h)=(−1/h)=−1`. Reciprocity for the odd part gives `(k_odd/p)=(k_odd/h)`, and `h≡−p (8)` handles the factor 2. If `a²≡L (h)`, then `(p/h)=(−4a²/h)=−1`. Together with (7) at J=L this gives `ℓ≤min(h,k)` and so `ℓ<4max(L,M)`. Correct.
* **§3 structure.** The reflection `E_{6−j′,6−i′}=E_{i′,j′}` for `G=rev F` sends the cut `(i,5−i)` to `(i+1,6−i)`. So every depth-5 label has a crossed self-match `qR=p+4A²` with both factors `3 (4)`, and `A≥2` because every factor of p+4 is 1 mod 4.
  * Hence A+C=4 is forced at A=C=2, with no straight hit.
  * Since p+16 is a product of two primes, the pair is unique. Both factors are 3 mod 8, so `x,y≡5 (8)` and `d_A=1`.
  * The argument is complete given the witness words.
* **The 3361 statement "the minimum product alone cannot give (5)".** The nonresidues dividing 3377 are {11, 307}. I checked by hand that `6·307≢1 (11)` and `291·11≢−1 (307)`, so neither ordering meets (5).
* **The bound `ka≤⌊p/2⌋` in the exclusion loop** follows from `h≤a+b≤2b`, so the loop is complete.

### 1b. Independent replays (scratch `mktemp -d`, uv, `ulimit -v ≤2 GB`, each <1 s)
* **The author's script** runs green in 0.96 s and reproduces every printed value.
* **A different Type I engine (no factoring).** For every k≤p/2 and a≤p/(2k), I stepped h through the progression `h≡−p⁻¹ mod 4ak` up to `4a²k+1`, tested `h|4a²k+1` and `b≥a`, and checked each sum with `Fraction`.
  * **3361:** 13 Type I parameter sets. The root-preserving ones (`pk≡1 mod h`, equivalently `h|p+4a²`) are exactly `(9,13,79,11),(9,79,13,11)`. ✓
  * **7681:** 30 Type I parameter sets, none root-preserving. ✓ None has h∈{43,179,31,251}. ✓ The only one with h=71 is `(2,2199,31,71)`. ✓
  * **New fact:** among the 30, it is the **only** one with h and k each dividing some `p+4A²` with A≤11.
* **A different rectangle engine.** I evaluated `E_ij` directly from TILT (1) by continuants, not by recurrence (2), for all six words (five in the table and 4545). On each word:
  * `E_66=1` with the right end neighbors, and all 49 entries are positive and prime to p;
  * every depth-5 cut has its reflected copy, `qR=p+d²`, and both factors are 3 mod 4;
  * after normalization `x≡1 (4)`, so `d_A` is defined;
  * the A=2 cuts have `x≡y≡5 (8)` and `d_A=1`.
* **Factorizations and heights (sympy).**
  * The heights with a factor 3 mod 4 in `p+4A²` start 2, 3, 9, … at 3361 and 2, 5, 11, 12, … at 7681. ✓
  * `p+4` = 5·673 and 5·29·53. `p+16` = 11·307 and 43·179. `4545+676` = 23·227. ✓
* **Five faces (sympy divisors).** All zero at 43, 179, 31 and 251 (7681), and at 307 (3361). At 11 (3361) only the first face hits, 4 ordered pairs. At 4545 the inverse faces at 23 and 227 are empty. ✓
* **The claim "unrestricted minimum is one" (Type II exists).** Brute force finds `4/3361=1/841+1/974690+1/28266010` and `4/7681=1/1921+1/4961926+1/560697638`. I checked only that Type II exists, not the EISEN equivalence between winding 1 and Type II.

### 1c. Not checked
* TILT/EISEN/SWITCH realization, no-wrap, and the closure theorem. They are cited and were reviewed elsewhere.
* That the symmetric odd minimum is three (PATCH §4, THREE §8).
* Whether the displayed words are shortest-path optimal. This is not needed: only the lower bound plus the witnesses are used.
* 4545's "no Type II" (EISEN §9).
* SWITCH §3 beyond matching its line 72 (`a=9,b=13,c₀=2,m=79`) ✓.
* §§4–5 beyond the passing script assertions.

## 2. Challenges and required fixes

1. **Labels (§0).** "PROVED rel. …" covers §§1–2 algebra. The §3 finite statements are exact computations: the 7681 global root-preserving exclusion, the complete 3361 list, the height scan, the face misses and the witness words. Label them **CERTIFIED (single Python engine; independently replayed by Opus in this file, different enumeration)**. Update `Review:` to point here.

2. **Regime mismatch (§0, §3 header).** §§1–2 are stated at an unrestricted minimum `r>1`. Both controls have unrestricted r=1 (Type II exists, checked above). They exercise the *symmetric-restricted* minimum three. So the controls do not test the conditional statements in their intended regime, and TILT already notes that no prime with `r>1` has been tested. Say this in §0 ("at 3361/7681, where unrestricted r=1, on the symmetric-restricted minimum three"). Also stop calling the §3 objects "optimizers" without that qualifier: §1 defines a sum minimum over *all* matches, which §3 does not compute.

3. **Content of (3)–(4) in unnormalized mode (§2, §3 "three roles", §0).**
   * **The tests are nearly empty.** For any Type I parameter set, k divides `p+4M` with `M≡−p/4 mod k` (M<k), and h divides `p+4L` with L<h. So "two crossed products" constrain nothing unless L and M are actual optimizer labels.
   * **h|P plays no role.** In the unnormalized first test of (4), the condition h|P is never used.
   * **Hence the 7681 success** is not a constrained "refit". It is a known Type I solution whose h and k happen to sit on symmetric levels 11 and 5.
   * **a=2 is not "supplied".** In (4) the letter a is a free positive integer, so a=2 being the first height is cosmetic.
   * **Required.** Rewrite §0 "using all three first heights in different roles gives Type I". For example: "h and k drawn from the third and second symmetric levels give a Type I solution (with a=2, which is free in (4))". Record that this is the unique such fit among the 30 Type I parameter sets at 7681 (h,k on levels ≤11; replay above). Say explicitly that the only constrained, falsifiable mode is root preservation, which 7681 kills at every height.

4. **Scope of the 7681 face miss (§3, end of the "7681" bullet).** "This refutes a transfer … on *some* such symmetric optimizer" understates the result. Every symmetric middle-sum optimizer has the same level p+16, and the A=5 level is fixed as well, so the miss holds for **every** optimizer in that restricted class. Say so. Keep the existing caveat about unrestricted optimizers.

5. **Strength of (7)/(8) (§0, §2).** "Forces a small factor" holds only relative to J and M. With J=a² unnormalized, a is free, so `h<4a²` is weak. (8) gives `4max(L,M)>ℓ` with ℓ the least nonresidue, a tiny quantity next to labels of order √p. State that it is a weak, size-only necessary condition.

6. **Proof glosses (§1).**
   * State that `s−1≡0 (4)` uses **r odd**.
   * Say what "Both groups occur at s≥5" is for: g and h are then defined as gcds over nonempty groups, and the empty-group convention of TILT §2 is not needed.
   * Give the one-line reason for `g|A`: the extreme scale has an even odd-depth label.
   * In the "1,3" profile, replace "hard p" by `p≡1 (24)`.

7. **Screen wording.**
   * F3: "Even a unit rectangle at three does not imply a formal one" is garbled. Intended: "a valid unit rectangle (formal winding-3 return) at composite 4545 does not supply the actual factors that (4) needs".
   * F2: "No transfer at 241" needs a pointer or should be removed.

8. **Script (minor, optional).** `normalized()` cross-checks two loops that share the same `divisors` routine, which the note acknowledges. The independent progression enumeration above now covers this. No change required.

## 3. Falsifier and failure-point stress

* **A sign error in (2) would make the central factors 1 mod 4.** Ruled out: all 30 depth-5 cuts on six words have both factors 3 mod 4 and `x≡1 (4)`.
* **A missed root-preserving Type I at 7681.** Ruled out by an independent enumeration that does no factoring.
* **A label 1 being symmetric-feasible.** Ruled out: every factor of p+4 is 1 mod 4 at both primes.
* **(7) with z=0.** Impossible mod 4.
* **(8) needing a²≡L.** Correctly confined to "this branch".
* **Erasure legitimacy.** The depth-one formal prefix is allowed by TILT §§1–2 ("arbitrary formal prefixes"; "every positive T at depth one").

No flaw found that changes a theorem. The overstatements are Fixes 2–4.

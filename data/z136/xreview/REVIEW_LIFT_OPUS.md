# Hostile cross-lab review: z136 LIFT (Opus 5.5 on Astra work)

Target: `notes/z136/LIFT.md` at `ea7e04782`. The diff `fe0055107..ea7e04782` contains only this note: no scripts and no data.
Reviewer: Claude (Opus 5.5), side agent z136-rlift. Internal review only, not refereed.

## Verdict: ACCEPT-WITH-FIXES

Triage: **BARRIER-SCOPED / METHOD-CX** is correct, and STATUS delta: none is correct. At most one line belongs in FRONTIER §6.
I found no CLAIMED proof and no major flaw. The ES-scope wording is clean: these are soluble primes with a constructed hard
configuration, not counterexamples. Two justification steps are **false as written**, though both conclusions survive with a
short replacement argument (R1, R2). No label downgrade is needed once they are fixed.

## Required fixes

* **R1. §2 "What (3) buys", the lemma that a p-free denominator N<p/2 exists.** The step "their sum would lie strictly between
  p and 2p although divisible by p" has no justification. Two p-free denominators of a Type I triple need not sum to a multiple
  of p. The note's own seed triple (867, 3361·…, 27234) has 867+27234 ≡ 1213 mod 3361. The lemma itself is **false for
  p≡3 (4)**: 4/p = 2/(p+1)+2/(p+1)+4/(p(p+1)) has both p-free denominators equal to (p+1)/2 > p/2. My replay found 39 such
  primes below 400 (p=7, 11, 19, …) and none with p≡1 (4).
  A correct argument for p≡1 (4): if y,z∈(p/2,p) and x=pa, then k=4yz−p(y+z)>0 and k | yz. Since p∤k, this gives 4a≡1 (p),
  so a≥(3p+1)/4 and k=yz/a<4p/3. Writing y=p/2+s and z=p/2+t gives k=p(s+t)+4st ≥ p+1, so s=t=1/2 and a=(p+1)/4, which is not
  an integer. State the restriction p≡1 (4) explicitly; it holds under the note's standing p≡1 (8).
* **R2. §3, the sentence after the Theorem.** "Indeed the two p-free denominators sum to a multiple of p" is false for (7).
  Their sum is gUV(U+D)=gULV², which is prime to p. Replace it with a size argument. The other p-free denominator is
  gUVD > 4gU²V > p, because D=LV−U ≥ 4U (L ≍ X ≫ U), so its label 4gUVD−p exceeds p and is out of range. The p-multiple read as
  S has label 4gU²D−1 > p. The conclusion ("only Y at the p-multiple, X at gU²V") stands.
* **R3. §0.** Update the `Review:` line. `Result:` should be one sentence, per AGENTS §2; it is now three.

## Recommended (non-blocking)

* **Notation clashes** hurt checkability:
  * B is the budget function and also the §4 exponent; X is a face and also a scale;
  * H is the generator (§§1–2) and also the G-size (§4); δ is ν_q(4) and also the label exponent;
  * j is a digit, the ℓ-digit and the exponent of 2^j.

  Rename locally.
* **§2 "Rarity".** Say "on X". Say explicitly that it reruns the proof of RANKS Theorem X with "rank two" (independence of
  t₁=ηF, t₂=F/η) as a hypothesis in place of the mixed-sign derivation. I checked that only independence and the separate
  budgets are used there (§3 of RANKS: 27 layer patterns, F=(t₁^{a₂}/t₂^{a₁})²≠1 because a₁≠0).
* **§4.** State the clean-box shape used, e.g. no zeros in Re s>1−c/log T, |Im s|≤T⁴ for conductors ≤T. The claim "the
  exceptional conductor exceeds T" uses 1−c/log(T^B) > 1−c/log T together with a shared c.
* The o(1) in "∑1/q over primes of G" decays only like 1/log ℓ ≈ 1/log log T. That is fine asymptotically, but say so.

## What I checked (by hand unless marked as a replay)

* **§1.** (2) and its denominators N, pAUt, p^{1−e}AVt. The Type I/II reading. gcd = A from the pairwise coprimality of U, V,
  t. The cyclic-group claims: H≡−1, d odd, even exponent for F.
* **§2 sufficiency.** All three table rows: budgets, the ratios 4, 4 and U², r²/M≡−1, F=1 or η², B(M)B(w)|Z, and the unit
  exception (e=0, U=1, V=2 forces R=3 and p≡5 (8)).
* **§2 necessity.** Line by line, all three p-placements:
  * the inequality (4);
  * the H-payment with V₀ even and U₀²|A₀ in the "p in M" case. Here ν_q(A₀) = n−ν_q(U₀) ≥ α ≥ 2|h|ν_q(U₀), which the note
    does not spell out;
  * the even-integer argument;
  * the d≥3 case H|N, including n=0,1 at 2;
  * the d=1 bounds and α≥δ+2u−2v.

  The p-free converse construction is fine, including |x|=1 when n≥2. **Correct.**
* **§3 algebra.** (5)–(7): L, D, Z_X=pgU²V, Z_Y=gU²D, and the X pair's congruences, costs and strictness (g·Z_X). Rank two:
  η=4gU³ and F=1/(4g³), independent at U. Both payments give the same triple.
* **§4 congruence bookkeeping.**
  * p≡1 mod 8, 3, W, hence 840. p≡−4 (ℓ), so ℓ is the least nonresidue by reciprocity.
  * R≥J₀ (11≡4 mod 7), with unique cube classes since R≡2 (3). U>R³.
  * L≡7 (8), L≡1 (R), and L is a unit mod Q₁; the residue 3 at 5 explains g≡3 (5).
  * D's residues mod 4, 3, W/5, 5, ℓ, R. The class of p is reduced mod Q=Q₀G.
  * q_* exists because 16|Q₀<T<f.
  * The S@R exclusion counts at most R^{o(1)} b-classes, and b<R gives one b per class.
  * Sizes: Q≤T^{K+.01}≤T^{B/4}, and the final count ≫P^{1−ε}.
* **§4 parameter order.** ε→B>100K/ε; K is absolute (c, c₂); σ is absolute; δ≈σ/(BK); then T. ℓ≍_ε log p. There is no GRH:
  the inputs are Linnik, Landau–Page, log-free density and clean scales. The two-scale device (omitting the one exceptional
  character at T^B and forcing f∤Q via q_*) is sound in outline.
* **§5.** The X and Y lists (9) derived independently.
  * X: the ninth-power reduction (U⁹≡−1/16, G⁹≡2^{−6}ℓ^{−9}, p⁹≡16b⁹). The magnitude is R^{.432}=o(R). The sign forces a odd.
    The digit solutions give exactly the three words.
  * Y: the substitution G≡−1/(4ℓU³), D′≡−U/2. The solutions give exactly the two words.
  * The counting thresholds against the retained counts in both stages, including L>R^{1000}, Y≫L⁹ and H^{.2}≫X^{.01}T^{.01}.
* **§6.** All four other rows: unit classes, CRT for (m,L)=1, the "positivity and size" steps. Then "Reading (9)": the n=1 digit
  rule, disjointness exclusions via ℓ, p and 2, the two-units endgame at U (n=2), and uniqueness of the minus pair (W2/W3=W1²,
  forced valuations). **Correct.**
* **Replays.** Scratch `/tmp/z136rev.2iTX`, uv, ulimit 1 GB, single process, each under 45 s:
  1. The seed p=3361, L=551, D=534: (5)–(7), the pair congruences, the budgets, the triple sums to 4/p, and the Y payment.
     CERTIFIED arithmetic.
  2. A brute-force check of the §2 Theorem on all 518 pairs (p,R) with p≡1 (8), p<330, R≡3 (4), R<p. This is an exact
     enumeration of all (M,r,s) under (1) with an exact rank test after p→4N. "Rank-one using p" ⇔ (3) held on all 518 (34
     positive), and the p-free "every prime of B(w) at least squared" criterion held on all 518 (3 positive). Zero mismatches.
     EVIDENCE.
  3. (a) ⇔ "16/p is a sum of three unit fractions" on all 44 primes p≡1 (8) below 1200 (33 representable). Zero mismatches.
  4. The R1 lemma: 0 counterexamples for p≡1 (4) below 400, and 39 for p≡3 (4).

## Not checked

WILD_ES §8 (clean scales), RECIPROCITY §3 (3), STEER §4/(7) and their adaptation constants. The ALLOY repeat / disjoint-alternative paragraph of §2. The HELIX comparison. The F1–F4 claims beyond a hand check of F1's Jacobi argument. The explicit o(1)/log bookkeeping beyond the spot checks listed. No numerical test of §§4–6: the construction is purely asymptotic, and the seed does not satisfy its size conditions. Priority, Lean.

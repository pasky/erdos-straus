# Hostile cross-lab review: z136 PINION (`notes/z136/PINION.md` @ 4db91b85e)

Reviewer: Claude Opus (z136-rpinion), reviewing Astra-authored work. Diff fe0055107..4db91b85e: the only lane file is the note
(no scripts or data; the 3361 replay is inline). The diff also contains two z135 xreview files, which are out of scope here.

**Verdict: ACCEPT-WITH-FIXES.** Triage BARRIER-SCOPED / METHOD-CX is right, and so is STATUS delta: none. The note claims
nothing about ES. No CLAIMED proof, no major flaw. The substance checks out line by line wherever I could check it. The
fixes are about form and precision (below).

## 1. Coverage (what I checked and how)
* **§1 (3), the exact valuation criterion.** I re-derived it by hand. With ρ,σ,j the digits of r,s,M, the cost is
  max(|j|+|ρ|, |j|+|σ|) = |j|+(|n+j|+|u|)/2. Minimising under the parity constraint j≡u−n gives ceil((|u|+|n|)/2), or
  (|u|+3)/2 when n=0 and u is odd. Optimality follows from the triangle inequality. Correct. For paid w, the exceptional
  clause bites only at the singleton |u|=z=1. The "iff" needs w≡−1 (R) (then y=rs/M≡−w≡1), which is implicit in "word".
* **(4), the numerator cost.** Checked: H≡1 (R) on X and Y; |ν_q(H)|=z at odd q; and ν₂(C) equals the common dyadic
  valuation of the triple (x=C·ab/χ, mates Ca(a+b)/R and Cb(a+b)/R). The d=2 case gives exactly one extra 2 when
  ν₂C∈{0,1}. Correct.
* **No exact overlap on S at numerator four.** The Jacobi argument is valid: it uses only multiplicativity, not QR modulo
  a composite. Then a+b≤T+1<R, and the one-copy-at-2 extension follows from 2T+1<R. Correct. The phrase "at 3 the root
  digits at 2 vanish" is garbled (fix 6).
* **Plus repeat.** The cost 1+|2−|u||, feasible iff z+|u|≥3, is correct. So is the claim that the single root r=2 gives
  word 4/M of price ≤2, with price 2 iff ν₂(M)=1−z. I also confirmed that 4/w is such a reserve in both §3 rows.
* **§2, alternatives 1–3 within y=H^h w^{2k}.** I verified each of the three digit computations against (3), including the
  n=0 sub-case at 2 for z=2,3. The converse (h≠0 from a singleton, k<0, exclusion of p in a, 3|u|≤z) is correct.
* **"One low overrun".** Correct: h=0 and h=1 are excluded, h≥2 kills the odd primes of b, and w/H is paid. The order-of-2
  remark is also correct.
* **§2 example (A=90, …, p=73369).** Exact-rational replay. p is prime, R=71, Z=p·18360, w=68/3≡−1, C=pA. r=18,
  s=27/34, M=p/10 satisfy r²≡s²≡−M (71) with both costs dividing Z. The resulting triple (18360, 449018280, 19809630)
  sums to 4/p.
* **3361.** The inline script runs green (0.15 s, under ulimit). Independently, I recomputed with fractions the three slots
  (R,Z) = (175, 2971124), (687, 577252), (64551, 57063058), with B(w) = 114274, 22202 = 34·653 and 2194733 respectively.
  All words are ≡−1 and of price 1. The enumeration of 8/p triples is complete: x∈(p/8,3p/8], all divisors of Z² up to Z,
  and pruning is valid. The script never checks that the third entry z is integral. That is harmless, because the
  equality assert would expose any spurious entry, but it is worth adding (fix 7). The (3) list and the plus list
  (u↔n swapped) match the stated criteria for paid w.
* **§3 construction.** I verified by hand the four identities in (5), the 2/p donor, the halving (exactly one
  half-integer, since AVt is odd), both rows (R, Z, w, roots, residues via p≡−1/K and the b-condition), the costs
  (needing 4|D), price 2 at both slots, and ν₂(Z)=E−1.
  * Toy instance: L=103, D=8, (a,b,c,d)=(3,263,5,571), n=179157847, t=380710425, p=109771058995610153 (prime). Exact
    asserts pass for every row datum, residue, cost and price. They also pass for pU+t=nV, R₀=(pV+t)/U=2AVt−p and
    R₀=(Lp²+2p+n)/(nL−1).
  * The toy run does not satisfy the size regime. It checks identities only.
* **§4 bookkeeping.** Checked by hand:
  * the substitution of b and d giving A≡−1/(2U²), and the exponent algebra behind (6) (only i=j=k=l), with the count
    O(L^{1.05+o(1)}) ≪ L² of forbidden (a,c) pairs;
  * n≡1 (L), n≡−1 (3), n≡2 (q), n≡23 (32);
  * the t-classes, 3∥t and 3∥pn+1, and p≡9 (32);
  * p≡1 (840) and least nonresidue ℓ;
  * the ★ identity 4/p = 1/(kc)+1/(pc)+1/(pkc), with k=(p+1)/ℓ and c=(ℓ+1)/4;
  * the reduced class mod Δ;
  * all four tails: odd, correct residues, coprime to their steps (using (7) at n and A-primes > L³ ∤ L²−1).
* **§5, all six faces.**
  * Tail deletion: the count P/(Δ∏T_j) is valid because ∏_{j≠h}T_j ≤ T^{2/3} ≤ #index range. The class count is 2^ω and
    the total is L^{−.0097+o(1)} ≪ L^{−.002}.
  * Y@L: (6), then an equality by size, then the parity and valuation exclusion E+2 > log₂H₀ (H₀ ≈ U^{1/10}).
  * X@n: G≠A^{±1} is excluded by size (A/L³) and by uncancellable primes above L³. The valuation bound
    E−1+log₂H₀ < 3E/2 leaves only (pU/t)^{±1}.
  * X@L and Y@n: small positive rationals cannot be ≡−1.
  * S: all three sub-cases, including the dyadic comparison 4+2ν₂g < 3E/2+ν₂g.
  * All correct.
* **§6.** The residual trichotomy X_s/Y_s/S_s, including p²|r. (10), including ab | d_y d_z Z through coprimality. The
  three ratio cases U/V, pU/t and pV/t, including the final identifications R=sL ⇒ original Y slot, R=sn ⇒ original X
  slot, and α=β, R=s(2AVt−p) ⇒ the half slot. Correct.
* **§7.**
  * Both base rows: R, N and the gcd | β claims; the congruences Jp≡c and 4αJN≡G; that the parenthesis is non-zero; (12)
    by size; and the sign and divisibility exclusions on X and Y.
  * The half slot: R₀ and R≍αp²/n; i=0; i=1 with b large; (13); bk | gαA(J−egn)(LJ−eg) (I re-derived it through
    4A²U²Vt=(p+n)(pL+1)); the non-zero p² coefficient mod L; J=egn; b²k=gAtθ; the θ size bound forcing α=β=1; and
    a/b=V/t.
  * Correct.
* **Growth hypotheses.** H=p^δ≈L^{1e−5}, so H⁶=L^{6e−5}=o(U), and H²≤H₀, L>H⁵, n≤L^B≤p^{1/1000} and L≥p^δ all hold.
  K≈L^{.0015}>H₀.

**Not checked:**
* The analytic prime count (8) beyond plausibility of its structure (Siegel exponent .001/B and Deuring–Heilbronn
  handling). It rests on H4 §5 Lemma 7b and CROSSPAY §3, which are internal notes.
* The §1 claim that every doubled 8/p triple gets a plus repeat at 2 "in some presentation", which depends on ALLOY §2's
  table. It is consistent at 3361 (z+|u|=3 on both slots).
* The F1 screen's sign statements for the moving parts of X and Y.
* The comparisons with HELIX, BRACE, COVER and POTENTIAL.
* Priority.

## 2. Critique and challenges
* **Strength vs. claim.** Bullet 3 of the theorem is the strongest part: no rational triple with small denominators keeps
  a slot or a ratio up to height p^δ. It is proved, not just asserted. I tried to break it in two places.
  * Primes of A dividing t or V: t mod A is uncontrolled. The §5 X@n argument survives, because it works with residues,
    not factorisations. Prices and costs are unchanged. The note should say so.
  * The exceptional Siegel-zero branch of (8): it is handled as in standard Linnik proofs.

  Neither attempt broke anything.
* **Scope.** These are prescribed-prime tests at selected primes. "Soluble" is witnessed by the ★ from ℓ|p+1, not by the
  constructed (half-integral) triple. The §0 Scope and Gap paragraphs say this correctly.
* **Readability is the main defect.** The note is extremely dense and overloads symbols:
  * a, b mean primes of A in §§3–5 and word legs in §§1, 6, 7;
  * T means the tail and also (R+1)/4 on S;
  * J has three meanings (§6, the §7 table, (13));
  * e is a dyadic exponent in (6) and §5 and a multiplier in §§5–7.

  A hostile reader can follow it, but only with effort.

## 3. Required fixes (by location)
1. **§0 Result.** "no different low-price triple … up to factors of power height" misstates the hypothesis of bullet 3.
   Write: "no other positive rational triple whose entries have reduced denominators ≤ p^δ can retain a slot or a slot
   ratio up to a factor of height ≤ p^δ".
2. **§0 Label.** Name the internal dependencies: "PROVED rel. PNT, Linnik, Siegel and the internal H4 §5 Lemma 7b
   (G0),(G1) / CROSSPAY §3 single-class argument (cited, not reproduced)". Update Review after this review.
3. **Notation.** Rename the colliding symbols (a,b; T; J; e), or add a one-line notation key at the head of §§5–7.
4. **§1 Neutral test.** State that w≡−1 (R) is assumed for the "iff", and that z=0 forces n=0.
5. **§1 Change of direction.** Give the plus-repeat-at-2 claim for all doubled 8/p triples an explicit presentation, or
   label it "rel. ALLOY §2 table".
6. **§1 S paragraph.** Rewrite "at 3 the root digits at 2 vanish" to say plainly that at R=3 we have T=1 and Z=p, so the
   case is trivial.
7. **§2 replay.** Add `assert (Z+Z*Z//b)%R==0` (third-entry integrality) so the enumeration is self-evidently a triple
   list.
8. **§4 / §5.** Remark that primes of A may divide t or V, and that §5 and the price computations do not need coprimality.
9. **§5 tail deletion.** Spell out the summation: the square-root case j−h=±2, and the absorption of the "+1" term via
   ∏T_j ≤ index range.

None of these changes the triage. After the fixes, the result is suitable for one FRONTIER §6 line, merged with the
existing isolation/overlap dead ends (HELIX/ALLOY/BRACE root cause), and a WAVES line.

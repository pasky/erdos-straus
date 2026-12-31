# Hostile cross-lab review: z136 LIFT (`notes/z136/LIFT.md` at `ea7e04782`)

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Object: `git show ea7e04782:notes/z136/LIFT.md` (219 lines;
`fe0055107..ea7e04782` touches only this note: commits `6ac078f54`, `ea7e04782`; no scripts or data were added).

**Verdict: ACCEPT-WITH-FIXES.** Triage as proposed: METHOD-CX / BARRIER-SCOPED, STATUS delta none. No CLAIMED proof
or disproof of ES. No major flaw: the main theorems (§2 rank-one collapse, §3 two-label separation, the §5 complete lists
(9), the §6 deletions and the uniqueness reading of (9)) survive line-by-line checking and the replays below. One
required fix concerns a **false auxiliary justification**, repeated in §2 and §3, whose conclusion is still true (for
`p≡1 (4)`) by a different argument.

## 1. Required fix

**F1 (§2 "What (3) buys", and §3 after the Theorem): the lemma "the two p-free denominators sum to a multiple of p" is
false.** §2 reads: "if both p-free denominators were >p/2, each would have to be <p … Their sum would lie strictly between
p and 2p although divisible by p, impossible". §3 repeats: "Indeed the two p-free denominators sum to a multiple of p".
* Counterexamples: at the note's own seed the triple (7) is `(867, 3361·867·534, 27234)`. Its p-free denominators sum to
  `28101 = 8·3361 + 1213`. Also `4/17 = 1/5 + 1/30 + 1/510` with `5+30 = 35`. For a Type I solution with p-free `x,y` and
  `pz`, clearing gives `(4z−1)xy = pz(x+y)`. That forces `p | 4z−1`, not `p | x+y`.
* **The conclusion needs `p≡1 (4)`.** For `p≡3 (4)`, `4/p = 2/((p+1)/2) + 4/(p(p+1))` has both p-free denominators
  `(p+1)/2 > p/2`. A brute-force check (all primes `p<700`, all Type I solutions with p-free denominators in `(p/2,p)`)
  found 65 such solutions, all at `p≡3 (4)`; 14 of them have all denominators divisible by 4 (e.g. `16/31 = 2/16 + 1/248`
  scaled). There were none at `p≡1 (4)`.
* **A correct proof for `p≡1 (4)`.** Suppose `p/2 < x ≤ y < p` and write `4z−1 = pk`. Then `4kxy = (pk+1)(x+y)`, so
  `k | x+y`. Write `x+y = km`, so `4xy = m(pk+1)`. From `(x−p/2)(y−p/2) > 0` we get `p² > m(pk−1)`. Together with
  `km ≥ p+1`, this gives `p > p+1−(p+1)/k`, i.e. `k=1`, and then `z=(p+1)/4` forces `p≡3 (4)`.
* **Fix.** In §2, replace the sentence with this argument and state the hypothesis `p≡1 (4)` (the standing `p≡1 (8)`
  suffices). In §3, drop "sum to a multiple of p". There the claim is immediate anyway: the smaller p-free denominator is
  `gU²V=(p+R)/4<p/2`, and the larger one is `gUVD ≫ p`, so its label `4gUVD−p` exceeds p and is out of range.
* **Impact.** Nothing downstream changes. The 16/p equivalence is true as stated for `p≡1 (8)`: replayed at all 28 primes
  `p≡1 (8)` below 700 (18 of which have a 16/p representation).

## 2. Recommended fixes (form / robustness)

* **R1 (notation, §§1–5).** Many symbols are overloaded, and this makes §§4–5 hard to audit:
  * X is both a budget and the L-scale;
  * B is both a product and an exponent;
  * δ is both `ν_q(4)` (§2) and the size exponent (§3);
  * H is both the rank-one generator and the G-size;
  * d is the rank exponent, the largest digit, and part of D;
  * j is a group index, the ℓ-digit, and the exponent in `2^j`;
  * c is both the zero-free constant and the p-digit.

  Rename at least the ℓ-digit, the scale X, and the size exponent δ.
* **R2 (§4 second scale).** The "adapted STEER §4" input is Gallagher's prime number theorem: the aggregate over
  primitive characters of conductor `≤Q`, with the exceptional character omitted, at `x=Q^K`. Cite Gallagher (Invent.
  Math. 11, 1970) as the published anchor, as STEER already does for (G). The adaptation looks right to me (with the
  Landau–Page region `1−c/(5 log Q)` for `|t|≤Q⁴`, and the exceptional conductor `>T` by cleanliness of WILD_ES §8, which
  uses the box `|γ|≤U⁴`). But the displayed error exponent `4c₂` is not derivable from LIFT alone.
* **R3 (§6 "Reading (9)").** Say explicitly that the Y-row digit argument uses `2∥D` (from `L≡7 (8)` and `V≡U≡1 (4)` in
  §4). The hypothesis is essential. In a small replay instance with `4|D` (`R=5051, U=3673, g=2215, V=19`), the Y list
  (9) still matches, but Y at L acquires the nonunit disjoint pairs `r=s=1/2` (and their inverses), with
  `M=412869448419/3673`.
* **R4 (§6 "mixing canonical with noncanonical").** The stated reason ("the other either uses it on its root or not at
  all") only works for disjoint pairs. The cleaner reason covers any common reserve, which is what the later uniqueness
  paragraph tacitly uses. With a common M, the canonical word's odd p-digit (X) or odd 2-digit (Y) forces the other word's
  digit there to be odd too, but every noncanonical word has an even digit there.
* **R5 ((10)).** "given the other small groups" should read "given all groups other than `z_d` and `z_j`". The other
  groups need not be small; they are summed harmonically, as the proof says.
* **R6 (§0).** Update the Review line to cite this file. Mention, in one clause, that the four non-paying rows also carry
  no disjoint pair, because any disjoint pair pays by `r/s` or `rs/M`. This is implicit in "Actual exit".

## 3. Line-by-line audit (what I checked by hand)

**§1.**
* `(Ry−Z)(Rz−Z)=Z²`. `B(w)|Z` follows from `0≤ν_q(a)≤2ν_q(Z)`.
* Both orientations of the denominators `N, pAUt, p^(1−e)AVt` are correct.
* The gcd equals A by `(t,U)=(t,V)=1` and `p∤V`.
* The tilde map preserves residues because `4N≡p (R)`. The generator H satisfies `H≡−1`, so d is odd and the F exponent
  even. Correct.

**§2 sufficiency.** All three table rows were recomputed:
* congruences via `p≡4AUV (R)`;
* the individual costs `Z/V, Z/U`; `Z/U, N/V`; and `Z/2, 2p^(1−e)A`;
* the strictness ratios 4, 4 and `U²`;
* `F=η²` in (b), and the unit exception `R=3, p≡5 (8)`.

**§2 necessity.**
* (4): the second line follows from the first using `|u−v|=u+v` (since `(U,V)=1`). Checked.
* Case "p in M": `ν_q(F)≤α−δ`. H or 1/H is an e=0 payment with `V₀` even, and `ν_q(A₀)≥α≥2u₀`. Checked.
* Case "p in both roots": `ν_q(F)≥u+v+2δ`. Then η or 1/η is an even integer, giving (b) with `U=1`. Checked.
* Case "p in r alone": `d≥3` gives `H|N` (the 2-adic cases n=0,1,≥2 are right). For d=1, the three ranges of h give
  (a)/(b) exactly as stated.
* The p-free rank-one aside (each prime of `B(w)` occurs at least twice in N) and its converse construction both check.

**§2 "every (3) has a disjoint alternative".** The parity of U,V,t gives `16|A(UVt)²`, i.e. the ALLOY §2 criterion
`α+2β≥4`. For (b) with U>1, `ν_q(Z)+|ν_q(w)|≥4u`. I did not re-audit ALLOY §3's even one-leg branch.

**§3 algebra (5)–(7).**
* `D=LV−U=(pU+V)/R`, `Z_X=pgU²V`, `Z_Y=gU²D` (using `pL+1=4gU²D`).
* The pair `(U/g, V/(gp), 1/U)`: `w≡−1` from `4gU³≡−4g³≡−1`. The costs are `gU², gpUV, pU²V`, with joint cost `gZ_X`
  (strict) and `B(M)B(w)=pU²V`.
* The triple (7) sums to 4/p. It arises from both the X payment (`A=gU`, `t=D`) and the Y payment `U/D`.
* Seed `3361, 107, 551, 534` re-derived.
* Rank two: `η=4gU³` versus `U³/g²` at the prime 2.

**§4.**
* Residues of R, U, b, G and V: `R≥J₀` via 7; `R≡2 (3)` gives unique cube roots; `L≡1 (R)`; `L≡7 (8)`; L is reduced
  modulo `Q₁` (the "special digit" at 5 gives `L≡3`); p is reduced modulo `Q=Q₀G`; `p≡1` modulo 8, 3, W and `−4` modulo ℓ,
  so ℓ is the least nonresidue.
* `3∥V`, `2∥D`, `3∤D`, and the residues of D at `W/5`, 5 and ℓ. V and D are units at R (via `b≢U`).
* The choice of `q_*` avoids f (real conductors have 2-part dividing 8, odd part squarefree, and `16|Q₀<T<f`).
* Size bookkeeping:
  * `Q≤T^(K+.02)`;
  * `Qq, Qq² ≤ T^B`;
  * `X/Q₁=H/A₀` and `P/Q=Y/(36WℓR)`;
  * `√(LY)=o(Y/(WℓR log P))` needs only `B>2.1`;
  * `Y₀^(1/5)≫mJ` in all four uses needs `B>10`.

  All are fine with `B>100K/ε`.
* The S-at-R exclusion: a p-free payment has `a+c≤(R+1)/4+1<R`, so S-at-R forbids `R^o(1)` values of b.

**§5.**
* (10) is correct, including the harmonic sums and the spacing for at most 4 classes. Its +1 terms are absorbed because
  `z_d ≫ mJ`.
* X: the substitutions `V′≡b/3` and `p≡−b/U` check, as does the ninth-power display (`U⁹≡−1/16`, `g⁹≡2^(−6)`, sign
  `(−1)^a`). The magnitudes are `R^(.432+o(1))=o(R)`, so the congruence is an identity, which forces a odd. Coprimality
  then forces constant digits. The digit equations have exactly the 3 solutions (up to inversion), and they are exactly
  the X list.
* Y: `G≡−1/(4ℓU³)` and `D′≡−U/2` modulo L check, and the reduced congruence is right. In the non-identity branch, L
  divides a fixed nonzero integer and determines G. The loss `X^(.01+o(1))H^(.8)` is fine. The identity branch has
  exactly the 2 solutions, which are the Y list (`i=±2` are excluded by the digit bounds and parity).
* The order of quantifiers between G-deletions and V-deletions is sound: the G-deletion enumerates all small z-tuples,
  independently of V.

**§6.**
* Four rows:
  * S at L: `L^o(1)` classes.
  * Y at R: the unit class modulo `gU²R²`, value `1/4` modulo R; `U>R²`, `ℓ∤R²−1`.
  * X at L: `LR≡1 (gU)` and `4N′≡1−b/U`; the shifted digits `e−1, e, e+1`; the CRT count when the largest digit is
    nonzero, and the positivity argument otherwise.
* Reading (9):
  * At n=1 the digit `2i−k` is injective.
  * The noncanonical words spend ℓ (X) or 2 (Y) on the root.
  * Two canonical words have the same sign, so `r=s`. The U-valuation then exceeds the joint budget unless `r=s=1`.
  * For the minus uniqueness, the ℓ-exponent of `w²` leaves only `U³/g²` versus `UV²/(gp)²`. The U-digits 3 and 1 force
    `(i,k)=(1,−1)` and `j=0`, which recovers `(U/g, V/(gp), 1/U)`.

## 4. Independent replays

All replays were run in scratch `/tmp/liftrev.dtrNU4` (mktemp), with `uv run --offline --no-project --with sympy`,
`ulimit -v 2000000`, `timeout ≤45 s`, one process, each run under 10 s. The scripts are not committed, per the task
scope; their logic is described here so it can be replayed.

1. **§2 theorem, exact brute force** (`rank1.py`). For every prime `p≡1 (8)` with `17≤p<1300` and every `R≡3 (4)`,
   `R<p` (7,864 pairs (p,R)), the script enumerates:
   * all payments, and tests (3) in every allowed orientation;
   * all minus pairs (1) on X using p in r, s or M, by full exponent enumeration with `|i|+|k|≤n` per prime and the
     `B(w)|Z` check.

   Rank one is tested by vanishing 2×2 minors of the tilde exponent vectors of `(η,F)`. Result: **7,864/7,864 agree**;
   210 pairs satisfy (3). This covers both directions of the theorem, including the change of payment in the necessity
   direction.
2. **16/p equivalence** (`sixteen.py`): agreement at all 28 primes `p≡1 (8)` below 700 (18 representable).
3. **The p/2 lemma** (`half.py`): the F1 data above.
4. **§§3,5,6 structure** (`liftcheck.py`). Random small instances satisfying (5), with R, L, p prime, `p≡1 (8)`,
   `(V,gU)=1`. Seven seeds were run; the last two also imposed `2∥D`.
   * The algebra (5)–(7) and the triple identity were asserted on 467 constructed instances; no failure.
   * On 144 instances small enough for full enumeration, the doubled words of X at R and Y at L always contain list (9),
     as they must. Y equals (9) at 139/144; X equals (9) only at 17/144. That is expected at tiny R: the §5 ninth-power
     argument needs the groups small relative to R.
   * Where both lists equal (9) and the pair enumeration was feasible, there were 11 instances. At 10 of them (the 4
     from the seed with the `2∥D` filter, and 6 from unfiltered seeds), an exhaustive search of all (1) pairs and all disjoint pairs on both rows confirmed the §6 reading: exactly
     one minus pair up to the symmetries, namely `(U/g, V/(gp), 1/U)`; none on Y; and no disjoint pair except two
     units.
   * The 11th instance has `4|D` (outside the hypothesis): it is the R3 instance.
5. **Hand checks**: the seed numbers, and every residue claim in §4 (listed in §3 above).

## 5. Coverage and what was not checked

* **Checked:** all of §§0–6 line by line, as above.
* **Not checked:**
  * the "Rarity" paragraph's import of RANKS §§2–3 (the 27 layer products and the mixed-sign independence);
  * ALLOY §3's even one-leg branch;
  * the precise exponent bookkeeping `4c₂` of the STEER (7)-based error display;
  * RECIPROCITY §3 (3) itself, beyond confirming that its statement matches the use (conductors `≤T`, scale `T^K`, error
    `<IX/5`);
  * HELIX, which is used only for comparison.
* **The replays are tiny.** They are far below the asymptotic regime of §§4–5, so they test the algebra and the
  combinatorial reading of (9), not the analytic deletions. No sweep was run.

## 6. Scope and labels

* **Label.** "PROVED rel. Linnik, fixed-AP PNT, reciprocity, divisor bound, clean scales + adapted STEER §4" is
  appropriate. Recommend naming Gallagher (R2).
* **Scope** is stated correctly. The primes are soluble, p is chosen last, and only six rows are controlled. The §2
  collapse is pointwise only at rank one, and the Gap paragraph correctly denies any supply mechanism.
* **Screens.** The F1–F4 screens are fine. The F1 Jacobi argument checks, including `R≡7 (8)` when `2|N`.
* **Falsifiers.** The one sharp claim (no nonunit disjoint pair on these labels) was confirmed exhaustively wherever
  computable. There is no tension with the RANKS rarity: `P^(1−ε) ≪ P/(log P)^B`.

# Hostile cross-model review: z122 MINIMUM, round two (§§7–12)

Reviewer: Claude Opus (author: Astra). Commits under review: **`3c564d073`** (§§7–10, scoped by the diff
`f90e6f480..3c564d073`) and **`bfb73422d`** (adds §§11–12; diff `3c564d073..bfb73422d`). §0 edits to §§1–6 in
`bfb73422d` were reviewed separately and are not re-audited here (only checked that they do not affect §§7–12).
§§7–12 do not depend on §§1–6; I checked that claim and found no hidden use.

**Verdict on `bfb73422d` (and on `3c564d073` for §§7–10): ACCEPT-WITH-FIXES.** There is no mathematical error in any
main deduction. The required fixes concern form and scope. There is no CLAIMED proof of ES and no major flaw. Triage:
agree with NULL (WAVES line only) for R2. The data below also show that the paying threshold is **not** met
universally, so it should not be promoted to a TARGET.

## 1. Coverage

**Line-by-line hand check (all claims, all signs):**
* §7: definitions, F = KS−R, the involution u↔R preserving K, the sign law (F/E)=(F/K)=−χ(u) (including the prime 2),
  F=2,3 payment, exact identity 4/p = 1/(uS)+1/(puR)+F/(uSR), and F | uSR ⇔ F | uS² ⇔ F | uR². Also least-lift
  absorption, A=0 / B=0 Type II/I payment, and both bounds on Γ_min.
* §8: the factorisation (d,e,r,s), FG = deQ+D, F | d²Q−1, Q=1 ⇒ ★ (verified: 4/p = 1/(Cz)+1/(Cp)+1/(Czp)). Also
  integrality of m, n, T (including L−D = ms, which I expanded by hand), the identity d²+e²−Tde = N, (7), N≠0, and all
  four Vieta cases (N<0; N>0 with D<0; D>0 with T≤0, T=1, T≥2). The N=g² boundary exclusion holds: P | E−W,
  (P,E)=1, and 0 < D+gs−1 < P because T ≥ 1 there. Small cases k = 1, 2, ±3 and ±4 each checked, as are the
  unequal-gap mod-8 argument and the case A=−B=±2.
* §9: identity (8), the stability inequality (the constants close, since (Γ+8)/(Γ+9) < 1), u+w=p, A = 1−3S, the
  complementary formulas, the divisor representation of ν, ν ≠ 0, ν = −1 ⇒ ★, the balanced formulas Γ = 1+kl, q0 < √p,
  strict descent to a prime d, and (9).
* §10: the w=1 companion bounds, the three cases of the balanced reset (min(k,l) ≥ 5, = 3, = 1), transfer 1 (the U
  involution, F_U = [−d]_k, the gcd test, k = 7 automatic payment) and transfer 2. For transfer 2 I checked the
  hypotheses of FOREST_DEEP_ASTRA Thm 2.1 with n=p, t=k, u=r, v=v/D and sign χ(2dD) = −1.
* §11: (10), E+AD ≠ 0, the chain M > 2(Γ+1) ⇒ (11), the opposite-sign law and hence the linear bound for two negative
  labels, r, t and (12), the x=0 payment, the full two-seed descent (Y<0, Y=0, X=0, the strict step, Y'<Y with the
  t > 2+2Γ contradiction), and the D_i parity.
* §12: b = E+UD, a = rE−D, CE = Ua+b, 4 | C, existence of v and (13), the recurrence b_{i+1} ≡ −U b_i, both seed
  values, (14), and the equal-defect corollary (W−H = (A−B)P_n ⇒ E=K ⇒ ★).

**Independent replays** (C/gcc and sympy via uv; ulimit -v 1 GB; one process; scripts in reviewer `/tmp`, not
committed):
* Sympy: B = ν−ν′−(2S−1), νν′−b0² = −S(S−1) and 4uR = pK+1 hold identically. ✓
* Exhaustive pair engine over **all 55 Mordell-hard primes 1000 < p < 26000** (p mod 840 ∈ {1,121,169,289,361,529}),
  covering all pairs 1 ≤ u ≤ w < p with ≥1 negative label. It checks:
  * the sign law and F ≤ 3 payment at every u;
  * the §9 stability implication at **every pair**, with |A| in place of Γ;
  * the classification of every pair with Γ ≤ 4: A=0 and B=0 payments, equal pairs ⇒ E=K and W=H, no unequal nonzero
    pair with norm ≤ 3;
  * at every equal-defect pair A=B≠0 (any k, int128): integrality of m, n, T, identity (6), congruences (7), the
    bounds (6) and Q ≤ k²−k+1;
  * Γ_min ≤ min(q0²−3, 8q0−3), (9) at the optimum, and the w=1 bounds 8u−3 and 8u−13;
  * (10) at every pair with AB ≠ 0, and (11) at all 153 pairs with 4u > 2(Γ+1)E.

  **0 violations.**
* Balanced, transfer and Pell engine over hard primes 1000 < p < 60000. It checks:
  * 629 531 balanced pairs: S=Z=1, A=−2, B=−1−kl, and l ≠ 1;
  * 72 943 transfer-1 instances: K_U = K_d = k, F_U, F_d, 4F_UF_d ≡ 1, and equivalence of the gcd test;
  * 112 k=7 cases, all paying;
  * 639 transfer-2 exits, each with p = rkc−r−c and (rc/p) = −1;
  * 1 251 660 unbalanced complementary pairs: A = 1−3S, the B formula, νν′−b0², and ν = 4Suw−p².

  **0 violations.**
* An attempted run at 100000 < p < 112000 aborted on int64 overflow in my own §8 checker (D, N ~ 10⁹–10¹⁴). It is not
  evidence either way and was superseded by the int128 rerun at p < 26000.

**Not checked:** (12)/two-seed at actual pairs, since no pair with 4u > 8(Γ+1)E occurred at p < 26000. §§11–12 rest on
the hand check only (complete, see above). Also not checked: hard primes above 26000 for the pair engine; any
optimizer in the unbalanced Pell branch (none occurred); priority of the Farey/Vieta devices; and §§1–6.

## 2. Substance: what the data say about the thresholds

The distribution of Γ_min over the 55 hard primes below 26000 was:

| Γ_min | 0 | 1 | 3 | 4 | 6 | 7 | 8 | 9 | 12 |
|---|---|---|---|---|---|---|---|---|---|
| # primes | 7 | 5 | 2 | 27 | 5 | 3 | 3 | 1 | 2 |

* The paying threshold (Γ ≤ 3, or equal ±4) **fails at many hard primes** (e.g. p=1201: Γ_min=6; p=2521: 9). Any target
  "Γ_min ≤ 3" is falsified. The note does not claim it, but §0 and the Remaining problem should say so.
* The **modal minimum is 4, attained by the uncovered unequal type A=−B=±4**, typically with u=1 (E=K=3). Examples
  are p=1009 at (1,38), 2689, 3529, 4561, 5569 and 5881. So the "no conclusion for unequal gaps of norm four" caveat
  in §8 sits exactly where real minimizers live. That is worth one sentence.
* In practice Γ_min ≪ 8q0. All optimizers were small-primary (E ≤ 27), and no optimizer was complementary. Both the
  balanced and the Pell branch of §9 are thus vacuous on this range. The Pell branch is an indefinite form
  St² − (S−1)p² = −ν with S(S−1) never a square, so the argument cannot exclude it; the note correctly leaves it open.

## 3. Required fixes (by location)

1. **§7, first line:** define "hard prime" (Mordell classes mod 840). State the facts used: p ≡ 1 (mod 24) for the
   F=2,3 payment; χ(2)=1 in the sign law at 2 and in §8 Q=1; q0 ≥ 11 in §10 ("d ≥ q0 ≥ 11") and for 8u−13.
2. **§7 Extremal result and §0 R2:** min(q0²−3, 8q0−3) = 8q0−3 for every hard prime (q0 ≥ 11), so the q0²−3 term is
   vacuous. Correspondingly, §7/§9's range q0 ≤ d ≤ (q0²−3)/2 can be q0 ≤ d ≤ 4q0−2. The bound 8u−3 is in fact 8u−5.
   Either drop the redundant bound or say why it is kept.
3. **§7/§8/§9 scope wording:**
   * "A minimum through 3 always pays" holds for **any** signed pair with Γ ≤ 3, or equal ±4; minimality is not used.
   * The §9 stability alternative holds for any pair with |A| ≤ Γ.
   * The §12 equal-defect corollary needs no minimality either.

   State these as pairwise statements; this strengthens them and avoids implying use of optimality.
4. **§0 R2:**
   * Replace "The height is <8 times…" by "Γ_min < 8q0". §1's "height" is E = hAB, a different quantity.
   * Add the falsifier: Γ_min ≤ 3 fails at many hard primes, e.g. 1201 (6) and 2521 (9). Minima of 4 are mostly of the
     uncovered A=−B=±4 type.
   * Update the Review line to cite this file.
5. **Notation collisions:**
   * Within R2: D is the common defect in §8, the MIRROR charge in §10.2 and b−W in §11–12. §12's "Equal defects" uses
     A=B while D = b−W, which invites misreading.
   * k is |D| in §8 but [−1/p]_{2d} in §§9–10.
   * Also C, U, V, X, Y, P, Q, R, T, M and L, several of which clash with §§1–6 symbols (slot Y, primes Q and R, T in §3).

   Rename at least §11–12's D (e.g. δ = b−W) and §8's k.
6. **§12, after (14):** "exceptionally long t at fixed depth cannot keep v small without this exact constraint" is
   informal and not proved. Mark it as a remark or delete it. "Either equality holds or the sum ≥ C" is trivial; fine
   to keep it as such.
7. **§11:** the u ≪ q0^{3/2}√p corollary should say it is for the E ≤ W orientation at an optimizer in §9's
   small-primary alternative with AB ≠ 0, using Γ_min < 8q0.

Optional: §10's "Allowing a *positive* label as the new companion is essential to this proof" is a methodological
remark, not proved necessity; reword it as "is used".

## 4. Label, scope and triage

* PROVED (elementary) is correct for §§7–12 as implications. Every payment exit lands on an actual ES triple: Type II/I
  via divisor pairs, ★, the gcd test, or the five-slot lemma. "No supply at the paying threshold" is accurate and is
  now confirmed by data.
* Scope: nothing proves ES at any p. The unbalanced Pell branch, the moderate ratio 2(Γ+1) < M ≤ 8(Γ+1), the two
  priced unequal seeds and norm-4 unequal minima all remain open. The note says this.
* Triage NULL for R2 is appropriate. A FRONTIER §6 one-liner is defensible: "two-layout reflection norm Γ: pays at
  Γ ≤ 3/equal 4, but Γ_min=4 (A=−B) or 6–12 at many hard primes". No STATUS delta.

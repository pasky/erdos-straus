# Hostile review (Opus B): z133 SIGNED at `344fddd8c`

Reviewed: `git show 344fddd8c:notes/z133/SIGNED.md` and the diff `7125fd5de..344fddd8c`. The diff touches only the note
(+45/−1): it adds the §0 "Additional result" paragraph, the new §5 (a two-shift upper bound) and §6 (an artificial
conditional sign law), and replaces the old one-line Gap. The diff has no scripts or data. Author: Astra. Reviewer:
Opus, a different lab, independent of the author.

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form, explicitness and labelling. I found no mathematical error in §5
or §6 within the stated inputs, and no CLAIMED proof. Triage: **NULL** for §5. §6 qualifies as a **BARRIER-SCOPED
(model)** candidate for one FRONTIER §6 line. STATUS delta: none.

## 1. Coverage

**Checked line by line by hand:**
* §5: the expansion of `Y_s−P_s` into the comparisons `Λ_Z−P₁` and `χP₁`;
* the pair geometry `u n_s − s n_u = s−u` and the class condition mod `4suD` (equivalent to `D|a`);
* the lengths fed to SIDESTEP §5: `x≍Xsu=p^{.05+o(1)}`, the M-window from the top-block hit, `4suD≤L^{1.4+o(1)}≤L³`;
* the existential-to-sum replacement for d, including the error event and Cauchy;
* the final normalisation `S⁴ D L^{−469+o(1)}=o(1)`;
* both diagonal bounds, the `d₀` sharpening (𝔼I_s, the `s/φ(s)` sums, `D/φ(D)=O(1)`, the PNT count in row 1);
* the `U_s` identity and the case split giving (5);
* §6: the reciprocity-preserving model, the disjointness of rough primes across labels, the BCH-type j-wise construction,
  (6), the lower bound on J against the §2 negative part, and compatibility with the §5 pair data.

**Replayed** (uv, `ulimit -v 1e6`, timeout 45 s, one process, mktemp scratch; script not committed):
* The odd-power-sum construction over GF(8) with h=1,2,3 and over GF(16) with h=2. Exact j-wise independence holds for
  every subset of size ≤ j=2h, and `Pr(all bits 0) ≥ (4N)^{−h}`.
* The identity `∑(Y−P)U = e^{−τB}[V+(e^τ−1)∑_{B_s=1}(Y−P)]` and the §2 lower bound
  `≥ e^{−τB}(N−2w²e^τB)`, on 2000 random configurations satisfying `P_s>0 ⇒ B_s=1` and `P_s≤2w²`.
* Exponent bookkeeping:
  * `S4^mL^{−2log2}=L^{−log2+o(1)}`;
  * `A` below the exception exponent in all four rows (`.132,.49<.55`; `.131<.4log2≈.277`; `.494<.6`);
  * the model threshold `j*≈2Aw/log T = c·w/m` with `c≈.57, 2.12` (main) and `.57, 2.14` (COLLISION), i.e. scales
    `(log w)²,(log w)⁴` and `log w,(log w)²`.

**Not checked:**
* SIDESTEP §5 (4) itself (Hughes minor-arc adaptation, major arcs, GRH inputs), taken as stated;
* SIDESTEP §7 and CORREL §3 Perron separation beyond the parameter fit;
* §3 (2), (3) and spacing, and the COLLISION `c94688a63` §6.1/(13) compatibility variant beyond grepping the cited
  displays;
* §§1–4 (outside the Δ);
* MANY §4 survivor counts.

## 2. §5: the two-shift bound (5)

**The reduction is correct and the "no registers" claim holds.** `Y_s` and `P_s` are functions of `n_s` alone: `I_s`
(avoidance in `n_s`, as in COLLISION §4), the medium list, and roughness of `Q_s`. The medium deletion set is fixed. So,
unlike SIDESTEP §7, no `c²+4pg` cell or register enters, and the unmasked (4) is the right input. Masked (FR) and
INTERSECT (9) are genuinely unused.

With `Y_s=tests·Λ_Z(Q_s)/c_Z` and `χ(n_s)=χ(m/u)χ(Q_s)`, we get

    Y_s−P_s = (tests/c_Z)[(Λ_Z−P₁)(Q_s)+χ(m/u)χ(Q_s)P₁(Q_s)].

These are exactly SIDESTEP's two β choices.

* **Pair geometry.** `u n_s + (u−s) = s n_u` matches `mk′+ν=A′h′`. On the u side the primality of `Q_u` sits in the
  arbitrary `γ(h′)`, which is removed by Cauchy. The bilinear structure comes from the band product `A′`. This is the
  reason no prime pair is needed.
* **Lengths.** The top medium block forces a hit above `exp(L/exp(w^.98+w^.9))≥A`. The hit product is at most
  `exp(wL/exp(w^.98))`. Both are inside SIDESTEP's M-window.
* **Replacing existential d by a sum.** The two-success event has probability
  `S·4^m·L^{−2log2+o(1)}=L^{−log2+o(1)}`. The change is `O(w⁴4^mN²)` on that event, and
  `𝔼N⁴≪T⁴` by (3), so after Cauchy the change is `L^{−.34+o(1)}`, which is negligible. Fixing d makes the split tests
  factor over a, m and h′.
* **Identity and positive part.** I verified the identity for `U_s` (with `U_s=e^{−τB}(1+(e^τ−1)B_s)`). The bound
  `(x+y)₊≤x₊+y₊` is used with `y≤e^{−τB}(e^τ−1)B≤1/e` up to `1+o(1)`.
* **Main case.** On `B≤T/(8w⁵)` with `N≫T/w^{d₀}` we have `V≥N−2w²B≥N/2`, using `P_s>0⇒B_s=1` from the true
  reciprocity in §1. Then `V₊≪w^{d₀}V²/T`.
* **Other cases.** For large B the bound is `2T e^{−w²/8}`. The exceptional N event costs `T L^{−.55}`. All of these
  are fine.
* **Sharpened diagonal.** `𝔼I_s≍(sD/φ(sD))/log S` holds because `log S≍w`. The second-moment step
  `𝔼∑P_s≤𝔼N+O(w²√T)` uses `T≫w^{O(1)}`. The argument is not circular, because the preliminary `𝔼V²≪w⁴T` is used first.

**Interpretation.** The result is exactly a Chebyshev statement:
`Pr(B≤T/(8w⁵), N≫T/w^{d₀}) ≪ w^{2+d₀}/T`. This is the expected strength of a second moment, so it is correctly not
presented as progress toward (A). It is correctly stated as an upper bound on the positive part, which therefore bounds
the left side of (A).

## 3. §6: the artificial sign law

**The construction is correct.**
* **Disjointness of rough primes.** A shared prime would divide `u n_s−s n_u=s−u`, where `0<|s−u|<S<Z₀`.
* **Independence.** Bits `λ(⟨z,(x_s,x_s³,…,x_s^{2h−1})⟩)` are j-wise uniform iff no nonempty subset of size ≤2h has
  zero odd power sums. In characteristic 2, `p_{2k}=p_k²`. Together with the Vandermonde matrix at distinct nonzero
  points, this gives the claim. I confirmed it numerically.
* **The B=0 event.** `z=0` makes every marked prime inert, so B=0 with probability `q^{−h}≥(4N)^{−h}`.
* **Reciprocity.** The relation is imposed, so `P_s>0⇒B_s=1` still holds and the §2 negative-part bound transfers
  verbatim. On B=0 the summand is exactly N.
* **Lower bound on J.** `J/T ≥ 4^{1−2h}T^{−h}` minus `O(e^{−w²/9}+Pr(N<T/w³))`. This is valid because A is below the
  exception exponent in every row (see fix F3).

**The compatibility claim with §5 holds.** In the model, all unsigned laws, at every order, are untouched. The twisted
terms have zero conditional mean by pairwise independence, and the diagonal law is unchanged. So the model satisfies
(5) and has J≫1 at j=2. This shows (5) is sharp up to `w²` for any argument that sees only conditional pairwise sign
laws. Worth saying in one clause.

**Scope.**
* **What the model does not capture.** The model is per-parent. It does not assign a consistent sign to a prime q
  across parents, which the real character `(−pg/q)` does. It is also allowed to depend on the whole parent
  configuration (N, labels). This is a strong adversary, so the model rules out only "conditional low-order law"
  arguments. It does not rule out arguments that average genuine character sums over parents. The note says this
  ("not induced by any integer p", "not a barrier to exploiting the actual arithmetic"). This is adequate.
* **The scale statement.** The model threshold at the COLLISION parameters, `log w` and `(log w)²`, matches the orders
  of COLLISION (11). This is a nice consistency check on that note.
* **Useful sharpening (optional).** At the main parameters the threshold is `≈.57(log w)²` and `≈2.1(log w)⁴`. Both are
  below §3's `k=2⌈4(log w)^4⌉`.
  * So a *sign-inclusive* version of (3), meaning the joint all-split law of the rough cofactors at order k with
    relative error `1+O(L^{−.6})`, would already give (1) by the same centered-moment Markov argument. The model would
    not obstruct it.
  * Saying so would make the Gap paragraph precise: the missing input is exactly the extension of (3) from small-digit
    tests to the rough-cofactor split tests at order `≈j*`.
  * It should be stated as a sufficient target and not claimed as equivalent.

## 4. Required fixes (by location)

* **F1 (§0, form).** Fold "Additional result" into the `Result:` field, as AGENTS §2 requires; it is currently a
  non-standard field between Label and Scope. Then give §5 and §6 their own labels in Label.
* **F2 (§0 Label).** For §5, list all its inputs:
  * SIDESTEP §5 (4) with the pin of its reviewed text (`c8f7eced4`, or the current pin);
  * SIDESTEP §7's Perron separation (CORREL §3);
  * this note's §3 (2) and (3), plus COLLISION §6.1/(13) in the compatibility variant.

  For §6, write "PROVED rel. §§2–3 …", since §6 also uses §2.
* **F3 (§6, after "whenever 2≤j≤…").** State the condition that A is less than the exception exponent. Currently it is
  only implicit:
  * main rows: `.132, .49 < .55`;
  * compatibility rows: `.131 < .4log2`, `.494 < .6`.

  Without it, "eventually" does not follow for the larger j.
* **F4 (§6, last paragraph).** Give the main-parameter scales `(log w)²` and `(log w)⁴` (constants ≈.57 and ≈2.1)
  alongside the COLLISION ones. Also note that (5) and the model together show the pairwise route is sharp up to `w²`.
* **F5 (§0 Triage).** Update the triage to "NULL (§§1–5); §6 BARRIER-SCOPED (model), one FRONTIER §6 line". Merge that
  line with any existing low-order-independence line.
* **F6 (§5, notation and clarity).**
  * Several symbols collide with SIDESTEP's within the same argument: `τ` (here `w⁷/T`, there the Perron height), `T`
    (there `U^1000`), `d₀` (there a dyad) and `m` (acknowledged). Rename `d₀`, e.g. to `e_i`. Add "(SIDESTEP's τ)" at
    the use of (4).
  * Rewrite the unclear sentence "To bound errors to a squared sum we need more than the maximum number of indices".
  * Make the final normalisation explicit: the per-pair bound, divided by the `≍X/D` parents and summed over `S²`
    pairs, is `S⁴DL^{−469+o(1)}=o(1)`.

**Optional:**
* State that without the `d₀` paragraph, (5) holds with `w⁶`. The paragraph is cosmetic for the claimed
  `T^{−1+o(1)}`, so it is not a failure point.
* Add the sign-inclusive-(3) remark from §3 above to the Gap paragraph.

## 5. Falsifier screens and labels

§§5–6 make no prediction at specific integers, and the F1–F4 table is unaffected. Model-only is stated clearly. "Review:
none" will need updating on integration. No ES claim and no overclaim found.

# Hostile review B of z132 TAIL (Opus, cross-lab on Astra work)

Reviewed: `notes/z132/TAIL.md` at `65863a2cc` (diff `471e59584..65863a2cc` contains only this note: no scripts or data).
Reviewer: Claude Opus (side agent z132-rtailb). Interfaces read at `471e59584`: THREE §§0–1, REACH §2 (5)–(6), MESH §§1,4 (7),
MANY §§0–1 (Z₀, quotas), SIDESTEP §§0–3, §7 end, HARMONIC §2 (3).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the new deductions of §§2–6, relative to the cited inputs.
No CLAIMED proof of ES, no major flaw. The fixes are about labels, scope and wording.
Triage NULL for STATUS (conditional pointwise partial transfer plus a scoped target) is correct. Add one WAVES line. If
FRONTIER §6 records it, it is one line: "actual .3904 supply fails the diagonal test θ+B<.5; fourth move needs θ≤.2154
profiled and (10)".

## 1. What was checked, and how

**Replayed numerically** (mpmath, 30 digits, one process, <1 s, `mktemp -d` scratch):
* `K_1.43=2^1.43−2.43=.264467`. Profiled critical points: r=1.8 at y=2.5036362 ∈ (2.50363,2.50365), value .4378315<.43784.
  r=2 at y=(3+√5)/2, value .5804576<.58046. All as stated.
* Cap conditions `.9ℓ(r−1)>1−2^{1−r}`, margins .0105 (r=1.43, tight but valid; the cap root is r=1.3095), .0734, .1238.
* At the actual supply, θ=.3904: (t=.7813, r=2) gives θ+B=.97071 and (t=1, r=2) gives .86136. These match L^−.971 and L^−.862.
  The checks t>2θ (.7813>.7808) and δ=.0001<t/2−θ=.00025 hold.
* §6 thresholds for θ+B<.5 at t=1: .145644 (r=1.43) and .215455 (r=1.8) at δ→0, and .14561 and .21541 at δ=.0001. These
  support "θ≤.145 / θ≤.215" and "exceed .14564 / .21544". Optimizing over r gives .1456444 (r≈1.431) and .2154565
  (r≈1.796), so the displayed rows are essentially optimal for §6.
* 4ℓ−2=.7725887 ✓. 2ℓ−1+2α at α=.002 is .390294<.3904 ✓ (= REACH §3 "Limits").

**Checked by hand:**
* The unprofiled maximum of `r(yℓ−1)−D₀(y)` is at y=2^r, giving `2^r−1−r`. It is concave, so global. r=1 and r=2 reproduce
  (4)'s Δ≤I and 2Δ≤I+1, a consistency check against REACH (5).
* For the profiled case, H″ and D₀″ make the objective concave, and the derivative is as stated. The a→1 replacement is
  uniformly continuous on the compact (a,y) domain. Note ∂H/∂a=log((y−a)/a) blows up at y=a, but H itself stays continuous,
  so the argument as written suffices.
* `rΔ≤I+K_r`: on the maximizing prefix (width ≤1, K_r≥0), suffix D₀≥0 ✓. Combined with (7), this gives
  (r−1)Δ≤θ+K_r−D_t(v).
* `D_t(v)+(r−1)A(v)≥t(1−2^{1−r})`: uncapped minimum at v=t2^{1−r}≤.742<.9. Above .9 the cap condition applies ✓.
  `D_t+A≥t/2` ✓. Hence B in (3) ✓.
* §3 handoff: the exception loss is ≤X L^{−(I−Δ)−D−A+δ} ≤ X L^{−t/2+δ}, using Δ≤I. This is negligible exactly when δ<t/2−θ ✓.
  The (7) retention loses ≤X L^{−θ−tol}, with tol≫ the supply's o(1) ✓.
* Chebyshev in (6): `π/(Sa₀)+L^{−20}/(Sa₀)²` with `Sa₀=L^{A−δ}` ✓.
* The same-label diagonal `π(a₀+a₀²)` needs a₀=L^{A−ℓ}<1. That holds exactly because of the `.9w` column cap. I first suspected
  an R² diagonal loss; it does not occur because the 2^{−w} split probability is per (j,e) (cf. SIDESTEP (3) "no diagonal
  loss of a second full factor R").
* SIDESTEP §7 indeed ends with `|𝔼1_Φ E_sE_u|≪L^−100`, allowing `R²≤L²`. Here R≤L^.624 and S<L, so the off-diagonal sum
  is ≤L^{−96}. This is absorbed in O(L^−20) regardless of π. The "no .07 loss" claim is accurate.
* Type II lift: `kn=p+4eu²`, u=(cj/e)z. n | 4e(p+(cj/e)z²)=4ep+4cjz²≡z²+4pe ✓. x=cjV′ ✓. (V′,z) | p ⇒ 1 ✓.
  d′=cj/e, so credit cj and debt z ✓. k≡3 mod 4 since p+4eu²≡1 and n≡3 mod 4 ✓. The arc check: n≤2XS=2XL^{ℓ−δ} gives
  n L^{−ℓ+δ/3}≤2XL^{−2δ/3}<Y (asymptotically) ✓.
* §5 class: n≡−1 mod e since e|c. Q>e and Q is coprime to e, so P≡−Q^{−1} ✓. At most 23 giants, since z²+4pe≤X²² ✓.
* HARMONIC adaptation: I checked the pairwise bound Z_iZ_j≫e (from |det|≤4Z_iZ_j). I checked ∏Z≫e² (the consecutive
  determinants satisfy det₁≤x₂y₁, det₂≤x₃y₂, and x₂y₁x₃y₂≤∏Z_i). I checked the constrained box cost O(1/Z+1/e) (by fraction
  spacing; the short lattice vectors give only one primitive point). The final e^{−4/3} comes from min over Z₁ of
  max(e²/Z₁,Z₁²), and the cross terms are ≤e^{−3/2}.
* D<Y absorbs the CRT "+1" term. For e>X^.1, distinct P_i<e cannot be congruent, so the count is 0 and summing over all
  e≥L^{10⁹} is legitimate ✓.
* The ω(n+1) deletion: (log w)^k/k! with k=w/√log w gives L^{−Ω(√log w)} ✓. The exponent-vector count for j≤L is L^{o(1)} ✓.
  The charging is ≤46L^{o(1)} quadruples per (z,e) ✓.
* §6 Cauchy–Schwarz: both error ratios are (Y/X)·L^{−.5+δ′+B+θ} and (Y/X)·L^{δ′−ε}, so the stated choice of δ′ suffices.
  Since gcd(n,n′) | 4p(e−f), gcd(n,n′) divides e−f, and |e−f|<Q, so the giant primes are disjoint ✓.

**Interface spot checks:**
* MESH §4 (7) already uses the binomial rows `binom(m_i,j)` with `m_i≥j`. REACH replaced them by 2^{m_i}. So the profiled
  (4) is MESH's original bound applied at c, and that is legitimate.
* MANY's labels have exactly j primes per 𝓜* block and no others through Z₀=X^{1/w²}. This exceeds M_g's top
  exp(L/exp(w^.98)), so "no others in M_g" is supplied ✓.

**Not checked:**
* The SIDESTEP §§1–3, 5–7 internals at S=L^{ℓ−δ}, the shortened column rule and the excluded empty subset (bullets in §3).
* The COVER claim with all m=⌊w⌋ exact primes and arc exponent ℓ−δ/3.
* The REACH §3 lock and CHARGE §3 (2).
* The constant-reduction claims for MESH and MANY in §2 at smaller α (read for plausibility only).
* The Bonferroni proof of (5), and (9)'s adaptation at scale Y.
* GRH and the Hughes internals, INTERSECT (9) and SIDESTEP (4).

## 2. Required fixes

1. **§0 Label.** "The deterministic ledger in §§4–6 is proved given the specified estimates" is inaccurate for §6. (9) is a
   new analytic adaptation of §3 (SIDESTEP/COVER at scale Y, S′=L^{ℓ−δ′}, g=1, I=0), not ledger. Say: §§4–5 and the
   Cauchy–Schwarz step in §6 are deterministic. (9) is claimed relative to the same inputs as §3, and its adaptation is
   unreviewed.
2. **§0 Result / §1.** State that the "three-drop construction" is the *modified* third step (S=L^{ℓ−δ}, columns
   ≤exp(L^t), z∈(Y,2Y) with Y=XL^{−δ/2}). It is not THREE's displayed parameters (j≤L^.68, z≈XL^−.005). Otherwise a reader
   attributes the distinct-z count to THREE's own minima.
3. **§6, ".1433".** This number is unsourced: nothing in z130–z132 produces it. Cite where a two-drop cost of .1433 arises,
   or delete the sentence. As written it reads as a near-miss supply.
4. **§3 "Details" / §6.** Say explicitly that the SIDESTEP adaptation bullets (new S, R, shortened columns) and the COVER
   arc with all ⌊w⌋ primes are asserted, not re-derived in full. Review owed.

## 3. Optional

* At the actual supply, r≈2.2 does slightly better than r=2: θ+B=.9596 at t=.7813 (r≈2.25) and .8562 at t=1 (r≈2.15).
  You could note that the rows are illustrative, and that the r=1.43 and r=1.8 rows are within 10⁻⁵ of optimal for §6.
* The r=1.43 cap margin is only .0105. Mention it, because the row cannot move much lower (the cap fails below r=1.3095).
* "Dirichlet GRH (external Lean check reported …)": for a reader of only this note, also add "GRH remains an assumption".
* §0 Result: "distinct last minimum debts" means one per level k=(p+4eu²)/n. Spell out that distinctness is over z, and that
  e is not uniquely recovered from z.

## 4. Debate points (no change required)

* *Is the γ>.7726 count worth stating?* It is X·p^{−o(1)}, versus the trivial X·exp(−L^{1−o(1)}). The gain is real but
  only in the subexponent. The note already says it is not an inverse log density. The substantive content is (3), whose
  magnitude-independent repeat bound is sound, plus the clean reduction of §6.
* *Profiled vs unprofiled.* The profiled row is the only one usable at the actual supply, and it rests on MANY's exact
  quotas holding on the same M_g. I checked that interface (Z₀ above the cutoff, bands outside M_g, common deletions
  fixed beforehand). The unprofiled row needs θ≤.1456, far below any available supply.
* *Falsifier of §6 as a programme.* The actual supply misses by .36 in exponent (θ+B=.861 vs .5). Even with (10), the
  fourth move needs a two-drop supply at θ≤.2154. Nothing in the campaign approaches that; the gap is 2ℓ−1=.386 from
  MESH's profile cost. So §6 is a conditional target, not a near-term route. The note says so ("does not fit").

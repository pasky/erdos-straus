# Hostile cross-lab review (Opus) — z87 SIBLINGS R2b supplement (final)

**Assigned range:** `8d0ddf867..eaaa66903`, a single commit `eaaa66903` ("force neutral returns, then amplify their
multiplicities and bound the orbit"). I read it with `git show`/`git diff` only. The scripts ran from a scoped
`git archive eaaa66903` export in `/tmp/rv3`, holding the z87 scripts, the z86/z85 engines and the needed `data/`
inputs. My worktree is unchanged except for this file.
**Prior reports:** `REVIEW_SIBLINGS_OPUS.md` (R1) and `REVIEW_SIBLINGS_R2_OPUS.md` (R2a).
**Changes:**
* §0 Scope and Review lines rewritten.
* Small fixes in §§1A, 2, 3, 6 and 8.
* §§9–10 new.
* `z87_siblings_repair.py` gains two asserts.
* `z87_siblings_neutral.py` is new.

**Verdict:**
* §9 (forced two-payment transfer; F=q neutral exception): **ACCEPT, PROVED (elementary)**.
* §10 (D odd; no small divisor of D; mod-4 rigidity; amplification X·K₀ⁿ|U; the ℓ|h and primitive-root restrictions; orbit
  parity and the bounds e≤2√(2h), e≤6√(h/2)): **ACCEPT, PROVED (elementary)**.
* §10 self-attack examples: **ACCEPT, CERTIFIED** (independently replayed).
* Scope: these are method-relative necessary conditions for a "stall", not conditions on ES failure. The note says so.

All earlier required and optional fixes are applied (§4 below). **There are no required fixes.** Optional wording items
are in §5.

## 1. §9 — line-by-line check
* **Range.** For R≤a≤A=⌊√p/(4Y)⌋ the row (Y,a) beats the entry rank, since aY≥Rqh≥2Rq. The budget gives p≥16a²Y².
* **Defect g.** (g,Y)=1, because ℓ|Y and ℓ|(p+Y)/a would give ℓ|p. So a negative g satisfies g>q.
* **Pivot h at z=ag.** h|Y|p+z (ESCAPE identity) and h is positive, so the pivot is legal. hz>aY ⇔ g>q.
* **Positive F.** Pay to w=hF. Then z|p+w, so pivot z (or g|z) is legal at w. Pivot g gives a record iff F>a, which is the
  stated choice.
* **Negative F with F>g.** Pivot a at w gives a record iff ahF>ahg.
* **Negative F with q<F≤g.** hF<z because h<R≤a, so pivot 1 at z has defect exactly hF. This loan pays to the same w, and
  pivot a beats the Y-record iff hF>Y ⇔ F>q. Only F=q is left.
* **Rank errors.** t∈(p/(by),p/(by)+2] is correct. The comparisons are "by successive integers": the drop from product
  P·u to P·u′ with u′≥u+1 is ≥p/(P·u(u+1)). This gives ≥p/(ahY²)≥16a/h>16 in all three transitions, including ahg→ahF with
  F>g, where F can be as large as z. On the positive branch the gap is ≥p/(ahg(a+1))≥8q.
  I first worried that F≈z would break the margin. It does not: the successive-integer bound depends only on g, not on F.
  All products are ≤a²Y², so the ranks are ≥16.
* **Neutral exception F=q.** p+hq≡0 (z) gives z|p+Y. The converse also holds, since h is invertible mod z (ℓ|h, ℓ|a ⇒ ℓ|p)
  and q<z. Then Yz | p+Y+z, which yields the τ-equation. Both endpoints are negative, so χ(Yz)=+1, and by
  `FOREST_DEEP_ASTRA.md` Thm 2.1 no slot is divisible by 4.
* **Rejection at the plants.** I computed (−1261/389)=+1 and (−81541/53617)=+1 independently. So g|p+Y would force χ(g)=+1,
  a contradiction. The budget holds: A≈77,000≥82 at 1.5·10¹⁷, and trivially in the §2 pattern.

## 2. §10 — line-by-line check
* **D even ⇒ pivot 2h.** 2h|YD and D≡−1 (z) with z odd give the defect (q+z)/2<z, and (q+z)/2>g ⇔ a≥2. A negative payment
  is repaired by pivot a. The 2h row beats the Y-record because 2g>q. All products are ≤2a²Y², so the gaps are ≥8a/h.
* **Small divisor 1<d<min(q,ah) of D** (budget aq≤A).
  * The defect at hd is F=(q+mz)/d with 1≤m<d. Existence uses gcd(d,z)|gcd(D,z)=1, and m=0 is excluded by d∤q.
  * F>g forces ma>d (ma=d would make F=q/d non-integral), so F−g≥(q+g)/d>g/d.
  * F<g forces d>a. Pivot d then has defect hF<z, and hF−g≥(hq+g)/d since hma≥ha>d.
  * Both pivots beat the Y row (dg>q, and dg>qh because d>h).
  * In both cases the rank of the next pivot a is ≤⌈dt/(d+1)⌉, and t>p/(qhz)≥16aq²>d.

  Correct.
* **Mod-4 rigidity (needs 2R≤A).**
  * Y and z both odd ⇒ D even, which is excluded.
  * 4∤Y and 4∤z by Thm 2.1. Y≡2 with D odd ⇒ z≡1.
  * z even with Y≡3 ⇒ C even, so 2R|p+Y. The 2R defect is (g+Y)/2 (Y odd), so the new state R(g+Y) is divisible by 4.
    That contradicts neutrality (Thm 2.1) or gives a transfer. The note compresses this step; it is correct.
* **Parity v≡g (4) at a=Rg^{2j}.**
  * Y even: the same z-argument applies.
  * Y≡1: the endpoint a·v=2w with w odd. FOREST (2.2) with a=1 and β=0 gives (uv/n)=ε(p)ε(Y)(−1)^((w−1)/2). ε(p)=1 because
    p≡1 (8) in 𝔐, which the note uses without stating (O1).
  * a/2≡R/2 (mod 8), since g²≡1 (8).

  Correct.
* **Second negative factor X.**
  * ds≡−U≡g (Y) gives X=g+mY with 0≤m<d.
  * m>0 because d<q<g.
  * (X,g)=1 because g is prime and m<g.
  * χ(X)=−1 because the Rd row is stalled.
  * X|U because the Rd state Rds divides p+Y (neutral).
* **Amplification induction.** K₀=gv≡1 (Y), so pivot RK₀ⁱ has defect g. Its stall gives g|U/K₀ⁱ. Coprimality gives
  gX|U/K₀ⁱ. The pivot RK₀ⁱgX has defect 1/X≡v. Its stall gives χ(v)=−1 and XK₀ⁱ⁺¹|U.
  Budget: RK₀ⁱ ≤ RgXK₀ⁱ⁻¹, because X≥g+Y>v (X≡g, X≠g).
* **ℓ|h bullet.** (p+zK₀ⁱ)/Y ≡ D+izH (mod ℓ), with zH invertible unless ℓ|H. So the first ℓ indices would hit 0 mod ℓ.
  Since ℓ≤h<min(q,Rh), this is excluded.
* **Primitive-root bullet.** Correct as a fixed-p divisibility statement, with no equidistribution. The R·X family
  variant is correctly conditioned on its own size and unit hypotheses.
* **Orbit parity.** ord_Y(g)=ord_h(g) because g≡1 (q). For odd e, Rv^{e−1} is a positive pivot dividing RU with defect
  g^e≡1: an actual word. For even e the pivots Rg^{2j} have defects that run over the odd powers, giving k_j≡k (4).
* **Orbit bound.**
  * m odd: 4∤Y, so h≡2 (4) when h is even, and reduction mod m is faithful on (ℤ/h)^×.
  * The coset g⟨g²⟩ has e/2 elements.
  * Parseval over the e/2 frequencies cH with equal |S| gives |S(c)|≤√m for every unit c.
  * The affine map (x−1−qr)/(4q) is invertible mod m (m odd, q∤m) and puts the set at integers in an interval of length
    <h/4.
  * h odd: the arc is <π/2, the real parts are >1/√2, so e<2√(2h).
  * h even (m=h/2): the arc is <π. With cosθ−½cos2θ=½+c(1−c)≥½ and |S(1)|+½|S(2)|≤(3/2)√m, this gives e≤6√(h/2).
    Frequency 2 is a unit because m is odd.

  Correct.
* **Sanity brute force** (not a proof): for q∈{29,97,1117}, h<60 with 4∤qh, and all g≡1 (q) of even order whose odd
  powers satisfy the k_j≡k (4), k_j≠0 condition, there are no violations of either bound.

## 3. Examples (CERTIFIED) — independent replay
I wrote my own code (`/tmp/rv3/ind3.py`): Euler criterion at the primes, its own row arithmetic, and a `Fraction` check
of the face.
* **p=1756045059051925849.**
  * (q,R,h,Y)=(29,10,9,261) and g=59.
  * z=590 divides p+Y, and the h-pivot defect at z equals q (neutral). D is odd with no factor <29.
  * 19|C, the Rd defect is 113, and X=2147≡g (Y) is neutral with X|U.
  * a=RXg=1266730≤A=1269308, and the defect equals v=146. v is positive and 4|av.
  * The escape via pivot Y at av has rank 36379627 < 5311425473.
  * This matches the note.
* **p=20782308727712123273926729.**
  * (29,14,5,145), g=59, e=2, v=g, K₀=3481 and (K₀−1)/Y=24.
  * X=1219. The four amplified pivots (≤A=7859934058) are neutral with defects 59, and X·59⁴|U.
  * The Rd state's D has the factor 3. The row (17066,3) beats its cap with positive defect 5737, giving 17211≡3 (4). The
    window face completes exactly (14 divisor hits).
  * Since 5∤24, the ℓ|h bullet excludes a persistent stall of this configuration at large p. Correct as scoped.
* The lane `z87_siblings_neutral.py` and `z87_siblings_repair.py` replay green from the archive. The repair script's new
  asserts (gcd(divisor,y)=1 and 4D+1≡0 mod y) pass.

## 4. Earlier fixes — verified in `eaaa66903`
* **R1-O1:** the ge<h justification is added in §1A.
* **R1-O2:** χ(Q)=−1 is now derived as χ(qQ)=χ(R)=+1. This is cleaner than my residue argument.
* **R1-O3:** (p+1)/2 is dropped for d>1.
* **R2a-R1 (required):** §0 Scope now separates the unamended-rule traps (§§1B, 2), the §§6–8 labels, the CONDITIONAL
  replant, and §§9–10. Done.
* **R2a-O1:** "at least halves" wording applied.
* **R2a-O2:** the hypothesis now reads By<p.
* **R2a-O3:** script asserts added.
* **R2a-O4:** the dependency sentence is added in §8.
* **R2a-O5:** Dirichlet is noted.
* **Not applied (optional, master file):** the WAVES z86 line still says "§7 target" (R1-O4). It is outside this commit.

## 5. Optional
* **O1.** §10 parity bullet: state that ε(p)=(2/p)=1 is used (p≡1 (8)).
* **O2.** §10 first bullet: spell out that the 2R defect is (g+Y)/2, so the paid state R(g+Y) is divisible by 4.
* **O3.** §0: the Label and Result lines still list only the R1 labels. Consider adding "PROVED (elementary, §§6, 9–10);
  CONDITIONAL on H (§7 replant)". After this report, update Review to cite the R2a/R2b reports.
* **O4.** §10: the "At any stalled a=Rg^{2j}" bullet presupposes g^{2j}|U, which comes from the amplification paragraph
  below it. Add a forward reference.

## 6. Not checked
* The construction of the two example primes (only their stated properties were checked).
* The asymptotic size thresholds beyond the displayed inequalities.
* Any rule variant outside the K=1 negative-payment convention.
* Priority outside the repository.
* Lean (none claimed).

**Independent coverage:** all of §§9–10 by hand; the reciprocity rejections at the plants; both examples; a brute-force
sanity check of the orbit bound. **Lane replays:** `neutral`, `repair`.

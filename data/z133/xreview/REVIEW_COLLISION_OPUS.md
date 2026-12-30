# Hostile cross-lab review: z133 COLLISION (Opus)

Target: `notes/z133/COLLISION.md` at `c32372b92` (the commit's only change relative to `64dabdfcc`; it adds no scripts or data). Sources read at `64dabdfcc`: TAIL §§1–6 (§§7–8 skimmed), HUB §§1–6, CHARGE §3, MANY §1 (bands), MESH §4 (moment interface), LIT_SCOUT §2.
Reviewer: Claude Opus (author lab: GPT/Astra), independent, hostile.

**Verdict: ACCEPT-WITH-FIXES.** The §1 pool lemma (2) holds as an upper bound for any weighted family of shape (1), relative to Dirichlet GRH and an adaptation of HUB §3 (3) that is sketched rather than re-derived. I found no mathematical error. The required fixes concern the label wording and how §0 is scoped against TAIL (10) and HUB §6. There is no CLAIMED proof of ES and no major flaw.

Triage: I agree with **NULL** (a method lemma; WAVES line only). STATUS delta: none. Nothing here bears on a STATUS row.

## 1. What the note claims, restated

For any nonnegative weights with at most one unit per b on tuples (1) the following holds. The tuples are: b∈(X,2X), s≤L, a prime r∈(L^α,2L^α] dividing s, d|b from a list of L^{o(1)} values, g=rd, c∈V, and n=4bs−1=PAq dividing F_g(c), where P has exactly j₀ primes per block, A has one prime per band and q≥X^.9 is prime. After deleting O(X L^−10) mass, the pooled weight R(c)=∑_g R_g(c) satisfies

  ∑_c R(c)² ≤ M L^{α+o(1)} + X L^{K−α+o(1)},   K = max_y [2(H_1(y)−1)−D(y)] < .58046.

At M=X L^{−.134} and α=.357 this gives X L^{.22346}, below the budget .5−2·.134=.232.

## 2. Line-by-line checks

**Arithmetic transfer: correct.** g=rd divides bs because r|s and d|b. Since 4bs≡1 mod n and (g,n)=1, we get p+4gu²≡(c²+4pg)/(4g)≡0 mod n. Because p≡1 mod 8 (all six classes mod 840 are 1 mod 8) and n≡3 mod 4, k≡3 mod 4. Further n·x=bs(p+(bs/g)c²) with (n,bs)=1, so x=bsV′ and (u,x/g)=(bs/g)(c,V′)=bs/g. Hence the credit is bs and the debt c; (V′,c)=1 because p∤c.

The CHARGE §3 (2) hypotheses check out with R=gu²=p^{.2+o(1)}, x/k≤p^{.05+o(1)}, W=c≤p^{.05}, k≥p^{.95−o(1)}; both left sides are ≤p^{.7+o(1)}. g is squarefree because d is squarefree and prime to r. The lock also needs W>1, which holds.

*Replayed:* 3,000 random toy lifts with p≡1 mod 8 up to 10⁹, r∈{3,…,13}, r|s, d|b, and all roots c of n|c²+4pg. All of k∈ℤ, k≡3 mod 4, x=bsV′, the gcd, the credit and the debt check out. I also brute-forced the minimum debt over all G|x, d|x/G, h≤c, both T, in 40 toy cases (p~10¹⁶) where the CHARGE (2) inequalities hold. The minimum equals c in 40/40.

**Pointwise bound (4): sound as an adaptation of HUB §3 (3).** I checked the interface, not a re-derivation:
* Unit class. r|s gives n≡−1 mod r, so P≡−(Aq)^{−1} mod r, and (Aq,r)=1 since every prime involved is ≥L^{10⁹}. HUB uses only the modulus in the pivot step and only the root count ρ_g(l)≤2 in the CRT weights, so replacing the modulus g by r|g changes nothing. This is the note's point, and it is right.
* Brun–Titchmarsh. Applied in a class mod r on unit log-intervals with lower end ≥L^{10⁹}≫r²≈L^{.714}, it saves 1/r=L^{−α} per pivot. The adjugate gives ≤n! classes. The summation by parts ∑r′_i(e_i−h_i)≤r*Δ and the block-boundary loss n·max h_i=o(nw) carry over because h=(1−w^{−.02})/⌈w^.1⌉→0.
* Multiplicities. Each of the following is L^{o(1)}: q (≤23, since F_g(c)≤X²²), A (binom(100w,K)), the dyads (O(w)), s per n after the ω-deletion (exponent-vector count o(w) in log), and the profiles ((100w)^{w^.1}).
* Exceptional c. These are charged through the divisor second moment ∏(1+6/l)≈L⁶ and Cauchy: per g, L^{O(1)}(X L^{−100}·X L⁶)^{1/2}. Summed over ≤L values of g this is ≤X L^{−10}. Correct.
* List costs. MANY's bands are (exp(w_i),exp(2w_i)] with w_K=exp(w^.7)·16^{w^.3}, inside the medium range. So all O(w)-prime lists have product X^{o(1)}, and the "X^{o(1)} list and modulus costs" claim holds.

**Profile inequalities: correct.**
* I verified symbolically and to 10⁻⁴⁰ that H_a(y)−1=D(y)−D(a)−D(y−a). This gives Δ≤I.
* The derivative of 2(H_1−1)−D is log y−2log(y−1), which vanishes at y²−3y+1=0, so y=(3+√5)/2. There K=.580457638869… < .58046. ✓
* A grid over a∈[.95,1], y∈[a,a+200] stays below K. The maximum is at a=1; the derivative is negative for y>10, so there is no escape at large t_i≤100N.
* 2Δ≤I+K follows by summing on the maximizing prefix (width ≤1) with D≥0 on the suffix.

**Pooling (5) and (2): correct.**
* Disjoint roots. For distinct g,g′ the roots are disjoint at every block prime l, because l|4p(g−g′) is impossible with 0<|g−g′|≤2L^{α+.1}<L<l and l≠p. This is the reason α<.8.
* Off-diagonal bound. (#g)²·X L^{−2I}≤X L^{α−I}·L^{α−I}, and α−I<0 on heavy profiles.
* Heavy term. L^{2(Δ−α)}·X L^{α−I}=X L^{2Δ−I−α}≤X L^{K−α}.
* Light term. #g·L^{o(1)}·M=M L^{α+o(1)}.
* Arithmetic: −.134+.357=.223; .58046−.357=.22346; distinct c ≥ M²/∑R² = X L^{−.49146}. ✓

**Labels and inputs.** GRH is genuinely needed, for the block masses hw+o(w) of F_g at primes up to p^{o(1)} with conductor ≈pg. Under this campaign's convention it counts as an input (Lean-checked Dirichlet GRH, LIT_SCOUT §2) and it is named. The upper bounds in (4) use only ρ≤2 and do not need it.

**Falsifier screens: adequate.** An upper bound on repeats cannot be refuted at odd squares, composites or restricted families. F2's "give the Jacobi sign" is irrelevant to an upper bound but harmless.

## 3. Hostile challenges and how they resolve

1. **"Enough for TAIL (10)" overstates the relevance (form).**
   * TAIL (10) concerns a different level: the fourth move at z with variable-column corrections e|c of size up to exp(wL^t).
   * To use (2) for a further strict move from c, one also needs a TAIL (9)-type exceptional-set bound |E|≤X L^{−1/2+δ′} at V. That bound is itself a conditional analytic adaptation (TAIL §6).
   * The Cauchy margin is .5−.22346−.268=.00854, so δ′<.0085 is required.

   The note says "changes the supports, not an estimate for TAIL's actual (10)", but §0 should say all of this explicitly.
2. **The input cost .134 has no supply, not even a conditional one (form/scope).**
   * .134 is HUB §6's rate, conditional on (5) there. HUB §6 supplies corrections g|D from a fixed L^{o(1)} list, with s∈(z/2,z] and z≈L^{.69}.
   * It does **not** supply (1) with a multiplier prime r|s of size L^{.357} built into the correction and split for −prd at every label prime.
   * So (1) at θ=.134 is open even conditionally. §0's "No supply at this cost asserted" is literally true, but a reader can stitch HUB §6 to it.
3. **Thin window (substance, to record).** Optimizing α=(K+θ)/2 gives exponent (K−θ)/2. This beats .5−2θ iff θ<(1−K)/3=.13985. At θ=.134 the admissible α window is (.34846,.366). Any input loss above about .0058 in θ (for example the TAIL §3 δ, a sparser r-supply, or rounding) kills the conclusion.
4. **Is the light term an artifact?** It is the trivial bound: L^α corrections per c, each of weight L^{o(1)}. It cannot be removed without information about how many of the r actually occur at a common c. The note's "Limit" paragraph correctly says this blocks large correction menus such as TAIL's e. No error here.
5. **The HUB §3 adaptation is not a citation.** HUB's statement has a different range ([L²⁰,exp(L^S)]), two bands with quotas a_j<1, a b-progression, and the modulus equal to the correction. Here there is one band with a→1, the range [L^{10⁹},exp(L/e^{w^.98})], the interval V, and the modulus r≠g. I checked every place where these differences enter (above) and found none that breaks. Still, the label should say "adaptation (sketched)", as TAIL's label does.

## 4. Required fixes

* **§0 Label.** Replace "PROVED internally relative to" with the standard "PROVED (rel. …)". Name Dirichlet GRH first. State that HUB §3 (3) is used through a sketched parameter adaptation (modulus r|g, quota a→1 on TAIL §2's range, interval V), not as a direct citation.
* **§0 Result.**
  * Add that a further move from c would need a (9)-type exceptional bound at V (conditional) with δ′<.0085.
  * Add that HUB §6 does **not** supply (1), because r|s of size L^{.357} differs from the fixed list g|D. (1) is therefore open even conditionally at θ=.134.
* **§1, after (2).** Record the general threshold: optimal α=(K+θ)/2, valid iff θ<(1−K)/3≈.13985, with window (.34846,.366) at θ=.134.
* **Review line.** Update on integration.

Optional:
* §1 Proof. Move the divisor second-moment charging paragraph before the first use of "exceptional c". Define R_g(c) explicitly as the sum over all tuples with that (c,g).
* F2. Drop the Jacobi-sign remark.

## 5. Coverage

**Checked:**
* All of §0 and §1 line by line.
* The arithmetic transfer: algebra plus 3,000 toy lifts.
* The CHARGE lock: 40 toy brute-force minima.
* The profile identity, the constant K and its uniformity in a.
* All exponents, the window and the threshold (mpmath, 40 digits).
* Disjointness and size conditions.
* The interfaces to HUB §3, TAIL §§2,4, MANY bands and CHARGE §3.

**Not checked:**
* An independent re-derivation of HUB §3's n-row pivot moment or MESH §4.
* The GRH prime-twist block masses and Bonferroni/CRT rounding beyond order of magnitude.
* MANY's band masses beyond location and O(1) reciprocal mass.
* The TAIL §6 (9) adaptation.
* Any supply of (1).
* Priority.
* Any asymptotic-scale numerics (the statement is ineffective).

Scripts were run in a scratch mktemp dir (mpmath, sympy; under 90 s, ulimit 2 GB) and are not committed.

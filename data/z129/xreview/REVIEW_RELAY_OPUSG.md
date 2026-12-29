# Hostile cross-lab review of z129 RELAY §5 (commit `adb193adb`) — Opus

Reviewer: Claude Opus (side agent z129-rrelayg). Author: Astra. Object: `notes/z129/RELAY.md` at `adb193adb`; diff
`f684a1d91..adb193adb` = the §0 "Result (§5)" paragraph plus the new §5 (33 lines). The diff contains no scripts or data.

**Verdict: ACCEPT-WITH-FIXES** for §5. The fixes concern form and scope. I found no mathematical gap in §5's arithmetic,
its exact compatibility at a nonunit diagonal, its conditional mean or its sorted-order sharpness. §5 inherits the unreviewed
§§2–3 analytic machinery, so it stays **cross-review owed** for that part (see "Coverage").
Proposed triage: **RECORD-candidate (structural almost-all), not HEADLINE**. If §4's row is promoted, merge §5 into it as
one clause. Otherwise use FRONTIER/WAVES only. No CLAIMED proof of ES is involved. Nothing here bears on pointwise ES.

## 1. What §5 claims (restated precisely)

Take odd M with (M,p)=1. A unit triple (X₀,Y₀,Z₀) mod M is *admissible* if 1/X₀+1/Y₀+1/Z₀≡4/p. Suppose 0<α<3. Then
for every prime p in an interval of length H, except at most O(H exp(−U^{(3−α)/4−η})) of them (U=log H), every admissible
triple for every 1<M≤U^{α/2} is the residue triple of the sorted denominators (x<y<z) of some Type II solution. This holds
for all odd primes, with no p≡1 (4) restriction. The *least missed modulus* is the least M for which some admissible
triple is not attained. In prime probability it is (log p)^{3/2+o(1)}, both for Type II solutions and for all solutions.

## 2. Line-by-line audit of the arithmetic

All of the following was checked by hand, and the key steps were also replayed (§4 below).

* **(5) with d=a, D=A=1.** The cleared identity 4GdCj = pj + C + d is equivalent to Cm = pj+d. This holds because
  p≡−4Gd² (m) implies pj ≡ −d·4Gdj ≡ −d (m), so C is integral automatically. Then 4x = 4Gd(pj+d)/m = p+k with
  k=(p+4Gd²)/m. y = pGdj = p(m+1)/4. Sorted order x<y<z holds since x<p<y and z/y = C/d > 1. The last step uses
  C = x/(Gd) ≥ p/(4Z^{.04}) > d. The solution is Type II (p|y,z; x<p). **OK.** k need not be 3 mod 4, so the
  construction works at every odd p, as the note says.
* **No triples at even M.** Mod 2, units give 1+1+1 ≡ 1 ≢ 0 ≡ 4/p. **OK.** This matches the §4 admissibility rule at 2.
* **y ≡ Y₀ ⇔ m ≡ m₀ := 4Y₀/p−1 (M).** **OK** (M is odd).
* **w-classes.** w ≡ m₀ (M) with (w,nM)=n is equivalent to w/n being a unit mod M. Write w = m₀+tM with t mod n, and
  let l^e‖M, l^v‖n.
  * If v<e, then m₀/n is an l-unit and l | M/n, so every t works.
  * If v=e, then M/n is an l-unit, so w/n runs uniformly mod l, and a fraction 1−1/l of the t work.

  The count therefore lies in [φ(n), n]. **OK** (replayed by enumeration).
* **m ≡ w (nM).** We have m = n·s₀r, and s₀r ≡ w/n (M) gives m ≡ w (nM). **OK.**
* **Integrality of k.** n | w | wk₀ ≡ p+4Gd² (nM), s₀ | p+4Gd², and r | p+4Gd². Here n | M, (s₀,2M)=1, and r>Z is
  prime, so the three are pairwise coprime and m | p+4Gd². **OK.**
* **k ≡ k₀ (M), including the case where m is a nonunit.** Write m = n m′ and w = n w′ with m′ ≡ w′ (M) a unit. Then
  km ≡ wk₀ (nM) gives km′ ≡ k₀w′ (M), hence k ≡ k₀. This is also *necessary* given m≡w (nM), since
  (k₀+tM)(w+unM) ≡ k₀w (nM) because n|w. So (7)'s first test is the exact compatibility condition and not merely a
  sufficient one. **OK.**
* **x ≡ X₀.** This follows from 4x = p+k ≡ 4X₀. **OK.**
* **z ≡ Z₀.** The cleared equation reads z(4xy−p(x+y)) = pxy. Its coefficient is ≡ pX₀Y₀/Z₀, a unit by admissibility,
  so z ≡ Z₀. **OK.** The note's wording ("unit up to multiplication by units") is garbled; see Fix 4.
* **G-class is a unit.** m₀k₀ − p = 16X₀Y₀/p − 4X₀ − 4Y₀ = 4(4X₀Y₀ − p(X₀+Y₀))/p = 4X₀Y₀/Z₀. So G ≡ X₀Y₀/(Z₀d²)
  mod M, and mod nM it is a unit because nM and M have the same primes. **OK.** The nonunit-diagonal case is consistent:
  if l | m₀, i.e. 4Y₀≡p (l), then admissibility forces Z₀≡−X₀ (l), and indeed 4X₀Y₀/Z₀ ≡ −p (l).
  The sub-case l|k₀ (also 4X₀≡p) is admissible too, with 1/Z₀≡−4/p, and needs l² | p+4Gd². (7) handles it with no
  special treatment (replayed).
* **The r-class is a unit class mod 4GdM.** w/n and s₀ are units mod M, −1/s is a unit mod 4Gd, and (M,4Gd)=1.
  **OK.**
* **Conditional mean.** Σ_w Σ_{G≡·(s₀nM)} 1/G · 1/φ(4GdM) · Σ_{a,s₀} 1/(as₀) ≍ #w · L/(s₀nM) · 1/(dM) · …, which gives
  ≍ L³/M² up to (log L)^{O(1)}. The #w ∈ [φ(n),n] cancels the 1/n from the G modulus. "Not paying twice for n" is
  **correct.** The upper bound holds for arbitrary digits (at most one eligible G-class; BT). The lower bound holds at unit
  digits with the request admissible. The moduli satisfy s₀nM ≤ Z^{.002}·M², which is ≪ V ≥ Z^{.01}, so the §2 elementary
  squarefree count still applies.
* **§3 exponent bookkeeping with D→M²≤Y.** b ≍ L³/(M²(log L)^B) ≥ U^{(3−α)/4−o(1)}, and J = U^{(3−α)/4−η}.
  J·Λ_max/b² ≲ J·Y·(log)^{3B}/L³ = U^{−η+o(1)} → 0 and J²/b² → 0, so Markov gives e^{−3J}. The transfer error is
  Z^{O(J)}/H with J log Z = U^{1−η} = o(log H). **OK** (same as for §4).
* **Disjointness at fixed r.** 4Gd² < Z < r, so p mod r recovers 4Gd². G is squarefree and prime to d, so G is the
  squarefree kernel and d follows. s < 4Gd is recovered from sr ≡ −1 (4Gd). Then n = gcd(s,M) because (s₀,M)=1, and w ≡
  m (nM). **OK.**
* **Periodicity.** The small tests depend on p mod nM·s₀, which divides s₀M². The r-conditions do not involve p. **OK.**
* **Sharpness, sorted order.** For each X₀ mod l at most one unit Y₀ is excluded (where 1/Z₀ would vanish), so there are
  ≥ (l−1)(l−2) admissible triples. This was checked exhaustively for l ≤ 13 and all p mod l. Each sorted solution gives at
  most one triple (none if some denominator is divisible by l). By Elsholtz–Tao Thm 1.1 (average f(p) ≪ log³p·log log p)
  and Markov, almost all p have ≤ V^{3+ε/4} solutions, which is < (l−1)(l−2) for l ≍ V^{3/2+ε}. This works for sorted
  or ordered counting, either type. Since "all ⊇ Type II", the bound LMM_all ≥ LMM_II gives the lower bound for both
  versions, and the Type-free upper bound covers both. **OK.**

  Existence of the least missed modulus at fixed p comes from the finiteness of the solution set. **OK.**
  **"(log p)^{3/2+o(1)} in prime probability"** follows with H=X on dyads and α↑3. **OK.**

## 3. Stress points and challenges (debate)

1. **Does the index set depend on p?** m₀, n and k₀ are functions of p mod M, so the main formulation "s = n s₀ with
   n=gcd(m₀,M)" uses an index depending on the input. The note's parenthetical alternative (list all n|M and test
   n=gcd(m₀(p),M) as part of the small test) is the formulation that is literally compatible with §3. There the index
   list is fixed and the eligibility is a small-digit test. Disjointness survives because n = gcd(s,M) is recovered from
   r. This is not a gap, since §3 conditions on the small digits anyway. The text should still make the list-all
   variant primary (Fix 3).
2. **"multiplicity enlarged by at most n (a log power)".** n ≤ M ≤ U^{α/2} = L^{2α/(1+α)} is a *power of L*, not of log L.
   Counting the n|M choices as well, the multiplicity is ≤ n·τ(M). This is harmless because BV saves L^{−A} for every A,
   the same absorption §4 already invokes ("polynomial-in-L costs"). But the sentence as written is false (Fix 3).
3. **Hidden local obstruction for Type II at small M?** Would a falsifier be a residue triple that Type II never hits for
   structural reasons? The construction excludes this for all odd M, and the replay found no failure on 2686
   nonunit-diagonal requests (including m₀≡0 mod M up to M=225). An empirical least-missed-modulus table at p≈10³–10⁴
   (below) shows small values 3–7. This is consistent with the coupon-collector scale M² ≈ #solutions, with no anomaly.
   It is EVIDENCE only, and no asymptotic constant is implied.
4. **Strength relative to known results.** As an ES-existence statement, §5 is *weaker* than Vaughan's almost-all bound
   (exceptions ≪ X exp(−c log^{2/3}X)). The exception rate here is exp(−(log H)^{(3−α)/4−η}). Its content is the
   completeness of the local residue distribution at the sharp 3/2 scale, the residue analogue of §4's valuation height 3.
   This is an interesting structural record about solution sets. It is not progress toward pointwise ES and does not
   improve the ES exceptional set. The note's §0 does say this for the graph, but the §5 paragraph does not (Fix 1).
5. **Priority.** I know no published theorem that all admissible residue triples are attained to scale (log p)^{3/2}. The
   heuristic is folklore-level (Elsholtz–Tao count ~ log³p solutions versus ~M² triples). The literature was not searched
   in this review, so the note should say "no priority claim; literature unchecked".
6. **Sorted versus unordered.** Unordered counting changes only a factor of 6 and leaves the exponent unchanged. Ties
   x=y in the all-solutions version still give one triple. No issue.

## 4. Independent replays (all in `mktemp -d` scratch `/tmp/relayrev.9BJN`, uv, `ulimit -v 2000000`, one process, <90 s each)

* **`sec5.py` (construction replay).** Each request is a random odd M ∈ {3,…,225} (prime powers and composites), a random
  unit p mod M, and an admissible (X₀,Y₀), with 60% forced to a nonunit diagonal gcd(m₀,M)>1. For each request the
  script:
  * enumerates the w-classes and asserts φ(n) ≤ #w ≤ n;
  * picks a and s₀ (coprime to 2M and to each other) and a lift of p mod nM;
  * solves the G-class from (7) and asserts it is a unit mod M;
  * chooses a squarefree G in that class, coprime to 2Mas₀;
  * finds a prime r satisfying both r-congruences of (7), and then a **prime** p > 10⁶ by CRT in the required classes
    (p mod nM, p mod s₀, p ≡ −4Gd² mod r);
  * builds x, y and z from (5) and asserts integrality, 4xyz = p(xy+yz+zx), 4x = p+k, x<y<z and
    (x,y,z) ≡ (X₀,Y₀,Z₀) mod M.

  Result: **3246 instances tested, 2686 with nonunit diagonal, max n = 225, 0 failures.** The script also checks that
  admissible triples mod 2 are impossible, and that the count is ≥ (l−1)(l−2) for l ≤ 13 and all p mod l.
* **`lmm.py` (EVIDENCE).** All sorted solutions were found exactly (divisor method on (ay−b)(az−b)=b², verified against the
  equation), followed by the least missed modulus (all / Type II):
  1009: 19 sols → 5/5; 2017: 27 → 5/3; 3001: 42 → 5/5; 4001: 72 → 7/5; 6007: 74 → 5/5; 8009: 53 → 5/5; 9001: 39 → 5/5;
  12007: 136 → 7/5. These are not asymptotic and are used only as a sanity screen.

The scripts were not committed (the brief allowed only this file). The construction test is fully specified above and
takes about 100 lines to reproduce.

## 5. Coverage — what was and was not checked

* **Checked in full:** every algebraic step of §5, the w-class count, the G- and r-class unit property, the scale of the
  conditional mean, disjointness, periodicity, the §3 exponent bookkeeping with M² in place of D, the sharpness count and
  the type/sorting logic. I also re-derived the (5) identity and sorting from §4.
* **Spot-checked only:** the §2 BV/Cauchy error scheme. I checked the Σ T(q)E(q) ≤ (ΣT²/φ)^{1/2}(Σ φE²)^{1/2} structure
  with φE² ≪ E by BT, and the four-s V-moment idea. I checked the §3 centred-moment tail and the interval transfer at the
  level of exponents. I did **not** re-derive the maximal-endpoint BV statement on (Z,Z²], the uniformity of the
  squarefree sieve error O(√V τ(N)), or the centred-moment constant.
* **Not checked:** §§0–1's debt graph, CHARGE §3, the §3 adaptive continuation, and §4 beyond (5). None of these is
  needed for §5, except (5) and the §§2–3 inputs. External priority was not checked.

## 6. Required fixes (by location)

1. **§0, the §5 paragraph.** Add a separate `Label (§5)` line: PROVED rel. BV, BT, Mertens and the divisor bound (the
   §§2–3 inputs), with Elsholtz–Tao Thm 1.1 and PNT for sharpness. State that it is ineffective, does **not** depend on
   CHARGE, and makes no priority claim (literature unchecked). Add §5 to the `Triage` line (suggest RECORD-candidate,
   merged into §4's proposed STATUS row) and give a §5 STATUS-delta clause, or state "none".
   Scope it explicitly:
   * all odd primes in the interval (no p≡1 (4) restriction);
   * odd M with 1<M≤(log H)^{α/2}, 0<α<3 (even M vacuous; M=1 by §4);
   * almost all only;
   * no improvement of the ES exceptional set, which is weaker than Vaughan's.
2. **§5 title and first paragraph.** Define "nonunit diagonal": m₀ = 4Y₀/p−1 is a nonunit mod M, i.e. 4Y₀≡p mod some
   l|M, which forces Z₀≡−X₀ mod l. Readers will otherwise take it for a nonunit entry of the triple, which §5 excludes.
3. **§5 BV paragraph and the index definition.** Replace "multiplicity enlarged by at most n (a log power)" with
   "≤ nτ(M) ≤ M^{1+o(1)}, a power of L absorbed by BV's L^{−A}". Make the "list all n|M and test n=gcd(m₀(p),M)" variant
   the primary formulation, since m₀, n and k₀ depend on p mod M.
4. **§5 proof, the z-step.** Write z(4xy−p(x+y)) = pxy, with coefficient ≡ pX₀Y₀/Z₀ a unit by admissibility, instead of
   "whose z coefficient is a unit up to multiplication by units".
5. **Optional (Assessment).** In §5 add one sentence noting that the first test of (7) is also *necessary* given m≡w
   (nM), so the compatibility at a nonunit diagonal is exact. Also note that the sub-case l|k₀ (4X₀≡4Y₀≡p mod l) needs
   l² | p+4Gd² and is covered.
6. **Header (form).** The note's title and first §0 Result describe only the debt graph, while §0 proposes §4 as the
   headline. Retitle the note, or order §0 by triage.

## 7. Triage recommendation

* **§5: RECORD-candidate (structural, almost all).** If the §4 row enters STATUS §1D, append one clause there, e.g. "and
  every admissible unit residue triple mod M is attained in sorted order by Type II for M≤(log p)^{3/2−o(1)}, sharp
  (§5)". Do not add a separate row. If §4 does not enter, §5 goes to FRONTIER/WAVES only.
* Before promotion, a cross-model review of the §§2–3 analytic core (BV uniformity, squarefree sieve, moment transfer) is
  still owed for both §4 and §5.

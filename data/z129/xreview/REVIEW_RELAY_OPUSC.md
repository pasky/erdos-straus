# REVIEW_RELAY_OPUSC: independent hostile cross-lab review of z129 RELAY §4 (Opus, Claude lab)

Target: `notes/z129/RELAY.md` at `f684a1d91` (§4 added in `a25cbebb2..f684a1d91`, a note-only diff of 51 insertions with no scripts or data). Author lab: Astra (GPT). Reviewer: Opus, Claude lab, working in a separate worktree. I did not edit the note.

**Verdict: ACCEPT-WITH-FIXES for §4.** I found no mathematical error in the §4 theorem. The required fixes concern labels, triage, scope statements and notation (§5). **Triage: RECORD, not HEADLINE** (§4 below). This review checks only the parts of §§1–3 that §4 uses (§3 below). The §1 graph, CHARGE and the §3 adaptive continuation were not reviewed.

No CLAIMED proof of ES is involved. F(p)>1 at almost all p only re-derives almost-all ES, at a rate no better than the 3/4 record.

## 1. What §4 claims (restated)

For a prime p and a finite set S of primes l≠p, prescribe the valuation column `(v_l(x),v_l(y),v_l(z))` of the sorted denominators x≤y≤z at each l in S. A column is admissible if its maximum `e_l` occurs at least twice, and exactly twice when l=2. The height is `∏ l^{max(1,e_l)}`. F(p) is the least height of an admissible prescription that no ES solution meets. F₂(p) is the same with Type II solutions only, so F₂≤F.

The note claims two things:
* (a) In any H consecutive integers, F₂(p)>(log H)^α for fixed α<3, off the §0 exceptional count.
* (b) In prime probability, log F/log log p → 3 and log F₂/log log p → 3.

## 2. Line-by-line check of §4 (all by hand unless stated)

1. **Admissibility is necessary.** Multiply by `l^e` and reduce in Z_(l). If the maximum occurs once, the right side is a unit, while the left side `4l^e/p` vanishes mod l when e>0, and at l=2 always because of the factor 4. If it occurs three times at l=2, the right side is a sum of three units, which is 1 mod 2. ✓. *Replay:* I enumerated every solution of all 76 primes 5≤p<400 by the divisor method and checked every column at every prime dividing xyz, plus 2 and 3. There were **0 inadmissible columns**.
2. **Finiteness and existence.** ✓. One point is unstated: S=∅ is allowed and has height 1, so **F(p)=1 ⇔ ES fails at p**, and F₂(p)=1 ⇔ p has no Type II solution. Fix F3 asks for this to be stated, because it is what makes F an ES statistic and not a Type II artefact.
3. **The identity in (5).** `1/(GdC)+1/(pGdj)+1/(pGCj)=(pj+d+C)/(pGdCj)=C(m+1)/(pGdCj)=4/p`, using mC=pj+d and m+1=4Gdj ✓.
   * C is integral: pj+d≡−4Gd²j+d=d(1−4Gdj)≡0 mod m. No coprimality is needed ✓.
   * k=(p+4Gd²)/m≡−p mod 4, because m≡−1 mod 4Gd. Hence x=(p+k)/4=GdC ✓.
   * x<p and C>d (since p>Z^100) give x<y<z strictly. y,z are divisible by p and x is not, so the solution is Type II ✓.
   * G=Ag need not be squarefree: the identity never uses squarefreeness, and only g is squarefree.
   * **Nothing uses p≡1 (4).** I checked that the small tests of §§2–3 never involve p mod 4, so "any odd prime" is justified. The note should say this explicitly.
4. **Encoding.** v(g)=v(a)=v(m)=0 at l∈S, because g, a and s are prime to 6P and r>Z. With v(j)=v(J) and v(C)=v(B), this gives `(v_x,v_y,v_z)=(A+D+B, A+D+J, A+B+J)` in exponents.
   * Pairwise coprimality of D, B and J yields exactly the four admissible shapes: (m,m,m), and the doubled maximum in slots 12, 13 or 23. The positions are correct for sorted labels because x<y<z.
   * At l=2, (m,m,m) is excluded, so one of D, B, J carries the 2. This is what "admissibility forces 2|D" uses ✓.
   * A·D·B·J=∏l^{e_l}≤height, and P≤height ✓.
5. **Local j-counts.**
   * Unit lifts of r mod b₀l^v correspond bijectively to j mod l^v: all classes when l|b₀, and the classes with b₀j−1 a unit otherwise. This holds because r→r+b₀ moves j by the unit s ✓.
   * J-case: pj+d is a unit since l∤d. B-case: j is a unit, and b₀j−1≡−(p+4Gd²)/p, which is a unit by the g-restriction. That restriction is automatic at l|2A ✓.
   * (0,0,0) at 3 with 3∤b₀: without the g-digit, all three classes are forbidden. With it, −d/p≡1/b₀, so the class j≢0 survives ✓.
   * At 2 the "otherwise" case needs d even and j odd ✓.
   * The fraction bounds (1−1/l)/l^e … 1/l^e and ≥1−3/l are correct.
   * *Replay (residue brute force):* every admissible column at l=2 (f≤5), l=3 (f≤2), l=5 (f≤1) and l=7 (f=0), over unit digits p, g, a. When the note's g-restriction holds, some j class always realises the column: **0 failures in 37,260 configurations**, sampling 12 p-digits per case.
   * *Replay (end to end):* 400 random prescriptions at up to three primes from {2,3,5,7}, with exponents ≤2. Random a, g and j were taken, then a prime p≡−4Gd² mod m in place of m=sr, after which I checked (6) and the identity. Result: **398 constructed, 0 valuation mismatches, 0 identity failures**. The two misses had J or B = 35²>400, outside the toy j range, so they are search artefacts.
6. **Mean bounds and the analytic engine.**
   * Bookkeeping: 1/φ(4Agda) gives 1/(AD); the j-fraction gives 1/(BJ); the g, a and s harmonic sums give L³. So Λ≍L³/(ADBJ) up to (log L)^{O(1)} ✓.
   * Moduli: q=4AgDa·BJP≤Z^{.041}, inside the BV range for r∈(Z,Z²] ✓. BV is applied to the private primes r, not to p, which is why the interval uniformity is legitimate.
   * Disjointness at fixed r: r−c=4AgD²a² recovers g as the **squarefree part** of ga² (the note says "kernel", which normally means the radical; see F5). s is then fixed by s<4Gd ✓.
   * Moment exponents: Λ_max/b²≲Y·polylog/L³=U^{−(3−α)/4}polylog. With J_mom=U^{(3−α)/4−η} this gives J·Λ_max/b²→0 and J²/b²→0 ✓.
   * Transfer: log of the period is O(J_mom·L)=O(U^{1−η})=o(log H) ✓. This is where α<3 and the exponent (3−α)/4 come from: (3−α)/4+(1+α)/4=1.
   * The union over the Y^{1+o(1)} prescriptions is harmless ✓.
7. **Sharpness (upper bound).**
   * ET Thm 1.1, checked in `sources/elsholtz-tao-1107.1010.pdf`: Σ_{p≤N}(f_I+f_II)(p)≪N log²N log log N. Markov then gives f(p)≤V^{3+ε/4} outside ≪π(X)V^{−ε/4+o(1)} primes ✓.
   * z128 SCARCITY §2 (statement read, proof not re-audited): τ(x)≤log^{B′}X for every p-free denominator x≤Cp, outside O(X/log^A X) primes. With x≤3p/4 this gives ω(x)=O(log V) ✓.
   * At most V^{3+ε/4}·O(log V) primes divide some least denominator, against ≫V^{3+ε/2}/log V primes in the dyad. So some admissible column (1,1,0), of height ≤2V^{3+ε/2}, is unmet ✓.
   * F₂≤F and the supply with α→3 complete (b) ✓.
8. **Consistency with in-repo records.**
   * ARTIN (16): the proportion of p with R|x is ≪L^{3+o(1)}/R. This is nontrivial only for R>L³, so it does not conflict with the supply.
   * z108 STANDARD (two once-primes outside a predetermined set) constrains primes outside S only, so it does not conflict.
   * At α→0 the exceptional rate exp(−U^{3/4−η}) does not beat the 3/4 record, as §0 says ✓.
9. **Small-p data (falsifier screen, not evidence for the asymptotics).**
   * p<400, all solutions: every admissible single-prime column of height ≤30 is met by some solution at some p. No universal local obstruction is hidden.
   * Type II only, six random primes in [10⁵,2·10⁵]: 30–75 Type II solutions, with F₂=3–6. This is far below (log p)³≈1600. That is expected, because the supply constants (Z-ranges .01/.001) are tiny and the theorem is only asymptotic. **Do not quote any numerical onset.**

## 3. Coverage and what was not checked

* **Checked:** all of §4 by hand; ET Thm 1.1 against the PDF; the statements of SCARCITY §2 and ARTIN §7; the three bounded replays above, each one process under 90 s and <3 GB, in a scratch directory from `mktemp -d`.
* **Spot-checked, not audited line by line:**
  * §2's squarefree/coprime G count (main term against the O(√V τ(N)) error at V≥Z^.01, s≤Z^.002 ✓);
  * the BV partial-summation step;
  * §3's centered moment and transfer.
* **Not checked:**
  * the Cauchy bound on the T(q) multiplicity and §2's four-s moment (read, plausible, terse);
  * §1's CHARGE-based minimality claims and CHARGE itself (§4 does not use them);
  * §3's adaptive continuation;
  * the SCARCITY/EXTREME second-moment proof;
  * external literature.

## 4. Labels, scope and triage

* **The §4 result is about ES,** not only strict Type II. F concerns all ES solutions, and F(p)>1 ⇔ ES(p). Type II is used only for supply, so F₂ is the Type II refinement.
* **It is not progress toward pointwise ES.** It is an almost-all distributional law: ES solution sets realise every admissible local valuation pattern up to height (log p)^{3−o(1)}, and no further.
* **The upper half is essentially a counting bound** (solution count × ω). The new content is the uniform supply: stretched-exponential failure at every prescription simultaneously, with exact valuations. ARTIN §7.3's second-moment supply for one R fails per R at rate ≍R/L³, which cannot be unioned. In-repo priority: no prior statement found (git grep for least/missed height and prescribed valuations; ARTIN §7, z108 STANDARD and the es-mn short note compared).
* **Label:** PROVED rel. BV, BT, Mertens, PNT, the divisor bound (supply, ineffective), ET Thm 1.1 and z128 SCARCITY §2 (sharpness). Cross-review: this review only. External priority unchecked.
* **Triage: RECORD in STATUS §1D**, merged as at most two lines into the existing least-denominator / ARTIN §7 "Repeated factors" item, not a new HEADLINE row. HEADLINE overstates it: it is a statistic of solution sets at almost all p, comparable in kind to ARTIN P. RECORD rather than NULL because it is a sharp exponent for an ES-solution invariant that a number theorist would find informative. The graph part (§§1–3) stays NULL, as proposed.

## 5. Required fixes, by location

* **F1 (§0, Label (§4)).** Replace "rel. §§2–3's analytic inputs" with the named inputs: BV (with its Siegel–Walfisz ineffectivity), BT, Mertens, PNT, the divisor bound. Add "ineffective". State that §§2–3 have had only this review's spot-check.
* **F2 (§0, Triage and Review).** Change HEADLINE candidate to **RECORD** (§1D, merge into the ARTIN §7 item). Set Review to this file. Add "external priority unchecked; in-repo priority none found (REVIEW_RELAY_OPUSC §4)".
* **F3 (§4, definitions).** State that S=∅ is allowed with height 1, so F(p)=1 ⇔ ES fails at p (likewise F₂ for Type II). Prove existence of a missed prescription directly: a column (1,1,0) at a prime that divides no least denominator.
* **F4 (§4, Theorem).** Write out the exceptional count: `O_{α,η}(H exp(−(log H)^{(3−α)/4−η}))` primes, for 0<η<(3−α)/4, ineffective. Also state the upper-half exception rate: ≪π(X)V^{−ε/4+o(1)} from Markov, plus SCARCITY's O(X/log^A X). "In probability" should not silently cover different rates.
* **F5 (§4, notation).**
  * Rename the arithmetic J (for example to E) to avoid the clash with §3's moment J, which the note now flags only in prose.
  * Replace "squarefree kernel g" with "squarefree part of g a²".
  * Note that G=Ag drops §1's squarefreeness of G, which the identity does not need.
* **F6 (§4, opening).** Add one sentence saying §§2–3 never use p mod 4, which justifies "any odd prime".
* **F7 (§0, Screens).** State that the F1–F4 screens cover §4: primes only, numerator 4, no fixed subfamily, and Type II is used only as a supply.
* **F8 (STATUS delta text).** Add "in prime probability on dyadic ranges". Add that the lower half holds for each fixed α<3 with stretched-exponential exceptions in any interval, and that the upper half is the ET count combined with SCARCITY §2's divisor bound. Add "No numerical onset; at p~10⁵, F₂ is single-digit" (§2.9).
* **Optional.** In the J-case of the local counts, say that l∤d uses (D,J)=1 and (a,P)=1.

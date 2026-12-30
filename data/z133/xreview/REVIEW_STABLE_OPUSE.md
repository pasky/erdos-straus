# Hostile review E (Opus) of `notes/z133/STABLE.md` at 88a5d4474 — focus §§8–9

Reviewer: Claude Opus (cross-lab, independent of the Astra author). Object: `git show 88a5d4474:notes/z133/STABLE.md`;
the diff 0a59f1d55..88a5d4474 touches only that note (+86 lines: §0 "Extension" paragraph, new §8 and §9). There are no
scripts or data in the diff. §4's bank fix at 85b81ec76 was taken as reviewed (Opus C) and re-read only where §9 uses it.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form, scope wording and citation. I found no mathematical error in
§§8–9. **No CLAIMED proof of ES.** The note correctly scopes itself as not payment, not ES, and not an iteration of minima.
**Triage: NULL** (unchanged). **STATUS delta: none** (agreed).

## 1. What was checked, line by line

### §8 setup (15)
* With η_i=e_i⁶/10⁶, δ_i=η_i² and e_{i+1}=δ_i/2 we get e_{i+1}=e_i¹²/(2·10¹²). ✓ The closed form
  log(1/e_{R−1})=12^{R−1}log(1/a)+((12^{R−1}−1)/11)·log(2·10¹²) was replayed exactly (§3 below). ✓
* The cutoff e_{R−1}≥L^{−.005} gives η_i≥L^{−.03}/10⁶≥L^{−.031} and e_{i+1}≥L^{−.06}/(2·10¹²)≥L^{−.061}. ✓
  Also a_i>.99a, since Σδ_i/2 ≤ a¹²/10¹² ≪ .01a. ✓

### §8.1, the mean value theorem (16)
This is the classical Linnik–Karatsuba p-adic form of Vinogradov's mean value theorem. Every step was re-derived.
* **Equal-entry case.** For one pair, |Σ_x E(2φ(x))|≤U, and Hölder gives ∫|F|^{2t−2}≤J_t^{1−1/t}. A union over fewer
  than d² pairs gives J_t≤(2d²U)^t. ✓
* **Prime choice.** Take d³ primes in (U^{1/d},2U^{1/d}]. Their product exceeds U^{d²}, which exceeds the product of the
  differences (≤U^{d(d−1)/2}), so some l separates the residues. ✓
* **Cauchy–Schwarz.** Positivity of the counts, a sum over the d³ primes, and cancelling J_t^{1/2} give J_t≤4d⁶·max. ✓
* **Residue split.** Hölder over l classes gives the factor l^{2b}. ✓ Translation invariance of the full system of
  degrees 1..d gives the congruences mod l^j. ✓
* **Lifting count.** The number of lifts of the sum vector to mod l^d is Π_j l^{d−j}=l^{d(d−1)/2}. ✓ Newton's identities
  need l>d and give at most d! ordered tuples mod l. The Jacobian is d!·Vandermonde, so each tuple lifts uniquely. ✓
  Since l^d>U, there is at most one y per class. ✓
* **Remaining factor.** It is bounded by J_b(⌈U/l⌉), after translation and dilation and since J is monotone in the
  length. ✓
* **Exponent bookkeeping.** Write Δ_b for the excess over 2b−K*. Then
  l^{2b+d(d−1)/2}·U^d·(U/l)^{2b−K*+Δ_b} = U^{2t−K*+(1−1/d)Δ_b}·l^{d²−Δ_b}, where I used K*(1−1/d)=(d²−1)/2.
  Since Δ_b≤K*≤d², the leftover power of l is nonnegative, so l≤2U^{1/d} costs only 2^{d²}. The note does not say this;
  see fix F4. ✓
* **Base and equal-entry exponent.** The base case is Δ_0=K*. The equal-entry case needs K*(1−(1−1/d)^h)≤hd, which
  holds. ✓
* **Constants.** Each step costs exp(O(s log d)). Over r steps this is exp(O(rs·log d))=exp(O(d³log³d))⊂exp(O(d⁵)). ✓
* **Prime supply.** The accumulated rounding is O(d), since the geometric sum is at most d·log 2. Also
  (1−1/d)^r≥e^{−1}d^{−5}≥d^{−6}. So log U≥L^{.98−.036}−O(d), which leaves plenty of primes. ✓
* **Final exponent.** K*(1−1/d)^r≤d²·e^{−5log d}=d^{−3}. ✓

### §8.2, Taylor shifts and the separated coordinate
* **Ranges of N and F.**
  * N=X/(BqA). Here q≤2K_{i−1} gives X/q≥p^{e}/2, A≤p^η, and B=exp(L^{.12})=p^{o(η)}. So
    p^{e−1.1η}≤N≤p^{e+o(η)}. ✓
  * F=hp/(JX) with h≤p^{20η} and 1≤J≤p^η gives the stated range. ✓
* **Parameters.**
  * λ≥.9/.1=9. ✓
  * d=⌈2λ⌉+2≥20, and d≤2λ+3≤3/e because e≤1/3. ✓
  * d≤3L^{.005}≤L^{.006}. ✓
  * H=⌊N^{.4}⌋≥p^{.2e}≥exp(L^{.98}). ✓
* **Shift averaging.** The endpoint error is O(H). ✓
* **Taylor remainder.** The geometric remainder is ≤2F(H/N)^{d+1}. Its exponent is
  ≤(1−a_i)−1.2(1−a_i)−1.8e+O(η/e)≤−.18. So O(p^{−.1}). ✓
* **m-th coefficient.** f^{(m)}/m! equals (−1)^m·C/(n+c₀)^{m+1}, which matches the displayed formula. ✓
  * The magnitude is ≈FN^{−m}=p^{−e(m−λ)}, with m−λ∈(1,2]. ✓ The bounds [p^{−2.1e},p^{−.9e}] hold after the η-slacks
    (≤2η/e≪e) and 2^{m+1}=p^{O(1/(eL))}, using e²L→∞. ✓
  * The derivative is ≈FN^{−m−1}≥p^{−3.2e} and has constant sign. ✓
  * Every value lies in (0,p^{−.9e})⊂(0,½), so there is no wraparound. ✓
  * Since m≥11, H^{−m}≤p^{−4.4e+o(e)}<p^{−3.2e}, so boxes of side b_m=1/(sH^m) are disjoint. ✓
* **Large-sieve/Sobolev inequality (17).**
  * The 1-D inequality |g(t)|²≤(2/b)∫|g|²+2b∫|g′|² holds; it is in fact slightly weaker than the sharp
    (1/b)∫|g|²+2(∫|g|²∫|g′|²)^{1/2}.
  * Iterating gives 2^d mixed terms. With degrees sH^j in θ_j, Parseval gives (2πsH^j)²=(2π/b_j)². The sum of the terms
    is (2+8π²)^d·Πb_j^{−1}=(Cs)^d·H^{K*}. ✓
* **Hölder and the final bound.**
  * (Cs)^d·exp(O(d⁵))·H^{d^{−3}}/N≤N^{−.9}, since d⁵≤243L^{.025}≪.05eL. ✓
  * s≤6d²log d≤54e^{−2}log(3/e). ✓
  * e/(4s)>200η. The margin is about 10⁴×, because the needed η<e³/(43200 log(3/e)) and the chosen η=e⁶/10⁶.
  * Then N^{−.9/(2s)}≤p^{−.44e/s}≤p^{−350η}. ✓
* **Erdős–Turán with H_ET=p^{20η}.** This gives discrepancy ≪p^{−20η}+p^{−100η}·log, so O(p^{−19η}), and hence (6). ✓
  The sieve error Σ_A p^{2η}·Np^{−18η}≪Xp^{−15η}/(Bq)=o(K/(BqL³)) holds since p^{14η}=exp(14L^{.969}). ✓

### §9, uniform iteration
* **Length and banks.**
  * R=O(log w): since log(1/a)≥log 10, we get 12^{R−1}≤.005w/log 10. ✓
  * n_{R−1}≈(101w)^{R−1}L^{.1}=L^{.1}exp(O(log²w))≤L^{.11}. ✓
  * log B_i≤(n_i+1)(20w+1)≤31wn_i≤L^{.12}. ✓
* **Sieve.** ρ_i=η_i/s≥L^{−.032}. ✓
  * The dimension-3 fundamental lemma has sieve level p^{η}=z^{s} with fixed s. Its product is ≍(ρL)^{−3}≥L^{−3}, so (5)
    keeps the absolute L^{−3}. ✓ (ρ_i<ρ_{i−1} still holds.)
* **(7).** The dyad scale is ≥p^{ρ}=exp(L^{.968})≫4P=exp(O(L^{.12})), so the constant is absolute. ✓
* **Multiplicities.**
  * States per k: ≤2^{1/ρ}. ✓
  * Preimages: 2·(n+2)^{O(1/ρ)}·2^{3/ρ}·2^{1/ρ}≤exp(O(wL^{.032}))≤exp(L^{.04}). ✓
  * 1+αgc²<p³ still holds, since g≤exp(O(wL^{.032})). ✓
* **Recurrence U_i≤exp(L^{.05})[2^{−n_i}+B_iU_{i+1}].** I re-derived it from §4's double count. The failures number at
  most U_{i+1}·(K_{i+1}/B_{i+1})·exp(L^{.04}) / (K_{i+1}/(B_{i+1}K_iL³)). ✓
  * The induction U_i≤e^{−.5n_i} closes: .193n_i≥L^{.05}+1 and 31wn_i−50wn_i+L^{.05}<−.5n_i−log 2. ✓
* **Launch count.** Retained states ≥K₀/(BtL³)−e^{−.5L^{.1}}K₀/B. Dividing by exp(L^{.04}) per k gives
  ≥(K₀/B₀)exp(−L^{.05}) distinct k₀. ✓
* **Strict drops.** δ_iL/2≥L^{.938}/(2·10¹²)>L^{.93}, so the step factors exceed exp(L^{.93}). ✓
  K_{i+1}>K_i, since δ_{i+1}<δ_i/2. ✓
* **Examples.**
  * With a=L^{−.001/12^{R−1}} the first term of log(1/e_{R−1}) is exactly .001w. ✓
  * Debts are ≤2p^{a}, which is ≤exp(L^{1−.0005/12^{R−1}}). ✓
  * For R=⌊log w/(2log12)⌋ we get 12^{R−1}≤√w and a≤exp(−.001√w)→0. ✓ The last debt is ≥p^{.99a}, which is huge, since
    12^{R−1}≥√w/144. ✓
  * Note: ".005w for large w" needs √w≳650, i.e. w≳4·10⁵. This is vacuous numerically, consistent with §1's own
    disclaimer.
* **Cost to payment.** Σδ_i/2<.01a, and the drop-count bound is trivially correct. ✓

## 2. Challenges raised and their resolution
1. *Does the mean value theorem need the modern (BDG/Wooley) theorem with unknown d-dependence?* No. §8.1 is
   self-contained and needs only s≈5d²log d, which is the classical range. The constant exp(O(d⁵)) is honest and is
   absorbed because d≤L^{.006}. Resolved.
2. *Is the separated coordinate really separated, given that the leading Taylor coefficient is too small?* Yes. Using
   the m-th coefficient with m≈λ+1.5 is exactly what makes the spacing p^{−3.2e} beat H^{−m}. Resolved.
3. *Do the sieve constants in §2 stay absolute as ρ_i→0?* Yes. The ratio log D/log z=s is fixed, and (ρL)^{−3}≥L^{−3}
   only helps. Resolved.
4. *Does R growing destroy §4's backward induction through product losses?* No. Each stage loses exp(L^{.05}), and this
   is absorbed into e^{−.5n_i} because n_i≥L^{.1}. Resolved.
5. *Is "≍ log log log p" overstated?* The note proves ≫, and the method caps R at O(log w). "≍" describes the method,
   not a theorem about the maximum chain. This is wording only (F1).

## 3. Independent replays
They were run in a mktemp -d scratch directory, with `ulimit -v 1000000` and `timeout 45`, as one process. All passed:
* The §8.1 inequalities for every d∈[20,2000] and for d=10⁴,10⁵,10⁶: (1−1/d)^r≥d^{−6}, K*(1−1/d)^r≤d^{−3},
  s≤6d²log d, and the equal-entry exponent. No failures.
* The §8.2 parameter and exponent inequalities, including the η-slacks, on a grid e∈{.1,…,10⁻⁶}×a_i∈{.1,.05,.0011}.
  No failures.
* The closed form for log(1/e_{R−1}), matched to 10⁻¹².
* **A brute-force check of the Hensel/Newton count** at d=3, l=5 over (ℤ/125)³, for two random well-conditioned x. It
  found 750 y each, against the claimed bound d!·l^{d(d−1)/2}=750. The bound is attained.

## 4. Required fixes, by location
* **F1 (§0, Extension):**
  * Say that the step factors in the extension are only >exp(L^{.93}), not fixed powers. Say also that the initial-level
    count weakens to (K₀/B₀)exp(−L^{.05}).
  * Replace "length ≍log log log p" by "length ≫log log log p (the method gives O(log log log p))".
  * Update "Review: none." to cite this review and the others.
* **F2 (§8.1):** Cite the classical source as a cross-check, e.g. Vaughan, *The Hardy–Littlewood Method*, Ch. 5, or
  Montgomery, *Ten Lectures*, Ch. 4. The proof sketch is right, but a referee will want the pointer.
* **F3 (§8.2, notation):**
  * `m` is both the debt quotient (m₀) and the Taylor index in one display.
  * `s` means three things: the sieve constant in ρ=η/s, the moment order, and the auxiliary primes of §7.
  * `a` is both the residue class and the exponent; `l` is both the prime and the §5 shift prime.
  * Rename the §8 ones.
* **F4 (§8.1, small gap in exposition):**
  * State the induction hypothesis explicitly: J_{hd}(U)≤C_h·U^{2hd−K*+K*(1−1/d)^h} for all U with
    log U≥d^{−6}log H−O(d).
  * Note that the leftover l-exponent d²−Δ_b is ≥0, which is what justifies using l≤2U^{1/d}.
* **F5 (§8.2, "These satisfy the bounds of §8.1"):** Spell out the two checks: d≥20 because λ≥9, and H≥exp(L^{.98})
  because N≥p^{e/2} and e≥L^{−.005}.
* **F6 (optional, §9 Examples):** Note that the threshold "for large w" is numerically vacuous (w≳4·10⁵).

## 5. Not checked
* §§1–7 beyond the spot checks above. These were reviewed elsewhere, and the §4 bank fix at 85b81ec76 is credited to
  Opus C.
* CHARGE §3, which is quoted for the launch minimum.
* The internal proofs of the lower fundamental lemma, of Erdős–Turán and of the GRH inputs.
* The exact optimal constant in (17).

Nothing is formalised in Lean. **Labels:** PROVED relative to the listed inputs is appropriate for §§8–9 once F1–F5 are
applied.

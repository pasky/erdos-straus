# REVIEW_SIGN_OPUS — independent hostile cross-lab review of z129 SIGN

Reviewer: Claude Opus (Pi side agent z129-rsign). Object: `notes/z129/SIGN.md` at `d7d5ef947` (Astra). The diff
`99168bf2a..d7d5ef947` contains only this note (94 lines; no scripts or data). Dependency read: `notes/z129/CHARGE.md` §3 at
`8c30c331b` (not yet integrated, `Review: none` there); context: z128 SWAP §1, DEFECT §3, REVERSE §3.

**Verdict: ACCEPT-WITH-FIXES.** The theorem is correct as stated, relative to the listed inputs. I found no
mathematical gap in §§1–4, and none in the elementary CHARGE §3 lock that SIGN depends on. The fixes below are about
precision, form and label. **No CLAIMED proof of ES**: the note proves no favourable bit, does no iteration, and makes no
pointwise ES claim. Triage NULL (partial forcing) agreed; STATUS delta none agreed.

## 1. What is actually proved (restated so it can be falsified)

At a large hard p, with L=log p, X=p^.05, A=⌈L^.35⌉, B=(A!)³, S=⌊L^.1⌋, there are X^{1−o(1)} values b∈(X,2X) with B|b. Each comes
with levels k₀=(p+4H²)/t and k₁=(p+4H²b²)/m, m=4H−1=Pq, whose unrestricted minima (both types, arbitrary G and credit) are
H (credit 1) and b (credit H). For every s≤S the label n=4bs−1 satisfies: χ(n)=−1 ⇔ there is a Type II lift with label n
(at any level) ⇔ there is a locked Type II lift at its own level with b | credit and debt ≤ n/(A+1).

The real content is **1⇒2**: the sign-span of §3, then Dirichlet approximation, then the CHARGE lock. The direction **3⇒1**
is the universal reciprocity necessity, true for every Type II lift at every level, since t≡−1 mod 4Gd gives (G/n)=1.
Fix F5 asks for this to be said.

## 2. Line-by-line checks (all by hand unless marked)

**§1.** k≡−p mod 4Gd because Gd|x. Since p∤Gd (Gd≤x<p), t≡−1 mod 4Gd. ✓

**CHARGE §3 lock (dependency, elementary).** This is a full proof check.
* Gdv≡−R mod k: from 4x≡p≡−4R, with k odd. ✓ (k,R)=1, since a common prime would divide p. ✓
* (3), both types: II gives k | 4R(v+dh²). I gives k | v−4Rdh². ✓ The I dividend is nonzero: if it were zero, then R|x, so U|x/g, contradicting W>1. ✓
* Case split: v≥k/2, or d≥k/(8RW²). In II the bound is d≥k/(2W²); in I it is d≥k/(4RW²). ✓
* Case 1: d≤2x/k gives 4Gu²≤16x²W²/k². Then (2) excludes I and forces Gu²=R in II. Hence G=gb² with squarefree parts equal, bu=U, bd|D and h≥W. ✓
* Case 2: Gv²≤x²/d²≤64x²R²W⁴/k². Multiplying (3) by Gv gives k | Gv²∓…, which forces Gv²=Rh². Then bv=Uh, so U | x/g=bdUh, a contradiction. ✓

**§2 root sampling (the GRH-heavy part).**
* t∈(L^8/2,L^8]: a two-sign expansion modulo 4p. The GRH error is L^{6} against a main term of L^8. ✓
* J=⌈L^.6⌉ split primes in (L^20,2L^20], with P=exp(O(L^.6 log L))=p^{o(1)}. ✓
* M-class: the orientation at t avoids 4H≡1. Both roots cannot fail, since that would force 2≡0 mod t. At odd r|(t+1)/4, H∉{0,1/4}; at 2, H is odd. The class is a unit class. ✓ (P,M)=1 holds by size. ✓
* q equidistribution mod P, together with the M class and the split condition: the twist (−p/·) has conductor 4p, so every product with a character mod PM is nonprincipal. The GRH error is √Q L² against a per-class main term Q/(φ(PM)L), giving relative error P^{1.5}L^{O(1)}p^{−.025}=p^{−.025+o(1)}. ✓
* The CRT Fourier product over the 2^{J+1} roots: z/m ≡ Σ_l z_l (m/l)^{-1}_l / l, and the ± roots pair into cos factors. Dropping the q factor is legitimate. The coefficients ((P/l)q)^{-1} mod l depend only on q mod P, so **Dirichlet** GRH suffices and no Hecke or Duke–Friedlander–Iwaniec input is needed. This is a genuine simplification over DEFECT §3: P is fixed and only q varies, so there is no repetition bookkeeping. ✓
* E|cos(2πy/l)| over nonzero y is at most √((l/2−1)/(l−1)) < 1/√2. At most .02J/(20 log L)=o(J) of the l divide j. The mean is (1+o(1))·2^{−(J−o(J))/2} ≤ exp(−.3J). ✓
* Markov at exp(−.1J), then a union over j≤exp(.02J), loses exp(−.18J). Erdős–Turán with H=exp(.02J) gives discrepancy ≪exp(−.02J) ≤ exp(−.01J). ✓
* The window has length ≥1/(64B)=exp(−O(L^.35 log L)), which is ≫ exp(−.01L^.6). ✓
* The pair count (2) holds. Each b has at most 20+o(1) values of q, since q≥p^{.05−o(1)} divides 4p+b²≤5p. The 2^J classes (3) mod PB are correct, using (P,B)=1. ✓
* The theorem's count X^{1−o(1)} follows from 2^J/P=p^{−o(1)} and B=p^{o(1)}. ✓

**§3 span.**
* Columns: for odd l≤A, (l/n)=(−n/l)=1 because l|b. Also (2/n)=1 because n≡7 mod 8 (8|B|b). n≡3 mod 4 is not a square, so the weighted functional is a genuine hyperplane. ✓
* If the span is deficient, the annihilator has dimension ≥2, which gives h∉{1,n₀}. Then f=min(h,n/h) is nonsquare (n/h square ⇒ h=n₀), f≤√n, and (l/f)=1 for every l≤A. ✓
* Small f≤exp(L^.07): GRH gives ψ(A,(·/f)) ≪ L^{.175}·L^{.14}=L^{.315}=o(A), whereas every prime ≤A is coprime to f and has sign +, so ψ(A,(·/f))=ψ(A)~A. This is impossible. ✓ It is the margin-thin step, but asymptotically valid.
* Large f: r=⌊L^.04⌋ test primes, E=exp(o(L^.07))<F, so the dyad count is ≪2^{−r}F. ✓
* The CRT count X/(PBf)+1 needs (f,PB)=1. A common prime l | (f,P) gives 4bs≡1 and b²≡−4p, hence l | 64ps²+1. Excluding the O(SL) such primes from the pool is legitimate, because they depend only on p and s. ✓ X/(PBf)≥p^{.025−o(1)} absorbs the +1. ✓
* Bad/good ratio: S L² φ(M) 2^{−r}, with φ(M)≤L^{16}, so the ratio is o(1). ✓

**§4.**
* k₀: tx₀=p(t+1)/4+H² and (H,(t+1)/4)=1 give D=1. ✓
* k₁: mx₁=H(p+Hb²) with (m,H)=1, so x₁=HI, (b,I)=1 and D=H. Integrality: 16H²≡1 and m|4p+b². ✓
* Lock inequalities at all three levels: LHS₂≤p^{.7+o(1)}<p^{.95−o(1)}. I recomputed with explicit constants (x/k≤16X or 2XS, R≤1024X⁴ or 4X²c², c≤8XS/A). ✓
* 1⇒2:
  * Target vector: (−p/n)=−χ(n)=1, so the vector lies in the hyperplane. g exists, and Hensel lifting works since (n,2pgs)=1. ✓
  * Dirichlet approximation: c≠0, c≤n/(A+1). Dividing out (a,j) keeps both bounds, and (a,c)=1 because a|b and (b,n)=1. ✓
  * G=ga²|B|b. Integrality uses c²≡−4pGs² and 16b²s²≡1. ✓ nV=ps+Dc² and (c,V)|s. ✓
  * Credit b(c,V), debt c/(c,V). Canonical extraction leaves the debt unchanged because (a,c)=1. ✓

## 3. Computations (independent replay, Python/sympy, mktemp scratch, ulimit −v 3 GB, each run <2 min)

* **Lock brute force (CHARGE §3).** I generated instances p=kt−4gU² with t∈{3,7,11}, g∈{1,2,3,5,6,7,10}, 2≤U≤11, W>1 and
  CHARGE (2) true, at 400 random primes p≡1 mod 4 in [3·10⁴, 4·10⁵]. That gives **183 instances**. Each was searched
  exhaustively: all (T,G,d,h) with Gd|x and h<W, i.e. every lift of debt <W, since u=dh with d|x/G. Result: **0
  violations**, and the minimum W was attained in all 183. **Negative control:** with (2) false (3,185 instances,
  p<4·10⁴), 208 have debt <W, so (2) is not vacuous and the test has teeth.
* **SIGN algebra (§§1,4), toy parameters.** 40 Mordell-class primes near 10²², toy A=3 (B=216), prime m=4H−1, all roots b.
  * **506** (k₀,k₁) pairs: every identity of §4 held (integrality, k≡3 mod 4, tx₀ identity, x₁=HI, (b,I)=1, D's).
  * 2,530 labels n=4bs−1 with s≤5: **1,354 favourable** (53.5%, so the bit is not identically +1 at toy scale). On 122
    of them g∈{1,2,3,6} did not suffice; that is the expected span failure at A=3 and does not contradict §3, which is
    asymptotic.
  * **1,232 constructions (4)**, all passing: integrality, k≡3 mod 4, x=bV, nV=ps+Dc², credit=b(c,V), debt=c/(c,V),
    (c,V)|s, equal debt in canonical form, and 4Gd|n+1.
* **3⇒1:** 200 random Type II lifts at random levels with a small label n; χ(n)=−1 in every case.
* Minimality at the toy SIGN levels was *not* replayed. Lock condition (2) fails at accessible sizes, and the note says so.
  The lock itself is covered by the brute force above.

## 4. Required fixes (by location)

1. **§0 Review:** replace "pending" with this review (and any further reviews).
2. **§0 Label:** say that the elementary input CHARGE §3 is unreviewed at `8c30c331b` and hand-checked here (§2 above), and
   that CHARGE §§1,2,4 are not covered. Dirichlet approximation and Hensel lifting should join the elementary inputs.
   Clarify what is used from REVERSE §3: only the span template, which §3 here re-proves.
3. **§2:** move the exclusion of prime divisors of 64ps²+1 (s≤S) into the choice of P in §2. At present §3 imposes it
   retroactively ("choose its primes in §2 also avoiding"). Note that (P,M)=1 holds automatically by size.
4. **Theorem item 2 / §4:** "credit a multiple of b" holds in the **nonsquarefree** representation G=ga². In canonical form
   (g, au) the credit is b(c,V)/a, which may not be divisible by b, while the debt is the same. State this. "Pays the
   entire intervening debt" is representation-dependent.
5. **Theorem / §0 Result:** add one sentence saying that 3⇒1 is the general reciprocity necessity for any Type II label
   ≡−1 mod 4b. The new content is the sufficiency at the indicated debt with locked minimality.
6. **Missing step (optional precision):** the bit is uncontrolled because nothing in the construction links p mod n to b.
   For a fixed b, s ranges over only S=L^.1 values, too short for GRH. The natural averaged route needs χ-twisted sums
   over roots of quadratic congruences, which Dirichlet GRH does not supply. Lock (2) forces X≲p^{1/15}, so a
   Burgess-length interval is unavailable too. Heuristically the all-(+1) event has probability 2^{−S}.

## 5. Triage and propagation

* NULL (partial forcing) agreed. A WAVES line only.
* Optional: one clause in FRONTIER §7 "Repeat a whole-cofactor switch (z128 SWAP)". After locking both minima, a second
  whole-debt transfer needs only χ(4bs−1)=−1 for some s≤S, and this sign is not proved. No STATUS change.
* F1–F4 screens checked:
  * F1: at an odd square there is no split t≡3 mod 4, and χ(n)=+1 always, so no favourable bit. Consistent.
  * F2: the coefficient 4 is used as a square. ✓
  * F3: the primality of p is used in the gcds and in χ. ✓
  * F4: no restricted prediction. ✓

## 6. Coverage pin and what was not checked

* **Checked:** SIGN §§0–4 in full, by hand; CHARGE §3 in full, by hand plus brute force; the exponent bookkeeping of
  §§2–3 with explicit constants.
* **Not checked:**
  * CHARGE §§1,2,4, and SWAP and DEFECT beyond the parts SIGN re-proves.
  * The status of the Lean-checked Dirichlet GRH input; I took the campaign label as given. Every character used here is
    a Dirichlet character of modulus ≤p^{1+o(1)} or ≤exp(L^.07), so the label's scope suffices.
  * Explicit thresholds for "sufficiently large p" (astronomical; vacuous at accessible sizes).
  * Priority or novelty.
  * Any numerical replay of the analytic estimates.

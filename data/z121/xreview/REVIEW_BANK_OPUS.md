# Hostile cross-lab review — z121 BANK (Opus 5.5)

Author pins (Astra lane, 2026-12-28):
* `acc04df9e`: diff `11bdbc0f9..acc04df9e`, `notes/z121/BANK.md` §§0–4 and `scripts/z121_bank.py`;
* **final pin `675c42466`**: diff `acc04df9e..675c42466`, which adds the §3 "Even relabelling on arrival" paragraphs and
  the new §5 "Growing exchanges with all three levels shut".

Reviewer: Claude Opus 5.5, side session z121-rbank, 2026-12-28. Ordinary Erdős–Straus. No changes were made to the work
under review.

## Verdict on `675c42466`: **ACCEPT-WITH-FIXES** (minor; form and scope wording only)

The verdict on `acc04df9e` was the same. That pass is the first part of this report. The `675c42466` delta is reviewed in
the section of that name below, and the fix list R1–R9 at the end applies to `675c42466`.

I found no mathematical error in §§1–5 at either pin. The strongest claim at `acc04df9e` is the §2 Proposition: at every large p a single prime donor
level s carries a fresh semiprime in every target class of the small bank, yet admits no solution at all. I tried to break
it and it survives. It is a CRT construction combined with pigeonhole against a p^{2/3+o(1)} count of all levels that occur.
Proposed triage **METHOD-CX** and STATUS delta **none** are both appropriate. Nothing here is a claim about ES, and no
claim of ES or of ES for large primes is made.

## Exact scope as I would state it

* §2 (PROVED rel. Dirichlet GRH and the divisor bound; it uses only the *definitions* of LIULIFT §§1,3,5, not Theorem A
  or BV/BT): for every large p ≡ 1 (8) and every retained row (g,a,t) at Z=(log p)^8, **possibly none**, there is
  one prime donor level s ∈ (p^.86, 2p^.86] that has no solution on any face. It is a legitimate retained row (d=1, r=s)
  at Z_*=p^{.86/u}. Its C-label is divisible exactly once by every chosen semiprime R, and R covers every unit class
  modulo every t. The power version does the same for one request at Z=p^{.02}, keeping the seed ga.
* §3 (PROVED, elementary): for a reciprocal pair (1) with a>1, the Vieta orbit of (A₁,A₂) on X²+Y²+D=λXY has the four
  integral terms X₋₁…X₂ and no others. No adjacent pair other than the original one (and its reversal) satisfies the
  h-root condition. With 0<tᵢ≤2p and any a, no other adjacent pair of the orbit stays in the box A²<2D.
* §4 (CERTIFIED): one explicit reciprocal pair at p=8141704444441, where none of the levels t₁, t₂, h has a completion
  on any of the three faces.
* `675c42466` §3 relabelling (PROVED, elementary): suppose T²≤Kp, or h>A_i or KC_i>t_i for each i. Then no integral
  pair of the orbit other than the original supports even a one-directional new exchange with label hC_i, at any
  quotient. A gcd change that preserves the charges is covered too. Changing the conic mid-walk is not.
* `675c42466` §5 (PROVED rel. PNT, Linnik, BV, BT, Mertens, fundamental lemma; unconditional): reciprocal pairs (1)
  exist with a, h, t_i →∞, T²<Kp and semiprime R_i, at infinitely many soluble p≡1 (840) with g=11 least nonresidue. At
  these p none of h, t₁, t₂ is a level of any solution. This varies p and makes no claim at a prescribed p.

## What I checked independently

1. **§1 completion.** With A=aR, C=c_t/R and B=(pA+C)/t, B is integral because t | 4gA²+1 forces (t,4gA)=1. Then
   4gABC = B(p+t) = pB+pA+C, which gives the three denominators gAC, gBC, pgAB. Coprimality is not needed, so
   "Primitivity is immaterial" is correct.
2. **§2 level count.** Every solution has a least denominator x ∈ (p/4, 3p/4], and k=4x−p. Some divisor ratio of px
   is ≡ −1 (mod k). gcd(x,k)=gcd(x,p)=1, so all group values are invertible mod k. Removing the largest of the three
   digit groups (by x ≡ p/4 mod k) leaves an ordered pair UV ≤ x^{2/3}. It also leaves O(1) discrete choices and a
   positive rational ρ of height p^{O(1)}, and k | num(ρ)+den(ρ) ≠ 0. So there are p^{2/3+o(1)} values of x, and
   τ((px)²)=p^{o(1)} completions for each. Each denominator has exactly one level (LIULIFT §5's three faces are
   exhaustive; I rederived the split p∤X / X=pU with p∤4U−1 / p | 4U−1). The count is correct and, as the note says,
   weaker than known bounds.
3. **§2 parameters.** u=1/(100K)≤1/200 and b/u=1/(100K)≤1/200 hold for even K≥2. t=dr<Z^{b/4+2u}<Z^{3u}=T, and
   T²=(log p)^{48u}≤(log p)^{.24}. The requests are the pairs (t, unit class), at most T²; R does not depend on (g,a),
   which is why the count is not multiplied by τ(p+t). P≤(2Z)^{2T²}=p^{o(1)} and G≤lcm(1..L²)=p^{o(1)}. On the GRH
   supply mod t ≤ Z^{.015}: Z/(t log Z) dominates both √Z log²Z and the exclusions O(T²+T log p/log Z). Excluding
   2·2^{ω(t)} classes is fine, since t is squarefree (the primes of d are below r) and t>Z^u.
4. **§2 donor congruence.** s ≡ −p+4Ga_*P (mod 4Ga_*²P²) gives p+s = 4Ga_*P(1+m a_*P). The class is reduced: it is
   odd and ≡ −p at the primes of G, a_* and P. So (p+s)/(4ga_*) = (G/g)·P·(1+m a_*P). The primes of P exceed Z>max
   prime of G, so v_q = 1 exactly for every q | P. a_* ∥ (p+s)/(4g), and (4) holds. s≡−p (mod 4g) gives
   χ_g(s)=χ_g(−1)χ_g(p)=(−1)(−1)=1, and s≡3 (4). For the modulus, the first version is p^{.00645+o(1)} and the power
   version 4g·a_*²·P² ≤ p^{.0865+o(1)} < p^{.09}, which is tight but correct. The supply is
   ≫ p^{.77}/log p ≫ p^{2/3+o(1)} levels, with GRH error p^{.43+o(1)}.
5. **§3 algebra.** D=(ph+1)/K. (2) holds from hA₁C₁=(hp+ht₁)/K=(hp+F(A₂))/K. X₋₁=(D+A₁²)/A₂=hC₂ and X₂=hC₁. At l | a
   with e=v_l(a): (a,RᵢCᵢ)=1 gives v_l(Aᵢ)=e exactly. h t = F(A) gives l∤h. So v_l(D)=e, v_l(λ)=−e, and the
   valuation drops by e per outward step. h≡3 (4) from t≡3 (4) and F≡1 (4), and F(hC)≡1 (mod h). The size paragraph
   also holds: KA²<ht≤2ph gives A²<2D; D+w²≥2√D·w>vw; and X_{j+1}−X_j=(D+X_j²−X_jX_{j−1})/X_{j−1}>0 by induction.
6. **§4 replay.** Author script under `ulimit -v 700000`, `timeout 60`: exit 0 in 0.4 s. The output matches the note,
   including the order (6561,243,81), (6561,243,27), (17,15,45) for t₁, t₂, h. I also wrote an **independent engine**
   (no SymPy: my own Pollard rho and deterministic Miller–Rabin). It enumerates all divisors e of B² and tests
   e ≡ −B (mod m), a different method from the author's residue-set product. It confirms:
   * the primality of p, t₁, t₂, h, and that 11 is the least nonresidue;
   * the relations (1), the two coprimalities, and gcd(a,Rᵢ)=1;
   * that both diagonals fail;
   * zero hits on all 9 faces, with τ(B²)=6561/243/81, 6561/243/27 and 81/45/81;
   * that the Vieta orbit is integral exactly at j=−1..2, with v₃ decreasing by one per step outwards (λ=93580/3).

   The script is correct. The loop `for (t,r),(_,s) in (rows, rows[::-1])` iterates over the two lists and is not a zip
   bug, but it is obscure.

## What I did not check

* Every constant in §5's sieve. I checked the structure and each reduction, not the explicit Bonferroni bookkeeping.

* The GRH-in-progressions inputs themselves. In this repo Dirichlet GRH is treated as Lean-checked per z84 LIT_SCOUT
  §2; I take that as given.
* LIULIFT §§8–13 and G–I, which the note cites as motivation ("deliberately not required").
* The FRONTIER §4.10 privacy-screen claim beyond reading the screen line.
* The F1–F4 screen table, beyond a plausibility read.
* Whether the bank at Z=(log p)^8 is nonempty at a given p. The note does not claim it.

## The `675c42466` delta

**§3 "Even relabelling on arrival" (PROVED, elementary): checked, correct.**
* The only other integral adjacent pairs are (hC_i, A_{3−i}). Any exchange needs the direction in which U=hC_i is the
  label. That direction gives t′ | F(A_{3−i})=ht_i and h | p+t′.
* p∤h follows from the sign: 4gA²≡−1 (mod p) would make −g a square. Hence (t′,h)=1 and t′ | t_i.
* KhC_i ≤ p+t′ ≤ KA_iC_i gives h≤A_i. Then T ≥ t_{3−i} = F(A_i)/h > KA_i, so KC_i > Kp/T ≥ T. KC_i | t′−t_i then forces
  t′=t_i, so h | A_i, which contradicts h | F(A_i).
* The disjunctive version (h>A_i or KC_i>t_i) also follows.
* At the §4 instance T²>Kp, h<A_i, and KC_i>t_i holds for both i, so the claim "including the example in §4" is correct,
  but through the second alternative. Brute force there confirms that no t′ | ht_i has KhC_i | p+t′.
* The gcd-change paragraph is right. For squarefree g, g′B²=gU² forces g′=gs² and B=U/s, hence gU | x. Square parts are
  absorbed by (A,C)→(mA,mC), keeping K·A·C and F unchanged.

**§5 Proposition (PROVED rel. PNT, Linnik, BV, BT, Mertens, fundamental lemma): checked at the level of every
deduction, but not every sieve constant. No gap found.**
* *Pre-p build.* −11≡6² (mod 47) Hensel-lifts to h=47^{2j+1}. The second primes lie in distinct odd classes mod 2^k
  with least representatives above 2h², which makes the R pairwise coprime. h t_i=F(aR_{3−i}) ≡ 1 (mod 4·11·a²), so
  t_i≡3 (4) and t_i≡1/h (mod 44a²).
* *Condition (3).* I recomputed the five "other sides" at a prime ℓ | R_1 with p≡−t_1 and t_2≡1/h:
  * X_{t_2} ∝ ht_1−1;
  * X_h ∝ h−t_1;
  * Y_{t_1} ∝ 1−t_1²;
  * Y_{t_2} ∝ h−t_1;
  * Y_h ∝ 1−ht_1.

  These are exactly the factors in (3). The pair counting (O(1) bad R per S, h^{o(1)} bad S per R, in both orientations)
  is fine.
* *Small digits.*
  * p≡−1/h (mod 11) is a nonsquare (I checked j=0..3), which makes 11 the least nonresidue and 44 | ph+1, so D in §3 is
    integral.
  * The a-adic setup gives a∥X_{t_i} and a∥Y_h, and a is a unit elsewhere because a∤h²−1.
  * At l≤11, avoiding valuation ≥12 is possible (≤6 simple roots). Between 11 and H the seven exclusions leave room.
  * D bounds as stated. l_* forces solubility at level 3 without touching the tested sides.
* *Common tail digit.* Every side is ≡p/4 or 1/4 (mod m), hence coprime to m. With d=u/v and u,v | D:
  * k=0 needs m | u+v ≤ 2D;
  * k=±1 gives m | u(4b+1) with b=Dv/u or Du/v dividing D², so m | 4b+1.

  Size (for m=h: 4D_0²a²+1<h) or (3) excludes both. The static face needs u+v<m when i=0.
* *Remaining classes.* At most h^{o(1)}·2^{ω(m)} forbidden units mod m. With independent uniform digits the loss is
  ≤Σ_m h^{o(1)}2^{ω(m)}/φ(m) ≤ h^{−1+o(1)}, since m≥h.
* *Sieve.* The six roots off W are distinct and nonzero, since every determinant (m−m′, mm′−1, m²−1) is below H.
  Heaviest-group removal leaves v≪P^{2/3}<P^{3/4}, within the upper-sieve range. The marked prime lies in ≤2^{ω(m)}
  classes, and w>z≫m so BT applies. The total is Nh^{−1+o(1)}, which is standard.
* §5 is unconditional (no GRH), and T²<Kp holds because P→∞. So it feeds the §3 relabelling. This is a genuine
  strengthening of the CX: arbitrarily large, infinitely many p.

## Required fixes on `675c42466` (all minor)

* **R1 — §0 Result, scope wording.** "At each large prescribed prime …" should say that the §2 statement is universal over
  retained rows and **may be vacuous**. The first version needs an eligible g ≤ (8 log log p)^{2−ε}, so it is empty
  whenever the least nonresidue is larger. The power version needs one ≤ (.02 log p)^{2−ε}. Nonemptiness of retained
  rows at a given p is not proved. §2 already says this; §0 must too. (Not addressed in `675c42466`.)
* **R2 — §3 Rigidity, last sentence.** `675c42466` deleted "it does not exclude changing h" and kept "This tests the whole
  Vieta group on this particular conic". The relabelling paragraph now covers changed quotients at the orbit's own integral
  pairs, which is a real improvement. Still, what is proved concerns **this Vieta orbit**. Write "the whole Vieta orbit of
  (A₁,A₂)", and say that other integral orbits of X²+Y²+D=λXY with the same λ and D are untested. Pairs at another λ′
  (same g,h,D) are already disclaimed by "No restriction on changing the conic during the walk".
* **R3 — §3 size paragraph.** Define "that same box" (both new offsets ≤ 2p, equivalently both labels < √(2D)). State the
  induction X_j ≥ X_{j−1} ⇒ X_{j+1} > X_j that "continues increasing" relies on. (Not addressed.)
* **R4 — §1 and §0 dependencies.** "Use LIULIFT §§1–3,5,8–13 and its erratum" is broader than what the proofs use:
  * §§2–4 use LIULIFT §1 (1), the §3 index ranges and constants, and the §5 face table;
  * §5 reproves the ideas of §§5.1 and 9.1–2.

  Say that Theorem A's conclusions and its inputs are **not** used, so that §2 is PROVED rel. GRH plus the divisor bound
  only, and §5 rel. its own listed inputs.
* **R5 — §2 level count, credit.** Note that the p^{2/3+o(1)} count of solutions is weaker than the literature bound
  (Elsholtz–Tao, f(p) ≪ p^{3/5+o(1)}). Either cite it or keep the self-contained proof with that remark.
* **R6 — §5 notation.** D now means the small part of a side, which clashes with §3's D=(ph+1)/K, a quantity §5 also
  relies on (44 | ph+1). b also clashes with §2/LIULIFT's b. Rename them, e.g. D_sm and β.
* **R7 — §5 "Avoid common tail digits".** Make explicit that every side is coprime to m (≡p/4 or 1/4 mod m). That
  coprimality is used to cancel u. Also give the reduction for k=±1 (b=Dv/u or Du/v divides D²), which takes one line
  each.
* **R8 — §5 statement.** Quantify it: "for every sufficiently large j there are infinitely many such p (one fixed pair
  R,S)". Mention that 47 may divide t_i; this is harmless, but (h,t_i)=1 is not asserted.
* **R9 — §3 relabelling.** At §4 the relabelling claim holds by KC_i>t_i, not by T²≤Kp (there T²>Kp and h<A_i). One
  clause saying so would prevent misreading.

Optional, not required:
* add `assert gcd(a, r) == 1` and a plain two-row loop to the script;
* gloss the lane jargon ("word", "slot", "fresh", "unthinned", "mixed root choices") once.

## Triage recommendation

Unchanged for `675c42466`: METHOD-CX → at most one FRONTIER §6 line, **merged** into the existing z120 "Returning from square multiples"
line (FRONTIER ~l.1587). The root cause is the same: the privacy of large primes across shifts (§4.10) — a donor's actual
factor is absent at the recipient, and an exact reciprocal exchange is Vieta-rigid. WAVES line only otherwise. STATUS
delta none: a reader of STATUS alone loses nothing without it.

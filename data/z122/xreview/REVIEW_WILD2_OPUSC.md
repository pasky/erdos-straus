# Hostile cross-lab review of z122 WILD2 round two (R2, §§7–11) — Opus 5.5 (Claude), reviewer C

**Pins reviewed:** `413afc695` (§§7–10, §0 R2 lines), then `95a0f4913` (§11 plus updated §0 R2 lines). The final verdict applies
to **`95a0f4913`**. Scope: the lane-file diffs `08aa93c24..413afc695` and `413afc695..95a0f4913`, both touching only
`notes/z122/WILD2.md`. No scripts or data were added by the author. §§1–6 (R1) are taken as stated; only the §6 interface used
by §7 was rechecked.

**Verdict: ACCEPT-WITH-FIXES** (on `95a0f4913`). I found no CLAIMED proof and no major flaw. The arithmetic of §§7, 9 and 11 is
correct, including the two independent marker gcds at every checked state. One intermediate step of the §7 cross-exit proof is
false, but its stated criterion is true. The analytic interfaces I checked (Bourgain–Garaev Thm 8 as quoted, the h-balancing, the
Burgess range, GRH error sizes, Linnik growth and the W₀/N/Z budget) are consistent. The fixes needed are mainly **framing**.
The "descent" consists entirely of planted gcds: the raw charges are essentially constant along the chain. The terminal costs are
far weaker than an elementary one-owner comparator from §6 of the same note. Without these qualifications a reader would
overrate R2.

**Triage proposal:** NULL (WAVES line only), and optionally one FRONTIER §6 METHOD-CX line (§E below). It is not a RECORD:
the result is a theorem about a designed swing chain, not about ES or a listed relaxation.

---

## A. What I checked, line by line

### §7 (canonical pair, identities (6)–(8), prices (7), cross exits, swing)
* **By hand:** k<4u,4v; k,E,W≡3 (mod 4); Ek=4uA+1 and Wk=4vB+1, so 0<A,B<k; integrality of L and the expansion
  L=p+4kst−4us−4vt≡1 (mod 4); E=4At−L, W=4Bs−L; EW=pL+4st; P_L=us−At=vt−Bs. (L>0 follows from L=(4AB−1)/k, not from (6),
  but this is harmless.)
* **(7):** 4/p − 1/(us) − 1/(puv) = A/(usv). This holds because pA=vE−s, which is §6 with x=E, a=4u, y=s, H=A, D=v. Also
  (A,usv)=(A,us²)=(A,sP_L), using v≡ks (mod A), (k,A)=1 and P_L≡us (mod A). These are correct, and so is the mirror for B.
* **Swing (8):** E'=E; W'=W/c (c divides W=4Bs−L); integrality of v'; cv'=v+p(c−1)/(4t), hence 4u'v'≡1 (mod p); χ(u')=−1;
  u'≤us<p; the ceilings from E<4u and (t−1)W'<(t−1)W<p; L'=L/c from E'W'=pL'+4s't; A'=A−(L−L')/(4t) and B'=B;
  k'=k+u(c−1)/t. All correct, as is the mirror B swing (u'=u−E(c−1)/(4cs)).
* **Cross exits.** The criterion "Lt | sB² ⇒ direct-face hit at level E" is **true**, but the proof as written contains a
  false step (fix F1). "g=(Lu,t)=(B,t)" fails in general because (Lu,t)=(BE,t) and (E,t)=(L,t) can be nontrivial. A
  counterexample is p=1009, u=170: v=46, s=2, t=6, E=351, L=33, B=16, with (Lu,t)=6 but (B,t)=2. With g=(Lu,t), the claimed
  equivalence "Lt | sg² ⟺ Lt | sB²" fails in 814 of the replay cases. The repair is to define g:=(B,t), which divides Lu=BE−t.
  Then (Lu/g)+(t/g)=(B/g)E≡0 (mod E), and Lt | sg² ⟺ Lt | sB² by (L,B)=1. I checked this equivalence by valuations.

### §8 (templates)
* **Menus.** Menu i on side t for even i and s for odd i. State i has menus <i full, menu i partial, and nothing later.
  The reverse step i+1→i removes menu i+1's partial content first, then the completion of menu i. Both removals are squares,
  both are >1 (the mandatory prime, respectively the omitted prime) and both are ≡1 mod 4×(the current opposite coordinate).
  This last property uses exactly the "previous menus only" requirement, so the stated order is necessary and sufficient.
* T≡t (mod 4s) and S≡s (mod 4t) hold at checked and intermediate states. I verified this by listing the quotient primes in
  each case.
* **Point mass.** A uniform subset of ⌈5b⌉ primes gives 2^(−⌈5b⌉) ≤ l^(−3.46). Only the current menu varies at each checked
  state, so the randomness at different states is independent; a union bound is used, so this is not even needed.
* **Linnik growth.** (Cb)^(J+1)=l^(0.01+o(1)), so log N ≤ l^(0.11+o(1)) ≤ l^.14. In §11, log M=2(J+1)²l^.1+O(J) gives
  log N ≤ l^(0.01+o(1))·b²·l^.1 ≤ l^.14. Distinct lifts via extra binary digits work, and the new primes avoid m, the markers,
  the primes ≤Y and earlier primes.

### §9 (attaching (X,Z₀))
* The classes are compatible modulo S, T, 8, the primes ≤Y and m², and all are units. At m this uses m≡3 (mod 4), so
  −4 is a non-square modulo m and p²+4≢0.
* **(9) by hand:** EW=st(pλ+4), so L=stλ; A=(X+sλ)/4 and B=(Z₀+tλ)/4. The owner data are canonical:
  * χ(u)=χ(X)=−1 and χ(v)=χ(Z₀)=χ(X)=−1;
  * the ceilings follow from (s−1)tX<p/2 and (t−1)sZ₀<p/4, using st≤N;
  * E,W<p.
* **Parity.** p≡1 (mod 8) is needed: then λ≡5 (mod 8), p+tX≡4 (mod 8) and u is odd. "Hard prime" supplies this.
* (A,s)=(B,t)=1, and primes ≤Y or dividing ST never enter the gcds (λ≡0 there, and 4A≡X, 4B≡Z₀ are units). At m:
  λ≡p, 4A≡p(s−1) and 4B≡−4/p. Hence m∥u at s=1, m∤A at s≡4 and m never divides B. All correct.
* **Large primes q>Z.** The A event needs q | p+tX, which is fixed with O(l) prime factors, and then s≡−X/λ (mod q), with
  q∤λ because q | (X,λ) would give q | 4. Since s<Z<q, this leaves at most one s. The B event is fixed and analogous. The
  bound O((J+1)l^(−2)) is correct. S,T do not depend on the random subsets, so pairs and templates form a genuine product
  experiment.

### §10 (analytic interface only; the dependent quantitative sieve is the other reviewer's)
* **Bourgain–Garaev.** I opened `sources/lit2026/arxiv-1211.4184-bour-gar-reciprocals.pdf`, p.6, Theorem 8: arbitrary
  weights |αᵢ|≤1, intervals [1,Nᵢ], gcd(a,p)=1, bound
  (2k₁)^(45k₁²/k₂)(2k₂)^(45k₂²/k₁)(log p)^(2(k₁/k₂+k₂/k₁))·Πᵢ(Nᵢ^(kᵢ−1)/p^½+p^½/Nᵢ^(kᵢ))^(1/(2k₁k₂))·N₁N₂.
  With k₁=k₂=h and N₁=N₂=n this is exactly the note's (2h)^(90h)(log p)⁴(…)^(1/h²)n². Restricting the factors to [n/2,n] and
  to classes is legitimate, since these are only weights.
* At n=p^(1/(2h−1)) both terms equal p^(−1/(4h−2)), which is in the nontrivial window of their Corollary 2. For h=2 the
  saving is p^(−1/24). For GRH h=(l/b)^(1/4)/10, the saving is l/(4h³)=250·l^(1/4)b^(3/4), against the prefactor
  90h·log 2h ≈ (9/4)·l^(1/4)b^(3/4) and l^.24. This is correct, with a margin of about 100×.
* **Fourier completion** of an interval AP modulo W₀q costs O(log p) in L¹: correct.
* The per-class-pair error O(n² log p·e^(−l^.24)), summed over q·(q≤Z) and divided by D₀²/(NW₀), gives
  Z²NW₀³(log p)³e^(−l^.24)=o(l^(−1)). The main term gives Σ_{q>Y}q^(−2)≪1/Y, and the union over J+1 states gives J/Y=o(1).
  All of this is consistent.
* **Burgess** (r=4) needs n/W₀ ≥ p^(5/16+ε). For h=2 the length is p^(1/3−o(1)): fine, with a margin p^(1/48). In the GRH
  case n is subpower, so primes and GRH are genuinely needed, and the note does this. The GRH errors √n·log²p and
  √m·log²p are both dominated.
* The sentence "average over templates **before** summing over the J+1 stages" is unnecessary: the per-template bound is
  uniform. It is confusing but harmless.

### §11 (two independent exact gcds at every checked state — the director's specific request)
* **Residues of (s,t).** At checked state j', (s,t)≡(4^(j'),1) mod M_A², and (1,4^(j')) mod M_B².
  * Mod M_A²: the full s-menus number ⌊j'/2⌋ and each contributes 2²·2²=16; a current s-menu contributes 4.
  * Mod M_B²: menu 0 contributes 1 when partial and 1·4 when full; the other full t-menus contribute 16; a current t-menu
    contributes 4.
  * I checked j'=0,…,4 explicitly and the general parity cases. Optional primes are ≡1, so they are irrelevant.
* **Marker aᵢ.** With X≡−p+aᵢ and Z₀≡−p/4ⁱ−4/p (mod aᵢ²) we get XZ₀≡p²/4ⁱ+4, so λ≡p/4ⁱ (mod aᵢ). Then
  4A≡p(4^(j'−i)−1) and 4B≡−4/p (using t≡1). The first vanishes iff ord_{aᵢ}(4) divides j'−i. Since 4^J<H_J<aᵢ, this happens
  iff j'=i. Also aᵢ∥u at **every** state, from p+tX≡aᵢ (mod aᵢ²) and the fact that s is a unit at aᵢ. So aᵢ divides the A gcd
  exactly once, at state i, and never divides B.
* **Marker bᵢ** is the mirror: 4B≡p(4^(j'−i)−1), 4A≡−4/p, and bᵢ∥v always. The two families never cross: bₖ∤A and aₖ∤B
  at all states.
* The classes are units because −4^(i+1) is a non-square modulo a prime ≡3 (mod 4). The intervals (Hᵢ,4Hᵢ) are disjoint,
  since consecutive ratios are e^(2l^.1). The markers lie in (Y,Z), divide W₀ and are excluded from the §10 sieve, so the
  sieve is unchanged.
* **Per-step ratios.** aᵢ₋₁/aᵢ > e^(2l^.1)/2 and bᵢ₋₁/bᵢ > e^(2l^.1)/2, and the raw charges decrease. Hence each reduced
  cost falls by a factor >e^(l^.1) at each paired step. Correct.
* log M, log N and W₀ are as stated, and the GRH sign prescription for each marker is fine (√H log²p ≪ H/log H). "For each
  sign pattern a chain, not one chain for all" is stated honestly.
* **Last-cost gap.** A≍n², B≍p/N, R_A≍n²/H₀ and R_B≍p/(NH₀): correct. log H₀≈2J·l^.1=o(l^.2).

## B. Independent replays (uv, `ulimit -v 4000000`, one process, each <1 GB and <15 min)
1. **§7 identities** at 300 random primes p≡1 (mod 24) in (10⁴, 3·10⁵), with 6026 random negative owners: everything in
   (6), the price formula (7) as an exact rational identity, both gcd forms of R_A and R_B, and Lu=BE−t. **All pass.**
2. **Cross exits.** At every ≡1 (24) prime in (10³, 2·10⁵) (every third one), I took owners u<400. There were 9,984
   instances of Lt | sB² or Ls | tA². Each was decoded with g=(B,t) (respectively (A,s)) into an explicit
   4/p=1/(us)+1/y+1/z, checked with exact `Fraction` arithmetic. **All 9,984 are valid ES solutions.** The g=(Lu,t)
   discrepancy appears in 145 of 6,026 random states, and the literal false equivalence in 814 cases (F1).
3. **Swings, both sides.** For owners u<300 at the same family of primes: every divisor c>1 of (s,L) with c≡1 (mod 4t)
   and χ(c)=1, and the mirror on (t,L). These are **12,801 swings, recomputed from scratch** as canonical data. (8), the
   v'/u' formulas and k' all match.
4. **Toy end-to-end replay of §§9+11 with J=1**, at a **real 466-digit prime** p≡1 (mod 24):
   * markers a₁=7, b₁=11, a₀=19, b₀=23; template primes q₁, q₂ (t-menu 0) and r₁ (s-menu 1) with the §11 classes modulo
     M_A² and M_B²;
   * (X,Z₀,λ) built to satisfy every §9/§11 congruence, with X,Z₀<p/(2N) and χ(X)=−1;
   * at states 1, mid and 0, the recomputed canonical data equal E=tX, W=sZ₀, L=stλ and (9). Both swings satisfy
     their hypotheses and (8);
   * **A gcd = exactly a₁ at state 1 and a₀ at state 0; B gcd = exactly b₁ and b₀; every marker ∥ its owner at each state;
     no cross-contamination.** This held in 3 seeds; one seed's search loop gave up before finding a prime (a toy issue,
     not mathematics);
   * **the raw relative changes along the chain are ΔA/A = 3.8·10⁻⁴³ and ΔB/B ≈ 7·10⁻¹¹⁹** (see §C1).

   A J≥2 toy is infeasible: N grows like a tower of squares. The general j' pattern was checked by hand (§A, §11).

The scripts were in `/tmp/rv/` (not committed, per the brief). Their logic is fully described above, and they are about
60 lines each to recreate.

## C. Substantive critique (form and scope)
**C1. The descent is planted, and the raw charges are flat.** Along the whole chain A=(X+sλ)/4 with λ<X/(4N), so
(A_J−A_0)/A_0 ≤ S·λ/X ≤ 1/(4T). Likewise (B_J−B_0)/B_0 ≪ XT/p = p^(−1/3+o(1)) in the unconditional case. Both "strict
drops" in §8 and all "falls by >e^(l^.1)" in §11 therefore come **only** from the designed gcds mᵢ, aᵢ, bᵢ. Their sizes grow
along the chain by construction (log Hᵢ is linear in J−i). The chain does not move the owners toward a payment; it relabels
how much of a fixed charge is cancelled. The note says part of this in "Last-cost gap", but §0 and the §11 opening sentence
read as a genuine descent. This is a required fix.

**C2. Missing comparator: the terminal costs are worse than a trivial owner.** §6 of the same note gives an owner with an
unreduced charge < 3Q, where Q is the least nonresidue: u=(p+Q)/4 if Q≡3 (mod 4), else u=(p+3Q)/4. Then s=1, E=Q or 3Q,
and A<E. So R_A<3Q, which is ≪p^(1/(4√e)+ε) unconditionally by Burgess and O(log²p) under GRH (Ankeny/Bach). The
"subpower terminal first cost" of §8 under GRH, exp(O(l^(3/4)b^(1/4)))/H₀, and the unconditional n²/H₀≈p^(2/3−o(1)) are
both far weaker. The §0 label line "subpower terminal first cost … relative to Dirichlet GRH" invites a misreading. A
one-sentence comparator is required.

**C3. The marker scale is bookkeeping-limited, not intrinsic** (observation only, not verified, not required). The ceiling
log M ≪ l^(0.2) comes from the chosen Z and sieve budget. In the h=2 version the BG saving is p^(−1/24), so larger markers
(up to roughly exp(l^(1−δ)), limited by the Linnik tower through N) look possible. This would strengthen the "per-step
factor" without changing C1.

**C4. A positive point.** The construction is genuinely at a single prescribed p, with no averaging over the prime. It
honestly states that neither cost reaches 1, that the chain is designed rather than started from a minimum or an arbitrary
point, and that the swings within a step need not be monotone. The F1–F4 screens are appropriate: F3 holds because the supply
uses χ and the prime field, and F4 because no face is required to hit.

## D. Required fixes (by location, on `95a0f4913`)
* **F1 (§7, line 159, cross exits).** Replace "With g=(Lu,t)=(B,t)" by "With g=(B,t) (which divides Lu=BE−t)". As written,
  the equality fails (p=1009, u=170), and so does the equivalence "Lt|sg² ⟺ Lt|sB²" with g=(Lu,t). The final criterion is
  correct (replay §B2).
* **F2 (§0 Result R2 and §11 first paragraph).** State that the raw charges A,B are constant up to relative
  O(1/T) and O(p^(−1/3+o(1))) respectively. All reduced-cost drops, including the factor e^(l^.1) per step, come from the
  planted marker gcds (C1).
* **F3 (§0 Label R2 and §8 "Relative to Dirichlet GRH …").** Add the comparator: a single canonical owner with R_A<3Q
  (§6) gives ≪p^(0.152) unconditionally and O(log²p) under GRH. Hence the terminal costs of §§8 and 11 are **not**
  improvements and the "subpower" clause is not a record (C2). Also update "prescribed final gcd sign" to "all 2(J+1)
  marker signs (§11)", since §11 supersedes §8's single marker.
* **F4 (§8).** Mark the m-specific sentences as the J-free first version superseded by §11, or rephrase them. Otherwise the
  §8 statement (all gcds 1 except the last) contradicts §11 (a fresh gcd at every state). One clause such as "§11 replaces
  this marker scheme" placed in §8 would do.
* **F5 (§0 form).** The R2 block packs "Review R2: none. Triage: …. STATUS delta: none." into the Scope line. Split it into
  the standard §0 fields. Replace "scoped positive method" by a standard triage class: NULL (WAVES only), plus the optional
  METHOD-CX line of §E. Set Review R2 to this file and the other reviewer's file once filed. The R1 block's bare
  "Label:/Scope:/Review:/Triage:" headings should be prefixed "R1" for symmetry.
* **Optional (§7).** Write "L>0 since L=(4AB−1)/k". Delete or explain the §10 "average over templates before summing" remark.

## E. Triage and master-file suggestions
* **WAVES (one line).** "WILD2 §§7–11 (PROVED rel. QR, Linnik, fixed-AP PNT, Burgess, BG Thm 8; signs rel. Dirichlet GRH):
  at each large hard p, a designed canonical two-owner swing chain with ≫log₂p/log₃p paired steps and exact planted gcds on
  both faces at every state. Raw charges essentially constant; terminal costs ≫ the trivial 3Q owner; no payment."
* **FRONTIER §6 (optional METHOD-CX, one line).** "Counts of reduced-cost drops along owner chains are not a progress metric:
  they can be manufactured by planted marker gcds while the raw charge stays constant (WILD2 §11)." Merge this with any
  existing line about descent counts without an endpoint (the z121 Assessment has the same root cause).
* **STATUS:** none.

## F. Coverage and what was not checked
* **Checked:** §§7, 9 and 11 line by line by hand. §8 combinatorics and growth. The §10 analytic interface (statement and
  parameters of BG Thm 8 against the source PDF, the h-balance, the Burgess window, the GRH error sizes, the completion cost
  and the final error budget). Replays §B1–B4.
* **Not checked:**
  * the proofs of BG Thm 8, Burgess, Linnik and GRH (they are inputs);
  * the dependent quantitative sieve of §10 in full detail, including the counting of the prime version beyond the size
    checks (assigned to the separate reviewer);
  * §§1–6 (R1, reviewed earlier), except the §6 formula used in (7);
  * the ORDER §6 and MINIMUM §7 interfaces cited at the start of §7 (the note re-derives everything used, and I checked
    those derivations);
  * a J≥2 numerical toy (infeasible in size).
* No changes were made to the work. No merge, posting or finish script.

---

## Supplement: recheck of pin `19e283c43` (supersedes `95a0f4913`; diff `95a0f4913..19e283c43`, `notes/z122/WILD2.md` only)

**Verdict on `19e283c43`: ACCEPT** within this review's scope: §§7–9, §11, the §10 interfaces and the §0 form. The §10 quantitative sieve
remains with the separate analytic reviewer, as §0 now states. This was a reading recheck only; I ran no new experiments, as requested.

* **F1 (§7 cross exits): fixed correctly.**
  * The proof now takes g=(B,t), with g | Lu=BE−t, a=Lu/g, b=t/g and a+b=(B/g)E. It cites the p=1009, u=170 counterexample.
  * The valuation argument for Lt | sg² ⟺ Lt | sB² is correct.
  * New step "E ≤ a+b ≤ ab+1 ≤ (p+E)/4+1, hence E<p and (E,us)=1": checked. E | a+b>0 gives the first inequality, and
    ab | us=(p+E)/4 gives the last. Since (E,us) | p and 0<E<p, it follows that (E,us)=1.
  * The explicit denominators us, pcus/a, pcus/b are integral because a,b | us, and they sum correctly to
    E/(pus)=4/p−1/(us).
  * The criterion is stated as "sufficient, not claimed necessary". This matches replay B2.
* **F2 (planted descent): fixed.** §0 Result R2 now says "by planting the cancelling gcds". It gives the relative raw
  variation O(1/T) for A and O(p^(−1/3+o(1))) for B. §11 adds the bounds (max−min)/min ≤ Sλ/X < 1/(4T) and ≤ Tλ/Z₀ < TX/p,
  which I checked from λ<XZ₀/p and Z₀≤p/(4N).
* **F3 (comparator): fixed.** §8 adds a single-owner comparator: u=(p+d)/4 with d∈{Q,3Q}, s=1, E=d and R_A ≤ A < E ≤ 3Q.
  The cited sources are in the repository at this pin, and the quotes match:
  * Burgess 1957 Thm 2: Q=O(p^α) for every α>(1/4)e^(−1/2)≈0.1516, `data/z63/precedent/sources/burgess_least_qnr.txt`;
  * Lamzouri–Li–Soundararajan Cor. 1.1: under GRH, Q<(log q)² for primes q≥5,
    `data/z63/precedent/sources/lls_grh_least_qnr_and_least_prime_ap.txt`.

  §0 and the Last-cost gap paragraph now say that the terminal costs exceed the comparator by divergent factors and that the
  subpower clause is not a record. The sign clause now covers all 2(J+1) marker signs.
* **F4: fixed.** §8 is headed "First version; §11 replaces the single-marker scheme on a different chain".
* **F5: fixed.** The standard fields now carry R1/R2 prefixes, with Triage R2: NULL (WAVES only), STATUS delta R2: none
  and Review R2 citing this file, `3ec50bf3d` and the coverage. The optional items were also done: "L>0 since L=(4AB−1)/k",
  and the "average over templates" remark was replaced by a uniform-in-template union bound.
* **No new mathematics** beyond the above. The rest of the diff is relabeling, which I checked line by line. Triage and
  STATUS proposals are unchanged: NULL with WAVES line only, and an optional FRONTIER §6 METHOD-CX line as in §E.

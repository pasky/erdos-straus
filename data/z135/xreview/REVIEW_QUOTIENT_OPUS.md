# Hostile cross-lab review: z135 QUOTIENT (`notes/z135/QUOTIENT.md` at `3c07f33df`)

Reviewer: Claude Opus (Pi side agent z135-rquotient). Author: Astra. The diff `f5a0ead89..3c07f33df` adds only the note
(245 lines). There are no scripts or data, so nothing could be replayed from the author.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deductions. The fixes needed are to scope
wording and presentation. No proof of ES is claimed or implied. The note is ES open, METHOD-CX at constructed soluble
primes, and that triage is appropriate.

## 1. What I checked by hand (line by line)

**§1 framework.**
* The residuals R/Z of the X, Y and S slots are in lowest terms when p∤R.
* The cost formula: (j,ab)=1, and C equals the product of the reduced denominators.
* The converse: ab|Z and R|a+b.
* The finite-cost X word: when (p/R)=−1, a prime l|X_R has (l/R)=−1, and l^{(R−1)/2}≡−1.

**Exchange (Q).**
* All of the following hold: qt=(p/α)j+4D, X=qjS−αD, t≡3 (4) and Xt=(p/α)j²S+βD.
* The new row 4/p=j/X+β/(pjS)+αβD/(pjSX) is correct.
* (D,X)=(D,S) holds prime by prime, so gcd(D,SX)=gcd(D,S²) and C_new=jD/gcd(D,S²).
* C_old=4D/gcd(4D,S).
* The proper-divisor claim holds. At an odd l|D, ν_l(S)≥1. At 2, the exponent drops by at least 3.
* With j=1 and v<p we get α=β=1, q≡3 (4) and t<p. The alternative word D/X at X_q is valid.
* The p-letter placements: β=p gives t>p, and α=p gives j>4D, so neither is a shortcut.
* Observation: the new slot pjS/β is the old row's second integral argument. The drop is therefore a reset at a shared
  slot, consistent with the graph model.

**Theorem / table (1).**
* These identities hold: qc=r+4A, tr=pc+4A, p+256A³c=tv, p+v=8Aqc, and u=8Acv−p=Bt+B+v.
* Every listed word is ≡−1 at its label, and every listed cost is right (2, 16A, 128A²).
* Rows (2), (2Ar, 2Art, prt/16A) and (2pAc, 2Aqc, pqc/16A) are correct.
* The slot 2Art has reduced label tp+B>p, which is out of range.
* B/q at X_v is (Q) with D=8A², S=2Ac, j=1, and it drops 16A→2 back to (2).
* At p/(256A³c) the reduced label u is coprime to 2pAcv and t<u<p.
* The component is therefore closed below 128A² under in-range resets.

**Forced-label claim.**
* (−B/q)=−1 because q≡7 (8).
* Every other prime up to 4Q², including the pins A and z, is a square residue.
* Composite R≤1.1Q containing some q_i would be ≥3Q.
* v_old=q_new is excluded by the requirement that the shifts be distinct, since v<2Q<2q.
* (t/p)=(q/p) because qt≡B and (2/p)=1.

**§4 exclusions.**
* X_q: the exponent bounds |i|≤3 and 2^{|j|}≤2K are correct. The rational-equality solve gives exactly 4A/r and p/B.
* X_v: the reduction is mod z with p≡1, followed by a lift mod v using 11|v, which holds because 32≡−1 (11) and A≡1
  (11). Since p≡4 (11) has order 5, this forces e=0 or e=−1 as claimed.
* Y_q and Y_v hold by size.
* S_v holds by reciprocity: (l/v)=1 for every l|v+1, (2/v)=1 and (p/v)=1.
* (5) for S_q, S_t and X_t:
  * The identity 4Bgd−4nD=gE−nf gives d|h²(gE−nf)².
  * When n≠0 at R=t, d is unbounded, a contradiction.
  * When n≠0 at R=q, K⁴B⁵=o(q) gives a contradiction.
  * The proportional case gives p/B only at S_t. A∤S_q and A∤X_t hold because t≡−1 (A).
  * The case n=0 gives 4A/(pc) and p/(256A³c), the latter exactly at h=K.
* Y_t:
  * Both displayed identities are correct.
  * nf−hqa≠0 holds because f(hB−f)≤h²B²/4<h²q.
  * The Pell identity (2Δt+hB)²−4ΔG(nt−2a)²=h²B²+4Δh is correct, and the count of ideals and units is standard.

**§2 bookkeeping.**
* The zeros of the four forms at A, q and z are correct, using B²<q and B<z.
* At the small pins:
  * 3 and 11 divide v, and the forms are still units there.
  * A≡2 (17) is genuinely needed, because A≡1 would give 17|p+v.
* The 2-valuation argument in (3) is correct.
* The z²|v and (3)-violation counts are correct.
* The exclusions against old pins and old forms are correct.
* ★: p=Dw−1 is right.
* p≡1 (840) is right.

**§3.**
* Shape of the two-large-factor count: the population is at least .999U, and each of r and c loses at most .496U. This
  leaves about .007U, which is at least the claimed .005U.
* The BV moduli are ≤P^.497.
* Roots are distinct off W, because every root coincidence lies in primes ≤4Q², and those are in W.
* The switch step is sound:
  * The whole-tail residue eliminates L.
  * A nonzero exponent difference has |Δ|≤2, so at most two classes are possible.
  * The resulting loss is O_J(U/q) or O_J(U/z) per test, with Q^{o(1)} tests.

**§5.**
* (6) is exactly CLASP (2) with h=1 and c→C.
* "No divisor ≡−1 mod V" holds at q and at v.
* VC=a and Va=C reduce to (3) of CLASP. I re-derived N=b(4dV−p).
* e=V and f=V give a C=1 word at X_V, which is absent from (1).
* 4da²+e=V gives N=4daCe. At v this forces e=q, and then da²=8A² fails at 2.
* For the last I coincidence:
  * DF=VN/4, l∥V and l∤N, hence l∤FC and C|D′.
  * The targets are 8A² (mod q) and −H/4 (mod z).
  * The sixth test reduces to the constants that (3) excludes.
* The P^δ Type II count: all three cases (l|d, l|ab, l|C) come to P^{1−δ+o(1)}, which is o(U).
* p^.51: the large prime >P^.495 exceeds 5/12, so (L,r)≤r/P^.495≤p^.51.

## 2. Independent replay (scratch `mktemp -d`, uv + sympy, `ulimit -v 2e6`, each run <45 s, one process)

1. **(Q) brute force.** Over all primes p≡1 (8) below 1400, all v<p with v≡3 (4), all q|X_v, all three (α,β), and
   D<400 with the hypotheses of (Q):
   * 5204 instances were checked.
   * In every instance the identities hold, both rows sum exactly to 4/p, the intrinsic costs equal C_old and C_new, and
     the new reduced label is t.
   * All 465 cases with j=1 and C_old>1 drop strictly, C_new divides C_old, t<p and α=β=1.
   * The p=1009 example (16→6 at t=23, word 4/9081, 3/790 + 8/(6054·790)) is reproduced exactly.
2. **Instance of §1 (not in the asymptotic regime).** A=137, q=10009079 (≡7 mod 16, ≡−4 mod A), and p=219782949340753
   satisfying (4) mod 16·A·q. I enumerated every word with C≤K=128A² by exhaustive exponent enumeration.
   * All identities, Jacobi signs ((p/q)=(p/t)=−1, (p/v)=+1) and the u-label claims hold.
   * X_q gives exactly {4A/r (2), p/B (16A)}.
   * X_v gives exactly {B/q (16A), p/(256A³c) (K)}.
   * S_q, S_v, Y_q, Y_v and X_t are empty.
   * S_t has the three table words **plus an extra word p^{−1}/(2·5²·4007²) of cost 20035**. This is the n≠0 case of
     (5), possible only because E=hB²≫t at this size. It is consistent with the note, which requires P≫_Q, but it shows
     that table (1) genuinely fails at moderate sizes. Nothing finite is certified.
   * Y_t was not enumerated.

## 3. Critique, falsifiers and scope

* **Main sensitivity.** The whole obstruction is asymptotic in P for fixed Q, and the thresholds are astronomically large:
  for example, z>Q^.42 must beat 2^{21}A^{10}, which needs Q^{.02}≫10^9, and K⁴B⁵=o(q). This is fine for a METHOD-CX
  with "no effectivity", but the note should say explicitly that no finite instance is claimed. My replay shows the
  table can fail otherwise (§2.2).
* **Move-set scope.** "Isolated" and "closed" are relative to in-range (R<p) resets of the VEER §6 type. The exit via
  2Art (label tp+B>p) is excluded only by the definition. The §1 body says this, but the §0 Result sentence does not.
* **Comparison.** The predecessor traps (z132 FORCE/OPEN, CLASP §4) were CONDITIONAL on Dickson or Schinzel. This one is
  unconditional, relying on BV, the sieve and CLASP §§1–3, all of which are PROVED rel. published results. This is a
  real improvement in kind for the trap family, but the note does not point it out.
* **Labels.** These are right. "PROVED rel. CLASP §§1–2.4": CLASP itself is ACCEPT-WITH-FIXES, and its review fixes were
  not separately re-audited. Quote that.
* The falsifier screens F1–F4 are adequate, if cryptic. No 8/131, 8/241 or 4545 assertion is made.

## 4. Required fixes (by location)

1. **§0 Result/Scope.** Add "under in-range (R<p) resets of the VEER §6 move set" and "for P≫_Q (no finite instance
   certified)".
2. **§1 Theorem.** State the quantifier order explicitly: J, then Q≥Q₀(J), then the choice of pins, then P≥P₀(Q, pins).
3. **§4 Y at t.** Add the missing step for t≪_Q a². From the last identity, 4Ga|nf−hqa|=|h²q+f(f−hB)|≪f²+1, with f≍Ga²/t
   and f≪a.
4. **Throughout (form).** Add a symbol table, or rename the overloaded symbols:
   * c (rough factor) versus C (multiplier) versus C (ET coordinate);
   * D, which has four meanings: in (Q), in (5), dC in §5, and the slope in §3;
   * u: the ★ parameter, the new label and the tail cofactor;
   * N: the shift versus N₁;
   * d.

   As written, the note is close to unrefereeable.
5. **§0 Review.** Point to this report.
6. **Optional §0 Label.** Note "unconditional (no Dickson/Schinzel), unlike z132/CLASP §4 traps".

## 5. Not checked

* CLASP §§1–3 itself. I relied on its statement and its Opus review.
* z127 LEAST, the VEER §6 definitions beyond what is quoted, and the DELTA_TRANSPORT and SYZYGY priority comparisons.
* BV and fundamental-lemma error bookkeeping beyond its shape: the Cauchy–Schwarz handling of d^{ω(n)} multiplicity and
  the uniformity of the O_J constants in the switch.
* The constants in the §2 BV triple count.
* Y_t and the full nine-face table numerically in the asymptotic regime (infeasible).

## 6. Triage

METHOD-CX, as proposed. It is one FRONTIER §6 line, merged with SYZYGY and CLASP by root cause. STATUS delta: none.
I agree.

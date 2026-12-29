# REVIEW — z129 BIT (`notes/z129/BIT.md` at `9407b4a34`), hostile cross-lab review, Opus

Reviewer: Claude Opus (Pi side agent z129-rbit). Object: BIT at `9407b4a34` (Astra), diff `d7d5ef947..9407b4a34`. That
diff touches only `notes/z129/BIT.md`: no scripts or data. Dependencies read: SIGN §§1–4 at `d7d5ef947`, CHARGE §3 at
`3f3df6fcf`, and the SIGN reviews A/B (`data/z129/xreview/REVIEW_SIGN_OPUS{,B}.md`). The later BIT commit `4a5bc1a02` is
**not** reviewed.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3. The theorem holds as stated relative to the
listed inputs, at the level of an exponent-careful sketch. The §3 implication is correct, and its "open" label is honest.
The fixes concern labels, the scope of §0, qualifiers inherited from SIGN, and the precision of §3. There is no CLAIMED ES
result, no major flaw and no service issue. **Triage: NULL (partial forcing). STATUS delta: none.** It warrants a WAVES
line only.

## 1. What is claimed (restated so it can be falsified)

The parameters are L=log p, X=p^.05, J≈L/(4000 log L), A≈J/10⁴, B=lcm(1..A)³, S=⌊A/10⌋, and P any product of J split
primes in (L²⁰,2L²⁰] avoiding the divisors of 1+64ps² (s≤S). Write Ω={b∈(X,2X): B|b, b²≡−4p mod P}, with
|Ω|∼X2^J/(PB).

The claim is that for ≫|Ω|/log L distinct b∈Ω:
* the two locked levels (1,H)→(H,b) of SIGN/CHARGE §4 type exist, with the initial prime t∈(L⁸,L¹⁶] depending on b;
* for every s≤S, a locked Type II drop at label 4bs−1 exists iff χ(4bs−1)=−1.

§3 then gives a conditional implication: a one-sided o(1/log L) bound on two-shift correlations over all of Ω forces one
favorable bit.

## 2. Line-by-line checks (by hand)

**§1 parameters.**
* log B=3ψ(A)∼.0003J. ✓
* log P∈[20J log L, 20J log L+J log 2], so P=p^{.005+o(1)}. ✓
* (P,B)=1 holds by size, so Ω has exactly 2^J classes mod PB. The rounding is 2^J=p^{o(1)}≪X/(PB). ✓
* The excluded primes number at most S·O(L/log L) against a pool ≍L²⁰/log L. ✓

**Levels and locks** (re-derived, not just cited):
* t≡3 mod 8 and (−p/t)=1 give k₀≡3 mod 4. The identity t·x₀=p(t+1)/4+H² holds.
* (t+1)/4 is odd, which is why the note uses mod 8 rather than SIGN's "H odd at 2". The exclusion m≢−1 mod r for
  r|(t+1)/4 gives (H,x₀)=1. ✓
* At k₁: m·x₁=H(p+Hb²) and (m,H)=1, so x₁=HI with (b,I)=1, D=H, W=b. ✓
* CHARGE §3 (2) at k₀: x₀/k₀≈(t+1)/4≤L¹⁶ and R=H²=p^{.1+o(1)}.
* (2) at k₁: x/k≈H, R=H²b², W=b. The larger left side is p^{.7+o(1)}, below k≥p^{.95−o(1)}. ✓
* H≤8X·e^{.001J}=p^{.05+o(1)} because J=o(L). ✓
* The CHARGE §3 lock statement is unchanged in substance from `8c30c331b` to `3f3df6fcf`. The only addition is the
  minimizer-credit sentence, which is consistent with BIT.

**Pooled initial lock.**
* *Reciprocal mass of T:* (1/8+o(1))log 2. Under GRH the error at Y≥L⁸ is relatively L^{−2}. ✓
* *Mean of Σ_{r|t+1}1/(r−1):*
  * Primes r>L contribute at most 16/(L−1)=O(1/L) pointwise. The note's O(log L/L) is weaker but true.
  * For r≤L the mass of t≡−1 mod r is ≪1/(r−1). Only an *upper* bound is needed, so Brun–Titchmarsh suffices and GRH is
    not needed here.
  * Σ1/(r−1)² converges, so Markov gives C. ✓
* *Local fraction:*
  * mod 4 contributes 1/2;
  * mod t, one root orientation contributes 1/(t−1);
  * each r contributes (r−2)/(r−1), since m is automatically a unit mod r (all prime factors of m exceed L¹⁶);
  * (1−x)≥e^{−2x} for x≤1/2 then gives ≫1/t. ✓
* *Avoiding 4H≡1 mod t is automatic:* t∤m because every prime of m=Pq exceeds L¹⁶≥t. The choice of orientation is
  harmless but redundant.
* *Pairs t≠t′:* keeping only the two orientation conditions gives ≤(1+o(1))/(2(t−1)(t′−1)). ✓
* *Transfer to split primes q.* Moduli are ≤4L³²·L¹⁶, so the GRH error per class is √Q·L² against a main term
  ≍Q/(L·L^{O(1)}). The relative error is p^{−.0225+o(1)}, uniform over ≤L³² pairs. Nonprincipality comes from
  ramification at p. ✓
* EN≍1 and EN²≤EN+(Σ_T 1/(t−1))²=O(1). Paley–Zygmund (the note's "Cauchy") gives a positive fraction. ✓
* *Uniformity:* this is uniform in the dyad because T does not depend on Q.

**Root interval.**
* *CRT Fourier bound:* the ± roots at each l give |cos|, and the q-factor is bounded by 1. ✓
* *q mod P:* the relative error is φ(P)L³/√Q=p^{.005−.0225+o(1)}=p^{−.0175+o(1)}, as stated. ✓
* *Mean of the cosines:* E|cos|≤(1/2−1/(2(l−1)))^{1/2}<1/√2. ✓
* *Primes of P dividing j≤e^{.02J}:* at most .001J/log L=o(J). ✓
* *Mean bound and union:* (1/√2)^{J(1−o(1))}=e^{−.3466J(1−o(1))}≤e^{−.3J}. Markov and the union over j leave
  e^{−.18J}. ✓
* *Erdős–Turán:* with H′=e^{.02J} it gives D≪e^{−.02J}. ✓
* *Length against discrepancy:* the normalized length X/(Bm)≥e^{−.0013J−o(J)}/32 exceeds the discrepancy by e^{.0086J}.
  The count is therefore (1+o(1))·2^{J+1}X/(Bm). ✓
* *Counting b:*
  * each dyad has ≫Q/L split q with a lock and good discrepancy (a positive fraction minus o(1));
  * that gives ≫|Ω|/L pairs per dyad, over ⌊.001J/log 2⌋ dyads;
  * each b has at most 22 primes q≥p^{.045} dividing 4p+b²≪p;
  * the result is ≫J|Ω|/L=|Ω|/(4000 log L) distinct b. ✓
* b∈Ω holds because P|m|b²+4p and B|b. ✓

**Deletion (SIGN §3 at the new parameters).** The column parity uses B|b:
* odd l≤A: n≡−1 mod l and n≡3 mod 4, so (l/n)=1;
* l=2: 2⁹|B gives n≡7 mod 8.

The obstruction f=min(h,n/h):
* is nonsquare, coprime to every l≤A, and satisfies f≤√(8XS);
* for small f: √A·log²(fA)≤√A·L^{.14}=o(A), since A≍L/log L. ✓
* for large f: the r=⌊L^.04⌋ test primes are ≤A, and their product is e^{O(L^.04 log L)}=e^{o(L^.07)}. ✓
* (f,P)=1 by the 1+64ps² exclusion, and PB√(8XS)=p^{.03+o(1)}≤X absorbs the +1. ✓

The total ≪|Ω|SL·2^{−r} is o(|Ω|/log L). ✓

**§4 algebra at the new parameters.**
* g a²|B: v_l(ga²)≤1+2⌊log_l A⌋≤3⌊log_l A⌋. This is why lcm³ replaces SIGN's (A!)³, and it keeps log B=O(J). ✓
* With s≤A/10 the debt c/(c,V)≤n/(A+1)<4bs/(A+1)<.4b. ✓
* The sizes R≤p^{.2+o(1)}, x/k≤2XS=p^{.05+o(1)} and k≥p^{.95−o(1)} are preserved, so the CHARGE §3 lock applies at the
  recipient with W=h. ✓
* 3⇒1 is the general reciprocity necessity: every Type II label n<p satisfies n≡−1 mod 4Gd and χ(n)=−1. ✓

**§3 sufficiency.**
* Σ_{b∈Ω}(Σ_sχ)²=|Ω|S+offdiag, and every term is ≥0.
* If no arrival b′∈Ω′ has any χ=−1, the left side is ≥|Ω′|S²≫|Ω|S²/log L.
* The diagonal |Ω|S is o(|Ω|S²/log L) because S/log L→∞.

So the implication is correct, and so is the remark about subsets of size S′ with S′/log L→∞.

## 3. Computations (independent replay)

The replays used plain Python via `uv run --offline --no-project`, in scratch `mktemp -d` → `/tmp/bitrev.sppNIH` (not
committed). They ran in one process with ulimit −v 2 GB, each run under 2 min.
1. **3⇒1 exhaustive check.** At p∈{1009,1129,1201,1801,2521,2689}, the search covered all k≡3 (4), all G|x and u<60.
   It found 1,565 Type II lifts with n<p, with **0** violations of n≡−1 mod 4Gd or χ(n)=−1.
2. **Construction (4)** at toy letters A=12, B=lcm(1..12)³, p≈840·10³⁴⁷ in Mordell classes, random b∈B·[1,10³], s≤3,
   χ(n)=−1.
   * Of 88 trials, 83 passed every identity: integrality, 0<k<p, k≡3 (4), G|x, x=bV, credit b(c,V), debt c/(c,V)≤4bs/(A+1),
     (c,V)|s.
   * In the other 5, no letter vector g was found. These are toy rank failures; the note's deletion is asymptotic.
   * At p≈10⁴⁰ every case failed k<p, as it must, because b≫p^.05. This confirms that the size condition matters.
3. **Pooled-lock local fraction.** Exact enumeration mod 4t·rad((t+1)/4) for 12 primes t∈[11,400) matched
   1/(2(t−1))∏(1−1/(r−1)) with 0 mismatches. In addition, 754 random H in class with t<2000 passed k₀≡3 (4), the identity
   for t·x₀ and (H,x₀)=1.
4. **Correlation sample (auxiliary, fixed p≈8.4·10¹⁴).** Toy Ω: X=10⁹, B=2520, P one split prime, |Ω|=786, S=24.
   * The normalized off-diagonal mean was −0.0030, against noise ≈0.036.
   * No b had all 24 signs equal to +1.
   * This is EVIDENCE only, nowhere near the asymptotic ranges.

## 4. Debate and challenges

1. **What BIT actually buys over SIGN.**
   * The density loss falls from (φ(M)L)^{−1}≈L^{−9} to (log L)^{−1}, through pooling t (which removes φ(M)) and ≍J
     dyads (which removes L/J).
   * The decisive change is that S is now ≍L/log L≫log L.
   * With SIGN's parameters (S=L^.1, loss L^{−9}) the same second-moment test is **impossible**: the diagonal |Ω|S
     dominates the target |Ω|S²L^{−9}.
   * So the gain is qualitative. The test becomes selection-free, about Ω only. The note says the S′≫(log L)² part but
     not this comparison, which is the real "distinction from SIGN".
2. **The log L loss is intrinsic to the method.** Getting positive density needs ≍L dyads, that is, an m-range of ratio
   p^c. Then the normalized interval p^{−c} would fall below the discrepancy e^{−.01J}=p^{−o(1)}, which is tied to
   J≍L/log L with polylogarithmic primes. Even positive density δ<1/2 would not make a single-shift first moment
   sufficient. Pair correlations, or a correlation with the selection, are unavoidable.
3. **The open estimate is far beyond known technology, even under GRH.**
   * Single-shift sums Σ_{b∈Ω}χ(4bs−1) **are** GRH-controlled with power saving. Via the Lindelöf consequence,
     Σ_{n≤x}χψ(n)≪√x·p^ε. The modulus 4sPB=p^{.005+o(1)} is below √x/p^ε=p^{.0225}.
   * The note's sentence "GRH prime estimates … do not give" is true, but it understates this. The first moment is not the
     obstacle.
   * The two-shift sum χ((b−β_s)(b−β_u)), with β=(4s)^{−1} mod p spread out, has length p^{.05}. This is below
     Burgess's p^{1/4} and below known bilinear χ(xy+a) ranges (product ≈p^{.05}≪p^{1/2}).
   * Dirichlet GRH says nothing about it. Requiring only o(1/log L) savings does not change the class of the problem: no
     saving at all is known there.
   * Heuristically, square-root cancellation is expected and replay 4 shows no bias. No falsifier at a prescribed p is
     known, and none is excluded. The note says so.
4. **The alternative route is not mentioned.** An equally sufficient test is the correlation of χ(4bs−1) with the
   arrival indicator, "4p+b² has a prime factor q in range with an old lock". It is also open, and it is a
   divisor-in-range event. The note's choice of a pure character test is sensible, but its "one sufficient" should be read
   as one of two natural ones.
5. **"Type II" and the third move (inherited from SIGN reviews A/B).**
   * The iff concerns Type II recipients only. A Type I drop is neither predicted nor excluded.
   * A favorable bit gives the **second** move only. The new debt c/(c,V) has no B-divisibility, so the letters and the
     coefficient choice (4) are unavailable for a third move.
   * BIT §0 says "No second full drop forced … no iteration", but its Result sentence lacks "Type II".
6. **Representation of credit.** "Credit a multiple of b" holds for G=ga², where the credit is b(c,V). In canonical form
   (g,au) the credit is b(c,V)/a and the debt is unchanged. This is SIGN-A fix 4, and BIT inherits it.

## 5. Required fixes (by location)

* **F1 (§0 Result).**
  * Write "≫1/log₂p of Ω (SIGN (3) at BIT's parameters J,A,B,P)" rather than "the entire set in SIGN (3)".
  * Add "**Type II**" before "one-bit test/drop".
  * Make c explicit: S=⌊A/10⌋∼L/(4·10⁸ log L).
  * Optionally avoid "log₂" for log log, since it clashes with binary log.
* **F2 (§0 Label).**
  * Cite SIGN §§2–4 at `d7d5ef947` as reviewed by SIGN A (`d6356e692`) and B (`46fb38c14`), ACCEPT-WITH-FIXES.
  * Cite CHARGE §3 as integrated at `885ec88aa`, reviewed by CHARGE A–D, with its lock unchanged through `3f3df6fcf`.
    Replace the ambiguous "its CHARGE §3 lock".
  * State that BIT's new parts are proved here only and are not covered by those reviews: the pooled t-lock with its
    second moment, the multi-dyad count, and the lcm³/A≍J re-parametrization of the deletion.
  * Add the elementary inputs: Dirichlet approximation, Hensel, Paley–Zygmund.
  * Add "no effective onset".
* **F3 (§1 Theorem).**
  * Write "(credit of exhibited minimizer, minimum debt)"; minimizers at k₁ have credits that are multiples of H.
  * Add the canonical-form credit caveat (§4 item 6).
* **F4 (§2 Old locks).**
  * Note that "avoiding 4H≡1 mod t" is automatic, since all primes of m exceed t.
  * Say whether the fraction display is unconditional or conditional on m≡3 mod 4.
  * Optional: change O(log L/L) to O(1/L), and note that Brun–Titchmarsh suffices for the upper bound on the mean.
* **F5 (§3).**
  * Replace "if there is no second drop" with "if no arrival has a Type II drop at a label 4bs−1, s≤S".
  * Replace "≫(log L)² multipliers" with "any fixed set of S′ multipliers with S′/log L→∞".
  * Add one sentence each:
    * single-shift sums over Ω are GRH-controlled, so only the two-shift correlation, or the correlation with the
      selection, is open;
    * the length p^.05 is below the Burgess and bilinear ranges;
    * SIGN's parameters could not use this test at all (§4 item 1);
    * a favorable bit gives the second move only (§4 item 5).
* **F6 (§0 Review).** Record this review.

## 6. Triage and propagation

NULL (partial forcing), as the note proposes; STATUS delta none; a WAVES line only. A FRONTIER §6 one-liner is optional,
at the orchestrator's discretion. It could merge with the SIGN line: "the second Type II transfer reduces to two-shift
correlations of χ(4bs−1) over a structured progression set of length p^.05, below Burgess; no third move". No master-file
quotes of BIT need correcting.

## 7. Coverage pin and what was not checked

**Checked:**
* all of §0 (format, label, scope, screens F1–F4);
* §1, §2 (pooled lock, root interval, deletion, payment) and §3, line by line at exponent level;
* the SIGN §§2–4 adaptation, re-derived at the new parameters;
* the CHARGE §3 lock text at `3f3df6fcf`, compared against `8c30c331b`.

**Not checked:**
* independent proofs of the GRH inputs, PNT or Erdős–Turán, which are used as cited;
* the numerical onset;
* any toy at the asymptotic ranges;
* the SIGN §3 rank obstruction beyond the re-parametrization (SIGN reviews A/B cover it);
* a priority or literature audit of the two-shift estimate;
* BIT `4a5bc1a02` and SIGN §5.

## Appendix: replay core (scratch, not committed as scripts)

```
# (1) for p small Mordell prime; k in range(3,p,4); x=(p+k)//4; G in divisors(x); u<60:
#     if (p+4Gu²)%k==0 and n=(p+4Gu²)//k<p: assert leg(n,p)==-1 and (n+1)%(4*G*gcd(u,x//G))==0
# (2) b=B*z, n=4bs-1 with leg(n,p)=-1; g = letter product with jac(g,q)=leg(-p,q) at q|n;
#     z²≡-4pgs² mod n (Tonelli+Hensel+CRT); first a≤A with |az-jn|≤n/(A+1); reduce by gcd(a,j);
#     G=g a², D=b/G, u=Dc, k=(p+4Gu²)/n; check 0<k<p, k≡3(4), G|x, x=bV, credit G·gcd(u,x/G)=b(c,V), debt c/(c,V)
# (4) Om=[b in (X,2X), b≡0 mod B, P|b²+4p]; off=Σ_b ((Σ_s leg(4bs-1,p))² - S)
```

# Hostile cross-lab review: z128 SCARCITY §4 (commit 10ae2ecab)

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Object: `git show 10ae2ecab:notes/z128/SCARCITY.md`, §0 line
for §4 and §§4–4.3 (the only change in `616bc4304..10ae2ecab`; that range touches no scripts or data). §§1–3 were not
re-proved, as instructed. §2's theorem and its last paragraph (u | x/G ⇒ completion) are used as black boxes.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form and exposition only. I found no substantive gap, no sign error
and no wrong label. Triage **BARRIER-SCOPED** and **STATUS delta none** are agreed. This is not a claimed proof of ES, and
the note does not claim one.

## 1. What was checked, line by line

**Mark dictionary and (10).**
* The secondaries `4gja−c` follow from `P+4ga²=t′(4gja−c)`, and all labels are 3 mod 4 when p≡1 (4).
* The denominators are `(gab,pgja,pgjb)` for II and `(pgab,gja,gjb)` for I. They give exactly the three faces (p+z)/4,
  p(z+1)/4 and p(pz+1)/4. The residuals are z/[p(p+z)/4], z/[p(z+1)/4] and z/[(pz+1)/4], and z<p makes z coprime to each
  budget. This agrees with REMDESC §22.1.
* Only necessity is used. The general g needs no squarefreeness, so the dictionary is a superset of REMDESC's marks, which
  is the safe direction.

**§4.1, label k.**
* f-reduction: f is the product of the h smallest odd primes of x. It is at most x^{h/ω_odd(x)} ≤ X^{.05+o(1)}, and
  Σ1/f ≤ (loglogX+O(1))^h/h! = X^{−c/20+o(1)}. f|x gives (k,f)=1 because f<p.
* (11): one class mod kf for each (f,k,class). The +1 terms cost at most X^{.222+o(1)}. Correct.
* First face: this is exactly §2 with the same c, so e>0 thereafter is legitimate.
* Second face: if p is absent, a+b ≤ (k+5)/4 < k. If p is present, k | pa+b with (a,k)=1 gives τ(A)²-many classes that
  depend only on k. Correct.
* Third face:
  * The largest coordinate satisfies w ≥ ((pk+1)/4)^{1/3}.
  * k has X^{o(1)} choices through k|s+t or k|4a²g+1.
  * w lies in one class mod k·f/(f,st), using (4st,k)=1 and the CRT.
  * The +1 is absorbed because X/(st) ≥ X^{.22} > f.
  * The divisor-expansion bound Σ(f,st)/(st) ≤ (1+2logX)²3^{ω(f)} is verified.

**§4.2, label m.** D=Gu² ≤ X^{.33328}, m ≥ X^{.838} and (m,4D)=1 (the gcd divides p).
* First face, p absent:
  * ag ≤ (k+1)/2, so |ga²−D| < m and hence ga²=D.
  * Valuations then give a|u and Gu|ga, so Gu|(k+1)/4.
  * The mark (G; u, (p+m)/(4Gu)) has j′=(k+1)/(4Gu). Its secondary at u is 4Gj′u−1 = k. So the branch implies "k is a
    II-secondary label", which §4.1 excludes. **Verified, and replayed numerically** (e.g. p=17, k=23, G=1, u=6, m=7: the
    arms (6,1) have secondary 23).
* First face, p present:
  * We get m|b−4Da and m|4a²g+1.
  * b ≥ m forces 0 < 4a²g+1 < m, which is impossible.
  * The equality b=4Da forces a=1 and D|(k+1)/4, and then Gu|(k+1)/4, so the same transposition applies.
  * Otherwise a > m/(4D), bg ≤ (k+1)D and m | b²g+4D² ≠ 0. That gives X^{.4949+o(1)} values of m per triple and
    X^{.83} in total.
* Second face:
  * With p absent, a+b < m.
  * With p present and equality, D | (m+1)/4, so D | x = k(m+1)/4 − D, so Gu|x. That is a completion of x by §2's last
    paragraph, which needs (4Gu,k)=1, true here.
  * Otherwise bg ≪ D and m | b²g−D. Nonzero values give X^{.334+o(1)} per triple. Zero gives Gu | bg | (m+1)/4, hence
    Gu|x again.
* Third face:
  * gaj ≤ (pm+1)/(2m).
  * (a,g) branch: m | 4ga²+1.
  * (a,j) branch: b | ka²−4Dja+j² (sympy-verified). The zero case gives an integer root r|k of T²−4DT+k, so
    D = (r²+k)/(4r). That is τ(k) classes of p mod k, which go to (11). Correct.
  * (g,j) branch: (12) and its discriminant `16gk(gj²+4D²−k)` are sympy-verified.
    * gj²=k gives g(b−a)² = 4Dm−1 (verified), with ≤ X^{.586} differences.
    * Zero discriminant forces A<0 and hence the double root.
    * Otherwise the norm equation z²−Aw²=Δ≠0 has X^{o(1)} solutions. The ideal count, the unit count (≤6, or O(logX)
      using ε ≥ golden ratio with two-sided polynomial bounds) and the fact that (z,w) determines (a,m) are all sound.
  * Exponent: the triple count X^{2·.16164+.010}=X^{.33328} times X^{2/3}·logX pairs gives X^{.999947+o(1)} <
    X^{1−.00002}. Correct, but the margin is 3·10⁻⁵ (see fix F4).

**§4.3, label W** (not the focus, but checked).
* (13) is sympy-verified.
* II primary is impossible because t′ ≤ (p+4)/3.
* II secondary: the identity would need D(l−1)=l²k, which is impossible since l−1 is even and coprime to l while k is odd.
* I primary: gj²s ≪ R, and the identity would need (lk−D)s=k. Since gcd(s,k)=gcd(2D,k)=1, s>0 and s≡3 (4), this is
  impossible. The note omits s>0 (fix F6).
* I secondary:
  * sW = p²+4gj² is verified symbolically.
  * The parity argument gives s≠R, and the o(1/R) error forces s>R with H ≍ R/(s−R).
  * The identity reduces to lk(k+1)=D(2k+1), which is impossible because (k,D)=1 and k≥3.
  * Total X^{.99}.

**Constants.**
* 1/(4√e)+.01 = .161633 < .16164, so BANK §8 is covered exactly for ε<.01, with a margin of 7·10⁻⁶.
* G ≤ p^ε ≤ X^{.010} for large X.
* BANK's e<u<k/2, G squarefree, G|x and ω(x) ≥ ω(F) ≫ log p/loglog p all match (9), once c is taken below BANK's constant.
* η=min(c/40,.00002) dominates every piece: X^{1−c+o(1)}, X^{1−c/20+o(1)}, X^{.83}, X^{.67}, X^{.92}, X^{.99995} and X^{.99}.

## 2. Replays (scratch via `mktemp -d`, uv, under 90 s, one process)
* sympy checks of (12), its discriminant, the third-face equation, the gj²=k identity, the (a,j) divisibility, (13) and
  the I-secondary identity sW=p²+4gj². All are exact zeros.
* Brute force over all 525 marks, of both types, for primes p≡1 (8) below 700 with (p+ct)/4 ≤ 10⁶. This confirms:
  * label integrality;
  * the secondaries 4gja−c;
  * labels ≡3 (4);
  * Σ1/d = 4/p;
  * that each label's face denominator (10) actually occurs.
* Transposition cases Gu|(k+1)/4 for p<20000 and k<60 produce valid marks with secondary label exactly k.

**Not checked:**
* §§1–3, including §2's moment bound;
* BANK §8 itself;
* priority against REMDESC §12;
* the asymptotic inequalities numerically, which is not feasible at reachable p (k ≤ X^{.16} is tiny).

## 3. Required fixes, all form-only
* **F1 (§4.2, first face).** Replace "In fact to see k as a secondary one must use G with these arms" with the direct
  statement: "this mark has j′=(k+1)/(4Gu) and secondary label 4Gj′u−1=k at arm u, so the branch makes k a mark label,
  excluded by §4.1." The current wording reads like an unproved converse. Also say "if p is absent (so m|a+b)" rather
  than "If m|a+b".
* **F2 (§4.2, "By size").** State the inequality used: ga² ≤ (k+1)²/4 and D ≤ X^{.334}, both below m ≫ X^{.838}.
* **F3 (§4.2, second face).** Say explicitly that "a paid root at k" and "again impossible" mean: Gu|x gives a completion
  of x by §2's last paragraph, so p is in §2's exceptional set. They are not absolute impossibilities. State the p-absent
  subcase (a+b<m) explicitly rather than by "as on the second face at k".
* **F4 (§4.2, third face).** Give the gj²=k branch total, X^{.33328+.586+o(1)}=X^{.92}. Flag that the X^{.99995} bound
  has only a 3·10⁻⁵ margin and depends on the exact exponents in (9). The note already says that rounding to .334 fails.
* **F5 (labels: §0 line for §4 and the theorem header).** Add Mertens/Stirling, through §2 and (11), to the "rel." list.
  The first face at k rests on §2.
* **F6 (§4.3, I primary).** Add "s>0 (a label)", which excludes s=−1≡3 (4).
* **F7 (§0, "nine pairs of positions").** Define this as 3 start labels × 3 faces (covering 6 mark roles over both
  types), and note that W is handled role by role. Optional: note that only p≡1 (4) is used, while (8) is BANK's class.

## 4. Debate points (no change required)
* The m- and W-exclusions use no richness. Richness enters only for k: without the f-sieve, Σ_k τ((k+1)/4)²/k ≍ log-power,
  so the k-label exclusion could fail on a positive proportion of p. This matches the note's remark that the hypotheses
  are essential, and the theorem is correctly confined to one step.
* The "Limit" paragraph is honest. Nothing transfers to a putative counterexample, and multi-step paths are open.

# Cross-lab hostile review (Opus), supplement R1b — z95 `notes/z95/HOROCYCLE.md` ee0f71d09..c1d8e6686

**Assigned range:** `ee0f71d09..c1d8e6686`, one commit, `c1d8e6686`. Read with `git show`/`git diff`. The diff covers:
* §§3–4 (new): (H6)–(H13), §4.1 (H12);
* the C1 paragraph in §1;
* the W1–W4 edits;
* the relabelled §0;
* screens moved to §5.

**Reviewer:** Claude Opus (the author lab is Astra/GPT). I followed the `campaign-z86/REVIEW.md` restrictions: no spawns,
no merges, and only this file is written. **Previous review:** `REVIEW_HOROCYCLE_OPUS.md` (ee0f71d09).

## Verdict

**ACCEPT as scoped (NULL; PROVED reductions). No mathematical error found; no required fixes. Four optional
precision edits (R1–R4).**

What is proved, as scoped:
* **(H6)** with its exponent margins.
* **The parametrization (H7)–(H8)** and **(H13)**.
* **(H9)** for **all** proper subpatterns 0≤r<2m.
* **The expansion (H10).**
* **The loop formula for tr(TT*)^m.**
* **(H12)** and the C1 paragraph.

On what (H11) amounts to: it is **equivalent**, up to O(p^(−b/2)), to a power saving for tr(AA*)^m at the same m. So §4
is a *reformulation* of (H3)/(H4) as a positive return count with no assumed sign cancellation. It is not a weakening of
them, and nothing is gained toward λ. The note says this correctly ("Conversely …"; "The saving itself is unproved").

## 1. Incorporation of the first review (W1–W4, C1)

* **W1–W4 are incorporated verbatim in substance.**
  * W1: the (H2) gloss is now "spread out … if any; none such are known; can be vacuous".
  * W2: the ε quantifier is fixed.
  * W3: the reference is now `GLUE` (1) unsigned.
  * W4: the §0 label now cites §§1, 13.3, 14, Legendre and Weil–Estermann.
* O1 (c′≥c−1) is not adopted. That is fine: c−2 is valid.
* **C1 paragraph ✔.** In counting ℓ², ‖Q1_Σ−1_Σ‖≤2√N. V_{−j}(−1/k)=−1/(k+j) exactly, so the discrepancy is supported
  on ≤4N points with values in [0,1].
  * Since w=1−β on Σ, ‖A1_Σ‖≥(1−β)‖P1_Σ‖−2√N.
  * The diagonal terms give ‖P1_Σ‖²≥|Σ|/(2N).
  * With N²=o(K₀), the ratio is ≥(1−o(1))(1−β)/√(2N). This version is cleaner than my original.
  * The ‖K−J‖ version is ✔ (J-ratio √(|Σ|/(p+1))=o(N^(−1/2))).
  * It needs l=1≤p/(HK₀), which is true throughout the central range.

## 2. (H6): pair estimate — verified line by line

**Shear orientation.**
* U_j: (x+j)k′+l″≡0 ⇔ xk′+(l″+jk′)≡0. So the test is (k′,l′−jk′)∈box with (k′,l′)∈Λ_x, a lower shear σΛ_x=Λ_{x+j}. ✔
* V_j: in b=x^(−1), y=V_jx ⇔ y^(−1)=b+j, and yk+l≡0 ⇔ y^(−1)l+k≡0. So with coordinates interchanged it is the same
  translation problem. ✔
* This agrees with `GLUE` §13.3 (lower shear for a↦a+j, upper for a⁻¹↦a⁻¹+j). The sign of j is immaterial (symmetric
  range).

**Basis and parametrization.**
* r=kθ=(−p l^(−1) mod k) is an integer, and (lr+p)/k is an integer because lr≡−p (mod k).
* det=k(lθ+p/k)−lkθ=p, and r(xk+l)≡0 places the vector in Λ_x. ✔
* So (k,l),(kθ,lθ+p/k) is a basis, and the shear of a(k,l)+n(·) is exactly (H7). ✔
* Lattice- vs integer-primitivity: a proper divisor d of an integer vector with k′<p is prime to p, so v/d∈Λ_x. ✔
* Each x carries at most one mark per box, and so does S_jx. So the pair count is exactly
  ∑_{first (k,l)}∑_{(a,n)=1,n≠0}1[(H7)∈box]. ✔

**Size bounds.**
* np=det((k,l),(k′,l′)) with l′=l″+jk′ gives |n|≤8p^(δ+2ε)+O(1). ✔
* t=k′/k≤2p^(δ/10+ε) after the deletion. ✔
* n=0 ⇒ a=1 ⇒ |jk|≤|J₀|. But |j|≥p^(δ/2) and k≥p^(.5−δ/10) give |jk|≥p^(.5+.4δ)>4p^(.5+ε), so this is impossible. ✔
* The deletion strip costs ≤2p^(1−δ/10+ε)/p in either test (by invariance under S_j). ✔ This is exactly where the C1
  l=1 segments live in the V case, so there is no conflict with C1.

**Discrepancy (Weil–Estermann).** For one period of l mod k: complete both interval indicators. The coefficients are
≪(1+|h|)^(−1), and the sum over l is the Kloosterman sum S(h,−ph′;k), bounded by τ(k)√(k·gcd(h,h′,k)). This bound also
covers the Ramanujan-sum frequencies. The divisor-weighted summation then gives ≪k^(1/2+o(1))(log k)².

| quantity | value | margin |
|---|---|---|
| periods per rectangle | ≤1+2p^(δ/10+ε) | — |
| discrepancy per rectangle | ≪p^(.25+δ/10+2ε+o(1)) | ≤p^(.26) at δ<1/100 ✔ |
| rectangles per (k,a,n) | p^(.08) | — |
| inner/outer area error | O(\|J₀\|p^(−.08)) | the boundary functions (C−np/k)/(n(l−jk))−a/n are monotone, pole-free since \|jk\|≫\|l\|, and of bounded variation after clipping ✔ |
| error per (k,a,n) | ≪p^(.34)+p^(.5+ε−.08) | ≤p^(.43) ✔ |
| number of (k,a,n) | p^(.5+ε)·p^(2δ+4ε) | — |
| normalized total | p^(−.07+2δ+5ε) | ≤p^(−.04) ✔ |

**Main term.**
* For fixed l and n>0, the t-cover {a: t∈(a,a+n)} consists of n consecutive integers, so it contains exactly φ(n)
  coprime ones. The t-density φ(|n|)/|n| is therefore **exact**; the note's "up to endpoints" is conservative.
* F is an overlap length of two sliding intervals, so Var F≤2|J₀|/|l−jk|≪p^(ε−.4δ).
* Partial summation on each half-line, with S(z)=z/ζ(2)+O(log(2+z)) and boundary term S(0)F(0)=0, gives an error
  ≪p^(ε−.4δ)log p≤p^(−δ/3) per first vector. ✔ (−.4δ+ε+o(1)<−δ/3 since ε<δ/100.)
* ∫F=|I||J₀|/p, independent of (k,l). ✔
* ∑_k(φ(k)/k)|J₀|/(p+1)=A₀/(pζ(2))+O(p^(−.5+ε)log p). ✔
* The dominant error is the deletion, p^(−δ/10+ε)≤p^(−δ/25). ✔
* **The anisotropy is handled at fixed δ.** K₀ ranges over [p^(.5−ε),p^(.5+ε)], H≤L², and all errors are uniform in
  these. ✔

**Corollary.** ‖P(W−β)‖₂²=(2N)^(−2)∑_{j,j′}Cov(W,W∘S_{j′−j}). Here V_jV_{j′}^(−1)=V_{j−j′}, and short differences are
an O(p^(−δ/2)) fraction. ✔

## 3. (H9), (H10), (H11) and the loop formula

**(H9), all 0≤r<2m.**
* Rotate to an omitted factor and write tr(Y(K−J))≤‖Y‖_{S¹}p^(−c).
* 0≤T≤K entrywise (W∈{0,1}), so every block is entrywise dominated by its unmarked analogue. Its singular values are 1,
  with the rest ≤p^(−cℓ), so HS²≤1+p^(1−2cℓ)≤2 for ℓ≥1/(2c).
* Hölder over two blocks gives ‖Y‖_{S¹}≤√2·√2=2 (the note's 4 is a safe bound). This needs 2m−1≥2⌈1/c⌉, i.e.
  m₀=⌈1/c⌉+1.
* With J in place, tr(YJ)=E[Y1]. T1=PW and T*1=QW, so each marked factor gives β+O(p^(−δ/50)) by (H6). Telescoping
  through contractions gives β^r+O(2mp^(−δ/50)).
* Result: β^r+O(mp^(−b)) with an absolute constant. ✔ The r=0 case is consistent: tr(KK*)^m=1+O(p^(1−2mc)).
* Note: C1 gives c≤δ/2, so m₀≥2/δ+1. That automatically clears the short-cycle obstruction (which needs 2mδ>1). It is
  worth saying explicitly (R3).

**(H10).**
* A=T−βK, A*=T*−βK*.
* The main terms of the proper subsets sum to β^(2m)((1−1)^(2m)−1)=−β^(2m). ✔
* The errors total ≤(1+β)^(2m)·O(mp^(−b)), which is O(p^(−b/2)) for fixed m and also for m=L^(o(1)). ✔

**(H11) and what it buys.**
* For fixed m it gives (H3) (§1 route). For m=L^(o(1)) it gives (H4) (§2 route).
* The note says "This suffices by §2" (R1).
* The converse and the unconditional reverse inequality (from positivity of tr(AA*)^m) are both ✔.
* So (H11)⇔(power saving of tr(AA*)^m at that m), up to p^(−b/2). The gain is purely structural: a positive count of
  explicit loops.

**Loop formula.** Write x_i=−l_i/k_i.
* Translation edges: x_{i+1}=x_i+j ⇔ k_il_{i+1}−l_ik_{i+1}+jk_ik_{i+1}≡0.
* Inverse edges: b=−k/l gives the same relation with k and l interchanged.
* The quotients are O(p^(δ+2ε)). ✔
* Q² and P² are the self-convolved laws. ✔
* The caution that (H6) cannot be applied independently around a fully marked loop (the phase is tied) is correct and
  important.

**A plausibility remark (not a proof).**
* Backtracking steps (j₁+j₂=0, probability 1/(2N)) replace a factor β by (2N)^(−1). That is a relative change
  ≍p^(−δ)H.
* The all-backtrack loops contribute (p+1)β(2N)^(−2m), which is ≪β^(2m)p^(−a) once 2mδ>1+a.
* So the obvious degenerate loops do not obstruct (H11) at m≥m₀. The issue is genuinely the tied-phase generic loops.

## 4. (H13): phase recursion ✔

* Complete (a,n) by (a′,n′) with an′−a′n=1. The sheared complementary vector w has first ratio t′/t, where
  t′=a′+n′(t−a)/n=(n′t−1)/n. So t′/t=n′/n−1/(nt).
* det(v,w)=p gives w₂/l₂=t′/t+p/(k₂l₂).
* In swapped coordinates, det((l₂,k₂),(w₂,w₁))=−p, so −w is the right completion. Every lattice vector with determinant
  p against (l₂,k₂) has first coordinate ≡l₂θ₂ (mod l₂).
* Hence θ₂≡−n′/n+1/(nt)−p/(k₂l₂), with n′≡a^(−1) (mod |n|). ✔
* The statement "modulus O(p^(δ+2ε)), no formal loop cancellation" is accurate.

## 5. (H12) and §4.1 ✔

* s²≤α·E[(P|u|²)(Q|v|²)], by Cauchy and Jensen (|Pu|²≤P|u|²).
* E[(Pf)(Qg)]=⟨f,PQg⟩≤1+p^(−c)‖f‖₂‖g‖₂ with ‖f‖₂≤‖u‖∞≤2p^(2mb) (E|u|⁴≤‖u‖∞²). This gives α(1+4p^(−c+4mb)).
* With b=c/(8m) this yields √α(1+O(p^(−c/2))). Otherwise s<p^(−c/(8m)). ✔ So c′=c/(8⌈1/c⌉).
* (H2) applies to any real |d|≤1. ✔
* Recentering costs ≤α. ✔
* **Strip removal.**
  * In the smaller-coordinate orientation K₀≤√p, the strip l<p^(.5−ε) has density ≤p^(−ε). So the norm cost is
    ≪p^(−ε/2)+p^(−c′). This is negligible against exp(−L^(1−η/2))=p^(−o(1)). ✔
  * For (H3) it only caps b, which is harmless.
* **(H6)–(H10) for subboxes.**
  * The proof uses only the side-length bounds ≤2p^(.5+ε), the area, and the n=0 exclusion.
  * J₀′=[p^(.5−ε),p/(HK₀)] is nonempty for K₀≤√p, H≤L².
  * In the V case the deletion becomes vacuous. ✔
* Persistence: with l≥p^(.5−ε) along V, and k≥p^(.5−ε) along U, the same vector survives ≤p^(2ε) steps. ✔
* Remark: for the §2 central count one may simply *define* the marker on the subbox. Then (H12) is needed only to
  compare it with the full W. It is not needed for the transfer itself.

## 6. Optional precision edits (none required)

* **R1.** "This suffices by §2" should be "by §1 (fixed m ⇒ (H3)) or §2 (m=L^(o(1)) ⇒ (H4))".
* **R2.** State the (H6) uniformity explicitly: K₀∈[p^(.5−ε),p^(.5+ε)], 2≤H≤L², β the box mean, and the same for
  subboxes as used in §4.1.
* **R3.** Make m₀(δ)=⌈1/c⌉+1 explicit. Note that c≤δ/2 (C1) forces m₀>1/(2δ), so §4 never contradicts the short-cycle
  self-attack.
* **R4.** Fix the notation clashes. b in (H9) and (H10) is not the b of (H3). a in (H11) is not the integer a of (H7)
  and (H13). The "t-density … up to endpoints" can say "exactly".

## 7. Replays (independent, each <90 s; `uv run --offline --no-project [--with numpy]`; `ulimit -v 6000000`)

1. **(H7) and (H13), exact rational arithmetic.**
   * p∈{1000003, 10000019, 998244353}, K₀=⌊√p⌋, H∈{2,3,7}.
   * Random first marks and random shifts |j|<3K₀, with the second mark found by brute force: **479 cases**.
   * (a,n) are integers, coprime, n≠0, and satisfy (H7) in every case.
   * θ₂ computed directly as (−p k₂^(−1) mod l₂)/l₂ matches (H13) mod 1 in every case. **0 failures.**
2. **(H6) numerics.** p=10000019, K₀=3162, H=3, so βH=0.60814 against 6/π²=0.60793.
   * U, relative excess of E W·W∘S_j over β²: ≤0.0022 in absolute value for j∈{37,…,10⁴}.
   * V, relative excess: −0.0059…+0.023.
   * V with the strip l<√p/8 removed: +0.23 at j=37, ≤0.0026 for j≥300.
   * The j=37 outlier has the size Var F≈|J₀|/|jl|≈0.2 predicted by the proof's own error term. At this p, j=37 lies
     below the regime |jk|≫|J₀| that the theorem requires.
   * So the numerics agree with the error structure of the proof. They are not an asymptotic test of the exponent.
3. **(H9), (H10) and the loop formula at p=2003, N=40, H=3.**
   * (H10) expansion identity: exact to 1e−18 for m=2,3.
   * All proper patterns: |tr−β^r|≤0.0083 (‖K−J‖=0.17 at this size).
   * Loop formula for m=1: 0.1112573730 against tr(TT*)=0.1112573730.
4. **(H12) sanity.**
   * Random supports of density α∈{.02,.05,.2} give ‖P diag(1_S) Q‖=.034,.067,.206, all ≤√α.
   * l-strips of density .022/.076 give .127/.152, also ≤√α.
   * Removing the l<2 strip lowers s_max(A) from .105 to .084, consistent with C1 and §4.1.

**Not checked:**
* Whether (H11) (equivalently (H3)/(H4)) holds.
* The precise published form of the Estermann bound (taken in its standard form).
* The asymptotic regime δ≪1 numerically, which no small-p test can reach.
* `GLUE` (1)–(2), and the §13.3 and §14 inputs, which were reviewed previously and are used as black boxes.

**Promotion:** none beyond a WAVES line (Triage NULL is correct). An optional FRONTIER §7 item 14 clause could say: "(H3)/(H4)
⇔ a positive fully-marked return count (H11); all proper subpatterns cancel (PROVED rel. Weil–Estermann)". STATUS:
none.

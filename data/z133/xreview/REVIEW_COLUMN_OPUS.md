# REVIEW — z133 COLUMN at `6b5a8d9c3` (independent hostile cross-lab Opus review)

Reviewed: `git show 6b5a8d9c3:notes/z133/COLUMN.md` (§§0–5, 136 lines). The diff `64dabdfcc..6b5a8d9c3` has **no COLUMN scripts or data**. The note is the whole artefact, and it claims no EVIDENCE. I read the following inputs:
* BEND at `ef7026559` (the pin COLUMN cites) and its post-review revision `70d8cff89`;
* the BEND Opus review A (`5d2824f86`);
* PRIMITIVE §1 (lemma and "Use") at `64dabdfcc`;
* CHARGE §3 at `64dabdfcc`;
* COSINE §4 (7) at `64dabdfcc`, for the divisor-moment template.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deductions. All fixes concern form, pins, onset honesty and two places where a one-line justification is missing.

**Triage: NULL (partial descent).** I agree; there is no STATUS delta. The proposed FRONTIER §7 line is acceptable with fix F5. **No CLAIMED proof of ES. No major flaw.**

## 1. Coverage

* **Checked line by line by hand:**
  * §1: all parameter claims (`z_i`, `H_i`, `U_i`, `Y_i`, `δ_i`, `A_i`) and the BEND interface.
  * §2 in full: necessity, the F₂ linear algebra, reciprocity parity, complement replacement, the large-prime shortcut, position identities, the gcd before and after square reduction, and the CHARGE §3 (2) exponents.
  * §3 in full: the bank existence (3), the overlap deletion, and the H*-th CRT moment (4).
  * §4 in full: the mark-supply t-tuple moment with weighted Bonferroni, the PRIMITIVE §1 interface, and the large-g uniformity via `d=min(g₁,c/g₁)`.
  * §5: the readiness induction, the divisor second moment and the Cauchy step.
* **Replayed independently.** All replays were single processes, `ulimit -v 10⁶`, `timeout 45`, in `mktemp -d` scratch (`/tmp/tmp.W9hA6WCNvU`). No scripts were committed.
  * **(R1) Necessity and the equivalence in (2), by brute force.**
    * Primes: `p∈{150649,150721,150889}`, in the hard classes mod 840.
    * Labels: every `F≤20`, `n=4F−1` (60 labels).
    * Enumerated **every** direct `k≡3 mod 4` with `nk>p`, every `u²|(nk−p)/4` and `G=(nk−p)/(4u²)` with `G|x`, giving **3092 Type II lifts** at these labels.
    * **G∤F occurred 0 times**, and the squarefree part of G was invalid 0 times.
    * Three predicates agreed on **all 60 labels** (22 true each):
      * (A) some II lift exists;
      * (B) some squarefree `g|F` has `−pg` square at every prime of n;
      * (C) the annihilator test (2) with `P=rad F` and no U cut-off.
    * Labels with repeated prime factors and even F (so `r=2` columns) are included.
  * **(R2) Position identities.**
    * Prime: the FAN prime `p=61160948997075243844593554620623245978519108195450881`.
    * Inputs: toy banks `D∈{3,5,7,15,21}`, `c=D³c₀`, `c₀≤5`, `j≤7`, `n≤4·10⁵`; every valid squarefree `g|F`, every `a|D` with `ga²|F`, and up to 2 roots y with `(a,y)=1`.
    * Asserted on **1502 rows**:
      * integrality and `k≡3 mod 4`, `0<k<p`;
      * `x=FV`, `nV=p+dy²`, `(V,y)=1`;
      * credit `Gd=F` and debt y exactly;
      * reduced gcd `D_CH=ad` and debt y;
      * `p=kn−4R`.
    * 593 rows also pass both CHARGE (2) inequalities in integer form. That is expected, since the lock needs `F,y` small against `p^{1/4}`.
    * No competitor enumeration was done. The lock is inherited, and BEND review A enumerated competitors on the same row shape.
  * **(R3) Asymptotic parameter regime** (float logarithms, `w=10^{45}…10^{3000}`). The results are given under F2.
* **Not checked:**
  * BEND §§2–4 internals, including the Hughes/WIDE/CORREL machinery at BEND's new multiplier range. I took them as inputs; BEND has two Opus reviews.
  * The PRIMITIVE §1 lemma proof, which I took as an input. I re-derived only the `T^{−200K}` penultimate form from its text.
  * The GRH inputs.
  * Onset, priority and formalization.
  * No toy can reach the asymptotic regime, so §§3–5 are checked by hand only.

## 2. Main deductions: hand checks

### BEND interface on actual endpoints ✓
* **Scales.** BEND gives `(A,H)→(AH,b)→(bs,c)` with `4Vb<H`, `V=exp(Z log Z)`, `X<b<2X`, `s≤T²=exp(2Z)`, `Y<c<2Y`, `Y=X/T=X e^{−Z}`. COLUMN has the same `Y₁`, `w`, `Z` and X. Here `X=p^.04` is the only X for which BEND §4 counts distinct c, and COLUMN uses exactly that.
* **Size of A.** BEND needs `A≤T^{.01}`. Bounding a prime of `D_i` by `2z_i²⁰`, I get `log A₁≤3·10⁴ z₁(20 log z₁+1)(1+o(1))≈1.3·10^{−4}Z`, which is below `.01Z`. Numerically, `log A₁/(.01Z)` is about `0.007–0.012` across the R3 range ✓.
* **Divisibility `A₁|c`.** This uses BEND's class freedom with `M=A₁≤T` and `(A₁,4bs−1)=1` ✓.
* **Uniformity of the loss constant.** BEND's `exp(−O(w²))` constant is absolute and uniform in `A≤T^{.01}`: A enters only `log R≤450000 Z log Z`. So the order "fix B, then the banks" is legitimate.
* **Credit convention.** BEND's post-review fix (`70d8cff89`) restricts third-level credit `bs` to the **displayed** unreduced minimizer. COLUMN already uses that convention (§1: "A step uses the credit of a displayed minimizer"), and its own fourth-level credit `F=cj` is likewise displayed, not universal ✓.

### §2 transfer ✓
* **Necessity.** From `nk=p+4Gu²` and `4Gd|p+k`, get `(n+1)p≡0 mod 4Gd`, so `Gd|F`. Then `−pG≡(2Gu)²` is a unit mod n ✓. R1 confirms `G|F` on 3092 lifts.
* **Linear algebra.** The columns are `((r/q))_q` for `r|P`. The target `((−p/q))_q` lies in their span iff every annihilating subset has positive target. Square classes reduce prime powers via Hensel (n is odd) ✓.
* **Parity.** For odd `r|F`, `n≡−1 mod 4r` gives `(r/n)=(−1/r)(−1)^{(r−1)/2}=1`. For `r=2`, F is even, so `n≡7 mod 8` ✓. Since `p≡1 mod 4`, `(−p/n)=−(p/n)=−(n/p)` ✓.
* **Complement replacement.** The symmetric difference of f with the odd-valuation set is exactly the squarefree part of `n/f`, which is at most `√n` ✓. Annihilators with `1<f≤U` are excluded by property 1 as soon as `D_i|P` ✓.
* **Large-prime shortcut.** A prime `q>n/U≥√n` has exponent 1, so every annihilator is 1 or `sqf(n)` ✓.
* **Position identities and lock.** `4G(p+4Gu²)≡4pga²+y²≡0`. Then `nx=F(p+dy²)` and `D_CH=ad·(y,aV)=ad` ✓ (R2). The lock has `R=Gu²≤F²y²≤p^{.16+o(1)}` uniformly in g, since `Gd²=F²/G`, and the left side is `≤p^{.56+o(1)}` ✓. `ga²|F` holds because `v_r(g)+2v_r(a)≤3≤v_r(c)` for `r|D_i` ✓.

### §3 high CRT moment and uniform deletions ✓
* **Bank existence (3).** For small f the probability per draw is `(1+O(z^{−10}log²(fz)))/2≤.51` while `log f≤10⁶z log z` ✓. For large f, periods mod `4D` give `#good residues≤2∏(r−1)/2`, hence `O(2^{−k})` per dyad, with `4D/F` negligible ✓. The `O(l)` dyads cost `exp(w−6931z)≪e^{−1000z}` ✓. The birthday repeat is `O(z²/z²⁰)` ✓.
* **Overlap deletion.**
  * Large primes cost at most `(l/3w)e^{−3w}J+l/(3w)`. Small-prime gcds above J yield a divisor in `[√J,J]` (greedy, since `e^{3w}<√J`).
  * Rankin with `σ=1/(3w)` gives `J^{−1/(6w)}·exp(O(log w))`. This is `o(δ)` because `z/(6w)−z/(100w)≫log w` ✓.
  * I checked that `e^{−2w}=o(δ)` needs `z_i/(100w)<2w`, true since `z₁≤10^{−34}w²` ✓.
* **H*-history double count (4).**
  * Forward count: at least `(δJ/4)^{H*}`.
  * Reverse count: each insertion contributes `(2J/d)(d/f)=2J/f`, where `d=(Q,f)≤(Q,n_j)≤J` is enforced by the deletion. With the class count `≤2X/lcm` and `lcm≤X^{1/3}`, the total is `≤3X(2Je^{−1000z})^{H*}`.
  * Ratio: `X(8e^{−1000z}/δ)^{H*}≤X e^{−900zH*}` ✓. This is a genuinely correct handling of non-coprime moduli; the telescoping is exact.

### §4 marks and spacing ✓
* **Distinct classes.** Since `r>J`, the t hit classes at r are distinct, so `2^{−N}=∏_r(1−½·1_{hit r})` ✓.
* **Model mean.** It is `∏(1−t/(2r))≤exp(−.05wt(1+o(1)))`, because `∑_{𝓡}1/r=.1 log L≈.1w` ✓. Markov then gives `2^{Kt}e^{−.05wt}=e^{−.036wt}` ✓.
* **Truncation.** Upper "Bonferroni" with weight ½ is valid: the Taylor remainder of `(1−x)^N` at even order is `≤0` for `x∈[0,1]`. The note does not say this (fix F3). The omitted-order mass `(.05wt)^m/m!` at `m≈100wt` is negligible. The note's `(.2wt)^m/m!` is loose but valid. Rounding is `exp(O(w³L^{.2}))=X^{o(1)}` ✓.
* **Tuple loss.** `(4/δ)^t=e^{o(wt)}`, since `z/(100w)≤10^{−36}w` ✓. Squares at r cost `JXe^{−L^{.1}}` ✓.
* **PRIMITIVE §1 interface.**
  * Penultimate bound: `O(Dλ^{−2}T^{−200K})=O(DT^{20}T^{−200K})≤e^{−100Kz}` needs `log D+20z≤100Kz` ✓, given `K=⌊.02w⌋≥10⁵ log z` eventually and `r_i≥e^{L^{.1}}≫e^{z(log z)³}` ✓.
  * The switch increments are independent of x, so an arbitrary translate from unlisted primes is harmless ✓.
  * Length: `Mn T^{−8}≤8Y_iT^{−6}<Y_i T^{−2}` ✓.
* **Large-g uniformity.** This is the crux, and it is sound.
  * The shifts depend on g only through `g mod r_i`. Write `g=g₁g₂`, `g₁|c`, `g₂|j`. Then `g₁ mod r` is d or `(4jd)^{−1}`, using `c≡(4j)^{−1} mod r` ✓.
  * CRT modulo `d∏r²`: unit digits are uniform and independent, with `(d,∏r)=1` forced ✓. The rounding is `(∏r)²` per record, giving `X^{1/2+o(1)}` in total ✓.
  * The main term is `X e^{−100Kz}·log X·e^{O(w log w)}·e^{O(z)}=X e^{−(2−o(1))wz}` ✓.
  * This avoids the fatal `2^{ω(F)}=exp(Θ(l/w))` union over g ✓.

### §5 readiness induction ✓
* **Block packing.**
  * Each large prime and each greedy small block contributes on average at least `1/4` to `log_X N≤27`, so there are at most about 109 blocks (≤120 ✓).
  * Then `τ(N)²≪∑_{d|N,d≤X^{1/2}}τ(d)^{240}` by submultiplicativity and AM–GM, and roots are `≤2^{ω(d)}` for d coprime to `2pga` ✓.
* **Induction margin.** `1.5B3^iw²−w²−O(z_i)−(C/2)log L≥B3^iw²` for large B ✓.
* **Readiness of successors.** A ready c's successful step with `g≤e^{w²}` and `A_{i+1}|y` lands in a non-removed y, which is ready by construction ✓. Success is not built into the definition ✓.

### Allowable g and obstructions ✓
* **Allowable g.** Any squarefree `g|F` gives the strict step, and `g≤e^{w²}` gives continuation. `P=D_i` gives `g≤D_i≤e^{2.2·10⁵ z log z}≤e^{w²}` ✓. The note does not over-claim continuation for large g.
* **Obstructions.**
  * F1: at an odd square p, `(n/p)=+1` identically, so the mandatory negative bit fails, consistent with the conditional label ✓.
  * F2–F4 are fine.

## 3. Debate: the sharpest claims, stress-tested

* **"(2) is necessary and sufficient for *any* Type II lift."**
  * R1 confirms it on the full lift set at toy scale, including non-minimizing lifts and lifts not crediting c.
  * Sufficiency at actual scale uses §4 for **listed** j only. The note states this ("At a last move … at this label") ✓.
* **Is anything gained over BEND §5?**
  * BEND §5's test (7) quantifies over **all** annihilators f of `m′`, with only `S′=(log Z)²` multipliers.
  * COLUMN removes all f up to `X^{Ω(1/(log w)³)}`, and the list runs through `exp(Ω(w²/(log w)³))`.
  * Generically (`ω(n)≈w≪10⁴z` columns) the test is just the total bit `(n/p)=−1`. So the remaining obstacle is honestly a **single conductor-p bit on a sparse set**, as "What remains" says.
  * I agree that neither a second moment (exceptional fraction `≈1/J₁≫e^{−O(w²)}`) nor a higher moment helps: the inner sum over c has length `p^{.04}≪√p`. Bilinear shifted-character bounds need `|S|J≥p^{1/2+ε}`, far beyond `p^{.04+o(1)}`. No hidden easy win.
* **Possible systematic obstruction to (2) on BEND arrivals?**
  * I found none. `n=4cj−1` is unconstrained mod p by the BEND congruences, which live mod the previous label `4bs−1`.
  * Nothing forces (2) either. NULL is right.
* **Ordering of constants.**
  * B (from BEND's absolute constant) comes first. Then `H_i, U_i` follow, and the `D_i` satisfying (3) up to `U_i` come last. `A₁` depends on `D_i`, but BEND is uniform in `A≤T^{.01}` ✓. No circularity.
* **"Distinct" claims.**
  * The ready debts at `i=1` are distinct by BEND §4 minus `X e^{−3Bw²}` removed ✓.
  * The levels are distinct by strict decrease ✓.

## 4. Required fixes (all minor; none affects the main deductions)

* **F1 (§0 Label/Review, pins).**
  * COLUMN cites BEND at `ef7026559`, which is **not an ancestor of `6b5a8d9c3`**: `notes/z133/BEND.md` is absent from that tree, so the BEND links do not resolve at this pin. State "link resolves on integration".
  * Record that BEND has two Opus ACCEPT-WITH-FIXES reviews (`5d2824f86`, `0684223cf`) and a post-review revision `70d8cff89`. COLUMN is compatible with that revision's displayed-minimizer restriction, and should say so.
  * The label should also inherit BEND's explicit caveat: Hughes-machinery adaptation at the **new** multiplier range `S=⌊e^{2Z}⌋`, not covered by PRIMITIVE's reviews.
* **F2 (§1 "Uniformly z_i≥w^1.8, H_i≤w^.3 … eventually").**
  * These are true asymptotically: `log z_R/log w→1.9` and `log H_R/log w→0.1`. However, they require roughly `log log w>23`, i.e. `w≳exp(10^{10})`.
  * R3 at `w=10^{3000}` gives `log z_R/log w=1.63` and `log H_R/log w≈0.38`. Both still fail there.
  * This onset is vastly beyond BEND's own (`√W>10²⁰log W`). Say so explicitly next to "eventually", or weaken 1.8 to any fixed exponent >1 where that suffices. The uses are `δ→0`, `H_i=w^{o(1)}`-type bounds and `wz≫w^{2+o(1)}`, so `z≥w^{1.5}` with `H_i≤w^{.6}` appears to work. Recheck if changed.
* **F3 (§4 Bonferroni).** Add one sentence: for the weighted product `∏(1−½·1_{hit})`, even-order truncation is an upper bound by the sign of the Taylor remainder of `(1−x)^N` at `x=½`, and the t classes at each `r>J` are disjoint.
* **F4 (§3 wording).**
  * Change ".51 per draw for large p" to "for large z": the error term is in z and f, not p.
  * In the overlap deletion, say that the number of primes `>e^{3w}` dividing Q is at most `log Q/(3w)`, which is the source of the `(log X)` factor.
* **F5 (Triage/FRONTIER line).**
  * Add "(conditional on that test at each step; a single negative bit `(n/p)=−1` generically)".
  * Add the scope "listed j only, at the BEND `X=p^.04` population", so the §7 line cannot be read as a third drop.
  * Add the pointer to BEND §5's (7) as the superseded test.

## 5. Labels, scope and falsifiers

* **Label.** "PROVED relative to BEND §§1–4 … PRIMITIVE §1, CHARGE §3, GRH prime-character, …" is correctly scoped once F1 is applied. Continuation is correctly CONDITIONAL on the per-step tests.
* **Scope.** Scope lines are accurate:
  * the selection precedes the sign test;
  * "almost every" is in the integer interval;
  * no third move is forced;
  * there is no payment and no ES.
* **Screens.** The screens F1–F4 are correct. The note does not claim distinctions at squares from the deletions, which is honest.
* **Triage.** NULL (partial descent) is correct. A strong number theorist reading only STATUS would miss nothing, so STATUS delta none ✓.

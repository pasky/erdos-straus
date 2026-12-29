# REVIEW_BIT_OPUSB — hostile cross-lab review of z129 BIT at `9407b4a34`

Reviewer: Claude Opus 5.5 (Pi side agent z129-rbitb). Author lab: Astra.
Object: `notes/z129/BIT.md` at `9407b4a34`. The diff `d7d5ef947..9407b4a34` touches only that note (77 lines), with no
scripts and no data.
Dependencies read: SIGN §§1–4 at `d7d5ef947`, CHARGE §3 (lock) and §4 at `8c30c331b`, and the later CHARGE diff to
HEAD (§3's proof is unchanged; only equality-case remarks were added). I also read the SIGN reviews A and B at `d7d5ef947`
and the z84 LIT_SCOUT §2 GRH label.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3. The theorem is correct as stated, relative to its
inputs. The §3 implication is correct and really is one-sided. The fixes concern:
* scope wording (which Ω is meant, the much weaker second-drop factor, and inherited representation caveats);
* quantifiers and labels;
* one substantive sharpening of §3: a first-moment route at density >1/2.

**No CLAIMED proof or disproof of ES. No major flaw. No service issue.** Triage: **NULL (partial forcing)**, agreed.
STATUS delta: none.

## 1. What the note claims, and what is new relative to SIGN

SIGN's arrival set (2) has density only `≍1/(φ(M)L)=L^{−O(1)}` in its CRT set (3). BIT raises this to `≫1/log L`
relative to the analogous set Ω, by two changes:
1. It uses **many** first-level primes t (a positive-density "old lock" among split q, via first and second moments).
   This removes the `1/φ(M)` loss.
2. It uses **≫J dyads** of q. Each dyad gives `|Ω|/L` pairs, and there are `J≍L/log L` dyads. This removes all but
   `1/log L` of the `1/L` prime-density loss.

The multiplier range grows to `S≍L/log L` (with `A=10S` letters' worth of B). In return the deletion for the sign rank
must be redone, and it costs `o(|Ω|/log L)`. This is a real, correctly executed improvement in the bookkeeping. It is not
a step that forces any bit.

## 2. Line-by-line hand check

**Parameters (§1).**
* `log P∈[20J log L, J(20 log L+log 2)]`, so `P=p^{.005+O(1/log L)}`. ✓
* `log B=3ψ(A)∼3A∼.0003J`. ✓
* `|Ω|=2^J(X/(PB)+O(1))∼X2^J/(PB)`, since `(P,B)=1` and `PB=p^{.005+o(1)}≪X`. ✓
* Split primes in `(L^20,2L^20]` under GRH: the error `√x log²(px)≈L^{12}` is far below the main term `L^{20}/log L`. ✓
* The exclusions of divisors of `1+64ps²` cost `≤S·L/(20 log L)` primes, which is negligible. ✓

**Old locks.**
* T has reciprocal mass `(1/8+o(1))log 2` before the C-condition: `t≡3 (8)` gives 1/4, the split condition gives 1/2,
  and the interval `(L^8,L^16]` gives `log 2`. ✓
* For `r>L` there are at most 16 such divisors of `t+1`, so the contribution is `O(1/L)` pointwise. The note's
  `O(log L/L)` is weaker but fine.
* For `r≤L`, the reciprocal mass of `t≡−1 (r)` is `≪1/(r−1)`. Siegel–Walfisz or Brun–Titchmarsh already suffice; GRH is
  not needed here.
* `∑1/(r−1)²<∞`, then Markov. ✓ Replay P4: the weighted mean over `t∈(10³,10⁶)` is 0.376.
* `t≡3 (8)` makes `(t+1)/4` odd, so every r is odd. This replaces SIGN's "H odd at 2". ✓
* `t x₀=p(t+1)/4+H²` gives `(H,x₀)|(t+1)/4`. So excluding `m≡−1 (r)`, i.e. `r|H`, is **exactly** the needed condition.
  Replay P1: 20,211 admissible H gave 0 gcd failures. All 7,604 H in the excluded classes had gcd>1, which confirms the
  exclusion is necessary.
* Since `t,r<L^20`, `m=Pq` is automatically a unit mod `t` and mod `r`. ✓
* One orientation with `m≢0 (t)` always exists: the two roots `m+1≡±w` cannot both be ≡1. ✓
* Local fraction `½·(t−1)^{-1}∏(1−1/(r−1))≫1/t`. This uses `1−1/(r−1)≥½` for r≥3 and the bound C. ✓
* Pairs give `O(1/(tt′))` by keeping only the two orientations, so `E N≫1`, `E N²=O(1)`, and Cauchy applies. ✓
* GRH in classes of moduli `≤L^{O(1)}` at `Q=p^{.045}` has relative error `Q^{−1/2+o(1)}=p^{−.0225}`. The twist
  `(−p/·)` is ramified at p, so it stays nonprincipal after multiplying by any character of modulus coprime to p. ✓

**Root interval.**
* The relative error for q mod P is `P·Q^{−1/2+o(1)}=p^{−.0175}`. ✓
* The CRT factorisation into `∏|cos|` over `l|P` holds, and dropping the q factor is legitimate. ✓
* `E|cos|≤(½−1/(2(l−1)))^{1/2}<1/√2`, by Ramanujan sums for `l∤2j`. ✓
* At most `.02J/(20 log L)=o(J)` primes `l|j`. ✓
* The mean is `≤(1+p^{−.0175})e^{−.3466J(1−o(1))}≤e^{−.3J}`. Markov plus the union bound leave a fraction
  `e^{−.18J}=o(1)`. Erdős–Turán gives discrepancy `≪e^{−.02J}`. ✓
* The interval length is `≥e^{−.0013J}/32`, which dominates the discrepancy. ✓
* Pairs per dyad: `≫(Q/L)·2^J X/(BPQ)=|Ω|/L`, and there are `.001J/log 2` dyads. ✓
* Each b has `≤23` possible q, since `q≥p^{.045−o(1)}` divides `4p+b²≤5p`. ✓
* `b=Bz∈Ω` and `m|4p+b²`. ✓

**Deletion and rank.**
* Failure of the span gives a squarefree `h|n`, `h∉{1, sqf(n)}`, with `(l/h)=1` for all `l≤A`. Then `f=min(h,n/h)` is a
  nonsquare with `f≤√n≤√(8XS)`. ✓
* All `l≤A` are units mod n, and `n≡−1 (32)`. ✓
* Small f: `a↦(a/f)` is a nonprincipal character mod f, so reciprocity is not even needed. GRH gives
  `≪√A log²(fA)≈L^{.64}=o(A)`. ✓
* Large f: the `r=⌊L^.04⌋` letters have product `≤A^r=e^{o(L^.07)}`, and the dyads have `F≥e^{L^.07}≫E`. ✓
* `(f,P)=1` follows from the `1+64ps²` exclusion. `(f,Bs)=1` holds, and `PBf≤p^{.03+o(1)}<X`. ✓
* The total deleted is `≪|Ω|SL2^{−r}=o(|Ω|/log L)`. It is charged against all of Ω, which is cleaner than SIGN's charge
  per q. ✓
* **Rank remark.** π(A) is about `A/log A`, which can be below `ω(n)≤.05L/log A`. In that case the full rank fails
  pointwise. This is consistent, because such n are among the deleted b; the argument never assumes ω(n) is small. ✓

**Payment (SIGN §4 at BIT parameters).**
* `ga²|lcm(1..A)³`, since each exponent is `≤1+2v_l(a)≤3v_l(lcm)`. ✓
* At k₁: `x₁=H(p+Hb²)/m`, `(b,I)=1`, `D=H`, `k₁≡3 (4)`. Replay P2: 94/94 cases correct at `p∼10^24`. My first run at
  `p≤10^12` failed only `0<k₁<p`, because p was too small for the toy, not because of the algebra.
* Lock inequalities (2) of CHARGE §3:
  * at k₀, `(x/k)²R²W⁴≈L^{32}H^8=p^{.4+o(1)}`;
  * at k₁ and at the new recipient, `≤p^{.7+o(1)}`, with `k≥p^{.95−o(1)}`. ✓
* `c≤n/(A+1)<4bS/(A+1)<.4b`, so the drop is strict. ✓
* For 3⇒1, the reciprocity `(G/n)=1` and `(−p/n)=−χ(n)`. ✓
* Replay P3: A=5, `B=60³`, `p∼10^24`, 400 random `(b,s)`.
  * 206 had `χ(n)=−1`. The letters spanned in 190 of them, and all 190 constructions (4) passed: integrality,
    `k≡3 (4)`, `0<k<p`, `x=bV`, debt `c/(c,V)`, credit `b(c,V)`, `(c,V)|s`, `(a,c)=1`, and the canonical-form gcd.
  * In the 194 cases with `χ(n)=+1`, no G (up to 200 divisors of `(n+1)/4`) gave any Type II label n.

**§3 implication.** The completed square is `∑_{b∈Ω}(∑_sχ)²=|Ω|S+off-diagonal`. Every term is ≥0, and the surviving
arrivals contribute `S²` each, so the total is `≫|Ω|S²/log L`. Since `S/log L→∞`, the diagonal is negligible. ✓
The bias of the selected b is controlled only through positivity on a superset. This is the correct "one-sided" use, and
it explains why no q, t or root selection appears in the test. For a subset of multipliers, the condition `|M|/log L→∞`
suffices; `≫(log L)²` is more than needed.

**Screens.**
* F1: at a square, no split t≡3 (4) exists, and `χ≡+1`. The §3 estimate is then **false** (the sum equals
  `|Ω|S(S−1)`), as it must be. ✓
* F2–F4 are fine.

## 3. Debate and challenges

1. **What the density buys, and the real threshold (substantive; fix R7).** Under the campaign's Dirichlet GRH, the
   single-shift sums are already small:
   * Each class of Ω gives an AP `n≡4sc−1 (4sPB)` of integers `n≤8sX`.
   * The class is coprime to `4sPB`: mod P this is exactly the `1+64ps²` exclusion.
   * Expanding the AP in characters ψ mod `4sPB` gives initial segments of `χψ`, which is nonprincipal and ramified at p.
     GRH⇒Lindelöf gives `≪x^{1/2}p^ε`.
   * Hence `∑_{b∈Ω}χ(4bs−1)≪2^J p^{.025+ε}=o(|Ω|)` for each fixed s. This is my Assessment; the author should recheck it.

   Consequently, an arrival density **δ>1/2** in Ω (or in any GRH-tractable union of long progressions) would force a
   favorable bit already at s=1, with **no** correlation hypothesis. At `δ≍1/log₂p` the first moment is useless, which is
   why BIT needs the pair correlation. The note should state this dichotomy. It locates the open problem exactly: either
   raise δ past ½, or control a two-shift Legendre correlation in intervals of length `p^{.045}`, below the Burgess range.
2. **Is 1/log₂p intrinsic? (Assessment.)** An arrival is a b with a prime `q|4p+b²` in a window of multiplicative width
   `e^{O(J)}` at height `p^{.045}`. Heuristically this has probability about `.001J/(.045L)≍1/log L`. The width is capped
   by the CRT discrepancy `e^{−Θ(J)}`, and `J≪L/log L` because `P≪X`. So this sampling cannot reach δ>½.
   * Reaching it would need equidistribution of `b/m` for `b²≡−4p (m)`, `m≈p^{.05}`, at power scale.
   * Equivalently, it would need Heegner points of discriminant `−16p` at cusp height about `p^{.45}`, far beyond known
     shrinking-target results.
   * The reverse order (fix b with a good bit, then find a q) is the divisor-in-range event that SIGN review B already
     noted.
3. **Shift sums are not initial segments.** Within one class mod PB, `χ(4bs−1)` is a *shifted* short sum of length
   `p^{.045}`, which is hopeless pointwise. It becomes GRH-tractable only after the AP-character expansion over the whole
   modulus `4sPB`, as in item 1. SIGN review B's "initial-segment" remark is right only in that sense. The pair product
   `(4bs−1)(4bu−1)` has no such multiplicative decomposition. The note's "GRH … do not give this" is correct.
4. **The quantifier is pointwise in p.** The §3 estimate must hold at **each** large hard p. Averaging over p (large
   sieve) would give only almost-all-p second drops, which is a different and much weaker scope.
5. **The second drop is weak, and there is no third move.** BIT trades gain for multipliers. The debt bound
   `4bs/(A+1)` gives a factor only `>2.5` at `s=S`, whereas SIGN's factor is `≫L^.25`. In addition, SIGN review B §5.3
   applies verbatim: the new debt `c/(c,V)` carries no B-divisibility, hence no letters. So even a favorable bit does not
   iterate. The §0 Scope "no iteration" covers this, but the weak factor is not stated.
6. **Value.** This is a clean reduction of the second whole-debt transfer to an explicit one-sided correlation with a
   `log₂p` saving, at density ≍ the natural ceiling of this method. NULL is correct. A FRONTIER §7 clause is optional (§5).

## 4. Required fixes (by location)

* **R1 (§0 Result).** "the entire set in SIGN (3)" should say "the analogue Ω (§1) of SIGN (3) at BIT's parameters". The
  P, A and B differ from SIGN's, so the set is not SIGN's set.
* **R2 (§0 Result, §1 Theorem).** State the gain: the new debt is `≤4bs/(A+1)`, a factor `≥(A+1)/(4s)`, so only `>2.5`
  at `s=S`, against SIGN's `≫L^.25`.
* **R3 (§1 Theorem, "credit a multiple of b").** Inherit SIGN review A fix 4. The statement holds in the nonsquarefree
  representation `G=ga²`; in canonical form `(g,au)` the credit is `b(c,V)/a`. The debt is the same either way.
* **R4 (§0 Label, Review).**
  * Cite SIGN reviews A and B (ACCEPT-WITH-FIXES at `d7d5ef947`), and CHARGE as reviewed and integrated at `885ec88aa`
    (§3's proof is unchanged).
  * Add this review.
  * Add the elementary inputs: Dirichlet approximation, Hensel lifting, Cauchy–Schwarz/second moment, Markov and partial
    summation. GRH is not needed for `t≡−1 (r)`.
* **R5 (§1 quantifiers).**
  * Say "for every sufficiently large hard prime p and **every** admissible P; implied constants absolute". The proof is
    uniform in P.
  * Say "numerically vacuous". `S≥1` needs `J≥10^5`, i.e. `p≳exp(9×10^9)`. `S≥(log L)²` needs roughly
    `p≳exp(5×10^{12})`.
* **R6 (§3).**
  * Retitle "Exact remaining sign test" as "A sufficient remaining sign test". It is not necessary.
  * Change "any subset" to "any fixed set of multipliers, independent of b, of size M with `M/log L→∞`".
  * Add that the estimate is needed pointwise at each large p (item 4).
* **R7 (§3, recommended).** Add the first-moment dichotomy of item 1, marked as needing a check:
  * single-shift sums are `o(|Ω|)` relative to Dirichlet GRH, so density >½ would suffice;
  * the `1/log₂p` density is the natural ceiling of this sampling (Assessment, item 2).

## 5. Triage and propagation

* NULL (partial forcing): a WAVES line only. No STATUS change.
* Optional FRONTIER §7 clause under the SWAP/SIGN item: "Second whole-debt drop ⇐ the one-sided two-shift Legendre
  correlation `o(1/log₂p)` over Ω (BIT §3). Single-shift GRH sums would suffice at arrival density >½; this sampling gives
  `≍1/log₂p`."

## 6. Coverage pin and what was not checked

* **Checked by hand:** BIT §§0–3 in full. SIGN §§1–4 at `d7d5ef947` were re-derived at BIT's parameters (they were already
  covered by reviews A and B). CHARGE §3's inequalities (2) at k₀, at k₁ and at the new recipient. The screens.
* **Replayed:** one Python process at a time, under `ulimit -v 2000000`, each run under 90 s, uv + sympy 1.14, in scratch
  `/tmp/bitrev.b3I1BM` (not committed).
  * **P1:** the k₀ gcd lock with BIT's t conditions.
  * **P2:** the k₁ algebra.
  * **P3:** construction (4) and 3⇒1 at a toy A=5.
  * **P4:** the weighted mean of the C-sum.
  * **P5:** toy Ω (B=216, two P-primes, `p∼10^12`, S=8). The pair means were −0.004, −0.019, +0.011 and −0.047, with
    `|Ω|≈60–100`. This is EVIDENCE of no gross bias only, and is meaningless asymptotically.
* **Not checked:**
  * The status of the Lean-checked Dirichlet GRH input, which I took as labelled. All characters used are Dirichlet
    characters of modulus `≤p^{1+o(1)}`.
  * CHARGE §§1, 2 and 4–5, and SWAP, DEFECT and REVERSE beyond what is re-proved here.
  * The GRH⇒Lindelöf single-shift claim of §3 item 1, beyond a sketch.
  * Explicit thresholds beyond the onset estimates in R5.
  * Priority and novelty.
  * Lean: not attempted.

# Hostile cross-lab review — z133 MOMENT (`c35893769:notes/z133/MOMENT.md`)

Reviewer: Claude Opus (side agent z133-rmoment), independent of the Astra author. Base: `64dabdfcc..c35893769`. The diff
adds only `notes/z133/MOMENT.md`, with no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern framing, labels and pointers. I found no mathematical error in §§1–5 at
the level checked. **No proof of ES is CLAIMED**, and none is implied. Triage NULL (conditional analytic reduction) is
correct. STATUS delta: none.

## 1. What the note really does (my reconstruction)

At one step, with key g, the forward step provides M = X/(DE)·exp(−wI−B−O(σ)) selected records. MOMENT splits every
giant-prime pair (c,q) by its total tag count K(c,q) (all records (1), not only the selected ones):

1. **Sparse pairs (K ≤ R\_\*) with high extra count, N ≥ m−wδ/2.** Jensen gives I(u) ≥ I₀+.30δ. The actual CRT
   profile count, times R\_\* labels per pair, is (X/E)·exp(−wI₀−.30wδ+o(wδ)), which is o(M). This step is
   **unconditional**.
2. **Sparse pairs with low N.** These are o(M) by (S−). This is the only use of (S).
3. **Crowded pairs (K > R\_\*).** The new §3 is an actual-integer version of the AP inverse bound, which gives
   K ≤ exp(O(w^.9))·max(1, e^{wΔ(u)}/φ(D)). So crowded pairs have wΔ(u) ≥ log D. This is (2), and it is
   **unconditional** relative to the matrix argument. Then Hölder with (C) uses the penalty exp(−nwZ(u)) with
   Z = max(Δ, log D/w). Here (C) follows from QUADRATIC (B), because Δ is monotone and the matrix bound times
   exp(−nwZ(y)) gives D^{−n}e^{O(w)}. The result is at least (X_i/E)·exp(−wΔ(u)−3T\_\*) distinct reached c.
4. **Reset.** The actual CRT upper count on u then forces w(I−Δ) ≤ 4T\_\*. The maximizing-prefix decomposition and
   Cauchy give I(u) ≤ I₀+O(δ), with an absolute constant.

This structure is sound and neat. The diagonal reserve w(I′−I) ≥ log D (QUADRATIC (4), REFRESH (12)) and the coordinatewise
"regular/good" deletion (QUADRATIC (A), REFRESH (A′)) are no longer needed. The only place where the old bank price D is
not recovered unconditionally is the sparse low-N fibre, and that is precisely what (S−) tests.

## 2. Line-by-line checks (all PASS unless stated)

* **§1 interface.** The lift and integrality (`4g·num ≡ 0 mod n₀`), x=AV, (V,c)=1 and the CHARGE §3 ranges agree with
  SMOOTH §7. The bounds Gu₀² ≤ p^{.2+o(1)} and x/k ≤ p^{.05+o(1)} are correct. N(c)=∑hw(u_l−a) is correct because every
  P has exactly J medium primes, so N is label-independent. The claim "q=p^{.05+o(1)}" is really p^{.05−o(1)}, as in
  SMOOTH §7. This is cosmetic, and the O(1) q per c is correct.
* **Δ properties.**
  * H_a(z)−1 = 𝒟(z)−𝒟(a)−𝒟(z−a) holds (replayed).
  * H_a′(z) = log(z/(z−a)) > 0, so Δ is monotone (replayed).
  * Δ ≤ I, because 𝒟 ≥ 0 and the empty prefix gives Δ ≥ 0.
  * Δ ≤ 100 log 2, via H_a(z) ≤ z log 2 = z·h(a/z) (replayed).
* **Parameter list, both schedules.**
  * SMOOTH: T\_\* = w^{α_i}, wδ = w^{(1+α_i)/2} ≥ w^.9925 and log D₁ ≈ 2w^.991/log w, so log D = o(wδ). Also
    σ = w^{(α_{i−1}+α_i)/2}.
  * REFRESH at `d1473cfc5`: T_i = w^.98τ^{2(i−1)}, σ_i = T_i/τ, and wδ/T = w^{.01}τ^{−(i−1)} ≥ w^{.01−o(1)}, because
    τ^r = w^{O(log τ/τ)}. Also log D ≪ w^.9898 log w = o(w^.99), and log(X/X_i) = (i−1)w^.98 = o(T_i) uniformly
    (k ≪ τ^{2k}).
  * All the "uniform" comparisons in §1 hold, including C₀δ_{i−1} = C₀δ_i/τ = o(δ_i) for the absolute C₀ that §5
    supplies.
* **(S)⇒(S−).** By Markov, the exponent is m(e^{−λ}−1+λ) − λwδ/2 ≤ wδ²/32 − wδ²/8 = −(3/32)T\_\*. The replay gives a
  worst-case ratio of −0.09375 over m∈[0,w], so κ = 1/16 is valid. The "more generally exp(−Ω(A\_\*)), σ = o(A\_\*)"
  clause is correct, because M carries only exp(−O(σ)). The blacklist reading is an exact identity:
  Pr(no extra hit blacklisted) = e^{−λN}. The independent model satisfies (S) with ∏(1−θ(1−e^{−λ})) ≤
  exp(−(1−e^{−λ})∑θ) (replayed), with block-mass errors O(w^.4)·λ = o(T\_\*).
* **§3 (2): crowded ⇒ wΔ ≥ log D.**
  * *Tail.* The probability of more than 100w hits is ≤ (2w)^{100w}/(100w)!, which is far below L^{−100}.
  * *Second moment of #P.* Unions always have at most 2(J+K₀) = O(w) primes, so no truncation is needed. There are
    p^{o(1)} unions, and ∏(1+3θ) ≤ L^{6+o(1)}. Cauchy deletion of an L^{−100} c-exception costs ≲ X·L^{−46}.
  * *W_D transfer.* I checked the key inequality
    ∑_c 1_u(c) W_D(c)^n ≤ ∑_{ℒ of profile u} T(ℒ)·#{c : ℒ ⊆ hits(c)}, with ℒ the exact hit list. The only arithmetic
    input is #{c∈V_i, E|c : U|F_g(c)} = (X_i/E)Λ(U)+O(2^{|U|}) with Λ(U) ≤ ∏2/l. There are
    #ℒ·#matrices ≤ p^{o(1)}·exp(O(w^{1.1})) = p^{o(1)} terms, so the rounding is power-small. SMOOTH §3's model
    argument drops no-other-hit after fixing the list, so the transfer is legitimate. *Not checked:* the internals of the
    SMOOTH §3 / MESH §4 matrix and pivot count, which are taken as reviewed (SMOOTH reviews A,B,E).
  * *Multipliers.* ω(s) ≤ w^.7 and n₀+1 having at most w² prime factors ≤ L give exp(O(w^.7 log w)) values of s. The
    exceptional n₀ count is O_A(XL^{−A}). The per-n₀ record cost L·2^{J+K₀+1} = L^{O(1)} is absorbed.
  * *Remaining factors.* The band parts contribute exp(O(w^.3 log w)), there are O(1) dyads, and there is one unit class
    mod D from Pq ≡ −1 (mod D). The half-exceptional pair discard is correct. D/φ(D) = O(1).
  * *Conclusion.* If wΔ < log D, then K ≤ exp(O(w^.9)) < exp(w^.97) ≤ R\_\*. So crowded pairs in fact have
    wΔ ≥ log D + (1−o(1))w^.97.
* **§4 (B)⇒(C).**
  * Z(u) ≥ Z(y) by monotonicity, with a ≤ y ≤ u.
  * Matrix bound times penalty: the "1" term gives exp(O(w))·e^{−nwZ} ≤ e^{O(w)}D^{−n}. The second term gives
    e^{nwh}(D/φ(D))^n D^{−n}e^{nw(Δ−Z)} ≤ e^{O(w)}D^{−n}.
  * The rest is QUADRATIC (6) verbatim, with error O(nw^.96) = o(nT\_\*).
  * Replacing the regular-only sum by all retained pairs is only an enlargement of the positive side.
* **§5 bookkeeping.**
  * The selected records at sparse pairs are ≤ all records there.
  * The Jensen constant is log2/2 − I₀η/δ − O(δ) → .3466. The replay gives ≥ .30 once δ ≲ 10⁻², and asymptotically
    η/δ = w^{−.0125} or better.
  * Sparse high-N cost/M = D·exp(−.30wδ + C₀wδ_{i−1} + B + O(σ) + log R\_\* + O(w^.6)), which is o(1).
  * In the Hölder step the logarithms match the displayed bound exactly (symbolic replay). The D^n cancels, and
    K^n ≤ 2^n(K)_n because K > R\_\* ≥ 2n.
  * Reset: w(I−Δ) ≤ 3T\_\* + log(X/X_i) + O(w^.6) ≤ 4T\_\*. On the maximizing prefix, ∑h𝒟(y) ≤ 4δ², so
    ∑h√𝒟(y) ≤ 2δ. The inequality 𝒟(a+y) ≤ I₀ + C(|a−1|+√𝒟(y)+𝒟(y)) holds with C ≈ 1.0 on a∈[1,1.1], y∈[0,10⁶]
    (replayed). The suffix contributes ≤ 4δ² to I. So I(u) ≤ I₀ + O(δ) with an absolute constant, as claimed.
  * The count also re-establishes SMOOTH (2) / REFRESH (8) with C₁ = 3. Then (C₁+2)T_{i−1} = o(σ_i) holds in both
    schedules, so the next forward step is unaffected.

## 3. Challenges and required fixes

**F1 (§0 Label/Result: the precise hypothesis; required).** The deduction uses only **(S−)**, or its
exp(−Ω(A\_\*)) form, not (S). (C) is only an intermediate test, implied by QUADRATIC/REFRESH **(B)**. The Label should read
"CONDITIONAL on (S−) (implied by (S)) and (C) (implied by (B))", so that a reader does not take the stronger Laplace
statement at precision e^{o(T\_\*)} for the actual hypothesis.

**F2 (§0: implication map; required).** "(MT) can be replaced by two positive tests" is true but is the least informative
comparison. (MT) implies (S−) by its Hölder clause, because w^.97 = o(T\_\*). But (MT) has only j₀ ≤ 2 labels and does
**not** evidently imply (C), so the new pair is an *alternative* to (MT), not a weakening. The informative comparison is
with QUADRATIC/REFRESH. I checked the following implications by sketch:

* QUADRATIC **(A)** ⇒ general (S−) via QUADRATIC (5). Low N is non-regular, and k log w ≫ σ.
* REFRESH **(A′)** ⇒ general (S−) via REFRESH (6). Low N forces G\_\* ≥ T/8, and k\_\* log τ ≫ σ_i.
* (Q) ⇒ (S) via SMOOTH (13) summed over profiles, with loss e^{O(w^.6)} = e^{o(T\_\*)}.

So MOMENT **strictly weakens the hypothesis set as an implication**: (A)/(A′) is replaced by the lower-tail-only (S−),
and (B) is kept. State this, and also that it is not shown to be strictly weaker in any provable sense, since both are
open.

**F3 (new Assessment paragraph on (S); required).** The note does not say whether (S) is any easier. Expanding e^{−λN}, or
any upper-bound sieve for the blacklist reading, tests the divisibility of F_g(c) by extra medium primes U off P at the
actual giant-prime roots. These moduli are M ≥ PU with MQ/X ≫ S, so this is the same scale barrier as SMOOTH §8 (at most
one c per class mod Mq). The sieve level needed is a power of exp(L/e^{w^.98}) = p^{o(1)}, which is far beyond anything
known for roots of c²+4pg at q ≈ p^{.05}. The phrase "no … single extra c-prime estimate is needed" is true of the
*hypothesis shape* but not of any known proof route; say so. Also add the falsifier for (S−): selected records
concentrating on c whose cofactor F_g(c)/(Pq) = 4gV−c² has about wδ/2 fewer medium primes than Poisson(m). I see no
structural reason for this, but the note should name it.

**F4 (pointers; required).** `[REFRESH](REFRESH.md)` does not exist at `c35893769`, nor on current main
(`621a555ef`). It exists only on `side-agent/z133-refresh`, which has since moved to `463c06889` with new §§5–8; MOMENT's
references to §§1–4 still match. REFRESH at the pin carries "Review: none". The growing-length branch therefore rests on
an **unreviewed** note. Say this in the Label, and make the link resolve or mark it as pinned to that branch.

**F5 (§5 clarity; minor).** Define the Hölder support 𝒮 as the crowded pairs of the pigeonholed profile u that carry
**at least one selected record**. Then ∑_𝒮 K ≥ selected count, and the distinct c obtained are *reached*. This is
implicit, as in QUADRATIC §6, but it is the point where "all records" and "selected records" meet.

**F6 (§3 clarity; minor).** Write the list-sum inequality from §2 explicitly. Say that the moment sums over exact hit
lists ℒ of profile u, with T(ℒ) the n-tuple count, rather than over union columns. That is the form in which "dropping
no-other-hit" is an honest upper bound on actual integers.

**F7 (cosmetic).**
* "q=p^{.05+o(1)}" should be p^{.05−o(1)}.
* §2 "κ=1/16" is in fact 3/32−o(1). Fine as stated.
* §0 "Review: none" should list this file after integration.

## 4. Coverage pin

* **Read in full:**
  * MOMENT §§0–5;
  * SMOOTH `64dabdfcc` §§1–3 and 5–8, with §4 at interface level;
  * QUADRATIC §§0–6;
  * REFRESH `d1473cfc5` §§0–4.
* **Not checked:**
  * the MESH §§3–5 internals;
  * the internals of SMOOTH's §3 matrix/pivot/Smith-form count (assumed as reviewed);
  * the SMOOTH §4 forward supply and spacing;
  * INTERSECT (9), SIDESTEP (4), the GRH/Hughes inputs and the CHARGE lock beyond the ranges;
  * REFRESH after `d1473cfc5`;
  * literature and priority;
  * whether (S) or (B) holds (both open).
* **Replays** (one uv process, `ulimit -v` 1 GB, under 45 s, scratch `/tmp/momrev.*`):
  * the H_a identity, monotonicity and entropy bound at 2·10⁵ random points;
  * the κ exponent;
  * the Jensen constant at δ = 10⁻¹…10⁻⁴;
  * the constant in 𝒟(a+y) ≤ I₀ + C(…);
  * the Hölder exponent algebra;
  * the Bernoulli Laplace bound.
* **Toy checks:** no toy or actual-root computation was run. The asymptotic regime (w ≳ 10⁸⁰ for η = o(δ) margins) makes
  them uninformative.

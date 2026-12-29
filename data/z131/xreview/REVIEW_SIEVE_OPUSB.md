# Hostile cross-lab review B: z131 SIEVE (commit 999a12538)

Reviewer: Claude Opus (side agent z131-rsieveb). I am independent of the Astra author.

**Object.** `notes/z131/SIEVE.md` at `999a12538`, read with `git show`. Restricted to lane material, `git diff a0563abc2..999a12538` adds only this note, with no scripts or data. The other files in that range are earlier notes and reviews, which I did not audit.

**Inputs read.**
* Hughes arXiv:2612.15815v1 from the campaign copy (`.pi/side-agents/campaign-z131/h.txt`): §2 (bands, (2.1), (2.2), Lemma 14), §3 (Lemmas 21–23 and both proofs of (2.2)), §8 in full (Theorem 28, Lemmas 29–32, pp. 28–37 through (8.15)), §9 (Lemmas 33–35) and §10 (Theorem 36, Corollary 37).
* z129 SIGN §1 and CHARGE §3, at HEAD.
* CORREL §2.1 at `48288297a`, for comparison only.
* z84 LIT_SCOUT §2, for the repository's convention on GRH.

## Verdict: **ACCEPT-WITH-FIXES**

* **No CLAIMED proof of ES, and no major flaw.** Nothing needed escalating.
* **Arithmetic.** The elementary arithmetic in §§3–4 is correct, with positive margins at every step I checked.
* **Analysis.** The handoffs to Hughes in §2 match the source. In particular, his minor-arc argument up to the bound after (8.12) uses only the support of the coefficients, their sup bounds and the roughness of the β-variable. The one new analytic input, (4), replaces Lemma 30 in the same slot. The adaptation is a sketch at the same level of detail as CORREL §2.1, not a full proof.
* **Scope.** The note is careful about scope: "Not a decrease from b", the escape routes are listed, and there is no third drop.
* **Fixes.** They concern notation, the Label's dependency list, one muddled paragraph, and how the closing "allocation gap" paragraph should be framed (F5 is substantive but does not change the verdict).
* **Triage: NULL for STATUS, agreed.** At most one optional FRONTIER §6 line (F5).

## 1. What SIEVE claims (restated)

Take p prime in a Mordell class, X = p^.05 and L = log X. Fix A, R and ε. Then for all b ∈ (X,2X] outside O(X L^{−A}) exceptions, there are at least Y/L^{1+o(1)} marks a ∈ (Y,5Y), with Y = L^δ and δ > A+R+10, such that the following hold for H = Bba:

1. **Split semiprime label.** n = 4H−1 = qr with q ∈ (Z₀^.23, Z₀^.27], r prime, and −p a square at both.
2. **Drop.** There are locked unrestricted minima (1,H) at a level k₀ = (p+4H²)/t and (H,c) at a level with label n. Here G = l², l ≤ J, and Z₀/L^{1+A+ε} < c ≤ n/(J+1).
3. **Root floor.** The lower bound on c holds for every root of c² ≡ −4pl² (mod n) and every l ≤ J.
4. **No short exit through n.** At n, every Type II lift with debt at most bL^R has j·min(G,d) > Y/L^{A+R+3}.

The new debts c are above b. The result is per level only.

## 2. Analytic handoffs (§2), checked against Hughes

**Hughes's parameters.**
* c = 2 gives bands (e^w, e^{2w}] with ratio 16 = 8c, which is (U5).
* κ = .05 < κ₀ = min(ϑ,(1−2ϑ)/3) = .2 at ϑ = .2.
* Z = exp(l₀^{1−κ}).
* The start is w₁ = C₀ log l₀ ≥ C♭ log L, which is admissible for any start by Theorem 28 and Theorem 36.
* T = {1,…,K}, so T⁻ = ∅. A larger K₀ is allowed: the proof only needs K₀ ≥ (2E*+2)/κ.
* Shift ν = 1: the bilinear form sits at N = n+1 = ah.

**§2.1, Type II with a non-admissible α.** I read pp. 30–36 line by line.
* *Cauchy step.* The step after Cauchy and the (a,b)>1 removal use τ-moments and the sizes |α| ≤ l₀ and |β| ≤ 2l₀. These are fine with C raised by 1.
* *Positions and primitivity.* Primitivity uses only the Z-roughness of k and s, as Hughes says explicitly ("Only roughness of k and s has been used"). In the note these are the band prime q. The t = 0 cost uses divisor moments.
* *Lemmas 31 and 32 and (8.5)–(8.10).* These do not involve the coefficients.
* *(8.3)–(8.4) and (8.11)–(8.12).* These use the sup bounds and the ‖f_σ‖ bound.

So the claim that only the support, log bounds and β-roughness are needed is **correct**.

**Major arcs.** Hughes's (8.15) needs M_α pointwise on the large-value set of P_s, together with Lemma 34 for Σ_I sup|N_β|². He gets the pointwise bound for M_α from Lemma 30. In SIEVE:
* α lives on Z-rough m, so s₀ = s₀′ = 1.
* The bound needed is (4) at |t+v| ≤ 2XL^{A₀+1}+z⁴ ≤ 2z⁴, which is within the stated range of (4).
* Lemma 34's hypotheses hold: N′ ≥ z^{1/6}, |β| ≤ L^C, and uniformity in β absorbs the q^{iv} twist.

**Proof of (4).**
* The principal and χψ-twisted prime sums are handled by GRH. χψ is nonprincipal because the conductor is divisible by p, which is greater than z² while d ≤ l₀^{H₁}.
* The Λ_Z main term is c_Z(φ(d)/d)Σ_{(e,d)=1}μ(e)/e = 1. I checked this: every prime of d is at most Z, so (m,d) = 1 automatically.
* The Lindelöf-on-GRH error for each e ≤ z^.01 is negligible since M ≫ z^.72.

I did **not** independently re-derive the CORREL §2.2 "analytic-log" bound that the note cites. It is standard: Borel–Carathéodory on the GRH zero-free half-plane.

**Perron cut.**
* Half-integer endpoints at height z⁴ give a per-pair error of z/T = z^{−3}.
* The kernel has L¹ norm O(l₀).
* Theorem 28 allows subintervals, so partial summation for m^{−1/l₀} is fine.

**§2.2, Type I.** I checked Lemma 22's hypotheses:
* W_{qe} = P(q)c_Zμ(e) satisfies |W| ≪ l₀² with C = 2.
* y = qe ≤ z^.28 < Q = z^{9/20}.
* (y,ν) = 1.
* R₀ = l₀^{B₁} ≤ f^{1/10} = l₀^{C₀/10}, since C₀ > 10B₁.

V_r factorises as (Σ_{q∤N}P(q)/φ(q))·c_Z Σ_{r|e,(e,N)=1}μ(e)/φ(e), because r ≤ R₀ < q forces r | e. I recomputed the Z/u ratio:

∏_{u<v≤Z, v∤N}(1−(v−1)^{−2}) · ∏_{u<v≤Z, v|N} v/(v−1) = 1 + O(ω(N)/u) = 1 + O(l₀/u).

This holds uniformly in N, and it is stronger than Hughes's 1/w + Σ_{p|N}1/p because u is a large power of l₀.

The odd-N case is also correct: the factor at v = 2 vanishes unless 2‖r, and no primitive character has such a conductor. It is trivially consistent, since for odd N, n is even and W(n) = Λ_u(n) = 0.

The total error R₀²·l₀·log u·(l₀/u)·z is acceptable for E₀ > 4B₁+2D+20.

**M₀ ∼ .04 l₀.** This follows from GRH for χ = (−4p/·). Here −4p is a fundamental discriminant since p ≡ 1 (mod 4).

**Order of constants.** The order T → D → (B₁, E₀, K, C₀) → δ is non-circular. C₀ is enlarged last, which Hughes permits ("any larger constant in place of C♭", Theorem 36).

## 3. Elementary steps (§§3–4): line-by-line check

| step | check | result |
|---|---|---|
| a-range | h = 4Bb ∈ (4BX, 8BX] and z = 8BXY give a ∈ (Y, 4Y+o(1)] | ✓ |
| last band interval | Σ < w_K/15; lower end ≥ Y e^{−2Σ} > e^{1.4w_K}; upper end ≤ 4Y e^{−Σ} < e^{2w_K}; endpoint ratio ≈ 2 | ✓ |
| t-supply | 1/4 · 1/2 · ∏_{3≤v≤L³}(1−1/(v−1)) ≍ 1/w per dyad, so Σ 1/t ≍ 1/w over O(w) dyads | ✓ |
| t sieve errors | Σ_{d≤L^{30}} √V L² ≤ V L^{−18} at V ≥ L^{100} | ✓ |
| per-b removal of t | O(L^{1−T}) for t \| b; O(w L^{−2}) for (t+1)/4 sharing a prime > L³ with b | ✓ |
| class j_t(b) | −p is a square mod t; two unit roots H; at most one has 4H ≡ 1; Bb is a unit since J < L^T and t ∤ b | ✓ |
| t ≤ u | needed so that the orientation matters in Λ_u; holds since E₀ > 2D > 10T | ✓ (implicit in note) |
| (5) first bound | the sieve on p_K: v \| h never divides ah−1; v = t excluded by the orientation; a′ is u-rough since C₀ > E₀; the sieve product is ≫ 1/log u; c_u gives ≫ P/(tw); Σ_{a′}1/a′ ≍ 1; Σ_t 1/t ≫ 1/w | ✓ |
| (5) second bound | c_u ≍ w; CRT count Y/[t,t′] + 1 with [t,t′] ≤ L^{4T} < Y; Σ 1/[t,t′] ≪ 1 | ✓ |
| transfer | ≤ L^{4T} tuples; orthogonality mod lcm with mass 1 per tuple; the b-dependent class, eligibility and phase go into γ(4Bb) and the character into ξ. Markov: #{b: \|E_b\| > Y} ≪ X L^{4T+o(1)−D}, and B = e^{2J(1+o(1))} = L^{o(1)} | ✓ |
| Cauchy | (M₀Y/w² − Y)²/(M₀Yw + Y) ≍ LY/w⁵; W ≤ 4l₀² gives ≫ Y/(Lw⁵) marks | ✓ |
| level-1 lock | t·x₀ = p(t+1)/4 + H²; (H,(t+1)/4) = 1 gives (H,x₀) = 1; k₀ ≡ 3 (mod 4), 0 < k₀ < p; CHARGE (2) with g = 1, U = W = H, D = 1: both sides ≤ p^{.4+o(1)} | ✓ |
| level 2 | Dirichlet: c ≠ 0 since z₁ is a unit and (l,n) = 1; reducing by (l,i) makes (c,l) = 1; G = l² \| B \| H; n \| p + dc² since (n,H) = 1; x = HV, (c,V) = 1, gcd d, credit H, debt c; as g = 1, U = Hc/l, D = H/l, W = c, CHARGE (2) sides ≤ p^{.7+o(1)} < k ≈ p^{.95} | ✓ |
| strictness | c ≤ (4H−1)/(J+1) < H once J ≥ 4 | ✓ |
| band-factor deletion | (O_K(1))^m/m! at m = ⌈w⌉ is L^{−log w+O(1)}; products exp(O(w²)) = X^{o(1)} | ✓ |
| reverse count (1) | (c,l) pairs ≤ Z₀L^{−1−A−ε}·J; O(1) values of n (≤ ~87 prime factors ≥ Z₀^.23 of a p^{1+o(1)} number); w^K pairs per n; b losing half: X L^{−A−ε+o(1)} | ✓ |
| distinct c | ≫ XY/(Lw⁵) pairs; at most J·O(1)·w^K pairs per c | ✓ |
| (2) congruences | n \| p + 4Gd²h² and 4Gdj = 4H ≡ 1 give n \| h² + 4pGj² and n \| dh² + pj; both are nonzero and p^{1+o(1)}; O(Z log Z) choices of (j,·); deletion X L^{−A−2}w^{K+6} | ✓ |
| marked credit | j ≤ Ba/v ≤ 5BY/v; v > L^{4(A+R+10)} gives min(G,d) > L^R | ✓ |
| consistency | the exhibited level-2 lift (j = 1, G = l²) has debt c > Z₀/L^{1+A+ε} > bL^R, so it does not contradict (2) | ✓ |

**F1 sanity.** I traced the F1 screen into the proof. For a square "p", χ degenerates to χ₋₄. Then n = qr ≡ 3 (mod 4) cannot have both factors split, and the proof fails exactly at the nonprincipality step in (4). For prime p the split condition forces (n/p) = −1. That sign is carried inside the χ(q)χ(m) term of W, which (4) handles. Correct.

## 4. Independent replay

I ran two scripts with uv and sympy, under `ulimit -v 2 GB` and a timeout of 85 s or less. Scratch directory: `/tmp/sieve_rev.866lAl` (made by mktemp).

* **`replay.py`**
  * *Lifts.* Exhaustive Type II lifts at p ∈ {409, 1009, 2521}: every direct k, every G | x, and u ≤ 2k. That is 7,996 lifts. All satisfy 4C | n+1 and both §4 congruences, n | h² + 4pGj² and n | dh² + pj. 0 failures.
  * *Level-2 construction.* 200 random instances: p ∈ (10¹², 10¹³) in Mordell classes, J = 4, H = Bba with n = 4H−1 a split semiprime. I verified the Dirichlet step, (c,l) = 1, the integrality of k, x = HV, gcd = d, credit H, debt c, p = kn − 4R and (U,x) = H/l. CHARGE (2) is a large-p condition and was not tested at toy size.
* **`lvl1.py`.** 300 random level-1 instances, with p ~ 10³⁰, t ≡ 3 (mod 8) split, and a ≡ j_t(b). I verified t | p+4H², 4H ≢ 1 (mod t), k₀ ≡ 3 (mod 4) with 0 < k₀ < p, t·x₀ = p(t+1)/4 + H², and (H,x₀) = 1. A first run with p ~ 10¹² failed k₀ < p, as expected from toy sizes (H² > p). That is not an issue for the note, where H² = p^{.1+o(1)}.

## 5. Critique and challenges

**C1. Allocation gap: the j = 1, G = l² exit is heuristically dead, not merely unforced (substantive framing).**

For one pair (b,a), n = qr has four roots of c² ≡ −4pl² for each l. So the chance that some root is ≤ b, over l ≤ J, is about 4Jb/n ≈ J/(Ba).

Summed over the Y/L^{1+o(1)} qualifying a ≍ Y at fixed b, the expected number of hits is ≈ J/(B·L^{1+o(1)}) → 0. So for almost all b, this family has **no** root ≤ b, heuristically. The rigorous bound O(Xw^{K+1}) on hit pairs is a factor of about B·L·w^K above this heuristic.

By contrast, the mixed allocations that (2) leaves open look viable. At fixed b, the expected number of exits with debt ≤ b and j·min(G,d) ≤ Y′, over all of b's labels, is ≈ (Y/L)·bY′/(4BbY) = Y′/(4BL). This exceeds 1 once Y′ ≳ BL^{1+o(1)}. That is far below the per-label threshold Y/L^{A+R+3} in (2), so per b the action is in exactly the window that (2) cannot exclude per label.

The closing paragraph currently says the upper bound "does not exclude even one such hit". That is true, but a reader may infer that a lower-bound method could force hits in this family. It should state the heuristic expectation (Assessment).

**C2. What is new relative to SIGN §1.** SIGN §1 already gives (1,H) → (H,b) with label 4H−1. SIEVE gives a weaker drop, to c ≫ b, but on a label with exactly two large split primes, and it adds a quantitative no-short-exit statement (2). The note does not say why the split-semiprime structure is wanted downstream. Presumably it is to make the root set at n rigid: four roots per coefficient. One sentence in §0 would help the triage reader.

**C3. Adaptation status in the Label.** The note uses Hughes's *proof* of Theorem 28, not its statement, with a non-admissible α. CORREL's Label says so explicitly ("details of adaptation in §2", "No assertion that this adaptation is formalized in Hughes's deposit"). SIEVE's Label lists the sections but should state this caveat too, because Hughes's Lean deposit covers only his stated theorems.

**C4. Robustness of the transfer.** The worry was whether γ(h), together with ξ(a) = (a/p), could correlate with χ(ah−1). The minor arcs remove γ by Cauchy, and the major arcs only see characters of modulus ≤ L^{A₀} on m. χψ stays nonprincipal, so no such correlation survives. I found no counterexample route. The heuristic check (ξ(a)χ(ah−1) ~ ((h−ā)/p), which is equidistributed in h) agrees.

## 6. Required fixes (by location)

* **F1, §0 Label (form and dependency).**
  * Add "adaptation of the *proof* of Hughes Thm 28 (non-admissible α); no claim it is covered by Hughes's Lean deposit".
  * List the internal dependencies CORREL §2.2 (the analytic-log bound) and, optionally, BIT §3, plus the Lindelöf bound under GRH.
  * Drop "reciprocity" unless a use is pointed to. I found none beyond the definition of the Kronecker symbol.
* **F2, notation clashes (form).** Several symbols carry two meanings:
  * Z is Hughes's cutoff in §2 and the threshold `Z=Y/L^{A+R+3}` in §4.
  * h is the cofactor 4Bb in §3 and the debt in §4 (2).
  * T is the type (T = 1 or p) in §1 and the auxiliary exponent in §3.
  * R is the theorem exponent, Hughes's path length, and R in CHARGE.
  * t is the auxiliary prime and the Perron/Mellin frequency.
  * u is the sieve level and the lift variable.
  * z is the analytic scale, and z₁ is the root.

  At minimum, rename the §4 Z (e.g. Z₂) and the debt h (e.g. h′).
* **F3, §2.2, the "We need even N only… Otherwise…" paragraph (clarity).** Say directly that for odd N both main-term coefficients vanish and also W = Λ_u = 0, and that "Otherwise" means "for r squarefree with (r,N) = 1".
* **F4, §0 Result (wording).** Replace "outside an arbitrarily high inverse-log exceptional fraction of b" with "for all b outside O(X L^{−A}) exceptions, any fixed A".
* **F5, closing paragraph of §4 (substance of framing; C1).** Add the heuristic as an Assessment:
  * the j = 1, G = l² family is expected to have ≈ J/(BL) → 0 hits ≤ b per b;
  * mixed allocations become heuristically viable per b at j·min(G,d) ≈ BL^{1+o(1)}, far inside the window that (2) leaves open per label.

  This is the honest quantification of the "allocation gap".
* **F6, §3 (implicit condition).** State explicitly that t ≤ L^{2T} < u (E₀ > 2T), so that the orientation 4H ≢ 1 (mod t) is what keeps the classes alive in Λ_u.

## 7. Triage and gate

* NULL for STATUS, agreed: pointwise partial forcing with scoped ranges, debts above b, and no ES consequence.
* Optional FRONTIER §6 one-liner after F5: "split-semiprime labels with credit H: G = l² exits to debt ≤ b heuristically absent (≈ J/(BL) per b); only mixed allocations j·min(G,d) ≳ BL remain (z131 SIEVE)."
* STATUS delta: none.

## 8. Coverage (what I did not check)

* **Not re-derived.** I did not re-derive Hughes's Theorem 24, Lemma 32 (8.6)–(8.7), Lemma 35 or Lemma 34's internals. I took them as stated and checked only that the hypotheses are met and that the cited steps use no coefficient structure.
* **Not verified.** The correctness of Hughes's paper itself (unrefereed). The Lean-checked GRH claim (repository convention, z84). CORREL §2.2's analytic-log bound.
* **Treated qualitatively.** Linear-sieve constants and Rankin exponents, checked only for order of magnitude.
* **Not audited.** The COUNT §1 linkage (a pointer only), and the reviews and other notes in the commit range.
* **Replay limits.** The replay covers the algebraic identities and the congruences. It cannot test the asymptotic analytic estimates (3) and (5) or CHARGE (2) at the sizes the note needs.

# Hostile cross-model review — z128 SHARE at `1606cfa22` (Opus B)

Reviewer: Claude Opus (Pi side agent `z128-rshareb`), independent of the Astra author. Object: `git show 1606cfa22:notes/z128/SHARE.md`
(157 lines; the diff `752b47eba..1606cfa22` touches only this note, so there are no scripts or data to audit).
The priority was §§3–5: the conditional mean and variance, uniformity in W, conductor coverage, quantifier order and the signed (I/II) hypothesis.

**Verdict: ACCEPT-WITH-FIXES (minor).** I found no mathematical error in the main deduction. The fixes are about labels, wording and stating dependencies explicitly.
The triage NULL / STATUS delta none is right. The theorem never touches the set of paying W (§6 says this honestly), so it says nothing about ES at any p.
I found no CLAIMED proof and no major flaw.

## 1. What is claimed, restated

Take p ≡ 1 (8), large, and fixed ε. One type P ∈ {1, p} is chosen once per p, before W. Then for each dyad (Y, 2Y] ⊂ [p^.35, 2p^.4], all but O(Y/L³) primes W satisfy the following for both signs σ: there are ≫ L³ distinct k ≡ 3 (4) with k ≤ p^{θ+ε}, together with G and a dividing x/(…), such that 4Ga | p+k, k | P + 4G(aW)² and (−k/W) = σ.
The ES solution is then complete **iff** W | p+k. This is a "one-prime debt" theorem, a sibling of LIULIFT Thm A, with G on power scales and the Type II side added. It is not cap one, not ES, and not a statement at the actual digit p mod W. The Scope line says all of this correctly.

## 2. Line-by-line checks (hand unless marked)

**§1 identities.** Checked by hand and also replayed (see §4).
* For x = Guv, both rows give 1/y + 1/z = k/(px).
* The integrality of y follows from k | x+Gu² (II) or k | x+pGu² (I). This holds because 4x ≡ p (mod k), and (k, pGa) = 1 since k ≡ −p (mod 4Ga) and Ga < p.
* W²z = pGC(aW²+C)/k (II), with Ga(aW²+C) = x + Gu²; row I is analogous. So W²z is integral.
* (2): W | C ⟺ W | p+k uses W > 4Ga and W odd. If W ∤ C, the reduced denominator of z is exactly W², and x and y are W-units. ✓
* REMDESC coordinates: e is integral, 0 ≤ e < u, and e = 0 ⟺ W | C. (When v is integral, k | u+v because (k, Gu) = 1.) Also a | e. Row I: t = (1+4Gu²)/k ≡ 3 (4) and 4G(uV+te) = pt+1. ✓
* u < V: v ≈ p/(4GaW) ≥ p^{.58} ≫ u + k in both rows. Checked by hand only.

**§2 Burgess–Mertens and the side choice.**
* The ratio (1/4+ξ)/(θ+ε/4) < √e holds iff ξ < √e·ε/4. This gives c₀ = ½ − log(ratio) − o(1) > 0. ✓
* The step "η < 1/B ⇒ every odd prime ≤ B is a residue" is sound: one negative b ≤ B < p^κ would alone carry mass 1/b ≥ 1/B > η.
* The reciprocity classes mod 4∏b are independent by CRT. BT/PNT over a fixed modulus costs O_ε(2^{−(π(B)−1)}). Pigeonholing b₀ then gives mass ≥ c₀/(4π(B)), independent of η. ✓
* Exponent table: 4A⁴ < p^{.4s}, Ga² ≤ A⁶ < r < q, and k ≤ p^{θ+ε/2} on both sides. I recomputed each of these. ✓

**§3 sign bookkeeping (conductor coverage).**
* For k ≡ 3 (4) and k ≡ −p (mod 4G): (G/k) = (−1/G)(k/G) = (p/G) = χ(G), and (−PG/k) = −(P/k)χ(G). Hand-checked and replayed.
* Every prime of k is split for −PG:
  * primes of d by construction;
  * q (II) by the b₀ toggle, which works because (b₀/q) = −1 and χ(b₀) = 1. Exactly one of g and b₀g passes, and the map g ↦ G is injective since b₀ ∤ g;
  * r by the global Jacobi value. In I this needs χ(G) = −1. In II it needs χ(d) = 1, χ(q) = −1 **and χ(r) = 1**; the note correctly lists the last as a genuine restriction.
* k is coprime to 2pGa and squarefree, by the separation of prime ranges.
* Negation flips (W/Q) because Q ≡ 3 (4), so exactly half of the 2^{ω(Q)} roots have each sign. This was also replayed.
* G supply:
  * I: products l·g are distinct, G ≤ p^κ·A ≤ A² since κ < b, and the weight is ≥ η·c·log A.
  * II: the weight is ≥ (1/b₀)·c·log A.
  * Both: the half-weight sign comes from a nonnegative twisted Euler product, and the Rankin tail is ≤ .01. ✓
* Goodness (5): the off-diagonal terms are nonprincipal characters mod ww′, costing O(π(D)²/X) = O(A^{−.98ρ}). Discarding is done among all integers, so it holds uniformly in q. ✓
* (6):
  * 2·1[split] = 1 + (−PG/w) − 1[w|G] gives a product ≍_M log D.
  * The II restriction χ(w) = 1 costs only e^{−2η}. This uses the case-II hypothesis (negative primes ≤ p^κ have mass < η). Burgess is not needed here, because D < p^κ.
  * The 1 (mod 4) half: 1 + 2χ₄(w)/w > 0, including at w = 3.
  * Tail: the log-moment is ≤ .1 log D·∏. ✓

**§4 conditional mean (7)–(9).**
* μ_i depends only on W mod d_i and equals E_i·2^{ω(Q)−1}/Q. For W not a unit mod d, E_i = 0 because d ∤ P. ✓
* Upper bound:
  * BT on r in one class mod 4Ga ≤ p^{.4s} gives ≪ 1/φ(4Ga);
  * φ(4Ga) ≥ 2φ(G)φ(a);
  * the a/φ(a) expansion only involves (f, d) = 1, and log Z/Z ≪ 1/d;
  * this is uniform over all integers W. ✓
* Lower bound:
  * BV at each dyadic endpoint (m ≤ x^{.4}) leaves bad moduli of mass ≪_J L^{−J}. They are removed uniformly in W by Cauchy, with ΣB²/(Ga) ≪ L^8 from ∏(1+6/w) and Σ_{bad}τ(m)/m ≪ L^{2−J/2}. ✓
  * II deletion of χ(r) = −1: fix r and solve (4) for q in one class mod 4Ga, then apply BT over the q band. The cost is O_ε(η L³) with η-free constants, and the lower bound c L³ is also η-free. Choosing η after these constants are fixed is legitimate and not circular. ✓

**§5 variance (10).**
* Q_i is coprime to [d_i, d_j] because every prime of Q exceeds D. So μ_i is the exact conditional expectation, and (Q_i, Q_j) = 1 gives covariance exactly 0 for arbitrary overlaps of d. ✓
* A shared large prime forces Ga² = G′a′² (both are < r) and hence G = G′, a = a′. If both large primes are shared, (4) fixes d, since d < 4Ga.
* So in I every off-diagonal covariance vanishes. In II, pairs sharing exactly one prime cost ≪ Σ1/φ(4Ga)²·L⁶ ≪ L⁸/A = o(1). ✓
* The diagonal is ≤ the average of Σμ_i, which is ≪ L³. ✓
* Interval error:
  * each pair costs ≤ 4·2^{ω(k_i)+ω(k_j)};
  * there are ≤ p^{θ+ε/2+o(1)} indices, since k determines (d, q, r) by the ranges and (G, a) has ≤ τ(x)² choices;
  * 2θ + ε ≤ .3133 < .35. ✓
* Chebyshev then gives O(Y/L³) exceptions. Reciprocity gives (W/k) = (−k/W). The distinct-k claim follows because a common r fixes Ga², then (4) fixes d. ✓

**Quantifier order.**
* P = P(p, ε) is chosen before W, and so are the indices (G, a, d, q, r).
* The exceptional set depends on (p, Y, σ) and is a union over σ.
* (G, a) vary with the level. This is stated.
* Nothing depends on p mod W. ✓

**§6.**
* The CRT product heuristic, the "top-of-interval digits" remark and the O_B(1)-primes remark are all correct.
* The paying set has ≤ 2T primes W: each p+k < p^{1.05} has at most 2 prime factors > p^.35. This is ≪ Y/L³, so it fits inside the exceptional set. ✓
* This is the decisive honesty point.

## 3. Required fixes (by location)

1. **§0 Label.** Add "ineffective (BV through Siegel–Walfisz)" and list Jacobi reciprocity and Siegel–Walfisz among the inputs. "No numerical onset" alone undersells the ineffectivity. LIULIFT A states it explicitly.
2. **§3, Type I goodness and ρ.** State that in I, M, and hence the constants in (6) and (8), depend on η. (The G-mass is only ≍ η log A, so the O(log A/M) discard needs M ≫ 1/η.) Also state that ρ is absolute because the excluded mass is ≤ η + 1 ≤ 2. The current text says only "independently of η in II".
3. **§6, last paragraph.** "This identifies the order of selection that needs changing: fund W first …" is a strategy judgement. Label it *Assessment*.
4. **Screen F2.** Rephrase. The relevant point is that the conclusion is a debt statement, not existence, so a numerator-8 analogue (which plausibly holds) proves nothing false. The text instead says "k ≡ 3 (4) makes the sign choices balance", which is not the operative reason.

Optional:
* (a) p ≡ 1 (8) is never used; p ≡ 1 (4) suffices in every step I checked. Say so, or say that the restriction is just the campaign's hard class.
* (b) Notation collisions: μ is both the mean and Möbius, B is both the prime cutoff and B_{G,a}, and c/C are both constants and the cofactor.
* (c) The Comparison paragraph is fair to LIULIFT A, whose private-r architecture is the same. It could say outright that SHARE's novelty is (i) G on power scales with the I/II dichotomy, making the supply nonempty at every large p, and (ii) conditioning on W mod d instead of discarding small primes of d.

## 4. Replay and exact coverage

Scratch directory `mktemp -d`; one process, `ulimit -v 2000000`, run time < 60 s, `uv run --offline --no-project --with sympy`. The script was not committed.

| check | trials | result |
|---|---|---|
| table identities, 4/p = 1/x + 1/y + 1/z, y and W²z integral, z integral ⟺ W \| C ⟺ W \| p+k, denominator exactly W², REMDESC e and V identities incl. a \| e (II) and t ≡ 3 (4), 4G(uV+te) = pt+1 (I) | 1224 random instances (585 Type I), p ∈ [10⁷, 10⁹] | all pass. No instance had W \| p+k, so the positive direction is checked by hand only. |
| (−PG/k) = −(P/k)χ(G) and (G/k) = χ(G) for k ≡ 3 (4), k ≡ −p (mod 4G), G odd squarefree < 10⁴ | 247 × 2 values of P | all pass |
| exactly half of the 4 roots mod Q = qr ≡ 3 (4) have each sign of (W/Q) | 40 | all pass |
| θ = 1/(4√e) = 0.151633, 2θ + .01 = 0.3133 < .35 | — | ✓ |

**Not checked:**
* any numerical test of the L³ asymptotics (the exponents b ≈ .003 or κ/200 make this meaningless at feasible p);
* REMDESC §§1, 17 conventions beyond the replayed identities;
* LEAST §§1–2 and BANK §8 beyond their statements;
* the exact forms of BV and BT (standard forms assumed);
* the inequality u < V (hand only).

The LIULIFT comparison was checked against its Thm A statement and §3 only.

## 5. Triage

NULL (WAVES line only), STATUS delta none: agreed. A FRONTIER entry is optional:
* §6: merge into the existing z120 "Returning from square multiples / LIULIFT" line as the same root cause ("almost-all-W second moments in an auxiliary prime cannot see the ≤ 2T paying W");
* or a one-clause pointer at the FRONTIER §7 item "Pay for one square root on a short level" (BANK §8), noting that SHARE's root-prime version leaves exactly W | p+k open.

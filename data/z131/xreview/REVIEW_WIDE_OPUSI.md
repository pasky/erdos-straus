# Hostile review I of WIDE §§7–9 (`notes/z131/WIDE.md` at `643c46606`)

Reviewer: Claude Opus (Pi side agent z131-rwidei). Author: Astra. Cross-lab, independent of earlier WIDE reviews (none were read).
Object: `git show 643c46606:notes/z131/WIDE.md`. The diff `0c563b8d6..643c46606` adds only §§7–9 (105 lines). It adds no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** All fixes are minor: form, labels, explicitness. I found no gap in the deductions of §§7–9 at the level of rigour the note claims. I found no CLAIMED proof and no major flaw. No alert was sent.
**Triage:** NULL (partial sign input) is acceptable. STATUS delta: none. Agreed.

## 1. Coverage

* **Checked line by line, by hand:** §7 (both bullets, the high-moment bound (7), the GRH large-prime bound, the central-box split); §8.1–8.4 in full; §9 in full; the §0 Result/Label/Scope rows for §§7–9.
* **Spot-checked against Hughes `h.txt`:**
  * Thm 28 statement (lines 1783–1800);
  * the random unimodular device for arbitrary ξ (p. 31, ≈l. 1955);
  * the endpoints (8.3)–(8.4);
  * the Lemma 35 count (l. 2142–2170);
  * (8.13)–(8.15), Lemmas 33–35 (l. 2280–2470).
  
  I grepped every occurrence of `x1/6` / `N′ ≥` in Hughes. They are l. 1790 (hypothesis), 2156 (Lemma 35 count), and 2410 and 2442 (Lemma 34's second claim).
* **Compared with:** CORREL §6 at `48288297a`, which is the large-prime-twist device §7 generalises, and CHARGE §3 at `a0563abc2`, the lock used in §9.
* **Replayed** (scratch `mktemp -d`, uv + sympy, `ulimit -v 2e6`, <5 s, one process):
  1. `τ^j ≤ τ_{2^j}` on prime powers, e≤39, j≤7: true.
  2. The expansion `R₀(n)−1 = Σ_k λ(k)C(n/k)` on 300 random squarefree n (λ=(−2521/·)): 0 failures.
  3. The §9 lift identity at toy p=2521 (≡1 mod 840), c<60, j<30. There were 519 all-split labels N=4cj−1, every one with (N/p)=−1. For all 741 roots d<N/2 the lift `u=cjd`, `k=(p+4u²)/N` gave k≡3 mod 4, credit `gcd(u,x)=cj` exactly and debt d. This is an identity check only; the toy sizes are not in the lock range.
  4. Exponent arithmetic: `1−.9+.9 log .9=.00518`. The block exponent `1−ρ+ρlogρ+ρlog2` is ≥ .5, with its minimum at ρ=1/2.
  5. Symbolic size checks for (7) and the path mass at l=10^40, 10^80 and 10^200.
* **Not checked:**
  * §§1–6, except as inputs: count (4), the c-supply, the lock sizes;
  * the §2 uniformity adaptation of Hughes, which I took as given from the CORREL review chain;
  * Hughes's own correctness (unrefereed);
  * COUNT, COVER, DENSE, COSINE, FLIP and DUAL;
  * any effective onset.

## 2. §7: is a distinguished large signed prime enough? Confirmed

Structurally, §7 is Hughes Thm 28 with arbitrary multiplicative ξ on the band products. It is not Thm 24. The major-arc saving has been moved from Möbius on α (Lemma 30) to a GRH prime sum on β, as in CORREL §6. The minimum length is lowered from x^{1/6} to x^{1/(2w²)}.

* **Arbitrary ξ.** Hughes already handles arbitrary ξ in the operator part. On the coprime part of (8.1) he averages over independent unimodular σ_p with Eσ_p=ξ(p) (p. 31). Q_maj keeps ξ in B_λ. "As in Hughes p. 31" is accurate. ✓
* **Where min(M,N′) enters.** Per the grep, only two places use it:
  * Lemma 35, `min(A,B)^{−1/100}`. Hughes's x^{−1/600} becomes x^{−1/(200w²)}, which is correct arithmetic.
  * Lemma 34's second claim, Σ_I sup|N_β|², which needs Lemma 33 at δ=1/6.

  §7 avoids the second by bounding N_β pointwise. The rest of the length use is Z-siftedness, `log k ≥ l/(2w²) > l^{.95}`. ✓
* **Cube and box count.** Cube side x^{−1/(2000w²)} gives x^{3/(2000w²)} cubes times x^{−1/(200w²)}, so the net is x^{−7/(2000w²)}. That is within the stated x^{−1/(3000w²)}. ✓
* **Log sizes.** The joint modulus S, the path mass and the boundary pieces are all exp(O(l^{.43}√w)) = exp(o(l/w²)). ✓
* **(7).** I re-derived it: `log meas ≤ O(l^{.07}) + j(2H w^{5/4} + K log j + O(K)) + O(j)` with `j ≤ 8l^{.95}`. This is o(l/w²) because l^{.05} ≫ w^{3.5}H. The coefficient bound `c_b ≪ e^{O(K)}/Y` holds despite the non-multiplicative cutoff ψ₀e(νλb/Y); only boundedness is used, so this is fine. The length overshoot `(16Y)^j ≤ x²4^j` costs exp(O(l^{.95})), which is harmless. ✓
* **N_β.** The character projection mod d ≤ U⁴ together with the arc character mod q gives characters mod 4pdq. All are nonprincipal since p∤dq. GRH at height ≤2x⁵ gives `(N′)^{−1/2}l^{O(1)}`. The note's `(N′)^{−1/4}` is generous. ✓
* **Central box.** The exceptional set of (7) has absolute dt-measure exp(o(l/w²)). On it, `|M_α^{(s₀)}|≤1/s₀`, `|B|≤1` and `|N_β|² ≤ e^{−l/(5w²)}`. Off it, (8.14) on a length-xU^{O(1)} interval loses only U^{O(1)} against U^{−2H}. The integrand normalisation of (8.15) is absolute dt, as in Hughes, so the bad-set bound is legitimate. ✓
* **Asymptotic only.** In my size check (item 5), the ratio of (7)'s log-measure to l/w² is ≈4·10⁶ at l=10^40 and ≈9 at l=10^200. The "o(l/w²)" therefore takes effect only for log p beyond 10^200. This is harmless for an asymptotic claim, and the note disclaims effectivity, but see fix F5.

## 3. §8: forcing every prime to split. Confirmed

* **Positivity.** W₁>0 forces all primes to split:
  * primes ≤z are excluded by I;
  * primes in (z,Z₀] are bands or profile hits, and are forced split;
  * primes >Z₀ get weight 1+λ(r) ∈ {0,2}. There is no ramified r, since n<p.

  With p≡1 mod 4, `(−p/n)=1` gives χ(n)=−1. ✓ (see F2)
* **Expansion (8).**
  * **Identity.** The identity is exact on squarefree rough parts (replay 2). The square cases have relative mass ≤ J′/Z₀ and are bounded by τ²; this is correct.
  * **Bijection.** (b,k) ↔ (m,k) is a bijection, with m ≡ −uκ̄ mod 4su and u|m.
  * **Admitted factorisation.** `mk+(u−s)=s n_u` (checked). The admitted factorisation `ah` is unique because γ forbids band primes in h/s and every band prime exceeds J′.
  * **Placement of factors.** All of `I M(n_s)`, including the Q-pair adjustment when k∈Q, and C(m/u) are functions of m. `I M(n_u)` and the truncated `R₀(n_u)−1` are functions of h/s. ξ = split indicators. The large primes of n_u all lie in h/s, since bands < Z₀.
  * **Lengths.** M ≥ X^{.18}, because two distinct Q-primes are required and at most one is k. N′ > Z₀/2 ≥ x^{1/(2w²)}.
  * **Uniformity.** The shift |u−s| ≤ J′ ≤ U and the class modulus 4su ≤ U⁴ are within §2/§7's uniformity.
  * **Truncation at U⁵.** This needs τ>U⁵/2. A 40th-moment Cauchy step gives XU^{−30}. ✓

  There is no shared large prime between n_s and n_u: a common prime divides s−u<J′<Z₀. So the near-diagonal labels raise no extra issue.
* **(9).**
  * **Transfer.** The I factors are independent of M in the CRT model. In the union-of-hits tail bound, the mass is ≤ 2 log log Z₀ ≈ 2w ≤ 3w, including the tiny I primes. The bound `binom(H,r) ≤ Σ_j 3^j binom(T,j)` holds, and `(3w)^{w^{3/2}/2}/(w^{3/2}/2)!` beats U^{−20}. The moduli are ≤ Z₀^r·X^{.76} = X^{.76+o(1)}.
  * **Exceptional primes.** Those dividing su(s−u) and exceeding z exist only in (ii). There are O(1/δ) of them, all no-hit, so the relative cost is O(log J′/z). Selected primes have conditional probability O(1/r), which keeps the error relative to m₀². ✓
* **m₀.**
  * (i) gives L^{−a+o(1)}: the block term is `h(1−ρ+ρlogρ+ρlog2)`, η comes from (exp(L^{1−η}),Z₀], and (z,L^{20}) costs O(1).
  * (ii) gives L^{−1+o(1)}, since log(log Z₀/log z) = w − O(log w). ✓
* **Sieve.**
  * (ii) is a deterministic, dimension-one lower fundamental lemma at level (J′)^{1/2} with sifting parameter (J′)^δ. Classes at r|b are empty because n_s≡−1 there. The remainder is ≤ (J′)^{1/2}.
  * (i) applies bounded differences over the digits in ((J′)^δ,J′]. The changes satisfy `c_r ≤ 2(J′/r+1)` and `Σc_r² = O(J′^{2−δ})`, and the period e^{(1+o(1))L^σ} = X^{o(1)} because σ<1. ✓
* **Chebyshev and conversion.**
  * **Diagonal.** The diagonal is controlled through the `ω_{>Z₀}=o(w)` event. With k=⌊w/√log w⌋, its failure mass `(2 log w+O(1))^k/k!` saves every log power, and the smallest-k product is ≤ n^{1/4} ≤ X^{.3}.
  * **Bounds.** (ii) discards τ>J′^{1/4} via the 16th moment, giving count `≥ J′^{3/4}L^{−1−o(1)}/log J′ ≥ J′^{1/2}`. (i) gives L^{o(1)} weights and count J′L^{−a−o(1)}. The exceptional proportions are L^{−σ+a+o(1)} and ≪ J′^{−δ/2}. All are confirmed.

## 4. §9: a further exact credit transfer. Confirmed, and correctly scoped

* **Exceptions.** With A > 4·10⁶/δ, the exceptions number ≤ Y·exp(−2·10⁶w(log w)²) = o(count (4)). They are charged to all of (Y,2Y), as the Scope says.
* **Lift identity.** `N V = p + cjd²` and `x₃ = cjV`. A common prime of d and V would divide p, so credit = cj and debt = d exactly (replay 3).
* **Lock.** CHARGE §3 (2) with `R=(cjd)²`, `W=d<2cj` and `x/k≍cj`:
  * the left sides are p^{.2+o(1)} and p^{.7+o(1)};
  * k₃ ≥ p^{.95−o(1)};
  * so the lock holds and d is the unrestricted minimum when d>1.
* **Scope.** "Need not be a decrease" is honest. The overshoot d/c<2j ≤ exp(O(w(log w)²)) matches §0.

## 5. Required fixes (by location)

* **F1 (§0, Label for §§7–9).**
  * §9 uses count (4), so add the §§4–6 inputs explicitly: DENSE, COUNT, FLIP, COVER, COSINE and the CHARGE §3 lock.
  * Name Dirichlet GRH for the λ-twisted prime sums and the split-prime masses.
  * Say that §7 adapts **Hughes Thm 28** (arbitrary ξ via p. 31) together with CORREL §6.
* **F2 (§8, theorem statement).**
  * "In particular χ(n_s)=−1" needs p≡1 mod 4, which only §4's standing class gives. State it in §8.
  * State that (i) is non-vacuous only for σ>a, and that a ≥ η+(1−η)/2 (the minimum is at ρ=1/2), so σ>1/2 is necessary. Is ρ_i≥.5 used anywhere? If not, drop it.
* **F3 (§7, proof).** Say explicitly that Lemma 34's second claim and Lemma 30 are not used. Lemma 35 is then the only remaining place where min(M,N′) enters (Hughes l. 1790, 2156, 2410, 2442).
* **F4 (§9).** Display the CHARGE §3 (2) check (R=(cjd)², W=d, sizes p^{.2},p^{.7} vs p^{.95}) instead of "the same identity and lock as in §§5–6". Also note that d=1 would be a debt-one payment (ES at p), not merely "minimality automatic".
* **F5 (§0 Label / §7).** Add to the existing effectivity disclaimer that the §7 margins (l^{.05} ≫ w^{3.5}·H·w^{5/4}) set in only for log p beyond 10^200.
* **F6 (form).** At `643c46606` the relative links `CORREL.md`, `COSINE.md`, `FLIP.md` and `DUAL.md` (all `notes/z131/`) do not exist in that tree. All four exist on main, where the pins `48288297a`… are reachable. Check the links after merge.

## 6. Falsifier and screen check

* **Screens.** The §0 screens table applies to §§7–9 unchanged. There is no integral-triple claim, no ★/López claim, and nothing at 4545 or at the odd squares.
* **Heuristic consistency.** The integers built from split primes have density ≍ (log)^{−1/2}, which matches the forced a ≥ .5 in (i).
* **No ES claim.** Nothing in §§7–9 proves ES or "ES for large p". §9 explicitly does not produce a third strict drop.

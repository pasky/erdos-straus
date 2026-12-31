# Hostile cross-lab review (Opus) — notes/z135/COSTS.md @ aadbfd87a

**Verdict: ACCEPT-WITH-FIXES** (all the fixes are minor, about presentation and uniformity; I found no mathematical error).
**Triage:** METHOD-CX / BARRIER-SCOPED as proposed. **STATUS delta: none** (agree). There is no ES claim, and none is implied.
The note limits what the VEER/COSTS tests (prices (1)/(8), the pooled test (2), cycles) can force at one prescribed prime.

## Coverage
* **Checked by hand, line by line:**
  * §1: inequality (1). The uniformization equals E|V∩V′|. The P(meet) ≥ 1/s bound comes from slot-disjoint lists, with repeats allowed, being fitting lists. The step via min-norm point and Carathéodory gives ≤ N vertices, hence (k−1)/N. I checked the equality characterization.
  * §1, four-slot k=2 example: R=11, g of order 10, roots exactly the three pairs, load 4/3 = 1+1/3, signed sums ≤ 4 < 5.
  * §1, the reading of the VEER strict-loss remark: that example is not a miss, so it is consistent with the bound 1+1/4.
  * §2: the ordered bound h, with the minus and plus cases. Checked that B(w) divides E·∏B(r_j) because S lies after i. Test (2) via exponential clocks: mean 1, second moment E exp(t c(S∩S′)), Paley–Zygmund/Cauchy. Sharpness via point masses and separated rates.
  * §3: the cycle residues −u^{2^i}; the parity-flip carry (including the seam −2^n+1 = −d); the zero signed sums; the H∖{−1} cover; the direct-product condition for several cycles; the G[3] bound; Y cover impossible since Z ≡ 1/4.
  * §3, saturation: in-degree ≤ 1 via the a/a′ ≡ ±1 cases, giving a permutation. The X case analysis gives p ≡ ±2 and the mod-8 split, including p/2 pays at R ≡ 7 (8).
  * §4: the cyclic-carry theorem. Telescoping gives Σ2^i y_i = d·z_{n−1}. Then |z| ≤ 2 with no equality by parity, no adjacent opposite signs, odd support, M-support = shifted z-support, uniqueness of r, price = number of runs, and the singleton family {l_i} at M = l_{i+1}. Also the generation claim: ⟨l_0,P⟩ ⊇ H and maps onto G/H.
  * §4 consequences: no funded pair, no common price vector (cost ≥ n), the S Jacobi argument (q ≡ 3 (8) ⇒ A odd, primes of A are residues).
  * §5: items 1–3 and (6). The f=e and t+e=0 cases; ≤ 4 solutions in the odd-order cyclic quotient; the room count Q/4 + o(q) < (q−1)/2; the role of q ≡ 1 mod small primes (forms ≡ 2 there at p ≡ 1); mod 8 the forms are ≡ 4; collisions excluded by size > 2Q².
  * §6: the BV/fundamental-lemma setup over primes (dimension m, densities m/(l−1)), squarefree removal, the parametrization by the largest prime r (slopes a_iB₀/D_i, wB₀, a_jwB₀/D_j; distinct roots via the determinants in B₀), and the elimination of bar r. This makes the H-coset condition depend on w alone, so there are ≤ 4 cosets for one earlier prime, harmonic weight O(1/L), total O_J(U/L).
  * §7: admissibility, and the Jacobi bookkeeping (l | p+R or pR+1 with p a square at l gives (l/R) = (−R/l) = 1; a 2 forces R ≡ 7 (8); the total sign (p/R) = 1 makes the residual prime positive; S needs no residual). Checked that p is a square at the determinant primes ("all other unconstrained primes"), so they are covered.
* **Replayed** (one process, < 2 s, sympy, mktemp scratch):
  * Both R=211 examples of §3: p prime and ≡ 121 mod 840, cycle and T prime, 4FT = 211p+1, arrows b ≡ −a², ord(−first) = 7 and 15, T^{2d} = 21 and 199. Example 1 has F ≡ −1 (pays); example 2 has F ≡ 1 (misses).
  * The §4 carry theorem as a pure group enumeration over all disjoint digit pairs (r,M) ∈ {0,±1}^n. At q=31, n=4: 16 reserves, roots unique, supports = all odd proper subsets, price = runs. At q=311, n=5: 42 reserves, the same holds, and the only r=1 cases are M = F^{±1}.
  * Primality was checked with sympy, not by the note's trial division.
* **Not checked:**
  * VEER §6's list-exclusion lemma (relied on; reviewed previously).
  * BUDGET_MULTI §§1.1–2 itself.
  * The definition and solubility of ★ (it only affects scope).
  * Quantitative Linnik and binning constants; full fundamental-lemma error terms.
  * Any numeric instance of the §4/§6 construction (infeasible: X₀ ≥ e^{B₀}).
  * Priority.

## Substance
The core is §4's cyclic-carry classification, and it is correct and neat. The cycle condition ord(−l_0) = 2^n−1, together with (4) (no digit vector in [−2,2] off the cycle lands in H), reduces every funded root equation to y_i = 2z_i − z_{i−1} with z ∈ {0,±1}. This gives exactly one root per reserve, an exponential family of supports, and prices equal to run counts. So all VEER/COSTS per-reserve price tests pass while the hit/miss pattern is prescribed. The conclusion is stated correctly and narrowly: no forcing principle of these types can hold at the first J nonresidue offsets. §§1–3 are elementary and correct. The unconditional sieve (§6) is a standard rough-cofactor argument. Its one non-routine step, eliminating the largest prime so that a violation of (4) restricts an earlier prime to ≤ 4 H-cosets, is valid. §7 is correctly labelled CONDITIONAL on Dickson. It uses only the standard Jacobi-sign obstruction once residuals are prime.

## Required fixes (all minor)
1. **§6 last paragraph / (7):** state explicitly that the implied constants in (7) and in O_J(U/L) depend only on J (via m, δ, η), uniformly in v and in the prescribed primes. "As every L grows" needs c_J U − C_J U/L > 0 with L → ∞ as v → ∞. This is true as written, but it is the crux and is only implicit.
2. **§5, choice of q:** spell out the counting. Use quantitative Linnik (π(x;K,a) ≫ x/(φ(K)√K log x) for x ≥ K^C, K ≍ D_*^{5}) to get ≫ J·#bins primes, where #bins = O_J(v), in distinct upper-half classes. Remove the O(2^v) primes dividing 4^{4d}−1 and pigeonhole into one ratio-10/9 bin. Item 1 is needed for §4 only at the selected R = q′, so that the forms are units at the other q′; the full list is for §7. Say so.
3. **§0 Result:** "exponentially many reserve supports" means 2^{n−1}−1 (exponential in n ≍ log Q, polynomial in Q). Say so. In "mixed-reserve quadratic test", (2) is an exponential-moment/Cauchy test, not a quadratic form; align the naming with the §2 heading.
4. **§3 saturation (X):** state that the p-letter counts as a slot. This is needed for "Z ≡ 1 ⇒ p ≡ ±2".
5. **Label:** add Dirichlet and quadratic reciprocity to the §§4–6 dependency list. Both are used in §5 and in §6's choice of progression.

## Falsifiers / failure points stressed
* Cancellation in B(w) in §2: none, because S is after i and the blocks are disjoint.
* −1 ∈ ⟨u⟩: impossible, since the order is odd.
* |z| = 2 in the carry: excluded by parity.
* T composite with constant digits: covered by (6). Nonconstant digits: covered by the sieve.
* Other selected q′ dividing forms: excluded by item 1.
* Determinant primes > Q in §7: p is a square there.
* Composite R ≤ Q containing a selected q: R ≥ 3q > Q.

None of these fails.

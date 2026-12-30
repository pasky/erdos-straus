# REVIEW_BACKBANK_OPUSD — hostile cross-lab review of BACKBANK §§9–12 (and §0 additions)

Reviewer: Claude Opus (side agent z133-rbackbankd), independent of the Astra author.
Object: `notes/z133/BACKBANK.md` at `642ebe5f0`; diff `aff767eaa..642ebe5f0` (note only — no scripts or data were added).
Interfaces read: HOP §§0–3 at `8b49e6278` and its diff to `aa857fc3d` (§§0,2 edits, new §§4–6); KIT §§0–1 and §7.2 (tree at `aa857fc3d`,
unchanged since `64dabdfcc`); DIRECT §§0–5 at `fd1fde549`.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §§9–12. No CLAIMED proof of ES; nothing here bears on ES
directly. The fixes are about labels, inheritance, pin currency and one misleading sentence. Triage NULL and STATUS delta
none: both agreed.

## 1. What is claimed (my reading)

* §9 Theorem: for a KIT §1 bank (g, P, b, 𝒜, n ≥ exp(w^1.15), n = exp(o(t))), every reduced class a mod k, k ≤ L^C, contains
  ≫ L^3000/t squarefree c ∈ (L^3000, L^{50000(C+3000)}], coprime to 2gP∏q, such that odd-subset products P∏_S q cover
  **all** units mod c. If every prime of k exceeds t^100 = J₀, only Dirichlet GRH is needed (given the bank).
* Application: HOP's v=1, II, small-gcd lift at k with c in the root class mod k has credit x ⊇ H_old and exact debt c. Then
  m ≡ −1 mod c gives DIRECT §1's lift (H,b) with c | H, the latter a CHARGE-locked minimum. Chain
  (1,H_old) → (x,c) → (H,b), neither HOP lift minimizing.
* §10: random products D of N ≤ 2t^7 primes from (U,2U], U = t^10000 (unsifted, or sifted by (S)), have no near character
  (threshold t^−1000) with probability 1−o(1).
* §11: block construction; one prime per block hits every unit mod k ≥ d^{m₁}/(2φ(k)) times, and no near character mod R
  gives coverage of every unit mod R, hence mod every divisor c.

## 2. Line-by-line checks (hand)

**§9 hypotheses vs KIT §1.** KIT's l = log X = 1000t and w_KIT = w + log 1000, so n = ⌈exp(w_KIT^1.2)⌉ ≥ exp(w^1.15), and
w^1.2 = o(t). OK. KIT's q ∈ (32X/P, 64X/P] lies in (X^.9, 64X). OK. KIT's 4g | b_i is not listed in §9 and is not needed: I
rechecked the lift without it (below).

**Parameter arithmetic (§11).** m₁ = ⌈4(C+3000)t/w⌉, d = ⌈t³⌉:
* log U^{m₁} = 10000w·m₁ ≥ 40000(C+3000)t > 3000t. Upper bound (1+o(1))·40000(C+3000)t ≤ 50000(C+3000)t. OK.
* draws m₁d ≈ 4(C+3000)t⁴/w ≤ 2t^7. OK.
* d^{m₁} = L^{12(C+3000)(1+o(1))}; divided by 2φ(k) ≤ 2L^C this is far above L^3000/t (the stated count is weak but true).
* small-mean characters: (2/t)^{m₁}·L^C = exp(−(4(C+3000)−C−o(1))t) = o(1). OK.
* principal: on distinct primes at most ω(k) = O(Ct) draws divide k, so ∏ block averages ≥ 1 − O(Ct/t³). OK.
* log R ≈ 40000(C+3000)t⁴ (note says O_C(t^5); true, loose).
* bank coverage: 2R·exp(−n t^−1000/4) = o(1) needs n ≫ t^1005, true eventually since n ≥ t^{w^0.15}. Requires w^0.15 > ~1005,
  i.e. log log log p > ~10^20 (numerically vacuous; not said for §§9–12).

**Odd-subset transform (§11).** E over odd S of ∏_S χ(q) = ∏(1+χ_q)/2 − ∏(1−χ_q)/2; |(1+z)/2|² = 1 − (1−Re z)/2 gives
|(1±z)/2| ≤ exp(−(1∓Re z)/4). OK.

**Gram/Bessel count under (S) (§11).** Diagonal ≤ 1, off-diagonal O(t^−4000) by GRH on χ_iχ̄_j (nonprincipal mod k), so
λ_max ≤ 1 + m t^−4000; ⟨1_S,χ⟩ = ρ·μ̄_χ. m ρ²/t² ≤ ρ(1+m t^−4000) is linear in m and, since ρ/t² ≫ 1/(t² w) ≫ t^−4000, gives
m = O(t² w) **without** assuming m small a priori. Correct. Then (1−δ/2)^{m₁}·O(t² w) = o(1). OK.

**§10 sieve lemma.** For θ mod k with all primes > J₀, twisting by ψ mod 4d (d supported ≤ J₀) keeps θψ nonprincipal (k odd,
coprime to 4d), so the weight 1 − Re(ηθ) has the same main term Li/(2φ(d)) as the weight 1; the lower linear sieve at level
t^1000, s = 10, applies to this nonnegative weight, so |μ_θ| ≤ 1−δ uniformly. Total remainder ≈ t^{1000}·√U·polylog ≪ U/(log U
log t). OK. This is the real content of the Dirichlet-only variant, and it genuinely needs k rough (toy below: at k = 3 the
sifted pool is constant mod 3).

**§10 sample reduction.** Markov on |χ(q)−ε|² = 2(1−ε Re χ(q)) gives a per-q failure ≤ 2t^−400, union over h = t^12 → o(1).
The conditioning argument (sample independent of D) is valid. OK.

**§10 high-order (fibre) case.** log d = O(t^8) ≪ h; F ≥ 2^{h−1}/d > U²; even subsets give χ(m) within t^−288 of 1, so the
y-component lies in a ball of radius o(1/J₀); order j > J₀ gives O(y/J₀) residues; ≥ F²J₀/U off-diagonal collisions; each
nonzero difference has O(t^13) prime divisors; #bad y = O(t^13 U/J₀); probability O(t^13 w²/t^100) per coordinate, ×N = o(1).
Union over the coordinate carrying the large order is handled. OK (same as DIRECT §2's lemma, rescaled).

**§10 low-order case.** F_ε ≥ 1 − t^−588 > 1/2 on (12). Expansion and the "−1" for the principal term are correct (F_+(1) = 1,
so the expression 2^−h(1+C₀J₀² log t)^N + (1+C₀t^−4000 log t)^N − 1 is the right quantity). (13): Kummer order a < min q,
valuation ±1, radicand log O(a t^13), discriminant log O(a³t^13), bound √U a^6 t^30, ∑_{a≤t^100} → √U t^730, over U/log U →
≤ t^−4000. OK, inherits KIT §7.2's uniform Hecke input (unsifted case only).

**§10 sifted case.** On sifted primes, local orders ≤ J₀ are 1 or 2. Decomposing by support T and using nonnegativity of each
G_T with density ≤ (C₀ log t) per coordinate is valid; Legendre (B_e/y) for nonsquare positive B_e, conductor ≤ 4∏q, is a
nonprincipal Dirichlet character. **But** the preceding sentence "Bound the total expectation over all the primes first …
then restrict and divide by the relative probability of the sieve" read literally divides by ρ^N = (log t)^{−2t^7}, which is
fatal; only the per-support division in the next paragraph works (Fix R2).

**Application.** Verified algebraically and numerically (below): with v=1, α=1, c² ≡ −1/d₀ mod k, G = x/d₀, u = d₀c,
k | p + 4Gu² = p(1+d₀c²) mod k, and gcd(u, x/G) = gcd(d₀c, d₀) = d₀ for **every** c in the class (no further condition on c).
Credit x = P_HOP·H_old. c ≤ polylog < opening minimum > p^{1/4−ε}. HOP §1 is unchanged between `8b49e6278` and `aa857fc3d`; the
§2 edit (P avoids divisors of p+1) does not affect the application. HOP's k = ab has all primes > U_HOP^γ > L³ ≫ t^100, and
k ≤ 4L^{2C_HOP}: the Dirichlet-only branch applies. m ≡ −1 mod 4g from Pq ≡ −1 mod 4g and |S| odd (units square to 1 mod 4,8).
c odd and coprime to g, so c | H and g | H. k′ ≡ 3 mod 4 for both g (p ≡ 1 mod 8 in all six classes; g = 2 ⇒ 8 | m+1 ⇒ H
even). x′ = HI, (I,b) = 1 (a common prime would divide p), credit H, debt b. Chain inequalities H_old > c > L^3000 > 2L^1000 > b.
OK. The CHARGE §3 minimality at k′ is inherited from DIRECT §1/KIT, not rechecked.

**§12.** DIRECT's exceptional proportion exp(−w^1.035) is indeed much larger than one class mod k (density ~L^−C), so DIRECT
cannot place B in a prescribed class; the "common pool" device is the genuine new step. The DIRECT §5 height limitation
(P₀q′ > 16c) is correctly identified as not addressed.

## 3. Independent toy replays (one process, <1 GB, ~20 s; scratch `mktemp -d`)

Script (sympy via `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`, `timeout 45`):
1. **Second lift (§9 Application / DIRECT §1):** 40 primes p ≈ 10^7 in the six hard classes, g ∈ {1,2}, 3 ≤ b < 400,
   P ∈ {1,3,5,7,15,21}, all odd subsets of prime factors q of (b²+4pg)/P with Pq ≡ −1 mod 4g: checked 4g | m+1, integrality of
   k′, k′ ≡ 3 mod 4, g | x′, k′ | p + 4gu′², exact credit H and debt b. **19,749 direct cases, 0 failures.**
2. **HOP small-gcd lift:** 10 primes, k ≡ 3 mod 4 up to 4000 coprime to px, d₀ | x, d₀ < 60, roots of k | 1+d₀c² and two
   lifts c + jk: k | p + 4Gu² and exact gcd d₀. **18,696 cases, 0 failures.**
3. **Sifted pool (S):** J = 20, dyad (2·10^6, 4·10^6]: pool fraction 0.115 of primes. max |μ_χ| over nonprincipal χ mod k:
   k=3: **1.000**, k=5: 0.334 (k ≤ J: biased, as the note's case split requires); k = 23, 29, 101, 103: ≤ 0.013. Consistent
   with §10's lemma and with the necessity of the unsifted law for non-rough k.

Not replayed: any minimality (CHARGE lock is asymptotic), any GRH-scale quantity, the fibre lemma, coverage of a real bank.

## 4. Critique and challenges

* **Strength of the bridge.** HOP's debt c is a free choice in a root class mod k; the theorem says "choose it among good
  receivers". So the bridge is engineered, not forced on an incoming minimum — the note says so (§9 "not a proof of two strict
  drops among minima"; Scope in §0). The middle node (x,c) is not a minimum at k, and the minimum at k can be much smaller
  and need not be covered. This is honest and the NULL triage is right.
* **Relation to HOP §6 (`aa857fc3d`).** HOP §6 already uses the same long lift at k with c a prescribed root class and then
  continues by partial drops (credit A from c). BACKBANK's novelty relative to it is a **whole** credit of c (c | H) into a
  KIT minimum. The note pins HOP at `8b49e6278` and does not mention §6 (Fix R3).
* **Inheritance.** The application is conditional on being in KIT §1's banks alternative (stated in §9, not in §0), and inherits
  unreviewed text: KIT §0 records that post-review edits to KIT §1 are unreviewed; HOP is "Review: pending" at `aa857fc3d`;
  DIRECT "Review: none". The §0 label lists the analytic inputs but not this review status (Fix R1).
* **Dirichlet-only claim.** Correct for the AP theorem given the bank (§10 sifted path, §11 Gram path). Note the bank itself
  rests on KIT §1/CUT proofs with Dirichlet GRH and the CHARGE lock; "given the bank" is the right phrase and is used.
* **Falsifier screens.** §12's last paragraph handles F1–F4 adequately for the bridge (AP statement alone insensitive;
  application uses split primes and coefficient 4). No prediction is made at the control inputs.

## 5. Required fixes

* **R1 (§0, Result/Label §§9–12).** Say explicitly: (i) the application holds in KIT §1's **banks** alternative only (the
  diffuse alternative is not excluded); (ii) it inherits KIT §1 text that is post-review-unreviewed per KIT §0, HOP (review
  pending) and DIRECT (no review); (iii) the CHARGE §3 minimality of (H,b) is inherited from DIRECT §1, not rechecked.
* **R2 (§10, sifted-case paragraph).** Replace "then restrict and divide by the relative probability of the sieve" by the
  per-support statement (density ≤ C₀ log t per coordinate on the support, cost (C₀ log t)^j), since dividing the joint
  expectation by ρ^N would be fatal.
* **R3 (§0 and §9 Application).** Update the HOP pin to `aa857fc3d` (or state that §1 is unchanged and the §2 edit is
  harmless) and add one sentence comparing with HOP §6, stating that the new contribution is the whole credit c | H.
* **R4 (§0 Review line).** Record reviews once collected.

Advisory: state numerical vacuity for §§9–12 (needs w^0.15 > ~1005); rename the colliding symbols in the Application paragraph
(t, a, d, U, C vs HOP and §1; N vs §1's N = p+64z²); "avoiding v" in the Application is vague (it is c ≡ 1 mod v by CRT with
modulus kv, which is still t^100-rough); log R is O_C(t^4).

## 6. Coverage

Checked: all of §§9–12 and the §0 additions line by line, with the parameter arithmetic above; interfaces to KIT §1, KIT §7.2
(as an input, statement only), HOP §§1–2 (both pins), DIRECT §§1–2, 5. Not checked: BACKBANK §§1–8 (outside this brief);
KIT/CUT bank construction; CHARGE §3; Hughes; the uniform Hecke explicit-formula source; GRH Lean reports; effectivity;
priority beyond the HOP §6 overlap.

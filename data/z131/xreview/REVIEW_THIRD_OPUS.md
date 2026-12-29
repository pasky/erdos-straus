# REVIEW — z131 THIRD at `a6b426195` (independent hostile cross-lab review, Opus)

Reviewed object: `notes/z131/THIRD.md` at `a6b426195` (137 lines; the only file that commit touches). Inputs read at the
pins THIRD gives: DENSE `265005188` §§1–4, COUNT `1aff9c7d1` §§1–3, FLIP `5adf09fca` §§2.2, 3.1 (F-only variant),
DUAL `08b2b42d6` §§1–3, CORREL `48288297a` §§1, 3–5 (and diff vs. its reviewed `7cd06b59e`), COVER `34d59edc1` §§1–3,
CHARGE `a0563abc2` §3. I checked the **statements** of the inputs and how THIRD uses them, not their proofs.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. The fixes are about labels, scope and interface wording.
Triage NULL and STATUS delta none: both agreed. This is not a CLAIMED proof of anything about ES. It gives a
log-power-dense set of starting debts with two strict whole-debt drops after a **rise** H→b, so the net change from H is
upward.

## 1. Structure as I reconstruct it

Chain (credit, debt): (1,H) → (H,b) → (bs,c) → (cj,h). The four labels are t, m=4H−1, n=4bs−1=Pq and N=4cj−1. The
coefficients are G=1,1,1,g, with g a squarefree product of M-primes of c.
1. **Supply (§2).** Pairs (b,s) with n=Pq: P is profiled at parameter a≈1, all its primes are split, q is a split prime,
   m | b²+4p is a launch prime, and n has a root c ∈ (X,1.25X). The count is ≥ X L^{−2η−τδ+o(1)}.
2. **Start multiplicity (§3, (5)).** The k-th moment of the number of admissible s per b is ≤ X L^{−k(η+τδ)}. So deleting
   b with ≥k multipliers costs O(XL^{−3}) pairs.
3. **Middle multiplicity (§3, (6)).** The pairs landing at any set E of c are ≤ L^{o(1)} Σ_E W(c).
4. **Exit (§4).** Off a set of ν-mass O(L^{−1.10δ}), every c has at least L^{.55} multipliers j with a full last lift.
   This uses the small-set estimate: μ(E) ≤ L^{−.56} implies ν(E) ≪ L^{−1.11δ}. The saving comes from
   H_a(z)−1 ≤ (1−2δ)D(z).
5. **Locks (§5).** CHARGE §3 at all four levels.

The bookkeeping closes: 1.02δ < 1.10δ < 1.11δ. That gives ≥ X L^{−1.03δ} surviving pairs, hence ≥ X L^{−1.03δ}/k
distinct b, which is ≥ X L^{−ε} because 2δ < ε.

## 2. Line-by-line checks (all passed unless flagged)

**Lift algebra (§5).** For R=4F−1 dividing z²+4pG, with G | F and u=(F/G)z, I get:
* x = F·V with RV = p+(F/G)z²;
* any prime dividing both V and z divides p, and z<p, so (V,z)=1;
* d=(u,x/G)=(F/G)(z,V)=F/G, so credit Gd=F and debt z;
* k ≡ 3 mod 4 because p≡1 mod 4 and R≡3 mod 4.

Level 1 needs tx₀ = p(t+1)/4 + H² and the condition (H,(t+1)/4)=1; both are as stated. At level 4, g | c gives g | cj and
G | x. N is coprime to c, so it is coprime to 4g.

**Lock inequalities (CHARGE (2)).**
* Levels 3 and 4: R_coef ≤ p^{.2+o(1)}, x/k ≈ label/4 ≤ p^{.05+o(1)}, debt ≤ p^{.05}, k ≥ p^{.95−o(1)}. The larger
  left side is p^{.1+.4+.2}=p^{.7}.
* Level 2: (Hb)² ≤ p^{.15} and x/k ≤ X^β. Level 1 is polylogarithmic.
* W>1 holds at every level.

**Necessity of (N/p)=−1.** For odd squarefree g | c and N=4cj−1 we have (g/N)=1 by reciprocity, since N≡−1 mod each prime
of g. Hence (−4pg/N) = −(N/p). This matches DUAL §1 "Use" and is why CORREL's negative sign is required.

**§2 supply.**
* Root choice: 4b₀s ≢ 1 at one of the two opposite roots, so the class of q is reduced modulo 4sm.
* q is coprime to 4s and m, because P's primes are ≥ L²⁰ > 4·2S and m > 4X^α.
* Count of q: (Xs/P)/(φ(4sm)L) ≥ X/(4PmL) after the split halving, using φ(4sm) ≤ 4sm. The q-interval ratio is
  7.6/6.4.
* GRH relative error for classes modulo 4smP (twisted by the character mod p): 4mP^{3/2}s^{1/2}L³/X^{1/2} = X^{β−1/2+o(1)}.
  This is correct, and it is exactly where β<1/2 is used.
* DENSE §4 hypotheses:
  * C = τa and DENSE's ε is THIRD's η;
  * λ = L^{−τaℓ+η/2}, and the arc length X/(4n) ≥ L^{−σ}/30.4 exceeds λ by L^{η/2}/30.4 → ∞;
  * Rλ = 2^{−K+O(1)}L^{η/2}, and K = ⌈1000/δ⌉ is fixed;
  * all denominators are ≥ L²⁰;
  * B=1, and U_r depends on q mod r through (P/r)q.
* Uniqueness: P and q are determined by n because q > exp(L^τ). The roots m number O_α(1).
* Σ_m 1/m ≍ log(β/α)/ℓ, summed over dyads of the DENSE §2 old-lock fraction with P=1.
* Σ_P 1/P = L^{τa(1−log a)−τaℓ}, and 1−δ = a(1−log a). Exponent: σ−1+τ(1−δ−aℓ) = −2η−τδ.

**§3 (5).**
* The k classes modulo each M-prime are distinct, since the primes exceed 2S.
* No-other-hit factor: L^{−kτ}.
* Stirling per block gives L^{−τδ−τaℓ} per multiplier, and S^k = L^{kσ}.
* The Bonferroni u-th term is ≤ (kτw·e/u)^u with u ≥ 10⁴kw, so it is negligible.
* CRT moduli are exp(O_k(w)L^τ) = p^{o(1)}.
* Losses: k(η+τδ) > 4 and 2S ≤ L give O(XL^{−3}).
* Arithmetic: σ−τ(δ+aℓ) = −η−τδ.

**§3 at c.**
* t₁ = ⌊w/√(log w)⌋. The discarded n number ≤ XS·L^{−(1−o(1))√(log w)}.
* binom(t₁+w/ℓ, t₁) = exp(O(w·log log w/√(log w))) = L^{o(1)}.
* q = X^{1+o(1)} and F(c) < 5p, so there are ≤ 20 such q.
* The ratio of the n-range is 2.375, so P lies in ≤ 2 dyads. (6) holds for arbitrary E.

**§4 small sets.**
* The identity H_a(z)−1 = D(z)−D(a)−D(z−a) holds, checked symbolically.
* The inequality ≤ (1−2δ)D(z) holds. On [a,2.1], D < .5 because D(2.1) = .45807. For z ≥ 2.1,
  inf D(z−1)/D(z) = .010569 is attained at z=2.1. That is far above 2δ.
* Replay (mpmath, 40 digits) at δ = 10⁻⁵, 10⁻⁶ and 10⁻⁹: the worst case is near z=1+a, with margin ≈ −0.23δ, negative
  as required. The condition δ<10⁻⁵ alone already secures the claim; "a sufficiently close to 1" adds nothing more.
* Saving: max(.56,I) − (1−2δ)I ≥ 1.12δ, attained at I=.56.
* D(.95) = .0012714, D_τ(v) ≥ D(v)−η, and the threshold .0012−δ/1000 > .001.

**§4 exit.**
* CORREL (4b) at ρ=.90 instead of .55: μ = L^{−D_τ(.9)} ≥ L^{−A} = L^{−1}.
  * The exceptional set is O(X/(|S|μ)) = X L^{−.57+D_τ(.9)+o(1)}, and .57 − D(.9) = .56482 > .564.
  * M ⊂ P₀ = (L^{19}, X^{1/w²}] eventually, because L^η ≫ w².
  * The bands lie inside M.
  * Nothing is imposed outside M, so ω_M(N) = ⌊.9w⌋.
* DUAL (2) at α=a, s=j ≤ L^{.57} ≤ L, u=⌊.9w⌋/w, v ≥ .95. The saving (.05)ℓ − .0011 − 2η = .03356.
  * Markov over j gives L^{−.0298}.
  * The survivors keep ≥ L^{.5646} ≥ L^{.55} values of j.
  * The +L^{−2} term is harmless after summing over j.
* COVER §2 hypotheses:
  * ρ=.9 ≤ 2;
  * γ=.615 < .9ℓ = .62383;
  * C=19 > 2ρℓ+γ+2 = 3.86;
  * K=2 covers j ≤ L^{.57}, and A=30;
  * M-exponents equal to one hold after the square deletion (cost L^{−18}).
* Window: N·L^{−.615} < 5XL^{−.045} < Y = XL^{−.02}, and (Y,2Y) ⊂ (1,c).
* ν-budget: L^{−1.11δ} + L^{−.001} + L^{−.029} + L^{−1} ≪ L^{−1.10δ}.

**Input parameter ranges.**

| input | requires | THIRD has |
|---|---|---|
| COUNT §2 | η ≤ 5·10⁻⁶, h ≤ 10⁻⁵ | η = δ/100 < 10⁻⁷, r ≤ δ/4000 |
| FLIP F-only | α ∈ [.5,1], h_i ≤ ε/2 | r ≤ δ/4000 = (δ/1000)/4 |
| DUAL | η ≤ .001, h_i ≤ .0005, α ∈ [.5,1] | all satisfied |
| CORREL | A = B = 1, S ⊂ [1,L] | j ≤ L^{.57} |

## 3. Stress points examined and their status

* **ε arbitrary.** This holds and is genuine. Every constant (a, τ, r, k, K, and DENSE's reserved K) is fixed once ε is
  fixed. The only structural requirement is that the μ-threshold exponent .56 exceed (1.02δ+tolerance)/(2δ) ≈ .51.
  CORREL's .5648 provides that, independently of δ. Nothing degrades as δ→0, apart from the non-effective onset.
* **Endpoint/profile conversion.** Pairs are converted to distinct b by the k-th moment (5), not by dividing by a root
  maximum. Pairs are converted to c by (6), at the same W that the small-set bound controls. Both conversions are sound.
  The total ν is ≤ L^{δ/1000+o(1)} (from Δ ≤ I), so the pairs are an L^{−1.02δ} share and the bad set an L^{−1.10δ}
  share. This is consistent.
* **Dependence on DENSE and COUNT.**
  * DENSE §4 is used *outside* its stated setting: there q runs in a progression modulo 4sm with m up to X^β, whereas
    DENSE used moduli p^{o(1)}. THIRD supplies the needed GRH equidistribution modulo 4smP. I re-derived it and agree.
  * DENSE §2's old-lock argument is applied with P=1 and m in dyads of (X^α, X^β), not 32X..64X. The moduli are still
    L^{O(1)}, so this is fine.
  * COUNT (4) does not depend on a, so it can be reused at a≈1.
* **Marker restrictions (CORREL).**
  * The K bands and the Q-prime condition are extra restrictions. They only lower the counted j by a fixed constant and
    are absorbed by −.0002.
  * The bands lie in M. The CORREL tests use only P₀ ⊃ M.
  * Changes since CORREL's reviewed `7cd06b59e`: (4b) was added (032665d07) and the collision cutoff was corrected to
    L^{10A+9}. Both are consistent with THIRD's use. THIRD extends (4b) from .55 to .90 itself (see R1).
* **Denominator and multiplier constraints.**
  * s ≤ 2S ≤ L^{.694} < L²⁰. P, m and q are pairwise coprime to 4s and to each other.
  * j ≤ L^{.57}. N is coprime to c, to j and to g.
  * D=1 in COVER.
  * All labels are 3 mod 4 and lie in (0,p).
  * No hidden condition was found on q mod m beyond the reduced class.

## 4. Required fixes (by location)

* **R1 (§0 Label and §1 Inputs).** State explicitly which inputs are used in adapted form, and give the one-line
  justifications:
  * CORREL (4b) at ρ=.90 rather than .55, with μ ≥ L^{−1} and exceptional mass X L^{−.5648+o(1)};
  * DENSE §4 in a q-progression of modulus 4smP ≤ X^{β+o(1)};
  * DENSE §2's old lock with P=1 on (X^α,X^β);
  * FLIP F-only at α=a≈1 with tolerance δ/1000;
  * DUAL (2) at α=a, u=⌊.9w⌋/w, s=j;
  * COUNT (4) with B=1 and a≈1.
* **R2 (§1, links).** At `a6b426195`, DUAL.md, CORREL.md, FLIP.md and HARMONIC.md are not in the tree. Add "links
  resolve upon integration", as COUNT does. Record that the pinned DUAL, CORREL and FLIP texts carry "Review: none" at
  those commits; their cross-lab reviews are recorded in later §0 blocks.
* **R3 (§0 Result).** "The first transfer uses coefficient 1" is ambiguous, since there are three transfers. Say instead
  that the b→c drop uses G=1 (no correction) and that only the final c→h lift uses a correction g | c.
* **R4 (§2).** Make the count explicit: ≫ X/(4PmL) per (s,P,m) using φ(4sm) ≤ 4sm, then sum with Σ_m 1/m ≫_{α,β} 1. Write
  (4) as X L^{−2η−τδ+o(1)}.
* **R5 (§4 Exit).** Display the CORREL arithmetic (|S|μ = L^{.57−D_τ(.9)+o(1)}, margin .0008 over .564) and the
  M ⊂ P₀ check (L^η ≫ w²).
* **R6 (§5 last paragraph).** Label it Assessment. It is speculation about a third drop and intersection with COUNT §4.
* **R7 (§0 Review).** Record this review.
* Optional: add a sentence that the result is numerically vacuous. Several steps need L^η = L^{δ/100} to dominate w² and
  fixed constants.

## 5. Coverage

**Checked by hand:** all of THIRD (§§0–5), every displayed inequality and exponent, and the interfaces listed in §2.
**Replayed** (in a scratch mktemp directory, not committed):
* constants by mpmath at 40 digits: D(.9), D(.95), D(2.1), D_τ, the infimum ratio, the margins, and the (1−2δ) inequality
  on grids at δ = 10⁻⁵, 10⁻⁶ and 10⁻⁹;
* 795 random toy lifts at p ≈ 10¹¹–10¹² in the six classes, with random g | c. All credit and debt identities held; 507
  of them also had 0<k<p, and the rest failed only on the size of k;
* 3,000 checks of the Jacobi necessity (−4pg/N) = −(N/p);
* 500 level-1 gcd checks.

**Not checked:**
* the proofs of DENSE, COUNT, FLIP, DUAL, CORREL (including the Hughes adaptation) and COVER;
* the CHARGE §3 lock proof;
* GRH itself;
* brute-force unrestricted minima (toy sizes violate the lock ranges);
* any asymptotic or numerical realization;
* priority.

# REVIEW — z133 COLLISION §§2–3 (delta `c32372b92..9b6622aec`, plus patch `d6758f259`)

Reviewer: Claude Opus (Pi side agent z133-rcollisionc), independent hostile cross-lab review of Astra work.
Object: `notes/z133/COLLISION.md` at `9b6622aec` (adds §0 second Result/Label line, §2 "Composite multipliers and rough labels", §3 "Tilt the cutoff using the actual mass") and the one-line patch `d6758f259` (lock condition for nonsquarefree g). The delta touches only the note; no scripts or data were added.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, no major flaw. The §2 counting extension and the §3 envelope (6) are correct at line/exponent level relative to the cited inputs. The `d6758f259` lock patch is correct and necessary. The required fixes are scope/form: the §0 summary omits the new lock condition, and it misdescribes how (6) compares with (2).
Triage agreed: **NULL** (partial transfer / method extension). STATUS delta: none.

## 1. Coverage

Checked line by line:
* §0 second Result/Label line; all of §2 (statement, both proof bullets, the rough-q discards, the τ-moment charge, the q count); all of §3 (statement, the profile deletion, the Jensen chain, the factorial-moment deletion, the diagonalisation in ε).
* The `d6758f259` normalisation against [CHARGE](../../../notes/z129/CHARGE.md) §3 (the unrestricted lock with squarefree g).
* Interfaces: SMOOTH §3 (AP refinement for arbitrary D ≤ L; statement and proof re-read), HUB §3 (the j-fold profile bullet and (3)), TAIL §4 (origin of .58046), REACH §2 (the packing/τ-moment template).

Taken at their interfaces and **not** re-proved: SMOOTH §3's matrix moment, which already has internal Opus reviews A/B/E. I re-derived its Smith-normal-form image bound and its summation by parts, but not MESH §§3–4. I also did not re-prove HUB §3's j-profile estimate, the GRH twist masses, TAIL §2's partition, or COLLISION §1 beyond what §§2–3 reuse. No asymptotic verification was done, and nothing was checked for priority.

Replays, all done in a `mktemp -d` scratch directory (single process, `ulimit -v 2000000`, under 90 s):
* the numerics for B, D, y_θ and (2) against (6) (§4 below);
* a toy brute-force of the lock normalisation (§3 below).

## 2. §2 composite r, shared factors, rough q: verified points

1. **(4) for composite r.** The prime-field root bound of HUB §3 (at most n! classes per pivot) does fail for composite r: the d-th roots can number up to (n!)^{ω(r)}, which is far above L^{o(1)}. So switching to SMOOTH §3 is genuinely needed, and it is valid.
   * SMOOTH §3 is stated for any D ≤ L. Here r | s ≤ L, and the primes are ≥ L^{10⁹} ≫ r², which Brun–Titchmarsh needs.
   * Choosing the prime l | φ(r) that minimises the rank costs O(w) fields, since ω(φ(r)) ≤ log₂L.
   * On each primary factor ℤ/ℓ^e, the image has size ≥ ℓ^{e·rank_ℓ} ≥ ℓ^{eκ}. This is Smith normal form: the number of invariant factors prime to ℓ equals the rank mod ℓ. So the admissible fraction is ≤ φ(r)^{−κ}.
   * The pivots are F_l-independent, hence real-independent, so the n!-interval cofactor argument is unchanged. Summation by parts gives κ(Δ+h).
   * φ(r) = r/O(log w) = L^{α+o(1)}. Hence R_g(c) ≤ L^{max(0,Δ−α)+o(1)}.
   * The unit class −1/(Aq) mod r is legitimate: n ≡ −1 mod r, so PAq is prime to r.
   * Transfer from the independent model to V is by termwise CRT. The lists have O(w) primes, each ≤ exp(L/exp(w^.98)), so the moduli are p^{o(1)} and the total rounding is X^{o(1)}. This is accepted. Note that SMOOTH §3 itself asserts (6) only in the model, so §2 is the place that makes the actual-interval claim (see fix F4).
2. **Shared factors and nonsquarefree g.**
   * Each g has L^{o(1)} pairs (r,d), because d determines r. The number of g is still L^{α+o(1)}, and g < L because α + .1 < .9.
   * At medium primes the roots stay simple and at most 2.
   * The twist (−pg/·) = (−pg₁/·)·χ₀ is still ramified at p.
   * The disjoint-root comparison needs only 4p(g−g′) to be a unit at medium primes.
   * The arithmetic transfer (k integral, x = bsV′, credit bs, debt c) re-derives verbatim for any g | bs.
3. **Rough q.** Every medium and band prime is < Z₀ = X^{1/w²}, since exp(L/exp(w^.98)) ≪ X^{1/w²}. So the primes > Z₀ dividing n are exactly the primes of q.
   * The n-discard with m = ⌊w/√log w⌋ costs ≤ 8XL(2e·log w/m)^m = X·L^{1−√log w(1−o(1))}. ✓
   * In the (c,g)-discard, at most 88 primes > X^{1/4} occur. The greedy blocks number ≤ 89, so some block has Ω ≥ (100w−88)/89 ≥ w. Roots mod ℓ^e are simple, since ℓ > Z₀ and ℓ ∤ 2pg. Hence the Euler-product bound A₀^{−w}·w^{O(A₀)} holds, which is O_C(L^{−C}). ✓
   * The τ second moment uses the Landreau-type packing of REACH §2. The constant C_* ≈ 2^{181} is huge but absolute, and the discard exponent C is free, so Cauchy pays. ✓
   * After both discards the q count is Σ_{j≤m} binom(100w,j)² ≤ exp(O(w·log log w/√log w)) = L^{o(1)}. ✓
   * The later §1/§3 charges of O(XL^{−100}) exceptional c go through the PA moment (XL^{6+o(1)}), not C_*, so the order of the discards is consistent.
4. **Lock patch `d6758f259`: correct and necessary.** Write g = g₁a₁². Then gu² = g₁(a₁u)², and CHARGE §3 needs squarefree g₁. With U = a₁u we get (U, x/g₁) = a₁(bs/g)(c, a₁V′) = a₁(bs/g)(c,a₁), using (c,V′) = 1, so W = c/(c,a₁). The size conditions (2) are unchanged because R = gu² is unchanged.
   * **Toy replay:**
     * p = 10009, g = 9, bs = 9, c = 6: the displayed lift has debt 6, and the normalised (G,U) = (1,3u) has debt 2 = c/(c,a₁).
     * p = 10009, g = 18, c = 12: 12 against 4.
     * p = 10037, g = 18, c = 51: 51 against 17.
   * In these toys the brute-force minimum over G | x, u < 3000, T ∈ {1,p} is even smaller. This is expected, because CHARGE (2) fails at toy p.
   * So without (c,a₁) = 1 the §2 family's "debt c" is false. Restricting to the subfamily does not affect the counting upper bounds.
   * §1 itself is unaffected: r is prime and d is squarefree and prime to r, so g is squarefree.

## 3. §3 envelope (6): verified points

* B(y) = D(y+1) − D(y), with B′ = log(1+1/y) and B″ = −1/(y(y+1)) < 0. On the maximizing prefix, I − Δ = Σ_prefix h(D(a) + D(t−a)) + Σ_rest h·D(t) ≥ ∫D(y) after setting y = 1 (where D = 0) off the prefix. Filling with B(1) = .386 > 0 only enlarges ∫B.
* The a → 1 error is ≤ δ·log(1+y/a), with δ ≤ 1/(hw) ≈ w^{−.9} and y ≤ 100/h ≈ 100w^{.1}. This is o(1) uniformly. ✓
* Jensen for B (concave) and for D (convex), together with monotonicity of B, give Δ ≤ B(y_θ) + o(1), including the case ∫y < 1. ✓
* Mass on a heavy profile: L^{α}·XL^{−I}·L^{Δ−α} = XL^{Δ−I}. So deleting profiles with I − Δ > θ + τ is o(M) once τ → 0 slowly. ✓
* The j-th factorial moment of N_t is ≤ L^{jα}·XL^{−jI} ≤ XL^{o(1)}, since I ≥ Δ > α. Markov with j > 200/ε gives XL^{−200+o(1)}. The charge goes via the PA moment, and the ε = 1/k diagonalisation is standard. ✓ Then ΣR² ≤ (max R)·M gives (6). ✓
* **Independent identity.** The constant .58046 is exactly max_y (B(y) − D(y)), attained at y = φ (golden ratio). Replay: 0.5804576 at θ* = D(φ) = 0.160583. This matches TAIL §4's maximiser t = (3+√5)/2 = 1 + φ.
* Consequently M·L^{B(y_θ)−α} = X·L^{B(y_θ)−D(y_θ)−α} ≤ X·L^{.58046−α} for **every** θ, with equality only at θ = θ*. So (6) is never worse than (2) and is strictly better on **both** sides of θ*, not only "in the high-input-cost regime".

Replay of the exponents (the optimum for (2) is at α = (.58046+θ)/2, the optimum for (6) at α = B(y_θ)/2):

| θ | y_θ | B(y_θ) | best (2) | best (6) | (2) at α=.357 | (6) at α=.357 |
|---|---|---|---|---|---|---|
| 0 | 1 | .38629 | .29023 | .19315 | .357 | .357 |
| .134 | 1.56065 | .71303 | .22323 | .22252 | .22346 | .22300 |
| .1606 | 1.61807 | .74106 | .20993 | .20993 | .22346 | .22346 |
| .3 | 1.86919 | .85502 | .14023 | .12751 | .22346 | .19802 |

So at the §0 headline cost .134 the gain is only about .001 in the exponent. Every α = B(y_θ)/2 < B(e)/2 ≈ .58 respects α < .8.

## 4. Required fixes (by location)

* **F1 (§0 second Result/Label line; required).** The line still reads "keep arbitrary composite multiplier factors … and the same bounds". After `d6758f259` this holds only for the **counting** conclusions. The transfer to an unrestricted-minimum lift at debt c additionally needs g squarefree or (c,a₁) = 1, where g = g₁a₁². State this in §0. As written, the line implies that the §2 family supplies locked lifts unconditionally.
* **F2 (§0 and §3 statement; required wording).** Replace "(6) improves (2) in the high-input-cost regime" and "when the worst profile there would contribute too little mass" with the exact relation:
  * .58046 = max_y (B − D), attained at y = φ.
  * Hence (6) ≤ (2) for all θ ∈ [0,1), with equality only at θ* = D(φ) ≈ .16058, and strict improvement on both sides.
  * The mechanism is the same on both sides: a profile with I − Δ > θ carries o(M) mass relative to M.
  * Add the honest headline figure: at θ = .134, (6) gives exponent .22300 at α = .357, or .22252 at α ≈ .3565, against .22346 from (2). The change is negligible for TAIL (10).
* **F3 (§3 and §0; required scope).** Say explicitly that the new deletion is **relative**, o(M), and depends on M through the tolerance, whereas the §1 deletions are absolute, O(XL^{−10}). Any downstream payment that must account for every unit has to tolerate losing an o(1) fraction.

## 5. Recommended fixes (minor)

* **F4 (§2 Label).** Add REACH §2 (packing / τ-moment template, "as in") and CHARGE §3 (the squarefree normalisation) to the PROVED-relative list. Replace "PNT" by Mertens/Brun–Titchmarsh unless PNT is actually used. Note that SMOOTH §3 is asserted there only in the independent model, and that the V-transfer is the CRT sentence in §2.
* **F5 (§2, Jacobi remark).** "The displayed Jacobi-sign interpretation" has no display in §§1–2. Point to screen F2.
* **F6 (§0 Review line).** Record this review's scope once it is integrated.
* **F7 (optional, §3).** The restriction θ < 1 is not used. It only keeps y_θ < e, so either drop it or say why it is there.

## 6. Falsifier and scope screens

* F1–F4 are unaffected: everything is at fixed prime p, and everything is an upper bound for repeats.
* Even r is handled correctly: 2 | g forces n ≡ 7 mod 8, so (2/n) = 1.
* There is no positive supply claim and no statement about ES.
* Overlap with earlier pins: the rough-part packing duplicates the REACH §2 / COSINE (7) technique, and the composite-modulus AP bound is SMOOTH §3. Both are cited, so the new content is their combination in the pooled COLLISION setting and the envelope (6). No priority issue within the repository.

# Hostile cross-lab review of z131 DUAL (`43e4c4382`) — Opus (reviewer B)

Object: `git show 43e4c4382:notes/z131/DUAL.md` (114 lines, the only file in `a0563abc2..43e4c4382`; no scripts or data).
Dependencies checked: FLIP §3.1 "Uniform variant (F only)" at `56f6ae5e3` (including the 3-line diff that introduced it) and DENSE §1 at `76f61b8d4`.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor and about form and interface. I found no gap in the rank reduction, the counting or the exponent arithmetic. **Triage NULL** (partial descent input) is agreed, with STATUS delta none. No proof of ES is claimed, and nothing here bears on one.

## 1. Line-by-line check of the main deductions

**"Use" paragraph (sign hyperplane).**
* For odd r | bs, n = 4bs−1 ≡ 3 mod 4 and n ≡ −1 mod r. Hence (r/n) = (−1/r)(n/r) = (−n/r) = 1. ✓
* If 2 | bs, then n ≡ 7 mod 8, so (2/n) = 1. ✓
* (r/n) = 1 means exactly that the column of r is orthogonal to v = (v_l(n) mod 2). ✓
* v ≠ 0 because n ≡ 3 mod 4 is not a square. ✓
* (−p/n) = (−1/n)(p/n) = −(n/p). This uses **p ≡ 1 mod 4**, which is implicit in the "six Mordell classes" (all ≡ 1 mod 8) but never stated (Fix 1).
* Necessity of (n/p) = −1 holds for any g coprime to n. Sufficiency follows from span = v^⊥ plus Hensel at odd l, where −pg is a unit because (b,n) = 1 and p ∤ n (n < p).
* Brute-force replay: 1200 random (p ≡ Mordell mod 840, b ≤ 3000, s ≤ 12), all g | rad(bs).
  * (r/n) = 1 held at every r | bs.
  * (−p/n) = −(n/p) held in every case.
  * No case had a g with −pg a square at every l | n while (n/p) = +1.

**§3 reduction to (4).**
* C ⊊ v^⊥ ⇒ C^⊥ ⊋ {0,v}, so some δ ∉ {0,v} annihilates the undeleted columns. ✓
* δ ↔ squarefree d | n with d ≠ 1 and d ≠ the squarefree part of n. ✓
* (r/n/d) = (r/n)(r/d) = (r/d): multiplicativity in the denominator; no coprimality needed. ✓
* n/d square ⇔ δ ≡ v, so f = min(d, n/d) is a nonsquare and (·/f) is nonprincipal. ✓
* f ≤ √n < √(8Xs). ✓
* Prime-power n (ω(n) = 1, odd exponent) gives v^⊥ = {0} and is never bad, which is consistent.

**Progression length.** f | n gives one class mod Bf, of length X/(Bf) ≥ p^{.025−o(1)}/L^{1.5}. The extra Bonferroni moduli are p^{o(1)}, because w·L^τ = o(L) for fixed η > 0. Rounding per f is p^{o(1)}B/X, and summed over f ≤ p^{.025+o(1)} this is p^{−.025+o(1)}. ✓ The claimed advantage over FLIP §4.2 is correct: n is linear in b, so no arc or two-factor trick is needed.

**Local masses.**
* b± each have h_i w/2 + o(w). The GRH sum ∑_{r>L²⁰} χ(r)/r = O(L^{−10} log²(p²L²⁰)) = O(L^{−8}), uniformly for the moduli f ≤ p^{.03} and 4p. ✓
* The n-hit has mass 1/r, since r ∤ 4s and M ∩ [1,L] = ∅. ✓
* The F-hit has mass (1+(−p/r))/r. ✓
* Overlaps:
  * b∧n is impossible.
  * b∧F forces r | 4p, which lies outside M.
  * n∧F forces r | 1+64ps². Re-derived: b ≡ (4s)^{−1} and b² ≡ −4p ⇒ 1 ≡ −64ps². ✓
* Union mass 3τw + o(w). The lower cutoff loses O(log w) per list, which is L^{o(1)}. ✓

**(5) and the Bonferroni rule.**
* Upper Bonferroni is truncated at an even order. ✓
* The first omitted sum is ≤ (4w)^a/a! at a ≈ 10⁴w, which is L^{−huge}. ✓
* The listed primes remove ≤ O(w)L^{−20} of mass. ✓
* Deletion cost: ∑_{i≤10⁻⁶w} C(k,i) with k ≤ 100w is L^{1.95·10⁻⁵+o(1)} ≤ L^{.0001}. Replayed. ✓
* f-harmonic sum: the off-M Euler product is ≈ 20w·.025L^{η} = L^{η+o(1)}, and the M-part is ≤ (τw)^j/j!. ✓
* The convolution gives (2τw)^m/m!: a cost of 2^m, not L. ✓

**Stirling → (2).**
* b-part: L^{−τ}(τw/2)^k/k! ≤ L^{−D_τ(v)−vℓ}.
* n-part: L^{−τ}(2τw)^m/m! ≤ L^{−D_τ(u)+uℓ}.
* F-part: L^{−∑h_iD(t_i)}.
* Re-derived by hand; the signs of the ±(v−u)ℓ terms match (2). ✓

**§2, paying W (the concentration step, checked in full).**
* The identity H(t,a) − 1 − D(t) = −D(t−a) − D(a) was verified symbolically and numerically, including the endpoint t = a, where 0 log 0 = 0 and D(0) = 1.
* Since D ≥ 0, every prefix sum in FLIP's Δ_F is ≤ ∑h_iD(t_i). So (3) follows from FLIP's variant with ε = .001 ⇒ h_i ≤ .0005 (as assumed), A₀ = 100, B ≤ L and η ≤ .01. ✓
* I re-checked the FLIP §3.1 variant itself:
  * Row-determination by d_i+1 coordinates, given the fixed column space.
  * Pivot box from a nonsingular integral minor.
  * Pivot harmonic weight O(L^{−(lower block endpoint)}) via Chebyshev in a bounded log-interval.
  * Variable-width charge ∑(d_i−d_{i+1})∑_{j<i}h_j = ∑h_j d_{j+1} ≥ ∑h_jd_j − q max h.
  * Summation by parts ∑d_i(e_i−h_i) ≤ qΔ.
  * ∑e_i ≤ ℓ·ω_M(F)/w ≤ Cℓ.
  * Markov at L^{Δ+ε} gives L^{200+C−qε/2}.
  
  It is sound for F alone. It needs only CRT upper bounds; there is no arc and no GRH.
* Second moment of W is L^{6τ+o(1)}: three membership choices at ≤ 2/r each, and an lcm of p^{o(1)}. ✓
* Cauchy–Schwarz then gives (L^{−100}·L^6)^{1/2} and (L^{−19}·L^6)^{1/2}, both ≤ L^{−2}. ✓
* ω_M > 100w costs (2e/100)^{100w} = L^{−291}. ✓

**§4 margin.**
* min_v [D_τ(v) + vℓ] = τ/2, attained at v = τ/2 (convex). ✓
* D_τ(u) − D(u) = −η − u log(1−η) ≥ −η. ✓
* D(u) − uℓ is decreasing on [0,2]. ✓
* D(.551) ≥ D(.55) − .0006. ✓
* Numerics: D(.55) = .12119, and the claimed lower bound evaluates to .23507 > D(.55) + .11 = .23119 (slack .0039). The exact grid minimum of the (2) saving over u ≤ .551, v ∈ [0,3), at η = .001, is .23562. ✓
* The additive L^{−2} is absorbed because D(.55) + .11 < 2. ✓

## 2. Challenges and where the note is weaker than it reads

1. **The margin is only against an upper-bound scale, not against an actual low-profile supply.**
   * Typical F has W ≥ 1, so the total normalized W mass is L^{o(1)}. The low-profile set alone has mass about L^{−D_τ(.551)} ≈ L^{−.121}.
   * DENSE arrivals carry L^{−η−(1−η)D(.6)} ≈ L^{−.094}. If arrivals and the n-profile were independent (unproved), low-profile arrivals would weigh about L^{−.214}.
   * The bad bound L^{−.231} would therefore beat them by only about **L^{−.017+O(η)}**, before any requirement that (n/p) = −1.
   * The note says that the needed supply is missing (§4 last paragraph). It should state this thin heuristic margin explicitly, so that downstream lanes do not read "−.11" as the usable gap (Fix 4).
2. "In particular the bound is at the same weight as DENSE" is true only of the normalization (W and B/X). DENSE gives no lower bound on the profile ω_M(n) ≤ .551w (Fix 4).
3. The FLIP moment does not capture the true W deficit: Δ_F ≥ 0 via the empty prefix. So (3) is essentially the best this route allows, and the F-profile is pure bookkeeping, cancelling exactly. This is not an error.
4. **Scope is honest.**
   * It bounds pairs (b,s) at fixed s.
   * It gives no simultaneous rank at every s and no negative bit.
   * It gives no short root or tied divisor, and makes no ES claim.
   * The falsifier screens F1–F4 are appropriate: a positive-sign test at odd squares predicts nothing.

## 3. Required fixes (by location)

1. **"Use" paragraph:** state p ≡ 1 mod 4 (Mordell classes) where (−p/n) = −(n/p) is used.
2. **§0 Result:** write "exceptional pairs (b,s)", and define log₂p = log log p = w (it could be read as a base-2 logarithm).
3. **§1 / interface:** say that applying this to DENSE requires its N ≥ 2000(1−η) equal blocks (h_i ≤ .0005), and that η ≤ .001 is stricter than DENSE's η ≤ .005.
4. **§4 closing paragraph:** add the heuristic comparison of §2.1 above. The unproved low-profile arrival weight is about L^{−.214}, against a bad bound of L^{−.231}, a margin of about L^{−.017}. Also say that "same weight" means the same normalization only.
5. **Label:** add Cauchy–Schwarz, partial summation and (through FLIP) Markov to the list. Optionally write O(L/w) for the primes of 1+64ps² in M.

## 4. Coverage

**Checked by hand:**
* All of DUAL §§0–4.
* FLIP §3.1, including the F-only variant and its diff.
* DENSE §1 parameters and theorem (1), for the interface only.

**Replayed** (one process, < 90 s, ulimit 2 GB, mktemp scratch):
* the margin numerics and the grid minimum;
* the entropy identity;
* the deletion exponent;
* the brute-force sign-hyperplane and necessity test (1200 cases).

**Not checked:**
* the proofs of DENSE §§2–3 and FLIP §§2, 4–5 (not used by DUAL);
* the GRH prime-character estimate, beyond its standard form;
* the z84 Lean report;
* HEIR/SIGN, except for HEIR §3's linear-algebra statement;
* any downstream use;
* uniformity constants for "sufficiently large p" (DUAL claims no effective onset).

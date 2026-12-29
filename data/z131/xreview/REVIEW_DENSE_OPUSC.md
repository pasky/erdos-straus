# Hostile cross-lab review — z131 DENSE §4 (at `c86bc08d7`)

Reviewer: Claude Opus (side agent z131-rdensec), reviewing Astra work. Scope: **only the §4 extension** (variable
profiles, the new random-translation root argument, prescribed progression `b≡v mod B`, enlarged first debt Z) plus the
new §0 `Result (§4)` and the changed Label line. §§1–3 were reviewed earlier and were re-read only where §4 calls them.
Compared against the director's COVER §1 at `d0f247406`.

**Verdict: ACCEPT-WITH-FIXES** (only form fixes; I found no mathematical gap in §4). **Triage: NULL** (partial descent
input), as the note proposes. STATUS delta none: agreed. No CLAIMED proof of ES, no major flaw.

## 1. Line-by-line check of the §4 proof

1. **Root structure (CRT).** With `b=v+Bz`, `z≡(β−v)B⁻¹ mod m` for each root β of `β²≡−4p mod m`. The CRT expansion gives
   `z/m ≡ Σ_r [(β_r−v)·inv(B(P/r)q)]_r/r + (q-term) mod 1`. Switching `β_r=−u_r → +u_r` adds exactly
   `U_r=[2u_r·inv(B(P/r)q)]_r/r`. So for a fixed orientation at q the 2^J values of z/m are a translate of the subset sums
   of the U_r. **Correct.** `(B,m)=1` holds because B ≤ L^0.7 < L^20 < every prime of P and q. `u_r≠0` because r∤4p,
   so U_r is a nonzero grid point. Uniform units q mod P give independent U_r, uniform on the nonzero points. **Correct.**
   Distinct sign patterns give distinct circle points (each `U_r≢0` has a distinct prime denominator). **Correct.**
   *Replayed* (exact rationals): 40 random toy instances with three primes in P, a prime q, B∈{1,6,12,35} and random v.
   In all 40 the z/m set equals a translate of the subset sums. 0 failures.
2. **Second moment.** `∫A=λ` exactly. In `∫A² = R⁻² Σ_{S,S′} (λ−‖s_S−s_S′‖)⁺` the diagonal gives λ/R. For S≠S′, condition
   on everything except one variable of SΔS′. Then the difference is `±U_r+const`, uniform on a punctured translated
   grid. A Riemann sum of a tent of width 2λ gives `rλ²+O(λ)`, so the mean is `λ²+O(λ/r)`. Hence
   `E∫(A−λ)² ≤ λ/R+O(λL^{-20})`. **Correct.** By Chebyshev the bad set {A<λ/2} has mean measure
   `≤4/(λR)+O(L^{-20}/λ)=O_K(L^{-ε/2})`, since `λR≍2^{−K−O(N)}L^{ε/2}` (I checked that `2^J=2^{Cw−O_N(1)}`). Markov at
   threshold L^{-ε/4} holds. A is a step function with 2R jumps (at s_S−λ and s_S), so the bad set has O(R) components.
   **Correct.** *Replayed* by Monte Carlo: 10 variables, primes in [2000,20000], λ∈{.003,.01,.03}, 30 samples each. The
   mean `∫(A−λ)²` was 2.67e-6, 1.06e-5 and 2.97e-5, against λ/R + λ/r_min = 4.4e-6, 1.5e-5 and 4.4e-5. The bad-set
   measure was always below the Chebyshev bound.
3. **Reserved shifts.** A union of n intervals of total measure μ contains at most `rμ+n` points of (1/r)ℤ. So
   `P(t−U_r∈bad) ≤ μ(1+O(1/r))+O(R/r)`. R ≤ L^{0.7} and r > L^{20} make the error L^{-19}. The K reserved variables are
   independent of the first sample and of each other, so the bound raised to the K-th power is legitimate. Against
   `O(1/λ) ≤ L^{0.7}` grid points, `Kε/4 ≥ 2.5` wins. Every arc of length 3λ contains a grid arc (t,t+λ) with mesh λ/2.
   Including the good reserved singleton gives `≥Rλ/2` subset sums of all J variables (the other reserved variables are
   fixed off). The packing works because `T/λ ≥ L^{ε/2}/64 → ∞`. **Correct.**
4. **Transfer to primes q.** The bad event is a union of classes mod P. GRH gives a per-class relative error
   `φ(P)L³/√Q = p^{-.025+o(1)}`, because `log P ≤ JL^{1−η}=o(L)` and `Q=p^{.05+o(1)}` uniformly for `Z ≤ L^{0.7}`. The
   (2)-set has positive proportion c independent of P, Z, B and v, because the (2) conditions are classes mod
   `4t·rad((t+1)/4)`, coprime to P. The intersection is therefore ≥ c−o(1) **without** needing joint equidistribution.
   **Correct.**
5. **Arc.** `((X−v)/(Bm),(2X−v)/(Bm)) ⊂ (0,1)` since v < B ≤ X and 2X < m. Its length is `X/(Bm) ≥ 1/(64BZ)`.
   **Correct.** The arc depends on q, but the property holds for every arc at once and is invariant under translation and
   negation. **Correct.**
6. **Levels and locks with larger H, m.** I checked against CHARGE §3 (2) at `a0563abc2` directly, not via the note's
   summary.
   * Second level: `p=k₁m−4R`, R=H²b², D=H, W=b. The first left side is `≍Z²p^{.2}`; the second is
     `≍Z⁶p^{.7}+Z⁴p^{.5}`; the right side is `k₁≍p^{.95}/Z`.
   * First level: R=H², W=H, `x₀/k₀≍t`, so the left sides are `p^{.1+o(1)}` and `p^{.4+o(1)}`.
   * With `Z=p^{o(1)}` both conditions of (2) hold. W>1 holds. `H/b>4Z` holds because H>8ZX and b<2X. **Correct.**

   *Replayed* the identities on random toy data with no size restriction:
   * 735 cases of `m|F(b)`, H=(m+1)/4. All gave `m|p+4H²b²`, k₁≡3 mod 4, x₁=H·I with `I=(p+Hb²)/m`, (I,b)=1 and
     (Hb,x₁)=H.
   * 1118 cases of `t≡3 mod 8`, `t|p+4H²`, `(H,(t+1)/4)=1`. All gave k₀≡3 mod 4, `tx₀=p(t+1)/4+H²` and (H,x₀)=1.

   0 failures.
7. **Pooling and the weight.** For each b there are O(1) primes q ≥ p^{.05−o(1)} dividing F(b) < 5p. For fixed q the P's
   lie in the dyad (32ZX/q, 64ZX/q], so their number is ≤ W(b), and W does not depend on Z. One orientation and one t
   are fixed per q. The count is `(ZX/(PL))·2^J/(BZ)`, and Z cancels. **Correct.**
8. **Entropy.** `(h_iw)^{j_i}/j_i!` with `j_i=⌊a_ih_iw⌋` gives `exp(a_ih_iw(1−log a_i)+O(log w))`. Since
   `a(1−log a)=1−D(a)`, the sum `Σh_i(1−D(a_i))=1−E`. The first-block cutoff loss is `log w+log 20 = o(w)`, and only the
   first block is affected, since the widths are fixed. Repeated primes contribute o(1). **Correct.** D(.6)=.0935046.

**Absolute powers.** The range `BZ ≤ L^{C log 2−ε}` matches the root entropy: 2^J = L^{C log 2+o(1)}, with C ≤ 1−η, so
the exponent is at most ≈0.69. The loss L^{−E} is an honest absolute L-power, uniform in B, Z and v (all bounds above
are uniform). These are polylog powers, not p-powers, and the note claims nothing more.

**Arbitrary AP.** This is verified. There is no hidden coprimality requirement:
* (B,m)=1 is automatic.
* (I,b)=1 holds for every b < p.
* No condition on b mod t enters.
* v=0 and gcd(v,B)>1 are both fine.

(4) with Z=1, v=0 and a_i=.6 recovers (1) in a strictly larger B range (.414 > .15).

**COVER comparison.** COVER §1 proves *hitting* every arc of length L^{-γ}, γ<ρ log 2, using Cauchy–Davenport growth with
exception O(L^{−A}). DENSE §4 proves *counting* (≫2^J T points per arc) using a second moment plus K reserved shifts,
with exception only L^{−ε/4}·O(1) = o(1). That is all DENSE needs, because it averages over q. The two arguments are
independent and consistent, and DENSE does not rely on COVER: it is cited only as "compare". DENSE's argument is the
simpler one and also gives density.

## 2. Substantive challenge: what (4) does and does not measure

**Calibration: (4) is within L^{1+o(1)} of the trivial maximum.** The reviewer derived this; it is not stated in the note.
* Since W(b) ≤ #{profiled P | F(b)}, we have `Σ_{b≡v(B)} W(b) ≤ Σ_P #{b: P|F(b)} = (X/B)·Σ_{P split}2^J/P + p^{o(1)}`,
  which is `(X/B)L^{1−E+o(1)}`. Here P = p^{o(1)}, and the number of P, times 2^J, is p^{o(1)}.
* So (4) states that arrivals keep a 1/L fraction of the largest possible W-mass. The factor 1/L is the prime density
  of q.
* This is a fair strength claim. It also shows that **E is a property of the weight's normalisation, not of the arrival
  set.**

**Where the W-mass lives.** This is a heuristic, unproved by the reviewer. Tilting by `#{P|F(b)}` is the factorial-moment
tilt of the block counts ω_i(F(b)). Under it, ω_i shifts from ≈h_iw to ≈(1+a_i)h_iw.
* Those b have density about `L^{−Σh_iQ(1+a_i)}`, with `Q(x)=x log x−x+1`.
* For a=1, Q(2)=.386; for a=.6, Q(1.6)=.152.
* So with all a_i=1, "loss η" is carried by b whose F(b) has about twice the typical number of M-primes.
* Expected density of such b: about L^{-.38}.
* Their weights are up to C(ω,J), which is super-polylog.

The note's warning ("greater multiplicities cannot be ignored", "not (1) with its original W") is accurate but
qualitative. A reader of §0 could still read "arbitrarily small log loss" as almost all b being arrivals. The unweighted
corollary is only `(X/B)L^{−E}/max W`, and max W is not polylog-bounded.

## 3. Required fixes (all form; none affects the proof)

1. **§0, Result (§4):** "arbitrarily small log loss **in (1)**" misreferences (1), which has the original W, Z=1 and B|b.
   Change it to "in (4), loss L^{−E}, E→η as all a_i→1, with the profile-dependent weight W and arrival notion of §4".
2. **§4 statement:**
   * Say explicitly "uniformly in B, Z and v in the stated range".
   * Say "for p sufficiently large depending on η, (h_i), (a_i) and ε". Currently only the §1 theorem names its
     dependence, on η and N.
3. **§4 (or §3 remark):** add the one-line calibration upper bound `Σ_{b≡v} W(b) ≤ (X/B)L^{1−E+o(1)}`. That makes
   explicit that (4) is a 1/L-fraction statement about the W-mass. Optionally add the tilt remark from §2 above,
   labelled heuristic.
4. **§4, a_i∈[.5,1]:** the restriction is never used. The ET bound of §2, which needs a≳.58, is not used in §4. Any
   fixed a_i∈(0,1] works verbatim, and a_i>1 only worsens D. Either justify the restriction or relax it.
5. **Label line (cosmetic):** §4 also uses a union bound and grid point counting. "Elementary second moment on the circle"
   is acceptable shorthand.

## 4. Exact coverage

* **Checked by hand:**
  * every step of the §4 proof (items 1–8);
  * the §0 additions;
  * the CHARGE §3 (2) inequalities at both levels, with Z inserted;
  * the arc geometry and the AP generality;
  * the entropy arithmetic;
  * the COVER §1 relationship.
* **Replayed** (scratch dir by `mktemp -d`, uv, ulimit -v 2 GB, under 10 s each, one process):
  * the exact CRT subset-sum structure (40 instances);
  * the level identities (735 + 1118 cases);
  * the second-moment and Chebyshev bounds (90 Monte Carlo samples);
  * D(.6).

  The scripts are toy-scale identity and moment checks, not certificates.
* **Not checked:**
  * §§1–3 beyond the interfaces §4 uses (previously reviewed);
  * the GRH prime estimates (their uniformity in P was only sanity-checked dimensionally);
  * the BIT §2 positive-proportion and Cauchy–Schwarz step for (2);
  * the CHARGE lock proof itself;
  * the Stirling lower-order terms beyond L^{o(1)};
  * the heuristic tilt in §2 of this review;
  * any Lean formalisation (there is none).

  No effective onset is claimed, and none was checked.

**Falsifier screens:** §4 adds no predictions at 131, 241, 4545, 409, 2521 or 3361. F1 still holds: no split
t≡3 mod 4 at an odd square.

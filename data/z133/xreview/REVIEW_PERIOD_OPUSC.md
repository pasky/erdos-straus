# Hostile cross-lab review: z133 PERIOD §9 and §9.1 (`notes/z133/PERIOD.md` at d2e78d6e8)

Reviewer: Claude Opus (side agent z133-rperiodc). Author: Astra. Scope: `git diff 7e13fd711..d2e78d6e8`. The diff touches only
`notes/z133/PERIOD.md`: the new §9 and §9.1, the §0 Result, Label and Scope lines, and two one-word wording edits in §5 and the
§8 Reading. There are no scripts or data in the diff. I hand-checked everything and ran one targeted numerical replay
(`mktemp -d`, gcc -O2, `ulimit -v 1000000`, one process, under 45 s each).

**Verdict: ACCEPT-WITH-FIXES** (minor: wording, notation and one stale line). The new mathematics in §9 and §9.1 checks
out. I found no gap in any PROVED claim inside my coverage. I agree with the triage BARRIER-SCOPED / NULL for ES and with
STATUS delta none. Nothing in §9 or §9.1 overclaims. There is no CLAIMED proof and no major flaw.

## 1. What §9/§9.1 assert (as I read them)

* **Theorem L.** It holds relative to Lean-checked Dirichlet GRH plus Theorem P. Sum the main term of (4) over the shifts e in a
  smooth band of size E. The result is the same for every M:
  `𝒟_M = 𝔐_p + O(p^ε(ME/T + E^{-1/2}))`, with `𝔐_p = (2/π²)𝔅_p I_U I_V L(1,χ_{−4p})`.
  Möbius differences then kill the main term at every exact principal index m>1. This gives (10): the whole projection
  through `J=p^.04` equals `𝔐_p` up to `p^{−.009}`, at every large p ≡ 1 (4), for `p^.10 ≤ E ≤ p^.14`.
* **§9.1.** A log-thin V band is empty, `𝒟=0`, on a density-one set of p. On such p the full sum over indices `m>p^.04` is
  exactly `−𝔐_p + O(p^{−.009})`. This is a falsifier: any method that bounds the high-index piece as a small perturbation
  per cell fails.

## 2. Line-by-line checks (hand)

**§9 intro (S-variant, p-dependent U,V).**
* Take `R=p/(ES)`. Then `c≍p/(ES)`, `e≍E`, `ce≍p/S ≥ p/T`, and `(A+1)/c ≍ a ≍ S ≤ T`. ✔
* The stationary point of `s(B)` is at `B=ce ≫ T³ ≫ 3H`, so B is monotone on `|B|≤3H`. At `B=±3H`, `|s|≈3/2>1`. ✔
* The c-completion error is `T²·M/R = MES/T² ≤ ME/T`. ✔ "Only improves" is right.
* `G(0)=V(E/e)+O(S²/p)` and `S²/p ≤ 1/H`. ✔ With the log-thin V the error is `O(log X/H)`, which is harmless.
* Polylog derivative growth of U,V is absorbed into `p^ε`. This is plausible, because only finitely many derivative orders enter
  for fixed σ,ε. It is asserted rather than re-derived; see fix F5.

**Theorem L, the Dirichlet series.**
* `ρ` is multiplicative. At odd `ℓ≠p`, `ρ(ℓ^k)=1+χ(ℓ)` for k≥1. At p, `ρ(p)=1` and `ρ(p^k)=0` for k≥2.
* The local factor `(1+χz)/(1−z) = (1−z²)/((1−z)(1−χz))` matches `L(s,ξ)L(s,ξχ)/L(2s,ξ²)` at odd `ℓ≠p`. At p,
  `ξχ(p)=0` and the factor `1+z` matches. ✔
* The restriction to `ℓ|g` gives `(1+χ)z/(1+χz)`. On `Re s=1/2+η` this is bounded by `O(1)^{ω(g)}`. ✔
* `(g,4t)=1` is automatic: `ℓ|e` and `ℓ|p+e` together would force `ℓ|p`. ✔

**Theorem L, the residue.**
* Write `e≡3 (4)` as `(χ₀−χ_{−4})/2`. The principal part gives
  `½ · (1−½)L(1,χ)/((1−¼)ζ(2)) = (4/π²)L(1,χ)·½ = (2/π²)L(1,χ)`. Mellin adds `∫V(v)dv/v = I_V`. ✔
* `χ_{−4}χ_{−4p}` has a nontrivial p-component, so there is no pole there. More generally, for ξ mod 4t with t|M and
  p∤M, `ξχ` is never principal. ✔

**Theorem L, the local shares and the mean identity.** This is the crux of §9.
* The total Euler factor at ℓ, evaluated at z=1/ℓ, is `(1+χ/ℓ)/(1−1/ℓ)`. Its unit part is 1. So the shares are
  `(ℓ−1)/(ℓ+χ)` on `ℓ∤e` and `(1+χ)/(ℓ+χ)` on `ℓ|e`.
* Units are uniform modulo `ℓ^j`, because nonprincipal characters have no pole. This gives the share `ℓ^{1−j}/(ℓ+χ)` on
  `ℓ^j|x`. ✔
* The mean of `b_{ℓ,ν}` has numerator `(1+χ) + (ℓ−1)²/ℓ + (1−ℓ^{1−ν}) + ℓ^{1−ν} = ℓ+χ+1/ℓ`. So the mean is
  `1+1/(ℓ(ℓ+χ)) = b_{ℓ,0}` for every ν≥1. ✔
* At 2: `2^j|x ⇔ e≡−p (2^{j+2})`, with share `2^{−j}` given `e≡3 (4)`. The mean of `b_{2,ν}` is
  `(1−2^{−ν})+2^{−ν} = 1`. ✔
* Local shares at distinct primes multiply, because the principal-character residue is an Euler product. ✔
* I also verified the identity in exact rationals for ℓ ∈ {3,5,7,11,13}, χ=±1, ν≤5, and at 2 for ν≤7.

**Theorem L, the error bookkeeping.**
* Expanding `∏_{ℓ^ν‖M}` gives `∏(ν+2)=p^{o(1)}` terms with bounded coefficients. Normalized orthogonality has absolute
  coefficient sum 1.
* GRH gives Lindelöf. The Borel–Carathéodory / three-circles sketch is the standard Titchmarsh §14.2 argument, and its radii
  are consistent (`3/2−η/4`, `1/2`, `3/2−η`). Imprimitive factors cost `2^{ω}`. Principal ζ is polynomial in |v|. ✔
* (10): `𝒟_m^* = Σ_{M|m}μ(m/M)·err(M)` for m>1. Summed over m≤J this is `p^ε(J²E/T + J/√E)`.
* At `J=p^.04`, `E∈[p^.10,p^.14]`, `T=p^{1/4}`, the two terms are `≤ p^{−.03}` and `≤ p^{−.01}`. The hypothesis
  `ME ≤ p^{.18} = T p^{−.07}` holds. ✔
* The lower bound `L(1,χ) ≫ 1/log log p` is Littlewood's under GRH. The truncation at `y=(log p)^6` leaves a tail
  `≪ log²(py)/√y → 0`. ✔
* "Projected sum through J ≫ 1/log log p" follows because `𝔅_p ≥ 1`. ✔
* The `log²p/log log p` aggregate holds with bounded multiplicity. Open dyadic supports select one E, then one S. ✔

**§9.1.**
* Completeness of the filtration. Each (c,q) kernel is `Γ(4cq)=Γ(2·2cq)`-invariant. Then `P_M K = P_{gcd(M,2cq)} K`, so
  `P_m^* K = 0` for `m∤2cq`, and `Σ_{m|2cq} P_m^* = P_{2cq} = id` on K. ✔ So `𝒟 = 𝒟_1 + Σ_{2≤m≤J} + Σ_{m>J}`, a finite sum
  for each (c,q).
* The hit congruence. At d=1, `A=4ca−1` and `p = Ae−4a² = 4cae−e−4a²`, so `p ≡ −e−4a² (4ae)`. ✔
* The class is a unit class, since `4ae ≪ X^{.375} < p`. ✔
* The BT count: `φ(4ae) ≥ 2φ(a)φ(e)`. On `a≍X^{1/4}`, `Σ1/φ(a)=O(1)`. On the window `e = 2E/3·(1+O(1/log X))`,
  `Σ1/φ(e) = O(1/log X)`. This gives `≪ X/log²X`, i.e. density one, also inside a fixed class mod 840. ✔
* At a hit, `AE/p = (E/e)(1+O(p^{−1/2}))`, which matches the stated thinness. ✔
* With fixed width h the proportion of hits is `O(h)`, so for small h a positive proportion of primes miss. ✔
* `𝔐_p ≫ I_V·L(1,χ) ≫ 1/(log p log log p)`. ✔ The error `p^{−.009}` is negligible against this.
* Aggregate paragraph. There are about log²X bands and each has hit-proportion `O(1/log X)` uniformly (`4ae ≪ X^{.37}`).
  Markov then makes the fraction of hit bands o(1) for almost every p. Summing over the remaining bands gives
  `≫ log p/log log p`. ✔
* With fixed h, Markov gives `P(≥ half the bands hit) ≤ O(h)·2 < 1`. ✔

**Labels and scope.** "PROVED rel. Dirichlet GRH (Lean-checked, unrefereed, deduction not formalized)" matches the repository
convention (z84 `LIT_SCOUT.md` §2; FRONTIER uses the same wording). GRH is genuinely needed for the per-p Theorem L. The band
`E ≤ p^{.25−σ}` lies below Burgess range for a character of conductor ≍ p. The Scope line correctly separates the fixed-p
statements (9), (10) from the averaged falsifier §9.1.

## 3. Numerical replay

I computed `Σ_{e≡3 (4)} ρ(e)/e · V(E/e) · 𝔅(M,e)/𝔅_p` directly. ρ comes from factorization, V is a standard bump on (1,2),
and the prediction is `(2/π²) L(1,χ_{−4p}) I_V`, with L from the class number (`L = π h(−4p)/(2√p)`).

| p | E | h(−4p) | ratio for M = 1, 2, 3, 4, 5, 7, 8, 9, 11, 15, 25, 27, 105 |
|---|---|---|---|
| 1009 | 10⁷ | 20 | all in [0.99992, 1.00032] |
| 100049 | 2·10⁷ | 568 | all in [0.99980, 1.00037] |

This confirms the residue constant and the M-independence of the e-averaged main term, which is the core of Theorem L,
at an `E^{−1/2}`-scale error. It does **not** test Theorem P (the period evaluation itself) or the size of the error terms
as p grows. Script (C, about 40 lines; it was in scratch only, and the essence is reproducible from this description): a
smallest-prime-factor sieve to E; ρ from the factorization; `b_{ℓ,ν}` exactly as in (4); h(−4p) from primitive reduced
forms.

## 4. Critique and debate (not errors)

1. **Novelty and weight.** §9.1's second assertion is close to tautological once L holds: the full sum is 0 at a miss, and the
   low part equals `𝔐>0`. The substance is Theorem L, which is an "expected-count = Type I main term at low principal
   level" computation. It sharpens §8 Theorem Z in two ways: it needs no taper, and it gives a pointwise main term with an
   explicit constant. The root cause is the same (projected positivity does not transfer; the information lives at index
   `≍ a ≫ p^.04`). In FRONTIER §6, **merge** it into the §8/Theorem Z line rather than adding a new line.
2. **§9.1 does not need GRH.** It is a density statement over p. Averaging Theorem L's e-sum over p (large sieve for real
   characters; z-style `L(1,χ)` moments) would make it unconditional. This is optional, but it would remove the only
   conditional input from the falsifier.
3. **"High index" ≠ cuspidal / high eigenvalue.** `P_m^*` for m>1 contains new-level Eisenstein and low-eigenvalue
   components. The note says this correctly in §8 ("no localization … asserted"). §9.1's "no low modes have been left" is
   correct only for the principal filtration, and the text says "for this filtration". OK.
4. **The closing B2 reduction** ("undoing the projections restores `a|(p+e)/4` …") is Assessment and is correctly not
   labelled PROVED.

## 5. Required fixes (by location)

* **F1 §0 Result.** Add "rel. Lean-checked Dirichlet GRH" to "at every sufficiently large prime". Replace "can cancel it
  entirely" with "do cancel it, up to `p^{−.009}`, on a density-one set of primes for log-thin bands (§9.1)".
* **F2 §9 first paragraph.** "even when M is allowed to be a power of p" is wrong as written: M is prime to p and
  `M ≤ Tp^{−σ}/E`. Write "uniformly for M up to a fixed power of p".
* **F3 (8).** Write `𝔅_p := ∏_{ℓ odd, ℓ≠p}(1+1/(ℓ(ℓ+χ_ℓ)))` instead of `𝔅(1,e)` "independent of e". Note that
  `1 ≤ 𝔅_p ≤ ∏(1+1/(ℓ(ℓ−1)))`.
* **F4 §0 Review.** "none" is stale. Cite this review and the earlier Opus review `REVIEW_PERIOD_OPUS.md` of §§1–3 (on
  `side-agent/z133-period`, 636e0c98e).
* **F5 §9 first paragraph** (optional). Name the derivative orders used in §§5–6 for the p-dependent U,V, or say "finitely many,
  depending on σ,ε only". The current sentence is acceptable.
* **F6 Theorem L proof** (optional). Cite a standard source for "GRH ⇒ Lindelöf uniformly in conductor" (e.g.
  Iwaniec–Kowalski Cor. 5.20) alongside the sketch.

## 6. Coverage

* **Checked:**
  * by hand: §9 (S-variant, Theorem L statement and proof, (10), the L(1,χ) bound, the band aggregate) and §9.1 (filtration
    completeness, hit congruence, BT count, both Markov aggregates);
  * the §0 label and scope changes, and the §5 and §8 one-word edits;
  * numerically: the residue constant and M-independence (above), and the exact local-mean identity.
* **Not checked:**
  * Theorem P (§§5–6), §5.1 unfolding and local laws, §7 and §8 proofs — taken as inputs, with only the §9 S-variant
    spot-checked;
  * the Lean GRH claims;
  * any computation of actual projected periods `𝒟_M` (infeasible here);
  * effectivity.

**Triage:** BARRIER-SCOPED / NULL for ES. FRONTIER §6: merge with the Theorem Z line. STATUS delta: none.

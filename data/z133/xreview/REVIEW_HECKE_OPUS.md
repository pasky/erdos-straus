# Hostile cross-lab review: z133 HECKE (`notes/z133/HECKE.md` at `83693d2c6`)

Reviewer: Claude Opus 5.5 (Pi side agent z133-rhecke), independent of the Astra author.
Object: `git show 83693d2c6:notes/z133/HECKE.md` (113 lines). The diff `64dabdfcc..83693d2c6` contains only this note: no scripts and no data.

**Verdict: ACCEPT-WITH-FIXES as NULL.** No ES claim and no CLAIMED proof. §1 algebra and the toy are correct. §4 is correct. Conditional on (R), on the standard congruence spectral decomposition and on Dirichlet GRH under the repo's convention, the §§2–3 deduction is sound as written. The fixes concern framing. The payment test depends on `(ℓ,F)` alone. The Hecke input is not needed for the qualitative §2 statement, because Weil gives it unconditionally with slightly wider windows. One phrase in the Result line is false on its natural reading. The cited GLN route does not visibly cover odd-parity spectrum.

Triage: **NULL**, confirmed. STATUS delta: none, confirmed. No FRONTIER §3 or §4 change. At most, a §6 merge line saying that a framed Hecke supply of pre-repair matrices does not touch the `(ℓ,F)` divisor condition.

## 1. What I checked, line by line

### §1 (elementary): correct
* `X=kC−AB=(p+k)/4` follows from `kF−4AB=p` and `C=(F+1)/4`.
* (3) holds: `pC+X+AB=C(p+k)=4XC`.
* `H|X` follows from `H|C=ℓU` and `H²|AB`.
* (4), first equivalence. `(ℓ,F)=1` because `F=4ℓU−1`, and `4ℓ²(p+4U²)≡4pℓ²+1 (mod F)`. Hence `F|p+4U² ⟺ F|4pℓ²+1`.
* (4), second equivalence: trivial, given `m|F` and `m|4pℓ²+1`.
* (4), third equivalence.
  * The identity `4ℓ(AB−U²)=Hm((F+1)(a+b)+4ℓHm·ab)` holds. I checked it by hand and on 10⁴ random integer tuples.
  * `F|p+4AB` gives `p+4U²≡−4(AB−U²) (mod F)`.
  * `(4ℓH,F)=1` holds because `H|U`.
  * So `F|Hm·Y ⟺ (F/m)|Y`, with `Y≡a+b+4ℓHm·ab (mod F/m)`. The remark "cancels only the paid m, even if m²|F" is correct.
* The congruences `m|p+4U²`, `m|AB−U²` and `pℓ+U≡0 (mod m)` hold.
* `k′≡3 (mod 4)` holds.
* `X′=Ck′−U²=U(ℓk′−U)`. Also `ℓk′−U=(ℓp+U)/F>0`, which the note does not state. So (5) is a genuine positive solution.
* **Toy replay** (exact `Fraction`, script kept in scratch only), at `p=409≡1 (8)`, `(409/7)=−1`:
  * `A,B,F,k,C,X = 22,113,119,87,30,124`;
  * `Y=799=17·47` and `17|799`;
  * `k′=11`, `X′=105`, denominators `105, 12270, 5726`;
  * both 4/p identities (3) and (5) hold exactly.
* **Random replay of the repaired side.** I took 200 primes `p≡1 (8)` in `[10⁵,2·10⁵)` and `ℓ<40`. Every divisor `F|4pℓ²+1` with `F≡−1 (mod 4ℓ)` and `F<p` (2,515 cases) gives `k′` integral with `k′≡3 (4)`, `X′F=U(ℓp+U)`, and (5) exactly.

### §2 (sizes and supply): correct, given the inputs
* `k−k′=4(AB−U²)/F≍p^.46/ℓ>0` and `k′≍√p/ℓ`.
* The relative errors are `p^−.04`.
* `(X,C)` determines `k,F,AB`, so the claimed count of distinct pairs holds up to `τ(AB)`.
* **m-supply.** By reciprocity `(p/m)=(m/p)`, so the condition is a class in characters of conductor ≤4p, at `x=p^.02`. Unconditionally this is out of reach: Burgess-type bounds give nonresidue primes only near `p^.152`. It is genuinely Dirichlet-GRH-dependent. The label says so, under the repo's "Lean-checked Dirichlet GRH" convention (z84 LIT_SCOUT §2). This is acceptable under house rules. I did not audit that convention.
* **ℓ-supply.** `(−p/m)=1` gives two root classes, so `≍p^.04` values of ℓ. Also `m∤ℓ` is automatic from `4pℓ²≡−1`, so `(m,4Hℓ)=1` and the CRT class in §3 is well defined.

### §3 (framed operator): sound conditional on (R) and the spectral decomposition
* **The class gives (2).** From `2A≡2B≡0 (mod 4Hℓ)` we get `A,B≡0 (mod 2Hℓ)`. From `F≡−1 (mod 4Hℓ)`, `C=ℓU` with `H|U`.
* The mod-m data give `U≡(4ℓ)⁻¹≡A≡B`, so `A−U≡0 (mod Hm)`.
* The determinant is compatible mod m exactly when `4pℓ²≡−1`.
* `k≡1 (mod m)` is an extra restriction beyond (2). It is harmless, since the class is a sub-case.
* **Reduction to `diag(1,p)`.** Write `g=M·diag(1,p⁻¹)∈SL₂(ℤ/N)`, lift g, and use normality. The operator becomes `T=L_{γ₀}T₀`, with `L_{γ₀}` unitary and preserving constants.
* **Conjugation.** `diag(1,N)·[a,b;c,d]·diag(1,1/N)=[a,b/N;Nc,d]` gives exactly Γ′ and the stated Δ′.
* The coset representatives are correct.
* For `γ_p=[a,b;c,d]`, `ad≡1` and `d≡p` force `ap≡1`, which is consistent.
* The χ-branch gives `χ(p)f(pz)+Σ_j f((z+j)/p)`, which is √p times the normalized operator.
* `T_p` is normal on each χ-space (`T_p*=χ̄(p)T_p`). So, given (R) and unit continuous Satake roots, `‖T|_{1^⊥}‖≤2√p`.
* **(7).**
  * `‖φ‖₂≍w`, since the Haar density `dv ds df/f` on the chart has volume ≍w².
  * `‖ρ‖₂≍w^−3/2`, for a 3-dimensional ball.
  * Exponents: main term `1−3(.131)−2(.04)=.527`; error `.5+.02=.52`; margin `p^.007`. Constants are fine, since `N≤16p^.131`.
  * Injectivity holds: ratios have entries `O(ℓ)` while `N≥4ℓm`.
  * The real-chart translation is correct: `v−f/2=(2(A−U)+1/(2ℓ))/√p`, since `F/(2ℓ)=2U−1/(2ℓ)`.
  * The enlargement step and "at most one per coset" are correct.
  * Positivity: `ℓk/√p=(1+vs)/f≈1`.
* **Kim–Sarnak.** With `θ=7/64` the error becomes `p^.629`, so the margin is lost, as the note says.

### §4 (divisor bound): correct
For fixed m, ℓ ranges over `O(p^.04)` values. For each ℓ, the divisor F of `4pℓ²+1` and the divisor H of `U` each give `p^{o(1)}` choices. Total `≤p^{.04+o(1)}`. Over all m it is `p^{.06+o(1)}`. The size of `Y≍p^.98/(Hm)` versus `F/m≍p^.54` is correct.

## 2. Substantive critique

**C1 (main; framing). The payment test is independent of the pre-repair matrix.**
* (4) is equivalent to `F|4pℓ²+1`, equivalently `F|ℓp+U`. Given `F≡−1 (mod 4ℓ)`, this depends on `(ℓ,F)` only.
* So the repair succeeds exactly when there is a classical Type II divisor `F|4pℓ²+1`, `F≡−1 (mod 4Hℓ)`, with `H|U` (the `II₁` test).
* `A,B,k` and the whole §§2–3 count are irrelevant to payment, except through `m|F`. That divisibility is a congruence (CRT) choice, not a spectral output.
* Conversely, whenever such a divisor F exists in the window, a pre-repair matrix with that F exists. The per-modulus count of C2 gives one unconditionally for windows wide enough. Then every matrix with that F repairs.
* So the "two-sided funding of m" adds nothing to the existence question. §4 says half of this ("count before the repair"). The Result line ("an unramified framed T_p segment can fund the same prescribed factor m") over-credits the Hecke operator.

**C2 (the (R)-dependence is an artifact of the chosen windows).** Fix F in the class with `m∥F`, and put `F′=F/m`, coprime to 2Hm. Then (2) at that F is the shifted hyperbola `(a+U′)(b+U′)≡c′ (mod F′)` in the box `I×J`. Weil/Estermann gives

    count = |I||J|φ(F′)/F′² + O(F′^{1/2+ε}).

* With the windows (6), `|I|=|J|≍p^.46/(Hm)` and `F′≍p^.54`. This is positive for `H≤p^{.035−ε}`, unconditionally. Summing over the `≍p^.43/H` admissible F does not change the threshold.
* For **all** `H≤p^.051`, widen to `A−U,B−U≍p^.49`, i.e. relative error `p^−.01`. Nothing downstream uses the exponent .46, except the descriptive line `k−k′≪p^.46/ℓ`.
* So the qualitative §2 theorem has an unconditional twin, with no (R) and no `k≡1 (mod m)`. The sentence "a genuine gain for the stated exponents from (R)" is true only of this estimate with these windows. The note's "Wider tests or a different count could well need less" understates this.
* I did not replay this numerically. It is a standard hand argument.

**C3 (Result wording; false on its natural reading).** "an arbitrary incoming H dividing both new integral slots": the repaired denominators are `X′`, `pC` (retained) and `pℓX′/U=pℓ(ℓk′−U)`. `H|X′` and `H|C`, but in general `H∤pℓ(ℓk′−U)`. Replay: among 6,649 pairs (repair, divisor `H>1` of U with `(H,ℓ)=1`), **0** have H dividing the third denominator. The phrase should say `H|X,C` (initial) and `H|U|X′`, `H|C` (repaired; credit U).

**C4 (formal-to-classical route to (R), as described in the note).**
* The cited GLN locus is "`Classical2.hecke (.maass 0)`" and "the normalized weight-zero operator" (GLN §3).
* The test functions φ and ρ have components in every χ mod N, including **odd** χ. Since `−I∈Γ₀(N²)`, odd χ has no weight-0 vectors and lives in odd K-types. Raising and lowering operators preserve parity, so the odd principal and complementary series cannot be reached from weight 0.
* So, as described, the "intended route" covers at most the even-parity Maass spectrum. It needs a separate odd-parity Ramanujan input, plus Deligne and Deligne–Serre for the discrete series (holomorphic weight ≥2 and weight 1).
* The note correctly does not adopt GLN, and the label is CONDITIONAL on full (R). So this is a scope or wording fix, not a proof gap.
* I could not check the Lean lines 20478–92, 31042–47, 31120–32 or 37630–32 (no download).

**C5 (minor form).**
* (★) in the toy is undefined in this note. Point to the F4 list in z84 LIT_SCOUT / z81 LIT.
* §4: "does not suffice for the same deletion" is opaque. Say "`p^.06` exceeds HUB's `p^.05` b's, so the counting obstruction disappears."
* (R): "all integer weights including nonspherical unitary weights" should become "all K-types of `L²(Γ(N)\SL₂(ℝ))`: Ramanujan at p for even and odd Maass forms with nebentypus (open), plus Deligne and Deligne–Serre."

## 3. Required fixes (by location)
1. **§0 Result and §1 after (4):** state that (4) is equivalent to `F|4pℓ²+1` (`⟺F|ℓp+U`), that it is independent of `A,B,k`, and that the m-part is a CRT choice. State that §§2–3 count pre-repair matrices whose relation to payment is only `m|F` (C1).
2. **§0 Result:** replace "dividing both new integral slots" by the exact divisibilities (C3).
3. **§2/§3 end, and the Label:** add the unconditional Weil route. It works for `H≤p^{.035−ε}` with (6), or for all `H≤p^.051` with windows `≍p^.49`. Scope the "genuine gain from (R)" sentence to the chosen windows (C2).
4. **§3 GLN paragraph:** say that the weight-zero clause covers at most even parity. Odd parity and the discrete series need separate inputs (C4).
5. **§1 toy, §4 and §2 (R) wording:** the minor fixes in C5.

## 4. Coverage
**Checked:**
* all §1 algebra, by hand;
* the toy, exactly;
* the identity in (4), by random test;
* 2,515 actual repairs at 200 primes near 10⁵;
* the H-slot divisibility test;
* the §2 sizes, m-supply logic and ℓ-supply;
* §3: CRT class → (2), conjugation, coset representatives, χ-branch normalization, normality, norm bound logic, (7) norms and exponents, injectivity, enlargement, Kim–Sarnak loss;
* the §4 divisor bound.

**Not checked:**
* the external GLN Lean statements and the Dirichlet-GRH Lean status;
* HUB's `p^{.05−o(1)}` count;
* the literature locators for the spectral decomposition;
* a numerical replay of C2;
* any Lean.

Resources: one Python process, under 45 s and under 1 GB, in a `mktemp -d` scratch directory.

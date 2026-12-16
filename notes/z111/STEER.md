# Steering all seven searches at actual primes

## 0. Result

Result: Infinitely often one may prescribe **all** quadratic signs beyond a fixed initial interval through `c log p` while forcing the exact minimum ET period above `exp((log p)^κ)`, any fixed `0<κ<1/4`. Even adaptive local sets of shrinking measure suffice.
Label: PROVED rel. BLIND §§1–3, `notes/z78/WILD_ES.md` §§6–6.2 and `notes/z79/WILD_ES.md` §§8–9 (including ET, Shiu, Pólya–Vinogradov, Landau–Page, the smoothed explicit formula and the log-free density input (7) below; every-endpoint version rel. Gallagher (G) instead of the clean-scale transfer).
Scope: Lower bound on a specified search height **at soluble primes**, not a new exponent, upper bound or ES decision. No priority claim.
Review: cross-model, `data/z111/xreview/REVIEW_STEER.md` (coverage there).
Triage: RECORD (repository joint prescription only), BARRIER-SCOPED
STATUS delta: Seven-chart `κ<1/4` subsequence may have arbitrary prescribed Legendre signs on all primes from an absolute threshold to `c log p` (`notes/z111/STEER.md`).

Use the seven-chart period `H_ES` of `notes/z78/WILD_ES.md` §6: each family in the displayed order uses the actual period `4ad,4acf,4cdf,4ab,4ab,4acd−1,4ade` respectively, both orientations. This is not a bound for unrestricted algorithms. The z78 §6.2 square preload gave primes with no early nonresidue. A preload trying *arbitrary* signs need not be safe: even the tiny primes can force a hit. We use `BLIND.md` to grow an initial full assignment and take only the digits needed from it. The issue is that those digits are not independent; a stopping-time argument for independent sampling need not apply to a subset of a precomputed path.

**Screens** (`FRONTIER.md` §4 and `data/z58/screens/`). F1: unit squares are the safe beginning, not sufficient conditions for ES. F2: no positivity from avoidance and no assertion for numerator 8 (in particular 11,17,131,241 and the C-even zeros). F3: no positivity at composites (including 105,4545 or the 285 (★) zeros). F4: neither (★) nor 𝔊* is universally positive here; the selected primes have an explicit II2 witness and need not include the listed zero panels. All arguments below are on paper.

## 1. Statement

Fix `0<ε<1` and positive integer h. There is a `γ₀(ε)>0` for which the following holds for `0<γ≤γ₀(ε)`. Take a sufficiently large **absolute** constant `b≥7`. Write `L=log f`, `B=L^{4+ε}`. Use primes `f≡3 mod 4` tending to infinity. Require `p≡1 (840)` and unit-square digits at primes through b (square unit locally at 2). At each prime `b<q≤B` one may require p to be in **any** subset of the units mod `q^h` of relative size at least

```
                           (log(3q))^(−γ).
```

The set may be a function of the previous residues mod `ℓ^h`, ℓ<q prime, and the rule may depend on f. There is a subsequence of f independent of all the rules for which, uniformly in the rules, there is a prime p satisfying the requirements and

```
             p>f,     H_ES(p)=f,             log p ≍ B.                     (1)
```

Relative to (G) in `H4_NOT_POLYLOG.md` §5 this holds for **every** sufficiently large such f. No GRH assumption is required. The subsequence uses the clean scales in `notes/z79/WILD_ES.md` §8 instead. No assertion about effective constants.

In particular, given **one arbitrary infinite** string of signs on primes `q>b`, infinitely many primes `p≡1 (840)` realize it as `(q/p)` through `c log p` by reciprocity, with `H_ES(p)>exp((log p)^κ)` if `κ<1/(4+ε)`. Here c is uniform in the string. For signs the prescribed sets have density 1/2, so the same proof applies with the density requirement replaced by 1/2 and **absolute** b (use `R_q=8` in §2). Thus even prescribing **every** prime in that range to be a nonresidue after b is compatible, as is prescribing the signs of some other fixed prime off its own coordinate (above b). In the former example the least nonresidue is fixed. We do not obtain a specified tiny least nonresidue like 11. One may also specify power cosets of index at most `(log(3q))^γ` mod `q^h` instead. Since (1) gives a prime for each full string through B at each of these f, even with one fixed sign choice at the first prime above b there are `≥2^{π(B)−π(b)−1}` distinct such primes at each scale. These consequences differ from constructing a profinite unit with specified signs at all primes.

## 2. A random safe path

Take all unit atoms E in the seven rows of z78 §6 with period `m<f`; `N_m` counts them with multiplicity. We use

```
     Σ N_m/m ≪ L³ (log L)^C,          Σ N_m^j/m ≪_j L^{O_j(1)}             (2)
```

for every fixed integer `j≥2`, sums over `m<f`, by z78 §6.2 (also `BLIND.md` §2 for the second). Choose `Y=L^K`, K a sufficiently large fixed constant to be determined. First draw square units independently at all primes through b, with the extra `1 (840)` condition. Retain the good histories of `BLIND.md` §3 with potential at most 1 for `γ′=1/2` as its branching exponent. We take `γ≤1/8`. This occupies at least half the conditional measure for sufficiently large b since the `1 (840)` condition costs only a constant. Then continue the path of BLIND through Y. At each successive q sample uniformly from the intersection of its allowed branches with the prescribed set (all units after B). The discarded fraction is at most `2/(log(3q))^{γ′}` of the ambient measure. Thus the intersections have measure at least `(log(3q))^(−γ)/2`, after increasing b. The process uses Haar units, not chosen lifts of residues.

We have obtained a random assignment z of full prime coordinates through Y such that

* no atom entirely supported through Y holds;
* every simultaneous unit prescription on a modulus d supported through Y has probability at most

```
              C₁ ∏_{q|d} R_q / φ(d),     R_q=8(log(3q))^γ.               (3)
```

The product is divided **once** by `φ(d)`. Indeed in the first block conditioning costs one constant and square units have index at most four. Subsequently the conditional bounds hold for every history, so one can integrate successively from the last coordinate. A single bound also applies to the compatible intersection of two prescriptions: use their lcm in (3).

## 3. Paying for arbitrary projections of the path

On a fibre obtained by fixing **any** number `a_q≥0` of initial digits of z at each `q≤Y`, consider independent uniform unit measure subject only to those fixed digits. Larger primes are entirely free. For an atom E of modulus m let `P(E)` denote its probability on this uniform fibre, `s(E)` the number of primes with remaining conditions, and `x_E=β^{s(E)}P(E)` for `β=1+1/log L`. Ignore dead atoms. There is no live atom with empty support. Write `w_q=Σ_{E still using q}x_E`, `S=Σ_E x_E`. These are **not** probabilities in the path sampling law.

A common envelope for `x_E` over every such projection is

```
    Z_E = β^{ω(m)} / φ(m) · ∏_{q^v∥m, q≤Y} [ Σ_{i=0}^v φ(q^i) 1_{z_q∈E mod q^i} ].
```

Indeed, for a given q use the summand with `i=min(v,a_q)`. Write `m_Y` for the full Y-smooth part. By (3),

```
       𝔼 Z_E ≤ C₁ β^{ω(m)} / φ(m) · ∏_{q^v∥m, q≤Y} (1+v R_q).
```

For fixed K and `ρ=ε/4`, with γ sufficiently small in terms of ρ, we have

```
               𝔼 Σ_E Z_E (1+log m_Y) ≪_{K,ρ} L^{3+ρ}.                    (4)
```

In fact the r-th harmonic moment through f of

```
      V_m=β^{ω(m)} (m/φ(m)) (1+log m_Y) ∏_{q^v∥m,q≤Y}(1+v R_q)
```

is `≤ L^{1+o(1)}` for each fixed `r≥1` with `γr<1`: take out `m/φ(m)≪log L`, dominate `1+log m_Y` by `O(log Y) τ(m_Y)`, then use Euler products. Primes above Y give `O_r(L^{β^r})`; those through Y cost `exp(O_r((log Y)^{γr} log log(3Y)))`, which is `L^{o(1)}` provided **`γr<1`**. Thus the claimed moment estimate is used only for the fixed r chosen next (or for arbitrary fixed r in the constant-density version). In (4) take `ρ=ε/4` throughout. Apply Hölder, with harmonic measure through f, to

```
               N_m^{1−t} · N_m^t · V_m,
```

with exponents `1/(1−t),2/t,2/t`, using (2). First fix t positive sufficiently small in terms of ρ and the absolute second-moment exponent in (2), then take `γ₀≤min(t/4,1/8)` so `r=2/t` works. This gives (4) for that ρ. The same choice works for constant density.

**Large primes.** There is an absolute C₂ independent of K such that

```
              𝔼 Σ_{q>Y} (Σ_{E:q|m} Z_E)² ≪_K L^{C₂}/Y.                 (5)
```

Indeed, for two atoms of moduli m,n, put `W_m=∏_{ℓ^v∥m, ℓ≤Y} (v+1) R_ℓ`. We have

```
       𝔼 Z_E Z_F ≪ β^{ω(m)+ω(n)} W_m W_n gcd(m_Y,n_Y) / (φ(m)φ(n)).
```

In the product of envelopes take any two summands at ℓ with indices i,j; if consistent, (3) charges `R_ℓ/φ(ℓ^{max(i,j)})` there for the joint prescription when `max(i,j)>0`. Multiplying by the two φ factors leaves at most `R_ℓ ℓ^{min(i,j)}`. This proves the bound, also for identical atoms. Put `A_m=N_m β^{ω(m)} W_m m/φ(m)`. Apply `2A_m A_n≤A_m²+A_n²`, and for each prime `q>Y` dividing m use

```
  Σ_{n<f, q|n} gcd(m_Y,n_Y)/n ≤ Σ_{d|m_Y} φ(d) Σ_{n<f, qd|n} 1/n ≪ L τ(m)/q.
```

There are `O(L)` prime factors of m, so the cost is `≪ (L²/Y) Σ_{m<f} A_m² τ(m)/m`. The last sum is polylogarithmic with exponent independent of K: by Cauchy use the fourth moment of `N_m` from (2) and the harmonic sum of `β^{4ω(m)} W_m⁴ (m/φ(m))⁴ τ(m)²`. The latter costs `L^{O(1)}` by Euler products, since for `ℓ≤Y` the exponent cost in the logarithm is `O(Σ R_ℓ⁴/ℓ)=o(log L)` by `4γ<1`, and at larger primes only a bounded prime coefficient and polynomial prime-power growth occur. This proves (5).

**Choosing digits.** Take fixed `K>C₂+10`, also `K>6`. By Markov and (4)–(5) some entire path has `Σ Z_E(1+log m_Y) ≪ L^{3+ρ}` and `Σ_{E:q|m} Z_E ≤ η=(3/4)log β` for **every** `q>Y`. Fix this path. Start with h digits through B (at 2 at least three), and then whenever some `w_q>η` for `q≤Y` fix one further digit at q along this path. Only finitely many digits occur. The initial log modulus costs `O_h(B)` by Chebyshev. Each added `log q` can be charged to `η^{−1} log q Σ_{E still using q}Z_E`; any E can be charged at most `v_q(m)` times at q. At the end we have a fixed residue mod Q obeying every rule in §1, `8|Q`, and

```
           log Q ≪_h B,      S ≪ L^{3+ρ},        w_q≤η for all q.         (6)
```

There is still no forced event. The adaptive dependence in choosing digits has cost only the projection sums in the envelopes, not a factor for the number of global histories.

## 4. Transfer to actual primes

On the resulting **uniform** fibre the rest follows from the interfaces of `notes/z79/WILD_ES.md` §§9.2–9.3. We spell out the hypotheses because an assignment that merely avoids all small-prime atoms, without (6), would not do.

* The free coordinates are independent unit digits followed by independent higher digits, or tails of such strings. Every live atom is a single prefix cylinder of absolute modulus `<f`. The β-weighted local lemma, `POINTWISE_OMEGA13.md` Lemma 1.1, applies by (6), so avoidance has conditional probability `δ≥exp(−4S/3)`, and any cylinder on s primes has probability under any subfamily avoidance at most `β^s` times its uniform probability.
* The digit energy proof in z79 §9.2 bounds the squared truncation error at log level u by `2^{−u/(2L)}` on every further atom fibre; it uses only the absolute modulus bound and the prefix property. There are `<f²` atoms for large f by (2). Thus its ordered square minorant for avoidance has mean `μ≥0.99δ`, absolute first moment `≤1.03μ`, and cells of modulus at most `D` with `log D ≪ L(L+S) ≪ L^{4+ρ}`. One may take `D=f³ exp(2u)`, `u=2L⌈log₂(100(f²+1)²(S+1)e^{3S})⌉`. All cell primes are `<f`.
* Append `p≡−1 (f)` and `p≡1 (r)` for any auxiliary prime `exp(B)<r<2exp(B)` by Bertrand. They are disjoint from all other coordinates. Write `Q′=Qfr`, `Z=Q′D`; then `B≤log Z≪_h B` uniformly in the prescriptions. On expanding the minorant times the combined fibre indicator in characters, all conductors are `≤Z`, the principal coefficient is `μ/φ(Q′)`, and each coefficient is `≤1.03μ/φ(Q′)` in absolute value. Indeed each term factors through a combined cell modulus. The imprimitive prime-sum correction is `O(Z³ μ/φ(Q′))` as in z79 §9.3 (at most `Z²` characters, lcm with log `O(Z)`).
* For the subsequence take clean scales U of z79 §8. Choose a prime `f≡3 (4)` with `B` between `c₀ log U` and `2c₀ log U` by the ordinary fixed-AP PNT, with fixed `c₀>0` so small that `Z≤U`. This choice is independent of the prescriptions. The smoothed explicit formula with `x=U^{C log log U}` as in the log-loss density version of that argument would overspend (1). We change this as follows.

Use the classical log-free zero density bound (Gallagher/Bombieri; exact input as in Montgomery–Vaughan, *Multiplicative Number Theory III*, archived **draft** `sources/omega9/montgomery-mnt3.pdf` §28.7 Thm 28.14 (28.63), pp. 216–217, statement checked there; not claiming verification of the original journal version). For `0≤v≤1/2` and `T≥2`, for the product of **all primitive** Dirichlet L-functions through conductor T the number of zeros with `Re s≥1−v`, `|Im s|≤T` is

```
                           ≤ 1 + c₁ T^{c₂ v}.                               (7)
```

This adds back the possible one exceptional zero. Take `T=U⁴`, `x=U^A` for sufficiently large **constant** A. As in z79 §8, on a clean scale there are no zeros of conductors through U in this box with `v<c/log U`. Truncate the explicit formula with the same smooth weight g supported inside `(1,2)` of integral I>0. The contribution divided by x from zeros to the right of 1/2, in the sum of absolute errors over primitive characters of conductor through U, is at most

```
    O_g(1) [ U^{(4c₂−A)/2} + A log U ∫_{c/log U}^{1/2} U^{(4c₂−A)v} dv ].
```

This is partial summation using (7), with the implied constant fixed independently of A. Choose A so large that it is `<I/10` for large U. Zeros at or to the left of 1/2, discarded tails, prime powers and the remaining explicit-formula terms are `o(1)` in these units by the estimates in z79 §8 (take e.g. `A>20` in addition). Thus the analogue of its (4) costs `<Ix/5`, sufficient by the coefficient supremum, and there is a prime `x<p<2x` on the fibre avoiding the atoms. This verifies `log p≍B` without a logarithmic loss.

**Every f.** Alternatively use (G0),(G1) exactly as in z79 §9.3 with `x=Z^C` for sufficiently large fixed C. For a real primitive character whose conductor divides `Q′`, the relative coefficient is ±1, and *either* sign is allowed by that argument (Page–Landau lower bound absorbs the imprimitive correction). Otherwise, for a character occurring in the expansion, some odd conductor prime has free first digit because `8|Q′` and the odd conductor is squarefree. Deleting its incident events leaves an avoidance indicator orthogonal to the character. The local-lemma conditional estimate gives probability of an incident event under this deletion conditioning, summed over these events, at most η by (6); hence the original indicator has relative correlation at most `η/(1−η)`. The minorant differs in mean absolute value by at most `0.01δ`, giving relative coefficient at most `(0.01+η/(1−η))/0.99<1/4`. These are precisely the two cases of the exceptional-real-character calculation there. Thus a prime exists below x, with lower bound from `p≡1 (r)`. This route needs the stated (G) with the exceptional saving on both error terms; for its provenance and qualifications see `H4_NOT_POLYLOG.md` §5.

Finally `p≡−1 (f)` supplies an II2 atom with `a=c=1, d=(f+1)/4`, since `−4a²d=−f−1`. This gives an actual witness by z78 §6, and the avoided rows exclude every smaller period. This proves (1). The optional constant-density case has the identical estimates with `R_q=8`, once b is large enough that BLIND discards less than 1/4 at each next prime.

The arithmetical distinction from BLIND is that a finite segment of the path, with **the same** primes also resisting all seven searches far beyond that segment, is now realized at prime size controlled in terms of its length. The same small integer in all local coordinates at arbitrarily large periods has still not been constructed, and no global covering conclusion follows.

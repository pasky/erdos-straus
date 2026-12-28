> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Supplement: `UNWIND` §11 and its use in Theorem 10.1, at pin `4e3cc6b04`

**Scope.** I read §§10–11 line by line against the interfaces they cite: `STEER` §§1–4, `notes/z79/WILD_ES.md` §§8–9.3, `notes/z78/WILD_ES.md` §6 and `POINTWISE_OMEGA13.md` Lemma 1.1 in its general cylinder form. I re-derived every exponent and normalization in §11 and checked how §10.2's bound (17) feeds into it. I did not re-prove the inherited inputs themselves: the clean-scale chaining, the log-free zero density (7) in `STEER`, the energy inequality (6) in z79, and the BLIND path law (3).

## Verdicts

| Item | Verdict |
|---|---|
| §11, the (18) avoidance construction | **ACCEPT.** PROVED relative to the stated inputs. Only cosmetic fixes. |
| Thm 10.1, second bullet (dilation exclusion) | **ACCEPT**, relative to §10.2 and §11. |
| Thm 10.1, third bullet (H_ES>H and the sign prescriptions) | **ACCEPT**, relative to `STEER`. |
| Thm 10.1, first bullet (common winding ≪p^{1/23}) | **ACCEPT-WITH-FIXES.** The proof is fine, but its stated inputs are incomplete (local labelling gap). |

I found no fatal gap and no averaging leak.

## What I verified in §11

1. **The bridge from (17) to (23).**
   - Every budget U,V lies in {kb, ma, ka, mb}, so U,V ≥ a. The interval (12) is therefore (V/U)(1+O(1/a)), and the ratio of the two ends is (b/a)^{±2}.
   - Hence failing (18) forces |b/a−λ₀| ≪ λ₀(f^{−1/3}+1/a).
   - Every one-turn tuple fires the II1 atom (4ab, −e), because p+e=4D₀ab. Avoidance therefore forces 4ab≥f.
   - Combined with b/a≍λ₀≤f^{1/8}, this gives a ≫ f^{7/16}. So the 1/a term is absorbed into W=f^{−1/3}, and every small-a tuple, including (★), is excluded automatically.
   - The (★) endpoint satisfies 4D₀ab−p=a+b with D₀=(f+1)/4, a=1, b=(p+1)/f. Its dilation is about p/f, far outside the menu.

2. **(20) is a count, not just existence.**
   - `STEER` §4 only asserts that a prime exists. But its error accounting gives a weighted prime sum of at least (1−0.206−o(1))·I·x·μ/φ(Q′).
   - Since the minorant B is ≤ F₀ and log p ≤ log 2X, this gives ≫ δX/(φ(Q₀) log X).
   - No auxiliary prime r is needed on the clean-scale route. We need Q₀D≤U=X^{1/A} with A>200, and D=X^{o(1)} because log D ≪ L^{4+ε/4} while log X ≍ L^{4+ε}.

3. **(19) and (21).**
   - The cylinder C fixed by a line consists of unit prefixes on at most ω(h) primes below f. The bound P(C|avoid) ≤ β^s P(C), plus Bayes, gives δ′ ≤ β^{ω(h)}δ.
   - The majorant V ≥ F holds pointwise. Since 1−ΣI_lG_l = F, we get E V = δ′ + E(ΣI_l(G_l−u_l))² ≤ δ′ + n₀²·2^{−τ/(2L)}. With the stated τ this is ≤ δ′ + e^{−3S}/100 ≤ δ′ + δ/100.
   - Energy (6) holds on any further prefix cylinder and needs no local-lemma hypothesis on the new fibre, so reusing the original S and δ in τ is legitimate.
   - Fourier step:
     - V is nonnegative, so every coefficient is at most the mean.
     - There are O(D²) frequencies, each geometric sum is at most D, and D³ ≪ X^{1/15−1/200} ≤ N·g/Q₀.
     - The replacement of zero digits by unit digits preserves the full-period mean.
     - When gcd(j,h)>1 the line contains no primes in (X,2X), because h<X.

4. **(22) and the normalization, which is where an averaging leak would hide.**
   - The ratio of (21) to (20) is bounded pointwise by (log X/X)·Σ N β^{ω(h)} g·1[j≡r₀ mod g]. The δ and Q₀ of the chosen fibre cancel *before* any expectation is taken.
   - The event {t|Q, r₀≡j mod t} is contained in {z≡j mod t}, so (3) gives the bound C·8^{ω(t)}/φ(t) even though the projection was chosen adaptively.
   - Q is supported on primes ≤ Y together with f, because B=L^{4+ε}<Y=L^K. The f-part contributes at most f, and only when f|h.
   - The good event has probability >1/2, so Markov yields one good sample.

5. **Box sums.**
   - **Small boxes** (JK ≤ X^{1/2}, the D₀-line, N≍X/(JK)):
     - The window counts are O(WK) at fixed a and O(WJ) at fixed b. Both are ≥ f^{5/48}, so the counts are not empty-window artefacts.
     - Hölder with weight f·1[f|ab] gives W^{1−1/l}f^{1/l}·polylog.
   - **Large boxes**:
     - Here J ≥ X^{1/4−o(1)}. The lines are p=(4aD₀l₀−1)e−4a²D₀ and p=4aD₀l₀d−4a²D₀−l₀, both checked.
     - The allowance is N≍WK/Z ≥ f^{−1/3}X^{1/10}, which is ≥ X^{1/15}. The steps are ≤ X/√K.
     - The f-weight has bounded average because J≫f, and in the d-line case f|h pins a to one residue class.
     - The normalized cost is NJTZ/X·f^{1/l}, which is about W·f^{1/l+o(1)}, using T≍X/(JK).
   - **Total.** With l=100 and at most f^{1/4} centres, both kinds of box cost f^{1/4−0.33+0.01+o(1)} = f^{−0.073+o(1)}. This is o(1/log X), since log X ≍ L^{4+ε}.

6. **Theorem 10.1 parameters.**
   - Take H=f^{1/8}. Then log H = L/8 ≥ (log p)^κ whenever κ(4+ε)<1.
   - The menu {t/s} has at most H² = f^{1/4} points in [1, f^{1/8}].
   - Relative distance at most H^{−3} implies log distance at most 2f^{−3/8} < f^{−1/3}.
   - H_ES = f > H, and the sign prescriptions come from the constant-density case of `STEER` (R_q=8).

## Required corrections

- **C1 (local, inputs of Thm 10.1, first bullet).**
  - The common odd winding ≪p^{1/23} rests on the following chain:
    - `SPLICE` §11, second bullet, which depends on `SPLICE` §§4, 7.1 and 10.
    - `SPLICE` §7.1 in turn takes `FLOW` §§2–8 and 13 "as stated, not as reviewed".
    - On the UNWIND side it also uses §7.2 (geodesic reinterleaving with the words fixed), §9 (4us>p) and §10.1 (4s²/p lies in (12)).
  - The §10 header and the §0 Label should list all of these.
  - The phrase "possible by strictness of the pressure input here" should be replaced by a citation of `FLOW` §13 via `SPLICE` §7.1.
  - Alternatives:
    - Prove a robust version of UNWIND §§4–5 directly.
    - Or state the reviewed-input fallback. `SPLICE` §11's first bullet, relative to the `WINDSEMI` §19 pressure (δ>9/11), gives a common winding ≪p^{1/11} at all large p. That fallback is still relative to the unreviewed `SPLICE` §§4, 7, 10.
  - The second and third bullets are unaffected.
- **C2 (scope prose, §10).** "Exponentially many small relative bands" should read "at most f^{1/4}=H² bands of relative width f^{−1/3}". The count is exponential in log f, not in log p.
- **C3 (cosmetic, §11.1).** Add the one-line derivation of the count (20) from the weighted sum in `STEER` §4, since `STEER` itself only asserts existence. Cite the general cylinder form of Lemma 1.1 (R48b D5) for (19).
- **C4 (cosmetic, §11.2).** State that (21) counts integers, and that V and u_l are rebuilt for each fixed line (h,j). This is harmless because the lines are independent of z.
- **C5 (cosmetic, §11.3).** In the small-box weighting, write O(J/f + 1[J≥f/2]) multiples of f, and the same with K. When the single-multiple case occurs, f ≤ 2J (resp. f ≤ 2K), so the bound ≪WJK still holds.

## Residual reliance, not re-verified

These inputs were taken as stated, not re-proved:

- the `STEER` clean scales and log-free density (7) (MV III draft Thm 28.14);
- z79 §9.2's energy inequality (6) and its minorant constants 0.99 and 1.03;
- the BLIND/`STEER` path law (3) and the Markov bounds (4)–(5);
- the ET seven-row atom table in z78 §6;
- §7.1's geometric clock model behind (12), which I had previously checked by reading only.

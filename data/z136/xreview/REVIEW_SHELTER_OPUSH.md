# REVIEW_SHELTER_OPUSH — hostile cross-lab audit of SHELTER §7 at `ee5980d31`

Reviewer: Claude (Opus), independent of the Astra author. Object: `ee5980d31:notes/z136/SHELTER.md` §7 (Sharpness of the
cubic example for fixed odd denominator) and the §0 "Supplement §7" lines. §§1–6 were **not** re-audited. They are used
only as cited: §2 surface/positivity, §6 lower construction (reviewed in F).

**Verdict: ACCEPT-WITH-FIXES** (all fixes minor or expository; no mathematical gap found). Triage BARRIER-SCOPED is
appropriate. No CLAIMED proof of ES; no major flaw.

## 1. BP transfer (Theorem 1.3 versus Cor. 1.4)
Fetched BP 2612.02325v1. Its sha256 `2233225…6c2e` matches `data/z136/PRIORITY/sources.tsv`. Read Thm 1.3, Cor. 1.4,
Lemma 2.3 and the proof of Thm 3.1 (pp. 2–3, 6, 8–9).
* Thm 1.3 really gives what §7 needs. For fixed `V` of degree ≤D there are ≤C subvarieties `Y_i` with open
  `U_i ⊂ (Y_i)_sm` and `V(ℚ)=∪U_i(ℚ)`. The cover is "independent of P" (stated explicitly after (1.3)). It depends on ε,
  which §7 allows. `N_{U_i}(P) ≤ C P^{a(Y_i)+ε}`. Cor. 1.4 alone would not suffice, because the polynomial curves met by
  counted points have positive threshold. The note says this correctly.
* Strata: the dilated `V_3⊂𝔸³` (coordinates `x,G,L`) is geometrically integral (linear in L with coprime coefficients),
  so the only 2-dimensional `Y_i` is V. Its threshold is 0 by THROAT §7 (two-form section of K+B). I only skimmed this
  and did not re-audit it; it was reviewed in THROAT D/E/F. Points have threshold 0, and curves of threshold 0 give
  `P^ε`. Lemma 2.3: positive threshold ⇔ polynomial curve, with a birational `𝔸¹_ℚ→Y` over **ℚ** (since `R≅ℙ¹_ℚ`).
  Correct.
* Heights: `n x, n⁶J, n⁶L, n⁷G` are integral and `≤ n^{O(1)}H⁴`, so `P=H^{O(1)}`. Correct.
* Label: Thm 1.3 is conditional on (V) exactly as Cor. 1.4 is (BP prove both from Prop. 3.2). The label "CONDITIONAL on BP
  Thm 1.3 under the same Vojta input" is accurate.

## 2. Denominator dependence (hand-checked)
* `J=m³X³u/(n³v)` and `v|Z³|n³X³` give `n⁶J∈ℤ`; L is symmetric. Correct.
* G at `l∤n`. If `l|X` then `v_l(x−1)=0` and J is l-integral (`v_l Z≤v_l X`). If `l∤X`, then `v_l(x−1)=v_l(R)` and
  `x≡1`, `w≡−1 mod l^{v_l R}`, so `J≡−1`. Correct.
* At `l^e∥n` with `k=v_l(x−1)>0`: `v_l(mX−n)>e` forces `v_l(mX)=e`, so `v_l X≤e`. For `k>e`, `v_l R=k−v_l X≥k−e>0`.
  This gives `J≡−1 mod l^{k−v_l X}` and `v_l G≥−e`. For `k≤e` (including k≤0, where `k≥−e`) the crude bound
  `v_l G≥−6e−k` holds. So `n⁷G` is integral. Correct.
* Bounded parameter denominators: the rational-root argument on `N·n·x(t)−N·mX` gives `s | lc`. Correct.
* `B(w)≫|t|^{U+V}`: with s bounded, Bézout bounds the gcd of the cleared values, and `|r|≥|t|`. Correct. Divisor
  multiplicity `τ(mX)`. Correct.

## 3. Degree lemma (line-by-line)
Checked by hand: `PQ|x³` (valuations `|j−3a|≤3a`); `x−1|P+Q`; evenness; `U≥K`; `P|D³`; `D|F+Q` with `F+Q≠0` (otherwise
`P=−xQ<0`); and `U/3≤deg D≤max(U−K,V)`.
* **K=2**: x is irreducible (no real roots). Correct. The wording "a power of one irreducible polynomial … and degree two"
  is clumsy (fix F3).
* **K≥6, U>K**: I enumerated `(K,U,V)`. Only `(6,10,0)` with deg D=4 survives. Then D is irreducible ⇒ `4|U`; distinct
  quadratics ⇒ exponents {2,3} ⇒ `f₁f₂|h+c`; `D=f²` ⇒ `bcf³−c²f²−bf` is not ∝ f³. Correct. `c>0` and `b>0` correct.
* **U=K≥6**: only (6,2) and (6,4) survive. deg D is even, so 2 or 4.
  * deg D=4: Q ∝ `(c+P/D)²`, and `P/D` is an irreducible quadratic dividing D, so `1+Q≢0`. Correct.
  * deg D=2, V=2: `f(ζ)=1/λ>0` against `f³=−1`. Correct.
  * V=4 squarefree: `x=kfQ` gives `1+f³=Q(kf−1)`, impossible at a complex t with `f=1/k`. Correct; the note's "at f=1/k"
    should say over ℂ, since f may not take that value on ℝ.
  * `Q=h²`: `d=1, cb=±1, ab²=1, a|b|=1`, so `a=c=1, b=±1`. Rationality of z: the centre comes from D, and slope `s∈ℚ`
    from the linear coefficient `±2/s` of Q. Correct. The 2-adic exclusion is correct: `v₂<0` / `x≡2 (4)` / `x≡3 (4)`.
* **Quartic**: the reduction to `x−1|f^k+α^k`, k≤5, is correct (k=0 impossible, `|i−j|≤|i|+|j|≤5`; f=g is included).
  Simple roots hold because `f'=0` only at z=0, where f=1 (should be stated, F3). Moduli: `|q_i(ι)|=|f(ζ)|=α`.
  Product `=−α²`, so `b₁=b₂`, `c=1±h`, `b≠0`. Argument enumeration for k≤5: only `{π/5,3π/5}` has a distinct
  upper-half-plane pair with positive cosine sum (k=4 gives sum 0). Then `α=8/11`, `b²=4/11`, `x=((11u)²+44)/64`, and
  `v₂(u²+44)≤4`. Correct.

**Replays** (scratch `/tmp/tmp.XTKF6b133m`; sympy; `ulimit -v 2e6`; <45 s; one process):
* (6,4) curve `f=1+z², h=z²±z+1, x=1+f³+h²`: J, L, G are polynomial; `JL=x⁶`; `(x−1)G−1=J`; `Res(f,h)=1`; integral
  quotients for `f|1+h²` and `h|1+f³`.
* Quartic: `x−1 | f⁵+α⁵` exactly, `f|x`, closed form identical.
* `max v₂(u²+44)=4` over `|p|≤200, q<40`.
* The §6 curve has K=4 and U+V=12, so the lemma is tight.

## 4. Falsifier found: **4|m is necessary, not just convenient**
The (6,4) curve the proof excludes 2-adically gives genuine tuples once `4∤m`. Take `n=m=1`, `X=x(z)`, `R=X−1`, `Z=X`,
`w=f³/h²`. Then `w≡−1 mod R` (`f³+h²=R`, h a unit mod R) and `B(w)=f³h²|X³`. This holds for all integers z: replayed for
`|z|≤60`, 121/121 valid. The same works for every odd n with m=n. With `B(w)≍z¹⁰` and `mX≍z⁶` this gives
`≫H^{1/10}` tuples, so the stated bound `H^{1/12+ε}` is **false without 4|m**. The note's "Here require 4|m" is right,
but the reason should be recorded (F1).

## 5. Required fixes (by location)
* **F1 (§7, after the Theorem; also §0 Supplement §7)**: state that 4|m is necessary. The curve
  `x=1+(1+z²)³+(z²±z+1)²` at `n=m=1` (or m=n) gives `≫H^{1/10}`. This is also a cheap falsifier record (METHOD-CX-type)
  for any attempt to drop the condition.
* **F2 (§7 "on each such curve…")**: state explicitly that rational smooth points lift to rational parameters, because the
  BP Lemma 2.3 normalization is `ℙ¹_ℚ` and the map is an isomorphism over `Y_sm`.
* **F3 (degree lemma)**: reword the K=2 sentence (x is irreducible). In the V=4 squarefree case, evaluate at a complex
  root of `f−1/k`. In the quartic case, justify squarefreeness of `f^k+α^k`.
* **F4 (§0 Review)**: replace "review owed" with this review; no other review of §7.
* **WAVES line**: the proposed line is accurate but under-scoped. Suggested: "SHELTER §7: at fixed odd n, the cubic-budget
  count (`4|m`, `B(w)≤H`, `B(w)|Z³`) is `≪_{n,ε}H^{1/12+ε}`, CONDITIONAL on BP Thm 1.3 (+(V)); the exponent is sharp for
  `3|n` (§6, PROVED). Not uniform in n; 4|m is necessary (`n=m=1` gives `H^{1/10}`). BARRIER-SCOPED."

## 6. Coverage and what was not checked
Hand-checked: all of §7 line by line, BP Thm 1.3, Cor. 1.4 and Lemma 2.3 against the PDF text, and the dilation and
denominator bounds.

Not checked:
* BP's proof, (V), or OAI26.
* THROAT §7's threshold-zero two-form argument (skimmed only).
* §6's lower construction beyond degree consistency (relied on review F).
* §§1–5.
* Whether Theorem 1.3's cover is effective (it is not; that is not needed).

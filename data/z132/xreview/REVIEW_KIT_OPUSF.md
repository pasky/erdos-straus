# Hostile review: z132 KIT at `5f6d09278` (focus: new §7 and the §0 changes)

Reviewer: Claude Opus (pi side-agent z132-rkitf). Author: Astra. This is a cross-lab review.
Object: `git show 5f6d09278:notes/z132/KIT.md` and `git diff d08def5d9..5f6d09278`. The diff touches only
`notes/z132/KIT.md` (+66/−2). It changes §0 (a new §7 Result and Label, the Scope wording and the Triage wording) and
adds §7 (7.1–7.4). **No scripts or data are in the diff**, so there is nothing to replay from the lane itself.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL is correct. Label: §7 CONDITIONAL (Dirichlet GRH + Dedekind ERH), as the
note states. No CLAIMED proof. I found no major flaw. There is one local proof slip in §7.3 (R1). Its fix is one sentence
and does not change any stated bound.

## 1. What §7 proves, and what it does not

* **Proved, modulo R1** (under the §4 product law, in the *banks* outcome of §1, at `V=10⁸lw`, `Z₀=X¹⁰⁰`):
  (A2) no nonprincipal χ mod B′ satisfies (6) if χ has prime order `≤X^.01`, or if the product of its nontrivial local
  orders is `≤X^.01`; (A1) the pair products `qq′` (q≠q′ in the bank) generate `G=(ℤ/B′)^×`.
* **What it does not give.** Bridging needs `−1 ∈ {P∏_S q : S ⊆ A_i, |S| odd}` in G, i.e. one exponent in {0,1} per
  prime. Equivalently, by the §4 Fourier argument, no χ may satisfy (6). A1 only excludes containment of all pair
  products in a proper subgroup. Generation allows words with repetitions and unbounded length, so A1 yields no label m.
  The note says this itself (§7 preamble; last paragraph of 7.4; Scope "generation with repetitions … need not join
  them"). That statement is correct and has to stay.
* **Exact residual** (my sharpening; it can be checked from the note). After §4 and §7, (6) can still hold only for
  (a) characters whose nontrivial local orders have product `>X^.01` and which are not of prime order, and
  (b) for primes `r>X^.01` (where off §7.1 the order‑r characters form a single cyclic group), the order‑r characters
  *other than* the chosen representative. The representative itself cannot satisfy (6): §4's list bound
  `|avg χ| ≤ 1−w^−4` is incompatible with (6), since (6) forces `|avg χ| ≥ 1−4log(4Y)/n` and `n ≫ V w⁴`. Recommended
  for the last paragraph of §7.4 (S2).
* **Method ceiling (Assessment).** The §7.2/7.3 engine needs the GRH Kummer error `√U·(s³l²+sV)²` to be `<U`, and
  2^−h to beat the number of character tuples. So it is structurally capped at local orders `s ≤ U^{c}` with bounded
  product. Characters of order comparable to `z−1`, which are where (6) can live, are out of reach of the construction,
  not merely of the constants. This fits the note's own "nothing here removes it".

## 2. Line-by-line check of §7

**Preamble / A2 statement.** Consistent with §4 (bank primes `q≤64X < Z₀`, so they are coprime to B′; `Ω(B′) ≤ log(2Y)/log Z₀ ≈ 10⁶w ≤ 2·10⁶w`). ✓

**7.1 ambient budget.** μ-mass of a set S of B′ is at most `|S|·O(L/V)/(≫N′D′/l)`, with `N′ ≍ Y/(P₀V)`, giving
`|S|·O(L l P₀/(Y D₀))`. With `|S|=(D₀Y/P₀)X^−.005` this is `O(L l X^−.005) = O(l L^−4) = o(1)`. ✓
(`X^.005 = L⁵` is used, since `X=L^1000`.)
* Squarefree: `∑_{z>Z₀} 3D₀Y/(z²P₀) ≤ (D₀Y/P₀)X^−100`. The tail `z²>Y/P₀` costs `O(√(YP₀)) = Y^{.51+o(1)}`, far below `Y^{.98}`. ✓
* Shared `r>Y^.05`: `∑_r 2Y(V/r)² = O(Y^.95V²)` against `Y^{.98−o(1)}`. ✓
* `X^.01<r≤Y^.05`: "since r<2U_j" holds only for *nonempty* dyads. The note says "on each nonempty dyad", so ✓.
  With `D≤Y/P₀` the total is `(D₀Y/P₀)X^−.01V²`, and `V² = polylog L ≪ X^.005`. ✓
  With `D>Y/P₀`: `r∤P₀` because `r>X^.01 ≫ 2l²`, so the twists `ξη` mod `rP₀` are nonprincipal. GRH gives `√U V²` per
  factor. The error per class is `(2Y/D)·Y^.05·√D V⁶ ≤ Y^{.55+o(1)}`, and the main part is `(Y/P₀)X^−.01·V`. ✓

**7.2 Kummer estimate (11).** I checked each step.
* Characters of exact order s mod z (z≡1 mod s) = the φ(s) Galois conjugates of the s-th power symbol at the primes
  𝔭|z of `ℚ(ζ_s)`. ✓ (Replayed: `∑_{ord θ=s}θ(A) = ∑_{d|s} μ(s/d)·d·1[A∈(ℤ/z)^{×d}]` agrees with direct computation
  for s∈{2,3,4,5,6,12}, all z<400, five A's including an inverse.)
* For `a≠0`, a distinct bank prime q with exponent ±1, reduced to ±1 or s−1, is coprime to s, `q∤s`, and q is
  unramified in K. This gives total ramification, so the degree is s and the Kummer character is ramified at q. Since
  `q∤P₀`, the product with `ξ∘N` stays nonprincipal. ✓ This uses that the h primes are **distinct**, and the note
  requires that.
* Conductor: `log A = O(s·h·l) = O(sl²)`, `disc(x^s−A) = ±s^sA^{s−1}`, and its norm has log `O(s³l²)`;
  conductor–discriminant applies, `𝔣(ξ∘N) | P₀𝒪_K`, `log|d_K| ≤ s log s`. Under GRH the explicit formula gives
  `√U·X^{.06+o(1)} ≤ √U X^.2`. ✓ Removing degree ≥2 primes costs `O(s√U)`.
  *Wording (S4):* "omitted ramification … lie below U at degree one" is loose. Ramified primes over s, q or P₀ can have
  norm `p^f ∈ (U,2U]` at high residue degree, but there are only `O(s(ω(s)+h+ω(P₀)))` of them. That is negligible.
  Say so.
* Exceptional ξ: if ξ∘N is principal, ξ is trivial on primes ≡1 (s) coprime to P₀. So ξ factors through
  `(ℤ/gcd(s,P₀))^×`, which gives `≤φ(gcd(s,P₀)) ≤ φ(s)` exceptions. ✓ (Replayed by brute force for five (s,P₀): the count
  equals `φ(gcd(s,P₀))` every time.)
* The trivial bound `|S_s| ≤ φ(s)(U/s+1) ≤ 2U` holds since `s<U`. ✓

**7.3 averaging.**
* (6) implies the sample average of F is `≥ 1−2h log(4Y)/n > 1/2`, because `n=e^{w^1.2} ≫ 40 l·V ≍ e^{2w}w`. ✓
* The F expansion: `c_0=2^−h`, `∑|c_a|=1`. ✓ (Replayed numerically, h=6, both signs.)
* Enlarging to repeated primes before the expansion is legitimate, since `F≥0` and the sum only grows. The sum factors
  over j. ✓ Counting pairs (B′,χ) through ordered supports, local characters and e overcounts by at most k!, so it is
  an upper bound. ✓ The prime-order case does not blow up even though there are `r^k` characters: the condition `z_j≡1 (r)`
  cancels the r^k inside `|S_r| ≤ 2U`. ✓
* Order-tuple count: by Rankin, `#{(s_j)_{j≤k}: s_j≥2, ∏s_j≤M} ≤ M²(ζ(2)−1)^k`. ✓ (Replayed M=10⁴, k≤7.) The dyads give
  `V^k = exp(O(w²)) = X^{o(1)}`. ✓
* **R1 (required fix): "also valid for the constant term except for ≤X^.01 characters ξ, using just the exceptional
  list for s₁" is false as written.** If ξ is exceptional for some `s_j` (j≥2) but not for s₁, then
  `S_{s_j}(0,ξ;U_j) ≍ U_j/log U_j`, and the constant term is not `≤2^−h√D(CX^.2)^k`. Bounding only the s₁ factor gives
  `2^{k−h}X^{.2}D/√U₁` per ξ. Summed over e for `D>Y/P₀`, that is `≍ Y·X^{−49.8}2^{k−h}`, while the budget is
  `(D₀Y/P₀)X^−5 = Y·X^{−(2·10⁶−o(1))w}`. So the argument as written does **not** close.
  **The fix:** take the *union* of the exceptional lists over all j. Off the union every factor obeys (11), so the
  constant term is `≤2^−h√D(CX^.2)^k`. The union has size `≤∑_jφ(gcd(s_j,P₀))`. In the prime-order case that is one list,
  of size `≤φ(r)`. In the product case it is `≤∑s_j ≤ ∏s_j ≤ X^.01`. So the stated "≤X^.01" and every later display
  remain correct. This is a local repair, not a gap in the result.
* The displays `(3Y/P₀)(X^−40+2^{k−h})` and `2Y(Y^−.45+X^.01 2^{k−h}/φ(P₀))` hold, and
  `(CX^.2)^k ≤ Y^{.004(1+o(1))} ≪ √D·Y^−.45`. ✓ Then `2^−h = X^−6.93`, with `X^{.02}`(tuples)·`X^{.01}`(ξ)·`X^{o(1)}`.
  The total is `O((D₀Y/P₀)X^−5)`, which fits the 7.1 budget uniformly per bank. ✓

**7.4 generation.** A proper subgroup gives a prime-order χ that kills the pairs. With three or more primes its values
are constant ±1 (checked over μ_r for r=2,3,5,7: the only solutions are all equal to ±1, and ±1 forces 1 for odd r). For
`r≤X^.01` this case is A2. For `r>X^.01`, off 7.1 at most one component has `r|z−1`, so the order‑r characters share a
kernel. There is one representative per r, chosen from B′ alone, with `O(w²)` (≤O(V)) of them `≤ n^.1`. §4's list
conclusion then applies, and so does the (3) atom bound `≪ l/Z₀`. ✓ A1 follows.

## 3. Form / labels / scope

* **F1 (required):** in §7 "We do not obtain (1) or (2) here at the §6 scale", "(1)/(2)" clashes with equations (1),(2)
  of §§1–2. Write "assertions 1–2".
* **F2 (required):** the §0 Result (§7) should state that it holds in the **banks outcome of §1** and is "almost all"
  for the **§4 product law** (μ × |A_i|/W). As it stands, "on almost all bank/arrival pairs" leaves the law implicit.
* **F3 (required at export):** update `Review: none` to cite this file (and the other lab reviews).
* **S2 (recommended):** add the exact residual of §1 above to the last paragraph of §7.4.
* **S4 (recommended):** the 7.2 ramified-prime wording (§2 above).
* The labels are appropriate. §7 is CONDITIONAL on Dedekind ERH; the reported external Lean verification is described as
  unrefereed and not replayed, and the claim must not be upgraded on that basis alone. §7 does not use Hughes: it lives
  on the banks branch. Triage NULL and STATUS delta none are correct. A1/A2 are partial transfers that do not change
  the barrier picture. The falsifier table is unaffected: §7 makes no new numerical predictions and never multiplies
  primes across banks. The work is numerically vacuous (§4 alone needs `.4w^1.2>10w`, i.e. `w>~10⁷`), as already scoped.

## 4. Coverage

**Hand-checked:** all of §7 (7.1–7.4) line by line, including every exponent comparison; the consistency of §7 with
§§2–4 at the inputs it uses: (2), (3), §4's list clause, n vs V, h; and the §0 changes.
**Replayed:** these were toy sanity checks, not certificates. I used a unique `mktemp -d` scratch directory, uv+sympy,
`ulimit -v 2 GB` and runs under 90 s:
* the F expansion;
* the odd-subset Fourier coefficient identity on `(ℤ/1001)^×` with a 9-prime bank, for 20 characters;
* the exact-order character-sum identity;
* the exceptional-ξ counts;
* the Rankin tuple count;
* the sign argument;
* toy square-root cancellation of S_s for a≠0: at s=2,3,5 with U=2·10⁴, |S| is ≤71 against ≈1930 for a=0.

**Not checked:** CUT §§1–4, z129 CHARGE, §§1–6 beyond the inputs §7 consumes, the GRH explicit-formula constant in
z126 UNROLL §11, and the external ERH verification. I did not attempt an effective onset.

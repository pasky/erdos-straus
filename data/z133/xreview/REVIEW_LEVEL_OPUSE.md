# Hostile cross-lab review — z133 LEVEL §7 (c8846bca7), reviewer Opus (Claude)

Target: `git show c8846bca7:notes/z133/LEVEL.md`, diff `fc9381974..c8846bca7` = 13 added lines to the note only
(one §0 "Result" line, new §7 "Exact deficit across the free character"). No scripts or data changed in that range.

**Verdict: ACCEPT-WITH-FIXES.** The mathematics of §7 is correct (given §§5–6 as stated). The framing overstates it: §7 is an
immediate Fourier-inversion restatement of §5 (miss) + §6.2 (8) (low-order transforms small). It has no arithmetic
content of its own. **Triage for §7: NULL** (a WAVES clause at most; no FRONTIER §3/§4/§6 line, no STATUS change). The note-level triage
BARRIER-SCOPED and "STATUS delta: none" are unaffected.

## 1. Line-by-line check of §7

Setting: retained k of §6, H = ker (·/q) on (ℤ/k)^×, μ = law on H of a uniform divisor z of s², targets a of (3).

1. **μ lives on H, targets lie in H.** Primes l | s have (l/q)=+1 by (2), (s,k)=1 since (x,k)=1. I target −s/p:
   (−1/q)(s/q)(p/q) = (−1)(+1)(−1) = +1; II target −p/4: (−1)(−1)=+1. ✓ (the note says this in §1 ("both targets have
   positive character at q"); §7 should cite it.)
2. **Full sum = 0.** ∑_{χ∈Ĥ} μ̂(χ) χ̄(a) = |H| μ(a). μ(a)=0 needs: no z | s² in class a. By (3) such a z is exactly a
   debt-one lift at x; §5 (x′=x, s′=s: s<k p^{−δ}<p^{.5−11δ/4} ✓, r | x′ ✓) excludes every lift with debt ≤p^δ at x,
   and §6 retains §5. ✓
3. **Transform factorization.** μ̂(χ)=∏_{l|s} (2e_l+1)^{−1} ∑_{j=0}^{2e_l} χ(l)^j, e_l=v_l(s). B | x (from n≡−p/q mod B,
   B odd) and t ≠ r, so every t | B divides s with e_t ≥ 1. ✓
4. **Pairing bound.** e pairs among 2e+1 terms, fraction 2e/(2e+1) ≥ 2/3 ✓. |(u^j+u^{j+1})/2| = √((1+Re u)/2) ≤
   1−(1−Re u)/4 ⟺ 0 ≤ y²/16 (y=1−Re u) ✓. Hence factor ≤ 1−(1−Re u)/6 (step left implicit in the note), product over t
   ≤ exp(−∑(1−Re χ(t))/6) < exp(−m/600) by (8). ✓ (Numerically replayed: max of both inequalities' violation = 0.0 on a
   grid, e=1..7.)
5. **Count of low-order characters.** ≤ q·(J²)^{ω(n)} ≤ q(2J²)^{100w}; log = O(w L^{.1}) = o(L^{.15}) = o(m) with the
   §6.1 m=⌈L^{.15}⌉ (not the §3 m=⌈100w⌉ — §7 should say which m). ✓
6. **First estimate.** High-order sum = 0 − 1 − (orders 2..J) = −1 + O(exp(o(m)−m/600)) ⊂ −1 + O(exp(−m/1000)). ✓
7. **Second estimate.** Parseval ∑_χ|μ̂|² = |H|∑_h μ(h)² ≥ |H|/|supp μ| ≥ |H|/τ(s²) (Cauchy–Schwarz). Subtracting the
   trivial character (1) and orders ≤J (exp(o(m)−m/300)) and using τ(s²)=p^{o(1)}, φ(k) ≥ K p^{−o(1)} gives (10). ✓
   The note omits the subtraction and the τ(s²)=p^{o(1)} step; both are routine.
8. **"Persists under any nonnegative probability weights on these k."** True, but only by convexity of numbers that are
   each −1+O(ε). H varies with k, so no common spectral object is averaged. It says nothing about weights that include k
   outside the retained set.
9. **Label "same inputs as §6".** Correct: (8) is §6.2, which uses Dedekind ERH + the KIT §7.2 Hecke input. §7 itself
   adds only Fourier inversion, Parseval and the divisor bound.

Replay (scratch mktemp dir, uv, ulimit -v 1e6, <1 s): on the four §1 substitution examples
(409,19,107,1), (2521,11,211,3), (3361,11,281,3), (2521,23,53,12) with H = squares mod prime k, I computed the full
character sum ∑_χ μ̂(χ)χ̄(a) explicitly for both targets. It is 0 for the three missing examples and |H|μ(a)=0.7333 for the hit example (targets 9, 8). Parseval matches
|H|∑μ² and ≥ |H|/τ(s²). This only checks the identities, not the asymptotic order cut-off (meaningless at these sizes).

## 2. Substantive critique (debate)

* **No new information.** For *any* group H, any measure μ supported on few points with small low-order transforms, and any
  a ∉ supp μ, the high-order part of the inversion sum is exactly −1 up to the low-order error. The second estimate in (10)
  holds for *every* measure with p^{o(1)} support in a group of size K p^{−o(1)}: it is a sparsity fact, not ES arithmetic.
  So §7 = "§6 small-quotient equidistribution + §5 miss", written in Fourier form. §6's own "every small quotient test can
  succeed while the full class fails" already says this.
* **"Coherent negative contribution … precisely on an unpaid population"** reads like a positivity barrier for weighted
  spectral methods. On these k the class is *known* empty, so every correct method must fail there. The only method-scoped
  content is: "controlling characters of order ≤ J (or by conductor ≤ anything implied) cannot detect the miss". That is §6
  verbatim. No new class of proofs is excluded. A FRONTIER entry would double-count §6.
* **"Here it is order, not conductor, being cut off."** Fine, but a reader may infer a conductor statement was considered and
  failed. Nothing about conductor cut-offs is shown.
* **Heading "across the free character".** The free (quadratic) character at q is *not* in Ĥ (H is its kernel); the sum
  runs over characters of H. The heading is misleading.
* Scope paragraph of §0 still applies (no payment, no ES). §7 does not violate F1–F4 (no hit claimed).

## 3. Required fixes (by location)

1. **§0, the new "Result: §7 …" line:** add "an immediate corollary (Fourier inversion + Parseval) of §5 and §6.2 (8); no
   new arithmetic input" and the label word explicitly: "Label: CONDITIONAL, same inputs as §6".
2. **§7 heading:** replace "across the free character" (e.g. "Fourier form of the §§5–6 miss on H").
3. **§7 proof:** (a) cite §1 for a ∈ H; (b) say m is the §6.1 m; (c) write the 2/3-pairing step as factor
   ≤ 1−(1−Re u)/6; (d) in Parseval, subtract the trivial and order-≤J characters and invoke τ(s²)=p^{o(1)}.
4. **§7 last two sentences:** say that the second estimate holds for every measure with p^{o(1)} support (non-arithmetic).
   Say that "persists under weights" is convexity over the retained k only. Drop or qualify "coherent negative
   contribution", which suggests a barrier beyond §6.
5. **Triage:** record §7 as NULL (WAVES clause only); do not add a FRONTIER line for it.

## 4. Coverage / not checked
Checked: all of §7 line by line; the new §0 line; the dependencies of §7 on §1 (targets, (3)), §5 (applicability at x′=x),
§6.1 (m, list), §6.2 ((8), character count), §6.3 (B | s). Not re-verified: the proofs of §§2–6 themselves (the sieve, (5),
(7), (8), the Hecke/Kummer estimate (9), the deletion counts), which are outside the "latest changes" scope and are taken as
stated. No Lean formalization exists. No sweeps run.

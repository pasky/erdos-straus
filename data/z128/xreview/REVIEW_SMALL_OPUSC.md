# Hostile cross-lab review of z128 SMALL (`notes/z128/SMALL.md` at 78d9b4014)

Reviewer: Claude Opus (side agent z128-rsmallc), independent of the Astra author. Diff `752b47eba..78d9b4014` contains only
the note (144 lines, no scripts or data). Read via `git show`; nothing in the work was changed.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in §§1–7. All required fixes are about scope, comparison
and labels (F1–F4). No CLAIMED ES proof is made, and none is implied. Triage RECORD (repository comparison) is
appropriate once F1–F3 are applied. The STATUS row must be a *replacement or merge*, not an added row.

## 1. What is claimed (restated precisely)

Take `p≡1 (8)` and q the least prime `≡3 (4)` with `(q/p)=−1` (call it `q₃`). For `U=⌈log q₃⌉` large there is
`k=q₃S≡3 (8)` with `log k≪U^51`, together with a linked packet `4/p=1/x+1/y+1/z`, `x=(p+k)/4`, `den z=r²`, `(r,2p)=1`,
`rad r|y`, and `log(1+cap)≪log U·log₂U`. Relative to Lean-checked Dirichlet GRH (unrefereed), the same holds with
`q=ℓ`, the least nonresidue. The case `ℓ≡3 (4)` is just `q₃=ℓ` and needs no GRH. The p-scale corollaries are
`log(1+e*(p))≪log₂p·log₃p` unconditionally (via `q₃<p`, CRTWIND L4) and `≪log₃p·log₄p` under GRH (via LLS,
`ℓ≪log²p`). This is a cap-only comparison; the offset is not controlled.

## 2. Line-by-line check of the main deductions

**Packet algebra (§1, §6, §7).** Checked by hand.
* `(ky−px)(kz−px)=(px)²` expands to `k(kyz−px(y+z))+(px)²`. ✓
* With `y=px(1+w)/k` and `z=y/w` we get `1/y+1/z=(1+w)/y=k/(px)`. ✓
* At `l|w` we have `v_l(y)=v_l(x)`, because `l∤k`, `l∤1+w` and `l≠p`. Since `h` is odd and the W₊ exponents (1, 3 or 2)
  match `v_l(x)` mod 2, `v_l(w)−v_l(x)` is even. So `den z` is a square, `rad r|y`, and `ord_l r≤(3h−1)/2`. ✓
* Euler step: `W₊^{(t−1)/2}≡(W₊/t)=−1` and `h/((t−1)/2)` is odd, so `w≡−1 (t)`. At q, `W₊≡−1` and h is odd. ✓
* Funded exponents (`±1` at odd valuation, `0,2` at positive even valuation) satisfy `|e|≤v(x)`, so num·den divides x. ✓
* Replayed in §4 (a).

**Signs (6) and the switch b (§3, §6).** Checked by hand in both branches.
* `(x/q)=(p/q)=(q/p)=−1` and `(G/q)=(p/q)(b/q)`.
  * At `q≡3 (4)` this needs `(b/q)=+1`, giving `(G/q)=−1=(−1/q)`. ✓
  * At `q≡1 (4)` it needs `(b/q)=−1`, giving `(G/q)=+1=(−1/q)`. ✓
* At `t|S`: `(x/t)=(p/t)=(t/p)=+1`, because every prime `3 (4)` below q is positive at p. Note that only primes
  `3 (4)` are ever used below q: the donors, t′, r and s. With `(b/t)=−1` this gives `(G/t)=−1`. ✓
* For t′:
  * `(t′/b)=(−p/b)(q/b)(a/b)`, with `(−1/b)=(p/b)=1`.
  * `(q/b)=(b/q)` and `(a/b)=∏(b/t)=(−1)^size=−(b/q)`, so the product is `−1`.
  * `t′≡3 (4)`, because `qa≡(−1/q)·(−(b/q))=(−1/q)²=1 (4)`. ✓ Replayed in §4 (c).
* `p+k≡b (b²)` gives `b∥x` prime by prime, so b's primes are absent from G and W₊. This is essential: otherwise
  `(G/t)=(x/t)=+1`. ✓

**§2 donors.**
* There are ≈5000 log U primes in `(z/2,z]`, so `binom(·,200 log U)≥U^{322}`. ✓
* `log D₀=a log z=O(Z)` and `log H≈z/2+log b₀=O(Z)`. ✓
* `t≡1 (d)` and `t≡3 (4)` give `2d|t−1` with odd quotient b₀. Pigeonholing over `≤X₀/D` values of b₀ leaves
  `≫#d/log X₀` primes, and t determines d. ✓
* The quotients `H/(db₀)=∏_{l∉d}l` and `h/((t−1)/2)` are odd. ✓
* Real exceptions: the Landau–Page conductor `q₁≤4D₀` is fixed before any d is chosen. If its odd part meets
  `(z/2,z]`, removing one such prime gives `q₁∤4d`. Otherwise `q₁∤4d` already holds, or `q₁|4`, which is not exceptional.
  The non-exceptional primitive sum in (G) then bounds the single-modulus error. The `(B+1)e^{−B}` term is the (G1)
  Deuring–Heilbronn branch with `(1−β)log y≪B`, as in BANK §3. ✓
* This replaces BANK's favourable-class option with omission, which is legitimate. I did **not** re-derive (G) itself:
  provenance is as in H4 Lemma 7b.

**§3 second moment.**
* Diagonal `≤B₁²N`. For `t≠t′`, `(·/tt′)` is a nonprincipal Jacobi symbol with complete sums of size at most `tt′≤X²`,
  so the off-diagonal is `≤X⁴N²`.
* Exceptional pairs number `≤4B₁²/N+4X⁴`, which is `o((B₁/log B₁)²)` because `N=U^55≫log²B₁=O(Z²)`. ✓
* At `q≡3 (4)`, same-sign pairs form at least `1/4` of all pairs, with **no character input**. ✓
* At `q≡1 (4)`, GRH is genuinely needed, since `B₁=q^{o(1)}`. B₁ is superpolynomial in U because
  `log X≍log U·log₂U`, so `√B₁ log²(qB₁)=o(B₁)`. ✓
* `2X⁵<q`, so `(p/r)=(p/s)=1`. ✓

**§4.**
* (2): the fundamental lemma / linear sieve at level `V^{.2}`, with sifting limit `U^{11}` (so s is huge), and
  Mertens give `≍1/log U`. ✓
* (3): Bonferroni at order `j≈log U`. The pointwise truncation error is bounded by the next elementary symmetric
  function: `binom(r−1,j)≤binom(r,j+1)`. ✓ Its sum is `(V/U³)(O(log₂U))^{j+1}/(j+1)!=V U^{−(1−o(1))log₂U}=o(|P|)`. ✓
* Moduli: `d≤U^{11(j+1)}=exp(O(log²U))`, and there are `≤exp(O(log²U))` of them. ✓
* `log(4dq)=O(U)=o(√log V)=o(U^{1.5})`. ✓
* **Real exceptions:** at `q≡3 (4)`, `v↦χ(v²)` has odd order >1, so every twist mod `4dq` is nonreal and has a nonreal
  inducer. The Landau–Page/Siegel zero therefore never enters. ✓
* At `q≡1 (4)` the order-2 character on squares composes to the Legendre symbol mod q, which is real. Hence GRH,
  correctly flagged. Siegel cannot replace GRH here: `V^{1−β}` gives no saving when `log V=U³` and `1−β≫_ε q^{−ε}`.
  So the GRH scope is necessary for this route, not an oversight.
* Coverage: `E|(1+χ)/2|²=1/2+Re Eχ/2≤.51`, and `q·.51^{10U}=e^{−5.7U}`. ✓

**§5 (the central new step).**
* §5.1:
  * `log|F|≥3U⁵log U−O(U⁴)>2U³`, so `|F|>V²`. ✓
  * `Σ_v C_v≤|P|/|F|+O(L log X/log V)=O(U²Z)`. ✓
  * Markov gives `Pr(C_v>U⁹/V)≪U^{−3}log U`. Then Markov on bad blocks and a union over `n=20U` steps give
    `O(U^{−2}log U)`. ✓
  * Order: `v_i−1=2m`, all prime factors of m exceed `U^{11}`, and `4∤v_i−1`. So an order >2 forces
    `ord ξ_{v_i}²>U^{11}`. ✓
  * Arc count: `(v_i−1)(4U^{−12}+2U^{−11})<V/U⁹`, which contradicts `≥V/U⁹` images. ✓
  * The old component is constant on F because F is a single class mod `m₀D_{i−1}`. Squaring kills later components of
    order ≤2. ✓
* **§5.2 (order-two components), checked with extra care.**
  * The D-components are characters mod distinct primes `v_j`. They are trivial or primitive, so no imprimitive
    subtleties arise.
  * With the last nontrivial component quadratic at `v_i`, `ξ(t)=ψ_old(t)(t/v_i)`. Since ±1 are 1/2 apart, closeness
    `≤U^{−17}` prescribes at most one sign per t, or makes the case impossible. ✓
  * `(t/v_i)=−(v_i/t)` because both are `3 (4)`, so each prescription is half the units mod t. With
    `∏t≤X^{100U}=o(V)`, the count is `O(V2^{−100U})`. ✓
  * The union is over `φ(m₀)2^{i−1}≤e^{O(Z)}2^{20U}` old characters, `U^{42}` blocks and 20U steps. Since `Z=o(U)`
    the total is `o(1)`. ✓
  * Independence: `ψ_old` depends only on `v_{<i}`, and the test lists are fixed in §3. ✓
  * The arbitrary `m₀` twist is covered by `φ(m₀)`. ✓
  * Uniformity: no p-dependence enters §5 at all (p only removes one prime from P).
  * Together with §5.1, (4) holds for every ξ with nonprincipal D-part: `≥(U^{42}/2)U^{−34}=U⁸/2`. ✓
* §6 (5): `|cos πθ|≤e^{−π²θ²/2}≤e^{−2θ²}` (replayed). The pure-`m₀` terms give mass `≥1/(2φ(m₀)φ(D))`, and the error is
  `≤e^{−U⁸}`, which is far smaller since `log φ(D)≈20U⁴`. ✓
* Order of choices: a, then t′, then d, then A. The 2-adic lift makes `t′>X`, so `t′∉T`. Linnik gives `log t′=O(Z)`,
  so `t′<q`. ✓ Squarefreeness, `gcd(k,px)=1`, `D|x`. ✓
* §7: for bounded `q₃`, `w=G^{(q−1)/2}` with `(2/q)=1` when `q≡7 (8)`. ✓ Bounded `ℓ≡1 (4)` via z81 Cor P (glanced). ✓

**Sanity versus barriers.** The result reaches, up to constants, the z80 BEYOND_34 §12 / FRONTIER full-support bound
`log L≫log U·log₂U` for synchronized squarefree subset products. Here `log h≈5000Z` and `τ(h)≥|T|=U^{50}`, which needs
`log h≳72Z`. So it attains that barrier rather than contradicting it. CAP_CONST P/PM concern single-carrier donor
populations and do not apply. Computation (`e*≤10` to `10²⁵`) is consistent.

## 3. Required fixes

* **F1 (STATUS delta, §0; required).**
  * "§1B add" violates the STATUS gate: it must replace or merge into the z85 A/B, z120 P and z127 cap clauses.
  * State that the unconditional U is `log q₃` (the least **3 mod 4** prime nonresidue), not the least nonresidue.
    When `ℓ≡1 (4)` and `q₃≫ℓ` (for example ℓ bounded, where z81 P already gives bounded cap), SMALL is **weaker**
    pointwise than z85 B / z120 P at `U=log ℓ`.
  * So the new item supersedes only (i) the p-scale exponent (`log₂p·log₃p` vs `(log₂p)^C`) and (ii) the `U=log ℓ`
    scale when `ℓ≡3 (4)` or under GRH.
* **F2 (§7 second paragraph; required).** "It replaces the unspecified large power C … in z85 B and z120 P" must be
  qualified exactly as in F1. z85 B uses the least nonresidue of any class, and z120 P uses any prime nonresidue Q.
* **F3 (GRH branch trade, §0/§7; required).** Spell out that the GRH branch has `log k≪(log₂p)^{51}`. That is `p^{o(1)}`
  but **not polylogarithmic**, so it gives up z85 B's `4x−p≤(log p)^{O(1)}`. The unconditional branch gives up z127
  LEAST's `p^{θ+ε}` shift and z120 P's three-prime root support. The delta says "retain … trades", but the window loss
  must be visible in the row.
* **F4 (Label; required, minor).**
  * List the internal inputs: CRTWIND L4 (`q<p`), BANK §3 (template for the (G) lower bound; omission variant used),
    z81 CAP_ZERO Cor. P (rel. effective Linnik, bounded ℓ), and LLS Cor. 1.1 (GRH).
  * Note that BV and therefore §4 are ineffective (Siegel–Walfisz). This is consistent with "no effective onset".
* **F5 (optional).**
  * Notation collisions: D is the §2 dyad, ∏v and D₀; d is the §2 modulus, the §4 sieve modulus and the §6 class; a is
    a count and a class; B is a constant and B₁. "j" in §4 is both the truncation order and the "next degree".
  * Mark the §7 "natural order" paragraph as Assessment. In this architecture the q-coverage uses unsynchronized `v_i`,
    and the synchronized-slot demand comes from steering mod `m₀D` (`≥log₂φ(D)`). Cite FRONTIER's z80 §12 line as the
    matching bound.
  * Before any paper use, split §§2–6 into stated lemmas.

## 4. Replays (`mktemp -d` scratch, one process, `ulimit -v 2000000`, under 2 s, uv + sympy)

The script (scratch only, not committed) did three things:
* **(a)** `|cos πθ|≤exp(−2θ²)` on a 10⁴-point grid of `[0,1/2]`.
* **(b)** For all primes `p≡1 (8)` in `[10⁴,4·10⁴]`, q = `q₃`, `S∈{1}`, single primes and pairs of primes `3 (4)` below q,
  `k=qS≡3 (8)`, with x having ≤10 prime factors. It searched W₊ with exponents `v mod 2` or `+2`, `W₊≡−1 (q)`,
  `(W₊/t)=−1` for `t|S`, and `h=lcm((t−1)/2)` odd with odd quotients. It then checked with exact Fractions:
  `w≡−1 (k)`, `4/p=1/x+1/y+1/z`, `y∈ℤ`, `den z=r²`, `(r,2p)=1`, `rad r|y`, `cap≤3h/2`. **466 packets, 0 failures.**
* **(c)** 192 random instances of the t′ congruence chain (b=rs, both primes positive at p; a product of t with
  `(b/t)=−1` and prescribed parity; CRT class mod `8b²`) gave `c≡3 (4)` and `(c/b)=(b/c)=−1`. **0 failures.**

These test the algebra and sign bookkeeping only, not any asymptotic estimate.

**Not checked:**
* (G) itself and H4 Lemma 7b provenance;
* the exact uniformity range of the classical nonreal-character PNT, beyond the standard `Q≤exp(c√log x)`;
* the BV/sieve constants;
* the LLS Cor. 1.1 statement;
* z81 Cor. P beyond a skim;
* Lean-GRH status;
* literature priority.

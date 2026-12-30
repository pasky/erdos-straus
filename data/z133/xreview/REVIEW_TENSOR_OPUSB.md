# Hostile cross-lab review B: z133 TENSOR §§7–8 (Opus, of Astra work)

Target: `notes/z133/TENSOR.md` at `2d8dfd6de`. The diff `cfc8d4267..2d8dfd6de` touches only this note (+76/−4): §0
(Result §§7–8, Scope, Triage), one clause in §6, and the new §§7–8. No scripts or data. §§1–6 were reviewed at `cfc8d4267`
in [REVIEW_TENSOR_OPUS](REVIEW_TENSOR_OPUS.md) and are **not** re-audited here, except where §§7–8 import them: the §1
Fourier transfer and append, and §3's bound (4). Inputs read at `2d8dfd6de`: KIT §§0–6 in full (`notes/z132/KIT.md`),
especially §2's supply proof and §6's class and size checks. Reviewer: Claude Opus, side-agent worktree.

**Verdict: ACCEPT-WITH-FIXES.** Under the stated inputs, I found no substantive error in §7 (the fibre lemma (7) and its
absolute consequence) or in §8 (the supply (8) and the conditional transfer (9)). §§7–8 are logically independent of
§§2, 4 and 5. Their only imports are the §1 bank and Fourier transfer, and (4) with ξ trivial. The fixes concern precision. The open hypothesis is
stated much more strongly than the proof needs, the law μ is overloaded, and the §0 wording can be misread. Triage
**NULL** and `STATUS delta: none` are right. There is **no CLAIMED proof and no major flaw**, so no alert was sent.

## 1. §7: the fibre lemma (7), checked line by line

Parameters: `Y=X²`, `V=log Y=2l`, `Z=exp(w^1.1)`, `h=⌈10V⌉`, `n=⌈exp(w^1.2)⌉`, bank primes in `(X^.9,64X)`.

* **Good event.** Put `f(q)=1−ε Re ψθ(q)≥0` on `A∖E`, so `Σf≤4log(4Y)`. Then `|1−εψθ(q)|=√(2f)`. By Cauchy,
  `E Σ_{t:q_t∉E}|…| ≤ h·n⁻¹Σ√(2f) ≤ h√(8log(4Y)/n)`. Markov at `δ=20h√(log(4Y)/n)` fails with probability
  `≤√8/20≈0.141`. Hitting E has probability `≤4h/n=o(1)`, because `h≍l` and `n=exp(w^1.2)≫l`. The total is `<1/2`. ✓.
  Each exceptional z gets one witness, fixed before sampling, and A is fixed, so nothing is adaptive. Averaging
  `#{z good for S}` over samples S loses a factor 2. ✓
* **Fibre.** The even-subset products are distinct integers, since the primes are distinct. A sample that meets E consists
  of units mod u and mod z. The class mod u is chosen with u only, so **every** ψ mod u is constant on W. This is
  the key point, and it is correct: no union over ψ is needed. `M≥2^{h−1}/(2Y)`, and `2^{10V}=Y^{6.93}`, so
  `M≥Y^5` holds eventually (replayed). On an even subset the product of `εψθ(q_t)` has `ε^{|S′|}=1`. The telescoped
  distance to 1 is at most δ. Hence `θ(a)` lies within δ of `c̄`, where `c=ψ(W)`. ✓
* **Large order (`s>U^{1/6}`).** At most `O(1+δs)` s-th roots of unity lie within δ of `c̄`. Each pulls back to
  `(z−1)/s` classes, so W meets `O(U(δ+U^{−1/6}))` classes. Cauchy gives at least `M²/#classes` ordered collisions.
  Summed over the dyad, the collisions are at most `UM` (diagonal) plus `M²·O(V²/log Z)`. The second term holds because
  `log|a−b|≪hl≪V²`, `a≠b`, and every z exceeds U. So `#z≪U(δ+U^{−1/6})(U/M+V²)`. Since `δ≍V^{1.5}n^{−1/2}`, (7) follows
  with C about 3.5. ✓
* **Small order (`2≤s≤U^{1/6}`).**
  * A z that carries the witness θ contributes at least `(1−δ)²·log U ≥ ½ log U`.
  * Expanding gives the sums `θ(a)θ̄(b)=θ(a/b)`.
  * The reduced `a/b` has exponents in `{−1,0,1}` on the sample. Some exponent is ±1 on a prime `q_t>X^.9>U^{1/6}≥s`.
  * So the Kummer extension has degree exactly s and the symbol is nonprincipal. The degree-one primes over `z≡1 (s)`
    give exactly the exact-order-s characters, as in KIT §7.2.
  * The bound (4) holds with ξ trivial. Here `Σlog q_t≪V²`, `log C≪φ(s)V²`, and the smooth explicit formula gives
    `√U(log C+d)`, with no `log U` factor.
  * The prime-power terms cost `O(d√U log²U)`. Deleting the sample primes, which is allowed by positivity, costs
    `O(shl)≤√U sV²` because `U≥Z`.
  * Summing `√U sV^4` over `s≤U^{1/6}` gives `U^{5/6}V^4`. The diagonal `U²V/M` is negligible. ✓
* **Absolute consequence.** Squarefree B gives `(u,z)=1`. Take `E={q∈A:q|B}`. It has **at most 2** elements, since
  `(X^.9)^3>2X²`, so "four" is loose but valid. The sum over `u≤2Y/U` and over the dyads gives
  `Y V^{C+1}(n^{−1/2}+Z^{−1/6})=Y Z^{−1/6+o(1)}`. This uses `log V≍w=o(w^1.1)` and `n^{−1/2}=exp(−w^1.2/2)≪Z^{−1/6}`. ✓

**Hand-checked:** `|(1+z)/2|≤exp(−(1−Re z)/4)` on the unit circle. A grid replay shows the maximum ratio is exactly 1, at z=1.

## 2. §8: supply (8) and transfer (9)

* **Choice of `r_j`.** Restrict to `(2/r)=−1`. Then `(−p/r)(−2p/r)=−1`, so each r splits for exactly one `g′`. Pigeonhole
  over the two values needs no information about p. ✓
  * `log P₀≈4·10⁶w^1.1 log w`, so `P₀=n^{o(1)}` and `P₀<L^8`.
  * The launch test inequality: `(P₀+8L^32)L²/√Q′≈L^{−966}≤L^{−800}=exp(−.4V)`. ✓
  * `V=2l` lies at the lower end of KIT §2's range `2l≤V≤10⁸lw`, so the CHARGE size checks are inherited. ✓
* **Root discrepancy.**
  * At most `25w^1.1/log w=o(J′)` of the `r_j` divide a frequency `≤Z^1000`.
  * With `q′` uniform on units mod P₀, `q̄′` is independent across the `r_j`. The cosine second moment gives `2^{−1/2}`
    per factor, with a `(1+O(w^{−40}))^{J′}=1+o(1)` error.
  * `2^{−J′/2}=Z^{−34657}` (replayed), so the bound `≤Z^{−3000}` holds with a wide margin.
  * Then Erdős–Turán to `Z^{−999}`, Markov at `Z^{−500}`, and a union over `d≤Z^100` costs `Z^{−399}`. ✓
  * The multiplier d only permutes the nonzero root residues, because `r_j∤4pg′`.
  * `r_j|B` is impossible, so the sieve skips the P₀ primes.
  * The lower linear sieve at level `Z^100` leaves `≫D₀/log Z≥D₀/l` roots per retained q′. The note's `D₀/l` is weaker than
    what is proved, which is harmless. ✓
* **Reduction to distinct B.** On `I≤Z^.1` the mass is at most `Z^.1·#exc/#pairs`. With `#exc≤(D₀Y/P₀)Z^{−.12}` and
  (8), this is `≤l²Z^{−.02}→0`, since `l²=e^{2w}`. ✓
* **Non-squarefree B.** The count `D₀(Y/(P₀Z)+√(Y/P₀))+O(√(YP₀))` matches the note, since `D₀≤P₀`. ✓
* **Miss ⇒ (1).** P is a unit, because its primes are `O(w^36)<Z` (KIT §6 class check). On `A′=A∖{q|B}` the counting identity
  is `2^{|A′|−1}φ(B)⁻¹[1+Σ_{χ≠1}…]`, and each `|coef|<1/(2Y)` unless (1) holds. ✓
* **Bullet 1 (`D≤Y/P₀`).** D is coprime to P₀ (roughness), so `#{B: D|B, B≡c (P₀)}≤2Y/(DP₀)+1≤3Y/(uUP₀)`. The u-sum is
  harmonic, and the result is `(D₀Y/P₀)Z^{−1/6+o(1)}`. Here E depends on B and not only on `(u,z)`. That is fine, because
  (7) is existential in E. ✓
* **Bullet 2.** The component of χ at u=B/z may be imprimitive, which (7) allows. With `U≥n³` the total is
  `Y n^{−1/2+o(1)}`. Against the budget we need `P₀/D₀≤n^{1/2−o(1)}Z^{−.12}`.
  * This holds asymptotically. It is the **tightest** margin in §8.
  * Numerically it needs `w^0.1≳8·10⁶ log w`, that is `w≈2.5·10^92`. I replayed this. It is vacuous, consistent with
    "no effective onset".
* **Bullet 3.** Rankin with `σ=1/(4log n)` gives `r^σ≤e` for `r≤n^4`. The log of the Euler product is `O(log w)`. The saving
  `exp(−l/(2w^{1.2}))` beats `(D₀/P₀)Z^{−.12}=exp(−O(w^1.1 log w))`. ✓
* **Bridge.**
  * A hit on −1 gives `B|H`, because B is odd (Z-rough).
  * The append at b is the §1 algebra, already checked in review A.
  * `B/b>X²/(2X)`. ✓
  * The law is built without A, and (7) is a deterministic count for fixed A, so "a single bank suffices" is correct.

## 3. Challenges and debate

1. **The open hypothesis is overstated (substantive precision issue).** The proof bounds the **distinct** exceptional B by
   `E₀=(D₀Y/P₀)Z^{−1/6+o(1)}`. Bullets 2–3 are smaller still. So the bridge needs only **one** support B outside this
   set. Equivalent sufficient conditions are:
   * `#supp ≥ (D₀Y/P₀)Z^{−1/6+ε}`;
   * `μ{I≤K} ≥ K Z^{−1/6+ε}` for some K; at the note's `K=Z^.1` this is `μ{I≤Z^.1}≥Z^{−1/15+ε}`, not a positive constant;
   * by Cauchy, `Σ I²/Σ I ≤ Z^{1/6−ε}`.

   The note's "positive lower bound" hides how weak the missing input is. It also hides its true form, a support or
   second-moment bound for one explicit incidence law.
2. **Why the gap is genuinely hard.** This is not a routine omission. The second moment needs triples `(q₁≠q₂,B)` with
   `P₀q₁q₂|B²+4pg′` and `B≤2Y`. The modulus is `≍Y²/P₀≫Y`, so this is a short-interval root-equidistribution problem for
   `x²≡−c` modulo composite moduli, uniform in `c≍p` (Hooley/DFI type). It has no available uniformity in c. Heuristically
   `E_μ[I]=1+O(1/l)`, so the hypothesis is very plausible. The crude bound `I≪L/l` misses by about `L=X^{.001}`, as the note
   says.
3. **The KIT §6-style dichotomy does not close it.** Suppose high multiplicity ⇒ new banks of size `≥K`, and a second
   round is run. A round needs `K l²≤Z^{1/6}`. Roughness Z forces `J′≫log Z` primes of growing size, so
   `P₀≥Z^{ω(1)}`, and bullet 2 needs `P₀≤n^{1/2}`. Hence `K=n^{o(1)}`, so the bank size shrinks every round and the descent
   never terminates. It would also change the destination away from b. This is worth one sentence in the note, so that no
   one tries it as routine.
4. **What (9) is and is not.** It is a worst-case count over all Z-rough B in the D₀ classes. It is not a statement about the
   actual support. So no correlation between the bank (`q|b²+4pg`) and the debts (`B²≡−4pg′`) can break it. It also gains
   nothing from such correlations. The progression density `D₀/P₀` is the whole reason for the new P₀. KIT's `P′=Y^{.02}`
   would swamp the `n^{−1/2}` saving, as the note correctly states.

## 4. Required fixes (by location)

* **§0 Result §§7–8 and §8 after (9).**
  * Replace "a positive lower bound for that low-multiplicity mass suffices" with the weakest form actually proved
    (Challenge 1). Examples: `#supp μ′>(D₀Y/P₀)Z^{−1/6+ε}`, or `μ′{I≤Z^.1}≥Z^{−1/15+ε}`.
  * State the second-moment equivalent.
  * Add a sentence on why this is hard (Challenge 2) and on the non-terminating dichotomy (Challenge 3).
* **§0 and §8.**
  * Give the fresh §8 law its own name (μ′ or μ₈). "μ" already denotes KIT §2's law at `V=10⁸lw` in §§1–5.
  * Replace "simultaneously covering all units" with "every unit class mod B is hit by some odd subset product (the subset
    may depend on the class)".
* **§0 Label/Scope.**
  * Say that §§7–8 use §3's (4) only with ξ trivial, plus the §1 transfer, and are independent of §§2, 4 and 5.
  * Say that even with the open input the bridge stays CONDITIONAL on Dirichlet GRH and Dedekind ERH. The phrase "new
    unconditional chain" can be misread.
* **§7.**
  * Give a file or commit pointer for "the same fibre idea … z133 DIRECT lane".
  * Note that at most two bank primes divide `B≤2X²`; the "four" is only slack.
* **§0 Review line.** Cite review A (§§1–6 at `cfc8d4267`) and this review (§§7–8 at `2d8dfd6de`).
* **Optional.** Add the numerical onset `w≈10^92` for bullet 2's `P₀=n^{o(1)}` margin to the "no effective onset" remark.

**Triage:** NULL stands (conditional bridge, open input). Consider proposing the support/second-moment statement of
Challenge 1 as a FRONTIER §7 open sub-problem at the next export. Not STATUS: it is GRH/ERH-conditional and one link
only, and it does not pay b.

## 5. Coverage pin

**Checked**
* §§7–8 line by line.
* §0, §6 and Scope edits.
* KIT §2 and §6 at their interfaces with §8: the r-choice, the t-test inequality, Erdős–Turán, the sieve, and the P
  prime sizes.
* (4) as applied in §7: the conductor, the identification, the deletions and the s-range.

**Replayed** in one `uv` script (`mktemp -d`, `ulimit -v 1 GB`, under 1 s):
* the `J′` exponent 34657;
* `2^{10V}=Y^{6.93}`;
* the Markov constant 0.141;
* the half-angle inequality;
* the bullet-2 onset.

**Not checked**
* §§1–6, covered by review A.
* KIT §2's positive-proportion t test and the CHARGE lock, beyond the parameter interface.
* The GRH, ERH and explicit-formula sources.
* The DIRECT lane's version.
* Any numerical toy of (7) (asymptotic only) and any Lean formalisation.

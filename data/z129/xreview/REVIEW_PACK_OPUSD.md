# REVIEW_PACK_OPUSD — hostile cross-lab review of z129 PACK at `66a562316`

Reviewer: Claude Opus (Pi side agent z129-rpackd). Author lab: Astra (GPT). Target: `notes/z129/PACK.md` at `66a562316`
(§§0–3, 96 lines). The commit has no scripts or data. Dependency: `notes/z129/RELAY.md` at `397dfcfb6`. Also in the
diff `5daeea37d..66a562316`: `notes/z129/PIVOTS.md`. It belongs to another lane and is **not** reviewed here.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found. All the fixes concern form, scope or comparison. **No
CLAIMED proof of ES. The result is not about ES pointwise.**

**Triage: RECORD (repository only, merge only).** Do not add a new STATUS row. Fold one clause into the existing §1D
"Repeated factors" row (z120 ARTIN §7). Details in §5.

## 1. Statement and scope

The claim: at almost all primes p in a dyad, there is a family of `≫_K U³/V^B` Type II triples (`U=log H`, `V=log U`)
with these properties:
* all three denominators are squarefree;
* the odd prime supports of different triples, apart from p, are pairwise disjoint;
* every odd prime other than p in any of them is `>U^K`.

Elsholtz–Tao gives the matching upper bound `(log p)^{3+o(1)}` for the whole Type II count.

* **The scope is honest.** The note says it holds in prime probability and is not pointwise. It claims the log exponent
  only, not a constant. It says that a prime may divide several slots of one triple. This is forced: by the valuation
  rule, every odd prime ≠ p in a solution divides at least two slots. It says the slots y and z are even, with
  `v₂=1` exactly twice, which matches the 2-adic rule. Ineffectivity is stated.
* **Missing comparison (fix F2).** The bare count lower bound is **weaker** than what the repository already has:
  * `f_II ≫ log³p` at almost all p, PROVED rel. BV and BT (z79 / `R_BELOW_619`; FRONTIER, the counts block near the
    `f_II ≫_A log³p` line);
  * an external claim, by Akaka, of `R_II ≥ c log³p`.

  The new content is only the side conditions on the supports. The note should say so, so that nobody reads it as a
  count record. The nearest structural relatives in the repository are:
  * z120 ARTIN §7 P, the opposite extreme: the maximal number of repeated prime factors over all solutions;
  * RELAY §4, the least missed valuation height, also of log exponent 3;
  * z128 SCARCITY §2, which says `ω(x)=O(log V)` for the least denominator. This is consistent here: `ω(x)≥3`, and
    nothing forces more.

  I know of no prior statement of the squarefree or disjoint-support version, in the repository or in the literature.
  External priority is unchecked.
* **The exceptional set** is not stated explicitly. §2 gives `O_K(H V^{3B}/U³)` integers. §3 gives
  `≪ H(U^{11−K}V^{O(1)}+H^{−1/3})`. Relative to the primes, the exceptional proportion is therefore
  `≪_K (log log p)^{3B}/(log p)²`. Stating it costs nothing (fix F1). The constants and the exceptions depend on K.

## 2. §1 arithmetic and the conditional mean: checked by hand

* **The identity.** `1/x+1/y+1/z=(pj+C+d)/(pgdCj)`, and this equals `4/p` iff `pj+d=C(4gdj−1)=Cm` ✓.
* **C is integral.** `pj+d ≡ −4gd²j+d = −dm ≡ 0 (mod m)` ✓.
* **`x=(p+k)/4`.** `4x = 4gd(pj+d)/m = (p(m+1)+4gd²)/m` ✓.
* **Size and type.** `k<p`, so `x<p/2`. Hence `p∤gdC`, and `p∤j` by size ✓. So p divides exactly y and z: Type II in
  ET's sense ✓.
* **Order.** `x<p<y` ✓. `y<z` iff `C>d`, where `C≈p/(4gd)≫Z^{.02}≥d` ✓.
* **Parity.** With `j≡2 (4)` and `p,d` odd, `pj+d` is odd. So C is odd and `v₂(y)=v₂(z)=1` ✓.
* **Distinct triples.** `4y/p−1=m`. Since `s≤Z^{.002}<Z<r`, the prime r is the unique prime factor of m above Z ✓.
* **Disjointness at a fixed r.**
  * `4gd²≤4Z^{.06}<r`, so the residue of p mod r recovers `gd²`.
  * The squarefree-times-square decomposition is unique, which gives g and d.
  * `s<4gd` with `s≡−1/r (mod 4gd)` then fixes s.

  Hence `E[(N−Λ)²|small]≤Λ`, because the variables are independent Bernoullis over distinct r ✓.
* **F1 screen.** `m|p+4gd²` gives `(−p/m)=(g/m)`. Reciprocity with `m≡3 (4)` and `m≡−1 (g)` gives
  `(g/m)=(−1)^{(g−1)/2}(−1/g)=1`. At a square `n=t²`, `(−1/m)=−1`, a contradiction ✓.
* **The upper bound in (2), uniform in the digits.** `(s,2d)=1` gives one class of g mod s at any digits. The harmonic
  cost is `L/s`. BT on r gives `≪V/(gd)`. The total is `U³V^{O(1)}` ✓.
* **The lower bound in (2): the d, s, g masses.**
  * Sieving by odd primes `≤Y` costs `≍_K 1/V` each (Mertens, `log Y=KV`).
  * The Bonferroni tail at order `≈100V` is `≤(C log V)^k/k! ≤ U^{−100}` ✓.
  * The number of terms is `≤Y^{100V+1}=exp(O_K(V²))=Z^{o(1)}` ✓.
  * The coprimality and squarefreeness corrections above Y are `O(U/Y)` and `O(1/Y)` relative, plus `O(U)` and
    `O(√D)` rounding. This is negligible against `D/(sV)` with `D≥Z^{.01}` and `s≤Z^{.002}` ✓.
* **The j/r structure.** `j≡2 (4)` is equivalent to `sr≡8gd−1 (mod 16gd)`, a unit class ✓. At odd `l≤Y` (l is prime to
  `16gds`), as r runs over units mod l, `j=(sr+1)/(4gd)` takes every residue except `1/(4gd)`. Replayed in §6.
  * At `l≥5`, at most two further classes are removed, namely `j≡0` and `j≡−d/p`. This gives `≥1−2/(l−1)` and a
    product `≍_K V^{−2}` ✓.
  * At 3, the imposed `3|p+4gd²` makes `−d/p≡1/(4gd)`, so one class of j survives ✓. That same condition makes the
    roughness of C at 3 automatic (`pj+d≡−dm`), which is consistent with §2 retaining it exactly.
* **The BV error.** The moduli are `16gda≤Z^{.04+o(1)}≤Z^{.11}`, which is within BV level for r in `(Z,Z²]` ✓. The
  multiplicity is `T(q)`: `2^{ω(a)}≤τ(q)` classes and `≤τ(q)²` factorisations. The step
  `ΣT²/φ ≪ U^{O(1)}` goes via Cauchy and the `F⁴` four-tuple count: one class of g mod `w≤Z^{.008}<Z^{.01}`, and
  `Στ(w)⁴/w` is a power of the logarithm ✓. Cauchy with `E(q)≪1/φ(q)` gives `ΣTE≪U^{−N₀}` ✓.
* **The regime change.** RELAY uses `Z=H^{o(1)}`. PACK uses `Z=H^c`, which is needed for `L≍U` and hence for exponent
  3. I checked that the RELAY §2 estimates used here do not depend on the regime: BT, BV for r in `(Z,Z²]`, and
  `p>Z^{100}=H^{10^{-3}}`. RELAY §3's moment of order 2J (which needs `log Z=o(log H)`) is **not** used. PACK's own §2
  second-moment transfer replaces it. The note should say this explicitly (fix F3).

## 3. §2 transfer: checked by hand

* **The sign bookkeeping is correct.** Expand each centered pair into four terms of fixed sign. For each term, bracket
  the joint roughness indicator R of `C,C′` at `5≤l≤Y` by Bonferroni at consecutive orders. The Bonferroni bounds hold
  pointwise for every integer p, so `E_int[σTR]≤E_int[σTB^±]`. Then:
  * transfer the truncated terms;
  * in the CRT model, use `E_CRT[σTB^±]≤E_CRT[σTR]+E_CRT[T·(B⁺−B⁻)]`.
* **The gap.** `B⁺−B⁻` is a single elementary-symmetric layer. Conditionally on the s, mod-3 and private congruences
  (periods prime to `5≤l≤Y`, since s is Y-rough and `r>Z`), the l-digits are uniform. Each has `≤2` bad residues,
  because `j,j′` and m are units at l. So the layer is `≤U^{−100}` ✓.
* **The weights.** The sum of the absolute base weights is `≤E[N_base²]+…≪U⁶V^{2B}`, by the uniform upper bound and
  disjointness at the same r ✓.
* **The transfer error.** `<Z^{4.1}` pairs, times `Z^{o(1)}` terms, times `2·Z^{4.004+o(1)}/H`, is
  `H^{8.2c−1+o(1)}`. That is far below `H^{−.8}` ✓.
* **Chebyshev.** At prime p the digits are units, so `Λ≥b=U³/V^B`. Hence
  `#{N<b/2}≤H·E(N−Λ)²/(b/2)²≪HV^{3B}/U³ = o(π(H))` ✓.

## 4. §3 collisions: every case checked by hand, the main novelty

**What has to be shown.** The kept hits have all odd factors `>Y`. So it suffices to show two things. First, the expected
number of *base* hits with an internal defect is `o(1/U)` in integer probability. Second, the same holds for pairs of
distinct hits that share a prime `l>Y` of `A=gdj` or C. Markov then removes `o(π(H))` inputs, and **every** counted hit
survives ✓. The heuristic count `U⁶·U·Y^{−1}=U^{7−K}` agrees.

* **The pair weights.** One index has interval probability `1/m+O(1/H)`. A compatible pair has
  `1/[m,m′]+O(1/H)`. Pairs at the same r are incompatible: `−4gd²≢−4g′d′²` because both are `<r` ✓. The sum of the
  compatible weights is `E_CRT[N_base²]≪U⁶V^{O(1)}` ✓. All the bad properties below are index-only, so the transfer is
  clean.
* **Squares in A.** If `l²|gdj`, then either `l²` divides one factor or l divides two. The harmonic weight is
  `≪L³Σ_{l>Y}l^{−2}≪U³/Y` ✓. `(g,d,j)` determines m and hence r, and `1/m≤1/(3A)` ✓. This also covers `(g,j)`,
  `(d,j)` and squares in d. d is not made squarefree in (1); this is the step that does it (wording, fix F5).
* **(3), all three subcases.**
  * `l|g`: cost `L/(sl)+O(Z^{−.009})`; impossible if `l|s`.
  * `l|d`: direct.
  * `l|j`: the progression mod `sl`; `l|s` is impossible because `s|4gdj−1`. Per dyad the weight is
    `(R/(sl)+1)·s/(gdR)`, which matches `(1/l+s/R)/(gd)`.

  The bound `U⁶(1/l+Z^{−.006})` is generous ✓. Independence of the companion: `r_i∤m′`, because `(A′,m′)=1`, or because
  the companion's r differs ✓. The pair total `≪U³V^B·U·U⁶/Y` ✓.
* **C.** `l|C` gives `l|pj+d`. If also `l|j`, then `l|d`, which is the A-square case ✓ (toy replay).
  * Otherwise there is one class mod `l^{1+v_l(m)}`, a gain of `1/l` ✓.
  * Squares in C: `ΣΛ/Y+#idx·H^{−1/2}` with `C<x<H`, and `#idx≤Z^{2.05}≪√H` ✓.
  * A–C in one triple: `(A,m)=1` ✓.
* **A–C′.** `l|A` gives `l∤m`. So `v_l([m,m′])=v_l(m′)`, and the C′ digit mod `l^{1+v_l(m′)}` is new ✓.
* **C–C′.** l divides `Δ=dj′−d′j` ✓ (identity `(pj+d)j′−(pj′+d′)j`; toy replay). If `Δ≠0` there are `O(U)` primes
  above Y. Taking the side with the larger `v_l(m)` gives a fresh digit, including the case `l=r_i` ✓.
* **`Δ=0`.** `j′=ρd′` is determined by `(g′,d′,s′)`, giving `≤Z^{.042}` companions of weight `≤1/Z` ✓.
* **The rounding sums** are all `≤UZ^{4.1}/H` ✓.

## 5. Labels, sharpness, screens

* **ET Thm 1.1**, checked against the local text `sources/lit2026/audit-elsholtz-tao-1107.1010.txt`: for primes,
  `Σ_{p≤N}f_II(p)≪N log²N` (the version after Jia's correction; the `log log` appears only for `f_I`). So Markov at
  `U³V` really does give `o(π(H))` exceptions for Type II ✓. Recommended (not required): cite it as "the Type II prime
  bound of the current version", since older versions carried a `log log` factor.
* **The Label** "PROVED rel. RELAY §§2–4 …, PNT, ET" is acceptable. RELAY §§2–4 have had cross-lab Opus reviews
  A–K (ACCEPT-WITH-FIXES). Only the §2 estimates and the terminal table are used.
* **`Review: pending`** does not match the AGENTS §0 format. Use `none` or a pointer to this file (fix F4).
* **The triage "RECORD (repository comparison)"** is unclear, and the STATUS delta lacks a label. Reading only STATUS, a
  number theorist would lose little without this item. The count is already known in stronger form. The support
  conditions are a natural but modest structural refinement with no pointwise consequence. Hence the triage at the top.
  Proposed clause: "(z129 PACK, PROVED rel. BV, BT, Mertens, ET, PNT; ineffective; cross-review: this file) conversely,
  almost all p have `(log p)^{3−o(1)}` Type II solutions with squarefree denominators, pairwise disjoint odd supports
  away from p and all such primes `>(log p)^K`; log exponent sharp by ET; count weaker than z79's `f_II≫log³p`" (fix F6).
* **The screens.** F1 is verified (§2). F2 and F4 are adequate. F3 is correct but could be sharper. The argument works
  verbatim at almost all integers with no prime factor `≤H^c` (they have unit digits). That is a set of the same order
  as the primes. Almost-all scope means this is not a falsifier. Optional note.

## 6. Replays (algebra only, not asymptotics)

**Setup.** One `uv` process with `ulimit -v 2 GB` and `timeout 90`. Scratch directory `/tmp/tmp.u8c3Mkd72k` (from
`mktemp -d`). Sympy.

**Checks and results.**
* 275 constructions at 150 primes in `(10⁶,10⁶+4000)`, with toy g, d and `j≡2 (4)`, `j<400`. **0 failures** of each of
  the following:
  * the identity;
  * C odd;
  * `x<y<z`;
  * Type II;
  * `(−p/m)=1`;
  * `4y/p−1=m`;
  * `(A,m)=1`;
  * `l|C ∧ l|j ⇒ l|d`.
* 43 pairs with `gcd(C,C′)>1`: in every one the gcd divides `dj′−d′j`.
* 2,000 random `(l,s,g,d)`: the j-residue set is exactly `ℤ/l∖{1/(4gd)}`.
* Fixed `r=10007`: residues `−4gd²` are injective over squarefree g and coprime d with `4gd²<r`.

**Limits.** The toy ranges ignore `Z^{.01}`, the roughness conditions and the primality of r. No asymptotic quantity was
tested.

## 7. Coverage

* **Checked:** all of §§0–3 line by line, by hand. RELAY §2 only as an interface, at exponent level. ET Thm 1.1 against
  the local text. Repository comparators via `git grep` on main: STATUS, FRONTIER, ARTIN §7 and SCARCITY §2 as quoted in
  RELAY.
* **Not checked:**
  * RELAY's weighted BV / four-s machinery in full (I rely on RELAY reviews A, B, D, I);
  * the statements of BV and BT themselves;
  * any numerical onset or asymptotic test;
  * external priority;
  * `PIVOTS.md` in the same diff;
  * the later main commit `a2adea26c` (PACK §4, adversarial prime avoidance), which needs its own review before
    promotion.

## 8. Required fixes

| # | where | fix |
|---|---|---|
| F1 | §0 Result/Scope | State the exception rate `≪_K π(H)(log log H)^{3B}/(log H)²`, and that constants and exceptions depend on K. |
| F2 | §0 Scope/Label | Name the in-repo comparators: z79 `f_II≫log³p` (count stronger there), ARTIN §7 P, RELAY §4, SCARCITY §2. Say that the novelty is only the support conditions. External priority unchecked. |
| F3 | §0 Label or §1 | Say that RELAY §2 is used at the new scale `Z=H^c` only for regime-independent estimates, and that RELAY §3's high moment is replaced by §2. |
| F4 | §0 Review | `Review:` per AGENTS, pointing to this file. |
| F5 | §1 | Note that d (and j) are made squarefree in §3 ("Squares in A"), not in (1). |
| F6 | §0 Triage/STATUS delta | Change to RECORD (repository only, merge only). Give the merged clause a label, a pointer, "ineffective", and the weaker-count caveat as in §5. No new row. |

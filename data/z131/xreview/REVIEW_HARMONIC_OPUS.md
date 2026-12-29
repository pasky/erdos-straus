# Hostile cross-lab review — z131 HARMONIC (Opus)

Target: `git show 52c05848a:notes/z131/HARMONIC.md` (114 lines). In `a0563abc2..52c05848a`, restricted to the lane note,
scripts and data, the HARMONIC commit changes only this file. There are no scripts or data. Dependency read: COSINE at
`daab2c924` (all of it, §5 included). Interfaces checked against the working-tree CORREL §§1,5 and COVER §§2–3.
Author lab: Astra (GPT). Reviewer: Claude Opus. Internal only, not refereed.

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form and dependencies. I found no mathematical error. The new
three-divisor lemma (§2) is correct, and I re-derived it line by line with its exact constants. The thinning (§3) is
correct, and so is the reduction of COSINE's (8) to the different-correction test (6) (§4). **No CLAIMED proof of ES,
and nothing here gives debt 1.** Triage NULL / STATUS delta none: agreed.

## 1. Coverage

**Checked by hand, line by line:** all of §§1–4; the §0 label, scope and screens; COSINE §§1–3 and §5 statements at
`daab2c924` as interfaces; CORREL §5 (4a) (the "none in `P₀∖𝓜`" device and its cost); CORREL §1 (`P₀`, the bands, A=1);
CORREL §5's tail lemma (`O(|U|L^{−2A})`); COVER §2 (uniformity in g).

**Not checked:** the CORREL §§2–4,6 proofs (Hughes adaptation, GRH, the bilinear/moment estimates); COSINE §§2–3 numerics
(reviewed earlier at `51ae2e9cb`); **COSINE §5's own claims** (the r=.48 exception bound `O(XL^−.163)`, (9), the
calibration), which I read only as statements; DUAL's rank-nullity count; CHARGE §3; COVER §1. No priority search beyond
the remark in §4.

**Replays** (`uv`, one process each, ≤2 GB `ulimit -v`, ≤90 s, `mktemp -d` scratch `/tmp/harmrev.*`):
* (a) **Decomposition** `A_i=B x_i y_j y_k`. I tested it on 3000 random triples with repeated prime powers, checking the
  identity, `(x_i,y_i)=1` and `lcm=B∏x_iy_i`. There were 0 failures.
* (b) **Determinant inequalities, exact constants.** I took all coprime pairs `x,y≤60` that are units mod g, for
  `g∈{5,7,12,30,49,97,210}`, grouped by class `x/y mod g`. For every pair of distinct fractions in a class I checked
  `z_iz_j≥g` (`z=xy`), with 0 violations. For classes with at most 120 members (all of them except at g=5 and 7) I also
  checked every triple. `z₁z₂z₃≥g²` had 0 violations. `min(z₍₂₎,g)·min(z₍₃₎,g)/g^{4/3}` was at least 1.5 in every case.
* (c) **Harmonic triple sum.** `S(g)=∑` over ordered distinct triples of coprime pairs (`x,y≤400`) in one unit class of
  `∏1/(x_iy_i)`, for primes g from 31 to 4093. `S·g^{4/3}` fell monotonically from 2359 to 15. `S·g²` stayed between
  3.9e3 and 2.3e4. So the `g^{−4/3}` in (3) holds with room to spare; the true decay looks closer to `g^{−2}`.
* (d) **CRT sanity check** at p=1000003, c∈(3000,6000), odd A≤120, g∈{11,13,29,53,101}. The left side of (3) was at most
  `∑2^{ω(D)}(Y/D+1)` in every case. This is a sanity check only, not asymptotic.

## 2. Line-by-line findings

**§2 (the new combinatorics). Correct.**
* *Decomposition by layers.* The level sets `{i: v_r(A_i)≥t}` are nested in t. So a prime cannot carry a `{i}` layer
  and a `{j,k}` layer at once, and `(x_i,y_i)=1` holds. `x_i` and `y_k` may share primes, which is harmless. The lcm
  identity is correct.
* *Class condition.* `A_i−A_j=B y_k(x_iy_j−x_jy_i)` with `B y_k` a unit, so equal residues give `x_i/y_i≡x_j/y_j`.
  Distinct A's give distinct reduced fractions. All parts are units because they divide A's prime to g.
* *c-count.* D is prime to g (units), to 2 (odd) and to p (`D≤X^.3<p`), so there are at most `2^{ω(D)}≤2^{6w}` roots.
  Also `Y/D+1≪Y/D` needs `D<Y`. This holds (`X^.3<Y`), but the text cites only `D<p` (fix F3).
* *Box count.* Two members of one class have `|xy′−x′y|≥g`, so their spacing is `≥g/(4Y²)` on an interval of length
  `<2X/Y`. This gives `≤1+8XY/g`, and the constrained-box cost is `O(1/Z+1/g)`. The free (smallest) box costs O(1),
  since at most XY pairs carry weight `≤1/(XY)` each. This is implicit in the note (fix F3).
* *Feasibility.* For distinct fractions `max(x_iy_j,x_jy_i)≥g`, so `Z_iZ_j≫g`. Ordering the fractions gives `x₁y₂≥g`
  and `x₂y₃≥g`, so `Z₁Z₂Z₃≫g²` by symmetry of the product. The two larger areas then have product
  `≥(Z₁Z₂Z₃)^{2/3}≫g^{4/3}`, and `Z₍₂₎≥(Z₍₁₎Z₍₂₎)^{1/2}≫g^{1/2}`. So truncating at g keeps a product of
  `≥min(g^{4/3},g^{3/2},g²)`. All verified, with exact constants in replay (b).
* *Total.* `X L^{6log2}·O(L)·O(L⁶)·g^{−4/3}`, and `7+6log2=11.16<12`. The bound is uniform in g; squarefreeness and
  `g≥H₀` are not used here, which is correct.

**§3 (thinning). Correct.**
* *Extra restriction "none in `P₀∖M`".* This is exactly CORREL §5 (4a)'s device. Its cost is
  `(1−ρ+ρlog(ρ/τ))−D_τ(ρ)=1−τ=η=10⁻⁷`, as claimed. This sits inside COSINE's `.00005` slack and leaves the exceptional
  fraction `o(L^−β)` by the .005 margin of (5). The off-range primes contribute `o(w)` outside `O(XL^−2)` b by CORREL §5's
  tail lemma at A=1, and the K bands and the Q-prime add O(1). So `ω(n)=(ρ+o(1))w`. The deletions are upper bounds on
  subsets, so they are unchanged.
* *Many corrections.* The hyperplane lies on **all** primes of n (dimension `ω(n)−1`). This is consistent with COSINE's
  calibration (`2^{vw+1}` roots). So there are `2^{vw−ω(n)+1}≥L^{(v−ρ)ℓ−o(1)}≥L^{.0004}` corrections. This is the real
  reason ω(n), not just ω_M(n), must be controlled; the note does not say so (fix F4). At most
  `(vw)^{√w/20}=L^{o(1)}` corrections lie below H₀. COVER §2 holds "for every squarefree g supported on the M-primes of
  b" with b-only exceptions, so choosing g≥H₀ afterwards is legitimate.
* *(4).* Rankin: `∑_{n≤N}A^a≤N∑_d f(d)/d` (floor bound, no error term). The Euler factor is
  `(1−r⁻¹)/(1−r^{a−1})` and its log-sum is `≤(e−1)a·log Z+O(1)=O(1)`. Markov at `X^{.1a}=e^{100w}=L^{100}`. The two
  t-counts have reciprocal masses `log(1000w)+o(1)` and `log w+O(1)`, and `(C log w)^t/t!=L^{−(1+o(1))√(log w)}`. All
  correct.
* *Q and s multiplicities.* `F_g(c)≤X^{22}` and `log(X^{22})/log Z=22000w`. The bound `∑_{j≤t}binom(22000w,j)²` and the
  s-count `binom(t+w/log2,t)` are both `exp(O(t log log w))=L^{o(1)}`. Correct.
* *Charging.* n≡−1 mod 4g (since g|b) gives `A≡−Q⁻¹`, with `(Q,g)=1`. For a group with m≥3 distinct A, m is at most
  `m(m−1)(m−2)`. One A-triple may be charged once per Q with the same inverse class, at most `L^{o(1)}` times; the note
  covers this ("repeated Q and s costs"). The sum over `g≥H₀` gives `≪H₀^{−1/3}=exp(−w^{3/2}/3)`, beating every power of
  L. The count `(XL^{κ−.0002}−O(XL^{−19}))/L^{o(1)}≥XL^{κ−.0003}` follows.

**§4 (reduction). Correct.**
* `gcd(n₁,n₂)|4p(g₁−g₂)`, and n is prime to 4p (`n<p`), so the gcd divides `g₁−g₂`. Then `0<|g₁−g₂|<G_*<Z` forces Q₁
  and Q₂ to be coprime and `n₁≠n₂` (`n>4X>G_*`).
* `R≤μ` (survivors satisfy μ's conditions), so (6) is implied by COSINE (8) and is a genuine weakening.
* The Cauchy–Schwarz form `S≤|E|+√(|E|N₂)` gives `XL^{−.163}+XL^{κ−.0015}`, which is below `XL^{κ−.0003}`. Correct.
* The closing paragraph (no estimate (6); disjoint large supports give no CRT saving, since one label exceeds |V|) is
  honest and accurate.

**Debate / stress points (none fatal).**
1. *Does §1 add distinct debts?* No. The number of distinct c is still only `≥XL^{κ}/max_c#g(c)≥X exp(−wL^{.599})`,
   which is not better than COSINE's `X exp(−L^{.60})`. The Scope line "no inverse-log density of the debts alone" covers
   this, but §0 Result should say it outright (fix F2), because "distinct (terminal debt, correction) pairs" invites a
   misreading.
2. *Is the §2 lemma new?* It is a mean-over-c cousin of Lenstra's "divisors in residue classes" (1984; also Coppersmith,
   Howgrave-Graham and Nagaraj). Those results bound the divisors of N in a class mod s once `s>N^{1/3}`. Here g is
   `p^{o(1)}`, far below `F^{1/3}`, so no pointwise bound applies and averaging over c is essential. The Farey/determinant
   argument is standard. Worth one sentence (fix F5); no priority issue for an internal note.
3. *Lossy exponent.* Replay (c) suggests that `g^{−2+o(1)}` is the truth. This is irrelevant here, since any
   `g^{−δ}` with `H₀=exp(w^{3/2})` would do.
4. *What remains is the hard part.* (6) is the old N₂ problem minus the same-g diagonal. The heuristic budget in COSINE
   (`.087` vs `.16`) is unchanged by this note. HARMONIC clears a technical obstacle and does not move the barrier.

## 3. Required fixes (by location)

* **F1 (§0 Label/Review; dependency).** HARMONIC cites COSINE §5 at `daab2c924`. That section, added in `daab2c924`, has
  **no review**: COSINE reviews A and B (`df6b43420`, `5e27048f9`) are of `51ae2e9cb`, before §5 existed. State this. §§1–3
  use §5 only for the dyad supply `XL^{κ−.0002}` and κ, both re-derivable from COSINE (5) and §3. §4's
  sufficiency uses §5's unreviewed r=.48 exception bound `O(XL^−.163)`, so mark §4 "rel. COSINE §5 (review owed)".
* **F2 (§0 Result).** Add: "The number of distinct debts c is not improved over COSINE §4."
* **F3 (§2 proof).** Write `D≤X^.3<Y` (needed for `Y/D+1≪Y/D`), not only `<p`. State that the free smallest box costs
  O(1) in harmonic weight.
* **F4 (§3, first paragraph).** Say why the extra restriction is needed: the hyperplane is on all primes of n, so the
  correction count is `2^{vw−ω(n)+1}`, and also `ω(A)≤2w` for (2). Pin the interfaces you use: CORREL §5 (4a) for the
  "none outside 𝓜" cost, CORREL §5's tail lemma for `O(XL^{−2})`, and COVER §2 at `34d59edc1`/`d0f247406` for the
  uniformity in g (its "for every squarefree g" clause).
* **F5 (optional, §2).** Add one sentence relating the lemma to Lenstra's divisors-in-residue-classes theorem and why it
  does not apply pointwise.

**Triage:** NULL (pointwise partial descent; a technical lemma plus the reduction (8)→(6)). STATUS delta: none. No master-file
change is owed. HARMONIC is internally sound relative to its inputs, but its §4 sits on the unreviewed COSINE §5.

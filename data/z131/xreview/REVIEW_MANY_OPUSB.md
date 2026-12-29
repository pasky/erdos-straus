# Hostile review B (Opus) of z131 MANY at `24920c116`

Reviewed object: `git show 24920c116:notes/z131/MANY.md`. The commit adds only the note: there are no lane scripts or data
in `a0563abc2..24920c116` for MANY. Alignment was checked against INTERSECT `23d29bcd8`, WIDE `643c46606` (§§3,7,8), MESH
`dd56f954c` (§1), COVER `24920c116` §§1–2 (= reviewed `d0f247406` text) and CHARGE §3. Following the brief, the
determinant engine (INTERSECT (1) and its Hughes internals) is treated as **conditional**. I did not re-prove it.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL (partial transfer input) and STATUS delta none are endorsed. This is **no
CLAIMED proof** of ES or of ES for large primes, and I found no major flaw. Conditional on (H), the deduction chain
(3)→(8)→§4→§5 closes at the level of rigour the note claims. All the `o(d)` claims are true asymptotically. One structural
caveat must go into the scope (F2): the gain is vacuous until `w=log log p ≳ e^{600}`.

## 1. Off-diagonal reduction and exact alignment with INTERSECT (1)

**Dictionary.** I checked (H) item by item as a specialisation of INTERSECT §1 (1):

| (H) in MANY | INTERSECT §1 | check |
|---|---|---|
| `ν=u−s`, `s,u≤z≈L^{.69}` | `0<|ν|≤L` | ✓ |
| `x≍Xsu=p^{.05+o(1)}` | `x∈[p^.049,p^.051]` | ✓ |
| `M,N′≥x^{1/(2w²)}`; actual lengths `≥X^.18/2` (m/u carries a Q-prime) and `≥Z₀/2` | same | ✓ (`Z₀=X^{1/w²}>x^{1/(2w²)}`) |
| β: primes, an interval, one class mod `4suB≤4L^{1.39}L^{.01}` | one class mod `d≤L^{10}` | ✓ |
| `λ_g=(−pg/·)`, `g|D≤L^{.007}` | `(−pg/k)`, `g≤L^{10}` | ✓; the remark about "a further character mod ≤4D vs WIDE §7" is true, but redundant against INTERSECT |
| K, `w₁=exp(w^.7)`, ratio 16, 𝒜, ξ | identical | ✓ |
| 𝓜*=`[L^C,exp(L^{1−η})]` minus bands, `η=w^{−.02}` | 𝓛 ⊆ `[L^{10⁹},exp(L/exp(w^.98))]` minus bands | ✓ **only with C=10⁹** (`L^{1−η}=L e^{−w^.98}` exactly) |
| `Φ((mk+u)/(4su))` read mod r∈𝓜* | Boolean F of marks met by `t=mk` | ✓ via the bijection `b↦C=4su·b−u` mod r (r>4su) |

The marks are `b≡0` (`C=−u`) and the ≤2 roots of `b²≡−4pg₀` (r∤4pg₀ since `L^C<r<p`). `C+ν=−s` for the b-mark. A root
mark has `C≡0` or `C≡−ν` iff `r|1+64pg₀s²` or `r|1+64pg₀u²`. This is exactly INTERSECT's exclusion, so declaring those
primes "no hit" is the correct repair. Its cost is right: there are `O(L)` such primes, each of mass `≤3/r`, so the cost is
`O(L^{1−C})`. After the `L^5`-truncations, `|E_sE_u|≤L^{10}·O(1)`, so the change to (3) is `O(L^{11−C})`. ✓

**Coefficient placement.** INTERSECT's "Limit" forbids coefficients that depend on the *observed marks*. In MANY, α
depends on m alone: `C_g(m/u)`, `I_s`, the s-side band and 𝓜* tests (which are "t≡0 mod r" events, i.e. a non-mark), and
the Q-count. γ depends on `h′/s` alone. Φ enters only through the INTERSECT mask. This is admissible. ✓

**Algebra.**
* `u n_s+u−s=s n_u` ✓.
* The class `mk≡u(4sv−1) mod 4suB` with k prime >Z₀>u forces `u|m`, and `(mk+u)/(4su)≡v mod B` ✓.
* Band primes are coprime to s, so `a|n_u`. Requiring `s|h′` and no band prime in `h′/s` makes `∑_a ξ(a)` equal to the
  exact one-prime-per-band, exponent-one, split-for-g′ indicator ✓.
* The Q-pair bookkeeping when `k∈Q` is correct: `n_s≤8Xz` has at most 5 Q-primes ✓.
* The `R−1` share expansion and the absolute bound `≤2^{1+a}`, including the square case `a∑binom(a,j)/(1+j)≤2^{1+a}`,
  were replayed exactly (replay R1).
* With g≠g′ the u-side twist sits entirely in γ, ξ. So "WIDE §8.2 with two different g's" is indeed harmless ✓.
* Size bookkeeping: per pair, `L^{−200}·su·B·L^{12}·L^{10}≪L^{−40}`; over `z²4^d` pairs this gives `L^{−35}` in (8) ✓.

**Truncation cost "O(L^{−45}) with q=12".** This is true, but naive Cauchy gives only `L^{−30}`. Hölder is needed:
`𝔼[2^{a_s+a_u}1_{2^{a_s}≥L^5}]≤L^{−45}𝔼[2^{10a_s}2^{a_u}]≤L^{−45}(𝔼2^{12a_s})^{5/6}(𝔼2^{12a_u})^{1/12}`. Say so (F6).

## 2. Moments, transfer and the distinct count (§§3–4)

* **(4).** The smallest `⌊a/20⌋` distinct large primes have product `≤n_s^{1/20}≤X^{.06}`. Each costs at most `2/e`, and
  `∑_{Z₀<r≤X^.06}1/r=O(log w)`. With `q≤.04 log w`, the log-cost is `2^{20q}·O(log w)≤w^{.555}log w=o(d)` ✓ (numeric
  ratio `<10^{−1}` already at `w=10^6`).
* **(5).** Recomputed:
  * the no-hit product on `(z,Z₀]` contributes `−w+O(log w)`;
  * each block gives `hw(1−log 2)` (or `1−2log 2`) from `e_j` of the masses `hw/2` (or `hw/4`);
  * the total is `−w log2−η w(1−log2)` (or `−2w log2−ηw(1−2log2)`).

  The bands all lie in block 1 (their log log span is `≈2.8w^{.3}`, against a block width `≈w^{.9}`). Their mass loss is
  `O(K)` ✓. `gg′` is a nonsquare for distinct squarefree `g,g′` ✓.
* **(2).** The derivation (no-hit product, odds ratio `≤(1+χ)/(r−2)`, `S^{m}/m!`) is correct. The mass-error term is
  `(100/h)(K+log w)=O(w^{.4})=o(d)` ✓. This is the same order as MESH (2).
* **Transfer.** There are at most 4 positions per prime. The majorant `binom(H′,t)≤∑_{i≥⌈t/4⌉}15^i binom(V,i)` for
  `H′≤4V` was replayed exhaustively for `V≤13` (replay R2). The leading term `(90ew/i)^i` at `i≥w^{1.5}/4` beats `3^t` and
  `L^{100}` asymptotically ✓. Moduli are `X^{.76+o(1)}` ✓. The disjointness of label, b and F classes away from
  `1+64pg₀s²` is correct, and so is the `O(1/r²)` total-variation bound per prime ✓.
* **(6).** The diagonal is `O(π m)`, using `∑_{g≠g′}m_{gg′}≈4^d2^{−2w}≪m`. The off-diagonal ratio is
  `∏_{z<r<L^C}(1−1/(r−1)²)=1+O(1/z)`, since the bands and Q lie above `L^C`, and the error above `L^C` is absolute
  `O(L^{1−C})` ✓.
* **(7)/(8).** These are correct, using `|E|≤W2^{a_s}` and the transfer in the class `e|n_s` (length `X^{.94}/B`) ✓.
* **§4.**
  * The sieve plus bounded differences give `∑I_s≫z/log z` ✓. The period `e^{(1+o(1))z}=X^{o(1)}` ✓.
  * Chebyshev gives an exception of `π log²z/(zm)` ✓.
  * The two-g discard costs `π2^{−w+5d/3}` ✓.
  * The large-`a_s` discard with `q=⌊.04log w⌋` costs `π2^{−7d/3}`, which caps T at `2^{O(d/log w)}` ✓.
* **Reciprocity (replay R3).** With g|b, n_s≡3 mod 4 and all primes split for `−pg`, one gets `(n_s/p)=−1` ✓.

## 3. Spacing (§5) and the lift

* **Phase 1.** The failure bound `(u+O(2^{m′}/r))/ξ` matches COVER §1's per-point bound ✓. The number of successes is
  `log₂(4/λ)/log₂(2−ξ)≈w−d/6+.0072d≤w−d/8` ✓.
* **Phase 2.** `kε=δ/4<δ(1−δ)`, and the near-period bound holds for growing k with grid error `(1+4^{m′})/r`, which is
  negligible since `C≥10⁹` ✓.
* **Phase 3.** This is new and correct. For each uncovered point the uncovered proportion is `≤v+O(2^{m′}/r)`. Markov
  gives a failure bound `≤√δ+o(1)`. `O(log w)` squarings reach `λ/4`. An empty open λ-arc would leave `≥3λ/4` uncovered ✓.
* **Failure count.** At least `d/8−o(d)≥d/20` failures are needed. The bound `binom(m′,l)w^{−.04l}=exp(−Ω(d log w))` ✓.
* **Transfer of the spacing failure.** Φ and the list events depend only on the first digit mod r. The shifts
  `2z_r(n_s/r)^{−1}/r` depend on the second digit, which is uniform and nonzero given exponent one. So the spacing failure
  is independent of Φ in the model, and the transfer keeps the rare `2^{−w}` list mass ✓. This is the key point, and it
  is right.
* **Lift (replay R4, 300 toy cases).** Integrality, `x=AV`, `n_sV=p+(A/g)c²`, `(V,c)=1`, `(U,x/g)=A/g`, credit `bs`,
  debt c ✓. CHARGE §3 (2) applies with `t=n_s`, `R=gU²≤p^{.2+o(1)}` and `W=c>1`. Its left sides are `≤p^{.7+o(1)}<k` ✓.

## 4. Sharpest weakness: the asymptotic onset (not an error)

Every `o(d)` in the note contains `ηw=w^{.98}`. This enters through (5), through `m′=Nj=w−w^{.98}−O(w^{.1})`, and
through the list mass. It is `o(d)` only because `log w/w^{.02}→0`. Replay R5 evaluated the bits
`2d/3−(1−log2)w^{.98}/log2` and the spacing slack `m′−need−d/8`. Both are **negative** at `w=10^6, 10^{10}, e^{50}, …, e^{500}`.
The crossover is near `w≈e^{600}`. In addition, the phase-1 per-step bound `δ/ξ≤w^{−.04}` needs `w≳e^{300}`.

This is structural, not fixable by retuning z. The spacing needs `(1−η)w≥log₂ z+O(1)` shifts, so `w^{.98}<d/3` is
unavoidable with MESH's `η=w^{−.02}`. In particular, for every p below `exp(exp(e^{600}))`, "`zm=2^{2d/3+o(d)}`" means an
expected success count below one. The label "Ineffective" is correct but understates this. Neither the "d-scale precision"
headline nor the theorem is false, but the scope should say so.

## 5. Input dependencies

| input | use | status at review |
|---|---|---|
| INTERSECT §1 (1) `23d29bcd8` | (H) = all signed off-diagonal cancellation | **unreviewed**. Local count corrected after MANY in `92b2e8b0c` (statement (1) unchanged). Treated as conditional ✓ |
| WIDE §§3, 8.2–8.3 `643c46606` | template of separation, sieve, inversion (re-proved inline) | reviews F–I, ACCEPT-WITH-FIXES |
| CORREL §§2–3 | GRH prime-character, truncated Perron | multiply reviewed |
| COVER §1 near-period, §2 shift formula (2) | §5 | reviewed A, B. **§2 is not in MANY's label** (F1) |
| CHARGE §3 `a0563abc2` | lock | instantiation checked here |
| MESH `dd56f954c` | not used at `24920c116`. Intended consumer of (1) | see F4 |

## 6. Required fixes (by location)

* **F1 (§0 Label).**
  * Pin (H) as INTERSECT §1 (1) at `23d29bcd8`, specialised by the dictionary of §1 above, with C=10⁹. Note that INTERSECT
    is unreviewed.
  * Add COVER §2 (2) and WIDE §§3, 8.2–8.3 (method reuse) to the inputs.

  The successor commit `889501821`, not reviewed here, upgrades the label to "PROVED relative to INTERSECT §1 (1)". That
  is acceptable only if INTERSECT's unreviewed status stays visible in the label.
* **F2 (§0 Scope, §1 Theorem).**
  * Define "failure", namely fewer than the stated number of distinct s with all three bullets.
  * Make the `o(d)` explicit. The count is `≥2^{2d/3}exp(−(1−log2)w^{.98}−O(w^{.3}+d/log w))`. The exception carries the
    reciprocal factor, with a different `O(w^{.98})` constant in its exponent.
  * State that the theorem is vacuous unless `w^{.98}≪d`, i.e. `log log p≳e^{600}`.
* **F3 (§1 C).** "C≥1000 (intended 10⁹)" is inconsistent with (H) as sourced: INTERSECT needs `L^{10⁹}`. Fix `C=10⁹` (done
  in `889501821`).
* **F4 (§0/§1, MESH interface).** (1) is not in MESH (4)'s per-profile form, because the absolute `O(L^{−20})` exceeds
  `exp(−wI(t))` once `I(t)>20`, and the profiles allow `wI≈10w log w`. The ν-weighted route does work:
  * MESH (3) gives `W≤exp(wΔ+O(w^{.9}))`;
  * `Δ≤∑h log(t_i/a)≤log 100+o(1)` by Jensen with `∑ht_i≤100`;
  * so `ν(E)≤2^{−2d/3+o(d)}+L^{−15}`, against MESH's tolerance `exp(−c d_*)` for `c<(2/3)log 2`.

  Either write this conversion or state that the combination is not claimed. Also require MESH's C=10⁹, so that MESH cells
  are admissible Φ. The successor adds a §6 for this, which I have not reviewed.
* **F5 (notation).** There are collisions to remove:
  * λ (character `λ_g`) vs λ (arc length);
  * m (bilinear variable) vs `m=∑m_g` vs `m_g`;
  * k (large prime) vs level k vs spacing `k=⌈w^.1⌉`;
  * d (bank size) vs gcd/debt;
  * x (bilinear length) vs `x=(p+k)/4`;
  * U (lift variable) vs INTERSECT's `U=L^{300}`;
  * δ, ξ, t, q (sieve or spacing vs bands, profile or moment).
* **F6 (§2).** Give the Hölder step for the `L^{−45}` truncation cost (see §1).
* **F7 (§1).** Clarify "Take g₀=1 if (H) is supplied just for this case; tests on F alone need only that version of (H)".
  Also say that the deleted 𝓜* primes, and all primes in `(z,Z₀]` outside 𝓜* and the bands, are forbidden for labels, as
  the "exactly" bullet requires.
* **F8 (Review line).** Record this review.

## 7. Replays (scratch `mktemp -d`, uv, `ulimit -v 2e6`, each <90 s, one process)

* **R1.** The share identity `R−1=∑_kλ(k)C(n/k)` and `∑|·|≤2^{1+a}`, exact in rationals, a≤8 with 30 random sign
  vectors each: 0 failures. The square-case inequality holds for a<60.
* **R2.** The majorant `binom(H,t)≤∑_{i≥⌈t/4⌉}15^i binom(V,i)` for all V≤13, H≤4V, t≤H: true.
* **R3/R4.** 300 random toy instances (p≡1 mod 4 in [10⁵,3·10⁵], g a product of ≤2 small primes, g|b, s≤30, all primes
  of n split for `−pg`). In every instance `(n/p)=−1`. For all roots c: `n|p+4gU²`, `A|x`, `n_sV=p+(A/g)c²`, `(V,c)=1`,
  `(U,x/g)=A/g`. 0 failures.
* **R5.** mpmath evaluation of the onset quantities of §4 above.

## 8. Not checked

* INTERSECT's proof and the Hughes internals (conditional by brief).
* The GRH prime-character bounds.
* CORREL's Perron lemma.
* COVER §1's Cauchy–Davenport proof (taken from its reviews).
* MESH internals beyond (2)–(4) and §1's parameters.
* The successor commit `889501821`.
* Priority.

No asymptotic simulation of §5 beyond the exponent arithmetic.

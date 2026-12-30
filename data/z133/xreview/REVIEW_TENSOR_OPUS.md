# Hostile cross-lab review: z133 TENSOR (Opus, of Astra work)

Target: `notes/z133/TENSOR.md` at `cfc8d4267`. The diff `64dabdfcc..cfc8d4267` adds only this note: no scripts, no data,
no master-file edits. Inputs were read at `64dabdfcc`: KIT §§0–7 in full and GLN §1 for the pin. Reviewer: Claude Opus,
in a side-agent worktree.

**Verdict: ACCEPT-WITH-FIXES.** I found no substantive error. Every main deduction behind (2) and its corollaries
checks line by line, given the stated inputs: KIT §§1–2 and 7.1, Dirichlet GRH, Dedekind ERH, and the GRH explicit
formula for Hecke characters. The required fixes are about presentation and scope precision (§4 below). Triage **NULL**
and `STATUS delta: none` are appropriate. No CLAIMED proof, and no major flaw.

## 1. What was checked, by section

### §1 Setup, Transfer and append
* **Parameters.**
  * `Z=X^100` is KIT's `Z₀` at `V=10⁸lw`.
  * `P₀=P′` has `J′=⌈V/(100w)⌉=O(l)` primes in `(l²,2l²]`, so `log P₀=(.02+o(1))V`.
  * B has `k≤V/(100l)=10⁶w` prime factors. The note's `2·10⁶w` is also valid.
  * Bank primes satisfy `q∈(32X/P,64X/P]⊂(X^.9,64X)`, so they are coprime to B.
* **Near condition (1)** is identical to KIT (6).
* **Odd-subset transform.**
  * The transform is `∏(1+χ)/2−∏(1−χ)/2`.
  * Violating (1) for both signs makes each product `<1/(4Y)`, through `|(1±z)/2|≤exp(−(1∓Re z)/4)`.
  * The sum over `<2Y` nonprincipal characters is then `<1`, so every class is covered. This step is correct.
  * The corollaries are right:
    * divisors `d|B` with `d≤X^89900`;
    * exponent `≤X^21000`, since `89900·.239=21486.1>21000`.
* **Append algebra, checked by hand.**
  * `m≡−1 mod 4g`, because `|S|` is odd and `P²≡1 mod 8`.
  * `m|b²+4pg`, because P is coprime to the q's.
  * `4H≡1 (m)` gives `mk≡p+b²/(4g)≡0`.
  * `k≡3 mod 4`, since `p≡1 mod 8` for all six classes and `16g|b²/g`.
  * `x=HJ` with `mJ=p+(H/g)b²`, and `g|H`: when g=2, `m≡−1 mod 8`.
  * `(J,b)=1`: a common prime would divide p.
  * `d=(u,x/G)=(H/g)(b,J)=H/g`, so the credit is H and the debt is b.
* **Scope.** The note correctly says that a hit gives `B|H` and nothing more ("no bridge to b").

### §2 Small conductors with no order cutoff
* **Power deficit.** `1−Re(εχ)^j≤j²(1−Re εχ)` follows from `|sin jx|≤j|sin x|`. With `h=⌈10V⌉` and `j≤n^.3`, the
  deficit is `20V²n^−.4→0`, so `F̄(χ^j)>1/2`.
* **Distinct powers.** When `ord χ>n^.3`, the `⌊n^.3⌋` powers are distinct characters mod D.
* **Expectation.**
  * The note uses `Σ_{ψ mod d}ψ(A_a)=φ(d)1[d|N_a−M_a]` and `μ{d|B}≪l/d` (KIT (2)). This needs `d≤X^89900<Z^900=X^90000`,
    which explains the constant 89900.
  * The `a=0` term is `lX^89900 2^−h`, which is negligible.
  * For `a≠0`:
    * `N_a−M_a≠0` because the primes are distinct.
    * `N_a−M_a` has at most `≈.1V` prime factors above Z.
    * So there are at most `(V+1)^899=exp(O(w))` admissible d, and `exp(O(w))≪n^.3=exp(.3w^1.2)`.
  * Markov then gives the result. Adaptivity is handled because the test sums over **all** characters for a fixed bank.
* **Small-order case.**
  * If every `s_z≤n^.3`, then `∏s_z²≤exp(O(w^2.2))=X^o(1)`, so `T≥D^.49`.
  * This contradicts §4's bound in both regimes:
    * `I≥P₀²`;
    * `I<P₀²`, where `D≥Y/P₀²` and `D^.49≥Y^.47≫X^.02 Y^.02`.
* **No circularity.** §4 uses only the `j=1` first-moment bound, which does not depend on the order case.

### §3 Kummer sums and degree cost
* **Identification.** The φ(s) degree-one primes over `z≡1 (s)` give exactly the φ(s) characters of exact order s
  (Galois conjugates of the power-residue symbol). This is the same identification as KIT §7.2.
* **Cyclicity and nonprincipality.**
  * `E/K` has degree s: at `q_t∤s`, K is unramified and `v=±1` (Eisenstein).
  * The twist by `ξ∘N` stays ramified at `q_t∤P₀`, hence nonprincipal.
* **Conductor.** I checked the Hensel step: `u≡1 mod ℘^{1+2v(s)}` is an s-th power, because
  `v(1−u)>2v(f′(1))=2v(s)`. This gives `N𝔣≤s^{3d}∏q_t^d P₀^d`, so `log C≪dVl≤dV²`. This is correct and generous.
* **Degree-linear error.** The claim `≪√U(log C+d)` with smooth W is the standard GRH bound.
  * It comes from `Σ_ρ|Ŵ(ρ)|≪Σ_T(log C+d log(T+2))/T²`, together with `O(d)` from trivial zeros.
  * Even IK Thm 5.15's sharp-cutoff form, `√x log x·log(x^d q(f))` (cited from memory, not re-read), is already
    **linear** in d. It gives `√U·dV³≤√U s V^4`.
  * So (4) is robust. The improvement over KIT (11), which assumed a squared form, is standard and not a new input.
    The sketch in the note is acceptable but loosely worded (fix F2).
* **Prime powers.** The contribution of degree ≥2 primes and prime powers, `O(d√U log²U)`, is correct. Omitted factors
  over `sP₀∏q_t` lie below `U/2`.
* **Free-position identity.** `Σ_θθ(A_a)=(z−1)1[z|N_a−M_a]` is correct.
  * After the twist the free-position sum is `≤U·V·O(V)`.
  * `a=0` gives `~U²` and is handled by coefficient mass.
* **Toy check.** For U=3·10⁵, the cubic, quintic and quartic sums for `A=7/11` and `A=13`, and for `A=7` at `s=7`
  (`q|s`), have size 240–670. The reference scale `√U s log²U` is about 2.6–6.1·10⁵. The control A=1 gives the main term
  `≈2.98·10⁵`.

### §4 Mixed conductor: the adaptive CRT compression
* **Reduction.** For squarefree B, `(ℤ/B)^×=∏(ℤ/z)^×`, so χ is a product of local characters, and the A-dependent
  choice is absorbed by summing all characters per pattern.
* **The quantity T.** Only tested positions contribute, so `T=∏_tested√z/s_z²`. The dyadic transfer to (5) loses
  `2^{O(k)}`, and the direction (`I≥I₀`) is right.
* **Enlargements.** Every enlargement precedes Fourier expansion and is nonnegative, because `F≥0` for both signs and
  `Σ|c_a|=1`. The enlargements are:
  * dropping distinctness and size;
  * free positions taking all characters;
  * order dyads.
* **Bad coefficients.**
  * Per order tuple, at most `O(w)` bank primes divide `∏s_j≤(2Y)^.25·2^k`, since `q>X^.9`.
  * The coefficient mass supported there is `2^{−h+O(w)}`.
  * A trivial bound of `H²(CV)^k` leaves `≈Y^−4.9`, which is negligible.
* **Good coefficients.** Some `q_t∤∏s_j` has `a_t≠0`, so (4) applies at **every** tested position at once. The bound is:
  * tested: `√U S²V⁴`;
  * free: `UV^O(1)`;
  * inactive: `U` (principal ξ) or `√U V⁴` (nonprincipal ξ).
* **Total.** The ξ average gives `X^o(1)H(S²/√A₀)[1/φ(P₀)+1/√I₀]`. I checked both cases (`√I₀≥P₀` and `√I₀<P₀`) against
  (5) and `P₀/φ(P₀)=e^{O(w)}`. The result is `≪(Y/P₀)X^−.018`. Counting patterns and dyads costs
  `exp(O(w²))=X^o(1)`.
* **Transfer to μ.** Each violating B contributes `≥1/2` from the `j=1` first moment. The count is a deterministic set
  per bank, so KIT §7.1's ambient budget (`L=X^.001`) applies **uniformly per bank**.
* **Weak regime.** With no inactive positions, the nonprincipal-ξ terms do not decay, so T is allowed up to
  `X^.02 P₀`. The note states this honestly through `max(1,P₀/√I)`.

### §5 From local product to global order
* **Divisibility.** `∏s_z/lcm s_z | R` holds by valuations: `Σa−max a≤Σ_{z≠z*}b_z`, where `z*` maximizes b.
* **Incremental `R_*` construction.**
  * Each step multiplies `R_*` by r and `∏r_j` by r or r².
  * The anchor never exceeds its true valuation.
  * Large shared r are excluded by KIT §7.1, so R is `X^.01`-smooth.
  * Hence `X^.05≤R_*≤X^.06` and `∏r_j≤R_*²≤X^.12`.
* **CRT exceptional twists.**
  * A twist is exceptional at position j iff `cond ξ | r_j`.
  * Twists exceptional at every position number at most φ(gcd).
  * Twists exceptional only somewhere save `X^{50−.12}` at a GRH component.
  * The Rankin tuple count is `X^{.12+o(1)}`.
* **Euler factor.**
  * The weight is `r^{−(Σa+max a)/2}`, with an extra r when `r|P₀` and all `a_j>0`.
  * The note's log-bound of `O(k^5+…)` is generous; the true small-prime part is `O(k³)`. Both are `o(l)`.
  * Excluding k=1 is necessary: at k=1 each P₀ prime contributes a factor ≈2, giving `2^{ω(P₀)}`. The toy confirms this
    value (`2.0001`).
* **Final inequality.**
  * `ord χ≥X^−.06 D^.25 min(1,I^.25/√P₀)`.
  * `≥D^.239` needs `D≥X^{5.45}` if `I≥P₀²`; otherwise `Y^{.24−o(1)}>Y^{.239+o(1)}`.

### §6 Representation-theoretic aside
* **Mathematics.** I verified the Clifford-orbit, rank and tame-conductor argument: all φ(s) faithful characters are
  present, so `dim−dim V^N≥φ(s)` at `q_t`.
* **GLN line pins.** I fetched `Challenge.lean` at `2e2c0bfdd88e`; its SHA-256 matches the GLN note (`7192667d…`). The
  cited lines are present:
  * BaseChange at 22941–42;
  * Induction at 22944–45 (rank × relfinrank);
  * InductivityOfLAndEpsilon at 22947–50;
  * Existence at 22973–74 (weak tensor products for Unit inputs);
  * Transfers at 23021–22.
* **Lines 37639–41** are `theorem base_change_induction_strong_artin … := sorry`, a placeholder in the spec. The note
  does not say this (fix F5). Nothing from §6 is adopted, so it does not affect (2).

## 2. Stress points tried

| Possible failure | Outcome |
|---|---|
| Is the near χ chosen after seeing the bank? | All tests sum over all characters for each pattern, for a fixed bank. Nothing is selected before estimating. |
| A bank prime divides some tested order, so the Kummer extension is not cyclic of degree s | Handled by the coefficient mass `2^{−h+O(w)}` per order tuple. |
| Free positions with `a=0` (`U²` each) | Included in the bad-coefficient group, which is negligible. |
| `s` slightly above `2U^.25` in the order dyads | (4) does not need that cap beyond `z∤s` and small ramified primes; see fix F1. |
| Interaction between `P₀` and `r_j` in §5 | Handled exactly by the gcd weight. The k=1 obstruction is noted. |
| Circular dependence between §2 and §4 | None. |
| Heuristic sanity | For a random B, the expected number of near characters is about `Y(V/n)^{n/2}→0`, so the conclusion is plausible and not suspiciously strong. |

## 3. Replay

All runs were in `mktemp -d`, under `ulimit -v 2e6` and `timeout 90`, with sympy via uv. Nothing was committed apart
from this report. Results:
* **Odd-subset transform and phase inequality:** 200 random cases.
* **Power-deficit inequality:** 10⁴ cases.
* **`∏s/lcm s | R`:** 3000 random prime tuples.
* **`R_*` construction:** 2000 runs. In every run `thr≤R_*≤thr·r_max` and `∏r_j≤R_*²`.
* **Euler factors:** k=2,3,4.
* **Append algebra:** all identities hold on 412 lifts at `p=1000000000561`, with g∈{1,2} and `m²b²≤p` (a stricter size
  condition than the note's).
* **Kummer/Ramanujan cancellation:** as in §1 above.

Not checked:
* the inherited KIT §§1–2 and §7.1 proofs, CUT, Hughes and CHARGE minimality;
* GRH/ERH sources, and the exact wording of IK 5.15 (recalled from memory);
* any numerical Hecke bound beyond toys;
* the F1–F4 screens beyond their inheritance;
* whether gln `Results/` proves the spec theorem.

## 4. Required fixes, by location

* **F1 (§3, before (4)).** State (4) for `2≤s≤U^{1/2}` (or any `s<U/2`), noting that the upper limit is used only for
  `z∤s` and for the ramified primes lying below U/2. The current cap `2U^.25` is slightly below the `2S_j` that §4
  reaches when `S_j≈(2U)^.25`.
* **F2 (§3, "Degree in the error").** Replace the loose derivation with a citation. Either quote IK Thm 5.15, which is
  linear in d (`√x log x log(x^dq(f))`), or use the smooth explicit formula with `N(T+1)−N(T)≪log C+d log(T+2)` plus
  `O(d)` from trivial zeros. Delete "the dual prime-power sum is empty at this scale".
* **F3 (§4, notation).** `H=∏U_j` clashes with the credit `H=(m+1)/4` of §1. D, T, k and I are each overloaded against
  KIT and the lift notation. Rename them.
* **F4 (§0 Label and Review).**
  * Record that the banks of KIT §1 carry post-review edits that remain unreviewed according to KIT §0.
  * Update the Review line with this file.
* **F5 (§6).** Name the declaration at 37639–41 (`base_change_induction_strong_artin`, `:= sorry` in the spec). State
  that its proof status in `Results/` was not checked.
* **F6 (§2).** Mark the "exact equality except at `O(n^.6V)` primes" remark as unused, or delete it. State explicitly
  that §4 relies only on the `j=1` bound, so there is no circularity.
* **Optional (§5).**
  * Note why k=1 must be excluded: the gcd weight would give `2^{ω(P₀)}`.
  * Note that the small-prime log cost is `O(k³)`.
  * The phrase "O(Vl) prime factors" in §2 can read "O(V) prime factors >Z".

## 5. Triage

NULL, as proposed. The note is a genuine partial restriction on the KIT obstruction: it excludes conductors up to
`X^89900` and local orders below `D^.239`. It stays inside a conditional, banks-only branch, makes no full-group hit and
reaches no ES conclusion. A WAVES line suffices; no STATUS or FRONTIER change.

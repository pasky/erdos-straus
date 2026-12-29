# Hostile cross-lab review: z132 RIVER at `bdde0f460` (Opus)

Reviewed: `notes/z132/RIVER.md` and `scripts/z132_river.py` at `bdde0f460`, the whole diff `471e59584..bdde0f460`.
Inputs consulted at `471e59584`: DENSE §§1–4, WIDE §§10–12, MESH §4, REACH §§1–3, SIDESTEP §§0–7, INTERSECT §0 and (9)
with its corollary, COVER §§1–3, THREE §0, z129 CHARGE §3.
Reviewer: Claude Opus (author lab: GPT/Astra). Scratch: one `mktemp -d` directory, under 2 GB, each script under 2 s.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the deductions of §§2–4 relative to the stated inputs.
All the exponent arithmetic in §4 closes with the stated margins. The fixes below are about the label and scope, one
missing uniformity sentence, and wording. CONDITIONAL is the right label, and I agree with triage NULL and STATUS delta none.
There is no CLAIMED proof of ES and no major flaw.

## 1. What I checked and how

### 1.1 The script, replayed and independently recomputed
* `uv run --offline --no-project python -B scripts/z132_river.py` prints PASS in 0.6 s.
* I audited the script's rigour line by line.
  * The 32-term series in `t=(x−1)/(x+1)` is correct: `range(1,64,2)` gives 32 odd terms. Each floored term loses less
    than 1 ulp, and the `+32` covers that. The tail bound `2t^65/(65(1−t²))` at `t≤1/3` equals `18/(8·65·3^65)`, as coded.
  * The power-of-two reduction takes min/max over `j·log2` correctly for both signs.
  * `D(·,upper)` rounds in the right direction everywhere: E uses the upper bound, `c_lower` uses lower `D(a)`, lower
    `D(l)` and upper `D(a+l)`.
  * `c_lower` is a valid lower bound. The function is strictly convex for `q<1`. The minimiser is bracketed in `(l,h)` with
    `f′(l)<0<f′(h)`, so `f(y*) ≥ f(l)+f′(l)(h−l)`, and the code uses the rigorous lower bound of `f′(l)`. The start `l=1`
    is legitimate because `f′(1)=−q log(1+a)<0`.
  * `min(0,c_j)` for the partial band is the right worst case.
* I recomputed everything in 40-digit mpmath, independently of the script:
  * `E=.138272050`, `Cℓ=.384456>.384`.
  * The prefix gaps run from `1.75·10^−4` (j=1) down to **`1.1234·10^−7` (j=20)**, so the 1e-7 margin is tight but real.
  * `D(.56754)=.11098035<.110981` and `c_{1/2}(.56754)=7.6406·10^−6>.000007`.
  * The diagonal values `c_{q_j}(a_j)` are all `≈0` (`|·|<7·10^−11`): each `q_j` was tuned to make `c_{q_j}(a_j)` vanish.
  * `c_{1/2}(a)` vanishes at `a=.5675484`, which gives a budget `.25−D(a)=.139024`. This confirms the "below .13902" remark.
    `a=.56754` sits just below that threshold, where `c_{1/2}` is still positive.

### 1.2 §2, the first drop and the weighted-to-unweighted conversion
* **DENSE §4 interface.** The conditions hold: `Z=L^.38 ≤ L^{Cℓ−ε}` with `ε=.003`, and `H∈(8ZX,16ZX+¼]`, `b∈(X,2X)`,
  `B=1`. The lock and old-lock data are unchanged. Going below `a=.5` repeats WIDE §10.1's argument: the orientation count
  uses only the total J, the Stirling block sums need only `⌊a_i h w⌋→∞`, and nothing in the argument used `a≥.5`.
* **MESH (7) with non-uniform widths.** I re-derived this by summation by parts:
  `∑_i h_i d_i − ∑_{i≥2} h_{i−1} d_i = ∑_i (d_i−d_{i+1}) h_i ≤ d₁ max h ≤ n max h`. So "saving ≥ ∑hd−n max h" is
  correct. With the fixed order `n=10^14`, Markov at `Δ+max h+300/n` gives the stated tolerance
  (`10^−12+3·10^−12<10^−10`). The space count `(1+2^n)^{nN}` is a constant, and the number of profiles is `exp(o(w))`
  for fixed N.
* **Deduction from (4).** The block identity `H_a(t)−1=D(t)−D(a)−D(t−a)` holds. Interpolating with
  `max(β,I)≥qβ+(1−q)I` is valid.
  * Blocks after the prefix contribute `(1−q)hD≥0`.
  * Full bands before j contribute `≥l_i c_q(a_i)`. A partial band j contributes `≥l_j min(0,c_q(a_j))`.
  * Clipped blocks with `t<a_i` give `(1−q)D(t)+1≥1≥c_q(a_i)`. Here `c_q(a)≤1` follows from `y=1−a`:
    `D(a)+D(1−a)=1−h(a)`. Such blocks also force `W=0` anyway.

  The contradiction with (2) then gives `#arrivals>XL^{−.1385}`, with no o(1) loss in the exponent.

### 1.3 §3, the transfer rules
* **Credit and debt algebra.**
  * By hand: with `n=4F₀−1`, `e|r`, `y²≡−4pe (n)`, `u=(F₀/e)y`, I get `n | p+4eu²`, `x=F₀V`, `nV=p+(F₀/e)y²` and
    `(y,V) | p`. Then `y<p` gives `D=F₀/e`, credit `F₀` and debt `y`, with `k≡3 (4)` from `n≡3`, `p≡1 (4)`.
  * By machine: **457/457** random instances, `p≈10^14` in the six Mordell classes, random r, s, random squarefree odd
    `e|r`, smallest root y, `0<k<p`. All gave credit exactly `rs` and debt exactly `y`.
  * The CHARGE §3 (2) sizes hold: `R=Gu²≤p^{.2+o(1)}`, `x/k≈F₀`, `W=y≤p^{.05+o(1)}`, so both left sides are `≤p^{.7+o(1)}`.
* **Reciprocity in Free.** It is correct: `(e′/n)=1` for odd `e′|r` because `n≡−1 (e′)` and `n≡3 (4)`. Then
  `(−p/n)=−χ(n)=1` at `χ(n)=−1`.
* **Model means.**
  * Per block, the one-list exponent is `−hw(D(a)+aℓ)`: `(hw/2)^j/j!·e^{−hw}` at `j=ahw`.
  * The two-sign exponent is `−hw(D(a)+2aℓ)`.
  * The Free diagonal `J²L^{−2ℓ}=A²≤A` holds.
  * The Chebyshev exceptions are `π/(SA)`, which matches both displayed bounds.
  * `D(v)+min(v,.9)ℓ≥.5` holds for every `v≥0`, so including `v<.2` is fine. REACH (7) gives the v-profile bound throughout.
* **SIDESTEP §7 / INTERSECT (9) windows.**
  * `x≍Bsu` with `B≤XL^{.5}` and `s,u≤L` stays in `[p^.049,p^.051]`, and `4su≤L^{10}`.
  * The upper-subinterval hit is automatic in the last medium block: `L^{1−η−h}=L/exp(w^.98+O(w^.9))>L/exp(2w^.98)`.
  * `log m ≤ wL/exp(w^.98)+log L` stays inside INTERSECT's `M≤exp(L/exp(.5w^.98))`.
  * Per-block counts are 1-bounded functions in `α_m(C)` (s side) and in `γ(h′)`/`ξ(C,W)` (u side), and γ does not
    read the register.
  * Label primes and register primes are disjoint because primes of `1+64ps²` are omitted
    (`r≡1/(4s)`, `F(r)≡0 ⇒ 1+64ps²≡0`).
  * Replacing the `.07`-loss (SM) with the per-pair `L^{−100}` bound is legitimate: SIDESTEP §1 itself says `≪L^{−15}`
    per pair suffices.
* **COVER §2.**
  * The medium labels lie in COVER's `M` (upper endpoint `exp(L/w²)` is allowed).
  * There are enough exact primes for every fixed `ρ<a`, with `γ/ℓ<ρ`.
  * The `j=M^{−1}` transforms are available for `M≤L^K`.
  * At scales `B≥X` only the rounding changes.
* **Inverse (5).**
  * It is the REACH §2 proof with the MESH binomial rows restored.
  * `Δ_1≤I` uses `tℓ−1≤D(t)`, and `2Δ_1≤I+1` uses `2(tℓ−1)≤D(t)+1`. I checked both on a grid: the minima are 0, at t=2
    and t=4 respectively.
  * `2Δ_a≤I+o(1)` at `a=.56754` uses `D(a)+D(t−a)−D(t)/2>7.64·10^−6` on `t≥a` (grid minimum `7.6407·10^−6`).

### 1.4 §4, the full exponent ledger, checked by hand
| step | requirement | value |
|---|---|---|
| Fixed at b | `σ₁=aℓ+.24996∈[.4,.96]`; exception exponent `>β` | `.64335`; `.1389797>.1385` |
| output Y | `Y/(nL^{−γ})→∞` | `≫L^{.00003}` |
| c-pairs | `−β+.24996−D(a)−.25` | `−.249520 ≥ −.24954` |
| profile at c | `μ=.24958+Δ−I≥.00002−o(1)`, `I≤.49912+o(1)`, `Δ≤I/2` | from (5) and `c_{1/2}>0` |
| Fixed at c | `σ=ℓ+μ+.00005≤.9428`; exception `.24963+Δ` vs count `.24956+Δ` | margin `.00007` |
| output B′ | `B′/(nL^{−γ})` | `≫L^{.00004}`; `B′≤XL^{.4997}` |
| d-pairs | `≥B′L^{−.24961−Δ}` | ✓ |
| `I′>3` discard | `L^{Δ₁−I′}≤L^{(1−I′)/2}` | `<L^{−1}` |
| Free at d | `σ′=ℓ−μ−.00058≥.44299`; exception pairs `B′L^{μ−.49942}` | margin `.00022+I−2Δ` |
| output z | `YL^{−.0003}/(MnL^{−γ})` at `M=L^{.0001}` | `≫L^{.00007}` |
| order | `b<z<c<d`, `H/c>4L^{.13}`, `c/z>L^{.0003}/2` | ✓ |

Every inequality in §4 holds as stated. Level distinctness follows from the distinct debt sizes, except possibly `d=H`,
which the note discloses and makes avoidable.

## 2. Challenges and debate
1. **The "conditional cost at c" idea is sound.**
   * The worry was double-dipping: using the rarity `L^{−I}` of the c-profile both to locate c and to pay the next
     exception.
   * This is not circular. The Forward exceptions are counted **unconditionally** over all integers of that F-profile,
     and the concentration `|E_t|≥YL^{−.24956−Δ}` is a lower bound on actual c in that same cell.
   * The rise to d then grows only by `μ+.0001`. The repeated-arrival cost `L^{Δ}` reappears at d and is cancelled by
     `2Δ≤I`. That is exactly why `a` must satisfy `c_{1/2}(a)>0`.
2. **Uniformity in σ and the scales (required fix R2).**
   * Here μ is chosen after p is fixed, so `σ=ℓ+μ+.00005`, `σ′` and `B′` all depend on p.
   * The Forward statements are claimed uniform in profiles but not explicitly in `σ∈[.4,.96]` or in `B,B′∈[X,XL]`.
   * The o(1)'s plausibly do not depend on σ: they come from w-dependent block, sieve and Stirling losses. Still, this
     must be stated, or μ must be rounded up to a grid.
   * Rounding μ to a multiple of `10^{−6}` is the safer fix: there are then finitely many σ, and every margin
     (`.00005, .00004, .00007, .00022`) absorbs the change.
3. **Dependency scope.**
   * RIVER uses INTERSECT (9) only, not the masked INTERSECT (1). Through SIDESTEP §5 it uses INTERSECT §2 unmasked.
   * It does not use REACH (A) or MANY §§5–6. THREE, by contrast, needs (1).
   * This smaller footprint is a genuine and useful distinction, but it should be stated, not left implicit in
     "the underlying inputs in … INTERSECT".
   * Conversely the label understates the newly adapted, unreviewed pieces:
     * Forward/Fixed with per-block `a<1`, e=1, input scales up to `XL^{.5}` and `I≤3`.
     * Free without the .07 loss, with per-block counts and with `v` down to 0.
     * The inverse with binomial rows at `a<1` on the growing mesh.
     * §2's launch down to `a=.15175`, with non-uniform fine widths and a fixed-order moment.

     None of these is reviewed in a source note.
4. **Is the §2 PROVED sub-label right?** It is PROVED relative to DENSE §4, MESH §§3–4, the WIDE §10.1 extension below
   .5, FLIP §3.1 and CHARGE §3. WIDE, FLIP and CHARGE are missing from the list. "no Hughes" is correct.
5. **Significance.**
   * After H, only b is a record. z lies above b, and the second contraction is the tiny `L^{.0003}/2` from a non-record c.
   * Against THREE (three strict drops on a larger conditional stack) this is not a record. The note says so (Scope),
     and NULL is right.
   * Its value is methodological: carrying profile cost through two transfers, on a smaller analytic footprint than THREE.
6. **Falsifiers.**
   * F1: at an odd square, `χ≡1` forces `E_s=−A_s`, so the Forward lemma cannot fire. This is inherited from SIDESTEP F1,
     and the table's terse version is acceptable.
   * F3 and F4 are fine.
   * Nothing in the note predicts behaviour at 4545, 131/241 or 409/2521/3361.

## 3. Required fixes, by location
* **R1 (§0 Label).**
  * Add WIDE §10.1, FLIP §3.1 and CHARGE §3 to the inputs of the PROVED-relative §2 sub-label.
  * State that the masked INTERSECT (1) and REACH (A) are not used.
  * List the new unreviewed adaptations of §3 and §2 (item 2.3).
* **R2 (§3 Forward and §4).** State uniformity of the Forward/Inverse estimates in `σ∈[.4,.96]` and in `B,B′∈[X,XL]`.
  Alternatively, round μ up to a multiple of `10^{−6}` before choosing σ, B′ and σ′.
* **R3 (§1 display (1)).** Write `H≤16XL^{.38}+1/4` (or `<17XL^{.38}`, as WIDE does), since `H=(m+1)/4`, `m≤64ZX`.
* **R4 (§3, SIDESTEP §7 paragraph).** Fix the wording. (9) gives (FR) by its corollary; (FR) together with SIDESTEP (4)
  gives the Cauchy bound in §7. As written, "(9) and (4) give (FR)" conflates the two steps.
* **Optional.**
  * O1 (§2 after (4)): add one line on clipped blocks (`t<a_i ⇒ W=0`, or block value `≥1≥c_q(a_i)`).
  * O2 (script): add the §4 linear exponent ledger as rational checks.
  * O3: resolve the notation clashes, where D, E, I, a and H each have two meanings.

## 4. Coverage, and what I did not check
* **Checked:** everything in §1 above. That covers all numerical inequalities, the script's rigour, the §2 logic, the
  §3/§4 exponent ledger, the credit/debt identities (hand plus 457 toy instances), the reciprocity step, the CHARGE size
  conditions, and the window fits to SIDESTEP §7 / INTERSECT (9) / COVER §2 / REACH §2.
* **Not checked:**
  * The proofs of INTERSECT (9), SIDESTEP (4)/§5, Hughes internals and GRH inputs.
  * A line-by-line re-proof of SIDESTEP §§2–3 subset inversion and register independence under the new per-block tests.
    I checked only the resulting exponents and the bounded-function placement.
  * The FLIP/MESH pivot proof beyond the width change.
  * COVER §1.
  * A toy test of unrestricted minimality: the CHARGE inequalities are vacuous at testable sizes.
  * Any effective onset (none exists), and priority.

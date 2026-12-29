# Hostile cross-lab review C of z132 RIVER (Opus, Claude lab; author Astra)

Reviewed: `notes/z132/RIVER.md` and `scripts/z132_river.py` at `bdde0f460` (diff `471e59584..bdde0f460`, two files only).
Sources consulted at `471e59584`: DENSE §§1–4, WIDE §§10–12, SIDESTEP §§0–3,5–7, MESH §§3–4, REACH §§2–3,
INTERSECT §0, z129 CHARGE §3. Not re-read: COVER, FLIP, THREE, COUNT, Hughes.

**Verdict: ACCEPT-WITH-FIXES (minor; label/scope wording and one cosmetic range).** No CLAIMED proof, no major flaw.
**Triage:** I agree with NULL for STATUS (a conditional pointwise partial transfer; z>b, so the record low is not
lowered). It deserves a WAVES line. It is not a BARRIER and not a RECORD.

## 1. Answer to the focus question

*Are all four transfers linked, with both two-step net decreases at individual inputs including exact minima?*
**Yes, relative to the §3 transfer rules and (5).** I re-derived the whole §4 ledger independently (below). The chain
is genuinely pointwise. Each c is an output of an actual (b,s) pair from an actual (H,b) history, with one history
selected per b. The second-step exceptions are counted unconditionally on the whole F-profile cell t and compared
with the absolute number of our c in that cell. The third-step exceptions are charged with multiplicity through
(5) at d. So some (c,s′)→d has a d that is non-exceptional for Free, and the Free success gives z. All five levels
satisfy the CHARGE §3 (2) inequalities (both left sides `≤p^{.7+o(1)}`, `k≥p^{.95−o(1)}`). So each exhibited debt
is the unrestricted minimum at its level. Distinct debts force distinct levels: `b<z<c<d`, `c,z<H`, and only `d=H`
can occur, which the note handles. The two net decreases are `H/c>4L^.13` and `c/z>L^.0003/2`. The second exceeds
1 only once `L>2^{3334}`. That is asymptotically fine but worth stating (fix F5).

Not claimed, and correctly scoped: contraction from an arbitrary c, re-entry at z, cumulative credit, or ES.

## 2. Independent re-derivation of every §4 constant (hand plus float replay)

`ℓ=.693147`, `a=.56754`, `D(a)=.1109803`, `R(a)=D(a)+aℓ=.504369`. Throughout, a "fit" is the slack in the exponent of L.

| step | claim | my check | slack |
|---|---|---|---|
| σ₁ range | `σ₁=aℓ+.24996∈[.4,.96]` | `.643349` | ok |
| first exception | `.24996−D(a)>.138979>β=.1385` | `.1389797` | `7·10⁻⁷` over .138979; `.00048` over β |
| first output fit | `Y/n≫L^{−aℓ+.00004}` and `Y>nL^{−γ}` | ratio `L^{.00003}/4` | `.00003` |
| pairs at c | `X L^{.24996−.1385−D(a)}≥Y L^{−.24954}` | `Y L^{−.249520}` | `.00002` |
| profile pigeonhole | `#c_t≥Y L^{−.24956−Δ}` | pairs `≤L^{Δ}#c_t`, `L^{o(1)}` profiles | `.00002` |
| (6) | `μ=.24958+Δ−I≥0`, `I≤.49913` | `I−Δ≤.24956+o(1)`, `Δ≤I/2+o(1)` ⇒ `I≤.49912+o(1)` | ok |
| 2Δ≤I at a | `c_{1/2}(.56754)>.000007` | `7.64·10⁻⁶`; threshold `a*=.5675484` | ok, a is just below a* |
| σ₂ | `ℓ+μ+.00005∈[.4,.96]` | `≤.9428` | ok |
| second exception | `I+μ+.00005=.24963+Δ>.24956+Δ` | exact identity | `.00007` |
| second output fit | `B′=YL^{μ+.0001}>nL^{−γ}` | ratio `L^{.00004}/8` | `.00004` |
| pairs at d | `≥B′L^{−.24962−Δ}` | `B′L^{−.24961−Δ}` | `.00001` |
| `I′>3` discard | `I′−Δ₁≥(I′−1)/2` | `max_y D(1+y)−2D(y)=.5805<1` (at y=φ) | pairs `≤B′L^{−1}` vs `B′L^{−.4992}` |
| σ₃ | `ℓ−μ−.00058∈[.4,.96]` | `≥.44299` | ok |
| Free exception | `B′L^{−I′−σ₃+ℓ−.5}` with `D(v)+min(v,.9)ℓ≥.5` | min at v=.5 is exactly .5; `.9ℓ=.624` | ok |
| third margin | `.49942−μ−(.24962+Δ)=.00022+I−2Δ` | exact identity | `.00022` |
| final fit | `YL^{−.0003}/(MnL^{−γ})≫L^{.00007}` | `n<8YL^{ℓ−.00048}`, `M≤L^{.0001}` | `.00007` |
| order, ratios | `b<z<c<d`, `H/c>4L^.13`, `c/z>L^.0003/2` | yes | — |
| scales | all `B,B′∈[X,XL]`, `s≤L` | max `B′=XL^{.4997}` | ok |

Budget logic, rederived from scratch. Write κ for the deficit of pairs at c. The first Fixed step forces
`κ≥β+D(a)`. The last step needs `2κ+2Δ−I<.5`, and `2Δ≤I` needs `c_{1/2}(a)≥0`, i.e. `a≤a*=.567548`. So
`β<.25−D(a*)=.139024`. This confirms the note's ".13902" and its claim that WIDE's `.144` misses.

## 3. §2 (first drop) and the checker

* **Script replay** (`mktemp -d`, `ulimit -v 1e6`, `timeout 90`, uv). It prints PASS in 0.7 s. I audited the rigour:
  * The series tail `2t^{65}/(65(1−t²))` with `t≤1/3` is correct.
  * Floor rounding gives the lower bound and `+32/SCALE` the upper. The `j·log2` outward rounding is correct for negative j.
  * D is rounded in the right direction everywhere: E uses the upper bound; c uses lower bounds for `D(a),D(l)` and the upper bound for `qD(a+l)`.
  * The bisection keeps `f′(l)<0<f′(h)`. The tangent term `(h−l)·f′_lo(l)` is a valid lower bound by convexity.
* **Independent float replay.** `E=.1382720`, `C=.554652`, `Cℓ=.384456`. All 20 prefix margins are positive. The
  minimum is `1.12·10⁻⁷` (band 20), above the required `10⁻⁷` and far above the `10⁻¹⁰` tolerance. With q re-optimized
  per band, β could be about `.13845`, so the stated β is not over-tight. Note that `β−E≈.00023`: the unweighted
  count loses almost nothing over the weighted one. This is plausible because Δ≥0 includes the empty prefix, so a
  profile with t≈1 everywhere has W≈1.
* **(4)'s derivation.**
  * The interpolation `max(β,I)≥qβ+(1−q)I` with q chosen per prefix is legitimate.
  * The identity `H_a(t)−1=D(t)−D(a)−D(t−a)` is correct, so the prefix saving per block is `D(a)+D(y)−qD(a+y)≥c_q(a)`.
  * Using `min(0,c)` for the partial band j is correct.
  * Dropping the post-prefix `(1−q)D(t)≥0` is correct.
  * Blocks with `t_h<a_i` have W=0, so the clipping is only rounding.
* **MESH adaptation to unequal widths.** Pivot savings are `∑_k h_k d_{k+1}`, so the excess over `∑h_k d_k` is
  `∑h_k(d_k−d_{k+1})≤n·max h`. Abel summation with nonincreasing d then gives `∑d_i(e_i−h_i)≤nΔ`. The note's
  "MESH (7) with max h" is correct. With fixed `n=10^{14}` the space count and `n!` constants are bounded. The 100w
  main-term bound does not depend on n. `max h+300/n<10⁻¹⁰` holds.
* **DENSE §4 extension.** Its root-arc proof uses only `J=Cw`, `Z≤L^{Cℓ−ε}` (here `.38<.3845−.003`) and squarefree
  harmonic sums. None of these needs `a_i≥.5`, which is the same reasoning as WIDE §10.1. It now goes down to `.15175`,
  which is new and was not reviewed in DENSE, MESH or FLIP. The interface looks sound to me.

## 4. §3 transfer rules: what I checked and the residual risk

These rules are new adaptations and they carry the load.

* **Mean and cost exponents.**
  * Fixed: per block `e^{−hw}(hw/2)^m/m!` with `m=⌊ahw⌋`, together with the no-hit factor `e^{−w}` on `(S,Z)`, gives `L^{−R(a)}`.
  * Free: the two-product bound is `−D(a)−2aℓ`; the diagonal satisfies `J²L^{−2ℓ}≤A` because `J≤2^{.9w}`.
  * Cell cost: `π≤L^{−I}` (Fixed) and `L^{−I−D(v)}` (Free). Chebyshev then gives the exception `π/(SA)`.
  * All of this matches SIDESTEP (1)–(3) and WIDE §11's analogous cost.
  * In Free, SA can be below 1 at small v. The bound is then trivially true (it exceeds the cell), so nothing breaks.
* **SIDESTEP §7 window.**
  * The m window `[exp(L/e^{2w^.98}), L·exp(O(wL/e^{w^.98}))]` lies inside `[A,exp(L/e^{.5w^.98})]`.
  * `x≍Bsu≤XL³` is inside `[p^.049,p^.051]`.
  * The unit classes mod `4su≤L^{10}` are fine.
  * The external losses fit `L^{30}`.
  * The "upper subinterval is automatic in the last block" step holds because `hw≈w^.9<w^.98`.
* **Register disjointness.** This comes from omitting the primes of `1+64ps²`, `s≤L`: a common prime of n and F(r) would divide that number. Checked.
* **Level identities.**
  * I checked `4F₀≡1 (mod n)`, `k≡3 (4)`, `x=F₀V`, `nV=p+(F₀/e)y²`, `(V,y)=1`, `D=(u,x/G)=F₀/e`, credit F₀ and debt y by hand.
  * Toy replay: 1,005 random small instances (p≈10⁵, `r≤60`, `s≤8`, random squarefree `e|r`, random root y). All identities held. This tests identities only, not minimality or ranges.
* **(5).**
  * It matches REACH §2 (5) with the MESH §4 binomial rows.
  * The non-medium part is only bands plus one giant prime, so it has `L^{o(1)}` choices. P lies in O(w) dyads.
  * The multiplier discard is justified with `n≤8XL²`.
  * For `a=1`: `Δ₁≤I` and `2Δ₁≤I+1`, since `D(1+y)−2D(y)≤.5805`.
* **Not verified (residual risk).** I did not check the second-moment and subset-inversion bookkeeping of SIDESTEP §2
  under per-block exact counts and growing N. I did not check the uniformity in σ∈[.4,.96] and I≤3 (versus I≤1.80
  in SIDESTEP). I did not check that INTERSECT (9) and SIDESTEP (4) accept the per-block profile functions as α,ξ;
  the note asserts this and it looks structurally right. COVER's multiplier-transformed coverage I took as stated.
  These items are exactly what makes the result CONDITIONAL-plus-adaptation. They need a separate audit before any upgrade.

## 5. Required fixes, by location

* **F1 (§0 Label).**
  * "CONDITIONAL on SIDESTEP (4) and INTERSECT (9) … We use proposed estimates" is inconsistent with those sources' own labels (PROVED rel. Hughes internals) and understates the new risk. Say instead that RIVER is conditional on those inputs *and on the new unreviewed adaptations here*. List them: the §3 Fixed/Free rules (per-block density a<1, variable σ, `B∈[X,XL]`, F-only input cells, I≤3, no .07 loss), (5) at constant a, and §2's extension to `a_i≥.15175` with unequal widths.
  * In "§2 alone PROVED relative to DENSE, MESH …", also name the WIDE §10.1 extension argument and FLIP §3.1, which is offered as an alternative.
* **F2 (§1 (1)).** `H≤16XL^.38` is off by up to 1/4: `m≤64ZX` gives `H≤16ZX+1/4`. Write `<17XL^.38` (as WIDE does) or `≤16XL^.38+1/4`. Cosmetic; no downstream effect.
* **F3 (notation, cosmetic).** n is both the moment order (§2) and the label. D, E and H are each overloaded (lift gcd vs entropy; exceptional set vs exponent vs `E_s`; debt vs `H_a`). Rename the moment order, e.g. to `n₀`.
* **F4 (§4, optional).** State that the upper bound `μ≤.24958` is used only for the σ ranges, which have slack ≥.04. Also state the tightest slacks: `.00001` (pairs at d), `.00002` (pairs at c, μ≥0), and `7·10⁻⁷` in ".138979".
* **F5 (Scope).** Add that the second net decrease `c/z>L^.0003/2` exceeds 1 only for `log p>2^{3334}`, in addition to the existing w-onset remark.

## 6. Coverage

* **Checked:** the whole §4 ledger, line by line; all §1 ratios and orders; §2's interpolation logic and the MESH unequal-width pivot step; the DENSE §4 interface; the checker's rigour plus an independent float replay; the threshold a*; the budget .13902; the CHARGE lock inequalities; the credit and debt identities (hand plus 1,005 toys); and the parameter windows of SIDESTEP §§5,7 and REACH §2.
* **Not checked:** GRH; Hughes; INTERSECT (9) itself; COVER; FLIP; the full SIDESTEP §2 moment proof under the new profile; effective onset; priority.

Scratch work was in `mktemp -d` (`/tmp/tmp.CzuCGZ3YCS`), one process, under 1 GB and under 1 s per script.

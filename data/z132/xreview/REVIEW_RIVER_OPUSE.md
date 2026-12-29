# Hostile cross-lab review: z132 RIVER at `c895ce792` (Opus)

Object: `notes/z132/RIVER.md` and `scripts/z132_river.py` at `c895ce792`. The diff `bdde0f460..c895ce792` adds §5 (HUB launch),
§6 (iteration-rule bound), the H bound `<17X L^.38` and the `a=.58` checker lines. Cited sibling: `notes/z132/HUB.md` at
`bdb26ccb5`, which is **not an ancestor** of `c895ce792`.
Reviewer: Claude Opus (other lab than the Astra author). Read-only on the work. Scratch dir `mktemp -d` → `/tmp/rivrev.Rysww7`.

**Verdict: ACCEPT-WITH-FIXES (minor, mainly form and scope).** I found no mathematical error in §5 or §6. There is no
CLAIMED proof of ES and no major flaw, so I sent no alert.
**Triage:** §§1–5 NULL for STATUS (agree). §6 should be **BARRIER-SCOPED**: one FRONTIER §6 line, not just NULL.

## 1. Coverage

| item | how checked | result |
|---|---|---|
| `scripts/z132_river.py` | replayed (`uv run --offline --no-project python -B`, `ulimit -v 2e6`, 0.7 s) | PASS |
| checker soundness | read in full: series log with floor rounding, a `+32/SCALE` upper bound and tail `18/(8·65·3^65)`; convex bisection with tangent lower bound `f(l)+(h−l)f'(l)_lo`; direction of the D upper/lower bounds; that (4) is implemented exactly as stated | sound |
| §2 saving logic (4) | hand: `max(β,I)≥qβ+(1−q)I`, `H_a(t)−1=D(t)−D(a)−D(t−a)` (verified algebraically), the prefix ending in band j, the empty prefix covered by j=1 | correct |
| §4 bookkeeping | every exponent hand-replayed (see §3) | correct |
| **§5 bookkeeping** | every exponent, σ-range, scale-range, spacing and ordering claim hand-replayed. Float cross-check plus a sweep over all admissible `(I,Δ)` | correct; smallest margin `.00114` |
| §6 inequalities | hand derivation of all steps. Float scans of `D(u)+D(1+u)`, `D+2f`, `3f−ℓu` and `D+f` on `u∈(0,1]`. Independent min–max game solver on a grid (constant-in-block replies, including `t=1+a` and `t=1`) | correct, with slack |
| HUB §1/§4 numerics used by §5 | δ, `Jℓ/w`, tangent table `c_{ji}`, `q_jI*+Σ>.061736`, case split at I* | correct |
| **not checked** | the analytic stack (SIDESTEP (4)/§7, INTERSECT (9), REACH §2 (5), MESH §§3–4, COVER §§1–2, CHARGE §3, DENSE §4); the §3 forward/inverse derivations beyond their bookkeeping; HUB §§2–3 proofs (CRT under the progression shift, congruence pivot, simultaneous-g moment) beyond plausibility; z131 references at `471e59584` | inherited, unverified |

## 2. §5: the stronger contraction pair (HUB launch)

**Input.** HUB §1 at `B=B₀≤L^.0001`, `Z=L^.47`: `B₀Z≤L^.4701≤L^.472` ✓. It gives `≥X/(B₀L^.13)≥X L^−.1301` distinct b,
with `b∈(X,2X)`, `b≡v (B₀)` and `H=(m+1)/4` where `m∈(32ZX,64ZX]`. Hence `8XL^.47<H≤16XL^.47+1/4<17XL^.47` ✓. The second lift
has `G=g`, `u=(H/g)b`, credit H and debt b. Downstream only `b∈(X,2X)` is used, and Fixed at e=1 does not see g ✓.

**First Fixed, a=.58, no input profile.**
* `D(.58)=.1040582<.10406` ✓.
* `σ=aℓ+.23495=.63698∈[.4,.96]` ✓.
* The exception exponent is `.23495−D(a)=.130892`, which is >.13088 and >.1301 (margin `L^.0008`).
* Pairs/Y′ is `−.1301−D−.00005=−.234208≥−.2343` ✓.
* Spacing: `Y′/(8X L^{σ−γ})=L^.00004/8` ✓.

**Concentration at c.**
* `c_{1/2}(.58)=−.0111745` (float), certified `>−.01118`. Since `H_a(t)−1−D(t)/2=−[D(a)+D(t−a)−D(t)/2]≤−c_{1/2}(a)` per unit
  width (blocks with t<a give −1), we get `2Δ−I≤.02236` ✓.
* `|E_t|≤Y′L^−I` gives `μ≥.0002`.
* `Δ≤I` (margin `D(a)` per width for t≥a) gives `μ≤.2345` ✓.
* `I≤.49096`, `Δ≤.25666` ✓.

**Second Fixed, a=1.**
* `R=ℓ`. The in-profile exception exponent is `I+μ+.0001=.2346+Δ`, which beats the profile population exponent `.2343+Δ` by
  `.0003` ✓.
* `σ=ℓ+μ+.0001≤.9278` ✓. `σ−R=μ+.0001` is bounded below by a positive constant ✓.
* Pairs/B′ is `L^{−.2344−Δ}` ✓.
* Spacing `L^.00009` ✓.
* `B′≤2XL^.4697≤XL` ✓.

**Free at d.**
* `σ=ℓ−μ−.0076≥.451` ✓.
* Exceptional pairs charged by (5) with `Δ₁≤I′`: `B′L^{μ−.4924}`.
* The margin over `.2344+Δ` is `.0235+I−2Δ≥.00114` ✓. A sweep over all admissible `(I,Δ)` reproduces `.00114` as the minimum.
* The `I′>3` discard uses `2Δ₁≤I′+1` ✓ (see §4).
* The `O(BL^−7)` additive terms and the COVER `O(BL^−30)` exceptions are negligible against populations `≥L^−.5` after the
  `L^{Δ₁}≤L²` charge ✓.

**Final scale and ordering.**
* Final scale: `n≤16Y′L^{ℓ−.0074}`, so `M n L^−γ≤16Y′L^{−.00709}` for `M≤L^.0003`. Against `Y′L^−.007` this leaves `L^.00009` ✓.
* `H>d>c>z>b`: `d>Y′L^.0002>2Y′>c` and `z<2Y′L^−.007<Y′` (eventually); `z>XL^.228>2X>b`; `d<2XL^.4697<8XL^.47<H` ✓.
* `H/c>4L^.235` and `c/z>L^.007/2` ✓.

**Progression shifts used at once (the point you flagged).** Two class conditions occur in one chain:
* the launch class `b≡v (B₀)`, from the HUB affine shift `(v+Bz)²≡−4pg (m)`, valid since `gcd(B,m)=1` because P's primes
  are `>L²⁰>B` and q is huge;
* the final class `z≡v′ (M)`.

They are compatible and independent. The b-class is fixed at launch and costs only `B₀≤L^.0001` against a first-Fixed
margin of `L^.0008`.

The z-class comes from COVER's cover of `M⁻¹·roots`, and translation by `−M⁻¹v′` preserves "every interval of length
`nL^−γ`". So one successful multiplier serves every class and every `M≤L^.0003` at once: `M<S`, so every M is a unit mod n.

COVER's uniformity over `M≤L` costs at most a factor L in the `L^−30` exception, which is harmless (choose A one larger).
No step uses the b-class downstream. So it is **decorative**: true, but it is neither stated in the §5 conclusion nor used
(fix F3).

**HUB numerics cross-checked** (they are what §5 rests on):
* `δ=.0617321<.061733` and `Jℓ/w=.472949>.4729` ✓.
* Tangent table: (1,1) max `−1.2e−7≤0`; (2,1) max `−.0674427≤−.0674426`; (2,2) max `−2.7e−7≤0` ✓.
* `q₁I*=.061800` and `q₂I*+Sd₁c₂₁=.0617362`, both `>.061736` ✓. The `I≤I*` branch also clears it, since `α+κ−10⁻⁷−I*>0`.

The HUB margins are `~10⁻⁶`: valid asymptotically, but they are the most fragile numbers §5 inherits.

## 3. §4 (unchanged core) bookkeeping replay

Every line hand-checked:
* exception `.24996−D(.56754)=.138980>.13850`;
* pairs `XL^{.000479}≥YL^−.24954`;
* spacing `L^.00003`;
* `μ≥.00002` and `I≤.49912`;
* second Fixed `.24963+Δ` vs `.24956+Δ`;
* Free margin `.00022+I−2Δ`;
* final spacing `L^.00007` at `M≤L^.0001`;
* σ-ranges `.6434, ≤.9428, ≥.4430` ✓.

## 4. §3 side-claim challenged

`2Δ₁≤I+1` "from `H_a(t)≤tℓ` and REACH". I first suspected that `H_1≤tℓ` was too weak. In fact the needed inequality
`(D(t)+1)/2≥tℓ−1` holds with **equality at t=4** (minimum 0 over t≥1), so the crude bound works with zero slack and the
`o(1)` is absorbed by the next constant. The exact `H_1` leaves slack `≥.2098`, via `D(1+u)−2D(u)≤.5805<1`.

Not an error. A one-line note would avoid a reader's false alarm (optional, O2).

## 5. §6: the numerical iteration bound

**Rules.** The Fixed rise `δ_i≥μ_{i−1}+A_i` and the weight `W_i=β_{i−1}+A_i` follow from the §3 exponents
(`σ−R≥μ`, `δ=σ−ℓ⟨a⟩`). The Free rule `δ_F≥μ_m−.5` is the **sharp** per-profile version of §4's charge (§4 used the cruder
`Δ₁≤I′`), so the rule is more permissive than §§4–5. That is the correct direction for a no-go. The rule also lets the
first Fixed use the input profile (`μ₀`), whereas the actual §4 uses `β₀`; again permissive. ✓

**Adversary.** The reply `t=1+a` gives full-prefix `Δ≥I−A` (`D(1)=0`). Hence:
* `β₀≥max(A₀,I₀)≥f(u₀)` by Jensen;
* `β_i≥β_{i−1}+f(u_i)`;
* `μ_i≥β_{i−1}`.

The reply is admissible: `μ≥W−A≥0`, `t≥a`, `I≤3`. It is the typical "forced quota plus Poisson(1)" profile, which makes the
obstruction persuasive rather than artificial.

**The m=2 case.** It splits on `A₀`:
* `A₀>.09`, reply `t=1`: `Δ₀=I₀=0`, so `3A₀>.27`.
* `A₀≤.09`: `u₀>.60` (`D(.60)=.0935`), so `2β₀≥2D(1.6)=.3040`.

Then `μ₂≥β₁>.21>D(.5)=.1534`, so Free's `v=.5` cell is not excluded. With `D(u)+f(u)≥D(u)+D(1+u)≥.24514` (minimum at
`u=(√5−1)/2`) the total is `>.01` ✓.

**The m≥3 case.** `3f(u₀)−ℓu₀+(D+2f)(u₁)+(D+f)(u₂)−.5`. The float minima are `+.0019` (better than the claimed `−.05`),
`.3777` (`>.36`) and `.2451` (`>.24`) ✓.

**Checker.** `D(.619)+D(1.618)>.24` bounds `g(u)=D(u)+D(1+u)` on `[.618,.619]` by monotonicity, and the minimizer is exactly
`.6180…`. This is rigorous, but the script comment does not say why (F5).

**Independent game solver.** I ran a min–max with the prover choosing a after the reply and the adversary choosing
constant-in-block `t∈[a,3]`. Grid values:

| case | measured from | grid value | note's claim |
|---|---|---|---|
| m=1 | b | −.336 | — |
| m=2 | b | +.142 | >.01 |
| m=2 | H | −.274 | — |
| m=3 | b | +.907 | — |
| m=3 | H | +.492 | >.05 |

All are consistent with §6 and with §4 (m=2 nets a drop from H) ✓.

**Scope gap.** The rule class "m Fixed then one Free" is complete only because:
* Free cannot be followed (§4 "Limit": no (5) at z);
* ending on Fixed never drops (`δ_i≥0`).

Neither fact is stated in §6, and m=0,1 are not discussed. The rule **does** permit a new low below b at m=1 (grid −.336),
consistent with THREE/WIDE. Readers should see that boundary (F4).

## 6. Required fixes (by location)

* **F1 (§0 Label/Extension, §5 head).**
  * HUB is cited at `bdb26ccb5`, which is not in this branch's history, and the link is dead until integration. §5 depends
    on HUB §§1–4, i.e. its whole proof, not only "the first launch of HUB §1". HUB is labelled PROVED rel. GRH etc. with
    **Review: none**.
  * State this explicitly. Make integration of HUB a precondition for exporting §5, and require a HUB review before any
    upgrade.
* **F2 (§0).** Give §6 its own label: PROVED (elementary; a statement about the stated ledger only). Give it triage
  BARRIER-SCOPED. Proposed FRONTIER §6 line: "fixed-coefficient profile ledger after a §2-type launch: m=2 Fixed+Free cannot
  guarantee a new low below b; m≥3 cannot guarantee a net drop from H (RIVER §6)."
* **F3 (§5).** Either put `b≡v (mod B₀)` into the stated conclusion, noting it is compatible with the final class mod M,
  or drop B₀. At present it is a hypothesis with no downstream role.
* **F4 (§6).** Add one sentence: Free must be last and pure-Fixed endings never drop. Note that m=1 is not obstructed by
  this rule.
* **F5 (script).** Comment the monotonicity argument for `D(.619)+D(1.618)`. Optionally assert the §4/§5 linear margins
  (`.130892>.1301`, `.0003`, `.00114`, spacing exponents), since they are currently checked only by hand.
* **F6 (§0 format).** The "Extension" paragraph sits between Label and Scope, outside the AGENTS §0 template. Fold it into
  Result and Label.

Optional:
* **O1.** In §5, `Δ≤.25667` is unused.
* **O2.** At §3, note that `2Δ₁≤I+1` via `H≤tℓ` is tight at t=4.
* **O3.** In §0 Scope, note that §5's numerical margins (down to `.00114`, inheriting HUB's `~10⁻⁶`) are asymptotic only.

## 7. Labels, scope and falsifiers

* The CONDITIONAL label is appropriate. The scope ("only b is a new record low", no ES, ineffective) is accurate for §§4–5.
* F1–F4 screens: unchanged from the earlier version, and nothing in §§5–6 creates new predictions at 131, 241, 4545, 409,
  2521 or 3361.
* No claim of ES or of all large primes. No STATUS delta is warranted.

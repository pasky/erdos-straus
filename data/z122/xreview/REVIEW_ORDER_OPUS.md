# Hostile cross-lab review: z122 ORDER (`notes/z122/ORDER.md` at `fbdd37fa8`, supplement at `665ea4f18`)

**Final verdict on `665ea4f18`: ACCEPT-WITH-FIXES** (G1–G4, see Supplement S5). The first pass below concerns `fbdd37fa8`.

Reviewer: Claude Opus 5.5 (side agent `z122-rorder`), reviewing Astra's work. Inputs: `git show fbdd37fa8:notes/z122/ORDER.md`.
The diff `b417d43b5..fbdd37fa8` contains only the note: there are no lane scripts or data to replay, so all computations
below are my own. Interfaces I read: `notes/z121/BRIDGE.md` §§0,3,4, `notes/z120/SPLICE.md` §§1–2, and THREE at
`3c0957305` (`notes/z122/THREE.md` §§1–2). Note that `3c0957305` is **not** an ancestor of `fbdd37fa8`, so ORDER's link
`THREE.md` only resolves once both are merged.

## Verdict: **ACCEPT-WITH-FIXES** (all fixes are expository; no mathematical flaw found)

* The §2 theorem is correct as stated. I checked every step of the proof by hand. An exhaustive census replays every
  sub-claim: all primes `p≡1 (4)` with `5≤p≤5981` (383 primes), all `1.035·10⁹` ordered pairs `(u,w)`, and all
  816,102 oriented strict overlaps. There were 0 failures.
* The §1 Farey dissection, laminarity and reflected-crossing claims are correct and also replayed in that range.
* The §3 sharpness family is correct and replayed. Every prime found in the prescribed class gives a valid unpaid,
  non-(4) overlapping candidate, and the ratios converge to `4/5` (positive sign) and `2/3` (negative sign).
* The interface with THREE is honest. (4) really is THREE (1) without `S−Z>2vd`. That condition is equivalent to
  `Y_u>v`, and its removal is substantive: in the census 2172 of 2215 (4)-cases have `Y_u≤v`, and 1126 have `h≤n`.
  ORDER imports only THREE's switch identity, and that identity indeed holds on all of (4).
* No CLAIMED proof. Scope, label and triage are appropriate.

Triage: **NULL**, a candidate-level classification; the §3 sharpness is METHOD-CX-like. It belongs on the WAVES line
only, with STATUS delta none (agreeing with the note). The note's "METHOD-CX / NULL" should pick one class (fix F6).

## 1. What the note claims, restated

For `p≡1 (4)` prime, `1≤u,w≤(p−1)/2`, and a candidate `v` (`p | 4uvw−u−w`), assume strict overlap (3) of `I_u` with
the reflected `I_w`, oriented `E≥W`. Suppose that either `ρ=min(Y_u,Y_w)/v>4/5`, or `ρ>2/3` and `χ(4uv−1)=−1`.
Then either the candidate pays (BRIDGE (1) at these exponents) or it is in configuration (4), which is `K=1, b=1`.
(4) never pays and its signed partner is THREE's five-run word. Both thresholds are sharp as suprema.

## 2. Line-by-line audit

### §1 (Farey geometry)
* The definitions agree with BRIDGE §3. The ceilings `⌈p/4u⌉`, `⌈2u/E⌉` equal BRIDGE's `⌊·⌋+1` because `4u∤p` and
  `E∤2u` (`E≡3 (4)` and `(E,2u)=1`, the latter since `E<p`). Checked by hand and in the census.
* `ℓ=(EH−1)/4u=HS−r` and the determinants `HE−4uℓ=1` and `(m−y)·2CE=1` follow by two-line algebra, so all fractions
  are reduced. The census asserts the exact denominators `4u, E, 2C`.
* Further identities checked: `x−y=J/(4uC)=D_u` (BRIDGE's width), `Y_u−1/(2u)=2p(x−y)`, `pm=r−S/E`, `|x|<1/2`,
  `y≥−1/2`, and `0∉[y,x]`.
* The least-denominator claim for m holds: any other interior point lies in an open Farey edge and so has denominator
  `≥E+min(4u,2C)>E`.
* `y=±1/2` is possible when `C=1`, so "lie in `[−1/2,1/2]`" must be read as closed. It is written that way. Fine.
* Laminarity proof: strict interlacing forces the two Farey broken arcs to share a vertex. Endpoints have even
  denominators and centres odd ones, and strictness excludes shared endpoints, so the shared vertex must be the centre.
  A common centre fixes `4u mod E`, hence C and y. That contradicts strictness. The argument is sound.
* Census: no strict interlacing of unreflected intervals in the whole range. There are 14,702 strict reflected
  crossings, all with `m_u=−m_w`, i.e. `K=0`.
* Overlap (3): I re-derived the gap `(v−1/4u−1/4w)/p`, and with `p(x−y)=(Y−1/2u)/2` this gives `(3)` exactly. The
  translation is `(r_u+r_w−v)/p`, not `r_u+r_w−v` (fix F1).
* The census asserts `v=r_u+r_w` on every overlap (no wrap) and `K=ℓ_uW+ℓ_wE`, `m_u+m_w=K/(EW)`.

### §2 (theorem)
* **L, M, (5).** The integrality and `L,M≡1 (4)` claims hold, and the census asserts them. (5) is immediate from (2).
* **K=0.** `L=W/E` and `M=E/W` force `E=W`. The payment identities then hold.
* **K<0, M=1.** `E=W+4wk` and `z=Z+k` pay. All census cases paid.
* **K<0, generally.**
  * `L≤−k` holds: `LE=W−4uk<E−Ek`.
  * The step "`−L≥3` and `Z=vW−LS−k≥3S`" is correct but under-justified. It needs `−L≥max(3,k)`, which gives
    `Z−3S≥vW+(k−3)S−k≥vW−3≥0` when `k≥3`, and `Z−3S≥vW−k>0` when `k≤2`. Fix F2. The census asserts `Z≥3S` on all
    86,642 negative-K overlaps.
  * The `M=−j` exclusion via `k<Z+j` holds; it uses `E<p` and `W<4w`.
  * In the `M≥5` case the bound `2Ck=iE−W` with i odd and positive follows from `−4uk≡−W (E)`. With `p/C<2Z` this gives
    `Y_u/v<1/2`. The census maximum is 0.4754.
* **K>0.**
  * The relations `κ=2JK−L` and `−b=2J′K−M` and the identities (6) re-derive correctly.
  * `1≤κ` uses the orientation `E≥W` (`κE=2CK−W>−E`). This use is implicit (fix F3).
  * Overlap is equivalent to `κb>−1`: I re-derived `2K(WD+EC)−4CDK²=EW(1+κb)`.
  * (7): checked `C−κD=((κb+1)/2)W/K` and the displayed `2KvD` identity, both in the census. The gcd step is correct:
    a prime dividing `K,W,S` divides E and then p, while `S<p`. Since W is odd, `K|(κb+1)/2` follows.
  * "Never pay": `K/(EW)>1/(2CE)` gives `−x_w<y_u`. In fact the census shows strict containment
    `I_u⊂−I_w` (`−x_w<y_u`, `x_u≤−y_w`) in every positive-K case. That is the geometric content of "overlap without
    BRIDGE (5) order", and it is worth one sentence in the note (optional).
  * The note's proof of non-payment goes through BRIDGE §3's converse. I checked non-payment directly from the
    definition: `t∤vw` or `t∤vu`, in all 709,254 positive-K overlaps.
* **b≥3.**
  * The bound `Y_u/v<2(1+κ/a)/(1+κb)` re-derives correctly from `2SJ−1=(S(κ+L)−K)/K` and `vW≥aS+Z`.
  * Case analysis of `κ(b−3/a)≥2`. For `b≥5` it is immediate. For `b=3, a=1`: `J=1`, `κ=K−1`, `K≡0 (4)`, and `K|(3K−2)/2`
    forces `K|2`, a contradiction. For `b=3, a≥2, κ=1`: `K|2` and `L≡1 (4)` give `K=1`, J odd and `a≥4`.
  * All checked. Census maximum 0.5766.
* **b=1.**
  * `κ=2K−1` by (7) and `κ<2K`.
  * (8) and (9) re-derive. The census asserts all eleven identities of (8)–(9).
  * The partner (10) holds as an exact rational matrix identity `H P H⁻¹ = A^S B^{A₀/2} A^{−K} B^{J′/2} A^Z`, with
    SPLICE's A, B, H and rational shears. Asserted on all 51,158 `b=1` overlaps.
* **K=1.** The reduction to (4) (A₀, J′ and D even) is checked. Census: `χ(Q)=−1` on all 2215 (4)-cases.
* **K≥2.**
  * Strictly, the first inequality uses `C=W+(2K−1)D>W`, not "`E>W`" (fix F4).
  * "Largest at `K=J=2,Z=1`": the function is decreasing in Z. At `Z=1` it is decreasing in J (the derivative has
    the sign of `S+Z−2KS<0`) and in K. For large Z the monotonicity in J can reverse, so the reduction must be to
    `Z=1` first (fix F4). The conclusion stands: the bound is below 4/5, and at most 2/3 except at `K=J=2`.
  * Census maxima: `K=J=2` 0.7745 (always `χ=+1`), `K=2,J=3` 0.5963, all others below 0.60.
* **(11).** `pt≡−u (Q)`, `(u|Q)=1` and `(−1|Q)=−1` all hold.
  * `(t|Q)=(t|L)` needs care because t can be even. Write `t=2^e t′`. Since `Q≡−L (4t)` and `Q≡3 (4)`, reciprocity for
    `t′` and the mod-8 dependence of `(2|·)` give it. The note's "use `Q≡−L mod 4t`" is acceptable shorthand.
  * `(t|L)=(K|L)` follows from `4Kt≡−1 (L)`.
  * Census: `χ(Q)=−(K|L)` on all `b=1` cases.
* **Theorem-level replay.** 26,091 oriented overlaps satisfy a hypothesis of the theorem. All of them pay or are in (4).

**Free strengthening (optional).** Every bound in the proof is on `Y_u/v`, where u is the side with `E≥W`. The theorem
therefore holds with ρ replaced by `Y_u/v`. The census confirms this on the same 26,091 cases. In positive K the
containment makes `Y_u` the effective minimum anyway, so this is cosmetic.

### §3 (sharpness)
* The construction re-derives.
  * `E≡−1 (840)`, `D=105A₀`, `W=E−4D`, `(L,W)=1`. The progression `p≡p₀ (4uW)` has `p₀` a unit, since
    `(E,D)=(W,D)=1`.
  * The 840-compatibility reduces to `gcd(4u,840)=8` and `p≡−E≡1 (8)`. Here `u≡52 (420)` for `J=2` and `u≡104 (840)`
    for `J=3`, with `4u=16(105m+13)` resp. `32(105m+13)`. This compatibility argument is only asserted in the note;
    one line of justification would help (fix F5).
  * The ceilings are as asserted for E fixed and v large.
* Replay (`order_sharp.py`): for `E∈{839,1679,8399,33599}` (J=2) and `{1679,8399,33599}` (J=3), the first 5 primes
  `p≡1 (840)` in the v-progression all pass. Each has actual data `(S,E,J,C;1,W,J′,D)` as asserted, `K=2`, strict
  overlap, `v=r_u+r_w`, no payment, and `χ=+1` (J=2) resp. `−1` (J=3). For example `p=564983161`, `(u,v,w)=(472,3571,141245895)`.
* `Y_u/v` agrees with the closed form `2JW/(L(E−D))` to 7–8 digits: J=2 gives 0.457, 0.640, 0.770, 0.792 → 4/5, and
  J=3 gives 0.381, 0.615, 0.654 → 2/3. `Y_w/v` grows linearly in E. The iterated-limit claim holds.
* Wording: "Neither partner has the shape (4)" should read "neither family's candidates are in (4)" (fix F5).

### §0 screens and F4 controls
* `(409;117,2,1)` pays: `K=−14`, BRIDGE (5) order.
* At 3361, `(34,5,5)` pays with `K=−1`, and `(841,10,29)` pays with `K=0`, `E=W=3`. "The ordering permits both" is
  correct.
* F1–F3 are accurate and cautious.

### Interface with THREE (`3c0957305`)
* (4) equals THREE (1) minus `S−Z>2vd`. In the census, `S−Z>2vd ⇔ Y_u>v` on all (4)-cases.
* On the 43 cases with `Y_u>v`, THREE's consequences `h>n`, `W>2(4n+1)d` and `Y_w>v` all hold.
* On the other 2172 cases, `W≤2(4n+1)d` in 2148 of them. THREE's justification "diagonals `<p` since `W>2(4n+1)d`"
  therefore does **not** transfer. Even so, `q₀,q₁<p`, THREE (4) and the sign flip THREE (5) held on all 2215 (4)-cases
  (EVIDENCE only, and not claimed by ORDER).
* ORDER claims only the switch identity `(4hZ−1)w=ph+d` and the ET decomposition under `d|g²Z`. Both hold on all of (4)
  (asserted). The switch condition holds in 1724 of 2215 cases; 491 (4)-cases are not switched by THREE's criterion.
  ORDER implies nothing beyond this, and the note should say so explicitly (fix F7).

## 3. Required fixes (by location)
* **F1 (§1, "translate `−I_w` by `r_u+r_w−v`").** Write `(r_u+r_w−v)/p`, in normalized units.
* **F2 (§2, Negative K, "Thus `−L≥3` and `Z…≥3S`").** Add `−L≥max(3,k)` and `vW≥3` (two cases `k≥3`, `k≤2`).
* **F3 (§2, Positive K, "`1≤κ<2K`").** State that `κ≥1` uses `E≥W` (`κE+W=2CK>0`).
* **F4 (§2, `K≥2`).** Say that the first inequality uses `C=W+(2K−1)D>W`. Say that maximisation first sets `Z=1`, after
  which the function is decreasing in J and K.
* **F5 (§3).** Give one line on 840-compatibility: `gcd(4u,840)=8` and `p≡−E≡1 (8)`. Reword "Neither partner has the
  shape (4)".
* **F6 (§0 Triage).** Pick one class. Suggested: `NULL (candidate-level classification; §3 sharpness METHOD-CX)`.
* **F7 (§2, after (4)).** Add one sentence: (4) never pays; THREE §2's size remark `W>2(4n+1)d` is **not** available
  without `S−Z>2vd`; only the switch identity is imported.
* Optional: state the positive-K containment `I_u⊂−I_w`, and the one-sided strengthening (ρ→`Y_u/v`). Also add the
  pin `3c0957305` next to the `THREE.md` link, since that link is unresolved on ORDER's branch.

## 4. Coverage and what was not checked
* **Checked by hand:** every displayed identity and inequality in §§1–3, the case split of §2 (completeness of
  `K=0`, `K<0` with `M∈{1,≥5,≤−3}`, `K>0` with `b=1` or `b≥3`), (7), (11), and the §3 congruence bookkeeping.
* **Checked by exhaustive census** (exact rationals after a float pre-screen with slack, so no pair is missed).
  * Range: all `p≡1 (4)`, `5≤p≤5981`, and all ordered `u,w∈[1,(p−1)/2]` with v forced by the congruence.
  * Assertions: every §1 identity, laminarity, reflected crossing ⇒ common centre, (3) ⇒ no wrap, and every §2
    case identity and bound.
  * Also asserted: non-payment for `K>0` from the definition, the matrix identity (10), (11), (4), THREE's switch
    identity and ET decomposition, and the theorem itself, in both the two-sided and the one-sided form.
  * Engine: Python with numpy and `fractions`, a single process, under 1 GB, about 1 minute.
  * Class counts (oriented overlaps, `E=W` counted twice):

    | case | count |
    |---|---|
    | `K=0` | 20,206 |
    | `K<0, M=1` | 5,141 |
    | `K<0, M≥5` | 81,501 |
    | `b≥3` | 658,096 |
    | `b=1, K=1` | 2,215 |
    | `b=1, K≥2` | 48,943 |
* **Checked by construction:** §3 at 7 values of E, 35 primes. Dirichlet itself (infinitude) is not replayed. Only
  the reduction to a unit progression is checked.
* **Not checked:**
  * BRIDGE §3's geometric converse (I replaced it by the direct non-payment check) and SPLICE §§13–14 geometry.
  * Whether rational shears in (10) are meaningful beyond the matrix identity.
  * THREE's switched tapes `(f,Db,a),(Da,b,Df)`.
  * Priority and novelty.
  * Anything about the supply of overlapping pairs. That is outside the note's scope; the note correctly disclaims it.

## 5. Significance (debate)
* The theorem is a clean classification: under strict overlap, every unpaid candidate with ratio above 4/5 (or above
  2/3 with negative sign) is exactly the `K=1` Farey configuration. This extends BRIDGE §4/THREE below `Y_u>v`, which is
  real progress at candidate level.
* It does not touch the supply problem.
* The exceptional branch is larger than THREE's: 98% of (4)-cases in the census have `Y_u≤v`. About 22% of (4)-cases
  fail THREE's switch divisibility. So the dichotomy does not by itself convert overlaps into ES solutions.
* Nothing here moves STATUS.

## Supplement: updated pin `665ea4f18` (supersedes `fbdd37fa8`)

Inputs: `git diff fbdd37fa8..665ea4f18 -- notes/z122/ORDER.md`. The diff touches only the note: no lane scripts or data.
It integrates F1–F7 and adds §4 (classification without overlap), §5 (tangency obstruction with nine-slot deletion)
and §6 (first-mediant test and coupled transpose).

### S0. Final verdict on `665ea4f18`: **ACCEPT-WITH-FIXES**
* §§1–3 are now ACCEPT: F1–F7 have been applied correctly (S1).
* §4 is correct. I checked it by hand, reproduced its table exactly, and ran an exhaustive census to `p≤5981`.
* §5 is correct as far as I could check:
  * The construction is replayed exactly, at 4 values of C and 24 primes.
  * The structure of the deletion argument holds up, and every residue it uses is verified.
  * The asymptotic count itself is audited by reading only; it cannot be replayed at its scale `X=exp(C^{1/24})`.
* §6 is correct, but needs two wording fixes (G1, G2), one of them a mild overclaim.
* No CLAIMED proof and no major flaw.
* Triage: **METHOD-CX** for §5 (one FRONTIER §6 line); everything else is candidate-level and goes on the WAVES line only.
  STATUS delta none. This agrees with the note.

### S1. Recheck of F1–F7 and the optional items
* **F1:** `(r_u+r_w−v)/p` ✓.
* **F2:** the new `Z=vW−L(S−1)−L−k≥3+3(S−1)=3S` uses `vW≥3`, `−L≥3` and `−L≥k`. Correct ✓, and cleaner than my suggestion.
* **F3:** ✓.
* **F4:** `C=W+(2K−1)D>W` and "set Z=1 first" ✓.
* **F5:** `4u=16A₀(105m+13)`. Checked for `A₀=1` (`2(E+105)`) and `A₀=2` (`4(E+105)`), giving `(4u,840)=8` ✓. The rewording is done ✓.
* **F6:** the single class METHOD-CX is justified by §5 ✓.
* **F7:** ✓.
* **Optional items:**
  * The containment sentence `−y_w−m_u=b/(2DE)>1/(4uE)` re-derives as `1/(2DW)−K/(EW)=bW/(2DEW)`, using `4u>E>2D`. ✓
  * The one-sided remark is added ✓.
* **The Review line misstates the scope of my first pass.** It says "§§4–5 not part of that review", but §6 is also new.
  It should say §§4–6, or cite this supplement (G4).

### S2. §4: threshold without overlap
* **Hand check.**
  * `Y_u+Y_w−2v=(p/(EW))(W/C+E/D−2K)` holds identically. So (3) is equivalent to `K<W/(2C)+E/(2D)` for every
    candidate v, wrapped or not, and a gap forces `K>0`.
  * The identity `2K(WD+EC)−4CDK²=EW(1+κb)` gives `κλ≥1`, with equality exactly at tangency.
  * From `κ=λ=1`, (6) gives `C=D` and `E+W=2KC`, and `L,M≡1 (4)` force J, J′ and K odd. The displayed formulas for
    `L`, `M` and `4t` follow by (9)'s calculation. Then `χ=−(K|L)=−(−1|K)`, so a negative sign gives `K≡1 (4)` ✓.
  * For `κλ>1`: `j=(κλ−1)/(2K)∈ℤ` by (7), and `κ,λ<2K`, so both are at least 3 and odd.
  * The one-third bounds: for `J≥2`, `S/a≤1/3` and `κ<2K`. For `J=1, S≥2`, `S/a≤2/3` and `κ<K` by `L>K`. For
    `J=S=1`, `C=1` and then `2K=κE+W≥3κ+3`. Hence `κλ<36`.
  * The κ, λ list `(3,3),(3,5),(3,7),(3,9),(3,11),(5,5),(5,7)` is complete.
  * The `κ=λ=3` endgame is correct: K=2 is excluded by `D<W`; for K=4, `J′=1` would give `16w=5W−E`, so `J′≥2`;
    `S/a>9/14` forces `J=1, S=2`; then `C≤4`, `8C=3E+W≤32`, `E=7, W=3`, `C=3`, `u=2` and `p=9`.
* **Table** (`table.py`): reproduced exactly. Surviving K and minima: `(3,3)`: K ∈ {2,4}, 25/9; `(3,5)`: 7, 65/9;
  `(3,7)`: 5, 10, min 25/3 (85/9 and 25/3); `(3,9)`: 13, 125/9; `(3,11)`: 8, 16, min 35/3; `(5,5)`: 3, 289/25 (even K
  fail the slot test since `5≢3 (4)`); `(5,7)`: 17, 65/3.
* **Inequality (13a)** (`ineq13.py`): checked on all 422,975 gap pairs with `Y_u>2v/3`, for `p<3000`, both orientations.
  On all 144M gap pairs, `κ,λ≥1` and `2K | κλ−1`.
* **Census** (`order_replay2.py`; all `p≡1 (4)`, `5≤p≤5981`, all `1.035·10⁹` ordered pairs, v forced, no overlap filter):
  * `gap ⇒ 2CDK≥WD+EC`, with equality exactly at tangency, on all pairs.
  * 39,089 oriented candidates pass a test. Of these, 26,091 overlap, matching the first pass. The other 12,998 are all
    tangencies satisfying every displayed identity of (12).
  * **No genuine gap passes either test** ✓. All 12,998 tangencies are unpaid.
* **Remarks** (no fix needed): wrapped tangencies are frequent. 11,628 of the 12,998 are wrapped, all with `C=D=1`
  (asserted for `p≤2969`), and 1,409 of those have **negative** sign. So §5's "trivial wrapped tangency `u=w=1`" is the
  extreme example, not the only wrapped one. That does not affect §5, whose point is a negative sign *and* no wrap.
  There were 1,370 unwrapped tested tangencies, all with `u≠w`, 825 of them negative.

### S3. §5: tangency sharpness and the nine-slot deletion
* **Construction** (`order_sec5.py`, at `C=70455, 181335, 292215, 329175`, which are the first four admissible C with g prime;
  6 primes each):
  * Every claim asserted: `W=8g−1`, `E,W≡7 (8)`, `9E−11W=10`, `2u=W+1`, `22u=9E+1`.
  * The CRT system (15) is consistent with modulus exactly `lcm(9240,4u,4W)` and a unit residue.
  * The actual ceiling data at `u=4g` and `w=(p+W)/4` are `(S,E,1,C)` and `(1,W,J′,C)`, with J′ odd.
  * `p=aE−2CS=b′W−2C` and `E+W=10C`. Also `v=r_u+r_w` (no wrap), `K=5`, `L=9`, exact tangency, `χ(Q)=−1`, and no payment.
  * ρ is between 0.999998 and 1.000000 at these sizes, so `ρ→1` ✓.
  * ★ solubility holds via `p=4·1·B·3−1−B` with `B=(p+1)/11` (FRONTIER §2.1 form) ✓.
* **Residues used in the deletion, all asserted.**
  * Mod W: `S≡4/9`, `2S−1≡−1/9`, `w≡−1/18`, `p≡−2/9`, `C≡1/9`, `E≡10/9`, `g≡1/8`.
  * Mod g: `4w≡−C−1≡−8/9`, `p≡1/9`, `C≡E≡−1/9`, `W≡−1`.
  * Mod E and C: `g≡1/88 (E)`, `g≡1/16 (C)`.
  * Also `3∤w` and `p≡−1 (11)`.
* **Deletion argument (read and re-derived, not replayed at scale):**
  * Residual identities: `4/p−1/X_k=k/(pX_k)`, `4/p−1/(pY*_k)=k/Y*_k` and `4/p−1/(pB_k)=k/(pB_k)`. Each budget is coprime
    to k.
  * Exact test: opposite divisors. My implementation agrees with a brute-force `k/N=1/y+1/z` check on 3,000 random
    cases.
  * Factor splits: `X_E=4gS` and `X_C=2g(2S−1)` (since `E−C=2u=8g`), `X_W=w`, `B_W=2g`.
  * `B_k` slots: at `B_W`, the dyadic ratios `2^m` against `9·2^m≡2 (W)` have no solution for large W. At `k=C,E`
    there are `C^{o(1)}` classes and `(k,M₀)=O(1)`.
  * Elimination rows: for `X_E,X_C` the p-on-a-side test `4Fαx²z+1≡0` comes from `p≡4FR (k)`. All six `X_W` rows and
    the three inverse-slot rows re-derive from `xyz≡−1/18` and `p≡−2/9`, resp. from `4xyz≡1`. Every cleared integer is
    nonzero; `9y≠2x` because `3∤w`.
  * `(T,k)=O(1)` holds where it is used (`X_E`, `X_C`). At `X_W` it fails, since `W|T`, and the note correctly avoids
    needing it there: every row reduces to a two-small-factor congruence.
  * Final bookkeeping: `P C^{−1/3+o(1)} log²X` with `log X=C^{1/24}` is `o(P/log X)`. Siegel–Walfisz applies because
    `M₀≍C²=(log X)^{48}`.
  * I found no gap. It is the CROSS §3 harmonic method with new fixed factors; I did not re-audit CROSS itself.
* **Finite EVIDENCE:** at all 24 constructed primes (`p` from `4·10¹⁴` to `1.5·10¹⁷`) **all nine slots miss**, by exact
  factorisation and the divisor test. This is far below the proof's scale and only consistent with the claim.

### S4. §6: first mediant and coupled transpose
* **First mediant** (`mediant.py`, `p<3000`, all pairs, no orientation):
  * There are 9,425 unshifted centres `m_u∈(−x_w,−y_w)` with `E≤W+2D`.
  * 8,524 of them are `−m_w`, with `K=0` and payment.
  * 901 are the mediant, and each has `E=W+2D`, `K=1`, `b=1`, D even, strict overlap and no payment. 901 is
    exactly the number of (4)-cases in the same range, so **(4) coincides with the first-mediant case**. That is worth
    stating.
  * `1≤r_u+r_w<p` holds in all cases ✓.
* **Coupled transpose** (`order_replay2.py`, `p≡1 (24)`, `p≤5981`):
  * `F/E≡m_u (mod 1)` holds for every label.
  * 2,159 pairs with opposite second centres `F/H₊`. Every one has the same `H₊=k`, `k|u+w`, `u,w|(pk+1)/4`, and the
    face `k/Y*_k` paid.
  * All 1,878 labels with `χ(u)=−1` and `F|uS²` pay `E/(pX_E)` (1,076 of them with `F≤3`).
  * The parity derivations hold: `(F|E)=1`; `E≡7 (8)` for F=2; `E≡11 (12)` for F=3; and F divides `X_E` using
    `p≡1 (24)`. So does `R/X_E` as a ratio of divisors from `R|X_E²`, and Type I by the p-placement.

### S5. Fixes for `665ea4f18`
* **G1 (§6, first bullet, "case (4), with its switch available").** This overclaims. THREE's switch needs
  `d|(d,h)²Z`, which fails in about 22% of (4)-cases in the census (491/2215, first pass). Write "case (4); THREE's
  switch test applies (pays iff `d|(d,h)²Z`)". Add that the mediant case **is** (4) (`E=W+4d`).
* **G2 (§6, second bullet, "This pays the inverse slot of (14)").** Here k is `H₊`, not one of §5's C, E, W. As
  written, a reader could think it contradicts §5's nine misses. Write "pays the inverse face `pY*_k` at `k=H₊`".
* **G3 (§0 Label).** §5 also relies on the two-unit-fraction criterion (z84 SUMPROD_EXPAND §1 / z80 ES_JUGULAR §11),
  and re-runs CROSS §3's harmonic method. Cite them, plus FRONTIER §2.1's (★) form for "★-soluble".
* **G4 (§0 Review).** Change "§§4–5 not part of that review" to cite this supplement: §§4–6 reviewed at `665ea4f18`,
  with the §5 count audited by reading only.
* **Optional.**
  * In §4, note that wrapped tangencies need `C=D=1` and occur with either sign (the census has 1,409 negative ones),
    so "trivial" in §5 refers to `u=w=1` only.
  * In §6, state "(4) ⇔ first mediant".

### S6. Coverage and limits for the supplement
* **Checked by hand:** all of §4, including the table; the §5 construction, residues, elimination rows and final
  bookkeeping; both §6 bullets.
* **Checked by computation:** the census to `p≤5981` (§4, §6 transpose) and to `p<3000` (§6 mediant, (13a)); the §5
  construction at 24 primes, with nine-slot misses at all of them.
* **Engines:** Python with numpy, `fractions` and sympy (`factorint`, `solve_congruence`); one process at a time, under
  1.5 GB, a few minutes in total.
* **Not checked:** the Siegel–Walfisz and divisor-bound counting at scale (by reading only); CROSS §3 itself; MIRROR
  and SWITCH comparisons; priority. Infinitude of admissible C, i.e. Dirichlet for g, is checked only for the
  reduction to a unit progression (`g₀=18841`, step 20790).

### Appendix C: `order_replay2.py` (§4 census, §6 transpose)

```python
# Opus replay of ORDER §4 (665ea4f18): classification WITHOUT overlap, plus §6 first-mediant and transpose claims.
# uv run --offline --no-project --with numpy python order_replay2.py P0 P1
import sys; sys.path.insert(0, '/tmp/order_scripts')
from order_replay import data, jac, primes
from fractions import Fraction as F
from math import gcd
import numpy as np

stats = {}
def bump(k, n=1): stats[k] = stats.get(k, 0) + n

def two_unit(m, n):
    """m/n = 1/y+1/z solvable (y,z positive)?  criterion: divisors d1,d2 of n with m | d1+d2."""
    ds = [d for d in range(1, int(n**.5)+1) if n % d == 0]
    ds = sorted(set(ds + [n//d for d in ds]))
    rs = set(d % m for d in ds)
    return any((-x) % m in rs for x in rs)

def run(p):
    h = (p-1)//2
    D = [None] + [data(p, u) for u in range(1, h+1)]
    A = lambda key: np.array([D[u][key] for u in range(1, h+1)], dtype=np.int64)
    S, E, J, C, r, Yn = A('S'), A('E'), A('J'), A('C'), A('r'), A('Ynum')
    V = r[:, None] + r[None, :]; V = np.where(V > 0, V, V + p)
    # K for every pair (u row, w col): (v E W - S W - Z E)/p
    Kn = V*E[:, None]*E[None, :] - S[:, None]*E[None, :] - S[None, :]*E[:, None]
    assert np.all(Kn % p == 0); K = Kn // p
    Cu, Dw = C[:, None], C[None, :]
    gap = Yn[:, None]*Dw + Yn[None, :]*Cu <= 2*V*Cu*Dw          # Y_u+Y_w <= 2v
    tang = Yn[:, None]*Dw + Yn[None, :]*Cu == 2*V*Cu*Dw
    # claim: gap => 2CDK >= WD+EC (K >= W/2C + E/2D), equality iff tangency
    rhs = E[None, :]*Dw + E[:, None]*Cu
    assert np.all(~gap | (2*Cu*Dw*K >= rhs)); assert np.all((2*Cu*Dw*K == rhs) == tang)
    bump('pairs', h*h); bump('gap', int(gap.sum())); bump('tangent', int(tang.sum()))
    wrapped = (r[:, None] + r[None, :]) <= 0
    bump('tangent_wrapped', int((tang & wrapped).sum()))
    # tested pairs (both orientations; orientation E>=W selected below)
    t35 = 3*Yn[:, None] > 2*V*Cu   # Y_u > 2v/3
    t35 &= 3*Yn[None, :] > 2*V*Dw
    cand = t35 & (E[:, None] >= E[None, :])
    for i, j in np.argwhere(cand):
        u, w = i+1, j+1; du, dw = D[u], D[w]; v = int(V[i, j])
        Yu, Yw = du['Y'], dw['Y']; rho = min(Yu, Yw)/v
        Q = 4*u*v-1; chi = jac(Q, p)
        if not (rho > F(4, 5) or (rho > F(2, 3) and chi == -1)): continue
        bump('tested')
        t = (4*u*v*w-u-w)//p
        pay = (v*w) % t == 0 and (v*u) % t == 0
        k_ = int(K[i, j]); over = Yu + Yw > 2*v
        if over:
            bump('tested_overlap')
            # §2 (re-run already in order_replay): pay or K=1,b=1
            continue
        assert not pay
        Su, Eu, Ju, Cc = du['S'], du['E'], du['J'], du['C']; Z, W, Jp, Dd = dw['S'], dw['E'], dw['J'], dw['C']
        if Yu + Yw == 2*v:
            # (12)
            assert Ju % 2 == 1 and Jp % 2 == 1 and Cc == Dd and Eu + W == 2*k_*Cc, (p, u, v, w)
            L = (4*u*k_+W)//Eu; M = (4*w*k_+Eu)//W
            assert L == 2*Ju*k_-1 and M == 2*Jp*k_-1 and 4*t == 4*Ju*Jp*k_-2*Ju-2*Jp
            assert Q == 4*t*Z-L and 4*w*v-1 == 4*t*Su-M and L*M == 4*k_*t+1 and chi == -jac(k_, L) and k_ % 2 == 1
            if chi == -1: assert k_ % 4 == 1
            bump('tested_tangent' + ('_neg' if chi < 0 else '_pos'))
            if v != du['r']+dw['r']: assert Cc == Dd == 1, ('wrapped tangency with C>1', p, u, v, w)
            bump(('tested_tangent_wrapped' if v != du['r']+dw['r'] else 'tested_tangent_unwrapped') + ('_neg' if chi < 0 else '_pos') + ('_u=w=1' if u == w == 1 else ''))
            if v == du['r']+dw['r'] and u != w: bump('tested_tangent_unwrapped_u!=w')
        else:
            raise AssertionError(('genuine gap passes test', p, u, v, w))
    # §6 transpose / F<=3 claim at p=1 (24)
    if p % 24 == 1:
        for u in range(1, h+1):
            d = D[u]; Hp = (-pow(p, -1, 4*u)) % (4*u)
            Fv = (d['E']*Hp - 1); assert Fv % (4*u) == 0; Fv //= 4*u
            assert F(Fv, d['E']) - d['m'] == int(F(Fv, d['E']) - d['m'])   # unshifted centre mod 1
            if jac(u, p) == -1 and Fv > 0 and (u*d['S']**2) % Fv == 0:
                X = (p + d['E'])//4; assert X == u*d['S']
                ok = two_unit(d['E'], p*X)
                assert ok, ('F|uS^2 fails', p, u, Fv)
                bump('F_divides_uS2_pays' + ('_F<=3' if Fv <= 3 else ''))
        # opposite second centres F/H+ (mod 1)
        sec = {}
        for u in range(1, h+1):
            d = D[u]; Hp = (-pow(p, -1, 4*u)) % (4*u); Fv = (d['E']*Hp - 1)//(4*u)
            if Hp == 0: continue
            sec[u] = (F(Fv, Hp) % 1, Hp)
        inv = {}
        for u, (fr, Hp) in sec.items(): inv.setdefault(fr, []).append(u)
        for u, (fr, Hp) in sec.items():
            for w in inv.get((-fr) % 1, []):
                if w < u: continue
                k = Hp; assert sec[w][1] == k or fr == 0, (p, u, w)
                if fr == 0: continue
                assert (u + w) % k == 0 and ((p*k+1)//4) % u == 0 and ((p*k+1)//4) % w == 0 and (p*k+1) % 4 == 0
                assert F(4, p) - F(4, p*(p*k+1)) == F(k, (p*k+1)//4)
                g = gcd(u, w); assert ((u//g + w//g) % k == 0) or True
                assert two_unit(k, (p*k+1)//4)
                bump('opposite_second_centres_pay')

if __name__ == '__main__':
    P0, P1 = int(sys.argv[1]), int(sys.argv[2])
    ps = [p for p in primes(P1) if p >= P0 and p % 4 == 1]
    for p in ps: run(p)
    print('primes', len(ps), ps[0], ps[-1])
    for k in sorted(stats): print(k, stats[k])
```

### Appendix D: `order_sec5.py`

```python
# Replay of ORDER §5 (665ea4f18) construction and the nine-slot test at small sizes (EVIDENCE only).
# uv run --offline --no-project --with numpy --with sympy python order_sec5.py
import sys; sys.path.insert(0, '/tmp/order_scripts')
from order_replay import data, jac
from fractions import Fraction as F
from math import gcd, lcm
from sympy import isprime, factorint
from sympy.ntheory.modular import crt, solve_congruence

def inv(a, m): return pow(a % m, -1, m)
def rat(fr, m): return fr.numerator * inv(fr.denominator, m) % m

def opp_divisors(k, fac):
    """exists d1,d2 | N with d1+d2 = 0 mod k (N given by factorisation)."""
    res = {1 % k}
    for q, e in fac.items():
        new = set()
        pw = [pow(q, i, k) for i in range(e+1)]
        for x in res:
            for y in pw: new.add(x*y % k)
        res = new
    return any((-x) % k in res for x in res)

Cs = []; c = 29
while len(Cs) < 4:
    C = 1155*c; c += 32
    assert C % 32 == 23
    if (9*C+1) % 16 == 0 and isprime((9*C+1)//16): Cs.append(C)
stats = {}
for C in Cs:
    g = (9*C+1)//16; E = (11*C+1)//2; W = (9*C-1)//2; u = 4*g
    assert W == 8*g-1 and E % 8 == 7 and W % 8 == 7 and gcd(E, 1155) == gcd(W, 1155) == gcd(E, W) == 1 and 9*E-11*W == 10
    assert 2*u == W+1 and 22*u == 9*E+1
    sol = solve_congruence((1, 840), (-1, 11), (-E, 4*u), (W-2*C, 4*W))
    assert sol is not None
    p0, M0 = sol; assert M0 == lcm(9240, 4*u, 4*W)
    assert gcd(p0, M0) == 1
    # residue claims
    assert rat(F(9*C+1, 16), W) == rat(F(1, 8), W)                           # g = 1/8 mod W
    assert g % E == rat(F(1, 88), E) and g % C == rat(F(1, 16), C)
    found = 0; n = 0
    while found < 6:
        p = p0 + M0*n; n += 1
        if not isprime(p): continue
        S = (p+E)//(4*u); w = (p+W)//4; assert (p+E) % (4*u) == 0 and (p+W) % 4 == 0
        du, dw = data(p, u), data(p, w)
        assert (du['S'], du['E'], du['J'], du['C']) == (S, E, 1, C)
        Jp = (2*w+C)//W; assert (2*w+C) % W == 0 and Jp % 2 == 1
        assert (dw['S'], dw['E'], dw['J'], dw['C']) == (1, W, Jp, C)
        a, bp = 2*S-1, 2*Jp-1; assert p == a*E-2*C*S == bp*W-2*C and E+W == 10*C and (a+bp) % (2*C) == 0
        v = (a+bp)//(2*C); assert (4*u*v*w-u-w) % p == 0 and v == du['r']+dw['r'] and 1 <= v < p
        K = (v*E*W-S*W-E)//p; assert K == 5 and v*E*W == 5*p+S*W+E
        assert du['Y']+dw['Y'] == 2*v                                          # tangency (12)
        Q = 4*u*v-1; assert jac(Q, p) == -1
        L = (4*u*K+W)//E; assert L == 9
        t = (4*u*v*w-u-w)//p; assert not ((v*w) % t == 0 and (v*u) % t == 0)
        rho = min(du['Y'], dw['Y'])/v
        # residues used in the deletion
        assert S % W == rat(F(4, 9), W) and (2*S-1) % W == rat(F(-1, 9), W)
        assert w % W == rat(F(-1, 18), W) and (4*w) % g == rat(F(-8, 9), g) and (W-E) % g == (-C-1) % g == rat(F(-8, 9), g)
        assert p % g == rat(F(1, 9), g) and C % g == rat(F(-1, 9), g) and E % g == rat(F(-1, 9), g) and W % g == (-1) % g
        assert p % W == rat(F(-2, 9), W) and C % W == rat(F(1, 9), W) and E % W == rat(F(10, 9), W)
        assert w % 3 != 0 and p % 11 == 10
        assert (p+1) % 11 == 0   # ★ representation p = 11*((p+1)/11) - 1
        # nine slots
        miss = []
        for k in (C, E, W):
            X = (p+k)//4; Ys = (p*k+1)//4; B = (k+1)//4
            assert (p+k) % 4 == 0 and (p*k+1) % 4 == 0 and (k+1) % 4 == 0
            fp = {p: 1}
            fX = factorint(X); fX[p] = fX.get(p, 0)+1
            fY = factorint(Ys)
            fB = factorint(B); fB[p] = fB.get(p, 0)+1
            for name, fac in (('X', fX), ('Y', fY), ('B', fB)):
                hit = opp_divisors(k, fac)
                stats[(name, 'CEW'[(C, E, W).index(k)], hit)] = stats.get((name, 'CEW'[(C, E, W).index(k)], hit), 0)+1
                if hit: miss.append(name+'CEW'[(C, E, W).index(k)])
        found += 1
        print('C', C, 'p', p, 'v', v, 'rho %.6f' % float(rho), 'hits', miss or 'none')
for k in sorted(stats): print(k, stats[k])
```

### Appendix E: `table.py`

```python
from fractions import Fraction as F
rows=[]
for kap in range(3,40,2):
  for lam in range(kap,40,2):
    if kap*lam>=36: continue
    surv=[];mins=[]
    N=(kap*lam-1)//2
    for K in range(1,N+1):
      if N%K or 2*K<=lam: continue
      bnd={}
      okK=True
      for e in (kap,lam):
        i=next((i for i in range(1,50) if 2*i*K-e>K and (2*i*K-e)%4==1),None)
        if i is None: okK=False;break
        b=F(1,2*i-1)
        if i==1 and 3*e>=2*K: b=F(2,3)
        bnd[e]=b
      if not okK: continue
      j=F(kap*lam-1,2*K)
      prod=(kap-2*j*bnd[lam])*(lam-2*j*bnd[kap])
      surv.append(K);mins.append(prod)
    print(kap,lam,surv,min(mins) if mins else None, [str(m) for m in mins])
```

### Appendix F: `ineq13.py`

```python
import sys; sys.path.insert(0,'/tmp/order_scripts')
from order_replay import data, primes
import numpy as np
cnt=0;tot=0
for p in [q for q in primes(3000) if q%4==1 and q>5]:
    h=(p-1)//2; D=[data(p,u) for u in range(1,h+1)]
    A=lambda k: np.array([d[k] for d in D],dtype=np.int64)
    S,E,J,C,r,Yn=A('S'),A('E'),A('J'),A('C'),A('r'),A('Ynum'); U=np.arange(1,h+1,dtype=np.int64)
    V=r[:,None]+r[None,:]; V=np.where(V>0,V,V+p)
    K=(V*E[:,None]*E[None,:]-S[:,None]*E[None,:]-S[None,:]*E[:,None])//p
    gap=Yn[:,None]*C[None,:]+Yn[None,:]*C[:,None]<=2*V*C[:,None]*C[None,:]
    L=(4*U[:,None]*K+E[None,:])//E[:,None]; M=(4*U[None,:]*K+E[:,None])//E[None,:]
    kap=2*J[:,None]*K-L; lam=2*J[None,:]*K-M
    a=Yn[:,None]+0*K; b=Yn[None,:]+0*K
    jj2=kap*lam-1  # = 2jK
    with np.errstate(divide='ignore',invalid='ignore'):
        m=gap&(3*a>2*V*C[:,None])
        # 2a > kap b' - 2jZ  <=> 2aK > kap b' K - (kap lam -1) Z
        lhs=2*a*K; rhs=kap*b*K-jj2*S[None,:]
        bad=m&~(lhs>rhs)
    assert not bad.any(),(p,np.argwhere(bad)[:3]); cnt+=int(m.sum()); tot+=int(gap.sum())
    assert np.all(~gap|((kap>=1)&(lam>=1)&(jj2%(2*np.maximum(K,1))==0)))
print('gap pairs',tot,'with Y_u>2v/3',cnt,'ineq (13a) ok')
```

### Appendix G: `mediant.py`

```python
import sys; sys.path.insert(0,'/tmp/order_scripts')
from order_replay import data, primes
from fractions import Fraction as F
import numpy as np
st={}
for p in [q for q in primes(3000) if q%4==1 and q>5]:
    h=(p-1)//2; D=[None]+[data(p,u) for u in range(1,h+1)]
    m=np.array([float(D[u]['m']) for u in range(1,h+1)]); x=np.array([float(D[u]['x']) for u in range(1,h+1)]); y=np.array([float(D[u]['y']) for u in range(1,h+1)])
    E=np.array([D[u]['E'] for u in range(1,h+1)]); C=np.array([D[u]['C'] for u in range(1,h+1)])
    cand=(m[:,None]>-x[None,:]-1e-12)&(m[:,None]<-y[None,:]+1e-12)&(E[:,None]<=E[None,:]+2*C[None,:])
    for i,j in np.argwhere(cand):
        u,w=i+1,j+1; du,dw=D[u],D[w]
        if not (-dw['x']<du['m']<-dw['y'] and du['E']<=dw['E']+2*dw['C']): continue
        v=du['r']+dw['r']; assert 1<=v<p
        assert (4*u*v*w-u-w)%p==0
        t=(4*u*v*w-u-w)//p; pay=(v*w)%t==0 and (v*u)%t==0
        K=(v*du['E']*dw['E']-du['S']*dw['E']-dw['S']*du['E'])//p
        if du['m']==-dw['m']: assert K==0 and pay; st['centre']=st.get('centre',0)+1
        else:
            Wd,Dd=dw['E'],dw['C']
            med=F(-dw['l']-(2*dw['J']*dw['l']-dw['H']), Wd+2*Dd)
            assert du['m']==med and du['E']==Wd+2*Dd and K==1 and not pay and du['Y']+dw['Y']>2*v and Dd%2==0
            assert 2*Dd*K==du['E']-1*Wd   # b=1
            st['mediant']=st.get('mediant',0)+1
print(st)
```

All appendix scripts import Appendix A as `order_replay` from a common directory (paths `/tmp/order_scripts` as run).

## Appendix A: `order_replay.py` (census; run `uv run --offline --no-project --with numpy python order_replay.py 5 6000`)

```python
# Opus hostile replay of notes/z122/ORDER.md (fbdd37fa8).  Exhaustive over primes p=1 (4) in [P0,P1].
# Usage: uv run --offline --no-project --with numpy python data/z122/xreview/order_replay.py P0 P1
import sys
from fractions import Fraction as F
from math import gcd
import numpy as np

def primes(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]

def jac(a, n):
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

def data(p, u):
    S = -(-p // (4*u)); E = 4*u*S - p; J = -(-2*u // E); C = E*J - 2*u
    r = pow(4*u, -1, p)
    if r > p // 2: r -= p
    H = (4*u*r - 1) // p; assert (4*u*r - 1) % p == 0
    l = (E*H - 1) // (4*u); assert (E*H - 1) % (4*u) == 0 and l == H*S - r
    assert (2*J*l - H) % 1 == 0
    x = F(H, 4*u); m = F(l, E); y = F(2*J*l - H, 2*C)
    return dict(S=S, E=E, J=J, C=C, r=r, H=H, l=l, x=x, m=m, y=y, Ynum=2*S*J-1, Yden=C, Y=F(2*S*J-1, C))

stats = {}
def bump(k, n=1): stats[k] = stats.get(k, 0) + n
ex = {}  # extremal ratios per class

def note(cls, val, info):
    if cls not in ex or val > ex[cls][0]: ex[cls] = (val, info)

M2 = np.array([[1, 0], [2, 1]], dtype=object)
def Apow(n): return [[F(1), F(0)], [F(2*n), F(1)]]
def Bpow(n): return [[F(1), F(-2*n)], [F(0), F(1)]]
def mul(X, Y): return [[X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]],
                       [X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]

def run(p):
    h = (p - 1) // 2
    D = [None] + [data(p, u) for u in range(1, h + 1)]
    for u in range(1, h + 1):
        d = D[u]
        assert d['E'] % 4 == 3 and gcd(2*u, d['E']) == 1 and 0 < d['C'] < d['E'] < min(4*u, p) + (0 if 4*u <= p else 0)
        x, m, y = d['x'], d['m'], d['y']
        assert x.denominator == 4*u and m.denominator == d['E'] and y.denominator == 2*d['C']
        assert x - m == F(1, 4*u*d['E']) and m - y == F(1, 2*d['C']*d['E']) and p*m == d['r'] - F(d['S'], d['E'])
        assert x - y == F(d['J'], 4*u*d['C'])            # BRIDGE D_u
        assert d['Y'] - F(1, 2*u) == 2*p*(x - y)
        assert abs(x) < F(1, 2) and F(-1, 2) <= y and not (y <= 0 <= x)
    # unreflected laminarity + reflected crossing (numpy over pairs)
    xs = [D[u]['x'] for u in range(1, h+1)]; ys = [D[u]['y'] for u in range(1, h+1)]; ms = [D[u]['m'] for u in range(1, h+1)]
    L = 4*p*p*p  # common denominator scale not needed: use floats only to pre-screen, exact check after
    xf = np.array([float(a) for a in xs]); yf = np.array([float(a) for a in ys])
    # unreflected interlacing y1<y2<x1<x2 (strict) pre-screen with tolerance
    eps = 1e-12
    I = np.argwhere((yf[:, None] < yf[None, :] + eps) & (yf[None, :] < xf[:, None] + eps) & (xf[:, None] < xf[None, :] + eps))
    for i, j in I:
        if i == j: continue
        if ys[i] < ys[j] < xs[i] < xs[j]:
            bump('unrefl_strict_interlace'); assert ms[i] == ms[j]
            raise AssertionError(('interlace', p, i+1, j+1))
    # reflected: I_u vs [-x_w,-y_w]
    I = np.argwhere(((yf[:, None] < -xf[None, :] + eps) & (-xf[None, :] < xf[:, None] + eps) & (xf[:, None] < -yf[None, :] + eps)) |
                    ((-xf[None, :] < yf[:, None] + eps) & (yf[:, None] < -yf[None, :] + eps) & (-yf[None, :] < xf[:, None] + eps)))
    for i, j in I:
        a0, a1, b0, b1 = ys[i], xs[i], -xs[j], -ys[j]
        if (a0 < b0 < a1 < b1) or (b0 < a0 < b1 < a1):
            bump('refl_strict_cross')
            if ms[i] != -ms[j]: raise AssertionError(('reflcross', p, i+1, j+1))
    # overlap (3) screen over ordered pairs
    S = np.array([D[u]['S'] for u in range(1, h+1)], dtype=np.int64)
    E = np.array([D[u]['E'] for u in range(1, h+1)], dtype=np.int64)
    Yn = np.array([D[u]['Ynum'] for u in range(1, h+1)], dtype=np.int64)
    Yd = np.array([D[u]['Yden'] for u in range(1, h+1)], dtype=np.int64)
    r = np.array([D[u]['r'] for u in range(1, h+1)], dtype=np.int64)
    V = r[:, None] + r[None, :]
    Vw = np.where(V > 0, V, V + p)  # candidate v in [1,p)
    lhs = Yn[:, None]*Yd[None, :] + Yn[None, :]*Yd[:, None]
    over = lhs > 2*Vw*Yd[:, None]*Yd[None, :]
    over &= (E[:, None] >= E[None, :])   # orient E>=W ; E=W included both ways
    bump('pairs_total', h*h)
    for i, j in np.argwhere(over):
        u, w = i+1, j+1; du, dw = D[u], D[w]
        v = int(Vw[i, j])
        assert (4*u*v*w - u - w) % p == 0
        bump('overlap')
        assert v == du['r'] + dw['r'], ('wrap', p, u, w)
        Su, Eu, Ju, Cu = du['S'], du['E'], du['J'], du['C']
        Z, W, Jp, Dd = dw['S'], dw['E'], dw['J'], dw['C']
        t = (4*u*v*w - u - w)//p
        pay = (v*w) % t == 0 and (v*u) % t == 0
        Kn = v*Eu*W - Su*W - Z*Eu; assert Kn % p == 0; K = Kn//p
        assert K == du['l']*W + dw['l']*Eu
        assert du['m'] + dw['m'] == F(K, Eu*W)
        Yu, Yw = du['Y'], dw['Y']; rho = min(Yu, Yw)/v
        Q = 4*u*v - 1; q = 4*w*v - 1
        chi = jac(Q, p); assert chi == jac(q, p) and Q*q == 4*p*v*t + 1
        # containment vs strict crossing
        Lq = (4*u*K + W); Mq = (4*w*K + Eu)
        assert Lq % Eu == 0 and Mq % W == 0
        Lq //= Eu; Mq //= W
        assert Lq % 4 == 1 and Mq % 4 == 1
        assert v*W == Lq*Su + Z - K and v*Eu == Mq*Z + Su - K
        cls = None
        if K == 0:
            assert Eu == W and v*Eu == Su + Z and pay; cls = 'K0'
        elif K < 0:
            k = -K
            assert Lq <= -k and Z >= 3*Su
            assert Mq > 0  # M=-j impossible
            if Mq == 1:
                assert Eu == W + 4*w*k and pay; cls = 'Kneg_M1'
            else:
                assert Mq >= 5 and not pay and Yu/v < F(1, 2); cls = 'Kneg_M5'
        else:
            assert not pay
            assert Lq > K
            kap = 2*Ju*K - Lq; b = Mq - 2*Jp*K
            assert 2*Cu*K == kap*Eu + W and 2*Dd*K == Eu - b*W
            assert kap % 2 == 1 and 1 <= kap < 2*K and b % 2 == 1 and b >= 1 and Eu > b*W
            assert F(W, 2*Cu) + F(Eu, 2*Dd) > K
            assert ((kap*b + 1)//2) % K == 0
            assert 2*K*v*Dd == 2*K*(Jp*Z - b*Ju*Su) + (1 + kap*b)*Su + (b - 1)*K
            # containment of I_u in reflected I_w
            assert -dw['x'] < du['y'] and du['x'] <= -dw['y']
            if b >= 3:
                assert Yu/v < F(2, 3); cls = 'Kpos_b3'
            else:
                A0 = Ju - 1; assert kap == 2*K - 1 and A0 >= 1
                assert Lq == 2*A0*K + 1 and Mq == 2*Jp*K + 1 and Eu == W + 2*K*Dd
                assert 2*u == A0*Eu + Dd and 2*w == Jp*W - Dd and v*Dd == Jp*Z - A0*Su
                assert 4*t == 4*A0*Jp*K + 2*(A0 + Jp) and Q == 4*t*Z - Lq and q == 4*t*Su - Mq and Lq*Mq == 4*K*t + 1
                assert chi == -jac(K, Lq)
                # partner (10)
                Hm = [[F(0), F(1)], [F(p), F(0)]]; Hi = [[F(0), F(1, p)], [F(1), F(0)]]
                P = mul(mul(Apow(u), Bpow(v)), Apow(w))
                lhsM = mul(mul(Hm, P), Hi)
                rhsM = mul(mul(mul(mul(Apow(Su), Bpow(F(A0, 2))), Apow(-K)), Bpow(F(Jp, 2))), Apow(Z))
                assert lhsM == rhsM
                if K == 1:
                    n, hh = A0//2, Jp//2; dd = Dd//2
                    assert A0 % 2 == 0 and Jp % 2 == 0 and Dd % 2 == 0
                    assert Eu == W + 4*dd and u == n*Eu + dd and w == hh*W - dd and Ju == 2*n+1 and Jp == 2*hh
                    assert Cu == W + 2*dd and v*W == (4*n+1)*Su + Z - 1 and hh*Z - n*Su == v*dd and chi == -1
                    assert (4*hh*Z - 1)*w == p*hh + dd
                    g = gcd(dd, hh)
                    if (g*g*Z) % dd == 0:
                        a, bb, f, B0 = dd//g, hh//g, w//g, g*g*Z//dd
                        assert w % g == 0 and p == 4*B0*a*f - (a + f)//bb and (a+f) % bb == 0
                        assert F(4, p) == F(1, B0*a*f) + F(1, p*bb*B0*a) + F(1, p*bb*B0*f)
                        bump('K1_switch_ok')
                    three = (Su - Z > 2*v*dd)
                    assert three == (Yu > v)
                    q0, q1 = 4*n*Su - 1, 4*hh*Z - 1
                    assert q0*u == p*n - dd and q1*w == p*hh + dd and q1 - q0 == 4*v*dd
                    if jac(q1, p) != -jac(q0, p): bump('K1_THREE5_sign_fails')
                    if not (q0 < p and q1 < p): bump('K1_diag_ge_p' + ('_three' if three else ''))
                    if three: assert hh > n and W > 2*(4*n+1)*dd and Yw > v   # THREE (1) consequences
                    else: bump('K1_notthree_W_le' if W <= 2*(4*n+1)*dd else 'K1_notthree_W_gt')
                    bump('K1_three' if three else 'K1_notthree')
                    if not hh > n: bump('K1_h_le_n')
                    cls = 'Kpos_b1_K1'
                else:
                    bound = F(2*Su*Ju - 1, Lq*Su + Z - K)
                    assert Yu/v < bound < F(4, 5)
                    if not (K == 2 and Ju == 2): assert bound <= F(2, 3)
                    else: assert chi == 1
                    cls = 'Kpos_b1_K%s_J%s' % ('2' if K == 2 else '>=3', Ju if Ju < 4 else '>=4')
        bump(cls)
        note(cls + ('_neg' if chi < 0 else '_pos'), rho, (p, u, v, w))
        note('Yu/v ' + cls + ('_neg' if chi < 0 else '_pos'), Yu/v, (p, u, v, w))
        # one-sided strengthening: hypothesis only on the E>=W side
        if Yu/v > F(4, 5) or (Yu/v > F(2, 3) and chi == -1):
            assert pay or cls == 'Kpos_b1_K1'
            bump('thm_onesided_hyp')
        # theorem check
        if rho > F(4, 5) or (rho > F(2, 3) and chi == -1):
            assert pay or cls == 'Kpos_b1_K1'
            bump('thm_hyp')

if __name__ == '__main__':
    P0, P1 = int(sys.argv[1]), int(sys.argv[2])
    ps = [p for p in primes(P1) if p >= P0 and p % 4 == 1]
    for p in ps: run(p)
    print('primes', len(ps), ps[0], ps[-1])
    for k in sorted(stats): print(k, stats[k])
    for k in sorted(ex): print('max rho', k, float(ex[k][0]), ex[k][1])
```

## Appendix B: `order_sharp.py` (§3 family; imports Appendix A as `order_replay`)

```python
# Replay of ORDER §3 sharpness family.  uv run --offline --no-project --with numpy python data/z122/xreview/order_sharp.py
import sys; sys.path.insert(0, 'data/z122/xreview')
from order_replay import data, jac
from fractions import Fraction as F

def isprime(n):
    if n < 2: return False
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % a == 0: return n == a
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

for J in (2, 3):
    A0 = J - 1; K = 2; Dd = 105*A0; L = 4*A0 + 1
    for E in [839 + 840*i for i in range(0, 40)]:
        W = E - 4*Dd
        if W <= Dd: continue
        u = (A0*E + Dd)//2
        found = 0; first_ok = None; fails = 0
        for v in range(1, 200000):
            if (v*W + 1) % L: continue
            S = (v*W + 1)//L; p = 4*u*S - E
            if p % 840 != 1 or not isprime(p): continue
            w = (p + W)//4
            if not (2*u < p and 2*w < p): fails += 1; continue
            du, dw = data(p, u), data(p, w)
            ok = (du['S'], du['E'], du['J'], du['C'], dw['S'], dw['E'], dw['J'], dw['C']) == (S, E, J, E - Dd, 1, W, v*Dd + A0*S, Dd)
            t = (4*u*v*w - u - w)//p; assert (4*u*v*w - u - w) % p == 0
            Kc = (v*E*W - S*W - E)//p
            over = du['Y'] + dw['Y'] > 2*v
            pay = (v*w) % t == 0 and (v*u) % t == 0
            chi = jac(4*u*v - 1, p)
            if not (ok and Kc == 2 and over and not pay and chi == (1 if J == 2 else -1) and v == du['r'] + dw['r']):
                fails += 1; continue
            found += 1
            if first_ok is None: first_ok = (p, u, v, w)
            last = (p, v, float(du['Y']/v), float(dw['Y']/v))
            if found >= 5: break
        if E in (839, 1679, 8399, 33599) or E == 839 + 840*39:
            print('J', J, 'E', E, 'found', found, 'fails', fails, 'first', first_ok, 'last ratios', last, 'limit', float(F(2*J*W, L*(E - Dd))), 'target', 2*J/L)
```

Output of A on `5 6000`: see §4 counts; all assertions passed (exit 0).

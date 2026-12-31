# Hostile review D of PORCH (z136) at `b6cbf635e` — Opus, cross-lab

Target: `notes/z136/PORCH.md` at `b6cbf635e`. Scope: new §6, §0, and all other edits since `30034b5b3`
(`git diff 30034b5b3..b6cbf635e`, a single commit that touches only the note). §4 is in a separate review. I used its
displayed identities and its inequality `R≤4p²/T+4p³/(Ta)` as inputs. I re-derived the identities by hand and tested
the inequality numerically, but did not audit §4's own height proof line by line. The lane commit adds no scripts or
data.

**Verdict: ACCEPT-WITH-FIXES.** §6 is correct as stated. I found no mathematical error after a line-by-line hand check of
every estimate, sign and integrality claim, and exhaustive small-p replays agree. All the fixes below are form and clarity
fixes. None changes a label or a claim. I agree with the triage BARRIER-SCOPED and with STATUS delta: none.
There is no CLAIMED proof and no major flaw.

## 1. §6 audit, line by line

Notation from §4: `T=N²/[B(r/s)B(rs/M)]`, minus ratio `(uR−V)/V`, plus ratio `(wR+Z)/Z`, `a=uw`, `L=16TVZ`,
`F=(1+LVZ)/R`, `D=La−p²`, `K=(2pF+F²−D)/L`.

* **Inputs from §4, re-derived by hand.**
  * *The T claim.* `|i−j|+|i+j−m| = max(|2i−m|,|2j−m|) ≤ 2max(|i|,|j|)+|m| ≤ 2n−|m|`, and the parity is `≡m`. So `T/B(M)`
    is an integer square. ✓
  * *Identity (2).* `16N²=(pR+1)²` gives (2). Then `La<2(p+1/R)²≤3p²`. ✓
  * *`F∈ℕ`.* Reduce (2) mod R to get `1≡−LVZ`. ✓
  * *Identity (3).* Expanding gives `DR=2p+F+L(wV−uZ)`. Multiplying by F and using `RF=1+LVZ` gives
    `L·(DVZ−F(wV−uZ))=2pF+F²−D`. ✓
* **`Ta≪Y`.** The note's one-line justification is terse but valid. From §4, `1≤4Y/(pT)+4Y/(Ta)`. Since `Y/p→0`, this
  first gives `a≤4Y(1+o(1))`, and then `Ta≤4Ya/p+4Y≪Y`. `p→∞` holds because R is bounded at fixed p by §4.
  `Y≫1` also holds, since `R≤4p²+4p³`. This lower bound is used implicitly later.
* **(5).** We have `(pR+1)²≥8TaVZR²`. Also `uR−V∈(uR/2,uR]`, and `wR+Z=wR(1+o(1))` since `Z≤VZ≪p²=o(R)`. Hence `La≍p²`,
  `VZ≍p²/(Ta)` and `F≍LVZ/R≍pY/(Ta²)`. ✓
* **Short gap (6).**
  * `uR≡V mod (uR−V)` gives `u(pR+1)≡pV+u`. Since `uR−V | (pR+1)²`, it divides `(pV+u)²`. ✓
  * `wR≡−Z mod (wR+Z)` gives `w(pR+1)≡−(pZ−w)`. ✓
  * `pZ−w≠0` since `w≤a≪Y<p`. ✓
  * `uR/2<(pV+u)²` gives `V≫√(pu/Y)`. The `u/p` correction is negligible since `u≪Y`. Similarly `Z≫√(pw/Y)`. ✓
  * `|D|≤(2p+F)/R+(LVZ/R)(w/Z+u/V)` and `LVZ/R<F`. With `u,w≤a` this gives `≪√pY^{3/2}/(Ta^{3/2})=o(p^{3/4})`. ✓
  * D is odd because `16|L`, so `D≠0`. Since `0<|D|<2p−1`, `La=p²+D` is not a square. ✓
* **The extra divisor E.**
  * `K≡DVZ` and `LK≡−D (mod F)`. Hence `16TK²≡D·16TVZK≡−D²`, so `E∈ℕ`, and `E≥1` because `D≠0`. ✓
  * `K/F=(2p+F−D/F)/L≪(a+Y/(Ta))/p≪Y/p`. ✓
  * `K≪Y/(Ta)(1+X)` with `X=Y/(Ta²)`. Then `TK²/F≪Y(1+X)²/p≪Y/p+Y³/(pT²a⁴)`, which is `≪ρ` using `a≪Y`. ✓
  * Hence `D²≥F(1−o(1))` and `FE/D²=1+O(ρ)`. ✓
  * `ρ=Y³/(pa²)=o(p^{−1/2})`. ✓
* **The sign swap.** With `D=−D₀`, swapping `u↔w` and `V↔Z` turns `K=DVZ−F(wV−uZ)` into
  `σK=D₀VZ−F(wV−uZ)`. ✓ Everything used afterwards is symmetric under the swap: `a`, `VZ`, both lower bounds and
  `u,w≤a`. ✓
* **A.** From the K equation, `wF−D₀Z=(uFZ−σK)/V`. ✓ It is positive because `|K|<F≤FuZ` eventually. ✓
  `A/(wF)≈uZ/(wV)=uZ²/(wVZ)<aF²/(D₀²VZ)≪aF/(VZ)≍Y/p`. ✓
* **(7).** `y/B=AEVZ/(uw²F²)`. Substituting `A=uFZ(1−κ)/V` and `Z=wF(1−α)/D₀` gives exactly
  `(1−α)²(FE/D²)(1−κ)`. ✓ Here `α,κ≪Y/p≪ρ`. ✓
* **Integer gap.**
  * `aK−B=a(2pF−D)/L≪Y/T`. ✓
  * `g(B)=a²[(2pF−D)²−4F²(p²+D)]/L²=a²(D²−4pFD−4F²D)/L²`. ✓
  * Using `|D|≤p` and `L≍p²/a`: `(16Tw)²|g(B)|≪T²a⁶F(p+F)/p³=(Ta⁴Y+a²Y²)/p≪Y⁵/p`. ✓
  * `B≍Y²/(T²a²)`.
  * Exactly, `g(y)−g(B)=(y−B)(y+B−2aK−4a²)`, so `(16Tw)²|g(y)−g(B)|≪T²a²·Bρ(Bρ+Y/T+a²)≪Y²ρ(Y+a²)≪Y⁶/p`. ✓ This term is
    the bottleneck that fixes `17/6`: with `a=1` it needs `Y⁶=o(p)`.
  * `(16Tw)²g(y)=(16TwaK−AE)²−64a²Tw·AE` is an integer, and it is `o(1)`. So it vanishes eventually. ✓
* **The ending.**
  * `g=0` gives `(y−aK−2a²)²=4a³(a+K)`, so `a(a+K)` is a rational square. ✓
  * `L(a+K)=La+LK=(p+F)²>0`. ✓
  * `La=(p+F)²·a(a+K)/(a+K)²` is then a square, which contradicts (6). ✓
* **The constant.** The implied constant is absolute and in principle effective, because every step has an explicit
  constant. It is not computed.

**Stress points I tried that do not break it.**
* Y could be bounded below by a constant less than 1. In fact `Y≥1/8` roughly, and all the uses of `Y≫1` are fine.
* The swap could have invalidated the earlier bound on `pZ−w`. It does not, because that bound is used before the swap.
* F could exceed p (`a=T=1`). The K/F bound still holds through the `Y/(Ta)` term.
* A could be non-positive. This is excluded eventually.
* The `(16Tw)²` denominator could fail to clear y. It clears y, since `16Tw·y=AE`.

## 2. Independent replay (exact arithmetic, one process, under 1 GB, each run under 30 s, scratch in `mktemp -d`)

For each `p` and each `R≡3 (4)` up to the bound below, I put `N=(pR+1)/4` and enumerated **all**:
* reserves `M=c/d`, with c and d coprime and `cd|N`;
* roots `x/y`, with x and y coprime and `xy|N/(cd)`, satisfying `x²d≡−cy² (R)`.

For every pair of distinct roots sharing M with a global sign, I separated the dual pairs (`rs=M`) from the nondual
ones. On every nondual pair I asserted:
* `T∈ℤ` and `T/B(M)` is a square;
* the forms of the minus and plus ratios;
* (2) and `La≤3p²`;
* `F∈ℤ`, the identity for `DR`, `K∈ℤ` and both expressions for K;
* `F | D²+16TK²` (the claim `E∈ℕ`);
* §4's inequality `R≤4p²/T+4p³/(Ta)`.

Coverage:

| p | R range | nondual pairs | dual pairs | max nondual R |
|---|---|---|---|---|
| 5 | `R≤20000` (beyond §4's range) | 4 | 10 | 3 |
| 13 | `R≤30000` (beyond §4's range) | 20 | 38 | 11 |
| 17 | `R≤4p²+4p³` | 14 | 8 | 247 |
| 29 | `R≤4p²+4p³` | 32 | 62 | 91 |
| 37 | `R≤4p²+4p³` | 86 | 72 | 35 |

All assertions passed. The maximum of `R/p^{17/6}` was 0.081, at p=17. No nondual pair has `R>p²`. This is EVIDENCE that
`17/6` is far from sharp. That is not an error, since the note claims no sharpness. It might deserve a one-line remark
as an observation.

*Not checked:*
* the asymptotic regime itself, which is unreachable at these p;
* §4's proof text;
* §§1–3 and §5 beyond the diffed lines;
* HSUPPLY, LADDER and TOLL beyond one spot check (below);
* priority.

## 3. Other edits since `30034b5b3`

* **Comparison, "integral root 4 at 2521".** This matches LADDER §6 at `b6cbf635e` (`p=2521, R=71, r=4, M=339`). ✓
* **§0 sentence on LADDER §6.** It says LADDER §6 "already fixes the reserve from one seed in one field". This is an
  accurate characterisation of LADDER §6 (same `p, M, S, d`). ✓
* **§3, "no integral triple".** This follows because integral triples are p-local. ✓
* **§3, "the p-local-start hypothesis fails here".** This is correct. At the §3 seed the denominator variable for the
  entry `p²CT²` is `J/(pT)`, which is not in `ℤ[1/p]`, because `(T,J)=1` and `T>1`. ✓
* **§3 F1.** If p is a square, then `p^{i₀}≡−1 mod a` is impossible. The reason is that `a≡3 (4)` has a prime
  `≡3 (4)` at which −1 is a nonsquare. ✓
* **§3 F2.** The sentence is vague but harmless.
* **§0 Label and Triage edits.** These are consistent with the content. "§§4,6 elementary" is correct.

## 4. Required fixes, by location

1. **§6, notation clashes.** These are confusing in a note where the same symbols already have fixed meanings:
   * `B=aF²/L` collides with the budget function `B(·)` and with the coefficient B of (1);
   * `A=wF−D₀Z` collides with the coefficient A of (1);
   * `Y=p³/R` collides with the slot name "Y" used throughout, including in §6's own title context;
   * `T` reuses §3/§5's `T=b^e`. This already happens in §4.

   Rename at least B, A and Y in §6, for example to `β`, `𝒜` and `η`.
2. **§6, the line "Indeed `T≤4Y/p+4Y/a` and `T≥1`".** Spell out the two steps: first `a≪Y`, then `Ta≪Y`. Also say
   that `Y≫1`, which follows from §4.
3. **§6, the sentence "(2) also gives the reverse order".** State `La≍p²` explicitly, together with the reason
   `uR−V∈(uR/2,uR]` and `wR+Z=wR(1+o(1))`.
4. **§6, at "By (7)".** Display the exact identity `g(y)−g(B)=(y−B)(y+B−2aK−4a²)`, which is the step behind the second
   bound. Note that the `Y⁶/p` term is the bottleneck that forces `17/6`.
5. **§6 theorem statement.** Say "for nondual pairs (`rs≠M`) sharing the reserve M". Also say that the implied constant
   is absolute and effective but not computed. Make the same change to §0's "Further result (§§4–6)", which omits "same
   M".
6. **§0 or §6, scope.** Add one clause saying that actual payments on Y already satisfy `R≤p²+1` (§2). §§4–6 therefore
   bound the overlap relaxation (two individually funded roots), not payments. The note implies this but never states
   it next to the new bound.
7. **§0 Review.** Add this review: §6 hand-checked in full, and the identities of (2)–(3) plus §4's inequality and E's
   integrality replayed exhaustively at p∈{5,13,17,29,37}. §4's proof text and §5 were not in this audit. Also,
   `data/z136/xreview/REVIEW_PORCH_OPUS.md` and `REVIEW_PORCH_OPUSB.md` are not in the tree at `b6cbf635e`. Check that
   both links resolve after the export merge.
8. **Optional.** Add a one-line EVIDENCE remark that no nondual pair with `R>p²` exists for `p≤37` (exhaustive in
   §4's range).

## 5. Triage

The triage BARRIER-SCOPED for §§4–6 is correct. It is an improved height bound for one relaxation (overlap-allowed
two-root supply on Y), not a listed STATUS quantity. STATUS delta: none. A FRONTIER §6 one-liner could be merged with
LADDER §6's second-root ceiling, since they share the same root cause.

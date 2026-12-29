# REVIEW_SKEW_OPUS — hostile cross-lab review of z126 SKEW §§1–3

Reviewer: Claude Opus (Pi side agent z126-rskew). Author lane: Astra. Object: `notes/z126/SKEW.md` and
`scripts/z126_skew.py` at `2c500940c` (diff `c284767f2..2c500940c`, note + script only).
Brief: §§1–3 (free basis, the free quotient Θ/N with its rank bound, the skew exhaustion theorem (3)) line by line.
The complement (§§4–8) is reviewed separately. I touched it only where noted in §5 below.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §§1–3. The fixes are about precision of definitions and
statements, and two terse steps. No CLAIMED proof of ES, and no major flaw.

**Triage:** I agree with BARRIER-SCOPED / METHOD-CX for §2. §3 is a supply lemma for ambient periods; it is not a
barrier. STATUS delta: none (agree).

## 1. What was checked, and how

| Item | Method | Outcome |
|---|---|---|
| §1 Schreier graph: A adds 1 on u=c/(2d), B subtracts 1 on b=1/(4u), the fixed points, base 0 | hand | ✓ |
| `ΔQ=(B^(−h)A)Δ′`, `C_1=1`, `C_u∈Θ`, `(C_u)₂₂≡u` so `χ(C_u)=χ(u)` | hand, plus exact assert for all u at 6 primes | ✓ |
| free basis (1): the split-cycle/short-edge tree argument; changing lifts multiplies on both sides by peripheral powers (a Nielsen move) | hand; independent Stallings folding of the p+2 words at p=13,17,29,37,41,53 gives the full Schreier graph (p+1 vertices, 2(p+1) edges, rank p+2 = #generators) | ✓ |
| fan graph `K_U`: an immersion, a core graph, and its prefix tree; every reduced path extends to a return | hand | ✓ |
| §2 `P⊆N`: `A^p∈H_{1,h}`, `B∈H_{h,1}`, `Q`, `Q′=A^hB^(−1)` are portal legs of the right splits, `QQ′^(−1)∈Θ`; D=h passes TWIST (7) since `8h²−11h≥4h+1` | hand | ✓ |
| §2 relations mod ⟨⟨P⟩⟩: Δ three-run ↦ `C_uC_w^(−1)`; portal pair ↦ `C_{u₁}C_{u₂}^(−1)`; Δ′ three-run carried by Q ↦ `C_{−1/(4u)}^(−1)C_{−1/(4w)}` | hand (path reading in the split graph) | ✓ |
| §2 sufficiency: inserting one fixed change `UU^(−1)` and conjugating by `UQ^(−1)∈Θ` | hand | ✓ (conditional on TWIST/PERIOD generation, as labelled) |
| (2): `n=D₀ab`, `ed=δa+ηb`, `δ=σ_vσ_l`, `η=σ_uσ_v`; `0<|e|≤a+b≤n+1`; `(p−1)/5≤n≤(p+1)/3`; exterior exponents `<p/2` | hand | ✓ |
| moving class `v=(n/u−n/w)/e, t=(u−w)/e, …`, integrality from `(n,e)=1` | hand; **brute force** of all `A^uB^vA^l∈Θ` with `|u|,|l|≤p`, `|v|≤2p` whose normalized τ-image has three runs starting with A, at p=13,17,29 (24, 38 and 48 pairs): the set equals the moving class exactly, and every bound holds | ✓ |
| the four counting bounds `E, Ta_*, d_*a_*, Td_*`: the congruence `e∣p+4D₀δηa²`, `b(4D₀ad−η)=pd+δa`, `(4D₀da−η)(4D₀db−δ)=4D₀d²p+δη`, all nonzero; `(Ta_*d_*E)²≪p²` gives `p^(2/5+ε)` | hand | ✓ |
| rank bound, evidence only | count of all signed-pair endpoints plus `±div h`, closed under `x↦−1/(4x)`, at p=1009, 10009, 100049, 300017: 152, 672, 1484, 2024 (ratio to `p^0.4` is 9.6, 16.9, 14.8, 13.0) | consistent |
| §3.1: interval availability, median-is-a-cell, intersection rule (the minimizing pair plus the median), "between two KO cells" (the third-point argument) | hand | ✓ (see F2) |
| §3.2: injectivity mod K, initial moves from the four parabolic axes (Q·0 is G-type, Q·∞=1/2 is F-type), acyclicity with g reoriented towards 1, square completion, lifting of all paths, freeness | hand. EISEN's monotonicity lemma is symmetric under the orientation change (see below) | ✓ (see F3) |
| round bound: `S(K_U)=K_{U′}`, strict growth, `≤p−2` rounds; reset `S(K∩kerν)=S(K)` through the conjugates `kA^pk^(−1)` | hand | ✓ |
| **(3) numerically** | independent engine: exact matrix-to-word decomposition, τ by `J(ΔXΔ^(−1))J`, Stallings folding of `τK_U`. The g-hull test is "reduced τC_x = αβ^(−1) with α,β readable" (the f-test is asserted true and `C_x∉K_U` is asserted). Starting from U={1}, at p=13,…,73 (8 primes), the growth **never stalls** and reaches `F_p^×` in 4,4,6,7,8,9,10,11 rounds | ✓ |
| cross-check of §3 against §7 | at the 19 primes p≡1 (4), 13≤p≤193: my fold-based growth from {1,h} equals the lane's one-occurrence elimination (`opposite`) **set for set in every round** | ✓ |
| lane script | `(ulimit -v 680000; timeout 60 …)` replays in 1.3 s; the output matches the §5 table and the §7/§8 control numbers verbatim | ✓ |

**Orientation in §3.2.** EISEN §8 shows the following for travel from v to w. When a crossed column x is replaced, `|det(x,v)|` strictly
increases and `|det(x,w)|` strictly decreases. Retained columns keep their colour role. Hence for any colour-consistent assignment, the
"source" determinant with the traveller's start is nondecreasing and the "target" determinant with its end is nonincreasing. This
gives P monotone for g oriented either way. The two-columns-change case is handled as in EISEN. The note's claim is therefore correct.
Its sentence "in opposite Farey coordinates replace endpoints by sums" compresses this argument.

**Side observation (not claimed by the note).** At all 19 primes the first round from U={1} is exactly `±div(h)`. In particular h is
already in `S(P)`, so §7's start {1,h} costs exactly one round relative to (3).

## 2. Hostile points examined and dismissed

* *Is (3) vacuous because S is defined through formal matches that are not cells?* No. §3.1 shows that formal hull intersections are
  realized by actual cells and by common donors, modulo K factors. Injectivity mod K uses exactly this.
* *Does the reset to `ker ν` shrink the hulls?* No. `kA^pk^(−1)` is silent and its axis passes through k·1 on f. Its τ-image
  `τk·B^(−1)·τk^(−1)` passes through τk·1 on g. The old K elements are comparisons themselves.
* *Can stalls occur at K_U with U a proper subset?* §3.2 excludes this for every K⊇P. The numerical replay found none.
* *Rank bound and split multiplicity, portal arms, Δ′ letters:* covered by τ(D₀), by τ(h), and by the letter swap. The bound is over all
  signed pairs, so it is uniform in the family.
* *Does the §2 theorem secretly need generation at D=h?* Yes. The theorem assumes generation for every D in the family and
  includes D=h. D=h passes TWIST (7), so this assumption is harmless.
* *Is §2 overstated?* §0 and §2 correctly say that N pays whenever a tested tilt pays. The claim is only that most canonical negative
  `C_u` are distinct free letters modulo N. The note also states the obvious limit ("does not exclude a specially selected one").

## 3. Required fixes

* **F1 (§3, definition of S).** The text says "take paired base loops in K … cut their two tapes at independent prefixes F_i,G_i". It
  does not say whether `F_i,G_i` must come from the same donor `k_i`, nor whether `(F_i,G_i)` must be a cell. §4 then relies on
  "two separate hull memberships". State one definition explicitly, e.g. `S(K)=⟨K, γ∈Θ : T_f∩γT_f≠∅, T_g∩τγT_g≠∅⟩`. Then state
  §3.1 as the lemma that this equals the common-donor cell version modulo K. Note that the generating set is K-bi-invariant.
* **F2 (§3.1, median).** "If the median tiles are disjoint, the second is in the outer half-plane of a side of the first" is only
  true up to swapping the two tiles. Write "one lies in the closed outer half-plane of a side of the other (separating-side lemma
  for convex ideal polygons, e.g. in the Klein model); by symmetry say the g tile beyond an f side". Also say that "visits" means
  "meets the open tile".
* **F3 (§3.2, initial moves).** Add the missing sentence. Along an initial f segment, the g tile is constant and, by a horoball
  neighbourhood of the cusp, incident to that cusp. So both coordinates of the two adjacent cells lie on the parabolic axes, hence
  in R (likewise with the systems exchanged).
* **F4 (§2 statement).** Replace "for each signed three-run factor … in a split" by "for each three-run generator of
  `H_{k,m}` in TWIST (3)". Say "normal closure in Θ" instead of "ambient". Put `p≥13` into §0 Scope or the §0 Result. Give the
  rank as `p−1−V≤rank≤p−2`, where V is the number of incident vertices.
* **F5 (§0 Review/Label).** Record this review. In the CERTIFIED clause, note that the §§1–3 numerics (free basis, three-run brute
  force, the growth (3) at 8 primes) and the §7 elimination ↔ hull-growth agreement at 19 primes ≤193 were replayed independently
  here. The §5 table and §7–8 counts were only rerun on the lane's script, not on an independent engine.

Optional: in §3, give the one-line reason why the theorem is a supply lemma, not a barrier. `S(⟨⟨A^p⟩⟩_Θ)=Θ` in one round, because
the Θ-orbit hull is the whole Cayley tree; the note states this, but it would fit better next to (3).

## 4. Labels, scope, falsifiers

* The PROVED (rel. EISEN §§5,6,8, TWIST §§1–3,5, PERIOD §§1–4, divisor bound) label for §§1–3 is appropriate. §2 is explicitly
  conditional on TWIST/PERIOD generation for the chosen family, and those notes carry cross-lab reviews.
* The screens are adequate for §§1–3. F3 is correctly scoped: the fan/Schreier picture is prime-level (`p+1` directions) and no
  transfer to 4545 is made. F1: χ is used only at prime p.
* No ES or eventual-ES claim is made. The rank result is about exact group membership and not about the presence of a paying edge,
  as the note itself says.

## 5. Not checked

* The internals of EISEN §§5,6,8 (theta period, Type II dictionary, crossing finiteness and potential), TWIST §§3,5 generation, and
  PERIOD §§1–4. These are taken as inputs; I checked only the interface (D=h head test, leg shapes).
* §2's quotient computed end-to-end from actual `H_{k,m}` generators at a prime (only hand-verified relation images).
* The asymptotic constants in `O_ε(p^(2/5+ε))`. The numerical counts above are evidence only.
* §§4–8 mathematics. Beyond the script rerun and the §7 cross-check above, nothing was audited.

Scratch replay scripts were in a `mktemp -d` directory (`replay.py`, `grow.py`, `cmp.py`, `count.py`; all < 90 s, < 1.5 GB
`ulimit -v`, one process) and are not committed, per the brief.

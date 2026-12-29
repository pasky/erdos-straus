# Hostile review D of z126 SYNC at `bd3e7ac86` (Opus 5.5, cross-lab review of Astra work)

**Object.** `git show bd3e7ac86:notes/z126/SYNC.md`. The new material is §5, the §§1–3 repairs answering reviews A
(`e347627a8`) and B (`4ac2680e4`), and the two §0 blocks. `git diff 0e4154644..bd3e7ac86 -- notes/z126/SYNC.md`
touches only that note. No SYNC script or data exists. Inputs read: CONTROL §§1,4 at `bd3e7ac86`, and
`git diff f6bf5b9ce bd3e7ac86` on its §4, where I found only clarifications and the explicit order of constants. Also read:
FREEFORM §0 and §§11–13; THREE §8; SWITCH §§1–2, including the portal lemma; EISEN (5); STATUS rows 26 and 84; FRONTIER §6
z120 line; CORNERS §0.

**Verdict: ACCEPT-WITH-FIXES on the mathematics, but REJECT the proposed triage and STATUS delta.** I found no error in
§5 or in the repaired §§1–3. The fixes are about scope and labels: what "exponentially many" means, the forced size of
the winding, the triage class and the STATUS proposal. Not a CLAIMED proof of ES or of any family, so no escalation is
needed. **Triage: NULL** (structural supply and pumping lemma). Optionally, merge it as one METHOD-CX clause into the
existing FRONTIER §6 z120 "Return at cost one / supply ≠ turn" line. **STATUS delta: none** (§4 below).

## 1. §5, line by line

**Many midpoints N.** The matrices (16) with `U,K≡3 (4)` number `h(−4p)`, as claimed in FREEFORM §12 and used here.
Replayed: the count equals `h(−4p)` exactly at all 20 tested primes `13…3361` (§5 below). Duke's argument keeps at
least `(1−O(α))h > h/3` of them as stage-zero ordinary compact cells in the same hierarchy as M. Siegel then gives
`≫_δ p^(1/2−δ)` of them. (14) applies to M→N and N→M in either lift, with a uniform `≪p^(4ξ)log p ≤ p^δ` letters. ✓

**Non-commuting R.** Suppose `R_f L_f=L_f R_f` for every N. By Lyndon–Schützenberger both are powers of one primitive
word, so the f word of the half-path M→N is a prefix of `L_f^∞`.
- The g tape follows. For loops at M we have `Y=MXM⁻¹`, so commuting f matrices give commuting original g matrices.
  The Sanov monoid embeds in a free group, so the g *words* commute and the same holds.
- Hence the pair of half-path lengths determines both words, and so `N=G̃⁻¹MF` downstairs. The map N ↦ pair is
  injective.
- There are `≪p^(2δ)` pairs against `≫p^(1/2−δ)` cells. This is a contradiction because `δ<1/6`. ✓
- Non-commutation on g for the chosen R follows by the same conjugacy. ✓

`N≠M` makes R non-empty. Emptiness would anyway give commutation, so it is covered.

**Z blocks.** `Z₀=LLRL` and `Z₁=LRLL` have equal letter lengths on each tape. Their joins `{L|L,L|R,R|L}` are the same
multiset, so their switch counts are equal. After cancelling L on both sides, `Z₀≠Z₁` holds exactly when `lr≠rl`.
Blocks of equal length give an injective, prefix-free encoding of the `2^m` choices at fixed positions on each tape.
Replayed on 2000 random word pairs (§5). ✓ On the χ-cover, `Z₀` and `Z₁` contain the same pieces, so they change sheet
identically. ✓

**Odd parity at `i≠k`.** This step is load-bearing and correct. Counting switches **cannot** give it:
- with `X=P_iZ` and `Y=P_kZ`, the seam constants give `ν(XY*)=(ν(XX*)+ν(YY*))/2`;
- this is odd only if `ν(XX*)≡ν(YY*) mod 4`, which counting does not decide.

The sheet argument supplies it. EISEN (5) gives `(−1)^ν=χ` as a homomorphism, together with the identification of ν with
switches/4 for actual returns (CONTROL §1, EISEN §8). Then:
- **Note's route.** It needs star to preserve `ker χ` on loops. The replayed Fricke conjugation
  `[a,b;pc,d]↦[d,−c;−pb,a]` swaps the diagonals, and `ad≡1` gives `(a/p)=(d/p)`. ✓
- **Shorter route** (optional F4). `XY*=(XY⁻¹)(YY*)`, with `χ(XY⁻¹)=1` by the common sheet and `YY*` odd by THREE §8. This
  does not use star at all.

**No internal O.**
- A split forces an internal A-run of length `>√p/2`.
- Positivity `4rt>p` at the first cut was replayed: 865 brute-force formal returns at `p=5,…,41`, no violation (§5).
- In `(P_iZ)(P_kZ)*` the internal A-runs total `O(p^(η+δ))=o(√p)`, so no protected run is even needed.
- "§3 applies" overstates this, because §5 has no σ-copies (F3).
- If `δ<ε−η`, then `η+δ<ε<1/2`. ✓

**No internal E.**
- An actual E visit gives a leg `ℓ:E→O`. Its normalized words start with B, by the color-exchanged common-side rule of
  the SWITCH §2 proof, and end with A.
- `σ(ℓℓ*)` is then an O return whose first runs are the leg's initial B-runs. These are complete runs, since each tape of
  ℓ contains A. So `4rt>p`, and some B-run starting at or containing the E cut has length `>√p/2`.
- The only such runs are the four end-arm second runs. On the forward ones, (1) and the congruence `dv≡s` exclude
  projected E at **every** prefix `A^uB^j`, `0≤j≤b`, including the merger. The far-end runs reduce to this case by
  starring the whole return (O and E are star-fixed).
- Since the argument starts from an arbitrary actual visit, every retiming is covered.
- By the SWITCH §2 portal lemma, these returns therefore carry no internal *projected* O or E on either tape at all.
  This is consistent with the lemma and worth one sentence. ✓

**Common-cost variant.** `(H_iZ)(H_kZ)*` is correct: the switch count is constant, `H_iH_i*` gives the parity, and the
§3 protection is unchanged, with only `o(√p)` added. ✓

**Bookkeeping.**
- `m=⌈p^η⌉` blocks of `O(p^δ)` letters each.
- `ν≪p^(η+δ)+p^δ≪p^ε`.
- Z is common to all `(i,k)`, so the bound `2^m` is uniform over `I×I`.
- The window constant depends on `(ε,η)` through δ. ✓

## 2. Sharpest interpretation: what the theorem does **not** say (required scope fixes)

1. **The winding is forced to be large.** L has both letters on each tape, so each of the `3m` copies of L in Z adds at
   least one switch per tape. Hence `ν≥(3/2)p^η`.
   - The returns are never "many at small winding". At the winding achieved, `ν≍p^(η+O(δ))`, the count is
     `2^(ν^(1−O(δ/η)))`. The trivial ceiling is `p^(4ν+2)=exp(O(ν log p))`.
   - So the content is "exp(ν^(1−o(1))) portal-free returns at some odd ν". It is not "exponentially many at a subpower
     winding" in any sense that competes with the winding exponent.
   - The §0 "Result (extension)" line ("exponentially many … at one subpower odd winding") invites exactly the misreading
     that the multiplicity sits at low winding.
2. **The quantifier on p is missing in §0.** The extension Result line omits "for all sufficiently large primes
   `p≡1 (4)` (ineffective onset; window `c_{ε,η}√p`)". The §5 theorem has it. It does not hold at every p, and nothing
   can be numerically checked at any given p.
3. **What is new.** Bare multiplicity at one common odd winding is trivial by concatenation at O, as SYNC §5 itself
   says:
   - take two distinct prefix-free odd returns `ρ₁,ρ₂` (any two of FREEFORM's), which cannot commute by
     prefix-freeness;
   - then `m` independent blocks from `{ρ₁ρ₂,ρ₂ρ₁}`, followed by `ρ₁`, give `2^m` prefix-free words at the odd winding
     `(2m+1)ν₀`.

   The increment of §5 is therefore only this: **no internal portal, with prescribed small-window ends and a common M**.
   Mechanically it is a pumping lemma on two short non-commuting loops at an ordinary cell, made portal-safe by the
   `o(√p)` budget of §3.

## 3. §§1–3 repairs (A R1–6, B 1–6)

All of them are addressed, and I re-derived each repaired step:
- **CONTROL in tree.** CONTROL is now in the tree: `fbb2b057f` is an ancestor of `bd3e7ac86`, so the link is live.
  Its §4 is unchanged in substance since `f6bf5b9ce`.
- **Order of choices.** The stated order (α, then B, `J_*` covering x, Sx and the arm compacts, θ, the finite list, `r₀`,
  `T₀`, `c_ε`) is compatible with CONTROL §4's order (ε, then ξ, ω, L, then `J_*`…). σM's witnesses are `(Sx,x)`, so no
  extra compact is needed.
- **Character-cover sheet and non-empty L.** Correct.
- **Projected tests and margin.**
  - Lower-left ≡0 tests O and lower-right ≡0 tests E.
  - `(SWS⁻¹)₁₁=W₂₂`.
  - `rev(W)=JWᵀJ` was replayed on 200 random words.
  - `gcd(s,d)|p`, and the least v satisfies `v≥(s+p)/d`.
  - The margin is `(p/d)(1−1/(4d))`. Replayed on 6,664 and 24,872 ordered pairs at `p=1000033` and `10000141`: no
    violation, minimum margin `1.31√p`.
- **Whole-return star for reversed copies.** Correct.
- **`H_i` ends at the downstairs M.** Correct.
- **Original-chart `B^(−l)`.** After undoing S it becomes `A^(−l)`, which is normalized B, since `JBJ=A⁻¹`. ✓

**Residual (F6).** The label should inherit CONTROL §4's own inputs (FREEFORM §§4,13, the vertical-ray calculation and
clearance test). Alternatively write "CONTROL §4 with its §0 inputs". A R1 asked for this, and it was only partly done.

## 4. Triage and STATUS: the proposal fails the gate

The note proposes "§5 candidate HEADLINE" and a new clause in STATUS row 84 (the odd-winding record). I disagree, for
three reasons:
- **No better quantity.** §5 does not improve any recorded quantity: neither the winding exponent nor the disjoint
  middles. Its multiplicity is purchased by winding (§2.1).
- **Already covered.** The STATUS line-26 Assessment already says that "many paths with the same small odd winding can
  still fall short of a single turn". FRONTIER §6 (z120) already separates supply and access from one turn. §5 is one
  more instance with the same root cause. A number theorist reading only STATUS is neither misled nor deprived without
  it.
- **The clause would mislead.** "≥`2^(p^η)` first returns … at one odd `ν≪p^ε`" reads as abundance at low winding,
  whereas `ν≫p^η` is forced.

**Separate observation for the orchestrator (not a defect of SYNC).** Row 84's clause "`≫p^(19/23)` prefix-free g words
at one common such odd winding" is already dominated by trivial concatenation at O (§2.3), independently of SYNC. Its real
content is FREEFORM §11's **edge-disjoint middles** with distinct attachments. Consider rewording it as "`≫p^(19/23)`
paths with edge-disjoint middles". This is a framing fix, not a refutation, and it is the orchestrator's call.

## 5. Replay (one process each, ≤2 GB, <90 s, scratch `/tmp/tmp.tq2ffPbJii`, not committed)

All commands were run as
`(ulimit -v 2000000; timeout 90 uv run --offline --no-project --with sympy python chk.py)`, and likewise for `pos.py` at
1 GB. All exited 0.

`chk.py` checked:
- **Midpoint count.** The count of (16) with `U,K≡3 (4)` and `|z|<min(U,K)` equals the reduced-form count `h(−4p)` at
  the 20 primes 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113, 197, 229, 241, 401, 1009, 2017 and 3361.
- **Symbolic identities.** `rev(W)=JWᵀJ`; `Y(A^a)₂₁=2aK²/p`; `Y(B^a)₁₂=−2aU²/p`; the Fricke conjugation of `Γ₀(p)`
  diagonals.
- **The §2 margin**, at the two primes above.
- **The Z-trick**, on 2000 random pairs (equal switch counts and lengths, and distinct ⇔ non-commuting).

`pos.py` brute-forced the formal returns `DF=(JGJ)D` with 3 or 5 runs of powers ≤9 at `p=5,13,17,29,37,41`. It found 865
returns and checked `4rt>p` at the first cut: 0 violations. A failed first attempt with larger ranges timed out at 90 s;
it was not rerun unbounded.

**Not checked:**
- FREEFORM (14) and its hierarchy, and Duke beyond the statement used;
- CONTROL §4 geometry, beyond the diff and order;
- EISEN §§8,13 (directedness, σ automorphism, switches/4 = ν);
- the THREE §8 half-turn, which I read only;
- the SWITCH §2 portal lemma proof, which I read only.

The asymptotic theorem has no effective onset and cannot be tested numerically.

## 6. Required fixes (by location)

- **F1 (§0 Triage, STATUS delta).** Replace with "Triage: NULL (structural supply/pumping lemma; optional METHOD-CX clause
  in FRONTIER §6 z120 line)" and "STATUS delta: none", for the reasons in §4.
- **F2 (§0 Result (extension); §5 Theorem or Scope).**
  - Add "for all sufficiently large `p≡1 (4)`, ineffective".
  - Replace "exponentially many" with "≥`2^(p^η)`".
  - State that `ν≥(3/2)p^η` is forced, so the count is `exp(ν^(1−o(1)))`, not multiplicity at low winding.
- **F3 (§5 "No O visit").** Say that only the split-gives-a-long-A-run half of §3 is used. In §5 no internal A-run is
  long, and there are no σ-copies.
- **F4 (§5 parity).** Say that the common sheet is load-bearing, since switch counting gives only
  `ν(XY*)=(ν(XX*)+ν(YY*))/2`. Optionally use the shorter route `XY*=(XY⁻¹)(YY*)`.
- **F5 (§0 layout).** Put the main Result, Label and Scope first and the extension second, or merge them. Cite this review
  in Review, and record the replays as internal evidence only.
- **F6 (§0 Label).** Inherit CONTROL §4's inputs (FREEFORM §§4,13) explicitly. Siegel can be replaced by any ≫`p^(3δ)`
  ordinary cells in the hierarchy, such as the arm endpoints over I or FREEFORM's strong anchors. This is optional, since
  Duke is already ineffective.
- **F7 (§5, one sentence, optional).** Add the portal-lemma corollary: there is no internal projected O or E on either
  tape.

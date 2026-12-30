# REVIEW C — z133 SWITCH §§8–11 (credit-interval guard, exact credit, support extension), hostile cross-lab, Opus

Target: `notes/z133/SWITCH.md` at `7ef1b43cb`. The diff `e3a0cbccf..7ef1b43cb` restricted to the lane note, scripts and data
is that one file (+165 lines in `c8b91e29a` and `7ef1b43cb`): the §0 "Main strengthening", "Extension" and Label lines, and
§§8–11. There are no scripts or data. Inputs read: MATCH §4 at `013465381` in full; HUB §§0–4 at `7ef1b43cb`; MATCH review C
`5cce30a51` (§§1–4 at `013465381`) for its fixes only. SWITCH §§1–5 were read for interface only. They were reviewed in
REVIEW_SWITCH_OPUS at `1a72abb59`.
Reviewer: Claude Opus 5.5, hostile, independent of the author lane and of the other SWITCH reviews.

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof, and none is asserted. I found no major flaw and no mathematical
error in §§8–11. The guard (§9), the exact-credit root (§10), the lower barrier, the support extension and the squarefree
HUB variant all check, at the level stated below. One fix (R1) is about scope substance rather than wording: the last commit
deleted a true limitation sentence. The other fixes concern labels and notation.
**Triage:** NULL agreed (a partial switch, with no ES or STATUS consequence). STATUS delta: none.

## 1. Coverage

| item | how |
|---|---|
| (9) lift algebra: coefficient, gcd, credit, debt; (15) | by hand; toy replay |
| sign necessity for any lift (13), Type II via T=p | by hand; toy replay |
| §8.1 β-window, σ, J, (10) moments, items 1–2, (11) rank cost, (12) rank-nullity | line by line; margins recomputed |
| §9 tuple model, E=min split, both mixed-sign cases, diagonal, (14) Stirling | re-derived from scratch |
| §9.1 derivative and van der Corput exponents | by hand |
| §9.3 discard threshold, quantifiers over prescriptions | by hand; exponent recomputed |
| §10 MATCH §4 interface (grid law, parameters, arcs, coprimality list), lower barrier | line by line against MATCH §4 |
| §11 support extension, the p^{10^−22} digit modulus, the exponent | re-derived |
| §11 squarefree HUB variant | against HUB §§1–2 and MATCH (6),(7) |
| §0 lines and screens vs body | read |

**Not checked:** SWITCH §§1–7 beyond the interfaces that §§8–11 use. I did not re-audit §2's digit estimate (I checked only its
§9.1/§11 reuse), §3's (5), §4's rank derivation, or MATCH §4.2's three-row separation beyond plausibility. MATCH §4.1 I re-checked
myself: the torus-surjectivity independence, the `2^d` column bound, the all-nonzero relation, and the Sperner antichain step. All
are fine. I did not audit HUB §§3–4, GRH inputs, or any asymptotic-scale or priority question. There is no Lean.

**Replays.** These used scratch `mktemp -d` (`/tmp/tmp.NvR7CqjsaK`), uv, `ulimit -v 1e6`, one process and timeout 45 s. The
scripts are not committed.
* *Margins* (script `m.py`):

  | quantity | value | note |
  |---|---|---|
  | `D₀(1.3)` | .0410735 | |
  | `D₀(.5)` | .1534264 | |
  | `D₀(1.6)` | .1520058 | ">.152" holds by only 6·10⁻⁶ |
  | `ρℓ−σ` | .87045 / .85678 at ρ=1.5 / 2.6 | concave, so the minimum is at the endpoints; >.856 ✓ |
  | `σ` at 2.6 | .9454 | <.946 ✓ |
  | §8.1 b-cost exponent | −.14687 | `.30ℓ−D₀(a)`=.16687>.1668 ✓ |
  | §9.3 exponent | −.15396 | <−.15 ✓ |
  | §11 exponent | −.15535 | |
  | `binom(1.3w,.001w)` | `L^.00817` | ≤`L^.009` ✓ |
  | `binom(100w,.001w)` | `L^.01251` | ≤`L^.014` ✓ |
  | MATCH slack (§10) | `γ′+2δ=ρℓ−.006<(ρ−.003)ℓ` | for every ρ ✓ |
  | HUB variant | `.17+.29=.46<.68ℓ=.47134`; `.4729/ℓ=.68225>.68` | ✓ |
  | `.005·.024/2^38` | 4.37·10⁻¹⁶ | >10⁻¹⁶ ✓ |
* *Toy identities* (script `toy.py`):
  * Setup: 3 random hard primes `p∈{1412041, 538561, 472249}`, `15≤b<70`, `j≤5`, `k=4bV−p`. Every lift `(T,G|x,u≤k)` was
    enumerated.
  * Sign necessity: of 31,148 lifts, every one has `(−T·sf(G)/q)=1` at every prime `q|k`. This is the necessity that (13)
    and §11 rely on.
  * Lower barrier identity: of 7,040 Type I lifts covering b, every one has `b | p h′+1` with `h′=(1+4A′²y²/G′)/k`.
  * Construction (9): there were 1,981 sign-compatible `(B,F)`. Every one has a root mod k. 446 had no root in `[1,k)` coprime
    to x, but only because k is tiny; there was no root-existence failure. Every exhibited root gives exactly `d=B` and
    credit `bF`.
  * Squarefree uniqueness: in 1,340 checks at squarefree A, every lift at credit A with `sf(G′)=sf(G)` has `G′=G` and `d′=B`.
  * Hand example: `p=538561`, `b=24`, `V=5612`, `k=191`, `B=3`, `F=61`. Then `G=488`, `A=1464`, `z=95`, `u=285`, `d=3` and
    `h=830111`. Here `191·830111=1+4·488·285²` and `24 | 538561·830111+1`.
  * These are identity checks only. They do not test the asymptotic counts.

## 2. Line-by-line findings

### §8 statement and (9)
* `x/G=B·V/F`, so `d=(Bz,BV/F)=B(z,V/F)=B` when `(z,x)=1`. Then credit `A=bF`, debt z, and `4Gu²=4bBFz²`, so (15) is
  the Type I condition. This is correct, and exact because the M-primes of b and V are disjoint and have exponent one.
* Rival form: `G′|A′|bFU` with `FU` squarefree on M-primes of V not dividing b. Hence `sf(G′)=E′H` with `E′|b` squarefree
  (shared non-M primes of b and V go to `E′`) and `H⊂FU`. This is right.
* Every lift gives `(2G′u)²≡−TG′ (mod k)`, with units, since `(x,k)=(x,p)=1`. So (13)'s second test is necessary, at every
  height, root and gcd. Correct.
* The deduction `b|A′|AU ⇒ A|A′` (from `F|sf(G′)`, `(F,b)=1`) and the claim that `F>1` excludes credits dividing b are both
  correct.
* The bullet covers **all** credits `A′|AU`, including those not covering b (for example `G′=1`). That is correct as stated;
  the counted tuples include `E′=1`.

### §8.1
* The β-window costs `L^{−.15201}` (upper end) and `L^{−.1534}` (lower end).
* `ρ=1+β₀` makes the guard balance work: `(β−ρ)ℓ≤−.999ℓ`.
* (10): `E=Jμ=L^{.020−o(1)}`. The 400th moment gives `E^{−200}`, and `L^{−500}(2J)^{400}≤L^{−121}`. `r≥L^{100}>J`, as (4)
  needs.
* Items 1–2: Markov on the outside-prime divisor moment, pair weight by Cauchy with `τ(x)²`. This is correct. Note that the
  primes `>X^{1/w²}` of k can number up to `w²` trivially, so item 1 genuinely needs the moment and not a size bound. The note
  does use the moment.
* (11) equals (6)·(5) with `z=β+a`. I re-derived the exponent `−D₀(ρ)−(z−ρ)ℓ+.019` (convolution `(2w)^m/m!` on the k side,
  `∏(hw/2)^{m_i}/m_i!` on the x side, total width `1−o(1)`). The value `J≤L^{.946}` does not affect (5): only `k≤16XJ≪p` is
  used.
* (12): the rank is at most `ω(k)≤(ρ+.001)w` over **all** primes of k. §4's columns test every prime of k, including
  non-M ones. Prescriptions cost `.001w` more. Each solution lifts to a unit square at every odd prime power. Correct.

### §9: the guard and mixed signs (re-derived)

**The model.**
* Weight `1/E` for `E|b`, with E squarefree on M.
* Then `(s=b/E,V)` digits are independent at M-primes outside E.
* b-list `βw−l` at `1/r`, V-list `aw` at `1/r`, k-list `ρw`. No-hit factor `L^{−3}`.
* Choices: `2^{βw}` for B; `3^{aw}·L^{.009}` for `(F,H)` (four states per V-hit, the `¬F∧H` state only at marked positions);
  2 for T; 2 for the side.
* The E-convolution `∑_l w^l/l!·w^{βw−l}/(βw−l)!=(2w)^{βw}/(βw)!` is the second `2^{βw}`, as claimed.

**The per-prime k cost is w/4 in both cases.**
* `E′=E`: the test `(−TEH/r)` is a fixed negative integer. It is a nonprincipal character, so it costs half the mass by GRH; the
  conductor is at most `4pEH`, polynomial in p. The test `(−bBF/r)` uses the s-digit, uniform and nonzero given the k-hit and
  `r∤E`, and costs another 1/2. There are no correlations: the second test does not depend on s.
* The diagonal can occur in this branch (`E=sf(b)/B`, `H=F`, `T=1`) and makes the two tests coincide. It is legitimately
  handled by dropping its exclusion: the actual count over non-diagonal b is at most the all-b count, which the model bounds.
* `E′=b/E`: the product character is `(TBFEH/r)`, which does not depend on s. For `T=p` it has odd valuation at p. For `T=1`
  it is principal exactly at `BE=□, FH=□`. Since the M-primes of B occur once in b, this forces `(E,B)=1` and `B=E`, `H=F`,
  i.e. the diagonal. The diagonal is decidable from the fixed data, as the note says.

**Stirling.** Multiplying out gives exactly (14). Dividing by (12) gives the §9.3 exponent. Adding `σ−.019` gives
`.001−D₀(β)+(β−ρ)ℓ+1.3log1.5+.009+.002ℓ≤−.15396`.

**§9.1 uniformity.**
* `N≍X/(Em)≥p^{.025−o(1)}`, `H₀≍j′p/(Xm)`, so `R₀∈[19,38.04]` and `r∈[20,39]`.
* After differencing, `λ₂∈[N^{−1.55},N^{−.36}]`. The normalized second-derivative bound `λ₂^{1/2}+(Nλ₂^{1/2})^{−1}≤N^{−.175}+N^{−.22}`
  gives `O(N^{−.15})`. A power saving survives at most 38 Weyl steps. Correct.

**§9.3 quantifiers.** Fix any prescription π. The number of `(B,F)` satisfying the full sign condition and π is at least (12).
The number of `(B,F)` with a rival is at most the tuple count, which is below (12)/2 on retained pairs. So a rival-free `(B,F)`
exists for every π. Correct, but see R4 on wording.

### §10
**Interface with MATCH §4 (`013465381`).**
* The hypotheses hold:
  * `n=k≤p²`;
  * the `⌊ρ′w⌋` primes exceed `L^C` and divide k exactly;
  * the roots are units.
* The grid law: fix b mod `r²` at the switched primes. Then V mod `r²` runs over r lifts of one forced class with one
  excluded, so `k/r mod r` is uniform nonzero and independent across r. The local roots `±c_r` depend only on `bBF mod r`.
  The orientation changes are therefore the required `U_i`, whatever the other digits and translation are.
* The union over `(B,F,P)` with weight `1/(BFP)`, `L^{3+o(1)}`, times `L^{−40}` and `j≤L` gives `O(XL^{−30})` after the
  digit transfer at modulus `BFP²=p^{o(1)}`.

**Arcs and the coprimality list.**
* Arc length: `L^{−.82}/(16L^σ)≥L^{−γ′}` because `ρℓ−.01−σ>.846`.
* The coprimality list has at most `w²` primes, by §8.1 item 1. D=1.

**The lower barrier.**
* `u=(A′/G′)y` gives `1+4G′u²=1+4A′²y²/G′`. This is `≡1 (mod b)`, and `k≡−p`, so `b|ph′+1`.
* With `A′≤bFU`, `G′≥sf(G)≥b/(BX^{2/w})`, `B≤X^{1.6/w}` and `FU≤X^{1.301/w}`, we get `h′≤X^{6.2/w}y²+1`.
* Counting `b|ph′+1` over `h′≤X^{1−1/√w}` gives `X^{1−1/√w+O(1/w)}=o(XL^{−.14})`. This is independent of j and of all
  choices. Correct, and a clean argument.
* Deletion bookkeeping: `L^{.019}` labels minus three deletions of `L^{.019}/4` leaves `L^{.019}/4>L^{.018}`. (The text says
  "`≥L^.019/2` up to …". The final number is right but the stated intermediate is loose; see R6.)

### §11
**Support extension.**
* `H₀` (the b-coprime, non-M part of `sf(G′)` from V) divides `A′/b`, so `H₀≤p^{10^−22}`.
* With only the second test the per-prime k cost is `w/2` in both branches. In the `b/E` branch it is the s-digit, so no
  diagonal exclusion is needed.
* The V-list weight `(1+1_S(r))/r` gives `((1.5+o(1))w)^{aw}/(aw)!`. The b side has only the E convolution.
* This yields the stated exponent `−ΣD₀+(β−ρ)ℓ+a log 1.5+.009`, and the b-cost `−.155` at `L^{.019}/8`.
* Consistency check: applied to the §8 lift itself (`F≤X^{1.301/w}≤p^{10^−22}b`), the extension forces F to contain more
  than `.001w` V-primes outside S. With `S={r≤exp(L^.5)}` this gives `F>exp(.001wL^.5)`, compatible with `F≤X^{1.301/w}`. There is
  no contradiction with §8's `.001w` prescriptions.

**The larger digit modulus.**
* `R₀∈[18.99,38.04]`.
* Saving `≥p^{−4.4·10^−16}`, which dominates `m²≤p^{2·10^−22+o(1)}` and the `∑_{H₀}` sum. Correct.

**Squarefree HUB variant.**
* Parameters:
  * `Z=L^.16` gives `λ=X/m≥L^{−.16}/64≥L^{−.17}`;
  * `J/w>.68225` orientations, of which `⌊.68w⌋` are used.
* Raising the floor to `L^C` keeps P profiled in HUB's original sense (same block counts), so HUB's `W_g` upper bounds still
  dominate.
* The grid law comes from q uniform among units mod P.
* Squarefreeness of b:
  * MATCH (7) handles `r≤w²` (list size `~w²/log w`);
  * MATCH (6) at `j=r²` handles `w²<r≤L^.14`, with `λ/r²≥L^{−.45}≥L^{−.46}` and `(r,Pq)=1` because the P-primes exceed `L^C`;
  * trivial counting handles `r>L^.14`, within HUB's deletion budget `O(XL^{−.13})`.
* Losses are `L^{o(1)}` against HUB's fixed gap (`δ<.061733` vs `.061734`, about `1.9·10⁻⁶` in the exponent). The gap survives
  only because the losses are `o(1)` in the exponent; this should be said (R2).
* `A=bF` squarefree and `sf(G′)=G` force `G′=G` and `d′=B`, so `u=Bz`. Correct.

## 3. Required fixes, by location

* **R1 (§10, final paragraph; scope substance).** `7ef1b43cb` deleted "Enlarging the V support beyond the counted letters" from
  the list of moves outside the exclusion. It is still outside the exclusion.
  * The Type-I-only, `sf(G′)=sf(G)` and debt `>X^{1/2−o(1)}` conclusions hold only for `A′|AU` with `ω(U)≤.001w`.
  * At credits using more extra V-letters, §11 gives only a **necessary support condition** for lifts covering b (many
    odd-exponent letters outside S). It excludes neither Type II nor payment there.
  * Restore the clause, e.g. "Credits using more than `.001w` extra letters of V (where §11 gives only a necessary support
    condition), changing the credit without covering b, or choosing another direct level are outside this exclusion."
* **R2 (§0 Label for §§8–11).** Make the following changes.
  * Name the HUB adaptation used by §11's squarefree variant: HUB §§1–4 at `Z=L^.16` and B=1, floor `L^C`, and MATCH §4 in
    place of DENSE §4 in HUB §2. Add one sentence in §11 that the `L^{o(1)}` losses preserve HUB §4's fixed `1.9·10⁻⁶`
    exponent gap.
  * Cite MATCH review C (`5cce30a51`, §§1–4 at `013465381`, ACCEPT-WITH-FIXES with form fixes only).
  * Mark the z133 sibling links (MATCH, ONETAG, CUSP), which are absent from the `7ef1b43cb` tree, as "resolve on integration".
  * Update the `Review:` line.
* **R3 (§0 Extension).** "At subpower multiples" is wrong in the weak direction. The proof covers `credit/b≤p^{10^−22}`, a
  fixed power. Say so. Also add "after a further deletion within the b budget, at `≥L^.018` selected levels".
* **R4 (§9.3, first sentence).** "using its lower bound (with floors) before specifying columns" reads as though the threshold
  were half the *unprescribed* count. It must be half the post-prescription floor `2^{(β+a−ρ−.002)w+O(1)}`, which is the
  quantity divided out in the exponent (`+.002ℓ`). Then state the quantifier: for every prescription, at least half of the
  floor is rival-free.
* **R5 (notation collisions).**
  * `H₀` is the phase magnitude in §9.1 and the outside V-part in §11, and §11 explicitly reuses §9.1.
  * `r` is the derivative order and the prime variable in §9.1.
  * A, B, D, J, U collide with MATCH's `A=40`, floor B, D, `L^J` and `U_i` when §10 invokes "A=40 there", "D there equal to 1".
  * B also collides with HUB's modulus B in §11.
  * Rename, e.g. `Φ` for the phase magnitude and `𝒜,B₀` for MATCH's parameters.
* **R6 (§10, survivor count).** "at least `L^.019/2` up to the negligible pair deletions" should be "`L^.019−3L^.019/4=L^.019/4`
  (rank, guard, §8.1 items)". The conclusion `≥L^.018` is unchanged.

**Optional.**
* **O1 (F1 screen).** For §§8–11, note that the Type II exclusion now comes from §9.2's odd p-valuation of the `T=p` quotient
  character. This is exactly the step that fails at an odd unit square, which is consistent with F1.
* **O2 (§8.1).** Note that `D₀(1.6)=.152006`, so ">.152" has slack of only 6·10⁻⁶. It is harmless, since a `−.15` cost is all
  that is needed.

## 4. Triage and STATUS

NULL agreed: WAVES line only. If the orchestrator keeps a FRONTIER §6/§7 pointer for HUB arrivals, a fair one-line summary
is: "on HUB arrivals some small direct levels force every lift on the divisor interval `[b, bF]` (and up to `.001w` extra V-letters)
to be Type I and unpaid, with debt `>X^{1/2−o(1)}`; lifts covering b must use many outside V-letters (SWITCH §§8–11,
PROVED rel. GRH, MATCH §4, HUB)". There is no ES consequence. Iteration is not claimed, and the minimum is not over
arbitrary credits. STATUS delta: none.

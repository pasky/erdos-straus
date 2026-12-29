# Hostile review B (Opus) of z131 REACH at `454061169`

Reviewed: `git show 454061169:notes/z131/REACH.md`. The lane diff `a0563abc2..454061169` touches only the note: there are no scripts or data.
Inputs read at their pins: MESH `dd56f954c` (in full); MANY `889501821` (in full); COVER §§1–3 and CHARGE §3 at `7af65bd99`;
COSINE §4 (7) at `7af65bd99`. I also read the INTERSECT correction `92b2e8b0c`, REGISTER `bb6b9af85` §§0–1 and SIDESTEP `4a6e06976` §§0–1 for context only.
Reviewer: Claude Opus (other lab than the Astra author). The review is hostile, covers form and substance, and is not externally refereed.

**Verdict: ACCEPT-WITH-FIXES. Triage NULL (conditional partial transfer) is correct. STATUS delta: none.**
The note claims no ES proof, and I found no CLAIMED proof and no major mathematical flaw. The required fixes concern pins, labels and wording, plus one stale input pin (F2).

## 1. What I checked, and how

| item | method | result |
|---|---|---|
| §1 handoff: D, d, B=D, `b≡0 mod D`, `g₀=1`, 𝓜*, C=10⁹, s range | compared line by line with the hypotheses of MESH §1 and MANY §§1,6 | consistent. D ⊂ (w²,2w²] ⊂ MANY's [w²,2w³]; `D=L^{.004+o(1)}≤L^{.01}`; `s≤2^{w−d/3}<L`; MANY's failure weight `2^{−2d/3+o(d)}+O(L^{−2+o(1)})` is `≤exp(−κd)` because `d=o(w)`; MESH (4) accepts ν-deletions `≤exp(−c d_*)` |
| (5) profile bound | MESH §3 transplanted to V (all integers, no progression) | fine. Roots at `r∈M_g` are 0 or 2 because `r>D≥g` and `r<p`. CRT moduli are `p^{o(1)}`, using `wL^{1−η}=o(L)` |
| (6) via MESH §4 with `binom(m_i,j)→2^{m_i}` | re-derived the matrix count, pivots and the prefix rearrangement | correct. The injective (d_i+1)-row projection determines each block, giving `∏2^{m_i(d_i+1)}`. `e_i=ht_iℓ` and `∑e_i≤100ℓ`. The pivot and space counts don't depend on the row weights. The exponent is `100w+qw(Δ+h)` because `100ℓ+2<100`. Markov at `Δ+h+300/q` leaves mass `e^{−200w}` per profile |
| `tℓ−1≤𝒟(t)`, `2(tℓ−1)≤𝒟(t)+1` | by hand (minima at t=2 and t=4, both exactly 0), plus a grid on [0,20] | correct, giving `Δ≤I` and `2Δ≤I+(1−η)` |
| multiplicity bullets of §2 | checked each bound by hand | correct for large w. Proportion `(O(log w))^a/a! = L^{−√log w(1+o(1))}`. The s-count `binom(a+w/ℓ,a)=exp(O(w log log w/√log w))`. Square bullet: C≥40 via Cauchy (C≥29 would do); for 20≤C<40 the direct `XL^{3−C}` bound holds with no Cauchy. τ(Y) moment: the non-M_g reciprocal mass is `O(w^.98)`; the packing into ≤100 blocks is fine since `F≤X^{21}` |
| §3 margins | recomputed numerically (script below) | `.399−.390294=.0087`; the I>1.80 cut gives `.40−.3903=.0097`; distinct c: `.390294+1.40=1.7903<1.80` |
| (3)⟹(2) | minimised over v∈(0,100] on a grid of 10⁶ points | holds with margin `.01185` (the minimum `𝒟(v)+vℓ=.5` is at v=.5; for v≥.9 one has `.9ℓ=.6238`) |
| (7) and `𝒟(.2)>.47` | by hand | `𝒟(.2)=.4781`. The joint no-hit mass `2(1−η)w−o(w)` needs GRH for `∑λ_r`, which the label covers |
| short roots via COVER at ρ=.995, γ=.686 | checked COVER §1–2 hypotheses | `γ<ρℓ=.68968` (slack .0037). COVER needs `C>4.07`, and C≥20 holds. COVER's fixed η→`η=w^{−.02}` only uses `wL^{1−η}=o(L)` and Mertens, both of which survive. The CRT weighting `∏(1+2/r)≤L^{2+o(1)}` times `L^{.68}` j's times `L^{−40}` leaves `XL^{−37}`, not a union bound over the `2^{vw}` e's (correct) |
| level-3 lift algebra (R,G,u,k,x,V′, credit F, debt y) | by hand, plus a replay on 5260 random toy instances with p∈(10⁶,2·10⁶) in the six classes, c<60, j<6, e a random odd squarefree divisor of c, and z a root with 0<z<c | 0 failures of integrality, `k≡3 mod 4`, `0<k<p`, `G∣x`, credit `=F` or debt `=y`. At larger toy sizes only `k<p` fails (66/86), which is a pure scale artifact: the real case has `Gu²≤p^{.2+o(1)}` |
| forced sign | by hand, plus 60 000 random checks | `(−pe/N′)=−(N′/p)` for `e∣c` odd squarefree and `N′=4cj−1` holds with 0 failures. So (B) silently requires `(N′/p)=−1`: half of the j. This is consistent with the F1 screen |
| CHARGE §3 (2) at both new levels | inequalities at the stated sizes | the left sides are `≤p^{.7+o(1)}` and `W>1` holds, so it is fine |

Script (bounded: `ulimit -v 2000000`, `timeout 90`, one process, under 5 s): it ran as `chk2.py` in a fresh `mktemp -d` scratch directory (`/tmp/reachB.*`), via `uv run --offline --no-project --with sympy`. It is not committed: it is trivial and fully described above.

**Not checked:**
* MESH §§2,5 beyond reading. I re-derived the §5 bridge `μ≥L^{−𝒟(2)−o(1)}` but not §2 supply.
* MANY §§2–5, INTERSECT and Hughes internals. Not audited; they are unreviewed (F2).
* COVER §1 proof: I relied on its two prior Opus reviews.
* GRH inputs.
* Priority.
* Any asymptotic replay.

## 2. Substance: attacks and outcomes

**A1. Sufficiency of (A)+(B) (main deduction).** The deduction holds.
1. Each surviving b in `A∖E` picks one tuple. The number of b's whose tuple ends at a bad c is at most `T(Bad)`. Here `T(Bad)` is the (B) exceptions, plus the COVER failures (`XL^{−30}`), plus `v<.2` (7), plus `v>100`, plus `I>1.80`, plus the tails.
2. (5) bounds `T(Bad)` worst-case: it uses no typicality of the arriving set and allows an adversarial choice of tuple. The result is `O(XL^{−.399})`.
3. That is below the b supply `XL^{−.390294−o(1)}`.

The weighted→unweighted step is MESH (4) (a ν-deletion gives a μ lower bound through a single retained profile with `I−Δ=o(1/log w)`). The argument is consistent: (A) is stated in ν-mass and (5) is unweighted.

**A2. Is (5) secretly weighted or profile-prescribed?** No. It only needs an upper bound on the number of squarefree M_g-divisors of `F_g(c)` in a dyad, which is `L^{Δ(t)}` for the c-side profile, together with τ(Y) truncation. The claim "no fixed exponent lost for s" is right: s-multiplicity is `L^{o(1)}` off a superpolynomially rare set. Caveat: the `o(1)` decays extremely slowly. One part is `log log w/√log w` from s, another is `w^{−.1}` from `300/q`. This is ineffective, as already stated.

**A3. Can (B) fail for a structural reason?** I found no obstruction beyond the forced bit `(N′/p)=−1` (A1-table, last row but one).
* A shared M_g prime of `F_g(c)` and `N′` forces `r∣1+64pgj²`, and those primes are deleted (j≤L^{.68}≤L).
* The class `c≡0` is disjoint from the roots of `F_g`.

So in the CRT model the c-profile cell and the `N′` tests are independent at M_g primes. Small and large primes of `N′` add rows of mass `O(w^.98+log w)=o(w)`, which costs `L^{−o(1)}`. Heuristically the Chebyshev form (3) is exactly what a second-moment argument gives (exception fraction `≈1/E[#successes]·L^{.07}`).

**A4. "Unsigned" reading of (B).** (B) fixes no e and no sign beyond one existentially chosen multiplier. That is correct, and it is stronger than what any single-bit estimate gives. The note says so honestly ("(3) is not a consequence here of a single-bit sign estimate").

Debate point: the existential choice over `2^{vw}` values of e is where the content lies. The linear system over F₂ (about w rows, vw columns) is solvable with probability about `2^{−(1−v)w}`. Proving this on a thin cell of density down to `L^{−1.8}`, cut out by the factorisation of `c²+4pg`, is a correlation problem of the kind COSINE §4 "What is missing" describes. REACH moves the difficulty to (B) but does not shrink it. The SIDESTEP lane further moves it to an off-diagonal moment. That is fine as long as the triage stays NULL.

**A5. Vacuous ranges of (B) (improvement, not an error).** By (7), a cell with `𝒟(v)≥.405+o(1)` has at most the allowed number of elements anyway. That covers `v≲.249` and `v≳2.05` (𝒟(.25)=.4034, 𝒟(2.1)=.458). So (B) only has content for v in roughly `(.25, 2.05)`. Stating this would sharpen the target and avoid suggesting that `v` up to 100 matters.

**A6. Onset realism.** (B) and COVER need `⌊.995w⌋` exact M_g primes in `N′`. The M_g mass is about `w−w^.98−log(Cw)`, so `.995w` lies below the mean only once `w^{.02}>200`, i.e. `log log p ≳ 10^{115}`. Below that, (B) asks for a large deviation. This changes nothing asymptotically, but "no effective onset" understates it. One sentence would fix it.

**A7. Constants spot-checks.**
* All margins are positive but thin: `.0037` in γ, `.0087` and `.0097` in the b-budget, `.0119` in (3)⟹(2). They are fixed, so `o(1)` absorbs everything.
* The fixed-partition variant (`h≤10⁻⁴`, `+.0001`) keeps them positive.
* The "Limits" claim (any fixed exponent above `.390294` works with the I≤1.80 cut) is correct.

## 3. Form: required fixes (by location)

* **F1. §0 Label / dependency hygiene.** MESH `dd56f954c`, MANY `889501821` and INTERSECT `23d29bcd8` are **not ancestors** of `454061169`. They sit on unmerged lane branches (`side-agent/z131-mesh`, `-many`, `-intersect`), so the links `MESH.md`, `MANY.md` and `INTERSECT.md` are dead in this tree. Either merge them before or with REACH, or add the branch names to the pins.
* **F2. Stale INTERSECT pin.** INTERSECT was corrected at `92b2e8b0c`, two minutes after REACH, for a local-count error in §3 found by REGISTER at the pinned `23d29bcd8`. That correction says (5) and the `12/r` estimates are unchanged. REACH (through MANY) should repin to `92b2e8b0c`, or state that the correction leaves INTERSECT §1 (1) unchanged. MANY needs the same repin.
* **F3. §0 Label: unreviewed inputs.** MESH, MANY and INTERSECT have no `xreview` files. Write "PROVED relative to **unreviewed** MESH/MANY/INTERSECT" or equivalent, so that a reader can't take (A) or the two-drop count as reviewed.
* **F4. §0 Label: missing or incomplete citations.**
  * COUNT §2 is used for the Stirling step in (7) but is not in the label and has no pin.
  * MESH (4) is proved in MESH §5, so cite MESH §§1,3–5, not §§3–4 plus §1.
  * "the intended SIDESTEP interface" points to a lane note that is not in the tree. Pin `4a6e06976` or drop the reference.
* **F5. §0 Result wording.** "one more weighted sign input" is misleading. (B) is an **unweighted** per-profile exception count with allowance `XL^{−I(t)−.405}`. Say "one profile-conditional sign/split input (B)".
* **F6. Notation clash.**
  * `R` is the dyadic divisor maximum in §2 and the label `4F−1` in §3.
  * `j` is the third-level multiplier in (B), but MESH's `j=⌊hw⌋` is also in force through the cited formulas.

  Rename one of each pair (e.g. `R_max`, and `σ` for the multiplier).
* **F7. (Optional, A5/A6.)** Note that (B) is automatic outside `𝒟(v)<.405`. Add the onset remark: `.995w` is typical only for `w^{.02}>200`.

No change is needed to the Scope, the screens, the triage or the STATUS delta. Review line: after the fixes, this file can be cited as a cross-lab hostile review, ACCEPT-WITH-FIXES.

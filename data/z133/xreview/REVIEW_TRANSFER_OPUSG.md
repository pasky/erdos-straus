# Hostile cross-lab review: z133 TRANSFER at `32a1ba83c` (§0 edits, new §8, §8.1, §9)

Reviewer: Claude Opus (side agent z133-rtransferg). Author: Astra. Object: `git show 32a1ba83c:notes/z133/TRANSFER.md`.
The diff `8d8acef0d..32a1ba83c` touches only this note: §0 is rewritten and §§8, 8.1 and 9 are appended. There are no
scripts or data. Context read: TRANSFER §§1–7 at the same pin; TWODIC §§0, 6–9 at `3fbfd4026`; the GLN `Challenge.lean`
at `.pi/side-agents/campaign-z133/gln/` (SHA-256 `7192667d…1e54b1d`, matching §2); REVIEW_TRANSFER_OPUSE (§7, `db122a638`).

**Verdict: ACCEPT-WITH-FIXES.** I find no mathematical error in §8, §8.1 (taking its inputs as given) or §9. §8 genuinely
strengthens §7: the obstruction now applies to outer actions, not just to point-pushing sections. §9 is a correct
derivation from the GLN clause. The fixes concern labels, dependencies, the stale Review line and three under-specified
steps. **No CLAIMED proof of ES. ES remains open.** §9 is an equivalent reformulation of ES at p conditional on an
unproved GLN clause, with no construction. Nothing here moves STATUS.

## 1. Coverage

| item | how checked | result |
|---|---|---|
| GLN pins: `ProPLawWithCuspsAtEveryPrime` (37205–07), conjunct (37713), `IsGeometricWithCusps`/`IsGroupOfCurve` (36429–44), `HasProType`, `cuspidalInertia` (29694) | read in the local `Challenge.lean`; SHA matches | as quoted; `IsCusp` requires `k⊂V`, so cusps are exactly the geometric ones, as §2 says |
| §8 centralizer in `F_c` = ⟨generator⟩·`Γ_c/Γ_{c+1}`; centre; uniqueness of normalized rep (7) in `F_c` | by hand (leading Lie term; free Lie centralizer of a letter is its line) | correct; central conjugation is trivial, so (7) is unique |
| §8 step 1: one change of marking, unit fixed by `v₂(k/p)≠0`, local marks = seed marks by Kummer injectivity | by hand (z₀ is zero at 2, so every local K equals the seed's) | correct |
| §8 step 2: degree two via `A_ij` determined by K and (7); coboundary zero at 2 | by hand (`A_{0j}=A_{10}=0`, `A_{1j}`, `A_{i0}`, `A_{ij}` from (3),(5)) | correct |
| §8 step 2: degrees `3≤j≤c`, difference cocycle in `Hom(Π^ab,gr_j)` of weight `j−1` | by hand: cocycle identity `δ_{gh}=δ_g·{}^{φ*_g}δ_h`; on odd inertia `(q^{j−1}−q)D(τ)=0`, valid even where the seed is ramified (graded action is cyclotomic); factors through `G_{ℚ,{2,∞}}(2)`, onto which `D₂` surjects | correct; j=2 really must be handled by the K data, as done |
| §8 step 3: `u=h_S^{-1}` in `Π_{c−1}` well defined, cocycle, `u·u*^{-1}` an S-based section with abelian coordinates `K(S−j)−K*(S−j)` | by hand | correct; depth `c−1=d` matches §7 |
| §7 numbers used by §8 | script | `b=4,456,483`, `d=8,912,967`, `c=8,912,968` |
| §7.5 orbit lengths mod `2^18` for `a≡3 mod 8`, b odd | script: a ∈ {3, 11, 19, 12763, 35923}, b ∈ {1, 3, 2^18−1}, all cycles | every cycle length divisible by exactly `2^17` at minimum |
| (14) via `v₂(log a)=2` | script (`v₂(a²−1)=3`) + hand | correct |
| §8.1 formula (15) | script at N=16 | gives 8,912,968, consistent with §7 |
| §8.1 adaptation bullets vs TWODIC §§7.2, 8.1 at `3fbfd4026` | read | marker roots `0,−y,−y/(y+1),p/k,p/(k−p)` are in TWODIC (13); the progression `0,4,…,4m²` works because `d₀∈ker χ` and `Gal(L/ℚ)` has exponent 4; `n=N+2` is the least n making `2^{n−1}>2^N` |
| §9 Step A (finite Kummer support ⇒ section unramified off a finite set in the `−1` splitting) | by hand (`φ(x)=x^q`, leading degree j gives `q^j=q`) | correct and unconditional |
| §9 point-pushing family ⇒ GLN hypotheses, type (0,4) | by hand against the Lean defs | correct (§2 dictionary reused); one base-point gap, F6 |
| §9 calibration: `e=a/b`, algebraicity, `[ℚ(t):ℚ]≤2` via two circles, `b∣v_q(t′)`, odd b-th roots injective on `ℚ₂×`, relabel, monotonicity ⇒ e=1 | by hand, line by line | correct |
| §9 final rigidity via §7.4 | by hand | correct (graded argument needs no good reduction of the seed) |
| §9 ES input/output | by hand ((6), signs, sum in ℚ₂ ⇒ rational identity; converse x≥2) | correct |

Replay: one process, `uv run --offline --no-project python`, `ulimit -v 1000000`, `timeout 45`, scratch
`/tmp/xrev_transferg.h11GVn` (mktemp). It finished in seconds. The script is not committed; the table lists exactly what it
checked.

**Not checked:** §§1–7 beyond what §§8–9 use (reviewed in OPUS, OPUSB, OPUSD, `486399519` and OPUSE). TWODIC §§6–9 at
`3fbfd4026`: I found no dedicated cross-lab review, and I did not audit its uniform tangent and annihilator bounds. The
§2 dictionary details beyond spot-checking the Lean definitions. Literature priority of §9; I found only abstracts.

## 2. §8: the obstruction for arbitrary peripheral outer actions

The argument is clean. Once one global change of marking makes the local actions at 2 literally equal, rigidity on the
filled-in group `Π_c` works for **outer actions**, not only for sections. At degree two the cocycles are forced by the K
data and by vanishing at 2. In degrees `j≥3` the weight `j−1≥2` cocycles die on every odd inertia group and then at 2.
The cusp-S conjugator then becomes a genuine S-based section at depth `c−1`, so §7 applies. I tried three attacks; none
succeeds:

* **Ramified seed at odd q.** The degree-j argument uses only the graded action, which is cyclotomic. Bad reduction of
  the seed is irrelevant.
* **Central ambiguity of `h_S`.** It is killed in `Π_{c−1}`. That is why the corollary needs class `c=d+1` rather than d.
  This is right and not wasteful.
* **Changing the marking.** Any labelled re-identification rescales all K by one unit (homology relation). The unit is
  pinned by `K(w)=κ(k/p)` with `v₂(k/p)∈{2,3}`.

**Consequence for OPUSE F3.** That review asked §0 to say that §7 is *not* an outer-action obstruction. §8 now makes it
one, for the same first characters and local geometry. The scope sentence in the §8 corollary is accurate: this is
not a no-go for other first characters allowed by the zero tests.

§8 inherits OPUSE F1 unrepaired: §7.3 uses TWODIC §5.2–5.3, so the dependency is TWODIC §§1–5 at `be5d0ade6`, not §§1–4
(F2 below).

## 3. §8.1: the conditional transfer to every fixed depth

The three adaptation bullets are each correct at the level I checked (coverage table). The conclusion is a fixed-depth
success through class `m+1` and a failure at the finite class (15), on the same data and at the same p. It is
well-scoped: there is no uniformity in m, and the note says the TWODIC bounds were not re-audited. **However, §0 does not
mention this dependency.** §8.1 rests on TWODIC §§6–9 at `3fbfd4026`, whose own Review line is "none". OPUSE read only
its headings, and OPUSH (`babb4e635`) checked §10 compatibility, not the §§7–9 bounds. The label of §8.1 should therefore
be CONDITIONAL on TWODIC §§6–9, not PROVED.

## 4. §9: the one-place pro-2 section consequence

**Derivation.** This is correct given the clause. In Step A the displacement relative to the `−1` splitting, restricted
to `I_q`, is a homomorphism. Its abelian part is zero by finite support. A leading term in degree `j≥2` satisfies
`q^j x_j=q x_j`, so it vanishes. Step A is unconditional and reusable; it deserves a displayed lemma (F5).

Step B: pulling the point-pushing outer action back along the section gives a type-(0,4) extension. It is unramified
almost everywhere because `s(I_q)=s_{−1}(I_q)` literally and `0,1,∞,−1` have good reduction at odd q. It is geometric at
2 because geometric conjugation does not change the outer action. GLN plus §2 then give `ℙ¹−{0,1,∞,t′}`, `t′∈ℚ`. The
calibration argument is new relative to §4, since there is no mark of known valuation, and it is correct. Two points
make it work. First, the rationality of e comes from a nonzero `v₂` on the rational side. Second, the degree bound comes
from the two circles.

**Sanity and falsifier checks run by the reviewer:**

* **S={2,∞}.** Then `κ₂(t)` and `κ₂(1−t)` must lie in `⟨κ(−1),κ(2)⟩`, which forces `t∈{−1,2,1/2}`, all rational.
  This is consistent.
* **Cuspidal (tangential) rational sections.** Hypothesis 1 excludes them. A tangential section at 0 has
  `κ(1−T₀)=0`, and no `t∈Y(ℚ₂)` matches that. So the theorem does not wrongly claim them as points. This is consistent.
* **Hoshi's nongeometric pro-p sections.** As far as I can tell from abstracts, they concern a proper curve, and they
  are nongeometric already at the local p-adic place. They therefore violate hypothesis 1 and do not refute the GLN
  clause through §9. This is EVIDENCE from abstracts only.
* **S={2,5,∞}: where the content lies.** For every `b∈ℤ₂`, `t=−5^b∈ℚ₂` has `κ₂(t)` and `κ₂(1−t)` in the image of the
  global classes unramified outside {2,5}. The reason is that `1+5^b=2u` and every 2-adic unit u is `±5^{b′}`. So the
  abelian level leaves a one-parameter 2-adic family of candidate t, and the theorem predicts a higher nonabelian
  obstruction for every nonrational b. Since `D₂(2)` surjects onto `G_{ℚ,{2,5,∞}}(2)`, this is equivalent to saying that
  the local point section at `−5^b` does not factor through that quotient at some finite depth. It is a concrete,
  potentially testable consequence of the GLN clause. Worth one sentence in the note as a falsifier (F7).

**ES input/output.** This is correct, but it is an equivalent reformulation under GLN. The three sections *are* three
rational points once GLN is applied. The note says so ("reduces the rank … not the strength"). Its last paragraph
("cannot repair it through all depths") is conditional on GLN, and the text should say so (F4). Without GLN only the
§7/§8-type finite-depth statements are available.

## 5. Required fixes, by location

* **F1. §0 Result.** Put the condition in the sentence itself, not only in the Label line. Suggested wording: "Conditional
  on GLN's `ProPLawWithCuspsAtEveryPrime` for type (0,4), geometrically pro-2 sections of `ℙ¹_ℚ−{0,1,∞}` that are
  geometric at 2 and whose two Kummer classes have finite support come from rational points (§9)." "Finitely ramified"
  is ambiguous: the hypothesis concerns only the two abelian classes, and unramifiedness of the section is derived.
* **F2. §0 Additional results / Label.**
  * Change "TWODIC §§1–4 at `be5d0ade6`" to "§§1–5" (OPUSE F1, still open; §8 inherits it).
  * Add: "§8.1 is CONDITIONAL on TWODIC §§6–9 at `3fbfd4026` (uniform tangent and annihilator bounds, no cross-lab
    review)."
  * Say that §9 uses §7.4 (unconditional) plus the GLN clause.
* **F3. §0 Review line.** "none" is stale. List REVIEW_TRANSFER_OPUS, OPUSB (`7a4c4710b`), OPUSD (`4acf2e0af`), the
  `486399519` review, OPUSE (§7) and this file.
* **F4. §9, last paragraph.** Prefix "Conditional on the theorem," to "a finite-support search … cannot repair it
  through all depths". Without GLN, only §§7–8 give a finite-depth version, for specific data.
* **F5. §9 proof, first paragraph.** Promote Step A to a displayed unconditional lemma. A pro-2 section whose two
  Kummer classes have support in a finite set S is unramified outside `S∪{2}` relative to the `−1` splitting. Also
  reword "the unbounded valuations on the two global classes are *outputs*". The intended meaning is that their
  support is not prescribed in advance; "unbounded" suggests infinite support.
* **F6. §9 Kummer extraction in the family.** No rational section of the family avoids the moving mark, so the §3
  interior base point B is not available over Y. Say which base you use: the tangential point at ∞ or the
  near-∞ point of §5. Alternatively, note that J is independent of the base by the cancellation in (3).
* **F7 (recommended). §9.** Add the S={2,5} family of §4 above as the concrete falsifier of the GLN clause through
  this route. Abelian data alone leave an open 2-adic family, so all the content sits at higher depth.
* *Optional.* In the §8 corollary, write "with `w=k/p` in place of `4/p` in §1", rather than the parenthetical.

## 6. Triage

* **§8 and §8.1: BARRIER-SCOPED.** Update the existing FRONTIER §6 line for the TWODIC/TRANSFER point-pushing
  construction rather than adding a new one. Change "⇏ a point-pushing section" to "⇏ any peripheral outer action with
  the same first characters and dyadic geometry, at class ≈ 8.9·10⁶ (and at a finite class for every TWODIC depth m,
  conditional on TWODIC §§6–9)".
* **§9: NULL/interface.** Use the WAVES line only. Optionally add a pointer in the FRONTIER GLN-interface entry: under
  GLN, ES at p is equivalent to three rank-two dyadic sections.
* **STATUS delta:** none (agree).

**Labels.**
* §8: PROVED relative to the classical inputs, TWODIC §§1–5 at `be5d0ade6` and TRANSFER §7.
* §8.1: CONDITIONAL on TWODIC §§6–9 at `3fbfd4026`.
* §9: CONDITIONAL on `ProPLawWithCuspsAtEveryPrime` (type (0,4)) and the §2 dictionary.

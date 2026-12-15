# z108 cross-lab hostile review R2: COMPLEX final (Opus), 2026-12-15

Targets:
* `6e4b3b828`, which adds R2 §9 together with the credit, Jeřábek and Buss–Johnson edits.
* `dbc4f2829`, which pins the R1 review and fixes the remaining R1 scope and steering text.

Both were read via `git diff 4cfd75957 6e4b3b828` and `git diff 6e4b3b828 dbc4f2829` on `notes/z108/COMPLEX.md`, with no
checkout. The script and data are unchanged since R1. This addendum accompanies my R1 report `REVIEW_COMPLEX_OPUS.md`
(commit `8bfe9acda`). **No CLAIMED ES proof or disproof**: §9 is a single nonstandard model, and ES remains open.

## 0. Verdict

* **R1 fixes (M1–M4, S1–S5): all VERIFIED as applied correctly** (§1 below).
* **§9 (R2 new result): CORRECT relative to its stated inputs.** These are QR75 §§2–5, `notes/z76/QR_TS_BCM.md` §§1–3,
  `LOGIC_PID_INTERVAL_AUDIT.md` §§1–3, `LOGIC_SPLIT_SQUARE_TEST.md` and Pollack Thm 1. I found no gap. There is one SHOULD on
  the letter set in clause 3 (R2-1). There is one MUST on triage and the STATUS wording (R2-2), which is a matter of wording
  rather than mathematics.
* **Review line.** This addendum covers §9 at `6e4b3b828`; §9 is unchanged in `dbc4f2829`. Update the §0 line "§9 … separate
  review pending" to cite this file.

## 1. Verification of the R1 amendments

| R1 item | where | check |
|---|---|---|
| M1: Yamamoto / ET credit | §2 "Credit" | **OK.** Yamamoto §2 Lemma 4 and Thm 2 exist as cited (OCR `sources/o101/yamamoto-1965-kyushu.ocr.txt` lines 211, 235: "the union S … does not contain" squares). ET Prop. 1.6 and its §4 proof are as in R1. The "extends A2" phrasing was replaced by "extra bookkeeping … fixed-call factor exit". |
| M2: Jeřábek Thm 3.5, Lemma 3.2(i) | §2 | **OK.** (5) is now credited to Thm 3.5. The edit that allows 0 in the range (dropping his `x↦x` branch) is harmless: the domain is `3(n−1)/2>n` for `n≥5`, and a nonunit `t<n` gives a proper gcd. `F⇒M` is credited to Lemma 3.2(i), and WeakFacRoot to the same lemma plus the remark after Lemma 3.11. I checked both against the arXiv HTML text read in R1. |
| M3: Buss–Johnson | §7 | **OK**, and honestly scoped: "that displayed theorem is specifically for PPA". |
| M4: scope of `M⇏F` | §1 "Scope of (3)", §0 Result | **OK and correct.** If `J` is interpreted as squareness at primes, `F` holds trivially at primes and has the factor exit at composites. `F⇏N` survives that interpretation. |
| S1: label | §0 | **OK.** "§§4–5 PROVED internally, one cross-lab review at logic level" accurately reflects R1. |
| S2: order fixed first | §4 Labels | **OK.** Matches QR75 §4 ("fix each edge order and compatible real closures before marking"). |
| S3: root pivots in (a) | new paragraph after (a2) | **OK.** The prefix pivots `f/c′` exclude the primes of `c′`, so `f/(cl)` cannot coincide with them. The tail rule handles the normalized pivot because it is an `l`-unit. This is exactly the case analysis I had checked privately. |
| S4: split (a) | (a1)/(a2) | **OK.** This is a pure restructuring. The text is otherwise identical, which I checked by diff. |
| S5: trivial certificate | §5 | **OK.** For `u=1`, `d_ext=4vC−p=v+1`, `t=v`, `r=1` (re-derived in R1). |
| §4 ADD comparison | §4 opening | **Accurate.** `ADD.md` at `f648c888b`, §3 steps 1–2 (one special split `ℓ`, exact `v_ℓ(f)=1`, fresh `m≡3 (4)`) and §3 "Shift collision" (varying `u`, with square marks, tuples and forbidden sums) match the description. There is no priority issue within the same wave. |
| §8 description of R1 replay | §8 | **Accurate.** |
| Review-map summary of R1 | §0 | **Accurate.** It does not overstate my §4 verdict. |

## 2. §9: claim-by-claim

**Clause 1 (ES-failing primes in every infinite interval and every primitive unit-square class).** **CORRECT, rel. inputs.**
* `P=a+√b·z` with `1<z<2` lies in `(a+√b,a+2√b)⊂(a,a+b)`. It is a free line, so its transcendence and the bounded part ℚ
  follow from the z73 interval argument.
* The auxiliary `Z` with `P=Z²` is a dominant parametrization of a fresh line. This is legitimate.
* Square-unit marks force `χ_P|ℚ*=0`, which is consistent with `P≡1 (8)`. Nontriviality lines still give `N` at `P`.
* The §9.2 reordering descends through the later edges to `A[P]`. It then treats each earlier edge as `A₀[P]→A₁[P]` over
  `Frac(A₀)(P)`. I checked each fibre type:
  * lines, rows and roots are polynomial in the fibre coordinate;
  * spheres use the rank-4 graded cone;
  * TS circles use `x²+y²`, which is irreducible over an ordered field.
* Contraction holds coefficientwise. The degree-at-infinity residue leaves exactly the reciprocals with constant
  denominators. Positivity in the unchanged field order then kills the remaining positive terms.
* The final step is integrality at the square-unit marks of `P`, which gives a primitive square class modulo the coefficient
  denominator. `LOGIC_SPLIT_SQUARE_TEST` then excludes this, exactly as in QR75 §5.
* Clause 1 alone is the z74 interval theorem. The note says so and claims only the joint package.

**Clause 2 (`(GT)` at every prime `p≡1 (4)`, with `d` in every infinite subinterval of `(0,p)`).** **CORRECT.**
* *Ordinary p.* Pollack Thm 1 (checked in the PDF: a prime QNR `q≡3 (4)`, `q<p`, for every prime `p≥5`) gives `d`.
  Then `(x/d)=(p/d)=(d/p)=−1` for `x=(p+d)/4`. A prime factor `t|x` with `(t/d)=−1` gives `(−t/d)=1`.
* *Infinite p.* The negative-letter line gives `t∈(h^{1/3},2h^{1/3})`, with `χ_p(t)=1` free on the fresh class in
  `κ_p(t)` (QR75 §2 vertical freedom). The level line gives `d=l+4√(ht)z′∈(l,l+8√(ht))⊂(l,l+h)` because `h/t` is infinite.
  Further, `d≡3 (4)` and `d≡−p (4t)`, and law (1) gives `J(−t,d)=1`, so `F` gives the root.
* `d` is primitive linear in the free `u`, hence prime. It is a unit at every mark once `p` is normalized and `t` integral,
  so it is normalized. The forbidden residues of `u` at an odd `l` are `0` and `p/(4t)`, so at least one residue remains;
  at 2 there are none.
* Requests run over all associates, so no knowledge of the normalized `p` is needed in advance.

**Clause 3 (prescribed `t`; no signed letter product is `−1` at the selected level).** **CORRECT.**
* `A[u]/(4tu−p)≅A[p/(4t)]⊂Frac(A)`, so the residue field at the line stage is the ordered field `Frac(A_old)`. Every
  positive old element and `u↦p/(4t)` is positive there.
* Residue fields inject along later edges (QR75 permanence), and the final quotient at the normalized `d` is their union.
  Hence no product with ordinary signed exponents equals `−1`.
* Independence of `t` and `u` follows from the `p`-valuation, as written.
* The remark that in `𝔽_d` with `d≡3 (4)` a nonsquare's cyclic group contains `−1` is correct. My replay confirms that every
  ordinary `(GT)` instance tested has `−1∈⟨t⟩`, so the miss is necessarily nonstandard.

**§9.3.**
* *Bullet 1 (prescribed `t`, `t^L≤p`).* **CORRECT.** In ℕ use Linnik with an absolute exponent `L₀<L` together with law (1).
  In the model use `(0,p)`, with `p/t≥t^{L−1}` infinite, or `p/t` infinite when `t` is standard.
* *Bullet 2 (GRH_q, `t^j,d^j<p`).* **CORRECT.** Bach gives `a<2ln²p` with `(a/p)=−1`, and some prime factor of `a` is
  negative. Linnik is unconditional. In the model take `h=⌊p^{1/(2j)}⌋` from IOpen (integer parts of the real closure).
  Then `t³<8h` and `d<h`, giving `t^j,d^j<p`.
* *F1–F4.* Fine.

## 3. Issues

**R2-1 (SHOULD, clause 3 letter set).** The clause says "no product of the positive prime factors of `px`" is `−1`. A Type I
(one-multiple) solution with denominator `x=(p+d)/4` would give `−1≡p²/(4ck²)` with `c,k|x`. This involves the factor `4`,
and 2 is not a factor of `px` in general. The **proof** already covers this case, since every positive rational is positive
in the old ordered field. It also covers the Type II case `a/b≡−1`. *Proposed fix:* enlarge the letter set to "positive
prime factors of `px` and all ordinary primes". Then state the corollary the proof gives: **at the selected level no ES
triple at `p` has a denominator equal to `(p+d)/4`.** This makes precise the note's "weaker than full payment even at a fixed
4 window". It is not a new claim beyond the proof.

**R2-2 (MUST, triage and STATUS wording).**
* *What is not new.* The model is z76's, and the interval and class clause is z74's (in a weaker base).
* *What is new.* Only the joint package, plus `(GT)` passing at every prime together with the prescribed-letter level.
  This is a strengthening that **replaces** STATUS row 144 ("Unified QR + TS + Lag + Dirichlet + L(D) PID (z76,
  Opus-reviewed)"). Following AGENTS §3, classify it as RECORD (row replacement) rather than HEADLINE.
* *Problems with the proposed text.*
  * It drops the z76 provenance and the review state.
  * It does not define "bounded genus test", which a reader of STATUS cannot decode.
  * It omits FacRoot, which carries the `F` part.
* *Proposed replacement:*

> * **Unified QR + TS + Lag + Dirichlet + L(D) PID (z76 Opus-reviewed; strengthened z108, Opus-reviewed):** one external IOpen PID with internal Dirichlet, Lag, L(D), FacRoot, full prime QR (both supplements) and universal TS has ES-failing primes in every interval `(a,a+b)`, `a≥1`, `b` infinite, in every standard primitive unit-square class (so eventual ES fails). Yet every prime `p≡1 (4)` passes the bounded genus test: primes `d<p`, `t` and `u>0` with `p+d=4tu` and `−t` a square mod `d` (`notes/z76/QR_TS_BCM.md`; `notes/z108/COMPLEX.md` §9, rel. z75–76 and Pollack Thm 1).

**Not covered by this addendum (taken as given).**
* The z76 circle control lemma, Gaussian normalization, and the duplicated-prefix argument. I did not re-verify the claim
  that the extra line tests survive under the circle-rotation isomorphism; I accept it as stated.
* Shepherdson integer parts in IOpen.
* §4–5 at referee depth (unchanged from R1).
* ADD's own proofs.

## 4. Replays (ordinary side; models are not finitely testable)

`data/z108/xreview/REVIEW_COMPLEX_OPUS_R2_replay.{py,txt}` (standard library, under 1 s):
* For all 12,980 primes `p≡1 (4)` up to `3·10⁵`, the Pollack route to `(GT)` succeeds. In each case `−1∈⟨t⟩ mod d`, which
  is the converse direction: at ordinary levels the clause-3 miss is impossible.
* For `p>1000`, the least negative prime `t` and the least prime `d≡−p (4t)` satisfy `max log max(t,d)/log p = 0.58`
  (at `p=1129`, `t=11`, `d=59`). This is consistent with §9.3. It is EVIDENCE only.
* The R1 replays are unchanged, since the script and data were not modified after `4cfd75957`.

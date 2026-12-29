# Hostile cross-lab review (Opus): z131 INTERSECT local repair at `92b2e8b0c`

Reviewed: `git show 92b2e8b0c:notes/z131/INTERSECT.md` (whole note read) and `git diff 23d29bcd8..92b2e8b0c`, which touches only
`notes/z131/INTERSECT.md` §3 (two paragraphs; no scripts or data in the lane diff). Context checked: Hughes text
(`campaign-z131/h.txt`) pp. 24 (4.1)–(4.2) and pp. 31–33 (Lemma 31, (8.2)–(8.4), primitivity); REGISTER `bb6b9af85` §3
(the source of the observation, on `side-agent/z131-register`). Upstream Hughes/WIDE/CORREL machinery was **not** re-derived (per brief).

**Verdict: ACCEPT-WITH-FIXES** (form only; the mathematical repair is correct and propagates). **Triage:** NULL for STATUS,
as the note says. The repair is a lane-internal correction: no master file quotes INTERSECT
(`git grep INTERSECT 92b2e8b0c -- STATUS.md WAVES.md FRONTIER.md`: no hit), so no §5 consistency duty is triggered.

## 1. What was wrong at `23d29bcd8` and whether the repair fixes it

Notation: `P=(Dbm,k′)=gEz`, `Q=(Dam′,k)=gEz′`, `t=P₁Q₂/(Db)=mk`, `t′=Q₁P₂/(Da)=m′k′`, `δ=det(P,Q)=D(bt−at′)=Dν(a−b)`
(checked from `mk+ν=ah`, `m′k′+ν=bh`, and in the model from Lemma 31(ii): `det(gEz,gEz′)=−ν det(z,z′)=−νD(b−a)`).
At a marked prime r: `D,a,b` are band products and r is outside the bands, `r≥L^{10⁹}>|ν|`, so `D,a,b,ν` are units.

Old claim: "probability at a specified nonzero value is `r/(r²−1)`" whenever `δ≠0`. **False**: the count is
`#{P₁≠0, Q₂=DbC/P₁, P₂Q₁=DbC−δ}` and `DbC−δ=D[b(C+ν)−aν]=D·a·t′`, which vanishes exactly when `t′=0`; then `(P₂,Q₁)` has
`2r−1`, not `r−1`, solutions. The old "Mean" paragraph treated only simultaneous-hit classes (9 per r) as exceptional, so on
the `t′=0` classes its claimed `O(1/r²)` variation was wrong (actual `≍1/r`). Replayed numerically (§3 below): with the old
9-class exceptional set, `max r²·TV` over non-exceptional edges grows like `≈2.5r` (9.7, 19.8, 27.2 at r=5,7,11).

New text, checked line by line:

| claim (new §3) | check |
|---|---|
| `δ≠0`: (P,Q) uniform on the `r(r²−1)` matrices of determinant δ | ✓ `[P Q]=g[Ez Ez′]`, `[Ez Ez′]` invertible mod r, `g` uniform in SL₂; #det-δ matrices = `|GL₂|/(r−1)=r(r²−1)` |
| `r−1` choices of `P₁`, `Q₂=DbC/P₁`, `P₂Q₁=D[b(C+ν)−aν]` | ✓ (C≠0 forces P₁,Q₂ units) |
| `(r−1)²` vs `(r−1)(2r−1)`; RHS=0 ⇔ `t′=0` | ✓; exact probabilities `(r−1)/(r(r+1))=1/r+O(r⁻²)` and `(2r−1)/(r(r+1))<2/r` |
| `r|a−b`: Q fixed nonzero multiple of uniform nonzero P, prob `1/(r+1)` per nonzero mark | ✓, **but** uses an unstated fact: `z≡hz′` with `h≢0 (mod r)`, true because model positions are primitive (Hughes p. 24, `Z` primitive; raw positions primitive by p. 32). Then also `t=t′` identically. |
| t′ by interchanging P,Q and a,b | ✓ (`P₁Q₂=D[a(C′+ν)−bν]=Db·t`, zero ⇔ `t=0`) |
| union bound `12/r` incl. exceptional edges | ✓ (6 marks × `2/r`; actually at most one mark per side can be in the `2/r` case) |
| exceptional: `b(C+ν)=a(C′+ν)`, `C,C′∈marks∪{0}`, not both 0; ≤15 classes | ✓ `C+ν≠0` by hypothesis on marks and `ν≠0` for zero ⇒ each pair fixes one class of b (resp. a); `4²−1=15` |
| covers simultaneous hits and both one-point exceptional cases | ✓, and **also** the `r|a−b` edges: there `t=t′`, so simultaneous hits have probability `≍1/r`; these edges are the class `b≡a` produced by any pair `(C,C)` — covered, but only implicitly (fix 2) |
| outside: one-point `1/r+O(r⁻²)`, no simultaneous hit, model mass `≤9/r²` ⇒ TV `O(r⁻²)` | ✓ (cells: 9 joint cells `1/r²` each, 6 single cells `≈1/r²`, blank `≈3/r²`; limit `TV≈9/r²`, matches replay) |
| exceptional classes: TV `O(1/r)` by hit bound; Schur weight `≪2^K(1/r+1/Y)` | ✓ `≤15(3Y/r+1)` integers b in `[Y,4Y]`, weight `≪2^K/Y` each, ≤16 positions; class depends only on `a,b mod r`, not on position |
| (4): `≪2^K∑_r(r⁻²+1/(Yr))≪L^{−10⁸}` | ✓ via product-law TV (observations independent across r since the `g_r` are) |
| "zero is not a mark, so (5) and 12/r unchanged" | ✓ (5) is a count of solutions of mark congruences, never uses `t′=0` |

**Propagation.** Every other use of the local law needs only the *upper* bound `12/r`, which held before and after:
§4.1 (`12/r`, `48/r`, (7), the common-active-set add-back `O(L^96 B L^{−10⁹})`, truncated-mean vs `𝔼H` by independence),
§4.2 (`12j/r` per path, `𝔼4000^N≤exp(4000·48Rw)`), §5 (model positive majorant). The *exact* one-point law (to `O(r⁻²)`) is
used only in the Mean estimate (4), which is the repaired paragraph. Six extra classes per r leave (4) unchanged. So the
marked probability is now correct in every degenerate case (`t′=0`, `t=0`, `r|a−b`, simultaneous) and the correction reaches
every argument that depends on it. Arithmetic in §4.2 rechecked: `(9/1000)^B exp(1.92·10⁵Rw)=exp(Rw(10⁸ ln .009+1.92·10⁵))
≈exp(−4.7·10⁸Rw)≤L^{−10⁷R}` ✓; §5 modulus cost `B·L/exp(w^.98)=o(L/w²)` ✓; §1 example marks distinct and satisfy
`C(C+ν)≠0` after the stated exclusions (`r∤4pg₀`, `r∤us`) ✓.

## 2. Required fixes (all minor, form)

1. **§3, first paragraph, "corrected after REGISTER's observation at `23d29bcd8`":** ambiguous/dangling. `23d29bcd8` is the
   INTERSECT commit, and REGISTER is not in the tree at `92b2e8b0c` (it is `bb6b9af85` on `side-agent/z131-register`).
   Write e.g. "the count of `23d29bcd8` was wrong when `t′=0`; observed in REGISTER `bb6b9af85` §3".
2. **§3, r|a−b sentence and Mean paragraph:** state why `P≠0` (`z≡hz′`, `h≢0` by primitivity of z, Hughes p. 24) and that
   then `t=t′`, so these edges are exceptional (class `b≡a` from pairs `(C,C)`). Also note `ν,D,a,b` are units mod r.
3. **§0 Review line** still says "none" after an error was found and fixed: record "local count corrected `92b2e8b0c` after
   REGISTER; Opus review `data/z131/xreview/REVIEW_INTERSECT_OPUSE.md` (§3 repair only)".
4. **§0 Label dependencies:** WIDE `643c46606` (and so `[WIDE](WIDE.md)`) is not an ancestor of `92b2e8b0c` (lives on
   `side-agent/z131-wide`; REGISTER cites a later WIDE `a772426e7`). The relative-PROVED label inherits WIDE's unmerged,
   separately reviewed status; say so, and pin one WIDE revision consistently with REGISTER before export.
5. Optional: give the exact probabilities `(r−1)/(r(r+1))`, `(2r−1)/(r(r+1))` in place of "`1/r+O(1/r²)`" / "bounded by `2/r`".

Not required: no change to (1), (4)–(8), scope, label strength or triage.

## 3. Independent replay (exact, brute force)

Script: enumerate SL₂(𝔽_r), set `z′=(1,0)`, `z=(z₁, D(a−b))` with several `z₁` (z≢0), `P=gEz`, `Q=gEz′`; assert
`det(P,Q)=Dν(a−b)` and `b(t+ν)=a(t′+ν)`; assert the note's one-point count for every nonzero C (three branches); for every mark
set of size 1–3 with `C(C+ν)≠0`, compute exact TV between the joint mark observation `(t-mark|blank, t′-mark|blank)` and the
independent-uniform model, and the hit probability. Rational arithmetic (`fractions`). `uv run --offline --no-project`,
`ulimit -v 1000000`, `timeout 90`, scratch `mktemp -d` (`/tmp/xrev_intersect.LCoZ4t/local*.py`), one process, < 10 s each.

| r | coverage | max r²·TV non-exc (new 15-class rule) | max r·TV exc | max r·P(hit) | max #classes |
|---|---|---|---|---|---|
| 5 | all ν,D,a,b; 4928 cases | 2.33 | 3.60 | 4.33 | 4 |
| 7 | all ν,D,a,b; 91800 cases | 4.00 | 4.29 | 6.25 | 6 |
| 11 | ν∈{1,4}, D∈{1,3}, all a,b; 149640 cases | 9.00 | 4.91 | 6.83 | 10 |

All count assertions passed (including `t′=0` and `r|a−b`). Old 9-class rule (zero not allowed in pairs): max r²·TV
non-exceptional = 9.67, 19.75, 27.17 — confirms the gap at `23d29bcd8` and that the new class set closes it.

**Not checked:** Hughes §§4–9 internals and their adaptation (WIDE §§2,7, CORREL), the §2 uniformity bullets, Lemma 25/27
lifts, the frame-lift description in §4.1, the (8.8)–(8.12) transfer, GRH inputs; r beyond 11 (the counts are exact algebra,
so small-r replay suffices for the formulas; the `O(·)` constants are asymptotic statements checked by hand above).

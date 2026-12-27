# SPLICE — simultaneous cuts at one common odd winding

## 0. Checkpoint

Result: There is a candidate sparse-label obstruction to extracting winding one even by *arbitrarily many* positive cuts from the actual z116 §19.7 supply, and a matching converse when the anchor digits pay.
Label: Assessment (work in progress)
Scope: Based Type II; not a claim about ES or about arbitrary changes of labels.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

Notation: `EISEN` = `notes/z114/EISEN.md`, `MINWIND` = `notes/z115/MINWIND.md`, `WINDSEMI` = `notes/z116/WINDSEMI.md`.

| Screen | Approach |
|---|---|
| F1 odd squares | The χ cover must be connected (odd turns). |
| F2 8/131, 8/241 | 131 outside; at 241 the decoder uses 4, not the extra even multiplier. |
| F3 4545 | Odd turns do not pay; the supply theorem uses the prime geometry. |
| F4 restricted | Use all Type II labels, not just ★. |

## 1. Working construction (to verify)

By EL–Tao counting (`POINTWISE_MORDELL17B.md` Lemma 2.1), at most `p^(2/5+o(1))` labels can occur on a bounded or polylogarithmic number of first f-B letters of a winding-one return, also with reversal and Fricke. Forbid all of these *whole slits* on the middle paths in `WINDSEMI` §19.7; their total μ is negligible on every relevant distance cut. On both g anchor arms prescribe first digits `(J,1)` with `J≪log p`. The original arms contain no f-B; swapped ones have bounded negative-CF digits after the first. A supplied positive splice, even with asynchronous cuts and no overlap check, inherits every f-B label (bottom row before the letter, projectively mod p).

Prune anchors with a dangerous label of height `>p^.36`: there should be only `p^(2/5+1−.72+o(1))` via cylinder spacing. At smaller heights adjacent projective labels lift to exactly adjacent *rational* directions. Thus the f-B length in a putative winding-one output is polylog, and so is the other interior length by interchange. Its smaller outer letter on each side must then be `J` by rational uniqueness at scale `√p` times polylog; the second B marker is absent by the second digit 1. This would give `4J−1 | 4p+1`, avoidable by choice of J. Conversely if this divisibility holds one should be able to splice the two arms exactly, paying Type II. This distinguishes compatible turns from mere supply. Next: prove the razor with all chart/height conventions checked, including the converse, then push actual downward splice beyond the terminal obstruction.

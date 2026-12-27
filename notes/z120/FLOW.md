# FLOW — pricing a long fan excursion at its two ends

## 0. Checkpoint

Result: Testing a cut argument that deletes entire directed cusp excursions rather than individual small increments.
Label: Assessment (work in progress)
Scope: Based paired-positive cone at a prescribed prime p≡1 (4). Winding one (full Type II) is open. No ES proof.
Review: none
Triage: NULL pending verification
STATUS delta: none

References: `EISEN` = `notes/z114/EISEN.md` §§5–6,8,10–13; `MINWIND` = `notes/z115/MINWIND.md` §§1,5,8–9; `WINDSEMI` = `notes/z116/WINDSEMI.md` §§8–10,19. Work in their χ cover. D is total switch distance from O₊, including the initial letters; L=D(O₋)=4 times minimum odd winding.

| Screen | Check |
|---|---|
| F1 odd square | The Jacobi sheet character is trivial there. The connected signed cover and the expansion used for it are essential. |
| F2 8/131, 8/241 | 131 outside the prime class; at 241 the θ-cone decoder at one would use the two width-two shears, with no control of the extra even multiplier for 8. |
| F3 4545 | Prime-level lattice and cusp hypotheses not assumed at composites; even an actual odd winding 3 does not pay there (`EISEN` §9). |
| F4 restricted | No restriction to (★) or II₁. In particular at 3361 an unbased winding-one packet need not pay, and the 14 (★) zeros have actual Type II contacts (`MINWIND` §6, `EISEN` §9). |

## 1. Route under test

The high-genus quotient is not a disk. Even upstairs a common interior cell of two positive paths of the same degree need not give a shorter one: exchanging suffixes conserves the sum of degrees, and the change is the **signed** period of the difference of the two prefixes. A common cell of paths with the same lifted period there gives no saving. Bounded-trace differences can be uniformly inert (`MINWIND` §9). The immediate question is how much of a cut can be forced to turn over locally instead of traversing a very long cusp grid.

Write U on the simultaneous slits as the sum of two signed log cusp heights. At a crossing it is log(a/d) in `WINDSEMI` §19 notation. Aim to interpolate with 1-Lipschitz heights on both surfaces, signed by slit orientation, exactly Busemann in the high cusps. In an overlap of opposite-sign deep cusp charts z and −H/z (after translations), a level is then a semicircle |z|²=H r. These curves route real dual flow all the way through the center, joining the **two** interlacing orders of one grid. The desired deletion costs inverse radius per compact endpoint, not inverse radius per occupied interior segment. Test this against compact Schreier comparisons with a small-product exception (cf. `EISEN` §12), including widely unbalanced height ratios. No inference to winding one from a sublinear bound.

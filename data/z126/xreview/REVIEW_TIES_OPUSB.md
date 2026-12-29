# Hostile cross-model review: z126 TIES §§5–8 and all finite claims (Opus B)

Reviewer: Claude Opus (author lab: GPT/Astra). Target: `notes/z126/TIES.md`, `scripts/z126_ties.py` at `092b7292a`
(diff `c284767f2..092b7292a`: only these two files). §§1–4 are reviewed separately. Here I check them only where §§5–8 use them.

**Verdict: ACCEPT-WITH-FIXES** for §§5–8 and the finite controls. I found no mathematical error. Every finite claim replays,
and the main algebra of §§5–6 checks line by line. The fixes concern interpretation (base rates), how the trap prime was
chosen, an existence claim in §5 that nothing realizes, dangling lane pointers, and header form. No proof or disproof of ES is
claimed, and none is implied. **Triage: NULL (§§5–6 structural) + METHOD-CX (§7 trap); STATUS delta: none** (I agree).

## 1. Replay

Scratch directory `mktemp -d` → `/tmp/ties_opusb.4RjD`, one process, `ulimit -v 680000`, `timeout ≤ 90`, uv.
* The author script `scripts/z126_ties.py` passes in 8.3 s. It printed: `prefixes 1529 [1,16,764,446,42,40,38,38,40,36,32,24,12]`,
  join records `{0:272,1:408,2:552}`, pairs 12, `labels 258`, 16 labels ≡3 (4), 19 crossed ends, 44 literal gaps, and only 31
  wins. Every number quoted in §7 matches.
* I recomputed the chart independently as the explicit product `(JgJ)⁻¹ D f` (my own matrix code, not `chart()`). All 3 §7 pairs
  give `D`. All three §5 arms at 3529 give `[−71,118;8,−63]`.
* **Join-routine completeness (new).** I took every word of the two inputs (the 12 §7 words and the 4545 inputs with their symmetry
  images). For each, I took every decomposition into a left prefix, a middle of 2–4 runs (≥1 per tape) and a right prefix: 2292
  decompositions at 9627601 and 1434 at 4545. I fed each to the author's `additional()` plus the join test, and checked that it
  recovers the original word. **0 misses.** This tests the necessary conditions in gap 0, 1 and 2 (both 3+1 and 2+2 splits) on
  real data. It uses the author's `state` and `additional`, so it is a self-consistency test and not a second engine. Scaled
  prefixes were not tested this way.
* **4545 winding-one absence (independent engine).** I solved the 2×2 return equation for `f=(x,y,z)`, `g=(x′,y′,z′)` directly:
  `yz=x′y′`, `xy=y′z′`, `n y′=4xyz−x−z`, hence `y′ | y·gcd(x,z)` and `4·lcm(x,z) ≤ n+(x+z)/g`. The search is exhaustive with
  `x,z ≤ n/2`. Result: **0 formal winding-one returns at 4545** (sanity check: 18 at 3529). This confirms the F3 replay by a
  different route. Caveat: the looser divisor criterion (`a,b|M` separately, `k|a+b`) has **21** hit levels M at 4545. The
  coprime-tuple form `ab|M` is essential for composites (the gcd of M with n can exceed 1). The note's "full tuple criterion" is
  right, but it should say why `ab|M` and not `a,b|M` is the formal one (see F7).
* §7 arithmetic by hand and by script. `E=4·16·150480−p=3119`. `Q=3071`. `q=3135`, `x=784=uv` (k=1), `h=3055`, `W+a=3072`.
  `S=768+48·3119=150480`. `Z=6191`. `δ=1520` equals the second difference of `w=(768,16,784)` along H–T. `α+β=6190=2D₀`.
  `αβ+2uδ=p`. **(13) evaluates to exactly 1 at pair 1** with `X=3=N`, `Y≈6.34≤2m=8`. (14): `18240 > 12395.7`. The first-family
  formula `p=(4L−1)²+(16L−3)u` at `u=16,i=48` gives 9627601. `p+7≡0 (248)` and `1+62≡0 (7)`: the global minimum is one.
  `239=4·18·133720−p`, `3343·40=133720`, `239·14=3346`. Gap 31: `85961·28=M`, `31·2773=85963`, `p≡24 (31)`, `7|M`.
* §5 at 3529 by hand. `E=71`, `S=225`, `U=75`, `x=4`, `h=55`, `ℓ=1`, `W=224`, `Z=119`, `M=912`, `12|M`, `16|M`,
  `16+12p=119·356`. The arms' shapes match (3) and (6).

## 2. Line-by-line checks of §§5–6

* **(15).** On a T edge, `p+Z=(q+1)(h+1)+4ux`, so `M=uv(h+1)+ux`. On an H edge, `M=L(E+1)+us`, using `4L+E=q+h+1` from (8).
  Both are correct. `w|B` gives `w|M`. Z≡3 (4) and Z<p are correct.
* **(16).** I substituted both identities: `1/M+(a+tb)/(pMc)=(p+Z)/(pM)=4/p`. Correct, and labelled honestly as the ordinary
  window criterion.
* **(18) and its case split.** I re-derived δ, α and β from (8) with `s=L/j`, `x=(L+u)/k`. The terms dropped in passing from
  (13) to (18) all have the right sign. Monotonicity holds (coefficients `1−1/N` and `1+1/N`). The table checks: (1,1) fails only
  at N=9. (2,1) passes only at N=5 (equality at N=7). (1,2) fails everywhere. (3,1) fails, with equality at N=5. The dominance
  argument covers all other (j,k).
* **The j=2 analysis.** The bounds `X>21/5` and `Y>5` hold. The "prepend a 2 adds 1" rule is verified: `X(2,rest)=X(rest)+1`.
  A digit ≥4 at position a gives `X≤a+1/2`. The exact last-digit values `X=4+1/(c−1)` and `Y=5+1/(c−1)` hold, and both
  exceptional at once gives `1.558>1.5`. I expanded (13) symbolically in both cases: `L(b−5)+u(40b+8)=10b+2` and
  `−4L+u(42b+6)=10b+2`. Both match the note. The (i,u) list and the factors `269·3041`, `17·205649`, `17·849593` check.
* **(17) is non-vacuous (new data).** I enumerated b<400 odd, `u|(5b+1)/2`, L even and E≡3 (4): 292 candidates. For each I
  solved the free power w and tested the return equation. **All 292 are actual formal returns.** Prime instances include
  944233 (b=3, u=8, i=32) and 246637. At p=944233 I built the full two-edge path and verified all three words:
  `(8,33,1,1,1,1,1450);(29536,1,1,1,1,2,163)`, its H image `(1846,1,1,1,1,1,1450);(128,3,1,1,1,2,163)` and its T image
  `(896,1,1,1,1450);(264,1,1,1,1,1,1,2,163)`. Here x=264=L+u and h=887. So both §6 shapes occur at primes: the first family
  at 9627601, the second at 944233. At 944233 the T offset 887 already pays Type I.
* **Interfaces to §§1–4.** §§5–6 use (8), (11), (12), (13) and the 2⌊√r⌋ bound. On the instances above they check
  numerically. I did not re-derive (13) from TILT (2) in general. The 292/292 realization of (17) is strong indirect support
  that (13) and (8) are mutually consistent.

## 3. Required fixes

* **F1 (§0 Result; §5 "increment").** "a common, new two-type window" overstates the result. (16) works at *any* k≡3 (4). The
  only increment is that the junction supplies Z together with divisors `w_i`, `B_i` of M. Nothing makes those divisors
  pay. Add a base rate. At 3529, 11 of the 100 k<400 pay, and **k=7 already pays**; Z=119 is only the 7th paying offset. So the
  "Actual Type I change" shows only that the construction is non-vacuous, not that Z is productive.
* **F2 (§7; §0 last clause).** Add a null-model calibration and disclose how p was chosen. At p=9627601, **80 of the 5000**
  k<2·10⁴ pay (1.6%), concentrated at very small k (7, 11, 15, 19, 27, 31, …). Near 5·10⁵ and 1.8·10⁶ the count is **0 of
  2000**. The ~40 offsets tested in §7 are mostly ≥3000, so "all windows miss" is the *expected* outcome under the base rate.
  It is not evidence of a structural trap. Likewise, the "break" at 31=2u−1 just falls in the dense small-k regime. Also state
  how 9627601 and the triple were found (search space, number of candidates). The five junction offsets miss for 245 of the
  363 first-family primes with u≤40 and i<200, so that part is not rare. Earlier data already list q1=31 for this p:
  `data/z53/lit/invwin_2e6_1e7.tsv`, `data/z59/mspf/primes_M_1e7.txt`.
* **F3 (§5 realization).** The claim that the three arms have a common directed completion rests on EISEN §8 (strong
  connectivity) plus the "open overlap" tile check. Neither is machine-checked. The H and T arms are partial-run prefixes with
  negative last labels (−63 and −71), so the TILT state engine cannot process them; only chart equality is verified. My
  bounded searches found no completion of `(4,4);(225)` (d=118, x=71, y=63). They covered right prefixes of depth ≤4 with
  labels ≤4p, and depth ≤3 with labels ≤40p, with gap ≤2. Any realizing return is therefore long. Either exhibit one or say
  "existence via EISEN §8, not exhibited".
* **F4 (F3 screen row; §7).** "MIN lane" and "CONTROL test" point to notes that are **not in the tree** at `092b7292a` (only
  `notes/z126/TIES.md` exists). Add file pointers when those notes land, or state the provenance of the 4545 inputs and of the
  adjacent-gap menu.
* **F5 (header).** `Triage: METHOD-CX / structural descent lemma` is not an AGENTS class. Use `NULL (structural) +
  METHOD-CX (§7)`. Update `Review:`. The Label line should state that the §5 realization (F3) and §7 are EVIDENCE.
* **F6 (§6).** b=1 in (17) is vacuous because L is odd while j=2 needs L even. Say b≥3, or "L even". Add the non-vacuity data
  from §2 above. It supports the §0 sentence "forces one of two explicit shapes" by showing that both shapes occur.
* **F7 (§7 F3 replay).** Justify, or cite, that formal winding-one returns correspond exactly to `ab|M`, `k|a+b`. At 4545
  the separate-divisor version has 21 hits, so the distinction carries the whole F3 claim. My independent solver confirms the
  conclusion (0 returns).
* Minor: in (15), "length at least two" is needed only for the "same M" statement; the per-edge identity holds for every
  single H or T edge.

## 4. Coverage and what was not checked

Checked: the whole script, by replay. All numeric claims in §§5–7, by hand or independent code. The algebra of (15), (16),
(18), the j=2 bounds and both (13) expansions, symbolically. Join-routine completeness on literal prefixes. 4545 winding-one
absence by an independent equation solver. A realization census of (17).

Not checked: §§1–4 proofs (reviewed separately), apart from the interfaces listed above. EISEN tile and open-overlap geometry,
and the existence of the 3529 completion. CURL and LOAN completeness through π. Join completeness for *scaled* prefixes. The
§8 heuristic programme. The closure test is a statement about one specified menu at one non-minimal prime and transfers to no
other p.

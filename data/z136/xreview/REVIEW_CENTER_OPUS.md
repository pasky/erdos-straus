# Hostile cross-lab review of z136 CENTER (`notes/z136/CENTER.md` at 1932245fe)

Reviewer: Claude Opus 5.5 (side agent z136-rcenter). Author: Astra. Diff `fe0055107..1932245fe`: the lane added only
`notes/z136/CENTER.md` (210 lines). There are no scripts or data. The two z135 xreview files in the same diff are not part
of this lane.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES and no overclaim about ES. I found one false intermediate
inequality in §6 (F1 below). It can be repaired locally and the stated conclusion survives. The remaining fixes concern
form and pointers. Triage BARRIER-SCOPED and STATUS delta none: I agree with both.

## 1. What was checked by hand (line by line)

* **§1 faces.** The table (m,c,budget) is right. The splitting `R/budget=4/p−1/first` gives the three ES denominators. The
  one-copy formula `budget(1+w)/R` is integral whenever `uv|budget` and `R|u+v`. The side conditions "`p∤x` at X" and
  "`p∤R` at S" are therefore **not needed** for the one-copy deduction (F3). Normal form (1) agrees with HSUPPLY §1.
* **§2, Theorem (2).** Checked every step:
  * The gcd formula `gcd(du,ev)=gcd(d,v)gcd(u,e)`, using `(d,e)=(u,v)=1`.
  * `g|T`: the reduced numerator plus denominator is divisible by R′.
  * Bound (3), and the case `x′≤p/2`.
  * `m(u+v)<4Z√(u₀v₀)`, and `c′m′≤p` on every face (it equals p on X and Y and 1 on S).
  * The algebraic identity for `L_u`, and its `L_v` analogue `…+mm′(d−e)v`.
  * Divisibility: `U|u₀|u`, `u₀E|(ex)²`, `u₀E|(x′g)²`, and then `U|x′g|x′T`.
  * The one-vanishing case: there `|L_v|=m′cG|d−e|≤pGh`, which is sharper than the stated `p²Gh`.
  * The both-vanish case: `d=e`, and then the distinct values `ν_p(m/c)∈{−1,0,1}` force the same face.

  All correct. The constants are loose but valid.
* **§2, application to X.** Checked `p∤u+v` via `(uv/p)=−1`, `Z=FJ√(ab)` (invariant under the reflections) and
  `Z≤2x²/3<p²` at the minimum. Correct.
* **§3 seed and recurrence.**
  * The existence of i (Euler and reciprocity) and `4|K`.
  * Both expressions for r, which are the Vieta mate divided by `p^b`, and the substitution identity.
  * `p∤r` for j>b. At the last step with b=1 the swaps are even, so `B=C` and `(C/p)=(l/p)=−1`.
  * `(As,Bt)=1` and `(st,J)=1`.
  * The three table rows: Y for b=2, X₁ before the last change and S after it for b=1. `x=CJst`, `G=1`, `Z=√C·J≤p^(i+2)`.
  * The growth claims behind (4): `r>t` from `K−1>p^b`, and `r≥p^(i−b)t` on odd updates.

  All correct. The b=2 recurrence coincides with PORCH §1 (checked against `notes/z136/PORCH.md` at b6cbf635e on branch
  `side-agent/z136-porch`).
* **§3, the "no transfer of the identical PORCH word" claim.** Checked:
  * `M=aUst` is least with `uv|M²`, using `ν(a)≤1`.
  * `x=ML`.
  * `4M>p(L+1)`: before the last step `t≥C+p^(i−2)`, and the last root is greater than K.
  * The congruence `pc′T≡m′ (4M)`, and `0<pc′T<4M` on each of X, Y and S separately.

  Hence `pc′T=m′`, which forces Y with T=1. Correct.
* **§4.**
  * The first-exit unit root is `4x−p≥3`.
  * At (0,1,2) the root is `4bJFrk−pq=qk+4b²Jr³≥7`. I re-derived it from `Fk=aq²+br²` and checked that it is p-free.
  * For i+j≥4, the AM–GM bound with `L=16abJ²F≤32p²/9` gives `z>(9/4)p^((i+j−4)/2)`.
  * The Y sign: `(uv/p)=(uv/R)=−1`. I checked the odd primes and the 2-adic case for both p≡1 and p≡5 (mod 8).
  * The Y shares `(G,pu,pv)` sum to `4xG`, and the unit root is 1.

  All correct.
* **§5 chart check.**
  * At X, `p∤x`: if `p|x` the vertex becomes an unweighted launch with `p|x`, which HSUPPLY §1 excludes.
  * At S: p occurs exactly once and `p∤xR`, using the positive symbols at `4x−1`.
  * X₁ centering: `χ(UV)=(−p/R)=−χ(x)` and `χ(VG′)=−1`, so `p∤V+G′`.
  * `z=(V+G′)/(As)=(4BJG′t−s)/p`, with the X₂ analogue `(pV+G′)/(As)`.
  * The Y center is `(u,v,pGR²)`.

  All correct.
* **§5 counting.**
  * `d>0` holds automatically, because `aq²+br²=Fzd`. The note does not say this; it would help to add it.
  * The Y center has `R_Y=z` exactly when d=1.
  * A tie under reflection forces `p=4b−1`.
  * There are exactly two marks per position.
  * A minimum with both positions marked forces `q=r=1`.
  * At the Y center both reflections increase strictly and the next root exceeds twice the other. I re-proved the
    "twice" step: if s≥2t it is immediate, otherwise use `4BJGR≥4`.
  * The two X₂ neighbors are distinct, since otherwise u=v.

  All correct.
* **§6.**
  * `x*/x>p³/(16Z²)`.
  * Z is unchanged at X₂.
  * Bound (5).
  * In the b=1 data: `d=s_before`, the center is the strict minimum, n=1, and the minimum x is `ABJsd`.

  All correct except the `t/d≤K²` claim (F1).

## 2. Independent replays

Scripts are in a scratch directory (not committed): `/tmp/tmp.7XuOBYMRem/{check,enumlib,part1..part4}.py`. They used exact
`Fraction` arithmetic, ran as one process each under `ulimit -v 2e6`, and each took under about 60 s. Pivots and vertex
tests are coded from the definitions (shares `p/(4X_j)` and the face tests of §1), not from the note's formulas.

1. **§3 construction** at p∈{5,13,17,29,37}, with the first ≤3 admissible l<400 (l=3 included), odd i≤9 and b=1,2.
   * Every identity, gcd and p-unit condition, the growth claims, (4), `Z²≤p^(2i+4)` and the M claim of the
     no-transfer argument pass.
   * For p≤17 and i≤5 I enumerated the actual orbit: the centers on ±6 reflections, their exits, the depth-2 states, and
     depth 3 in the positive-valuation directions.
   * b=2 gives exactly `{Y,X₂,X₂}` (row "s,t>1", 3 vertices). b=1 gives exactly `{S,S,X₁,X₁}` (row 2, n=1). No
     vertices appear at depth 3.
2. **§5 classification against brute force.** I enumerated **all** ordinary doubled vertices on X, Y and S with x≤N,
   using every coprime `(u,v)` with `uv|budget²` and `R|u+v`. Each vertex was mapped by pivots to its center and to the
   minimum of the walk.

   | p | N | vertices | orbits |
   |---|---:|---:|---:|
   | 5 | 300 | 84 | 31 |
   | 13 | 300 | 150 | 74 |
   | 17 | 300 | 145 | 76 |
   | 29 | 250 | 181 | 98 |

   Results:
   * All vertices lie at depth ≤2 from a center.
   * For every orbit, the vertices found by the independent triple test (±10 reflections, plus exits and depth 2) agree
     exactly with the brute-force list below N.
   * The type counts equal the table row (X₀ present iff z=1; Y iff d=1; 2n, or the Y-row counts), and the depth-3
     states have no vertices.
   * The counts for Y rows equal `3/7/11` according to `s=u/gcd(u,x)` and `t=v/gcd(v,x)`.

   Rows observed: X₀ with n=1,2; no X₀ or Y with n=1,2; Y with 0, 1 or 2 ones. I observed **no X₀ orbit with n=0** in this
   window, so that row is supported by the proof only.
3. **Payment iff.** I tested independently whether some state at depth ≤2 is an integral triple. The answer agreed with
   "11 vertices, or ∞ with 8 weighted" in 279/279 orbits.
4. **(2) on pairs.** All ordered pairs of brute-force vertices (source `p∤u+v`, both orientations): 165 564 pairs, no
   violation. This is a weak test, because the constants are loose.
5. **§2 application and §4.** On every X₀ orbit in the window:
   * `Z²=F²J²ab<p⁴` and `16abJ²F≤32p²/9` hold.
   * In all reduced continuations to depth 5 from the minimal center (1 209 states), the (0,1,1) root equals `4x−p≥3`,
     the (0,1,2) root is ≥7, and otherwise `16z²>81p^(i+j−4)`.
6. **The printed example at 3361.** `5+34+3361=3400=4·5·34·5`, with `x=850`, `R=39` and `H=850>840.25` (a paid
   Type II). Correct.

## 3. Findings and required fixes

**F1 (substantive, local; required).** §6, "Weighted X,S", last two sentences:

> "The two starting x values differ by the factor `t/d≤K²`, since each of the last two updates increases a root by at
> most K times the preceding maximum."

This is **false**. The last update has `B=C`, so `t=(CKs−d)/p`, which is a factor of order `C` larger than s. For example:

| (p, l, i) | t/d | K² |
|---|---:|---:|
| (13, 7, 3) | ≈743 | 400 |
| (13, 7, 9) | ≈3.6·10⁹ | 400 |

The bound fails in 30 of the 31 replayed (p,l,i) cases.

The correct bound is `t/d<CK²/p²`. It holds because update n has `B=1`, so `s<Kd/p`, and then `t<CKs/p`; I checked it
numerically on all the same cases. Since `C≤p^i` and `K≤p^i+p+1`, this is `p^(O(i))=x^(O(1/i))`, because
`x≥p^((i−1)²)`. Hence the conclusion "either has the claimed exponent" survives. Replace the sentence by this bound and
argument. A simpler repair would note that (4) already lower-bounds the minimal x `ABJsd`, and that
`x_S/x_X₁=t/d=x^(o(1))`.

**F2 (form; required).** The PORCH pointer is broken (§0 Label, §3 lines "b=2 (PORCH)" and "identical PORCH word").
`notes/z136/PORCH.md` is not in this tree; it is on the unmerged branch `side-agent/z136-porch`. Either add a relative
link once PORCH lands, or state explicitly that §3 b=2 reproduces PORCH §1 in full and that nothing depends on it.

**F3 (minor).** §1: the conditions "`p∤x`" at X and "`p∤R`" at S are unnecessary for the one-copy ES split. Drop them, or
say why they are there (perhaps to match an earlier convention).

**F4 (minor, clarity).** §5 should state that `d=(aq²+br²)/(Fz)>0`. This makes the Y criterion `d=1` and the
monotonicity of d in qr self-contained. HSUPPLY (11) treats d>0 as a condition, which can confuse readers.

**F5 (minor).** In §2 the one-vanishing case can use `|L_v|≤pGh`, and the bound `3p²hZ√g` can be `2phZ√g`. These are
cosmetic, but they would make it clear that the constants are not tight. Say explicitly that the exponent 1/3 in (2) is not
claimed sharp. No sharpness example is given.

**F6 (form).** Update `Review:` after the reviews. Consider adding a small replay script; the brute-force cross-check above
is cheap, under 60 s.

## 4. Substance critique

* (2) is really a generic statement: **every** vertex whose x is large compared with `p⁴Z³` is isolated, by height about
  `(x/p⁴Z³)^(1/3)`. The §3 "obstruction" is the observation that the supplied orbits have x of order `p^(i²/b)` but Z of
  order `p^(O(i))`. This is correct and honestly scoped: edits are measured at the designated ratio, and the note says that
  one large step is not constrained. But the barrier is weak in kind, because it only excludes many small steps out of a
  high vertex. The note's Gap paragraph already says this, so no fix is needed. A reader of WAVES should not read it as
  "the supply is useless", only as "small edits cannot leave it".
* §5 is the more valuable part. It is an exact, complete classification of doubled-vertex incidences per pivot orbit, with
  payment equivalent to 11 vertices or to (∞, 8 weighted). It is elementary relative to the HSUPPLY §10 valuation tree. I
  found no gap, and the brute force confirms it.
* The labels are appropriate: PROVED, elementary relative to RAW §14 and HSUPPLY §§1,7–8,10, plus Dirichlet and
  reciprocity. HSUPPLY carries its own review (`data/z113/xreview/REVIEW_HSUPPLY.md`). The scope correctly excludes:
  * arbitrary resplittings;
  * edits of unmarked slots;
  * any claim of supply at every p;
  * any conclusion about ES.

## 5. Coverage

**Checked:**
* All of §§1–6 by hand.
* The §3 construction at p≤37 and i≤9, with explicit orbit enumeration at p≤17 and i≤5.
* The §5 table against an exhaustive census of vertices with x≤300 (x≤250 at p=29), at p=5, 13, 17 and 29.
* The payment iff in 279 orbits.
* (2) on 165k pairs.
* The §4 root bounds to depth 5 on the X₀ orbits.

**Not checked:**
* The internal proofs of HSUPPLY §§7, 10 and RAW §14 (used as given).
* The X₀ n=0 row (none in the window).
* Vertices at depth ≥4, other than through the proof and through depth 3 from the enumerated depth-2 states.
* Large p.
* The enlarged-budget targets of §2 with extra p powers. The proof was checked, but there is no numerical test.
* PORCH beyond §1.
* §7 screens beyond the 3361 example.
* Priority.

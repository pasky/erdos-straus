# Review D of z126 CORE R2 (§§7–10) at `0e1f20b1d` — Opus 5.5, independent and hostile

Object: `notes/z126/CORE.md` §0 (the R2 lines) and §§7–10, and `scripts/z126_core_r2.py`, i.e. `git diff 7490ccd99..0e1f20b1d`.
The R1 sections §§1–6 were read only where R2 depends on them (§1 (1)–(2), §2 (4)–(6), §4 arm enumeration).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. Every algebraic step of §§7–9 checks by hand. The finite
claims of §10 replay exactly with an independent engine, and so do the §9 family on a fresh 54-digit prime and a
bijection test of (11)⇔(14) at three primes. The fixes are about wording, one missing line in a proof, a dangling link,
and labels and scope. **Triage: agree NULL** for the master files (R2 is a re-encoding of a subfamily of Type I, with
progression-only supply). STATUS delta none.

## 1. Hand checks (line by line)

**§7 rigid D arm.** `F=((Q+3p)/8)`, `G=(1,1,1,(q+3)/8)` with `p+16=qQ`, `q≡Q≡5 (8)`. `Q+3p≡5+3≡0 (8)`, so the word is integral. The
state `(4;q,Q,4)` was confirmed numerically at 3835969 (`(4,5,767197,4)`, as E-values `d,x,y,2b`). The join condition (1) at `q=3`
with `A=1,C=2` needs only `x≡1 (4)` (automatic for label 2) and `X≡5 (8)`, so "any A approach joins" is correct.

**(12).** `Ke−4ws = 4w(ve−s)−e = 4wb−e = y` ✓. `ty=(xy+Ry)/(4b)`, and `p=eR−4ub` gives `4b(Rw−u+1)/(4b)`. Here `Rw−u = uK−w = 4uvw−u−w` ✓.

**Divisibility chain.** We have `(s,e)=gcd(s,p)`. Then `y|s ⇒ (y,e)=1 ⇒ y|K ⇒ y|ty+w−1−uK ⇒ y|w−1`. Conversely `y|K ⇒ (y,4w)=1 ⇒ y|s` ✓.
`ne=4wH+1` follows by dividing (12) by y ✓. `m|X² ⇔ w|u²y²H ⇔ w|u²H` uses `(w,y)=1` (from `y|w−1`). The note leaves this step
implicit, but it is correct.

**(13).** `m|X²` and `(r,a)=1` give `r|g` ✓. `ez = ean−er = a(4Dr²+1)−r(4Dar−p) = a+pr` ✓. `4Drz = 4Xn−4m = pn+1` ✓.
`1/(Daz)+1/(pDrz) = e/(pX)`, so the sum is 4/p ✓. `p∤Daz` holds because `p|z ⇒ p|a` ✓.

**(14) inverse.** The claim "b is integral" is right: `e(ny+1) = (4m+1)y+e ≡ y+e (mod 4w)` because `w|m` ✓. `ve−s=b` and `K=ny` ✓. The
reviewer adds that the lifted arm really passes the second test of (11): `u²H/w = X²/(my²) = Da²/y²`, and from `yur=aw` with
`(y,w)=1` we get `y|a`. The note says "this proves both directions" without this line (F2). The `y=1 ⇔ 4r|n+1` claim and
"`m|X` lifts by `w=y=1`" check by hand: `n≡e⁻¹≡3 (4)`.

**(15).** `ne=4wH+1` ✓. `b=ve−s` with `4vw−ny=1` ✓. `H|np+1` and `b=(H+v)/n` ✓.

**§9.** `H=nb−v=11(323+615j)` ✓. `e=1271+2420j` ✓. `123e=484d+1` ✓ (156333 = 156332+1, and 297660 = 297660). `w|u²H` holds
automatically because `11|H`, so the only role of `11∤u` is to make the content one. `(p+e)/220 ≡ 17442 ≡ 7 (11)` ✓.
`d≡323 (T·491·983)` and `323=17·19` give coprimality ✓. `gcd(14,55d)=1` uses `d≡1 (7)` ✓. `g=gcd(55du,121d)=11d`, so
`(D,a,r)=(d,5u,11)` ✓. `44∤124` and `4z>124` ✓. On uniqueness: n is fixed by the p-multiple denominator and m by `en=4m+1`, so
the datum is determined by the triple and the choice of X. That is a simpler argument than the "reduced ratio" one and
reaches the same conclusion. The Dickson clause: the residues `3835969, 3835973, 1278659` are primes larger than 2399, and
`9|T` makes `(p+8)/3 mod ℓ` well defined for `ℓ|T`. At `ℓ|d` the obstructions are `491` and `983`, both prime, and `491∤d`,
`983∤d`. Half-sum two is excluded because `p+4≡1 (4)` is prime. At half-sum three, `q∈{3,(p+8)/3}` are both `3 (8)`, which
forces `X≡5 (8)`, i.e. state D ✓. Unrestricted minimum one: `2399·1599 = p+32` with both factors `≡15 (16)` and `p≡1 (16)` ✓.

**§10 K4 identities.** Outer: `p+j = j(4UV)−4UB = 4U(Vj−B)` for `j=4WB−1` ✓. Inner: `4(jU−W)(jB−V) = jp+1` for `j=4VW−1` ✓
(expanded by hand). Labels are below p ✓. `11577303191 = 4·2895284790−p` ✓.

## 2. Independent replays

These were run in a `mktemp -d` scratch directory under `ulimit -v 1000000`, one process each, every run under 1 s. The
reviewer's code does not import `z126_core` except where stated.

1. **Author script** `z126_core_r2.py` at `0e1f20b1d` runs green, and its output matches §10.
2. **§10 examples, own continuants.** The states and the four triples (2521 ×2, 4545, 3835969) are as printed. `4XYZ=p(XY+YZ+ZX)` holds
   and `p∤X,Y`. The D state is `(4,5,767197,4)`. `K(909,96,3,1)=p`, and `p, p+4, (p+8)/3` are prime (Miller–Rabin, 13 bases).
3. **K4 exclusion at 3835969: exact enumeration, not only the necessary test.** For `j∈{1271,123}`, the reviewer enumerated
   every `(W,B)` with `WB=S_j` and every divisor U of `X_j`, solved for V (outer position; the first-label case follows by
   reversal). The reviewer also enumerated every `(V,W)` with `VW=S_j` and every factorization of `Y_j` (inner position),
   asserting `K(U,V,W,B)=p` on each hit. **Zero hits** in both. Sanity check: the same routine recovers all three labels
   `349055, 1151, 11` of `(909,96,3,1)`. This independently CERTIFIES the §0 R2 sentence about 3835969.
4. **Bijection (11) ⇔ (14).** The reviewer wrote an independent Type I enumerator (all triples, both unit denominators as X,
   divisors of `(px)²` from a factorization) and its own (14) lifter, and compared the result with the author's `arms()` (3,2)
   left arms that pass (11).

   | p | (3,2) A arms | passing (11) | Type I data | lifts | sets equal |
   |---|---:|---:|---:|---:|---|
   | 2521 | 55 | 6 | 12 | 6 | yes |
   | 4129 | 134 | 15 | 32 | 15 | yes |
   | 3361 | 54 | 6 | 26 | 6 | yes |

   Every lift satisfies `d=2`, `y`, `2b` and `xy=p+4b`. The `y` values seen are 2521 {1}, 4129 {1}, 3361 {1,5,29},
   7369 {1,5,9,13,45}, 8089 {1,5,17}, so "the extra choices in (14) are real" holds. The claim `y=1 ⇔ 4r|n+1` was checked on 296
   data at 7 primes with 0 mismatches. `m|X ⇒ y=1 lift` was asserted and holds. **Coverage of Type I by the transfer** (data that
   are liftable / all data): 4/12, 4/26, 8/32, 17/74, 10/58, 8/34, 14/60 and 7/26 at 2521, 3361, 4129, 7369, 8089, 9601, 12049
   and 14401. The transfer reaches a proper and minority subset of Type I.
5. **§9 family on a fresh prime, M=3.** Take `j∈{0, J, 2J}` with `J=T·491·983`, solve CRT for (16), and step to a probable prime
   p (54 digits; `p+4` is prime there by chance, `(p+8)/3` is not, which is irrelevant to the unconditional clause). The checks
   pass for all three j:
   * `220d|p+e`;
   * the arm state is `(2,·,5,2b)`;
   * both contents are one;
   * the transfer gives `(D,a,r,z,n) = (d,5u,11,615u−11,123)`;
   * `44∤124` and `4z∤124`;
   * the straight join at 3 with the rigid D arm is a based pair of positive words containing 3 at depth six (this uses the
     author's `joins`, `matrix` and `cuts`).

   The three triples are distinct, and `2399|p+32`.
6. The 2521 `b` sets from the author's `arms()`: left `{2,3,4,5,6,11,…}`, right `{3,4,5,13,…}`. So the least common b is 3,
   which is consistent with §4, and the §10 exits at b = 2 and 22 do not contradict it. The §3 arm L′ has `y=33∤49=s`, so as
   §10 says it is not an (11) exit.

## 3. Required fixes

* **F1 (§10, "This tests even the three pivots of §2, not just a single splitting").** This is false as literally read. The script
  tests the necessary K4-position condition: a divisor of `X_j` or `Y_j` that is `≡ −(divisor of S_j)` mod j. It does not test the
  ESCAPE pivots, which are opposite divisors of `pS_j`, `pX_j`, `Y_j`. Indeed `j=1271` *does* pay its X pivot, since that is the
  triple itself. Reword, e.g. "this tests every K4 position (both outer and inner) with all divisors, not one splitting".
* **F2 (§7 "Which payments", "This proves both directions").** Add the missing line showing that the lift passes the second test of
  (11): `y|a` by `(y,w)=1`, hence `w | u²H = wDa²/y²`. Also add `x=(p+4b)/y>0`, so the state is positive.
* **F3 (§7 form).** `[MIN](MIN.md)` does not exist in the tree at `0e1f20b1d`, so the link dangles until the MIN lane merges.
  Pin a commit or inline the definitions. The terms "A approach", "A—D—D", "prices 3,4,3" and "depth-five state" are not
  defined inside CORE.
* **F4 (§§7–8 hypotheses).** `p∤us "by no-wrap"` holds only for arms inside actual returns (TILT §4 via SWITCH §1). State that
  scope, and note that the 4545 formal example needs it as a separate hypothesis (it holds there, `s=41`). §8's "no additional
  no-wrap filter is needed" should cite EISEN §10 and SWITCH §1 for the joined pair being an actual return.
* **F5 (§0 labels and scope).**
  * "§10 finite example EVIDENCE (one exact Python engine)" should read CERTIFIED (exact; author engine plus the independent
    Opus D replay of the triple, the primality and the exhaustive K4-label enumeration).
  * "R2 review: none" should point to this review.
  * "pays Type I even off the K4 locus" should read "…with a triple none of whose three labels is a conventional K4 label (one
    example, 3835969)". The y=1 lifts *are* K4 (`p=K(u,v,w,b)`).
  * "There can be arbitrarily many…" should add "on selected progressions (§9)".
* **F6 (§10 Gap, scope).** Say explicitly that, by (14), a hit of (15) at p is *equivalent* to p having a Type I triple whose
  datum satisfies (14), which is a proper subset of Type I (see the census above). The "remaining sufficient target" is
  therefore a sub-case of ES itself, and it is vacuous at a hypothetical counterexample unless the winding-three state
  *forces* such a triple. This matches the author's "no forcing argument", but it should be stated plainly so that the
  target is not read as progress.

Optional: in §9, replace the "reduced ratio" uniqueness argument with "n is fixed by the p-multiple and m by `en=4m+1`".
Parse fixes: "One has **not** to solve…" and "the choice y=1 is available iff…" (fine but dense).

## 4. Not checked

* R1 §§1–6 beyond the dependencies listed above.
* The upstream work: TILT, EISEN, SWITCH no-wrap, MINWIND's K4 dictionary, and MIN.
* Whether the joined pairs have *exact* winding three. This relies on the author's `joins`/`matrix`.
* Completeness of the author's `arms()` enumeration, which the bijection test uses as its forward side.
* The "prices 3,4,3" sentence.
* The Dickson admissibility, which was checked by hand only.
* Priority of the (11) test, which the author concedes is elementary.

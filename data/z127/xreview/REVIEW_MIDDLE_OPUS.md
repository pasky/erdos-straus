# Hostile cross-lab review: `notes/z127/MIDDLE.md` at `596b23d00` (Opus 5.5)

Reviewer: Claude Opus 5.5 (side agent z127-rmiddle), reviewing Astra work. Base: `git show 596b23d00:notes/z127/MIDDLE.md`.
The diff `446540a69..596b23d00` touches only that note (173 lines). There are no lane scripts or data. Upstream notes were
read at `446540a69`: TILT §§1–5, DIAMOND §§1–5, CONTROL §§1,6–7, BYPASS §§1–2,11, EISEN §9.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form and scope. I found no mathematical error in §§1–5. I made no
CLAIMED-proof or major-flaw alert: the note proves no ES statement and says so. I agree with triage **NULL**,
`STATUS delta: none`.

## 1. What was checked, and how

### 1a. Hand audit, line by line

**§1 effective lengths.**
* `ξ` increases by exactly one when a 2 is prepended, and `ξ<1/(c−2)≤1/2` when a digit `c≥4` is prepended.
* The bound `ξ≤t−2k/3` holds: write `ℓ` for the length from the first digit above 2. If `ℓ=1` then `ξ_c=1/(c−1)≤1/3`. If
  `ℓ≥2`, then `ξ_c<1/2≤ℓ/3≤ℓ−2k/3`.

**§1 (4).** I re-derived it from the bilinear expansion
`final = K_fK_g d − K′_fK_g x − K_fK′_g y + K′_fK′_g z`. With `x=d−U`, `y=d−V`, `z=d−U−V−L`, the coefficient of d is
`H_fH_g`, the coefficient of U is `K′_fH_g`, and so on. The second line of (4) follows by direct expansion. The step
"both factors positive" is correct:
* the product is `p−Lε>0` when `L<p`;
* if both factors were negative, the first line would give `ε>d≥1`.

`L≥p` makes (3) trivial, which is what "we need only `L<p`" means.

**§1 (3), centered cut (1).**
* The backward f-list from `(i,j)` starts with the *same* digit `a_{i+1}`: reversed index `n−i+1` is `a_{i+1}`. The two
  lists are therefore `(a′_{i+1},…,a_n)` and `(a″_{i+1},a_i,…,a_2)`. Together they cover `a_2..a_n` once, plus a duplicated
  `a_{i+1}`, `n` digits in all.
* The adjusted copies are `(q+X₀)/d=2+2⌊q/2d⌋` and `2+2⌊x/2d⌋`. Both are even and at least 2, because `X₀∉{0,d}` when
  `d>1` and `p∤d`. If both equal 2 then `q+x<4d`, so a break at `a_{i+1}` survives in at least one copy.
* At `i=0` or `i=n` only the exterior digits `a_1` and `a_{n+1}` are touched.
* The reversed data are `−U,−V` (TILT §1), so the factor sums are `L(ξ+ξ̄)` and `L(η+η̄)`.
* Cauchy gives `(Σ)(Σ)≥(√(p−Lε)+√(p−Lε̄))²≥4(p−L)`.

**§1 (3), square price (2).**
* With neighbors `2a−q` and `2a−q′`, two digits 2 reproduce `q`, `q′` and `c`. I checked the diagonal:
  `z=4a−2q−2q′+c` gives the g-neighbor `2q−c`, and then `c`.
* The reverse data at `c` are `Ū=q′−c=L−U` and `V̄=L−V`, with `p=cL+ŪV̄`.
* The tails `a_{i+2..n}` and `a_{i+1..2}` partition `a_2..a_n`, and each leading 2 adds exactly 1. Hence
  `ξ+ξ̄−1≤n−2b_f/3`.

**§2 (5).**
* `R≥2/3`, because `b_f≤n−1` gives `n−2b_f/3≥4/3`.
* The case split is complete. In the interior, convexity and the nonzero slopes force the positive incoming slope and the
  negative outgoing slope onto different axes. All four boundary edges and the corners `(n,0)` and `(0,m)` are handled
  correctly: the initial axes grow strictly and the final edges decrease strictly by reversal. The required square always
  exists.
* `4p≥4dΛ−(Λ−δ)²`, using `4ac≤(a+c)²`.
* `Λ<2T`: the derivative in δ is negative since `ac<d²`. The value at `δ=0` is `2p/(d+√(d²−p))<2T`.
* `p/Λ+Λ/4` is decreasing on `(0,2T)`. Also `p/L₀=(1+√(1+4pR²))/2≤RT+1`.

**§3, high-price comparison.**
* By AM–GM, a break gives `R≤r−1/6`.
* If `n≠m`, then `n≡m mod 4` gives `|n−m|≥4`, so `R≤√(r²−1)`.
* `R+1/(4R)≤r−1/(5r)`: checked at `r=3,5` and asymptotically.
* (7) agrees with DIAMOND (4) when `n=m=2r`: the tapes are reversed copies, and parity gives L even and a odd, so `X≠Y`.
* I re-derived (8): `f(k)=1+(r²+k(k+1))L−(2k+1)a`, minimized at `k=⌊a/L⌋`, gives
  `f=1+r²L−a²/L−Lt(1−t)=p/L−Lt(1−t)`.
* The layer symmetry `E(2r−i,2r−j)=E(j,i)` gives `h_{2r+1}=h_{2r−1}`.
* The bound on the derivative in L is `k((k+1)²−r²)/(k+1)≤0`, with strict inequality from the `1/2`. The ratio a/L
  increases on the admissible interval `(L_min,p)`, so the pieces are intervals.

**§3, uniqueness at the charged cuts.**
* The opposite arm has `i′=r+k≥3` f-runs from the end, so it contains the f final digit `1+Y≠1+X`. This removes the
  exchange ambiguity.
* The layer minimum is unique because `X>Y` and the k-step involves no tie.

**§3, narrow-cut corollary.**
* `R≤r−1/(5r)` contradicts `p≤R²T²/r²+T/r` once `T>2.5r/(1−1/(10r²))`, so `T≥100r` is ample.
* An adjusted digit 2 gives `U=q−d=X−jL`, with the reverse case when the forward list is empty. Then `λ=Λ=L`.
* `0≤rT−r²L≤1/2` follows from `T−rL≤L/(T+rL)` and `rL≤T`.
* `T/(5r)>1/2+√(T/r)` holds at `T/r≥100`.
* There is no smaller L, because `r²(L−2)²+L−2<r²L²<p`.

**§4.**
* `qQ=1+4r²p`.
* `τ=1+2r` has order 2 mod `4r` and is `3 mod 4` because r is odd.
* τ-divisors correspond to flat pairs. Positivity follows from bilinearity and the corners, and closure from TILT §1.
* Q/q<3: `p/L>(r−1/(5r))T` gives `a²/L²<2/5+1/L`, so `a<L<rL/2`.
* No proper divisor ≡1 mod r: the `3 mod 4` member of the divisor/complement pair is a τ-divisor `≤Q/3<q`.
* Prime factors with multiplicity are at most `φ(r)`, by distinct prefix products.
* A divisor ≡−1 mod r, times Q if needed, gives a divisor ≡−1 mod `4r`. DIAMOND (3) at `J=r²` (`s=r`) then gives Type II,
  and r concatenated one-turn pairs give a broken exact-r word, contradicting (6).
* The r=3 and r=5 residue bookkeeping is correct.

**§5.**
* `K(1^{b−1},k)=2kb−(b−1)` and `X′=((b−1)D+1)/b`.
* `pX′Y′≡b²p≡−1 mod D`, using `D|1+b²p`.
* The appended powers are integral. The parities hold: `pY′+B` is even, X′ is even, and `C` is the continuant of an
  odd-length even list, hence even.
* The example list `1^{b−2},1+r(2r+1)` has `K=8r³`.
* The output has an internal break, since `K(1^{b−1})=b≠b³`.

### 1b. Independent replays

All replays were exact-integer Python. I wrote my own scripts in a `mktemp -d` scratch directory, not from the author,
and ran them with `uv run --offline --no-project` under `ulimit -v ≤3 GB` and `timeout ≤85 s`, one process at a time.

**R1. Width lemma (3) and layer bound (5) on exhaustive return lists.**
* Enumerator: a DFS over TILT (2) with even digits, with the label at step `s` bounded by TILT (10)'s envelope at `L=4r`.
  Every word has a shuffle within this envelope, so the lists are exhaustive. Words are deduplicated by digit lists, and
  every output passes `D_p F = J G J D_p` by explicit matrix multiplication.
* Coverage: `p∈{13,29,37}` with `r=1,2,3`; `p∈{41,…,113}` (8 primes `≡1 mod 4`) with `r=1,2`; `p∈{197,401,1009}` with
  `r=1`.
* Size: 12,592 exact returns, 449,028 centered cuts with `d>1`, 345,192 unit squares and 145,016 layers.
* Results: (3) was never violated; the maximum of `p/(R²L²+L)` was 0.9909, so (3) is nearly sharp. (5) was never violated;
  the maximum of `h_s/bound` was 0.962. CONTROL's `λ>0` and DIAMOND's `Λ>0` held everywhere.

**R2. Effective lengths and (4).**
* `ξ≤t−2k/3` and `H≥1` on 200,000 random even lists: no violation.
* (4) both lines, exactly, on 20,000 random `(d,U,V,L)` states and lists, comparing against the TILT (2) recurrences: no
  violation.

**R3. Flat formulas (7)–(8) and strict order.**
* Data: 400 random primes `p≡1 mod 4` with `T∈[100r,550r]`, `r∈{3,5,7}`, giving 247 flat pairs built from τ-divisors of
  `1+4r²p`.
* (8) equals the direct layer minimum, and `h_{2r−1}=h_{2r+1}`, in all cases.
* D strictly decreases in L in every list.
* The least τ-divisor gives the largest L.
* About 5% of the pairs were checked to be actual returns by matrix.

**R4. Narrow-cut corollary.**
* Data: 60 constructed narrow flats with `a²<L≤T/r`, `T≥100r`.
* `D=1+r²L−a`, and (6) holds.
* All 8,700 centered cuts with `d>1` have `λ=L`.
* The narrow flat always has the **least** L among flats. In 43 of 60 cases further τ-divisors exist, so the narrow word
  is *not* the optimizer. This is consistent with the quantifier remark after the corollary, and shows the corollary really
  needs "optimizer". Example: `p=4450224217`, `r=5`, smallest τ-divisor 11.
* At `r=3` with a unique τ-pair, a composite corner had a factor `2 mod 3`, so Type II exists and (6) cannot hold.
  Examples: `p=128191337` with corner `53·1283`, and `p=196619789` with corner `5·16871`. This is consistent with §4.

**R5. §5 table.**
* All six W have `K=216`. The D classes are `259,283,319,367,403,427` and the opposite classes (with `N≡37 mod 432`) are
  `247,223,187,139,103,79`. All twelve are `7 mod 12` and distinct, as stated.
* **Extra:** an exhaustive search finds that these six are the *only* length-5 positive power lists with `K=216`. K grows
  monotonically under appending, so the search is pruned soundly. The table is therefore complete for (9) at `r=3`.

**R6. §5 construction, end to end.**
* Data: the first 8 hits over primes `p≡1 mod 12` and divisors `D≡τ` of `36p+1` lying in a table class.
* Every case gives a genuine return `F=P₁+[α]`, `G=rev(P₂+[β])` (or its exchange) with an internal break. Example at
  `p=937`, `D=427`: `F=(1,1,1,1,1,36,237)`, `G=(391,1,1,1,1,22,1)`.

### 1c. Not checked
* I did not re-audit the upstream inputs: TILT §§1,3 splices and closure, CONTROL §7 positivity of λ (used, and only
  numerically confirmed), DIAMOND §1 layer-minimizing shuffle, DIAMOND (3), EISEN realization and §9 completion beyond R6,
  and SWITCH no-wrap.
* I did not check FREEFORM's `T≥100r` at a global minimum.
* No priority search. I only compared against BYPASS §§1–2: MIDDLE's (3) is a genuine sharpening, since combining the two
  directions removes `U+V` and keeps the break loss.
* (3) and (5) were not tested at `r≥3` beyond `p≤37`, or at `r≥5` at all.
* No test of (6) at any actual prime. Exhaustive enumeration is infeasible at `T≥100r`, and (6) forces Type II to fail.
* BYPASS §11's "excluded outright": checked only by reading that its lists contain internal powers `9c` and `4a`.

## 2. Critique and challenges

1. **(6) is Type-II-free only, which is what makes it non-circular.** By §3's concatenation remark, (6) at any odd `r≥3`
   with `T≥100r` implies that there is no winding-one return at p. This is the intended regime, a hypothetical odd minimum
   `r>1`. But the note should say plainly that (6) cannot hold at any prime with Type II. Otherwise a reader may think §§4–5
   restrict the factorization of `1+4r²p` at general primes.

2. **The narrow branch is an arithmetic condition on p itself, and the note does not say so.** Narrowness forces
   `a²<L≤T/r`, hence `r²L²<p<r²L²+L` for some `L≡2 mod 4`. This is a near-square shape. Consecutive admissible L are 4 apart, so the set has relative
   density about `1/(8r²)` among integers. For p outside that set the corollary's hypothesis is empty, and its contrapositive says only
   that every optimizer has all prices above `T/r`. This is worth one sentence in the Gap paragraph. The "concrete next
   test" there should also be scoped to such p.

3. **The quantifier is right, and R4 shows it bites.** In 43 of 60 near-square constructions the narrow flat word is beaten
   by a flat word with a smaller τ-corner. "Narrow cut on *some* exact-r word" gives nothing. Only "narrow cut on *an
   optimizer*" gives rigidity. The note states this correctly. §0's "on a middle-sum optimizer" must not be shortened in
   any master-file summary.

4. **Novelty is modest but real.**
   * BYPASS §§1–2 already has the factorization `(λξ−V)(λη−U)=p` and effective lengths.
   * New here: the two-sided Cauchy combination giving the `U,V`-free bound (3); the square-price variant; the layer bound
     (5) with a break discount; and the cross-word comparison of §3, under which one broken word anywhere kills (6).
   * The §4 "no proper divisor ≡1 mod r" exclusion is new relative to the −1 test of BYPASS §9.
   * None of this is ES supply. NULL is correct.

5. **Possible degeneracies examined; none fails.**
   * `d=1` is excluded from (1) and allowed in (2) at `a=1`: the factor-sign argument still works because `ε≤1`.
   * Empty lists at `i∈{0,n}` and `j∈{0,m}`: one factor becomes `±V` or `±U`, and its sign is forced, not assumed.
   * Virtual neighbors on the axes are prime to `2d`, because `xy≡p mod d` and `p∤d`.
   * `X=Y` is impossible by parity, so the uniqueness and exchange arguments hold.
   * `L≥p` makes (3) trivial.
   * `q=Q` is impossible: `N` is not a square of the required form, and in any case `X>Y`.

## 3. Required fixes, by location

1. **§5, table caption.** "when `p≡1 mod 24`" should read **`p≡1 mod 12`**, since `36p+1≡37 mod 432` iff `p≡1 mod 12`.
   Optionally add the `p≡5 mod 12` case (`N≡181`): the opposite classes are `391,367,331,283,247,223`, which overlap two D
   classes, so 10 classes are excluded.
2. **§3 and §5, symbol clashes.**
   * P (the half-minimum) clashes with TILT (7) `P=p+ac`, which is cited in the same paragraph.
   * `a` is both TILT's left label ("TILT §5's a+c") and the flat offset `(X−Y)/2`.
   * D is the best-split half-sum in §3 and a corner in §5, besides DIAMOND's `D`.
   * Rename, for example to `P_mid`, `α`, `D_half`/`C`.
3. **§3 narrow corollary and Gap.** State that narrowness forces `r²L²<p<r²L²+L` with `L≡2 mod 4` (§2.2 above), and scope
   the "concrete next test" to such p.
4. **§3 after (6), or §0 Scope.** State that (6) at any odd `r≥3` excludes Type II at p (§2.1 above), so §§4–5 have content
   only at Type-II-free primes.
5. **§1, "Applying (4) twice".** State explicitly that the backward f-list is `(a″_{i+1},a_i,…,a_2)`, i.e. the cut digit
   is duplicated and not `a_i`. Replace "Below, for (1) we have `d>1`…" by the actual requirement: `d≥1` and at least one
   nonempty list, guaranteed by `(i,j)≠(n,m)` and `(0,0)`.
6. **§5 Gap sentence.** "A single hit other than the two sixes" should read "other than the flat pair itself". A hit with
   widths `(6,6)` and any internal break also forces a strict drop by (5).
7. **§0.**
   * Result: write "every return of exact winding r".
   * Review line: cite this review.
   * Optionally record that the six W are exhaustive (R5).
   * §1's "improves CONTROL (12)" refers only to its first inequality.

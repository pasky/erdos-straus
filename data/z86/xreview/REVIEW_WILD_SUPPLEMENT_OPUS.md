# REVIEW_WILD_SUPPLEMENT_OPUS — hostile Opus check of `notes/z86/WILD.md` §§1, 4–8 at `8eb547dec`

This report supplements `REVIEW_WILD_LAMBDA_OPUS2.md`, which covered the λ record in §§2–3 and is not repeated here. The
source was read only via `git show 8eb547dec:…`. I did not read any other WILD review.

## 0. Verdicts in brief

| § | statement | verdict |
|---|---|---|
| 1 | elementary height observations and the examples | **CORRECT.** Every number was replayed independently. No descent is claimed, and none follows |
| 4, opening | the `x=bXY/4` residual, and that separate terms force `X′Y′ \| b` | **CORRECT** |
| 4 Thm part A | negative words of length ≤3 are never `f(p)` along a sterile point | **SOUND** at the level checked, rel. ET Prop 1.9, the R17_WALK sterile measure and Dirichlet. Not independently re-derived in full; see §3 |
| 4 Thm part B | no ES denominator equals `f(p)`, f any polynomial (CONDITIONAL on Dickson) | **PROOF GAP (MAJOR for part B as stated).** The step "`(k,pD)=1`" is false when `δ=1` and `D(0)=1/4`, i.e. for the p-divisible coordinate of Type I shape. A fix is required (§3.2) |
| 5 | finite controls F1–F4 | **REPLAYED.** The F4 cut panels were reproduced by an independent engine; F1–F3 were checked only by rerunning the lane engine |
| 6 | the overlap identities (6) and (7), the exact-overlap and equality cases, the M−2 twos | **CORRECT.** Proved by hand and checked exhaustively on 156 994 cuts |
| 7 | forcing of complementary blocks; exceptional bound `p^{.9+o(1)}`; pooling `p^{.4877}`; shorter-side version | **SOUND** rel. Bettin–Chandee Thm 1, Burgess, Weil and ET Prop 1.7. All exponents were rechecked |
| 7.3 | the e,f identities and the "not an exit" reading | **CORRECT** |
| 8 | the R2 table, the escape triple and the terminal counts | **CERTIFIED by independent replay.** Every number in the table and in F4 matches |

There are no implications for ES beyond what the note itself says. §§4, 6 and 7 are separations or forcing statements
about a relaxation or a method, and the note scopes them correctly: "not an exit" and "no ES proof or disproof". The
exception is §4 part B, whose stated breadth ("polynomials of any degree … a single denominator") is not proved; see §3.2.

## 1. §1 (first checkpoint)

* **Algebra.** With `a≡−p`, `b≡−1/p (mod f)`, `h=(ab−1)/f` and `m=(p+a)/f`, we have `v(ab−1)−a = (m/h)hf−a = p`. So `(a,b,v)`
  is a length-3 HJ word of p, and `χ(ab−1)=χ(h)χ(f)=−1`.
* **Height two.** `ab=2f+1` is odd, so `p+a` is even, f is odd and m is even. Also `(2/p)=1` because `p≡1 (8)`. ✓
* **Exhaustive check.** Over all 6 078 height-2 cases (p≡1 (8) prime below 2·10⁵, odd nonresidue `f<400`), m is even. Every
  case with `v,a,b>1` gives an HJ word `(a,b,v)` of p with nonresidue denominator.
* **Replayed numbers.** All match the note.
  * Least nonresidues: 3361→11, 3153419441929→41, 229849→23, 322030801→17.
  * `(a,b,h,m)` and `m mod h`:
    * 3361: at 11, `(5,9,4,306)`; at 17, `(5,7,2,198)`, giving `v=99` and `4|7·99−1`. At 22, `(5,9,2,153)`, which has odd m as
      claimed.
    * 3153419441929: at 41, `(27,38,25)` with `m≡16 (25)`; at 53, `(32,5,3)`; at 159, `(32,5,1)`. 159 is a nonresidue.
    * 229849: at 23, `(13,16,9)` with `m≡4 (9)`; at 31, `(16,2,1)`.
    * 322030801: at 17, `(12,10,7)` with `m≡2 (7)`; at 67, `(9,15,2)`.
* **Scope.** The note claims nothing beyond these observations. The examples show that the height-2 step is not automatic at
  the least nonresidue.

## 2. §6: the overlap identity

All of §6 was proved by hand and then replayed exhaustively. The replay used every HJ word of every `A∈[1,p)` at
`p∈{193,241,409,577,2521,3361}`: 7 290 words and 156 994 cuts with both wings nonempty, with `D` ranging over the three
smallest values giving `k>0`.
* **Basic quantities.** `u=s⁻¹ mod X = K(L₂…L_j)` and `v=t⁻¹ mod Y = K(R₁…R_{m−1})`, the trimmed wings. Also
  `u′=(su−1)/X=K(L₂…L_{j−1})`, `v′=K(R₂…R_{m−1})`, and `H=(AB−1)/p=K(w₂…w_{n−1})` with `B=A⁻¹`. ✓
* **The two identities.** `H=buv−u′v−v′u` is the split identity on the inner word. Multiplying `p=bXY−sY−tX` by uv gives
  `puv=HXY−Xu−Yv`. Then (6), `kuv−Xu−Yv=(4Duv−H)XY`, holds identically. ✓
* **Exact overlap (14 cases found).**
  * `uv|H` together with `gcd(u,u′)=gcd(v,v′)=1` gives `u|v` and `v|u`, so `u=v` and `ku=X+Y`.
  * The triple `(DXY, pDuX, pDuY)` was verified to sum to 4/p.
  * The equality cases are exactly `b=4D` with `u=1`, or `b=4D+1` with `u′+v′=u`. This follows from
    `(b−4D)u=u′+v′∈[0,2u)`.
* **Converse.** If `hk=X+Y` with `h<min(X,Y)`, then `h≡−Y/p (X)` and `h≡−X/p (Y)`, so `h=u=v`. Also `p/(XY)≥4−1/X−1/Y`.
  This was proved by hand only; the replay checks the forward direction.
* **At most one cut with `u=v`.** u increases strictly along the word and v decreases strictly. ✓ (asserted on every word)
* **(7) and the wrapping case (8 hits).**
  * With `X≥Y`, `k>0` and `k≡3 (4)`, we have `h=(X+Y)/k≤(X+Y)/3<X`. So `h=u`, `u≡v (Y)`, and (6) becomes
    `X(v−u)=(4Duv−H)XY`. The converse substitutes back.
  * **The "iff" was checked in both directions.** `b∈{4D,4D+1}` holds. `b=4D` forces `s=t=1` and `k=X+Y`.
  * `b=4D+1` gives `s/X+t/Y>1`, and then the two adjacent letters are never both ≥3. ✓
* **M−2 twos (6 599 instances).** If the left neighbour is `M≥3` and `s/X+t/Y>1`, the right wing begins with at least `M−2`
  twos. I checked this **strictly**, without truncating at the wing length. The hand proof is that the letter 2 maps
  `y=Y/(Y−t)` to `y−1`, and `y>M−1`. ✓
* **Crossed identity used in §7.2.** `X_jY_i−X_iY_j=p·K(b_{i+1}…b_{j−1})` was checked for **all** pairs `i<j` in every word. ✓

**Reading.** (6) is exact and the scale reading ("hit by integrality when `kuv<XY` and `Xu+Yv≤XY`") is correct. §6 makes
no claim that the inequality can be forced, and I found nothing that forces it.

## 3. §4: separations

### 3.1 What holds

* **Opening paragraph.** The residual `4(X′Y+XY′)/(pbXY)` is correct. Splitting it into separate terms forces `4X′|bX` and
  `4Y′|bY`, hence `lcm(X′,Y′)|b` and `gcd(X′,Y′)|p`. So `X′Y′|b`, which is Z68_SIGN Thm 3's contractible case. ✓
* **Construction.**
  * π is 1 off q and a nonsquare at q, so p≡1 (8) and every prime `ℓ<q` is a residue by reciprocity. The least nonresidue
    is therefore exactly q.
  * "Avoids all seven families" uses the sterile measure of `notes/z80/R17_WALK.md` (q≥83 or q=73, cross-reviewed there).
  * I confirmed from `sources/elsholtz-tao-1107.1010.pdf` that Prop 1.9 lists 4 Type I and 3 Type II families, and that
    "solvable by polynomials" allows rational coefficients that are integer-valued on the class. The note uses it in that
    sense.
  * The step "smaller progression avoiding the finitely many closed classes, then Dirichlet" is correct.
* **Part A.**
  * The ceiling/grid argument (division, then a fixed-sign proper part) is correct.
  * Length 2: `A|p+1`, `v₂(p+1)=1` and `(2/p)=1`, so the odd part d is `≡3 (4)` and the (★) triple is polynomial. ✓
  * Imposing `p≡−1 (r)` with a fresh `r≡3 (4)` gives ES through `4/p=1/(BC)+1/(pC)+1/(pBC)`, `p=Bd−1`. I checked the
    algebra.
  * I did **not** re-derive the length-3 slot coordinates of `DEDEKIND_ES.md` Thm 4.5; I accepted them as cited.
* **Part B for `δ=0`, and for `δ=1` with `4D(0)≠1`.**
  * The large-D inequality `0<4hW−p=(hp^{1−δ}+v)/d≪p²/D` was re-derived. ✓
  * Constant D or k: ✓
  * Affine k: the correct step is `k | C(Aw−Bd)`, not `k|Aw−Bd`. This is a harmless typo, because the conclusion
    `max(d,w)≫p` survives.
  * Strictly, the large-D case also uses `g→∞`, which is the Dickson-built property. The sentence "the large-D
    inequality … use[s] no tuple hypothesis" is true of the inequality alone.

### 3.2 The gap in part B (required fix)

The note writes `z=p^δD` with `D(0)≠0` and says the residual `k/(pD)` with `k=4D−p^{1−δ}` has `(k,pD)=1`. For `δ=1`,
`k=4D−1≡4D(0)−1 (mod p)`. So **p divides k whenever `D(0)=1/4`**, i.e. `z = P·D(P)` with `4z ≡ P (mod P²)`. This is exactly
the p-divisible coordinate of Type I shape: the other two denominators are prime to p. In that case the true two-term
criterion is for the reduced fraction `(k/p)/D`: coprime `u,v` with `uv|D` and `(k/p)|u+v`. The note's criterion
(`uv|pD`, `k|u+v`, `u+v≥k`) misses these solutions, so none of the size arguments apply.

**Concrete instance.** `F={P(3P+1)/4}`: `D=(3P+1)/4`, `k=3p`, residual `3/D`. This is solvable as soon as D has a prime
factor `≡2 (mod 3)` to an odd power. Exact checks:
* At the repository's §1F adversary `p=11119687681`, `D=41·379·536699` and
  `4/p = 1/(p(3p+1)/4) + 1/2847724894 + 1/116756720654`.
* At `p=3153419441929`, `D=179·2003·6596431` and the triple
  `(p(3p+1)/4, 792759077580, 141903874886820)` works. Both were verified with exact fractions.
* At 3361, 229849, 322030801 and 8813281, D has no such factor and there is no triple of this form.

Along the note's sequence nothing controls the factorization of `(3p+1)/4`. Primality is imposed only on
`(p+k)/4/D_k`, k≤T, and on p. A sequence that is otherwise generic should therefore have `p(3p+1)/4` as an ES denominator
for all but a thin set of its terms. **"Passing to a subsequence for any fixed finite list" therefore does not prove B for
this F.** B is not shown false: with an F-dependent construction it is probably true. But as written it is unproved
precisely for polynomial Type-I p-coordinates, which are among the most natural "single output coordinates".

**Required fix (choose one):**
* (a) Exclude `f=P·D(P)` with `D(0)=1/4` from part B and from the scope sentence ("polynomials of any degree …").
* (b) Make the stage construction depend on F. For each such f whose D splits into linear factors over ℚ, add those factors,
  suitably normalized, to the Dickson tuple. Their admissibility at π is automatic, since `D(π_ℓ)` is an ℓ-adic unit at
  ℓ≠q and π_q is irrational. Then `uv|D` again comes from a finite list of polynomials and the forbidden-triple argument
  closes. If D has an irreducible factor of degree ≥2, this needs Bunyakovsky/Schinzel H and the label must say so.
  Ordinary Dickson for linear tuples is not enough.

Also correct the sentence "`(k,pD)=1`" itself. Part A is not affected, because it has no two-term step. Before any master
file quotes §4, part B's label and scope must be adjusted. At `8eb547dec`, `git grep` found no WILD quote in
STATUS, WAVES or FRONTIER, so nothing has to be fixed immediately.

## 4. §7: forcing the complementary block at the critical product

* **Bettin–Chandee (1.2).** I read Thm 1 in `sources/bettin-chandee-1502.00769.pdf` p.2. The factor is
  `(1+|ϑ|A/(MN))^{1/2}`, the sum runs over `(m,n)=1`, and the phase is `e(ϑ a m̄/n)`.
  * Here `ϑ=−p`, `a=j`, `m=Y` and `n=X`, so `|ϑ|A/(MN)≍J`. This is the note's "`(1+pJ/p)^{1/2}≪J^{1/2}`" ✓.
  * The norm product is `|I|J^{−1/2}`.
  * The two terms are `p^{.475}J^{.35}` and `p^{.4375}J^{.5}`. With `|I|≈p^{.49}` and `J≤p^{.011}` the maximum is
    `.49+.475+.00385=.96885`, below `.97=` the main-term exponent of `Δ|I|²` ✓.
  * The Erdős–Turán term `|I|²/F=p^{.969}` is also below `.97`.
  * The sign projector `(1−χ(X)χ(Y))/2` splits into product weights. Coprimality is built into BC's sum.
  * These are **narrow margins** (`p^{.00115}`, `p^{.001}`) but valid.
* **Size estimates.**
  * `4−p/(XY)∈(7.9Δ,8.2Δ)`, which gives `b=5` (4 and 6 are impossible by the range of `s/X`, `t/Y`).
    `t/Y∈1−a/h+(3.9Δ,5.2Δ)`. ✓
  * The continuation formula `1/[[d₁…d_l,T]]=a/h+1/(h(hT−h₀))` follows from determinant one; I verified it exactly for all
    `h<60`.
  * The next letter is `⌈T⌉≥p^{1/200}/4`. The window stays inside `(0,1)` because `a/h≥p^{−1/400}≫Δ`.
  * `K(W)=4h²`. For `a=1`, `W=(h,5,2^{h−1})`.
  * The neighbouring products `s(5Y−t)` and `(5X−s)t` are `≍p` only for `a/h` in a compact subset, as the note says.
  * Distinct words: a word has **at most one** center with `X∈I` and letter 5, because each 5 quadruples the prefix
    continuant and I is narrow. This is stronger than the note's `O(log p)` and costs nothing.
* **§7.2, the exceptional words.**
  * Fixing z, a divisor and a split determines A through `XA≡Y`.
  * Crossed products: given `κ=K(between)≤p^{.3}`, the other product is `d±pκ`.
  * `f(p)≤p^{3/5+o(1)}` is ET Prop 1.7, read in the PDF: `f_I≪n^{3/5+o(1)}` and `f_II≪n^{2/5+o(1)}`, with f(p) bounded at
    primes.
  * `z≤p^{O(1)}`. The total is `p^{.6+.3+o(1)}`. ✓
  * Statement scope: this is a count comparison at fixed p, and the note says so.
* **Pooling (`|E|≤p^{.4877+o(1)}`).** The main term is `|E|p^{.48−o(1)}`, using Möbius plus Burgess for `d≤p^{.1}`. The
  error is `p^{.96885}√(|E|/|I|)`, which gives `|E|≤p^{2(.96885−.48−.245)}=p^{.4877}` ✓. The ET zero mode is again within
  `p^{.001}`.
* **Shorter side (every X).** `|Σwχ|²≪X·L+L√p log p=p^{.99}+p^{1.04+o(1)}`, so `|Σ|≪p^{.52+o(1)}`, against a main term
  `≫p^{.53−o(1)}` ✓. This uses Weil for `χ(Y(Y+jX))` with distinct roots, since `jX≢0 (p)`.
* **§7.3.** From `k=sY+tX−XY`: `hk=eY+fX` and `(4hX−e)(4hY−f)=4h²p+ef` ✓. In the forced family `e,f≍h√pΔ` and `k≍p^{.99}≫X+Y`,
  so the direct split cannot fire there. `e=f=1` would give `hk=X+Y`, an exit.

**Limits.** §7 forces many copies of an exit **pattern** but proves that, outside `p^{.9+o(1)}` words, the listed products
are never ES denominators. Pooled labels cover almost all factors, but no specified product is shown to be an ES
denominator. The note's bottom line ("the missing step … Nothing proved here supplies it") is accurate.

## 5. §§5 and 8: finite checks

**Independent engine.** This is my own code, not the lane's. It used exact integers, sympy `factorint`/`divisors`, and the
completion test "∃ divisors `d,d′` of `px` with `d+d′≡0 (mod 4x−p)`". I proved this test equivalent to exact two-term
solvability when `gcd(4x−p,px)=1`, and asserted that condition in every test.
* **§8.**
  * Matches, pooled tests and same-word tests:
    * `8813281 (10,6)`: 2 matches, 0 same-word, 11 labels, 0/48.
    * `322030801 (10,6)`: 131 matches, 0 same-word, 543 labels, **1/101596**; the hit is `(8976,9009)`.
    * `11119687681 (80,16)`: 140 matches, 0 same-word, 676 labels, 0/156898.
  * Terminal counts: 0, 0, 0 for these three primes; 3361→0, 229849→2, 471241→0, 2031121→0, 266401→0, 8089→1, 260089→0.
  * Every match was asserted to have `b=5`, adjacent 2s, outer letters ≥L, continuant p and a negative denominator.
  * `16p+1=(16l−9)(16r−9)` was checked symbolically.
  * The escape triple `1/80864784+1/18231683184+1/13040757476762734026=4/322030801` holds exactly, and
    `gcd(8976,9009)=33`, as stated.
  * The full table and the F4 terminal statements agree with the note.
* **§5 F4 cut panels, independent.** 3361: 22 glues, 0 contractions, windows `{19,27,71,159,227}`, no exits. 229849:
  387 glues, 9 negative contractions, the same 10 exit windows. 322030801: 536 glues, 2 negative contractions, the same 28
  exits. 8089 and 260089 have the same windows and exits as the note.
  * At 8089 and 260089 my contraction counts are 4 and 23. The lane's 5 and 29 include the 1 and 6 glues that already have
    length three; with those added the counts agree, and the negative counts are 4+1 and 22+6.
* **§5 F1–F3 and the remaining F2/F4 totals.** Only the **lane engine** was rerun (`scripts/z86_wild.py`, 0.5 s). All numbers
  agree with the table. The lane overlap script was also rerun (22 s) and agrees.
* **Interpretation.** These are finite controls and the note labels them as such. Two of its sentences correctly guard the
  reading: "no claim that all other possible neighborhoods or products fail" and "the pooled factors … cannot form the two
  sides of one p-word".

## 6. Required and optional changes

* **R1 (required, §4 part B).** Fix or restrict part B as described in §3.2: the false `(k,pD)=1` and the unproved Type-I
  p-coordinate class `P·D(P)` with `D(0)=1/4`. Adjust the Theorem label and scope (Dickson is not enough for nonlinear
  irreducible D), and the Result line if it is quoted.
* **o1.** In the §4 affine case, write `k|C(Aw−Bd)`.
* **o2.** In §4, say that the contradiction in the large-D case uses `g→∞`, and so Dickson.
* **o3.** In §7.1, note that a word has at most one admissible center, which removes `/log p`. Also flag the `p^{.001}`
  margins.
* **o4.** The §0 Review line should list both reviews.
* **o5.** The §8 terminal statement could say that it counts words up to reversal with `l,r≥2`; that is what the replay
  matched.

## 7. Not checked

* The R17_WALK sterile-measure theorem, beyond its §0.
* The length-3 slot coordinates of DEDEKIND_ES Thm 4.5 in §4 A.
* The proofs of Bettin–Chandee, Burgess, Weil/Estermann and ET Prop 1.7/1.9. I used only their statements, read in the
  PDFs for BC and ET.
* The Dickson-tuple admissibility bookkeeping in §4 B beyond the gap above.
* §5 F1–F3, which were checked only with the lane engine.
* No Lean.

My scripts were `/tmp/wsup/sup_replay.py` (§§1, 6, 7, 8 and the §4 gap; 3 min 16 s) and `/tmp/wsup/sup5.py` (§5 F4).
Following the instruction to write only this report, they are not committed. Each was run with
`uv run --offline --no-project --with sympy python -B` and `ulimit -v` at most 4 GB.

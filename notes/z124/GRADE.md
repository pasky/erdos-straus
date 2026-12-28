# GRADE — two different prices at one first-lift cell

## §0

Result: At each large prime `p≡1 (8)`, `>p^.41` paired windows admit the sharp two-branch prices (3) at the marked first-lift cells (2), separated by `≍p^.020 d²` for each `d|L`, with the divisors of residue height `≤H=p^η` exactly those of `L=R` or `S` on the respective rows, for any odd coprime R,S with `(RS,p−1)=1`, `RS≤H^(1/4)` and fixed sufficiently small `0<η≤10^−4`.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [CURL](../z123/CURL.md) §§1,3, [RAMIFY](../z123/RAMIFY.md) §2.1 (axis itineraries), [FREEFORM](../z123/FREEFORM.md) §§6–12 including its inputs (in particular the internally reviewed signed ordinary-cell theorem (14), needed for the sharp upper bounds and hence branch comparisons; §11 for the global comparison), the lower-bound fundamental lemma of the sieve in dimension two, Mertens, and Elsholtz–Tao Prop. 1.7, `f_II(n)≪n^{2/5+o(1)}`. Ineffective through FREEFORM. No priority claim.

Scope: Actual undeleted paired-positive graph. The cells **approach an excluded rational center**, not stage-zero ordinary cells. The two branches are priced through a specified cut; the minus price also gives the least winding for a specified exterior exponent. This is not a high-cost obstruction between ordinary cells. The minimizer's exterior-exponent assertions concern the indicated cut with shortest prefix, forced for the unrestricted minimum through M, not asserted for the odd minimum through M. Asymptotic only: even `H≥3` needs `p≥3^10000` at these sieve parameters. No proof of winding one, ES, or eventual ES.

Review: Cross-model at `013406b08`, both ACCEPT-WITH-FIXES. [Opus](../../data/z124/xreview/REVIEW_GRADE_OPUS.md) `46bb3a80b`: §§1–5 by hand, symbolic algebra, five small branch checks outside the asymptotic range, ET bound checked; [Opus B](../../data/z124/xreview/REVIEW_GRADE_OPUSB.md) `202454c7f`: §§0–1,4–5 and price algebra, 48 toy rows plus negative controls, not the geometry. Upstream geometry and FREEFORM (14) taken as inputs; no asymptotic or odd-cover replay. R1–8, N1–4 and B F1–7 addressed below and in §0.

Triage: BARRIER-SCOPED (first-lift supply and the ordinary-cell comparison); no improvement to the unrestricted odd minimum.

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The odd upper bound uses the prime-level signed cover and a path to the opposite sheet; the theta sign is trivial at odd squares. The local inequalities alone do not rule out squares. |
| F2 numerator 8 | Two width-two tapes, no control of evenness of the ET multiplier; no implication at 241 for numerator 8, and 131 outside the prime class. |
| F3 composite | The signed comparison uses the prime-level overlay, common slits and expansion of FREEFORM; no such lower-to-upper argument at 4545. |
| F4 restricted | No ★, `II₁`, K4, unbased incidence or winning donor is assumed. The through-cell minimum is neither the global odd minimum nor a symmetric or specified Fricke minimum. |

**Screen.** Everything is at the same p, including the loss of entire Type II windows. The large population is of *obstructions*, not of solutions. No estimate for an average over p is used, nor is the one-sided tied divisor test inferred from characters.

## 1. Statement

Let `p≡1 (8)` be a sufficiently large prime. Fix a sufficiently small absolute `η>0`, `η≤10^−4`, and put `H=p^η`. Prescribe **any** odd positive `R,S` with

    (R,S)=1,      (RS,p−1)=1,      RS≤H^(1/4).

There are `>p^.41` pairs `E<Q`, no repeated label, with

    E,Q≡3 (4),       E,Q=√p+O(p^.45),       Q−E ≍ p^.45,
    p=E Q+4W,        p^.465 ≤ W ≤ 2p^.465.                         (1)

Write `k,k′,L` for either `E,Q,R` or `Q,E,S`. Write `X=(p+k)/4=k t+W`, `t=(k′+1)/4`. On **both** rows of every pair:

* `gcd(W,X)=gcd(t,X)=L`, and `X/L` has no prime factor `≤H`. The two X's are coprime. A divisor of X with residue `±a/b mod k`, `1≤a,b≤H`, `(b,k)=1`, must **equal** `a/b` as a positive rational number (plus sign). Thus all the divisors having these residues are precisely the divisors of L.
* No Type II solution uses denominator X. A Type I solution using X would need **two** divisors of X outside that small rational spectrum in the product test of §5; we do **not** exclude it.
* For **each** `d|L`, set

      s=X/d,       i=t/d,       v=W/d,
      M=[−k,−2v; 2d,−k′],       λ_σ=2v+2d+σ(k−k′),      σ=±1.      (2)

  M is a compact cell reached at its first lift from O by the unique normalized prefix pair `A^d B^i, A^s`. For a directed O-return marked at M, call the branch `+` or `−` according as the next f letter of the periodically repeated pair is A or B. With no remaining f letter the wrapped initial A counts as `+`. For each of these two branches the **least winding** is

      (k+k′+2√p)/(4λ_σ) + O_ε(p^ε)                                 (3)

  for every fixed ε>0. The same estimate holds imposing odd winding. The minus price (3) also holds when asking only for the exact initial normalized second-tape A exponent s, **with no other prescription**. In fact every such return can be retimed through M on the minus branch, and the constructed upper bound uses exactly s.

The prices are `≍p^.035 d` and their difference in absolute value is `≍p^.020 d²`. Since `λ₊−λ₋=2(k−k′)`, minus is cheaper iff `k<k′` (also imposing odd winding); reversal under the row swap is automatic. At the indicated cut with shortest prefix every *unrestricted* minimizer through M has this exact exterior exponent s on the smaller-k row and none does on the larger-k row, by §3's next-g-letter test. In particular with `d=1` on both rows the effect requires no nontrivial reserve. The global odd minimum cannot visit any of these cells for large p, by FREEFORM. The same is true of any return of winding `o(p^.035)`, even permitting all retimings.

## 2. First lift and what one exterior letter run forces

Use original charts and `D=diag(p,1)`, `A=[1,0;2,1]`, `B=[1,−2;0,1]`. On a directed path f uses A,B, original g uses `B⁻¹,A⁻¹`, normalized g renames these A,B. The standard ideal quadrangle has vertices `0,1,∞,−1`. A prefix pair has chart `Y⁻¹ D F` with F the f word, Y the original g word. An open overlap realizes such words by joining interiors generically: the two reduced itineraries are forced by the tile trees, and a common slit cannot be traversed with the required signs (EISEN §§8,10). Use this also between two ordered pairs of cuts. The winding of a closed nonempty directed O-return is one quarter the total switches on the two tapes.

By multiplication `B^s D A^d B^i=M`. Indeed `s=i k+v`. Both chart points at f-coordinate `√(−1)` are uniformly interior in a fixed joint compact since `M/√p→−I`. Moreover `2v<k`, `2d<k′`, `2v>|k−k′|`, hence both `λ_σ>0`, by (1) and `d≤H^(1/4)`. M sends `0,∞,1,−1` to `2v/k′,−k/(2d),(k+2v)/(k′−2d),−(k−2v)/(k′+2d)` respectively. None is a standard vertex: the last two could equal `1,−1` only at `λ₊=0,λ₋=0` respectively. The overlapping quadrangles share no ideal vertex, so the cell is compact.

The polar angle `arg(tr M+√(−1)(M₂₁−M₁₂))` lies strictly between 0 and π and is reached at its first lift by CURL §3. Every shortest approach therefore uses at most two runs on each normalized tape. Neither tape is empty since otherwise the other would be pure and the lower-right entry 1. By CURL (5), any such pair has initial exponents `d+j′k,v+i′k` of product X, with `i′,j′≥0` its f and normalized g second exponents. The small rational test in §4 gives `d+j′k=d`, hence `j′=0,i′=i`. This proves uniqueness of the **words**, not of their interleavings. For the unrestricted minimum through a marked M, any prefix at a higher lift could be replaced by this one at strictly lower price (CURL §1). That replacement need not maintain parity.

Now consider an arbitrary return whose normalized g initial A exponent is s. Use the attracting ideal endpoint of the periodically repeated pair, with f-coordinate z and original g-coordinate `p z`. Both cyclic itineraries are reduced. Equivalently use the axis of [RAMIFY](../z123/RAMIFY.md) §2.1: on each tile tree its ray crosses the specified sides. The f word starts `A^u B^j A` with `j≥1`, since it begins and ends in A and cannot be pure (EISEN §8). Thus

    2s−1 < p z < 2s,       2u−1 ≤ 2u−1/(2j−1) < 1/z < 2u−1/(2j).

These follow by applying the starting powers to the next exit intervals (in f after the two runs, `(0,1)`; in original g after the first run, `(−1,0)`). Since `p=4ds−k`, `s≫p/H`, and `k,d=o(s)`, the first interval puts `1/z` between `2d−1` and `2d`, forcing `u=d`; then `2d−k/(2s)<2d−1/(2j)` gives `j>s/k=i+v/k`. Thus the prescribed cut is available with its next f letter B. This is a whole projected exponent condition; a particular occurrence of a segment on one of the slits is not assumed to be available.

## 3. Mandatory loss and the first ordinary contact

The corner product and forced alternating fans adapt [REDUCE](../z123/REDUCE.md) §1 (2) and FREEFORM §2 (2)–(3). Here we price each branch at a nonsymmetric first lift, attain the AM–GM bound up to a subpower error, and identify the minus price by one exterior exponent. In the current charts put

    w=(k z+2v)/(k′−2d z),        x=1/(σ−z),         y=1/(w−σ).

First use real ideal endpoints. A directed future has `z∈(0,1)` on the plus branch or `z∈(−∞,−1)` on the minus branch. In g it must have `w∈(−1,0)∪(1,∞)`. Since `2v<k` and `2d<k′`, w has the sign of z on the respective intervals, so `w>1` in the first case, `−1<w<0` in the second. **Next-g-letter test:** these are respectively `B⁻¹` and `A⁻¹` in original g, thus A and B in normalized g. With the shortest prefix `A^s` on that tape there must still be a B (EISEN §8), so plus extends the initial run and minus ends it at exactly s. In both cases x and y are positive. Write `a=k+2σd`, `b=k′−2σd`, `λ=λ_σ`. Then

    y=(b x+2d)/(λ x−a),        (λ x−a)(λ y−b)=p.                    (4)

The two factors are positive, and `λ≍p^.465/d`. Hence

    x+y ≥ (k+k′+2√p)/λ.                                              (5)

The f corner coordinate is x and the g corner coordinate is **−y**. Both changes are integral determinant-one transformations, sending the indicated color-1 vertex to ∞. In each the starting tile is between verticals at 0 and 1 for `σ=+1`, at −1 and 0 for `σ=−1`. The cusp fan consists of successive tiles of width one (the other two sides are semicircles of diameter 1/2). Each vertical traversal to the right in f and to the left in g is forward; the successive letters in a fan alternate since consecutive sides incident at color 1 have different letter names. Therefore these ideal ends force at least `x−O(1)` and `y−O(1)` alternating letters. They cannot overcount the switch budget of one period: the period seam is `A|A` in f and `B⁻¹|B⁻¹` in original g (EISEN §8). This proves the lower bound (3), independently of the prefix to M. The axis need not itself visit the marked dual cell: the two individual tree itineraries after the prefixes suffice.

**Sharpness.** Put `T=√p/λ`, `x₀=a/λ+T`, `y₀=b/λ+T`. We move from M far along both fans, but only to within bounded total length of the lower bound. For real `x=x₀+h` one has

    x+y=x₀+y₀+h²/(T+h).

Write `c=σ/2` and take `x=n+c` with n integral. On `√T≤h≤3√T` the correction varies over an interval of length tending to 8, monotonically with mesh `O(T^(−1/2))`. Choose n so the fractional part of `x+y` tends to a fixed irrational `β∈(0,1/4)`, and put `m=⌊x+y⌋−n`. Both n,m are positive and tend to infinity uniformly. In the recentered corner coordinates

    X₀=x−n,              Y₀=−y+m,

(4) now gives a fractional linear change tending to `Y₀=X₀−β`. Indeed at `X₀=c` the value tends to `c−β`, the derivative is `T²/(T+h)²→1` and the pole goes to infinity. In particular the interior point `X₀=c+2√(−1)` maps uniformly into the interior of the g strip tile. This proves overlap after exactly n and m consecutive fan steps. The f and g trees from M prescribe just these traversals; an opposite-arrow common slit would contradict the two itineraries, not give a free step. At the minus corner these steps start with B in f and `A⁻¹` in original g, so s is indeed complete.

For clarity, these terminal cells are **ordinary** for a suitable fixed hierarchy of FREEFORM §12. Returning from a translated corner tile to its standard quadrangle changes the centered coordinates by one of finitely many fixed rational maps: the translated shape is fixed, its two possible non-color-1 vertices alternate in color, and a map of ideal quadrangles is determined by the vertex matching. Thus there are finitely many limiting chart matrices projectively, none rational up to scaling, by the irrational translation. There is a uniformly interior witness in a fixed joint compact. First fix that compact and one for the reflected terminal anchor below; then the finite rational lists of FREEFORM §§7,12. The witness excludes a sandwich for small enough tolerance by the straightened-line test there, and the limiting marked lattices miss the finite rational centers, so take the exclusion radius small enough. No such argument applies at M itself, where the normalized limit is `−I`, a simultaneous opposite-arrow match.

For a final leg to O use the reflected reverse of one of FREEFORM §11's forward strong anchors. It has `O(log p)` switches and may be lifted backwards from either desired sheet of O. Its ordinariness extends FREEFORM §12 by the same proof: reflection preserves compact interior clearance and rationality up to scale, so the reflected limits also miss the finite rational lists. By FREEFORM (14) connect the two ordinary endpoints in the signed graph in `O_ε(p^ε)` actual edges, using the sheet on the initial side determined by the real prefix and fan traversals. Prescribing the opposite O sheet gives odd winding. This uses (14) **in the full graph**, not in the subgraph induced by ordinary cells. The original prefix has one switch, and `n+m=x₀+y₀+O(1)`; the bounded number of joins changes the total switch count by `O(1)`. This proves (3). Finally the leading terms differ in absolute value by

    (k+k′+2√p)|k−k′|/(2λ₊ λ₋) ≍ p^.020 d².

Take ε smaller than .020. The cheaper branch follows from the sign of `k−k′`. This comparison prices the actual two exits of a marked first lift, not paths to two unrelated midpoints.

## 4. Prescribing all small rational residues, on both rows

First assume (1), `gcd(W,X)=L`, and `X/L` free of primes `≤H`. If `B|X`, `D₁=X/B`, and `B≡δ a/b mod k`, `δ=±1`, `1≤a,b≤H`, `(b,k)=1`, write

    b B=j k+δ a,            a D₁=l k+δ b W.

These follow from `X≡W mod k`, and j,l are nonnegative since `H W=o(k)`. If `j=0` we have the claimed equality. If `l=0`, then `W|aD₁`, impossible since `gcd(W,D₁)≤L` but `W>H L`. Otherwise `abt=jlk+δ(jbW+la)` gives `jl≪ab`: for `δ=+1` drop the extra positive terms, and for `δ=−1` use `lk−bW≥lk/2` and `la≤jlk/4` to get `abt=j(lk−bW)−la≥jlk/4`. Thus `j,l≪H²`, and exactly

    (4jl−ab)k = ab(k′+1−k)−4δ(jbW+la).

The right side is `o(k)` by `H³W=o(k)` and (1), yet cannot be zero since `H²(|k−k′|+1)=o(W)`. This proves the small rational test; all actual small divisors are precisely those of L.

**Simultaneous construction.** Set `x=(p−1)/4`. Take all even C in

    √p/2+p^.40 ≤ C ≤ √p/2+2p^.40,          C≡−x mod RS.

Put `N=x+C`, `u=C−t`, `E=4u−1`, `Q=4t−1`. Then

    X_E=N−t=x+u,       X_Q=N−u=x+t,
    W=N−4ut=N−C²+(2t−C)².

Take `2t>C` and `p^.465≤W≤2p^.465`. Since `C²−N≍p^.90`, this restricts t to an interval of length `≍p^.015`, giving (1). In that interval take the progression

    t odd,       R|t,       S|u,

of step `2RS`. Both X's are odd. Sieve the progression indices so that `(N−t)/R,(N−u)/S` are both free of primes `≤H`. At any odd prime not dividing RS each form eliminates one class; at a prime of R the second form is a constant unit since `x+t≡x`, and the first eliminates just one, and similarly for S. Thus everywhere there are at most two forbidden classes and strictly fewer than the prime, none at 2. The lower-bound fundamental lemma in dimension two gives

    ≫ p^.015/(RS log² p)

survivors per C. Explicitly one may use level `p^.007`, each squarefree modulus n having counting error `O(2^ω(n))` by CRT, hence total error `≪p^.007 log p`. Mertens bounds the density below by `≫1/log² H` and gives the dimension-two upper product condition. Take η fixed small enough for `.007/η` to be above the absolute lower-sieve threshold.

Remove any survivor with a prime `>H` shared by N with either X, or by the two X's. Such primes divide `N(2x+C)` and so number `O_η(1)` at fixed C. They do not divide the progression step and remove `O_η(p^.015/(RS H)+1)` indices altogether. Consequently `gcd(X_E,t)=R`, `gcd(X_Q,u)=S`, and the X's are coprime, using also the sieve and the coprimality hypotheses. Since `gcd(X_E,E)=gcd(X_Q,Q)=1`, the same gcd statements hold with W in place of t,u. This proves the claimed supply before the Type II deletion, of size

    ≫ p^.415/((RS)² log² p).

No label repeats: given k, `k′=(p−4W)/k` lies in an interval of length `4p^.465/k<1`, and the ordered labels recover C,t. Each Type II solution has exactly one p-free denominator, so these `X_k<p` give at most one label per solution. Thus at most `p^(.4+o(1))` labels can have such a solution by Elsholtz–Tao Prop. 1.7. Remove each pair containing such a label. This still leaves `>p^.41` pairs. No Type I count of that strength is used.

## 5. Joint failure and the outstanding test

At each retained k, Type II with X is already absent. By the classical two-divisor criterion (Rav; compare ET §2 and [CUTS](../z120/CUTS.md) §2), `k/(pX)` splits into two unit fractions iff `pX` has two divisors opposite modulo k. Indeed after cancelling their gcd, say they are u,w with `u+w=h k`; the completing denominators are `h pX/u,h pX/w`. Conversely writing those denominators as `g w,g u` with coprime u,w gives `k g u w=pX(u+w)`, hence `uw|pX` and `k|u+w`. If the original divisors have matching p-placement both completing denominators are p-multiples (Type II); with opposite placement `p∤h` and exactly one is a p-multiple. The latter case is equivalent to two divisors `A,B` of X satisfying `4AB≡−1 mod k`: in `p A≡−C₁` use `B=X/C₁` and `4X≡p`, with all factors units. Neither A nor B can have rational height `≤H/4` modulo k (numerator absolute value and positive denominator, denominator a unit): a negative residue is itself forbidden, and a positive `a/b` would require the other to have the forbidden residue `−b/(4a)` of height `≤H`. In particular putting `Y=X/L`, neither can be supported just on L.

Thus ES failure entails **simultaneously** for both coprime residual factorizations of every retained pair from §1, allowing every divisor of L in each slot,

    4 a b J K ≢ −1 mod k       for all a,b|L and J,K|Y, J,K>1.       (6)

The product may use the same prime twice. The Type II ratio test already fails unconditionally on these rows. The price gap holds at every sufficiently large prime `1 mod 8`, soluble or not.

**Assessment.** For `Z={2 a J mod k : a|L, 1<J|Y}`, a strict deficit `|Z∪(−1/Z)|<2|Z|` is **just a restatement** of a violation of (6), by injectivity of `z↦−1/z`. Neither the sieve nor the branch prices give this deficit, and I would not assume a hit in this sparse band. The polynomial loss precedes the ordinary comparison and does not distinguish solubility. Improving the ordinary connector alone would not supply the missing non-averaged control of residual divisor products.

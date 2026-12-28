# TOUCH — which reversed streets survive the Fricke midpoint?

## §0

Result: At exact one-tape touch, *any* mixed-center gap must stop strictly inside runs at both outer ends, with at least one of its two halves a single power; *any* equal-center gap is excluded at odd degree below nine for half-cost donors. Mixed touch actually occurs at 3361 with two degree-two donors. §6: each one-sided packet has a two-diagonal switch paying `II₁` under one divisibility, with a pair of one-sided packets ((10) and (12)) at 261601.

Label: PROVED rel. [THREE](../z122/THREE.md) §§8–12 (Fricke midpoint, retiming and descent), [EISEN](../z114/EISEN.md) §§5,6,8,10 (positive realization, period and Type II), [WINDSEMI](../z116/WINDSEMI.md) §§5,18 and [LOAN](../z122/LOAN.md) §§2–3 (ordered cuts and signed run formula). Elementary continued fractions and integer matrix multiplication below.

Scope: §§1–5 use the undeleted graph with given donors or an actual one-tape loan. §6 is an arithmetic implication from a single packet, not a loan-supply theorem. No donor supply at arbitrary prescribed primes; not ES or eventual ES.

Review: cross-model [Opus](../../data/z123/xreview/REVIEW_TOUCH_OPUS.md) at `529c561b2`, ACCEPT-WITH-FIXES on §§0–5 at `edeec0153` and §6 plus §0 change at `01bd0f1de`; F1–F9 addressed. Hand-checked algebra, inequalities, run counts and examples; randomized exact replay of row ratios, continued fractions and diagonal signs, and exact replay of the 3361 midpoint and displayed P,C,D matrices. No independent geometry, upstream proofs, graph search, `II₁` census, 261601 primality, Φ-based winding replay or replay of the alternate (12) donor at 3361; full coverage in review §1.

Triage: METHOD-CX (mixed touch at an `II₁` miss); structural refinements of the loan test

STATUS delta: none

|Screen|Where it enters|
|---|---|
|F1 odd squares|Odd signed winding requires negative Jacobi sign, impossible at odd squares by EISEN (5).|
|F2 C-even, numerator 8|Two width-two shears give 4. No guarantee of even ET multiplier; no transfer at 241. 131 is outside the prime class.|
|F3 composites|Prime-level cell geometry and common/private dichotomy of EISEN §8; no such construction assumed at 4545. A winding-three return alone does not force Type II.|
|F4 restricted|The `r≤7` equal-center half-cost test pays `II₁`, hence cannot work at 13,37,97,181,193,3361. The mixed test below is **not** such a payment. No restriction to ★ or the López lines.|

## 1. The two missing words

Fix a prime `p≡1 (4)`. Use the original relative charts of THREE §8, but always *describe words* in normalized letters `A=[1,0;2,1]`, `B=[1,−2;0,1]` on both tapes. Thus a normalized g word Y stands for `o(Y)=J Y J` with `J=[0,1;1,0]`. Set `Δ=diag(p,1)`. Reversal `rev` reverses the order of letters without negating them; star reverses and interchanges tapes. Choose a symmetric directed O-return P of odd winding `r>1`. At its Fricke cut write the prefixes as `F,G`, the suffixes as `rev G, rev F`. Then

    M=o(G)⁻¹ Δ F=[−U,z; z,−K],     UK−z²=p,    0<|z|<min(U,K).       (1)

Both U and K are 3 modulo 4, so `z≠0` by primality. Also `U,K<p`: for `K≤U`, `p−U=U(K−1)−z²≥U(K−1)−(K−1)²>0`, and likewise after interchanging U and K. P need not minimize *any* winding.

Take directed O-returns C,D of respective positive costs c,d with `c+d=r+1`. Consider the case of exact f coverage in THREE §9 in which neither donor already reaches the midpoint: C shares **exactly** F on f from the beginning, D **exactly** `rev G` on f from the end. On g the uncovered interval is `rev V · W` at the midpoint, i.e. V is a nonempty prefix of `rev G`, W a nonempty prefix of `rev F`. The matches are maximal in letters. By the median and ordered retiming lemmas the two endpoints and the midpoint are available in that order on P. These are geometric gaps, not just intervals on a circle of residues.

Write `X,Y` for D's two prefixes left after removing the shared suffixes. They end in letters opposite to the **first** and **last** letter of W respectively, whenever nonempty. Traverse D to this cut, then g backwards through W. We obtain

    Δ X = o(Y W⁻¹) M.                                                (2)

Indeed the endpoint before reversing has matrix `o(W)⁻¹ M`. The signed path to the midpoint followed by its star gives the signed symmetric return `D P⁻¹ D*` of winding `2d−r`. Its first reduced word is

    X rev(W⁻¹) rev Y.                                               (3)

There is no cancellation or joining of like runs at either end of the negative block by maximality. In fact **X and Y are both nonempty**. Otherwise if just one were empty, the word would have exterior runs of opposite signs: both exterior letters must be A up to sign by the common-side rule. That is impossible. The off-diagonals of its matrix have equal signs (or are both zero) by symmetry, so its diagonals have positive product. For an alternating product starting and ending at A and containing B, the diagonal product has sign equal to the product of the two outer exponent signs. Indeed the bottom-to-top ratio of the first column has the first exponent's sign, and the first-to-second ratio of the bottom row has the last exponent's sign, by dominance of the newly formed row or column with doubled nonzero powers. If both are empty, (2) forces the top left of M divisible by p, impossible. Write `s=#runs(W)`, `m=#runs(X)`, `n=#runs(Y)`. The signed winding formula for a symmetric word with positive exterior powers gives

    m+n−s = 2(2d−r)+1.                                              (4)

In fact four times winding sums the signs of the first tape's runs and its reversed copy with the two exterior signs omitted. In particular at `d=(r+1)/2` the two positive prefixes have just `s+3` runs together. All the same assertions apply from the other end to V and C, by reversing all words, with `z→−z` (reflection with traversal reversed).

## 2. A terminal continued-fraction comparison

Use the negative continued fraction notation `[a₁,…,a_h;t]=a₁−1/(a₂−…−1/(a_h−t))`, i.e. start at `a_h−t` and iterate `u↦a_i−1/u` for `i=h−1,…,1`. Write `[a₁,…,a_h]` for terminal parameter zero. Put `a_i=2·(i-th run length of W)`. The signed row in (2) has

    o(Y W⁻¹)₁₂ / o(Y W⁻¹)₁₁ = −λ  if W starts A,  1/λ if W starts B,
    λ=[a₁,…,a_s;τ],           −1≤τ≤0.                               (5)

Indeed original g inverse moves for normalized A and B update a row ratio `u=right/left` by `u−2` and `1/(2+1/u)` respectively. The initial Y ends in the opposite normalized letter to W's last: at a normalized B ending the ratio is in `(−1,0]`, at an A ending it is `>1`, by the two forward updates. Thus τ is the former ratio or minus the reciprocal of the latter. This argument also works when *all* letters on both tapes are interchanged and Δ becomes `diag(1,p)`, as will be done only in §4; the entry zero is for a pure normalized B word.

For the positive row of F, read the runs in reverse order, double them, and **omit the initial A-run** (omit nothing if the words have been interchanged to start B). The resulting fraction x, when nonempty, is

    x=F₁₁/F₁₂  if F ends A,     x=−F₁₂/F₁₁  if F ends B.

For G use **all** runs if it starts A; if the letters have been interchanged so it starts B omit just that initial B run (original g shear `A⁻¹` leaves the top row unchanged). This gives a fraction y with `o(G)₁₂/o(G)₁₁=y` at an A ending and `−1/y` at a B ending, for nonempty lists. These follow from the same shear updates. All fractions are strictly greater than 1. In cases where x,y are used below both lists will be nonempty.

**End test.** Compare x with λ. If W stops at a full run of `rev F`, before the end of `rev F`, then `x≤λ`: the first s entries agree and x uses a nonnegative terminal parameter. If W stops strictly inside a run, `x>λ` strictly: at the last matched digit `a_s+2−t>a_s+1≥a_s−τ` for the positive tail parameter `t<1`. The previous continued-fraction steps preserve strict order. Equality is possible only at a full-run cut. When the relevant run is F's omitted initial A the comparison uses `τ=−∞` on the positive side (drop the last digit, or evaluate its reciprocal as zero). W cannot exhaust `rev F`, since then D's g tape would end with Y's final letter, opposite to the forced last letter. The identical end test applies to y and the corresponding λ for V; V cannot exhaust `rev G` either. Only the positive list has this choice of truncation; the signed comparison never drops a digit of W.

## 3. Mixed center, arbitrary winding and switches

**Theorem M.** If the two central letters are different on f (and hence on g), then each outer end of the gap cuts *strictly inside* a run. At least one of V,W is a single power. Also `|z|<√p`. These conclusions require no bound on c,d or r. In particular a mixed-center touch with a switch on **each** side is impossible, not just at `r=3`.

By reflection suppose F ends B and G ends A. Then the top row of (1) gives

    x=(Ky−z)/(zy−U),    z>0,     (x−K/z)(y−U/z)=p/z²,
    x>K/z,   y>U/z.                                                  (6)

Here `z>0` follows from `x>0`: for `z<0` the numerator `Ky−z` is positive and the denominator negative, and (1) excludes zero. Since `Ky−z>0`, we have `zy>U`, and the two differences are positive by the determinant. W starts B, X ends A, and the top row of (2) gives `X₁₂/X₁₁=(K/λ−z)/(U−z/λ)≥0`. Thus `K/z≥λ`. For V from the other end write μ for its signed comparison fraction. Its donor's f prefix ends B, with finite top ratio `(−Kμ+z)/(U−zμ)<−1`. If `U−zμ<0`, this would give `μ<(U+z)/(K+z)<U/z` by `UK>z²`, contradicting `μ>U/z`. Hence `U/z>μ`. The end test proves both strict partial cuts.

Suppose `s≥2`. Then

    K/z ≥ λ ≥ 1+1/s,           0<x−K/z ≤ 1/(s(s−1)).                (7)

The first follows by comparison with all digits 2. For the second, x and λ lie between `[a₁,…,a_s]` and `[a₁,…,a_{s−1}]`. The distance between these fractions is the reciprocal product of their denominators by the continuant determinant, and the denominators are at least s and `s−1` by the all-2 recurrence. With `t=#runs(V)≥2` there is the analogous bound for y and `U/z`. The left side of (6)'s product identity would then be at most `1/(s(s−1)t(t−1))`, but the right side is at least `(1+1/s)(1+1/t)−1`, strictly larger. Thus one half is a single power. On that side the corresponding `K/z` or `U/z` is at least 2 by (5), and the other is greater than 1. This gives `p>z²`.

The long side in (7) uses the **actual digits** of K/z: up to its last run it is forced by the open unit intervals between `2j−1` and `2j` and the map `x↦1/(2j−x)`. This is not a two-cell average. A way to exclude mixed loans at a specified cell is to check the single-power side alone; §5 gives an arithmetic test for it when the donors have half cost.

## 4. Equal center: the low-degree test does not need a single run

**Theorem E.** Suppose `c=d=(r+1)/2` and F,G end in the same letter. Then `r≥9`, for arbitrary V,W. In particular for `r=3` the one-tape loan criterion of THREE §12 gives Type II unless there is a mixed touch of the precise kind in §3. At `r=3` two nonempty donors of total cost 4 either include Type II or both cost 2. The empty-donor and midpoint-reaching alternatives are as in THREE §§8,12. This conclusion is **not** asserting Type II from an arbitrary mixed touch.

If both prefixes end B, conjugate *both charts* by `[0,−1;1,0]` throughout this calculation, interchanging A and B, exchanging U,K and negating z. Thus the transformed prefixes end A and their initial letter is either A on both or B on both; (1)–(5) apply with Δ also conjugated, (4) since this renaming leaves signs unchanged. Take the orientation `z>0` by reflection. Set `u=z/K`. The top row of (1) now gives

    U/K=xy+u(y−x).

Indeed F's top ratio cannot vanish since `Ky−z>0`, so x is defined. Let N,L be the positive digit counts of x,y. Then `N+L=2r+1`, since the f tape of P has `2r+1` runs, joining F and `rev G` by merging one run. Exactly one initial run in total is dropped, as specified in §2.

In (2), X ends B. Write `a=−X₁₂/X₁₁>1`. Then

    a=(λ+u)/(U/K+uλ),    λ>x,     axy<λ.                             (8)

The first gives `U/K<λ−u(λ−1)`, hence `(1−u)(λ−x)>(x+u)(y−1)>0`. Now `xy=λ/a+u(1/a−λ−y+x)<λ/a`. Thus the comparison is strict: the cut is at a full run and `s≤N`. From (4), `m+n=s+3`.

For `s≥2`, let M₀ be the digit count in a, i.e. m minus one in the A-starting chart, m in the B-starting chart. Then `M₀≤s+2`; at `s=2` one even has `M₀≤3`, since in the B-starting chart Y must end A so has at least two runs. Thus `a≥1+1/M₀`. Also

    λ/x ≤ [(2 repeated s times);−1] / [2 repeated N times]
        = (1+2/(2s−1))/(1+1/N).

For the inequality, increase the terminal signed correction to 1, then decrease every digit to 2. The ratio increases weakly: for a common digit in position j the derivative of log of the fraction with respect to that digit is `1/(t₁ t₂²⋯t_j²)` for `j≥2`, where the `t_i` are successive tails starting at i (at `j=1` it is `1/t₁`). Each signed tail is larger, so the log ratio has nonpositive derivative. Unshared digits only increase the denominator. The displayed values follow by the all-2 recurrence. Hence (8) gives

    (1+2/(2r+1))² ≤ (1+1/N)(1+1/L) < (1+2/(2s−1))/(1+1/M₀) ≤ 5/4.

At `s=2` use `M₀≤3`; for `s≥3` even `M₀≤s+2` suffices. This excludes `r≤7`.

For `s=1` write `W=A^b`. If the chart starts A, X,Y are both two runs since both end B. Thus `a≥2`, `λ≤2b+2/3` by (5): `o(Y)` for `Y=A^S B^h` has top ratio `−2S/(4hS−1)`. If the chart starts B, one of X,Y has one run and the other three. When X is pure B, `a≥2` and `λ≤2b+2/3` again (`Y=B^S A^h B^j` gives `−2h/(4hj−1)`). When Y is pure B, `λ=2b` and `a≥4/3` by the three digits. Now `x≥2(b−1)+1+1/N` and `y≥1+1/L`. For `b≥2` their product exceeds `3b/2≥λ/a` and for `r≤3` it exceeds `3/2` even at `b=1`. This already proves the degree-three assertion.

**Finishing `r≤7`.** Suppose `b=1`. If V too is a single power this is THREE §§9–11. Otherwise put `δ=U/K−1`. We have

    (1−u)·4/15 + 4/225 ≤ δ = λ/a−1−u(λ−1/a).

The lower bound follows by expanding `xy+u(y−x)−1` about `x=y=1` and using `N+L≤15`. In particular `u<1/a`. In the first two alternatives above `δ≤1/3−13u/6`, so `u<.026`. In the last alternative `X=B^v A^h B^i`, and (2) in the B-starting chart gives `Q=4vh−1=U+2z≥11` (since `U>K≥3`). Thus `a=2i−2v/Q ≥ 3/2−1/(2Q) ≥ 16/11`, giving `δ≤3/8−21u/16`, so `u<.09`.

Repeat the top-row comparison at the other end, with new x,y,N,L,a,λ,s and **−u** in place of u. Here `s≥2`. We still have `a>1` and `λ>x` since `U/K−uλ=(λ−u)/a>0` and `(1+u)(λ−x)>(x−u)(y−1)`. Hence the full-run and ratio bounds above apply. Now

    y=λ/(ax)+u(λ/x−1+(y−1/a)/x) ≤ λ/(ax)+u(λ/x−1+y−1/a).

With `H=1+2/(2s−1)`, multiply by `1+1/N` and apply the ratio bound:

    (1−u)(17/15)² ≤ H/a+u(H−1−1/a).                               (9)

For `s≥3`, the right hand side is at most `7/6` by `1/a≤(s+2)/(s+3)` and `H>u` (at this maximal reciprocal the u coefficient is negative). But `.91·(17/15)²>7/6`. At `s=2`, using `a≥4/3` gives at most `5/4−u/12`, impossible at `u<.026`. This leaves only the B-starting chart at `u<.09`.

In that chart the new X ends B and has either one or three runs. With one run `a≥2` contradicts (9). With three, the new Y is `B^i A^j` and the reversed stretch removes `W'=A^e B^h`. By (2) with the reflected M,

    |X₁₁|=(1+4jh)(U−λz)≥5(U−λz).

Since `(λ−u)/a=U/K−uλ`, this factor `U−λz` is positive. Also `δ≤3/8`, while `δ=(1+u)(x−1)+(1−u)(y−1)+(x−1)(y−1)` with the new x,y. So `x<2` and `e=1`, giving `λ<2`. Therefore `|X₁₁|>5·.82 U≥5·.82·7>25`, whence `a≥3/2−1/(2|X₁₁|)>1.48`. Even `H=5/3` with that bound contradicts (9). This proves Theorem E. ∎

## 5. The mandatory single side at degree three

Return to the mixed orientation of §3 with `z=2h₀>0`, so that V starts A and W starts B. Suppose `c=d=(r+1)/2`. Here is a test with no path search for the single-run side. It is necessary on at least one of the two sides. Conversely for the corresponding **partial** run of a given P the test produces that side's donor, including a physical cut. It does not presume that a cost-one return exists.

* **`V=A^α`.** Use `E=U−4αh₀`. Require positive integers `Z,h,w,j` with

      w=hE−h₀,      p=4Zw−E,     q=4hZ−1=K+4jh₀.                    (10)

  Then C continues from the first shared cut with `B^j A^w, B^h A^Z`. This is the single-center charge also studied in [HALF](HALF.md). To verify (10) use (2) in the reflected orientation with `X=A^w B^j, Y=A^Z B^h` (these are the only run counts by (4)). In fact the relative matrix just before reversal is

      o(Y)⁻¹ Δ X = B^α [−U,−2h₀; −2h₀,−K].

  The two first-column entries are `p−4Zw, 2(w−hE)`. The lower right is `−q+4jh₀`. These entries and determinant p give both directions.

* **`W=B^β`.** Set `R=K−4βh₀>0` (positive by `K/z≥λ>2β` since Y ends A). There are two possibilities, with all exponents positive:

      X=A^u,            Y=A^S B^h A^I,
          R=4hS−1,  IR=h₀+S,  u=hU+(4hI−1)(βU−h₀);                 (11)
      X=A^u B^v A^i,    Y=A^S,
          R=4uv−1,  iR=βU−h₀+u,  SR=pv+h₀.                        (12)

  Indeed (4) gives the two shapes since X,Y end A, and the relative matrix is now `A^β M=[−U,2h₀; 2h₀−2βU,−R]`. In (11) the top row of `o(Y)` is `[−(4hS−1),2S−2I(4hS−1)]` and the bottom row is `[−2h,1−4hI]`. Compare in `Δ X=o(Y) A^β M` (the top row of `o(Y)` must equal that of `Δ X (A^β M)⁻¹`). In (12) compare the bottom row and top right in `o(Y)⁻¹ Δ X=A^β M` instead.

For sufficiency in either case, append the prescribed suffix of P to the two prefixes. The matrix identity gives a positive pair returning to O: their chart change at the seam agrees with that on P, so the two complete projections satisfy `Δ F_total=o(G_total) Δ`. Both are positive from A to A, with the old suffix nonempty on each tape by partiality. Thus EISEN §10 realizes the return; maximality holds by the differing letters. The median argument then gives the common cut. Its signed star double from (3) has winding one by the sign count, so its donor has the stated cost. Reflection does the same for C.

**A single switch, not an `II₁` payment.** At `p=3361` take

    F=(1137,35),       G=(1,1,6,4,40),        M=[−307,4;4,−11].

Here lists are normalized powers starting A. Check (1) by multiplication. The center is physical: the point `(4+i√p)/307` and its M-image are interior points of the two standard quadrangles by (1). Join from O, then use star (THREE §8); the full words are `(1137,35,40,4,6,1,1)` and its reverse, of degree three. With `α=16`, (10) has `E=179, Z=5, h=1,w=177,j=1,q=19`. At `β=1`, `R=3`, (11) has `S=h=I=1,u=1222` and (12) has `u=v=1,i=102,S=1121`. Thus actual degree-two donors include

    C: (1137,36,177),       (1,1,6,4,24,1,5),
    D: (1262,4,6,1,1),      (1,1,1,34,1137).

**CERTIFIED by integer matrix multiplication** (author and Opus): (1) and the return equations for the displayed P,C,D. The loan `D P⁻¹ C` has positive f tape `A^1222 B A^177` and signed g tape `A B A B⁻¹ A^(−16) B A^5`. **PROVED rel. THREE §§8–9 and EISEN §10** (geometry not independently replayed): the center is physical and both missing powers survive on an actual retiming. **Minimality rel. the `II₁` census in [STATUS §1F](../../STATUS.md) and THREE §8:** no `II₁` return exists at this p, so degree three is minimum through this center and minimum among symmetric odd returns. It is **not** minimum among odd returns. Ordinary Type II holds: e.g. (12)'s R gives `p+R=4·29²`; taking `a=1,b=29,D₀=29,d_ET=10` in EISEN §6 gives the solution with least denominator 841. That last divisibility at 29 is a separate arithmetic check, not a consequence claimed for all (12).

## 6. A two-diagonal switch on the single side

A one-sided signed packet from (10), (11) or (12) already suffices under the following test; the other donor is not needed. Keep the notation `z=2h₀>0` and the mixed orientation. This is a new choice of **both** diagonals, not a rescaling of the sign or of the center. In particular the output need not pass through M.

**Switch.** In each of the following rows, `k | L` pays `II₁`. The coefficients of the k tests do not involve a denominator of a putative positive solution.

|Equation|`L`|`k`|`q₀`|`E₀`|`d₀`|`σ,τ`|`n₀`|
|---|---|---|---|---|---|---|---|
|(10)|`Z`|`1+4αj`|q|E|`h₀`|`j,α`|h|
|(11)|`S`|`1+4βI`|R|`U+4I d₀`|`βU−h₀`|`−β,−I`|h|
|(12)|`u`|`1+4βi`|R|`U+4i h₀`|`h₀`|`−β,−i`|v|

Indeed in every row

    p=q₀ E₀−4L d₀,        q₀=4n₀ L−1,
    σ E₀−τ q₀=L−k d₀,      k=1+4στ.

For (10) use `jE=Z+αK−h₀`. For (11) start with `p=R U+4h₀(βU−h₀)` and `h₀=IR−S`; for (12) substitute `βU−h₀=iR−u`. Now write `T=L/k`, and set

    Q=q₀+4σ T,    H=E₀−4τ T,    n=k n₀+σ.

Expansion gives `p=QH−4T²` and `Q=4nT−1`. Since n is positive in all three rows, H is positive too. Thus `B=nH−T=(pn+T)/Q>0` and

    p=4TB−(T+B)/n.

This pays EISEN §6 with unit multiplier. The test in (10) has a second version `(1+4αh)|w` by interchanging `(j,Z)` with `(h,w)` and putting `d₀=jE−Z` instead: `p=(4jw−1)E−4w d₀` and `hE−α(4jw−1)=w−(1+4αh)d₀` by the displayed identities. The calculation is algebraic; no claim that the exchanged packet visits the same cell.

In particular the switch applies to the all-r single-run residual cases in THREE §§9–11. The proof of (10)–(12) only used the *local* letter of each half and maximality, not the other half, apart from choosing the orientation of z. For an A-run choose the reflected end with negative off-diagonal as in (10); for a B-run use the end with positive off-diagonal. In either case `α=1` or `β=1`. For A, THREE §9 gives B length 1 on the f prefix at the positive-z end; at the negative-z end too it is 1, since `j(U−4h₀)=Z+K−h₀`, `4hZ=K+4jh₀+1` and `U>K` imply `j(K−5h₀)<5K/4−h₀+1/4`, while THREE (17),(19) at the positive-z end give `K=4nS−1+4h₀>16h₀` since `S=U−K+3h₀`. For B, THREE §11 gives the (12) shape and `i=1` at both ends. Thus for A the (10) test is `5 | Z` **at the negative-off-diagonal end**, where `α=j=1`. For B the (12) test is `5 | u` **at the positive-off-diagonal end**, where `β=i=1`. No deduction of that divisibility for all parameters is claimed.

**One-sided packets, not two loans.** Take `p=261601` (prime by trial division through 511), `U=575,K=463,h₀=34`. The two packets are

    (10): α=j=1,   h=15,Z=10,w=6551,E=439,q=599,
    (12): β=3,     v=1,u=14,i=31,R=55,S=4757.

**Realizability only.** The following argument shows that these packets are available without assuming a winding-one donor. The `II₁` conclusion below uses only the arithmetic of (10), not this argument or the second packet. More generally if `p>4z²` with positive z in (1), put `l=⌊U/(2z)⌋+1, t=⌊K/(2z)⌋+1`. The state

    N=B^(−l) M B^(−t)=[−e,(ef−p)/z; z,−f],     e=U−2lz,   f=K−2tz

has `−2z<e,f<0` by parity. Its images of the ends of the imaginary axis have opposite signs. Thus the two open tiles overlap. The chart at M exists as in THREE §8, and changing its two tiles gives this N. Choose any directed path to N by strong connectivity. Go to M by the positive words `B^t,A^l`, legal by joining generic interior points of the two cells. The resulting symmetric return has both required partial runs: in the example `l=5,t=4`. Apply §5; the two donors are directed, of the same cost, at least two by the following elementary count: at degree one a symmetric f word has just one B-run. If F ends B and G ends A, G would be a pure A power. Then `o(G)⁻¹ Δ F` with `F=A^a B^b` has bottom row `[2a,1−4ab]`, hence `a=h₀`, `4h₀ b=K+1`. This fails here. Thus no winding-one input is used; no minimum is needed either.

The obvious square-root tests `h₀ | (K+1)/4` and `h₀ | (U+1)/4` fail. Also `h₀ ∤ (h,h₀)² Z` and `h₀ ∤ (v,h₀)²u` at the two packets, so the charge divisibility of LOAN (4) does not give this switch. But `k=5 | 10` gives `T=2,Q=607,H=431,n=76`, hence `B=32754`. This constructs a new degree-one return at p. As expected the switch cannot cover the packets at 3361: it would give `II₁`.

**Gap.** Even on a minimum symmetric return of degree three there can be honest two-donor touch without a symmetric payment. I have not deduced an asymmetric payment from (10)–(12) in general, forced those tests at arbitrary primes, or handled arbitrary two-tape loans. The equal-center bounds above do not exclude equal-center touch for all r. A sharper residual target than arbitrary detours is to couple the mandatory one-power arithmetic to the **forced opposite continued fraction** in (7), at a minimum over centers; positivity at one anchor or the negative sign of the central form alone does not give the second charge.

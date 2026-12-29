# BYPASS — the two ends of a switch-saving move

## §0

Result: At each large prescribed prime there are `≫p^(1/4)/K` consecutive strict odd-cost drops at prices `≍K`, `p^(1/8+δ)≤K≤p^(1/4−δ)`, by changing the two starts by `(+1,−1)` with the finish fixed (§3); for every odd `R≥3` one nearby retained exterior power can block all drops at a degree-R pair (§§4–6), but a one-diagonal refit outside that neighborhood really lowers to three on §5.2's classes at `R=5,7,9,11,13`.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8–10, [WINDSEMI](../z116/WINDSEMI.md) §9, [TILT](../z124/TILT.md) §§1–2 for the word rules, and [EXIT](../z123/EXIT.md) §3 for the unit-interior multiplication. §§2–3 additionally rel. [FREEFORM](../z123/FREEFORM.md) §§6–12 (its cited inputs; [GRADE](../z124/GRADE.md) §3 fan argument; (14) is internal-review only, not geometrically replayed in the GRADE reviews). §6 additionally rel. Assing–Blomer–Li Thm 2.1, PNT and the divisor bound; power variant additionally rel. Dirichlet GRH (unrefereed Lean verification as in [LIT_SCOUT](../z84/LIT_SCOUT.md) §2). Constants ineffective. No priority claim.

Scope: Full, undeleted based graph for primes `p≡1 (4)`. §3 is for true minima subject to the given end(s), far above the global odd minimum `p^o(1)` of FREEFORM. The obstructions at §6's primes are not even symmetric-minimum obstructions (both unrestricted and symmetric odd minima are one there). They concern arbitrary positive refits, not all signed exits; two types of ES payment are excluded in specific windows only. No uniform bound on the global odd minimum, or ES claim.

Review: Cross-model at `6c2e0db8c`, both ACCEPT-WITH-FIXES. [Opus A](../../data/z126/xreview/REVIEW_BYPASS_OPUS.md) `a9c254a53`: §§1–3 by hand, comparing the fan attachment to GRADE, §4 items 1–2 cost claims, 151,460 pairs (902,162 cuts, 1,966,622 marked pairs, including floating price comparisons), §5.2 table, 4545. [Opus B](../../data/z126/xreview/REVIEW_BYPASS_OPUSB.md) `1a0c7360c`: §§4–7, ABL statement (text extraction loses overlines), §5.3 counts by reading, §5.2 independent replay on 99,240 pairs; §1–2 spot checks. Neither re-audited the upstream geometry, ABL proof or priority. A1–7 and B's A1–2, B2–3, C1–2 addressed; in particular §4's reversal orientation (B3) added here, not independently reviewed.

Triage: METHOD-CX / BARRIER-SCOPED

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The odd return uses the nontrivial sheet of EISEN (5). The real inequalities by themselves give no return.|
|F2 numerator eight|The two width-two shears give 4, with no control of the extra ET multiplier parity at 241; 131 outside the input class.|
|F3 composite zeros|The no-wrap and access arguments use the prime graph. Even positive **unit-label** TILT rectangles of winding three do not by themselves imply one: at 4545 use the undoubled first list `(1,3,7,1,1,10,1241)` and its reverse (z126 MIN control, direct substitution); no Type II by EISEN §§6,9.|
|F4 restricted|One is full II by EISEN (7), not ★ or symmetric one (`II₁`, which fails at 3361). We deliberately put ★ elsewhere in §6; no inference from the symmetric obstruction to full II.|

Screening: In §§1–5.2 p is fixed; the counts in §§5.3–6 are used **only for adversarial soluble inputs**. No fixed-template coverage, character-to-class step, or estimate of pointwise payment by a power-sized main term. Retaining changed end powers does not mean retaining a whole projected turn up to inversion. The moving class for the unrestricted exit at one remains e.g. opposite divisors of `(p+e)/4` mod e; §5 tests actual divisors.

## 1. Two prices for a bypass in the whole TILT rectangle

Let `p≡1 (4)` be prime. Normalize by `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `D=diag(p,1)`, `J=[0,1;1,0]`. Positive lists F,G alternate from A to A and obey `D F=(J G J) D`. Winding (also called degree or cost) is the total switches divided by four. ★ denotes `p=4uBC−u−B` in positive integers. Letters A,B denote shears; subscripted A's and B's denote scalar fractions and prices; in §5.3 the local A,B are scalar coefficients. Use `r` for the **global odd** minimum, not the least symmetric cost or the minimum through a cell. Digits in continuants are twice the powers. A break below means an **interior** power greater than one, not a change of letter.

Mark two different runs on each tape, a left one and a later right one, freezing all the powers **through** the left pair and **from** the right pair. They need not be physically simultaneous. Allow the intervening pieces to change arbitrarily on both tapes. Write `s,s′` for the total numbers of runs strictly before and after the marks, each summed over **both** tapes, and `h,k≥1` for the numbers of switch intervals from mark to mark on f,g. Each run before the left mark counts the switch following it; each after the right mark counts the preceding switch. Thus the outside switch counts are `s,s′` and a candidate has `s+s′+h+k` switches. The exterior strings can come from different inputs, with any exchanges or legal scales made **before** freezing them.

At the left cut immediately before the marked runs take TILT (1)–(2)'s state `(d,x,y,z)` with `xy−dz=p`. Require positive d. For the marked doubled digits b,c set

    U=(b−1)d−x,   V=(c−1)d−y,    λ=(p−UV)/d,    B_L=(U+V+2√p)/λ.    (1)

For `B_R` take the cut before the right marks in the reversed lists, rectangle `E_{n−i,m−j}` for n,m total switches on the respective tapes. Write the state there as `(d′,x′,y′,z′)`, the marked digits as `b′,c′`. Set `U_R=(b′−1)d′−x′, V_R=(c′−1)d′−y′, λ_R=(p−U_R V_R)/d′, B_R=(U_R+V_R+2√p)/λ_R`. Assume `d,U,V>0` on each side. Then λ is an integer and must be positive for any return; reject a nonpositive λ before taking the quotient. At the two outsides, `d=1,x=y=0`, so positivity of U,V is automatic. This calculation is also usable at just one side with the length conditions below.

**Two-ended test.** If the two open intervals between marks both have a break, then

    h+k > B_L+B_R−2.                                                (2)

Consequently at `d,U,V,λ>0` on both sides, **among all lengths and costs** with `h+k≤B_L+B_R−2` there are at most two possible returns (rel. WINDSEMI §9 no-wrap and EISEN §8 common slits). One can recover at most one candidate per break-free tape by a linear congruence and a check of the partner, which may fail. No contact or prior input return is needed. In particular with `s=s′=0`, `B_L+B_R≥14` reduces the entire odd search through three at those four exteriors to these two candidates.

**Price proof.** Write `N,M` for the switch counts from the left marks to the respective final runs, including the intervals beyond the right marks. Take the negative continued fractions A₁,A₂ starting at b,c, of lengths `N+1,M` respectively (requires `M≥1`); alternatively use `N,M+1` (requires `N≥1`). In each case

    (d A₁−x)(d A₂−y)=p.

Indeed the extended rectangle has zeros at one step past the last switch in either direction, on the other tape's final switch line (TILT §1). Expanding at the cut and dividing by the two first-deleted continuants gives `d A₁ A₂−x A₂−y A₁+z=0`; this also follows by iterating TILT (2). Write `A₁=b−1+1/ξ, A₂=c−1+1/η`. A length-L list gives an effective length `0<ξ≤L` or `0<η≤L`: on a singleton it is 1. Otherwise `ξ=1+1/(T−1)` for tail fraction T, and prepending a 2 to that tail gives `T′=2−1/T` with `1/(T′−1)=1/(T−1)+1`, so if the first nonunit **after** the mark is i switches away then `ξ<i+1/2` (its tail beginning there is `>3`). We have

    λ = U/η + V/ξ + d/(ξη),      (λ ξ−V)(λ η−U)=p,
    ξ+η ≥ B_L,                                                       (3)

with both factors positive. Thus the two first-break distances from the left sum to `>B_L−1`. From the right they sum to `>B_R−1`. Adding proves (2). At outside marks, if just one tape has a break, choose the extra digit on that tape: then `B_L<h+k−1/2`. With no break requirement, `B_L≤h+k+1` at the outside.

**One-tape exception.** For a tape with no intervening break the unknown string consists of alternating single letters. Its length is fixed modulo two by the boundary letters. Project the tape from O back to O: its bottom row must be proportional to `[0:1]` modulo p. After removing the known prefix and suffix from this projective comparison, the only unknown is a power j of AB or BA, hence the comparison is linear in j (projectively the matrix is unipotent). There cannot be two legal lengths: their difference would insert a nonzero number of copies of one alternating pair right after the first mark. That number is `<p` by WINDSEMI §9, since p copies force a common slit. The incoming row line would be fixed modulo p by that power. Its kernel would be the parabolic fixed cusp, 1 for AB, −1 for BA, on the first exit slit of the inserted string. This is again a common slit. In a singular congruence one can check the shortest parity-compatible string separately, since every string containing a full pair with fixed incoming line is excluded. Once a full tape is known, the partner is fixed by conjugation and freeness. The same proof works on G by tape exchange. This proves the test.

## 2. Consequence at an actual minimum

At outside marks write the first powers as `(U+1)/2,(V+1)/2`, and the last as `(U′+1)/2,(V′+1)/2`. If f has no break and h switches, its bottom left entry up to sign is `h U U′+U+U′` by EXIT (6). Hence

    h U U′+U+U′ ≡ 0 mod p.                                          (4)

This is the §1 linear test in particular coordinates. If **both** tapes have no break, with h,k switches respectively, the positive pair equations are

    h U′=k V,    h U=k V′,    p=UV+U/k+V/h.                          (5)

For example these follow by writing the first matrix, up to sign, as `[1+hU′, h; hUU′+U+U′,1+hU]`; the lifts must also have the same sign. At any outside, whether or not a tape breaks, the strict slope bounds are `UV<p<(U+1)(V+1)` by (3) and the finite fractions (or EXIT §6).

**Global screen.** At *every* cut of *every* global odd minimum where `U,V>0` and at least one further switch remains on each tape, (3) gives

    λ ≥ (U+V+2√p)/(4r−s+1)   and   d < (4r−s+1)√p/2.

Here s is depth; use `N+M=4r−s` and `dλ=p−UV<p`. In particular `λ≥p^(1/2−o(1))` by FREEFORM. This does not require the special shuffle of TILT §4; it does require that both next labels exceed d. One can combine the two ends of *any proposed bypass* by (2), even on different shuffles, under the mark and break hypotheses in §1.

At any global odd minimum with all four `U,V,U′,V′` within `√p/(100r)` of `√p`, for large p, either

* `4r>B_L+B_R−2`, and both tapes have a break; or
* the lists are `(u,1,…,1,w)` and the reverse, with `2r` switches each, and

      U=2u−1,    V=2w−1,    U+V=2rλ,    p=UV+λ.                   (6)

Indeed `r=p^o(1)` by FREEFORM. This is the only use of global minimality here: the argument also applies with r any subpower upper bound on the cost (in (6) use the actual cost). If there is a break-free f tape, `h≤4r` and h is even, hence `h≥2` and `2U>(U+U′)/h`, so the integer in (4) divided by p differs from h by less than 1. Thus `p=UU′+(U+U′)/h`. The partner start is forced to be `V=U′` by the strict slope bounds: `V≥U′+2` violates the lower one and `V≤U′−2` violates the upper one since `|U−U′|<(U+U′)/h`. Now the reverse tape works by (5), and is unique. This is (6). Exchange tapes for the other case. In particular, at three with these balanced ends and outside (6), the two residuals `p−UV,p−U′V′` satisfy `max(λ_L,λ_R)>(4√p−O(1))/7`: if both are `O(√p)` then `U+V≥2√p−O(1)` and similarly on the right. No claim that a global minimum must be balanced. For other ends one still has (2) and the actual congruence (4), without replacing that congruence by an equality.

## 3. Strict drops at a prescribed prime; why they stop short

Here the cost **adds at two ends**, except for an explicit list of coincidences. This is different from the one-end asymptotic in GRADE §1. Fix `0<δ<1/16`. At **each** sufficiently large p as above take

    p^(1/8+δ) ≤ K ≤ p^(1/4−δ),       t=⌈√p/2⌉+1,
    L=4t²−p,     D₀=p^(1/4)/K,
    √L+D₀ ≤ a ≤ √L+2D₀,      a odd.

Use the end pair `U=2t+a,V=2t−a` in either order. Thus `λ_a=a²−L ≍ √p/K`, `B_a=(4t+2√p)/λ_a ≍ K`. Specifying even **one** of the two corresponding exponents `(U+1)/2,(V+1)/2` forces the other: `|U−V|=O(p^(1/4))=o(λ_a)`, `λ_a=o(√p)`, so the two-unit changes in the preceding slope proof are impossible. Define `m_a` to be the least odd winding with this start, and `m_{a,b}` the least odd winding with this start and the end b from the same band, orders free on both ends.

**Proposition.** Uniformly for these choices and fixed ε>0,

    m_a     = B_a/4 + O_ε(p^ε),
    m_{a,b} = (B_a+B_b)/4 + O_ε(p^ε)                               (7)

except that the second minimum is exactly `2t/λ_a` if `a=b` and this quotient is an odd integer. Constants may also depend on δ. Consequently changing just `a→a+2` in the band, keeping b fixed, strictly decreases `m_{a,b}` by `≫ K² p^(−1/4)` **unless the old pair is exceptional**. This changes the two starting powers by one in opposite directions and allows both tapes to be refitted asymmetrically. In fact (7) holds also with the orders specified, with the exception then requiring the opposite order at the finish. Thus for the strict drop one can keep the ordered finish, not only its set of exponents. The odd-to-odd drop saves at least two units of winding. For one prescribed b one can take a consecutive chain of `≫p^(1/4)/K` such drops, by avoiding at most the single index a=b. The same drop works on the one-end price without any exception.

**Lower bounds.** Use (3) at one end and (2) at two. Any exceptional tape in (2) need only be considered at winding `O(K)` by the upper construction below. Its (4) quotient again equals h since `K p^(−1/4)=o(1)`. It again forces the reverse partner and the same index b=a, with `h=4t/λ_a`. Conversely these lists do work for even h; if h/2 is odd they give the smaller price and every alternative with both breaks costs `>(2B_a−2)/4`. Here `B_a=4(2t/λ_a)+O(1)` by the definition of t. This also handles the other orientation.

**Reaching the two ends independently.** We spell out the starting chart for the GRADE §3 argument, so the use of (7) does not assume a meeting. In original charts let the lifted f variable be ζ and the other `pζ`. After the two initial powers u,s with `2u=U+1, 2s=V+1`, put

    z=ζ/(1−2uζ),    w=pζ−2s,    x=z/(z+1),    −y=−1/(w+1).

Then

    y=(U x+1)/(λ_a x−V),        (λ_a x−V)(λ_a y−U)=p.               (8)

The f and g quadrangles after the initial powers become the cusp strips `0<Re x<1` and `−1<Re(−y)<0` with the usual two small base arcs removed. A traversal to the right in x and to the left in −y reads alternating letters, starting with normalized B on both tapes: the first sides are `[−1,∞]` in z and `[−1,0]` in w. This is the color-1 fan at each chart. We need not assume those two initial tiles overlap each other.

Here T is a scale, not §1's continued fraction. Let `T=√p/λ_a`, `x₀=V/λ_a+T`, `y₀=U/λ_a+T`. At real `x=x₀+h₀` the sum `x+y=B_a+h₀²/(T+h₀)`. Choose `x=n+1/2` with `√T≤h₀≤3√T` so the fractional part of the sum tends to a fixed irrational `β∈(0,1/4)`; the correction traverses a length tending to 8 at mesh `O(T^(−1/2))`. Put `m=⌊x+y⌋−n−1`. Both n,m tend to infinity. In the recentered coordinates `X=x−n, Y=−y+m` with g strip `−1<Re Y<0`, the Möbius map tends on compacta to `Y=X−1−β`: at `X=1/2` the limiting image is `−1/2−β`, the derivative tends to 1 and the pole escapes. Hence `X=1/2+2i` is uniformly interior in both tiles. There are `n+m=B_a+O(1)` switches up to these fan ends. These are actual positive prefixes: the individual fan steps give reduced itineraries, and generic geodesics to the **final overlapping tiles** read precisely them. A common slit cannot be traversed with the required signs (EISEN §§8,10).

As in GRADE §3, these anchors are ordinary for FREEFORM §12 (14): the joint interior witness supplies compact clearance and excludes a sandwich by [STRIP](../z123/STRIP.md) §2; the limiting translation is irrational, and returning the two strip tiles to standard charts involves only finitely many fixed rational maps (two phases each). The limiting list thus misses the finite rational-up-to-scale marked matrices. The cells are compact: the limiting translation by `−1−β` sends no ideal vertex of the fixed f strip tile onto a vertex of the g strip tile, and disjointness of these finite sets persists. Fix the hierarchy once with slack for these and their reflected reverses, uniformly in a,b,K by fixed β and `T≍K→∞` uniformly. Take `4ξ<ε` in FREEFORM (14), absorbing the logarithm in `≪p^(4ξ)log p`. To attain the second upper bound in (7), use a reflected reversed b-anchor at the terminal end, joining the two interior cells in the signed graph by (14) with `O_ε(p^ε)` edges, using the terminal sheet giving odd cost. For the first bound take instead a reflected reversed strong anchor of FREEFORM §11 with `O(log p)` switches, as in GRADE §3. Only a bounded number of extra switches occur at joins. These arguments use the full graph, not the induced graph on ordinary cells.

Finally `B_a−B_{a+2} ≍ K² p^(−1/4) ≥ p^(2δ)` up to constants, by `λ_{a+2}−λ_a=4(a+1)`. Take ε smaller than `2δ`. Even an exceptional **new** pair only improves the comparison. This proves the proposition. The first-price drop is genuine, but all these prices are `≫K`, so the marked ends are unavailable on a global odd minimum by FREEFORM. Shrinking K to a fixed price is not justified by this argument.

## 4. A single exponent can lock an entire return

Here is the obstruction at **fixed cost as well**. Take integers `H≥R≥3`, R odd, and λ even positive, a odd positive with

    4H < a < λ/(10⁵ H⁶),       U=Rλ+a,     V=Rλ−a,
    p=UV+λ,      u=(U+1)/2,     w=(V+1)/2.                          (9)

Assume p is a prime `1 mod 4`. Let P have first list `(u,1,…,1,w)` of `2R+1` powers, the second list its reverse. By (5) it is a genuine based pair of cost R. These are the unit interiors of EXIT §3, with different parameter restrictions: we do **not** require that note's `a²<λ` or a T-minimum. Call an exterior power marked if within H of either u or w. Each occurrence may be perturbed independently; the claims are about the resulting exponent, not the identity of a segment of an old path.

**Theorem.**

1. Among all returns having **any one** of the four exterior powers marked, the least cost is R. At cost R only P and its tape exchange work. Even the partner tape is entirely free in this assertion.
2. If at least one start and at least one finish are marked, every other pair costs `≥2R`. This is sharp by concatenation. For **unperturbed** marks the pairs at equality all concatenate two original pairs (independent exchanges allowed).
3. Consequently, with unscaled exterior pieces of P, keeping **even one whole exterior run as a whole exterior run** forbids a drop of any size or parity. With the independent prefix rescalings of TILT §§2–3, any side of depth `≥5` still forbids a drop: at least three complete runs on one tape include interior powers 1 of both letters, so both scale gcds are 1. In particular every `10→2` bypass from P at `R≥5` fails, including exchanges and independent scales, since `s+s′=4R−10≥10`. The same obstruction applies with arbitrary insertion cost when such a side survives. It need not apply to a free rescaling of short pieces, including depth one, which can discard the starts.

**Proof.** By reversal take a marked start. Up to orientation the two starting parameters are forced to be

    C=Rλ+b,    F=Rλ−b,    λ_b=p−CF=λ+Δ,    Δ=b²−a²,
    ||b|−a|≤2H,    |b|≤2a,    |Δ|≤5Ha < λ/(2·10⁴ H⁵).              (10)

Indeed `0<λ_b<2C` and `|C−F|<λ_b`; the slope test forces the other start as in §2. Here C,F denote the two odd coordinates, not tape matrices. We have `B_L=(2Rλ+2√p)/λ_b>4R−1/10`, since `√p≥Rλ−a`. If the cost is ≤R and at least one tape breaks, (3) with the extra digit on that tape gives `B_L<4R−1/2`, impossible. With no breaks (5) gives `λ_b=C/k+F/h`. By (3) and divisibility by four `h+k=4R`. Put `h=2R+j,k=2R−j`. Then

    Δ h k = λ j²+2bj.

The left side has magnitude `<λ/10`; for nonzero j the right side exceeds `λ/2`. Hence `j=Δ=0` and (5) recovers P up to exchange. This proves 1.

For 2 we may assume cost `≤2R`. If any tape does not break, both its ends are within `√p/(200R)` of `√p` in odd coordinates by (9)–(10). The proof with (4) in §2, with `r:=2R` as a cost bound, therefore gives a symmetric unit-interior return with h switches per tape and `h=2Rλ/λ_b`. This integer is within `1/2` of `2R`, hence the original pair by 1. Otherwise (2) gives `h+k>8R−2.2`; integral winding by EISEN (6) gives `4|h+k`, proving the lower bound. Concatenation is literal multiplication, with A seams, hence costs add.

**Equality at unperturbed marks.** Orient the left as U,V. The first breaks are i,j switches away. Then `i+j≥4R`. Indeed (3) gives `i+j>4R−1.1`. At `i+j=4R−1` put `i+1/2=2R+l`, `j+1/2=2R−l`. Both factors in (3) increase strictly on replacing ξ,η by these values, but the new product is

    R²λ²−(λ l+a)² < R²λ²−a²+λ=p

since l is a half-integer not integral. The same applies from the right. Thus at `h+k=8R` both sums equal `4R` and each tape has exactly one break. Put `i=2R+l,j=2R−l` with l now integral, and use `l′` similarly from the other end.

The left prefix rectangle up to these cuts is

    E_ij=1+iU+jV−ijλ,                                               (11)

by TILT (1) (or the unit recurrences). Hence at the cut before the two breaks

    d=1+λ l²+2al,       x=d+V−λ l,      y=d+U+λ l.

By TILT §1 reversal the right cut has the same d, with `a` replaced by `a′=±a`. Since `2a<λ`, equal d forces `l′=l` for `a′=a`, `l′=−l` otherwise, by factoring the difference. The right f neighbor is `x′=E_{i+1,j}` in the original rectangle, because reversal maps its f-index `h−i−1` to `i+1` without exchanging tapes. Thus `x+x′` is the central f digit times d. By the same formula as on the left, `x′=d+Rλ−a′−λ l′`, hence `x′=x` in the first case and `x′=y` in the other. In the first case `2d|2x` by TILT (3), forcing `d=1` since `xy≡p mod d` and the actual label d is a unit mod p. In the other case the sum of f neighbors is `2d+2Rλ`, so `d|Rλ`. If `l≠0`, write `Rλ=t₀ d`; then `t₀≤2R` and

    (R−t₀ l²)λ = t₀(1+2al).

The right side is nonzero and of magnitude `<λ` by `|l|≤2R` and (9). Thus only `l=l′=0` works in either case. The two central digits are now precisely the sums of the terminal and initial digits of the separate pairs, by TILT (3) at d=1. This is the asserted concatenation. ∎

## 5. Even after throwing away both ends: diagonal and divisor tests

### 5.1. Same-diagonal escape has to wrap

Let `q=1+2R U, Q=1+2R V` in (9). These are the absolute diagonal entries of the first tape, in bottom-right, top-left order. They are `<p`, `qQ=1+4R²p`. A return of any winding retaining q as an absolute diagonal, with the other diagonal **less than `Q+4p`**, has cost at least R; equality gives P up to reversal and exchange. Likewise with Q retained. In particular the other diagonal must grow by at least `4p` for any cheaper return using this mark, even without preserving a single power.

Indeed orient the retained q as bottom-right. If the opposite absolute diagonal is `Q′`, then `q Q′=1+pXY` where X,Y are the two interior continuants (doubled digits), even positive. This is the determinant identity from the tape equation. Thus `Q′≡Q mod 4p` and the cap forces `Q′=Q`, `XY=4R²`. Both `q/X` and `q/Y` have all-even negative continued fractions, of lengths the respective numbers of switches, by taking the prefix on f and the reversed suffix on g (EISEN §9).

Here is why this particular product is rigid. For `Z=X` or Y we have `2Z|(q−1)²`. Write the continued-fraction matrix as `[q,−b; Z,−c]`, the product of `[b_i,−1;1,0]` over its even length. Then b is even and `0<c<Z`; the determinant gives `qc≡−1 mod 2Z`, whence `c≡q−2 mod 2Z`. Shift the first digit by an even integer so the new numerator is `2+c`. The shifted first digit must still be positive since the numerator is positive and the tail fraction exceeds 1. Hence it is ≥2 and `2+c>Z`, forcing `2+c=Z+1`. The expansion of `(Z+1)/Z` consists of Z twos. Thus the original length is **Z** and only its first digit may differ from 2. Now `(X+Y)/4≥R` with equality only at `X=Y=2R`; the continuants or (5) recover the words. This is an arithmetic restriction on changing both tapes, distinct from §4's exterior test.

### 5.2. A wrap by exactly `4p` can give the desired drop

For the **entire** branch (6), without the inequalities in (9), let `q=1+2R U`, `Q=1+2R V`, with R the cost of the supplied pair. Either exterior coordinate may be used for U. The following table forces a new pair of degree **three**, with diagonal q unchanged, opposite diagonal `Q+4p`. In particular each row excludes such a **global** odd minimum of the indicated cost. The numbers in the table are **powers**, not doubled digits. Write `U=c+d j` with `j≥0` integral. A length-ten list starts with all 1's; the last column gives the overrides `index:value`, counting from 1. No primality test on q or search through other paths is required.

|R|c|d|length-two list|length-ten overrides|
|---:|---:|---:|---|---|
|5|7|30|`6+25j,3`|`3:1+j,10:4`|
|5|3|40|`2+25j,4`|`2:1+4j,10:2`|
|7|11|42|`13+49j,3`|`3:1+j,8:4`|
|7|41|112|`18+49j,8`|`1:2,2:2+4j,7:2`|
|7|33|56|`29+49j,4`|`2:3+4j,6:2`|
|9|55|144|`31+81j,8`|`1:2,2:2+4j,5:3`|
|11|25|66|`46+121j,3`|`3:1+j,5:2,6:4`|
|13|29|78|`63+169j,3`|`3:1+j,5:2,8:4`|

**Proof.** The affine identities below prove the table; independent replays are [Opus A, appendix t3](../../data/z126/xreview/REVIEW_BYPASS_OPUS.md) and [Opus B §1](../../data/z126/xreview/REVIEW_BYPASS_OPUSB.md). Denote the lists by L and M, their continuants on doubled digits by K, and the second power in L by t. Each row has

    K(L)=K(M)=q,   X=K(drop first of L)=2t,
    Y=K(drop first of M)=2(R²+q)/t,    XY=4(R²+q).                    (12)

For explicit verification use `K_i=2m_i K_{i−1}−K_{i−2}` at power mᵢ with initial `K₀=1,K_{−1}=0`. All three nonconstant continuants are affine in j. At `j=0,1` the `(q,Y)` pairs down the table are respectively

    (71,64)    (371,264)         (31,28)     (431,228)
    (155,136)  (743,528)        (575,156)   (2143,548)
    (463,256) (1247,648)        (991,268)   (3583,916)
    (551,448) (2003,1416)       (755,616)   (2783,1968).

Read **across** each line, two rows of the table per line. Since `pXY≡−1 mod q`, append `(pY+X′)/(2q)` to L, and append `(pX+Y′)/(2q)` to M before reversing that list. Here `X′,Y′` are the respective last-deleted continuants, even inverses of X,Y modulo odd q. The appended powers are positive integers. This gives the two tapes by EISEN §9: the bottom left of the first up to sign is `pY`, the bottom right q, the top right X, and the determinant fixes the last entry; reversal exchanges diagonals on the second and the lift signs agree. Thus the price is `(2+10)/4=3` and the opposite diagonal follows from (12). This is a positive bypass from odd to odd; there is no assertion that it keeps a single exterior run.

### 5.3. Two kinds of failed ES exits on almost all parameter pairs of (9)

Let `X<p≤2X`, `T=√X`, and impose `R≤H≤X^.001`. The following counts are over pairs of parameters for one fixed R. We give bounds much smaller than the supply in §6. They concern exact integer divisors, not generated groups. Use [ESCAPE](../z121/ESCAPE.md) §2: at `k≡3 mod 4`, `1≤k<p`, a solution with denominator `(p+k)/4` or `p(k+1)/4` requires opposite divisors mod k of `p(p+k)/4` or `p(k+1)/4` respectively. This follows also by splitting the remaining two unit fractions after cancellation of their gcd.

**Additive windows of all nearby starts.** Outside `O(H X^(5/6+o(1)))` pairs, **no** solution has denominator

    M=(u+t)(w−t),         |t|≤H.                                    (13)

Indeed put `y=u+t, z=w−t`, both `≍T`. Then `e=4yz−p≍T` and

    R e=A y+B z+C₀,   A=2R−1−4Rt,   B=2R−1+4Rt,   C₀=1−R+4Rt².

Both A,B are nonzero and `C₀≠0`. Opposite divisors of `p y z` mod e require at least one of

    f g | y z,     e | f+g;                  L | (y z)²,     e | 4L+1.      (14)

Indeed cancel a common gcd (e is a unit against `p y z`); with opposite p-placement use `pf+g≡0` and `L=f(y z/g)`.

For the first test split each of y,z into three factors allocated to f, g, unused. For the second split each into three groups of primes with multiplicities assigned exponents 0,1,2 in L (split copies of each prime independently). In either case choose a largest of the six factors θ, at least `≫T^(1/3)`, say in `y=Yθ` (exchange y,z and A,B if needed). The other five factors have product `O(T^(5/3))`, so there are `O(T^(5/3+o(1)))` choices by the divisor bound. For fixed choices the polynomial tested for divisibility by e has degree ≤2 in θ. Unless it vanishes at the rational root `−(Bz+C₀)/(AY)` of `Re`, e divides a nonzero integer of polynomial size in X: clear the denominator of its value there using `(AY)^degree`. Hence `X^o(1)` choices of e and θ.

For `4L+1` vanishing is impossible: a constant or positive quadratic monomial plus 1 has no real root, and in the linear case `4(L/θ)|Bz+C₀|=|A|Y` contradicts `|Bz+C₀|≫T` and `|A|Y≪H² T^(2/3)`. For `f+g` only a linear case matters, say `f=f₀θ`. Vanishing forces `Bz+C₀ | A Y g`, hence `Bz+C₀ | A Y² C₀` since `g|Yz`. Even before fixing the other factors, for each Y this leaves `X^o(1)` possible z, then `O(T/Y)` possible θ. Summing over `Y≪T^(2/3)` suffices. Finally sum over t. This proves (13), including Type I.

**Static windows on the entire original rectangle.** Outside `O(H⁷ X^(3/4+o(1)))` pairs, for every `k=E_ij≡3 (4)` of P there is no solution with denominator `p(k+1)/4`. In (11), `0≤i,j≤2R` and

    2R(k−1)=A U+B V,      A=i(2R−j),     B=j(2R−i).

Thus `T≪k≪HT` (the nonzero `i+j−ij/R` is at least 1), with `S=(k+1)/4` integral. Two divisors of S cannot be opposite by size. A hit therefore fixes `p mod k` in `X^o(1)` possibilities from opposite p-placements. When `AB≠0`, eliminating V in `p=UV+(U+V)/(2R)` after multiplying by `2RB` gives a quadratic congruence in U of leading coefficient `−2RA`. Completing the square gives `O(H³ k^(1/2+o(1)))` solutions mod k: a square has at most `k^(1/2+o(1))` roots by prime powers, and the linear map to the square variable has fibres of size `≤4RA`. Since `U≍T`, these bounds, summed over `O(HT)` labels and `O(H²)` positions, suffice.

If a coefficient vanishes, up to exchange `k=1+jV`, `1≤j≤2R`. Then `gcd(2RV+1,k)|2R−j`, so the linear congruence in U suffices unless `j=2R`. In that case `4R²p≡−1 mod k`. A hit gives positive `f g|S` with `g≡4R² f mod k`. Write `4R² f−g=l k`, `S=f g D₁`. Here `(R,S)=1` since `2S=1+RV`. Thus `l=0` is impossible; `1≤l≪R²` forces `f≫k/R²`, `g D₁≪R²`. Now `4(R²−l g D₁)f=g−l` forces `g=l, R²=g² D₁`, again impossible. This proves the static exclusion. No claim is made for **all** additive or inverse rows of the rectangle.

## 6. Prime realization of the locks

For each fixed `B₀>0` and `H=⌊(log X)^B₀⌋`, **uniformly** for odd `3≤R≤H` and any of the six hard classes, (9) and both exclusions of §5.3 hold at `X^(1−o(1))` distinct primes in `(X,2X]` of that class, all with ★. This assertion is separate for each R. Relative also to Dirichlet GRH one can instead take `H=⌊X^η⌋` for some small fixed η>0 and obtain `≫ X^(1−17η)` primes. This is a counterexample to a method at arbitrarily large growing or fixed prices; not a new average for ES.

**Proof.** Use [Assing–Blomer–Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915v1](https://arxiv.org/abs/2005.13915), Thm 2.1, pp. 3–4. In their notation use `a₁=−1, a₂=4R²`, `d=840·11·19, c=4Rd`. Prescribe p in the hard class and `−1 mod 11`, `−4 mod 19` together, a unit class mod d, and q in a unit class mod c lifting `2R+1 mod 4R` (possible by CRT). Thus `d|c^∞`, `(q,a₁a₂)=1`. The prescribed unit classes are their `d₀,c₀`. For one absolute `δ₀>0` they require `a₂≤x^δ₀`, `|a₁|≤x^(1+δ₀)` and `c,d≤(log x)^C` with fixed C (here `C=B₀+O(1)` suffices), with the longer GRH range below. Their estimate sums, over such q up to `x^(1/2+δ₀)` with any common sharp cutoff, the discrepancy for Λ up to x in the prescribed d-class and `n≡a₁ā₂ (mod q)` (bar means modular inverse), main term `Σ_{n≤x,(n,qd)=1}Λ(n)/φ(qd)`. For polylogarithmic c,d the error is `O_A(x/log^A x)` for arbitrary A, and under GRH it is `O(x^(1−δ₁))` for `c,d≤x^δ₁`, with positive exponents and the theorem's small-size bounds on `a₂`. We need only the stated summed estimate, no absolute values inside, no proof-level extension like [THIN_DISP](../z83/THIN_DISP.md) §2.

Set `ρ=10^(−7) H^(−7)`. Count

    X<p≤(1+ρ)X,   2R T(1+ρ)<q≤2R T(1+2ρ),   q|4R² p+1.

The four common-cutoff estimates apply by taking η sufficiently small in the power variant. The main term is `≫ρ² X/R`: there are `≫ρ T` such moduli before the divisor test and `φ(qd)≪R T`. In the polylog case use the classical PNT with arbitrary log saving for the unrestricted sum of Λ, in the power case the ordinary RH error; excluding primes dividing qd costs `O(log² X)` in that sum. The discrepancy is negligible with A large or `η<min(δ₀,δ₁)/100` respectively. Prime powers of exponent ≥2 cost `X^(1/2+o(1))` in total by counting divisors of `4R²n+1`.

Now `Q=(4R²p+1)/q` also satisfies `Q≡2R+1 mod 4R`. Thus `U=(q−1)/(2R), V=(Q−1)/(2R)` are odd with `U−V≍ρ T` and `0<U−V<5ρ T`. We have `λ=p−UV=(U+V)/(2R)∼T/R` even, and `a=(U−V)/2` odd because `(U+V)/2=Rλ` is even. This gives (9). The weights per p are at most `X^o(1)`. Remove §5.3's exceptions; taking also `η<.001` gives the stated counts. Finally `11|p+1` gives `p=4·1·((p+1)/11)·3−1−(p+1)/11`; `19|p+4` also gives `p=4b−(1+b)/5` at `b=(5p+1)/19`, a symmetric one. These are payments **elsewhere**, not extracted from the high return.

**With the wrap.** Any one row of §5.2 may additionally be imposed in this construction. For that fixed R impose `q≡1+2R c_row mod 2R d_row`. Each row has even `d_row` and `gcd(1+2R c_row,2R d_row)=1` by inspection. This is a reduced class implying the required one mod `4R`; take the lcm with the old modulus c and lift to any unit class. This changes only constants. So even with the whole §4 obstruction and both §5.3 exclusions, the opposite-diagonal increment `4p` in §5.1 can be **attained by a shortcut to three**. ∎

## 7. Remaining step

The estimates at one prime are not monotonicity of the **global** odd price. In §3 they lose an arbitrary subpower at the new joining path, and the isolated prices in §§4–6 show why a literal extension of the unit changes to all low-cost inputs cannot work. Even if one can generate many prices, the key distinction is whether the tape between the two prescribed ends breaks: a single unbroken tape can save essentially the whole second price.

A sharper next test at a putative global `r≥3` is to separate the balanced branch (6) **before** trying to buy a cheaper route by changing lengths in place. In (9), any positive drop has to replace every exterior beyond the stated radius; at either diagonal q a drop must use a wrap `XY=4R²+4j q`, `j≥1`, or leave both diagonals. For a drop from **three** to one the expansions of `q/X` and `q/Y` in such a wrap must have length two each: `X=2x, Y=2y`, `x,y|(q+1)/4`, `xy≡R² mod q`. This is exactly the static payment excluded at both diagonals in §5.3, not a way to force it (multiply by `4p` and use `4p xy≡−1 mod q`). Test instead the **interior additive** rows `k=1+iU+jV−ijλ≡3 (4)` away from `(1,1)` and its reversal, allowing Type I: `4A+1≡0 mod k` for `A|((p+k)/4)²`. Unlike (13), the needed inventory need not split as the product of the two forced powers, and unlike the static test its residues are not fixed by k alone. Alternatively leave the rectangle. No reason has been shown for even one such hit at a global minimum, or for either balancedness or a break-free tape. Ordinary ES remains open.

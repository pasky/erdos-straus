# BYPASS — the two ends of a switch-saving move

## §0

Result (R2): For an unbroken odd pair, §8's fixed-width odd refit either stays unbroken or cuts each newly broken side from `2t` switches to at most `2(t+4)/5`; two gcd screens force drops (§9). At `p≡1 mod 120`, an unbroken global odd minimum of five would have to be symmetric with all but ≤15 prime factors of `100p+1` in two classes mod 400 (§10). On §11's family the p-class **imposes** `k_i|16p+1` and `8c_i|p−1`; one two-parameter equal-price refit at three exposes unboundedly many of these paid labels, absent from the old rectangle, with both Types I and II.

Scope (R2): The §8 rule is for fixed widths or a specified redistribution, with all-even expansions and the parity test there. No unbroken minimum is assumed to exist. §11's paid threes are **not** global minima. No proof of ordinary ES or of a new uniform upper bound for r.

Label (R2): PROVED rel. EISEN §§5,6,8–10 (positive-pair dictionary, including existence of winding-one returns in §9), TILT §1 (rectangle), (5) via EXIT §3, and §5.2's construction below (12) via EISEN §9. §10 also uses §5.2 row 2. The balanced-minimum consequences invoke §2 including EXIT §6 and FREEFORM. §11's family additionally rel. R1 Label for §§4–6 (including WINDSEMI §9, EISEN §8, Assing–Blomer–Li Thm 2.1, PNT and the divisor bound; not the GRH variant).

Review (R2): Cross-model at `bf773f574`, all ACCEPT-WITH-FIXES. [Opus C](../../data/z126/xreview/REVIEW_BYPASS_OPUSC.md) `5d9221747`: §§8–11 and §0 by hand, independent replay including 32,765 classes in (16), 3,494 refits, subgroup and five screens, §11 control. [Opus D](../../data/z126/xreview/REVIEW_BYPASS_OPUSD.md) `e3402385d`: §§8–11 (F1–4 read only), 8,876 §8 constructions with `t,v|L`, 2,219 gcd drops, two 4,000-prime sweeps for §§10–11, control; caught §8's final digit typo. [Opus E](../../data/z126/xreview/REVIEW_BYPASS_OPUSE.md) `1a42ef987`: §11 and §§4–6 interface, ABL statement/uniformity, control, 1,521 continuant checks and seven simultaneous-family labels over four inputs (not the asymptotic locks at these sizes). See those reports for the independent replays. No new audit of the upstream geometry, §5.3 counts, ABL proof or priority. C F1–7, D 1–7 and E F1–4 addressed below.

Result (R1): At each large prescribed prime there are `≫p^(1/4)/K` consecutive strict odd-cost drops at prices `≍K`, `p^(1/8+δ)≤K≤p^(1/4−δ)`, by changing the two starts by `(+1,−1)` with the finish fixed (§3); for every odd `R≥3` one nearby retained exterior power can block all drops at a degree-R pair (§§4–6), but a one-diagonal refit outside that neighborhood really lowers to three on §5.2's classes at `R=5,7,9,11,13`.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8–10, [WINDSEMI](../z116/WINDSEMI.md) §9, [TILT](../z124/TILT.md) §§1–2 for the word rules, and [EXIT](../z123/EXIT.md) §3 for the unit-interior multiplication. §§2–3 additionally rel. [FREEFORM](../z123/FREEFORM.md) §§6–12 (its cited inputs; [GRADE](../z124/GRADE.md) §3 fan argument; (14) is internal-review only, not geometrically replayed in the GRADE reviews). §6 additionally rel. Assing–Blomer–Li Thm 2.1, PNT and the divisor bound; power variant additionally rel. Dirichlet GRH (unrefereed Lean verification as in [LIT_SCOUT](../z84/LIT_SCOUT.md) §2). Constants ineffective. No priority claim.

Scope: Full, undeleted based graph for primes `p≡1 (4)`. §3 is for true minima subject to the given end(s), far above the global odd minimum `p^o(1)` of FREEFORM. The obstructions at §6's primes are not even symmetric-minimum obstructions (both unrestricted and symmetric odd minima are one there). They concern arbitrary positive refits, not all signed exits; two types of ES payment are excluded in specific windows only. No uniform bound on the global odd minimum, or ES claim.

Review: Cross-model at `6c2e0db8c`, both ACCEPT-WITH-FIXES. [Opus A](../../data/z126/xreview/REVIEW_BYPASS_OPUS.md) `a9c254a53`: §§1–3 by hand, comparing the fan attachment to GRADE, §4 items 1–2 cost claims, 151,460 pairs (902,162 cuts, 1,966,622 marked pairs, including floating price comparisons), §5.2 table, 4545. [Opus B](../../data/z126/xreview/REVIEW_BYPASS_OPUSB.md) `1a0c7360c`: §§4–7, ABL statement (text extraction loses overlines), §5.3 counts by reading, §5.2 independent replay on 99,240 pairs; §1–2 spot checks. Neither re-audited the upstream geometry, ABL proof or priority. A1–7 and B's A1–2, B2–3, C1–2 addressed; in particular §4's reversal orientation (B3) added here, not independently reviewed.

Triage: METHOD-CX / BARRIER-SCOPED (R1); BARRIER-SCOPED (§§8–10), METHOD-CX (§11), NULL for uniform supply (R2)

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The odd return uses the nontrivial sheet of EISEN (5). The real inequalities by themselves give no return. §§8–11 refit a supplied odd pair or construct it via specific congruences, not at every nonsquare.|
|F2 numerator eight|The two width-two shears give 4, with no control of the extra ET multiplier parity at 241; 131 outside the input class. §§8–11 preserve these same width-two shears, not numerator eight.|
|F3 composite zeros|The no-wrap and access arguments use the prime graph. Even positive **unit-label** TILT rectangles of winding three do not by themselves imply one: at 4545 use the undoubled first list `(1,3,7,1,1,10,1241)` and its reverse (z126 MIN control, direct substitution); no Type II by EISEN §§6,9. R2's algebraic refits need their extra arithmetic hypotheses and give no drop from the unit-label premise alone.|
|F4 restricted|One is full II by EISEN (7), not ★ or symmetric one (`II₁`, which fails at 3361). We deliberately put ★ elsewhere in §6; no inference from the symmetric obstruction to full II. R2 allows asymmetric replacements even for an initially symmetric pair; §11 gives a particular ★ hit, not a necessity.|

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

## 8. Round two: changing both diagonals without changing the product

In §§8–10 **h,k count half the switches**, unlike §§1–7. In (15), M and L are integers and D below denotes a divisor, not the diagonal matrix of §1. In §11, k again denotes a label and L,M denote power lists. Call a pair unbroken if every interior power on each tape is one. Start from any such odd pair of winding `R=(h+k)/2>1`. We do not assume it is symmetric, has balanced ends or meets (9). The widths (absolute top-right entries of the normalized words) are `2h,2k` by the continuant recurrence. Both h,k are odd: by (5) they have the same 2-adic valuation, whereas `h+k≡2 mod 4`. Put

    M=hk,   L=lcm(h,k),   N=1+4Mp=qQ,
    q=1+2hU=1+2kV′,       Q=1+2hU′=1+2kV.                          (15)

These are the two absolute diagonal entries, so the determinant gives the product. In particular `q,Q≡3 mod 4`, both `1 mod L`, and `M≡1 mod 4`.

**Price rule.** Allow any `tv=M` with `t|L, v|L`. For any positive divisor `D|N` which is 3 mod 4, test `D/(2t)` and `D/(2v)` for negative continued fractions with all digits positive even. A successful expansion for t has length `2f_t` with `f_t` odd. The test and length depend only on `D mod 4t`, and

    D≡ 1 mod t   ⇒   f_t=t, with unit interior;
    D≡−1 mod t   ⇒   f_t=1;
    on any success with D≢1 mod t,    f_t ≤ (t+4)/5.                (16)

The first two classes always succeed. If both succeed and `f_t≡f_v mod 4`, the pair has an actual odd replacement of cost `(f_t+f_v)/2`, with diagonals `D,N/D` and widths `2t,2v`. The parity proviso matters: two odd summands alone do not ensure an odd half-sum. For fixed `t=h,v=k`, **when both expansions succeed with the parity proviso**, this either replaces the pair by another unbroken one at price R, or strictly drops if `D≢1 mod L`. Thus at a global odd minimum **all** such strict tests must miss, including at the newly available diagonals of every tie. A tie need not preserve any secondary minimum.

**Proof.** Always `(D,2t)=1`. Adding `4t` adds two to the first ceiling and leaves the rest of the algorithm unchanged. If `D<2t` the first ceiling is odd, so this also handles small representatives. For an all-even expansion, parity of the continuant forces an even length `m`, and `D≡(−1)^(m/2) mod 4` by the recurrence. The tail after the first digit has continuant `2t`. It is a list of `m−1` twos exactly when `2t=m`; that gives precisely `D≡1 mod t` among the indicated D (the representative `2t+1 mod 4t`). For `D=4ts−1` the two digits are `(2s,2t)`.

For any change from the all-twos tail, raising digit i, numbered from 1, by e adds `e i(m−i)` at that base. These increments are lower bounds even in combination: expansion of the tridiagonal determinant in nonnegative diagonal increments gives nonnegative coefficients, products of principal minors at the all-twos matrix. For `2≤i≤m−2` the increase is at least `4(m−2)`. A total increment of at least four on the end digits suffices too. A single end increase of two and no other change would make `2t=m+2(m−1)` divisible by four, impossible. Thus `2t≥5m−8` (also immediate at `m=2`), proving (16). Equality with a break is attained by increasing the second tail digit by two for `m≡2 mod 4, m≥6`; §9 gives the same sharp slope via the 5 transfer for `R≡1 mod 5` and `p≡1 mod 5`, as on §6's primes `p≡1 mod 840`.

For the replacement use the two lists of **powers** (digits divided by two) in the append-and-reverse construction below (12), with `D,2t,2v` in place of `q,X,Y`. Indeed `p·2t·2v≡−1 mod D`; the two even lengths are both 2 mod 4, so the lift signs agree. The appended powers are positive: for example `pY+X′>0` is even and divisible by D since `XX′≡1 mod D`, hence is at least `2D`. Applied at `D=q`, the first line of (16) gives an unbroken replacement of price `(t+v)/2`, odd since `tv≡1 mod 4`. This proves the rule. ∎

**Not exhaustive.** The restrictions `t,v|L` and `D≡3 mod 4` select a convenient sufficient family for the residue screen in §9. The same construction works for any `tv=M` when both expansions succeed: their lengths have the same residue mod 4 by the continuant congruence above. For `D≡3 mod 4` a parity mismatch gives a valid even cost. For `D≡1 mod 4` both half-lengths are even and the odd-cost condition is instead `f_t≢f_v mod 4`.

**Redistribution first.** Write `g=gcd(h,k), h=ga, k=gb`. The allowed factorizations include `t=ge, v=gf` for **every** `ef=ab`. Consequently at a global minimum the unordered pair `a,b` must be the factors of `ab` nearest its square root, without a coprimality restriction on the competitors. In particular `hk` square forces `h=k`. Conversely any `D|N` which is 3 mod 4 and 1 mod L constructs the original unbroken shape by the same rule, without first knowing any words.

## 9. Round two: forced drops and joint prime-factor restrictions

**Two pointwise gcd drops.** For the pair (15), either of

    gcd(h−1,k−1,4p+1)>1    or    gcd(2h−1,2k−1,p+1)>1               (17)

forces a strictly smaller odd winding. In particular at the symmetric unit branch of cost R, test `gcd(R−1,4p+1)` and `gcd(2R−1,p+1)`. For instance **every** such pair at `R≡1 mod 5`, `p≡1 mod 5` drops to `(R+4)/5`; at `R≡3 mod 5`, `p≡4 mod 5` it drops to `(R+2)/5`, including three to one. No magnitude comparison or search over alternative returns is needed.

Take a prime s in the gcd. If `s≡3 mod 4`, in the first case use `t=v=1` on `s|4p+1` in the construction of §8 (new product, not (15)); in the second use `p=s·((p+1)/s)−1`, a ★ payment with first parameter one, hence winding one. Otherwise `s≡1 mod 4`, and `s|N`. Multiply the diagonal opposite one containing s by s, obtaining `D|N`, `D≡3 mod 4`, `D≡s mod L`. For both `t=h,k` the exact prices are respectively

    f_t=(t+s−1)/s   if 2t≡2 mod s;     f_t=(t+(s−1)/2)/s   if 2t≡1 mod s.    (18)

Indeed write `2t=ns+d` with `d=2` or 1. If `n=0` then `t=1,d=2`, immediate. Otherwise `D=2t w+s` with w positive odd. The algorithm takes first digit `w+1`, then `n−1` twos, then `(s+d)/d`, whose expansion is `[(s+3)/2,2]` for `d=2` and `[s+1]` for `d=1`. This gives (18). The prices agree mod 4 by `h≡k mod 4` and use of the same line; each is nonincreasing and at least one strictly decreases. This proves (17).

Thus whenever the symmetric gcd screen at `R=r>1` fires, a large-prime global minimum with §2's balanced ends must have breaks on **both** tapes, with `4r>B_L+B_R−2`. For instance at `r=3`, `p≡4 mod 5` this forces §2's residual bound at every such minimum, not only after separately excluding (6).

**Joint restriction, no hypothesis of many distinct factors.** For fixed `t=h,v=k` let 𝔉 consist of the unit residues mod L other than 1 which, lifted to 3 mod 4, pass both expansion tests with the parity proviso. This is only the sufficient screen of §8. In particular `−1∈𝔉`. If (15) is globally minimal, there is a subgroup of `(ℤ/L)×` disjoint from 𝔉 containing all but at most `2φ(L)−2` prime factors of N, **counted with multiplicity**. For L an odd prime power that subgroup has odd order (−1 is the only involution). This statement alone need not beat the number of prime factors when R grows.

Indeed in `Γ=(ℤ/(4L))×` form the actual subset-products 𝒞 of all prime occurrences, including the empty product, and let Stab be their translation stabilizer, `𝒞·Stab=𝒞`. Projection of Stab mod L misses 𝔉: both Stab and `q·Stab` are in 𝒞 and the two lifts of each projected element so obtained have opposite mod-4 signs. In `Γ/Stab` the image of 𝒞 has trivial stabilizer and misses at least one class. Every prime outside Stab strictly increases the size of the running subset-product set in that quotient: failure would give a nonidentity translation symmetry which persists after adding the remaining factors. The exception count is therefore at most `|Γ/Stab|−2≤2φ(L)−2`. We used the stabilizer to **bound exceptions**, not to replace an actual subset-product by an arbitrary group product.

At `h=k=3` there are no exceptions: if a prime `s≡2 mod 3` divides one diagonal, use s itself when 3 mod 4 or s times the opposite diagonal otherwise. Either gives price one. Thus without this exit all prime factors of `36p+1` must be `1 mod 3`. The rule does not catch two primes both `7 mod 12`; see §11.

## 10. Round two: the unbroken global five at `p≡1 mod 120`

**Theorem.** Suppose `p≡1 mod 120` is prime and an unbroken pair has cost five. It gives a return of cost three or one unless it is the symmetric shape (6), and in that shape unless

* one diagonal is 11 and the other 15 modulo 16, and the same holds for **every** factorization of `N=100p+1` into two numbers 11 mod 20;
* all but at most 15 prime factors of N, counted with multiplicity, satisfy **both** `ℓ≡1 mod 25` and `ℓ≡±1 mod 16` (the classes 1 and 351 modulo 400).

The two necessary conditions in the symmetric case alone require only `p≡1 mod 12`: `p≡1 mod 4` fixes N mod 16 and `p≡1 mod 3` fixes N mod 3. Hence they also apply at a global five with just **one** break-free tape and the balanced-end hypotheses of §2. The condition on prime factors is not a bound on their size or a proof that some usable factor must occur.

**Non-symmetric allocations.** The possibilities up to exchange are `(1,9),(3,7),(5,5)`. The first gives `(3,3)` by §8. For `(3,7)` the product is `1+84p`, divisible by 5. Transfer 5 to the opposite diagonal as in §9, now **also changing the widths**. The resulting divisor is `D≡47 mod 84` since `D≡5 mod 21` and `D≡3 mod 4`. Use `t=1,v=21`. These have prices 1 and 5 by (18), giving price three. The required reshuffle of the widths is genuine: `D/14` need not admit the expansion (at `D=47 mod 84` its first ceiling is even but its tail `14/9` leads to an odd ceiling at `9/4`).

**Symmetric allocation: a replacement at a triple diagonal.** Every divisor `D≡11 mod 20` of `N=1+100p` gives a price-five tie by §8. Write `D′=N/D` (also 11 mod 20). Their product is 5 mod 16, giving unordered mod-16 pairs `(3,7)` or `(11,15)`. In the first case choose D of residue 1 mod 3, possible since `N≡2 mod 3`. Then `D=151+240j` or `211+240j`, `j≥0`. Use these power lists:

|D|first list|second list|
|---|---|---|
|`151+240j`|`(6+9j,1,1,7)`|`(1,1,1,1,1,3+4j,4,1)`|
|`211+240j`|`(8+9j,3,2,1)`|`(1,1,1,1,1,4+4j,4,1)`|

Their doubled continuants are both `3D`; the first-deleted ones are `X=40,Y=5(D+1)/2` (recurrence at `j=0,1` suffices by affinity). The extra factor 3 cannot be dropped from the congruence check:

    1+pXY=D(D′+100p),    D′+100p≡2+1≡0 mod 3.

Thus (12)'s construction at `3D` gives price `(4+8)/4=3`, despite neither diagonal being required to survive. In particular a global five here cannot have even one tied factorization of the first kind.

**Counting exceptional prime occurrences.** Assume none of these cheaper returns exists. Name the initial diagonals q (11 mod 16), Q (15 mod 16).

1. No divisor of q or Q can be `−1 mod 5`: as at three in §9, multiply it by the opposite diagonal if needed to get a divisor 3 mod 4, then use (16). On either side a prime factor is therefore `1,2,3 mod 5`, with at most one 2 and one 3 since either square is −1. This costs at most four exceptions.
2. Consider divisors e of q or Q with `e≡1 mod 5`. If 3 mod 4 then e itself is a tied diagonal, hence 11 or 15 mod 16. If 1 mod 4 then e times the opposite diagonal is tied, giving `e≡1,5 mod 16` for `e|q` and `e≡1,13 mod 16` for `e|Q`. Among the remaining prime factors, those not ±1 mod 16 on the q side are thus 5 or 11; at most one in total since `5²,11²,5·11` are all forbidden there. On the Q side there is at most one 13 and one 11 by squaring. This costs at most three more.
3. Start with Q and independently transfer each remaining prime occurrence `ℓ≢1 mod 25` across the split or not. Its multiplier is ℓ if supplied by q, `ℓ⁻¹` modulo 400 if removed from Q. All these multipliers lie in the group `C₂×C₅` of order ten given by `±1 mod 16`, `1 mod 5`. We must avoid the multiplier `31 Q⁻¹ mod 400`: that would give a genuine divisor `31 mod 400` of N, hence a price-five tie to which the second row of §5.2 applies, lowering to three. The forbidden multiplier lies in the subgroup `1 mod 16` of order five. Every listed multiplier generates a subgroup containing those five elements, since its mod-25 component is nontrivial. Thus on adding it the set of attainable products strictly grows: if unchanged, the set would contain that whole subgroup, as it includes the identity. Starting at size one, never exceeding nine, there can be at most eight such occurrences.

This proves `4+3+8=15`. ∎

## 11. Round two: equal-cost propagation at three, then both types of exit

This move changes the product as well. Start at the symmetric unbroken three, `qQ=1+36p` as in (15). For either orientation put `m=(5q+1)/12`, integral since `q≡7 mod 12`. For **each** factorization

    m=(15c−1)(20a−3),       c,a≥1,      put k=16c−1.                (19)

There is a price-three replacement with diagonals `q,Q+180p` exposing k as a rectangle label. Thus even a *single* wrap index j in `XY=36+4jq`, namely 45, can give many different labels. If this were a global minimum, all these replacements would be global minima too, regardless of their letter lengths. The new label need not come from any turn of the old rectangle.

**Proof.** In §5.2's notation take

    L=(a,2,1,1,9c,1),     M=(c,4,1,4a,1,1).

The continuants on doubled powers satisfy, writing `d=15c−1`,

    K(L)=K(M)=48da−108c+7=q,   X=24d,   Y=(15q+3)/(2d).

Indeed the last four powers of L give `108c−7`, the last three `72c−4`; the first three of M give `2d`, the first two k. The recurrence now gives the identities. Thus `XY=36+180q`, and appending and reversing as below (12) proves the price and the diagonals. At `E(6,4)` reversal gives exactly the continuant of the first two powers of M, i.e. k. This is a **boundary** of the new rectangle, not a purported interior additive hit on the old one. If `k≤min(U,V)` it is absent from the old rectangle: by (11), the coefficients of U,V in `E(i,j)−1` are `i(1−j/6), j(1−i/6)`, nonnegative with sum at least one except at the two unit corners (minimize in j for each i). ∎

**Actual payment.** A sufficient static exit at the new label is `k|16p+1`. This is precisely the classical ★ test with `(u,C)=(c,4)`: it gives `B=(p+c)/k` integral, `p=16cB−c−B` and

    4/p = 1/(4cB) + 1/(4cp) + 1/(4Bp),

where `4cp=p(k+1)/4`. If also `p≡1 mod 8c` and `k<p`, both Types I and II pay at the **same additive denominator** `S=(p+k)/4`. Write `S=2c b`. Since `4(2c)²+p≡c+p≡0 mod k`, one has `b≡−2c mod k` and `A=2b|S` satisfies `4A≡−1 mod k`. Explicitly use the two pairs

    (d₁,d₂)=(p(2c)²,p b²)    and    (p²A,S²/A).

Each has product `(pS)²` and both entries are `−pS mod k` (`p≡4S mod k`). Thus `1/S` plus the two unit fractions with denominators `(pS+d_i)/k` sum to `4/p`. The first pair gives two p-multiples, the second just one, since `S<p` and `k<p`.

For example at the control in [DIAMOND §5](DIAMOND.md) (`0524054c3`), `p=62253361`, `q=47119,Q=47563` are all prime (trial division through their square roots suffices). The original pair is `(3927,1,1,1,1,1,3964)` and its reverse. Neither diagonal has a factor to transfer to the other while preserving two nontrivial factors. But `c=2,a=34` in (19) gives exactly

    (34,2,1,1,18,1,8050038),     (459776,1,1,136,1,4,2).

Here k is 31, `16p+1=31·32130767`, `p≡1 mod 16`, so all three payments apply. This check is by direct substitution, not by assuming completeness of any enumeration in DIAMOND.

**Many simultaneous fresh paid labels, even with the two-ended locks.** For every sufficiently large X, at `X^(1−o(1))` distinct hard primes `X<p≤2X`, `p≡1 mod 840`, the same three has (9) with `H=⌊log X⌋`, all of §4's applicable lock conclusions, both §5.3 exclusions, and at least `n₀=⌊√(log log X)⌋` different factorizations (19). Their labels are distinct and absent from the original rectangle, and **every** label gives all three payments above. In particular every static window at an old label 3 mod 4 can miss while a growing number of static windows on this single equal-cost wrap pay. The p-class imposes the ★ and additive payments; in particular each constructed prime already has global winding one. The point is that these paid labels appear on equal-cost refits despite the original locks, not a lower bound for supply at an arbitrary p. We do not exclude every additive window of the original rectangle.

**Proof.** In §6 take `R=3` and exponent `B₀=1` for `H=⌊log X⌋`, replacing the auxiliary 11 and 19 prescriptions by the following ones. For `1≤i≤n₀` take

    c_i=840·2^i,    d_i=15c_i−1,    k_i=16c_i−1,    K_* = ∏ k_i.

Both `k_i,d_i` are −1 modulo each of 2, 3, 5, 7. Use the unit p-class `p≡1 mod 8c_{n₀}`, `16p≡−1 mod K_*`, of modulus `𝔡=8c_{n₀}K_*`. Prescribe m to be `3 mod 100` and divisible by `Z=7 K_* ∏ d_i`; Z is coprime to 100. This gives q by `q=(12m−1)/5`, a unit class `7 mod 240` lifted to modulus `240 Z`. Only `3 mod 20` and divisibility by the `d_i` are needed in (19); the stronger prescriptions fix a unit q-class also at 5, 7 and all primes of `K_*` without choices (`5q≡−1 mod Z`). Use for ABL the q-modulus `𝔠=lcm(240 Z,12𝔡)` by lifting to a unit class. Since `K_*` divides both arguments of the lcm, `𝔠𝔡≪c_{n₀}² K_*² ∏ d_i`. Each of `K_*` and `∏ d_i` has logarithm at most `(log 2)n₀²/2+O(n₀)`, so `𝔠𝔡≤(log X)^1.1` for sufficiently large X. Since `𝔡|𝔠`, these are precisely the unit-class and polylogarithmic size hypotheses needed in §6 with a fixed exponent. Differencing as there gives main term `≫ρ² X/(𝔠𝔡)≫X/(log X)^C` for a fixed C. The same error, prime-power, multiplicity and §5.3 estimates therefore give the stated number of primes.

Each `d_i≡−1 mod 20` divides m and `m/d_i≡−3 mod 20`, giving a positive a in (19). All `k_i=X^o(1)` are below `min(U,V)≍√X`, and the p-class ensures both payment tests for each i. This proves the assertion. ∎

**What remains.** Even on the unbroken three the factor bottleneck has moved to two different integers: the congruence-restricted factors in (19), then the actual additive or static inventory at the resulting labels. Primality has not been shown to force this compatibility. The unbroken five restrictions do not exclude prime or almost-prime diagonals, and there is no reduction here to unbroken pairs in general. Ordinary ES remains open.

# EXIT — the other diagonal of a Fricke minimum

## §0

Result: Rotation of both tiles interchanges switches and repeats on actual walks. At the opposite portal T a return of winding strictly below `√p/2` forces a sharp near-square shape; a small centered divisor then pays Type I even without a half-loan.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5–6,8,10,13, [MINWIND](../z115/MINWIND.md) §§1,5, [THREE](../z122/THREE.md) §8 for the midpoint interpretation; [SWITCH](../z121/SWITCH.md) §§1–2 for the last private-walk realization only. The arithmetic exits are elementary.

Scope: `p≡1 (8)` prime. Full undeleted graph. Neither a cheap T return nor a passing divisor at a general negative center is supplied. Not ES or eventual ES.

Review: none

Triage: NULL (opposite-portal rigidity, conditional exits at a supplied center)

STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|The negative fixed form has `U,K≡3 (4)`, `p≡−z² (U)` with z a unit, impossible at an odd square. A positive fixed form need not have this obstruction. No descent of a scaled solution at a square.|
|F2 numerator eight|The shear widths are both two. No doubling of an ET multiplier in either decoder. 131 is outside the domain; 241 is not claimed to have any 8-payment.|
|F3 composite zeros|Primality makes the determinant-p charts genuine cells via the row-line criterion; the prime-level construction and generation of paths between cells do not apply at 4545. No shortening at all composites.|
|F4 restricted|A symmetric O return of degree one would pay only `II₁`. There is no assertion of this at 3361 or any other `II₁` zero. The exit in §5 is Type I; no ★ or `I_q` assumption.|

**Screen.** This is an exact fixed-p calculation, not an averaged estimate or a positive-period-from-character argument. It uses actual interleavings. The tie in the Type I branch is still an individual divisor class, here of `p+a²` mod `4a²`. The exceptional case `p=4t²+1` in the sharp bound really occurs (e.g. 577) but then even the opposite-portal minimum does not come from an odd O return (see §4).

## 1. Rotation on the uncut inventory of private edges

Use original charts and original g letters, so the two tapes of a directed path read A,B and `A⁻¹,B⁻¹` respectively. Set

    A=[1,0;2,1],   B=[1,−2;0,1],   S=[0,−1;1,0],   R=[1,1;−1,1],
    O=D=diag(p,1),     E=diag(1,p),     h=(p+1)/2,
    T=[h,h−1;h−1,h],                  T′=[h,1−h;1−h,h].

Brackets denote rows separated by semicolons. O,E,T,T′ are relative matrices of **cells**, with T the opposite diagonal to O. In fact `R⁻¹ D R=T`, `R⁻¹ E R=T′`; R rotates the standard quadrangle Q with ideal vertices `−1,0,1,∞`. Thus the two tiles overlap in each case. As in THREE §8, an integral determinant-p matrix M equal to I mod 2 with diagonals `1 (4)` and open overlap gives an actual cell: choose a shear-group lift X whose bottom row spans the row line of M mod p, and `Y=D X M⁻¹` is integral in the same group. The line gives the divisibility in the bottom row by the adjugate formula; the two shears generate mod p. Equal relative matrices give the same cell by MINWIND §5. In projective calculations choose the sign making both diagonals `1 (4)`.

Let M be the current relative matrix along a path from any of the four portals, and i,j the individual **letter lengths** traversed from that portal on f,g. Rotate to

    M′ = S^j R⁻¹ M R S^(−i)           projectively.                    (1)

Every traversal changes direction. On each tape separately the new letter *name*, apart from inverting its sign, alternates between the old and exchanged names as the index advances. In particular (1) **exchanges switches and repeats**. Reverse the order of the entire walk as well to obtain a directed path. This is a path operation; on projected cells it matters which parities of i,j are used.

Indeed `R⁻¹ A R=A⁻¹ S`, `R⁻¹ B R=B⁻¹ S` projectively, and S exchanges the generators. Thus the f step on the right, originally A or B, becomes its inverse conjugated by `S^i`; on the left the g step, originally left multiplication by A or B, becomes its inverse conjugated by `S^(j+1)`. These update rules prove integrality and the level condition by induction from the first matrix. Since the coordinate changes on either side of M are rotations of Q, open overlaps are preserved, as are open side crossings with the other tile held fixed. This last assertion can be checked in the source tile of the traversal: the f exiting side of Q goes under the inverse chart change to the side separating Q from its new adjacent translate, which is exactly the side of the transformed letter by the update rule; similarly on g. A common slit cannot be crossed because the other tile is open at the crossing. Thus no new itinerary has been presumed. Conversely one may undo each rotation from its recorded parity. Equivalently a second rotation before reversing gives conjugation by S on all matrices, since `R²=−2S` and S commutes with R.

Between any two portals the tape lengths have equal parity: (1) is I mod 2, and the rotation `R⁻¹ M R` at the endpoint without the S factors is already I mod 2. Hence a directed T return turns into a positive leg O→O or O→E up to simultaneous color exchange and reversal of the traversal in (1). Indeed `R⁻¹ T R=E`; conjugation by S exchanges E and O, and either portal can be put first by color exchange. Conversely the O→O legs with even tape lengths and O→E legs with odd tape lengths turn into T returns. The restriction on parity is important.

At T the outgoing names on f,g are B,B and the incoming names A,A. For example T maps the f-A exit `[0,1]` to `[1−1/h,1]`, and the f-B entrance `[1,∞]` to `[1,h/(h−1)]`, neither meeting the interior of Q. For the g-A⁻¹ exit `[−1,0]` and the g-B⁻¹ entrance `[−1,∞]` (the vertical side at `−1`) apply `T⁻¹`: the endpoints are in `[−1,0]` and on the closed interval `[-∞,−1]` respectively. Both tapes of a nonempty return are mixed, as in MINWIND §6. By the cyclic switch formula (EISEN §10), if a T return has winding t and the corresponding O leg has L total letters, s internal switches summed over both tapes, then

    4t = (L−2−s)+2 = L−s.                                            (2)

The extra two switches occur at the T seam. In particular **an O return of winding r and even individual lengths costs `L/4−r` at T**. This changes the price, not just the itinerary.

## 2. What happens to a shortest half

Let `J` be any directed path from O to a negative Fricke cell

    M=[−U,z;z,−K],     UK−z²=p,    U,K≡3 mod 4,    |z|<min(U,K).

Write `P=J J*` as in THREE §8; * reverses traversal and applies Fricke. Write r for its winding, not necessarily a minimum, and l for the total length of J (also the individual length on either tape of P). Here l is even: `R⁻¹ M R` has even off-diagonals and odd diagonals, giving equal i,j parities by (1). Its negative diagonal magnitudes are `(U+K)/2±z` and its off-diagonal has magnitude `|U−K|/2`; both diagonal magnitudes are `3 (4)`. To see this last congruence, if `4|z` then `UK≡1 (8)` so `U≡K (8)`; otherwise `UK≡5 (8)` and the two residues are 3 and 7. The bounds on z give the strict midpoint inequalities also for the rotated form. Formula (1) may conjugate it by S. Thus the two centers are paired by an involution up to signs and swaps.

Rotation with reversal takes P to a symmetric T return through that other center. Indeed * transposes relative matrices, and transposing (1) exchanges i,j and transposes M; after reversal the prefix parities are unaffected by the even total on each tape. Its cost

    t=l/2−r                                                            (3)

is odd. For example, to see oddness directly let X,Y be the two first-half words in the original charts of the T return, with negative relative matrix N at the center. For the full f word γ one has `T γ=Y N Yᵀ` since `γ=X Yᵀ`. Thus the trace of γ is negative by positive definiteness of T. It starts B and ends A, with trace sign `(-1)^t` by even continuants: the two tapes have equal cyclic switch counts by Fricke, and mixed positive words have this sign per cyclic B-run (EISEN §6).

In particular minimizing r over J at *fixed M* minimizes `l/2−t` on these paired paths, not t. An O minimizer need not be a T minimizer. No half-loan has been used.

## 3. All cheap T returns: exact floor and exception

**Theorem.** For every nonempty directed T return,

    4t ≥ 2√(p+3)−2.

For an integer `t<√p/2` such a return of cost t exists **if and only if**

    p = 4t²+2d−a²,      d|t,     a positive odd,    a²<2d.            (4)

In this case t is minimum. Every dual O leg has **only unit interior exponents**. No dual O→E leg is possible here. The dual O→O legs are symmetric of winding `g=t/d` with reversed normalized exponent lists, and exist for every (4). In particular (4) implies an O symmetric return through a negative fixed cell if g is odd, with `r_M≤g`, not necessarily `r_M=g`.

**Proof.** Normalize g by exchanging names and inverting signs (`H=[0,1;p,0]`, `H′=[0,p;1,0]`). The two positive words X,Y starting A on the dual O leg satisfy

    H X = Y H   or   H X = Y H′,

and both end A or both end B, respectively. Neither is pure by EISEN §6 and MINWIND §1. Denote the exterior lengths by `u,w` on X and `s₀,v` on Y. Then `4u s₀>p`: the first-column bottom/top slope of X times the second-column bottom/top slope of Y equals p, and each is positive at most twice the first exponent by the doubled negative fractions (strict for Y, whose first B-run contributes). For the terminal end apply reflection and reverse, exchanging colors in the cross-portal case, to get `4w v>p`. Thus both sums `u+s₀,w+v` are at least `√(p+3)`. By (2),

    4t = u+s₀+w+v−2 + Σ_interior (exponent−1).                       (5)

This proves the bound. At `p>4t²` each sum is at least `2t+1`, giving the unit assertion. There cannot be two different costs below `√p/2`, and any (4) attainable proves minimality.

Put `C=2u−1, F=2w−1, J₀=2s₀−1, G=2v−1`. For O→O write m,n for the numbers of B-runs. Up to sign

    X=A^u (BA)^m A^(w−1)=[1+2mF,2m; C+F+2mCF,1+2mC],

and Y has the same formula with `n,J₀,G`. The lift signs `(-1)^m,(-1)^n` agree. Hence

    m F=n J₀,     m C=n G,       2np=2mCF+C+F.                         (6)

For O→E take the same m,n conventions; up to sign

    X=A^u (BA)^(m−1) B^w
      =[2m−1,−(2m−1)F−1; (2m−1)C+1,−(2m−1)CF−C−F].

Now the lift signs `(-1)^(m−1),(-1)^(n−1)` are opposite by the diagonal equations. We get (6) with `m,n` in the two ratio equations replaced by `2m−1,2n−1` and `2m,2n` in the last equation also replaced by `2m−1,2n−1`.

Thus in the O→O case write `(m,n)=g(k,l)` and in O→E write `(2m−1,2n−1)=g(k,l)` with k,l coprime. In both, `C=l x, F=l y, J₀=k y, G=k x` for positive integers x,y. All four factors x,y,k,l are odd. Write

    K₀=(k+l)/2,   B₀=|k−l|/2,   H₀=(x+y)/4,   a=|x−y|/2.

Equation (5) gives `t=K₀ H₀`. Substitution gives

    p−4t² = c H₀/g − 4 B₀² H₀² − kl a²,
    c=2 (O→O),     c=4 (O→E).                                       (7)

For O→E, `B₀≥1` since `m+n` is odd. Strict positivity requires `H₀<1`, so `x=y=1`, `B₀=g=1` and `p=4t²+1`. But now `u=w` and `s₀=v`, so each tape has even length, whereas the rotated leg from a T return between opposite portals must have odd individual lengths. Thus the cross leg is impossible.

For O→O, `2H₀/g=p−klxy` is even, whence `H₀` a multiple of g, `a` odd. Necessarily `B₀=0`, hence `k=l=1` and `H₀=t`. Formula (7) now gives (4) with `d=t/g`. Conversely take `x=2t+a,y=2t−a`, `m=n=g`, `C=G=x`, `F=J₀=y`. These give positive exterior lengths, (6), and even identical total lengths `2t+2g`. They give the claimed words: the last matrix entry follows by determinant, and positivity realizes the walk by EISEN §10. Apply (1)–(2) for the T return. ∎

For clarity, the algebraic cross leg at `p=4t²+1` really occurs: take `k=2t+1,l=2t−1`, `x=y=g=1`, whence `m=t+1,n=t`; MINWIND §1's realization argument applies to its two positive words. But after rotation and reversal that leg goes **between T′ and T**, not back to T. The O→O case with `a=d=1` does give an actual T return there.

## 4. The low-cost pair at a negative center

For odd g in (4), t and d are odd by `p≡1 (8)` in (4) and `d|t`; then `d≡3 (4)`. In particular `a<d`, `(a,d)=1`. Define

    U=2dg²+1,      z=U−a,       K=U+2d−2a.                            (8)

The negative midpoint of §3's symmetric word is `−[U,z;z,K]`. Indeed `UK−z²=2dU−a²=p` and `0<z<min(U,K)`. With `j=(g−1)/2`, the f and original g prefixes

    A^u (BA)^j,       B^(−w) (A⁻¹ B⁻¹)^j A⁻¹

have relative matrix `−[U,z;z,K]` by multiplication, where `u=(2t+a+1)/2, w=(2t−a+1)/2`. The negative definite form gives an actual cell as in THREE §8; joining to it by generic geodesics gives exactly these prefix words. Their starred reversal completes the path, verifying the midpoint claim without any sign assumption at an untested endpoint. Its opposite cell (up to signs and order) has diagonal d and off-diagonal of magnitude `d−a`.

This may give an actual descent to degree g if one starts at a more expensive negative cell. But if `g>1` it need not supply degree one. For `p=4t²+1`, even varying (4), odd g is impossible since `2d−a²=1` forces `d≡1 (4)`. In fact any odd g case needs `2d−a²≡5 (8)`.

## 5. Leaving the center by Type I

Here is a sufficient exit independent of the complementary cost minimization and not using a paid path as a donor. Work at **any** negative M with `z≠0` and let `a=min(U,K)−|z|`, a positive odd integer. Then `p+a²` is the product of the smaller diagonal and twice the smaller opposite diagonal; for example if `U≤K` it is `U(U+K−2|z|)`. For the special pair (8) this is `2dU`. Permit a redistribution of all the prime factors between those two diagonals. Suppose

    b | p+a²,         b≡2 mod 4,          a² | b+1.                   (9)

Require `(p+a²)/b≡3 mod 4` (thus at (8) it suffices to take `b=2dw`, `w|U`, `w≡1 (4)`). Then there is a Type I solution. Indeed

    e=(b+1)/a²,       V=(p+a²)/b,       D₀=(e V−1)/4.

Here `e≡3 (4)`, `V≡3 (4)`, and `4D₀ b=pe+1`. Thus the Type I data are `(1,b,a²,D₀)` in WINDSEMI §1 (2), giving the three denominators `pD₀b,D₀a²,D₀ba²` without a square-class reflection. In particular this exit always works at `a=1` by taking b twice the smaller opposite diagonal. Neither the sign of a center nor the inequality `a²<2d` is a proof of (9).

For a legal signed target at the two portals, if `D₀=km` with `b max(k,m)<p/2`, take the two axes of SWITCH §1 with turns `(k,mb),(kb,m)`. They have the same e and opposite cores by the two sums `k(1+b),m(1+b)` divisible by e. SWITCH §§1–2 gives an actual signed walk, not an assertion that these reversed slits are available on a chosen minimum. The arithmetic payment (9) does not require the private split.

**Example (integer check).** Take `p=21622801`, `t=2325`, `g=15`, `d=155`, `a=3`. Then (4) and (8) hold with `U=69751`. The return at T is shortest by §3; we do **not** assume shortest at (8). Take `b=62` (move a factor 5 off `2d`), giving `e=7,D₀=610321=367·1663`. Both axes are private by the strict bound. Trial division through `4650` checks primality. These are positive integral ES denominators at a hard prime, not a prime with no other payments.

**Gap.** At a shortest half, a one-half loan risks already using a one-turn donor; no such loan was invoked here. Rotation changes the center but charges the *other* cost. The dual minimum below `√p/2` is special even as an arithmetic condition: for example `p=3361` would require `t=28` or less and `p≤4t²+2t−1`, impossible. Even at a negative M with (9) failing, I do not have a general way to steer the divisors of `p+a²` or show a strict decrease to a different cell. The remaining question is about genuinely new positions or arithmetic, not a lower bound for the number of interleavings.

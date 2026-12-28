# EXIT — the other diagonal of a Fricke minimum

## §0

Result: The least total letter length of an odd directed O return is `2√p+O_η(p^(1/6+η))` at every sufficiently large prime `p≡1 (4)`, even requiring both tape lengths even. Rotation interchanges switches and repeats. At the opposite portal T the least odd winding is `√p/2+O_η(p^(1/6+η))`; a strict undershoot at `p≡1 (8)` forces the near-square shape (4). If a centered divisor b of `p+a²` satisfies (9), it pays Type I. No such divisor is forced at a general negative center.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5–6,8,10,13, [MINWIND](../z115/MINWIND.md) §§1,5, [THREE](../z122/THREE.md) §8 for the midpoint interpretation; [SWITCH](../z121/SWITCH.md) §§1–2 for the last private-walk realization only. The arithmetic exits are elementary. §§6–8 also relative to [FLOW](../z120/FLOW.md) §§3–8 cut machinery (not §2's pressure anchors) on the four-sheet cover as specified in §8 below, MINWIND §§8.1,8.3 retention and strong paths, EISEN §§8,12 crossing calculus and Selberg's congruence spectral gap on that cover; the T minimum also uses §1's rotation legality. Ineffective. §9 also relative to the divisor and rational-function Weil bounds and SWITCH §§1–2,5 (fixed-AP PNT for its last interpretation). No external priority check.

Scope: `p≡1 (8)` prime for §§1–5, `p≡1 (4)` prime for §§6–10. Full undeleted graph. At almost all these primes **all** odd O length minimizers lose all four exterior turn labels for the Type II or private Type I tests (§9). Neither a cheap T return nor a passing divisor at a general negative center is supplied. Not ES or eventual ES.

Extension (§10 only): PROVED rel. the [FREEFORM](FREEFORM.md) §§6–11 hierarchy argument (`74733553e`, order of constants, final `79e23c78d`) and its inputs, plus §§6–7 including the Selberg congruence gap: the two errors in (10) become `O_ε(p^ε)` for each `ε>0`. The independent `1/6+η` bounds above do not use FREEFORM.

Review: cross-model Opus [REVIEW_EXIT_OPUS](../../data/z123/xreview/REVIEW_EXIT_OPUS.md) at `58851eaa8`, ACCEPT-WITH-FIXES for `d9d8e4c6e..aabfde090` (§§1–5); F1–7 addressed, with the two-run X qualification in §3. Hand review of rotation, costs, classification and exit, integer replays including (4) constructions below 20000, bounded words and §5. Inherited geometric realizations taken as given; §2 trace oddness by reading, not separately replayed. No §10 coverage.

Second-round review: cross-model Opus 5.5 [REVIEW_EXIT_OPUSC](../../data/z123/xreview/REVIEW_EXIT_OPUSC.md) at `7f3953ac2`, ACCEPT-WITH-FIXES for `aabfde090..7c69e0378` (§§6–8 and §0 edits) and `7c69e0378..cf24bb35c` (§7 variant, §9 and §0 edits); F1–8 addressed. §§6–8 interface, parameters, distance logic and sampled arithmetic replay; §9 line by line with finite inverse check, taking SWITCH label convention as given. Not a review of §§1–5 or §10.

Specialist review: cross-model Opus [REVIEW_EXIT_OPUSB](../../data/z123/xreview/REVIEW_EXIT_OPUSB.md) at `571fc3cb7`, ACCEPT-WITH-FIXES on `cf24bb35c` for `aabfde090..7c69e0378` (§§6–8 and associated §0 edits) and **only** the §7 variant in `7c69e0378..cf24bb35c`; F1–6 addressed. Checked the four-sheet interface and FLOW parameter dependence, retention, balanced arms and distance proof line by line, with small-return and arm replays. Took the cited upstream proofs and Selberg transfer as given; no cell-by-cell check of §1, or review of §§2–5,9–10.

Extension review: cross-model Opus [REVIEW_EXIT_OPUSD](../../data/z123/xreview/REVIEW_EXIT_OPUSD.md) at `ff00f2baf`, ACCEPT-WITH-FIXES **as CONDITIONAL** for `cf24bb35c..c460303a6` (§10 and its §0 edits); F1–5 addressed. Checked the cover and anchor interfaces with FREEFORM `23be3f5bf`, STRIP `82ff013d9`, REDUCE `e30616671`, and MINWIND §8, with sampled arithmetic and character replays. No review of the upstream proofs, EXIT §§1–9 or specific minima. S1 `5b280c2bd` ACCEPT on `5a76b0bf0` for the four-sheet transfer with `74733553e` and its corrected dependencies. The separate hierarchy audits in FREEFORM §0 now discharge that condition.

Triage: new theorem in the relaxation (§§6–8, no listed bound improved), BARRIER-SCOPED (§9, retaining any exterior turn), NULL (opposite-portal rigidity, conditional exits at a supplied center). §10 refines the error in §§6–8.

STATUS delta: proposed clause within §1B odd winding, not a new row: “For `p≡1 (4)` the least total letter length of an odd return is `2√p+O_η(p^(1/6+η))` (also requiring even individual lengths); at almost all these primes no minimizer retains an exterior turn in the II or private I tests. PROVED rel. z123 EXIT §§6–9 incl. FLOW, congruence expansion and Weil.” With the FREEFORM round-two hierarchy and its STRIP and REDUCE inputs reviewed, replace the error in that clause by `O_ε(p^ε)` relative also to those inputs.

|Screen|Application|
|---|---|
|F1 odd squares|The lifted endpoint construction needs a nontrivial χ, impossible at an odd square. The negative fixed form has `U,K≡3 (4)`, `p≡−z² (U)`, impossible at an odd square **for `gcd(z,U)=1`**. This unit condition is automatic here at a prime (a common prime divides p but `p=UK−z²>U(K−|z|)≥U` for nonzero z, and `z=0` is impossible as `U,K≥3`); it is not assumed automatic at composites. A positive fixed form need not have this obstruction. No descent of a scaled solution at a square.|
|F2 numerator eight|The shear widths are both two. No doubling of an ET multiplier in either decoder. 131 is outside the domain; 241 is not claimed to have any 8-payment.|
|F3 composite zeros|The bounded label count per row line in §§7–8 and the crossing counts use prime level. Primality makes the determinant-p charts genuine cells via the row-line criterion; the prime-level construction and generation of paths between cells do not apply at 4545. No shortening at all composites.|
|F4 restricted|A symmetric O return of degree one would pay only `II₁`. There is no assertion of this at 3361 or any other `II₁` zero. The exit in §5 is Type I; no ★ or `I_q` assumption.|

**Screen.** This is an exact fixed-p calculation, not an averaged estimate or a positive-period-from-character argument. It uses actual interleavings. The tie in the Type I branch is still an individual divisor class, here of `p+a²` mod `4a²`. The exceptional case `p=4t²+1` in the classification below `√p/2` really occurs (e.g. 577) but then even the opposite-portal minimum does not come from an odd O return (see §4).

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

Write `P=J J*` as in THREE §8; * reverses traversal and applies Fricke. Write r for its winding, not necessarily a minimum, and L_J for the total length of J (also the individual length on either tape of P). Here L_J is even: `R⁻¹ M R` has even off-diagonals and odd diagonals, giving equal i,j parities by (1). Its negative diagonal magnitudes are `(U+K)/2±z` and its off-diagonal has magnitude `|U−K|/2`; both diagonal magnitudes are `3 (4)`. To see this last congruence, if `4|z` then `UK≡1 (8)` so `U≡K (8)`; otherwise `UK≡5 (8)` and the two residues are 3 and 7. The bounds on z give the strict midpoint inequalities also for the rotated form. Formula (1) may conjugate it by S. Thus the two centers are paired by an involution up to signs and swaps.

Rotation with reversal takes P to a symmetric T return through that other center. Indeed * transposes relative matrices, and transposing (1) exchanges i,j and transposes M; after reversal the prefix parities are unaffected by the even total on each tape. Its cost

    t=L_J/2−r                                                            (3)

is odd. For example, to see oddness directly let X,Y be the two first-half words in the original charts of the T return, with negative relative matrix N at the center. For the full f word γ one has `T γ=Y N Yᵀ` since `γ=X Yᵀ`. Thus the trace of γ is negative by positive definiteness of T. It starts B and ends A, with trace sign `(-1)^t` by even continuants: the two tapes have equal cyclic switch counts by Fricke, and mixed positive words have this sign per cyclic B-run (EISEN §6).

In particular minimizing r over J at *fixed M* minimizes `L_J/2−t` on these paired paths, not t. An O minimizer need not be a T minimizer. No half-loan has been used.

## 3. T returns: lower bound and classification below √p/2

Here and in §§4–5, t is the numerical winding at the portal T; d is a positive divisor parameter, not the portal matrix D. Write ϖ for the common factor below, which equals the O winding in the return case. The g tape keeps its original name.

**Theorem.** For every nonempty directed T return,

    4t ≥ 2√(p+3)−2.

For a positive integer `t<√p/2` such a return of cost t exists **if and only if** there are positive integers d and a satisfying

    p = 4t²+2d−a²,      d|t,     a positive odd,    a²<2d.            (4)

In this case t is minimum. Every dual O leg has **only unit interior exponents**. No dual O→E leg is possible here. The dual O→O legs are symmetric of winding `ϖ=t/d` with reversed normalized exponent lists, and exist for every (4). In particular (4) implies an O symmetric return through a negative fixed cell if ϖ is odd, with `r_M≤ϖ`, not necessarily `r_M=ϖ`.

**Proof.** Normalize the g tape by exchanging names and inverting signs (`H=[0,1;p,0]`, `H′=[0,p;1,0]`). The two positive words X,Y starting A on the dual O leg satisfy

    H X = Y H   or   H X = Y H′,

and both end A or both end B, respectively. Neither is pure by EISEN §6 and MINWIND §1. Denote the exterior lengths by `u,w` on X and `s₀,v` on Y. Then `4u s₀>p`: the first-column bottom/top slope of X times the second-column bottom/top slope of Y equals p, and each is positive at most twice the first exponent by the doubled negative fractions. One strict inequality suffices: for Y the second column includes a B-run, and for X the first column also gives strict inequality if there is an A-run after the first B-run. For a cross leg with `X=A^u B^w`, the X slope equals `2u`. For the terminal end apply reflection and reverse, exchanging colors in the cross-portal case, to get `4w v>p`. Thus both sums `u+s₀,w+v` are at least `√(p+3)`. By (2),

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

Thus in the O→O case write `(m,n)=ϖ(k,l)` and in O→E write `(2m−1,2n−1)=ϖ(k,l)` with k,l coprime. In both, `C=l x, F=l y, J₀=k y, G=k x` for positive integers x,y. All four factors x,y,k,l are odd. Write

    K₀=(k+l)/2,   B₀=|k−l|/2,   H₀=(x+y)/4,   a=|x−y|/2.

Equation (5) gives `t=K₀ H₀`. Substitution gives

    p−4t² = c H₀/ϖ − 4 B₀² H₀² − kl a²,
    c=2 (O→O),     c=4 (O→E).                                       (7)

For O→E, `B₀≥1` since `m+n` is odd. Strict positivity requires `H₀<1`, so `x=y=1`, `B₀=ϖ=1` and `p=4t²+1`. But now `u=w` and `s₀=v`, so each tape has even length, whereas the rotated leg from a T return between opposite portals must have odd individual lengths. Thus the cross leg is impossible.

For O→O, `2H₀/ϖ=p−klxy` is even, whence `H₀` a multiple of ϖ, `a` odd. Necessarily `B₀=0`, hence `k=l=1` and `H₀=t`. Formula (7) now gives (4) with `d=t/ϖ`. Conversely take `x=2t+a,y=2t−a`, `m=n=ϖ`, `C=G=x`, `F=J₀=y`. These give positive exterior lengths, (6), and even identical total lengths `2t+2ϖ`. They give the claimed words: the last matrix entry follows by determinant, and positivity realizes the walk by EISEN §10. Apply (1)–(2) for the T return. ∎

For clarity, the algebraic cross leg at `p=4t²+1` really occurs: take `k=2t+1,l=2t−1`, `x=y=ϖ=1`, whence `m=t+1,n=t`; MINWIND §1's realization argument applies to its two positive words. But after rotation and reversal that leg goes **between T′ and T**, not back to T. The O→O case with `a=d=1` does give an actual T return there.

## 4. The low-cost pair at a negative center

For odd ϖ in (4), t and d are odd by `p≡1 (8)` in (4) and `d|t`; then `d≡3 (4)`. In particular `a<d`, `(a,d)=1`. Define

    U=2dϖ²+1,      z=U−a,       K=U+2d−2a.                            (8)

The negative midpoint of §3's symmetric word is `−[U,z;z,K]`. Indeed `UK−z²=2dU−a²=p` and `0<z<min(U,K)`. With `j=(ϖ−1)/2`, the f and original g prefixes

    A^u (BA)^j,       B^(−w) (A⁻¹ B⁻¹)^j A⁻¹

have relative matrix `−[U,z;z,K]` by multiplication, where `u=(2t+a+1)/2, w=(2t−a+1)/2`. The negative definite form gives an actual cell as in THREE §8; joining to it by generic geodesics gives exactly these prefix words. Their starred reversal completes the path, verifying the midpoint claim without any sign assumption at an untested endpoint. Its opposite cell (up to signs and order) has diagonal d and off-diagonal of magnitude `d−a`.

This may give an actual descent to degree ϖ if one starts at a more expensive negative cell. But if `ϖ>1` it need not supply degree one. For `p=4t²+1`, even varying (4), odd ϖ is impossible since `2d−a²=1` forces `d≡1 (4)`. In fact any odd ϖ case needs `2d−a²≡5 (8)`.

## 5. Leaving the center by Type I

Here is a sufficient exit independent of the complementary cost minimization and not using a paid path as a donor. Work at **any** negative M with `z≠0` and let `a=min(U,K)−|z|`, a positive odd integer. Then `p+a²` is the product of the smaller diagonal and twice the smaller opposite diagonal; for example if `U≤K` it is `U(U+K−2|z|)`. For the special pair (8) this is `2dU`. Permit a redistribution of all the prime factors between those two diagonals. Suppose

    b | p+a²,     b≡2 mod 4,     (p+a²)/b≡3 mod 4,     a² | b+1.     (9)

At (8) **any** divisor b of `2dU` satisfying both residue conditions and `a²|b+1` is allowed. Taking `b=2dw`, `w|U`, `w≡1 (4)` ensures the residue conditions only; `a²|b+1` is still required. Under (9) there is a Type I solution. Indeed

    e=(b+1)/a²,       V=(p+a²)/b,       D₀=(e V−1)/4.

Here `e≡3 (4)`, `V≡3 (4)`, and `4D₀ b=pe+1`. Thus the Type I data are `(1,b,a²,D₀)` in WINDSEMI §1 (2), giving the three denominators `pD₀b,D₀a²,D₀ba²` without a square-class reflection. In particular this exit always works at `a=1` by taking b twice the smaller opposite diagonal. Neither the sign of a center nor the inequality `a²<2d` is a proof of (9).

For a legal signed target at the two portals, if `D₀=km` with `b max(k,m)<p/2`, take the two axes of SWITCH §1 with turns `(k,mb),(kb,m)`. They have the same e and opposite cores by the two sums `k(1+b),m(1+b)` divisible by e. SWITCH §§1–2 gives an actual signed walk, not an assertion that these reversed slits are available on a chosen minimum. The arithmetic payment (9) does not require the private split.

**Example (hand arithmetic and one lane engine; independent Opus replay as in §0).** Take `p=21622801`, `t=2325`, `ϖ=15`, `d=155`, `a=3`. Then (4) and (8) hold with `U=69751`. The return at T is shortest by §3; we do **not** assume shortest at (8). Use the general redistribution `b=62=2d/5`, **not** the `2dw` subfamily. Then `V=5U=348755≡3 (4)`, `a²=9|63=b+1` and `e=7,D₀=610321=367·1663`. Both axes are private by the strict bound. Trial division through `4650` checks primality. This is a Mordell-hard prime (`361 mod 840`); no absence of other payments is claimed.

**Gap.** At a shortest half, a one-half loan risks already using a one-turn donor; no such loan was invoked here. Rotation changes the center but charges the *other* cost. The dual minimum below `√p/2` is special even as an arithmetic condition: for example `p=3361` would require `t=28` or less and `p≤4t²+2t−1`, impossible. Even at a negative M with (9) failing, I do not have a general way to steer the divisors of `p+a²` or show a strict decrease to a different cell. The remaining question is about genuinely new positions or arithmetic, not a lower bound for the number of interleavings.

## 6. A second result — asymptotically least length at each p

**Theorem (PROVED relative to the inputs below).** In the full graph at sufficiently large primes `p≡1 (4)`, let L be the least total number of letters on both tapes of a directed O return of odd winding. The same asymptotic holds if requiring *both* tape lengths even. Let `t_min` be the minimum odd winding of a directed T return. As `p→∞`, for each fixed `η>0`,

    L = 2√p + O_η(p^(1/6+η)),     t_min = √p/2 + O_η(p^(1/6+η)).      (10)

In fact a **single** O return and its rotation achieve both upper bounds with O winding `≪_η p^(1/6+η)`. The terminal exponent sums are each `√p+O(p^(1/6))` and all individual exterior exponents are `√p/2+O(p^(1/3))`. No restriction to a symmetric return or to a designated negative center. This is a length theorem, *not* an improvement of the `1/23` winding bound or any lower bound on solution counts.

Inputs: [EISEN](../z114/EISEN.md) §§5–6,8,10,12 including its crossing calculus, [MINWIND](../z115/MINWIND.md) §8.1 retention and §8.3 strong paths, [FLOW](../z120/FLOW.md) §§3–8 cut machinery on the four-sheet cover as specified in §8 below, and the classical congruence spectral gap on that cover (Selberg `3/16`, in the standard property-τ form for a fixed finite-index congruence subgroup). For the `t_min` assertion use also §1 above (rotation legality). **Not** FLOW §2's pressure calculation or long anchor words. I give the changes for a much smaller exponent of anchor supply; in particular I do not substitute `δ=1/3` into the already-specialized numerical conclusion `(10)` of FLOW. All constants here may be ineffective.

**Prime classes.** For `p≡5 (8)` the matrices T,T′ in §1 must be given the **negative** of their displayed lifts to meet the diagonal convention. Their projective transformations are unchanged. Formula (1), the portal and parity rules and the cyclic switch identity (2) in §1 use only the rotations, the projective charts and `p≡1 (4)`, hence still hold. Neither §2's negative-center pairing nor (4) is invoked at `p≡5 (8)`.

**Lower bounds.** The §3 slope argument applies to **every** O→O return, not just dual legs: it uses only the normalized words and `HX=YH`. Both slopes exceed twice their respective initial exponents minus one, so `(2u−1)(2s₀−1)<p<4us₀`, also at the reversed end. Each initial and final exponent sum is therefore at least `⌈√(p+3)⌉`. There are `4r−2` interior runs in an O return of degree r by EISEN (6). Thus for any such return of total length `L₀`,

    L₀ ≥ 2⌈√(p+3)⌉+4r−2.                                              (11)

The T bound is §3, without any parity restriction. The work is to arrange both tight ends at the *same* prescribed p and pay for a short middle.

**Cover and signs.** Let `Γ=Γ(2)/±`, `Θ=Γ∩Γ₀(p)`, χ the EISEN character (Legendre symbol of the top left entry), e total signed exponent on f. Work with the cover

    Θ₀ = ker(χ|Θ) ∩ ker(e mod 2 | Θ).

The two characters are independent: B belongs to Θ, is positive in χ and odd in e, and χ is onto by EISEN §5. In particular there are four deck choices over O. The subgroup contains the projective image of `Γ(4p)`, since e mod 2 is the sum of the off-diagonal entries divided by two mod 2 (verify on A,B; this is additive by multiplication mod 4). So the lazy walk on `Θ₀\Γ` as in MINWIND §8.1 has a uniform spectral gap. This follows by the congruence spectral gap on Γ and passage to the coset quotient; the denominators of the group generators are not changing with p. Here `Θ₀\Γ` denotes orbits under left multiplication. On g the corresponding subgroup is `DΘ₀D⁻¹`; it too contains the projective image of `Γ(4p)`, since conjugating a matrix of that level by `D⁻¹` on the left and D on the right leaves its diagonals unchanged, its off-diagonals divisible by four and its bottom left divisible by p. For `γ∈Θ`, `e(DγD⁻¹)≡e(γ) (2)` by the half-off-diagonal formula since p is odd. Thus the same gap and four-lift bounds apply on g. The two tape lengths of any O return have the same parity by §1. We seek a directed path in the lifted graph from the initial O to its translate with χ negative, e even. We do **not** assume strong connectivity on this cover after cutting common slits.

Such an O return rotates to a T return by §1. Its T winding is also odd. Indeed if X,Y are its full original words before rotation then `DX=YD`, and the two rotated words before traversal reversal are projectively `R⁻¹ X R,R⁻¹ Y R`. In an initial chart `T=V₀⁻¹ D U₀` the deck element on f is `U₀ R⁻¹ X R U₀⁻¹`. Its eigenvalue on the kernel of D mod p is the eigenvalue of X there: `R⁻¹` takes that line to the kernel of T, which `U₀` takes back to the initial line. The lift sign and subsequent inversion do not affect χ. This proves the assertion by EISEN (5) on circuits, also valid at T (equivalently, conjugate the path from the base). In fact the same argument gives `t≡r (2)` for **every** even-tape O return. Since (2) gives `t=L₀/4−r`, this is equivalently `L₀≡0 (8)` and bounds the T cost by `L₀/4`.

## 7. Balanced directed endpoints supported by the retained comparisons

Here the old horizontal-row avoidance proof in MINWIND §8.2 would fail at its first step. We arrange a horizontal row in the limit, but send its direction outside the forbidden finite set by **one prescribed B-run**. Its legality at a common compact chart point imposes a real phase condition on `p/(4u)`.

Fix the lazy walk length `l` sufficiently large for MINWIND §8.1 and FLOW §8.3 using the preceding spectral gap. Take an integer `N≥1` sufficiently large that the row directions `(1,±2N)` are outside the finite set `B_l` of MINWIND (with its stipulated fixed radius enlargement as required in §8.3). Put

    √p/2 + p^(1/3) ≤ u ≤ √p/2 + 2p^(1/3),
    s=⌈p/(4u)⌉,        β=(p−4us)/√p.

Seek the f prefix `A^u B^N` and original g prefix `B^(−s)`. The relative matrix divided by `√p` is

    M=p^(−1/2) B^s D A^u B^N
      =[β,−2s/√p−2Nβ; 2u/√p,(1−4uN)/√p].

Uniformly in u it is `o(1)` from `M_β=[β,−1−2Nβ;1,−2N]`. Now

    M_β(i) = β+(2N+i)/(1+4N²).

At `β=−2N/(1+4N²)` this is on the interior imaginary axis of Q. The limiting i test near that β has window width `≍N^(−4)`, by `|Re w|<|w|²` at height `1/(1+4N²)`. Mere open overlap holds throughout `−1/(2N−1)<β<0`: the `M_β` images of ∞ and 1 straddle 0, so that side crosses the interior imaginary axis of Q. We use only the narrow window, with N fixed. Choose an **irrational** `β₀∈(−2,0)` sufficiently close to retain open overlap at i. By continuity for β in a fixed small interval around it and p sufficiently large the point i of the f tile and its g image lie in fixed compact subsets of the interiors. Thus the desired prefixes are legal on a directed path, by joining O to this cell generically and using the two reduced itineraries. In particular no common side is crossed: it carries opposite f and g arrows, incompatible with the positive f and negative g words. Reflect the construction (`z↦−conj z`, negating exponents) and reverse traversal for the finishing arm to O. Reflection descends to the cover since it preserves the top-left entry and hence χ, and negates e, preserving its parity. In the f label of that arm's interior endpoint the prefix from O used to compute the lattice is now `A^(−u) B^(−N)`.

Check the strong retention tests of MINWIND §8.1. The row lattice at the forward anchor is `ℤ² M`. At the limit `β₀` its *only* rational direction is `(1,−2N)`: for a lattice row with coefficients m,n the first entry is `w=m β₀+n` and the second `−m−2N w`; m nonzero gives irrational slope. Reflection gives the direction `(1,2N)` instead. These two lattices are not rational up to scaling, and have positive shortest lengths. Choose the shortest-row threshold sufficiently small for those limits with slack, then the comparison compact and the fixed row cutoff as in MINWIND §8.3. The finitely many prohibited neighborhood centers in §8.1 are all rational up to scaling, so choose the neighborhood radii small enough to exclude neither limit. Finally choose the direction threshold sufficiently small: only boundedly many integer coefficient pairs occur for rows up to the prescribed cutoff in a neighborhood of either matrix, and no nonzero such limiting row has any of the forbidden directions. These tests hold on a still smaller fixed interval about `β₀` for all large p. The same choices apply on every deck lift, as the row lattice is unchanged. No probability of escaping from an *excluded* lattice is being assumed. In full, the choice order is: walk length l, MINWIND §8.3 radius enlargement, N, irrational `β₀` and initial interval fixing both anchor compacts, shortest-row threshold, comparison compact and row bound, condition-2 centers and exclusion radii, direction threshold, then a smaller β interval. The last shrinkage leaves the original compacts valid.

There are `≫p^(1/3)` distinct usable u. Indeed `β=−(4u/√p)(1−{p/(4u)})` and `4u/√p=2+o(1)`. It suffices that the fractional part of `f(u)=u+p/(4u)` lie in a fixed interval of positive length inside `(0,1)` about `1+β₀/2`. On the specified interval `f′(u)≍p^(−1/6)` and the image length is `≍p^(1/6)`. Each whole translated interval in the image thus costs length `≍p^(1/6)` in u, giving the count even for integers. Also

    u+s=√p+O(p^(1/6))

by `f(u)−√p=(u−√p/2)²/u`. The f labels for each list are distinct already in the unsigned graph: the bottom rows of `A^u B^N` are projectively distinct mod p (undo the fixed B power), and likewise on reflection. If needed, take disjoint sublists of the two populations with a constant fraction remaining in each, since each is injective. The arms all cost `√p+O(p^(1/6))` **letters**, only one switch. The two lists can be lifted separately from the required initial and terminal lifts of O.

**Variant with O(1) excess length at each end.** If only `≫p^(1/4)` strong anchors are required, one can achieve `u+s=√p+O(1)`. Simply replace the displacement interval of u by `[p^(1/4),2p^(1/4)]` about `√p/2` on the same side. The f image now runs from `√p+2+o(1)` to `√p+8+o(1)` by the same identity, so still includes whole translated phase intervals. Its derivative is `≍p^(−1/4)`, giving the stated supply. The limiting lattices and retained comparisons are unchanged. This variant is **not** used in (10). With FLOW alone an anchor exponent `δ=1/4` gives the worse middle estimate `O_η(p^(3/16+η))`. For displacement `Δ≍p^δ` the end excess costs `O(1+Δ²/√p)` while the middle exponent is `(1−δ)/4` up to arbitrarily small losses. Balancing `2δ−1/2` against `(1−δ)/4` gives `δ=1/3`, hence `1/6`.

## 8. Short middle — parameter and cover checks

Use the weighted cut proof of FLOW §§3–8 on this fourfold graph, writing W for its final weight (there w) and `B_cut(S)` for the weight crossing a cut in both directions. A substantial cut contains at least half the new forward anchors and excludes at least half the new backward anchors. Then

    B_cut(S) ≫ p^(1/3).                                                   (12)

Here are details on the interface. Use the retained label set of MINWIND §8.1 and choose the §7 points as comparison anchors for those labels, completing the other retained labels with arbitrary generic compact anchors as there. One of the two populations across the cut is the smaller among those labels, and even it has size `≫p^(1/3)`. By §8.1 the mass of fixed-length walks from the smaller population into the other is a fixed positive proportion of its size. The strong paths of §8.3 give that many distinct cut segments (bounded reuse), in fixed compacts, with each interior crossing end having all four determinants `≍√p`. The `O_l(1)` walks encountering a common side are negligible. FLOW §6, first paragraph (fixed-scale component and removed-mass bound), gives (12). No estimate about the heights of the initial arms *between* their endpoints is required.

For clarity the changes to the rest of the internal FLOW argument are:

* Each base chart, crossing or cusp-pair count has at most four lifts in place of two; the number of labels per row line in §5 and §8.2 is likewise at most four. The local geometry, cusp heights and angle estimates are unchanged. In particular the clipped potential circulations and the deleted **arc** accounting of §3 lift literally; no edge is removed from the distance graph. The walk comparisons in §§5,8 require only the uniform coset gap, the fixed free walk estimates of MINWIND §8.1 and the bounded common-side count. The large retained set there is **not** restricted to §7's direction tests; those tests were only for (12). No assumption about paths between the sheets is an input to these cut inequalities.
* Put `δ=1/3`, choose `0<ε<(1−δ)/1000=1/1500` sufficiently small as in FLOW §8.5, and in FLOW §8.4 with the ledger §8.5 take the scalar parameters `P₀=p^(1/6+ε)`, `A₀=c P₀`, `b=64`, `K>10/ε` (P₀ denotes FLOW's scalar T, not the portal). In particular `A₀,P₀<p^.2`, `R₀^20/A₀=o(1)` on all included scales `R₀≤p^ε`. The error `E′=p^(1+ε)/A₀³` satisfies `E′/P₀≪_c p^(1/3−3ε)=o(B_cut(S))`. Thus FLOW (14) and the choice of sufficiently small constant c imply, with Q the outward weight and V total W out-volume including internal arcs,

      Q(S) ≫ B_cut(S),    min(V(S),V(Sᶜ)) ≪ p^(1/6+67ε) B_cut(S).

  Indeed the `A₀ B_cut(S)/P₀` contribution to imbalance has arbitrarily small coefficient, and the total volume is `O(p)` by §5. This is where the anchor exponent is used; none of the earlier `δ>9/11` pressure inequality is needed.

Take all forward anchors as sources and use directed **edge distance**. Any source-distance ball missing every backward anchor is substantial, including a stabilizing ball if the opposite set were unreachable. Positive outflow rules out such stabilization. As in FLOW §7, for `V_j` the volumes of consecutive balls and `V_*` total volume, before reaching the backward set the increase `V_j−V_{j−1}` is at least the outward weight of the j-th ball, since every edge leaving has its tail at distance j. Consequently these increases are

    ≫ max(p^(1/3), min(V_j,V_*−V_j) p^(−1/6−67ε)).

On either side of half volume this takes `O(p^(1/6+67ε) log p)` steps by grouping the smaller volume into dyadic bands (and at most one step at each end with smaller volume below 1). The resulting middle path between two chosen anchors has this many letters. Attach the corresponding arms. The lifted endpoints ensure odd winding and even individual lengths without any cyclic rebasing. Initial and terminal runs of the resulting O return are fixed on f by the prescribed B; on g the prescribed pure length s might extend by part of the middle. It extends by **at most an absolute constant**: for any such first pair `u,s′`, the same two continued fractions as in §3 give `(2u−1)(2s′−1)<p`; thus `s′<p/(4u−2)+1/2=s+O(1)`. The reversed end is identical. Taking ε small in terms of η proves (10) and the additional claims by (2),(11). ∎

**What (10) does not say.** The product bound at the two ends of an actual path is asymptotically saturated at every prime in this class. The additive cost is not controlled to within a single run: the short middle is still allowed to contain `O_η(p^(1/6+η))` changes. At a hypothetical ES failure every odd minimizer in (10) on the O side would have `r≥3` in (11); the resulting fixed increase alone is far too small. On the T side, §3 shows how exceptional it would be to force the strict threshold `t<√p/2`. None of the estimates force (9).

## 9. On almost every prime a length descent must replace **both ends**

Here is a test of the new minimum, in the full undeleted graph, not in an adversarially chosen word supply. Use turn labels up to negation and centered inversion `x↦1/(4x) mod p` as in SWITCH §§1,5. The first and last turns of the two O tapes have labels represented by the respective positive exterior exponents, including `s₀,v` on the normalized g tape by SWITCH §5 (reversal changes a prefix row line to its reflected line). The tests below even allow a switch that **discards everything else**.

**Theorem (PROVED relative to §6, EISEN §6, SWITCH §§1–2,5 and the rational-function Weil bound over prime fields).** With `𝔇=X^(−1/1000)`, all but `O(X 𝔇 X^o(1))` primes `p≡1 (4)` in `(X,2X]` have the following property. Take **any** odd O return minimizing total letter length, either unrestricted or under even individual parity. None of its four exterior turn labels, on either tape, occurs

* as an exterior turn of **any** O winding-one pair at p (full Type II); or
* as a gap turn in **any** private Type I switch at p, with even the other gap allowed nonprivate.

In the second assertion only the two coordinates of the *retained* gap need be positive below `p/2`. In particular the minimum itself has winding at least three, even at almost all the primes *with* winding one elsewhere. The same label exclusions hold for any returns with total length `≤2√p+p^(1/5)` at the primes under consideration. This is not a no-go for retaining an interior turn, changing a label, using a long path or finding some solution at a prescribed prime. No assertion that a minimum for **winding** has this property.

**Scale (not a finite exclusion).** The saving is only `X^(−1/1000)` with a further subpower loss. The whole-window exclusion below is asymptotic and gives no useful guarantee at computational scales. The Opus review reports that every tested prime near `10⁶` had a passing u in the window; a finite test of the minimum must use its actual labels.

### 9.1. A deterministic inverse exclusion

Write `U₉=√X`, `δ₉=X^(−1/7)`. All the retained exterior exponents u satisfy

    |u−√p/2| ≤ δ₉ U₉,                                                   (15)

for sufficiently large X, by the length bound stipulated or (10) with sufficiently small η. Indeed the starting lengths `u,s` satisfy `4us>p`, `u+s≤√p+O(p^(1/5))` since the final lengths also sum to at least `√p`, so `|u−s|=O(p^(7/20))`. Use reversal at the other end.

At **every** large p in question, if u satisfies (15), its absolute centered inverse r̃ is **impossible** as a Type II exterior exponent. Suppose otherwise. By EISEN (7),

    4ur̃=tp+σ,     p=4r̃s−e′,    e′=(a+b₉)/d,     a|r̃, b₉|s,

with `σ=±1`, all other variables positive integers and `e′≡3 mod 4`. Thus `r̃≥(1−o(1))tu`,

    4r̃(ts−u)=te′−σ>0,     e′≥(4r̃−1)/t ≥ (4−o(1))u.

Since `e′≤r̃+s`, `r̃s/p≤1/(4−1/r̃−1/s)≤1/3+o(1)`; hence `ts=(4ur̃−σ)s/p≤(4/3+o(1))u`. Consequently `a≥e′−b₉≥(8/3−o(1))u`, `d=(a+b₉)/e′=o(a)`. But `a|tb₉−σd`, forcing `σ=1,tb₉=d`. Now `te′−1=a/b₉≤r̃`, impossible. These bounds use `s/p=O(1/r̃)` from the same product estimate. The sign discarded by the label has thus not been used as a positivity assumption.

For u itself to be an exterior exponent requires `p=4us−e′` with `e′|a+b₉`, `a|u,b₉|s`. As above `s=√p/2+O(δ₉ U₉)` by `1≤e′≤u+s`. Thus there are `O(δ₉ U₉²)` possible pairs `u,s`, since `u≍U₉` and `|s−u|≪δ₉ U₉`. For each, the divisor bound gives `X^o(1)` choices of `a,b₉,e′` and hence of p.

### 9.2. Opposite Type I cores

If one coordinate of a private I gap is r̃, its other coordinate must be u: they multiply to `1/4` mod p, and for the private gap both lie strictly between 0 and `p/2`. In particular when the inversion sign is wrong a match is impossible. By interchanging the ends and the splittings, the Type I test can therefore always be written

    u=k a,      v=m b₉,      4u m b₉=pe₉+1,       a+b₉=ce₉                (16)

in positive integers (SWITCH §2, equivalently WINDSEMI §2 (3)). In detail, for two gaps `(u,v),(r₁,s₁)` we have `uv=r₁s₁`, `e₉|u+r₁,v+s₁` and e₉ coprime to `uv`. Take `k=(u,r₁)`; the switch of both coordinates is harmless. Below we drop *all* bounds on v and the other gap, which can only enlarge the counted set. The point of the count is that at a balanced first coordinate even `v≈e₉√p/2` is allowed, and e₉ can be large. Simple counting of coordinates no longer works.

Use the necessary conditions

    m/e₉=(u/b₉)(1+O(δ₉)),      e₉|4k a² m+1,      (e₉,4ka)=1,              (17)

from (15)–(16). We count p by its parameters. All ranges are polynomial in X. At `b₉≤U₉ 𝔇`, `e₉≤a+b₉` and the first estimate in (17) bound e₉ and m. At `b₉≥a/𝔇`, `mc≍u` bounds m,c, then `e₉|4k a²m+1` bounds e₉ and `b₉=ce₉−a` bounds b₉. In the middle range `e₉c≪U₉/𝔇` and `m≪e₉/𝔇` suffice. For any u, `k,a` have `X^o(1)` possibilities.

* If `b₉≤U₉ 𝔇`, choose b₉ then `e₉|a+b₉`. At each choice m is in one class modulo e₉ in an interval of length `O(δ₉ U₉ e₉/b₉)`. Summing the cost `O(1+δ₉ U₉/b₉)` gives `≪X 𝔇 X^o(1)` over all u. If `b₉≥a/𝔇`, then `mc=u(1+O(𝔇))`. Choose that product, split it, and take `e₉|4ka²m+1`; this recovers b₉. Same bound.
* Otherwise `U₉ 𝔇<b₉<a/𝔇`, so `k≪𝔇^(−2), e₉c≪U₉/𝔇, m≪e₉/𝔇`. At `e₉≤X^(.1)` pick e₉, then m in that range and `b₉≡−a mod e₉` within `O(δ₉ U₉ e₉/m)` of `u e₉/m`. Summing `O(1+δ₉ U₉/m)` over e₉,m costs `O(X^(.2)/𝔇 + δ₉ U₉ X^(.1) log X)` per u and splitting, again sufficient.

For the remaining range `e₉>X^(.1)` first choose `k,e₉,c`. There are `O(U₉ 𝔇^(−3) log X)` such triples. Let `e₂` be the full product of prime powers of exponent ≥2 in e₉. Triples with `e₂>X^(.04)` number `O(U₉ 𝔇^(−3) X^(−.02) log X)`: sum `1/e₉` over multiples of squarefull numbers above that cutoff, using `O(√H)` squarefull numbers up to H (write as a square times a cube). They cost at most `O(U₉/𝔇)` choices of `a,m` each by (17).

For each surviving triple a varies in an interval inside `[1,O(U₉)]` with `b₉=e₉c−a>U₉ 𝔇`. Put `ρ=X^(−.02)`. Cover by `O(1/ρ)` intervals of length at most `ρ U₉`, still with this b₉ bound. Each gives a box for `a,m`: m is within `O(δ₉ e₉/𝔇)` of

    k a e₉/(e₉c−a),       whose derivative is   k e₉²c/(e₉c−a)² ≪ 𝔇^(−5) e₉/U₉.

Thus m has range length `O(ρ 𝔇^(−5) e₉)=O(X^(−.015) e₉)`. In each box count the graph `m≡−(4k)⁻¹ a^(−2) mod e₉`. For intervals with M,N integer points the bound is

    MN/e₉ + O((1+M/e₉)(1+N/e₉) X^o(1) √(e₉ e₂)).                         (18)

Indeed split intervals into pieces of at most e₉ terms. On such pieces use Fourier completion with normalized coefficient bounds `O(1/(1+|j|))` at centered frequencies. The zero pair costs at most `MN/e₉` before splitting or the corresponding area for each piece. At a nonzero pair `j,l` the complete sum on units with phase `j x + l λ/x²` (`λ` a unit) is bounded by `X^o(1) √(e₉ e₂) gcd(j,l,e₉/e₂)^(1/2)` by CRT, the trivial bound on `e₂` and the Weil bound at every other prime where the phase is nonconstant. All primes are odd, and a nonconstant phase has a pole of order one or two, so is not exceptional. Sum the gcd factor by its divisors: for frequencies divisible by a specified divisor d, at least one frequency nonzero, the two weights sum to `O(log²(2e₉)/d)`. This gives (18).

The main term per triple summed across boxes is `≪U₉ X^(−.015)`; the error is

    ≪ X^(.02+o(1)) (e₉+U₉) √(e₂/e₉) ≪ U₉ X^(−.009+o(1)).

Multiplication by the triple count suffices. This proves the claimed exception bound after the Type II exclusions. ∎

**Implication.** If the first try at a proof is to minimize the total number of letters and retain the ends, the difficulty is present on a density-one set in **each** hard progression (by the fixed-AP PNT), not just at a hypothetical ES failure. In contrast, if ES fails then (11) gives only the pointwise `L≥2⌈√(p+3)⌉+10`. A mechanism giving a larger gap *only under failure* cannot rest on the absence of the exterior switches just tested.

## 10. Balanced endpoints with a subpower middle

**PROVED rel., ineffective**, using [FREEFORM](FREEFORM.md) §§6–11 (`74733553e`, final `79e23c78d`), including the §8 item 3 and §10 phase-band correction and the REDUCE (`394e505e6` §§7–9), STRIP (`c7b12967e` §§1–5), UNWIND, MINWIND and EISEN inputs, and §§6–7 above. In particular fix the band from the compact cutoff **before** choosing the edge threshold, and the hole loss only afterwards; the retained comparison uses `c_i μ/2` before STRIP losses, not a uniform `μ/2`. We use the **argument** for its cut hierarchy (6) and directed distance, not just its theorem on the two Jacobi sheets. Retain the independent §6 congruence gap. Then for each fixed `ε>0` and every sufficiently large prime `p≡1 (4)`, with the same minima and both O parity options as in (10),

    L = 2√p + O_ε(p^ε),       t_min = √p/2 + O_ε(p^ε).

One O return of odd winding and even individual lengths and its T rotation suffice for both upper bounds. The O winding is `≪_ε p^ε`, also for every odd O length minimizer by (11). No bounded winding follows, let alone one. The screens of §0 apply, including the use of prime level and nontrivial χ.

**Four-sheet interface.** Run FREEFORM's proof on the `Θ₀` cover of §6, not by pulling back a cut inequality on the smaller graph. In its §7 use the §6 uniform lazy-walk gap on the new f labels, choosing the fixed comparison length sufficiently large. The free lifted trees, marked lattices `Γ(2) D X/√p` (orbits under left multiplication), chart comparisons and bounded multiplicity per fixed walk are unchanged. There are now at most four labels per row line or cells per relative matrix. In §§8–10 form the phase permutations on the actual lifted incidences with the same local port order. A block still follows the same finite partial permutation **of centers and ports**, not of sheets. A repeating matrix and port trapped in the outer neighborhoods still gives a whole cycle. Indeed `Θ₀` is normal in Θ, with deck group `(ℤ/2)²` by §6. The same period words repeat in the base, so the step through one period acts by the same deck element on each repetition (the deck group is abelian). Its square is the identity. The lifted state therefore recurs within two periods; injectivity of the phase permutation makes the whole phase cycle lie in the block. The norm, interpolation, divergence and length charges are on visits and edges in that cover; high paths and sandwich comparisons lift locally, incidence degrees do not grow, total mass remains `O(p)`. Thus no new connectivity hypothesis is needed to run (6) and the §11 argument there.

**Anchor clearance.** Use the last paragraph of §7 here, so both supplies have size `≫p^(1/4)`, attachment lengths `√p+O(1)` and one switch each. For FREEFORM §7's additional finite rational exclusions, fix the initial strong comparison compacts using the two irrational limiting lattices and the short-row threshold first. After the finite hierarchy and marked center list are chosen, include the projections of the latter in MINWIND §8.1's finite rational exclusion. At `β₀` neither limit nor any bounded right translate of one is rational up to scaling. The excluded set is finite, so after shrinking the balls and the β interval, the whole family `ℤ²M_β` and its reflection avoid it by continuity, although rational β in the interval give rational lattices. Unmarked clearance suffices for marked clearance. Re-fix MINWIND's condition-3 threshold **after** augmenting condition 2: the finite set of bounded rows at `β₀` still avoids the forbidden directions by §7, so if necessary shrink the fixed interval again (before `σ₀,ρ₀`, FREEFORM §7 step 3). This retains `Q₀` clearance without changing the comparison compact or the initial phase band fixed from it. The fixed interval still gives `≫p^(1/4)` anchors; use disjoint label sublists as in §7 here.

Take the two attachment lists at the distinct O lifts of §6. The `≫p^(1/4)` supply suffices because the errors in FREEFORM (6) and (13) are relative, with no analogue of FLOW's `E′`; any bounded common-slit loss is negligible. FREEFORM §11 (12)–(13) and its **zero-flow** distance argument now join them by `O_ξ(p^(4ξ) log p)` directed edges for arbitrarily small fixed ξ. In particular a stabilized reachable cut separating the lists is impossible. Take `4ξ<ε`, attach both arms, then use §6's sign and parity calculation and (2),(11). This proves the extension independently of any pressure estimate for the size of these lists. The estimates independent of FREEFORM remain those of §§6–8.

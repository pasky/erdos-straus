# LADDER — a height bound for two funded rational roots

## §0

Result: For distinct rational roots on Y related by one global sign, the label is `R≪p^(13/9)` (the zero-gap branch of §2; `R≪p^(10/7)` for nonzero gap) unless the roots multiply to the reserve **over ℚ**; above `C p^(3/2)` that exception pays by a repeated root greater than one on X at `f≪√p`. The original Y label is `o(p²)` ineffectively by Siegel for distinct roots, but can be `≍p²` for repetitions.

Further result (§6): At that same p any single funded Y root extends to arbitrarily late one-root labels with fixed reserve, fixed unspent budget, fixed norm quotient and unbounded prime support on both sides of the root. None of those sufficiently late labels pays even by a different ratio.

Label: PROVED elementary for the `13/9` bound and X transfer; also Dirichlet for the repetitions family, Siegel's integral point theorem for `o(p²)` and Pell's theorem in §6. §5's ineffective power saving is CONDITIONAL on truncated Vojta (V) for four lines in the plane, using also Siegel as in §3.

Scope: At a prescribed prime, incoming debt one, arbitrary positive rational reserves and roots, actual whole product budget, and **one global sign** (automatic for prime-power R). No assertion for a pair in different local orientations, and no supply of even one pair. No priority claim.

Review: Internal hostile cross-lab [Opus](../../data/z135/xreview/REVIEW_LADDER_OPUS.md), `a3a276cdd` on `8ca826dc3`, ACCEPT-WITH-FIXES. Hand-checked §§1–6 including payment from (4), both gap branches, Siegel and the deduction from (V); replayed §2 at 233, §4 at 2669521 and §6 at 2521 (divisor residues and one Pell step, not the exact congruent power). No re-audit of VEER's screen or conventions beyond the checked divisibilities, VOJTAINV's statement or Lean, or numerical test of (5)'s asymptotics or constant. Post-review fixes including the suggested Siegel ending in §5 not separately audited.

Triage: BARRIER-SCOPED (long inverse labels).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|As in [VEER](../z134/VEER.md) §§4,6, at a unit square every prime of the Y budget has positive Jacobi sign at R, whereas the reserve must have negative sign. No statement about scaling a solution.|
|F2 numerator eight|The shifts, direct level and returned denominators use four. No forced divisibility by eight and no prediction at 131,241.|
|F3 composite zeros|The input is prime. Nothing predicts a Type II hit at 4545 or a restricted hit at any composite.|
|F4 restricted primes|No ★, López or single-field claim at 409,2521,3361. The repeated-pair examples choose p last.|

**Exit and gap.** For a given prime `p≡1 (8)` choose `R>0`, `R≡3 (4)`, and put `N=(pR+1)/4`. Write `𝔅(a/b)=ab` in lowest terms. The sufficient input is

    r²≡s²≡−M,    r≡σs (mod R),    σ∈{1,−1},    𝔅(r) 𝔅(s) 𝔅(M) | N,       (1)

with `r,s,M` positive rationals. The opposite ratio `rs/M` for σ positive or `r/s` for σ negative pays by VEER §6. This is not a test of generation, a requirement of short roots, or a necessary condition for ES. We bound how late such a pair can occur even if obtained via a long detour. In particular unrestricted Dirichlet supply of R cannot itself give unrestricted shots with two funded representatives. No estimate over p, near-square exclusion or collision of factors on different shifts is used.

## 1. Orientation

Write `r=a/b, s=c/d, M=h/j` in lowest terms, `H=hj`, and put

    m=ad,   n=bc,    i=jac,   l=hbd,    4N=4THmn=4Til=pR+1.

Here T is a positive integer. Thus `m≡σn, i≡−σl mod R`. Swapping the roots exchanges m,n only; inverting the roots and M exchanges both pairs. We can and do take `m≥n, i≥l`. For distinct roots `m>n`; if also `rs≠M` then `i>l`. In that case put

    t=(m−σn)/R,         u=(i+σl)/R,
    f=(4TH n²−σ)/R,     g=(4T l²+σ)/R.                                   (2)

All are positive integers by the congruences, and

    p = 4TH n t + σ f = 4T l u − σ g.                                     (3)

In particular the payment itself has a **direct** description: for σ negative take `(G,U,V,v,k)=(TH,n,m,t,f)` and for σ positive take `(T,l,i,u,g)`. Then

    4GUV=pR+1,  U+V=vR,   k=(4GU²+1)/R=4GUv−p,   0<k<p.                  (4)

The strict upper bound follows from `4GU(V−U)>2`. These identities do not require U,V coprime. They yield `4/p=1/(GUv)+1/(pGUV)+1/(GVv)` and `k|pU+v`. In particular `R≪p²/(G v² k)` since `p+k=4GUv<2p`. This much works for **all** (1), including the equalities excluded from (2): the paid pair has unequal terms because its sum is divisible by the odd modulus R, prime to both terms. Compare [LAST](../z132/LAST.md) §3 for (4). The extra nonzero pair of (2) is what improves the height.

## 2. Two nonzero quotients

**Theorem.** Under (1), `r≠s`, `rs≠M`,

    R ≪ p + p^(13/9) / T^(3/5).                                          (5)

This applies also if one root is the rational number 1. For a prime power R, equality of squares of units forces one of the two global signs by oddness. No primality of R is otherwise needed.

**Proof.** It suffices to take `R≥100p`. In both pairs the larger entry is at least `R/2`; hence `n≤(pR+1)/(2THR)`, `l≤(pR+1)/(2TR)`. By (2) both f and g are at most `p/10`. Put

    A=Ht²,   B=u²,   W=min(A,B),   F=p²/(TR),   S=f+g,   D=σ(Bg−Af).

Squaring (3) gives

    (p−σ f)²=4T A(fR+σ),    (p+σ g)²=4T B(gR−σ).

Consequently

    Af ≍ Bg ≍ F,     S ≍ F/W,      A+B ≪ F,
    4TR D=S(2p+σ(g−f))+4T(A+B),     D ≍ F²/(pW).                          (6)

For the last comparison `T(A+B)≪p²/R≪p`; in particular `D≥1`, `W≪F²/p`.

Eliminating R from the squares gives

    D p²−2fg(A+B)p + σfg(Bf−Ag)−4T AB S=0.

Completing the square and using `(Bg+Af)²−D²=4ABfg` gives the integer gap

    U=S(Bg+Af),      Z=2Dp−2fg(A+B),
    U²−Z²=S D(S D−16T AB).                                                (7)

Thus `S|(U−|Z|)²` since `S|U`. Moreover

    |U−|Z|| ≤ D(S D+16T AB)/(Bg+Af) ≪ D²/W + T D W,                       (8)

using `AB≪FW`. A nonzero gap therefore forces

    F/W ≪ F⁸/(p⁴W⁶) + T² F⁴/p².

Either `F⁷≫p⁴W⁵` or `T²F³W≫p²`. In the first case `R≪p^(10/7)/T`; in the second `T² F⁵≫p³` by (6), so `R≪p^(7/5)/T^(3/5)`.

The gap **can** vanish. Then `S D=16T AB`. Exchange `(A,f)` with `(B,g)` and change σ to its negative if needed, so `A=W≤B`. This preserves D and all estimates. Now `Dg≪T W²` by (6) and the equality, and

    B(16T A²−Dg)=D(A g−σD).

The coefficient of B cannot vanish: simultaneous vanishing forces `D=A g` and `g²=16T A`, impossible since both f,g are odd. Thus `B≪D(A g+D)≪T W³+D²`. Since `S≍F/W` we have

    F ≪ T W² B / D ≪ T² W⁵/D + T W² D.

By (6) this requires `F³≪p T² W⁶` or `p≪T W F`. In the former, `W≪F²/p` gives `T² F⁹≫p⁵`, whence `R≪p^(13/9)/T^(7/9)`. In the latter `T F³≫p²` gives `R≪p^(4/3)/T^(2/3)`. This proves (5). ∎

For the zero gap algebra take `p=233, R=343, r=37, s=10/9, M=3, T=2`. Indeed `37·9+10=343`, `37²+3=4·343`, `10²+3·9²=343`, `4·2·3·37·10·9=233·343+1`. Then `t=u=1`, `f=7,g=17`, `A=3,B=1`, `S=24,D=4`, and `SD=16TAB`. This illustrates the identity, not the large-R range of the proof.

## 3. Exact equality over the rationals

Suppose `r≠s` but `rs=M`; necessarily `σ=−1`. Now `u=0`. Write

    x=(a,d),      y=(b,c),     A=(a/x)(d/x),     B=(b/y)(c/y).

The fraction `rs=(a/x)(c/y)/((b/y)(d/x))` is reduced, using the two original coprimalities as well. Thus `H=AB`, `m=A x²`, `n=B y²` and `N=T(Hxy)²`. In particular this exception is not just a mixed choice of signs. Formulas (4) with `G=TH, U=n, V=m, v=t, k=f` still hold, and give

    tR=A x²+B y²,     p+f=4TH B t y²,       fR=4TH B² y⁴+1,
    R ≪ p²/(T H t² f),      A f x²=4T A B³ t y⁴−B f y²+t.                 (9)

**Repeat on Y itself.** In this branch `R>p` forces `x>1`: otherwise `R<2A/t` whereas `p>2TH B t y²≥2A t` by `f<p`. Take both roots equal to x and the reserve `n/A`. Indeed `x²≡−n/A` and `x² 𝔅(n/A)` divides `mn`. Here `𝔅(n/A)` may be a proper divisor of `nA` since a and c need not be coprime. Thus if **no** repeated pair with root greater than one fits Y at the same R for **any** reserve, (5) bounds every distinct hit there (up to enlarging its constant). The reserve may change.

**Reduction to a repeated X pair.** For `R>C p^(3/2)` with C absolute sufficiently large, (5) has already excluded all other distinct pairs. Here `f≪√p` by (9), and `y>1`: otherwise `B≪√p` since `H≥B` and `p+f<2p`, and `R=(B(p+f)/t+1)/f≪p^(3/2)`. Take on X at f

    M′=t/(pB),          r′=s′=y.

Indeed `f|p B y²+t` by (4), and `𝔅(M′) y²` divides `p (p+f)/4=p TH B t y²`. The units at f follow from `p+f=4TH B t y²` and `0<f<p`; also `f≡3 (4)`. This pair pays via `p B y²/t` on X. It gives the same triple (4), not a new independent solution. Neither distinctness nor primality of the modulus is required on X. The change of label is available **after** funding, not from a square class.

**Unconditional original-label bound.** For distinct roots even this branch has `R=o(p²)` as p grows. Otherwise (9) fixes `T,A,B,t,f` along an unbounded subsequence. The even quartic on its right has four distinct roots: t is positive, and `B²(f²−16T A B t²)` is nonzero by oddness of f. Thus the equation for x,y is a smooth affine curve of genus one (degree-two cover branched at four points). Siegel's integral point theorem makes its integral solutions finite for each such fixed set of coefficients, contradicting `p+f=4TH B t y²`. This is ineffective and alone supplies no exponent gap.

## 4. Repetition cannot be ignored

The `O(p²)` height in (4) is attained in order for Y when repetitions are allowed, even with roots greater than one. Take arbitrarily large prime `p≡1 mod 840`, `p≡−3 mod 44·13²` by CRT and Dirichlet. Put

    U=(p+3)/44,    R=(44U²+1)/3,    V=R−U.

Here `U≡2 mod 3`, so R is integral and `R≡3 (4)`; `4·11 U V=pR+1` and `(U,V)=1`. Then `R∼p²/132` and `r=s=13`, `M=13² V/U` meet (1) since `13²|U` and `V≡−U mod R`. This is just the general repeat from a paid ratio containing a square factor. There is no prime-power assertion about R here, nor a lower bound for the **least** successful label.

## 5. A further original-label bound, conditional

Assume Vojta's truncated “more general abc” conjecture (V) as in [z116 VOJTAINV](../z116/VOJTAINV.md) §4, **only** on the projective plane over ℚ with the four lines below. Outside a proper closed set the log canonical height on rational points is at most the once-truncated finite count `N^(1)` plus ε times the hyperplane height and `O_ε(1)`. This is a four-term abc inequality allowing exceptional curves. We assume the informal form there (Lean checks reported, unrefereed; no audit of statement match or counting conventions here). Then for some absolute `δ>0`, **all distinct** pairs in (1) satisfy `R≪p^(2−δ)` even at the original label. This is conditional and ineffective; δ is unspecified.

Otherwise take a sequence of (9) with `p→∞`, `R=p^(2−o(1))`. All of `T,H,A,B,t,f` are `p^o(1)`, and `y=p^(1/2+o(1)), x=p^(1+o(1))`. In the projective plane use

    [X:Y:Z]=[4T A B³ t y⁴ : t : B f y²],        X+Y−Z=A f x².

The coordinate lines and the fourth line `X+Y−Z=0` have simple normal crossings and log canonical class a line. The height is `(2+o(1)) log p` by `X/Y=4TH B² y⁴`, but the truncated count is at most `log(4TH t f x y)=(3/2+o(1)) log p`. Thus (V), say at ε=1/10 with hyperplane height, puts an infinite subsequence on a fixed geometrically integral curve (discard isolated points and intersections of distinct conjugate components).

On its projective normalization the rational function `q=XY/Z²=4TH t²/f²` must be constant: its height is `o(log p)`, whereas any nonconstant function on a fixed smooth projective curve has height comparable up to bounded terms with a positive-degree height, by ampleness. The plane height pulls back to such a height, and we omit the finitely many singular points.

The fraction `4TH t²/f²` is reduced: `fR=4TH B² y⁴+1` makes f prime to `4TH`, and `(f,t)=1` by `p+f=4TH B t y²` and `0<f<p`. Thus constancy fixes f and `THt²`, leaving only finitely many choices of `T,H,A,B,t,f`. The fixed-coefficient Siegel argument of §3 now gives the contradiction, with no second application of (V).

## 6. One funded root can climb indefinitely at fixed p

Suppose only one root is supplied on Y: `r=a/b`, `M=h/j` reduced, `r²≡−M mod R`, `S H a b=N`, `H=hj`, S a positive integer. Put `d=(j a²+h b²)/R`. Fix **any** positive integer modulus C. There are arbitrarily large labels `R′` with one such root `a′/b′` and the **same** `p,M,S,d`, satisfying

    R | R′,    (R′,a′,b′) ≡ (R,a,b) mod C.

In fact one can iterate with strict increases preserving the exact valuations at all old prime factors of `R,a,b`, gaining at least one new prime in each of the three integers at each step. This makes no primality assertion for `R′`. Even allowing a fresh reserve and a different factorization, there is **no** Y payment at sufficiently late labels: (4) gives an absolute `O(p²)` ceiling for any opposite ratio within budget. For a second root `c/e` alongside the displayed one with the same M already `ce|S` forces `R′≤jc²+h e²≤(h+j)S²`.

**Proof.** The seed gives

    Q(a,b)=p j a²−4S H d a b+p h b²=−d.

Hence `Δ=(2S H d)²−p²H` is positive. Also H is not a square since `−M` is square modulo `R≡3 (4)` and H represents the same class as M modulo squares. At any prime of odd valuation in H the valuation of Δ is the same, since `p∤H` by `H|N`. Thus Δ is nonsquare. With

    J = [[2S H d, −p h], [p j, −2S H d]],

we have `J²=ΔI`. For a positive integral Pell unit `z+w√Δ>1` of norm one, `zI+wJ` has determinant one and preserves Q by expansion. Take powers congruent to I modulo `C p R` (finite group). Acting on the seed, they preserve primitivity and positivity: real powers given by `z=cosh θ`, `w=sinh θ/√Δ` give a path, and negative Q forces both entries nonzero of like sign. Both entries tend to infinity along these powers: the expanding eigenprojection is nonzero since eigenlines are isotropic; its two components are nonzero since neither coordinate axis is isotropic.

Then `R′=(4S H a′b′−1)/p` is integral and congruent to R modulo `C R`. For every C it is `3 mod 4` since `R′−R=4SH(a′b′−ab)/p` and p is odd. The invariant Q gives `j a′²+h b′²=d R′`, so the new root is funded. Enlarge C at each iteration by powers of all old primes strictly exceeding their valuations in the three integers. This proves the iterative version.

For example at `p=2521, R=71`, one can start with `r=4, M=339, S=33` (`d=5`), although even the initial label does not pay. Indeed `N=2²·3²·11·113`; multiplying `{1,2,4}`, `{1,3,9}`, `{1,11}`, `{1,113}` gives the centered divisor residues

    −35,−34,−32,−31,−30,−29,−27,−25,−16,−15,−10,−5,
    1,2,3,4,6,7,9,11,12,13,18,21,22,23,26,28,33

with no opposite pair. No assertion about other labels is needed.

**What remains.** Neither the two-quotient calculation nor this height argument constructs an opposite pair from below. For instance, imposing `R≡−1/p mod 4𝔅(M)` at arbitrary size can buy the reserve, but fixed rational representatives already require `R|j a²+h b²`; varying both representatives under the actual disjoint budget still leaves (5), (9) or the repeated-pair ceiling (4). A prescribed prime needs one paid choice inside those ranges, not simply unboundedly many auxiliary primes.

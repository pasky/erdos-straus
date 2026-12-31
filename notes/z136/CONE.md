# CONE — minimum Y launches and the height of a fractional arm

## §0

Result: At each prime `p≡1 (8)` the §4 PORCH launches are Pell-fundamental (least R at their `E=N²/(UV),d=1`) and cannot pay even after changing d at fixed L: payment requires `L²/4=4Ed²≤3p³/2`.

Height bounds: For the smaller root arm s, `log(R/s²) ≤ 4√(log p log s)+O(log p)` with leading coefficient 4 sharp at **each fixed p** (§5). Also `R≪min(p⁶s⁴,p⁷s³)`; the first exponent profile is attained along **sequences of primes** at each `s=p^{δ+o(1)}`, `0≤δ≤1` (§6).

Label: PROVED relative to elementary Pell theory, Dirichlet, Siegel's integral point theorem (only for field variation), and the fixed-progression prime number theorem and Bombieri–Vinogradov (only for intermediate sharpness in §6). Supply and fixed-reserve field variation: [PORCH](PORCH.md) §§1–3 (separate pins `48ff1204b`, `3996d8e4f`; later `30034b5b3`, `b6cbf635e`). The instance used here is proved directly. No priority claim.

Scope: One reduced positive rational root funded once by `N=(pR+1)/4`, not `pN`. A reduction required to stay in the real field of an arbitrary input cannot give a p-only height bound: along the `T=1` variant below of PORCH §3 with reserve `2l` for any fixed prime `l≡3 mod 4`, `(l/p)=−1`, the least R of **any** launch in the input field tends to infinity (Siegel plus pigeonhole). Unrestricted field changes are not excluded. No unconditional payment or ES conclusion at a prescribed prime.

Review: Three hostile cross-lab Opus reviews of `8aab7c44c`, all ACCEPT-WITH-FIXES, hand-checks of §§0–6. Independent replay scopes (details and exclusions in the linked reports):

* [A](../../data/z136/xreview/REVIEW_CONE_OPUS.md) `ac9195eb7`: five §4 Pell minima; (1) at `p=17,41` through `R=4000,1500` respectively, §6 identities at 17 below 6000; §5 family at 17, §6 at 2521. BV modulus level only.
* [B](../../data/z136/xreview/REVIEW_CONE_OPUSB.md) `4fd06f581`: §§1,5,6 identities on 834 launches, §3 ordering on 1894, seven §4 Pell minima at `i=3`, §5 sharpness at 17,41 through `i≤137`, §6 endpoint families at four primes. Hand-checked BV bookkeeping.
* [C](../../data/z136/xreview/REVIEW_CONE_OPUSC.md) `f9980cf5b`: 918 decompositions at six primes `R<1200` (including high-precision decimal walk checks), 540 §3 keys, 146 §2 Pell checks, twelve §4 minima and five field samples, §5 at 17, §6 at 2521,9241. Hand-checked BV bookkeeping.

Limited multiple-launch coverage; no numerical verification of the full d>1 reduction, intermediate-δ asymptotics or uniform constants. No reproof of cited external theorems, audit of companion notes or priority search. Post-review fixes not separately audited.

Triage: BARRIER-SCOPED (minimum height and changing field).

STATUS delta: none.

**Exit first.** Fix a prime `p≡1 (8)`. A launch consists of positive integers

    R≡3 mod 4,    N=(pR+1)/4=S H a b,    d R=U+V,
    U=h b²,       V=j a²,     H=h j,     (a,b)=(h,j)=1.                 (1)

Thus the reserve `h/j` and root `a/b` in [LADDER](../z135/LADDER.md) §6 cost `H ab|N`. For a payment we want `UV|N` **after reducing the ratio**: for coprime U,V put `G=N/(UV)`; the integral triple is `GdU,pN,GdV`. Cancelling a common factor of U,V also divides d by it since `(N,R)=1`. By uniqueness of factorization any coprime U,V with `UV|N²`, `R|U+V` can be written as (1): write each as squarefree part times square, then `H ab|N`. For such a choice `ab|S` pays. It is not enough to reduce height without meeting this price. §3 gives a single test per pair of coefficients `N²/(UV),d`, and §4 proves that a pointwise supply can already be minimal and far too high.

**Screens.** F1: `−H` is a unit square mod R, so `(H/R)=−1`. For any odd prime `l|N`, reciprocity gives `(l/R)=(p/l)` since `pR≡−1 mod l`; if `2|N`, then `R≡7 mod 8`. Thus `(H/p)=−1`; replacing p by a composite odd square (outside our prime scope) would make every such sign positive, excluding (1), not scaled ES solutions. In particular `H≥2`, and `p∤R d` since `U+V≡0 mod p` would imply `(H/p)=1`. F2: the shift and divisibility in (1) use four. Neither the dynamics nor the growth estimates force the price, even at numerator four; no prediction for 8/131 or 8/241. F3–4: prime input only; no Type II prediction at 4545 or restricted claim at 409,2521,3361. No distance-from-squares condition.

## 1. The integer walk with growing p-powers

Interchange arms so `U<V` (equality is impossible since R is odd and coprime to N). No coprimality between U and V is needed for the walk. Put

    B=4S√H,   L=B d,    D=L²/4−p²,    ρ=(L+2√D)/(2p).

The equation `p(U+V)+d=L√(UV)` gives `L>2p`, `D` a positive integer and `ρ>1`. The real field in LADDER is `ℚ(√(HD))`; it is quadratic since any prime of odd valuation in H is prime to D. Consider the recurrence

    z₋₁=√V/p,    z₀=√U,    zₙ₊₁=L zₙ−p² zₙ₋₁   (n≥0),   wₙ=zₙ/pⁿ.

For `n≥0`, `zₙ` is a positive integral multiple of `√h` for n even, `√j` for n odd. Indeed the factors alternate by the recurrence (at n=0 the denominator cancels), and

    L zₙ zₙ₊₁−p² zₙ²−zₙ₊₁² = d p^{2n+1}.                           (2)

This follows from (1) at `n=−1` and multiplication by `p²` at each step. It implies positivity. Equivalently

    wₙ=cρⁿ+eρ⁻ⁿ,        ce=pd/(4D),          c,e>0.                    (3)

Substitute into (2) and use `ρ+1/ρ=L/p`. Since `w₋₁=√V>√U=w₀`, the convex sequence tending to infinity attains its minimum over `n≥−1` at some `m≥0`. At such an index set

    x=z_m,    y=p z_{m−1},    z=z_{m+1}/p,    v=min(y,z).

The following inequalities include ties and `m=0`:

    y,z≥x,   y+z=Lx/p,   yz=x²+d p^{2m−1},
    p^{2m} d ≥ (L−2p)x²,     d(B x v−p^{2m})=p(x²+v²).                (4)

Indeed `(y−x)(z−x)≥0` gives the inequality, and the last identity uses either root of the displayed sum/product. The key distinction from a rational Vieta flip is that `p B x v` is a multiple of 4, while `p^{2m+1}≡1 mod 4` since `p≡1 mod 4`. Hence the positive bracket is at least `3/p`.

Write `Y=V−U` and

    X=(D R−p)/(2S H),     η=(X√H+Y√D)/d.

Straight substitution, or completing the square in `4 S² H Y²=D R²−2pR−1`, gives

    H X²−D Y²=d²,      2 D a b=p X+2 S d².                            (5)

Here X is positive: `X>−p/(2SH)>−d/√H` while (5) gives `|X|>d/√H`. Also `X=2S d² R−2p ab` is integral. By (3), `Y=w₋₁²−w₀²=d(ρe/c−c/(ρe))/(2√D)`, so

    η=ρe/c,               ρ^{2m} ≤ η ≤ ρ^{2m+2}.                       (6)

The inequalities are exactly `w_{m−1},w_{m+1}≥w_m`.

## 2. At quotient d=1 the minimal solution is fundamental

Here `(U,V)=1`. Fix `E=N²/(UV)=S² H`; take H squarefree by replacing `h=h₀ f²` by `h₀`, `b` by `bf` and S by `Sf`, and similarly on the other arm. The values `D=4E−p²`, `L=4√E` and the field do not change. The following is an exact reduction, not a local solvability principle.

If a launch exists, `η²` is an **odd power** of the least norm-one unit `ε>1` in `ℤ[√(HD)]`. Indeed `η=X√H+Y√D` with integral X,Y, so `η²` is a positive norm-one unit; an even power would put η in that unit group, impossible since `η+η⁻¹=2X√H` is irrational. Writing `η²=ε^{2i+1}`, the product `η ε^{−i}=X₁√H+Y₁√D=√ε` has integral coefficients, both positive by its value and reciprocal. Conversely all positive odd powers of `√ε` give launches if one does. To see the orientation and integrality, multiplication by

    ε=1+2D Y₁² + 2X₁Y₁√(HD)

preserves X modulo D and both parities, including in reverse. The original Y is odd and X even. Thus `R=(2S H X+p)/D` stays integral and `3 mod 4` since `D≡3 mod 4`. From (5), `4E Y²=D R²−2pR−1`, giving `0<Y<R` and `E U V=N²` with `U,V=(R∓Y)/2`. These are coprime since `(N,R)=1`. As H is squarefree it splits into the squarefree parts of U,V; this recovers (1). In particular the minimum R is given by `√ε`. Without the incoming launch one must test that `√ε` has the indicated integral coefficients, parity and congruence, not merely that the Pell group is nontrivial.

## 3. First possible payment, including d>1

At each fixed `E,d` there is at most one pair U,V up to order with `UV|N`, and it must have globally least R among launches at these coefficients, even across different Pell orbits. The ordering argument does not require coprimality: it tests the **uncancelled** price `ab|S`, equivalently `N|E`. For the actual price reduce U,V first, changing E,d if necessary. For the comparison take `E=S²H` with H squarefree; even without coprimality one can absorb the squares of h,j individually as in §2 (the resulting arms need not be reduced, but (5) still holds). We first have the strict inequality

    p X/(2S) > d².

Indeed `dR=U+V≤2√(UV)+Y≤(pR+1)/(2√H)+Y<p R Y` by `Y≥1, R≥3, H≥2`. Thus `pY>d`, which gives the claim after squaring in (5) with `4S²H d²=D+p²`.

Compare two launches at increasing R. Their X,Y both strictly increase. In `η₂/η₁=u+v√(HD)` we have `v>0` and

    d²(u−1)=H X₁ X₂−D Y₁ Y₂−d² ∈ Dℤ_{>0},

since `2SH X_i≡−p mod D`, `D` is coprime to `2SH`, and `u>1`. Hence `X₂>u X₁≥(1+D/d²)X₁`; (5) now forces `a₂ b₂>S`. At fixed R, X,Y determine U,V.

For clarity, the least **coprime** candidate is effectively reducible **given E,d**. Put `ν=(2,d)`, `n=d/ν`, `x=X/ν,y=Y/ν`. For a coprime launch `(X,Y)=ν`: a common prime divides d, no odd one can divide Y by (1), and if `2|d` then X,Y are even, U,V are odd and `D ab=p x+S d²` by (5), forcing x odd. When `4|d` we also have `Y≡2 mod 4`. Thus `(y,n)=1`. Classify by `ζ=x/y mod n²`; it satisfies `Hζ²≡D mod n²`, since `(H,d)=1`. Two solutions in this class have quotient an integral norm-one unit by the formula

    η₂/η₁ = [H x₁ x₂−D y₁ y₂+(x₁ y₂−x₂ y₁)√(HD)]/n².

In particular there are at most `2·2^{ω(n)}` such classes by the elementary prime-power root count (`n=1` means one class). For an explicit reduction without any need to lift the classes, multiply η by powers of `ε²` until `1<η≤ε²`. This preserves X modulo D because the scalar part of `ε²` is 1 mod D, and preserves both parities of x,y. Positivity follows from `η>1`, and X is even as before. Recover `R=(2S H X+p)/D`, `U,V=(dR∓Y)/2`, `EUV=N²`; a common prime of U,V must divide d. No odd prime of d divides y by `H x²−D y²=n²` and primitivity of x,y, preserved by a unimodular matrix. When d is even, x stays odd and the same formula `D·N/(SH)=p x+S d²` holds after reconstruction (`N/(SH)` is integral since H is squarefree). Thus UV is odd in this case. This proves the reduction, and the finitely many X,Y in that range can be checked directly. The window allows up to two representatives per class (separated by ε), and its size depends on the regulator. No efficiency or bound on E,d in terms of p follows.

## 4. Supplied launches already at their absolute d=1 minima

Use the grading of PORCH §§1–3 (`48ff1204b`, `3996d8e4f`; compare the different p-weighted starts of [HSUPPLY](../z113/HSUPPLY.md) §8). Let `i≥3` be odd and

    q C=p^i+1,      q≡3 mod 4,        S=(p²+q)/4.

No primality of q is needed. Take H=C, `d=1`, `m=(i+1)/2`, `z_m=1`, `z_{m−1}=√C`; continue the recurrence backwards. In detail the initial equality is

    A ξ²+p² F τ²+p^g=4 S C ξ τ,   (A,F,ξ,τ,g)=(1,C,1,1,i).

Here A,F are the alternating factors with `AF=C`. For `g≥3` replace `(A,F,ξ,τ,g)` by `(F,A,τ,r,g−2)` with

    r=(4 S F τ−ξ)/p²=(F τ²+p^{g−2})/(A ξ).

These are equal, positive and integral since `p∤A ξ`; also `p∤r`. Substitution preserves the equality. At `g=1` put `ω=(4 S F τ−ξ)/p=(p F τ²+1)/(A ξ)`, again integral. Then `1+p(Aω²+Fτ²)=4 S C ω τ`, so (1) holds with `U=F τ², V=A ω²`. They are coprime by `U+V=R`, `(N,R)=1`. These steps give precisely `z₀=√U,z₋₁=√V/p` of §1, and `z_{m+1}=q√C`. As `q√C>p`, `w_m` is strictly below both neighbors; (3) makes it the unique minimum, proving also `U<V`.

In fact this is **the least launch over all d=1 labels at E=S²C**, even with a changed reserve. Otherwise §2 yields `η=η₁^{b′}`, with odd exponent `b′≥3`, for the fundamental launch at this E (`X√H` is invariant under absorbing squares). By (6), `m₁≤(m+1)/3=(i+3)/6`. Yet (4) gives

    p^{2m₁}≥L−2p≥2p(√(p^i+1)−1)>p^{i/2+1},

by `L=(p²+q)√C`. This is impossible.

Even changing d while keeping L cannot pay. In any coprime payment write `G=N/(UV)`; `k=(4G U²+1)/R=4G U d−p` is integral and `0<k<p` by `U<V`. Hence

    L²/4=4G² d² UV=Gd²(pR+1)
         =p(p+k)²/(4k)+Gd²(p+k)/k ≤ 3p³/2

using `Gd²≤(p+k)²/16`, `p+k<2p`, `k≥1`. Cancelling common factors of U,V leaves `Ed²` unchanged. Here `L²/4≥p²(p^i+1)`. Independently, at **any** paid label `R≤4G U²+1≤p²+1` (the label ceiling from the identities of [VEER](../z134/VEER.md) §1 and [LADDER](../z135/LADDER.md) §§1,6).

**Field variation at a fixed reserve (PORCH §3, `3996d8e4f`; alternate Siegel curve).** Here we set `T=1` in the flexible seed identity, not `T>1` as used there to exclude all p-local starts; we make no such exclusion. Fix *any* prime `l≡3 mod 4` with `(l/p)=−1` (Dirichlet and reciprocity). Set `C=2l`, take odd multiples i of `(l−1)/2`, and let `q=(p^i+1)/C`; the conditions above hold by Euler's criterion and `p^i+1≡2 mod 8`. The `(i−1)/2` swaps give `h=C,j=1` for `i≡1 mod 4`, `h=1,j=C` for `i≡3 mod 4`. Both residues occur infinitely often since `(l−1)/2` is odd. Each real field occurs only finitely often. Indeed

    4 H D=(p^i+C p²+1)²−4 C p².

A fixed squarefree radicand r would give integral points on `r y²=(p z²+C p²+1)²−4 C p²`, `z=p^{(i−1)/2}`. This quartic has four distinct roots (the two values of `p z²` are distinct and nonzero), hence genus one, so Siegel applies. The unbounded-minimum conclusion now follows just by pigeonhole: for fixed p and bounded R there are finitely many (1), by `S H ab=N`. Thus even allowing *any* such representation in a supplied field, including changes in all coefficients, the least R tends to infinity along this family. This rules out a bound depending only on p for reductions required to stay in the field of an arbitrary input, not a bound after unrestricted changes of field.

## 5. A sharp bound as the smaller arm grows

Let `s=min(a,b)` in (1). For **all** launches,

    log(R/s²) ≤ 4√(log p · log s)+O(log p).                             (7)

The error constant is absolute (`p≥17`). The leading coefficient 4 cannot be lowered even with p fixed; no optimality claim about the error. In particular at fixed p the upper bound is `s^{2+o(1)}` for R. This controls each original root, not just a representative reduced in its orbit. Do **not** absorb squares into S or cancel common factors of U,V for this argument.

Since `√U≤s√H` and `√(V/U)<L/p`,

    R/s² ≤ 2 L B H / p².                                               (8)

It suffices to treat `L>4p` since `H≤B²≤L²`. Use (4). As `max(y,z)≥Lx/(2p)`,

    v ≤ 2p x/L + 2p^{2m}/(B x) ≤ v/2 + 2p^{2m}/(B x).

Hence `B x v≤4 p^{2m}`. When `m=0` this is impossible since `x,v≥1` and `B≥4√2`. Otherwise x is at least the square root of one of h,j and v at least the square root of the other divided by p. Also `d≤2p²v²/3` by the bracket gap in (4). Thus

    S H ≤ p^{2m+1},              L B x² ≪ p^{4m+2}.                     (9)

Use base-p logs `λ=log_p L`, `β=log_p(BH)`, `δ=log_p s`. Then

    β≤3λ,       β≤3m+O(1),        λ≤4m+O(1),
    (λ+β)² ≤ 16m λ+O(λ).                                              (10)

The second bound uses `BH=4 S H^{3/2}≤4(S H)^{3/2}`. For the last, if `β≤λ` use `4λ²`; otherwise `1≤β/λ≤3` gives `(λ+β)²≤16λβ/3`. On the other hand (3),(6) give `z₀≥e≥x ρ^{m−1}/(2p^m)` because `cρ^m≤ρ eρ^{−m}`. Thus `s≥z₀/√H`, `ρ≥L/(2p)` and `H≤L²` yield

    δ ≥ m(λ−3)−2λ.

If `λ≤√δ` or `λ≤6` the conclusion follows from (8). Otherwise `m(λ−3)≤δ+2λ<λ²+2λ` and `λ>6` give `m≤2λ+4`, hence `m λ≤δ+O(λ)`. Now (10) gives `λ+β≤4√δ+O(1)` by completing the square, proving (7).

**Sharpness.** Instead of fixing C in §4 fix `q≡3 mod 4` prime negative at p, let i tend to infinity through multiples of `(q−1)/2` with `i≡1 mod 4`, and set `C=(p^i+1)/q`. Then m is odd, `j=1,h=C` (since `z_m=1`), and `s=b` by `U<V`. We have `λ=i/2+O_p(1)`, `ρ≍_p L`, and (3),(6) give `e²=pη/(4Dρ)`, `z₀∼e`, `V/U∼ρ²`. Consequently

    δ=m λ+O_p(i)=i²/4+O_p(i),       log_p(R/s²)=4λ+O_p(1)=2i+O_p(1).

This attains the leading correction in (7) on **minimal** d=1 launches, not only after translation to a large solution.

## 6. The small-arm range

For (1) one also has, with an absolute constant,

    R ≪ min(p⁶ s⁴, p⁷ s³).                                              (11)

The proof for all `s≥1` below is self-contained and independent of the Pell reduction. Credit to the director for the elementary two-arm argument. At `s=1` the cubic identity in (13) is [BILATERAL](BILATERAL.md) §1 (separate pin `0a84d013d`, with its independent integral test and classification); no variable-s result is assumed from that note.

Order by root size, not U,V, using `r=max(a,b)`, `s=min(a,b)`. Write `J=S`, `t=d`, and take P,Q equal to h,j in the order giving

    N=J P Q r s,          R t=Q r²+P s².

Put

    w=4J P s t−p r=(p P s²+t)/(Q r),      Z=4J Q t w−p²s,
    Z P s=Q w²+pt,                       Z r=p s w+4Jt².                (12)

The w identity follows on multiplying `4N=pR+1` by t. Next `4J P s t=w+pr` gives `Z P s=Q w(w+pr)−p²P s²=Qw²+pt`; and `Zr=4Jt(p P s²+t)−p²sr=p s w+4Jt²`. Thus w,Z are positive integers. Set `T′=J Q t w`, `K=J Q² w³`; both K and `T′³/K=J² Q t³` are positive integers. Expanding `Z²Rt=Q(p s w+4Jt²)²+Zs(Qw²+pt)` and using `Z+p²s=4T′` gives

    Z² R=4K s+16 T′³/K+2p³ s²+3 Z s p,
    s | Z²+16 J² Q p t³.                                                (13)

For the divisibility reduce `Z²` modulo s and use `s|Q w²+pt`.

First remove two edges. Rearranging `4Nt=p(Qr²+Ps²)+t` and substituting `t=Q r w−p P s²` in `w+pr=4J P s t`, respectively, give

    P s(4J Q r t−p s)=p Q r²+t,
    r(4J P Q s w−p)=4J p P² s³+w.

Both brackets are positive integers. If `4J Q r t≤2p s`, then `Q r²≤p²s²`, `t≤p s`; the first identity gives `P s²≤s(p Q r²+t)≪p³s³`, enough for both bounds. If `4J P Q s w≤2p`, then `P≤p/(2J Q s w)` and the second identity gives `r≤p³s/(J Q² w²)+w≪p³s/(J Q² w²)`, since `J Q² w³≤(J Q w)³≤p³/8`. Thus `R≤Q r²+P s²≪p⁶s²`.

Otherwise the two brackets exceed `2J Q r t` and `2J P Q s w`, respectively. Moving the lone t or w to the left and using `2J P Q r s−1≥J P Q r s` gives `J P s t<p r` and `Q r w<4 p P s²`. Multiplication yields `T′<4p² s`. Since `K,T′³/K≤T′³` and `Z≥1`, dividing (13) by `Z²` gives the first bound of (11). For the second only `K s/Z²` needs attention; the divisibility gives

    K s/Z² ≤ K + 16p T′³/Z² ≪ p⁷s³.

**Sharp powers through `δ=1`.** For every fixed `0≤δ≤1` there are arbitrarily large primes `p≡1 mod 840` with launches having `s=p^{δ+o(1)}` and `R∼p⁶s⁴/16`. We impose this progression to stay in a Mordell hard class. Thus the absolute constant in (11) must be at least `1/16`, and the `p⁷s³` bound also has the right order for `s≍p`. No claim of optimal interpolation between that scale and (7).

Take `s≡3 mod 4` dividing `16p+1` and put

    J=Q=t=Z=1,     w=(p²s+1)/4,      P=(w²+p)/s,       r=p s w+4.

Indeed `16(w²+p)≡1+16p mod s`. We have `p r=4 P s−w`, `r w=p P s²+1`, so `R=r²+P s²`, `N=P r s` satisfy `pR+1=4N`; `(r,s)=1` since s is odd. This is a reduced root `r/s` at reserve P. The asymptotic follows from `r∼p³s²/4`, `P s²≪p⁴s³`.

For `δ=0` take `s=11`; for `δ=1` take `(16p+1)/s=11`, in each case prescribing `p≡−1/16 mod 11` in addition to the hard class by Dirichlet. For `0<δ<1`, `δ≠1/2`, let `α=min(δ,1−δ)`. On `(X,2X]` impose `p≡−1/16 mod l` for some prime `l≡3 mod 4` in `[X^α,2X^α]` and `p≡1 mod 840`. For these reduced classes modulo `840l` the total von Mangoldt main term is `Σ_l X/φ(840l) ≍ X/(α log X)`, since the fixed-progression prime number theorem gives `Σ_l 1/l ≍ 1/(α log X)` on the indicated dyadic interval. Bombieri–Vinogradov gives total error `O_α(X/log² X)` since `α<1/2`; prime powers with exponent ≥2 cost `O(X^{1/2+α} log² X)` even summing trivially. Choose `s=l` below `1/2` and `s=(16p+1)/l` above it. At `δ=1/2` take a diagonal sequence from below. This last prime variation is solely for sharpness, not a way of supplying an ES solution at a prescribed input.

**Remaining gap.** The one-root search cannot be reduced to bounded height depending only on p by staying in the field of an arbitrary supplied launch, even though paid labels have absolute height bounds. At a fixed p one would still have to select different coefficients or make a different split so that the least candidate actually pays. None of the arguments controls that selection.

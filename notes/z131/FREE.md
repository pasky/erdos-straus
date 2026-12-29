# FREE — how much of either cofactor can a new payment reuse?

## §0

Result: Outside the exceptional set in §1, no lift of either type with debt `h≤c` pays c if `(k,P)>p^(.85+ε)` (in particular if this holds with `q|P` in place of P) or `(k,k₂)>p^(.90+ε)`. Even without a credit requirement, debt one is excluded if `(k,P)` or `(k,K)` exceeds `p^(.85+ε)`. Short next complementary labels have only small overlap with P. For the matrices of §6, no lift paying c with `h<c` has `B′=δ Mᵗ B M` for positive rational δ and nonsingular integral M of maximum entry magnitude `≤p^(1/60−ε)`. The determinant square class alone excludes Type I at any height and Type II unless `G=g z²`.

Label: §§1–6 absolute deletions PROVED (elementary, including the divisor bound). The application to almost all **distinct odd endpoints of the second transfer**, not counting paths, is PROVED relative to [COSINE](COSINE.md) §1 `51ae2e9cb` (same supply at the reviewed `590036b7c`; see its §0) and its inputs, including Dirichlet GRH and Hughes as adapted in CORREL, unrefereed. No numerical onset. The algebra is a common-divisor version of [CHARGE](../z129/CHARGE.md) §3, [ONE](ONE.md) §1 `c32a71246` and [BACK](BACK.md) §1 `6cf3a9682`. The director independently suggested the `k₂` common-divisor test.

Scope: The exclusions use only the size and divisibility data (1), not a path or minimality of the incoming lifts. They concern the specified intersections and matrix readings; they neither rule out fresh labels nor force any third drop. No descent of a minimum over levels or ES conclusion.

Review: Independent cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_FREE_OPUS.md) `c6e350261` and [B](../../data/z131/xreview/REVIEW_FREE_OPUSB.md) `f39c9e2be` checked §§1–5 at `99b41bc0e`, including the lock, absolute counts and COSINE interface. A replayed 324 levels (125 lifts) and controls; B checked 31,039 lifts, small instances of (4)–(5) and §5, and re-derived the ES-at-x criterion. [C](../../data/z131/xreview/REVIEW_FREE_OPUSC.md) `7d458513f` checked §6 at `50dee0bee` line by line and §§1–5 in less depth, replaying 35,831 I and 36,244 II lift identities and 20,000 random `d₀=0` identities. The exponent `1/60` is the threshold of that count, not claimed sharp. No independent re-proof here of COSINE or its analytic inputs, asymptotic-scale replay or priority check. Post-review edits not separately audited. Pins are authoritative where links do not resolve in the isolated lane.

Triage: BARRIER-SCOPED (cofactor recycling).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The COSINE launch requires a split prime 3 mod 4 for −p, impossible at an odd unit square.|
|F2 numerator eight|4 enters both the direct lift and the tied label `4cj−1`; no numerator-eight transfer or conclusion at 131,241.|
|F3 composites|Primality in COSINE and the coprimality steps. No assertion at 4545.|
|F4 restricted|Not a positive result on any restricted line; no prediction of ★, López or II₁ at 409,2521,3361.|

All counting fixes p, including near squares. The counts remove exceptional **unpaid** integers, not all divisor classes which could witness an ES solution.

## 1. Statement

Let p be a sufficiently large prime in the six Mordell classes. At a direct level `0<k<p`, `k≡3 mod 4`, write `x=(p+k)/4`. Use positive integers

    x=G d v,    u=d h,    (v,h)=1,    k|T+4G u²,    T=1 (I) or p (II).

Thus `d=(u,x/G)`, credit `C=Gd`, debt h. To pay c means `c|C`. Use **all** lifts, not only minimizers. Debt one suffices for ES.

Put `L=log p, X=p^.05, Y=X L^(−.0002)`. Take any odd integer `Y<c<2Y` and positive integers `X<b<2X`, `s≤L`, `F=bs`. Require `n|P` with the following notation and restrictions:

    n=4F−1,    g squarefree,    g|b,    1≤g≤exp((log L)L^.599),
    U=(F/g)c,   R=g U²,      gU=Fc,
    P=c²+4pg=n q,           K=p+4R=n k₂.                             (1)

Here `n|K` follows from `4gK≡P mod n` and `(4g,n)=1`. Fix `0<ε<.01`, `0≤θ≤.025`.

**Theorem (elementary).** Outside a set of odd c depending only on `p,ε,θ` of size at most

    O(X exp(−2L^.60)) + X p^(−ε/4+o(1)),

the following hold simultaneously for **every** tuple in (1) at each remaining c and all proposed levels and lifts. This deletion includes item 2 also at `θ=0`, item 4 at `ε/2` for use in item 3, and the extra exclusion of §6.

1. If `(k,P)>p^(.85+ε)`, there is no lift paying c with `h≤c`. In fact there is no Type I lift with `h≤c` and no lift of debt one, regardless of credit.
2. If `(k,K)>p^(.85+2θ+ε)`, there is no lift with `h≤p^θ`, regardless of type or credit. In particular take `θ=0` for debt one.
3. If `(k,k₂)>p^(.90+ε)`, there is no lift paying c with `h≤c`, regardless of type.
4. For `t=4cj−1`, `j≥1`, one has `(t,n)≤j p^ε`. Even `(t,P)≤j p^ε` if `j≤X p^(−ε)`. In particular a next Type II complementary label with polylogarithmic multiplier cannot just be a divisor of P. Indeed any II lift paying c has complementary label `(p+4G u²)/k≡−1 mod 4c` by `k≡−p mod 4C`.

In 1–3 it is **k**, not its complementary label, that shares the indicated divisor. In particular 1 covers `q` and all its direct multiples, since `q=p^(.95+o(1))`. A debt-one exclusion in 1 or 2 is an exclusion of an ES completion at **that x** by the two-divisor criterion as in CHARGE §3. These bounds do not assert that every useful move must re-use either cofactor.

**Application (relative to COSINE §1).** With `D₀=2`, odd residue, at least `X exp(−L^.60)` distinct such c occur as endpoints of the second transfer in three Type II lifts attaining the unrestricted minima at their respective levels with (exhibited credit, minimum debt)

    (1,H) → (H,b) → (F,c),    H>4b.

The second transfer gives (1), with the g bound from COSINE §4. The absolute deletion above is `o(X exp(−L^.60))`; only this comparison uses the supply.

## 2. A lock modulo only part of the level

Take `A,B` positive and `m=(k,Bp+A)`. We use the following three regimes:

|`(A,B)`|debt bound|lower bound on m (strict)|
|---|---|---|
|`(c²,4g)`|`h≤c`|`p^(.85+ε)`|
|`(4R,1)`|`h≤p^θ`|`p^(.85+2θ+ε)`|
|`(4R,1)`|`h≤c`|`p^(.90+ε)`|

In each regime **any such lift forces `k|Bp+A`**, not merely the original common divisor. More precisely it forces one of

    I:    B v=A d h²,
    II:   4B G d² h²=A      or      4B G v²=A h².                   (2)

Indeed p is prime and `k<p`, so `(k,p)=(k,x)=1`. A common prime of `h|u` and k would divide `T∈{1,p}`, impossible. Multiplying the original congruence by v gives

    I:   k|v+p d h²,           II:   k|v+d h².                      (3)

Thus in I, `m|Bv−A d h²`. Unless the I equality holds, either `v≥m/(2B)` or `d≥m/(2A h²)`; the same dichotomy holds in II since `v+d h²≥k≥m` by (3).

In the large-v case `G d²≤(x/v)²≤4p²B²/m²`. The original congruence excludes I by size and in II gives `m|4B G d² h²−A`, forcing equality. In the large-d case `G v²≤(x/d)²≤4p² A² h⁴/m²`. Multiplying (3) by `4Gv` gives respectively `k|4Gv²+p²h²` or `k|4Gv²+p h²`; hence

    I:    m|4B² Gv²+A² h²,       II:    m|4B Gv²−A h².

The first is impossible by size, the second gives equality. To verify all size steps, `B=p^o(1)`, and `p² A² h⁴` has upper exponents `.40+2`, `.40+4θ+2`, `.40+.20+2` respectively, up to `o(1)`, strictly below the respective lower exponents of `m³`. In particular the large-v bound `16x²B³h²=o(m³)` follows since `x<p`, `B³=p^o(1)` and `h²≤A²h⁴`. Also `1+A² h²=o(m)`. All the indicated dividends being compared to m therefore have absolute value `<m`.

Finally use the equalities back in the **full** congruences modulo k: in I multiply (3) by B, in II multiply the original congruence or `4Gv²+p h²≡0` by B. The multipliers of `Bp+A` left over are `d h²`, 1 or `h²`, all units. This proves the claim. ∎

## 3. What the dual factorization would cost

Apply §2 in the first regime. Here `4B=16g`; odd c excludes the first II equality and also excludes the second at `h=1`. Let s₀ be the largest positive integer with `s₀²|c`. We can discard `s₀>exp(2L^.60)` at cost `O(X exp(−2L^.60))` by summing `2X/r²` over possible `r=s₀`. Write

    e=(c²,16g s₀),     d₀=c²/e.

We claim `d₀|x` in I at any credit, and in II whenever `c|C`. In I this follows from `4g v=c² d h²`. In II one has `16g G v²=c² h²`, `x=Gdv` and `cv|x`. For a prime with valuations `a` in c, `z` in v and `b₀` in `16g`, its valuation in x is at least

    max(a+z, 2a−z−b₀) ≥ 2a−⌊a/2⌋−b₀,

as required. There is no squarefreeness or coprimality assumption on c beyond oddness.

Now `k|P`. Write `N=P/k`. Then

    4N x=p(N+4g)+c²,     N+4g=d₀ j,       4N(x/d₀)=p j+e.           (4)

Indeed `p∤d₀` gives the middle divisibility. Since `N≤p^(.15−ε+o(1))`, `e≤16g s₀=p^o(1)`, we have `1≤j≤p^(.05−ε+o(1))`. For each such j and each g,e in the indicated ranges, N is a divisor of `pj+e`, with `p^o(1)` choices by the divisor bound. Then `c²=e(N+4g)/j` determines c. This deletes `≤X p^(−ε+o(1))` in addition to the s₀ discard, proving 1. ∎

## 4. Small debt at a direct cofactor

Use the second regime of §2. Here `k|K`; write `N=K/k`. We always have `Fc=gU|h x`. Indeed in I, `v=4R d h²` is a multiple of `gU`. In the first II case `G=g a²`, `a d h=U`, so `h C=g a U`; in the second `G=g a²`, `a v=U h`, so `G v=g a U h`. These use squarefreeness of g.

Write `hx=Fcα` and `R=Fcβ`. Then `4N x=p(N+1)+4R` gives `4Fc(Nα−hβ)=hp(N+1)`, so `4Fc|h(N+1)` since `(p,4Fc)=1`. Define

    j=h(N+1)/(4Fc),      N|h²+4g p j².                             (5)

For the divisibility square the defining equation, using `16F²c²=16gR≡−4gp mod N`. Since `N≤p^(.15−2θ−ε+o(1))`, `j≤p^(.05−θ−ε+o(1))`. For each `h≤p^θ` and each j,g, (5) leaves `p^o(1)` divisors N and then `c|h(N+1)` leaves `p^o(1)` choices. This deletes `≤X p^(−ε+o(1))` debts and proves 2. ∎

## 5. Isolating a fresh label

For each integer `1≤j≤X p^(−ε/2)` suppose some `w|P` satisfies `w|4cj−1` and `w>j p^ε`. Then

    w|1+64pg j².

For each g,j this gives `p^o(1)` choices of w. Each w fixes c in one residue class modulo w since `(w,4j)=1`. The cost is at most

    p^o(1) ∑_{j≤X p^(−ε/2)} (1+2X/(j p^ε)) ≤ X p^(−ε/2+o(1)).

This also covers **all** j when `w|n`, since then `w≤n≤8XL` and `w>j p^ε` puts j in the indicated range. This proves 4. The same proof works with ε replaced by `ε/2`.

Finally if 3 fails, use the third regime of §2 since `k₂|K`. Hence `k|K` and `t=K/k≡−1 mod 4c`: indeed `c|x`, `c|R`, and `k≡−p mod 4c`. This assertion is about the **integer quotient**, even for Type I. Put `m₀=(k,k₂)`, `a=k₂/m₀`, `b′=k/m₀`. Then `b′|n`, and

    t=a w=4cj−1,      w=n/b′,      a≤p^(.05−ε+o(1)).

Thus `j=(a w+1)/(4c)≤w p^(−ε+o(1))`, contradicting 4 with `ε/2`. This proves 3. All deletions are negligible compared to COSINE's distinct lower bound. ∎

## 6. Changing both axes of the dual form

This version imposes **no** common divisor. For a proposed next II lift put

    t=(p+4G u²)/k=4Cλ−1,      r=(h²+4pGλ²)/t,      B′=[[t,h],[h,r]].

Indeed `k≡−p mod 4C` and `tk≡p mod 4C`, hence `t≡−1 mod 4C` since `(p,4C)=1`. Thus λ is a positive integer. So is r: multiply the numerator of t by `4Gλ²` and use `4Cλ≡1 mod t`. Also

    4Gλ² k=r+(t+2)h²,    4Gλ²p=t r−h²,    hence h²<r                (6)

by `k<p`. For I take instead `t=(1+4Gu²)/k`, `pt+1=4Cλ`, `r=(h²+4Gλ²)/t` (same congruence and multiplication), with the same matrix convention. At the incoming II lift the corresponding matrix is `B=[[n,c],[c,q]]`.

**Claim.** After a further `≤X p^(−3ε/2+o(1))` deletions of c (included in §1), no lift of either type paying c with `h<c` has

    B′=δ Mᵗ B M,     δ∈ℚ positive,    M=[[a,u₀],[b₀,d₀]]

with M nonsingular integral of maximum entry magnitude `≤J=p^(1/60−ε)`. Thus rational matrices are tested after clearing denominators, with arbitrary positive rational re-scaling. This is a restriction on these particular matrix readings of the lifts.

**Proof.** Determinants give `det B=4pg`. In I, `det B′=4Gλ²` has even valuation at p since `G|x<p`, impossible. This is purely a determinant square-class obstruction under this matrix convention, not a test of other Type I readings (see Limit). In II the equality `4pGλ²=4pg δ²(det M)²` forces `G=g z²` with z a positive integer by squarefreeness, and `y=δ|det M|=zλ`. In particular `δ≥1/(2J²)` and `y|t+1`. If `b₀ d₀≠0` the absolute off-diagonal entry before scaling is at least `q−(n+2c)J²`; since `q≥4p/n≥p^(.95−o(1))`, after scaling `δ(q−(n+2c)J²)≥p^(.95−1/30−o(1))>c`.

If `b₀=0`, then `t |d₀|=y |a| n`. Since `(t,y)=1`, `t` divides `|a| n`, so `(t,n)≥t/J`. Writing `t=4cj−1` contradicts §1 part 4, since `c/J≫p^ε` by our ε range.

If `d₀=0`, write `a/b₀=A/B₀` reduced with `B₀>0` and let

    w=(B₀,n),     m=n/w,    e=B₀/w,    D=mA+ce.

Then `1≤e≤J`, `(m,e)=(A,e)=1`, and

    h=y|D|/e,      r=y n |u₀|/|b₀| ≤ y m J/e.

Hence `e|y`; (6) gives `0<|D|<√(mJ)≤√(8XLJ)`. Also `m|D²+4pg e²` since `m|n|P`. For fixed e,D,g this leaves `p^o(1)` choices of m. Then `A≡D/m mod e`, so `|A|≤J` leaves `O(J/e)` choices, each determining c. Counting both signs of D, all allowed g and summing over e gives

    ≤ p^o(1) √(XJ) J = X p^(−3ε/2+o(1))

possible c. This proves the claim. ∎

**Limit.** These arguments do not give a new sign at `4cj−1`. Rather, at short multipliers its prime factors cannot simply be inherited wholesale from `c²+4pg` on the retained supply. Sharing only a small factor, using a different rational residue in Type I or larger form transformations in II, and exceptionally chosen c remain open. No minimum over levels was compared.

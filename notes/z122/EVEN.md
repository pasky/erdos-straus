# EVEN — a p-adaptive exit and rigidity of the two-diagonal search

## §0

Result: One can repair the parity at **every** step of the signed PIVOT construction; the fork has `e*=t` iff the next least defect is `R+4t` in §1, and then pays Type I exactly (example below). Only the last edge can align: at `i+1<J` the next defect is deterministically below R. At almost all primes **no solution of either type**, even with the inverse label entirely free, uses any of the ordinary denominators in §4 on **any** of those chains.

Label: PROVED rel. [PIVOT](../z121/PIVOT.md) §7 and its inputs including Lean-checked Dirichlet GRH (unrefereed) for signed supply, [REM](../z121/REM.md) §4 for activation; GRH is needed here only for §2's signs (Siegel–Walfisz suffices for (4)). §§3–4 unconditional rel. the scales in PIVOT, the internal unrefereed divisor mean imported by [es-typei-heegner-note](../../paper/es-typei-heegner-note.tex) §2 Prop. M:2.3 from MN3 (R114 repair; ET Thm 7.1, Cor. 7.4 and Pólya–Vinogradov), Mertens, Erdős–Turán, quadratic Gauss sums and Brun–Titchmarsh. No external priority claim.

Scope: §§3–4 are purely asymptotic, with even the nonempty range of (5) at astronomical sizes. §3 applies much more widely than PIVOT: a balanced near-product with sufficiently small relative error can pay at its ordinary shift only by exact alignment, outside a sparse set of inputs. §4 excludes even that alignment on the specified constructions. Not an exclusion of other scales, other shifts, or of the static or inverse pivots in [ESCAPE](../z121/ESCAPE.md) §2. No proof or disproof of ordinary ES.

Review: Cross-model [Opus](../../data/z122/xreview/REVIEW_EVEN_OPUS.md), ACCEPT-WITH-FIXES on `48181c76a` (§§1–5); F1–5 applied. Checked §1 including independent example replay, §2 congruences, §3 inequalities and (8) second line, §4 exponents and last-edge count. PIVOT supply, REM activation, GRH prime input, M:2.3 and standard sum bounds taken as cited; no priority check.

Triage: BARRIER-SCOPED (defect resets; §3 potentially useful independently)

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The signed supply uses negative characters; at a paid fork the full gcd `g` has `(g/p)=−1`. No exclusion of mixed scaling. |
| F2 8/131, 8/241 | No even gcd is requested or forced. In the exact example the gcd is odd. Neither the large-prime supply nor the exclusion implies numerator-eight positivity. |
| F3 composites | The proof of §3 separates the p slot by primality; not used at 4545. |
| F4 restricted zeros | The fork pays I, not ★ or a specified gcd. §3 allows both types and all labels; its exceptional set could include every restricted test prime, e.g. 3361. |

## 1. Do not retain the old second exponent

At `p≡1 (8)` prime write `q=4st−1, Q=4vu−1, w=qu−pt, r=4vw−q`. For the aligned pair of ESCAPE §8, `K=4vA*−1` with third run `A*`, the requirement `(QK−1)/4 | ((pK+1)/4)²` forces

    v | ((p−1)/4)²

**regardless of the excess**, by reduction modulo v. Instead take any transition of PIVOT (7), with `δv|q`, `δQ≡−1 mod 16t`, and put

    m=δQ,    D=q/(vδ),    R=r/v=mD−4tp>0.

The PIVOT successor has `q'=m, t'=4t, u'=D, w'=R` and least `v'=⌈m/(4R)⌉`, `r'=4v'R−m`. Impose the p-dependent condition

    D≡−p mod 16t.                                                   (1)

**Fork** from the original site, not a second drop from the successor:

    q*=m,    t*=t,    v*=1,    u*=(D+1)/4,    Q*=D,
    w*=(m+R)/4,    r*=R.                                            (2)

Indeed `mu*−pt=w*`. This changes the diagonal tested by ESCAPE §8 from Q to D. There is a strict drop if `v>1`, and a signed active site if `(m/p)=−1, p>16R²` by REM §4; `p>16(w*)²` is **not** required.

Assume `m,D<p`, `R>4t`. The following are equivalent:

* some positive `A*` has `e*=R A*−w*=t`;
* `R|m+4t`;
* `r'=R+4t`.

In fact `R≡1 mod 4`, so `K=(m+4t)/R` when integral is `3 mod 4`, and `A*=(K+1)/4=v'`. Conversely `0<r'<4R`, so `r'=jR+4t` allows only `j=1` by reduction modulo four. In particular any continuation with `r'<R` forbids the alignment, even **before** the size conditions of §3.

**Exact payment, not just an excess test.** At alignment `D K−1=4t(p+D)/R`. Set

    X=(p+D)/4,    g=X/(4tR),    Y=(pK+1)/4=mX/R.

Here `mD≡R mod 4t` and (1) give `(R,4t)=1` since `16t|m+1≤p`. Thus `R|p+D` by `R|4t(p+D)`, and (1) makes g integral. The denominators are

    X=4tgR,     pY=p·4tgm,     mX/(4t)=mgR.                        (3)

Substitution gives `4/p`; only the middle denominator is a p-multiple. The gcd is g by `(m,4t)=(m,R)=(R,4t)=1`. When t is dyadic we have `(g/p)=(m/p)` since `4Y≡1 mod p` and `Y=4tgm`. Condition (1) adapts even to `ν₂(p−1)` large: `u*≡−(p−1)/4 mod 4t`, and `w*+t=mu*−(p−1)t`. Thus `A*=(w*+t)/R` has valuation `ν₂(p−1)−2` if this is below `ν₂(4t)`, and is a multiple of the entire dyadic part of `4t` otherwise.

**Example (CERTIFIED, trial division and substitution; independent Opus replay App. A).** Take `p=79083481≡1 mod 840` (trial division through 8892), `δ=5`. The original, successor and fork rows `(q,u,t,v,w,r)` are

    40175   3937   2     5    2013   85
    393695  1607   8  5790      17   25
    393695   402   2     1   98428   17

Both distinct first diagonals have `q^((p−1)/2)≡−1 mod p`. Here `r'=25=17+8`, `K=23159, g=145377`, so (3) pays. This checks the mechanism, not the asymptotic scales. The tuple is `(8,17,145377,1607)` in the dictionary below. Opus App. C also finds two more completions at `D=1607` (II and nonaligned I); these do not test (5).

## 2. Pointwise signed supply of the repaired forks

Take the signed construction of PIVOT §7, including its indices `0≤i≤J`, `H=log p`, `E_i=100·20^i`, `t_i=4^(i+1)`, `L=4t_J`. In the **pre-scaling** recurrence choose each prime `v_i` for `i<J` in the same interval `[H^E_i,2H^E_i]` but in the unit class

    v_i≡q_i/(4q_i u_i−p) mod 16t_i.                                 (4)

This is known when the recursion modulo L reaches i, since `16t_i|L`. Siegel–Walfisz suffices for (4) since `16t_i≤log(H^E_i)` for large p. Now choose `δ_i=b_i^a` exactly as there. Since `δ_i⁻¹≡1−4u_i v_i mod 16t_i`,

    D_i=q_i/(v_i δ_i)≡q_i/v_i−4q_i u_i≡−p mod 16t_i.

All odd CRT constraints are unchanged in form: the primes used for the `v_i` are fresh, the affine slopes units at them, and the total progression cost `p^o(1)` unchanged. The simultaneous rounding (8) of PIVOT therefore applies as proved there. The final sign scaling `(q_i,u_i,v_i)→(λ_i q_i,u_i/λ_i,λ_i v_i)` replaces `δ_i` by `λ_{i+1}δ_i`, `D_i` by `D_i/λ_{i+1}`; (1) persists since `λ_{i+1}≡1 mod L`. Thus for every sufficiently large hard prime all `Θ(log log p)` transitions admit (2) with the signed successor diagonal and `p>16R_i², R_i>4t_i` (`R_i=w_{i+1}`), retaining the original chain in parallel. This is **not** that many alignment chances. For `i+1<J` the separation `0<r_{i+1}<R_i` in §4 is deterministic, so by §1 only `i=J−1` remains live. Even there the relative exceptional proportion in §4 is `O((log log N)²/(log N)^(1/4))`.

## 3. Rigidity at a balanced near-product

**Theorem (asymptotic).** Outside `O(N/log⁷ N)` primes `p≡1 mod 4` in `(N,2N]`, the following holds simultaneously for **all** positive integers d, B, t, R satisfying

    N^.45≤d≤N^.55,   d≡3 mod 4,   t≤N^.001,   R odd,
    d B=4tp+R,       0<R≤min(d,N/d)/(t^11 (log N)^310).            (5)

Any ES completion at `X=(p+d)/4` is Type I and necessarily

    K=(B+4t)/R integral,     Y=(pK+1)/4=BX/R,
    denominators X, pY, BX/(4t).                                    (6)

Even `R≥1` in (5) requires `√N≥(log N)^310` (`log N` over 5000 on the large branch); this is not finite certification. In particular (6) requires `4|X`. No coprimality of d and t is assumed. The estimate counts bad p; it does not recover a prescribed p. The point is to test **every** completion at a supplied shift, not just particular runs or a bounded set of lifts.

Write `ℒ=log N` locally. Use dyadic scales `Δ≤d<2Δ, T≤t<2T` and put

    M=min(Δ,N/Δ),    H₃=T^11 ℒ^300,    U=M/H₃,   so R≤U.

All dyadic ranges may start at one. Implicit constants in comparisons of scales absorb fixed factors. We count over integers after the prime decomposition. In each box, with t fixed, it suffices to save `T ℒ^12` on N: there are at most four other dyadic indices besides T.

### 3.1. Type II

Here the other denominators are both p-multiples. Splitting `d/X` into two unit fractions gives `X=gab`, `a≤b`, `d|a+b`: remove the gcd of the two denominators and use `(d,X)=1`. Then

    R≡16t g a² mod d,    (g,d)=1.

With sizes `g∼G, a∼A, b∼C`, we have `GAC≍N`, `C≫Δ`. For `A≤N^.31`, fix g,a. The integer `j=(16tga²−R)/d` is positive by parity and `R<d`. Each `j≪TGA²/Δ` leaves an interval of length `U/j` for d, then `O(C/Δ)` possibilities for b. The count divided by N is

    ≪ Uℒ/Δ + TGA²/Δ² ≪ ℒ/H₃ + N^(1+.001+.31−3·.45).

For `A>N^.31` fix g,d. The fraction of a with fractional part of `16tga²/d` in `[0,U/Δ]` is

    ≪ U/Δ + N^(−.01) + ℒ² √(Δ T N^.01)/A

by Erdős–Turán through `N^.01` and completion of the quadratic sums (if `A>d` use also the full periods, adding `O(ℒ²√(T N^.01/Δ))`). Indeed each complete twisted Gauss sum is `≪√(d·gcd(d,16tgh))` at frequency h. Summing with `O(C/Δ)` choices for b proves the saving in this case too.

### 3.2. Type I: the integer minor

There must be one or two p-multiples since `p∤X`. If the other denominators are `pY,z` with `p∤z`, put `K=(4Y−1)/p`, integral by clearing the original equation modulo p. Then

    F=(dK−1)/4=KX−Y=XY/z,     F|X².

Write `F/X=a/c` reduced; then `X=gac, F=ga²` by valuations. In particular

    d|4ga²+1,  (a,d)=(c,d)=1,   J=(aR−4t c)/d ∈ ℤ.                 (7)

The integrality follows from `R≡−16t X mod d`. When `J=0`, `d(B+4t)=16t X+R=(4ga²+1)R`, giving (6) by substitution; `4|a` since R is odd. We count **only `J≠0`** below.

**Dictionary.** This is Elsholtz–Tao Type I `p=4acd_ET−f`, `f|4a²d_ET+1`, in the notation of the §0 paper (A:eq:weight), with `(a,c,d_ET,f)=(a,c,g,d)`. Indeed writing `b=Kc−a` gives denominators `gac,pgab,gbc` and `g` is the same full gcd as in §1: `(a,b)=(a,Kc)=1`, `(b,c)=1`. Exact alignment means `c/a=R/(4t)` so `(a,c)=(4t/h,R/h)` for `h=(R,4t)`.

Use scales `g∼G, a∼A, c∼C`, so `GAC≍N`. Two divisor inputs used below are

    ∑_{g∼G,a∼A} τ(4ga²+1) ≪ GA ℒ,
    ∑_{1≤e≤E} τ(e²+n) ≪ (E+√n)ℒ^5       (n≥1).                    (8)

The first follows from the §0 divisor mean with coefficient 4: for `G≥A` use (a) with exponent 3, otherwise (b) with exponent 2 (take ranges `2G,2A`, enlarge bounded ranges to 4). For the second, for polynomially bounded parameters sum over divisors through `E+√n`. If `ρ(l)` counts roots of `x²≡−n mod l`, the cost is `≪(E+√n)∑ρ(l)/l`. At each odd prime ℓ the counts are at most `2ℓ^⌊j/2⌋` at exponent j, by stripping powers of ℓ; at 2 use 4 instead of 2. The Euler factor is at most `1+4/ℓ+O(ℓ^−2)`, giving the bound by Mertens.

Put `V=T^6 ℒ^120, W=T^5 ℒ^120`. There are three cases.

**(a) `A≤CV`.** Fix g,a,d. With `h=gcd(a,4t)`, J is a nonzero multiple of h of size `≪ AU/Δ+TC/Δ`. For each J, c lies in one residue modulo `a/h` and in an interval of length `O(min(C,AU/T))` by `0<R≤U`. The total is

    ≪ (AU/Δ+TC/Δ)/h · (1+h min(C/A,U/T))
    ≪ C (V/H₃ + T/Δ).

Sum by the first estimate in (8).

**(b) `A>CV, G≥M/W, A≤ΔW`.** Now `C≪√(NW/(M V))`, so `TC/Δ=o(1)`. A nonzero J must satisfy `|J|≪AU/Δ` since the other contribution is below `1/2`. Fix a,c,J. The congruence `Jd≡−4t c mod a` gives at most `O((1+Δ/A) gcd(J,a))` choices for d, and `d|4ga²+1` gives `O(1+G/Δ)` for g. Use `∑_{1≤j≤Z} gcd(j,a)≤Z τ(a)` and the elementary divisor mean over a. The count divided by N is

    ≪ ℒ (U/Δ)(1+A/Δ)(1+Δ/G) ≪ ℒ W²/H₃.

**(c) `A>CV`, and either `G<M/W` or `A>ΔW`.** Here

    Δ/(AC)≪1/W,     √G (1/A+1/Δ) ≪ 1/(W√V) + N^(−.15).            (9)

In the first alternative use `G/√N≤1/W` and `A²≫NV/G`. In the second, `G≪N/A` and `Δ≫N^.45` give power savings for both square-root terms.

If `C<W`, fix g,c,R. By (7), `d|R²+64t²c²g`. For each d the number of a is `≪T(1+A/Δ)` since `gcd(R,d)=gcd(4tc,d)≤4t`. Sum by (8) with `E=U`. Dividing by N gives

    ≪ ℒ^5 T (1/A+1/Δ)(U+TC√G),

which suffices by (9), `Δ/A≪C/W`, `C<W`.

Otherwise fix g,a,d and consider rotations `4t c a⁻¹/d` (inverse modulo d). Set `S=⌈T ℒ^20⌉`. If every `1≤j≤S` has `‖4t j a⁻¹/d‖≥S/C` (distance to the nearest integer), the number of c giving `R≤U` is `≪C(U/Δ+ℒ/S)` by geometric summation and Erdős–Turán. Apply (8) first line. In the exceptional case there is a **nonzero** signed e of size at most `2ΔS/C` such that

    a e≡4t j mod d,     d | e²+64t² j²g.

Nonvanishing follows from `4tj<d`. Fix g,j,e and enumerate these d. Each leaves `O(TS(1+A/Δ))` choices of a by the congruence. Counting every c and using (8) second line gives, after division by N,

    ≪ ℒ^5 T S³ (1/A+1/Δ)(Δ/C + T√G).

This is `≪1/(T ℒ^12)` by (9) and `C≥W`. This proves §3.

## 4. What the whole construction misses

At hard primes consider **all** chains produced with the PIVOT §7 construction parameters, including arbitrary permitted choices of its primes, powers, CRT representatives, rounding points (8) and sign scalings; **no** condition (4) required. This covers both `σ=.1` (signed) and `σ=.00005` (final sign only). For each `i<J` write

    q=q_i, Q=Q_i, v=v_i, t=t_i, δ=δ_i, m=q_{i+1}=δQ,
    D=u_{i+1}=q/(vδ),     R=w_{i+1}=r_i/v

after scaling. Then outside `o(N/log N)` primes in `(N,2N]`, for every such chain and every `i<J`, there is no ES solution using `(p+d)/4` for any

    d ∈ { q, Q, q/v, D, m }.                                         (10)

Only integral denominators are tested. This includes the fork, even if its continued-fraction reading is discarded altogether.

**Scale check for §3.** Restore `H=log p`. Use PIVOT's bounds before scaling. `q_i,u_i=√p H^(±E_i/4)` (two-sided bounds), `δ_i≤H^(E_i/5)` and `v_i≤2H^E_i`. Thus `q_{i+1}≤√p H^(1.5 E_i)`. For `i+1<J`, `w_{i+1}∼q_{i+1}/(4v_{i+1})` gives `R≤√p H^(−18 E_i)` by `E_{i+1}=20E_i`; for `i+1=J` the same bound follows from `w_J≍p^(.5−σ)`. Scaling does not change R, and the scaled v is at most `H^(E_i+12)`. All the labels are `p^(.5+o(1))`. At q apply (5) with `B=Q`, coefficient `tv≤H^(E_i+13)`, remainder `vR`, using `min(q,N/q)≥√p H^(−E_i/4−13)`; the exponents suffice already at `E_i=100`. At all other labels use coefficient t, remainder R and the two products

    (q/v)Q=Dm=4tp+R.

Here `min(d,N/d)≥√p H^(−1.5 E_i−14)` suffices. Oddness of R follows from the products.

**Interior.** At q, (6) would force `vR|Q+4tv`, impossible since `v>1` and `Q≡−1 mod v`. At Q it would require `4|(p+Q)/4`, impossible since `u_i,v_i` are odd. At `D` and `q/v` the required congruences imply, respectively,

    r_{i+1}≡4t or 4δt mod R,

using `r_{i+1}=4v_{i+1}R−m`. Here `4δt=4λ_{i+1}δ_i t` with the original unscaled `δ_i`. For `i+1<J`, `0<r_{i+1}<R` by the scale separation just used (apply it one step later and use `R∼q_{i+1}/(4v_{i+1})` before scaling). Also `4δt<R`; both options contradict parity. The label m itself is the next q.

**Last edge.** It remains to exclude exact (6) for `d=D,q/v,m` at `i=J−1`. Write `d B=4tp+R`. Here `R≍N^β`, `β=.5−σ`, and `t=4^J`, `E=E_{J−1}≍(log N)^.25`, with O(1) possible J on the dyad. The special constraint is that **one of d,B**, called b below, has the form

    b=η Q,    η=1 or δ,   Q≡−1 mod l,

where l is the pre-scaling `v_{J−1}`, a prime of size `≍(log N)^E`. This comparability is uniform since `E=o(log N)`. Possible η are `1` or `λ b₀^a` with `b₀≤log(2N)` prime, `a<4t`, `λ=1` or a prime of size `≍(log N)^10`. In particular `η≤(log N)^{O(t)}=o(l)` and

    ∑_η 1/η ≪ log log N,       ∑_l 1/l ≪ 1/(E log log N).           (11)

The first follows by geometric summation (count exponent zero once per λ), the second by the prime upper bound on a dyad.

The labels d occupy only `O(t log log N)` dyads. Indeed in log coordinates before scaling, `log q_0, log u_0=(log N)/2+O(1)` and

    log q_{j+1}=log u_j+E_j log log N+O(1+t_{j+1} log log N),
    log u_{j+1}=log q_j−E_j log log N+O(1+t_{j+1} log log N).

Thus each coordinate lies within `O(t log log N)` of one deterministic center at the last two indices; division by v or sign scaling preserves this assertion with a correspondingly translated center.

By (6)–(7), `aR=4t c` in the minor notation of §3, and `(R,4t)=1` since t is dyadic. Thus we have exactly the ET tuple `(4t,R,g,d)` in the §3 dictionary, with

    d K=64t²g+1,   B=RK−4t,   p=16t Rg−d.

Fix one dyad `d∼Z`. Then `K≍tN^(1−β)/Z=N^(σ+o(1))`. For fixed K, d is in one residue modulo `64t²`. If `b=d`, impose also `d≡−η mod ηl` by CRT. If `b=B`, impose `RK≡4t−η mod ηl`, one class for R: `gcd(K,η)=1` at any hit since η is odd and t dyadic, and `l∤K` since `0<|4t−η|<l`. Hence one of d and R receives a saving `ηl`; both ranges are polynomially long compared with the extra modulus.

For each d,K, count primes in the R progression by Brun–Titchmarsh. Its p modulus divides `16tg·ηl=N^(1−β+o(1))` (a nonunit class cannot contain a prime this large), hence the cost is at most the length in R divided by its step, times `O(log log N/log N)` by Mertens. Consequently for fixed η,l the dyad costs

    ≪ (t N^(1−β)/Z) (Z/t²) N^β · log log N/(ηl log N).

Summing via (11) and over the dyads gives `O((N/log N)(log log N)²/E)=o(N/log N)`. This finishes (10). The last-edge argument really uses the selected factor scales; (5) by itself leaves open the exact family (6).

## 5. What is still only a re-encoding

For a different last step aim for `r'=R+4t` **rather than** `r'≪R`. One can drop the preassigned prime band entirely: take `m≡−1 mod16t` and `D≡−p mod16t` directly, `R=mD−4tp>4t`, both labels below p. The test in §1 needs no predecessor, and the useful sign is `(m/p)=−1` for dyadic t. The target is just past the **first** quarter of the rounding error, `⌈m/(4R)⌉−m/(4R)=1/4+t/R`, not zero. Try ranging R over many scales and freeing m from the prescribed prime of §4, instead of demanding a tight continuation. But apart from the source constraints this is asking for the ET tuple `(4t,R,g,D)` (with `D=p^(.5+o(1))` on the balanced scales), not a new way to force it. B2 remains: `D|64t²g+1` in the class `−p mod 16tg`. No estimate here forces that exact equality at one prescribed prime.

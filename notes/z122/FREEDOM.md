# FREEDOM — negative dividends, small-diagonal reachability and mixed payments near p

## §0

Result (R2): In any H consecutive positive integers, except for `O(H/L^1.01)` primes `p≡1 (4)` (`L=log H`), Type II solutions exist simultaneously for every prescribed Rosati pair `(A,C)=(T,u)`, equivalently `(b,c)=(u,T)` in Elsholtz–Tao (ET) Props. 2.6–2.7, with `T,u≤L^.01, 4|T, u≡3 mod 4, (T,u)=1`; the normalized largest denominators `4z/p²=T/u+(W+u)/(pu)` consequently bracket every target in a fixed positive compact interval at scale `L^(−.01)` (§§6–9).

R1: From a signed start `r<4q`, payment by product-divisor resets **ending at `m≤√p/(48q)`** is equivalent to existence of a Type II packet there (one rebound suffices); separately every large prime `p≡1 (4)` has `≫ p^(1/4+η)/M` signed sites (5) with `M|Q`.

Label R2: PROVED relative to Mertens, Chebyshev’s prime bound, fixed-AP PNT and Siegel–Walfisz (ineffective), with elementary CRT, Bonferroni and Chebyshev’s inequality. For the reset statements also R1 §2 (three-step corollary) and REM (3), §5 (12); for activation only, REM §4 and UNWIND §§9,12. No priority claim; exact statement not located in a bounded search. Liu II Thm 9.2 and z75 give stronger shift-uniform Type II multiplicity and exceptional counts (§6).

Scope R2: the prescribed-pair statement has an AP version. The mixed source (16) is built **from** the solution, not on (4)–(5). Given (15), the REM row-1 realization only adds a split `m=AB` as in (14) with `B≡d² mod T`, `χ(B)=1`. One strict step from the reverse short packet at `cB` needs `χ(u)=−1`; the two-sided choice with this sign and the ≤3-step path from arbitrary signed short packets at `q₀≤√p/H^.07` are interval conclusions (K=1). The absolute exceptional bound saves only `L^.01` against the Brun–Titchmarsh interval bound `O(H/L)`. It need not be nontrivial in sparse intervals or APs; deducing a vanishing relative exception fraction from this estimate alone requires the prime count to dominate `H/L^1.01` by a factor tending to infinity. No prescribed-p existence theorem.

Label R1: PROVED (elementary except activation relative to [REM](../z121/REM.md) §4, hence [UNWIND](../z120/UNWIND.md) §9; §2 hub also Burgess, applications to the REM plants relative to REM §§7–7.1; §3 relative to Weil's multiplicative character bound, second derivative and Erdős–Turán; §4 same-line limit elementary, simultaneous choices relative additionally to Dirichlet GRH (Lean-checked, unrefereed per [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2) and PNT, unpaid fixed-menu variant relative to REM §3's inputs; §5 elementary including the divisor bound and Mertens, final bridge Assessment). Numerical example by trial division and substitution.

Scope R1: §2 also gives the equivalence with **endpoint restricted to `m≤√p/(144ℓ)`** for hard p and starts with `q≤√p/(144ℓ)` via the hub. No converse for unrestricted endpoints. Both REM §7 plants pay via one uphill rebound. In §§3–5 `0<η<1/40`, odd `1≤M≤p^(η²/1000)`. Tangent steps are unconstrained fresh resets, **not** product-divisor moves; the drop count concerns the arrangement of the sites, not accessibility. A direct payment at `m|qQ`, `m>p^(1/4+η+ε)` from a tangent site (4)–(5) requires a split across both diagonals and `m>p^(1−ε)` outside a density-zero set (§5). The planted payments use the old soluble digit. No universal payment, ES proof or disproof.

Review: R2 [Opus priority audit](../../data/z122/xreview/REVIEW_FREEDOM_OPUSP.md) (`ea51a6049`, reviewed `a11e948b0` and `ceecc0be5`, ACCEPT-WITH-FIXES, P1–5 applied; priority, scope and spot checks only). [Opus R2 mathematical audit](../../data/z122/xreview/REVIEW_FREEDOM_OPUSC.md) (`c76063fb1`, reviewed §0 R2 and §§6–8 at `a11e948b0`, §9 at `ceecc0be5`, ACCEPT-WITH-FIXES, R2-1–5 and §9-1 applied). Checked arithmetic, (17)–(19) including the weighted transfer, interval and height deductions, R1 sign and bridge interfaces, the example and 29 CRT plants. R1 bridge proof and activation taken as cited; §8 final Assessment and effectivity not audited. R1 cross-model [Opus R1](../../data/z122/xreview/REVIEW_FREEDOM_OPUS.md) (`c25699679`, reviewed `f658207fc`, ACCEPT-WITH-FIXES, F1–5 applied). §§1–5 algebra, counting and example; §3 analytic supply at exponent level only. Activation and REM plants taken as cited; §5 final Assessment not reviewed.

Triage: R2 METHOD-CX / scoped positive construction (complement to R1 §5), §9 NULL; propose WAVES only for R2. R1 BARRIER-SCOPED (same-line completion and large one-factor exits) / scoped positive construction.

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The signed source and the selected diagonals have Jacobi sign −1. A unit at a square cannot have that sign. R2 checks the actual class, not just this sign.|
|F2 numerator eight|The decoder uses four, with no even-multiplier test (3 in §2; `u|F` in §6 uses odd u); the R2 result is only almost all. No implication at 241 or 131.|
|F3 composite zeros|The twist uses a prime field. The elementary bridge does not create a paying packet at 4545. R2 counts prime inputs, using a rough integer majorant.|
|F4 restricted zeros|All Type II packets at a selected diagonal are allowed in §2. R2 uses the ET cofactor T divisible by 4, not the ★ line; neither argument asserts a given-slice solution at 3361.|

Notation is local: in §2 H is the lifted W and D its defect, in §3 A,B are shift ranges in the analytic proof, in §4 D is a product of primes, and in §5 L is an exit threshold, A,B split factors and D a determinant gap. In §§6–9 H is progression length, `L=log H`, `M=4u²T` (not §3's imposed divisor). A,B now split m in (14), **not** Rosati parameters; B is not a run exponent. The square in `u=d²c` uses the §9 prime d there, not the independent large divisor in §8's Assessment; c is not §1's `vt`. The source uses `u₀` for §1's u; the output uses u for I and the slope numerator T for the packet T. In (1) z is a divisor; in the height statement z is the largest denominator.

Screening: in R1 p stays fixed in every supply or move and averages over p only bound a restricted method from above. R2 explicitly counts exceptional p, never inferring pointwise existence. Neither signs nor counts of approaches are treated as divisor occurrence. The residual moving class and the source of each new factorization are explicit below.

## 1. The dividends, including the two missing signs

Take p prime `1 mod 4`, `χ=(·/p)`. Use REM's positive integral sites

    q=4st−1,   Q=4uv−1,   w=qu−pt,   c=vt,   r=4vw−q=qQ−4cp>0.

Signed means `χ(q)=−1`. We use `p>16r²` for activation; with `p>16w²` the opposite pair is compulsory given `(u,v)` by REM §4. These are fresh sites at p, not continuations of a word. When `0<r<4w`, v is least. When also `(w,t)=1`, REM (3) forbids a lower defect with the same `(q,sw)` even after re-splitting.

For an output diagonal `m≡3 mod 4`, positive `R≡1 mod 4`, use

    U=(m+1)/4=ST,    V=(m+R)/4=BW,    z=SW,   z*=TB,
    zz*=UV,          m | 4z+p,                   I=(pT+W)/m.       (1)

These are REM (1): any divisor z can be split by valuations, and `4ST≡1 mod m` proves integrality. The new opposite diagonal is `4IB−1` and the new defect R. At `R=1` this pays Type II (REM §1); then `χ(m)=−1` automatically if `p∤m`: every prime dividing U is Jacobi-positive modulo m by reciprocity and the 2 supplement, so `(p/m)=(−4z/m)=−1`.

If `m | qQ`, solve the dividend system with **signed** integers i,J:

    16c z = r+i m,        r z* = cR+J m,        Δ=cr−iJ,
    Δ(m+1)=(i−r)(cR−J),    Δ(m+R)=(Ri−r)(c−J).                      (2)

Indeed the first congruence follows from (1), the second by multiplying by `z*` without cancelling r, and the identities by expansion. Conversely the first identity for `Δ(m+1)` implies the product equation; require both displayed quotients z and `z*` positive integral and **still** check `m|4z+p`. One cannot just cancel c. The exceptional `J=0` is row 3 of REM (12). At `Δ=0`, `i=r` or `Ri=r`, giving its first two rows. All three are excluded if `i<0<J` or `J<0<i`. In particular `J<0` is an **increase of the reduced ratio** `R/(4z*)>r/(4c)`, compatible with a strict decrease of the defect.

For any signed m the packet `T=1, S=U, 1≤W<m, W≡−p mod m, B=⌈m/(4W)⌉` has `0<R<4W<4m` and is at the fixed-`(m,z)` floor. Call it the short packet. This does not imply `R=1`.

## 2. A two-step bridge through the negative branches

**Theorem.** From any signed site with `r<4q`, one can reach **any** packet (1) at a signed m with `R<4m`, provided

    48qm ≤ √p.                                                       (3)

Both steps are product-divisor resets strictly outside REM (12). The first goes up and the second down. Both outputs meet both activation bounds; the intermediate site is least and at its fixed-`(q,z)` floor, as is the destination if the short packet is requested. In particular any payment at m can be used. The theorem is not a monotone path. A larger starting defect `r≥4q` first drops at q to the short packet.

**Proof.** At the old q take `T=B=1, S=(q+1)/4`, and put

    I₀=⌈p/q⌉,   W₀=qI₀−p ∈ [1,q−1],
    I=I₀+l,     H=W₀+lq,      4I≡1 mod m,   m≤l<3m.

There are two choices of l differing by m. Both give (1) with `W=H` and defect `D=4H−q`, since `qI=p+H`. Thus `(4m−1)q<D<12mq`; `T=B=1` gives leastness and the floor. The first step has `i>0, J<0` in (2), since `16cSH>r` and `cD>r`. Crucially the **new** product is `q(4I−1)`, now divisible by m whether or not the old one was. This is how the extra factor arises.

Take the prescribed packet there. In (2) at the second step `J=(D z*−R)/m>0`. Row 1 would give `W/T=D/4`, impossible since `W≤V<5m/4<D/4`; row 2 would give `S/B=D/(4R)`, excluding at most one choice of D. If `q≥m`, simply take `l≥2m`: `D>(8m−1)q>5m(m+1)>16z` so `i<0<J`. All bounds follow from (3), `H<3mq` and `W≤V`. ∎

Thus any two signed short packets at `q,m≤√p/(144ℓ)` communicate in at most four steps for hard p (a prime in the Mordell classes), ℓ its least nonresidue, via the short packet at `ℓ` or `3ℓ` (choose 3 mod 4; `χ(3)=1`). For every sufficiently large hard p this hub itself is in the range by Burgess. If `r≥12ℓ`, routing to the hub gives a strict **net** contraction from any such start. This is connectivity, not a way to make the hub pay.

**Corollary (restricted endpoint).** Fix a signed start with `r<4q`. A path by signed product-divisor resets paying **at some `m≤√p/(48q)`** exists iff there is a Type II packet `R=1` in that range. At sufficiently large hard p the same holds with endpoint bound `√p/(144ℓ)` when `q≤√p/(144ℓ)`, using the hub for a first leg and then the theorem with the given terminal (not just the short packet). Necessity just reads the final packet. In these ranges with rebounds permitted, no reachability obstruction survives: any obstruction must be to Type II existence itself **within the indicated range**. This says nothing against payments outside the range, and does not apply to monotone or low-budget paths.

**The REM §7 and §7.1 traps.** Take `m=L`, the auxiliary prime in the respective construction. It has `p≡−1 mod L`, hence negative sign and short packet `W=1, B=(L+1)/4, R=1`. In both families `q>L` and `q,L` are polylogarithmic in p, so (3) holds eventually. Both negative branches are used; the rebound exceeds the old height budget. This pays from the actual trapped bottom even retaining least activation at each site. It uses the planted ★ witness, not a claim that the other trap conditions imply payment.

**Small check.** At `p=10002045481≡1 mod 840` take `(s,t,u,v)=(17,1,149284261,3)`: `q=67, Q=1791411131, w=6, r=5`. Trial division through the integer square roots verifies p,Q prime. The divisors of `qQ` are `1,19,11,17 mod 48`, none `−1,−5`, so REM (15) precludes payment by any sequence of its rows from `r/(4c)=5/12`. Even general nonincreasing product-divisor steps stall: at q the only divisor of `17·18` congruent to `35 mod 67` is 102 (none of `17²`); at Q the large-divisor test REM §5 applies. Yet `m=11, l=31` give `I=149284292, H=2083, D=8265, 4I−1=11·54285197`. The two `(i,J)` are `(25369,−370)` and `(−747,2254)`. Both q and 11 are negative by reciprocity; `p>16D²`. The payment is ★ with outer letters `1` and `909276862` and multiplier 3. This is a toy with `11|p+1`, not one of REM's plants. Here `54285197=53·1024249` and the other choice `l=20` works too (defect 5317).

## 3. Tangent supply with a common choice of non-row exits

The content here is the fixed-p supply of signed sites with `M|Q` in (5). With fresh resets allowed any smaller-defect site can follow any other; the ordering on one line and §4's same-line limit describe the site set, not reachability.

**Theorem.** Fix `0<η<1/40, δ=η²/1000`. At every sufficiently large prime `p≡1 mod 4`, for **any** prescribed odd `1≤M≤p^δ`, there is a sequence of `≫_η p^(1/4−η)/M` signed strict drops on one line. Each site is least and at its fixed-`(q,z)` floor, with `p>16 max(r,w)²`. Each step changes both t and v, **increases** `tv`, and has new diagonal not dividing the old product. It is not any of REM (12), even read without a product condition. From **each** site every signed `m≡3 mod 4` dividing M admits a strict product-divisor drop to **any** packet (1) with `R<4m`, with `i>0>J` in (2). The tangent sequence itself stays at `r≍√p`, not at the last unit.

**Size caveat.** Numerically the per-line guarantee is vacuous at testable sizes: the asymptotic `P/(144M)` sites in the proof share an interval of about `384p^(2η)` possible intercepts (pigeonhole scale `p^(1/4−η)/(55296M)`). At `p=100000000000000012349, η=.01, M=15` the [Opus replay §1.3](../../data/z122/xreview/REVIEW_FREEDOM_OPUS.md) found 76 sites on 76 different lines (finite illustration of the site conditions, not in the theorem's M range).

**Factorization and motion.** Take

    s=(p+3)/4,    u=1,    w=3t−1,    Y=3v−s,    3r=4wY−p,
    q=pt+w,       3Q=p+4Y,        χ(q)=χ(w).                         (4)

This uses the shift-three identity of [PIVOT](../z121/PIVOT.md) §6, without its `r≡5 mod 8` restriction and with the sign on q itself. Put `k=16, a=√p/8, P=p^(1/4+η)`. Seek integer t,v with

    a+P<w<a+2P,     1/8<Y−p/(4w)<1/4,    M|4v−1,     χ(w)=−1.       (5)

These imply `w/6<r<w/3` and the asserted site tests, since `(w,t)=1`. On a common line `Y+k w=h`, order by increasing t. A step by j positive replaces

    (t,v,w,Y) → (t+j, v−k j, w+3j, Y−3k j),
    r−r' = 4j(k w−Y+3k j)>0.                                        (6)

Here `k w−Y ≍ P`, `v≍p`, `j,t≪√p`, so `tv` increases. The new factorization comes from the same **sum** h but a different product `w'Y'`, not from a divisor of `qQ`. Indeed `q'−q=4sj`, `(q',q)≤j≪P`, while `q'≍p^(3/2), Q≍p`; hence `q'∤qQ`. The first two row tests would require `w'/t'=r/(4c)` or `s/v'=r/(4c r')`; the left sides tend to 3, the right sides vanish. The third would keep `r/(4c)` unchanged.

For the exit, `m|M|Q` by construction, and (1) gives `z*≤UV≪M²`. Thus `r z*<cR` and `16c z>r` since `c≍p^(3/2)`. This is the strict `i>0>J` branch, with all ties integral. Here `4m<r` and `W≤V<5m/4` ensure strictness and activation.

**Supply at fixed p.** There are `≫P/M` choices in (5). Indeed fix `v₀` with `4v₀≡1 mod M`. On the t interval of length `N≍P` we ask for

    {F(t)} ∈ (1/(24M),1/(12M)),   F=(3v₀−s−p/(4w))/(3M).

Choosing `v=v₀−M⌊F⌋` gives exactly (5) apart from the sign. Through frequencies `1≤j≤p^(2δ)` the normalized untwisted sums have bound

    ≪ (j/M)^(1/2) p^(−1/4) + (M/j)^(1/2) p^(−η)

by the second derivative estimate since `|j F''|≍j/(M√p)`. For the twist by `χ(w)`, replace `jF` by its quadratic Taylor polynomial with error `O(p^(2δ)P³/p)`; it remains to bound short quadratic twists of a translated χ, also at frequency zero.

We verify the standard mixed Burgess argument at this length, following [UNWIND](../z120/UNWIND.md) §12.2 (compare Heath-Brown–Pierce, *Burgess bounds for short mixed character sums*, JLMS 91, 2015); no method priority claimed. Put `d=⌈8/η⌉`, `B=⌊p^(1/(2d))⌋`, `A=⌊N p^(−η/2)/B⌋`. Translating the summation interval by `αb`, `1≤α≤A,1≤b≤B`, costs normalized `O(p^(−η/2))`. Factor out `χ(3α)` in the translated character. For `x=(t−1/3)/α mod p` let V(x) count pairs `(t,α)`. Then `ΣV=AN, ΣV²≪AN log p`: for each pair of denominators the cross difference `α't−αt'` lies in an interval of length `≤2AN<p`, specifying at most one integer in its residue class, with at most `1+N gcd(α,α')/max(α,α')` solutions. For the b sum maximize over the linear and quadratic phases on grids of mesh `B^(−2),B^(−3)`, costing normalized `O(1/B)`. The unnormalized maximum L satisfies

    Σ_x L(x)^(2d) ≪_d B⁵ (B^d p + B^(2d) √p)

by expanding over each grid point and using Weil for products of shifted linear factors except the `O_d(B^d)` tuples with even multiplicities. Hölder with the two V moments gives remaining normalized error

    ≪_d (B⁵ √p log p / (AN))^(1/(2d)).

The exponent inside is `3/d−3η/2+o(1)`. These errors and the Taylor error are `o(p^(−2δ))`. Thus the negative subsequence has density `1/2+o(1)`; Erdős–Turán gives discrepancy `o(1/M)` on it. No GRH or average over p is needed for (5).

Finally

    h=2ka + k(w−a)²/w + Y−p/(4w)

takes `O(p^(2η))` integer values. Pigeonhole gives the asserted sequence. The steps in (6) may skip nonsigned or out-of-window parameters; each is one arithmetic reset, not a claim of consecutive negative characters. ∎

## 4. Why exit early; what the many exits still miss

**Same-line limit (PROVED, elementary).** Even releasing (5) after the first site, only `O_η(X^(3/4+η))` primes in `(X,2X]` can reach 1 with (4) and the same h. Indeed `h=2ka+O(p^(2η))`; at a terminal `4wY=p+3`, so `(Y−kw)²=h²−k(p+3)≪p^(1/2+2η)`. Hence `w≪√X`, and only `O(X^(1/4+η))` values of Y per w can occur; they determine p. Also on any such line `4wY` is a concave quadratic. On either side of its maximum distinct integer w with `0<r<√p/4` span `O(p^(1/4))`, since their endpoint product difference is at least k times the square of their separation. This explains the length scale, not a restriction on other moves.

**Simultaneous choices.** Relative additionally to Dirichlet GRH (unrefereed status [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; classical GRH least-nonresidue bound) and PNT, one can expose `exp(Ω_η(log p/log log p))` distinct signed exits simultaneously at every sufficiently large hard p. Take `M=3ℓ D` with `ℓ≪log²p` the least nonresidue and D the product of the first `⌊δ log p/(4 log log p)⌋` primes above 3 other than ℓ. For each divisor of D multiply by ℓ if needed for negative sign, then by 3 if needed for 3 mod 4. These choices are distinct. They need not pay. Indeed, separately, for arbitrarily large **fixed** numbers of such exits one can have no Type II payment at any of their diagonals: take ℓ among the fixed least nonresidues of REM §3, fix D with arbitrarily many eligible prime factors as above, and take that construction's H at least `3ℓD`, then p arbitrarily large (relative to REM §3's inputs). This is not a counterexample for the growing choice of D.

## 5. Large paying divisors must mix the two factors

**Theorem (PROVED).** Put `P=X^(1/4+η)`, `P≤L≤√X`. Among all primes `X<p≤2X` only

    ≪ X^o(1) (XP/L + P√X)                                           (7)

can pay at **any** `m≥L` dividing **Q** at even one site of (4)–(5), releasing the sign and M conditions and taking all the intercepts. In particular with `L=P X^ε≤√X`, such exits have prime density zero. This concerns a single diagonal factor Q, not divisors that use q as well.

**Proof.** By (4)–(5), `|Y−2√p|≪P`, `3Q=p+4Y`, `Q≪X`. For a payment at `m|Q`, (1) requires

    z z* = (m+1)²/16,        z≡Y mod m,         p≡−4z mod m.           (8)

When `L≤m≤P√X` enumerate m and its `X^o(1)` candidates z. There are `O(1+√X/m)` possible Y per z. Each fixes p to an interval of length `O(P√X)` and a residue mod m. Summing `X^o(1)(1+√X/m)(1+P√X/m)` proves this part of (7).

For `m>P√X` one has `0<Y<m`. Write

    z=Y+j m,       16Y z*=1+H m,       (Y−jH)m=j+Y(H−2).             (9)

Here `j≥0, H≥1` are integers by (8), and the last identity follows by multiplication. If `j≥1, H≥2` then `d=Y−jH>0`, `m≤2YH`, so `j≤Y/H≤2Y²/m≪√X/P`. Also `dm=j(H−1)²+d(H−2)`, giving `d|(Y−j)²` since `Y−j=d+j(H−1)`. This is a nonzero dividend. Thus each Y,j permits `X^o(1)` choices of d, determining H,m. Each Y,m allows only `O(1)` values of p by the same interval and residue. Total `≪X^(1+o(1))/P`.

If `j=0` or `H=1`, then `Y|(m+1)²` by (8) or the second equation of (9). Write `Y=a b²` with a squarefree, so `ab|m+1`. For fixed Y and `n=Q/m≪√X/P`, `p=3nm−4Y` confines m to an interval of length `O(P√X/n)`. Thus the cost is

    ≪ X/P + P√X log X · Σ_{ab²≪√X} 1/(ab) ≪ X/P + P√X log³X.

This completes (7) since `P²≥√X`. ∎

**Extension to q and mixed divisors (PROVED, elementary including Mertens).** With all sites as above, the corresponding bounds are

    m|q, m≥L:           ≪ X^o(1) (XP/L + X/√P),
    m|qQ, L≤m≤Z≤X:     ≪ X^o(1) (XP/L + P√X + √(XZ)).               (10)

Together (7),(10) give the density statement in §0 for each fixed `ε>0` (it suffices to prove it for small ε; allow a smaller ε on translating between p and X).

**Mixed range.** Enumerate m, `z|((m+1)/4)²`, and a split `m=A B, A|q, B|Q`, not necessarily coprime. Necessarily

    (3−4z)t≡1 mod A,    Y≡z mod B,          p≡−4z mod m.              (11)

These follow from `q=(p+3)t−1`, `3Q=p+4Y`. Both t,Y are `O(√X)` and `|Y−k(3t−1)|≪P`. Enumerating the variable with the larger modulus first costs

    ≪ (1+√X/max(A,B))(1+P/min(A,B))

pairs. Each pair fixes p to an interval of length `O(√X)` by (5), so costs `O(1+√X/m)`. For `m≤√X` the two parentheses for the pair multiply to `O(P√X/m)`, since `min(A,B)≤X^(1/4)`. For `√X<m≤Z`, if `max(A,B)>√X` the larger modulus fixes its variable up to boundedly many choices. Each such value confines p to an interval of length `O(P√X)` by (5) and so costs `O(1+P√X/m)` directly, without enumerating the second variable. In the remaining case `max(A,B)≤√X` the pair bound is `O(√(X/m)+P√X/m)`. Summation proves the mixed estimate, allowing divisor factors.

**Large q divisors.** For `L≤m≤P√X` use the first count in (7) with t in place of Y: (11) at `A=m` fixes t modulo m, and `3t−1=√p/8+O(P)`. Now let `m>P√X`, `m|q`, and write

    4t z=w+i m,   4w z*=t+j m,       D=tw−ij,     Dm=t i+w j−2tw.

These follow as in (2) from (11) and `zz*=(m+1)²/16`. Both i,j are positive since `w=3t−1`; `D≥0` by AM–GM. At `D=0` we have `i=w,j=t`, hence `m+1=4twF` for an integer F since `(t,w)=1`. Then `n=q/m≡1 mod t`, `n≪√X/F`. For `n>1` there are boundedly many n,F per t. For `n=1`, `p+3=4wF`, and `w=√p/8+O(P)` gives `F=16w+O(P)`. This costs `O(P√X)`.

Suppose `D>0` and put `e=min(i,j)`. Then

    eD ≤ (t+w)ij/m ≪ X/P,    e | t(3t−1)−D,
    D | t(i−w)²,             D | w(j−t)².                           (12)

The last tests follow by multiplying `Dm` by i and j. Fixing `e,D,t` and the order determines i,j and m. This costs boundedly many p, by their interval of length `O(P√X)` at fixed t and `m|q`, `(m,t)=1`.

On dyads `e≍E, D≍G`, the number of such triples is

    ≪ X^o(1) E G (1+√X/max(E,G)).                                    (13)

* For `E≥G` count t mod e by `(6t−1)²≡1+12D`. This costs `X^o(1)√gcd(e,1+12D)` residues by prime-power valuations (at most six preimages per root). The sum of the square-root factors over D for fixed e is `≪X^o(1)G`: sum `√d(1+G/d)` over `d|e, d≤1+24G`, since `d|1+12D` forces `(12,d)=1`.
* For `G>E` count t mod D by the applicable last test in (12), substituting e for i or j. At each `l^a∥D` at least one of the two linear factors is divisible by `l^⌈a/3⌉`, at most six classes there since the slopes are ±1 or ±3. Thus there are `≤6^ω(D) D/C(D)` classes mod D where `C(D)=∏ l^⌈a/3⌉`. Their sum over D for fixed e is `≪X^o(1)G`, since `Σ_{D≤2G}1/C(D)≤∏_{l≤2G}(1+3/(l−1))≪log³(3G)` by Mertens (products over primes).

This proves (13); `EG≪X/P` now gives `≪X^(1+o(1))/√P` in total, as claimed. ∎

**Bridge for a different attack (Assessment).** The remaining large range is `m=A B` near or above X, with A and B from different factors. In the coprime case the first two tests of (11) are sufficient **given the split**, since `(t,A)=1` and B is odd. On one line (6) they fix t modulo m when soluble and `(B,3k)=1`. Unlike (8), they test *different* moving coordinates; (9) no longer holds for the whole m. Try scanning the **complementary** factors `q/A, Q/B` with the slope k and intercept allowed to vary (the construction works for any fixed integer `k>4` with `a=√(p/(4k))`). No mechanism here forces such a factorization and z. The rebound handles accessibility of small diagonals, and the tangent handles choices of where to leave, not the tied class at the chosen exit. ES remains open.

## 6. R2: uniform prescribed Rosati pairs and a mixed factorization

**Dictionary and comparison.** See Lijia Liu [II](https://doi.org/10.5281/zenodo.25677214) §§2.2–2.3, (2.4), and [I](https://doi.org/10.5281/zenodo.25677126) Lemma 2.1, (2.1)–(2.2) (Dec 27 snapshots `25677214.md`, `25677126.md`, unrefereed; statements checked, not proofs). In Liu II's Rosati notation, distinct from the split factors A,B below, (15) is `4ABCD=pA+B+C` with `(A,B,C,D)=(T,W,u,F)`; m is `4ABD−1`. Thus **(A,C) is prescribed**. In Liu I the two factors of `4sp+1` are `m,4TuF−1` with `s=T²F`. In the construction `W>u`, so m is the larger, and the largest denominator z satisfies

    4z/p² = (m+1)/p = T/u + (W+u)/(pu).

The location of m and §9's normalized heights are consequences of this identity, not a separate mechanism or a bound on Liu I's *least* largest denominator at scale `p^(3/2)` (Thms 4.1, 5.1).

For shift-uniform Type II counts alone, Liu II Thm 9.2 (first bullet, identity polynomial, step 1) gives `≫L^(3/4)` distinct offsets outside `O(H exp(−cL^(3/4)))` indices, for primes above its cutoff `exp(O(L^(1/4)))`. Internally [z75 ANALYTIC_PUSH2](../z75/ANALYTIC_PUSH2.md) gives `≫L^(2/3)` witnesses on each ★ parity outside `O(H exp(−cL^(2/3)))` primes; [Elsholtz–Tao Thm 1.8](https://arxiv.org/abs/1107.1010) also gives a stronger unsliced total multiplicity `f(p)≥(log p)^((log 3)/2−o(1))` on a relative density-one set of primes. No exception or multiplicity record here. The distinctions are the simultaneous prescribed pairs and the extra factorization of m. No priority claim for result or method; the exact formulation was not located in the priority audit's bounded search.

Drop the fixed shift-three condition (4). Put a **small free rational slope** `T/u` at the output instead of prescribing a list of m's in the source. First take an actual divisor W of `pT+u`. Then search for **three prime factors** of the different integer `pT+W`, on the same p; two will agree in sign. The role of many W here is not multiplicity of access to an already specified label. The second integers are different and the possible hits at a given prime factor are disjoint. The result below is for ordinary ES, but with an exceptional set.

**Theorem.** Fix `C>0`. In any progression of H positive integers with positive step `K≤H^C` and reduced starting class mod K, put `L=log H, λ=log L`. For H sufficiently large, except for `O_C(H/L^1.01)` prime members `p≡1 (4)`, we have `p≥H^.9` and the following simultaneous statement. For **every**

    1≤T,u≤L^.01,     4|T,    u≡3 mod 4,    gcd(T,u)=1,    u=d²c,

where c,d are positive integers (local to R2), the prime has `≫ L^.04` distinct Type II solutions with distinct terminal diagonals

    m=(pT+W)/u=A B,    1<W≤H^.004,     H^.04<B≤H^.06,   (A,B)=(m,u)=1,  (14)

and denominator `p(m+1)/4`. Each arises by a strict **signed** drop from an active fixed-product floor at defect W, using a factor of each diagonal: `m|qQ` but `m∤q` and `m∤Q`. The source has `q=d² A, Q=c B` and B is a product of two distinct primes. Both split factors are proper if `d>1`, since `c≡3 mod 4`. If `χ(u)=−1` we can also start in the **reverse** orientation, at the signed short packet at `c B`, with the strong prefix guards of UNWIND §12.

**Intervals (K=1).** With the same order of exceptional set, there is such a negative u of size `≍L^.01`, `d,c≍L^(1/300)`, admitting **both** `T=u+1` and `T=u−3`. Thus `m−p` has both signs at absolute size `≍p/L^.01`, with `≫L^.04` solutions each way from signed short packets. In particular any signed short packet at `q₀≤√p/H^.07` can reach such a large payment by at most three product-divisor steps using (3). This uses rebounds and is not the converse of the small-endpoint corollary.

### 6.1. Exact arithmetic at fixed p

Use the theorem's size conditions. In this section u belongs to the **output**, and B to the factorization (14), not a run exponent. Set

    N=pT+u,       M=4u²T.

Seek `W|N` with `1<W≤H^.004` satisfying `W≡−N mod M`. Since `(N,M)=1`, this gives a positive integer `F=(N/W+1)/(4uT)` divisible by u, so `(m,u)=1` below. Thus

    pT+u+W = 4uTW F,       m=4T W F−1,
    4/p = 1/(u W F) + 1/(p T W F) + 1/(p T u F).                      (15)

This is [ET](../../sources/elsholtz-tao-1107.1010.pdf) Props. 2.6–2.7 (third bullet of 2.7), `(a,b,c,d,e,f)=(W,u,T,F,(u+W)/T,m)`: use (2.15), (2.18), (2.20) and (2.22) in that order of a,b, without sorting the last two denominators. In particular `bf=pc+a` says `um=pT+W`; **interchanging** a,b gives `W(4uTF−1)=pT+u`, the divisor criterion before the extra `u|F` restriction. This avoids relying on the inconsistent indices in the fourth bullet of Prop. 2.7 as printed. The first denominator `(p+(u+W)/T)/4` is less than p and varies with W. In (1) take `S=W F`, output first exponent I equal to u, and output B-exponent `TF`. Then `z=W²F` divides `((m+1)/4)²` and `m|p+4z` since `4Tz=W(m+1)`. In particular `χ(m)=−1` by §1 (`p∤m` by (14)). This standard Type II identity already pays; the following step realizes a **mixed** payment.

Suppose three distinct primes b in `(H^.02,H^.03]`, each `d mod T`, divide `pT+W` to exponent one. Take the product B of two with the same χ. Then `χ(B)=1`, `B≡d² mod T`, `B|m`, and `A=m/B` is prime to B. In particular `χ(A)=−1`. The three primes just supply the factor condition: any split (14) of this m with `B≡d² mod T` and `χ(B)=1` suffices for the row-1 step. Construct the source **after** the payment by

    q=d² A,    s=(q+1)/T,    t=T/4,
    Q=c B,     u₀=(Q+1)/4,   v=1.                                   (16)

Here `q≡m≡−1 mod T` and `Q≡u≡3 mod 4`, giving integrality. The complementary factors `q/A=d²` and `Q/B=c` have product u; moving the square keeps `χ(q)=−1`. Now `qQ=pT+W`, so `r=qQ−4vtp=W` and `w=(q+W)/4`. Since `A≫p H^(−.06)L^(−.01)≫√p` (the ratio to `√p` tends to infinity), `A>u` and `B>u`. This proves genuine mixing. The two local tests generalizing (11) are `4t z≡w mod A` and `4v z≡Qs−pv mod B`, since `w≡−pt mod A`, `Qs−pv≡−pv mod B` and the respective coefficients t,v are units. They hold for the same z of (15). This is specifically **row 1** of REM (12): `z/U=W/T=r/(4vt)`. The supply, not the row, is new to this argument.

The source is active by `p>16W²`, v is least and it is a floor by `w/(w,t)≥w/t≫W` and REM (3); here w itself is large. In reverse `q'=c B, t'=1, v'=T/4, w'=(c B+W)/T`. Thus `0<2w'<q'`, `4w'>W` and `p>200(v')²(q')²`, giving the claimed short packet and guards. Both orientations have the same product. The output also satisfies `p>16W²` in its w-coordinate. In the interval statement `48 q₀ u B<√p` for large H, giving the last assertion.

**Arithmetic example (direct check, not the asymptotic sizes).** This illustrates only `T=u+1`, not the two-sided choice in §8: here `3|u` so `T=u−3` would fail coprimality. Take `p=7816947431786358601≡1 mod 840`, `d=3,c=11,u=99,T=100,W=2201=31·71,F=8968544407944`. Then `m=7895906496753897599` has the three primes `103,503,1103` exactly once, all `3 mod 100` and χ-negative. With `B=103·503=51809, A=152404147865311`, the source has `q=1371637330787799, Q=569899`, **both** negative, and in reverse `v'=25, w'=5721, 4v'w'−Q=2201, p>200·25²·Q²`. Both complementary factors exceed one. For a primality check `p−1=2³·3·5²·7²·48761·9323·584873` (trial division of these factors); `11^(p−1)=1 mod p` and `gcd(11^((p−1)/l)−1,p)=1` for the displayed primes l. Signs by Euler's criterion; payment by substitution in (15).

## 7. Enough actual divisors W and second factorizations

We prove the theorem by transferring a finite independent-residue calculation to a rough **upper bound** in the progression. All counts over p here and in §8 allow exceptions. Temporarily call the sampled integer n, and use `N=nT+u`. Fix T,u,d. Put

    Z=H^(1/(1000λ)),
    P = {primes l : L^10<l≤Z, l∤K},
    B₀= {primes b : H^.02<b≤H^.03, b≡d mod T, b∤K}.

At large H these sets are disjoint, avoiding the prime factors of M. Write `D={l in P : l|N}`. In the comparison model, at fixed `n mod M` a unit in the given progression, use independent uniform **unit** residues of n at the primes in P, and independent uniform **all** residues at the primes in B₀. Thus `l∈D` with probability `d_l=1/(l−1)`; B₀ is not subjected to our roughness test.

### 7.1. Simultaneous coverage by small subset products

Call D good if `|D|≤4λ` and, for every nonprincipal character ψ mod M,

    Σ_{l∈D} (1−Re ψ(l)) ≥ λ/3.                                      (17)

With probability `1−O(L^(−.10))` (17) holds. Indeed `Σ_P d_l=(1+o(1))λ` by Mertens; deleting primes dividing K above `L^10` costs `O_C(L^(−9))`. Uniformly in ψ,

    Σ_P d_l Re ψ(l) ≤ o(λ).

For this one-sided bound, the sum through Z with weights `1/l` is `log |L(1+1/log Z,ψ)|+O(1)` by Euler products, Chebyshev and partial summation (the changed weights through Z and the tail each cost `O(1)`). The L-value in absolute value is `O(log(2M))` by periodicity and zero complete sum. Deleting the small primes costs `O(log λ)` by Mertens. For `a_l=1−Re ψ(l)∈[0,2]`, use `1−2^(−a_l)≥3a_l/8`. Independence gives

    E 2^(−Σ_{l∈D}a_l) ≤ exp(−(3/8) Σ_P d_l a_l) ≤ L^(−3/8+o(1)).

Markov and `φ(M)≤4L^.03` prove the assertion since `−3/8+(log 2)/3+.03<−.10`. The size tail is even smaller (§8).

At good D every unit class mod M contains `(1+o(1)) 2^|D|/φ(M)` subset products. Indeed each nonprincipal normalized Fourier coefficient has absolute value

    ∏_{l∈D} |(1+ψ(l))/2| ≤ exp(−Σ_{l∈D}a_l/4) ≤ L^(−1/12),

and `φ(M)L^(−1/12)=o(1)`. Also `|D|≥λ/6` by any one nonprincipal character. Thus in the class `−N` choose deterministically `J=⌊L^.07⌋` distinct products W greater than 1, since `(log 2)/6−.03>.07`. Call this set U; it depends only on D and `n mod M`. All W divide N and are `≤Z^(4λ)=H^.004`.

### 7.2. Three distinct primes on one shifted integer

At each good D and class put `I_{b,W}=1[b|nT+W]`. For each b these are **disjoint** events across W since `W<b`, each of probability `1/b` in the model. Distinct b are independent. Write

    X_W = Σ_{b<b'<b'' in B₀} I_{b,W} I_{b',W} I_{b'',W},
    X = Σ_{W∈U} X_W,    μ = E X = J Σ_{b<b'<b'' in B₀} 1/(bb'b'').    (18)

Siegel–Walfisz and partial summation give `σ=Σ_{B₀} 1/b ∼ log(3/2)/φ(T)`, uniformly, since `T≤L^.01` and removing primes dividing K costs `O_C(L H^(−.02))`. Thus `μ∼J σ³/6≫L^.04` (repeats cost `O(J H^(−.02) σ²)`). In the variance different W have nonpositive covariance and at a single W disjoint triples of primes have zero covariance. Overlapping triples cost `O(σ³+σ⁴+σ⁵)` per W, giving `Var X≪μ`. Since each `m` may far exceed H, a bounded number of primes per W **does not** follow from its size. We handle this explicitly next.

## 8. Transfer on an arbitrarily shifted progression

The following bookkeeping also explains why the height of the interval is unrestricted. In the actual progression write `n=n₀+K j`, j in H consecutive integers. For `p≥H^.9` primality implies no prime `≤Z` divides n. We only need an upper bound on failures subject to this roughness. Integers with `|D|>4λ` cost at most

    H (Σ_P 1/l)^h/h! + O(H^.005) ≤ H L^(−1.5)

for large H, with `h=⌊4λ⌋`, by summing the simultaneous divisibilities over subsets of size h (each modulus `≤Z^h`, one class). For the rest we may prescribe the exact D.

**Transfer rule.** For each unit value `n≡a mod M` compatible with the progression and each `|D|≤4λ` take a nonnegative function f of the residues at B₀. We use only 1, 0, `(X−μ)²` and the centered square for Y below. Each expands into monomials on at most twelve distinct b, each specifying one class per b, with sum of absolute coefficients at most `L^O(1)` **per fixed set of b's**, and model expectation at most `O(L²)`. Indeed the only extra choices are boundedly many orderings and at most two W's; inconsistent constraints vanish. For these functions the sum over rough n, using its own a,D, is at most

    ≪_C (H λ²/L) max_a E_{D,B₀} f(a,D) + O_C(H L^(−5)),              (19)

setting f to zero for larger D. Here the expectation uses §7's model.

To prove this fix a,D. The class a costs one j residue modulo `M'=M/(M,K)`. Require `l|N` at l in D, already excluding `l|n`. At each other prime `l≤Z, l∤KM`, exclude `n≡0` and also `N≡0` if `l∈P`. These are respectively one or two distinct j residues. Use the even Bonferroni upper truncation at `2⌈10λ⌉` for this combined exclusion, multiplied by f **before** expanding f. Every CRT count is its density times H with error at most 1. The moduli are at most

    M' Z^(24λ+2) H^.36 ≤ H^.39.

Per modulus there are only `L^O(1)` weighted choices: a, the partition of at most `24λ+2` small primes between D and the truncation, at most two forbidden residues per such prime, and the indicated monomials on the distinctly larger primes. Hence the total counting error is `H^(.39+o(1))`.

In the density term B₀ contributes its independent expectation. The truncated exclusion product differs from the full product by at most `(2λ+O(1))^j/j!≤L^(−24)` with `j=2⌈10λ⌉+1`, by Mertens and the next Bonferroni term. In using this estimate the functions here have expectation `O(L²)` or smaller. Summing the base weights `1/(M'∏_{l∈D}l)` over a,D costs `≤∏_P(1+1/l)≪L`. The full product exactly gives the law of D in §7 times the common roughness density `∏_{l≤Z,l∤KM}(1−1/l)`: conditioning a unit residue gives probability `1/(l−1)` for `l|N`. This density is `≪_C λ²/L` by Mertens and `KM/φ(KM)≪_C λ`. This proves (19).

**Counting distinct W.** To avoid a multiplicity loss in arbitrary intervals put

    Y = Σ_{W∈U} X_W².

In the model `E Y≪μ` and `Var Y≪μ`. Indeed `E X_W^j≪σ³` for `1≤j≤4` by expanding into sums over 3 to 12 distinct primes, since `σ≪1`. Different W give nonpositive covariance also for squares, term by term: overlapping prime sets give incompatible classes.

Apply (19) to the indicator of failure of (17), and on the good portion to `(X−μ)²` and `(Y−E Y)²` separately. Together with the large-D estimate, except for `O_C(H λ² L^(−1−.04))` prime members at the given T,u,d, we have good D, `X≥μ/2` and `Y≤E Y+μ`. Thus Cauchy gives `#{W:X_W>0}≥X²/Y≫μ`. We can discard all n with `b²|nT+W` at even one `1≤W≤H^.004`, `b∈B₀`: since `(b,KT)=1`, this costs `O(H^.004 (H·H^(−.02)+H^.03))` per T,u,d by ordinary progression counting. Thus §6.1 applies at each selected W. The union over at most `L^.025` triples T,u,d (use `d≤√u`) costs `O_C(H λ² L^(−1.015))`; thus the variance bound sets the saving. Removing `p<H^.9` still leaves `O_C(H/L^1.01)` exceptions.

Finally for K=1 put `V=L^(1/300)`. Choose an integer `d≡1 mod 6` in `[.9V,V]` and take the primes `c≡3 mod 4` in `[V/3,V/2]`, omitting any dividing d. Their number J₀ is `≫V/λ` by fixed-AP PNT and their product is `H^o(1)`. For prime inputs `p≡1 (4)`, `p≥H^.9`, having no negative `u=d²c` requires `p` square modulo each such c by reciprocity. CRT bounds this exceptional count by `H·2^(−J₀)+H^o(1)`. The two choices of T in §6 are admissible since `3∤u`, and (14) gives the assertions about location. ∎

**What is missing at a prescribed prime (Assessment).** The b's serve only the mixed-source requirement; (15) itself uses just one divisor W and need not bound it by `√p/4`. Indeed for any admissible T,u below p, using `4uT` in place of `4u²T` when not imposing `u|F`, ordinary ES failure would require a nonprincipal ψ modulo `4uT` with `Σ_{l|N}(1−Re ψ(l))≤4 log φ(4uT)` over **all distinct prime divisors** of N, by the same Fourier calculation. Increasing the supply of source factorizations does not preclude this: a single `pT+u` could even be prime. A pointwise test beyond the proof is to reserve one *large* divisor `d|N` and use divisors of `N/d` only for the residual class `−N/d mod M` (`d` here independent of the square in (16)), with product bound `√p/(4d)` if retaining activation. At fixed T,u the available products need not cover that class, and the proof's conditioning on their exact set is a count over other inputs, not a way to control the missing large factor here. Neither the two-sided conclusion nor the step-K theorem entails ES at all large primes.

## 9. Largest-denominator spectrum (R2 corollary; PROVED relative to §§6–8, same inputs)

This follows from the uniform prescribed Rosati pairs and the height identity in §6 (Liu II (2.4), Liu I Lemma 2.1). Fix `0<a≤b<∞` and take H sufficiently large depending on a,b. Among primes `p≡1 (4)` in any H consecutive positive integers, except for `O_b(H/L^1.01)` of them, **simultaneously for every `τ∈[a,b]`**, on each side of τ there are `≫ L^.04` distinct values `4z/p²` with

    |4z/p²−τ| ≍_b L^(−.01),      L=log H,

where z is the **largest denominator** of a Type II solution. Both complementary factors in (16) may still be proper, with the signed short-packet orientation available.

Indeed re-run the final CRT choice in §8 with `V=(L^.01/(b+2))^(1/3)` and d **prime** `1 mod 6` in `[.9V,V]` by fixed-AP PNT. The exceptional count has the same order, with implied constant depending at most on b. This gives one negative `u=d²c≍_b L^.01`, `u≤L^.01/(2(b+2))`. Each of `[τu−13,τu−1]` and `[τu+1,τu+13]` lies in `[1,L^.01]` for large H and contains three consecutive multiples of four. Each of the two large odd primes c,d rules out at most one, so select an admissible T on each side. All these T are covered at once by §6. The chosen products `W>1` in §7.1 exceed `L^10>u`, so `z=pTW F` beats both other denominators in (15) (also `pT>u`). At fixed T,u the W's give distinct values

    4z/p²=(m+1)/p=T/u+(W+u)/(pu)=T/u+o(1/u)

by (14) and `p≥H^.9`. This preserves both sides and the claimed distances, without taking any union over τ. ∎

**Resolution.** On each side the selected `≫L^.04` values cluster within `O(H^.004/(pu))` of **one** ET ratio `c/b=T/u`. At resolution `≍_b L^(−.01)` we supply one such ratio per side, not that many separated points. The distance display describes these chosen solutions; it is not a lower bound for gaps or the distance to the nearest solution. The location is an immediate corollary of the ET dictionary and prescribed-pair result, with no independent priority claim.

# FREEDOM — negative dividends, small-diagonal reachability and tangent supply

## §0

Result: From a signed start `r<4q`, payment by product-divisor resets **ending at `m≤√p/(48q)`** is equivalent to existence of a Type II packet there (one rebound suffices); separately every large prime `p≡1 (4)` has `≫ p^(1/4+η)/M` signed sites (5) with `M|Q`.

Label: PROVED (elementary except activation relative to [REM](../z121/REM.md) §4, hence [UNWIND](../z120/UNWIND.md) §9; §2 hub also Burgess, applications to the REM plants relative to REM §§7–7.1; §3 relative to Weil's multiplicative character bound, second derivative and Erdős–Turán; §4 same-line limit elementary, simultaneous choices relative additionally to Dirichlet GRH (Lean-checked, unrefereed per [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2) and PNT, unpaid fixed-menu variant relative to REM §3's inputs; §5 elementary including the divisor bound and Mertens, final bridge Assessment). Numerical example by trial division and substitution.

Scope: §2 also gives the equivalence with **endpoint restricted to `m≤√p/(144ℓ)`** for hard p and starts with `q≤√p/(144ℓ)` via the hub. No converse for unrestricted endpoints. Both REM §7 plants pay via one uphill rebound. In §§3–5 `0<η<1/40`, odd `1≤M≤p^(η²/1000)`. Tangent steps are unconstrained fresh resets, **not** product-divisor moves; the drop count concerns the arrangement of the sites, not accessibility. A direct payment at `m|qQ`, `m>p^(1/4+η+ε)` from a tangent site (4)–(5) requires a split across both diagonals and `m>p^(1−ε)` outside a density-zero set (§5). The planted payments use the old soluble digit. No universal payment, ES proof or disproof.

Review: cross-model [Opus R1](../../data/z122/xreview/REVIEW_FREEDOM_OPUS.md) (`c25699679`, reviewed `f658207fc`, ACCEPT-WITH-FIXES, F1–5 applied). §§1–5 algebra, counting and example; §3 analytic supply at exponent level only. Activation and REM plants taken as cited; §5 final Assessment not reviewed.

Triage: BARRIER-SCOPED (same-line completion and large one-factor exits) / scoped positive construction

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The signed source and the selected diagonals have Jacobi sign −1. A unit at a square cannot have that sign.|
|F2 numerator eight|The decoder is for four, not an even multiplier: e.g. the example pays with multiplier 3. No implication at 241 or 131.|
|F3 composite zeros|The twist uses a prime field. The elementary bridge does not create a paying packet at 4545.|
|F4 restricted zeros|All Type II packets at a selected diagonal are allowed. The tangent line alone is much narrower and is proved insufficient in §4. No assertion of ★ at its 14 prime zeros, nor of a fixed line at 3361.|

Notation is local: in §2 H is the lifted W and D its defect, in §3 A,B are shift ranges in the analytic proof, in §4 D is a product of primes, and in §5 L is an exit threshold, A,B split factors and D a determinant gap.

Screening: p stays fixed in every supply or move. Averages over p only bound a restricted method from above. Neither signs nor counts of approaches are treated as divisor occurrence. The residual moving class and the source of each new factorization are explicit below.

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

# FIVE — paying beyond a moving inverse-price-five lock

## §0

Result: A classical Type II payment (4) changes direct level while retaining the second integral denominator `5px` of an inverse-price-five lift. Under §1's residual hypotheses this retention is impossible at `y=3` in (1), with no asymptotic cutoff. Subject to Schinzel H, for any fixed positive N the family contains infinitely many primes `p≡1 mod N` in the all-one residual branch with **only** `5p+1` active through price five. For all sufficiently large a in the supplied set (including §4's fresh-prime congruences), the starting lift attains the unrestricted minimum `y≍p^(1/6)` at its own direct level.

Extension (§5, same conditional supply): For each fixed `j≥1` there are `2^(2j−1)` isolated exact debt-three starts on `5p+1` (one per indicated divisor, `q=1`). Separately, at the largest prime divisor of Z there are `2^(2j−1)` strict whole-debt transfers, ending in (4). Both counts can exceed any prescribed number. No other primitive shift through an arbitrary fixed price ceiling `J≥5` is active.

Label: §§1–2 PROVED elementary, including (4) whenever the parameters there are integral. The lock arguments in §§4–5 for sufficiently large a on the specified progressions with the required prime factors are elementary; §5 item 3 uses [ISLAND](ISLAND.md) §§1–3 at `29e9cc658`. Only the simultaneous prime supply in §§3–5 is CONDITIONAL on Schinzel's hypothesis H for finite lists of integral univariate polynomials (also reciprocity, CRT, Hensel and Dirichlet).

Scope: Each fixed family has density zero among primes (`O_{s,z}(X^(1/6))` values through X by degree, versus Chebyshev's lower bound). The growing m is outside the small-m isolation range (§3). In §5 the fixed small starts are isolated against sharing a rational denominator up to debt `p^.24`; the divisibility `3Z|U` crediting all their debts is imposed by CRT. The payment holds independently of the chain. No growth rate for the counts with p, no bound on a minimum over levels, no coverage beyond (3) or general proof of ES. Internal comparison only.

Review: Seven internal hostile cross-lab Opus ACCEPT-WITH-FIXES reports; changes since the reviewed pins not re-reviewed. No priority check or verification of a simultaneous prime tuple for either full list.

* At `19688fb61`, [A](../../data/z132/xreview/REVIEW_FIVE_OPUS.md) `8d4ae0f6e`, [B](../../data/z132/xreview/REVIEW_FIVE_OPUSB.md) `082e88a56`, [C](../../data/z132/xreview/REVIEW_FIVE_OPUSC.md) `9a116af1e`, [D](../../data/z132/xreview/REVIEW_FIVE_OPUSD.md) `843c535f7` checked §§1–4 by hand, including both directions of (2), admissibility, irreducibility and the lock. All tested the criterion, payment and locks on samples; B,C also replayed CRT and field reductions, D compared classical exits. Sample scopes and residual examples without the full prime list: A §2, B §2, C §0, D §3 of those reports.
* At `df7bb0aa9`, [E](../../data/z132/xreview/REVIEW_FIVE_OPUSE.md) `0be07809e`, [F](../../data/z132/xreview/REVIEW_FIVE_OPUSF.md) `4e50c9f9d`, [G](../../data/z132/xreview/REVIEW_FIVE_OPUSG.md) `8c502aae1` checked the §5 extension, including the modified §§3–4 arguments, links and ISLAND hypotheses, not a new audit of the ISLAND proof. All replayed local preparation at `J=5,j=1`; E also tested the criterion and lock budget, F the field and monomials, G the credit counts and separate ISLAND examples. No numerical test of the full fresh-prime exclusions.
* ISLAND's own [A](../../data/z132/xreview/REVIEW_ISLAND_OPUS.md) `db6efbb38` and [B](../../data/z132/xreview/REVIEW_ISLAND_OPUSB.md) `b877721ed` checked §§1–3 by hand at `0cb4014ca` (Opus ACCEPT-WITH-FIXES, later clarifications). For the comparison use [PUSH](PUSH.md) `3aa5beb8f`.

Triage: NULL for STATUS (conditional prime family, partial transfer).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|An odd unit square cannot admit the negative factor `m≡11 mod 20` of `5p+1`: its Jacobi sign is `(−5/m)=−1`.|
|F2 numerator eight|The payment uses `4G(d−z)−p=(M+1)/5`, with no replacement of 4 by 8. No prediction for 131,241.|
|F3 composites|Only the displayed identity is applied to general parameters. The residual branch and minimum claim concern primes. No claim at 4545.|
|F4 restricted|The result concerns a subfamily of Type II, not a claim of success on any prescribed line for arbitrary primes such as 409,2521,3361.|

The paid divisor is supplied by coupled equations, not by shortness or an averaged count. The family can approach 1 modulo every fixed modulus, but employs a polynomial parameterization in a new variable, not a polynomial menu in p. The pointwise B2 problem outside this locus is untouched.

## 1. Which retaining test?

As in [z127 WILD §2](../z127/WILD.md) take p prime in the six Mordell classes `{1,121,169,289,361,529} mod 840` (in particular `p≡1 mod 24`), `p≡1 mod 5`, with `5p+1=md`, `m≡11 mod 20`, all prime factors of `(5p+1)/6` equal to 1 modulo 5. Since m is odd and `m≡1 mod 5`, it cannot use the single factor 3, so `m|(5p+1)/6`. Since `(5p+1)/6≡1 mod 4`, we get `d=6W`, `W≡11 mod 20`, `d≡6 mod 20`. Take a positive odd y, `y≡±3 mod 10`, `Y=y²<m`, and put

    G=(m+Y)/20,   x=Gd,   k=4x−p=(1+dY)/5,   C=5x,   n=4C−1.

This is the [PUSH §1](PUSH.md) full-credit lift (`3aa5beb8f`). Indeed `0<k<p` since `d(m−Y)>2`, and

    4/p = 1/x + 1/(pC) + Y/(5pG).                                  (1)

We test **all** completions retaining `pC`, with no demand to retain x or the other factors. This starts from [z131 SMALL §1](../z131/SMALL.md), without a squarefree normalization. In particular we allow a new direct level much smaller than the old one.

**Criterion.** There is such a completion iff there are positive integers `M≡14 mod 20`, B with

    L=5Y−4MB,    J₀=dL−5M>0,     5GJ₀=B(dY−M),     M | d(25G−B).   (2)

In particular `M<5Y/(4B)`, so **none at y=3**. One has the factorization `J₀(5GL−YB)=(2MB)²`. The changed direct level is `(M+1)/5`.

**Proof.** The remainder `n/(pC)` is reduced (`n=5p+dY`, `p∤dY`). Splitting a reduced `n/Q` into two unit fractions is equivalent to `ab|Q, n|a+b`: divide the two denominators by their gcd and use coprimality; conversely take `Q(a+b)/(an), Q(a+b)/(bn)`. Here `a+b≤C+1<n` if `ab|C`, and `p∤C`. Thus, as in SMALL, we need `r t|C, n|p t+r`. Equivalently we need

    R′ | C²,       n | p+4R′.

Indeed write `R′/C=r/t` in lowest terms, so `rt|C` and `4C≡1 mod n`. The payment uses `k′=(p+4R′)/n≡3 mod 4`, `x′=(p+k′)/4=C k′−R′`, since `4/p−1/x′−1/(pC)=R′/(p C x′)` and `R′|C²`.

Set `R₀=Gd²Y`, so `n k=p+4R₀`. We must have `R′<R₀`: otherwise `dY t−5r≤0` is a multiple of n. Strict negativity would give `5r>n` hence `r=C, t=1`, and the only possible multiple is `−n`, requiring `dY=C+1`, false modulo d. Equality would give `R′=R₀` and `Y|25G`, hence `Y|m` since `5∤y` and `m=20G−Y`. This is impossible since every divisor of m is 1 mod 5, whereas `Y≡4 mod 5`.

Consequently

    Δ=(R₀−R′)/n=(k−k′)/4>0,    M=5k′−1=dY−20Δ,
    R′=GdM+Δ,               B=25G Δ/R′=25G−(M/d)(C²/R′).

B is integral: `20R′≡−M mod d` implies `d|M(C²/R′)`. Clearing denominators from `(25G−B)Δ=GdMB` gives (2). Conversely (2) gives `Δ=(dY−M)/20` integral by the residues, positive since `d>5/4` and `M<5Y/4`; the same algebra gives `R′=R₀−nΔ=GdM+Δ>0` and `C²/R′=d(25G−B)/M` integral. This verifies the converse. The factorization follows by multiplying out (2). ∎

## 2. A moving solution of the test

In (2) try `L=5, B=5s z`. Then `Y=1+4M s z`; taking `J₀=20s z²` gives the following identities, now using s,z and a as free positive integers:

    M=a(1+a s z),   y=1+2a s z,   Y=y²=1+4M s z,
    d=M+4s z²,      U=(M d+z)/5,  G=sU,   m=20G−Y,    p=(md−1)/5.    (3)

Whenever `U,p,e=(M+1)/5` are integral, the new x is `G(d−z)` at level e, with

    4/p = 1/[G(d−z)] + 1/(5px) + 1/[p s d(d−z)].                    (4)

Indeed `4G(d−z)−p=e` and `5de−(d−z)=5G/s`. This direct check does not require the prime hypotheses of §1. Here `Δ=zG`, `C²/R′=5s d²`. This specializes the classical Type II equations (see the normalized prices in §5); the point is the placement of the payment, not a new parametrization of Type II. The denominator `5px` is unchanged from (1), and the two other slots are refitted together. In particular the first new denominator differs from x by a growing amount as a grows. The restriction (3), not a general way of obtaining (2) from the starting data, is essential to this construction.

## 3. Prime residual branch

**Theorem (conditional as in §0).** Given any fixed positive integer N, there are fixed `s>100` prime, `z>0` and a progression of a (including the fresh-prime conditions of §4) such that infinitely many a in it give simultaneous primes in (5) below and

    p≡1 mod lcm(N,840),      m,W=d/6 both 11 mod 20,      U.

For all sufficiently large a in the supplied set, among all positive shifts `b p+c` of price `bc≤5`, only `5p+1` is active, i.e. has a divisor of Legendre sign −1 at p. The lifts in (1) satisfy §1, even `(G,y)=1`, and their minimum debt at k is y (§4). Constants in sizes below may depend on s,z:

    m,G,U ≍ y⁴,    d,e ≍ y²,    k ≍ y⁴,    p ≍ y⁶.

The Type II payment (4) uses `e≍p^(1/3)`, not the original `k≍p^(2/3)`. Here `m≍p^(2/3)` lies outside both PUSH's `m≤p^.124` and ISLAND §1 (2), `m⁵ U_max⁴≤p y²/10000` for debt bound `U_max≥y`. We write `U_max` for ISLAND's U, distinct from (3)'s U.

**Prime list.** In addition to the four primes above, require all eight values

    (p+i)/(i+1)   (1≤i≤5),          (ip+1)/(i+1)   (2≤i≤4)            (5)

prime. All twelve primes exceed 5 for large a. Since 2,3,5 are positive at p, all factors of the shifts in (5) are positive: the whole shift has positive symbol and the removed factors do too. This also handles `2p+2`. In contrast m and W have negative symbol by reciprocity. Thus the price is exactly five; the shift `5p+1` itself has just the prescribed residual factorization `6mW`. The sizes and `Y<m` follow from (3); y is 1 modulo s, and `U>y` for large a.

**Local preparation.** At all primes through 100 and those dividing N, fix s,z,a to sufficient finite precision at the following local values. In each case `p=1` locally, all required prime values are units, and we ensure the stated residue conditions on m,W and the integrality of e. Write `R=4s z, Q=R z` for this and the following sections.

* Outside 2,3,5 take `s=1/72, z=0, a=6`. Thus `d=M=6, U=36/5, y=1, m=1`.
* At 3 take `s=1/100,z=−5,a=10`. Then `y=0,M=5,d=6,U=5,m=1`.
* At 5 take `z=1,d=6,M=6−4s`, with `2s(31−20s)=1` and `s≡3 mod 5`. This is a simple Hensel root with `s≡3 mod 25`; hence `U=(37−24s)/5` is a unit. Here `m=4s(Md+1)−1−4Ms=1`. Take a square root y of `1+4Ms≡4 mod 5`, and `a=(y−1)/(2s)` so (3) holds.
* At 2 take `z=1,d=2,M=2−4s`, with `s(3−4s)=1`, a simple odd Hensel root. Here `m=4s(3−4s)−1=3`, `U=(2M+1)/5` is odd, and `W=1/3≡3 mod 4`. Take an odd square root y of `1+4Ms≡1 mod 8`, and again `a=(y−1)/(2s)`.

All prescribed s are units. Thus a prime `s>100` not dividing N and positive z satisfying these prescriptions exist by CRT and Dirichlet. Keep them fixed. Restrict a to the given progression, with modulus supported on exactly the listed primes. Since the only constant denominators of the prime list divide products of 2,3,5, taking sufficiently many digits makes these polynomials integral in the progression variable (expand at the representative). The total degree of the list in a is `6+4+2+4+8·6=64`. At any remaining prime no listed polynomial vanishes identically: this follows from leading coefficients if `s z` is a unit; otherwise d reduces to a, `5U` to `a²+z`, m to `4s a²−1` when `z=0` or `−1` when `s=0`, and `5p` to `ma−1`. Every remaining prime exceeds `100>64`, so the product has a non-root class. The same argument still applies after imposing any finite set of additional congruences at fresh primes that leave all values units, as in §4.

**Irreducibility.** Put `P=RQ−1, T=(R−1)Q−2`. Transform to Y as polynomial variable. By substitution

    R d = Y+P,    5R² U = Y²+(RQ−2)Y+1,    Q m = Y²+T Y+1,
    5RQ p = (Y+P)(Y²+T Y+1)−RQ.

The first three right sides are irreducible and have negative real roots (for the quadratics exclude rational roots `±1`). For p and (5) the monic cubics after rational scaling have the form

    (Y+P)(Y²+T Y+1)+κ RQ,
    κ=−1, 5i−1 (1≤i≤5), 5/i−1 (2≤i≤4).

Each has a root strictly within `1/4` of each of `−P,−T,0`. Indeed the unperturbed product changes sign between the two endpoints of each interval and has magnitude `>24 RQ` there: use `P−T=Q+1`, `Q≥404`, `T>RQ/2`, and respective lower bounds `(P−1/4)(Q+3/4)/4`, `Q(T/4−2)`, `(P−1/4)(T/4−2)`. The only possible rational roots are at the centers since their denominators divide 3 (RQ is a multiple of 4). At the centers the values are respectively `κRQ`, `P−T+κRQ`, `P+κRQ`, all nonzero. This proves irreducibility over the rationals. A negative real conjugate of Y shows that Y cannot be a square in its root field. Adjoining its square root doubles the degree, proving irreducibility after substituting `Y=y²` and hence after either nonconstant affine substitution for y. All leading coefficients are positive. No two polynomials are proportional: compare degrees, the different middle coefficients of the monic quadratics in Y, and the different cubic constants κ.

After §4's further residue choices, apply Schinzel H to this list in the progression variable. This proves the claimed supply.

## 4. Lock at the actual starting x

For any direct lift at k with coefficient `F|x` and positive root u, set `A=(u,x/F)`, debt `h=u/A`, credit `FA` and `V=x/(FA)`. Then for `δ=0` (II) or `δ=1` (I) one needs

    k | V+p^δ A h².                                                  (6)

This is immediate from `4x≡p mod k` in `k|p+4Fu²` or `k|1+4Fu²`. Our II lift `F=G,u=dy` has `A=d,V=1`, credit x and debt y. We will exclude all `h<y`, with **no** credit bound. In particular there is no ES solution retaining x: splitting `k/(px)` by the two-divisor criterion forces (6) at `h=1`.

To exclude rivals, eliminate `F=x/(AV)` and allow every `AV|x`, without requiring A to be the exact gcd. At the promised prime values, `x=6s W U` is squarefree with those five prime factors distinct for large a (`s>100` is prime and `U≫W²`). All possible (6) use

    A=a₀ W^b U^c,    V=v₀ W^f U^g,    a₀ v₀|6s,   b+f,c+g≤1

with nonnegative exponents. The list is fixed independently of a. Use D as a variable for d, put `Y_*(D)=1+R(D−Q)`, so `Y=Y_*(d)`, `5k=dY_*(d)+1`. Work in the quadratic field with defining equation

    D Y_*(D)+1=0,      W=D/6,     U=(Q−1−D)/(5R).

Indeed the expression for U is `(D(D−Q)+z)/5` reduced by that equation. The discriminant `(RQ−1)²−4R` is strictly between consecutive squares. Both roots are positive, with the larger `D₊∈(Q−1/2,Q)` by substitution. All monomials in D and U here are nonzero. Reduce

    −(v₀/a₀) 6^(b−f) (4s)^(-δ) D^(f−b−δ) U^(g−c−δ)                 (7)

to `l(D)`, affine rational. Since `p≡4s d U mod k`, clearing a fixed common denominator gives `k|B₀(h²−l(d))` with fixed positive integer `B₀` large enough to clear the polynomial division too: after multiplying (7) back by its original denominator `A(4s d U)^δ` the identity holds modulo `D Y_*(D)+1`; at specialization the multiplier is a unit modulo k because `(k,x)=1`. We do **not** cancel `B₀`, whose fixed primes may divide k. As `h²≤Y=O(d)` and `k≫d²`, this forces `h²=l(d)` for large a.

As a polynomial in a, `l(d)` is affine in `y²`. If it is genuinely quadratic with nonzero discriminant, use one additional congruence on a at a fresh large prime per such entry. It takes nonsquare values in `ℓ/2+O(1)` classes at every sufficiently large prime ℓ, by completing the square and counting `(u−v)(u+v)=const≠0`. This leaves room to avoid the ≤64 forbidden classes of §3. Choose primes outside the support of the fixed parameters, denominators and nonzero discriminants, before applying Schinzel H.

The remaining cases are constants and rational multiples of `Y_*(d)`. A nonsquare rational constant or such a constant times `y²` is impossible already over the rationals. A positive constant square or a positive rational square times `Y_*(d)` would force `D^i U^j` rational with `|i|,|j|≤2`, using `Y_*(D)=−1/D`. This requires `i=j=0`: with subscripts denoting the two roots,

    1<|U₋/U₊|<2(Q−1),       D₊/D₋=R D₊²>4(Q−1)².

Indeed `D₋=1/(R D₊)` and the bound on `D₊` gives the inequalities for U. The absolute conjugate ratios therefore cannot cancel. For a constant the sign in (7) now rules it out. For a multiple of `Y_*` the D exponent in (7) must be `−1` and the U exponent zero:

* II requires `b=1,f=c=g=0`. The multiplier of `Y_*` is `6v₀/a₀`. As `6s` is squarefree this cannot be a rational square strictly below 1 (no negative even valuation is possible).
* I requires `b=f=c=0,g=1`. The multiplier is `v₀/(4s a₀)`. Its 2-adic valuation is negative, so with y odd it cannot give an **integral** square. Oddness matters: `a₀=1,v₀=s` and `a₀=s,v₀=1` yield the rational squares `1/4` and `1/(4s²)` respectively.

Thus no rival has `h<y`. ∎

This is not a statement that all occurrences of the price-five factorization satisfy (3), nor does it give a general descent from debt three. Even on this family (4) uses the growing y, not that smallest available formal debt.

## 5. Many simultaneous arrivals and a common paid exit

This version adds a strict transfer from **three** to one, not just the retained-slot payment from a large debt. Compare [PUSH](PUSH.md) §§5–6 at `3aa5beb8f`: its §§5.2–3 populations already have an elementary exit and do not reach the all-one residual branch, even before §6's separate payment at a prime `19 mod 20`. Here we use [ISLAND](ISLAND.md) §§1–3 at `29e9cc658` for rigidity in this residual case, not its §4 supply comparisons.

**Theorem (conditional supply as in §0).** Fix positive integers `N,j` and `J≥5`. Write `D_*=16+6·#{(b,c) in (8)}` (`64` at `J=5`). We can choose a product Z of `2j` distinct primes `11 mod 20`, all greater than `max(100,D_*,5J)` and than every prime of N, the largest `μ_*` satisfying `μ_* > (3Z/μ_*)²`. We can choose fixed positive z and a prime s greater than all these primes and `1000 J³` so that, on a progression including the modified §4 congruences, infinitely many a give primes `p≡1 mod lcm(N,840)` of shape (3) with all the following properties. Here and below we take a sufficiently large in the supplied set.

1. `5p+1=6Z W₀ m` with `W₀,m` primes `11 mod 20`, `d=6Z W₀`, `U=3Z U₀` with `U₀` prime. The **only** active primitive positive shift `b p+c`, `bc≤J`, is `5p+1`. Neither type in [TRYHARD §2 NF1](../z113/TRYHARD.md) pays through that price, allowing nonprimitive pairs too.
2. The lift with large m in (1) still has exact minimum `y≍p^(1/6)` at k. Retain `5px` to pay at e by (4), now with a Type II lift of gcd **U**, credit `5sU`, debt one.
3. For each divisor `μ≡11 mod 20` of Z (there are `2^(2j−1)`) and each

       q | Z/μ,     3q<√μ,

   take (1) with μ in place of m, `d_μ=(5p+1)/μ` and `3q` in place of y. These are distinct direct levels, at each of which `3q` is the unrestricted minimum and the full-credit lift has gcd `d_μ`. Each triple is isolated in the graph of ISLAND at debt bound `U_max=p^.24`: no different vertex at that bound shares even one rational denominator with it. Neither integral denominator admits any ES completion. Exactly `q=1` gives debt three, once per μ. But **every** selected `3q` divides U. At `μ=μ_*` all `2^(2j−1)` choices of q are allowed. Ordering just these debts decreasingly through three gives `2^(2j−1)−1` strict moves, then one more into (4), for `2^(2j−1)` total. Each preceding debt divides even the next gcd.

These are two different links into (4). The growing-debt lock at m and its neighbor (4) share `5px` within the same bound, but `y>1` is coprime to the new credit `5sU`. Conversely the isolated starts use fixed μ and bounded debts as p grows. Their credit links are not shared-denominator moves: we impose `3Z|U` in the local preparation, so all their debts are credited by construction. The identity (4) pays independently of any chain. No chain between different μ is asserted, and there is no claimed growth rate for j or J with p.

**Changing §3.** Enlarge N to be divisible by 840, all integers `≤2J` and every `4bc` with `bc≤J`. For every prime `≤2J` we thus have positive sign at p. Replace (5) by the list of primes

       (bp+c)/(b+c)   for (b,c)=1,  bc≤J,  (b,c)≠(5,1).             (8)

These give the stipulated inactivity as before: the whole shift has positive sign since c does, and the factors of `b+c` have positive sign. Multiplying a primitive pair by an allowed common factor adds only positive factors. An NF1 payment would require a divisor `f≡−1 mod 4bc` since `p≡1 mod 4bc`; then `(p/f)=(−bc/f)=−1` by reciprocity and the 2 supplement. Here `p∤f` since `p>J`, and each odd prime dividing bc has Jacobi sign +1 at f, as does 2 if `2|bc`. Even a multiple of `(5,1)` cannot pay: if f divides `t(5p+1)` and `f≡−1 mod 20t²`, then f is prime to t and divides `5p+1`, which has no divisor 4 mod 5.

The entire H list is `p,m,W₀=d/(6Z),U₀=U/(3Z)` and (8), **not** W or U or a second copy of (5). Its total degree in a is `D_*`. Choose Z as in the theorem by Dirichlet, so `Z≡1 mod 20`. Prepare §3's local values through `max(100,D_*)` and at primes of the enlarged N, with **one change at 3** and extra prescriptions at Z:

* At 3 take `s=1,z=3,d=6v`, with v a 3-adic unit solving

      v [4s((6v−4s z²)(6v−z)+z)−1] = 1.

  Modulo 3 the bracket is identically `−1`, giving a simple root `v≡−1`. Thus `m=1/v` and `p=1`. With `M=d−4s z²`, choose the square root `y≡1 mod 3` of `1+4s z M`, and `a=(y−1)/(2s z)` integral. Since `3|d,M`, `5U=Md+z≡3 mod 9` and so `U₀` is a unit. Also `W₀` is a unit.
* At each prime `r|Z`, take `s=1,z=r,a=r` to precision at least `r²`. Thus `d≡r mod r²`, `5U≡r mod r²`, so `W₀,U₀` are units. Also `m≡−1, p≡−1/5 mod r`. All (8) are units there since `5c−b` is nonzero and of absolute value smaller than r (choose every `r>5J`).

Choose s by CRT and Dirichlet larger than all the supporting primes and `1000 J³`, and choose positive z by CRT. The integrality and absence of fixed divisors now follow as in §3, using enough precision for all normalized forms: the extra factors in their constant denominators divide products of the prescribed primes, and at every unprescribed prime `ℓ>D_*` none of the polynomials vanishes identically. For (8) the cubic constants κ of §3 become `5c/b−1`, nonzero and of absolute value `≤5J`; take intervals of radius `1/(2J)` at the same three centers. The endpoint lower bounds are now `(P−1)(Q)/(2J)`, `Q(T/(2J)−2)`, `(P−1)(T/(2J)−2)`, all greater than `5J RQ` by the size of s. At `−T` the value `P−T+(5c/b−1)RQ` is nonzero since `|5c/b−1|≥1/J`; at 0 it is `(5c/b)RQ−1≠0`. The rational-root denominator divides b. The same negative-conjugate argument proves all irreducibilities. We keep the original argument for p. The list is pairwise nonproportional: the primitive pairs have distinct `c/b` (all nonzero), and the degrees and two different monic quadratic shapes in Y distinguish the other entries.

**Changing §4.** Now `x=18s Z² W₀ U₀`. For sufficiently large a the primes `W₀,U₀,m,p` have no overlap with `6sZ` and are mutually distinct by their sizes (`m/U₀→60sZ`). In the monomial list use `W₀,U₀` with `a₀v₀|18s Z²`. Thus the constant factor `6^(b−f)` of (7) changes to `(6Z)^(b−f)(3Z)^(c−g)`; the variable powers and conjugate comparison do not change. For each additional nonsquare prescription use a sufficiently large fresh prime exceeding `2D_*+10`, coprime to `szZB₀` and avoiding the exceptional primes of the relevant quadratic as in §4. Avoid also the at most `D_*` forbidden classes there. The only possible positive square multipliers of `Y_*` must still pass the two checks:

* II: `6Z v₀/a₀` has valuations ≥−1 everywhere, since primes of `3Z` occur to exponent two in the budget and once in `6Z`, and the others occur at most once in the budget.
* I: `v₀/(12s Z a₀)` has negative 2-adic valuation since `s,Z` are odd and `v₂(18)=1`.

As before neither gives an integral square strictly below Y. Also `y≡1 mod 3Z`, `s|y−1` and `U₀>y` for large a, so `(G,y)=1`. This completes the application of H and the large-level lock.

**Links.** At `x′=G(d−z)` of (4) take `F=5s, A=U, V=(d−z)/5` in (6). Indeed `5|d−z` by `5U=M d+z`, `M≡−1 mod 5`; `A+V=e d`, `FAV=x′`. The root `u=A` has gcd A with `x′/F`, and `e|A+V` gives the Type II lift; the resulting second denominator is `p F A d=5px`.

For the fixed smaller μ, `3q` is coprime to μ, is odd with square `9 mod 20`, and divides `d_μ=6(Z/μ)W₀m`. ISLAND §1 allows composite μ, and its (2) reads `μ⁵ p^.96≤9q²p/10000`, true eventually with `3q≤p^.24`. This gives the isolated vertices and minima, with the displayed gcd by (1). Their levels are distinct since equality requires equal `q²/μ` and μ is squarefree; they are `≍p`, above k and e eventually. For `μ_*` the size condition holds by construction, and every indicated `3q` divides the same `d_μ` there and the final U. This proves the claims. ∎

**Price of the payment.** In §§3 and 5 put `V=(d−z)/5`, `g=(U,d)` (respectively 1 and `3Z` for large a). From `U+V=e d`, (4) has classical Type II form `pγ+α+β=4αβγδ` with `α=U/g, β=V/g, γ=d/g, δ=5s g²`. Indeed `g|V` and `4·5sUV=p+e`. Thus the shift `dp+U` has price `Ud≍p` before normalization; the coprime NF1 orientation `γp+α` has price `Ud/g²≍p` and divisor `4αγδ−1=20x−1`. Swapping α and β gives price `Vd/g²≍p^(2/3)` since `(β,γ)=(α,γ)=1`. Both grow, consistently with the fixed ceiling J. Neither price is the direct level `e≍p^(1/3)`.

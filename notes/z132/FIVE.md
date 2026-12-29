# FIVE — paying beyond a moving inverse-price-five lock

## §0

Result: There is a family of actual ES payments at a different direct level, retaining the second integral denominator of an inverse-price-five lift. For arbitrarily prescribed `N`, subject to Schinzel H it contains infinitely many primes `p≡1 mod N` in the all-one residual branch with **only** `5p+1` active through price five. The starting lift attains the unrestricted minimum `y≍p^(1/6)` at its own direct level. The same retention is impossible at `y=3`, with no size hypothesis.

Extension (§5): For any fixed count and price ceiling we can have that many isolated, exact debt-three starts and that many strictly decreasing whole-debt transfers on the same shift ending in the same payment (4). It credits **all** the selected small debts at once. No other primitive shift through that ceiling is active.

Label: §§1–2 PROVED (elementary), §§3–5 CONDITIONAL on Schinzel's hypothesis H for finite lists of integral univariate polynomials (also quadratic reciprocity, CRT, Hensel and Dirichlet; §5 uses [ISLAND](ISLAND.md) §§1–3 for isolation).

Scope: Exact retaining test and one family; not all residual factorizations. The parameterization gives triples without H; H is used to get primes with the prescribed factorizations and rigidity. No bound on a minimum over levels or general proof of ES. Internal comparison only.

Review: none.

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

As in [z127 WILD §2](../z127/WILD.md) take a hard prime p, `p≡1 mod 5`, with `5p+1=md`, `m≡11 mod 20`, all prime factors of `(5p+1)/6` equal to 1 modulo 5. Then `d=6W`, `W≡11 mod 20` and `(m,6)=1`. Take a positive odd y, `y≡±3 mod 10`, `Y=y²<m`, and put

    G=(m+Y)/20,   x=Gd,   k=4x−p=(1+dY)/5,   C=5x,   n=4C−1.

This is the [PUSH §1](PUSH.md) full-credit lift. Indeed `0<k<p` since `d(m−Y)>2`, and

    4/p = 1/x + 1/(pC) + Y/(5pG).                                  (1)

We test **all** completions retaining `pC`, with no demand to retain x or the other factors. This starts from [z131 SMALL §1](../z131/SMALL.md), without a squarefree normalization. In particular we allow a new direct level much smaller than the old one.

**Criterion.** There is such a completion iff there are positive integers `M≡14 mod 20`, B with

    L=5Y−4MB,    J=dL−5M>0,     5GJ=B(dY−M),     M | d(25G−B).      (2)

In particular `M<5Y/(4B)`, so **none at y=3**. One has the factorization `J(5GL−YB)=(2MB)²`. The changed direct level is `(M+1)/5`.

**Proof.** The remainder `n/(pC)` is reduced (`n=5p+dY`, `p∤dY`). Splitting a reduced `n/Q` into two unit fractions is equivalent to `ab|Q, n|a+b`: divide the two denominators by their gcd and use coprimality; conversely take `Q(a+b)/(an), Q(a+b)/(bn)`. Here `a+b≤C+1<n` if `ab|C`, and `p∤C`. Thus, as in SMALL, we need `r t|C, n|p t+r`. Equivalently we need

    R′ | C²,       n | p+4R′.

Indeed write `R′/C=r/t` in lowest terms, so `rt|C` and `4C≡1 mod n`. The payment uses `k′=(p+4R′)/n≡3 mod 4`, `x′=(p+k′)/4=C k′−R′`, since `4/p−1/x′−1/(pC)=R′/(p C x′)` and `R′|C²`.

Set `R=Gd²Y`, so `n k=p+4R`. We must have `R′<R`: otherwise `dY t−5r≤0` is a multiple of n. Strict negativity would give `5r>n` hence `r=C, t=1`, and the only possible multiple is `−n`, requiring `dY=C+1`, false modulo d. Equality would give `R′=R` and `Y|25G`, impossible since `5∤y` and every divisor of m is 1 mod 5, whereas `Y≡4 mod 5`.

Consequently

    A=(R−R′)/n=(k−k′)/4>0,    M=5k′−1=dY−20A,
    R′=GdM+A,               B=25G A/R′=25G−(M/d)(C²/R′).

B is integral: `20R′≡−M mod d` implies `d|M(C²/R′)`. Clearing denominators from `(25G−B)A=GdMB` gives (2). Conversely (2) gives `A=(dY−M)/20` integral by the residues, positive since `d>5/4` and `M<5Y/4`; the same algebra gives `R′=R−nA=GdM+A>0` and `C²/R′=d(25G−B)/M` integral. This verifies the converse. The factorization follows by multiplying out (2). ∎

## 2. A moving solution of the test

In (2) try `L=5, B=5s z`. Then `Y=1+4M s z`; taking `J=20s z²` gives the following identities, now using s,z and a as free positive integers:

    M=a(1+a s z),   y=1+2a s z,   Y=y²=1+4M s z,
    d=M+4s z²,      U=(M d+z)/5,  G=sU,   m=20G−Y,    p=(md−1)/5.    (3)

Whenever `U,p,e=(M+1)/5` are integral, the new x is `G(d−z)` at level e, with

    4/p = 1/[G(d−z)] + 1/(5px) + 1/[p s d(d−z)].                    (4)

Indeed `4G(d−z)−p=e` and `5de−(d−z)=5G/s`. This direct check does not require the prime hypotheses of §1. Here `A=zG`, `C²/R′=5s d²`. There is no separate solution planted at an unrelated divisor. The denominator `5px` is unchanged from (1), and the two other slots are refitted together. In particular the first new denominator differs from x by a growing amount as a grows. The restriction (3), not a general way of obtaining (2) from the starting data, is essential to this construction.

## 3. Prime residual branch

**Theorem (conditional as in §0).** Given any fixed N, there are fixed `s>100` prime and `z>0` with infinitely many a giving primes

    p≡1 mod lcm(N,840),      m,W=d/6 both 11 mod 20,      U.

Among all positive shifts `b p+c` with `bc≤5`, only `5p+1` has a negative divisor at p. The lifts in (1) satisfy §1, even `(G,y)=1`, and their minimum debt at k is y (§4). Constants in sizes below may depend on s,z:

    m,G,U ≍ y⁴,    d,e ≍ y²,    k ≍ y⁴,    p ≍ y⁶.

Thus (4) pays on an actual change beyond the small-m lock range of PUSH, not by releasing the old lock at k.

**Prime list.** Require the four primes above and also

    (p+i)/(i+1)   (1≤i≤5),          (ip+1)/(i+1)   (2≤i≤4)            (5)

prime. Since 2,3,5 are positive at p, all factors of the shifts in (5) are positive: the whole shift has positive symbol and the removed factors do too. This also handles `2p+2`. In contrast m and W have negative symbol by reciprocity. Thus the price is exactly five; the shift `5p+1` itself has just the prescribed residual factorization `6mW`. The sizes and `Y<m` follow from (3); y is 1 modulo s, and `U>y` for large a.

**Local preparation.** At all primes through 100 and those dividing N, fix s,z,a to sufficient finite precision at the following local values. In each case `p=1` locally, all required prime values are units, and we ensure the stated residue conditions on m,W and the integrality of e. Write `R=4s z, Q=R z` for this and the following sections (unrelated to R of §1).

* Outside 2,3,5 take `s=1/72, z=0, a=6`. Thus `d=M=6, U=36/5, y=1, m=1`.
* At 3 take `s=1/100,z=−5,a=10`. Then `y=0,M=5,d=6,U=5,m=1`.
* At 5 take `z=1,d=6,M=6−4s`, with `2s(31−20s)=1` and `s≡3 mod 5`. This is a simple Hensel root with `s≡3 mod 25`; hence `U=(37−24s)/5` is a unit. Here `m=4s(Md+1)−1−4Ms=1`. Take a square root y of `1+4Ms≡4 mod 5`, and `a=(y−1)/(2s)` so (3) holds.
* At 2 take `z=1,d=2,M=2−4s`, with `s(3−4s)=1`, a simple odd Hensel root. Here `m=4s(3−4s)−1=3`, `U=(2M+1)/5` is odd, and `W=1/3≡3 mod 4`. Take an odd square root y of `1+4Ms≡1 mod 8`, and again `a=(y−1)/(2s)`.

All prescribed s are units. Positive prime s and positive z satisfying these prescriptions therefore exist by CRT and Dirichlet. Keep them fixed. Restrict a to the given progression, with modulus supported on exactly the listed primes. Since the only constant denominators of the prime list divide products of 2,3,5, taking sufficiently many digits makes these polynomials integral in the progression variable (expand at the representative). The total degree of the list in a is `6+4+2+4+8·6=64`. At any remaining prime no listed polynomial vanishes identically: this follows from leading coefficients if `s z` is a unit; otherwise d reduces to a, `5U` to `a²+z`, m to `4s a²−1` when `z=0` or `−1` when `s=0`, and `5p` to `ma−1`. Thus there is no local obstruction. The same reasoning permits imposing any further finite set of congruences at fresh primes that leave all values units, as in §4.

**Irreducibility.** Put `P=RQ−1, T=(R−1)Q−2`. Transform to Y as polynomial variable. By substitution

    R d = Y+P,    5R² U = Y²+(RQ−2)Y+1,    Q m = Y²+T Y+1,
    5RQ p = (Y+P)(Y²+T Y+1)−RQ.

The first three right sides are irreducible and have negative real roots (for the quadratics exclude rational roots `±1`). For p and (5) the monic cubics after rational scaling have the form

    (Y+P)(Y²+T Y+1)+c RQ,
    c=−1, 5i−1 (1≤i≤5), 5/i−1 (2≤i≤4).

Each has a root strictly within `1/4` of each of `−P,−T,0`. Indeed the unperturbed product changes sign between the two endpoints of each interval and has magnitude `>24 RQ` there: use `P−T=Q+1`, `Q≥404`, `T>RQ/2`, and respective lower bounds `(P−1/4)(Q+3/4)/4`, `Q(T/4−2)`, `(P−1/4)(T/4−2)`. The only possible rational roots are at the centers since their denominators divide 3 (RQ is a multiple of 4). At the centers the values are respectively `cRQ`, `P−T+cRQ`, `P+cRQ`, all nonzero. This proves irreducibility over the rationals. A negative real conjugate of Y shows that Y cannot be a square in its root field. Adjoining its square root doubles the degree, proving irreducibility after substituting `Y=y²` and hence after either nonconstant affine substitution for y. All leading coefficients are positive.

Subject to §4's further residue choices, apply Schinzel H to the list. This proves the claimed supply.

## 4. Lock at the actual starting x

For any direct lift at k of debt h, let the coefficient be F and the root `u=A h`, `A=(u,x/F)`, `x=F A V`. Then for `δ=0` (II) or `δ=1` (I) one needs

    k | V+p^δ A h².                                                  (6)

This is immediate from `4x≡p mod k` in `k|p+4Fu²` or `k|1+4Fu²`. Our II lift `F=G,u=dy` has `A=d,V=1`, credit x and debt y. We will exclude all `h<y`, with **no** credit bound. In particular there is no ES solution retaining x: splitting `k/(px)` by the two-divisor criterion forces (6) at `h=1`.

At the promised prime values, `x=6s W U` with those five prime factors distinct for large a. All possible (6) use

    A=a₀ W^b U^c,    V=v₀ W^f U^g,    a₀ v₀|6s,   b+f,c+g≤1

with nonnegative exponents. The list is fixed independently of a. Use D as a variable for d, put `H(D)=1+R(D−Q)`, so `Y=H(d)`, `5k=dH(d)+1`. Work in the quadratic field with defining equation

    D H(D)+1=0,      W=D/6,     U=(Q−1−D)/(5R).

Indeed the expression for U is `(D(D−Q)+z)/5` reduced by that equation. The discriminant `(RQ−1)²−4R` is strictly between consecutive squares. Both roots are positive, with the larger `D₊∈(Q−1/2,Q)` by substitution. All monomials in D and U here are nonzero. Reduce

    −(v₀/a₀) 6^(b−f) (4s)^(-δ) D^(f−b−δ) U^(g−c−δ)                 (7)

to `l(D)`, affine rational. This is the residue of `h²` required by (6), since `p≡4s d U mod k`. More precisely clearing a fixed common denominator gives `k|B₀(h²−l(d))` with fixed positive integer `B₀` chosen large enough to clear the polynomial division too: after multiplying (7) back by its original denominator `A(4s d U)^δ` the identity holds modulo `D H+1`; at specialization the latter multiplier is a unit modulo k. As `h²≤Y=O(d)` and `k≫d²`, this forces equality for large a.

If `l(d)` as polynomial in a is not a square over the rationals, we can exclude it by one further congruence on a at a fresh large prime, separately for every such entry. For a nonsquare constant or constant times a polynomial square use quadratic reciprocity and Dirichlet to make that constant a nonsquare and avoid roots. A genuinely quadratic polynomial of nonzero discriminant takes nonsquare values in `ℓ/2+O(1)` classes at every sufficiently large prime ℓ, by completing the square and counting `(u−v)(u+v)=const≠0`. This leaves room to avoid the ≤64 forbidden classes of §3. These choices precede the application of H.

It remains to check polynomial squares. A positive constant square, or a positive rational square times `H(d)` (the only nonconstant possibility since d is affine in `y²`), would force `D^i U^j` rational with `|i|,|j|≤2`, using `H(D)=−1/D`. This requires `i=j=0`: with subscripts denoting the two roots,

    1<|U₋/U₊|<2(Q−1),       D₊/D₋=R D₊²>4(Q−1)².

Indeed `D₋=1/(R D₊)` and the bound on `D₊` gives the inequalities for U. The absolute conjugate ratios therefore cannot cancel. For a constant the sign in (7) now rules it out. For a multiple of H the D exponent must be `−1` and the U exponent zero:

* II requires `b=1,f=c=g=0`. The multiplier of H is `6v₀/a₀`. As `6s` is squarefree this cannot be a rational square strictly below 1 (no negative even valuation is possible).
* I requires `b=f=c=0,g=1`. The multiplier is `v₀/(4s a₀)`. Its 2-adic valuation is negative, so with y odd it cannot give an **integral** square.

Thus no rival has `h<y`. ∎

This is not a statement that all occurrences of the price-five factorization satisfy (3), nor does it give a general descent from debt three. Even on this family (4) uses the growing y, not that smallest available formal debt.

## 5. Many simultaneous arrivals and a common paid exit

This version adds a strict transfer from **three** to one, not just the retained-slot payment from a large debt. Compare [PUSH](PUSH.md) §§5–6 at `1a8d3708c` (divisor tower and *separate* exit using a prime `19 mod 20`) and [ISLAND](ISLAND.md) §§1–3 at `0cb4014ca` (rigidity). Use the same hypothesis H as in §3. Only this section changes the primality list.

**Theorem.** Fix any positive integers `N,j` and `J≥5`. We may require infinitely many of the primes `p≡1 mod lcm(N,840)` of the shape (3) with the following simultaneous properties, using fixed s,z, and a fixed product Z of `2j` distinct primes `11 mod 20`, all greater than `max(J,11)`:

1. `5p+1=6Z W₀ m` with `W₀,m` primes `11 mod 20`, `d=6Z W₀`, `U=3Z U₀` with `U₀` prime. The **only** active primitive positive shift `b p+c`, `bc≤J`, is `5p+1`. Neither type in [TRYHARD §2 NF1](../z113/TRYHARD.md) pays through that price, allowing nonprimitive pairs too.
2. The lift with large m in (1) still has exact minimum `y≍p^(1/6)` at k. Retain `5px` to pay at e by (4), now with a Type II lift of gcd **U**, credit `5sU`, debt one.
3. For each divisor `h≡11 mod 20` of Z (there are `2^(2j−1)`) and each

       q | Z/h,     3q<√h,

   take (1) with `m=h, d_h=(5p+1)/h, y_h=3q`. These are distinct direct levels, at each of which `3q` is the unrestricted minimum and the full-credit lift has gcd `d_h`. Each triple is isolated in the graph of ISLAND up through debt `p^.24`. No ES solution can retain either integral denominator there. But **every** `3q` divides U. For the largest prime h of Z all `2^(2j−1)` choices of q are allowed: at this one h we may order all the debts decreasingly through three and end at one with (4), crediting each preceding debt even in the next gcd. Thus there are `2^(2j−1)` strict moves.

These are two different links into (4). Retention from the large level does not mean crediting its debt y, and crediting each isolated small debt does not mean retaining a denominator there. The last direct level is `e≍p^(1/3)`, not a fixed independent easy price. The fixed parameters including j and J do not grow at any claimed rate with p. In particular these isolated starts use bounded h and bounded debts as p tends to infinity for a fixed tower. The **separate** growing-debt lock at m is not isolated: it has the explicit neighbor (4).

**Changing §3.** Enlarge N to be divisible by 840, all integers `≤2J` and every `4bc` with `bc≤J`. For every prime `≤2J` we thus have positive sign at p. Replace (5) by the list of primes

       (bp+c)/(b+c)   for (b,c)=1,  bc≤J,  (b,c)≠(5,1).             (8)

These give the stipulated inactivity as before: the whole shift has positive sign since c does, and the factors of `b+c` have positive sign. Multiplying a primitive pair by an allowed common factor adds only positive factors. An NF1 payment would require a divisor `f≡−1 mod 4bc` since `p≡1 mod 4bc`; then `(p/f)=(−bc/f)=−1` by reciprocity and the 2 supplement. Here `p∤f` since `p>J`, and each odd prime dividing bc has Jacobi sign +1 at f, as does 2 if `2|bc`. Even a multiple of `(5,1)` cannot pay: if f divides `t(5p+1)` and `f≡−1 mod 20t²`, then f is prime to t and divides `5p+1`, which has no divisor 4 mod 5.

Let `D_*` be the total degree of the new list in a, including `p,m,W₀,U₀`. Prepare §3's local values through `max(100,D_*)` and at primes of N, with **one change at 3**. Choose Z supported on larger fresh primes not dividing N, in class `11 mod 20` by Dirichlet; make the last prime greater than the square of three times the product of the others. We will apply H to `W₀=d/(6Z)` and `U₀=U/(3Z)` instead of W and U. Z is 1 mod 20.

* At 3 take `s=1,z=3,d=6v`, with v a 3-adic unit solving

      v [4s((6v−4s z²)(6v−z)+z)−1] = 1.

  Modulo 3 the bracket is identically `−1`, giving a simple root `v≡−1`. Thus `m=1/v` and `p=1`. With `M=d−4s z²`, choose the square root `y≡1 mod 3` of `1+4s z M`, and `a=(y−1)/(2s z)` integral. Since `3|d,M`, `5U=Md+z≡3 mod 9` and so `U₀` is a unit. Also `W₀` is a unit.
* At each prime `r|Z`, take `s=1,z=r,a=r` to precision at least `r²`. Thus `d≡r mod r²`, `5U≡r mod r²`, so `W₀,U₀` are units. Also `m≡−1, p≡−1/5 mod r`. All (8) are units there since `5c−b` is nonzero and of absolute value smaller than r (choose every `r>5J`).

Choose s by CRT and Dirichlet larger than all the supporting primes and `1000 J³`, and choose positive z by CRT. The integrality and absence of fixed divisors now follow exactly as in §3, using `D_*` for the degree bound and enough precision for all normalized forms. For (8) the cubic constants of §3 become `5c/b−1`, nonzero and of absolute value `≤5J`; take intervals of radius `1/(2J)` at the same three centers. The endpoint lower bounds are now `(P−1)(Q)/(2J)`, `Q(T/(2J)−2)`, `(P−1)(T/(2J)−2)`, all greater than `5J RQ` by the size of s. At `−T` the value `P−T+(5c/b−1)RQ` is nonzero since `|5c/b−1|≥1/J`; at 0 it is `(5c/b)RQ−1≠0`. The rational-root denominator divides b. The same negative-conjugate argument proves all irreducibilities. We keep the original argument for p.

**Changing §4.** Now `x=18s Z² W₀ U₀`. For sufficiently large a the primes `W₀,U₀,m,p` have no overlap with `6sZ` and are mutually distinct by their sizes (`m/U₀→60sZ`). In the monomial list use `W₀,U₀` with `a₀v₀|18s Z²`. Thus the constant factor `6^(b−f)` of (7) changes to `(6Z)^(b−f)(3Z)^(c−g)`; the variable powers and conjugate comparison do not change. Use fresh primes exceeding `2D_*+10` in the additional nonsquare prescriptions. The only possible positive square multipliers of H must still pass the two checks:

* II: `6Z v₀/a₀` has valuations ≥−1 everywhere, since primes of `3Z` occur to exponent two in the budget and once in `6Z`, and the others occur at most once in the budget.
* I: `v₀/(12s Z a₀)` has negative 2-adic valuation since `s,Z` are odd and `v₂(18)=1`.

As before neither gives an integral square strictly below Y. Also `y≡1 mod 3Z` and `s|y−1`, so `(G,y)=1`. This completes the application of H and the large-level lock.

**Links.** At `x′=G(d−z)` of (4) take `F=5s, A=U, V=(d−z)/5` in (6). Indeed `5|d−z` by `5U=M d+z`, `M≡−1 mod 5`; `A+V=e d`, `FAV=x′`. The root `u=A` has gcd A with `x′/F`, and `e|A+V` gives the Type II lift; the resulting second denominator is `p F A d=5px`.

At the fixed smaller h, `3q` is coprime to h, is odd with square `9 mod 20`, and divides `d_h`. The hypotheses of ISLAND §1 hold eventually since `h⁵ p^.96=o(p)`. This gives the isolated vertices and minima, with the displayed gcd by (1). Their levels are distinct since equality requires equal `q²/h` and h is squarefree; all exceed k and e eventually. The largest h satisfies the desired size condition by construction, and for this h every `3q` divides the same `d_h` and the final U. This proves all the claims. ∎

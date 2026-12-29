# EIGHTH — sharp size for retaining the inverse-five denominator

## §0

Result: On the residual inverse-five branch every payment retaining the designated `5px` requires debt `y≫p^{1/8}` in the starting representation. The exponent is attained, even for an **unrestricted minimum**, on a family of primes conditional on Schinzel H. The retained-denominator identity is elementary. Up to any constant multiple of this threshold only finitely many output levels are possible, and **even without a debt cutoff** only `P^{5/6+o(1)}` primes per dyad can admit any such payment (§1).

Label: §1 PROVED elementary (including the divisor bound), using [FIVE](FIVE.md) §§1–2 at `df7bb0aa9`. §§2–4 conditional prime realization: CONDITIONAL on Schinzel's hypothesis H for finite lists of integral univariate polynomials. Also use Hilbert irreducibility over the rationals (finite list, integer specialization in a fixed progression), CRT, Hensel, quadratic reciprocity and Dirichlet, adapting FIVE §§3–4. The changed direct level is **fixed** along each progression here, unlike FIVE. No external verification or priority claim.

Scope: One retention problem, not a lower bound for arbitrary transfers, all completions of a given price, or ES. No existence of a suitable representation at a prescribed input. Schinzel H is used for simultaneous primality, not to manufacture the payment once the parameters are given.

Review: none.

Triage: NULL for STATUS (conditional sharpness on a local slice).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The divisor `m≡11 mod 20` of `5p+1` has negative symbol; impossible with square denominator on units.|
|F2 numerator eight|The numerator four is used throughout. No even-factor assertion, no implication at 131 or 241.|
|F3 composites|Primality in §1 and the prescribed prime and sign patterns; only the algebraic payment asserted on general integral parameters. No prediction for 4545.|
|F4 restricted|A special Type II transfer, no coverage claim on any restricted family at 409,2521,3361.|

The lower bound fixes p, not excluding near squares. The positive construction varies p. It can avoid any fixed list of small-price primitive shifts other than the one supplied, not all tied divisors. No lower-tail inference from the number of available Y.

## 1. Both sides of the factorization are bounded

Let p be a prime in `{1,121,169,289,361,529} mod 840`, `p≡1 mod 5`, and suppose every prime dividing `(5p+1)/6` is 1 mod 5. Take

    m d=5p+1,    m≡11 mod 20,    y>0,    Y=y²<m,    Y≡9 mod 20,
    G=(m+Y)/20,    x=Gd,    k=4x−p=(1+dY)/5.

This is the setting of FIVE §1. We ask for **any** integral ES triple retaining `5px` from

    4/p = 1/x + 1/(5px) + Y/(5pG).                                    (1)

By FIVE (2) there are positive integers M, B with `M≡14 mod 20`, `L=5Y−4MB>0`, `J₀=dL−5M>0` and

    J₀ V=(2MB)²,         V=5GL−YB.

Thus `V,J₀≤25Y²/4` and `M,B≤5Y/4`. It follows that

    d=(J₀+5M)/L≪Y²,     m<20G=4(V+YB)/L≪Y²,     p≪Y⁴.               (2)

In particular `y≫p^{1/8}`. The two individual bounds in (2) are important: near equality in order requires `m,d≍√p`. The small-m transfers in [PUSH](PUSH.md) cannot pay this way in the residual setting.

**Rigidity at the threshold.** If `y≤C p^{1/8}`, both m and d must be `≍_C Y²`. Thus L is bounded and `J₀≫_C Y²` for large p. This forces V bounded, then `B≫_C Y` by the m formula, hence M bounded too. In particular every changed level `(M+1)/5` is bounded in terms of C alone. The primes belong to a finite list of degree-eight polynomial images over ℚ in y: fix M,L,V, then reconstruct

    B=(5Y−L)/(4M),    J₀=(2MB)²/V,   d=(J₀+5M)/L,
    m=4(V+YB)/L−Y,    p=(md−1)/5.

This also imposes an upper bound `O_C(P^{1/8})` for the number of such primes up to P. The result below chooses C **after** the fixed congruences and shift cutoff, not uniformly in those prescriptions.

**Power sparsity even above the threshold.** For `P<p≤2P` and `1≤y≤D≤P^{1/2}` there are at most

    D⁵ P^{−1/2+o(1)}

such primes, without any requirement that y be minimal. Indeed (2)'s individual bounds before dropping L give `p L²≪Y⁴`. For each y there are thus `O(y⁴/√P)` positive L to try. The nonzero positive integer `5Y−L=4MB` fixes M,B up to `P^{o(1)}` possibilities; then `J₀V=(2MB)²` does the same for `J₀,V`. Reconstruction gives the count on summing over y. In particular, for any fixed `0<ε<.30` allowing even `y≤p^(.30−ε)` gives only `O_ε(P^{1−5ε+o(1)})` primes in that dyad. This is an absolute upper bound; it does not estimate a conditional proportion inside a rarer exceptional set.

**All debts.** In fact in `P<p≤2P` at most `P^{5/6+o(1)}` primes admit **any** retention as in §1 (all choices of m,d,y, no minimality). To see this use both additional divisibilities

    J₀ | 4d²B²,             J₀ | [5(dY−M)]².                           (2a)

Indeed `5GJ₀=B(dY−M)` gives `(25G−B)J₀=4dMB²`, so the first follows by `M|d(25G−B)` in FIVE (2). For the second, `5(dY−M)=J₀+4dMB` and `J₀|(2MB)²`. All divided quantities are nonzero. Work on dyadic blocks

    d≍D, y≍R, M≍H, B≍K;        DR²≪P, HK≪R²,

where `D,R,H,K≥1` are now scale parameters (D reset); use `Y<m` and `4MB<5Y`. We have three bounds for the number of primes in one block, suppressing `P^{o(1)}` factors:

1. `D H R`: fix d,M,y. By the second part of (2a) there are divisor-many choices for `J₀`; then B follows from `J₀=5dY−(4dB+5)M`, and G from `5GJ₀=B(dY−M)`.
2. `D K + R`: fix `n=dB≍DK`, then its factorization and `J₀|4n²` cost only divisor factors. We need

       5d y² ≡ J₀ mod 4n+5.

   Write `4n+5=5^v q` with `5∤q`. The odd q is coprime to `5dJ₀`, hence allows at most `2^{ω(q)}` root classes by CRT. For fixed v at most `O(DK/5^v)` integers n occur (count the multiples `4n+5≪DK`), each with `≪(1+R·5^v/(DK))P^{o(1)}` candidate y. Summing over `O(log P)` valuations gives the bound, since M is then fixed by the same equation as in 1.
3. `R(K+H/D)`: by `Y<m<20G`, `5GJ₀=B(dY−M)` gives `J₀<4Bd`, so `L=(J₀+5M)/d≪K+H/D`. Count y,L and use the divisor reconstruction above.

If `D≤R`, combine 1 and 2, using `min(a,b+c)≤√(ab)+c` for nonnegative reals. This gives `≪D R^{3/2}+R≪P^{5/6}` up to divisor factors, since `D R^{3/2}=(D R²)^{5/6}(D/R)^{1/6}`. If `D≥R`, combine 1 and 3 in the same way, giving `≪√D R²+RH/D≪P^{5/6}` since `√D R²=(D R²)^{5/6}(R/D)^{1/3}` and `RH/D≪R²≪P^{2/3}`. The dyadic losses are absorbed. This is a bound for one specific **way of paying**, not for the number of primes soluble on the residual branch, nor for the size of that branch. ∎

## 2. Interchanging the growing and fixed parameters

**Theorem.** Under the inputs in §0, for any fixed positive integer N and fixed integer `J≥5` there are infinitely many such primes `p≡1 mod N` and representations (1) with `m,W=d/6` primes `11 mod 20`, and `y≍p^{1/8}` the unrestricted minimum at k. Among primitive positive shifts `bp+c`, `bc≤J`, only `5p+1` has a negative divisor at p. The payment retaining `5px` is at a different direct level `e`, constant on this family. The implied constants and e may depend on N,J.

Use the second half of FIVE (3), but **fix M and s**, not s and z. We do not use its parameter a. Put

    M≡14 mod 20,     e=(M+1)/5,      A=4M²s,     T=MA,
    z=(Y−1)/(4Ms),   d=M+4sz²,       U=(Md+z)/5,   G=sU,
    m=20G−Y,          p=(md−1)/5.                                     (3)

For fixed positive M,s and y growing through appropriate classes,

    A d = (Y−1)²+T,    20Ms U=Y²−Y+T,     M m=Y²−(M+1)Y+T,
    5T p = (Y²−(M+1)Y+T)((Y−1)²+T)−T.                                (4)

Thus `m,d,G≍Y²`, `k≍Y³`, `p≍Y⁴`, and the sizes and signs required in §1 hold for large y subject to the integrality, residues and prime conditions below. Direct substitution gives `4G(d−z)−p=e` and the payment of FIVE (4):

    4/p = 1/[G(d−z)] + 1/(5px) + 1/[p s d(d−z)].                     (5)

In fact `5de−(d−z)=5U`. This is a polynomial family in y after clearing the fixed denominators, **not** polynomial outputs as functions of p.

## 3. Prime patterns

Require the following simultaneous primes:

    m, W=d/6, U, p,     (bp+c)/(b+c)    ((b,c)=1, bc≤J, (b,c)≠(5,1)).   (6)

Here and below b,c are positive. As in FIVE §5 enlarge N to include 840 and every integer through `2J` as divisors. With `p≡1 mod N`, at primes in (6) the small factors and the whole shift `bp+c` have positive symbol, so the final prime factor is positive as well. In contrast `(m/p)=(−5/m)=−1`. This gives the activation claim. The condition `m,W≡11 mod 20` leaves only factors 1,2,3 modulo five among the divisors of `5p+1`.

We detail admissibility since fixing M creates new exceptional primes. Let D be the sum of degrees in y in (6). At all primes through `max(D+10,100)` and dividing N, prescribe high fixed precision at the **local** values of M,s,y below. These are the local data from FIVE §3 rewritten without a. They give `p=1` exactly in the local field, so every normalized shift in (6) is a unit. The conditions on z below are consistent with (3), and `m,W,U` are units. At the places of nonunit denominators prescribe enough extra digits for all divisions and the intended accuracies.

* Away from 2,3,5 take `M=6,s=1/72,z=0,y=1`: `d=6,m=1,U=36/5`.
* At 3 take `M=5,s=1/100,z=−5,y=0`: `d=6,m=1,U=5`.
* At 5 take `z=1`, `M=6−4s`, `2s(31−20s)=1` with `s≡3 mod 5`, and either square root of `1+4Ms` for y. This is a simple Hensel choice, `s≡3 mod 25`, `d=6`, `m=1`, `U=(37−24s)/5` a unit.
* At 2 take `z=1`, `M=2−4s`, `s(3−4s)=1` at the simple odd root. Take an odd square root of `1+4Ms≡1 mod 8`. Then `d=2,m=3,W=1/3,U=(2M+1)/5` a unit.

Thus `M≡14 mod 20`, `m,W≡11 mod 20`, `Y≡9 mod 20`. Choose a fixed positive M by CRT with `M>100J`. All initial s prescriptions are units. Require also that s be a unit at every further prime dividing M, e, or any `be−c` in (6), nonzero since `e>J`. We may use **squarefree** positive s in these progressions with (6) irreducible in y, as follows.

Consider (4) first with T an indeterminate. The polynomials for m,W,U are monic linear in T up to factors in `ℚ(T)`, primitive and irreducible in `ℚ[T,y]` after dropping those factors, and have constant leading coefficient as polynomials in y. For p or its shift with `u=c/b` (take `u=0` for p), up to a nonzero scalar in `ℚ(T)` the polynomial in question is

    (Y²−(M+1)Y+T)((Y−1)²+T)+fT,      f=5u−1.

This monic quadratic in T has discriminant

    [(M−1)²+4f]Y² + 2[M−1−f(M+3)]Y + (1+f)².

As a polynomial in Y this has discriminant `−16f(M−f)²≠0`. Since its leading coefficient is positive, it has at least one simple nonzero root, so after `Y=y²` it is still not a polynomial square, nor a square in `ℚ(y)`. This proves irreducibility in `ℚ(T)[y]` by Gauss's lemma. The change `T=4M³s` preserves it. Use the standard density form of Hilbert irreducibility: for a finite set of such irreducible polynomials, all but a zero-density set of positive integral specializations of s preserve irreducibility over ℚ, also on our fixed progression. Squarefree integers have positive density there (by Möbius inversion, as the progression is a unit class). Thus choose s as large as needed, positive squarefree and odd. No prime-value assumption on s is needed.

Finalize the y progression. At each new prime r dividing M, prescribe `y≡1 mod r^{v_r(M)}` so z is integral there. Its residue mod r is freely selectable by the next digit. As functions of z modulo r, d, U, m and p reduce to `4sz²`, `z/5`, `4sz−1`, `[(4sz−1)4sz²−1]/5`, respectively. Hence all (6) can be kept units since `r>D`. At each new prime dividing s prescribe y near 1 with `z≡0` there. Then `d=M`, `m=−1`, `U=M²/5`, `p=−e` modulo r; none of (6) vanishes by choice of s and r. At each of the prescribed primes take enough additional precision so the polynomials in the progression variable have integral coefficients there: the constant values are already integral, and each higher term gains the progression step. All possible denominators have now been included. At every remaining prime the leading coefficients in y are units by (4) and the progression step is a unit, so there is no fixed divisor since the prime exceeds D. We can make further unit-preserving prescriptions before applying Schinzel H, as follows.

## 4. Checking the old direct minimum

We adapt FIVE §4, but now the fixed field is **cubic**. At the prime values (6), `x=6s W U` with `6s` squarefree and the large primes W and U distinct (their ratio `U/W` tends to `6M/5`). Take any direct lift at k of debt h, either type, with `x=F a v, u=a h, a=(u,x/F)`. Then

    k | v+p^δ a h²,        δ=0 (II) or 1 (I).

This follows from `4x≡p mod k`, as in [ISLAND](ISLAND.md) (1). Thus `a=a₀ W^b U^c`, `v=v₀ W^j U^l` with `a₀v₀|6s`, nonnegative exponents, `b+j,c+l≤1`. This list is finite independently of y. Work in the field of a root Y of

    A(5k)=Y((Y−1)²+T)+A=0.

Indeed the cubic on the right is strictly increasing on the real axis and its unique real root is strictly between −1 and 0, so no rational root is possible. In this field `d=−1/Y` and `5U=M d+(Y−1)/(4Ms)`. Thus h² must be congruent modulo k to the reduction to degree at most two of

    −(v₀/a₀) 6^(b−j) (4s)^(−δ) d^(j−b−δ) U^(l−c−δ).                 (7)

As in FIVE, this means after multiplying by a fixed positive integer to clear all coefficient denominators. Indeed multiply back by the actual denominator `a (4s d U)^δ`, a unit at k, then use polynomial division by the displayed cubic and specialize. Since `h≤y` gives `h²≤Y` whereas `k≫Y³`, the congruence forces equality over ℚ for large y. Quadratic remainders in Y therefore never contribute. For an affine or constant remainder not a square polynomial in y over ℚ, prescribe a fresh large prime at which the remainder is a nonsquare, excluding this entry. For a nonsquare constant times a polynomial square use Dirichlet and reciprocity; for a genuine quadratic in y of nonzero discriminant use the elementary complete character sum (by factoring a difference of two squares). Each choice leaves room to avoid the finitely many forbidden residues from (6). All are made before applying Schinzel H.

The only polynomial squares left to check are a positive rational square times 1 or Y. At the real embedding, d is positive and U is positive for s sufficiently large, so (7) is negative, excluding a constant square or zero. A rational multiple of Y requires `d^i U^j` rational with `|i|,|j|≤2` by `Y=−1/d` (the exponent j here is local). This forces both exponents zero. In fact as `s→∞` at fixed M, the real root tends to `−1/M` on division of the cubic by T, and the complex roots divided by `√T` tend to `±i` (by rescaling the cubic). Thus |d| and |U| both tend to nonzero constants at the real embedding, and at each complex embedding both have size `≍_M T^−1/2` since `5U/d=M−Y(Y−1)/(4Ms)` tends there to `M+M²`. This last ratio tends to M at the real embedding, excluding `i+j=0` with `i≠0` as well. These comparisons only impose a fixed lower bound on s.

For a multiple of Y we must therefore have `j−b−δ=−1` and `l−c−δ=0` in (7). In II this gives `b=1,j=l=c=0`, with multiplier `6v₀/a₀`. This cannot be a rational square below 1 since every valuation is at least −1. In I it gives `b=j=c=0,l=1`, with multiplier `v₀/(4s a₀)`. Its 2-adic valuation is negative, so it cannot give an **integral** square after multiplication by the odd square Y. No lift of debt strictly below y remains. Applying H now gives the asserted sequence; `F=G,u=d y` itself realizes y. ∎

**Limit.** In contrast to FIVE's growing new level, e is fixed *after* N,J have been prescribed. This proves sharpness of (2) subject to H, not an escape with a freely varying level at that sharp exponent. It does not force any prescribed p to lie in the family.

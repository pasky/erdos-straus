# HELIX — overlap survives on the minus side

## §0

Result: At one prescribed prime, the plus recombination of a strictly decreasing VEER path with its reduced edge product funded in D always converts to a disjoint signed pair with at least one root different from 1. Minus need not, although every payment w gives the trivial pair `r=s=1, J=w`. On **the entire Y shift** even a pair of unrestricted minima can pay via one common factor while no disjoint signed pair exists except two units. The long-root separation occurs at a positive lower relative density among primes `p≡1 (840)` (the exhibited primes all have `11|p+1` and are soluble). Outside a small set the only large-R payments by paths within the re-entry allowance of §2 are long Y minus pairs of a specific Type I gcd shape.

Label: PROVED. §1 elementary with the [VEER](../z134/VEER.md) §§1–2,6 dictionary, §2 elementary with divisor bounds, §§3–5 also relative to PNT in fixed progressions, Linnik and Siegel–Walfisz (§4), Bombieri–Vinogradov (§5), and for the unrestricted minima in §4 [PUSH](../z132/PUSH.md) §1 via VEER §4. No effective onset, priority claim or external review.

Scope: Distinct positive integral roots individually dividing the same residual budget, with arbitrary sharing. Separation from **rational** disjoint pairs, any reserve, on Y only. The large-R exclusions do not apply to small R or all long mixed paths with unrestricted re-entry. No forced supply at an arbitrary prime and no ES conclusion.

Review: Internal hostile cross-lab [Opus 5.5](../../data/z135/xreview/REVIEW_HELIX_OPUS.md) `d2670ac73`, ACCEPT-WITH-FIXES on `41453efd9`. §§1–5 by hand including the VEER §4 interface, divisor moments, progression and sieve bookkeeping. Scratch replays: 5,586 valuation cases and 131 rational samples for (1); full word and pair enumeration on eight §5 inputs outside the size regime; §4 at R=211,1051 including examples with extra words and nontrivial pairs before deletion. No asymptotic replay, independent proof of SW/BV/Linnik or of PUSH/HINGE minimality, LIULIFT citation audit beyond the sign, SEED/GRAFT or X p-letter comparison check, or priority check. These fixes not separately reviewed.

Triage: BARRIER-SCOPED / METHOD-CX.

STATUS delta: none.

**Screens.** F1: At an odd square coprime to R all prime divisors of N have positive Jacobi sign at R, impossible for M below (VEER §4); not a statement on scaled triples. F2: the construction uses division by four and the class `3 mod 4`; no universal claim for eight, in particular none at 131 or 241. F3–4: prime inputs, neither a composite transfer at 4545 nor a restricted line at 409, 2521 or 3361. The pointwise implications apply also near squares. Varying p below tests the method, never supplies a hit at a prescribed input.

## 1. What must be paid at this p

Fix a prime `p≡1 (8)` and positive `R≡3 (4)`. Use **one** row: X with `N=(p+R)/4`, `R<p`, or Y with `N=(pR+1)/4`. A positive rational `w` in lowest terms has cost `B(w)` equal to numerator times denominator. A payment is

    w ≡ −1 mod R,       B(w) | N.

Indeed write the terms as `u<v`, `A=N/(uv)`, `t=(u+v)/R`. The triples are `Auv,pAut,pAvt` on X and `Aut,pAuv,Avt` on Y; the credit is `Au=N/v` (VEER §1). On X we do not need the extra p-letter of VEER §6.

Take `N=MD`, `r_i|D`, `r_i²≡−M mod R`. For decreasing roots the VEER edge product P is any nonempty subproduct of the successive ratios `r_i/r_{i+1}`. Write it in lowest terms `P=V/U`. The following tests need neither decrease nor any particular order, just the indicated congruence and cost:

* Minus: `P≡−1`, pay P if `UV|N`.
* Plus: `P≡1`, pay `T/M` for `T=r²P` if `B(T/M)|N`, r any root (in VEER the root following the last selected edge).

**Compression.** Suppose `UV|D`, automatic for VEER's (3) by (5) there. For either sign, choose any root r. Then put

    h=(r,U),    r′=h,    s′=h P,    M′=M (h/r)².

Both squares are `−M′ mod R`, and

    B(r′) B(s′)=UV,        r′s′/M′ = r²P/M,
    B(M′) B(r′) B(s′) | N    iff    B(r²P/M) | N.                 (1)

In fact `h|U` proves the cost identity. At a prime write `m,y,u,v,n` for the valuations of `M,r,U,V,N`. We have `m+u+v≤n`. The left product costs `|m−2(y−u)₊|+u+v`; this exceeds n exactly when `2y+v−u−m>n`, since the positive-sign branch of the absolute value cannot overrun. That is exactly the right-hand failure, since `2y+v−u−m≥−n`.

Every payment w trivially yields the disjoint pair `r=s=1, J=w` of (8). The distinction is that **even using cancellations in T**, plus on a strictly decreasing path gives a disjoint signed pair with `s′=hP>1`: each selected edge exceeds 1 and at least one is selected. If `r′=1` then `M′` already pays, but the pair is still not two units. The payment itself, hence any credit it protected by orientation, is unchanged. This does **not** reserve the credit separately in (1). Minus would also give a disjoint pair by the same conversion if the auxiliary `+1` word `r²P/M` fitted, using `s′/r′` rather than `r′s′/M′` for the payment. The auxiliary expense is not required for minus. Sections 3–5 show the distinction persists even if all other divisors are tried.

For nested `r_{i+1}|r_i` there is an additional shortcut. If j is the last selected edge and `r=r_{j+1}`, then P is an integer and `rP|r₁`. Thus `rP,r` are already a single pair in D giving the very same recombination, and minus simply uses the divisor P. In plus the unit in (1) is automatic. This targets ratios actually inside D. [SEED](../z133/SEED.md) §7 nests divisors on `4g′p+B²` but its debts need not divide the residuals and the product of its shift coordinates is even; [GRAFT](../z133/GRAFT.md) §§1–2 changes the divisor on `p+b²/(4g)` with even shift. Neither supplies the requisite roots on X or Y by nesting alone.

## 2. A restriction on forcing at large R

For `X₀<p≤2X₀`, `H≥2`, `0<ε<1/10`, the following hold simultaneously outside

    O_ε(X₀ (log(2X₀))^C H^(−ε/2))                                (2)

primes, for an absolute C. Take all `R≥H` and all `M|N` at once. All roots in a list must be distinct and individually divide D; no other budget is implicit.

1. On X no two roots exist, of **any** height. On Y no two exist with `max(r₁,r₂)²<M`. No payment condition is needed for either assertion.
2. On Y, any pair congruent up to global sign has the form

       ga, gb,    a>b,    (a,b)=1,    gabMc=N,
       g=4cM²,    R | a+b.                                        (3)

   This pays by minus, and cannot be short. Equivalently these are exactly the pairs from Type I representations `N=Aab`, `R|a+b`, `(a,b)=1`, with `A=4c²M³`: indeed `4Aa²≡−1` then gives `(ga)²≡−M` and similarly for b. Here A is the full gcd since `t=(a+b)/R` is prime to ab and `p∤t` (VEER §1). So forcing (3) already demands an even full gcd including the cube of a nonresidue factor (`(M/p)=−1` by Type I eligibility, [LIULIFT](../z120/LIULIFT.md) §1).
3. For **any** decreasing Y list of length `n≥4`, the numerical re-entry cost must satisfy

       W_n/D > R^((n−3)/2−ε),    W_n=r_n ∏_{i<n} r_i/(r_i,r_{i+1}). (4)

   Consequently even allowing `W_n≤R^(.5−ε)D` in place of `W_n|D`, any edge subset of product `±1 mod R` is accounted for by (3): with at most three roots every nonempty edge product is a single pair ratio. In particular it is minus. For prime-power R the pair statement alone applies, regardless of re-entry.

**Proof.** Write two roots as `ga>gb` as in (3), omitting its second line. Then

    R | a²−b²,       R | g²b²+M,       a>√R.                       (5)

On Y also `4gabMc≡1 mod R`. Hence

    R | 16M⁴ c²−g²,     g ≡ −4M²c (a/b) mod R.                    (6)

The congruence follows by multiplying the shift by g and substituting `g²b²≡−M`. A zero first dividend gives exactly (3), impossible for `a≡b mod R` since R is odd and b a unit. Otherwise `max(g,M,c) ≫ R^(1/6)`.

Here are the dyadic counting details. On X fix `g,b,M,c`: R divides the second dividend in (5), and a has `≤2^ω(R)` classes. On Y leave a and one further variable free. For each choice the fixed variables give a **nonzero** dividend divisible by R:

|further variable|dividend|
|---|---|
|c|`g²b²+M`|
|M|`16g⁶ b⁸ c²−1`|
|g|`16b² c² M³+1`|

These follow by squaring the shift and using (5). For each R, a again has at most `2^ω(R)` classes, the other variable one class given a, by the shift. All factors are units at R.

In boxes of dyadic lower endpoints, the mean of the divisor count of each displayed nonzero dividend over the fixed variables is `≪log^C(2X₀)` for the polynomial-size ranges used here. For the last two take a longest side V among the active variables. The value is `O(V^16)` and each prime power has `O(1)` roots in that coordinate, since the variable is a unit to a fixed power (no roots at 2 or at coefficient primes). Strip prime factors `>V`, boundedly many with multiplicity; greedily split the rest into `O(1)` blocks of size `≤V` since consecutive blocks have product `>V`. Thus `τ` of the value is bounded by a constant times `Σ_{d|value,d≤V} τ(d)^k` for an absolute k, using the largest block divisor count, as in [EXTREME](../z80/EXTREME.md) §1. Counting `O(V/d)` per root and using the elementary divisor harmonic moment gives the claim. Bounded V is harmless.

For `g²b²+M` use `u=gb` in the enlarged range `[U,4U]`, U the product of the two lower endpoints, with multiplicity at most `τ(u)`. Cauchy and the elementary second moment reduce to the mean of `τ(u²+M)²`. Use the same block argument in the longer of u and M (increasing k for the square). In M there is one class per d. In u there are `≪2^ω(d) √(d,M)` roots by prime-power extraction and the unit square-root bound, with an absolute extra constant at 2. The mean of `√(d,M)` over the M dyad is `≪τ(d)` by summing `√e` over common divisors e. This proves the claimed log loss.

For `K≤R<2K` each free side of size V therefore saves `min(K,V)` up to constants, with a total additional `O_ε(K^(ε/2))` for root classes. Box volumes are `O(X₀)` on X, `O(X₀K)` on Y. On X the a saving is `≫√K`. On short Y leave M free as well (`M>g²a²>R`). For the signed pair of claim 2 outside (3), `a≥R/2`; use the largest of g,M,c as second free side by (6). For claim 3, if (4) fails, use the **last** pair. Then

    W_n = lcm(r_{n−1},r_n) ∏_{i≤n−2} r_i/(r_i,r_{i+1})
        > (D/c) R^((n−2)/2),

by (5), giving `c>R^(.5+ε)` to leave free alongside a. All these Y cases have free-side saving at least `≫ K^(1+ε)` before root-class loss. This also bounds K by `O_ε(X₀^(1/ε))` from the volume; all sides are polynomially bounded. Sum the boxes, enlarging the absolute log exponent, and the geometric K tail to obtain (2). ∎

The exceptions here are upper counts of primes where the method could work, not a prime-density guarantee for a proposed counterexample. In particular choosing H a sufficiently high log power makes (2) negligible among primes in each Mordell-hard class modulo 840. The following two constructions check that neither the distinction between the signs nor the exception (3) is formal.

## 3. Separating overlap from disjoint pairs on the whole shift

On Y the two families below have

    N=MgabC,    (a,b)=1,      R|a+b,     (ga)² ≡ (gb)² ≡ −M mod R. (7)

Thus `ga,gb` pay at once with `W₂=gab|D`, but `g²ab∤D`; their common factor cancels. The following stronger assertions apply only to the **retained** inputs in each construction, after the coprimality and squarefreeness restrictions and the deletion (10), with R sufficiently large for the clearing arguments. They are not claims about the CRT classes alone:

* Across **all** choices of integral reserve `J|N`, the only positive integral roots `r|N/J`, `r²≡−J mod R` are precisely `ga,gb` at `J=M`.
* Even with arbitrary positive rational reserves and roots, the disjoint test

      B(J) B(r) B(s) | N,        r² ≡ s² ≡ −J mod R                (8)

  implies `r=s=1`. This includes repetitions, and excludes any disjoint list containing a nonunit root and at least one other root. The unit case is real: `J=a/b` works, restating the payment. Here “nonunit” means different from the rational number one, not a nonunit modulo R.

We detail a common counting observation to ensure this is not just a block test on selected letters. In each construction the varying last factor Z (C in §4, b in §5) is squarefree and coprime to the other factors. We will count inputs for which a word

    W = r²/J ≡ −1 mod R,          B(J) B(r)|N                       (9)

has **nonconstant** exponents on the primes of Z. On those primes the exponents are in `{-2,−1,0,1,2}`. Group the primes by exponent j into integers `Z_j` of product Z, allowing empty products. Suppose Z is in `[Y,2Y]`, `Y^(1/5)>2R`, and in a specified unit class modulo R. Denote by h the exponent of a largest group, so `Z_h>R`. Substitute `Z^h` times `∏_{j≠h} Z_j^(j−h)` in (9). In the applications, for any nonconstant word, at least one other group has size `≥R^.01`, as checked below. For fixed values of all other groups except that group and `Z_h`, this group occupies `O(4^ω(R))` unit classes mod R by the power equation. We count with the boundedly many exponents on the fixed letters prescribed.

The reciprocal mass of this group through `2Y` is `≪4^ω(R) (R^−.01+log(2Y)/R)` by progression spacing. The three other small groups each cost `O(log(2Y))` harmonically, and for product v of all four small groups the number of largest-group choices is `O(Y/(Rv))`, since `Z_h>R` and its class is fixed. Thus even counting all integers Z, nonconstant words cost

    ≪ (Y/R) 4^ω(R) log³(2Y) (R^−.01+log(2Y)/R).                   (10)

No primality or independence assumption on the unknown prime factors enters. Bounded enlargements of the dyad are harmless.

## 4. Two short roots, both unrestricted minima

For unbounded **prime** R there are primes `p≡1 (840)` satisfying §3 with `R≍(log p)^1000` and `ga>gb>1`, `M>(ga)²`. Moreover the Type II lifts of VEER §4 at these two debts are unrestricted minima, followed by Type I payment covering the last debt. No density claim here.

Take a large prime `R≡3 (8)`, `R≡1 (105)`. Choose three distinct primes `g,a,b≡3,5,−5 mod R` respectively, each `1 mod 210`, and `a>b`. For instance choose b first and impose `a≡1 mod b`. Take a prime `M≡−225 mod R`, `M≡−1 mod 840g²a²`. Linnik allows all four primes of size `R^O(1)`; each is `≫R` (the small residues are excluded), and `M>(ga)²`. Let `F=Mgab` and `X₀=exp(R^.001)`. Seek primes in `(X₀,2X₀]` with

    p≡1 mod 840,        pR≡−1 mod F,       C=(pR+1)/(4F).

This is one reduced class modulo `840F`. By Siegel–Walfisz its count is `≫ X₀/(F log X₀)`; all moduli here including the extra small squares below are bounded by a fixed power of `log X₀`. C is prime to `210R` by the choices of R and p. Sharing a prime with F costs `O(X₀/(FR)+1)` even over integers: the step in C is `210R`. For primes `7<q≤(log X₀)³` outside RF, the additional requirement `q²|C` costs the fraction `1/φ(q²)` with negligible total error, by the same theorem with a sufficiently high log saving. These fractions sum to less than `1/7`. Larger squares cost `≪ X₀/(F(log X₀)³)+√(X₀R/F)` by counting terms in the progression. Hence we retain `≫X₀/(F log X₀)` inputs with N squarefree.

Here

    C ≡ 2^(−2) 3^(−3) 5^(−4) mod R.

In (10), if all other groups were `<R^.01`, both sides after substitution and clearing the bounded powers of 2,3,5 and the negative group exponents would be of absolute size `O(R^.16)<R/2`. Equality over the integers is impossible for a nonconstant word by pairwise coprimality and avoidance of 2,3,5. Thus (10) applies with `Y≍X₀R/F`; it is `o(X₀/(F log X₀))` since `R=(log X₀)^1000`. Keep any remaining p, taking R beyond an absolute threshold so that the clearing above is valid (in particular `2⁴3¹²5¹⁶ R^.16 < R/2`). At small R the CRT conditions can allow extra words and nontrivial pairs; see the review §1.

For a constant exponent h on C the same clearing gives an exact signed identity on 2,3,5. The 2-exponent forces `h=0`. With `e_i` the exponents in W of the four other primes, each of absolute value at most two, the remaining tests are

    e_g+2e_M=0,      e_a+e_b+2e_M=0,      e_b+e_M odd.

Hence as an actual rational number W is one of

    a/b,      (ga)²/M,       (gb)²/M,       or their reciprocals.    (11)

Indeed `e_M=0` gives the first pair and `e_M=±1` forces the other two possibilities up to inversion. At each prime of squarefree N the digit of (9) is `2ν(r)−ν(J)` with `|ν(r)|+|ν(J)|≤1`, so each digit fixes both valuations uniquely. For integral r,J only the two positive-square options displayed in (11) work. For (8), using either of those options or its inverse spends g on the first root, and forces J to use M. The second word cannot also spend g and cannot use the first option, which has J supported on a,b. Thus both words must use the first option up to inversion, i.e. `r=s=1`. This proves §3.

Finally set `d=4gabC`, `y=ga,gb`, `G=(M+y²)/(4R)`. These are integral with `d(M−y²)>2`, `(G,y)=1`, `d/4` squarefree and `M≤p^.06`. Thus the unrestricted minimum calculation of VEER §4 applies at `k=(1+d y²)/R`, credit `Gd` in either case. The first step is whole, and the final Y payment with `u=b,v=a` has credit `MgCb`, divisible by gb. In particular the failure of every nontrivial disjoint test is compatible with actual whole transfers through payment.

## 5. The exceptional identity is populated at power size

A set of primes `p≡1 (840)` of positive lower relative density has a Y shift as in §3 with `p^.039<R<p^.061` on (3). These are **long** roots, not the two preliminary lifts of §4. In particular the other mechanisms excluded in §2 can be absent at **every** `R≥p^.039` on the same inputs, by subtracting (2).

Take `M=11`, `g=4M²`, `A=Mg=4M³`, `f=23`. Use primes a in `[X₀^.02,X₀^.03]` with

    a≡14 (23),   a≡1 (3),   a≡2 (5),   a≡1 (7),    a≡2 (11).

Set

    R=(4A a²+1)/f,     p=4A a t−f,     b=tR−a,       N=Aab.

Here `4A≡−2 (23)` and `2·14²≡1 (23)`, so R is integral; `R≡7 (8)`. We have `pR+1=4N` and (7) with `C=1` (swap a,b for the ordering in (3), since here `b>a` in the indicated dyad). For each a choose one class of t modulo `L=2·105·11` by requiring t even, `t≡1 (11)` and `p≡1 (105)`. Thus `p≡1 (840)` and these p form one reduced class modulo `4AaL` (`p≡−23` at 11 and a). The number b is prime to 2,3,5,7,11: at 11 it is `1−2`, and at 3,5,7 use `4Aa f b≡4Aa²+1+f` and the selected classes. It is also prime to R.

**Prime count.** Sum over a, counting `X₀<p≤2X₀`. Bombieri–Vinogradov gives main count `≫X₀/log X₀` by `Σ_a 1/a ≫ 1` from fixed-progression PNT. Discard `a|b` at cost `O(Σ_a (X₀/a²+1))` by the t progression. For `7<q≤(log X₀)³` prime to `11R`, `q²|b` imposes one further reduced progression modulo `4AaLq²`: the t step is a unit at q, and `pR≡−1 mod q²`. The main fractions `1/φ(q²)` sum to less than `1/7`. Both uses of Bombieri–Vinogradov have moduli `≤X₀^.04` eventually and bounded multiplicity (a is larger than all the small q and recovered from the modulus), so errors are negligible. Larger squares in b cost

    ≪ Σ_a ( X₀/(a(log X₀)³) + √(X₀ a) ) = o(X₀/log X₀)

by counting t, since `b≍X₀a`. Thus `≫X₀/log X₀` pairs remain with b squarefree and prime to `2Ma`.

**Full budget.** Use (10) with `Z=b≡−a mod R`, `Y≍X₀a`. If the four other groups were all `<R^.01`, after substituting for b, square the congruence and use `a²≡−1/(16M³)`. The cleared sides are of size `O(R^.32)<R/2`, with any nonempty group contributing a prime outside `2M` that cannot cancel. Thus (10) applies. It is `≪ (X₀/a)R^(−.01+o(1))` by the divisor bound, negligible even summed over a.

For constant exponent `e_b` on all of b write `e_2,e_M,e_a` for the other exponents of W. Their absolute bounds are `4,6,2`, and `|e_b|≤2`. The squared test just used forces

    2e_2=4(e_a+e_b),    2e_M=3(e_a+e_b).

Thus `e_a+e_b=2j`, `|j|≤1`. Substitution in the **unsquared** word gives `e_b+j` odd, so again exactly the list (11) contains every W. The canonical `a/b` or inverse forces J to use a and all of b by the squarefree digits there, with r using neither. Elsewhere the required zero digit forces `ν(J)=2ν(r)=2ν(s)` for two canonical words, so (8) costs `4|ν(r)|` at each such prime. This forces `ν(r)=ν(s)=0`: N is fourth-power-free, **not** cubefree, since `N=2²·11³·a·b`, with a prime and b squarefree, coprime to one another and to 22. In particular the available exponents are 2 at 2, 3 at 11 and at most 1 elsewhere. Each noncanonical word forces the entire 2-budget of two copies onto r (digit `±4`), so the second word would have to be canonical, impossible since the noncanonical word needs a or b on r. For integral r,J only digit `+4` can occur on 2 in a noncanonical word, and `2ν_M(r)−ν_M(J)=3`, `ν_M(r)+ν_M(J)≤3` then force `ν_M(r)=2,ν_M(J)=1`. This verifies both parts of §3 here too.

Each p has `O(1)` possible a because `a|p+23`, so the prime count proves the claimed density. These soluble primes even have `11|p+1`; we have not rescued an input known to resist easier tests.

**Remaining gap.** The cheap minus option is genuinely different from all nontrivial disjoint root lists on the same shift. But the large-R way around (2) under the path budget already has a specified Type I witness. Neither selecting such a gcd, nor forcing one short pair at smaller R, nor using arbitrarily costly re-entry while paying only the net relation has been achieved at a prescribed prime.

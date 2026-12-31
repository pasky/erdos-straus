# SHELTER — polynomial-height words with exceptions in the support and congruence

## §0

Result: The subpower bound of [THROAT](THROAT.md) §§6–8 extends to the inputs of §3 (including odd n with all prime factors 1 mod 4), even allowing support and congruence exceptions as in §1. The resulting linear dependence on a bound Y for the product of two residual roots is sharp up to subpower factors throughout `H^δ≤Y≤H` for any fixed `0<δ<1` (§4). At any polynomial dyadic scale in the direct range, finite minimum root products are almost always of order the label up to subpower factors (§5).

Label: CONDITIONAL on Barreto–Price (BP) Corollary 1.4, including their unrefereed deduction from the empty-boundary rational Vojta inequality over ℚ; relative also to THROAT §§6–8 at `25c551dd9` for the surface, local polynomial calculation and height argument, to [SWITCH](../z87/SWITCH.md) §2, elementary divisor bounds and quadratic reciprocity. The lower examples in §4 are PROVED independently of BP, using the PNT, ideal factorization in imaginary quadratic fields, Dirichlet for infinitely many primes and additionally Dirichlet GRH only for uniformity at every large prime `1 mod 8`. §5 feasibility and upper prices PROVED elementary, lower prices CONDITIONAL on (S), count of eligible prime labels additionally relative to Dirichlet GRH. No independent audit of BP or the underlying height conjecture; no priority claim.

Scope: Uniform **upper** bounds, not a way to pay, not finiteness at unbounded height, not unrestricted n. We count words, not all possible root/reserve decompositions. Our denominator hypothesis holds in particular when n has only prime factors `1 mod 4`, including all hard primes.

Review: none.

Triage: RECORD candidate only as an extension to the conditional upper side of THROAT (§§1–4), with sharpness and §5 for context; no separate row.

STATUS delta: if reviewed, add “also at odd n with all prime factors 1 mod 4, with exceptions as specified (SHELTER §§1–3)” to that clause.

**Credit and comparison.** The signed-word surface and prime theorem are THROAT's; the BP input was brought to the campaign by [PRIORITY](PRIORITY.md) §1. The local argument here combines THROAT's disk matching with a Jacobi product across *all* denominator primes, rather than a Legendre obstruction at one. The real-sign step below gives a positive leading ratio; even a sign ambiguity would suffice since `(−1/b₀)=1`. I give the details to make clear where a mod-four assumption on the denominator enters.

## 1. A fixed exceptional set and a variable loss

Write `B(w)` for numerator times denominator of a reduced positive ratio. Let `H≥2`, `1≤Y≤H`; prescribe a set S of rational primes with product `≤H^A` for fixed `A>0`. Count pairs

    x=a/b>1,    (a,b)=1,    4|a,   a≤H,
    w>0 rational,   B(w)≤H,    v₂(w) even if 4∥a.                   (1)

Require that **every** representation `b=b₀^v` in positive integers has `b₀≡1 (4)` (including `v=1`). At primes l outside S impose these three local conditions:

* `l∤b`;
* `v_l(w)≠0` requires `l|a`;
* if `l|a−b`, then `w≡−1 mod l^{v_l(a−b)}`.

Allow the product of the **distinct primes violating any** of these conditions outside S to be `≤Y`. In particular the entire power at a violating prime may be wrong. The condition in (1) at two is never waived.

**Theorem.** For every `ε>0` the count is

    ≪_{A,ε} Y H^ε.                                                   (2)

It is enough to prove this at `Y=1`: enlarge S by the primes of any positive integer `≤Y`, losing a factor at most Y. The bound is uniform even if S contains all the primes through `c log H` for a fixed c. There is no restriction on the size of the exponents in w besides its height.

## 2. Why a polynomial curve would give the wrong Jacobi symbol

As in [THROAT](THROAT.md) §7, for any fixed positive integer d take

    J=x^d w,       L=x^d/w,       B=(J+1)/(x−1),
    V_d:  ((x−1)B−1)L=x^{2d}.

The coordinate B is distinct from the cost function `B(w)`. **Even without the three local conditions**, no positive-threshold curve in BP Cor. 1.4 on this affine surface can meet a point of (1) in the smooth locus of that curve. Here and below we include the mod-four root condition on b.

Otherwise, by [BP](https://hexagonmath.org/pdf/2612.02325v1) Lemma 2.3 and the smooth-point qualification, take polynomials `x,B,L` over ℚ attaining the given values at a rational parameter t, with `J=(x−1)B−1`. The polynomial x cannot be constant (then `JL` is constant nonzero and `x≠1`). Nor is J constant: at a root of `x−1` it is −1. At every root of J we have `x=0`, `A₁=x−1=−1`, `B=−1`. Constant B would have to be −1, giving `J=−x<0` at t, so B is nonconstant too. On the whole real line `x>1,J>0`: to leave this region continuously from t would require `x=1` where `J=−1`, or `J=0` where `x=0`. Thus `A₁,J` have positive leading terms.

Write `deg J/deg A₁=u/v` in lowest terms, `u,v>0`. At any prime l, THROAT §7's Gauss disk calculation applies to `A₁,B,J` since `J=A₁B−1` and both factors take value −1 at all its zeros. If `|A₁(t)|_l≤1`, then `|J(t)|_l≤1` by the normalized-log equality, and B too is integral there. At `|A₁(t)|_l>1`,

    v_l(J(t))=(u/v) v_l(A₁(t)),     J(t)^v / A₁(t)^u ≡ 1 mod l.      (3)

For the second assertion, in each initial disk of norm one for J, the roots of J repeated v times match the roots of `A₁` repeated u times, counting multiplicity: both polynomials have the same *fraction* of their roots in each disk. At the outside point t all matched ratios reduce to 1. The leading coefficient factor `lc(J)^v/lc(A₁)^u` is 1, not just a unit: it has absolute value one at every finite prime by the norm law at large radius (or by the resultant in THROAT §7), and is positive by the real argument.

We evaluate the polynomials at t from now on. Since `A₁=(a−b)/b`, (3) shows that

    b=b₀^v,     J=c/b₀^u,      (c,b₀)=1,     c>0 integral.

Every prime of c divides a by `JL=x^{2d}` and integrality of L away from b. To justify that last integrality, interchange J and L on the polynomial curve: `1+L=1−x^{2d}+L(J+1)` is divisible by `x−1`, and the same disk argument applies. Alternatively, `|J(t)|_l<1` already forces `A₁(t)≡−1` by the strict-disk assertion. At primes of `a−b`, B is integral, so `J≡−1 mod a−b` even at the primes in S. At primes of `b₀`, (3) gives `c^v≡a^u` since `(a−b)/a≡1` there.

Put `s=a−b≡3 (4)`. For odd `l|c` we have `(l/s)=(−s/l)=(b/l)=(l/b)`, using `b≡1 (4)`. At two, if `8|a`, then `(2/s)=(2/b)`; if `4∥a`, the exponent in c is even by (1). Thus `(c/s)=(c/b)`. Also `(b₀/s)=(s/b₀)=(a/b₀)` since `b₀≡1 (4)`. With the Jacobi symbol of a unit fraction defined by reduction, this gives

    −1 = (J/s) = (c/b) (a/b₀)^u = (c^v a^u / b₀) = 1,

where the penultimate symbol has numerator `c^v a^u` and denominator `b₀`; the last equality follows prime by prime, including the empty product at `b₀=1`. This contradiction proves the assertion. It uses no special property of S.

**Counting.** At `Y=1` choose `d>3/ε` and enlarge S by all primes l outside it where `|v_l(w)|>d v_l(a)`; their product is at most `H^{1/d}` by the support and cost. There are at most `H^{1/d}` choices of this extra squarefree integer. Then `x,B,L` are integral away from the enlarged set: for B use the full local congruence at the remaining primes of `a−b`. The heights are at most `H^{O_d(1)}`. For each fixed enlarged set there are `H^{o(1)}` possible common least denominators by THROAT §8's elementary Rankin bound. For each denominator use BP Cor. 1.4 on the integral dilate, at cost `O_{d,ε}(H^{ε/3})`. Indeed the surface has log threshold zero by the two-form of THROAT §7, points qualify, and we just excluded the curves of positive threshold. Uniformity in the dilation is essential. Recover w from x,J. This proves (2).

## 3. Application to the input denominator

For odd `n≤H`, take any positive integers `m,X` with `4|m`, `n<mX≤H`, and write

    R/Z = m/n − 1/X    in lowest terms,         x=mX/n=a/b.

If `w≡−1 mod R` is positive with `B(w)|Z`, the two denominators `Z(1+w)/R,Z(1+1/w)/R` are integral and together with X pay. Count instead **all** `w≡−1 mod R`, `B(w)≤H`, `rad B(w)|Z`, subject to the condition on b in §1. Over **all** m and X together at fixed n this costs `O_ε(H^ε)`: take S to be the primes of n. Outside S a prime of Z divides X and hence a, and the valuations of R at primes of `a−b` there are those of `a−b`. Also `4∥a` forces X odd and Z odd, so (1) holds. The multiplicity at fixed x is at most the divisor count of `nx=mX`. This recovers THROAT §6 at prime `n≡1 (4)` and extends it e.g. to every n whose prime factors are all `1 mod 4`. For general odd n we say nothing about tuples failing the root condition on `b=n/(n,mX)`. Equally (2) permits errors of radical cost Y in these local requirements, retaining (1).

This applies to the bounded-height linked packets of THROAT §6, by its elementary argument with n in place of p. In particular any prime divisor of `RY₂−Z` not in Z (here Y₂ denotes the second integral denominator) cannot divide Y₂, so it remains in the denominator of `ZY₂/(RY₂−Z)` and contradicts linkage. The subpower conclusion concerns polynomial heights (take H a fixed power of n), not uncontrolled exponents at unbounded height. It is an upper bound uniform in the numerator, hence poses no difficulty at `8/131,8/241`, at odd squares, at composite zeros of restricted tests or at 409/2521/3361. No positive lower bound for ES is inferred at a prescribed prime.

## 4. A sharp bound for the price of leaving two squares

At fixed odd `n≤H`, over **all** `4|m`, `n<mX≤H`, with the same restriction on `b=n/(n,mX)`, count all ordered pairs of positive rational summands of `m/n−1/X` whose two ordinary numerators in lowest terms are squares `r²,s²`, with `rs≤Y≤H`. No height restriction on the two summands is needed. The count of tuples (including m,X) is

    ≪_ε Y H^ε.                                                       (S)

In particular this bounds the number of first slots at a given prime and numerator that admit such a completion. There is no linkage requirement. Compare [BYPASS](../z133/BYPASS.md) §§1–5 on the first *possible* price in a prefix at selected soluble primes; we instead give a uniform upper count.

Write the ratio of the two terms as `w=u/v` in lowest terms. Then they are `Ru/(Z(u+v)), Rv/(Z(u+v))` with the notation of §3. Since `(R,Z)=(u,v)=1`, the product of their reduced numerators is

    (rs)² = λ² uv/(uv,Z),     λ=R/(R,u+v),

as in [CARRY](CARRY.md) §2. Hence `uv≤H² Z≤H⁴`. Outside the primes of n and rs we have `l∤b`, `l|uv ⇒ l|Z ⇒ l|a`, and at primes of `a−b` there, the full prime power in R divides `u+v`. Also if `4∥a`, Z is odd, so `v₂(w)≡v₂(uv)≡0 mod 2` by the displayed identity. Apply (2) with height `H⁴`, exception product ≤Y outside the primes of n, and a sufficiently small exponent; as before there are `H^{o(1)}` splittings of `nx` and the ratio determines both summands. This proves (S). In fact the proof only needs the product of ordinary numerators to be a square of root at most Y.

**Sharpness.** Take `n=p≡1 (8)`, `m=4`, `H=2p`. At every large such prime, relative to Dirichlet GRH, take a prime `l≡3 (8)` with `(p/l)=−1` and `l≤(log p)^8`. This follows by the GRH prime-character estimate as in [RECUR](../z135/RECUR.md) §2 (the negative half of the progression `3 mod 8` by reciprocity and twisting by the nonprincipal character at p). Alternatively take `l=11` at primes `p≡6 (11)` in the more restrictive class `1 mod 840`; this gives unconditional examples at arbitrarily large p by CRT and Dirichlet.

First, for `Y=p^δ` with `0<δ<1/2`, choose `Y/2<r≤Y`, `4|r`, `r²≡−p mod l` (soluble by reciprocity), with no odd prime divisor of `p+l` dividing r. There are `Y p^{−o(1)}` such r: in one progression modulo `4l` coprime to the odd part of `p+l`, inclusion-exclusion has error `O(τ(p+l))` and main term `Y/(8l)` times the totient ratio of that odd part. Now `R=r²+l<p`, `X=(p+R)/4` is odd and divisible by l, and `(r,pX)=1`. We have

    4/p = 1/X + l/(pX) + r²/(pX).

These are distinct direct slots with reduced numerators `1,r²`. Thus the exponent of Y in (S) cannot be lowered, even with one unit fraction in the remainder.

**Full scale by using both squares.** For any fixed `0<δ<1` now take `H^δ≤Y≤H`. Set `D=√(Y/l)/2`. Choose a prime `D/2<s≤D` and an integer `D/4<r≤D/2` in one fixed class `r≡0 (4), r²≡−p (l)`, requiring

    gcd(r,oddpart(p+l s²))=1,      s∤p+r².

For each such s (in particular `s>l` for large p) inclusion-exclusion as above gives `D p^{−o(1)}` choices of r coprime to this odd part, and the final veto deletes at most two values since the interval is shorter than s. By the prime number theorem this gives `Y p^{−o(1)}` pairs. Now

    R = r²+l s² ≤ (1+1/(4l)) Y/4 < p,      X=(p+R)/4,
    4/p = 1/X + r²/(pX) + l s²/(pX).

Again X is odd and divisible by l; `rs<Y`, `(rs,pX)=1`, and the reduced numerators are `r²,s²`. Even **distinct X** number `Y p^{−o(1)}`: at a common R the algebraic integers `r+s√(−l)` have norm R. In the maximal order there are at most `τ(R)` ideals of that norm by unique factorization of ideals (at most `e+1` choices at each prime power of exponent e), and at most six generators per principal ideal. This is a lower bound for **unpaid** splits; it says nothing about whether one can take `r=s=1`.

## 5. The price at each label

For positive reduced `R/Z`, R odd, let `P(R,Z)` be the minimum product of the square roots of the two reduced numerators among all splits into positive rationals with both numerators squares. Use infinity for the empty set. Thus `P=1` is the actual two-unit test. Write `R=λ₀ M` with `λ₀` a square and M squarefree, not necessarily coprime to `λ₀`. Then

    P<∞  iff  there is g|Z with −g a unit square modulo M.
    If finite, P ≤ R · 10^{1+ω(RZ)}.                                (4)

Compare [BYPASS](../z133/BYPASS.md) §§1–2,5 for necessity in the split dictionary and the prime least-nonresidue upper example; (4) gives a uniform converse even with square factors and a large Z.

Indeed in §4 the two reduced numerators are `λ u/(u,Z)` and `λ v/(v,Z)`; the terms after λ are coprime. Thus λ must be square and divides `λ₀`. Write `u=e i², v=f j²` with `ef|Z`. Modulo M we have `e i²+f j²≡0`, with i,j units by reduction, so take `g=ef`. Conversely choose one root class `r₀` of `g r₀²≡−1 mod M`. We want `r≡r₀ mod M` positive, coprime to Z, with `(R,gr²+1)=M`. On writing `r=r₀+Mh`, primes of Z forbid one class of h each. At a prime q of M with `q²|R` forbid the single class giving a zero modulo `q²` (the root is simple). At primes of R outside M forbid at most two classes giving a zero modulo q. These primes are odd, so there is always room. For `k=ω(RZ)`, inclusion-exclusion in the first `10^{k+1}` nonnegative h counts at least `10^{k+1}3^{−k}−3^k>0` choices by CRT, taking `1≤r₀≤M` (also for M=1). The ratio `u/v=gr²/1` then gives the two reduced numerators `λ₀ r², λ₀`, as required. This proves (4).

**Consequence at a prescribed prime, conditional on BP.** Take any sufficiently large prime `p≡1 (4)`, numerator four, and any fixed `0<δ<1, 0<η<1`. At each of the three faces with `p^δ≤T≤p/2`, `T<R≤2T`, `R≡3 (4)`, `R<p`, the polynomial budgets Z are `p(p+R)/4` (X), `p(R+1)/4` (S), `(pR+1)/4` (Y). With at most `O_{δ,η}(T^{1−η/2})` exceptional R, each minimum is either infinite or

    T^{1−η} < P(R,Z) ≤ T^{1+η}.

For the upper side use (4) and `ω(RZ)≪log p/log log p`; for the lower side each label identifies a separate first denominator on that face, so take `H=4p³`, `Y=T^{1−η}` in (S) and exponent sufficiently small depending on δ,η. This does not exclude sparse labels with cost one. The finite alternative is nonvacuous: additionally relative to Dirichlet GRH, there are `≫_δ T/log T` prime R in each such dyad with `R≡3 (4), (p/R)=−1`, by the same prime-character estimate as in §4. On both X and S take `g=p` in (4), so on a proportion tending to one of **these prime labels** the estimate holds simultaneously on X and S. On Y we do not assert this supply. The average here is only over labels, never over the prescribed prime.

# SHELTER — polynomial-height words with exceptions in the support and congruence

## §0

Result: The subpower bound of [THROAT](THROAT.md) §§6–8 extends to rational labels with a composite denominator satisfying a mod-four root condition, even dropping any local conditions at a prescribed set of primes of polynomial product, and paying by the radical for further arbitrary exceptions.

Label: CONDITIONAL on Barreto–Price (BP) Corollary 1.4, including their unrefereed deduction from the empty-boundary rational Vojta inequality over ℚ; relative also to THROAT §§6–8 at `25c551dd9` for the surface, local polynomial calculation and height argument, to [SWITCH](../z87/SWITCH.md) §2, elementary divisor bounds and quadratic reciprocity. No independent audit of BP or the underlying height conjecture; no priority claim.

Scope: Uniform **upper** bounds, not a way to pay, not finiteness at unbounded height, not unrestricted n. We count words, not all possible root/reserve decompositions. Our denominator hypothesis holds in particular when n has only prime factors `1 mod 4`, including all hard primes.

Review: none.

Triage: RECORD candidate only as an extension to the conditional upper side of THROAT; no separate row.

STATUS delta: if reviewed, add “also with prescribed exceptional primes and certain composite inputs (SHELTER §§1–3)” to that clause.

**Credit and comparison.** The signed-word surface and prime theorem are THROAT's; the BP input was brought to the campaign by [PRIORITY](PRIORITY.md) §1. The local argument here combines THROAT's disk matching with a Jacobi product across *all* denominator primes, rather than a Legendre obstruction at one. Both the THROAT author and I found the real-sign argument for the leading terms and the idea of grouping by root multiplicities. I give the details to make clear where a mod-four assumption on the denominator enters.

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

Otherwise, by [BP](https://hexagonmath.org/pdf/2612.02325v1) Lemma 2.3 and the smooth-point qualification, take polynomials `x,B,L` over ℚ attaining the given values at a rational parameter t, with `J=(x−1)B−1`. The polynomial x cannot be constant (then `JL` is constant nonzero and `x≠1`). Nor is J constant: at a root of `x−1` it is −1. At every root of J we have `x=0`, `A₁=x−1=−1`, `B=−1`. B is therefore nonconstant too. On the whole real line `x>1,J>0`: to leave this region continuously from t would require `x=1` where `J=−1`, or `J=0` where `x=0`. Thus `A₁,J` have positive leading terms.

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

If `w≡−1 mod R` is positive with `B(w)|Z`, the two denominators `Z(1+w)/R,Z(1+1/w)/R` are integral and together with X pay. Count instead **all** `w≡−1 mod R`, `B(w)≤H`, `rad B(w)|Z`, subject to the condition on b in §1. Over **all** m and X together at fixed n this costs `O_ε(H^ε)`: take S to be the primes of n. Outside S a prime of Z divides X and hence a, and the valuations of R at primes of `a−b` there are those of `a−b`. Also `4∥a` forces X odd and Z odd, so (1) holds. The multiplicity at fixed x is at most the divisor count of `nx=mX`. This recovers THROAT §6 at prime `n≡1 (4)` and extends it e.g. to every n whose prime factors are all `1 mod 4`. Equally (2) permits errors of radical cost Y in these local requirements, retaining (1).

This applies to the bounded-height linked packets of THROAT §6, by its elementary argument with n in place of p. In particular any prime divisor of `RY−Z` not in Z (here Y denotes the second integral denominator) cannot divide Y, so it remains in the denominator of `ZY/(RY−Z)` and contradicts linkage. The subpower conclusion concerns polynomial heights (take H a fixed power of n), not uncontrolled exponents at unbounded height. It is an upper bound uniform in the numerator, hence poses no difficulty at `8/131,8/241`, at odd squares, at composite zeros of restricted tests or at 409/2521/3361. No lower bound is inferred at a prescribed prime.

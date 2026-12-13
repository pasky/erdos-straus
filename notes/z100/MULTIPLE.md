## §0

Result: Two nonscaling solutions at a common multiple can descend by reciprocal midpoint, but at 2521 and 3361 no odd prime power works, however large. Label: PROVED (finite reduction, elementary); EVIDENCE (exact one-engine falsifiers, §3).
Scope: One simultaneous three-column rule, not arbitrary descent, and not a failure of ordinary ES.
Review: none
Triage: METHOD-CX
STATUS delta: none

## 1. What to ask of the multiples

Fix a prime p≡1 (4), especially p in 𝔐. Use two solutions A,B of `4/(mp)`, **neither** divisible throughout by m. Permit arbitrary permutations. Match columns by the test

    m(A_i+B_i) | 2 A_i B_i.                                      (1)

If all three matches hold, `T_i=2 A_i B_i/[m(A_i+B_i)]` pay ordinary ES at p: averaging the two equations after multiplying by m proves it. This is a forward test with no target divisors as input. For instance at `(p,m)=(241,23)` use

    A=(1386,7714476,1859188716),  B=(1518,15972,3849252).
    T=(63,1386,334026).

The first column alone is unpaid by A, both others by B. This example does preserve one pair ratio; no ratio condition is imposed. The question is whether choosing m, including arbitrarily large prime powers, forces even one match. I allow fixed ratios and slots also in the **negative** test.

This differs from stripping a common factor (`ES_CONNECTIONS_TODO.md` Z1812), the dyadic overflow fold (`DELTA_TRANSPORT.md` §3.3), keeping a donor slice (`AMPLIFY_EXCEPTION.md` Thm 2.2), smaller-input transports and donor pools (`notes/z91/AMPLIFY.md` §§1–8, `notes/z96/CONV.md` §§2–6), or deleting a fourth term (`notes/z94/STANDARD.md` §2). It is a chord in normalized reciprocal space, but `notes/z93/DIRECT.md` §§6–8 test two one-odd 2/p donors: our sources can have genuinely different unpaid multipliers **by column** and a priori unbounded m. The obstruction below uses odd residual numerators, not an incidence test at m=2.

## 2. A parity stop on arbitrarily large multipliers (PROVED)

Write each normalized entry m/A_i or m/B_i in lowest terms; call its numerator its cost. Two costs in one column have gcd dividing 2 since their sum is `2/T_i`. For odd prime power m this forces **at least one cost 1 per column**. More generally suppose this last property holds with m odd, prime power or not. Both rows have a cost >1. Exchange them and permute columns to put costs `(r,1,1)` and `(1,s,t)`, with `r,t>1, s≥1`. Write the output as `(X,Y,Z)`. In an all-mixed match (`s>1`) we may order the last two paid denominators in A increasingly; when s=1 the common paid column is Y.

A column `r/L + 1/M = 2/X` with `(r,L)=1` has

    2L = rX+a,    2M = X+r a',    aa'=X²,    (a,r)=1.

Indeed `r|2M−X` by clearing, and `(2L−rX)(2M−X)=rX²`. Conversely these conditions with integrality give the paid column. Thus choose positive `aa'=X², bb'=Y², cc'=Z²` with both factors of the same parity as their slot. Require `(a,r)=(b',s)=(c',t)=1`. Put

    U=rX+a,   W=Y+s b,   V=Z+t c,
    r/U + 1/W + 1/V = 2/p.                                      (2)

These are twice the reduced denominators in A; (2) forces the other row by the column equations. The least needed m is `lcm(r,s,t)`, since larger common scaling cancels. In particular all of U,W,V are even.

**Cutoff.** Put `L=min(W,V), J=max(W,V), D=2/p−1/X`. Then

    1/L+1/J = D + a/(XU).

If `2X<p`, positivity forces `r<p a/(p−2X)≤pX²`; also `L≤2pU≤2p(pX³+X²)=:H` by integrality of the numerator over pU. If `2X>p`, `L≤2pX/(2X−p)=:H`. Crucially **`1/L≠D`**. Every expansion `2/p=1/X+1/L` comes from `(2X−p)(2L−p)=p²`; all positive divisors are 1 mod 4, so L is odd. This is the 4-specific stop at a limiting two-term expansion. If `1/L>D`, then `a/(XU)>1/(pXL)`, hence `r<pXL`. If `1/L<D`, then `J≤pXL`, so `r≤2LJ` by reducing (2) (`gcd(r,U)=1`). Thus in this second regime `r≤2pXH²`. With r bounded, `J≤pUL` by subtracting `1/L` in (2). This bounds every cost in terms of T, hence p, without a prime support restriction. It is not a bound on a common scaling of a match.

For `m=q^k`, q an odd prime, both r and t are positive powers of q. Reducing the cleared (2) mod q, using `q∤U`, gives

    q | (2Z−p)Y−pZ                       if s>1,
    q | (2Z−p)(Y+b)−pZ                   if s=1.

In the latter case B likewise gives `q|(2X−p)(Y+b')−pX`. The common-column integers are nonzero by the even-denominator argument. The all-mixed integer is nonzero since `1/Y+1/Z=2/p` would give `1/X=2/p`. These controls do not assume `q∤pXYZ`.

## 3. Falsifier (EVIDENCE)

At **2521 and 3361** (both 1 mod 840) the complete reverse test gives 9 and 15 sorted ordinary triples respectively, and no joins (1) at any odd prime power, even allowing a common paid column. Also none at 97, 193 or 577. At 13 prime powers matter: one hit at 27 uses `(90,3780,49140)` and `(270,140,1820)`, giving `(5,10,130)`.

Replay from root, Python integers, SymPy 1.14 factor proposals checked for primality below 2⁶⁴ and product, one lane, no independent replay:

    ulimit -v 500000
    timeout 90 uv run --offline --no-project --with sympy python -B scripts/z100_multiple.py 13 97 193 241 409 577 2521 3361

The reverse search is only to **refute** supply. Generate sorted targets by `p/4<x≤3p/4`, `h=4x−p`, `(hy−px)(hz−px)=(px)²`; `x<p`, so every smaller factor is `p^i d, i=0,1,2, d|x²`. Try every orientation. Use the q restrictions above. Loop b,s (`W≤H` when all mixed), a,r. The positive residual `1/V=2/p−1/W−r/U` decreases in r. When V is integral recover `c=gcd(V−Z,Z²)` since `V−Z=t c` with `(t,c')=1`; check parity, `t=q^j>1`, and both actual rows using rational arithmetic. No bound on k is supplied by the user or assumed.

## 4. Screens and gap

| Screen (`data/z58/screens/`) | Test |
|---|---|
| F1 odd squares | (1) targets ordinary ES, not a pure ET type at composites; scaled solutions are possible there. No square-sensitive forcing step has been obtained. |
| F2 8/131, 8/241 and R₈ zeros | The parity stop uses 2/p binary denominators. At 8 the half-sum is 4/p, **not** 2/p; neither existence nor a C-even conclusion is transported. At 241 even the output slot 63 is odd. |
| F3 composite zeros | No claim at the 285 composites or that a normalized solution at a multiple is primitive at p. |
| F4 restricted primes | 409 admits a common-paid match, 577 does not, despite both being (★) zeros. No dependence on positivity of (★) or 𝔊*. |

B1–6: unbounded m before the proof; p fixed, no mean, no main-term inference from many rows, no signed solution or coset coverage. The remaining tie is (1) in **all three** columns, not just disjoint prime support. Universal supply at odd prime powers already fails. The next adverse test is whether allowing genuinely overlapping unpaid profiles at composite m buys anything other than encoding a known T back into two rational points. A forward construction, not reversal of the enumeration, is needed.

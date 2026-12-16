## §0

Result: On actual equal-multiplier reflections in the `μ=1, k>p` branch, a unit-orbit test at *any* even delay extracts an ordinary solution for four; the test can be replaced by a single divisibility when `s=1`. A hard-prime example uses both full marks, with neither specializing on its own labels.  Label: PROVED (elementary, relative to the HJ dictionary in `DEDEKIND_ES.md` §4 and quadratic reciprocity).
Scope: A sufficient subcase of the reflected criterion, not existence of such pairs at arbitrary primes, not an implication from local tests, not a proof of ES. No priority claim.
Review: internal hostile Astra, `data/z112/xreview/REVIEW_HINGE2.md`, same model, cross-lab review owed.
Triage: NULL (restricted transfer and example)
STATUS delta: none

# HINGE2 — reversing an actual reflection

| Screen (`data/z58/screens`) | Scope |
|---|---|
| F1 odd squares | We use a nontrivial negative character at the fixed prime. The negative Jacobi condition is impossible on units at an odd square, not an exclusion of scaled solutions. |
| F2 numerator 8 | Even an exact pair at `8/241` can miss the transfer test. The output uses 4, not 8. The §3 example is not marked at 8 and its displayed ordinary word uses a factor 4 insufficient for 8. No assertion on the C-even line. |
| F3 composite zeros | No composite base, in particular neither 4545 nor any of the 285 composite zeros. |
| F4 prime line zeros | No claim that any one line succeeds at all primes. The test can succeed at 193, a zero of the `b=1` line. |

## 1. A fixed prime and the positive conic

Work at a fixed prime `p≡1 (8)` and use the orientation `μ=1` of [CONTACT](../z110/CONTACT.md) §11, complementary to [MIRROR](../z111/MIRROR.md) §18. Let `A,B,k` be positive, `gcd(A,B)=1`, `p∤ABk(A+B)`, `F=(A+B)/k` integral. The global conditions at **one even** `M≥2` are

    4AB | p^{M+1}+k,       4AB | 1+k p^{M−1}.                     (1)

There is no lower bound on `v₂(M)` beyond this. Require `k>p`. Then `k≡3 mod 4` and `p^{2M}≡1 mod 4AB`. Put

    A=a a′,    B=b b′,    (k−p)/2=e ab,    (k+p)/2=u a′ b′,
    H=e u F²,              D=H−1.                                (2)

Indeed `4AB|k²−p²` and the two half-factors are coprime. The prime factors of `ab` are odd, with `p^M≡−1` at their full powers in `ab`; in particular `a≡b≡1 mod 4` since their orders are divisible by 4. At odd factors of `a′b′` the sign is positive. We do **not** infer `2|u`: the dyadic mark can hold without `4a′b′|k+p`.

Write `χ` for the quadratic character modulo p. We have `χ(AB)=−1`. For an odd prime `q|AB`, `−kp` is square modulo q by (1), hence `(q/k)(q/p)=1` by reciprocity with Jacobi symbols. If `2|AB` then `k≡7 mod 8`, giving the same relation at 2. Multiply, using `AB≡−B² mod k`, to obtain the assertion. Thus `χ(H)=−1` by (2), and `H>1`.

Order `A>B`. The factorization

    (Fu a′−b)(Fu b′−a)=(1−H)ab

follows by expanding and using `F(eab+u a′b′)=A+B`. The first factor is divisible by a, the second by b (reduce the identity for `A+B` and cancel `b′,a′` respectively). They have opposite signs and the first must be positive, else `A<B`. Hence for positive d,s,

    Fu a′−b=d a,      a−Fu b′=s b,       d s = D,
    a=Fu b′+s b,      a′=d b′+Fe b,      p=ud b′²−es b².           (3)

The second line follows by substitution. In contrast to `μ=p`, the matrix taking `(b′,b)` to `(a,a′)` has determinant **one**, not `p²`. Formula (3) gives `p∤D` (otherwise both terms would be divisible by p) and `χ(D)=χ(eu)=−1`.

## 2. Returning at the determinant

**Proposition.** Given (1) with `k>p`, if `D|p+r` for some positive divisor r of H, then ES holds at p. In particular it suffices to have

    s=1,           b²≡1 mod d.                                   (4)

This works without any ceiling on the labels, their ratio or k. One source of (4), still requiring `s=1`, is that the orbit of `(b′,b)` under the matrix

    U = [[2H−1, 2Fe], [2Fud, 2H−1]]

contains a vector `(x,±1)` for an integer power of U of either sign. No marks on the transformed vector are required.

**Proof.** Write `g=(p+r)/D`, `T=H/r`. Then

    p = T r g − r − g,        χ(Tr−1)=−1.                         (5)

Use [DEDEKIND_ES](../../DEDEKIND_ES.md) §4, Theorem 4.5 on the word `[[g,T,r]]` when the three entries are at least 2: one of `r,g,T,Tr−1,Tg−1` is divisible by 4. These alternatives suffice directly. For `4|g`, for example, use the ordinary Type II mark `4(Tr−1)|p+r`, labels `Tr−1,1`, multiplier r. For `4|T` use labels `r,g` and multiplier `r+g` in Type II; for `4|Tr−1` use `pT+1=(Tr−1)(Tg−1)`, labels `Tg−1,1`, multiplier T in Type I. Swap r,g for the remaining cases. See CONTACT (15) at order one for the denominators; for sufficiency of the fractions no primitive normalization is needed.

If `g=1` then `D=p+r`, `r|p+1` and `χ(r)=−1`; if `r=1` then `D|p+1`; if `T=1` then also `D|p+1` since `D=r−1`. Each gives a negative divisor of `p+1`, hence a prime `3 mod 4` in `(p+1)/2` by reciprocity. This is the boundary case of DEDEKIND_ES §4.2.

In (4), `d=D` and `p+e≡e(1−b²)≡0 mod D`, so take `r=e`. The unimodular U preserves `ud x²−e y²` by expansion; its second row modulo d is `(0,1)`. This proves the orbit assertion. In that case (5) has `g=u x²`, `T=u F²`.

**Scope.** The point of the orbit calculation is to remove a large vector using a *small* coordinate elsewhere in the orbit, without requiring the actual signs for the smaller vector. Just asking for (5) is a five-slice search. Nothing here forces a hit on the conic or puts the vector in the required orbit. On any attempted extension using `D|p+r`, the moving residue test on a divisor of H is still present (B2 of FRONTIER); the signs alone do not provide it.

## 3. A backward example with full support

At the hard prime `p=381975699289≡289 mod 840` take `e=311,u=99,F=3,s=1,d=277100`. Start with `(x,1)=(118,1)`, use `(b′,b)=U(x,1)`, then (3) to give

    (a,a′)=(38846129849,36243373751533),    (b,b′)=(19423047401,65397584),
    k=469305357712754374562567,    M=139715914766827651363887161532896100.

The marks (1) both hold at `v₂(M)=2`; neither ordinary mark on `A,B,k` holds. Nor do both marks at 8. Here `u` is odd. Using (4) gives the ordinary word with `g=99·118²≡4 mod 8`, `T=891`, `r=311`, yielding denominators

    95493924900, 117287750410328818881, 32500435638702115711925100.

For comparison `(p,k,A,B,M)=(193,323,645,1,14)` has `s=b=1`. The `8/241` control `(k,A,B,M)=(1047,2093,1,66)` has `s=5,b=1,H=496`, with **no** `r|496` giving `495|241+r`. These two controls use shallow M, again no ordinary mark on the original labels.

Replay (one author engine, trial division for primality, modular powers on the full product, exact fractions, and direct denominator checks at `8/131,8/241` as in MIRROR §6):

```
ulimit -v 600000; timeout 12 uv run --offline --no-project python -B scripts/z112_hinge2_reflect.py
```

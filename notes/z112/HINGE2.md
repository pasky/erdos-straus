## §0

Result: On actual equal-multiplier reflections in the `μ=1, k>p` branch, a unit-orbit test at *any* even delay extracts an ordinary solution for four; the test can be replaced by a single divisibility when `s=1`. A hard-prime example uses both full marks, with neither specializing on its own labels.  Label: PROVED (elementary, relative to the HJ dictionary in `DEDEKIND_ES.md` §4 and quadratic reciprocity).
Result B: At every fixed prime `p≡1 (8)` both opposite marks with *the same prime multiplier* can be forced globally on separate rows sharing the entire negative anchor `(p^{2^w}+1)/2` and a comparable positive anchor, for unbounded dyadic depth w. Even matching their shapes and scales to arbitrary precision and stripping arbitrarily high perfect powers need not transfer. Label: PROVED rel. Dirichlet and fixed-AP PNT, Bombieri–Vinogradov, the lower linear sieve, quadratic reciprocity.
Scope: A is a sufficient subcase of the reflected criterion, not existence of such pairs at arbitrary primes. B uses **different** labels on the two rows, not a common direction as in CONTACT §11. No proof of ES. No priority claim.
Review: internal hostile Astra, `data/z112/xreview/REVIEW_HINGE2.md`, same model, cross-lab review owed.
Triage: METHOD-CX (global marked rows without the final common-label condition)
STATUS delta: none

# HINGE2 — reversing an actual reflection

| Screen (`data/z58/screens`) | Scope |
|---|---|
| F1 odd squares | We use a nontrivial negative character at the fixed prime. The negative Jacobi condition is impossible on units at an odd square, not an exclusion of scaled solutions. |
| F2 numerator 8 | Even an exact pair at `8/241` can miss the transfer test. The output uses 4, not 8. The §3 example is not jointly marked at 8 and its displayed ordinary word uses a factor 4 insufficient for 8. B works even at `8/241`. No assertion on the C-even line. |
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

The second line follows by substitution. In contrast to `μ=p`, the matrix taking `(b′,b)` to `(a,a′)` has determinant **one**, not `p²`. Since `χ(H)=−1`, `p∤D`. Formula (3) gives `χ(ud)=χ(es)`, so `χ(D)=χ(eu)=−1`.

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

## 4. Which labels have to agree?

Now use `μ=p`, `h=4 or 8`, `p≡1 (8)` prime. We ask for **both** global marks, on two labelled rows:

    A=U a, B=V b,       C=U c, D=V d,
    k|A+B,  k|C+D,      (A,B)=(C,D)=1,   p∤ABCDk(A+B)(C+D),
    hAB | 1+k p^{M+1},              hCD | p^{M−1}+k.                (6)

The letters start afresh; all labels and multipliers are positive integers and `M≥2` is even. Call U,V anchors. Let `W=p^M`. The product `hUV` divides both `W+pk` and `1+pkW`, so `W²≡1 mod hUV`. But the private labels a,b,c,d need not see an involution. The obstruction to simply deleting them is additive: `k|U+V` is required on the smaller labels. If that holds, we have a CONTACT pair on the anchors alone: the second mark gives `χ(UV)=−1` by the Jacobi calculation of §1 at odd order `M−1`, hence `p∤U+V`. With `W≡1 mod hUV` this pays outright; for mixed signs we may use the dyadic criterion of CONTACT §11 when its shape and depth requirements hold. Conversely, since `gcd(k,UVabcd)=1`, `k|U+V` holds if and only if `a≡b mod k`, equivalently `c≡d mod k`. Both congruences are then automatic. Even without them,

    k | ad−bc.                                                     (7)

Thus `|ad−bc|<k` suffices to identify the original primitive labels exactly, another route to CONTACT. The phase conditions for its application are separate.

## 5. Whole negative and positive anchors at any fixed prime

**Theorem B.** Choose any positive integer J and any sufficiently large w (depending on p and J). Put

    U=(p^{2^w}+1)/2.

There is a prime `U<V<2U` and there are arbitrarily large primes k such that for **every** positive integer m with all prime factors `≤k^{1/5}`, we have (6) with

* `J|M`, `v₂(M)=w`, `W≡−1 mod U`, `W≡1 mod 2hV`. Neither mark holds with `2h` in place of h.
* `gcd(AB,CD)=UV`. Each private label is an **m-th power** and is `1 mod J`. The primes of these powers can be confined to disjoint sets of four primes per label, fixed even before k. In particular with even m the two rows also have the same square classes coordinate by coordinate.
* For any prescribed real `z>0`, there is a sequence with `Y→∞` on which `A,C∼zY` and `B,D∼Y`. Here w,k,m can be kept fixed. No relation between this precision and `p^{-M}` is asserted.

For example take `J` through factorials, w increasing, and `m=⌊k^{1/5}⌋!`. Both sign conditions at the shared product, the multiplier, the shapes and even high-power-free parts in the sense of removing whole m-th powers can be matched; in the latter assertion take m larger than all valuations in UV. The large multiplier is chosen **after** the anchors. It is larger than `U+V`: the deletion in §4 is not legitimate. Unlike the preselected-place certificates of MIRROR §§1–5,14–17, each row here meets its mark at every prime of its actual denominator product, including all new factors. Unlike CONTACT §§6–10, even the multiplier matches, on opposite sides of the reflection. The cost is two distinct directions, not one.

### 5.1 Preparing the primes

We have `χ(U)=1`; every prime divisor r of U has order `2^{w+1}` for p and `r≡1 mod 4`. Take `V≡3 mod 4` with `χ(V)=−1` in the indicated interval by the prime number theorem for one fixed reduced progression modulo `4p`. Take w large enough that `U>p+1` and `w≥max(1,v₂(J))`. Choose sixteen distinct primes q larger than `2pUVJ` with `q≡1 mod pJ` and `v₂(q−1)≤w`, by Dirichlet (one may specify exact valuation `max(1,v₂(J))`). Partition the primes into two sets of eight, each further split into halves of four.

Take a positive integer L with `v₂(L)=w`, divisible by J and by the orders of p at `2hV` and each q. Such L exists: `V≡3 mod 4`, `p²≡1 mod 16`, and the q were selected accordingly. Put `s_q=v_q(p^L−1)≥1`. Prescribe k in the reduced class

    pk≡1 mod U,       pk≡−1 mod V,       pk≡−1+h mod 2h,
    pk≡−1+q^{s_q} mod q^{s_q+1}     (all sixteen q).              (8)

At every odd prime of this progression modulus `k−1` is a unit. At U this follows from the orders, and at V and the q from their sizes. Also `k≡3 mod 4`. For prime k in the class, each q is a square modulo k: by reciprocity `(q/k)=(p/q)=χ(q)=1`. Likewise `(V/k)=−1` and `(U/k)=1`, using the individual primes of U. Hence `−V/U` is a square modulo k.

### 5.2 Getting the full square group rather than a character condition

Here are the sieve and group details. On this **fixed** progression of modulus N, for all large X there are `≫_N X/log²X` primes `X<k≤2X` with `(k−1)/2` free of prime factors below `X^{21/100}`. Indeed apply the lower linear sieve to the values `k−1` at these primes, omitting 2 and primes dividing N. At squarefree d composed of the sieving primes the main density is `1/φ(d)` by CRT. The linear sieve product condition is the usual Mertens estimate for `∏(1−1/(r−1))` over primes r above 2, omitting finitely many. At level `X^{46/100}` the total absolute remainder is `O_N(X/log⁴X)` by Bombieri–Vinogradov for primes, since the moduli are `Nd` with N fixed, the classes reduced and the main factor is `(li(2X)−li(X))/φ(N)`. The lower function is positive at `46/21>2`. These are the classical Bombieri–Vinogradov theorem and dimension-one fundamental sieve bounds, not a hypothesis on primitive roots or a varying progression.

For either set of eight fixed primes, only `O(X^{(6/7)(9/8)})` primes k in this interval can have the order of the subgroup they generate at most `X^{6/7}`. Indeed monomials with each exponent from 0 to `⌈X^{(6/7)/8}⌉` would collide modulo k. After cancellation there are `O(X^{6/7})` possible nonzero difference integers by taking exponent **differences**. Each has log size `O(X^{(6/7)/8})` and is nonzero by unique factorization. The constants can depend on the eight primes. We can therefore choose k in the sifted set with both subgroup indices `≤2X^{1/7}`. Each index divides `k−1` and is even by the square calculation. Thus it is exactly 2, proving that both sets generate **all** squares. In particular, for large X, raising to the m-th power is an automorphism there: the order `(k−1)/2` is odd and all its prime factors exceed `k^{1/5}`.

### 5.3 The private powers, then one exponent at every place

Use the first set of eight to realize `a/b≡−V/U mod k` and the second to realize `c/d≡−V/U mod k`, putting the first half of each set in its numerator and the second in its denominator. This works by the preceding group calculation even with exponents positive multiples of m: invert the denominator generators, then use nonnegative exponents on the m-th powers and add periods. Each exponent can be independently increased by multiples of `m(k−1)`. For any label the logs of the first two available factors have irrational ratio by unique factorization. Their nonnegative integer combinations with these fixed step sizes approximate every sufficiently large log to within any prescribed positive error: take a finite dense net of multiples of the first step modulo the second, then add nonnegative multiples of the second. Use this independently on all four private labels at targets `zY/U,Y/V,zY/U,Y/V`, with errors in logs tending to zero. This proves the claimed real approximation. Coprimality is automatic. Since each product has character `−1` and `χ(−1)=1`, neither sum can vanish modulo p.

Finally set `M=L y` with y odd. It suffices to impose, at the full powers of the private primes in ab and cd respectively,

    (p^L)^y≡−1/(pk)     on ab,            (p^L)^y≡−pk     on cd.

Both targets are 1 modulo `q^{s_q}` at their assigned q. Powers of `p^L` fill this group at every higher q-power by odd-prime binomial lifting: each further q-th powering increases the valuation of the difference from 1 by exactly one. Thus only a class modulo a power of q is prescribed on y. All the classes and oddness are simultaneous by CRT. Since `v₂(M)=w`, we have the negative sign on the **whole** U, not just at its radical; V and the dyadic sign were settled by L. Substitution of (8) gives (6) and exact failure at `2h` in both marks. This proves B. No averaging over the input p occurred; the auxiliary-prime sieve preceded the choice of the private exponents.

**Outstanding.** Even completely specifying the nonresidue on the shared part and keeping all private factors in the residue class `1 mod pJ` did not force the additive test after stripping. For this example some prime factor of `(k−1)/2` above the smooth range must still occur in the order of `−V/U` modulo k. The construction also works at `8/241`, so some arithmetic input not retained there is needed for an ordinary proof.

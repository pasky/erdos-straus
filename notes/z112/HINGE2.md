## §0

Result: A. On actual equal-multiplier reflections in the `μ=1, k>p` branch, a unit-orbit test at *any* even delay extracts an ordinary solution for four; the test can be replaced by a single divisibility when `s=1`. A hard-prime example uses both full marks, with neither specializing on its own labels.  Label: PROVED (elementary, relative to the HJ dictionary in `DEDEKIND_ES.md` §4 and quadratic reciprocity).
Result B: At every fixed prime `p≡1 (8)` both opposite marks with *the same prime multiplier* can be forced globally on separate rows sharing the entire negative anchor `(p^{2^w}+1)/2` and a comparable positive anchor, for unbounded dyadic depth w. Even matching their shapes and scales to arbitrary precision and stripping arbitrarily high perfect powers need not transfer at numerator eight. Label: PROVED rel. Dirichlet and fixed-AP PNT, Bombieri–Vinogradov, the lower linear sieve, quadratic reciprocity.
Result B′: The corresponding labels in B can have **identical prime supports**, with arbitrarily high common valuations and differences of valuations divisible by m. Label: PROVED rel. B's inputs.
Result C: At each Mordell-class prime, on two actual opposite rows one can attain equality in the determinant threshold (7), with the exact same **sum** as multiplier and overlap `k^{1−o(1)}`. Label: CONDITIONAL on Dickson's conjecture for eight affine forms, plus elementary arithmetic and QR.
Result D: A cubic factorization transfers two different fully marked rows with common prime multiplier at deep dyadic phase, with no shape restriction in the nondegenerate case; it can succeed when taking the coordinatewise gcd fails. Label: PROVED (elementary; compact-ratio variant rel. CONTACT §11, infinite example family rel. Dirichlet).
Result B″: At every fixed prime `p≡1 (8)` both marks can be forced globally with all D's valuation congruences, all the same supports, and just two primes failing the valuation inequalities. Label: PROVED rel. B's inputs.
Result E: With the exponent 3 in D replaced by an admissible odd m the same nondegenerate transfer is uniform, and one can force integral input labels, both full marks, and exactly **one** failure of integrality among the four factors of the projection. Label: PROVED rel. B's inputs for supply; transfer elementary. Here m may follow k, not necessarily m=3.
Result F: For k as in D, comparable label valuations (matching orientations, factor at most three) with a single nonidentity odd scaling mod `2^j`, `j≥3`, suffice at deep dyadic phase without a shape bound (exact cubing excluded). A two-vector test also works for arbitrary k. Label: PROVED (elementary).
Result G: With `k=C+2^a` and the overlap and dyadic hypotheses of §11, the positive-sign part of the shared factor of C gives an ordinary Type II solution for four, in either orientation. This can extract from an actual one-defect cubic pair. Label: PROVED (elementary; infinite example family rel. Dirichlet).
Scope: A, D, E's transfer, F and G are sufficient subcases, not existence of qualifying pairs at arbitrary primes. B, B′, B″ and C use **different** labels on the two rows, not a common direction as in CONTACT §11. C and the B variants are separate constructions. No proof of ES. No priority claim.
Review: internal hostile Astra, `data/z112/xreview/REVIEW_HINGE2.md`, same model, cross-lab review owed.
Triage: METHOD-CX (global marked rows without the final common-label condition)
STATUS delta: none

# HINGE2 — reversing an actual reflection

| Screen (`data/z58/screens`) | Scope |
|---|---|
| F1 odd squares | We use a nontrivial negative character at the fixed prime. The negative Jacobi condition is impossible on units at an odd square, not an exclusion of scaled solutions. |
| F2 numerator 8 | Even an exact pair at `8/241` can miss the test of A. A and G target four; D, E and F transfer at the given h. The §3 example is not jointly marked at 8 and its displayed ordinary word uses a factor 4 insufficient for 8. B, B′, B″ and the one-defect supply work even at `8/241`. C also includes `8/241` by its local hypotheses. No assertion on the C-even line. |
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

### 5.4 Same supports, even with arbitrarily high minima

**Theorem B′.** Fix also a positive odd integer S before w. We can replace U,V in B by comparable coprime anchors `U*,V*` containing the old U,V respectively so that

    rad A = rad C = rad U*,      rad B = rad D = rad V*,
    gcd(A,C)=U*,                 gcd(B,D)=V*.

All valuations on the common supports are at least S and **each difference of valuations is divisible by m**. The private multipliers of the anchors are still powers with the disjoint alphabets of B. The sign of W on `U^S` is negative and it is positive on the remaining common factors (so not constant on `U*`). We can also require the labels themselves to be S-th powers (S odd) by taking m divisible by S. The pure supports are matched before the private powers begin, without leaving any new prime factor to check.

**Proof.** Denote the two sets of eight numerator and denominator primes across the two rows by `Q₁,Q₂`. Use

    U* = (U ∏_{q∈Q₁} q)^S,          V* = (V ∏_{q∈Q₂} q)^S.

Take V in `(U,(1+ε)U)` and all q in the same interval `(R,(1+ε)R)` far above V and J, by fixed-progression PNT. For `(1+ε)^{9S}<2` these anchors are within a factor two. In L also include `U^{S−1}`, the order at `V^S` and all `q^S`; the dyadic part is unchanged. Then `s_q>S`, so the negative and positive congruences in (8) can be required modulo `U^S,V^S` respectively while keeping the q congruences as stated. As before `−V*/U*` is square modulo k, by oddness of S and the individual square characters. Use this new target in §5.3, and use the new anchors also in the real approximation. Choose k beyond `U*+V*` and as large as needed for any fixed prime factors of S. At each q solve for y at the **full** assigned exponent including the common S; at the other row the opposite target is automatic at precision S since both targets are 1 there. On `U^S`, raising `p^{2^w}` to any odd multiple of `U^{S−1}` gives −1 by the binomial theorem prime by prime. This proves all assertions. The unbounded extra exponents still occur on different sides of each prime. Their divisibility by large m gives no sign cancellation at a prime of the multiplier.

## 6. Exactly one step from identical labels

B gives no good upper bound for the determinant in (7). Next we hit its **first possible positive value**. This changes the mechanism: here the common part is large even on the log scale of each label, and the sums match exactly, rather than only having a common divisor. We no longer match all supports or have unconditional prime inputs.

**Theorem C (conditional).** Take any fixed prime `p>30`, `p≡1 (24)`, `p≡1 or 4 (5)` and `p≢−1 (7)`. This includes the six Mordell classes and also 241. For `h=4 or 8`, choose any positive real z. Subject to Dickson's conjecture for eight affine forms there are (6) with `M→0` profinitely and `k→∞`, satisfying

    A+B=C+D=k,          ad−bc=k,           A−C=D−B=UV,
    A/B,C/D → z,        gcd(AB,CD)=UV=k^{1−o(1)},
    W≡1 mod 4hUV,       χ(UV)=−1.                                (9)

The second mark fails with h replaced by `2h`. At any fixed precision `p^j`, `j≥1`, U and V can have **any** prescribed unit residues `u,v` with `χ(uv)=−1`. Thus even the entire sign at p can be carried on the common part. Compare the three non-reflected rows in CONTACT §§1–4, where different multiplier primes and different large primes per label were used.

In particular `|A/k−C/k|=UV/k`. With the two sums equal to k, (7) alone gives either identical rows or `|A/k−C/k|≥UV/k` by subtracting the sums. The equality here describes actual marks with different directions, not an implication from sufficient precision.

### 6.1 A common sum and the two private sign tests

Fix an integer `L>2p`, `L≡1 mod 840` with `Lu+1≡v mod p^j` by CRT. In this section L is a slope, not a period. Use positive integers n,t large compared to `Lp` and put

    U=x,     V=Lx+1,          E=p+n+t,
    p b=tU−1,                 p c=nV+L,
    d=b+U,                    a=c+V,
    A=Ua,    B=Vb,            C=Uc,    D=Vd.

For `k=Ua+Vb=Uc+Vd` we have `pk+1=EUV` and `ad−bc=k`. Arrange `v₂(E)=v₂(2h)`. The four values

    q = a, b, c/2, d

will be primes `3 mod 4`, all squares modulo p, with each `(q−1)/2` also prime. We will take them so large that these four half-periods are distinct and larger than `U,V` and any preassigned divisibility requirement J on M. We require in addition

    (−P/a)=1,      (−Q/(c/2))=1,
    P=tL+(n+p)(t+L),     Q=(t+p)L+n(t+p+L).                     (10)

Indeed, modulo a substitute `V≡−L/(n+p)` in `pk≡p V b`; this gives `−pk≡−P/(n+p)²`. Modulo `c/2` substituting `V≡−L/n` in `pk≡p V d` gives `−pk≡−Q/n²`. Take x large after n,t so these computations involve only units where needed.

One private sign in each row suffices. The two labels in each row are coprime: for example `p b=tU−1`, `p a=(n+p)V+L` and `(V,L)=1`; the private primes are distinct, larger than V, and d is odd. The products have character −1 modulo p. Thus k is a p-unit and is odd, `k≡−1 mod 4`. For each odd prime r of the label product `(−pk/r)=(r/k)(r/p)`. The right side at 2 is 1 since `k≡−1 mod 8`. Multiplying with multiplicities over either label product Z gives `χ(Z)(Z/k)=1`, because the labels sum to k. The odd primes of UV already have positive sign by `pk+1=EUV`. So both b and d also have the required signs. In particular (10) is **not** four independent prescriptions at two primes of auxiliary moduli. When using reciprocity one must retain the primes of P and Q that divide p: `p|P,Q` follows from `tu≡1,nv≡−L` and `v≡Lu+1` modulo p.

### 6.2 Local preparation of the eight affine forms

Choose x modulo `p^{max(2,j)}` lifting u. We can prescribe `b,c mod p` independently via t,n modulo `p²` since U,V are units there. Choose b so that `b,b+u` are nonzero squares neither equal to 1; choose c so `c,c+v` are nonzero squares, `c≠2,c+v≠1`. These choices exist: for any nonzero shift the number of simultaneous nonzero squares is at least `(p−5)/4` by the quadratic character correlation `∑χ(y(y+u))=−1` (substitute `1+u/y` off 0). The factor 2 is square. This ensures integrality of all four q at p and nonvanishing of the eight forms there.

At 2 take `x≡0 mod 8, n≡5 mod 8, t≡2 mod 8`, lifting t to arrange the stated valuation of E. Then `b,d≡7 mod 8`, `c≡6 mod 8`, `a≡7 mod 8`; the half-periods are all odd. At 3 take `x=n=t=0` modulo 3. At 5 take the same for `p≡1`, and `x=1,n=t=4` for `p≡4`. At 7 take `x=t=0` with `n=0` except `n=1` if `p≡4`. Direct substitution using `L≡1` gives `q≠0,1` at each of these odd primes (also replayed by `small_classes()` in the §3 command).

At primes `r>7` other than p dividing `L(p+1)(L−p)(L−2p)` prescribe t not 0 or `−p`, and n not `0,−p,2p` modulo r. These conditions suffice so that, at **every** `r>7` other than p, any q constant as a function of x is neither 0 nor 1 modulo r. In detail the b,d constants are `−1/p`; for `r∤L` the a and `c/2` constants would be `L/p,L/(2p)`; for `r|L` they are `(n+p)/p,n/(2p)`.

Use two more distinct primes `R,S` sufficiently large in terms of p,L. At R set `t=1,n=−p−L/(1+L)` modulo R, giving `P=0,Q≠0` since `P−Q=p(t−n)`. Lift n to get `R∥P`. At S interchange n and t to give `S∥Q,S∤P`. These congruences are reduced where needed: the slope of a at R and of `c/2` at S is nonzero. All the n,t prescriptions are CRT choices. Choose n,t in the progressions tending to infinity with `n/t→z`. For each pair so chosen we now fix the progression of x before applying Dickson.

At every remaining odd prime dividing PQ except R,S, fix a class of x avoiding all eight zeros; the small primes and p have already been handled, and elsewhere there are at most eight exclusions. At R choose x satisfying the same avoidances and giving the first sign in (10). Indeed the sign for prime a is determined by the fixed dyadic class and the classes at the odd primes of P by QR, and the one factor `(a/R)` is still free, with `(R−1)/2>8` choices of x for either sign since a is nonconstant there. Likewise S gives the other sign independently. Retain the progression at 2 and p with sufficient precision as above. The eight functions of the progression variable are integral affine forms, each of positive slope. No prime is a fixed divisor of their product: at primes of the step by construction, otherwise by the same root bound including the constant checks.

They are pairwise nonproportional. The roots in U for the b,d forms are `1/t,(p+1)/t` and the same two with denominator `t+p`; the roots in V for the `c/2,a` forms are `−L/n,(2p−L)/n` and `−L/(n+p),(p−L)/(n+p)`. The first four tend to `U=0`, the second four to `U=−1/L`; each group is distinct for sufficiently large n,t by comparing the indicated fractions. This verifies all hypotheses for the asserted Dickson input. Take x arbitrarily large on its progression with the eight primes. The half-period size and distinctness requirements follow from the slopes for n,t sufficiently large.

### 6.3 Simultaneous global marks

For each of the four primes q, p is a nontrivial square of prime order `(q−1)/2` by QR and size. We have checked that `−pk` is a square there as well. Choose M by CRT, imposing `p^M≡−1/(pk)` at a,b and `p^M≡−pk` at `c/2,d`, and requiring M divisible by `2J` and the order of p modulo `4hUV`. This is possible since the four distinct prime periods exceed `U,V,2J,4h`, hence do not divide the latter order. On the common factors `W≡1`, and the single extra factor 2 in c is paid by `v₂(E)=v₂(2h)`. At twice the requested numerator that bit is missing in the second row. This proves (6) on the full products, not just at the safe primes.

Finally let J run through factorials. Take x so large at each step that `log E=o(log x)` along the sequence. Then `UV=(pk+1)/E=k^{1−o(1)}`, and the ratios tend to z since they are asymptotic to `(n+p)/t` and `n/(t+p)`. This proves (9). The mark on the anchors alone does not work with this k: `U+V<k`. The transfer missing in C is therefore not a choice between two primitive representatives of one direction, but an actual change of direction.

## 7. A cubic transfer without equality of labels or a shape bound

A solution of the additive test after stripping can be hidden even from the **largest** common anchors. Here is a different test, in terms of just valuations and the common multiplier, not their discrete logarithms. Keep (6). In particular `p≡1 (8)` is prime, `h=4 or 8`, and both actual marks are required.

**Theorem D.** Require that k be a prime (also allowed: a power of an odd prime `3 mod 4`). Suppose

    A=R³T,   C=RT³,      B=S³Z,    D=SZ³                          (11)

in **positive integers**. If neither pair `(R,S),(T,Z)` is `(1,1)` then

    k < p⁴,                      hRSTZ < p^10.                    (12)

If in addition `2^{v₂(M)}>p^10`, or simply `W≡1 mod hRSTZ`, then `h/p` has three positive integer unit denominators. In particular no rate of approximation, restriction on the ratios, or bound on k has to be imposed. The two rows need not have the same direction. If one pair is `(1,1)`, the two rows just differ by coordinatewise cubing; the proof still gives a projected common pair but not (12).

The integer condition is elementary. For each prime separately put `x=v(A), y=v(C)`, and do the same for B,D. Require

    y≡3x mod 8,          y≤3x,    x≤3y.                           (13)

Indeed the valuations on the right in (11) are `(3x−y)/8,(3y−x)/8`. The two nonnegativity tests will matter below.

**Proof.** Modulo k the two ratios `r=R/S, t=T/Z` satisfy

    r³t=rt³=−1.

All entries are units since k divides both sums of coprime labels. For k prime, `k≡3 mod 4` by (6). For either allowed k the order of its unit group has dyadic part 2. Thus `r²=t²` gives `r=±t` (the only square roots of unity modulo an odd prime power are `±1`). The plus case would give `r⁴=−1`. Hence `r=−t`, `r⁴=1` and the ratios are opposite signs. Interchange the two pairs **for the projection** if needed so that r is negative. In particular

    k|R+S,        k|T−Z,          k|RT+SZ.

Crucially `RSTZ` divides **both** `AB,CD`. So the projected pair `R,S` already has both marks, and so does `RT,SZ`. The pairs are primitive by (11) and `gcd(A,B)=1`. Neither sum is divisible by p, by the Jacobi calculation of §4. In terms of the two ratios the first projection before any interchange takes the positive eighth root of `(A/B)^3/(C/D)`, and the other possible negative-sign projection uses the reversed quotient. In particular, even in the cubing case, along a sequence with both input ratios in a compact subinterval of `(0,∞)` and `2^{v₂(M)}→∞`, CONTACT §11 suffices on the selected projection.

For the uniform bound use the congruence `p²k²≡1 mod hRSTZ` from the joint marks. Write

    K=(p²k²−1)/(RSTZ),           h|K.

For this bound only, order `R≥S,T≥Z` independently. This preserves the product and each ratio sign mod k; there is no assertion that it preserves the original rows. Then `R≥k/2`, and `T>Z` by nondegeneracy and primitivity, so `T>k`. It follows that

    KSZ < 2p²,       k | KS²Z²−1,       KS²Z² < 4p⁴/K ≤ p⁴.

The middle divisibility uses `R≡−S,T≡Z mod k` in `K RSTZ≡−1`. The multiple is positive. This proves (12), using `hRSTZ≤p²k²−1` for the second bound. The order of p modulo `hRSTZ` divides `2M` and is below `p^10`; under the cutoff it divides M. Consequently `W≡1` on this modulus. Thus `hRS|1+pk` on the negative-sign pair, giving the ordinary denominators `pvRS,vfR,vfS` with `f=(R+S)/k, v=(1+pk)/(hRS)`. This last step also works for the positive W test alone, without the bound. ∎

**An actual family.** Let `q=83,r=103,s=11,k=19`, and set

    R=qr,     T=qs,      S=Z=1,       h=4.

Then `R≡−1,T≡1 mod k`. There are arbitrarily large primes `p≡1 mod 840` (take p larger than the fixed labels and sums) with `q⁴|1+pk` and at both `ℓ=r,s` the valuations of `1+pk` and `p^{ℓ−1}−1` exactly one. Indeed prescribe `p≡−1/k` at q to precision four and at each ℓ to precision one, then avoid at most two values of the next digit by the nonzero derivatives. Use CRT and Dirichlet. Take M arbitrarily dyadically divisible, with `p^M≡1 mod 8q⁴rs` and

    p^M≡−1/(pk) mod r³,          p^M≡−pk mod s³.

To see compatibility start with a multiple of `2^j·82·83³·102·10` for large j. This step is prime to r,s and the powers at both places fill the principal units by the exact valuations, so choose the multiple by CRT. This gives (6) on the **full** (11). The original products contain `r³` and `s³` respectively, so neither ordinary Type I mark holds there. Also neither Type II mark holds there since neither r nor s divides `k²−1`. Further `gcd(A,C)=q⁴rs≡−q² mod k`, so the sum with 1 on the gcd labels is **not** divisible by k. The projected ordinary mark does hold, and is not divisible by `8RS` since `pk≡3 mod 8`.

A finite replay at `p=154462197709681`, `M=3325705343880285·2^473`, is `projection()` in the §3 command. It includes trial-division primality, the full two modular powers, failed ordinary tests on the original labels and the projected unit fractions. The family illustrates the transfer, not a way of forcing the desired residues of an arbitrary input p.

## 8. The valuation congruences with two exceptions to nonnegativity

**Theorem B″ (separate construction, same inputs as B).** At any fixed prime `p≡1 (8)` and either h, for any J and all sufficiently large w we can have simultaneously:

* (6) with prime k, `J|M`, `v₂(M)=w`, and (if desired) `2^w>p^10`. Both marks fail with `2h` in place of h.
* `rad A=rad C, rad B=rad D`, every nonzero valuation at least any preassigned odd integer b. The congruence of (13) holds **everywhere**, and all inequalities of (13) hold except at exactly two primes, one violation in each direction.
* In the **rational** factorization (11) the ratio `R/S` has negative sign modulo k and can approach any prescribed positive real number, with k fixed. There is no claim of simultaneous real control of both input directions here.

The assertion is about two exceptions to the inequalities, not two exceptions to either global mark. The violations can be arbitrarily large. This is still insufficient even at `8/241`.

**Proof.** Here b denotes the preassigned odd lower bound, not a private label of §4. Use a prime Q greater than `p+1` such that `χ(Q)=−1` and `Q≡1+2^{w+1} mod 2^{w+2}`. This is Dirichlet, and p has order of dyadic part `2^{w+1}` at Q by reciprocity. Take 33 further distinct large primes `3 mod 4` of character +1 modulo p, all greater than `p+1`, distinct from Q. Fix one as V; the other 32 are candidates for two active primes. As in §5 choose L divisible by J with exact dyadic part `2^w`, containing all odd parts of the orders at these primes and Q, and also the b-th powers of all 34 primes and `Q^{3b}V^{3b}`. Then `p^L≡−1 mod Q` and `p^L≡1` at V and the candidates. At every such prime r put `s_r=v_r(p^{2L}−1)>b`, so the same signs hold through precision `s_r`.

Use a prime `k≡(h−1)/p mod 2h`, `pk≡1 mod Q^{s_Q}`, `pk≡−1 mod V^{s_V}`, and `pk≡−1+r^{s_r} mod r^{s_r+1}` at the candidates. As in (8) the progression is reduced with no odd modulus prime dividing `k−1`. We have `(Q/k)=−1` and all the other primes are squares modulo k. Apply §5.2 simultaneously to **every eight-element subset** of the 32 candidates, a fixed finite union. Each such subset generates the whole square group, and the order of that group has at most four distinct prime factors since each exceeds `k^{1/5}`. In a cyclic group an element failing to generate lies in a subgroup of prime index. Each of the at most four maximal proper subgroups thus contains at most seven candidates. Choose two of the remaining individual generators, q and r.

Take positive i,j and set

    A=Q^{3b} q^{3b+8i} r^b,         B=V^{3b},
    C=Q^b q^b r^{3b+8j},            D=V^b.

By construction `s_Q,s_V≥3b`. Each sum can be made 0 modulo k by choosing i or j, since Q is nonsquare, b is odd, k is 3 modulo 4 and the eighth powers of q and r still generate the squares. The products have negative character modulo p, so the sums are p-units. The rational factorization reads

    R=Q^b q^{b+3i}/r^j,      T=r^{b+3j}/q^i,      S=V^b,    Z=1.

Thus `R/S` is the negative sign by the same calculation as D, using `(Q/k)=−1`. The two exceptional primes and all congruences in (13) are explicit. Increase i,j independently in their classes modulo `k−1`; the irrationality of `log q/log r` allows `R/S` to approach any positive real by taking differences of the two progressions in logs, both indices tending to infinity.

Finally require `M=L y` with y odd. On Q and V the needed signs are already valid to full precision. At q solve for `W=−1/(pk)` through the high exponent on A, and at r for `W=−pk` through the high exponent on C. Both are principal-unit lifts as in §5.3; at either place the other row needs only precision b, already satisfied. This proves the claimed simultaneous marks. These rows have rational eighth roots in the projection calculation, but it does not follow that the **reduced** root labels inherit the marks: the valuations in their denominators at q or r can exceed the common budget. In fact k is arbitrarily large at fixed p, unlike (12). The inputs do not establish an integral (11) at an arbitrary prime.

## 9. A movable exponent leaves just one denominator

**Theorem E.** Keep (6), require k prime, put `N=(k−1)/2`, and take an odd `m≥3` with `gcd(m²−1,N)=1`. Consider the exact factorization

    A=R^m T,    C=R T^m,    B=S^m Z,    D=S Z^m.                  (14)

1. If all four factors are positive integers and neither `(R,S)` nor `(T,Z)` is `(1,1)`, then **the very same** (12) and transfer of §7 hold, regardless of m. In particular no condition like `m=o(2^{v₂(M)})` is needed.
2. At every fixed prime `p≡1 (8)` for either h, any positive J, any odd `s≥1` and all sufficiently large w, we can force (6) with `J|M`, `v₂(M)=w`, arbitrarily large prime k, and (14) with all factors positive rational and neither pair `(1,1)`. Three factors are integers. The fourth is the reciprocal of a power of **one prime** q. The corresponding labels in the two rows have identical prime supports, all nonzero valuations at least s. Each mark is exact at h in the sense of failing at `2h`. The exponent m is chosen **after** k, and can be arbitrarily large and `3 mod J`. In fact m can also be taken congruent to 3 modulo `⌊k^{1/5}⌋!`. The valuation congruences `y≡3x mod 8` hold too (take `8|m−3`), but not the ratio bounds of the **fixed** cubic problem. No real matching is asserted here.

This uses the freedom in m twice: to make the large exponents at the good primes land on the prescribed side, and to meet the sum condition at k. In valuation language, at each coordinate pair `x,y` as in (13) the requirements for (14) are that

    (mx−y)/(m²−1),       (my−x)/(m²−1)                            (15)

be nonnegative integers. In part 2 they are integers everywhere. Only one entry at one prime is negative. The global marks in (6) are not weakened at this prime.

**Proof of transfer.** As in D, write `r=R/S,t=T/Z` modulo k. Then `r^m t=rt^m=−1`, so `r^{m²−1}=t^{m²−1}=1`. Since the unit group has order `2N`, both are signs and they are opposite. The proof of (12) and the extraction use only these opposite signs and the divisibility of both products by `RSTZ`, which (14) supplies. This proves part 1.

**Proof of supply.** Use Q as in §8 (nonresidue with the specified order depth), and a pool of 32 large primes of character +1 and `3 mod 4` as there. Use the same L, taking it divisible by the `(s+8)`-th powers of Q and all pool primes. Write `s_r=v_r(p^{2L}−1)>s+8` for each of them. As there, choose the prime k with

    pk≡−1+h mod 2h,     pk≡1 mod Q^{s_Q},
    pk≡−1+r^{s_r} mod r^{s_r+1}     (each pool prime r).

Choose k large compared to the pool, J and s. Sections 5.2 and 8 give two distinct pool primes q and v which are each generators of the square group of order N. Every prime factor of N is above `k^{1/5}` and there are at most four. The character of Q modulo k is negative and that of `−Q^s` positive. In that square group choose

    z≡−log_q(v^s) mod N,    z>0;       c≡log_q(−Q^s) mod N.

These are discrete logarithms to base q, not natural logs. The key is that z is a **unit** mod N since `v^s` is a generator (s fixed before k). We will take

    R=q^{b+mz},      S=Q^s,      T=q^{−z},      Z=v^s,             (16)

so `T/Z≡1` and we want `R/S≡−1`. This requires

    m≡(c−b)/z mod N.

For each prime of N there are at most two excluded values modulo that prime for b, those giving `m≡±1`. By roughness these exclusions remove at most eight values from the **nine** integers `s,…,s+8`. Choose b among the survivors and m in the resulting progression, with all the further congruences of the theorem by CRT. This gives the two sum conditions. Explicitly (14) is

    A=q^{mb+(m²−1)z},      B=Q^{ms} v^s,
    C=q^b,                  D=Q^s v^{ms}.

The labels are integral and primitive in each row. Neither sum vanishes at p by the negative character of each product and `χ(−1)=1`.

To lift, take `M=L y` with y odd. At q solve for `W=−1/(pk)` at the high first exponent. At Q solve for `W=−1/(pk)` to precision `ms` by prescribing `(-p^L)^y≡1/(pk)` there, using oddness of y. At v solve for `W=−pk` to precision `ms`. Each is the principal-unit lift of §5.3 since `v_r(p^L−1)=s_r` at the positive places and `v_Q(−p^L−1)=s_Q`. The opposite targets at the low powers are automatic because `b,s≤s_r` and both targets reduce to the same sign at that precision. Thus the lifts are simultaneous by CRT without paying for m at the initial choice of k. The dyadic assertion follows from the first class for k and `p^M≡1 mod 2h`. This proves part 2.

**What is missing.** The negative valuation `−z` in T need not be small. Even though the negative-sign pair `R,S` is integral, it needs `b+mz` copies of q in R, whereas the two rows share only b. With the prescribed precision in the progression for k, `v_q(p²k²−1)=s_q` is fixed and is eventually smaller than `b+mz`. So it would be incorrect to infer transfer merely because the negative-sign pair has integral entries. This is a genuine missing common factor at the exact support; it has not been paid for.

**Fixed-cubic control (finite, separate from the supply theorem).** There is an actual one-defect pair even at `8/241` with `m=3`. Take `k=47` and

    A=59^171, B=809³·3, C=59, D=809·3³,
    R=59^64, S=809, T=59^{−21}, Z=3.

These satisfy (14), with `R/S≡−1`, `T/Z≡1 mod k`. Both marks in (6) hold at a common `M=11716 y` for a positive odd y. Replay by `single_defect_8()` in the §3 command: starting with y odd, lift for the first mark through `809³`, the second through `3³`, and the first through `59^171`, then check the full moduli directly. The direct denominator check for `8/241` is in the same command. This rules out simply dropping the single inequality at **shallow** depth, even for the fixed cubic, in a numerator-uniform transfer. It is not a test of D's deep cutoff or of a four-specific repair. Here `v₂(M)=2`.

## 10. A nonidentity scaling of the valuation vectors

The exact matrix in (11) is not essential. In (6) put

    x_r=v_r(A/B),     y_r=v_r(C/D),     c_r=min(|x_r|,|y_r|),
    P=∏ r^{c_r}=gcd(AB,CD),              H₀=p²(4p⁴+1)²,

where r ranges over primes and the vectors have finite support. For an integer vector z write `Q(z)=∏ r^{z_r}`. A vector in the common box `|z_r|≤c_r` gives a reduced ratio whose numerator times denominator divides P. All labels are k-units.

**Two-vector lemma.** Call a vector a sign if its ratio is `1` or `−1 mod k`. For any k in (6), if there are two nonzero signs v,w, not necessarily different, satisfying

    |v_r|+|w_r| ≤ c_r  at every r,                               (17)

then `k≤4p⁴+1`. If also `2^{v₂(M)}>H₀` and there is a **negative** sign in the common box, `h/p` has three positive integer unit denominators. In particular with (17) the last sign is automatic if x or y lies in the real linear span of v,w.

**Proof.** Write the two reduced ratios as `R/S,T/Z`, inverting as necessary so `R>S,T>Z`. Neither ratio is 1 as a rational number by nonvanishing. By (17), `RSTZ|P`. Since `hP|p²k²−1` from (6), define `K=(p²k²−1)/(RSTZ)≥4`. Both R and T are at least `k/2`. Hence `KSZ<4p²` and `k|KS²Z²±1` for one sign. In either case the multiple is nonzero and `KS²Z²<4p⁴`. Now `hP≤H₀`; as in D, `W≡1 mod hP` under the cutoff. Every negative sign in the box thus gives an ordinary mark by (6). For the span case, if `x/2=αv+βw` take nearest integers i,j to α,β. Then `x−2iv−2jw` lies in the box by (17), and its ratio is `−1 mod k` since `Q(x)≡−1` and both squared signs are 1. The proof with y is identical. ∎

**Theorem F.** In (6) take k prime or a prime power as in D. Require the same supports coordinate by coordinate (`rad A=rad C, rad B=rad D`) and, at every prime,

    |x_r| ≤ 3|y_r|,     |y_r| ≤ 3|x_r|.

Suppose for some `j≥3` and **one** odd t not 1 modulo `2^j`,

    x ≡ t y mod 2^j.                                              (18)

Exclude `x=3y` and `y=3x`. Then `2^{v₂(M)}>H₀` suffices for `h/p`. In particular no equality or convergence in the real directions, or bounds on them, are assumed. In B′ the exponent agreement from taking a highly even m has **identity** scaling instead. The condition in F is a scaling of valuations, not a power congruence of the labels.

**Proof.** A dyadic rational linear combination of x,y which is an integer vector is a sign: raising its ratio to the clearing power of 2 gives a sign, and the dyadic part of the order of the unit group is 2. Such a vector congruent to y modulo 2 has negative sign because its ratio differs from `Q(y)` by a square, and `−1` is nonsquare modulo k. The following cases exhaust (18).

* `t≡1 mod 4`: put `i=v₂(t−1)<j`. Then `(x−y)/2^i` is integral and congruent to y modulo 2, hence negative. Its absolute values are at most `c_r/2`, since the orientations coincide and `i≥2`. Use it twice in (17).
* `t≡3 mod 8`: this is exactly (13) on corresponding labels, as 3 is self-inverse modulo 8. The exclusions rule out the two cubing cases of D, which applies directly.
* `t≡−1 mod 8`: the nonzero sign `(x+y)/8` has absolute values at most `c_r/2`, again giving (17) by repetition. For the negative sign use `(x−y)/2`, congruent to y modulo 2 and of absolute values at most `c_r`. It need not fit together with the first sign in one copy of the box.

This proves F. More generally, the last negative-sign calculation alone works for `x≡−y mod 4` with k as in D, the same orientations and the same factor-three bounds, giving a common pair; with compact input ratios and dyadic depth tending to infinity, CONTACT §11 suffices on this projection. Neither argument forces (18) or the factor-three bounds at a prescribed prime.

## 11. Paying past one denominator by using the positive part of one label

The reciprocal power in E can make the negative-sign projection too expensive even after the right sign has been determined. Here is a transfer which does not use this projection at all. It uses one additive identity at order `M−1` and only the part of the other mark shared with a single label. This also makes explicit a numerator-four input.

**Theorem G.** In (6) suppose `k=C+D`, `D=2^a`, `a≥2`. Write `t=⌈(a+2)/2⌉`, `G=gcd(C,AB)` and require

    v₂(p−1) ≥ t,      v₂(M) ≥ t−1,      C/G≡1 mod 2^t.             (19)

In particular the last condition holds for `C|AB`. Alternatively use the reverse orientation throughout: replace the marks of (6) by `hAB|p^{M+1}+k`, `hCD|1+k p^{M−1}`.

Then ES holds at p. For `D=4,8,16` and `4|M` at every prime in our domain `p≡1 (8)`, the first two conditions in (19) are automatic. There is no primality condition on k. The input may be marked at h=4 or 8; the guaranteed output is **four**.

**Proof.** C is odd. On G the shared marks say `W≡−pD` (respectively `pW≡−D`) and `W²≡1`. Write `G=G₊ G₋` by splitting the prime powers where W is +1 and −1 respectively. Then

    G₊ | pD+1  (respectively p+D),          G₋ ≡ 1 mod 2^t.

Indeed every prime of `G₋` has order of p with dyadic part `2^{1+v₂(M)}`. On D the second mark gives `C≡−p^{M−1}` (respectively `−p^{1−M}`), hence `C≡−1 mod 2^t` since `a≥t`. By the overlap condition `f=G₊≡−1 mod 2^t`. In particular `f≥3` and `4D|(f+1)²`.

This pays an Elsholtz–Tao II2 period (cf. [WILD_ES](../z78/WILD_ES.md) §6). More generally just `4|D`, `f|pD+1` or `f|p+D`, and `4D|(f+1)²` suffice. Set

    F=(f+1)/4,         X=(f+1)²/(4D)  (respectively D/4).

These are integers, `F²/X=D/4` (respectively `(f+1)²/(4D)`) is integral, and `p≡−4X mod f`. Write `X=i²d` with d squarefree, so `i d|F` and `F=i c d` with c integral. Set `e=(p+4X)/f`, `b=c e−i`; then b is positive since `4i c d e>4i²d`. Now `p=4i b d−e`, `i+b=c e`, giving denominators `i b d,p i c d,p b c d`. This proves G. Both integrality checks on X matter. An analogous payment for eight via the same reconstruction would ask for `8|D` and `8D|(f+1)²`; (19) is not designed to guarantee these in general.

**A genuine one-defect example.** Put

    q=47, r=97, k=4567, C=qr, D=8, B=2, A=C³ q^88.

Then `k=C+D` is prime and `2 q^11≡−1 mod k`. Hence `A≡−2 mod k`, and in the rational cubic factorization (11)

    R=C q^33,        S=1,       T=q^{−11},       Z=2.

Indeed `R/S≡1`, `T/Z≡−1 mod k`: the negative projection itself has the denominator defect. At q the valuation pair is `(91,1)`. All the cubic congruences hold, and this is the only violation of either inequality, at fixed exponent **three**.

There are arbitrarily large primes p with

    p≡1 mod 840,     pk≡31 mod 64,     pk≡1 mod r³,
    v_q(pk+1)=v_q(p^46−1)=1.

The first two classes agree at 8. At q prescribe the residue of p modulo q and avoid at most two next digits, then use CRT and Dirichlet. Choose `M=8·23·3·r²·y` with y odd. At r the order of p is 16 since `p≡1/8` and 2 has order 48 modulo 97. The step has exactly three factors of 2 and is divisible by `r²`, so `W≡−1 mod r³`. At q it is a multiple of 46 prime to q, so choose y odd by the same lifting as in §5.3 with `W≡−1/(pk) mod q^91`. This also gives `W≡1 mod q`. Finally `W≡1 mod 64` since `p≡1 mod 8`. Thus both marks hold at 4 and the second fails at 8. Take p large enough to avoid the fixed labels and sums. With this k neither original product nor the reduced negative projection `1/(2q^11)` works with either ordinary mark: they fail by the opposite sign at r or the valuation at q for the `1+pk` test, and `q∤p+k` since `q∤k²−1`.

G instead takes `f=q=47`, giving `X=72`. In this example `8D|(f+1)²` as well, so even the stronger reconstruction at eight works; joint marking of the initial rows at eight is a different question. Replay at `p=2021030873401` by `asymmetric()` in the §3 command (trial division, actual exponent lift, both full marks, failed ordinary tests with the original multiplier, and exact unit fractions).

**Where G stops.** E fixes a different arrangement of the shared labels and does not guarantee either `D=2^a` or `k=C+D`. In fact G cannot be the whole supply: at the prime `2521≡1 mod 840` the only allowed D under (19) are 4,8,16. The two integers `p+D,pD+1` respectively factor as

    4:    5²·101,      5·2017,
    8:    3²·281,      3⁵·83,
    16:   43·59,       11·19·193.

All displayed bases are prime (trial division). Neither entry on the first line has a divisor `−1 mod 4`, and none on the other lines has a divisor `−1 mod 8`. This is a failure of this particular positive-part mechanism, not of ES.

## 12. Other attempts and the unclosed step

**Different multipliers on one product (exploratory).** Another trial put `AB=CD=P` but used k on the first row and l on the second, retaining the divisibilities by the respective sums. Then `W²≡l/k mod hP`. If `W⁴≡1` and `|k²−l²|<hP`, the multipliers coincide, so *either* label pair carries both marks with its own multiplier. Without that coincidence a common product is quite different from a common direction. At `p=131,h=8` (raw marks only, outside the prime class of §§4–11), take `(A,B,C,D)=(142,7,14,71)`, `k=149,l=85`, `M=148 mod 420`. Here `P=994`; `131^420≡1`, `1+149·131^149≡131^147+85≡0`, but `131^{4·148}≡5329 mod 7952` (direct modular powering). The progression allows unbounded dyadic valuation. Even the full products and deep phase have not paid at this numerator-eight failure. For general crossed labels `ac,bd` and `ad,bc`, put `f=(ac+bd)/k,g=(ad+bc)/l,K=(p²kl−1)/(abcd)`. Expanding gives

    p²[ab(c²+d²)+cd(a²+b²)] − Kfg abcd = fg.

No parametric source with the required order and matching was found here. Unlike an arbitrary crossing, C above gives equal multipliers and sums, but drops equality of products.

**Before the prime-support approach (exploratory).** In the same-label `μ=p` descent of MIRROR §18, if its `s=1`, one has `p a=Fu b′+b` and `p=u d b′²−e b²` with `d=euF²−p²`. Substitution gives `p(ea²+u b′²)+1=2euF a b′`. Thus for `X₀=p e a²,X₁=p u b′²` the exchange `X_{i−1} X_{i+1}=(X_i+1)²` preserves `(X_i+X_{i+1}+1)²/(X_i X_{i+1})=4euF²/p²`. Writing `Y_i=p^{2i−3} X_i` would require

    4euF² Y_i Y_{i+1} = (p²Y_i+Y_{i+1}+p^{2i−1})².

For instance with `e=q` an odd prime, `u=2`, taking `Y_i=2,Y_{i+1}=q` at an odd `i≥3` needs `q|p^{2i−3}+2`. Solving such a terminal congruence would not say which primes occur in the large reversed coordinates. We have neither a general integral reversal nor a simultaneous order theorem from this trial.

**Decision (Assessment).** In B, B′ and E the choice of k *after* the common prime powers is what supplies whole marked rows. It is also precisely why one cannot assume those powers suffice for the projected sum. For example in E the common product is fixed before m grows and the extra exponent `mz` needed in R in (16) grows with m. An attempt to apply the nondegenerate transfer at every p would have to select k inside a fixed p-dependent range by (12), not merely find arbitrarily large auxiliary primes. The ordinary four-specific step for a general hard prime remains open.

# FOLD — changing both Type II static slots at square price two

## §0

Result: At a prime `p≡1 (8)`, two different negative inverse pairs in one inverse class at square price at most two force an ordinary Type II solution. All such pairs in the class form a star with at most two leaves. Two leaves occur exactly at ★; a second ordinary payment forces a repeated 2. A single near pair has the exact repair test (4).

Label: PROVED elementary relative to [z131 SMALL](../z131/SMALL.md) §4 (11) and [z135 ALLOY](../z135/ALLOY.md) §2; the word argument adapts [z116 WINDSEMI](../z116/WINDSEMI.md) §§11–13. Internal only; no priority claim.

Scope: All positive lifts in one inverse class, not arbitrary departures to another class, mixed distortion of the two remaining denominators or Type I. This does not supply two pairs at any prescribed prime. No proof of ES or eventual ES.

Review: none.

Triage: NULL (a recognition and exclusion result, no universal supply).

STATUS delta: none.

**Actual exit.** For the given prime take positive labels `n=4A−1, m=4B−1` with

    nm=1+4pd,       (n/p)=−1,       d | 4A².                         (1)

The sign is Legendre; pairs are unordered. Two different pairs in the same class `{n,m} mod p` suffice, even if neither of the supplied pairs pays. No bound on A or B, or factorization of n or m, is required. The exact integer price is `h=d/(d,A²)`, so the least j with `d|j² A²` is 1 or 2 here. Price `h=1` is the ordinary target. As in [z134 PLAIN](../z134/PLAIN.md) §1, `d|A²` is equivalent to `n≡−1 mod 4∏q^ceil(v_q(d)/2)` (product over prime divisors of d). This remains tied to the actual factorization of `1+4pd`. Changing the second slot and allowing positive lifts at both ends is what the proof tests, not the sign alone.

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit symbol with a square input; no claim about scaling.|
|F2 numerator eight|The integral coefficient `4/h` in the descent uses exactly the numerator four. Neither all-even denominators nor solutions for 8 at 131,241 follow.|
|F3 composite zeros|Primality is used in the slot normalization and to exclude a last word overlap. No prediction for 4545.|
|F4 restricted primes|At 409, a ★ zero, the two-leaf pattern cannot occur. Neither López A at 2521 nor `II₁` at 3361 is inferred. No distance from a square is assumed.|

## 1. Normalization

The price is symmetric: `nB=A+pd` and `mA=B+pd` give `(d,A²)=(d,AB)=(d,B²)` by units mod d. Thus with `D=AB/(d/h)` we have

    4/p = h/D + 1/(pA) + 1/(pB),         (D,h)=1.

In particular every ordinary pair pays. Conversely every Type II payment gives such a pair with `h=1` by [CRUX](../z133/CRUX.md) §1. The labels are distinct even modulo p, since self-inverse residues `±1` are squares.

Write `A=C u, B=C v, (u,v)=1`. Then `d/h|C²`, and with `G=C²/(d/h)` one has `D=Guv`, `ph=4Guv−G(u+v)/C`. Consequently `G|phC`, `(G,h)=1`. If `p|G`, the first term `ph/D` in the equation multiplied by p is at most 2 or equals 4 (since `h|4` and `D/p` is integral), impossible as `A,B` are positive and distinct. Hence `C=Gt` with t integral. We have

    A=Gtu,  B=Gtv,  d=hGt²,  w=4G/h,  c=ht,
    u+v=ec,     p=wuv−e,     n=wuc−1,     m=wvc−1.                 (2)

Here e is a positive integer by the preceding equation, and `u,v,c` are pairwise coprime. In particular

    n e = p+w u²,       n v = p c+u.

Every prime of A has Jacobi symbol + at n by reciprocity and the supplement at 2; at `h=2` the sign condition forces `(2/n)=+1` by `p≡−2Gu² (n)`, so `n≡7 (8)` and A is even. For `h>1`, `G,u,v` are odd. At `h=2`, t is therefore even, and at `h=4`, e is even by (2). For `h=1`, `e≡3 (4)`. In all cases `e+w≡3 (4)`: for even h use `4|c` and `uv≡−1 (4)`.

At least one of A,B is `<p`. Indeed with `u<v`, `A/D=t/v<2/(he)`, while `D=ph/(4−1/A−1/B)<ph/2`. This small end is needed even though both labels may exceed p.

## 2. All direct repairs at a slot

Take a row (2) with `h=2,4`, or an ordinary row `h=1` if seeking an ordinary partner of **smaller carry**. Keep `pA`, with no ordering imposed on `u,v`. For an ordinary partner we require a positive integer f with

    f|A²,        n | 1+4pf.                                      (3)

These are all completions of that denominator, since `p∤n` excludes a Type I solution with it (clearing the other two p-free slots). In the ordinary input case require `f<d`.

**Test.** Set `l=4/h`. A partner exists iff

    b=floor(t/(l u))>0,      G t(h t−4b u)=b(u²−1).                (4)

It is unique, with `f=b u²`, replacing B by `B−bp`. Thus only the **smaller** of the two input slots can be repaired, and the new pair has both A and `B−bp` below p. This uses all possible factors on the new slot. In particular a near pair not passing (4) cannot be repaired by keeping either denominator.

**Proof.** Put `E=A²/f`, so `n|p+4E` (multiply (3) by `4E`). The numbers

    j=(h E−G u²)/n,     k=(h G t²−f)/n

are integers by (2),(3), and `j f=G u² k`. Neither vanishes since `h>1` gives `h∤G u²` and in the remaining case `f<d`. Substitution gives

    j t(h t−4k u)=k(u²−j/G).

Use the elementary descent [SMALL §4 (11)](../z131/SMALL.md): for positive integers X,U,L,G and integer `z≥0` satisfying

    X(X−U z)=U z²/L+U/(4G),                                      (5)

one descends by `X′=X−Uz, z′=z−L X′` to `(gcd(X,z),0)`. In particular `U=4G gcd(X,z)²`, and L even excludes z odd. To recall why the signs are safe: for `z>0`, `X z′=z X′−LU/(4G)`. If `z′≤−1` then `Uz<X<LU/(4G)` and `L>4Gz`, giving `XX′<U(z+1)/(4G)≤Uz/2<X`. So `0≤z′<z`, and substitution preserves (5).

If `j=−J,k=−K` negative then (5) holds with `X=t+lK u, U=lK, z=u, L=4J`. This contradicts odd u and is excluded in advance at `h=1`. For positive j,k set `z=t−lk u`. It cannot be negative: `h t z=k(u²/j−1/G)>−k/G` would give `h t<k/G`, whereas `k<hGt²/n<hGt` by `f>0`. We now have (5) with `X=u,U=4j,L=lk`. Since `(u,t)=1`, it gives `j=G`. Also `0≤z<u/(4G)`, so `k=b` and (4) follows.

Conversely (4) gives the latter descent with `j=G,k=b`. Starting at `(1,0)`, its inverse is

    z ← z+l b u,         u ← u+4G z.                              (6)

Hence `lb|z`, `lb|t=z+l b u`, and `u≡1 mod 4G`. The equation in (4) gives `d−b u²=bn`, so `f=b u²` divides `A²` and satisfies (3). The new partner follows by `B=(A+pd)/n`. Because `t≥l u` and `u+v=he t`, we have `u<v`; because `f≤A`, the new partner `(A+pf)/n<p`. This proves the test. ∎

## 3. Stars and repeated roots

At each static slot, at most **one** near row (`h=2,4`) is possible. Indeed `w u²` divides `A²` (use even t at `h=2`), has valuation 0 or 1 at 2, and is `−p mod n`. Two distinct such divisors are impossible: for any two distinct divisors `r<s` of `A²` congruent mod n, write `r=G u², A=G u t, (u,t)=1` by reducing `r/A=u/t`. Apply the positive-j,k proof of §2 with `h=1`, `f=A²/s`, using only the two divisors. This forces `t≥4b u, 4b|t, s=G²t²/b`, in particular `16|s`. Equal `w u²` would fix h by its valuation and d by `d=4A²/(w u²)`.

At most two ordinary pairs use a slot: the smallest E among three would have two partners by (4). Nor can two ordinary pairs coexist with a near pair there by the same uniqueness at the near pair. Thus any collision involves a **centered ordinary** row (both A,B below p) by §2. There is only one possible centered row in an inverse class, since the two residues fix A,B modulo p by `n=4A−1, m=4B−1`.

Write the centered payment as in ALLOY §2 with primitive coordinates `b,U,V,T` (the common gcd b, and `U+V=(4bUV−p)T`). At `A=b U T` the relation to (4) is

    T=u,       U=G t/b,       V=(p u+U)/n.

Indeed `f=b u², A=b U u`, and `(U,u)=1` by (6) and `(u,t)=1`. Also `n V=p u+U` by (3), since `B−bp=b u V`. Equivalently `V` is integral by `n|p+4bU²`, `4bUu≡1 (n)`; `p∤A` follows from `A<p`. Hence `(U,V)=1` too. Now (6) gives

    U/T=lG+G z/(b u),           0≤G z/(b u)<1/(4b).                (7)

If the other slot also has a partner, the analogous fractional parts must sum to an integer, hence both vanish. This gives `u=1` by coprimality, so the center is ★ (`T=1`).

Conversely at **every** ★, each endpoint U specifies a partner: set `l=gcd(4,U), h=4/l, G=U/l, t=lb, u=1, n=4bU−1, v=(p h t+1)/n`. Then `p+U=n V` gives `v=4b V−1`, and (2) holds with `e=V`; `d=hGt²=4b²U`. The resulting pair has negative sign inherited from the ordinary pair, price h by `A=Gtu` and `(G,h)=1`, and `B` increases from `bV` to `bV+bp`. Both ordinary slots are `<p` since `4bUV=p+U+V`, or directly `p=(4bU−1)V−U`. Exactly one endpoint is odd. Hence the prices in a three-row star are

* `1,2,4` if the even endpoint is `2 mod 4`;
* `1,1,4` if it is divisible by 4.

Two **near** pairs sharing a class therefore pay at a ★ with even endpoint `2 mod 4` (using §4 below). Two ordinary rows force a **repeated 2** for each payment: on S at the common slot the actual word is `p A/E` with `E=A²/d` for that row; the two complementary costs `A²/d` and d include one divisible by 16 for each row, by §2 with `h=1` (`4b|t`). If this label exceeds the S cutoff use ALLOY §2's all-presentation rule instead: the qualifying integer is either `b U²` or `b T²` in that payment, giving the same repeated 2, possibly on X. There is no assumption of an integral reserve.

For a near row repairing to an ordinary one the same cost on S is

    max(v₂(bu²),v₂(G²t²/b)) = v₂(b)+2v₂(t/b).

Thus `4|(t/b)` always gives the repeat; at `h=2` this includes **every odd number of iterations** of (6), since `t/(2b)=u+z/(2b)` changes parity on each step. Other primes can also pay. At a ★ with even endpoint `2 mod 4` the fourth-power-free branch is real: it requires that `UV` be squarefree, b fourth-power-free and `(UV,∏_{q²|b}q)=1`, exactly by ALLOY §2. For example `p=3361,b=5,U=5,V=34` gives a three-row star of this kind. At that p there are repeated roots elsewhere, e.g. Type I `(A,U,V,t)=(17,2,173,25)` in ALLOY (3). A three-row star need not itself yield a repeat.

# FOLD — changing both Type II static slots at square price two

## §0

Result: At a prime `p≡1 (8)`, two different negative inverse pairs in one inverse class at square price at most two force an ordinary Type II solution. All such pairs in the class form a star with at most two leaves. Two leaves occur exactly at ★; a second ordinary payment forces a repeated 2. A single near pair has the exact repair test (4).

Extension (§5, corrected): For each fixed `J,H≥1` a positive lower proportion **relative to primes `p≡1 (840)`** have least quadratic nonresidue `>H`, all nonempty classes singletons or ★ stars, and at least J isolated near pairs of **each** price and J ★ stars of **each** pattern. Even the collision of both near prices can pay without **any** disjoint list output.

Label: PROVED elementary relative to [z131 SMALL](../z131/SMALL.md) §4 (11) and [z135 ALLOY](../z135/ALLOY.md) §2; the word argument adapts [z116 WINDSEMI](../z116/WINDSEMI.md) §§11–13. §5 also uses ALLOY §6, the PNT in fixed progressions, Brun–Titchmarsh (BT) and the divisor bound. Internal only; no priority claim.

Scope: All positive lifts in one inverse class, not arbitrary departures to another class, mixed distortion of the two remaining denominators or Type I. This does not supply two pairs at any prescribed prime. No proof of ES or eventual ES.

Review: Cross-lab Opus [A](../../data/z136/xreview/REVIEW_FOLD_OPUS.md) `ea43462d8` and [B](../../data/z136/xreview/REVIEW_FOLD_OPUSB.md) `b1d44c436`, both ACCEPT-WITH-FIXES at `94ea0c03e`. Both hand-checked §§1–4 (A rederived (5), B checked its use) and §5, **both found the §5 planting error** documented below. A checked all pairs (1) at the 1,029 primes `1 mod 8` through 40,000, including (4) at both ends, and (8) on 11,648 positive-remainder wraps. B independently checked class structure through 105,000 (2,490 primes), (2),(4) through 30,000, (8) through 4,000, and repeated 2 for two-ordinary classes through 20,000. See reports for §§3,5 example replays. Neither audited the §1 QUOTIENT aside, explicit analytic constants or priority; ALLOY results taken as inputs (B checked §5’s use of ALLOY §6).

**§5 repair audited** by Opus [C](../../data/z136/xreview/REVIEW_FOLD_OPUSC.md) `9a3ad390f` at `4c04296bf`, ACCEPT-WITH-FIXES (editorial only). C checked the corrected progression, primitivity, signs, isolation, compatibility and unchanged scope, reran the 30 embedded checks and independently found 48/48 corrected singleton classes and 24/24 excluded ★ stars. Other edits checked for logic preservation, not a fresh audit of §§1–4, the deletion estimates, ALLOY §6 or the 5569 control. The QUOTIENT aside remains unaudited.

Triage: BARRIER-SCOPED (only the specified inverse-class moves; merge with PLAIN or CRUX).

STATUS delta: none.

**Actual exit.** For the given prime take positive labels `n=4A−1, m=4B−1` with

    nm=1+4pd,       (n/p)=−1,       d | 4A².                         (1)

The sign is Legendre; pairs are unordered. No bound on A or B, or factorization of n or m, is required. The exact integer price is `h=d/(d,A²)`. **(1) already implies `h|4`**, so square price at most two (the least positive j with `d|j² A²` is 1 or 2) is not an extra hypothesis. Price `h=1` is the ordinary target. As in [z134 PLAIN](../z134/PLAIN.md) §1, `d|A²` is equivalent to `n≡−1 mod 4∏q^ceil(v_q(d)/2)` (product over prime divisors of d). This remains tied to the actual factorization of `1+4pd`. Changing the second slot and allowing positive lifts at both ends is what the proof tests, not the sign alone.

> **Theorem (§§1–4).** At a prime `p≡1 (8)`, if two distinct pairs (1) lie in one inverse class `{n,m} mod p`, the class contains the unique centered pair (`A,B<p`), which is ordinary and pays Type II. Joining pairs that share an actual slot gives a star about this center with at most two leaves, two iff the center is ★ (`p=4bUV−U−V`).

Proof map: §1 gives one end below p, §§2–3 settle shared slots and the star criterion, and §4 excludes disconnected pairs wrapping at opposite ends.

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit symbol with a square input; no claim about scaling.|
|F2 numerator eight|The integral coefficient `4/h` in the descent uses exactly the numerator four. Neither all-even denominators nor solutions for 8 at 131,241 follow.|
|F3 composite zeros|Primality is used in the slot normalization and to exclude a last word overlap. No prediction for 4545.|
|F4 restricted primes|At 409, a ★ zero, the two-leaf pattern cannot occur. Neither López A at 2521 nor `II₁` at 3361 is inferred. No distance from a square is assumed.|

## 1. Normalization

We call `h=2,4` near and `h=1` ordinary. The price is symmetric: `nB=A+pd` and `mA=B+pd` give `(d,A²)=(d,AB)=(d,B²)` by units mod d. Thus with `D=AB/(d/h)` we have

    4/p = h/D + 1/(pA) + 1/(pB),         (D,h)=1.

In particular every ordinary pair pays. Conversely every Type II payment gives such a pair with `h=1` by [CRUX](../z133/CRUX.md) §1. The labels are distinct even modulo p, since self-inverse residues `±1` are squares.

Write `A=C u, B=C v, (u,v)=1`. Then `d/h|C²`, and with `G=C²/(d/h)` one has `D=Guv`, `ph=4Guv−G(u+v)/C`. Consequently `G|phC`, `(G,h)=1`. If `p|G`, multiplying the identity by p gives `4−1/A−1/B=h/(D/p)`. The left side lies in `(2,4)` for distinct positive A,B, while `h|4` and integral `D/p` force the right side to be at most 2 or equal to 4. Hence `C=Gt` with t integral. We have

    A=Gtu,  B=Gtv,  d=hGt²,  w=4G/h,  c=ht,
    u+v=ec,     p=wuv−e,     n=wuc−1,     m=wvc−1.                 (2)

Here e is a positive integer by the preceding equation, and `u,v,c` are pairwise coprime. In particular

    n e = p+w u²,       n v = p c+u.

Every prime of A has Jacobi symbol + at n by reciprocity and the supplement at 2; at `h=2` the sign condition forces `(2/n)=+1` by `p≡−2Gu² (n)`, so `n≡7 (8)` and A is even. For `h>1`, `G,u,v` are odd. At `h=2`, t is therefore even, and at `h=4`, e is even by (2). For `h=1`, `e≡3 (4)`. In all cases `e+w≡3 (4)`: for even h use `4|c` and `uv≡−1 (4)`.

**Static meaning of the price (unreviewed aside, not used in the proof).** The word at `pA` is `p c/u≡−1 mod n` by (2). It is reduced (`p∤A` by the sign), with product of numerator and denominator `h p t u`; relative to budget `pA` it overdraws exactly h in the sense of [QUOTIENT §1](../z135/QUOTIENT.md). Conversely take such a reduced word, using p once, with overrun `h=2,4` **on the p side** (or `h=1`), at a negative n. Then `h|c`, `tu|A` for `t=c/h`, and `G=A/(tu)` is coprime to h. Taking `v=(pc+u)/n` gives `(u,v)=1` and `u+v=c(4Guv/h−p)`; (2) follows with the stated price. There is no restriction `n<p` here, so all admissible S labels are included. Overdrawing on the other side instead need not leave two integral p-slots and is not included.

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

At most two ordinary pairs use a slot: the smallest `A²/d` among three would have two partners by (4). Nor can two ordinary pairs coexist with a near pair there by the same uniqueness at the near pair. Thus any collision involves a **centered ordinary** row (both A,B below p) by §2. There is only one possible centered row in an inverse class, since the two residues fix A,B modulo p by `n=4A−1, m=4B−1`.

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

The two-row cases also go both ways. At `p=141481` the slot `A=180` has partner `B=157420` of price two and ordinary partner 15939, with `(b,U,V,T)=(1,20,1771,9)`, forcing both a repeated 2 and a repeated 3. At `p=1038601` the slot `A=546` has partner `B=1119006` of price four and ordinary partner 80405, with `(b,U,V,T)=(1,42,6185,13)`; here `6185=5·1237`, so no repeat on any face for the ordinary triple. In both examples `T>1` and the ordinary slot x is `bUV`. These are substitutions into (1)–(4) (primalities by trial division through 1020).

## 4. Changing both slots: no disconnected rows in the same class

Here is the remaining part of the proof. If the centered row is present, every other pair shares a slot with it by §1. If not, two different rows sharing a slot were excluded in §3. It remains to exclude **two wraps at opposite ends**. We give details of the extension of WINDSEMI §13 because with dyadic prices the central letter can be odd or 2, the smaller label can exceed p, and the zero-length runs matter.

Write `q_i=4A_i−1` with `1≤A_i<p` for the two different centered labels of such a class (`i=1,2`; write j for the opposite index). Then `q₁q₂=1+4pd₀` with `0<d₀<min(q₁,q₂)`. A row retaining `q_i` has other label `q_j+λ_i p`, `λ_i=4J_i>0`. In (2) at that end write `a_i` for u, so

    q_i=w_i a_i c_i−1,     p=e_i q_i−w_i a_i²,
    w_i c_i²=4d₀+λ_i q_i,       e_i+w_i≡3 mod 4.

Here `a_i,c_i` are coprime. We have `s_i=c_i−λ_i a_i>0`: indeed `d₀+J_i q_i|4A_i²` so it divides `(d₀−J_i)²` by reducing `4J_i A_i`. This excludes `J_i>d₀` since `J_i≤4A_i²/q_i<q_i`. Equality would force `4A_i d₀|4A_i²`, giving a centered payment. Hence `w_i c_i s_i=4(d₀−J_i)>0`.

Use the free nonnegative determinant-one words on `L=[[1,0],[1,1]]`, `R=[[1,1],[0,1]]`; uniqueness follows by subtracting the smaller row from the larger. Write τ for letter interchange, `rev` for reversal, and superscript `ᵀ` for matrix transpose (`τ rev`). Let `U_i` carry `(1,1)ᵀ` to `(s_i,a_i)ᵀ` by subtractive Euclid and `W_i=τ(U_i)`. Then

    P_i=[[q_i,4d₀],[p,q_j]] = Z_i W_i C_i W_iᵀ,
    Z_i=L^(e_i−1) R L^(λ_i−1),       C_i=R L^(w_i−1) R.              (8)

Indeed, suppressing i, `V=R^λ U` carries `(1,1)` to `(c,a)`, so

    J Π F = [[wc²,wac−1],[wac+1,wa²]] = V L R^(w−1) L Vᵀ,

where `J=diag(1,−1)` and F exchanges axes. This uses invariance of the skew part under determinant one. Multiply out `P=L^e Π R^(−λ)` using `L J R^λ=R L^(λ−1) F` to get (8). No restriction `s<a` is needed.

The words P are reversals since reversal exchanges the diagonals. Thus `κ=e_i+λ_i+w_i` is common by counting L minus R, and so is `r=|W_i|` by length. For `z_i=|Z_i|=e_i+λ_i−1, M=z₁+z₂`, let `H_i=(Z_i τ Z_j)^∞`. The prefix of `P_i` of length r is `τ W_j=U_j`; hence by successive prefix substitution `U_j` is the prefix of `H_i` of length r. Likewise `Z_i W_i` begins `H_i` (agrees for its full length). Remove r letters at both ends of `P_i=rev(P_j)`. With `B_i` the length `z_i` segment of `H_i` at offset `ρ=r mod M` (zero-based), the result is

    B_i C_i = C_j rev(B_j).                                        (9)

**List of offsets.** The two C blocks cannot overlap by more than one letter: each has R only at its ends, and both B blocks are nonempty. An overlap of one forces `w_j=z_i` and `B_i=R L^(z_i−1)` in both directions. The longest L run of `H_i` is at most `max(e_i−1,λ_i−1+[e_j=1])`, so `e_i≤1+[e_j=1]` at both indices. Some `e_j=1` is necessary, then `w_j≡2 mod 4` conflicts with `z_i≡e_i−1 mod 4`.

Thus `C_j` occurs entirely in `B_i`. In a period

    L^(e_i−1) R L^(λ_i−1) R^(e_j−1) L R^(λ_j−1)

the only possible starts ρ are as follows (conditions necessary, not sufficient):

|case|ρ|requirement|
|---|---|---|
|A|`M−1`|`w_j=e_i`|
|B|`e_i−1`|`w_j=λ_i`, `e_j>1`|
|C|`z_i+e_j−2`|`w_j=2`, `e_j>1`|
|D|`z_i≤ρ≤M−2`|`w_j=1` (a consecutive RR inside `τ Z_j`)|

This lists the gaps between consecutive R’s. If `e_j=1`, the merged gap after the single R in `Z_i` would give `w_j=λ_i+1`, impossible since `w_j≡2 mod 4`. A zero gap across the period boundary is included in A.

**A at one index** implies A at both. Then `w_j=e_i`, and the common κ gives `λ₁=λ₂=λ`. Since `r=μM−1` with `μ≥1`,

    c_i=(1,λ)(Z_j τ Z_i)^μ (0,1)ᵀ.

Indeed the last R removed from the word for `U_i` replaces the input vector by `(0,1)`. These two sequences have the same trace recurrence by Cayley–Hamilton (interchange i,j by cyclic permutation and τ), and the same values `λ, λ+e₁e₂λ³` at indices 0,1 by multiplication. Thus `c₁=c₂=c`. Both `q_j` and `q_j+λp` are `−1 mod c`, so `c|λp`. Since `c>λ`, primality gives `p|c`, contradicting the negative sign of `q_i`.

**B at one index** cannot be opposite C by their offsets. If B at i is opposite D, then `w_j=λ_i, w_i=1` and `κ=z_i+w_i+1=z_j+w_j+1` gives `z_j=e_i`, contradicting `ρ≥z_j`. Thus B must occur twice. The e's are equal to some `e>1`, and `U_i=(Z_j τ Z_i)^μ L^(e−1)` for `μ≥0`. Modulo e the last factor sends `(1,1)` to `(1,0)`, `τ Z_i` then gives `(0,1)` and `Z_j` returns `(1,0)`. Thus `e|a_i`, impossible since `e c_i` is the sum of two coprime integers one of which is `a_i`.

**C twice** forces the same e and λ by equality of the offsets and κ, hence identical words and `q₁=q₂`. For C at i opposite D we have `w_j=2,w_i=1`, `e_j≡1 (4), e_j≥5, e_i≡2 (4)` and `z_i=z_j+1`. In (9), `B_i` is `R L R^(λ_j−1)` followed by the first `e_j−1` letters of `Z_i`, hence ends in L (since `e_j−1≠e_i`). But `B_j` begins in `τ Z_i` at offset `e_j−1`. From there the initial R run has length either `e_i−e_j` or `z_i−e_j+1=λ_j+1` if it begins with RR as required. Neither length is two. So `B_j` begins RRR, conflicting with `B_i RR=C_j rev(B_j)`.

**D twice.** Now `w_i=1`, `z_i=z` common, `e_i≡2 mod 4`, and `ρ=z+δ`. Since `w_i=4G_i/h_i=1`, `4|c_i`, so `(s_i,a_i)≡(0,1) mod 2`. Each `Z_i` and `τ Z_i` reduces modulo two to F. Thus `U_i=(Z_j τ Z_i)^μ Z_j τ(pref_δ Z_i)` implies that the length δ prefix of `Z_i` sends `(1,1)` to `(0,1)` modulo two. This needs `δ≥e_i` and δ even, by applying the three runs. Consequently

    B_i=R^(z−δ) L^(e_i−1) R L^(δ−e_i).

Comparing initial R runs in (9) gives `z−δ=2+[δ=e_j]`, and similarly at j. Since z is odd, both indicators must be one, forcing identical e and λ and hence identical labels. This also covers zero last runs. All cases are excluded. ∎

## 5. The exceptional two-row exit can disappear at all heights

**Theorem.** For any fixed `J,H≥1` a positive lower relative proportion of primes `p≡1 mod 840` have least nonresidue `>H` and all of the following properties at once:

* Every class containing more than one pair (1) is a ★ star. There is **no** two-row class, regardless of the integer representatives.
* At least J classes consist of just one pair of price 2, and at least J of just one pair of price 4. In particular these all have minimum square price two in their classes. Neither slot nor any positive lifts in those classes can give a Type II payment.
* At least J stars have prices `1,2,4` and **no disjoint list output** paying their unique ordinary triple (ALLOY §5 convention: nontrivial positive rational roots, arbitrary positive rational reserve, repetitions permitted, output by the dependence itself). At least J other stars have prices `1,1,4`, hence repeats as in §3.

**Proof.** Fix a sufficiently large Y depending on J,H, and take primes `P<p≤2P` as P grows. Condition on `p≡1 mod 840` and positive symbols at every prime through Y, a positive proportion by reciprocity and the PNT in fixed progressions. A shared pair off the ★ centers requires (6) at positive depth, for some `G,b,l≥1`, `l|4`. Thus `u≥1+4Glb`, `t≥lb u`, `n=4Gtu−1≥(4Glb)³`, and `p≡−lG u² mod n`. The recurrence at fixed parameters more than doubles u at every step. So per dyad `N<n≤2N` there are `O(N^(1/3) log²(2N))` possible parameter sets including the depth. We must have `Y<n<4p` by the negative sign and §2. For `n>√P`, counting integers in the indicated classes, `O(P/n+1)` per class, gives `O(P^(2/3) log² P)` primes, negligible even conditionally.

For `n≤√P` the conditional relative cost per class is

    ≪ 2^ω(n)/φ(n)

with absolute constant for P large in terms of Y. Indeed, with `W=840 ∏_{7<q≤Y} q` over primes, the class cuts the allowed unit digits modulo W by a proportion at most `φ(840) 2^ω(n)/φ((W,n))`. At each `7<q≤Y` dividing n, only one of `(q−1)/2` allowed digits can survive; even for `q²|n` only the first digit lies in W. Higher powers enter the combined modulus, and the factor `φ(840)` covers the fixed digits. Each surviving progression modulo `lcm(W,n)` has cost `O(P/(φ(lcm(W,n)) log P))` by BT, and the denominator uses the fixed-W PNT. Thus the limsup conditional proportion with any such class is `O(Y^(−2/3+o(1)))` by the divisor bound and dyadic summation. This is the sparse correction idea of [CRUX §4](../z133/CRUX.md), with the whole price-two extension and a square prefix.

For comparison plant `4J` labels, each a different prime n in `(Y,2Y]`, using disjoint fixed subintervals of positive relative length, J per row:

|requirement on n|p modulo n|purpose|
|---|---|---|
|`n≡19 (40)`, `(n+1)/20` squarefree|`−5`|★, `U=5, b=(n+1)/20`|
|`n≡15 (16)`|`−4`|★, `U=4, b=(n+1)/16`|
|`n≡23 or 47 (72)`|`−18`|`h=2, G=1, u=3, t=(n+1)/12`|
|`n≡23 or 47 (72)`|`−9`|`h=4, G=1, u=3, t=(n+1)/12`|

There are `≫_J Y/log Y` choices per slot by the fixed-progression PNT. For the first row omit `−1 mod 125` at 5 and the single class `−1 mod q²` at each other odd prime q through a large fixed cutoff K, leaving positive proportion bounded below independently of K by the convergent product. From K through `Y^.25` BT loses `O(Y/(K log Y))`, then counting integers through `q≪√Y` loses `O(Y^.75)`; choose K large depending on J.

For each choice the limiting conditional probability is `∏ 1/(n−1)` over the selected labels. Also require `p+5` squarefree. At 2 the prefix is `1 mod 8`, and at 3,5,7 it is `1 mod q`; only at 3 is a further restriction needed, avoiding `4 mod 9`. At each other odd `q≤Y` the relative cost of excluding `p≡−5 mod q²` among the allowed square digits is at most `2/φ(q²)`. Thus the extra condition through Y costs only a bounded factor by CRT and the convergent product. At a chosen prime where `n|p+5` avoid the one extra digit. Require no second eligible prime in any of these subintervals to meet that slot’s p-class. This loses only `O(1/log Y)` relatively by the same PNT at fixed Y and the reciprocal sum. For the squarefree requirement at unselected `q>Y` the loss is `O(1/Y)` relatively by the same BT/trivial split as for the first row, now with `P^.25` as splitting point. Here condition on the prefix and selected digits only, using the fixed planting modulus including the extra powers at those primes, before removing second eligible primes. The disjoint choices give a lower proportion `≫_J (log Y)^(−4J)` before deleting the sparse corrections.

For sufficiently large Y the deletion leaves positive proportion. In the first two rows `V=(p+U)/n` gives ★. In the first, b odd squarefree and V squarefree with `5∤V` exclude every repeat. The smaller static label is n and `p≥(n+1)^7` once P is sufficiently large, so ALLOY §6 excludes every disjoint list output as well (`U=5`, not 1). In the last two rows both corrected progressions are reduced modulo 72 and still `−1 mod 24`, so t is even, `n≡7 (8)` and the signs are negative by reciprocity. Now `t≡2 or 4 (6)`. With `l=4/h`, put `e=(p+9l)/n`, `v=het−3`; the pin makes e integral, and `en=p+9l≡1 (3)` by `p≡1 (840)`. Since `n≡2 (3)`, this gives `e≡−1 (3)`. Thus `3∤het`, so `(u,v)=1` at `u=3`. We have `p=l u v−e` and (2) with the true primitive parameters `A=tu, B=tv, d=ht², G=1`. For P large, `v>u`; repair is impossible at **any** depth, since (6) requires `u≡1 (4G)`. Hence each pair is isolated by §§2–4. Distinct planted labels are below `2Y` so cannot be inverse modulo p for large P. This proves all assertions. ∎

> **Erratum (z136, §5 proof at `94ea0c03e`).** Both reviews found that `n≡−1 (24)` alone in the last two rows allows `n≡−1 (72)`, when `3|t`, `3|v` and the purported `u=3` is not primitive. The actual parameters are `G′=9, t′=t/3, u′=1`; since `l|t′`, test (4) pays at depth zero. This gives a three-row ★ star of prices `1,2,4`: the endpoint `U=9l` is 18 at `h=2`, while at `h=4` the other endpoint `V=(p+9)/n` is `2 mod 4`. Such stars survive the positive-depth deletion but do not give isolated near pairs. E.g. at `n=71` the price-2 pair `(18,459990,72)` at `p=453601` and price-4 pair `(18,465102,144)` at `p=229321` are ★ leaves, with ordinary partners 6389 and 6460 respectively. The table now excludes just that progression. The pins on p are unchanged and compatible by CRT: each n is a new prime above Y, and the residue restriction modulo 72 is on n, not p. The two remaining progressions have the same order of prime supply needed for the planting; no change to the theorem or deletion bound.

**Author replay (EVIDENCE, not a re-audit).** Both failed examples, then 30 singleton checks: every prime n through 1000 in the two corrected progressions, both prices, one prime p per test. We enumerate the full class via its two possible small ends (§1). This checks individual plants, not the simultaneous sieve. For the §§3,5 original examples see the two independent replays linked in §0.

```sh
ulimit -v 850000
timeout 12s uv run --offline --no-project python -B - <<'PY'
from math import gcd,isqrt

def prime(n): return n>1 and all(n%j for j in range(2,isqrt(n)+1))
def sf(n): return all(n%(j*j) for j in range(2,isqrt(n)+1))
def divisors(n):
    ds=[1]
    for q in range(2,isqrt(n)+1):
        if n%q: continue
        old=ds[:]; k=1
        while n%q==0:
            k*=q; n//=q; ds.extend(k*j for j in old)
    return ds if n==1 else ds+[n*j for j in ds]

def check(n,h,p):
    t=(n+1)//12; A=3*t; d=h*t*t; B=(A+p*d)//n
    assert p%840==1 and prime(p) and (p+36//h)%n==0
    assert n*B==A+p*d and pow(n,(p-1)//2,p)==p-1 and d//gcd(d,A*A)==h
    rows=set()
    for a in (A,B%p):
        for f in divisors(4*a*a):
            b,r=divmod(a+p*f,4*a-1)
            if not r: rows.add((min(a,b),max(a,b),f))
    assert (A,B,d) in rows
    if n==71:
        assert (18,6389 if h==2 else 6460,h//2) in rows and len(rows)==3
    else:
        assert gcd(A,B)==t and len(rows)==1 and sf(p+5)

check(71,2,453601); check(71,4,229321)
N=0
for n in range(23,1001):
    if n%72 not in (23,47) or not prime(n): continue
    for h in (2,4):
        a=1+840*((-36//h-1)*pow(840,-1,n)%n)
        p=next(x for x in range(a,10**8,840*n) if x>n and prime(x) and sf(x+5))
        check(n,h,p); N+=1
print(N)
PY
```

**Finite control (PROVED relative to the ★ zero in [FRONTIER §2.1](../../FRONTIER.md)).** At `p=5569≡529 mod 840` the triples `(A,B,d)=(63,89,4),(84,3724,224)` pass (1) with prices 4 and 2, respectively (sign by §1 in reverse: at `h=4` automatic, and at `h=2` here `n=335≡7 (8)`). Yet **every** nonempty class is a singleton. Indeed ★ is absent, and for positive depth put `x=lGb`. In (6) write `y=t/(lb)`. Starting with `u=y=1`, the successive depths replace `u←u+4xy`, then `y←y+u`. Since `n=4xuy−1<4p` at a shared slot, the only possibilities are first depth `x=1,…,6`, and second depth `x=1`, by monotonicity in x and depth. In that order the lists of residues of `p+a u² mod n` over increasing `a|x` are

    (1); (617,698); (1372,1710); (963,1252,1830);
    (6010,7774); (6194,6819,7444,9319); (2351).

None vanishes at `a=lG`. A repeated root still pays elsewhere: at `(b,U,V,T)=(2,1,701,18)` the factor `3²|T` suffices.

**Gap.** The negative character and even arbitrarily many near pairs give no intersection at one class. At a hypothetical prime with no Type II solution every class has at most one pair at square price two, and there is no pair even of that price with `u=1` on the smaller side. Conversely, colliding two such near pairs gives only ★ with the even endpoint exactly twice odd, where an unabsorbable fourth-power-free payment is possible. There is no argument here forcing either an ordinary singleton or any collision somewhere, even allowing several different reserves and dropping all original height restrictions on the inverse labels. The density argument excludes a repair premise on selected soluble inputs, not an almost-all substitute for this step.

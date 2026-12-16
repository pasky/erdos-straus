## §0

Result: At every prime `p≡1 (8)` there are equal-multiplier reflected conics with the prescribed deep dyadic signatures and **both actual marks at every preselected finite set of primes**; this still works at `8/241`. Label: PROVED rel. Dirichlet in reduced progressions and quadratic reciprocity.
Result B: Actual opposite-chart pairs with **unequal** multipliers can have fixed common labels and unbounded dyadic depth even at `8/131`. Label: PROVED (finite examples).
Result C: With ratios equal, dyadic depth tending to infinity and multipliers asymptotically equal, **any fixed algebraic curve source** suffices without the shape or weighted agreement restrictions. It must use a constant-parameter conic with an ordinary rational specialization. No nonconstant polynomial family through even one admissible point. Label: PROVED (using CONTACT §11 for specialization).
Scope: A supplies one conic simultaneously meeting all selected tests, NOT a pair meeting the marks at all prime factors of its labels. B is not an equal-multiplier construction. C is a restriction on exact constructions, not a supply of them. No proof or disproof of ordinary ES.
Review: cross-model report `data/z111/xreview/REVIEW_MIRROR.md` (coverage per report).
Triage: METHOD-CX
STATUS delta: none

# MIRROR — reversing a descent at a prescribed prime

| Screen (`data/z58/screens`) | Scope |
|---|---|
| F1 odd squares | Prime base only. The auxiliary prime must be a nonresidue; the prescribed negative sign would be impossible for the square Jacobi character on units. |
| F2 numerator 8 | A includes `8/241` and B includes `8/131`, both actual failures (§6). A at 8 uses `p≡1 (16)`, not 131. No C-even (★) assertion at the twelve large zeros. |
| F3 composite zeros | No composite base, in particular neither 4545 nor any of the 285 (★) composite zeros. |
| F4 prime line zeros | No output on a restricted line. A includes primes `1 mod 8` on both prime panels (e.g. 409); B uses 193, a zero of the `b=1` line. |

## 1. The target and what is supplied

Use the orientation `μ=p` of [CONTACT](../z110/CONTACT.md) §§10–12. For a prime p, numerator h and integer `M≥2` the two marks with equal multiplier k are

    hAB | 1+k p^{M+1},             hAB | p^{M−1}+k.                (1)

The other requirements are `A,B,k>0`, `(A,B)=1`, `k|A+B`, `p∤ABk(A+B)`. The exact criterion of CONTACT requires `L=2^{v₂(M)}` large compared with the shape of the labels. For instance a sequence with `(A+B)²/(AB)=o(L)` suffices. **Both** the mark and shape restrictions matter in interpreting a construction.

**Theorem A.** Take `h=4, p≡1 (8)` or `h=8, p≡1 (16)`, p prime. Let `L≥h` be any power of 2. Prescribe **any finite set S of primes**. There exist labels satisfying the other requirements, `F=(A+B)/k`, an arbitrarily large prime `q≡3 (4)` outside S, and positive integers with

    (q/p)=−1,  u=h/2,       A=a a′,   B=b b′,
    (pk−1)/2=q a b,         (pk+1)/2=u a′ b′,                     (2)
    a≡1+2L,  b≡1 mod 4L,    (a/p)=−1,    (b/p)=1.

In particular `p²k²−1=2h q AB`, and `(AB/p)=−1`. We can have `F` arbitrarily large after fixing q. Also:

* No prime of `S∪{q}` divides `ab`; no odd prime `ℓ≠p` of S with `4|ord_ℓ(p)` divides `AB`.
* There are arbitrarily large M with `2^{v₂(M)}=L` for which (1) holds at **all prime powers in hAB supported on `S∪{2,q}`**, simultaneously.

The congruences and two signs for a,b are necessary tests for the respective negative components in (2). In fact (1) here is equivalent to

    p^M≡−1 mod ab,             p^M≡1 mod h a′ b′.                 (3)

Indeed `h a′ b′=pk+1`, `ab|(pk−1)`, `(ab,h a′ b′)=1`. At an odd prime ℓ of ab the first congruence requires `2^{v₂(ord_ℓ p)}=2L`, hence `ℓ≡1 mod 2L`. Then `(ℓ/p)=(p/ℓ)=(−1)^((ℓ−1)/(2L))`. This last rule multiplies on integers `1 mod 2L`; the two signatures in (2) realize **opposite** signs, not just the right product. The untested factors must still meet (3) prime by prime. In fact (2) **cannot** specialize by CONTACT's deep bound: that argument would imply `p|2q+1` (CONTACT §11.2 with `e=q`), impossible since `−1/2` is a square mod p.

## 2. Reverse through the p-powers

Here is the arithmetic source of the construction. Write `K=4u q=2h q`. The conic `p²k²−1=KAB, A+B=Fk` can be written

    k₁² − C k k₁ + p⁴ k² = K F²,    C=K F²−2p²,    k₁=K F B−p² k.

The shift `(k,k₁)↦(k₁,Ck₁−p⁴k)` multiplies the right hand side by `p⁴`. Rather than try to make a unit of a prescribed real quadratic field pay for the labels, choose F **at a sign change** of this recurrence. There the other square has negative forcing term: with `k_i=t>0`, `k_{i+1}=−w<0`, `b_*=(p²t−w)/(K F)`, the norm condition becomes

    p^{4i}=K b_*²+t w.

We take `t=1, b_*=−1`. Let n be a positive odd integer and put

    i=2n+1,    P=p^{2i−1},    F=p²(P²−1)/K−1,    w=p^{4i}−K.        (4)

Require `P≡−1 mod q²`, `q|(4n+1)`. These conditions and further choices of n,q come in §§4–5. Then F is integral and odd: `v₂(P²−1)=v₂(p−1)+1≥v₂(u)+3`. It is `−1 mod p`. We take n sufficiently large after choosing q, so in particular `F>2p⁴`.

Start with `k_i=1, k_{i+1}=−w`. For j from i down to 1 use

    k_{j−1}=(C k_j−k_{j+1})/p⁴,       B_j=(k_{j+1}+p² k_j)/(K F),
    A_j=F k_j−B_j=p² B_{j−1}.                                      (5)

Here the formula for `B_j` also applies at `j=0`. To check integrality, at stage j the norm is

    k_{j+1}²−C k_j k_{j+1}+p⁴ k_j²=K F² p^{4j}.

This follows at i by (4), and backwards by the shift identity. Both starting entries are p-units. Since `p∤k_{j+1}` the norm gives `p⁴|C k_j−k_{j+1}`. Also

    k_{j−1} k_{j+1}=k_j²−K F² p^{4j−4}

preserves p-units even at `j=1`, since `(K/p)=−1`. Positivity and `k_{j−1}>k_j` follow backwards by `C>p⁴+1`. The B's are integers: `B_i=−1`, and (5) or reduction modulo `KF` propagates divisibility, since `p∤KF`. All B's are p-units, and `B_j>0` below i. We have

    K A_j B_j=p² k_j²−p^{4j}.

Set `A=A₀,B=B₀,k=k₀`. Then `p∤ABk(A+B)`. Also `(B,F)=1` by (5) from `B_i=−1`, and `(B,k)=1` by the displayed identity, so `(A,B)=1`.

## 3. Split labels, not just their product

Put `(e_j,u_j)=(q,u)` for j even and `(u,q)` for j odd. Initialize

    b_i=−1, b′_i=1,       b_{i−1}=X=(P+1)/(2q),   b′_{i−1}=Y=(P−1)/(2u).

For `j=i−1,…,1` run the two recurrences

    p² b_{j−1}=2 e_j F b_j−b_{j+1},       p² b′_{j−1}=2 u_j F b′_j−b′_{j+1}.

Finally set

    b=b₀, b′=b′₀,     a=(2u F b′₀−b′₁)/p,     a′=(2q F b₀−b₁)/p.     (6)

These are **integers**. In detail let `X_j=(p k_j−p^{2j})/2, Y_j=(p k_j+p^{2j})/2`. The k's are odd by (5) and `k_i=1`. At `j=i` we have `B_j=b_j b′_j` and

    X_j=p e_j b′_{j−1} b_j,         Y_j=p u_j b_{j−1} b′_j.

Their product gives `B_{j−1}=b_{j−1} b′_{j−1}` by (5). To propagate down, use `X_{j+1}=2p u q F B_j−p² Y_j` and its swap. For `j≥1`, `X_j/p,Y_j/p` are p-units, so knowing the factors at index j are p-units implies the same at `j−1`. All entries have only possible denominator a power of p. At zero this computation gives (2)'s two product identities, with `X₀,Y₀` p-units, hence integrality again and `A=aa′`. Positivity of the final entries follows by backwards growth from `X,Y>1` and `F>2p⁴`.

Modulo p the forward recurrence gives `−1=b_i≡(2F)^i q^{n+1}u^n b`; (6) makes the first step valid modulo p as well. Since n is odd, `F≡−1 mod p` and 2 is a square, `(b/p)=1`. Thus `(a/p)=−1` by (2).

## 4. Prescribing the two binary signatures

We first choose congruence classes of q and n modulo powers of 2, using (4) and (6) over the dyadic integers (no primality or odd-place conditions yet). Let `u=2^δ`, so `δ=1 or 2`, `p≡1 mod 4u`. Set

    T_e = [[2eF/p²,−1/p²],[1,0]],   R=T_u T_q,   R′=T_q T_u.

Then

    (b₀,b₁)^t=R^n (X,−1)^t,       (b′₀,b′₁)^t=(R′)^n (Y,1)^t.     (7)

For `q≡3 mod 4`, n odd, `b≡−X≡1 mod 4` by the top row of R. Also `Y` is even; `b′₀` is even and `b′₁≡−1 mod 4u` by the bottom row of R′ (off-diagonal `2u F/p²` acts on an even entry). Hence `a≡1 mod 4u`.

We detail the bit lifts. Changing q by `2^j`, `j≥2`, changes F by a multiple of `2^{j+1}`, X by exactly `2^j` times a unit, Y not at all. Both matrices change by multiples of `2^{j+1}`. Thus the bit of b at `2^j` toggles without changing a modulo `2^{j+1}`.

Changing n by `2^j`, `j≥1`, changes P by a multiple of `2^{v₂(p−1)+2+j}` by squaring. The induced changes of F,X,Y are multiples of `2^{j+3}`; changes of the two matrices are multiples of `2^{j+4}`. For the effect of the exponent alone, put `d=j+1+δ`. In `R^{2^j}−I` the top row is divisible by `2^d`. In `(R′)^{2^j}−I` the top right has **exact** valuation `j+1`, both entries on the bottom row are divisible by `2^d` and the bottom right has **exact** valuation d. Indeed write

    R = [[4u q F²/p⁴−1/p², −2u F/p⁴],[2q F/p²,−1/p²]],

and interchange q,u for R′. In each square minus I the diagonal entries are divisible by `4u` with the bottom right exactly so (`p^{-4}−1−4u q F²/p⁶`); the off-diagonals have gained one factor of 2 by the trace. Further squaring gains one bit at every step by `2V+V²` for a matrix `I+V` (the product of off-diagonals has valuation at least `2(j+1)+δ`). Consequently the bit of **a** at `2^d` toggles: `b′₀` is even, `b′₁` odd, and the change of `b′₀` from the exponent is multiplied by `2u` in (6). The changes through X,Y,F and the matrices do not affect that bit: for Y the bottom left of `(R′)^n` is even, and in (6) the top coordinate has even coefficient. The change in b is divisible by `2^d`.

Thus first choose b modulo `4u` by q. At each bit `d≥δ+2`, choose n by the increment `2^{d−1−δ}` to set a, then q by `2^d` to set b. This prescribes (2) modulo `4L` since `L≥h`. There is one more bit to control. Write `L=2^m` and take `j=m+1−δ≥2`. Changing n by `2^j` leaves a,b unchanged modulo `4L`, but changes `b′=b′₀` by exactly `2^{j+1}` times a unit (top right of the powered matrix difference acting on the odd second entry; its top left is divisible by `2^{j+1+δ}`). Thus we may ensure `v₂(b′)≤m+2−δ`. Since `a′` is odd by (6)–(7),

    v₂(pk+1)=1+δ+v₂(b′)≤m+3.

All these congruences persist on arithmetic progressions of power-of-two step by the same divisibility estimates.

## 5. All preselected primes on the same pair

It remains to show that q can be a large prime of the indicated character and (4) and the finite prime conditions can hold simultaneously. Remove 2,p from S. At each `ℓ∈S` require `4n+1` divisible by the odd part of `ℓ(ℓ²−1)`, so `n≡−1/4 mod ℓ`. Then P modulo ℓ has 2-power order and is determined by the dyadic class of n after increasing its precision if necessary. Choose q modulo ℓ as follows:

* If `P≠±1 mod ℓ`, take `4u q≡p²(P²−1) mod ℓ`, so `F≡0`. Both matrices in (7) are scalar modulo ℓ and X,Y are nonzero. All four entries `a,b,a′,b′` are nonzero by (6)–(7).
* If `P=±1 mod ℓ`, take `u q≡p² mod ℓ`, so `F≡−1`. Now `p²R` and `p²R′` are unipotent of trace 2 and determinant 1; take their nth powers by `I+n(U−I)`. Substitution in (6)–(7) gives respectively

      P=1:    p^{2n} b=1/q,    p^{2n+1} a=−1−2n,
      P=−1:   p^{2n} b=−2n/q,  p^{2n+1} a=1

  modulo ℓ. These are nonzero in both cases. Here `4∤ord_ℓ(p)` since `4n+1` is odd.

Take q by Dirichlet in the resulting reduced class, specifying also any nonresidue modulo p and the dyadic class of §4. Write `ord_q(p)=2d₀` with d₀ odd by reciprocity and `q≡3 mod 4`. Add `d₀ q|4n+1` to the odd divisibility requirements on `4n+1`; they are simultaneous by taking a common multiple and CRT with the dyadic class of n. This gives arbitrarily large n, and `P≡−1 mod q²` by odd-prime lifting. At q, `X≡0, Y≡−1/u, F≡−1`. By (7), reducing the triangular matrices,

    (−p²)^n b≡2u n/p²,         p (−p²)^n a≡2n+1 mod q,

both nonzero. This proves the claimed support properties.

Finally choose M of exact dyadic part L divisible by the orders of p at the odd prime powers in `hAB` supported on `S∪{q}`. Those orders all have dyadic part at most 2, including at q. At 2, `v₂(hAB)=v₂(pk+1)≤m+3≤v₂(p^M−1)` by §4 and `p≡1 mod 8`. This proves A.

**Missing for existence.** The product shape here is `(A+B)²/(AB)=K F² k²/(p² k²−1)` and can be enormous compared with L. There is no uniform control of the untested orders in (3). Enlarging S changes the labels; no compactness principle turns these local marks into a match. Conversely, fixing the constructed labels fixes the whole prime support, and sending only M to zero dyadically would force `ab=1`, excluded here.

## 6. Controls

**B.** For unequal multipliers put k in the first mark of (1) and l in the second, both dividing `A+B`. Here are two exact pairs:

| h | p | A | B | k | l | M progression | `1+pk,p+l mod hAB` |
|---|---|---|---|---|---|---|---|
| 8 | 131 | 2 | 4903 | 5 | 981 | 8772 mod 9804 | 656,1112 |
| 4 | 193 | 31 | 77 | 3 | 27 | 22 mod 30 | 580,220 |

Powering checks each row. Each progression contains arbitrarily dyadically divisible positive M by CRT. The ratios of the fixed labels satisfy the shape bound but the multipliers do not approach each other. Neither row comes from specialization on its displayed labels; at 131 there is no solution at all for numerator 8.

**Replay.** `scripts/z111_mirror_check.py` uses elementary exact integers. For each of 131 and 241 it tests `8/p` directly: order denominators `x≤y≤z`, giving `p/8<x≤3p/8`, then `px/(8x−p)<y≤2px/(8x−p)`, with z determined. It also checks B and a full reverse construction at `p=17,h=4,q=3,n=5,L=4`: the labels pass (1) at all primes through 211 for a common M with exact dyadic part 4, but `227|ab` and `227≡3 mod 4` preclude that phase globally. The numerical tests are not inputs to A.

```
ulimit -v 600000; timeout 12 uv run --offline --no-project python -B scripts/z111_mirror_check.py
```

## 7. The cost of changing the shape: saturation by entire conics

Here p is any fixed prime `≥5`, `h=4 or 8`. Allow **unequal** multipliers `k,l` throughout. Use equal labels, i.e. (1) with l in the second mark. Put

    N=A+B,      F=N/k,    G=N/l,   T=FG,
    K=(p²kl−1)/(AB),              H=KT.

Call positive integral tuples `(A,B,k,l,K,F,G)` satisfying these identities, `h|K, (A,B)=1, p∤ABklN` **admissible**. Thus `p∤H`. The marks imply admissibility given the label and multiplier conditions, since `−pk,−pl` are inverse modulo `hAB`. Admissibility does **not** require the marks. At fixed `(K,F,G)` the fibre of the identities is the affine conic

    p²(A+B)²−HAB=T,        k=(A+B)/F,   l=(A+B)/G.               (8)

Its projective closure is nonsingular (`H≠0,4p²`). Here H is **four times** CONTACT's H of §11 when `k=l`.

**Theorem C.**

1. Let Z be any fixed algebraic set in the seven coordinates. With at most finitely many exceptions, **each admissible point of Z lies on an entire fibre (8) contained in Z**. In particular any fixed algebraic curve, apart from finitely many admissible points, contributes only finitely many constant-parameter conics. No map to these identities by polynomials in any number of variables can be nonconstant and pass through even **one** admissible point.
2. Suppose a sequence of actual pairs has `L=2^{v₂(M)}→∞` and `k/l→1`. If its labels and multipliers `(A,B,k,l)` lie on a fixed algebraic curve (or a finite union of such), then `E(h,p)` follows, **without** either estimate of CONTACT (18). More generally one needs only that the fixed algebraic restrictions in part 1 contain whole fibres for at most finitely many admissible parameter triples. If infinitely many distinct pairs of labels occur, at least one of the resulting conics contains the ordinary rational specialization described in §9.

Thus an escape using varying parameters requires more than large coordinates on a fixed curve. For instance, for A's construction with `q` fixed and `F→∞`, no algebraic relation can couple F to k: such a polynomial would have to vanish identically in k for infinitely many F. This does not exclude using a recurrence with unbounded index, as §2 does.

### 7.1 A descent that works also when the two multipliers differ

We prove that on admissible tuples with `H→∞`, the larger label eventually exceeds `H^d` for **each** fixed d. The case `A=B` gives only `A=B=1` and bounded k,l, so take `A>B`. Then `H>4p²`: otherwise

    p²(A−B)²=T−(4p²−H)AB≤T=H/K≤p²,

with strict inequality since `p∤H`. Write `C=H−2p²` and `ρ>1` for the larger root of `X+1/X=C/p²`. Start at `(A₀,B₀)=(A,B)` and iterate

    A_{j+1}=p² B_j,       B_{j+1}=C B_j−p² A_j,      N_j=A_j+B_j.

Direct substitution gives

    p²N_j²−H A_j B_j=p^{4j} T,          N_{j+1}=H B_j−p²N_j.    (9)

All `B_j,N_j` remain p-units by reduction modulo p. Moreover both F and G divide every `N_j`. For the real descent put `x_{−1}=A, x_j=B_j/p^{2j}`. Then `x_{j+1}=(ρ+1/ρ)x_j−x_{j−1}`. Since `(A−ρB)(A−B/ρ)>0`, `x_0/x_{−1}<1/ρ`. The solution `x_j=c ρ^j+d′ρ^{−j}` has `c<0`, and `x_j−x_{j−1}/ρ<0` for all j. Hence there is a first `i≥1` with `B_i<0`, and

    B≥(ρ/p²)^{i−1},       p^{4i} T=p²N_i²+H A_i |B_i|.

At that flip, `1≤A_i |B_i|≤p^{4i}/K`, hence `F,G≤|N_i|≤p^{4i}/K` and `H≤p^{8i}/K`. Thus `i→∞` when `H→∞`, while `ρ` grows proportionally to H at fixed p. This proves the claimed growth. No contact, sign-distribution or phase assumption entered.

### 7.2 Why an isolated algebraic condition cannot follow the labels

It suffices to work with rational-coefficient equations for Z: in each defining polynomial expand its coefficients in a basis of their finite-dimensional rational span. At a rational point every component equation must vanish, and vanishing of the components along the conic suffices also for the original polynomial. Use finitely many equations by Noetherianity.

Substitute the two linear expressions in (8) and clear denominators in a fixed component equation. The resulting integer polynomial in A,B has bounded degree and coefficients `O((1+H)^c)` for some fixed c, since `K,F,G≤H`. If it does not vanish identically on (8), its resultant in B with (8) is nonzero by irreducibility. The determinant formula gives coefficients polynomially bounded in H again. A common point gives a root A, so `|A|` is bounded by a fixed power of `1+H` by the elementary polynomial root bound. Likewise for B. This contradicts §7.1 at unbounded H. At bounded H there are only finitely many parameter triples, and isolated intersections on their conics give finitely many exceptions. This proves saturation. A curve contains only finitely many distinct whole conics. For a curve given only in `(A,B,k,l)`, take its graph with the three rational functions on `ABkl≠0`, then the Zariski closure; its dimension is at most one.

## 8. Why even a single specialization rules out a polynomial family

In fact replace the affine line by a smooth irreducible affine curve over ℂ with just **one geometric point missing** from its smooth projective completion. Suppose the seven coordinates are regular functions satisfying the identities and their values at one point are admissible. Use degree = pole order at the missing point, nonnegative for each nonzero regular function; degree zero forces a constant. All functions below are nonzero where required: the specialization and (9) ensure `A_j,B_j,N_j` are nonzero as functions for **every** j. In (9), F and G divide `N_j` as regular functions, so `T|N_j²`.

Suppose `d=deg H>0`, put `a_j=deg A_j,b_j=deg B_j`. By (9), `d+a_j+b_j≤2 max(a_j,b_j)`. Orient the initial pair with `a₀>b₀`. Whenever `a_j>b_j`, one has `a_j≥b_j+d`, and

    A_j B_{j+1}=p² B_j²−p^{4j} T,
    b_{j+1}≤max(2 b_j,deg T)−a_j ≤ max(b_j−d,−b_j),

since `deg T≤d`. Thus for `b_j>0` we have `b_{j+1}<b_j=a_{j+1}`; at `b_j=0` the next degrees are both zero, impossible by the first inequality. This strict descent is a contradiction. So H, hence K,F,G, are constant. The left hand quadratic of (8) factors over ℂ into two independent linear forms with nonzero constant product; both must be constant, finishing the proof. A polynomial parametrization in several variables restricts to each line through the admissible specialization, so it too is constant.

This is about the identities holding on the parameter space, **not** only along an unknown sparse subset. Nor can one simply use this proof with two missing points. On a punctured line with parameter Z one may replace A by `ZA` and K by `K/Z`, recomputing F,G with fixed k,l. This passes through any given point and need not have constant H, though the K denominator precludes an infinite integral output from positive integer Z.

## 9. Return to ordinary height on the same fibre

In part 2 of C we have bounded H by part 1, including the case of only finitely many different labelled tuples. Thus `k/l=G/F→1` gives `F=G` eventually. On an infinite constant-parameter subsequence of actual pairs apply CONTACT §11.2 with `μ=p,ν=1`, multiplier k and its parameter `H/4`. Its explicit cutoff (20) is eventually met. That argument produces `K=4eu`, `k₀=(2e+1)/p` integral and positive rational labels `R/t,S/t` of common reduced denominator t, with

    (R+S)/t=F k₀,      (R/t)(S/t)=(e+1)/u,     h | 2u/t².

Consequently `K(R/t)(S/t)=p² k₀²−1`. This is a point of the **same conic** (8). With infinitely many distinct labels one can select the subsequence on a whole fibre contained in the algebraic restrictions. The extraction can also be tested just from that fibre: enumerate `e|K/4`, require `p|2e+1`, solve the rational sum-product quadratic above, and check the denominator condition. With `v=2u/(ht²)` and `j=tF` the integer denominators are `v j S,v j R,p v R S` by `h v R S=p k₀+1`. This proves C. No conclusion that the large labels themselves pay.

**Screens.** F1, F3, F4 as in §0: prime normalization, no composite or restricted-line assertion. F2 is particularly relevant to part 2. B at 131 is even a constant source but lacks convergence of the multipliers; A at 241 need not have all the marks, and for fixed q and increasing F it cannot stay on any one curve. These results do not convert the construction of A into ordinary ES.

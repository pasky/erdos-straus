## §0

> **Erratum (z113):** Result E’s §16 complete-splitting tail is now PROVED rel. Lean-checked Dedekind ERH (openai/math 384, unrefereed) and the original classical inputs. The two local supplies remain separate, not full marks (`notes/z113/LIT.md` §3 row 8).

Result: A. At every prime `p≡1 (8)` there are equal-multiplier conics with the required dyadic and Jacobi signatures, the negative component avoiding any preselected finite S and the positive component meeting its mark at S. This still works at `8/241`; these conics cannot pass CONTACT's deep cutoff. Label: PROVED rel. Dirichlet in reduced progressions and quadratic reciprocity.
Result B: Actual opposite-chart pairs with **unequal** multipliers can have fixed common labels and unbounded dyadic depth even at `8/131`. Label: PROVED (finite examples).
Result C: With ratios equal, dyadic depth tending to infinity and multipliers asymptotically equal, **any fixed algebraic curve source** suffices without the shape or weighted agreement restrictions. It must use a constant-parameter conic with an ordinary rational specialization. No nonconstant polynomial family through even one admissible point. Label: PROVED (using CONTACT §11 for specialization).
Result D: Even allowing independent exponents, bounded sums of rational S-units for both labels force bounded labels. Over a fixed number field, the exact dividing line for such constructions is bounded H (allowing the field and S to be chosen once). Label: PROVED rel. number-field Subspace Theorem and classical quadratic units.
Result E: Even fixing the nonresidue on the **ordinary** side, a projected multiplier ≤`4h` times that prime and an integral projected product, local supply persists. Separately, with e (hence the projected data) depending on the prime lists, depths and L, one can force prescribed valuations on **all four columns** (§17). Label: CONDITIONAL on Dedekind GRH for `L_r=ℚ(ζ_r,p^{1/r})` for odd prime r (§16; Chebotarev and Brun–Titchmarsh are unconditional; external verification caveat in §14).
Result F: For CONTACT §11 exact pairs (`μ=p`, `L→∞`, equal ratios, `k/l→1`, both conditions (18), `hAB∤1+pk`), even **one divisor** of `ABkl` carrying a positive fraction of the label height cannot come from bounded sums of rational S-units, even allowing small errors in their multiplicative support. Label: PROVED rel. number-field Subspace Theorem, classical quadratic unit theorem and CONTACT's elementary freezing.
Scope: A and E supply conics meeting all selected tests, NOT pairs meeting the marks at all prime factors of their labels. E removes A's sign obstruction but still misses the shape: `F k₀>C₀+1` in the large-index construction. It works even at `8/241`, so is not evidence for ordinary ES. B is not an equal-multiplier construction. C and D restrict exact constructions; they do not supply them. No proof or disproof of ordinary ES.
Review: cross-model reports `data/z111/xreview/REVIEW_MIRROR.md` and `data/z111/xreview/REVIEW_MIRROR2.md` (focused second review of F); coverage per report.
Triage: METHOD-CX (A,B,E) / BARRIER-SCOPED (C,D,F)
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

Indeed `h a′ b′=pk+1`, `ab|(pk−1)`, `(ab,h a′ b′)=1`. At an odd prime ℓ of ab the first congruence requires `2^{v₂(ord_ℓ p)}=2L`, hence `ℓ≡1 mod 2L`. Then `(ℓ/p)=(p/ℓ)=(−1)^((ℓ−1)/(2L))`. This last rule multiplies on integers `1 mod 2L`; the two signatures in (2) realize **opposite** signs, not just the right product. The untested factors must still meet (3) prime by prime. In fact (2) **cannot** specialize by CONTACT's deep bound: that argument would imply `p|2q+1` (CONTACT §11.2 with `e=q`), impossible since `−1/2` is a square mod p. Thus the finite tests cannot detect this obstruction; the construction does not deliver a sequence even meeting the shape condition (for each L one may take F as large as desired).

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

It remains to show that q can be a large prime of the indicated character and (4) and the finite prime conditions can hold simultaneously. Remove 2,p from S. At each `ℓ∈S` require `4n+1` divisible by the odd part of `ℓ(ℓ−1)`, so `n≡−1/4 mod ℓ`. Then P modulo ℓ has 2-power order and is determined by the dyadic class of n after increasing its precision if necessary. Choose q modulo ℓ as follows:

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

## 10. Independent exponents: a two-scale rigidity theorem

Even finitely many unrelated powers can fill a set of high algebraic dimension. So Theorem C alone need not apply to a source using them. Here is what happens on such a source. The height is absolute logarithmic Weil height, with absolute values normalized for the product formula. In §§10–13 write S for a fixed finite set of places of a number field J, containing the archimedean places; an S-unit has absolute value one outside S. The number of terms in a bounded sum is bounded, **not** their exponents or heights. Fix p as before.

**Theorem D.** Take any family of admissible tuples of §7.

* A,B can both be written as bounded sums of **rational** S-units for some fixed S if and only if the labels are bounded.
* A,B can both be written as bounded sums of S-units for **some fixed number field** J and fixed S if and only if H is bounded. In the reverse direction two terms per label suffice, over a compositum of real quadratic fields.
* The forward implications are stable under small coefficient errors, as follows. In the rational assertion no sequence with `X=log max(A,B)→∞` can have both representations even when each summand is multiplied by a varying nonzero rational of height `o(X)`. In the field assertion no sequence with `Y=log H→∞` can have both representations even with individual varying nonzero coefficients in J of height `o(Y)`.

Thus on a sequence of actual reflected pairs as in C.2, but replacing the algebraic-curve assumption by bounded sums as in D, `E(h,p)` follows. Over ℚ, with `k/l→1` and `L→∞`, the marks must eventually specialize at p **on the very same labels**: k,l are bounded and hence eventually equal, `p^{2M}≡1 mod hAB` by (1), and the dyadic part of each of the finitely many possible orders of p is eventually at most L. Hence `p^M≡1` on that modulus. This applies, for instance, to any fixed bound on the number of terms in signed expansions in powers of p. Over a number field we get bounded H and §9, not necessarily specialization on the large labels. As in C, this use of D needs no prior shape estimate. The two results concern the labels themselves, **not just their ratio** or divisors of sparse numbers. The converse in D provides S-unit expressions for labels, not marks.

### 10.1 Two units and the exclusion of rational splitting

Assume `A>B` by ordering. With ρ as in §7.1, let

    U=(B−ρ A)/(ρ B−A).

We have

    ρ+1/ρ=H/p²−2,            U+1/U=2+(H−4p²)kl.                   (10)

Indeed `(B−ρ A)(ρ B−A)=ρ T/p²`, and `(U−1)²/U` gives the second identity. Thus ρ is a unit away from p and U is an algebraic integer unit. Here ρ is irrational. Otherwise `H(H−4p²)` would be square. Write `H=z a², H−4p²=z b²` with the same squarefree z. Since `p∤H`, `z|4`; and `4|H` makes both a and b even. Then `z((a/2)²−(b/2)²)=p²` gives `z=1, H=(p²+1)²`. But (8) becomes

    (p² A−B)(A−p² B)=T≤(p²+1)²/4.

Positivity forces `A≥p² B+1`, making the first factor alone too large.

When H is bounded there are finitely many choices of ρ and T. Outside a fixed S the factors of `(B−ρ A)(B−A/ρ)=T/p²` are integral with unit product. They are therefore S-units. Solving these two linear expressions gives A,B as sums of two S-units after enlarging S by the fixed coefficients' primes. Include also the bounded case `A=B`. This proves the nontrivial reverse implication.

## 11. Passing from small-coefficient sums to identities

We give the argument since the two height scales are different and the field is fixed. For nonzero `x∈J` write `e_S(x)=Σ_{v∉S}|log |x|_v|`. On a sequence of scales `Z→∞` call x small if `ht(x)=o(Z)`, and almost a unit if `e_S(x)=o(Z)`. Products, quotients and fixed powers preserve each property. A bounded sum of almost units need not be almost a unit, but its **denominator** outside S has weight `o(Z)`, by the ultrametric inequality. A small coefficient times an S-unit is almost a unit.

**Lemma.** In a nondegenerate zero sum of a fixed number r of almost units all pairwise ratios are small. Nondegenerate means no nonempty proper zero subsum at each index.

**Proof.** This is an almost S-unit argument in the spirit of Evertse; no novelty claimed for the lemma. Use the projective form of the Subspace Theorem, which does not require the coordinates to be S-integral. Induct from `r=2`. If the result fails, pass to a subsequence where the projective log height h of the terms is `≫Z`, since h bounds the height of every ratio. Use the first `r−1` terms as vector and the r linear forms given by the coordinate forms and minus their sum. At each place of S omit a form of maximal absolute value; fix the choices on a subsequence. The remaining forms at each place are independent. The product of their absolute values over S is at most

    exp(−h+o(Z)).

Indeed for each term its product over S is `exp(o(Z))` by the product formula. The product of the omitted maxima is `exp(h+o(Z))` by the outside-S bound. Also the log height of the vector is `h+O(1)` and its product of local sup norms over S has log `h+o(Z)`, since the last term is minus the sum of the others. After dividing each form value by the local sup norm, this is the number-field Subspace Theorem inequality with exponent `r−1+1/2` for all large indices. Thus there is a fixed additional linear relation on the first `r−1` terms along an infinite subsequence.

Take a fixed minimal vanishing subsum of this relation on a further subsequence. Induction, absorbing its fixed coefficients, gives two original terms with small ratio. Replace them by their nonzero sum, which is an almost unit since it is one term times one plus a small ratio. The shorter original relation is still nondegenerate. A second use of induction makes all original ratios small, contradicting `h≫Z`. This proves the lemma.

**Laurent consequence.** Given a fixed list of almost units on this sequence, pass to a subsequence so that the height divided by Z of every integer-exponent monomial has a limit in `[0,∞]` (countable diagonal selection). The exponent vectors yielding small monomials form a saturated subgroup of the free abelian exponent lattice by the height rules, in particular `ht(x^n)=|n|ht(x)`. In its free quotient choose a basis and lift the basis by monomials `g₁,…,g_d`. Each original entry is then a small scalar times a fixed Laurent monomial in the g's. Use the corresponding formal variables instead, keeping the small scalars at their actual values.

Any fixed Laurent relation with small coefficients true on the sequence is now an identity in the formal variables for all sufficiently late indices. Indeed, otherwise collect by exponent and choose an infinite subsequence with the same nonempty support of nonzero coefficients. These coefficients are still small by the usual sum bound on height. A minimal zero subsum at evaluation, with fixed indices on a further subsequence, would make two different exponent monomials have small ratio by the lemma. This contradicts the choice of quotient and limits. This argument needs neither uniform Subspace Theorem constants nor an upper bound on the heights of the g's.

## 12. The two scales force different things

Suppose either forbidden sequence of D exists, again with `A>B`. By §7.1, `Y=o(X)` whether H stays bounded or tends to infinity (one can pass to one of these alternatives). In the field assertion `Y→∞` is assumed. The numbers H and T are small at scale X. Fix the two sum lengths on a subsequence.

**First, at scale X.** Use the Laurent consequence on all summands of A,B. In the formal variables (8) holds identically, with scalar H,T. At least one of the Laurent polynomials for A,B is nonconstant at all sufficiently late indices, since any constant coefficients have height `o(X)`. Factor (8) over `J(ρ)`:

    (B−ρ A)(B−A/ρ)=T/p².

The two factors must be monomials times scalars, with opposite exponent vectors. If `ρ∉J`, conjugation fixing J exchanges the factors but keeps every exponent unchanged. Both exponents would be zero, impossible. Thus `ρ∈J` eventually. This already contradicts §10.1 for `J=ℚ`.

**Second, at scale Y.** In the remaining case ρ and U now lie in the same fixed field J. Enlarge S by the places over `2p`. Both are S-units. By (10), `ht(ρ)≍Y` and `ht(U)≍X`, using `kl=N²/T` and `Y=o(X)`. Repeat the Laurent construction at the smaller scale Y including ρ and U in the list. Both passes use the same summands: the coefficient heights are `o(Y)`, hence also `o(X)`. We do **not** assume H or T small at this scale. The exponent vectors for ρ and U are linearly independent: a nonzero U exponent dominates any fixed power of ρ in height, and no nonzero fixed power of ρ is small. We have the formal identity

    (U−ρ) A=(ρ U−1) B.

In particular `ρ−1` divides `A−B` in the Laurent ring. To see it, change the integer basis so that ρ is a small nonzero scalar times `Z₁^a` with `a≥1`. On each root of `ρ=1` the monomial U still depends on another variable, so `(U−1)(A−B)=0` there forces `A−B=0`. The roots are distinct. The exponent supports are fixed on a subsequence before division. The quotient has bounded support and small coefficients: clear the fixed negative powers of `Z₁` and use univariate division, with fixed degree and small leading coefficient and inverse, then restore the powers. Thus upon evaluation

    A−B=(ρ−1)W,

where W is a bounded sum of almost units at scale Y. Now use

    T = p²(A−B)²−(H−4p²)AB = p²(ρ−1)²(W²−AB/ρ).

At every place outside S where `ρ−1` has positive order, `H=p²(ρ+1)²/ρ` is a unit and hence so is T since `T|H`. The positive log valuation weight there of `ρ−1` is therefore at most half the denominator weight of the last parenthesis, which is `o(Y)`. Outside S there is no denominator of `ρ−1`. Thus `ρ−1` is an almost unit at scale Y. The nondegenerate relation `1+(ρ−1)−ρ=0` contradicts the lemma since `ht(ρ)≍Y`. This proves D.

## 13. Why the distinction between fields matters

The unbounded algebraic-unit case on a fixed fibre is not vacuous. From **any** admissible point with `A>B`, keep its K,F,G and any fixed integer modulus. The real quadratic unit theorem gives a norm-one unit ε greater than one at the embedding where `ρ>1`. After a positive power, multiplication preserves the lattice `ℤ+ρℤ` in both directions and acts trivially on it modulo the chosen modulus times `pFG`. Indeed the lattice is commensurable with the ring of integers; take the unit equal to 1 modulo a sufficiently divisible ordinary integer there, using the finite unit group of the quotient.

Multiply `B−ρ A` by arbitrarily large positive powers of that unit, and read the new B,A in this lattice basis. The chosen value tends to `−∞` and its conjugate to zero from below, as `A>ρ B`. Hence both new coordinates are positive and tend to infinity. The action has integral determinant one and preserves the congruences, so primitivity, p-units, divisibilities by F,G and the norm (8) persist. This gives infinitely many admissible points, even keeping `k,l` modulo the prescribed modulus. For example `p=17,h=4,A=6,B=1,k=l=7,K=2360,F=G=1` starts such an orbit. This does **not** preserve marks at the new prime powers of the labels.

**Screens and gap.** F1–F4 as for C. At `8/131` B still evades agreement of the multipliers. At `8/241`, A with q fixed and F growing cannot have both labels produced by bounded sums of units in any fixed number field, despite satisfying the selected local tests. D rules out a short additive recipe for such conics, not arbitrary integer divisors, variable fields or arbitrary ratios of sparse sums. It supplies no all-factor match.

## 14. Moving the nonresidue to the side needed at order 1

There is an obstruction in A before any large-factor or shape question: its `e=q` is a nonresidue, whereas a specialization requires `e≡−1/2 mod p`. We now force the correct side, **keeping e and u fixed as the tests expand**. We use a prime at the sign change, not the unit input `k_i=1` in §2. The prime must solve a discrete logarithm and control both split-label recurrences without circular choices. The prime input is detailed in §16; the reported external Lean checks of Dedekind ERH are as in [z99 LIT_UPDATE](../z99/LIT_UPDATE.md) §1, unrefereed and not replayed here.

**Theorem E.** Take `h=4,p≡1 (8)` or `h=8,p≡1 (16)`, p prime. Choose **any** odd prime q with `(q/p)=−1`. There are fixed integers

    u=(h/2)q,       e≡3 mod 4,       k₀=(2e+1)/p ∈ [1,4h q],
    C₀=(e+1)/u ∈ ℕ,      (e/p)=1,      (u/p)=−1.

For every finite prime set S, and every sufficiently large dyadic `L=2^m` (depending on S), we can have simultaneously

    A=aa′, B=bb′,   k | A+B,    (A,B)=1,    p∤ABk(A+B),
    (pk−1)/2=e ab,        (pk+1)/2=u a′b′,
    a≡b≡1 mod 4L,         (a/p)=(b/p)=1,                        (11)

and (1) at all prime powers of `hAB` supported on `S∪{ℓ: ℓ|2eu}`, with one M of exact dyadic part L. `F=(A+B)/k` can be arbitrarily large. We can in addition demand `p^M≡−1` at every tested prime power of ab and `p^M≡1` at every tested prime power of `h a′b′` (in fact we avoid tested primes in ab).

Unlike A, the required ordinary tangency already has integral data `p k₀+1=2u C₀`. But §9 would need positive labels with **product** `C₀` and **sum** `F k₀`; their common reduced denominator must be 1 since it is odd with square dividing u. Hence the sum is impossible once `F k₀>C₀+1`. The large index construction still misses the required shape. This problem is not just that S fails to include the final prime support.

### 14.1 Terminal algebra

Let `K=4eu, i=2n+1` with n positive odd, `P=p^{4n+1}`. Seek an auxiliary positive prime t other than p with

    t≡−P mod 2e,   t≡P mod 2u,     p^{8n+4}≡K mod t,              (12)
    t≡1+2^{δ+2} mod 2^{δ+3},       δ=v₂(u),     (t/p)=−1.

Take `n→∞` in a progression **after fixing t**. Replace (4) and the initial data in §§2–3 by

    X=(P+t)/(2e),    Y=(P−t)/(2u),    F=(p² X Y−1)/t,
    k_i=t,       k_{i+1}=−w,          w=(p^{4i}−K)/t.

All are integers by (12), with F odd and `F≡−1/t mod p`. In particular `p² t−w=−K F` and `p^{4i}=K+t w`. The sign change and split-label arguments in §§2–3 use just these equations, `(K/p)=−1`, the p-units and `F,X,Y` sufficiently large. Explicitly `B_i=−1`, `A_i=F t+1=p² X Y`, `b_i=−1,b′_i=1,b_{i−1}=X,b′_{i−1}=Y`; in (5)–(7) the old q is replaced by **e**, the old u by **u**. The first split products are `p(t−P)/2, p(t+P)/2`. With `F≡−1/t mod p`, the forward congruence for b in §3 now gives `(b/p)=1`: both F and u have negative character, i and n are odd. The sign of a follows from that of e.

### 14.2 The two dyadic variables

First fix e. Work with the rational formulas in the dyadic integers, initially `n=1, t=1+2^{δ+2}`. X is odd, Y even. The base checks in §4 give `a≡1 mod 4·2^δ, b≡1 mod 4` for every `e≡3 mod 4`. Choose the bits of e so `b≡1 mod 4·2^δ` as well. This works exactly as the q increment in §4: `X∝1/e` is odd and `F+1/t∝1/e` is even, so changing e by `2^j`, `j≥2`, toggles the bit of b there. By CRT also require `e≡−1 mod q` and `e≡−1/2 mod p`. These conditions are compatible since `(q,2p)=1`. As `4·2^δ=2h` and `δ≤2`, the least positive choice modulo `2h q p` gives the asserted bounds and `u|e+1`. This e no longer varies.

To lift, keep t in its displayed dyadic class. For each `d≥δ+2`, changing n by `2^{d−1−δ}` toggles the bit of a at `2^d` while changing b by a multiple of `2^d`, as in §4. Indeed the changes of P have the same valuations, hence the changes of X,Y,F have the same lower bounds, and the matrices use only the valuations of u and the oddness of F,e.

Now change t by `2^{d+1}`. This toggles b at `2^d` without changing a modulo `2^{d+1}`. Here `ΔX` has exact valuation d, `ΔY,ΔF` have valuation at least `d−δ`. In R in §4 the top row changes by multiples of `2^{d+1}`, the bottom left by a multiple of `2^{d−δ+1}` and the bottom right is unchanged. The top right always has valuation at least `1+δ`; for R′ interchange the two off-diagonal valuation bounds. Thus under the iteration in (7) the first coordinate in the unprimed copy changes by `2^d` times a unit (top left odd), and the second by a multiple of `2^{d−δ+1}`. In the primed copy the changes are multiples of `2^{d−δ},2^{d+1}` respectively. These assertions follow inductively by multiplying one more matrix; (6) gives the claim for a. This sets both residues in (11). The extra n increment from the end of §4 again permits `v₂(pk+1)≤m+3`. Keep the resulting power-of-two progressions of n,t.

## 15. Avoidance even at arbitrary new primes with e,u frozen

Take one representative `n₀` of its dyadic class. At each odd `ℓ≠p` of S or dividing eu, we prescribe t modulo `ℓ^{1+v_ℓ(eu)}`. Interpret P at `n=n₀` and (7) over the residue field. Afterwards keep n in its class modulo a fixed D sufficiently divisible that P at all required precisions and the matrix powers modulo ℓ are unchanged: include the dyadic progression, the orders of p at those prime powers, and `|GL₂(𝔽_ℓ)|` for each ℓ. The matrices are invertible since their determinants are `p^{−4}`. In this section the symbol n in local formulas can thus be read as `n₀`.

If `ℓ|e`, set `t≡−P mod ℓ^{v_ℓ(e)}` and choose one more digit freely, i.e. choose `X mod ℓ`. Then `Y=P/u`, `F=1/P−p²X/u`, and the triangular matrices give

    (−p²)^n b=(1+2n)X−2u n/(p²P),     p(−p²)^n a=2(n+1)F P−1.

Neither is identically zero as a polynomial of degree at most one in X. Avoid the at most two zeros, possible even at 3. If `ℓ|u`, take `t≡P mod ℓ^{v_ℓ(u)}`. Then `X=P/e` and the two triangular matrices give `(−p²)^n b=X, p(−p²)^n a=−1` for any extra digit.

At `ℓ∤2peu` one of **just two** choices `t≡±P mod ℓ` always avoids ab. In each case `F=∓1/P`. Put `w₀=eu/(p² P²)`. For either matrix `J=p²R,p²R′` write

    J^n=c J−d I,    c=c_n, d=c_{n−1},
    c₀=0, c₁=1, c_{r+1}=(4w₀−2)c_r−c_{r−1}.

Indeed the trace is `4w₀−2` and the determinant is one. Equations (6)–(7) give

    t=P:   p^{2n} b=(P/e)((2w₀−1)c−d),     p^{2n+1} a=(1−4w₀)c+d;
    t=−P:  p^{2n} b=2u c/(P p²),           p^{2n+1} a=(4w₀−3)c−d.

If `c=0`, then `d≠0` so take the first. Otherwise failure of the second requires `d=(4w₀−3)c`; then in the first the a expression is `−2c`, and b can vanish only for `w₀=1`. But there `c=n,d=n−1`, impossible. These tests require no avoidance of the class 1 for t.

Together with the dyadic conditions these choices give the first two congruences of (12). Prescribe also any nonsquare class of t modulo p. Once §16 realizes the prime t and the remaining power congruence along the n progression, (11) follows. For sufficiently large L the dyadic parts of the orders at the tested odd primes (other than p) are at most L; as previously this handles all their powers. The prime 2 is handled by §14.2. Choose M of exact dyadic part L divisible by all the required orders, proving E subject to the prime step.

## 16. The prime step and its analytic input

**Claim.** With the classes above, we can choose a prime t in the prescribed classes having p as a primitive root and `K≡p^{8n+4} mod t` for n in an infinite subprogression of `n≡n₀ mod D`.

Let M here be an auxiliary modulus, a common multiple of the t moduli, `8D` and `4pK`. Choose any reduced lift `t₀ mod M` of the prescribed classes. Put

    g=(8D,t₀−1),       a₀=K/p^{8n₀+4},      C=ℚ(ζ_M),
    α=a₀^{1/g}>0,      J=C(α).

Here g is even. For any primitive-root prime t in this class not dividing `pKM`, it suffices to have `a₀` a g-th power modulo t: in the cyclic group this says exactly `a₀∈⟨p^{8D}⟩`. The cyclotomic automorphism given by `t₀` fixes `√a₀`. Indeed at primes t in that class, by reciprocity and `t≡1 mod 8`,

    (e/t)=(t/e)=(−P/e)=−1,      (u/t)=(t/q)=(P/q)=−1.

We use `P=p^{4n₀+1}`, the two odd-part classes even for composite e, and the square root lies in C by the quadratic conductor criterion.

Over C the polynomial `X^{g/2}−√a₀` is irreducible, even over `B=ℚ^{ab}`. Indeed `v_q(a₀)=1`. For any odd prime `r|g/2`, an r-th root of `√a₀` in B would put the positive r-th root of `a₀` in B. For `2|g/2` a square root of `√a₀` would put the fourth root there. Neither is possible: the corresponding rational binomials are irreducible by the valuation at q and the real-root fields are not normal. This suffices by Kummer theory (with all needed roots of unity present, a proper subgroup of the cyclic root multipliers fixes a proper lower power of a root). Thus `J∩B=C` and the cyclotomic automorphism lifts to a `σ∈Gal(J/ℚ)` fixing α. The field J is Galois as `g|M`. Every conjugate of σ fixes a root, giving the g-th power test at unramified primes away from `pKM`.

Here are details on retaining p primitive; compare the Lenstra input to [UNIT_ORBIT_ES](../../UNIT_ORBIT_ES.md) §5. For odd primes r set `L_r=ℚ(ζ_r,p^{1/r})`. The degree of `BJ(p^{1/r})` over BJ is r. Otherwise, since `p^{1/r}∉B` and `BJ/B` is cyclic of degree `g/2`, necessarily `r|g/2` and `B(p^{1/r})=B(a₀^{1/r})`. This contradicts Kummer independence: no `p^i a₀^j` with i,j not both multiples of r is an r-th power in B, by the valuation at q (or p for `r|j`) and the same nonnormality argument. These prime degrees are relatively prime, giving simultaneous independence over BJ, and hence over J with any finite additional roots of unity.

For a finite set of odd primes r, condition on restriction to J being σ in the finite Galois compositum with the `L_r`. Over the cyclotomic part the r-fold choices are independent by the preceding paragraph. For `r∤M`, action on `ζ_r` is independently uniform by `J∩B=C`; for `r|M` it is prescribed. Thus the proportion avoiding identity on every `L_r` is at least

    ∏_{r|M, r odd}(1−1/r) · ∏_{r∤M, r odd}(1−1/(r(r−1))) > 0,

independently of the size of the finite test. The 2-test already holds by `(p/t)=−1`. Passing to the conjugacy-stable set allowing all conjugates of σ, Chebotarev gives a positive lower bound on prime density independent of the test cutoff (including the fixed cost of the restriction to J).

The only infinite-test input needed is the standard Hooley tail: as `y→∞` the upper relative density of primes splitting completely in some `L_r` with `r>y` tends to zero. For clarity, under Dedekind ERH the prime ideal theorem with GRH error gives for each such r a count up to x of

    ≪ x/(r(r−1) log x) + √x log²(2prx).

Indeed each split prime contributes `[L_r:ℚ]=r(r−1)` degree-one ideals; the log discriminant divided by the degree is `O(log(pr))` by the cyclotomic and binomial discriminants in the tower. Sum up to `√x/log⁴x`. Up to `√x log x` next, Brun–Titchmarsh for `t≡1 mod r` costs `O(x log log x/log² x)` by partial summation over the primes in that band. Above it, t divides `p^j−1` for some `j≤√x/log x`; the product has log `O_p(x/log² x)`. This proves the tail. Splitting is exactly the bad test at odd `r|t−1`, so the claim follows.

**Control.** At `h=8,p=241,q=7`, the dyadic initial choice `n=1,t=17` gives the required initial bits for `e=23015` by (6)–(7) in the dyadic integers. Thus `k₀=191,C₀=822`. The positive factor-pair sums for 822 are 823,413,277,143; none is divisible by 191. Even forgetting F, the projected multiplier and product cannot pay. The ambient failure is independently checked in §6. This is a fixed-prime test, not a conclusion for any of the restricted lines or composites. F1 uses p prime and negative q. No unproved implication from ordinary congruence control to a moving divisor is used.

**Actual prime step, small control (EVIDENCE).** With `p=17,h=4,q=3,e=263,u=6`, take `t=8877593, n=3461552387`. Here t is prime, p primitive, (12) holds, and `a,b,a′,b′,F` are `1,1,7,4,5` modulo 16. Thus `L=4` works at 2; no odd prime through 1199 divides ab, and the only ones there dividing `a′b′` are 3,5,13,43, all with `8∤ℓ−1`. This gives the local marks through 1199 at a common M, not all the marks. Replay both controls by the §6 command; the terminal calculation uses modular powering of the two matrices (no long integers).

## 17. Non-vacuous negative and positive marks

Forcing primes **into** ab is different from avoiding them. Here is a variant of E with the same prime inputs. Fix `L=2^m≥h` with `2^{v₂(ord_q p)}≤L`. Take any two finite sets of odd primes distinct from p,q:

    R₋:    v₂(ord_ℓ p)=m+1;             R₊:    v₂(ord_ℓ p)≤m.

Assign **each** prime of `R₋` to either a or b, each prime of `R₊` to either `a′` or `b′`, and each assigned prime any positive integer valuation. All these valuations can be realized exactly. The primes occur on just their assigned columns, and the marks (1) hold at all their powers in `hAB` for a common M of exact dyadic part L, in addition to the marks at `2eu`. The conclusions (11) and the two integral projection conditions persist, but allow e to depend on these sets, valuations and L; we no longer assert `k₀≤4h q`. The negative side need not be empty: the odd part of `p^L+1` is greater than 1, and its prime divisors have the required order. This does not select all prime factors of any of the four labels.

**Proof.** In §14.2 first solve the dyadic conditions. Retain the resulting e only modulo a sufficiently large power of two and modulo `p q`. At each additional prime ℓ with desired valuation r, choose `n₀` in the dyadic class, imposing independently

    v_ℓ(2n₀+1)=r   for a or a′,       v_ℓ(n₀)=r   for b or b′.

These are CRT choices modulo `ℓ^{r+1}`. Only **after** this step put `P=p^{4n₀+1}` at the needed precisions. Impose modulo `ℓ^{r+1}`

    eu≡p²P²,       t≡P for a or b′,       t≡−P for b or a′.

The first congruences fix e at the distinct new prime powers by CRT; take a positive representative. Then choose the t classes at primes of eu by §15. Keep n congruent to `n₀` modulo a D as there, also including each `ℓ^{r+1}` and the periods of p at those powers. There is no need to change `n₀`.

Here `w₀=1` at the selected precision, so `J^n=I+n(J−I)` for both matrices of §15. The four values from (6)–(7), in order `p^{2n+1} a, p^{2n} b, p^{2n+1} a′, p^{2n} b′`, are

    t=P:     −2n−1,  P/e,         −1,      2e n/(P p²);
    t=−P:     1,     2u n/(P p²),  2n+1,   P/u.

In particular the selected column has the required valuation and the others have valuation zero. The prime step of §16 still applies: `q∥K`, e is still 3 mod 4 with the required character, and the extra t classes are at primes not dividing `pK`.

At odd primes of e the positive component `u a′b′` is automatically a unit by (11), and §15 avoids the negative component. At q, §15 avoids the negative component and the order assumption suffices. For each marked odd prime, passage to higher prime powers changes the order by an odd factor only. Take M of exact dyadic part L divisible by all the odd parts of the orders at the required powers. It gives the negative sign at every marked power on the negative list, since the unique element of order 2 there is −1. It gives the positive sign on the other list and at q, and the dyadic check is unchanged. This proves the assertion.

**Local checks before prime selection.** For `p=17, h=4, q=3, L=4`, the §6 script independently iterates the matrices by modular powering for each of the four column choices, using `41∈R₋,5∈R₊` and testing valuations 1 and 3. It also retains a simpler version for just b and b′: take `3|n₀` and `4eu≡p²P² mod ℓ` instead; then `J²+J+I=0`, so `J^{n₀}=I` and `t=−P,+P` force respectively `b=0,b′=0` modulo ℓ. The latter test uses `n₀=3,e=168359,t₀=23610323897`. These are local calculations only, not prime assertions about the representatives.

## 18. Two open leads

**Other terminals (Assessment).** It is also open whether any useful ordinary transfer at h=4 is possible from equal multipliers at a shallow even M alone, without the large dyadic congruences on a,b; CONTACT §11 gives a counterexample to a numerator-uniform version. The attempt with fixed projected multiplier 7 and a variable auxiliary prime left a discrete logarithm and no reason for the product condition; §14 instead chooses t last. A general flip at `k_i=t>0, B_i=−b<0` with `k=l` needs

    K b(F t+b)=p²(p^{4i−2}−t²).

Even when e and u are right, controlling F would require the two sides at quite different scales than in §§14–17. For example, splitting the two factors gives the trial `P=e w b+u v a, t=u v a−e w b, F t=p² w v−a b` with `P=p^{2i−1}` (local letters). At fixed e,u,F, keeping a,w fixed only fixes `v/b=(a−F e w)/(p² w−F u a)` and hence `P/t`, impossible at unbounded i with t a p-unit. The numerator and denominator cannot vanish together since `p∤euF`. Nor can concentrating multiplicity on finitely many selected primes carry a positive fraction of the label height on a bounded-H orbit, by §19; no separate radical conjecture is needed for that case. In the equal split (2) with general e,u and `H=4eu F²>4p²`, use CONTACT §11.2 with constants `d>0, c=−s<0` after a swap. Then

    p=e d a²−u s a′²=u d b′²−e s b²,      F=d a b′−s a′ b.

Indeed `d a=F u a′−p b, s b=p a−F u b′`, also `d b′=p a′−F e b, s a′=F e a−p b′` by substitution using `ds=eu F²−p²`. Use `u a′b′−e ab=1`. Forcing these representations with `a=b=1` would hit the ordinary problem itself. No such input is known here.

**A direct minimum (separate from (1); elementary implications, open lead).** A minimum `D≥2` here would be a hypothetical failure of the five-slice criterion, not a phenomenon known to occur. At `p≡1 (8)` and for each `1<q<p` with `(q/p)=−1`, take `r=−p mod q, s=−1/p mod q` in `1,…,q−1`, `D=(rs−1)/q, v=(p+r)/q`. A minimum D of zero or one pays by [DEDEKIND_ES](../../DEDEKIND_ES.md) §4: q divides `p+1` or `p/q=[[v,s,r]]`. At a minimum `D≥2`, `(D,v)=1`. Indeed D is below the least nonresidue by testing that nonresidue as q. If `g=(D,v)>1` then `qg` is negative and r,s are unchanged modulo `qg` as least residues (use `qv=p+r`, `rs=Dq+1`), giving the smaller `D/g` if `qg<p`. For `qg>p` one has `g=v` since `qv<2p`, and r is negative. Then `r(s−D/g)=1+(D/g)p` shows that the second residue at r is `D/g`, hence its determinant is strictly smaller still.

At `D=2` this makes v odd, q even, r,s odd and congruent modulo 4. If `r≡3 mod 4` then `4|q`; exact valuation two would force `r≡3 mod 8` and `(q/p)=(−r/(q/4))=(−2/r)=1` by reciprocity and `8(q/4)≡−1 mod r`. Thus `8|q`. Put `X=(p+r)/4`, `R=q/2`. Then `R|X²` and `r|4R+1`, so `d=X²/R` divides `(pX)²` and is `−pX mod r`; the remaining denominators are `(d+pX)/r` and `((pX)²/d+pX)/r`. The other case has `r≡s≡1 mod 4, q=2Z` with Z odd and `Z≡3 mod 4` since `(q/p)=(−r/Z)=(−1/Z)` by `4Z≡−1 mod r`. The parameters occur, e.g. `p=193, q=22, r=5, s=9` (not a claim of minimality). No general exit on that branch or proof that the minimum must be small.

**Unpromoted lead for §19.** If `D=Φ_m(p^a)` is large with `m/φ(m)` bounded, try using the sparse multiple `p^{am}−1` in §19.1 in place of D, keeping D for (14) and the common divisor in §19.2. The point would be to keep the log of the multiple `O(X)` even without sparsity of D itself.

## 19. Can we pay for just one piece of a new match?

A natural attempt after §17 is to supply **part** of an actual label by a simple product, for instance some cyclotomic blocks in powers of p. Allow the other parts to be chosen freely, not even by the same method. The constraints on the part one tries to supply are stronger than D's test on two entire labels.

**Theorem F of this note (PROVED rel. the number-field Subspace Theorem and classical quadratic unit theorem).** Take any sequence of admissible tuples with bounded H and `X=log max(A,B)→∞`. Fix a finite prime set S and a positive integer r. If positive divisors `D|ABkl` have the form

    D=x₁+⋯+x_r,    x_j∈ℚ*,       Σ_{ℓ∉S} |v_ℓ(x_j)| log ℓ = o(X),          (13)

then `log D=o(X)`. No bound on exponents at S. The number of terms may also just be bounded. In particular even one **large** prescribed divisor, meaning `log D≥δ X` for fixed `δ>0`, cannot be given by a bounded sum of signed powers of p with rational coefficients of height `o(X)`.

Apply this to the actual exact-pair criterion of CONTACT §11 (`μ=p`, `L→∞`, common labels, `k/l→1`, both conditions (18) there). By CONTACT §§11.1–11.2 and the *freezing* paragraph of §12, `k=l` eventually and H in our normalization stays bounded, even for escaping shapes. On restricting to pairs not paying `hAB|1+pk` on their own labels, X must tend to infinity by the order argument in §10. Hence if a source under these hypotheses requires any one large (13) divisor in every output, eventually its labels already pay at order 1. This includes a bounded product of `Φ_m(p^a)` with bounded m at arbitrary positive exponents a if that product divides `ABkl` and carries a positive fraction of X. Arbitrary unbounded indices m are not covered in general: the number of terms need not stay bounded. Sparse exceptions such as powers of two for m still work. It does **not** apply merely because a label divides `p^M±1`: containment in the other direction matters. No conclusion that the whole new-label branch is empty.

### 19.1 Reduction to independent monomials

Suppose `log D≥δ X` on a subsequence. Fix `(K,F,G)` and `A>B` on a further subsequence. In the fixed real quadratic field `J=ℚ(ρ)` of §10, `B−ρ A` has fixed nonzero norm and bounded denominator. There are only finitely many principal ideals after clearing that denominator (fixed ideal norm). By the quadratic unit theorem, on a subsequence

    B−ρ A=γ z,           z=ε^n,

with fixed γ, a fixed norm-one unit `ε>1`, and integer n. At our embedding `A>ρ B`, so `|B−ρ A|` is comparable to A, `n→∞`, `ht(z)≍X`, and the conjugate of z is `z^{-1}`. Consequently `ABkl` is a fixed Laurent polynomial in z using the two conjugate linear equations, (8) and the formulas for k,l. Clear its negative powers to obtain a polynomial Q with `Q(z)=z^b ABkl` for a fixed integer b.

Choose a minimal subfamily of the summands in (13) still summing to D, and fix its length on a subsequence. Thus adjoining `−D` gives a nondegenerate zero sum. All the remaining terms have height `O(X)`: otherwise take the maximum of those heights as scale along a subsequence where it dominates X by a factor tending to infinity. In the nondegenerate zero sum obtained by adjoining `−D`, even D is small at that scale (`log D=O(X)`), and §11 would make all the terms small, impossible.

Apply the small-exponent quotient construction of §11 at scale X to the rational summands. We get rational monomials `g₁,…,g_s` of height `O(X)`, almost units, and D represented by a Laurent polynomial in them with small coefficients and fixed support. After multiplying through by a monomial write this as

    P(g)=g^β D.

Here P is a polynomial with varying coefficients of height `o(X)`. After taking a subsequence we can use fixed support, and its Laurent precursor could not have been constant, since `log D≥δ X`. We may ensure P itself is nonconstant by the choice of clearing monomial. In particular `s≥1`. Adjoining z to the basis creates no new small-exponent relation. Indeed the quotient of `g^α z^j` by its conjugate is `z^{2j}`, of height comparable to X for each fixed nonzero j. Consequently the Laurent consequence of §11 applies to `w=(g,z)` with the **given** variables: a polynomial relation with small coefficients at w must be a formal identity eventually. This is where rational rather than quadratic summands enter.

### 19.2 The common divisor estimate

We include the details of the torus gcd argument to allow the coefficients of P to move. No novelty is claimed for the toric gcd statement or its Subspace Theorem method. Use S also for the places over the selected primes, enlarged by the archimedean places and any fixed primes needed by Q. The finite S-part of `ABkl` has log weight `o(X)`. At any fixed finite place, if `|Q(z)|_v≤exp(−c X)` infinitely often, use the vector of the distinct powers of z occurring in Q. Take coordinate forms everywhere in S except at v, where a coordinate with nonzero coefficient in Q is replaced by Q. The unnormalized product is exponentially small since z is a unit; the product of the sup norms over S is exactly the multiplicative height, with log `O(X)`. The projective Subspace Theorem would give a fixed linear dependence along a subsequence, impossible at distinct z. A one-term Q needs just the unit observation. Hence

    −Σ_{v∉S} log |D|_v ≥ δ X−o(X).                                 (14)

Write `d=s+1≥2`. In d formal variables take monomials of total degree at most N, numbering `m_N=binom(N+d,d)`. We work for **fixed** large N. Except for `O(N^{d−2})` of the monomials, each is divisible by the leading monomial of P or of Q (use graded lexicographic order). Indeed the leading monomials use disjoint variables: missing both bounds one exponent in each of two disjoint supports. For each covered monomial choose one polynomial multiple of P or Q by a monomial with that leading monomial.

To keep the linear forms fixed, treat coefficients of P as sequences. By countable diagonal selection every fixed J-linear combination of coefficient monomials either vanishes eventually or is eventually nonzero. Work modulo eventual equality, so the resulting coefficient algebra is a domain. Let `Λ_j` be the J-span of products of at most j coefficients, including 1. Its dimension `d_j` grows at most polynomially in j by counting monomials. Choose fixed j so `d_{j+1}≤(1+N^{-2})d_j`, and take monomial bases of these spaces. Their nonzero entries are small in height.

Take as coordinates all the chosen polynomial multiples, each multiplied by each basis element of `Λ_j`. They are J-linearly independent formally: the distinct leading monomials separate the blocks and multiplication by their nonzero leading coefficients is injective. The resulting

    R = (m_N−O(N^{d−2})) d_j

coordinates are fixed J-linear forms on the `m_N d_{j+1}` entries given by multiplying the formal monomials by the basis of `Λ_{j+1}`. The omitted dimension is `O(R/N²)` with constant independent of j,N. Let V be the coordinate vector evaluated at w. No fixed nontrivial J-linear relation among its entries holds infinitely often, by the Laurent consequence above and the subsequence choice for coefficients. In particular V is eventually nonzero.

Outside S every chosen multiple at w contains D, up to factors with total denominator weight `o(X)`: use `P(g)=g^β D`, `Q(z)=z^b ABkl`, the almost-unit condition, and the small basis elements. For the finite list the combined loss is still `o(X)`. Therefore by (14)

    Σ_{v∈S} log ‖V‖_v ≥ ht([V]) + δ X−o(X).

At each place of S order the ambient entries by decreasing local absolute value. Fix the orders on a subsequence. Row reduction on the coordinate forms now gives R independent fixed linear forms on V whose absolute values are bounded by constants times the corresponding pivot entry sizes. The product over S of **all** ambient entries has log `o(X)`, since each is an almost unit. Omitting the nonpivots costs at most `O(R X/N)+o(X)` in log: at each place only `O(R/N²)` entries are missing, each with absolute log bounded by `O(N X)+o(X)` by the degree bound and the small coefficients. The implied constant on `R X/N` is independent of N,j: only S, the fixed supports and the `O(X)` bounds for g,z enter. N is chosen before j.

Choose N sufficiently large in terms of δ. After dividing each form value by the local sup norm, their product is at most

    exp(−R ht([V]) − R δ X/2)

for large indices. Since `ht([V])=O_{N,j}(X)`, this contradicts the projective Subspace Theorem and the independence just established. This proves F.

**Gap and screens.** The preselected-prime constructions have escaping H and do not supply a large divisor on this branch. A bounded collection of fixed rational prime powers cannot carry a positive share of the height there, but arbitrary unprescribed divisors remain outside the conclusion. As in D the prime base and the hypotheses of CONTACT matter; there is no implication of a hit at either numerator-eight failure or on a restricted line.

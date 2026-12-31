# PINION — a half-integer isolated at both slots

## §0

Result: For some absolute `δ>0`, at infinitely many soluble primes `p≡1 (840)` surviving §5’s deletion, the two integral slots of one half-integral `4/p` triple give individually funded minus overlaps of price two. On the six faces of their two labels there are **no other words** up to inversion of price `≤p^{2δ}`, even testing `R|e(a+b)` for any `1≤e≤p^{2δ}`. No other unordered positive rational `4/p` triple with every entry of reduced denominator `≤p^δ` retains even one slot or pair ratio up to a factor of rational height `≤p^δ` (§3). The natural minus overlap costs exactly one extra 2 on a paid X or Y triple not scalable to `16/p`; some mixed gcds admit a free replacement, but the sole `8/3361` triple fails to give an exact minus overlap on doubling.

Label: PROVED elementary §§1–2 (the doubled `8/p` plus-repeat assertion relative to [ALLOY §2](../z135/ALLOY.md)’s presentation table); 3361 CERTIFIED by the inline integer algorithm and two same-code Opus replays. §§3–7 PROVED additionally relative to PNT, Linnik, Siegel's real-zero bound, the divisor bound and Gallagher (G0),(G1) as stated in the internal [H4 §5 Lemma 7b](../../H4_NOT_POLYLOG.md), using the internal [CROSSPAY §3](../z128/CROSSPAY.md) single-class argument (application below, inputs not reproved). Ineffective. No priority claim.

Scope: Prescribed-prime tests, not prescribed-prime supply. The isolation theorem concerns the displayed donor at selected primes. The slot/ratio exclusion does not bound the new labels, but does not exclude other donors or states retaining neither a slot nor a ratio up to the stated height. No ES proof or disproof.

Review: Two independent hostile cross-lab Opus reviews of `4db91b85e`, both ACCEPT-WITH-FIXES: [A](../../data/z136/xreview/REVIEW_PINION_OPUS.md) `cc971d049`, [B](../../data/z136/xreview/REVIEW_PINION_OPUSB.md) `ad637c629`. Both checked §§1–7 arithmetic by hand, including §5 deletion and §§6–7 rigidity, ran the 3361 script and checked 73369, and tested §3 identities on separate toy instances (A: L=103, B: L=7; not isolation). A also independently recomputed the three doubled slots; B checked (8)’s exponents. Neither audited (8)’s analytic input/application beyond plausibility or bookkeeping, ALLOY’s presentation table or the historical comparisons; no numerical asymptotic test. A did not check F1’s moving-row signs or priority. Fixes below not separately reviewed.

Triage: BARRIER-SCOPED / METHOD-CX.

STATUS delta: none.

**Actual exit.** Fix a prime `p≡1 (8)`. At a positive `R≡3 (4)` use one row of [VEER §6](../z134/VEER.md), `R<p` on X and S:

|face|budget Z|denominator x|
|---|---|---|
|X|`p(p+R)/4`|`Z/p`|
|Y|`(pR+1)/4`|`pZ`|
|S|`p(R+1)/4`|`Z`|

Here `4/p−1/x=R/Z`, `(R,Z)=1`. For a positive reduced rational `w=a/b` put `B(w)=ab`, and **price** `π_Z(w)=B(w)/gcd(B(w),Z)`. A **word** is such a positive reduced rational with `w≡−1 mod R` (equivalently `R|a+b`); in the e-variant use modulus `R/gcd(R,e)` instead. A payment is a word of price one. The two remaining denominators are then

    Z(1+w)/R,    Z(1+1/w)/R.                                     (1)

In fact if the first is integral, `w=(R·first−Z)/Z` is a word, and the reduced denominator of the second as a rational is precisely the price: `b|Z`, `R|a+b`, `(a,a+b)=1`. So a new state at the same slot with the other two denominators integral except for one of denominator `≤H` needs a word of price `≤H`. No restrictions on how to obtain or refactor it. We test overlap as a way to find such words, not just roots of a modular equation.

|Screen|Check|
|---|---|
|F1 odd squares|Replacing p by an odd square coprime to R, the prime factors of `(p+R)/4` and `(pR+1)/4` have positive Jacobi sign at R by reciprocity; the extra p in the X and S budgets is used only as a whole square, not factored. The same holds for `(R+1)/4` on S. In the strict half-integral examples even the extra 2 has positive sign (`R≡7 mod 8`). No statement about scaled triples.|
|F2 numerator eight|The numerator cost is explicit in §1. A solution of `8/p` is not assumed, in particular not at 131 or 241.|
|F3 composites|Primality gives the single p letter. No assertion for 4545.|
|F4 restricted|The 3361 test concerns only the doubled triple; no universal ★, López or fixed-field claim at 409,2521,3361.|

## 1. Exact overlap price at this prime

Take a positive rational word `w≡−1 (R)`, not necessarily paid; this global sign is a hypothesis, not a consequence of equal squares. A minus overlap has positive rational `r,s,M`, all units at R, with

    w=r/s,      r²≡s²≡−M (R),       B(M)B(r), B(M)B(s) | Z.         (2)

Call it exact if also `B(w)|Z`. Compare [HELIX §1](../z135/HELIX.md) (integral overlapping roots), [ALLOY §5](../z135/ALLOY.md) (disjoint output), [BRACE §1](../z135/BRACE.md) (two labels). No nonunit-root requirement is imposed in (2); the positive constructions below specify the roots or their valuations.

**Neutral test.** Search for a positive `y≡1 (R)`. For each prime q let `u=ν_q(w), n=ν_q(y), z=ν_q(Z)`. Then (2) holds iff some such y satisfies, at every q,

    |u|+|n| ≤ 2z,    and if n=0 and u odd,   |u|+3 ≤ 2z.           (3)

In particular `z=0` forces `u=n=0`. For a paid w this says just `B(w)B(y)|Z²` and y has a nonzero digit at every singleton `|u|=z=1`. For price two the stronger clause of (3) matters: e.g. `z=2, |u|=3` requires `|n|=1`, not zero.

Indeed use `y=rs/M`. Given w,y choose `j=ν_q(M)`; the root digits must be `(n+j±u)/2`. Minimize the maximum of the two individual costs in valuation:

    min_{j≡u−n (2)} { |j|+(|u|+|n+j|)/2 }
       = ceil((|u|+|n|)/2),    except (|u|+3)/2 if n=0, u odd.

Use `j=0` when possible, else a unit step towards `−n` (either at zero); the triangle inequality gives optimality. These choices patch over the primes, giving `r²/M=wy, s²/M=y/w` and hence the required residues. This proves (3), including all cancellations and common factors.

**Numerator cost.** More generally use `m=2^d`, `d≥2`, in place of four in the rows and (1)'s residual problem, using only integral budgets and the same ranges. On X,Y put `χ=p,1` respectively, so

    H=m Z/χ² ≡ 1 (R).

For a payment take `C=Z/B(w)`. Using `y=H` the **least** budget enlargement for the individual costs in (2) is

    2^max(0,ceil((d−ν₂(C))/2)).                                     (4)

At every odd q, `|ν_q(H)|=z`, including p on X, so there is no loss there. At two the neutral digit is `z+d` and `z−|u|=ν₂(C)`. Also `ν₂(C)` is exactly the common dyadic valuation of the triple (the valuation of its gcd): `x` has valuation `ν₂(Cab)`, while (1) gives `Ca(a+b)/R,Cb(a+b)/R`, and R is odd. Thus the natural zero-loss requirement on `m/p` corresponds to this triple scaling to `m²/p`; at four **one** extra 2 in the root budget covers every other payment, including common valuation one, not zero extra even there. This does not enlarge the word budget.

At four no exact minus overlap exists on S. The primes of `T=(R+1)/4` have Jacobi sign + at R by reciprocity (also 2 if present). Thus M needs p, either root must omit it, and `B(w)|T`; then `a+b≤T+1<R`. This argument also excludes (2) on S when the word overruns only at 2 by one copy, since `2T+1<R` for `R>3`. At `R=3` we have `T=1` and `Z=p`, so neither funded root uses 2 and neither can their ratio.

**Change of direction.** For a plus overlap put `w=rs/M`, `y=r/s≡1`. Now (3) holds with u and n interchanged (in the displayed minimization the root sum and difference exchange roles). In particular, at a paid w a nontrivial **repeat** `r=s=q` at a chosen prime, allowing inversion of w, costs `1+|2−|u||` there and is possible iff `z+|u|≥3`. This is individual funding, not [ALLOY §2](../z135/ALLOY.md)'s disjoint threshold four. Relative to ALLOY §2’s presentation table, every `8/p` triple doubled to `4/p` gets such a plus repeat at 2 in some presentation. Indeed in ALLOY (3) write A for the gcd and U,V,t for the pairwise coprime legs with `U+V=Lt`, L odd. Exactly one of U,V,t is even, and ALLOY §2's presentation table attains `z+|u|=ν₂(A)+2ν₂(UVt)≥3` (possibly using S). A repeat found in reverse must still pay: a single `r=2` with `B(2)B(M)|Z`, `M≡−4`, gives `4/M` of price at most two, and price two occurs precisely when `ν₂(M)=1−z` at two. The two labels constructed in §3 are isolated even from any different word of this last shape.

## 2. Changing the neutral word

For numerator four consider the whole family `y=H^h w^(2k)`, `h,k∈ℤ`, on X,Y. At a paid word the exact alternatives within this family are:

1. `4|C`;
2. w has no singleton;
3. orient `w=a/b` with a even. Then `χ∤a` if `χ=p`, and `(b/gcd(b,χ))²|C`.

These are **alternatives**, not simultaneous requirements. For 1 use H, for 2 use 1, for 3 use `H/w²`. Indeed (3) at odd primes of a in case 3 has `n=z−2|u|`, at odd primes of b other than p it has `n=z+2|u|`, and at p on X it has `n=1` if `p|b`, `−1` otherwise. At 2, `n=z+2−2|u|`, with `z≥|u|≥1`; the singleton digit is nonzero. This gives a mixed-gcd route with no factor four in C. For example `A=90,U=3,V=68,L=71,t=1` in `4AUV=p+L, U+V=Lt` gives `p=73369` (trial division through 270), X payment `w=68/3`, `C=pA` with a singleton at 17, and `r=18,s=27/34,M=p/10`.

Conversely suppose 1 and 2 fail. A singleton forces `h≠0`; invert y to take `h>0`. At two `h(z+2)` already exceeds the allowance in (3), so w must use 2 and `k<0` in the indicated orientation. This excludes p in a on X by (3) at p. At every odd prime of b other than p we need `hz+2|k||u|≤2z−|u|`, forcing `2|u|≤z−|u|`. This gives 3.

**One low overrun.** If `π_Z(w)=2` and (2) is supplied with `y=H^h w^(2k)≠1` as a rational, the same slot pays. Orient a even; then `u=z+1` at two. Here `h=0` is impossible by (3) at two unless `k=0`. Take `h>0` and `k<0` as before. But `h=1` gives `|n|≥z` at two, exceeding `z−1`. Thus `h≥2`, which precludes every prime of b except possibly p on X and precludes p in a on X. Now **`w/H` pays**: it has digit `−1` at two (`z≥1`), subtracts z from a digit in `[0,z]` at all odd primes except p on X, and adds one to `−1` or zero there. Also, regardless of y, if the order of 2 modulo R is at most `2z+1`, dividing w by 2 to that order pays. These reductions do not control arbitrary neutral words.

**Changing the receiving denominator need not suffice.** At `p=3361` the only sorted `8/p` triple is `(442,8489,970071986)` (compare [NUMERATOR §7](../z108/NUMERATOR.md)). Doubling gives X at `R=175, Z=2971124, B(w)=114274` and Y at `R=687, Z=577252, B(w)=34·653`. Even admit the other p-free denominator 16978 as an X row outside the usual range (`R=64551`). None of these **three** slots has any (3), nor any plus overlap with **distinct** roots; each slot even has only the displayed payment up to inversion. This is not a failure for all triples at this p. Here is a small replay with trial division; it scans the smallest denominator `p/8<x≤3p/8`, then uses the residual split `(Ry−Z)(Rz−Z)=Z²`.

```python
from math import isqrt, prod
from itertools import product
p = 3361
assert all(p % q for q in range(2, isqrt(p)+1))
def factors(n):
    q = 2
    while q*q <= n:
        v = 0
        while n % q == 0:
            n //= q; v += 1
        if v: yield q,v
        q += 1
    if n > 1: yield n,1
S = []
for x in range(p//8+1, 3*p//8+1):
    R,Z = 8*x-p,p*x
    D = [1]
    for q,z in factors(Z):
        D = [a*q**i for a in D for i in range(2*z+1) if a*q**i <= Z]
    for b in D:
        if (Z+b)%R == 0 and Z+b >= x*R:
            assert (Z+Z*Z//b)%R == 0
            S.append((x,(Z+b)//R,(Z+Z*Z//b)//R))
assert S == [(442,8489,970071986)]
for R,Z,W in [(175,2971124,114274), (687,577252,34*653), (64551,57063058,2194733)]:
    D = dict(factors(W)); Y = []; P = []; F = []
    for q,z in factors(Z):
        a = D.get(q,0); b = 2*z-a
        Y.append([pow(q,i,R) for i in range(-b,b+1) if i or z!=1 or a!=1])
        P.append([pow(q,i,R) for i in range(-b,b+1) if a or i%2==0 or abs(i)+3<=2*z])
        F.append([pow(q,i,R) for i in range(-z,z+1)])
    assert Z % W == 0 and not any(prod(t)%R == 1 for t in product(*Y))
    assert sum(prod(t)%R == 1 for t in product(*P)) == 1
    assert sum(prod(t)%R == R-1 for t in product(*F)) == 2
```

## 3. Both integral slots, one missing 2 and a power gap

**Theorem.** For some absolute `δ>0`, at infinitely many soluble primes `p≡1 (840)` of least quadratic nonresidue `≍log p`, there are two distinct labels `L,n`, both between `p^δ` and `p^{1/10}`, with the following properties:

* A positive triple for `4/p` has two integral slots, X at n and Y at L, and one strict half-integer slot. At **each** integral slot the ratio of the other denominators satisfies (2) with two roots different from 1. Its price is two.
* At **all six** faces X,Y,S at L and n together the **entire** list of words of price `≤p^{2δ}`, up to inversion, consists of these two words at their indicated faces. In particular none pays. This holds even testing `R | e·(sum of reduced legs)` in place of `w≡−1`, for any integer `1≤e≤p^{2δ}`.
* Put `H=p^δ`. Take **any** positive rational triple of denominators solving `4/p`, each of reduced denominator `≤H`. If one entry is a rational multiple of one of the three displayed entries by a factor of height `≤H`, the unordered triples are identical. The same holds for **any ratio of two different slots** compared to any such ratio of the displayed triple. Height means maximum of reduced numerator and denominator. No bound on the new labels, and the half-integer slot is included.

This is simultaneous isolation of a single state, not just failure of the natural reserve, of a disjoint list, of a bounded set of factors, or of integral roots. Compare the one-odd `2/p` donors of [COVER §§9–11](../z92/COVER.md) and [POTENTIAL §§1,3](../z107/POTENTIAL.md). Here even neutral words other than 1 are available at both slots. There is no assertion about donors other than the one constructed.

**Shape.** Let D be a large power of two, `U=D²`, `K=UD`. Use four distinct large odd primes `a,b,c,d`, `A=abcd`, odd t and

    nL=2AU²+1,    p=2AUt−n,    V=Lt−U,    pL+1=2AUV.                 (5)

Arrange `t≡1/D mod n` and `a² b/c²≡−1/U mod L`. The one-odd `2/p` donor is

    AUt,    pAUV,    AVt.

Indeed `U+V=Lt`. Divide all entries by two. At X and Y respectively the receiving Z, word w and two roots with their reserve are

|row|Z|w|r|s|M|
|---|---|---|---|---|---|
|X at n|`pAUt/2`|`pU/t`|`pD`|`t/D`|`2A`|
|Y at L|`AUV/2`|`U/V`|`Da/c`|`aV/(Dc)`|`1/b`|

At n, `p≡−1/K`, so `(pD)²≡1/U²≡−2A`, and `pU+t=nV`. At L use the displayed condition on b. Thus the residues hold. Both individual costs divide Z in each row (`4D|U`), whereas the word costs exceed the respective dyadic budgets by one copy, and only there. Furthermore `ν₂(Z)=ν₂(U)−1` in each, so `4/w` itself is an individually funded reserve for a single root 2. Formula (1) gives exactly the other two slots, in integral-first order with the displayed orientation.

## 4. Setting the labels and the primes

All exponent constants below are deliberately loose. Let `ℓ≡3 (4)` run through large primes. By CRT and Linnik take a prime L with `log L≍ℓ`,

    L≡7 mod 32,      L≡1 mod 3,      L≡2 mod q (5≤q≤ℓ prime).

For the size lower bound prescribe a lift above `exp(ℓ)` to a 2-power of size `≍exp(ℓ)`; PNT bounds the product of the other moduli. Take D the largest 2-power `≤L^.0005`, `H₀=L^.0001`. Put `E=ν₂(U)`. All ratios modulo labels below are units where used.

First prescribe `a,c` freely in the nonzero classes at L; then set

    b≡−c²/(U a²),     d≡a/(2U c³)       (L).

This gives `A≡−1/(2U²)`. We can and do choose a,c so that for **any** `i,j,k,l∈{−1,0,1}` not all equal, `|e|≤E−1`, `h∈{−1,0,1}` and positive rational F of `B(F)≤L^.05`,

    2^e a^i b^j c^k d^l (−U)^h F  ≢ −1 (L).                         (6)

Indeed the two free exponents are `i−2j+l, 2j+k−3l`. Both vanish only when `i=j=k=l`: the bounds first force this for `j=±1`, and for `j=0` use `|3l|≤1`. Otherwise each forbidden choice costs `O(L)` pairs by the polynomial root bound in one variable. Even `L^.1` choices of F and `O(log L)` other choices leave room.

Lift the prescribed product at L to `A≡(L−1)/(2U²) mod L²` so `n≡1 mod L`. Also prescribe

    A≡−1/U² mod 3,       A≡3/(2U²) mod q (5≤q≤ℓ prime).

Thus `n≡−1 mod 3`, `n≡2 mod q` at the latter primes, and `n≡23 mod 32`. Require also

    gcd(n,(L−K)(KL−1))=1.                                            (7)

At every additional odd prime dividing the product simply forbid `A≡−1/(2U²)` besides zero. At already prescribed primes n is a unit. The product modulus is polynomial in L, and all constraints on A can be assigned to its four factors by CRT, lifting the L digits as required. Use Linnik for each prime, with different odd classes above `L³` modulo the same 2-power of size `≍L³` to force distinctness and the lower bounds. Thus `a,b,c,d>L³`, `A=L^O(1)`, and `n>L`.

Take t in one progression of step

    Q=2·9·L·n ∏_{5≤q≤ℓ prime} q,

specifying odd parity, `t≡1/D mod n`, `p≡1 mod L`, `p≡1 mod q` at `5≤q<ℓ`, `p≡−1 mod ℓ`. Choose `t≡3` or 6 modulo 9, whichever gives `3∥pn+1`: indeed `p≡1 (3)`, and the two choices give different residues of `pn+1` modulo 9. These conditions are compatible by (5); t is `−2U mod L`, U modulo `5≤q<ℓ`, `U/3 mod ℓ`. On this progression `p≡9 mod 32` and p occupies a reduced class of modulus `Δ=2AU Q`: at each prime dividing A we have `p≡−n` a unit. Any prime p here above ℓ has least nonresidue ℓ by reciprocity and an unrelated ★ from `ℓ|p+1` (take `1,(p+1)/ℓ,(ℓ+1)/4` as the ★ parameters).

The following four tails are **linear functions of the progression index**, positive for large p. Each is coprime to its own step:

|row|tail T|step|residue modulo that row's label|
|---|---|---|---|
|Y at L|`V`|`LQ`|`−U`|
|X at n|`t/3`|`Q/3`|`1/(3D)`|
|X at L|`(p+L)/16`|`Δ/16`|`1/16`|
|Y at n|`(pn+1)/48`|`nΔ/48`|`1/48`|

To check, all four tails are odd by the digits above. At 3 use `3∥t`, `3∥pn+1`; at the other primes through ℓ use the displayed t,p classes (V is `U` or `−U/3` there). At L use `n≡p≡1` and `t≡−2U`. At n use `p≡−1/K` and (7). Only the last two steps need A: there `p≡−1/L, n≡1/L` modulo A, and the large primes of A cannot divide `L²−1`.

**Prime count.** Choose an absolute B large enough that Δ, all steps, and the coefficients relating p and the four tails are `≤L^B` (in particular `A,U,n≤L^B`). Use `P=L^C` with C a sufficiently large absolute constant compared with B, in particular `C≥1000B`. In `(P,2P]` the chosen class contains

    ≫ (P/Δ) L^−.002                                                 (8)

primes, now with `ℓ≍log p`. This is the single-class argument of [CROSSPAY §3](../z128/CROSSPAY.md), with the following parameters. Apply [H4 §5 Lemma 7b](../../H4_NOT_POLYLOG.md)'s (G0),(G1) at both endpoints with conductor cutoff `L^B`; take `C/B` sufficiently large for their hypotheses and errors. Before dividing by `φ(Δ)`, character orthogonality has main term P, or, if a real exceptional character of zero β enters, at least `P(1−P^(β−1))≫P min(1,v)` with `v=(1−β)log P` by integrating over `[P,2P]`. Each primitive character induces at most one character at Δ; omitted primes cost `O(Δ log Δ)`. With fixed `C/B` large the ordinary error `O(P)(exp(−C/(B κ_G))+o(1))` is below `P/10`; in the exceptional case the error `O(Pv)(exp(−C/B)+o(1))` is below a tenth of the lower main term since `v≤C/(B κ_G)`. This also works if an exception exists but does not enter. Siegel gives `1−β≫L^−.001` by using exponent `.001/B`, enough for omitted primes and unweighting. This proves (8), without an effective onset.

## 5. All low-price competitors

**Notation for §§5–7.** In §5, a,b,c,d are the primes of A, `b′` a 3-exponent, e a dyadic exponent and `e₀` a multiplier; T denotes the tail until the static calculation, where it resets to `(R+1)/4`. In §§6–7 a,b denote ratio legs; J resets from §6’s integer quotient to the §7 table coefficient and then (13), and e in §7 is a multiplier.

Consider first the four moving rows. Throughout this section allow reduction of the congruence modulus to `R′=R/gcd(R,e₀)` with **any** `1≤e₀≤H₀`, as in §3. So `R′≥R/H₀`, `R′=L` at L. A ratio of price `≤H₀` has the form

    W = W₀ F₀ ∏_{j=−1}^1 T_j^j,      T=∏ T_j,      B(F₀)≤H₀.         (9)

Indeed split off the excess prime powers as `F₀` and assign digits `−1,0,1` separately to every occurrence in Z. Here `W₀` uses just the non-tail part of Z, in either direction at each occurrence. Primes of A may divide t or V: keep the occurrence from A in `W₀` and assign the tail occurrences separately. Neither §3’s prices nor this count needs coprimality between A and those tails. Its residue is fixed along the progression, including any p-letter. In the first two rows there are `O(log L)` choices for it since A has four primes, and in the other two `O(1)`. Terms are units modulo the reduced label whenever the test holds (take the splitting without cancellations), so no p-dependent factorization has been replaced by a generation assumption.

**Tail deletion** (compare [HELIX §3](../z135/HELIX.md)). Let h be the digit of a largest group `T_h`. Remove from the p progression every instance of `W≡−1 (R′)` in (9) with another group `T_j≥L^.01`. For fixed rows, digits, `W₀,F₀` and fixed two non-largest groups, the count is

    ≪ P/(Δ ∏_{j≠h} T_j).

Indeed their product `v=∏_{j≠h} T_j` divides T even for noncoprime groups and is a unit at its step, so divisibility gives one class of the progression index modulo v. The resulting `O(P/(Δv)+1)` absorbs the `+1` since `v≤T^(2/3)≪P/Δ` by the choice of C. To sum the reciprocal costs first substitute `T^h ∏_{j≠h} T_j^(j−h)` in (9); T's residue is fixed. With the third group fixed, the designated other group `T_j` lies in one class modulo `R′` for `j−h=±1`; for `j−h=±2` its square is prescribed, giving at most two unit classes per odd prime power and hence `≤2^ω(R)` classes by CRT. Summing `1/T_j` from `L^.01` through `O(P L^B)` costs `O(L^−.01+log P/R′)` per class by spacing. Summing the reciprocal of the third group costs `O(log P)`. Since `2^ω(R)=L^o(1)` and there are at most `H₀³` choices of `(F₀,e₀)`, the total deletion over all rows is `≪(P/Δ)L^{−.01+.0003+o(1)}`, negligible in (8).

On any remaining input write `W=W₀ T^h F` as an actual rational with `B(F)≤H₀ L^.04≤L^.05`. All that follows tests actual prices, not just these enlarged bounds.

* **X at L, Y at n.** Substitute the table. The non-tail factors apart from p are 4 and 12 respectively; p only occurs on X, where it is 1 modulo L. Thus each congruence would make a positive rational with both terms `O(L^.05)` equal to `−1 mod R′`, impossible by size.
* **Y at L.** Here `W₀=2^e a^i b^j c^k d^l`, `|e|≤E−1`, exponents on the primes in `[-1,1]`. By (6) only `W₀=2^e A^j` remains. Substitution gives

      (−1)^(j+h) 2^{e−(2E+1)j+Eh} F ≡ −1 mod L.

  After clearing, both sides have magnitude `O(L^.06)<L/2`, so this is equality. Hence `j+h` is odd. If `j≠0`, `h=0` and the required power of two in F has magnitude in valuation at least `E+2`. Impossible: the total valuation of W would be `±(2E+1)` while `|ν₂(W)|≤E−1+log₂ H₀` by price (logarithm here to base two). Thus `j=0,h=±1`, `2^e F=U^(−h)`, giving only `(V/U)^h`.
* **X at n.** Now `W₀=2^e p^i 3^b′ G`, `|e|≤E−1`, `i,b′∈{−1,0,1}`, G a signed divisor product on A. Unless `G=A^j`, `j∈{−1,1}`, both numerator and denominator of G are `≤A/L³`. After substituting `p≡−1/K`, `T≡1/(3D)`, both sides of the cleared test are then `O((A/L³)L^.06)<n/(2H₀)`. Thus the test is equality, with no possible uncancelled prime of G (larger than `L³`). It remains to take `G=A^j`, `|j|≤1`, **including 1**. The resulting equality (again by size) is

      (−1)^(i+j) 2^{e−(2E+1)j−(3E/2)i−(E/2)h} 3^{b′−h} F = −1.

  Thus exactly one of i,j is nonzero. The total dyadic valuation of W must be `(2E+1)j+(3E/2)i+(E/2)h`. Since `E−1+log₂ H₀<3E/2`, this forces `j=0`, `i=±1`, `h=−i`. The full equality leaves only `W=(pU/t)^i`.

Finally consider **S** at either R, reducing modulo `R′`. Write `T=(R+1)/4`, `ν₂(T)=1`. Up to inversion the ratio is `p^i u/v`, `i=0,1`, `p∤uv`, `uv c=gT` for some positive `c,g`, `g≤H₀`. For `i=0` or `R=L` we need `u+v≡0`; take `v≥R′/2` by symmetry. Then `uc≤H₀²`, and `4u² c+g≡0` is impossible by size. Otherwise `u≡Kv`. Equality over the integers is impossible by the valuation of K. If `u≥R′`, then `vc≤H₀²`, `4K v² c≡g` forces equality by size, impossible since `K>H₀`. If `Kv≥R′`, then `uc≤KH₀²` and `4u² c≡K g` forces equality by size. But `ν₂(4u²c)≤2+2ν₂(gT)=4+2ν₂(g)<ν₂(Kg)`. These cases exhaust a nonzero difference. This completes the list. Take `δ=.00001/C`, so `H=p^δ`, `H²≤H₀` and `H^6=o(U)`.

## 6. Changing all labels while almost retaining a ratio

We prove the third bullet of §3. Only the exact integral slots will need §5. Throughout §§6–7, `A,n,L,U,K,H≤L^B`, `p∈(L^C,2L^C]`, `C≥1000B`; in particular `t,V≥P/L^{4B}` and `L>H^5`. The point is to recover small **integer** equalities even with the whole triple allowed to be rational.

Write the new triple as `x,y,z`, with `x=r/s` reduced. If `4/p−1/x=R/Z` in lowest terms, put `w′=y/z=a/b` reduced (a,b now local). From (1), with `d_y,d_z≤H` the reduced denominators of y,z,

    R | d_y(a+b),      ab | d_y d_z Z.                              (10)

Indeed `b|d_y Z`, `a|d_z Z`. If x is either of the two original integral slots, §5 now forces the same triple. The possible residuals for arbitrary x are

    X_s:   4Z=p(ps+R),        Y_s:   4Z=pR+s,        S_s:   4Z=p(R+s).

These follow by cancelling `1,p²,p` respectively from `(4r−ps)/(pr)`; only p can cancel and if `p²|r` the numerator has valuation one. No restriction on R except positivity.

Suppose `w′` is a multiple of an original ratio w by a rational of height `≤H`. Exchange y,z for orientation if needed. By (10), `B(w)|gZ` with `1≤g≤H⁴` (use `B(w)|B(w′)B(w′/w)`). For `w=u/v` reduced there are `1≤α,β≤H²` with

    w′=αu/(βv),          J=(αu+βv)/R  a positive integer,

by including `d_y` on both sides. All three original ratios use `p∤UVt`, `(V,t)=1`. We can omit the p letter from the cost on X and S; a ratio using p is impossible on Y since `p∤pR+s` and `g<p`.

* `w=U/V`. On Y, `UV|g(R−sL)` by (5); on S, `UV|g(R+s)`. As `R≤H²(U+V)` and `H^6=o(U)`, only `R=sL` on Y can work. Then `x=pZ/s` equals the original Y slot. On X we have `UV|g(LR−s)` with `LR>s`, so `J≤2H⁶L`. Multiplying by J gives `V|g(αUL−sJ)`. The dividend has absolute value `<V`, so `sJ=αUL`. Thus `U|sJR` forces `U|sβ`, impossible.
* `w=pU/t`. On X we have `Ut|g(R−sn)`. Equality `R=sn` gives the original X slot. On S we have `Ut|g(R+s)`. In either remaining case `R≥Ut/(2g)` and `J≪H⁶ A U` by (5). Multiply by J and reduce at t with `p≡−n`: on X, `t|gn(αU+sJ)`, impossible by size. On S, `t|g(sJ−αnU)` forces `sJ=αnU`, again impossible since `U∤sβ`.
* `w=pV/t`. Here `Vt|g(ps+R)` on X or `Vt|g(R+s)` on S, so `R≥Vt/(2g)` and again `J≪H⁶ A U`. Reducing after multiplication by J, `pV≡nU mod t` excludes S by `t|g(αnU+sJ)`; X forces `sJ=αU` by `t|gn(αU−sJ)`. On X reduce also at V: `V|gL(psJ+βt)` gives `V|gU(β−α)` by (5), forcing `α=β`. Then

      R=s(pV+t)/U=s(2AVt−p),

  so `x=Z/(ps)=AVt/2` and `w′=w`, fixing both mates.

Every small dividend compared with t or V here is `O(L^{20B})`. This proves the ratio assertion, including the case that none of the new slots was required integral.

## 7. Almost retaining just one denominator

Suppose x alone is a multiple `α/β` of one of the displayed denominators, in lowest multiplier terms, `α,β≤H`. For this section allow an **unreduced** residual. Use the same `d_y,d_z` as in (10). In the cases below `p∤R`, and, up to inversion, we get

    w′=p^i a/b,      i=0,1,     e(p^i a+b) ≡ 0 (R),     abk=g α N,    (11)

with `p∤ab`, `e,g≤H²`, k a positive integer. Here N is specified below. Indeed `B(w′)|d_y d_z p α N` by the same divisibility as (10), and `p∤α N`. From `R|d_y p α N(p^i a+b)` take `e=d_y gcd(R,p α N)` after orientation; this gcd divides β. In the last case the actual numerator is `2R`, so we need only the congruence modulo R.

**An integral base slot.** We can take `α≠β` by §5. Use the following rows with residual `R/(p α N)`. In the first row positivity forces `α>β`. In both, `p∤R` by size of the non-p term, and `gcd(R,p α N)|β`.

|base slot|N|R|J|c|G|
|---|---|---|---|---|---|
|X at n|`(p+n)/4`|`(α−β)p+α n`|`α−β`|`−α n`|`−α n β`|
|Y at L|`(pL+1)/4`|`α pL+α−β`|`α L`|`β−α`|`β α L`|

By substitution `Jp≡c`, `4α J N≡G` modulo R. Set `c₀=J, c₁=c`. Then

    R | e(c_i a+J b).

The parenthesis is nonzero. A zero needs `i=1` and on X would give `n|J b`, impossible since `b|gαN`, `(n,N)=1`, `Jgα<n`. On Y it would give `L|c a`, equally impossible. Thus one of a,b is at least `R/(2e max(J,|c|))`. If a is this large, multiply the congruence by `4Jbk`; otherwise use `4Jak`. The respective parentheses must then vanish:

    c_i g G+4J² b² k=0,              4J c_i a² k+J g G=0.            (12)

Indeed R divides e times the indicated expression; in the first case `bk≤2egα max(J,|c|)` by `N≤R`, and likewise for ak in the second. The dividend is `O(L^{30B})<R`.

On X for `i=1` the terms have the same strict sign. For `i=0`, n would divide `4J b² k` or `4J a² k`; both divide `4J(gαN)²` and `n>4J(gα)²`, impossible. On Y only `i=1,c<0` could work. In the first case this gives `4J b² k=|c|gβ` with `J≥L`, impossible. In the second L would divide `4|c|a² k`, again impossible. Thus no genuine change of either integral slot within this height works.

**The strict half slot, including multiplier 1.** Put `N=AVt`, `R=2α N−βp`, so the residual is `2R/(p α N)`. We have `p∤R`, `gcd(R,p α N)|β`, and

    R₀=2N−p=(pV+t)/U=(Lp²+2p+n)/(nL−1),      R=α R₀+(α−β)p.

In particular `R≍α p²/n`, `α N≤R`. If `i=0`, orient with `a≥b`. Then `a≥R/(2e)` and `bk≤2eg`. But `R|e(βg p+2b²k)` by (11), impossible by positivity and size. For `i=1`, if `b≥R/(2e)` then `ak≤2eg` and `R|e(2ka²+gβ)` by multiplying by `2ka` in (11) and removing p; again impossible. Thus `a≥R/(2ep)` and `bk≤2egp`.

Write `j=e(pa+b)/R`. Multiplying by `2kb` gives the small positive integer

    J=2k j b−e g p = e(2k b²+g β p²)/R ≪ L^{10B}.                  (13)

Since `bk|gα A V t`, multiply by `4AU²e²g²` and use `4A²U²Vt=(p+n)(pL+1)` from (5). Substituting `egp≡−J (bk)` from (13) gives

    bk | gα (J−egn)(LJ−eg).

The second parenthesis is nonzero since `L>eg`. Unless `J=egn`, we get `bk≪L^{30B}`. But then substitute the formula for R into (13) and clear `nL−1`. The coefficient of `p²` is

    J α L − e g β (nL−1),

nonzero modulo L since `e g β<L`. All other terms total `O(p L^{80B})`, impossible. Hence `J=egn`.

Now `j b k=e g A U t` by (13) and `p+n=2AUt`. Also

    b²k=g(nR−βp²)/2=g A t θ,      θ=α t+(α−β)pU

by `nV=t+pU`. In particular `e²g A U² t=j² k θ`. If `α≠β`, then `gcd(θ,t)≤|α−β|nU` using `p≡−n mod t`. This forces `θ≤e²g A U³ |α−β| n`, whereas `|θ|≥pU−Ht` is larger. Thus `α=β=1`. Dividing the identities gives `b=j t/(eU)` and `a=j V/(eU)`, so the ratio and both remaining entries are fixed. This proves §3. ∎

**Gap.** Even changing every label need not suffice if a single slot or pair ratio is retained up to small factors. This does not obstruct choosing a better start, or changing all those quantities substantially. The estimates over p only test the proposed inference; they never recover an exit at a prescribed prime. In particular even supply of a single funded root on Y would not by itself furnish the second root with exact price.

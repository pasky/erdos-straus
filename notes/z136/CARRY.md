# CARRY — spending a common projection error on new labels

## §0

Result: At each sufficiently large prescribed prime, many projections with the same missing factor E admit a common new row spending E, then arbitrarily many **fixed** further strict drops spending the preceding ordinary numerator. The direct minima are exact even over all two-rational splits. Simultaneously, short static slots spending any of those numerators cannot finish.

Label: PROVED §§1–5 relative to Dirichlet GRH for the launch (external Lean checks reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; transfer not formalized), the classical GRH prime-character estimate, reciprocity, Mertens, the fixed-dimensional fundamental lemma, van der Corput differencing and second-derivative test, Erdős–Turán–Koksma, the divisor bound and Shiu's theorem. Internal, no priority claim.

Scope: `p≡1 mod 8` prime. Product of **ordinary** reduced numerators at a fixed direct slot, not the square-debt minimum of [CHARGE](../z129/CHARGE.md), not a minimum over slots. The terminal charges still grow as powers of p. No ES conclusion.

Review: none.

Triage: NULL (prescribed-p partial and a restriction on finishing it).

STATUS delta: none.

**Actual exit.** For positive `a,H,m,c` with `a|H` and

    p+a c=(4H−1)m,
    4/p = 1/(mH) + 1/(pH) + c/[p m(H/a)].                       (1)

Thus `c|H/a` suffices, in particular `c=1`. For the construction below `a=4q²`, q a fixed prime. A drop from n will have `n|H/a`: the whole n occurs in **both** new integral denominators and is in the denominator of the last fraction, not just in a congruence. This works even when n was common to two previous numerators. But the new c will be coprime to H and greater than one. A different sufficient exit from n is *any* completion at `pH` with `n|H`; §2 excludes all short such attempts on the selected n.

|Screen|Check|
|---|---|
|F1 odd squares|The opening uses a prime with negative symbol at p. The later unmarked transfers do not require nonsquareness and alone cannot distinguish the square obstruction.|
|F2 numerator eight|The receiving labels and congruences use four. Some even-content exits would also pay eight, but only unpaid rows are forced and only asymptotically; no conclusion at 131 or 241.|
|F3 composites|Primality in the p-letter split and launch. No prediction for 4545.|
|F4 restricted|No claim that (1) with `c=1` is universal, including at 409, 2521 or 3361.|

## 1. Statement

For an integral direct slot x with `0<k=4x−p<p`, let `P(x)` be the minimum product of the reduced numerators of two positive rational summands of `4/p−1/x`. Thus `P(x)=1` pays. Throughout `L=log p`, `Δ=√L`. Fix positive integers J and B, fix q, and write

    a=4q²,     W=16q⁴,     U=aW.

There are fixed `δ,ω>0` and `C>0` such that for every sufficiently large p as above the following can be done. Put `T=p^δ`, `X=T/(2a)`. Choose `X<E≤2X`, `E≡1 mod W`, and at least `L^B` different pairs `(s,m)` with

    p+a E=s m,       s≡−1 mod U,       (s/p)=−1,
    −p a unit square mod s,             s=T^(1+ω+o(1)).             (2)

They have a common refinement `s=j t`, `m=m₀/j` with `2T<t<2.4T`, `(t/p)=−1`. At each of these pairs we get the following **two** direct slots:

    H=(s+1)/4,   H*=(s+E)/4,
    x*=mH*,      k*=E(m+a),      P(x*)=E²,
    x =mH,       k =m+aE,        P(x) =E.                           (3)

At `x*` the two reduced numerators are `E,E`. This is the [RECUR](../z135/RECUR.md) projection: `a m|x*`, so the ratio `a/m` is funded and hits `−1 mod (m+a)` with two copies of q and reserve `m/4`. It cannot hit `−1 mod k*`. We can require `(m+a,E)=1` too. At x the numerators are `1,E`, as in (1). All minima asserted here and below are **unique as unordered pairs of summands**. Our supply is independent of RECUR, with fewer simultaneous divisors than its exponential list.

Two ways of continuing at the **same p**:

1. Start with `n=E`, therefore from any of (3). Take J successive steps (1), each with `U n|H`, `H≤n^1.01`, and

       n/(2Δ)<c<2n/Δ,    c≡1 mod W,    (c,H)=1.                    (4)

   Read c as the next n. At each step `P(mH)=c`, and the companion projected slot `m(4H−1+c)/4` has `P=c²` with the same funded repeat as in (3). The labels `4H−1` need not have prescribed signs. In particular these are whole transfers of ordinary numerators; we do **not** square c in (1).
2. Use the actual common cofactor. Put `V=aE`, `n=4V−t`. There is a common row

       4/p = 1/(m₀ V) + 1/(p m₀) + n/(p V),     P(m₀ V)=n.        (5)

   Here `X/Δ<n≤2X/Δ`, and E occurs in the new first denominator but **not** in the second. Continue from n by J steps as above. Alternatively one can make `X T^(−ω)<n≤2X T^(−ω)` in this route, retaining J further steps but not asserting route 1 on that population.

There are at least `X/L^C` distinct initial E permitting both routes in the logarithmic version. We can insist at **every** n in either selected descent, including E and the final c (in the power version start this assertion at the n of (5)), that for **every** `H≤n^(4/3)` divisible by n, **every** two-rational split at `pH` has product of reduced numerators `>n^(1/12)`. The same lower bound with E applies also at `p(s+1)/4` for *all* selected pairs (2), even though E does not divide `(s+1)/4` there. Thus the large projection, common expenditure and persistence of strict drops do not by themselves repair even one short static slot.

## 2. What the slots actually allow

Write `p=s m−V`, `x=mH`, `u=4H−s>0`, `k=u m+V`. Suppose `s,V,H,u≤p^.05` and `0<k<p`. Every split at x of product `≤p^.10` is one of

    u/(pH) + V/(p mH),                      (A)
    u/(sH) + 4V/(p s m).                    (B)

Both identities follow by subtraction. For necessity put `Z=p x`, so the remainder `k/Z` is reduced. If the reduced ratio of the two summands is `i/j`, the summands are `ki/[Z(i+j)]` and `kj/[Z(i+j)]`. Their product cost is exactly

    λ² · ij/(ij,Z),      λ=k/(k,i+j).                              (6)

Indeed `ij` is coprime to `i+j`, and k to Z. Since `p∤x`, at most one copy of p can occur in `ij`. Orient the ratio as `α b/d`, `α=1,p`, `p∤bd`, putting `b≤d` for `α=1`. Write

    J₀=bd/(bd,x),    F=J₀ x/(bd),    l=k/λ.

Thus `l|α b+d`, `l>p^.90`, `J₀≤p^.10`, `x/l≤p^.10`, `u x≡−V H mod l`. For `α=1`, `d≥l/2`, so `F b²≤(2J₀ x/l)²`. Multiplication by `u F b` gives `l|u F b²−J₀ V H`. The dividend is smaller than l in absolute value, hence zero, giving `b/d=V/(u m)` as in (A).

For `α=p`, `l|u d−4V H b`. If nonzero, either `d≥l/(2u)` or `b≥l/(8V H)`. The first gives `F b²≤(2u J₀ x/l)²`, impossible since `l|4F b²+J₀` by multiplying `p b+d` by `F b` and using `4x≡p`. The second gives `F d²≤(8V H J₀ x/l)²`, impossible since `l|4u² F d²+16J₀ V² H²` by multiplying by `4u² F d`. Both positive dividends are `O(p^.70)`. Thus `p b/d=p u/(4V H)` as in (B). This guard, in the spirit of [OPPOSITE](../z134/OPPOSITE.md) §1 and [FRESH](../z135/FRESH.md) §§1–2, allows missing parts of the modulus **and** arbitrarily placed ordinary overrun factors in the same split.

For (2)–(3) take `V=aE`. We will ensure `(E,H)=1`. Also `(E,H*)=1` since `(V,s m)=1`, and `a|H,H*`. Taking `u=1,E` respectively gives (A) with the claimed reduced numerators. In (B) the second numerator is exactly `4V` since `s m` is odd and coprime to V. At `u=E` the first numerator is E too. This proves both locks, and identically those in route 1 with c replacing E. At (5) take `m=m₀,s=t,H=V,u=n`; `(n,V)=1` gives (A) as stated and (B) is more expensive. All uses have the required size margins by taking `δ<.01`, `ω<.01`: `k<p` follows from `u m+V<s m−V`, since `u<s/2` and `m≫V` for large p. For the projected repeats, `q²` times the reduced numerator-denominator product of `m/4` equals `am`, and `m/4≡−q² mod m+a`.

**Static exclusion.** Uniformly for `1≤Y,Z≤p^.1`, there are at most

    Y^(2/3) Z p^o(1)                                               (7)

integers `H≤Y` where a split at `pH` has product `≤Z`. Indeed use (6) at `k=4H−1`, budget `pH` in place of `p x`. Orient as before. After removing p write the two legs as `b r,d w` with `bd|H`, `rw≤Z/λ²`: distribute the funded and excess valuations in (6). Then

    H=F b d,        4F b d−1 | λ(α b r+d w).

There are `O(Z log(2Z))` choices of `λ,r,w`. Fix the two smaller of `F,b,d`, of product `≤Y^(2/3)`. If F is missing recover the modulus by divisors of the displayed right side; if d or b is missing multiply it by `4F b` or `4F d` and replace `4F b d` by 1. In all cases the positive dividend is of polynomial size in p and determining the modulus determines H. This proves (7). For `N<n≤2N`, `p^{δ/2}≤N≤2T`, take `Y=(2N)^(4/3)`, `Z=(2N)^(1/12)` and charge at most `τ(H)` incoming divisors n. Thus only `N^(35/36+o(1))` n fail the desired exclusion. There is no average over p.

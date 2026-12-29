# TRACE — changing the trace with factors from a single orbit

## §0

Result: At a singleton inverse trace of minimum root 3, exposures can be prescribed arbitrarily on odd indices `|i|≤T` and labels `3≤g≤T`, `g≡3 (4)`, for T beyond an absolute threshold; the planted inverse and additive marks give Type I and II respectively. No integral slot anywhere on the orbit need admit any ES completion. A separate exact product switch lowers the root at 261601.

Label: PROVED rel. [OFFAXIS](../z124/OFFAXIS.md) §§1,3 and their stated dependencies, quadratic reciprocity, Bertrand and Dirichlet (Linnik for the size bounds); finite controls CERTIFIED (author Python engine plus independent Opus replay, §5).

Scope: The prescriptions **construct soluble primes**, not a supply rule at any prescribed prime. The delay is unbounded only at the indicated label cap and at most logarithmic in p. Every mark has a dual label `q=T^O(1)` exposed at index zero. No `O(log p)`-index rule is excluded by this delay alone. The negative statement concerns factors from one orbit, not all factors of the same rows. The product switch is at fixed p but needs a collision. No proof or disproof of ordinary or eventual ES; no priority claim.

Review: cross-model Opus [A](../../data/z126/xreview/REVIEW_TRACE_OPUS.md) at `03f18ccc6` on §§0–3 and [B](../../data/z126/xreview/REVIEW_TRACE_OPUSB.md) at `2752fabdf` on §§1,4–6 and scope at §2; both ACCEPT-WITH-FIXES on `64098a08f`. A checked the theorem by hand, replayed two `T=3` schedules at large probable primes with modified auxiliary choices and local tests at 11 (not a numerical no-retention or singleton check on those inputs); B independently replayed §5 as specified there. A F1–8 and B F1–8 addressed below, including B's dual-label warning. Not reviews of the upstream proofs, priority or the edits.

Triage: BARRIER-SCOPED / METHOD-CX

STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|The inverse packet has negative kernel character. Every exposure in the theorem must actually carry a nonresidue (§3); at a square there is no such prime with negative Jacobi sign. Not about scaled solutions.|
|F2 numerator eight|The division by four in both moving rows and the product switch does not give division by eight. In particular at the constructed primes both rows at 3 are odd. No transfer to 241; 131 outside the prime class.|
|F3 composite zeros|The one-orbit test uses eigenlines over the field at p. The prescribed inputs are primes and the denominator audit uses the prime dichotomy. No claim at 4545.|
|F4 restricted|The Type II rule has no square-multiplier or ★ restriction; at 3361 the orientation `A=1,B=29,g=3` gives multiplier 29, not `II₁`. Both types are allowed. No minimum (global odd, symmetric or at a chosen cell) used.|

**Other screens.** The inputs to the switches are unpaid. There is no averaging, no estimate on the number of payments, no transport by signed reflection or from a generated residue group. We test actual divisors of the individual rows; no prime factors are assumed shared by different shifts. We use a growing CRT to build controls, not a finite menu to cover primes. The solvable family does not give a new universal label or a claim on near-squares. [SEED](SEED.md) §5 supplies the shape of the launch and the no-retained-slot argument (adapted below to moving h). Our extra control is **different**: even allowing entirely new denominators, both label and ratio factors can be arranged to appear on demand at separated positions. In contrast with [TWINS](TWINS.md), a second mark is never needed.

## 1. The factor transfer

Fix a prime `p≡1 (4)`. Use an inverse packet

    4kxy=ph+r²,     x+y=sr,     s=nh,    (r,h)=1,      N=ks².             (1)

All entries are positive. Allow `k=K j²`, K squarefree: the OFFAXIS entries are `K,jn,h,jx,jy,r`. In particular the trace parameter N, integral coordinates `knrx,knry`, and exchanges are unchanged by this normalization. Start at the reduced packet `x≤y, r≤2ksx`. With `x₀=x,r₀=r` write

    x_{i+1}=sr_i−x_i,   r_{i+1}=4ks x_{i+1}−r_i,   y_i=x_{i+1}             (2)

for all `i∈ℤ`. These are both directions of the alternating exchanges; the other orientation just swaps the two ends of a state. Thus `|i|` counts root changes, with end swaps free. Set

    F_i=4knr_i x_i−p,   G_i=4knr_i y_i−p,
    W_i=knr_i x_i y_i,  Z_i=W_i h F_i G_i.

The combined prime support of the two OFFAXIS (7) inventories is **exactly** that of `W_i`. The enlarged set at `Z_i` also includes both moduli and h. Both supports are unchanged by normalization.

For `g≡3 mod 4`, `1<g<p`, put

    X_g=(p+g)/4,    Y_g=(p g+1)/4.

At index i call the **inverse** row exposed if some positive A,B with `AB|Y_g` and `g|A+B` have all their prime factors in `Z_i`. Call the **additive** row exposed if `AB|X_g` instead, allowing `g|A+B` **or** `g|A+pB`. This test is intentionally generous: g is free, even arbitrary powers of the supplied primes are allowed up to the valuation in the actual row, and the remaining factors of that row are unrestricted. If two divisors separately divide the row, cancel their gcd first (the row is a unit mod g).

The elementary payments are recalled to make the price clear. For `g|A+B`, put `C=(A+B)/g` and divide the indicated row by AB to get D. Then the triples are

    I:   (DCA, DCB, pDAB),             II:   (DAB, pDCA, pDCB).              (3)

For `A+pB=gC` use `X_g, CpX_g/A, CX_g/B`, a **Type I** payment despite the additive label (`p∤C` since `p∤A`). All pay by substitution. In particular once one has the **actual factors** A,B, there is no need to guess g in (3): it is the least positive representative of `−1/p` (I) or `−p` (II) modulo `4AB`, since `g≤A+B<4AB`. Here `p∤AB`. Alternatively, given a label and bank one can just take gcds. For example, `g=3` and `gcd(W_i,Y_3)≡2 (3)` give (3) with A=1 and B this gcd. No old coordinate need survive.

## 2. Arbitrary timing theorem

**Theorem.** For each sufficiently large integer T mark any subset S of the table

    −T≤i≤T,  i odd;      3≤g≤T,  g≡3 mod 4;      inverse or additive.

There is a prime `p≡1 (840)` and a reduced (1), the **only reduced orbit at its trace**, with `r=3`, such that:

1. On the whole interval `|i|≤T` the exposures of §1 at `g≤T` are **exactly S**, in particular none at even indices. For an unmarked entry **not even one negative-character prime of its row** is available from `Z_i`. This last assertion extends to the union over any collection of indices **within `|i|≤T`** unmarked for that same row.
2. At every mark a **single prime** `q≡−1 (4g)` dividing `r_i` pays with `A=1,B=q`, hence with ratio factors present in **both** orientations of OFFAXIS (7). It is the only negative-character prime common to that row and `Z_i`. It is not in the original `Z₀`. Also `rad g|h F_i G_i` (indeed `g|h F_i G_i` for `27∤g`). At `g=3` the gcd of either `r_i` or `Z_i` with the marked row is exactly q. These assertions mean an actual occurrence, not that the group generated by some divisors contains a target.
3. Neither integral slot of (1) at **any** `i∈ℤ` belongs to **any** ES triple. In the marked payments not even the squarefree kernel K is retained as a divisor of a denominator.
4. One may take `log p ≪ T³(1+|S|) log T` and `log p ≫ T`. In particular the construction with a single mark at `i=T` odd and `g=3` gives unboundedly many soluble primes with no exposure at any earlier `|i|<T` on **any** label through T, then payment of the chosen type at 3. Here `(log p/log log p)^(1/3) ≪ T ≪ log p`. Thus this delay does not refute an `O(log p)` index bound. By (2),(4), the slots have sizes `p^{O(1+|i|)}`, only `O(log²p)` bits throughout this interval.

**Meaning.** The search that advances the two exchange directions, testing the two gcds at 3, really does terminate at the prescribed time on the last examples. It does not have to know a winning triple in advance. The construction of examples *does* plant the prime digit that makes the final payment work. In particular this is a timing result, not a reason to expect the search always to terminate. The failure statement does not prohibit different labels above T, or using previously unsupplied factors at the very same labels.

**Dual-label warning (Opus B, F1).** In fact every mark also gives **an index-zero exposure** at a larger label. The prime `q≡−1 mod 4g` of the construction is `T^O(1)<p`; `g|X_q` since `p≡1 mod g`. At an inverse mark `q|pg+1`, giving the additive `A+pB` test at q with `(A,B)=(1,g)`. At an additive mark `q|p+g`, use `(g,1)` instead. In both cases `rad g|h r₀` by construction. Thus a search granting labels through `T^O(1)` can land immediately when S is nonempty. These dual payments need not be the same triples.

## 3. Proof of the theorem

### The sign test and the launch

Write `(·/·)` for the Jacobi symbol; negative character of ℓ means `(ℓ/p)=−1`. We will have `p≡1` modulo all integers through `T+1`, and modulo 840. For any prime ℓ of `X_g Y_g`,

    (ℓ/g)=(ℓ/p).

For odd ℓ this follows from `(ℓ/g)=(−g/ℓ)`, since p is `−g` or `−1/g` modulo ℓ. For 2, evenness of either row requires `g≡7 (8)`. As `−1` has negative Jacobi at g and `p≡1 (g)`, every exposure needs a prime ℓ of its row with `(ℓ/p)=−1`. This holds also for the extra additive test `A+pB`. The static inventory `p(g+1)/4` would add nothing here: each prime factor has Jacobi +1 at g by the same calculation with input 1, or by `p≡1 (g)`.

Take

    x=1,  y=b=3nh−1 prime,   r=3,    k=(ph+9)/(4b),
    h≡7 (12),     h>100T,    n≡10 (12),    n>10T.                         (4)

In particular `s=nh`. For now let p be a variable, k a rational affine polynomial. We will make k a positive integer by the digit at b. The two targets for the variable p at a mark of label g are `−c` with `c=1/g` (inverse) or `c=g` (additive).

### A prime at just one index

For each marked entry `(u,g,type)` choose a distinct prime `q>8T²`, `q≡−1 mod 4g`, of size `T^O(1)`. To see this simultaneously, take a prime R in `(20T²,40T²)` by Bertrand, prescribe distinct representatives in `(8T²,16T²)` modulo R, then apply Linnik to each CRT class. For each q impose

    δ=−3/(2u),    η=(3−δ)/2,     h≡δ²/c,    s≡1/η,    p≡−c      (mod q).     (5)

All divisions are legal, including `n≡1/(η h)`; both η and `3−η` are nonzero since u is a nonzero integer of size at most T. Thus b is a unit as well. At a label 3 impose the lift modulo `q²` with its row divisible by q **only once**, possible since the row is affine with unit slope.

In (5), `4k b=9−δ²=4η(3−η)` and `b=s(3−η)`, giving `k s²≡1`. Now (2) is unipotent modulo q. Direct substitution, in **both** directions, gives

    x_i/s=η+iδ,     y_i/s=η+(i+1)δ,     r_i=3+2iδ     (mod q).

The root vanishes only at `i=u` in our interval. The two ends never vanish: it would require `2i=2u±1 mod q`. Nor does either modulus vanish, since

    h F_i ≡ (r_i−δ)²+r_i²,          h G_i ≡ (r_i+δ)²+r_i²    (mod q)

and `q≡3 (4)`. Thus **within the interval q enters the entire bank only at u**, through the root. Also q divides no other row of the table, since the distinct positive values `g,1/g` remain distinct modulo q by `q>8T²`. At its own row q is a nonresidue by `q≡−1 (g)` and the sign test. These calculations are all with the actual coefficients of (2), not just the order of its matrix.

### Choosing h and b

Choose h by CRT as in (4),(5), making it also a multiple of the prime-to-3 part of each marked label. These moduli are compatible; h need not be prime. Throughout, with `L=(1+|S|) log T`, we may take `log h≪L`. Take the required class for n modulo `12∏q` and choose b prime on the corresponding progression `b=3hn−1`. This is a reduced class: at 2 and 3 use (4), at every q use (5), and at all primes of h the value is −1. To ensure `n>10T` and b larger than all q, additionally set `n≡A mod R′` for `A>10T+max({q}∪{1})` of polynomial size in T and R′ a prime between `3hA` and `6hA`. Linnik gives `log b, log n ≪ L`.

For later use the mod-3 dynamics are fixed: `h,n,p≡1`, `k≡−1`, and the first three `(x_i,r_i)` are `(1,0),(−1,1),(−1,0)` modulo 3. Two steps negate the pair. Hence for every odd i both `F_i,G_i` are zero modulo 3. This supplies the remaining label factors in part 2.

### Preventing accidental receipts, including on the other orientation

For every `c∈{g,1/g : 3≤g≤T, g≡3 (4)}` specialize the rational polynomials at `p=−c`. We claim

    Z_i(−c) ≠ 0              for every i.                                    (6)

Indeed `k=(9−ch)/(4b)<0`. At zero both ends and the root are positive. Going forward use the retained y, change the root by `r_new=4ks y−r`, then put the opposite end at `s r_new−y`. The new end and root have the same sign, opposite to the retained end. At each subsequent step that new end is the one used to change the root, so the same sign rule persists. The same proof holds backwards starting with x. Thus the absolute root strictly increases on each ray, and all absolute ends are at least 1 (the newly computed end has magnitude strictly larger than the retained end). At zero `F₀=(27n−c)/b>0`, `G₀=3n(9−ch)+c<0`. At nonzero indices `|r_i|≥3+4|k|s>3+(ch−9)/3`, and `4|k| n/c=(h−9/c)n/b>1/4`. Thus the absolute value of the nonconstant summand in either F or G exceeds c, proving (6).

Clear denominators at these specializations. For example `(4 b g)^{20(|i|+1)} Z_i(−c)` is a nonzero integer: (2) and its inverse add at most one power of `4 b g` per step in a coordinate, and the extra factors in Z have bounded total degree. Its absolute logarithm (log of absolute value) is `O((|i|+1)L)` by the same recurrence. Let P be the product of the absolute integers over the interval and the labels and types. Then `log P≪T³ L`.

Choose one more prime w between `exp(T(1+|S|))` and twice this quantity. It exceeds b and all q for large T. Set

    ph+9 ≡ 0 mod b,      ph+9 ≡ w mod w²,
    p≡1 mod lcm(840,1,2,…,T+1),
    p≡1 mod ℓ for every prime ℓ|P outside {b,w} and the marked primes q.

Together with the p digits of (5) these are compatible unit conditions. Linnik gives a prime p of log size `O(T³L)`. Since `w∥k`, `k≥w`, giving the required lower bound on log p. In particular `n,b,h=p^o(1)` and `k=p^{1+o(1)}`. All such comparisons are uniform in S: `log w≥T(1+|S|)` dominates `O((1+|S|)log T)`. Thus the threshold is absolute. For existence alone replace the least-prime selections by Dirichlet's theorem, taking w sufficiently large after b and p arbitrarily large on its progression.

Neither b nor w divides any row: `ph≡−9` there, but `h−9g` and `gh−9` are positive and smaller than each prime. For any odd ℓ not among the reserved primes, if it divides both a row and `Z_i`, specialization modulo ℓ is legal since `ℓ∤bg` and forces `ℓ|P`. Then `p≡1 mod ℓ`, giving `(ℓ/p)=1`. At 2 the sign is positive too. At either row with label 3 there is **no** common prime outside the programmed q: each row is odd, and `p≡1 mod ℓ` gives row residue 1 at odd ℓ. This proves the claimed gcd and exclusion statements. At a mark, (3) with `A=1,B=q` proves the exposure; w divides neither row nor `C=(q+1)/g` nor p. As w divides K, this payment leaves the old kernel. For Type I it is literally a new (1) with root 1, `k_new=D`, ends `1,q`, `n_new=C`, `h_new=g`, and trace `D(1+q)²` prime to w. For Type II the inverse trace is disjoint from all direct payments by OFFAXIS §3.

### Singleton and no retained slot

The packet is reduced by (4) and the large k; it is exact since `(3,h)=1`. In squarefree notation `k=K j²`, its two slopes modulo p are `j/3,jb/3`. Any other reduced packet at this trace has the same h by OFFAXIS §3, and one of these slopes equals its `x′/r′`: these are the two roots of `4K z(jnh−z)=1`. With `ξ=j` or `jb`, we have

    p | ξ r′−3x′,     |ξ r′−3x′| ≤ max(jb,3) x′r′ < p

by OFFAXIS (4), `Kjn x′r′<p`, and `K≥w>b`. The slopes agree over the rationals. The homogeneous form `4K x′(jnh r′−x′)−r′²` has value `ph` on both positive pairs, so they coincide up to orientation. Thus there is no other reduced orbit at the trace.

We include a self-contained moving-parameter adaptation of the [SEED §5](SEED.md) exclusion. At the original orientation `a=1` or b put `U=3kna`, `F=4U−p=(4ka²+9)/h`, both `k^{1+o(1)}`. An ES completion with slot U requires one of

    F | A+B,   AB|U;          or          F | 4J+1,  J|U².                   (7T)

Indeed `(FV−pU)(FW−pU)=(pU)²` for the other denominators V,W. If both factors contain p once, reduce the ratio of a divisor of `U²` to U to obtain A/B. Otherwise use the factor `p²J` and `p≡4U mod F`.

In the first case order `A≥B`, put `z=U/A`, `t=(A+B)/F`; all of `z,B,t` are `k^o(1)` since `A≥F/2` and `AB|U`. Clearing the equality gives `3knah+hzB=zt(4ka²+9)`. Both coefficients of this linear identity in k are `k^o(1)` and hence must vanish separately. Thus `hB=9t`, impossible since `3∤h` and `3∥U`. In the second case distribute valuations as `k=u v d, J=t u²v`, `t|(3na)²`. Indeed split `J=t m` prime by prime, `t|(3na)²`, `m|k²`, with no coprimality required. At a prime of exponents e in k and f in m, give u,v,d respectively exponents `α=max(0,f−e)`, `β=f−2α`, `e−α−β`, all nonnegative by `0≤f≤2e`. Reducing `4ka²≡−9 mod F` gives

    F | 4t u²v+1,    F | 4t·9²+(4a²)²v d²,    F | 4a²d−36t u.

For the last two multiply the first expression by `(4a²)²v d²` or `4a²d`, respectively. Positivity of the first two gives `u²v,v d² ≥ k^{1−o(1)}`, hence `u,d≤k^{1/2+o(1)}`. The last congruence is equality, impossible since `3∤ka`.

Any p-unit ES denominator is below `2p²`: the least M is at most `3p/4`, and for any other p-unit denominator V the positive factor `(4M−p)V−pM` divides `(pM)²` and is a p-unit. But on taking either first root change with retained a, the smaller new slot divided by `p²` is

    kna(4knha−3)/p² = (1+o(1)) n² h³ a²/(4b²) ≥ (1+o(1)) h/36 > 2.

Subsequent outward changes only increase this lower bound, by alternating reduction in OFFAXIS §1. Both slots remain p-units. This proves part 3 and completes the theorem. ∎

## 4. A separate root-lowering move without introducing any fresh row

Here use (1) in squarefree notation `k=K`, at any representative. Set `t=4Knr`, `F=tx−p`, `G=ty−p`. Then

    FG=p²+4K n² r⁴.

This product is the familiar two-slot determinant (compare [JOINT §12](../z90/JOINT.md) and [STANDARD §8](../z94/STANDARD.md)). We change its splitting and the trace, not just the saturation at a fixed pair.

**Exact switch.** Take any divisors `a|F,b|G` with `a≡b mod t`. Set

    F′=(F/a)b,       G′=(G/b)a,       X=(F′+p)/t,       Y=(G′+p)/t,
    d=gcd(X,r),      H=(X+Y)/(nr).

If `d>1` we have a strict root decrease and a change of trace. The new data are

    x′=X/d,   y′=Y/d,   r′=r/d,   n′=n d²,    h′=H/d²,    N′=K n² H².       (8)

This captures **all** exact switches preserving FG whose new root divides r. In particular, if `a=b+t i, G/b=F/a+t j`, then `H−h=4K i j`, allowing either sign. No descent of N is asserted.

**Proof.** The mod-t factors are units since `p∤t`. Thus X,Y are integral and `p(X+Y)=nr(4KXY−r²)` by the product. Hence H is integral. We have `d|Y`, and then `d²|H` by `pH=4KXY−r²`. This proves (8) and the packet equations. The new root is coprime to `x′` by construction and to K by `(r,K)=1` (OFFAXIS §1); any common prime of `r′,h′` would therefore divide both ends, impossible. If `H=h`, X,Y have the old sum and product, hence are x,y in some order, so `d=1`. The difference formula follows by expanding the two sums. Conversely a new exact splitting at the same product has the same squarefree K and `n′r′²=nr²`. If `r′|r`, its F′ is `−p mod t`, and taking `a=F/gcd(F,F′), b=F′/gcd(F,F′)` gives the desired pair with `b|G` and `a≡b mod t`. Exactness forces `gcd(X,r)=r/r′`. ∎

**Closed obstruction, not just first-step failure.** At the 58921 control of §5, take any chain of conic exchanges, changes of mark, and refactorizations preserving FG, recomputing the product after each operation. Allow arbitrary intermediate heights and even root increases on exact packets. Every move preserves K: for the product rule K is the squarefree kernel of `(FG−p²)/4`, and at fixed N it is that of N. In fact `(K,sqf(n))` is invariant in squarefree notation: a mark change fixes h and n by OFFAXIS §3; fixed product gives `n′/n=(r/r′)²`. At any p where no ES denominator is divisible by K, **neither root one nor any OFFAXIS (7) completion in either orientation at any descendant is possible**. Both integral slots at every stage contain `K=617`, whereas no denominator of any solution does. This does not exclude using the factors without retaining a slot: even a Type II exit is possible below.

## 5. Arithmetic controls (CERTIFIED, coverage below)

Replay from the repository root:

```sh
(ulimit -v 680000; timeout 65 uv run --offline --no-project python -B scripts/z126_trace.py)
```

* **753001, N=15603291.** Starting at the two unpaid packets of [CORNERS §4](../z125/CORNERS.md), both give `gcd(W₀,Y₃)=11`, `3|h`. This is the director’s escape, also [TWINS §1](TWINS.md). All four reduced-slot inventories miss. The switch is off that trace, not just a different mark. The two controls below are singletons.
* **58921, N=39806372.** Start at `(K,n,h,x,y,r)=(617,2,127,4,758,3)`, `F₀=311, G₀=11165543`, both prime. All the primes of `Z₀` are `2,3,127,311,379,617,11165543`. Among all **47** sorted ES triples, only 2 and 3 from that list divide any denominator. More strongly, **no negative-character prime of `Z_{−1} Z₀ Z₁` divides any denominator**. Thus even a level switch using an arbitrary old nonresidue factor somewhere in its output, with all remaining factors fresh, can fail.

  Nevertheless at `i=3`, `3|F_i` and `gcd(W_i,Y₃)=107`; at `i=−3` the gcd is 59. Using 107 gives `(14868,1590876,2603777911)`. Neither direction at smaller `|i|` passes this gcd test **with the extra simultaneous label requirement `3|hF_iG_i`**. This is not required by §1: without it, `59|x_{−2}=y_{−3}` already pays at inverse label 3 at `i=−2`, giving `(14980,883820,2603777911)`. The nonresidue exclusion is only for `|i|≤1`. Moreover 3 is in every `Z_i` here (at even indices `3|r_i`, at odd indices `3|F_i`); the dual additive labels 59 and 107 already pay by `A=1,B=3` at index zero. There is also a direct cross from actual opposite ends: at `i=−30`, `x_i,y_i≡407,402 mod 737`, hence `11|x_i, 67|y_i`. For `A=11,B=67` the least positive `−p mod 4AB` is 39 and `A+B=78`. Formula (3) gives Type II with `D=20`. This last example verifies a factor transfer, not a bound for finding an index.
* **261601.** Start at `(K,n,h,x,y,r)=(89,2,151,146,760,3)`. Both full reduced-slot tests miss, but `t=2136, F=2185·23, G=49·27791`. In (8) use `a=2185,b=49`, hence `i=1,j=13` in the difference formula. This gives `(X,Y)=(123,28551)`, `d=3`, `(x′,y′,h′,n′)=(41,9517,531,18)`. The root falls from three to one **while the trace increases**. The payment is `(65682,15246234,9084757360333)`. [TOUCH §6](../z123/TOUCH.md) uses the same p for a different `II₁` switch; this output is Type I.

The script verifies the two singleton claims by looping `r<p/(Kn)` and testing the sum/product discriminant at the fixed h (OFFAXIS §§1,3). For 261601 it enumerates all divisors at both slots and all matched cross factors. For 58921 it first checks the two transfers, then independently of those tests enumerates all least denominators `p/4<X≤3p/4` and positive divisors `T≤pX` of `(pX)²`, testing the two integral quotients from `(EY−pX)(EZ−pX)=(pX)²`, `E=4X−p`. It checks every accepted triple by multiplication. Opus B's second engine independently checked the singletons over all h, the 47 triples and absence of 617, the near nonresidue exclusion, the gcds and specified remote residues, the two 261601 misses and uniqueness at fixed product for `r′|3`. The four 753001 misses use CORNERS and B's independent direct checks; the TRACE script checks the two gcds, not those misses. No new range census.

## 6. Gap

The rule on a supplied triple is an integer computation: try equal-residue cross factors in §4 and move down in r when possible; alternatively expose a new kernel through §1. The latter can use an arbitrarily remote representative with **both** old slots too large for any solution. But minimal root and absence of old-slot completions alone give no control of which labels and primes appear early: even the singleton of least possible unpaid root has a programmable table **within the label window**; see the dual-label warning in §2. A sharper next test is to allow *all* indices of a supplied singleton: for a fixed label and its actual row factors, compute the simultaneous hitting phases of (2) modulo those prime powers, and ask whether all the negative factors needed for any ratio can be missed forever, including on the additive `A+pB` face. For a fixed label this is decidable: (2) is invertible modulo each prime, hence purely periodic, and each bank factor is polynomial in the state. The open part concerns arbitrary labels and primes. Arbitrarily long delay does not settle that question. Neither a guaranteed singleton launch nor any all-prime supply of a landing is proved here.

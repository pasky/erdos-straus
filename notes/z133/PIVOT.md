# PIVOT — changing slots on the long final progression

## §0

Result: At fixed p, two payment tests use the **same integer as the incoming root**. Both integral slots change under whole coverage; in (3) without coverage only the change of p-slot is asserted. On the whole last progression of [STABLE](STABLE.md) §9, the first test reduces to two polynomial equations linear in one variable per allocation of the old level, with only boundedly many candidate debts per allocation at fixed powers (§§2–3). In the second test, both labels must use large factors beyond the incoming level (§4), even though one can direct the progression through any one of a range of smaller chosen labels and absorb that label's credit into the debt (§5).

Label: PROVED relative to STABLE `dab8415db` §§1–4,8–9 with its §0 inputs for the incoming paths (that pin was not separately re-audited; [STABLE §0](STABLE.md) at `e18693398` records the earlier audits and the parameters used here are unchanged); elementary arithmetic, coefficient pigeonhole, Gauss's lemma and the elementary polynomial height inequality below for the cuts. Section 5 uses [CHARGE](../z129/CHARGE.md) §3 and separately the GRH prime-character estimate as in STABLE (Dirichlet GRH, external Lean checks reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; transfer not formalized). No effective onset or priority claim.

Scope: The cuts hold **after thinning levels** without changing STABLE's supply conclusions. They do not prove any progression pays or that every choice fails. They concern specific uses of the same integer, not every possible receiver; the factor credited in §5 is not the whole debt. No ES result.

Review: Independent hostile cross-lab [Opus](../../data/z133/xreview/REVIEW_PIVOT_OPUS.md) `0aab13543`, **ACCEPT-WITH-FIXES** at `b9ac8747e`. Hand check of §§0–5 line by line, STABLE §§1–4,8–9 interfaces and diff through `e18693398`, [RESTART](RESTART.md) §§0–1,5 interface at `5928746c6`, and CHARGE §3 including its proof. Replayed both §2 examples, §3.2 congruences (2,608 degree-(1,2) and 28,644 degree-(1,1) toy instances), and §5 algebra (3,244 instances). No reproof of STABLE or external inputs; no audit of RESTART §§2–4,6–7, the §1 comparisons, asymptotic-scale computation, priority or formalization. These fixes and the later RESTART pin below were not separately re-audited here.

Triage: BARRIER-SCOPED (§§2–4, reciprocal reuse), NULL (§5). At export cite `notes/z133/PIVOT.md` to distinguish the older notes.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The incoming path needs a negative letter at p and a split prime in class 3 mod 4, impossible at a unit square.|
|F2 numerator eight|The coefficient four enters the root swap, allocations and labels. Some receivers would pay even larger numerators; none is forced at 131,241 or elsewhere.|
|F3 composites|Primality in the launch, unit and character tests; no prediction at 4545.|
|F4 restricted|Neither ★, López nor a single-field hit is inferred at 409,2521,3361.|

All sampling, also near squares, fixes p. The sparse interpolation in §3 uses the progression itself, not just its density or a pointwise upper bound on the number of solutions. The new point against the tied-modulus barrier would have to be **existence** on the resulting list, or control of a fresh divisor in §4. Neither follows from sign rank. Sibling pins are provisional.

## 1. Interface

Take p sufficiently large prime in `{1,121,169,289,361,529} mod 840` and `L=log p`. At `0<k<p`, `k≡3 mod 4`, write `x=(p+k)/4`. A direct lift has positive integral data

    T=1 (I) or p (II),     k | T+4Gu²,     G|x,
    d=(u,x/G),     credit Gd,     debt u/d.

For `x=Gdv, u=d`, debt one, this reads `k h=v+(p/T)d` and gives denominators `x, pGdh, TGvh`. Multiply by v and use `4x≡p mod k` for the equivalence. We want the new credit divisible by the incoming debt, not necessarily by the incoming credit. Compare [FREESLOT](FREESLOT.md) §1 (`9a3c0b3cf`), [ROUTE](ROUTE.md) §§1,4 (`42246a4bc`), [RELABEL](RELABEL.md) §§1,4 (`dd0860926`) and [HOP](HOP.md) §§5–7 (`05aa09888`).

Use the parameters (15) of STABLE with `i=R−1`, and let

    q=k_i ∈ (K,2K],      K=K_i=p^κ,      X=X_R=K p^e,      e=e_R,
    Δ=100√e,     U=p^Δ,     D=⌈20/Δ⌉,     W=X/K.

Thus `e=e_i^12/(2·10^12)`, `e_i≥L^−.005`, `e_i≤a≤.1`, `.98a≤κ≤.1`, `L^−.032≤Δ≪κ^6` and `Δ<.001κ`. In particular `D≤L^.033`, `(2W)^D≤U^.003` for large p. Every prime of q exceeds `p^ρ`, `ρ=ρ_i≥L^−.032`. Products g of the prescribed distinct bank primes are odd squarefree and `g≤exp(L^.12)`. At the chosen final state `x_q=(p+q)/4` is odd and `g|x_q`. For either `α=1,p`, choose an allowed g and a root `0<r<q` as in STABLE. Before imposing the last optional divisibility, **every**

    X<b≤2X,    b≡r mod q,    q | N=1+α g b²                         (1)

is available. Indeed `G=x_q/g, u=gb, d=g, T=p/α` gives full credit `x_q` and exact debt b. With `j=N/q` the triple is

    x_q,    p j x_q,    (p/α)(x_q/g) j / b².

In particular every even b gives an unpaid triple since `(j,b)=1`. We can require `4|b`, with or without the original odd bank divisibility `B_i|b`; CRT leaves `≫ W/B_i` options since the bank is a unit at q. These are **not** unrestricted minima. The preceding debt and level are fixed already; no averaging is done on p or on fictitious uniformly distributed roots. In §§3–4 we quantify a deletion on q, not on the roots of a fixed surviving q. The independent small-label option in §5 replaces `B_i|b`.

## 2. Two tests before counting

Take `4|b`.

**II to I (`α=1`).** Ask for

    k | N=1+g b²,      k≡−p mod 4gb.                                 (2)

This works without any nesting or additional payment test. Indeed `k<p/4` by size. Take `G′=4g, u′=b/4`, `x′=(p+k)/4=gbv`. Then `1+4G′(u′)²=N`, so the type I lift has debt one and credit `gb`. Also `x′≠x_q` by parity. Its third denominator `4g v h` exceeds p by `h≥p b/(4k)` and `v>p/(4g b)`; it is prime to p by `kh≡v mod p` and `gv<p`. Four times its p-slot divided by p is `p N/k+1`, whereas the old value is `p N/q+N`. Equality forces `p|N−1`, impossible. Thus neither integral slot is retained. Among type I payments representing **exactly** `1+4G′(u′)²=N` and covering b, (2) is necessary as well: `G′=g s²`, `u′=b/(2s)`, credit `g b s/2` forces s even. Here we used that g is squarefree and odd.

**I to II (`α=p`).** Ask for

    m n = N=1+p g b²,      m≡−1 mod 2gb.                              (3)

Then n has the same residue; write `m=2gba−1, n=2gbv−1`. This gives

    p=4gav−k,      k=2(a+v)/b,       h=b/2.

Here k is positive integral, `3 mod 4`, and `<p` since `k/(4gav)≤1/(gb)`. This is the classical Type II test with coefficient g and quotient h. It pays without a coverage assumption. In the displayed orientation it covers b precisely if `2b²|m+1`, since the credit is `ga`. In this case `x′=gav` differs from `x_q` by parity. Its p-slots are `p(m+1)/4,p(n+1)/4`; four times the old p-slot divided by p is `p N/q+N>N+1`. The other orientation may also be tested; the same reasoning applies to it. Do not require that both orientations cover b. If neither covers b, the p-slot still changes but parity need not separate `x′` from `x_q`; we do not exclude `k=q` in that case.

**Small arithmetic checks** (identities only, not STABLE states: q in the first example is not rough and `x_q=35316` in the second is even, so the latter does not illustrate parity separation). In (2) take `(p,q,g,b,k)=(231169,27,23,68,303)`, with `N=106353`; the old integral slots `57799,52630306565109` change to the new triple `57868,4689281658520,44149880`. One allocation of q is `(s₁,s₂)=(3,9)` between k and `N/k`; in fact `27|N/k`. In (3) take `(p,q,g,b,m)=(141241,23,1,32,2047)`, `N=144630785`, `a=32`, `k=71`; the new triple is `35328,72315392,2494881024`. Direct substitution suffices, not a census.

## 3. Sparse interpolation on the actual progression

**Theorem.** Outside `≤K/U^.08` rough levels q as above, simultaneously in both α, every allowed g, every root r and every `s|q`, take `(φ,σ)=(p,1)` or `(1,p)`. The set of b in (1) with

    b | φ+σ s y,             1≤y≤K/U                                (4)

has at most `2D` elements. More precisely `t=(b−r)/q` is a root of a single nonzero polynomial of degree `≤2D` constructed before testing any b, for each fixed request. For example `s=1,φ=p` applies to **any** new direct level `y≤K/U` with whole coverage of b, before its lift conditions. This latter use is only local: at the level of deleting q for a smaller direct level, an ordinary reciprocal estimate over all b can already do better.

**Application to (2), even relaxing to `b|p+k`.** Allocate q between k and `N/k`: write

    k=s₁ y₁,        N/k=s₂ y₂,      s₁ s₂=q,      y₁ y₂=N/q.

Such an allocation exists prime by prime, without coprimality. Since `N=1+g b²`, the smaller y is `≤√(N/q)≤K/U`. Now `b|p+k` implies both `b|p+s₁y₁` and `b|1+p s₂ y₂`, using `N≡1 mod b`. Thus `≤4D τ(q)` candidate b suffice for **all** such divisors on this entire progression. At fixed a and fixed R these bounds are constants, since q is rough. In the uniform version the candidate count is `≤exp(L^.04)`, compared with `≫W/B_i` choices even with the two divisibilities in §1. To test (2) one can recover each small y uniquely from (4) and its interval, since `(b,pq)=1` and `K/U<b`; still check all the exact conditions. This is not a conclusion about (3), whose `N/q` is much larger.

### 3.1. Two simultaneous linear relations

Fix one request. Put `t₀=−r/q`. Find integer polynomials A,B of degree at most D with

    φ A(t₀) = σ s B(t₀),
    H(A)≤U^.98,        H(B)≤K/U^.02,                                (5)

where H is the maximum absolute coefficient. For every b,y as in (4),

    A(t)y+B(t)=0.                                                    (6)

Indeed `t≡t₀ mod b`, and division by `σs` is legal modulo b. Hence the left side vanishes modulo b. Explicitly `|yA(t)+B(t)|≤2(D+1)K U^−.017<b` by `|t|≤2W`, `(2W)^D≤U^.003` and the height bounds.

There are at least `U^{.88(D+1)}` distinct pairs in (5). Allow nonnegative coefficients up to the displayed heights and collect the integer values `q^D(φ A(t₀)−σ s B(t₀))`. There are `O((D+1)2^D K^{D+1}p K)≤K^{D+1}p^1.2` possible values since `q≤2K, |t₀|<1, s≤2K, K≤p^.1, 2^D(D+1)=p^{o(1)}`. The number of input pairs is at least `(K U^.96)^{D+1}`. Subtract a fixed representative in the largest fibre and use `Δ(D+1)≥20` for the asserted lower bound.

If two such pairs have `A₁B₂−A₂B₁` not identically zero, (6) proves the theorem. Otherwise every nonzero pair is a polynomial multiple of a single relatively prime integer pair A₀,B₀ (coprime over the rationals, with joint content one). The multipliers S are integral by Gauss's lemma. Both components are nonzero: a nonzero polynomial of height `<q` cannot vanish at the reduced fraction `−r/q`, by the rational root test. Thus also `(A₀,B₀)` satisfies the first equality of (5).

For integer polynomials `F=J S` of degree at most D, `H(J)H(S)≤2^D√(D+1)H(F)`: the product of the leading coefficient in absolute value and the factors `max(1,|root|)` is multiplicative, dominates each coefficient up to `2^{deg}` by expansion and is bounded above by the circle root-mean-square by Jensen and Parseval. Hence if

    H(A₀)>U^.12       or       H(B₀)>K/U^.88,

we would have `H(S)≤U^.865` for large p, leaving fewer than `U^{.88(D+1)}` pairs. We may therefore assume

    H(A₀)≤U^.12,             H(B₀)≤K/U^.88.                          (7)

### 3.2. Removing the proportional graphs

Write `h=deg A₀, j=deg B₀` and a,c for their respective nonzero leading coefficients. Use `1+αg r²≡0 mod q` for this deletion. Every nonzero integer of size `≤p^{10}` has at most `2^{10/ρ}≤exp(L^.04)` divisors rough through `p^ρ`, by counting prime factors with multiplicity. This is important even when e shrinks. All the divisor counts below have this qualification.

* `h>j` is impossible: multiply the equality in (5) for the primitive pair by `q^h` and reduce modulo q, giving `q|a`.
* `h=j` gives `q|φ a−σ s c`. The dividend is nonzero since one of φ,σ is p and `0<|a|,|s c|<p`. Also `s|a`. Thus for given a,c there are only `exp(O(L^.04))` choices for s and then q.
* `j>h` gives `q|s c`. Write `q=s f`, `c=f C`. After multiplication by `q^{j−1}`, the leading term on the right becomes `σ C(−r)^j`. Reduction modulo s gives `s|C` if `j>h+1`, contradicting `q∤c`. For `j=h+1` it gives `s|φ a+σ r C`, whence

      s | αg φ² a²+σ² C².

  For fixed a,c choose the rough divisor f of c and then the rough divisor s of this **positive** integer. This again leaves `exp(O(L^.04))` choices, without summing over the other coefficients or the roots r.

The cost from (7) for a,c is `O(K/U^.76)`. Summing the divisor losses, both requests, both α and even all `g≤exp(L^.12)` proves the stated exceptional bound. In particular there is no assumption of uniform distribution of the chosen root within its class. ∎

## 4. Inverse branch: two large residuals

Set `Z=exp(L^.3)`. Off `≤K/√Z` further rough q, simultaneously for all these g and b, take **any** factorization in (3). For any allocation `m=s₁ y₁, n=s₂ y₂, s₁s₂=q` one must have

    y₁,y₂ > K/Z,       and if either orientation covers b,
    y₁,y₂ > K²/Z.                                                    (8)

This applies even to the allocations maximizing overlap with q on either chosen side. If desired, exclude at most `ω(q)(1+2W/p^ρ)` further values of b per progression to have `(N/q,q)=1`: for each prime `l|q`, lifting a fixed root through one further power gives one class of t modulo l.

**Proof.** In both labels `b|m+1,n+1` means divisibility of each. For whole coverage both are divisible by `b²` after adding one, since `N≡1 mod b²` and `2b²|m+1` or `2b²|n+1`. Write j for 1 or 2 accordingly. If `y₁≤K^j/Z`, then

    1≤u=(m+1)/b^j ≤ 3K/(Z s₂),     s₁ | u²+pg    (j=1),
                                     s₁ | u+pg     (j=2).

These follow by `u b^j≡1 mod s₁` and `s₁|N`. Sum over s₂ and then u, costing `O(K L/Z)` by the harmonic sum; each g,u leaves `≤exp(L^.04)` choices of s₁ as in §3.2. The other label is identical. This proves (8). ∎

**Compatibility with the actual paths.** Both §3 and §4 delete q, not just individual histories. At the final state in STABLE §9 each q has `≤exp(L^.04)` possible states by roughness of `x_q/B_i`. Relative to `K/B_i`, the loss is at most

    B_i exp(L^.04) (U^−.08+Z^−.5) = o(exp(−L^.2))

by `log B_i≤L^.12`. Thus one can impose all these exclusions on **every** retained final state, by adding the deletion before STABLE's backward induction (§§4,9 there; `n_i≤L^.11`). This does not change the stated branching and launch lower bounds, or the choice of α,g,r at the selected q. In particular [RESTART §5](RESTART.md) (`23162f920`) can use this thinning on its subsequent STABLE §9 power-branch continuation: the normalized index-zero deletion remains `U₀≤exp(−.5n₀)`. The preceding tall lifts and the reset through `k(c)` are on different scales, outside (1); these cuts do not apply to them. In particular (8) does not exclude taking two large fresh divisors. Nor does an upper bound on each progression give a lower bound over the surviving levels.

## 5. Directing the debt after a smaller receiver

Here is a different use of the inverse branch (`α=p`, incoming Type I at q), keeping an actual label of the payment integer `N=1+p g b²` but releasing whole coverage. Fix q,g,r **first** as in (1), and put `Y₀=min(W,p^(ρ/2))`. After this choose any

    3≤m≤Y₀^.2,    m≡−1 mod 4g,      m|4pg+w²,     1≤w<m,
    H=(m+1)/4,    d=H/g.                                             (9)

We can force `m|N` and the transfer

    (x_q,b)   →    (H,w)                                              (10)

in (credit, debt), **at an unrestricted minimum** on the right. Moreover we can force `H|b` with the complementary factor `b/H` in any prescribed class modulo `J≤Y₀^.1` coprime to `4m` (meaning `(J,4m)=1`). Indeed require

    b=H u,       b≡r mod q,        b w≡2 mod m,       u≡0 mod 4,
    u in the requested class mod J.

The moduli for u are coprime by roughness, `(w,m)=(H,m)=1` and the J condition. This leaves `≫ W/(HmJ)≫W^.5` choices in (1). The root condition gives `m|N` and also realizes the reciprocal multiplier `w≡2/b mod m` exactly.

Take `k′=(p+4g d² w²)/m`, coefficient g and root `d w` in II. As `4H≡1 mod m`, the level is integral. It is direct by size and the mod 4 condition, with `x′=H V`, `mV=p+d w²`. Thus `(w,V)=1`, giving exact credit and debt. For `w>1` apply CHARGE §3 (2) with `R=g d² w²≤m⁴, x′/k′≤m`: the larger cost is `O(m^14)=o(k′)` since `m≤W^.2`. At `w=1` it already pays. The direct denominator changes by `k′≫p/m≫q`; the p-slot changes by size since the new one is `pH`. At payment the other p-slot is `p g V≤p x′`, smaller than `p j x_q` from (1).

For example one may take prime m in `(Y₀^.1,2Y₀^.1]` as in (9) at every selected q,g: project the unit progression `−1 mod 4g` and `(−pg/m)=1` using the GRH prime-character estimate. At scale Y the log-weighted main term `Y/(2φ(4g))` dominates `O(√Y L²)` since g is `≤exp(L^.12)` and `log Y₀≥L^.93`. The sign twist is nonprincipal by ramification at p. The choices in (9) are not restricted to primes. This is a power-factor **partial** transfer for fixed parameters, not a better coverage fraction than HOP §7. The small label m is an actual divisor but is too small to be the label of (3). The endpoint `w=1` in (10) would require `m|1+4pg` with `m≡−1 mod 4g`; varying b after m cannot force it. Thus the reciprocal pivot supplies neither that small-label payment nor the large-label hit (3), nor any positive count on §3's candidate list.

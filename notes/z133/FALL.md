# FALL — what must grow if the debt goes below log p

## §0

Result: At infinitely many soluble hard primes, **every** direct lift of debt through `(log p)^α`, `0<α<1`, misses all seven short periods in §1 through `exp((log p)^κ)`, `α+4κ<1`. At these same primes, for both BACKBANK tests and the small shifts of §2, even allowing unlimited copies of every prime through `exp((log p)^ρ)` and one opaque cofactor does not supply the negative sign, `α+ρ<1`. Yet on the standard branch at every `b=4gz≤(log p)^α` with g squarefree and `4|z`, we can give a **one-prime** bank just above the exclusion range in the construction and a strict path of unrestricted minimum debts `H→b→1` using that very prime. The second slot is retained on the last move, the preceding credit usually not.

Label: PROVED rel. quadratic reciprocity, CRT, elementary divisor estimates, Mertens, PNT, Siegel–Walfisz, Linnik, Elsholtz–Tao Prop. 1.4 in the dyadic form used in [z78 WILD_ES](../z78/WILD_ES.md) §6.2, [z129 CHARGE](../z129/CHARGE.md) §3 (elementary lock), [z79 WILD_ES](../z79/WILD_ES.md) §§8–9 (in particular its prefix-digit energy, adaptive square digits and clean-scale prime transfer, rel. Landau–Page, zero-free region, Montgomery density and smoothed explicit formula, with the qualifications on sources there). No GRH or Dickson. No effective onset or priority claim.

Scope: A **method obstruction at selected soluble primes**, not a lower bound for the minimum over levels (that minimum is one on these examples). For the paths we plant the endpoint congruence, not infer one from a short debt. The periods are specified tests, not the height of every possible search. The support cutoff in §2 bounds individual prime factors, not the product. It does not apply to a bank with arbitrary large prime factors. No payment forced at a prescribed prime; no ES or exceptional-set conclusion.

Review: none.

Triage: BARRIER-SCOPED (short periods at growing debt; small-support versions of the terminal tests).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No unit square in the seven lists, by §1. The planted negative prime of §2 needs a nonsquare input.|
|F2 numerator eight|The dyadic adjustment `4|j,z` gives the credit exactly for numerator four. No assertion for eight at 131,241 or elsewhere.|
|F3 composites|Only primes; both the locks and signs use p prime. No assertion at 4545.|
|F4 restricted|A planted payment at soluble primes. No restricted prediction at 409,2521,3361.|

Pointwise tests first; only the **counterexamples to a method** and their accompanying positive controls are obtained by varying p. No prescribed-p inference from that variation, also near squares. The short-label cutoff is not just the primorial sign obstruction at `o(log p)` of [z129 SIGN](../z129/SIGN.md) §5: it is superpolylogarithmic even while the allowed debts grow as any fixed power below one of `log p`. The `1/4` limit as α decreases to zero does not improve the seven-period exponent at debt one. The support result has different quantifiers from [z132 FORCE](../z132/FORCE.md) §4; it does not reach a fixed multiple of the least nonresidue.

## 1. Seven periods for a lift, not necessarily a payment

At a prime `p≡1 (840)` and a direct `k≡3 (4)`, `0<k<p`, write

    x=(p+k)/4=G a b,     u=a h,     (b,h)=1,
    k | T+4Gu²,     T=1 (I) or p (II).

Thus `a=(u,x/G)`; the credit is `Ga` and debt h, with no restriction on G. Here **b is local to this section and §3**, not the arriving debt of §2. Multiplying by b gives `k|b+p a h²` in I and `k|b+a h²` in II, since `(k,px)=1`. Define

    I:    k λ=b+p a h²,    n k=1+4Ga² h²,    n b=λ+a h²,   4Gaλ=n p+1,
    II:   k λ=b+a h²,      n k=p+4Ga² h²,    n=4Gaλ−1.

These identities follow by substitution. In either case `(k,h)=1`, `(λ,h)=1`. Use **every applicable row** for the type, with positive integral parameters. Each split congruence in the table is one atom, i.e. one class of units of the indicated modulus m (split I3 into its separate roots). Use `k≡3 mod 4` where k is a parameter. Require the coprimalities already noted where the variables occur, including `(k,4Gab)=1` on the factors in a row. A genuine lift gives all its atoms when `m<p`.

|row|m|test|
|---|---|---|
|I1|`4Ga`|`p≡−k (m)`, `k∣1+4Ga²h²`|
|I2|`4abk`|`p≡−k (4ab)`, `p a h²≡−b (k)`|
|I3|`4Gbk`|`p≡−k (4Gb)`, `p² h²≡−4G b² (k)`|
|I4|`4aλ`|`p n≡−1 (m)`, `n∣λ+a h²`|
|II1|`4ab`|`p≡−k (m)`, `k∣b+a h²`|
|II2|`n=4Gaλ−1`|`p≡−4Ga²h² (n)`|
|II3|`4Ga k`|`p≡−4Ga²h²−k (m)`|

In particular I3 follows by multiplying the second congruence in I2 by p and using `p≡4Gab (k)`. These are **necessary** tests; no converse is needed. The parameters at `h=1` correspond to [z78 WILD_ES](../z78/WILD_ES.md) §6 (in I, its `a,c,d,e,f` are `a,b,G,n,k` here; in II, `a,b,c,d,e,f` are `a,b,λ,G,k,n`).

**Square safety.** For odd `r≡3 mod 4`, if `−r` is a unit square modulo `4D` then `(s/r)=1` for every prime `s|D`: reciprocity, and `r≡7 mod 8` when `2|D`. Symbols with composite bottom argument are Jacobi. A unit square p in I1 or I3 would give `(G/k)=1` but their divisibility or second congruence gives `−1`. In II3 use `p≡−k (4Ga)` and the square condition on p at k for the same contradiction. In I2 and II1 we would have `(ab/k)=1` but the congruence at k gives `−1` (use that p is square there in I2). In I4, `−n` would be a unit square modulo `4aλ`, so `n≡3 mod 4` and `(aλ/n)=1`, impossible since `n|λ+a h²`. In II2, `(G/n)=1` since `n≡−1 (4G)`, again excluding square p at n.

## 2. Simultaneous exclusions and an accepting one-prime label

**Theorem.** Fix `0<α<1`, `0<4κ<1−α`, `0<ρ<1−α`. There are arbitrarily large X and `X^{1−o(1)}` primes `X<p<2X`, `p≡1 (840)`, with the following simultaneous properties. Use `L=log p`, `R=L^α`. The thresholds can be taken as `T=exp(L^{κ+o(1)})`, `F=exp(L^{ρ+o(1)})` with **at least** the indicated powers in the exponents when `ρ≥κ`. For `ρ<κ` use `ρ=κ` for the whole statement. In all cases this gives the exclusions through the requested bounds. The choice of thresholds is common on the dyad.

1. Every direct lift in either type with `h≤R` has **every** §1 period of its type `>T`. In particular no Type II complementary label `n≤T` is available, no matter how large the multipliers allowed inside n. Every such Type I lift has credit `>T/4`.
2. With `χ=(·/p)`, all primes through R have positive sign. For **all** positive `A,B,s,t` with `ABst≤R`, put

       N=A s² p+B t².

   All prime divisors `q≤F` of N have `χ(q)=1`, and each `q>F` divides N to exponent at most one. Since `χ(N)=χ(B)=1`, any negative divisor would require **two distinct** negative primes above F in N. Even the whole group generated by the small prime factors and the remaining cofactor as a single number has only positive sign.
3. For every `b=4gz≤R` with g squarefree and `4|z`, there is a prime `F<n≤2F`, `n≡−1 mod 4b`, `n|p+4gz²`. In particular the set in 2 does not force the entire shift to be positive prime by prime. These are simultaneous at the very same p, not separate examples for different b.

For clarity, the following transfers are **pointwise arithmetic**, independent of how the hypotheses are supplied.

**First loss for a descent.** In §1 notation every Type II complementary n has `χ(n)=−1` when `h≤R`: use `p≡−4Ga²h² (n)`, `(G/n)=1`, reciprocity and `p∤n`. Moreover `n|h²+4G p λ²` by `4Gaλ≡1 (n)`. Thus if `4Gλ h≤R`, **n must contain a prime above F**, not just have product above T, by 2. In particular at the λ=1 landing of [z132 CUT](../z132/CUT.md) (2), any product of any number of small primes will fail at this smaller scale even if no prior debt is to be credited. For unrestricted G and λ, 1 still excludes all `n≤T`. Switching to I requires credit above `T/4`. Switching to small direct k requires inspecting large factors inside x, as follows.

**Backwards bank tests.** On the standard `b=4gz≤R`, `N=p+4gz²`, no positive divisor m of N made from the factors in 2 and the single whole residual cofactor can be `−1` or `−p mod b`. Indeed m must be a unit at `4g`. At each odd prime `q|m` we have `χ(q)=(−g/q)` by `p≡−4gz² (q)` and reciprocity. The character `(−4g/·)` on units modulo `4g` takes value `−1` on both `−1,−p` since `χ(g)=1`. The same reasoning excludes even arbitrary products and quotients of the unit generators; if a generator is a nonunit, a genuine divisor in a unit class cannot use it. Also if `4gy≤R`, `r|4gp+y²` and `r≡−1 mod 16g y²` as in the RELABEL test, `χ(r)=(−4g/r)=−1`; 2 excludes the identical support recipe there. For `g=y` and the cancelled test `r|4p+y`, `r≡−1 mod 16y`, the same argument works already at `4y≤R`.

On the second branch take `b=2gz≤R`, `g≡3 mod 4`, z odd, `k=gz²`, `x=(p+k)/4` (g need not be prime). For **each** prime `q|x`, `(q/k)=χ(q)` since `p≡−k (q)` at odd q and if x is even then `k≡7 mod 8`. We have `(p/k)=χ(k)=1`, so neither `−1` nor `−p mod k` can be reached by even unrestricted signed products of the `q≤F` in x and the whole remaining cofactor. This includes all odd bank primes through F of `b²+4pg=16gx` coprime to g. More generally, at **any** `k=B t²≡3 mod 4` with `B t≤R`, every lift, at any debt, needs negative primes `>F` in **both** G and `x/G`: take symbols in `k|T+4Gu²` and use `(x/k)=1`. They are distinct by 2. At the second-branch k even unrestricted payment cannot literally credit b in full, since `(x,k)=1` and `g|b`.

**Payment and old lock on the standard branch.** Suppose `g,z,b,n` satisfy 3, or just `n>1`, `n≡−1 (4b)`, `n|p+4gz²` with the same `b,g,z`, and `n=p^{o(1)}`; primality of n is not needed here. Set

    j=(n+1)/b,    H=(n+1)/4=gz j,    4|j.

For the unpaid lift at label n take

    k₁=(p+4H² b²/g)/n,    x₁=H V₁,   n V₁=p+(H/g)b²,
    G=g,    u=(H/g)b,     (credit,debt)=(H,b).

Indeed `n|4gp+b²` and `4H≡1 (n)` give integrality. The gcd follows by `(b,V₁)=1`. This is a §1 Type II lift; the `b` of this section plays **h** there. The CHARGE §3 lock applies since `k₁=p^{1−o(1)}`, `x₁/k₁,Gu²,b=p^o(1)`, g squarefree and `b>1`. Thus b is the unrestricted minimum over both types at that direct level, and this x₁ has no integral completion. At the paid level take

    k₂=(p+4gz²)/n,    x₂=gz V,   nV=pj+z,    k₂j=V+z.

Both k's are direct: integral, `3 mod 4`, in `(0,p)` for large p. The identities follow by `n+1=4gzj`; in particular `4|V`. Use the **nonsquarefree** coefficient

    G′=16g,    u′=z/4,    x₂/G′=(z/4)(V/4).

Then `p+4G′u′²=n k₂`, credit `G′u′=b`, debt one, quotient `j/4`. It pays the whole old debt, releasing part of the old credit whenever `H>b`, and retains the old second denominator `pH` (the II identity in [z131 SMALL](../z131/SMALL.md) §1 with λ=1 at the unpaid lift). Explicitly

    4/p = 1/(gzV) + 1/(pH) + 1/(p g V j).

For the strict chain require `H>b` as in 3. We can also precede it by a distinct opening lock with credit 1 and debt H: choose a prime `t₀>n`, `t₀=p^o(1)`, `t₀≡3 (8)`, `t₀≡1` modulo the odd part of H, `t₀|p+4H²`. We impose this in §4. Then `k₀=(p+4H²)/t₀` is direct, `t₀ x₀=p(t₀+1)/4+H²`, `(x₀,H)=1` and CHARGE §3 with `G=1,u=H` gives exact minimum H. Thus `(1,H)→(H,b)→(b,1)`. Compare [z131 SMALL](../z131/SMALL.md) §3 (7), the second position, and [z132 HINGE](../z132/HINGE.md) §6: we retain the same second slot, **not** nested credits. The added condition on the standard `−1 mod b` test is only one residue modulo four on j when `4|z`. But the `−1 mod b` hit already suffices for ES; the path does not supply it.

**Small controls (EVIDENCE).** Trial division, looping over `3≤k<p` in the direct class, `G|x`, `a|x/G`, `1≤h≤12`, `(b,h)=1`, and both T in §1 at the primes from `409,2521,3361,8401,15121,30241` gave 1,193 I and 1,582 II lifts, checking the chart algebra (not an asymptotic test). For §2 the four rows `(p,g,z,n)=(106874881,1,4,127),(1077079921,2,8,1279),(967942081,3,12,1151),(1899188761,7,4,2239)` check both level identities and the payment, **not** the old lock or the exclusions. Inline Python integer arithmetic; no certification claim.

## 3. Cost of the small periods with all debts through R

Use a large real parameter W and auxiliary choices

    R₀=W^a,     T=exp(W^c),    F=exp(W^r),   0<c<r,
    a+4c<1,     a+r<1,         l=log T.

Here also allow `r=c` with `F=T`. For now these are fixed positive exponents; we adjust the scales at the end. In the first sieve include every §1 atom with `m≤T`, `h≤R₀`. Also include at each prime `R₀<q≤T` the residues `p≡−B t²/(A s²) (q)` which are nonsquares, over `ABst≤R₀`. These are unit atoms, safe at squares; by the ordered divisor sum they add at most `O(R₀ log³(2R₀))` per such prime. Denote the multiplicity at m by `N_m`, counting repeated atoms. We claim

    ∑_{m≤T} N_m/m ≤ R₀ l^{3+o(1)},      ∑_{m≤T} (N_m/R₀)²/m ≤ l^{O(1)}.       (1)

The extra prime atoms cost `O(R₀ log³(2R₀) log l)` in the first sum and are harmless in the second. For §1, fix h unless otherwise indicated. The triple rows I2, II3 give at most `τ₃(m/4)` each, II2 at most `τ₃((m+1)/4)`. Their first and all fixed higher harmonic moments are as required by divisor sums (shift by one costs a constant). In I3 multiply the triple count by at most `2^{ω(k)}` for higher moments, still harmless. Squaring a sum over h costs at most `R₀` times the sum of squares.

For the I3 first moment the number of roots at k, coprime to `2Gbh`, is `∏_{q|k}(1+χ_G(q))`, `χ_G(n)=(−4G/n)`. For `σ=1+1/l` the sum of root counts divided by k through T is `≪ ζ(σ)L(σ,χ_G)` by the Euler products (zero out primes dividing `2Gbh`, or drop the extra coprimalities away from `2G`). On `D≤G<2D`, `∑_G L(σ,χ_G)≪D`: truncate at D at error `O(1)` per G by periodicity modulo `4G` of a nonprincipal character and partial summation; odd squares cost `O(D)` and for odd nonsquares `v≤D` use `|∑_G χ_G(v)|≤v` by periodicity in G. Even v contribute zero. Sum harmonically over G and b to get `O(l³)`.

In I4, II1 one needs divisor counts `τ(y+a₁h²)` with `(y,h)=1`, writing `a₁` for §1's a, `y=λ` or b respectively. Sum on dyadic blocks in `a₁,y`, larger scale M. At `M≤R₀²`, the trivial divisor bound gives `l^{o(1)}` since `R₀=l^{a/c}`. For `M>R₀²` the expression is `O(M²)` and linear in the larger variable, with at most one root modulo any integer (if varying `a₁`, use `(y,h)=1`). Pair divisors at the square root to bound the mean by `O(log(3M))`. Every fixed higher moment is polylogarithmic as well: for a positive value `P≪M²` split its prime factors into a bounded number of singles above M and greedy blocks of product at most M, with adjacent blocks having joint product above M. Thus `τ(P)^j≪_j ∑_{d|P,d≤M} τ(d)^{C_j}` by taking the largest divisor function of a block; summing the residue counts costs `O_j(M log^{O_j(1)}(3M))`. Harmonic weighting and summation over the `O(l²)` blocks suffice. For the second moment in m, Cauchy over factorizations of `m/4` and then Cauchy in the harmonic pair measure absorb the extra divisor count `τ(m/4)` using the fourth moment of the displayed polynomial divisor count.

For I1, the **first** moment must not pay a full extra log for the growing debt. Combine `u=a₁ h` before taking the divisor mean:

    ∑_{G,a₁≤T, h≤R₀} τ(4G a₁²h²+1)/(G a₁)
        ≤ R₀ ∑_{G≤T, u≤T R₀} d₀(u) τ(4Gu²+1)/(G u),
    d₀(u)=#{h≤R₀:h|u}.

For each fixed j, `∑_{u≤T R₀} d₀(u)^j/u ≤ l^{1+o(1)}` by Euler products: extra divisor weights are only on primes `≤R₀`. The unweighted polynomial divisor sum in the pair measure is `O(l³)` by the dyadic mean in [z78 WILD_ES](../z78/WILD_ES.md) §6.2 (ET Prop. 1.4), and all fixed powers cost `l^{O_j(1)}` by its greedy-block proof (in the larger variable at most two roots per prime power). Interpolate by Hölder on `τ^{1−ε},τ^ε,d₀` with exponents `1/(1−ε),2/ε,2/ε` for arbitrarily small fixed ε. This gives `l^{3+o(1)}` after taking the limsup of the exponent. The same combination `u=a₁ h` with crude powers handles the second moment: Cauchy over h and factorizations contributes `R₀ τ(Ga₁)` before summing the squared polynomial term; replace `τ(Ga₁)` by `τ(Gu)`, and use higher moments as above. This proves (1).

## 4. Combining short periods with a longer prime-factor exclusion

**Small coordinates.** Use [z79 WILD_ES](../z79/WILD_ES.md) §§9.1–2 on the first sieve with the following parameters and budget check. Write `Y=l^K`, `β=1+1/log l`, `η=(3/4)log β`, `m_Y` the Y-smooth part and

    w_m=N_m β^{ω(m)} 2^{ω(m_Y)} m/φ(m).

We have `∑ w_m (1+log m_Y)/m ≤ R₀ l^{3+o(1)}` and `∑ w_m² τ(m)ω(m)/m ≤ l^{C₀}` for some fixed C₀ independent of K. For the latter use (1) with a higher fixed moment in place of 2 (same proofs with higher powers), `R₀=l^{a/c}`, bound all prime weights by fixed divisor powers, and use Cauchy. For the former interpolate exactly as for `d₀` in §3 on `N_m/R₀`, with weight `β^{ω(m)} 2^{ω(m_Y)} (m/φ(m))(1+log m_Y)`. Its fixed harmonic moments are `≤l^{1+o(1)}` by Mertens, since above Y the prime weight to any fixed power is `1+O(1/log l)` and below Y the Euler product for the extra powers costs only powers of `log Y`; use `log m_Y≤τ(m_Y) log Y`. Fix `K>C₀+10+a/c`.

Start with `1 (840)` and additionally **preload** the first digit as a uniform unit square at every prime `7<q≤R₀`. Continue as in §9.1 there, stepping any prime `q≤Y` of current live load `>η` by one digit, square for previously unstarted odd primes, otherwise uniform. Load is the sum of `β^{s(E)}P(E)` over events E with q still free, using conditional uniform unit probability after the fixed digits, and `s(E)` the number of still constrained primes. The preload costs `O(R₀)` log modulus by Chebyshev and uses only primes `≤Y`. All conditional drift bounds there include these steps: a first square digit costs at most a factor two per event, charged to the `2^{ω(m_Y)}`. Fully fixed events are false by §1. The expected terminal mass S (sum over all live events) and expected log modulus after stepping are bounded in total by `O(R₀)+O(η^{−1}∑ w_m(1+log m_Y)/m)`. The paired drift and regrouping in §9.1 bound the sum of expected squared loads at primes above Y by `O((1+l)l^{C₀}/Y)=o(η²)`. Thus there is a fixed fibre of modulus Q with all loads `≤η` and

    log Q+S ≤ R₀ l^{3+o(1)}.

On the uniform residual fibre let A denote the small-sieve avoidance indicator. Its mean `δ≥exp(−4S/3)` by the weighted local lemma there. There are `<T²` atoms by (1). The digit-energy minorant `A₋` of §9.2 there has `𝔼(A−A₋)≤δ/100`, and level D with `log D≪ l(l+S)≤W^{a+4c+o(1)}=o(W)`. We also need a **majorant** at the same level. In that proof `I_i` are the atom indicators in order, and `u_j` is the truncation of `G_j=∏_{i<j}(1−I_i)` on `I_j=1`. Put

    A₊=(1−∑_j I_j u_j)².

This equals one on avoidance and is nonnegative. Off avoidance `∑ I_j G_j=1`; the extra mean is at most `n₀ ∑_j P(I_j) 2^{−τ/(2l)}≤δ/100` by the identical conditional truncation estimate (τ the cutoff there, `n₀<T²` the number of live atoms). Its level is no larger. Both polynomials use only primes through T. If there are no live atoms, take both equal to one.

**Large independent primes.** At `T<q≤F`, exclude the same nonsquare shift residues as in §3. They are on independent prime coordinates disjoint from the previous test. The event per q has probability `≤O(R₀ log³(2R₀))/(q−1)=o(1)` uniformly. The sum Λ of these probabilities is `O(R₀ log⁴ W)` by Mertens. Let B be their joint avoidance indicator; its mean is at least `exp(−2Λ)`. Take `B₊, B₋` the upper and lower Bonferroni polynomials through an even `J≥100(Λ+1)` and `J+1`, choosing the least such J. Their mean difference is at most `Λ^{J+1}/(J+1)!≤𝔼B/100` by independence. Their levels are at most `F^{J+1}` with log `≤W^{a+r+o(1)}=o(W)`. Use

    A₋ B₊ − A₊(B₊−B₋)    ≤    A B    ≤    A₊ B₊.                      (2)

Indeed `B₊≥0`, `B₊−B₋≥0`. By independence the means of the outer polynomials are at least `.95 δ 𝔼B` on the left and at most `1.05 δ 𝔼B` on the right, and their absolute first moments are at most `1.1 δ 𝔼B` (use the pointwise minorization and the mean difference). This split avoids paying the largest conductor log on the full small-period mass.

**Terminal primes.** For each `b=4gz≤R₀` from 3 prescribe a separate prime `F<n≤2F` with `n≡−1 mod 4b`. This is possible by Siegel–Walfisz since the moduli are bounded by a fixed power of `log F`, and we need only `O(R₀ log(2R₀))` distinct primes. Set `p≡−4gz² mod n`. For every such n prescribe a distinct `t₀` as at the end of §2: require `t₀≡3 (8)` and `t₀≡1` modulo the odd part of H. To ensure separate primes above `2F`, take an auxiliary prime `5F<r₀<10F` and also require `t₀≡−i mod r₀` for distinct positive indices `i≪R₀ log(2R₀)`. Linnik supplies such primes with `log t₀≪log F`. Set `p≡−4H² mod t₀`. At each imposed prime q among these n and `t₀`, fix the next digit to avoid `q²|A s²p+B t²` throughout the §3 list: fewer than q forbidden digits, as `q>F` and the slope is a unit. All these conditions are disjoint from both sieves. Including Q the new fibre modulus Q′ satisfies

    log Q′ ≪ log Q + R₀ log(2R₀) log F = o(W).

**Actual primes and square factors.** Take `W=log U` along the clean scales in [z79 WILD_ES](../z79/WILD_ES.md) §8, `X=exp(C W log W)` with the fixed sufficiently large C there. Multiply each polynomial in (2) by the indicator of the new fixed fibre. The means on all units are bounded above and below by absolute positive multiples of `M=δ 𝔼B/φ(Q′)≥exp(−o(W))`. The absolute first moments are `O(M)`, and all combined cell moduli are `≤exp(o(W))`. Thus the clean-scale transfer (4) there applies: the principal term in the smooth log-weighted prime sum is at least a constant times `M X`, other terms `o(M X)`. In detail, by finite unit Fourier inversion the coefficient supremum is `O(M)`, every character in the expansion has conductor dividing some combined cell modulus and hence below U, and there is at most one induced character per primitive character. All prime factors of the cells are below X, so no imprimitive correction is needed on the bump. This gives the lower bound for `AB=1` (here A,B denote the indicators in (2)).

For `F<q≤U^{1/4}` prime not used for a terminal condition, multiply the upper polynomial and fibre indicator by any single unwanted residue condition `q²|A s² p+B t²` (now A,B denote coefficients). Its mean and coefficient bound are `O(M/φ(q²))` by independence. Its combined level is still below U; (4) gives an upper bound `O(M X/φ(q²))` uniformly. Sum over q and all shifts: `o(M X)` since the list has size `O(R₀ log³(2R₀))`. For `q>U^{1/4}` count integers directly: up to `q≪R₀²√X` each congruence costs `O(X/q²+1)` possibilities (the coefficients are smaller than q), so even with the `O(log X)` weight and the full list this is `o(M X)`. Thus each remaining prime satisfies the squarefree-tail assertion as well. Removing the smooth log weight leaves `X^{1−o(1)}` primes.

Finally choose `c=κ, r=ρ` for `ρ≥κ` and `α<a<min(1−4c,1−r)`. To obtain thresholds literally at least `exp(L^κ), exp(L^ρ)`, use instead `T=exp((C W log W+2)^c)`, `F=exp((C W log W+2)^r)` in the construction. All estimates retain the same strict exponent margins: `l=W^{c+o(1)}`, `R₀≤l^{a/c}`, `log F=W^{r+o(1)}`. We have `R₀≥L^α` on the full dyad. The initial square digits and forbidden prime atoms ensure exactly the small-prime sign assertion by reciprocity; fixed initial digits include `1 (8)` at 2. This proves 1–3. ∎

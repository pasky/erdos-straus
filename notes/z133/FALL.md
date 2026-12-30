# FALL — what must grow if the debt goes below log p

## §0

Result (§§1–4): At infinitely many soluble hard primes, every direct lift of debt through `(log p)^α`, `0<α<1`, has every §1 period of its type above `exp((log p)^κ)`, `α+4κ<1`, and the §2 small-support sign tests fail even though a planted larger prime gives a strict path `H→b→1` for every eligible pair `(g,z)`.

Label (§§1–4): PROVED; §1 and §2 pointwise transfers elementary (locks rel. [z129 CHARGE](../z129/CHARGE.md) §3), simultaneous supply rel. quadratic reciprocity, CRT, elementary divisor estimates, Mertens, PNT, Siegel–Walfisz, Linnik, Elsholtz–Tao Prop. 1.4 in the dyadic form used in [z78 WILD_ES](../z78/WILD_ES.md) §6.2, [z79 WILD_ES](../z79/WILD_ES.md) §§8–9 (in particular its prefix-digit energy, adaptive square digits and clean-scale prime transfer, rel. Landau–Page, zero-free region, Montgomery density and smoothed explicit formula, with the qualifications on sources there). No GRH or Dickson here. No effective onset or priority claim.

Terminology: **Hard** means a prime in `{1,121,169,289,361,529} mod 840`. BACKBANK tests a divisor of `p+4gz²` modulo `b=4gz` (standard) or a divisor ratio of `(p+gz²)/4` modulo `gz²` (signed); RELABEL tests a divisor of `4gp+y²` modulo `16gy²` (cancelled variant in §2). The retained second slot is the denominator `pH` of the Type II identity in §2.

Scope: A **method obstruction at selected soluble primes**, not a lower bound for the minimum over levels (that minimum is one on these examples). For the paths we plant the endpoint congruence, not infer one from a short debt. The periods are specified tests, not the height of every possible search. The support cutoff in §2 bounds individual prime factors, not the product. It does not apply to a bank with arbitrary large prime factors. No payment forced at a prescribed prime; no ES or exceptional-set conclusion.

Result (§§5–7): Relative to Dirichlet GRH, every hard p with least nonresidue `ℓ≥ℓ₀` admits a strict Type II whole-debt link between unrestricted minima with labels `n=ℓ^{3+o(1)}`, `m=ℓ^{5+o(1)}` sharing ℓ, giving actual divisors in either shape and, **only on the standard branch**, a further partial payment.

Scope (§§5–7): As `ℓ₀` grows these primes have relative density tending to zero among hard primes (CRT and PNT in fixed progressions). The linked debts are `ℓ^{5+o(1)}`; `ℓ≤(log p)^{1/5−ε}` suffices for sublogarithmic size. The standalone receiver is realized at `m=ℓ^{1+o(1)}`, sharp in exponent since every Type II label below p has negative sign and is at least ℓ. For every sufficiently large prime ℓ there are infinitely many soluble p admitting **no Type II link** through `ℓ^{2−ε}`, even dropping minimality and strictness. No sharp linked exponent: the gap from 2 to 5 remains open.

Label (§§5–6): PROVED rel. Lean-checked Dirichlet GRH (unrefereed; deduction not formalized; [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2), the classical GRH prime-character bound in [z131 RANK](../z131/RANK.md) §2, Ankeny's bound as in [z128 SWAP](../z128/SWAP.md) §2, PNT, CRT, Hensel, reciprocity, Mertens, divisor bound, Erdős–Turán and [z129 CHARGE](../z129/CHARGE.md) §3. §7 exclusion PROVED rel. elementary counting, divisor bound, reciprocity, CRT and Dirichlet. Section 5 alone makes no standalone upper claim for bounded ℓ (see §8). No effective onset or priority claim. §5's strict link is between **two** levels; its optional next reduction at the same complementary label pays the whole previous debt only at the integral endpoint, not asserted to occur. In §§5–6 the prime ℓ is a genuine nonresidue (F1); neither shape asks for a numerator-eight multiplier or produces any integral line unconditionally (F2–4); p fixed even near squares. The receiving classes are actual tied divisors in smaller moduli, not a transfer from character generation or averages over p.

Result (§§8–9): For each fixed least nonresidue ℓ, power of two D and multiplicity/drop request K, the strict link with bounded labels in both bank shapes exists at every sufficiently large hard p with that ℓ (ineffective onset depending on ℓ,D,K).

Scope (§9): At infinitely many soluble `p≡1 (840)` with a fixed ℓ above STEER's absolute threshold, all the specified one-use tests on these banks fail: standard `r|m` or `r·N/m`, and signed coprime pairs `ac|m` optionally using `x/m`.

Label: §8 PROVED rel. Dirichlet, CRT, compactness by subsequences, reciprocity, Hensel, Erdős–Turán and CHARGE §3, **without GRH**. Combining with §5 uses §5's inputs. §9 PROVED additionally rel. [z111 STEER](../z111/STEER.md) §§1–4 including its §0 inputs. F1–4 as in §§5–6; no bound for §8's onset or the size of its finite labels. Not a statement about retaining arbitrary factors of the opaque cofactor.

Review: Cross-lab hostile Opus, all ACCEPT-WITH-FIXES, limited to the following pins and scopes.

* `6ed2c7229`, §§0–4: [A](../../data/z133/xreview/REVIEW_FALL_OPUS.md) `9fb290b0d` and [B](../../data/z133/xreview/REVIEW_FALL_OPUSB.md) `2a34aa4cd` checked charts, transfers, locks and new sieve steps; A checked the z78 dictionary, §3 at careful-sketch and §4 at interface/exponent level, B sampled §3. Both replayed the five-prime counts, signs and four payment controls; A also checked an in-range chain. No reproof of ET or the imported z79 energy or prime transfer.
* `a1acb1396`, §§5–7 and §0 additions: [C](../../data/z133/xreview/REVIEW_FALL_OPUSC.md) `509d1668d` and [D](../../data/z133/xreview/REVIEW_FALL_OPUSD.md) `81577fb49` checked both locks at their interface, the standard reduction, signed divisors, mixing, root discrepancy, deletion, sizes and link obstruction. C replayed 12 receiver, 301 opening and 1,000 ★ identities; D replayed two toy constructions (not in lock range), §2 controls and checked consistency with §§2,7. No re-audit of §§1–4, CHARGE's proof or GRH inputs.
* `8e5b3c8a8`, §§8–9 and §0 additions: [E](../../data/z133/xreview/REVIEW_FALL_OPUSE.md) `203ddb60a` checked compactness, sign refinement, CRT, roots, lock interfaces and period dictionary, replaying two toy constructions (opening locks, not receiver locks) and the §9 tests. No re-audit of STEER or §§1–7 beyond their interfaces.

No numerical test of the asymptotic ranges, priority audit or separate review of the present fixes. In §2 we retain the necessary proviso `p∤h` on the negative sign: removing **all** conditions on h as suggested by A/B would allow `p|n`.

Triage: BARRIER-SCOPED (short periods at growing debt; small-support versions of the terminal tests; §§7,9), NULL for STATUS (pointwise partial link).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No unit square in the seven lists, by §1. The planted negative prime of §2 needs a nonsquare input.|
|F2 numerator eight|The dyadic adjustment `4∣j,z` gives the credit exactly for numerator four. No assertion for eight at 131,241 or elsewhere.|
|F3 composites|Only primes; both the locks and signs use p prime. No assertion at 4545.|
|F4 restricted|A planted payment at soluble primes. No restricted prediction at 409,2521,3361.|

Pointwise tests first; only the **counterexamples to a method** and their accompanying positive controls are obtained by varying p. No prescribed-p inference from that variation, also near squares. The short-label cutoff is not just the primorial sign obstruction at `o(log p)` of [z129 SIGN](../z129/SIGN.md) §5: it is superpolylogarithmic even while the allowed debts grow as any fixed power below one of `log p`. The `1/4` limit as α decreases to zero does not improve the seven-period exponent at debt one. The support result has different quantifiers from [z132 FORCE](../z132/FORCE.md) §4; it does not reach a fixed multiple of the least nonresidue.

## 1. Seven periods for a lift, not necessarily a payment

At a prime `p≡1 (840)` and a direct `k≡3 (4)`, `0<k<p`, write

    x=(p+k)/4=G a b,     u=a h,     (b,h)=1,
    k | ϑ+4Gu²,     ϑ=1 (I) or p (II).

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

In particular I3 follows by multiplying the second congruence in I2 by p and using `p≡4Gab (k)`. These are **necessary** tests; no converse is needed. The parameters at `h=1` correspond to [z78 WILD_ES](../z78/WILD_ES.md) §6 (in I, its `a,b,c,d,e,f` are `a,λ,b,G,n,k` here; in II, `a,b,c,d,e,f` are `a,b,λ,G,k,n`).

**Square safety.** For odd `r≡3 mod 4`, if `−r` is a unit square modulo `4D` then `(s/r)=1` for every prime `s|D`: reciprocity, and `r≡7 mod 8` when `2|D`. Symbols with composite bottom argument are Jacobi. A unit square p in I1 or I3 would give `(G/k)=1` but their divisibility or second congruence gives `−1`. In II3 use `p≡−k (4Ga)` and the square condition on p at k for the same contradiction. In I2 and II1 we would have `(ab/k)=1` but the congruence at k gives `−1` (use that p is square there in I2). In I4, `−n` would be a unit square modulo `4aλ`, so `n≡3 mod 4` and `(aλ/n)=1`, impossible since `n|λ+a h²`. In II2, `(G/n)=1` since `n≡−1 (4G)`, again excluding square p at n.

## 2. Simultaneous exclusions and an accepting one-prime label

**Theorem.** Fix `0<α<1`, `0<4κ<1−α`, `0<ρ<1−α`. There are arbitrarily large X and `X^{1−o(1)}` primes `X<p<2X`, `p≡1 (840)`, with the following simultaneous properties. Use `L=log p`, `R=L^α`. The thresholds can be taken as `T=exp(L^{κ+o(1)})`, `F=exp(L^{ρ+o(1)})` with **at least** the indicated powers in the exponents when `ρ≥κ`. For `ρ<κ` set `F=T≥exp(L^κ)≥exp(L^ρ)` throughout; the required `α+κ<1` follows from `α+4κ<1`. In all cases this gives the exclusions through the requested bounds. The choice of thresholds is common on the dyad.

1. Every direct lift in either type with `h≤R` has **every** §1 period of its type `>T`. In particular no Type II complementary label `n≤T` is available, no matter how large the multipliers allowed inside n. Every such Type I lift has credit `>T/4`.
2. With `χ=(·/p)`, all primes through R have positive sign. For **all** positive `A,B,s,t` with `ABst≤R`, put

       N=A s² p+B t².

   All prime divisors `q≤F` of N have `χ(q)=1`, and each `q>F` divides N to exponent at most one. Since `χ(N)=χ(B)=1`, any negative divisor would require **two distinct** negative primes above F in N. Even the whole group generated by the small prime factors and the remaining cofactor as a single number has only positive sign.
3. For every pair `(g,z)` with `b=4gz≤R`, g squarefree and `4|z`, there is a separate prime `F<n≤2F` (even when b repeats), `n≡−1 mod 4b`, `n|p+4gz²`. In particular the set in 2 does not force the entire shift to be positive prime by prime. These are simultaneous at the very same p, not separate examples for different b.

For clarity, the following transfers are **pointwise arithmetic**, independent of how the hypotheses are supplied.

**First loss for a descent.** In §1 notation every Type II complementary n prime to p has `χ(n)=−1`, with no size bound on h: use `p≡−4Ga²h² (n)`, `(G/n)=1` and reciprocity. This covers `h≤R` or `n<p`; in general `p|n` iff `p|h` since `nk=p+4Ga²h²` and `p∤kGa`, and then `χ(n)=0`. Moreover `n|h²+4G p λ²` by `4Gaλ≡1 (n)`. Thus if `4Gλ h≤R`, **n must contain a prime above F**, not just have product above T, by 2. In particular for the λ=1 landing shape of [z132 CUT](../z132/CUT.md) (2) scaled down to `4gb≤R` (not CUT's own range), any product of primes through F fails even if no prior debt is to be credited. For `h≤R` and unrestricted G and λ, 1 still excludes all `n≤T`. Switching to I at such debt requires credit above `T/4`. Switching to small direct k requires inspecting large factors inside x, as follows.

**Backwards bank tests.** On the standard `b=4gz≤R`, `N=p+4gz²`, no positive divisor m of N made from the factors in 2 and the single whole residual cofactor can be `−1` or `−p mod b`. Indeed m must be a unit at `4g`. At each odd prime `q|m` we have `χ(q)=(−g/q)` by `p≡−4gz² (q)` and reciprocity. The character `(−4g/·)` on units modulo `4g` takes value `−1` on both `−1,−p` since `χ(g)=1`. The same reasoning excludes even arbitrary products and quotients of the unit generators; if a generator is a nonunit, a genuine divisor in a unit class cannot use it. Also if `4gy≤R`, `r|4gp+y²` and `r≡−1 mod 16g y²` as in the RELABEL test, `χ(r)=(−4g/r)=−1`; 2 excludes the identical support recipe there. For `g=y` and the cancelled test `r|4p+y`, `r≡−1 mod 16y`, the same argument works already at `4y≤R`.

On the second branch take `b=2gz≤R`, `g≡3 mod 4`, z odd, `k=gz²`, `x=(p+k)/4` (g need not be prime). For **each** prime `q|x`, `(q/k)=χ(q)` since `p≡−k (q)` at odd q and if x is even then `k≡7 mod 8`. We have `(p/k)=χ(k)=1`, so neither `−1` nor `−p mod k` can be reached by even unrestricted signed products of the `q≤F` in x and the whole remaining cofactor. This includes all odd bank primes through F of `b²+4pg=16gx` coprime to g. More generally, at **any** `k=B t²≡3 mod 4` with `B t≤R`, every lift, at any debt, needs negative primes `>F` in **both** G and `x/G`: take symbols in `k|ϑ+4Gu²` and use `(x/k)=1`. They are distinct by 2. At the second-branch k even unrestricted payment cannot literally credit b in full, since `(x,k)=1` and `g|b`.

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

**Small controls (EVIDENCE).** Trial division, looping over `3≤k<p` in the direct class, `G|x`, `a|x/G`, `1≤h≤12`, `(b,h)=1`, and both ϑ in §1 at `p=409,2521,3361,15121,30241` gave 1,193 I and 1,582 II lifts, checking the chart algebra (not an asymptotic test). The primality filter excluded `8401=31·271`; `409≢1 (840)` tests only the algebra. For §2 the four rows `(p,g,z,n)=(106874881,1,4,127),(1077079921,2,8,1279),(967942081,3,12,1151),(1899188761,7,4,2239)` check both level identities and the payment, **not** the old lock or the exclusions. All four are outside CHARGE §3 (2); A and B found minimum debts at `k₁` of 7 and 107 at rows 2 and 4, strictly below `b=64,112` respectively. The strict path uses the asymptotic sizes above. The original scratch Python enumeration is not replayable from committed code; see A and B §2 for independent reproductions (A also gives an in-range example with code). No certification claim.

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

We have `∑ w_m (1+log m_Y)/m ≤ R₀ l^{3+o(1)}` and `∑ w_m² τ(m)ω(m)/m ≤ l^{C₀}` for some fixed C₀ independent of K but depending on `a/c` through `R₀²`. Choose K only after C₀. For the latter use (1) with a higher fixed moment in place of 2 (same proofs with higher powers), `R₀=l^{a/c}`, bound all prime weights by fixed divisor powers, and use Cauchy. For the former interpolate exactly as for `d₀` in §3 on `N_m/R₀`, with weight `β^{ω(m)} 2^{ω(m_Y)} (m/φ(m))(1+log m_Y)`. Its fixed harmonic moments are `≤l^{1+o(1)}` by Mertens, since above Y the prime weight to any fixed power is `1+O(1/log l)` and below Y the Euler product for the extra powers costs only powers of `log Y`; use `log m_Y≤τ(m_Y) log Y`. Fix `K>C₀+10+a/c`.

Start with `1 (840)` and additionally **preload** the first digit as a uniform unit square at every prime `7<q≤R₀`. Continue as in §9.1 there, stepping any prime `q≤Y` of current live load `>η` by one digit, square for previously unstarted odd primes, otherwise uniform. Load is the sum of `β^{s(E)}P(E)` over events E with q still free, using conditional uniform unit probability after the fixed digits, and `s(E)` the number of still constrained primes. The preload costs `O(R₀)` log modulus by Chebyshev and uses only primes `≤Y`. All conditional drift bounds there include these steps: a first square digit costs at most a factor two per event, charged to the `2^{ω(m_Y)}`. Fully fixed events are false by §1. The expected terminal mass S (sum over all live events) and expected log modulus after stepping are bounded in total by `O(R₀)+O(η^{−1}∑ w_m(1+log m_Y)/m)`. The paired drift and regrouping in §9.1 bound the sum of expected squared loads at primes above Y by `O((1+l)l^{C₀}/Y)=o(η²)`. Thus there is a fixed fibre of modulus Q with all loads `≤η` and

    log Q+S ≤ R₀ l^{3+o(1)}.

On the uniform residual fibre let A denote the small-sieve avoidance indicator. Its mean `δ≥exp(−4S/3)` by the weighted local lemma there. There are `<T²` atoms by (1). The digit-energy minorant `A₋` of §9.2 there has `𝔼(A−A₋)≤δ/100`, and level D with `log D≪ l(l+S)≤W^{a+4c+o(1)}=o(W)`. We also need a **majorant** at the same level. In that proof `I_i` are the atom indicators in order, and `u_j` is the truncation of `G_j=∏_{i<j}(1−I_i)` on `I_j=1`. Put

    A₊=(1−∑_j I_j u_j)².

This equals one on avoidance and is nonnegative. Off avoidance `∑ I_j G_j=1`; the extra mean is at most `n₀ ∑_j P(I_j) 2^{−τ/(2l)}≤δ/100` by the identical conditional truncation estimate (τ the cutoff there, `n₀<T²` the number of live atoms). Its level is no larger than z79's D. Both polynomials use only primes through T. If there are no live atoms, take both equal to one.

**Large independent primes.** At `T<q≤F`, exclude the same nonsquare shift residues as in §3. They are on independent prime coordinates disjoint from the previous test. The event per q has probability `≤O(R₀ log³(2R₀))/(q−1)=o(1)` uniformly. The sum Λ of these probabilities is `O(R₀ log⁴ W)` by Mertens. Let B be their joint avoidance indicator; its mean is at least `exp(−2Λ)`. Take `B₊, B₋` the upper and lower Bonferroni polynomials through an even `J≥100(Λ+1)` and `J+1`, choosing the least such J. Their mean difference is at most `Λ^{J+1}/(J+1)!≤𝔼B/100` by independence. Their levels are at most `F^{J+1}` with log `≤W^{a+r+o(1)}=o(W)`. Use

    A₋ B₊ − A₊(B₊−B₋)    ≤    A B    ≤    A₊ B₊.                      (2)

Indeed `B₊≥0`, `B₊−B₋≥0`. By independence the means of the outer polynomials are at least `.95 δ 𝔼B` on the left and at most `1.05 δ 𝔼B` on the right, and their absolute first moments are at most `1.1 δ 𝔼B` (use the pointwise minorization and the mean difference). This split avoids paying the largest conductor log on the full small-period mass.

**Terminal primes.** For each pair `(g,z)` with `b=4gz≤R₀` as in 3 prescribe a separate prime `F<n≤2F` with `n≡−1 mod 4b`. This is possible by Siegel–Walfisz since the moduli are bounded by a fixed power of `log F`, and we need only `O(R₀ log(2R₀))` distinct primes. Set `p≡−4gz² mod n`. For every such n prescribe a distinct `t₀` as at the end of §2: require `t₀≡3 (8)` and `t₀≡1` modulo the odd part of H. To ensure separate primes above `2F`, take an auxiliary prime `5F<r₀<10F` and also require `t₀≡−i mod r₀` for distinct positive indices `i≪R₀ log(2R₀)`. Linnik supplies such primes with `log t₀≪log F`. Set `p≡−4H² mod t₀`. At each imposed prime q among these n and `t₀`, fix the next digit to avoid `q²|A s²p+B t²` throughout the §3 list: fewer than q forbidden digits, as `q>F` and the slope is a unit. All these conditions are disjoint from both sieves. Including Q the new fibre modulus Q′ satisfies

    log Q′ ≪ log Q + R₀ log(2R₀) log F = o(W).

**Actual primes and square factors.** Take `W=log U` along the clean scales in [z79 WILD_ES](../z79/WILD_ES.md) §8, `X=exp(C W log W)` with the fixed sufficiently large C there. Multiply each polynomial in (2) by the indicator of the new fixed fibre. The means on all units are bounded above and below by absolute positive multiples of `M=δ 𝔼B/φ(Q′)≥exp(−o(W))`. The absolute first moments are `O(M)`, and all combined cell moduli are `≤exp(o(W))`. Thus the clean-scale transfer (4) there applies: the principal term in the smooth log-weighted prime sum is at least a constant times `M X`, other terms `o(M X)`. In detail, by finite unit Fourier inversion the coefficient supremum is `O(M)`, every character in the expansion has conductor dividing some combined cell modulus and hence below U, and there is at most one induced character per primitive character. All prime factors of the cells are below X, so no imprimitive correction is needed on the bump. This gives the lower bound for `AB=1` (here A,B denote the indicators in (2)).

For `F<q≤U^{1/4}` prime not used for a terminal condition, multiply the upper polynomial and fibre indicator by any single unwanted residue condition `q²|A s² p+B t²` (now A,B denote coefficients). Its mean and coefficient bound are `O(M/φ(q²))` by independence. Its combined level is still below U; (4) gives an upper bound `O(M X/φ(q²))` uniformly. Sum over q and all shifts: `o(M X)` since the list has size `O(R₀ log³(2R₀))`. For `q>U^{1/4}` count integers directly: up to `q≪R₀²√X` each congruence costs `O(X/q²+1)` possibilities (the coefficients are smaller than q), so even with the `O(log X)` weight and the full list this is `o(M X)`. Thus each remaining prime satisfies the squarefree-tail assertion as well. Removing the smooth log weight leaves `X^{1−o(1)}` primes.

Finally choose `c=κ, r=ρ` for `ρ≥κ` and `α<a<min(1−4c,1−r)`. To obtain thresholds literally at least `exp(L^κ), exp(L^ρ)`, use instead `T=exp((C W log W+2)^c)`, `F=exp((C W log W+2)^r)` in the construction. All estimates retain the same strict exponent margins: `l=W^{c+o(1)}`, `R₀≤l^{a/c}`, `log F=W^{r+o(1)}`. We have `R₀≥L^α` on the full dyad. The initial square digits and forbidden prime atoms ensure exactly the small-prime sign assertion by reciprocity; fixed initial digits include `1 (8)` at 2. This proves 1–3. ∎

## 5. A positive link using the same least nonresidue twice

The blanket short-period test of §2 must not be used at primes where a small nonresidue is known. But one small nonresidue need not give **two independent negative primes** to use as labels. Instead of separating the labels, force their overlap exactly at ℓ and tune the first coefficient there. This is a different scale and population from [z132 CUT](../z132/CUT.md); there is no use of Hughes, no assumption of random root positions at ℓ, and no multiplicity loss from projecting away a varying large prime.

Let p be hard and ℓ its least positive quadratic nonresidue. Take `ℓ≥ℓ₀` sufficiently large. In §§5–6 l and R are reset (not §3's `log T` or §2's `L^α`), D is a free integer, and `R_lock,D_lock` denote the parameters of CHARGE. The labels n,m below are local, not the Type I quotient n of §1 or the terminal prime n of §2. Write

    l=log ℓ,    E=exp(√l),    R=exp(l/√(log l)).

**Theorem.** For **any** integer `1≤D≤E` we can choose a prime `l¹⁰<g≤2l¹⁰`, `g≡3 mod 4`, `(g,D)=1`, `(−g/ℓ)=−1`, and a label `m=4H−1=ℓ^{5+o(1)}` such that

    H=16gD J,        ℓ∥m,       every other prime of m is below ℓ.          (3)

At one direct level there is a minimizing Type II lift of debt H with complementary label `n=ℓ^{3+o(1)}`, `(n,m)=ℓ`. **After fixing both n and m** we can transfer to debt b at another direct level by a minimizing Type II lift with credit H. There are at least `E^{600}` distinct b in **each** of the two shapes

    H/E²<b<2H/E²,        m | b²+4pg,
    standard:  b=4gz,   z=4D w,   w odd,
    signed:    b=2gz,   z odd.                                         (4)

Thus the drop factor exceeds `E²/2`; it concerns the debt, not the price. If the preceding level is not required, all the other assertions (with n omitted) can be had at `m=ℓ^{1+o(1)}`. Both constructions are uniform in D. The linked debts are `ℓ^{5+o(1)}`, hence `o(log p)` under the additional sufficient restriction `ℓ≤(log p)^{1/5−ε}` for fixed ε>0. The relative density among hard primes of `ℓ≥ℓ₀` tends to zero as ℓ₀ grows (each prime strictly between 7 and ℓ₀ imposes an independent square condition in the fixed-AP prime limit). One can use the same D in both constructions, not necessarily the same g or b. In fact one can prescribe any squarefree `g≤2l¹⁰` with `(−g/ℓ)=−1` (coprimality with D unnecessary); require `g≡3 mod 4` only for the signed branch. Thus `g=1` works for the standard branch at `ℓ≡3 mod 4`, `g=2` there at `ℓ≡5 mod 8`. A fixed finite list is not enough in general (§7).

**Receiver and bank.** Given (3)–(4) take

    k₁=(p+4H² b²/g)/m,    G=g,    u=(H/g)b,    x₁=H V₁,   m V₁=p+(H/g)b².

As in §2 these give exact credit H and debt b, and an unrestricted lock since `ℓ≪(log p)²` by Ankeny. At the constructed lifts `i=0,1,2` all labels, coefficients, roots, debts and `x_i/k_i` are `p^o(1)`, and the direct levels `k_i` are `p^{1−o(1)}` in `(0,p)`, `3 mod 4`: their numerators are `p+p^o(1)`, equal to p modulo 4, their denominators growing and `3 mod 4`. Thus CHARGE §3 (2) applies with each indicated squarefree form and debt above one. The direct levels for distinct b at m are distinct.

* Standard: `m|p+4gz²` and `m≡−1 mod 64gD`, an actual partial class at `b=16gD w`. On the signed branch `m|x_*=(p+gz²)/4` with `m≡−1 mod g` (even modulo `gD`). These follow from `(m,4g)=1`; the signed modulus needed for an exit at `k_*=gz²` is `gz²`, not g. In either case we can require **valuation one at ℓ** of the indicated integer containing m. Since `χ(m)=−1` and the integer has positive sign, a second negative prime strictly larger than ℓ occurs coexisting with m, not necessarily in a useful class. Here `χ=(·/p)`.
* Standard only: make one more change, still at label m, by setting

      k₂=(p+4gz²)/m,   x₂=16gD V,   m V=pJ+D w²,
      G′=16g,         u′=D w,       c=(w,J).

  Indeed `m+1=64gD J`; also `(w,V)=c` since `(w,mp)=1`. Thus credit `16gD c`, debt `w/c`. Reducing to coefficient g and root `4D w` does not change debt since w is odd. This is again a minimizing lift (automatic at one; otherwise CHARGE §3 at `k₂` with `R_lock=gz², D_lock=4Dc, W=w/c`), with quotient `J/c` and second denominator `pH` as before. The whole b is credited **iff** `w|J`, when we have payment; otherwise only a partial transfer. This is a particular lift, not a classification of all payments at m or p. Other subproducts of m are not tested by it.
* In fact among the standard b in (4), fewer than `E^{204}` have `w/c≤E^{100}`. Indeed `w>J/E²`, so `J/c<E^{102}` for each, and the two integers `J/c,w/c` determine w. This leaves ample **unpaid** reductions, but does not show that the small exceptional set contains one hit. Making `E^{600}` partial transfers is not a last-divisor argument.

## 6. Constructing the link and roots

The linked order of choices is `g → G → M → H₀ → P → Q → roots`; each prime exclusion list uses previous choices only. For odd primes q below ℓ we have `(p/q)=1` by minimality and reciprocity. For any positive integer d use the nonprincipal character `ψ_d(u)=(−4d/u)` on units modulo `4d`; it is odd. Choose g as in §5 with `ψ_g(ℓ)=−1`. This uses the GRH log-weighted prime bound `O(√Y log²(YM))` at scale Y for a nonprincipal character modulo M, plus PNT: impose `3 mod 4` and `(g/ℓ)=−(−1/ℓ)` independently at `Y=l¹⁰`, omitting the `O(√l)` primes of D. The error `O(l⁷)` is negligible. Consequently `−pg` is a unit square at ℓ. If g is prescribed as in §5 the selection step is omitted; only `ψ_g(ℓ)=−1` and the size bound are used in the sampling, and squarefreeness in the locks. All subsequent use of the prime bound is at conductors polynomial in ℓ, **not p**.

**Mixing products below ℓ.** In a dyad `(Y,2Y]` with `R≤Y` and `2Y<ℓ`, take j independent primes (repetitions allowed) uniformly from those satisfying `ψ_d(q)=1`, omitting at most `O(l)` specified primes, where `d≤ℓ^{O(1)}`. For any modulus B divisible by `4d`, `B≤ℓ^{O(1)}`, assume also all the sampled primes are units there. For each unit class v there with `ψ_d(v)=1`,

    Pr(product ≡ v mod B)=2/φ(B)+O_j((l³/√Y)^j).                        (5)

Here j will be 1,3 or 5. Indeed `ψ_d` and the principal character have mean one on the sample; all other characters mod B have mean `O(l³/√Y)` by the prime estimate and partial summation, projecting by `ψ_d` (both twists nonprincipal). The dyad has `≫Y/log Y` eligible primes. Apply orthogonality. When using several B on the **same** sample we pre-exclude the primes of their common multiple, whose number will be `O(l)`.

**First coefficient.** In the linked construction take a positive integer G with

    64pG≡−1 mod ℓ,    G≡1 mod 2gD,    G≤2gDℓ.                         (6)

Write `G=G₀ a²`, `G₀` squarefree. No squarefree-in-a-short-progression claim is needed. We have `ψ_G(ℓ)=−1`. Choose a product M of three primes satisfying `ψ_G=1` from a dyad with lower endpoint `(ℓ² R)^{1/3}` so that `M≡−1/ℓ mod 4G`; exclude divisors of `2GgD`. This is a split class since `ψ_G(−1)=−1`. Formula (5) gives it since the error `O(l⁹/(ℓ√R))` is `o(1/G)`. Set

    n=ℓM=4Gd−1,     d=(n+1)/(4G).

All prime powers of M admit unit roots of `H²≡−4pG` by splitting and Hensel. Fix one such root `H₀ mod M` with `(4H₀−1,M)=1`, by the two signs at each prime. The crucial congruence at the shared coordinate is automatic: at `ℓ|m` we have `H≡1/4 (ℓ)`, so `H²≡−4pG (ℓ)` by (6). We impose below

    m≡4H₀−1 mod M,       (m+1,a)=1.                                  (7)

Once (7) holds the opening level is

    k₀=(p+4Gd² H²)/n,    u=dH,    x₀=Gd V₀,    n V₀=p+d H².

It is integral by `4Gd≡1 (n)` and the root conditions. Since `(V₀,H)=1` the displayed credit is `Gd` and debt H; with `G₀,u₀=a dH` the gcd is `a d` by `(a,H)=1`. Thus the lock in §5 applies. In the **standalone** construction omit G, M, n, the opening level and (7), using `G=M=a=1` merely in the subsequent sampling restrictions.

**Second label.** Choose `J₀=⌈1000√l⌉` distinct primes `r∈(l³⁰,2l³⁰]`, `ψ_g(r)=1`, `r∤2GgDM`, with product P. This uses the prime estimate, as `log g=O(log l)` and there are only `O(l)` exclusions. Thus `P=exp(O(√l log l))=R^{o(1)}`. Form `m=ℓP Q` by sampling a product Q of split primes for `ψ_g`:

* linked: five primes at `Y=(ℓ⁴ R¹⁰)^{1/5}`;
* standalone: one prime at `Y=R`.

Use the exclusion `q∤2GgDMP`. All primes of `P Q` are below ℓ and split for `−pg`, and Q's factors need not be distinct. Require `m≡−1 mod 64gD` and (7) where applicable. These specify one unit class for Q modulo `64gD M` before the coprimality with a, and the class has `ψ_g=1` by `ψ_g(ℓ)=−1`. The factors `64gD,M,P,rad(a)` are pairwise coprime. We claim the eligible sample is nonempty and `Q mod P` has point probabilities `(1+o(1))/φ(P)` on all units **conditional on the restrictions**.

In fact fix any unit class modulo P. By inclusion–exclusion for `(m+1,a)=1` and (5), the joint probability is

    2/φ(64gD M P) · ∏_{r|a, r prime} (1−1/(r−1))
       + O(2^{ω(a)} (l³/√Y)^j),                                      (8)

where j is 5 or 1. Each excluded prime of a forbids one unit class; a is odd, and the product is `≫1/log(3a)` by Mertens (compare each factor with `1−1/r`). In the linked case `M≤8ℓ² R`, `2^{ω(a)}=R^{o(1)}` by the divisor bound and `gDP=R^{o(1)}`, so the error `≤ℓ^{−2}R^{−5+o(1)}` is negligible. In the standalone case the error is `R^{−1/2+o(1)}` against a main term `R^{−o(1)}`. Summing over the P-classes proves the claim. In particular `m=ℓ^{5+o(1)}` or `ℓ^{1+o(1)}` as stated.

**Small roots in both shapes.** Use the uniform set of roots of `b²≡−4pg (m)`, with independent sign choices at each prime power. For either `(B,v)=(32gD,16gD)` or `(4g,2g)`, consider the normalized representatives `z′/m∈[0,1)` given by `z′≡(b−v)/B (m)`. All multipliers are units. At any frequency `1≤i≤E^{20}`, the absolute Fourier coefficient is at most

    ∏_{r|P, r prime} |cos(2π i t_r (B·(m/r))^{−1}/r)|,

with fixed unit root `t_r` of `−4pg` at r, by CRT. On averaging over Q as in (8), the mean absolute value is `≤(1+o(1))2^{−(J₀−o(J₀))/2}`: under uniform units mod P the local inverses are independent, the cosine second moment at `r∤i` is at most `1/2`, and only `O(√l/log l)` primes of P can divide i. Markov at `E^−100` and a union bound over frequencies and both pairs give a common m of discrepancy `O(E^−20)` for both by Erdős–Turán. This is the CRT cosine argument of [z132 CUT](../z132/CUT.md) §2, with a different source of its averaging units.

Now use actual `b=v+B z′` in (4), taking integer representatives `0≤z′<m`. The normalized target length `H/(E² B m)` is `≥E^−4` eventually and its interval is inside `[0,1)`. Thus `≫2^{J₀} E^−4` distinct choices work per shape. To ensure `ℓ²∤ b²+4pg`, freeze all signs outside P. The common residue modulo `m/P` includes one fixed root at ℓ, with a unique Hensel lift through `ℓ²`. Any two bad b in this subcube would differ by a multiple of `ℓ m/P>m`, impossible. Thus at most one out of `2^{J₀}` per subcube across the full residue set can be lost **inside the interval**. This deletion leaves at least `E^{600}` b for each shape. All actual bank and lock assertions of §5 follow. ∎

## 7. A separation between standalone and linked labels

For each fixed `0<ε<1` and every sufficiently large prime ℓ, there are arbitrarily large **soluble** primes `p≡1 (840)` with least nonresidue ℓ at which **no** pair of Type II lifts of complementary labels `n,m≤T=ℓ^{2−ε}` has the debt of the first dividing the credit of the second. This permits any G and any positive debt; neither lift has to minimize or give a strict drop. In particular a Type II payment at such a label is impossible: at `h=1` it would link to itself. This does not exclude §5's single standalone receiver at `m=ℓ^{1+o(1)}` with squarefree `g≤2(log ℓ)¹⁰`, `(−g/ℓ)=−1`, under its inputs. On these primes its standard same-label reduction must have `w∤J` since otherwise it would pay; a partial reduction need not credit b. Comparisons with one label outside this range or an I lift are not excluded.

Choose p as a random system of unit residues through T, to the maximum prime powers needed for moduli up to T, with `p≡1 (840)`, all primes other than ℓ through T square coordinates, and ℓ a nonsquare. Use independent uniform allowed residues. Realize the chosen system later at primes `p>T` by CRT and Dirichlet. For a purported link, `h|(m+1)/4` since any Type II credit Ga at label m divides `(m+1)/4`: `4Ga|p+k` and `4Ga|4Gu²` give `4Ga|(m+1)k`, and `(k,x)|p` with `0<k<p` gives `(k,4Ga)=1` since k is odd. Thus the first debt h is below T, hence prime to p. Both labels have negative sign: for the second as well, `m<p` and `m|p+4G u²` force `(u,m)=1` and then the argument at the start of §2 applies with no bound on its debt. Consequently `ℓ|n,m`.

For fixed such n and m, the II2 row of §1 at n has at most `τ₃((n+1)/4)` choices of parameters times `τ((m+1)/4)` possible first debts. Each individual unit residue mod n has probability `≤O(2^{ω(n)}/φ(n))=n^{−1+o(1)}` even under the sign conditions. It suffices to exclude this **first** atom. The expected number is at most

    T^{o(1)} ∑_{n≤T, ℓ|n} 1/n · ∑_{m≤T, ℓ|m}1 ≤ T^{1+o(1)}/ℓ²=o(1).

Choose a system avoiding all these first atoms; primality and solubility can be imposed by also requiring `p≡−1 mod r` for one prime `r>T`, `r≡3 mod 4` (there is a ★ solution with `u=1`, `B=(p+1)/r`, `C=(r+1)/4`). All sign restrictions are preserved, so ℓ is the least nonresidue. ∎

**Need to vary g.** In this construction the only prime of negative sign through T is ℓ. Given any fixed finite list of coefficients g, choose ℓ large and `1 mod 8∏g` by Dirichlet. Now `(−g/ℓ)=1` for the whole list. At a Type II label `m≤T`, `ℓ|m` but `m|p+4gu²` would force `(−g/ℓ)=−1`, impossible. Thus even a *standalone* lift with g from the list can fail throughout the interval, without a debt restriction. This applies in particular to keeping `{1,2}` or `{3,7}` in an attempted extension down to the least-nonresidue scale. It does not say that other coefficients always fail.

## 8. Bounded least nonresidue: a homogeneous sign on a finer progression

**Theorem.** Fix any prime `ℓ≥11`, any power of two `D≥1`, and integer `K≥2`. There is a constant `C=C(ℓ,D,K)` such that for every sufficiently large hard p of least nonresidue ℓ there are `n,m≤C`, `(n,m)=ℓ`, an odd prime `g≡3 mod 4` and `H=16gD J`, `m=4H−1`, giving the link of §§5–6: opening minimum debt H at label n, then credit H and minimum debt b at label m, with at least K choices in **each** shape of (4), now in `K<b<H/K`. The valuation at ℓ is one on each of `p+4gz²` or `(p+gz²)/4` as appropriate, and each has a negative prime `>ℓ` as well. Unlike §5 we do not require the other prime factors of m to be below ℓ or the extra negative prime to be outside m. Standard b still gives the additional partial reduction to `w/(w,J)` at m. The theorem does not force any of these reductions to one.

Only the fixed-ℓ theorem above is unconditional. Combining with §5 **relative to Lean-checked Dirichlet GRH and Ankeny** and the other §5 inputs, for every fixed ε>0 and D,K as here, at every sufficiently large hard p the link with these size and multiplicity requests has labels `≪_{ε,D,K}ℓ^{5+ε}`. Use that `E→∞` in §5 and take the maximum constant and onset over just the remaining finite set of ℓ. Thus §5's sublogarithmic consequence extends to bounded ℓ. This is not a uniform assertion for changing D,K.

**Proof.** If the fixed-ℓ theorem fails, take hard primes going to infinity at which labels through an increasing bound fail. Pass to a subsequence converging at every fixed prime power by diagonal extraction. Denote the resulting compatible system of unit residues by 𝔓. At each odd prime r write `χ(r)=(𝔓/r)`, extending multiplicatively (not assuming a Dirichlet character); this is eventually `(r/p)` on the sequence for that r. Thus `χ(ℓ)=−1`, all smaller prime signs are positive (including 2). The key point is that we **need not** model χ on growing ranges. Every prime, modulus and residue used below is fixed before we return to the sequence.

There is a reduced class `v mod B_ref` inside `1 mod 448D` (take `448D|B_ref`) and a sign σ such that **every reduced progression refining this class** has infinitely many primes of sign σ. Indeed either this holds for `+1` in the given class, or there is a refinement with finitely many positive primes. In that case use `−1` there by Dirichlet. In particular all later requests at fresh primes coprime to `B_ref` can be made while retaining this sign. The base `448D=7·64D` keeps a fixed coordinate at 7 for the common-label calculation.

If χ has infinitely many negative primes, choose two of them `>ℓ` not dividing `B_ref` and let A be their product; otherwise set `A=1`. All subsequent fresh primes are chosen disjoint from these and from `2·3·5·7·ℓ B_ref`, and distinct unless otherwise specified. Choose

    A′=A·3^i 5^j,     ℓ A′≡−1 mod 64D,      ℓ A′≢−1 mod 7.

Indeed 3,5 generate the units modulo every power of two `≥8`: 5 generates the 1 mod 4 subgroup since `v₂(5^{2^s}−1)=s+2` by repeated squaring, and 3 supplies the other coset. Use nonnegative exponents. Increasing i by `φ(64D)` preserves the first congruence and cycles through three distinct values modulo 7. We have `χ(A′)=1` by multiplicativity.

Select a fresh prime `G≡3 mod 4` satisfying

    64𝔓 G≡−1 (ℓ),       64𝔓 G≡−(ℓ A′+1)² (7).

The residues are units, so CRT and Dirichlet suffice. Recall from §6 that for any prime `G≡3 mod 4` and positive odd N coprime to G, `ψ_G(N)=(−G/N)=(N/G)` by reciprocity; this applies also with g below. The prescriptions give `ψ_G(ℓ)=−1`, `ψ_G(7)=1`. Put `e=0` for `ℓ≡3 mod 4`, `e=1` otherwise. Choose fresh primes `u₁,u₂` in `v mod B_ref`, of sign σ, with

    ψ_G(u_i)=σ,       n=ℓ·7^e u₁u₂≡−1 mod 4G.

Indeed the mod 4 class of n is automatic. On `1 mod 4`, `ψ_G(u)=(u/G)`; for the product modulo G the required class has sign + because `ψ_G(ℓ·7^e)=−1=ψ_G(−1)`. Choose the first class mod G of sign σ, then the second class is forced and compatible. Apply the refinement property at both. Thus `−4𝔓G` has unit roots at all primes of n; at `u₁,u₂` fix a root `H₀` with `4H₀−1` a unit. At ℓ use `1/4`; at 7 if present use `(ℓ A′+1)/4`. Write `M₀=u₁u₂` and `n=4Gd−1`.

Choose a fresh prime `g≡3 mod 4` with `ψ_g(ℓ)=−1` and `ψ_g(r)=χ(r)` at `r=3,5` and both primes of A if present. These are independent prime residue prescriptions on g, so Dirichlet applies. In the case of only finitely many negative primes choose g above all of them. In particular `ψ_g(A′)=1`. We construct

    m=ℓ A′ P₀ Q,    m≡−1 mod 64gD,    m≡4H₀−1 mod M₀,                  (9)

where `P₀,Q` are disjoint products of even numbers of fresh primes `r≡v (B_ref)` with `χ(r)=ψ_g(r)=σ`. Every such factor splits for `−𝔓g`. At 7, `m≡ℓ A′` automatically, proving the necessary old root condition there. Thus for `H=(m+1)/4` we have `n|H²+4𝔓G`, and `(n,m)=ℓ`. Note the use of **7** as old parity correction, and **3,5** as new corrections disjoint from 7; we do not attempt to impose a new residue modulo a possibly fixed digit of `B_ref`.

Take a sufficiently large auxiliary E, fixed given `K,ℓ,D,g` (in particular `E≫K+ℓ gD`). Use for `P₀` the least even number of primes `≥1000 log E` in **cardinality**, each larger than `E^{20}`. These primes exist by the refinement property, imposing a class of sign σ modulo g. We can prescribe `Q mod P₀` to be **any unit**. Indeed use Q the product of two more such primes. The target mod `64D` already holds. Modulo g the required product has Legendre sign +, because `ψ_g(ℓ A′ P₀)=−1`, `ψ_g(−1)=−1`, and the product is 1 mod 4. Choose the two classes with sign σ as in the construction of n. Modulo `M₀ P₀`, coprime to `B_ref·g`, split the required unit product arbitrarily between the two primes. CRT and the refinement property supply both, as large as needed. This proves (9) for every such prescription.

It remains to check the choice of actual small roots. Work modulo `m/ℓ`, all of whose prime powers admit unit roots of `b²≡−4𝔓g` by the chosen signs and Hensel. Fix one root at ℓ and a lift to `ℓ²` which is **not** a root there: the root is simple, so exactly one of its ℓ lifts is a root, leaving `ℓ−1` choices. For each of the two shape progressions `(B₁,v₁)=(32gD,16gD),(4g,2g)`, combine this lift by CRT with `b≡v₁ mod B₁`. Write the resulting class `b≡v₂ mod B₂`, `0≤v₂<B₂=B₁ℓ²`. In particular `(B₂,m/ℓ)=1`. For the roots at `m/ℓ` use the normalized coordinates `(b−v₂)/B₂` modulo `m/ℓ` as at the end of §6. At frequencies through `E^{20}`, the absolute cosine product over `P₀` has mean at most `2^{−ω(P₀)/2}` over the uniform unit prescriptions for `Q mod P₀` (pick one actual pair at each prescription). Indeed under the uniform prescription modulo `P₀`, the Q residues modulo its primes r are independent uniform units by CRT. So are the inverses of `B₂·(m/ℓ)/r` modulo r, since all other factors there are fixed units. All primes of `P₀` exceed the frequencies, giving the same cosine second moments as in §6, and the factors elsewhere can simply be dropped, even though Q and the actual roots elsewhere vary. The same Markov and Erdős–Turán argument gives a single choice of Q with both discrepancies `O(E^−20)`. In `H/E²<b<2H/E²`, with m sufficiently large, the normalized interval has length

    H / (E² B₂ (m/ℓ))  ≥  1/(4 E² B₁ ℓ)  ≥  E^−4

and lies inside the representative range. This gives more than K choices per shape, with the required sizes. The valuation at ℓ is one. If A is nontrivial, both its primes are negative and divide the indicated receiving integer (they divide m); otherwise the integer has positive sign since g does, so the exact valuation at ℓ forces another negative prime `>ℓ` on returning to the sequence.

All divisibilities and nondivisibilities used to select the lifts have involved fixed digits. For every sufficiently late p on the sequence, (9) and the root tests therefore hold with p in place of 𝔓. The §6 opening with G prime and the §5 receivers (including their locks) now apply verbatim by the fixed sizes. This contradicts the increasing failure bound. ∎

## 9. Even actual linked banks need not pay

Fix any prime ℓ above the absolute b of [z111 STEER](../z111/STEER.md) §1 (ineffective; small ℓ such as 11 not covered), K as in §8 and D a fixed power of two. This is a direct corollary of STEER's seven-period bound and the two dictionary bullets below. By STEER §1 with a prescribed sign string (positive before ℓ and negative at ℓ), infinitely many soluble primes `p≡1 (840)` have this least nonresidue and the seven actual ET periods all exceeding `exp((log p)^κ)` for any one fixed `0<κ<1/4`. On these primes apply §8. **On every supplied bounded bank**, the following tests all miss, even allowing one opaque cofactor. The proof uses only their sizes and classical periods, not their distribution.

* Standard: write `N=p+4gz²`. A divisor `r|m` congruent to `−1 mod b`, `b=4gz`, gives a debt-one II lift at `k=N/r` with coefficient g, root z and complementary label r. Indeed `k≡−p (b)`, `0<k<p` for large p, so `gz|x`. This gives the II2 period r. If `r≡−p (b)` instead, then `k=r`, `N/r≡−1 (b)` and the same lift gives the II3 period `br`. Taking a divisor of m times `N/m` just interchanges the tests by complementation. This also excludes the §5 particular payment `w|J`.
* Signed: set `k=gz²`, `x=(p+k)/4`. For coprime `a,c` with `ac|m`, a signed ratio `c/a≡−1` or `−p mod k` gives a debt-one lift `G=x/(ac), u=a` in II or I respectively (multiply the test by `4Ga` and use `4x≡p`). This gives period `4ac` in II1 or `4ack` in I2. If the single whole `x/m` is additionally placed in either numerator or denominator, reduce the ratio first. If cancellation with the small side occurs, both reduced entries still have product dividing x, and the larger-factor side is at least `(x/m)/m`. Thus G is at most `m²`, and the other entry is at most m. In II swap the entries if needed to use II3 with the small entry first. In I use I1 if a is small, I3 if c is small. All these periods are `O(m³ k)`.

For all these applications of the seven-period barrier, the implied parameters are bounded in terms of the fixed requests, and the direct tests at debt one give the actual ET classes by §1's dictionary or [z78 WILD_ES](../z78/WILD_ES.md) §6. There is no contradiction to the separate payment planted by STEER above its cutoff. The one-use restriction matters: this last example does not address arbitrarily many **new** prime factors from outside the indicated bank.

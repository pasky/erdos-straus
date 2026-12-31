# LIFT — where the p-letter makes overlap necessary

## §0

Result: On X the rank-one minus test using p collapses to two explicit payments including the `16/p` branch (§2), but at arbitrarily large hard primes a rank-two pair of fractions sharing the least nonresidue pays where **no disjoint pair except two units works on either of the triple’s two prime labels**, both exceeding a fixed power of p (§§3–6).

Label: PROVED §§1–2 elementary (repeat interpretation also [ALLOY](../z135/ALLOY.md) §2; rarity observation relative to [RANKS](../z135/RANKS.md) §§2–3). §§3–6 additionally relative to Linnik, fixed-AP PNT, reciprocity, the divisor bound and the clean-scale estimate [RECIPROCITY](../z120/RECIPROCITY.md) §3 (3). For two scales §4 below adapts [STEER](../z111/STEER.md) §4 (Landau–Page, zero-free region, smooth explicit formula and log-free density (7) there). No GRH, effectiveness or priority claim.

Scope: At prescribed p the collapse and the sufficient conditions do not force a payment. For separation we choose p **last**. Only the six specified rows are controlled, not all labels or solutions at p. The primes are soluble, not counterexamples to ES.

Review: Internal hostile cross-lab, two Opus 5.5 ACCEPT-WITH-FIXES on `ea7e04782`. [Opus A](../../data/z136/xreview/REVIEW_LIFT_OPUS.md) `330737b10`: §§1–3 algebra incl. RANKS application, §§4–6 congruences, word lists, deletions and uniqueness (asymptotic bookkeeping spot checks); 3361 seed, 518 rank tests incl. p-free, 44 primes for `16/p`, half-bound check below 400. [Opus B](../../data/z136/xreview/REVIEW_LIFT_OPUSB.md) `550f1420b`: §§0–6 incl. ALLOY repeat criterion and two-scale adaptation in outline, not the RANKS import; 7,864 p-use rank tests, 28 primes for `16/p`, half-bound check below 700, 467 algebra examples, 144 doubled-word checks and 11 pair replays (one outside `2∥D`). Neither re-proved the clean-scale inputs, audited the precise STEER exponent, ALLOY §3 or HELIX, or tested the asymptotic construction numerically. Both identified the false p-free sum justification in §§2–3; corrected below, post-review changes not separately audited.

Triage: METHOD-CX / BARRIER-SCOPED.

STATUS delta: none.

**Actual exit.** Fix a prime `p≡1 (8)`. At a positive `R≡3 (4)`, `R<p`, put `N=(p+R)/4`, `Z=pN`. Write `B` for the product of reduced numerator and denominator. For positive rationals ask for

    B(M)B(r) | Z,   B(M)B(s) | Z,   B(w) | Z,    w=r/s,
    w≡−1,           r²≡s²≡−M   (mod R).                                (1)

Thus `r=ga,s=gb` may spend the same factors g in the same direction. We do not deduce the last budget from the first two. **Strict overlap** means `B(M)B(r)B(s)∤Z`. Our separating pair is strict, with `B(M)B(w)|Z` too, and neither root nor reciprocal is integral. A **disjoint pair** below means `B(M)B(r)B(s)|Z`, with the same square test, allowing `r/s≡±1`, repetitions and arbitrary positive rational reserves. One such pair pays by `r/s` for minus and `rs/M` for plus. The disjoint pair of two units `r=s=1` just restates an existing payment.

|Screen|Check|
|---|---|
|F1 odd squares|At an odd square coprime to R in place of p, kept as one letter, all budget primes of N have positive Jacobi symbol at R by reciprocity (`2|N` implies `R≡7 mod 8`); so does the square. No M in (1). No statement on scaled solutions.|
|F2 numerator eight|The substitution `p↦4N` below has a two-bit cost at 2. One branch even gives `16/p`, **not** asserted universal. The separation has odd gcd. No prediction at `8/131,8/241`.|
|F3 composite zeros|p is an indivisible prime letter; no transfer to 4545.|
|F4 restricted controls|Both types are allowed. No universal ★, López or fixed-field claim at 409, 2521 or 3361. For the seed at 3361 see §3.|

## 1. Two monomials at this prime

Every `w≡−1` with `B(w)|Z` pays [VEER](../z134/VEER.md) §6: the other denominators after N are `Z(1+w)/R,Z(1+1/w)/R`. Conversely splitting the remainder `R/Z=1/y+1/z` gives `(Ry−Z)(Rz−Z)=Z²`, so `w=(Ry−Z)/Z` qualifies and is unique up to inversion. Write, in a suitable orientation,

    w=p^e U/V,  e=0 or 1,  (U,V)=1,  N=AUV,  t=(p^e U+V)/R.           (2)

The denominators are `N,pAUt,p^(1−e)AVt`, Type II for `e=0`, I for `e=1`. Their gcd is A by pairwise coprimality of `U,V,t` and `p∤N`.

For rationals on the budget write tildes for replacing p by `4N` (multiplicatively on valuations, not a change to the actual payment). Set

    η=ṙ/ṡ≡−1,       F=ṙṡ/Ṁ≡1   (mod R).

Call (1) **rank one** if these two positive rationals are multiplicatively dependent. Their group is then infinite cyclic: `η=H^d, F=H^(2h)` with `d>0` odd, h integral, `H≡−1`. Indeed H generating the group is itself a product of the two to integer powers and cannot reduce to +1. In rank two these congruences are genuinely independent over the rationals, not assertions about independent residues.

## 2. Collapse at rank one

**Theorem.** A rank-one (1) using the p-letter in at least one of `r,s,M` exists at R iff **some** payment (2) at R satisfies

    (a) 4|A,                or              (b) V even and U²|A.        (3)

The necessity allows either root 1, and may change payment. For sufficiency both roots can differ from 1, with `B(M)B(w)|Z`. The pairs below are strict except in (b) with `U=1`. In particular failure of the *strict* test over all X excludes (a) altogether, and excludes (b) with `U>1` everywhere.

**Sufficiency.** The following table gives `(r,s,M)`. Check `η=w` for `e=0`, `η=4AU²` for `e=1`, and the indicated F; in each case `r²/M≡ηF≡−1`.

|test|e|pair and reserve|F|`B(M)B(r)B(s)/Z`|
|---|---|---|---|---|
|(a)|0|`4U,4V,4p/A`|1|4|
|(a)|1|`p/(4V),1/(4U),A/4`|1|4|
|(b)|either|`2p^e U³/V,2U²,p^(1−e)U²/A`|`η²`|`U²`|

The individual costs in (a) are `Z/V,Z/U` at `e=0`, and `Z/U,N/V` at `e=1`. In (b) they are `Z/2,2p^(1−e)A` because `U` is odd and `V` even. The only possible unit issue `e=0,U=1,V=2` would give `R=3,p≡5 (8)`.

**Necessity.** At any prime `q≠p` put `n=ν_q(N), α=ν_q(A), u=ν_q(U), v=ν_q(V), δ=ν_q(4)`, so `n=α+u+v`. Write `i,j,k` for the q-valuations of `r,s,M`; `i−j=u−v`. The two individual budgets imply

    |i+j|+|i−j|=2 max(|i|,|j|)≤2n−2|k|,
    |i+j−k|≤ n+α.                                                    (4)

Consider the three possible uses of p, swapping roots and inverting both roots and M together as needed.

* **p in M**, exponent +1. Then `e=0`, `η=U/V` and `ν_q(F)≤α−δ` by (4). Unless `4|A`, `2h ν₂(H)<0`. Thus `H` or `1/H` is a payment `U₀/V₀` with V₀ even, `U₀V₀|UV`, taking the orientation `F=(U₀/V₀)^(2|h|)`. The odd primes of `U₀` give `U₀²|A`, which divides the new cofactor `N/(U₀V₀)`, hence (b) for this payment.
* **p in both roots**. Its signs agree by the payment budget. Orient both positively. Then `e=0`, `ν_q(F)≥2(n+δ)−(n+α)=u+v+2δ`. So F is an even integer and dependence forces η or its reciprocal to be an even integer; (b) with `U=1` follows by orienting w.
* **p in r alone**, exponent +1. Then `e=1`, `η=4AU²`. If `d≥3`, the even integer H divides N: `dν_q(H)=δ+α+2u≤δ+2n`; at 2 this suffices for `n≥2`, gives `ν₂(H)≤1` for `n=1`, and `n=0` is impossible. Use `1/H` for (b). Otherwise `F=η^(2h)` and

      δ−α ≤ 2h(δ+α+2u) ≤ 2n+α+δ.

  At 2, `h<0` is impossible and `h=0` gives (a). For `h≥1` the upper bound implies `α≥δ+2u−2v` at every q. Thus `U²|A`, and either V is even or `4|A`.

This proves the equivalence. Without p, rank one requires every prime of `B(w)` to occur at least twice in N: if `n=|i−j|=1`, then `k=0` and `ν_q(F)=i+j` is odd, impossible. Conversely under that restriction one can choose `i=⌈(u−v)/2⌉, j=−⌊(u−v)/2⌋, k=i+j` everywhere, giving `M=rs` with the individual budgets (units allowed). This last statement does not require the separate joint expense `B(M)B(w)`.

**What (3) buys.** Over all R, (a) is equivalent to representability of `16/p` by three positive unit fractions. One direction divides all three denominators by four. Conversely scale a representation by four to represent `4/p`. For prime `p≡1 (4)` a p-free denominator `N<p/2` exists. At least one denominator is a multiple of p by clearing, not all can be, and with two multiples their reciprocals sum to at most `2/p` (equality would require `N=p/2`). With one multiple `pa` and p-free denominators x,y, clearing gives `(4a−1)xy=pa(x+y)`, so `p|4a−1`. Since `p≡1 (4)`, this gives `a≥(3p+1)/4`. If both x,y were at least `(p+1)/2`, the reciprocal sum would be at most `4/(p+1)+4/(p(3p+1))<4/p`. Hence choose such N, necessarily `N>p/4`, and use §1 at `R=4N−p`. The gcd gives `4|A`.

Every (3) already has a disjoint alternative, possibly on a different face. For (a) the primitive coordinates of [ALLOY](../z135/ALLOY.md) (3) are `(A,U,V,t)` for II and `(A,U,t,V)` for I, up to ordering. At least one of `U,V,t` is even, so `16|A(UVt)²`; use ALLOY §2's repeat. For (b), `U>1` gives the repeat already on X at any prime of U (`ν_q(Z)+|ν_q(w)|≥4`), and `U=1` is the disjoint even one-leg branch of ALLOY §3.

**Rarity, not impossibility.** On X, rank two with `R≥(log P)^C` occurs at `≪_B P/(log P)^B` primes in `(P,2P]`, for every B with C sufficiently large. Indeed `ṙ²/Ṁ=ηF, ṡ²/Ṁ=F/η` are independent. This is precisely the input to the elimination in [RANKS](../z135/RANKS.md) §3 *after* its mixed-sign proof of independence. The same 27 layer products, bounded exponents and nonzero eliminated monomial apply since (1) implies each separate budget. That estimate cannot be turned into a pointwise collapse. We next show the distinction persists on actual prime inputs, even with no change of face giving a disjoint alternative for the triple.

## 3. Separation on both labels

For `J≡3 (4)`, `0<J<p`, consider the three budgets

    X: p(p+J)/4,          Y: (pJ+1)/4,          S: p(J+1)/4.

Use J for the congruence in each case. A payment is any positive rational `w≡−1` with B dividing the budget. The interpretations are as in §1, with receiving denominator `(p+J)/4,p(pJ+1)/4,p(J+1)/4` respectively: subtract its reciprocal from `4/p` to leave J over the budget. We also use (1) with these budgets and J.

**Theorem.** For every `0<ε<1` there is `κ>0` and there are arbitrarily large P with at least `P^(1−ε)` primes `P<p≤2P`, `p≡1 (840)`, having the following properties. The least positive quadratic nonresidue ℓ satisfies `ℓ≍_ε log p`. There are two **prime** labels `p^κ<R<L<p` for which:

* Only X at R and Y at L pay among the six rows. Both underlying integers `(p+R)/4,(pL+1)/4` contain ℓ. Each has exactly one payment up to inversion. The two give the **same Type I triple**.
* Up to swapping and inverting both roots with M, exactly one minus pair (1) exists across these rows. It is rank two on X, strictly overlapping in a denominator containing ℓ. Both roots are genuine fractions, and even `B(M)B(w)` divides the budget. There is **no** disjoint pair, either global sign, except two units. In particular no [ALLOY](../z135/ALLOY.md) §1 disjoint paying dependence with nonunit roots is available on these labels.

This controls every in-range presentation of that triple, as checked below (7). No control on other labels is asserted. Compare [HELIX](../z135/HELIX.md) §§3–5, on Y alone.

**Algebra.** Choose g,U,V positive and pairwise coprime, g,U odd. The key identities are

    4g³≡1,    U³≡−g²  (R),        L=(4gU³+1)/R,
    p=4gU²V−R,            D=LV−U=(pU+V)/R.                              (5)

Take `R≡3 (4)`, so L is too. We arrange `g,U,V>1`, `D>0` and `R<L<p`. The two budgets are

    Z_X=p g U² V,         Z_Y=g U² D.                                 (6)

On X take `r=U/g, s=V/(gp), M=1/U` (here the common rational factor is `1/g`). Indeed `w=pU/V≡−1` by (5), `r²/M=U³/g²≡−1`. The three separate costs `B(M)B(r), B(M)B(s), B(M)B(w)` are `gU²,gpUV,pU²V`, but `B(M)B(r)B(s)=g Z_X`. On Y the ratio is `U/D`. The common triple is

    gU²V,       p gU² D,       gU V D.                                (7)

In the §4 construction the first denominator is `(p+R)/4<p/2`, while `L>5U` by the scale choices there, so `D=LV−U>4U` and the last denominator exceeds `4gU²V>p`. Thus only the first lies in the X range. The middle denominator has Y label L; reading it as S would give label `4gU²D−1=pL>p`. Both X and S receiving denominators are required to have labels below p, and the p-free denominators cannot be Y or S slots.

For orientation the small seed `g=3,U=17,V=1,R=107,L=551` gives `p=3361,D=534` and the same algebra (not the size, prime-L, least-nonresidue or genuine-fraction assertions). The hard part of the construction is keeping *all* other factors of V and D from paying for a disjoint pair.

## 4. Picking the primes on two scales

Let T run through the clean scales of [z79 WILD_ES](../z79/WILD_ES.md) §8: for conductors through T there are no zeros in `Re s>1−c/log T, |Im s|≤T⁴`, with sufficiently small absolute c. Write `X₀=T^K`, `P=(T^B₀)^K` with K a sufficiently large fixed constant and `B₀>100K/ε` fixed. We need:

* At scale X₀, for every reduced class modulo `m≤T`, the prime-log sum with a fixed nonnegative smooth bump on `(1,2)` of integral I is between `.8IX₀/φ(m)` and `1.2IX₀/φ(m)`.
* At P, with `m≤T^B₀`, the same bounds with P replacing X₀ hold unless m is divisible by one possible conductor `f>T` of a real primitive character. Even then the upper bound with 3 replacing 1.2 holds.

The first input is [RECIPROCITY](../z120/RECIPROCITY.md) §3 (3): the sum over primitive characters of conductor through T of absolute errors (principal main term IX₀) is `<IX₀/5`. Use character expansion, with distinct inducers and primes larger than the modulus. For the second, apply [STEER](../z111/STEER.md) §4's proof of this input to `T^B₀`, **omitting the character of the possible exceptional zero**. Indeed in `Re s>1−c/log(T^B₀), |Im s|≤(T^B₀)^4` the only possible zero of conductors through `T^B₀` is one real exceptional zero by the classical zero-free region and Landau–Page, with the same sufficiently small c as for the clean scales. Its conductor exceeds T since this real zero would lie in the clean box there. For the others use the Gallagher–Bombieri log-free density input in the precise form [STEER](../z111/STEER.md) (7) (cf. Gallagher, *Invent. Math.* 11, 1970). At height and conductor cutoff `Z=(T^B₀)^4` it counts at most `1+c₁ Z^(c₂ v)` zeros with real part at least `1−v`, hence the exponent `4c₂` below. Partial summation as there gives normalized aggregate error

    ≪ (T^B₀)^((4c₂−K)/2) + K log(T^B₀) ∫_{c/log(T^B₀)}^{1/2} (T^B₀)^((4c₂−K)v) dv + o(1)

with STEER's density exponent c₂, using its same smooth explicit formula and negligible truncation, prime powers and left-half terms. This is below `I/5` for large fixed K. A single omitted character costs at most the principal prime-log sum by positivity. No simultaneous cleanliness at two scales is presumed.

**Small data.** Put `J₀=T^σ` with a sufficiently small fixed σ. By fixed-AP PNT take a prime `ℓ≡3 (4)` between `10^−6 log J₀` and `2·10^−6 log J₀`. Write `W=∏_{5≤q<ℓ}q` over primes, so `W≤J₀^.00001`. By CRT and Linnik take:

1. A prime `R≡11 mod 3·2^k`, `R≡1 mod W`, `R≡4 mod ℓ`, where `J₀≤2^k<2J₀`. Then `R≥J₀` (11 fails modulo 7), `R≡2 (3)`.
2. Writing g₀ for the unique class with `4g₀³≡1 mod R`, a prime U satisfying `U³≡−g₀² mod R`, `U≡1 mod 3Wℓ·2^j`, with `R³≤2^j<2R³`. Both cube classes exist since R is 2 modulo 3.

Choose a prime `b∈[R^.001,2R^.001]`. Require `b≢U (R)` and choose b so that `p≡4g₀U² b mod R` excludes payment on S at R. Indeed any such payment, after inversion if needed, is `p a/c` with `ac|(R+1)/4`: without p the terms sum to at most `(R+1)/4+1<R`. Thus at most `τ(((R+1)/4)²)=R^o(1)` classes of b are forbidden by S. PNT suffices.

**First prime selection.** Put `g=ℓ G` and take G in a progression of step `A₀=6WℓR²`:

    G odd,    G≡1 (ℓ),     g≡1 (3W/5),    g≡3 (5),    4gU³+1≡R (R²).

Then `g≡g₀ mod R`, (5) holds at R, `L≡1 (R)`, `L≡7 (8)`. L runs in a reduced class of modulus `Q₁=4ℓ U³ A₀/R`: at 5, `4gU³+1≡3`, the reason for the special digit there. All of `R,U,A₀,Q₁,Q₀=4ℓ U²·36WℓR` are `J₀^O(1)` with absolute exponents, so fix σ small enough for each to be `≤T^.01`. In particular `R>p^κ` for some fixed κ, `ℓ≍_ε log p`. Take L prime in `(X₀,2X₀]`, so `G≍H₀=X₀R/(4ℓ U³)`, `L>R^1000`.

If f exists, choose a prime `q_*|f`, `q_*∤Q₀`: the odd part is squarefree and the 2-part divides 8, whereas `16|Q₀` and `Q₀<T<f`. Require `q_*∤G`. Also require G squarefree and prime to `b U (R²−1)`. All these restrictions together leave `≫H₀/(A₀ log X₀)` choices of G:

* G already avoids all primes through ℓ by the progression. Among larger forbidden prime factors q the sum of `1/q` is `o(1)`: there are `O(log T/log ℓ)` of them and `ℓ≍log T`. For `q≤T^.1`, `q|G` imposes at most one class at modulus `Q₁ q` for L since q is prime to the step A₀ (R cannot divide G). Thus the first-scale weighted bound removes `o(IX₀/φ(Q₁))` in total. Above `T^.1` count the G progression directly, costing `O((1+H₀/(A₀ T^.1))log T)`.
* For squares of new primes `ℓ<q≤(log X₀)³` use the same estimate with `Q₁ q²`; the fractions `1/φ(q²)` sum to `o(1)`. Larger squares cost `≪H₀/(A₀ (log X₀)³)+√H₀` by spacing in the progression. The bump times the prime log is `O(log X₀)` and `X₀/Q₁=H₀/A₀`, giving the asserted lower bound.

**Second prime selection.** For any retained G let V run in the progression

    V≡1 (4),   V≡3 (9),    2gV≡1 (W),    V≡1 (ℓ),    V≡b (R).          (8)

Then `p≡1` modulo 8, 3 and W; at ℓ it is `−4`. Reciprocity and multiplicativity give least nonresidue ℓ. Via (5), p runs in one reduced class modulo `Q=Q₀ G` (at `gU` it is `−R`, at R it is `4g₀U² b`). No f divides Q, and `Q≤min(T^(B₀/4),P^(ε/2))`. Thus we have the second-scale lower bound. Put `Y=P/(4gU²)`, so `V≍Y`, `D≍LY`.

We can insist that V and D be squarefree, prime to gU, and `b∤V`. They already satisfy `3∥V, 2∥D`, with `V` odd, `3∤D`; at `W/5`, `D≡3/2`, at 5, `D≡2`, and at ℓ, `D≡4^(−1)−1`. At R both are units by the choice of b. For primes `q|bGU`, the sum of `1/q` is again `O(1/log ℓ)=o(1)` by the same count. Excluding q from each of V,D removes `o(IP/φ(Q))` in total by the upper bound at `Q q≤T^B₀` since q is prime to the step `36WℓR` and `q<L`. Here and above the relative totient cost is `φ(Q)/φ(Qq)≤1/(q−1)` even if q already divides Q; nonreduced classes give no primes in the interval. For new primes `ℓ<q≤(log P)³`, each of `q²|V` and `q²|D` costs at most `3IP/(φ(Q)φ(q²))` by the same input at `Qq²`. Larger squares outside the already treated primes cost by progression spacing

    ≪ Y/(WℓR (log P)³)+√(LY) = o(Y/(WℓR log P))

integers V (L cannot divide D). Thus we retain `≫Y/(WℓR log P)` primes. In §§5–6 we may still remove `o(H₀/(A₀ log X₀))` choices of G and, per surviving G, `o(Y/(WℓR log P))` choices of V.

## 5. All doubled words on the two intended rows

For the remaining deletions we give the counting detail, adapting [HELIX](../z135/HELIX.md) §3. A doubled word is a positive rational `E≡−1 mod J`, `B(E)|Z²` for the given label J and budget Z. Both a payment and the two words `r²/M,s²/M` in (1) qualify. We will enforce the following **complete** lists, up to inversion:

    X at R:   pU/V,   U³/g²,   UV²/(gp)²;
    Y at L:   U/D,    4gU³.                                            (9)

All entries satisfy the congruence directly by (5).

**Counting rule.** Group a varying integer of size `≍Y₀`, in one unit class modulo m, into at most five factors `z_j` (empty groups 1) by the exponent j in the word. Let `z_d` be largest. In all applications of this rule `Y₀^(1/5)≫mJ` with room to spare by §4. If the total integer is fixed modulo J too, substitute it to power d and leave `E₀=∏_{j≠d} z_j^(j−d)`. Suppose some `z_j≥J^θ`, `j≠d`, has its nonzero power of absolute degree at most four prescribed modulo J given all groups except `z_d,z_j`, with θ either .0025 or .00025. Even over integers the count is

    ≪ (Y₀/m) J^(−θ+o(1)).                                             (10)

Indeed this factor occupies at most four classes since J is prime. Its reciprocal sum is `≪J^−θ+log(2Y₀)/J` by spacing. Other groups apart from `z_d` cost logarithms harmonically; `z_d` has `O(Y₀/(m∏_{j≠d} z_j))` choices by its class modulo m. Logs are `J^o(1)` since both labels exceed a fixed power of P. A bounded number of choices of exponents or largest group is harmless.

**Two free factorizations.** Put `V=3V′, D=2D′`. On X group `V′` and on Y group `D′` by the digits `−2,…,2`, using `z_j,d,E₀` above. Also group G by the same five digits on either row, with factors `y_j`, largest `y_i`, `E₁=∏_{j≠i} y_j^(j−i)`. These groupings are per word. The full X and Y words are respectively

    U^a G^i ℓ^λ p^c 3^f (V′)^d E₀ E₁,      U^a G^i ℓ^λ 2^c (D′)^d E₀ E₁,

where `|a|≤4` and `|i|,|λ|,|c|,|f|≤2` (here λ,f are digits). First hold G fixed and consider *all* its groupings, numbering `≤5^ω(G)=R^o(1)` by squarefreeness and the divisor bound. Substitute `V′≡b/3` on X (also `p≡−b/U`), or `D′≡−U/2` on Y. Then a large other z-group costs (10) per grouping with

    X: m=J=R,  Y₀=Y,     θ=.00025;       Y: m=J=L,  Y₀=LY,  θ=.0025.

Thus we may remove all such V: `Wℓ≤R^.0001`, `L>R^1000`, so even the Y cost `≪Y L^(−.0025+o(1))` is negligible against `Y/(WℓR log P)`. Only the single indicated progression on `V′` or `D′` is used in each upper count.

**X, remaining small z-groups.** Now allow any tuple of the four other z-groups below `R^.00025`, at most `R^.001` choices. A `y_j≥R^.0025` outside the largest costs (10) with `m=A₀,J=R,Y₀=H₀,θ=.0025` per tuple: G is fixed modulo R, so use the original X congruence with `G^i` replaced by its residue. This removes `o(H₀/(A₀ log X₀))` choices of G even after summing. When all the other y-groups are small too, raise the word to the ninth power, using `g³≡1/4, U⁹≡−1/16`:

    (−1)^a 2^(−6i−4(a−c)) ℓ^(9(λ−i)) b^(9(c+d)) 3^(9(f−d)) (E₀ E₁)^9 ≡ −1 (R).

This is an identity of rationals: on clearing, the two magnitudes are `O(R^(.36+.036+.036) ℓ^36)=o(R)` by the bounds on the y- and z-groups and b. Primes of the groups cannot cancel, since the groups are pairwise coprime and avoid `2,3,ℓ,b`. Thus all digits are constant on each of `G,V′`, and the remaining conditions are

    λ=i,    f=d=−c,    a odd,    3i+2(a−c)=0.

For `i=0` this gives `a=c=±1`; for `i=−2` it gives `(a,c)=(3,0),(1,−2)`, with `i=2` the inverses. These are precisely the X list.

**Y, remaining small z-groups.** Now L varies too. Substitute `G≡−1/(4ℓ U³) mod L` to get

    (−1)^(i+d) ℓ^(λ−i) U^(a+d−3i) 2^(c−d−2i) E₀ E₁ ≡ −1 (L).

If this is **not** an identity of rationals, fix the other z-groups through `(2X₀)^.0025`, at cost `O(X₀^.01)`, and all y-groups except `y_i`. The latter four have product `≪H₀^.8` since G is of size H₀, hence cost `O(H₀^.8 log³ H₀)` by harmonic sums. Now L divides a fixed nonzero integer of size `X₀^O(1)` after clearing, and determines G. Thus the loss of G choices is at most `X₀^(.01+o(1)) H₀^.8=o(H₀/(A₀ log X₀))` by §4. The identity case forces all digits constant on each of `G,D′` by the same coprimality argument, this time avoiding `2,ℓ,U`. Hence

    λ=i,    i+d odd,    a+d=3i,    c=d+2i.

At `i=0` this gives `a=±1, c=d=−a`; at `i=1` only `a=3,d=0,c=2`, with the inverse for `i=−1`. Larger absolute i cannot occur by the digit bounds. This gives the Y list.

## 6. The four other rows and why the overlap cannot be removed

S at R was excluded in §4. For S at L, the same argument gives at most `L^o(1)` classes of p modulo L. Since `(4gU²R,L)=1`, counting V just in `b mod R` costs `≪(Y/R)L^(−1+o(1))`.

* **Y at R.** Group `Z=(pR+1)/4=gU² R V+(1−R²)/4` by payment digits `−1,0,1` (allocate prime occurrences separately if necessary). It is fixed in a unit class modulo `m=gU²R²` by `V≡b (R)`. Indeed `ℓ∤R²−1` by construction, `(G,R²−1)=1` and `U>R²`. Its value modulo R is `1/4`. After substituting the total, if all other groups are below `R^.0025` the congruence `(1/4)^d E₀≡−1` is impossible by positivity and size. Apply (10) at `J=R,Y₀=PR,θ=.0025`.
* **X at L.** Group `N′=(p+L)/4=gU² V+(L−R)/4`; this lies in one unit class modulo `m=gU²R`. At `gU` use `LR≡1 mod gU` and the preceding coprimality; at R use `4N′≡1−b/U≠0`. Replace the possible p-letter by `4N′`. For each of its three signs (exponent `−1,0,1`) a payment requires a monomial `4^e ∏ z_j^j≡−1 (L)`, with at most three groups of digits `j=e−1,e,e+1`. If the largest group has nonzero digit, count it with both moduli m and L by CRT since `(m,L)=1`; this costs `≪(P/m)L^(−1+o(1))` including harmonic sums on the other groups. Otherwise some other group with nonzero digit is `≥L^.0025` by positivity and size. The count in (10) with `J=L,Y₀=P,θ=.0025` applies directly (no substitution needed as `d=0`).

In both bullets `Y₀/m≍Y/R`; the counts are negligible as in §5. Using just one surviving G gives `≫Y/(WℓR log P)≫P^(1−ε)` primes by the bound on Q.

**Reading (9).** The four nonpaying rows cannot carry a disjoint pair since either sign gives a payment by §0. On each remaining row only the first listed word, called canonical up to inversion, has cost dividing the undoubled budget. For any two roots each individually funded with the same reserve M, the digit of its doubled word at a prime with budget exponent n is `2i−k`, where `i,k` are the root and reserve valuations and `|i|+|k|≤n`. At `n=1` this digit determines both valuations: `±2` spends the prime on the root, `±1` on M, 0 on neither.

On X each noncanonical word (not the payment or inverse) spends ℓ on its root; the canonical words do not spend it at all. On Y each noncanonical word spends 2 on its root while canonical words use 2 on M: here `2∥D` is essential and follows from `L≡7 (8)` and `V≡U≡1 (4)`. Two noncanonical words therefore cannot be disjoint. Even without disjointness a common reserve precludes mixing canonical and noncanonical words, since the digit at p on X, or at 2 on Y, is odd only in the canonical case, and its parity is determined by M. Two canonical words must have identical signs by the common reserve digit at p or 2, respectively. Their root valuations then agree everywhere and vanish except possibly at U. At U, `n=2`; a common nonzero root valuation would require also a nonzero reserve valuation there by the odd digit, exceeding the joint budget. This excludes every disjoint pair except two units.

Finally for a minus pair the quotient of its two doubled words is the square of the payment. Two canonical words would need opposite signs, impossible by that same reserve digit. On Y the other possibilities fail by the exponent at ℓ. On X the exponent at ℓ leaves only the last two words of (9) with matching signs up to the allowed symmetries. The `+3` digit at U forces `i=1,k=−1`; the `+1` in the other word then forces root valuation zero. All other digits determine both uses at once. This recovers exactly (5)–(7), and proves uniqueness. This pair really has rank two: `η=4gU³`, and `ṙ²/Ṁ=U³/g²` is independent of it already at 2 and U.

**Gap.** At an arbitrary prime (3) is a test of actual factors, not a way to supply them. In (5) the free V pays for primality *after* the two cubic congruences are arranged. With p fixed we would need `4gU²|p+R` at those same congruences or a different source of rank two. No contradiction to simultaneous failure over all labels is obtained.

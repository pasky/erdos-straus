Result: Every sufficiently large least nonresidue q allows an exact-payment obstruction through exp(q^δ) for fixed cap, not just to polynomial height, unconditionally with one opaque tail and under Dickson with every actual factor available. Label: PROVED (Mertens, fixed-AP PNT and Brun–Titchmarsh; §4 also z68 Q); unrestricted prefix exclusions CONDITIONAL on ordinary Dickson.
Scope: A sequence of primes chosen after q and the cutoff. Not a lower bound for unrestricted e*, not a claim about all primes of least nonresidue q, and not ES. §4 separately treats small roots rather than small cap.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

# Payment at the actual target

## 1. Statement; what is being tested

Fix a prime `p≡1 (840)` and write `q` for its least quadratic nonresidue. The additive window on the principal face is `m=4K−p`, `K=x`. For `p/4<x` allow the other two faces as well: throughout, `m` means the **reduced numerator** of `4/p−1/x`. For a capped completion, `y` is a positive integer and `z` positive rational, with reduced denominator `r²`, `(r,2p)=1`, `rad r|y`, and `v_l(r)≤E` at every prime. Cap zero means an actual integral solution with that x.

**Theorem A (exact targets).** There are absolute constants `A>0` sufficiently large, `c>0` sufficiently small such that for **every** sufficiently large prime `q` and integer `0≤E≤c√log log q`, put

    δ=exp(−A(E+1)²),     Y=⌊exp(q^δ)⌋,     H=4Y².

* Unconditionally there are infinitely many such primes `p>10H` of least nonresidue exactly q, for which at **every** level `m≤Y` the following hold. On the static face there is no cap-E completion. On each moving side, the part supported above H is squarefree; every cap-E completion must use at least two of these prime occurrences with **different** signed digits (zero included). In particular all digits at primes ≤H with their actual valuations, plus one arbitrary common legal digit on the entire remainder and the full p-axis where available, do **not** pay the target. This includes the unforced levels.
* **Conditional on Dickson** for finite admissible affine-linear tuples, one can instead arrange that at **every** such level and on all three faces there is **no** cap-E completion at all, even using every actual factor separately. No bound on p in terms of q. At cap zero this applies to *each coordinate* of an integral solution, not only its least one.

Here `δ` is constant at fixed E, and even at the moving endpoint `q^δ≥exp(√log q)` by taking c small and then q large. In particular for every fixed power `B` one can preclude the whole `m≤q^B` prefix with caps tending to infinity. This is a different trade from the larger growing cap through `q^(2−ε)` for almost all q in `notes/z84/CAP_TO_ZERO.md` §4. The inputs below are elementary except for standard prime distribution and the stated use of Dickson. No effective onset is claimed.

**Screen.** This targets the particular `−1`, not full generation or a worst-letter guarantee (`notes/z84/BUDGET_MULTI.md` C/E). `notes/z85/CAP.md` B at the log-q scale uses `log m≪(log q)²/log₂ q` even without GRH, much smaller than `log Y`. Keeping such window sizes and dropping the Euler power to obtain a bounded cap at every p would contradict Dickson, regardless of synchronization, local orders, changes to the chosen carriers, and collisions between paid words. There is also an unconditional obstruction to a uniform large-tail digit at these sizes. This last distinction matters: taking the squarefree kernel of the unplanted tail and raising it to a common power is a uniform-digit operation on the squarefree tails in A. The z85 bound is **not** a bounded cap. The prescribed-carrier packet `notes/z81/CAP_ZERO.md` P at carrier q has cap bounded *in terms of q*, not by our E. Nothing says one can fix q, increase E arbitrarily, and still exclude the prefix. Nor is `Y` comparable to a power of p in this construction.

## 2. Paying for the cancelled p-power

At `m≤Y` and `p>10H` the coprime residual `m/B` has one of the following forms (`z84 CAP_TO_ZERO` §4):

| x | B | side |
|---|---|---|
| `K=(p+m)/4` | `pK` | moving |
| `pA₀`, `A₀=(m+1)/4` | `pA₀` | static |
| `pK`, `K=(pm+1)/4` | `K` | moving, inverse |

Indeed at `p|x`, write `x=pA` and test `p|4A−1`; always `m≡3 mod 4`. A completion requires a signed product on B equal to `−1 mod m`, with digits at `l^v∥B` in `[-v,v]` and also `v+2,…,v+2E` in steps of two when `l∤2p`. This is exact: put `T=my−B`, so `z=By/T`, `T/B≡−1 mod m`. A prime dividing T but not B is absent from y and would violate linkage. At `v_l(T)>v` one has `v_l(y)=v`; hence the positive excess over `2v` must be allowed denominator debt. Conversely reconstruct `y=(B+T)/m`, `z=By/T`.

Choose p initially as independent random local units through H. Take `1 mod 8`, `1 mod 3,5,7`, uniform squares at every other odd prime except q, uniform nonsquares at q, and uniform higher lifts everywhere. This is a product probability on local digits, not sampling integer primes. A unit class mod n supported there costs at most `O(1)2^{ω(n)}/φ(n)`. Write `D` for the whole H-smooth part of a moving side K, and formally `W=K/D`. Only the residue of W mod m is required: `p/(4D)` on the first face and `1/(4D)` on the inverse face. For a common tail digit j in `{-1,0,1,3,…,2E+1}`, the exact test is

    p^i L = −1 mod m,         L=4^(−j) ∏_{l^v∥D} l^{d_l−jv},             (1)

where `i=j+e`, `e∈{-1,0,1}` on the first face and `i=0` on the inverse. The digits `d_l` are as above. The requirement that D divide the moving side fixes one class mod `4D` for each m, since `(m,4D)=1`.

Every odd prime `l|D` has `(l/m)=(p/l)` by reciprocity and the side equation; if `2|D` then `m≡7 mod 8`. Consequently `q|D` or else `q|m` **and** `i≠0` is necessary, since `(−1/m)=−1`. On the static face all letters on `A₀` are positive by the same calculation with 1 instead of p; there `q|m` and a nonzero p-digit are necessary. Mere signs are never used as sufficient.

We detail the only difficult cost. Put `h=2E+5`, `U=log H`, `T₀=exp(4U²)`. Use `exp(O(h²))` with absolute constants. For `i=0`, let `N(L)` be the sum of the positive numerator and denominator in lowest terms. Then `m|N(L)`, and uniformly in legal j,

    Σ_{D≤T₀, q|D} 4^{ω(D)}/D · Σ_{d_l} τ(N(L))
        ≪ q^(−1/2) (2U)^{exp(O(h²))}.                                 (2)

No primality of a complementary factor or distribution of its individual discrete logarithms enters this estimate.

**Elementary divisor average used in (2).** If `X≥2`, `1≤d≤2h`, `a,b` positive coprime, and `n(x)=ax^d+b≤(2X)^J` on `[X,2X]`, `J=O(h²)` with a fixed absolute implied constant, then

    Σ_{X≤x≤2X, (x,ab)=1} 4^{ω(x)} τ(n(x)) ≪ X (2 log(3X))^{exp(O(h²))}.

To see this take X integral and increase J to a positive integer. Factor `n≤X^{2J}` into primes with multiplicity. There are at most `4J` primes larger than `√X`. Greedily group the remainder into products `≤X` ending each group when it first reaches `√X`, except possibly the last. There are at most `4J+1` groups. By submultiplicativity,

    τ(n)² ≤ 2^{8J} Σ_{d'|n, d'≤X} τ(d')^{8J+2}.

On units there are at most `(2d)^{ω(d')}` root classes mod `d'`: primes dividing ab have no such roots, otherwise use cyclicity at odd prime powers and the two cyclic factors at powers of 2. Each class occurs at most `3X/d'` times. The harmonic sum of `τ(d')^s (2d)^{ω(d')}`, `s=8J+2`, is bounded by `(2 log(3X))^{exp(O(h²))}`: one can use `(1+v)^s≤binom(v+2^s−1,v)` (induct on s by convolution, taking the two half-alphabets; alternatively the ratio test uses `(1+1/(v+1))^s≤1+(2^s−1)/(v+1)` by convexity). Thus `τ^s≤τ_{2^s}`; multiplying by `(2d)^{ω}` is dominated by `τ_{2d·2^s}` by putting all occurrences of each prime in one of `2d` disjoint alphabets. The elementary harmonic sum of `τ_k` up to X is `≤(1+log X)^k`. Apply Cauchy with the second moment of `4^{ω(x)}` bounded by the same elementary divisor sums. This proves the average.

**Proof of (2).** Put into a core R all factors at 2 and q and all full prime powers with valuation ≥2. On the other primes, each occurring once, group by the signed exponent `d_l−j`; write the products as `x_s` for `|s|≤2h`. There are `O(h)` groups. The neutral `x₀` does not affect L. Summation over any free group with weight `4^{ω(x)}/x` costs `≤(1+log T₀)^4`. The core contribution to either numerator or denominator of L, including 4, is at most `R^{O(h)}` since `R≥q`. Let V be the maximum of the nonneutral groups, 1 if none.

If `V≤2R`, then `N(L)≤R^{O(h²)}`. Here `τ(N)≤2^{exp(O(h²))} R^{1/8}`: e.g. use `τ(N)≤N^σ 2^{exp(O(1/σ))}` for `σ` a sufficiently small constant times `h^−2`, obtained by absorbing every prime `l≥2^{1/σ}` into `N^σ` and bounding `sup_v(v+1)2^{−σv}≪1/σ` at each smaller prime. If `V>2R`, select a maximizing group `x_s`, `s≠0`, and dyad `X≤V<2X`. Given all other groups and core digits, `N(L)=a x_s^{|s|}+b` with coprime positive a,b and `(x_s,ab)=1` by disjoint supports. Even on the whole dyad the size is at most `(2X)^{O(h²)}`. The average just proved pays for this group after division by X. There are `O(h log T₀)` choices of group and dyad. Thus it remains only to sum

    Σ_R R^(−7/8) 4^{ω(R)} ∏_{l^v∥R}(2v+1+E) ≪ q^(−7/8) exp(O(h)).

This follows from the required positive q valuation and the convergent product `∏_{l≠2,q}(1+O(h/l^{7/4}))`; 2 costs `O(h)`. Combining gives (2). ∎

## 3. Simultaneous selection

Large D may first be discarded. At fixed m the chance `D>T₀` is bounded by

    ≪ T₀^(−1/U) ∏_{l≤H} (1+Σ_{v≥1} 2 l^{v/U}/φ(l^v)) ≪ H^(−4) U^{O(1)}

by Rankin and Mertens, since `l^{1/U}≤e` and the geometric tails are uniformly bounded for H large. Even over both sides and all m this is negligible. For the other D use `2^{ω(D)}/φ(D)≤4^{ω(D)}/D`. When `i=0`, (2) sums the probabilities of all hit classes over m, since `q|D` is necessary. For `i≠0` there are at most `h^{ω(m)}` roots for p mod m. By CRT with `4D`, the total probability is bounded by a constant times `O(h)` copies of

    Σ_{D≤T₀, m≤Y, q|Dm} 4^{ω(D)} ∏_{l^v∥D}(2v+1+E) · (4h)^{ω(m)} / (Dm)
       ≪ q^−1 (2U)^{O(h)}.

Indeed the harmonic Euler products have local factors `1+O(h/l)` and the required q-factor removes the 1. At the static face the harmonic sum over `q|m` is bounded by

    ≪ Σ_{m≤Y, q|m, m≡3 (4)} 4^{ω(m)} ∏_{l^v∥A₀}(2v+1+E) / m
       ≪ q^(−1/2) (2U)^{O(h²)}.

Apply Cauchy: the `16^{ω(m)}` sum has the q gain, and for the other sum use `m≥3A₀` and the harmonic Euler product of the squared weight.

Thus the total bad probability is `o(1)` since `exp(O(h²)) log(2U) ≤ (1/4) log q` by first taking A large enough and c small enough. All valuations and tests on a surviving profile are fixed by a finite progression, since there are finitely many levels and D are bounded. Include every prime through H in its modulus M with enough precision to keep the residual tails units there. Primes in this progression have the required least nonresidue by reciprocity.

For the unconditional assertion take large primes `p∈(P,2P]` in the progression. For each of the at most `2Y` moving sides remove primes where a prime `l>H` divides the side twice. Up to `l≤P^{1/4}` the relative cost per l is `O(1/φ(l²))` by Brun–Titchmarsh in one class mod `M l²` and fixed-AP PNT; the implied constant can be absolute by taking P sufficiently large after M. For larger l up to `O(√(PY))` count integers in the class mod `l²`, costing `O(P^{3/4}+√(PY))` per side. In total the relative loss is `O(Y/H)+o_{P→∞}(1)` and arbitrarily large eligible primes remain. For the conditional assertion use Dickson instead, on p and the `K/D` of each moving side as linear forms in the progression parameter. Their rational roots in p are distinct (`0,−m,−1/m`); at primes through H all are units, and above H they have invertible slopes and fewer forms than the prime. Thus for infinitely many p the tails are primes exceeding H, and (1) is the entire legal box. This proves A. ∎

## 4. A height obstruction independent of the window cutoff

**Theorem B (small root, not small cap).** Fix `0<θ<1/9`. At **every** sufficiently large prime q one can take **any** finite cutoff Y after q and exclude `r≤q^θ` through Y in place of `cap≤E` in both bullets of A, with `H=4max(q,Y)²`. Separately this holds for every fixed `0<θ<1/3` at all but `o(Q/log Q)` primes q per large dyad `[Q,2Q]`, **uniformly** over the subsequent cutoff. This uses `Z68_PC2.md` §3.1 Lemma Q and classical divisor bounds. No positive bound on the density in p is claimed for the Dickson clause. One is not fixing p and then sending Y to infinity.

This time let p be 1 to high enough precision through H away from q and vary a single nonsquare unit at q. Put `A₀=(m+1)/4`. At every prime other than q through H the moving sides have exactly the valuations of `A₀`; this is ensured by congruences chosen for the whole finite prefix. In a bounded-root word strip the excess square `r²` from the signed product. The remaining paid exponents have absolute values at most the corresponding valuations. In particular neither q nor a tail above H can carry an excess, so the common tail digit must be `0,±1` on a nonempty squarefree tail. The formal test may allow all three. Two incidences remain:

1. `q^a∥m`, `a≥1`. The small part is exactly `A₀`, the moving remainder is `p` or 1 mod m. Thus any hit on any face requires `p^i r² X/Y₁=−1 mod m` with `XY₁W₁=A₀`, `1≤|i|≤2` (`i=0` is impossible by Jacobi). At primes other than q in m the p digit is 1, so `m/q^a | r² X+Y₁`. Hence for `C=q^a` we have

       4XY₁ZW₁ = C r² X + C Y₁ + Z.                                  (3)

   Each solution fixes m and at most two classes mod C for each i.
2. `q∤m`. Then `p≡1 mod m` and the static box fails by Jacobi. If q does not divide the moving side, its tail equals the q-part of `A₀` mod m, itself Jacobi-positive, and all letters fail. Otherwise `q^a∥K`, `a≥1`, `q∤A₀` (since `p≢1 mod q`), and the remainder is `q^(−a)` mod m. The word is `q^j r² X/Y₁`, `XY₁W₁=A₀`, with `j=d_q−a j_tail`, `|d_q|≤a`, `|j_tail|≤1`. Thus `|j|≤2a`, and in fact `|j|≤2a−1` since j is **odd** by Jacobi. Thus `4XY₁ZW₁=αX+βY₁+Z` where `α=r² q^max(j,0)`, `β=q^max(−j,0)`. Every solution fixes m, hence one digit `−m` or `−1/m` mod `q^a` on the respective moving side. Large powers of q are not truncated here.

The cited lemma bounds the number of positive solutions to `4XY₁ZW₁=αX+βY₁+Z` by `≪_ε(αβ)^{2/5+ε}`. In case 2, `a−(2/5)|j|≥a/5+2/5≥3/5` by oddness. Summing classes with probability `O(q^−a)` over a,j and `r≤q^θ` costs `≪_ε q^{−3/5+9θ/5+O(ε)}`. In case 1 the analogous bound is `≪_ε q^{−1/5+9θ/5+O(ε)}`. The sums are geometric after the initial terms. This proves the claimed positive saving for `θ<1/9` on choosing ε small.

For the improved dyadic version use a **divisor switch before counting C** in (3). For fixed r and `C≤V`, if `r² X≥Y₁` then `Y₁ Z W₁≤2Vr²/3`, and

    r² X+Y₁ | Z(r²+4Y₁²W₁).

Hence at fixed `Y₁,Z,W₁` there are `(Vr)^{o(1)}` possibilities for X, and C is determined. Otherwise `XZW₁≤2V/3` and `r² X+Y₁ | Z(1+4r² X²W₁)`, so fix `X,Z,W₁` instead. Both divisibilities follow by multiplying out (3). There are at most `Vr²(Vr)^{o(1)}` solutions altogether, even allowing **every integer** C. At each `a=1,2,3` take `V=(2Q)^a`. Weight by `O(Q^−a)`, sum r, and divide by the number of dyadic primes. This costs `Q^{−1+3θ+o(1)}` in mean. For `a≥4` use Lemma Q as before, saving at least `4/5−9θ/5−O(ε)` even pointwise. Markov's inequality suffices. The series charged all m, without Y, which gives the order of quantifiers. Finally select finite precision at q after choosing a good local digit (avoid exact roots of the finitely many moving forms, a null set), and apply the last paragraph of §3. ∎

At fixed q, A cannot take arbitrarily large Y by this proof, and B forbids only small **numerical** roots; a squarefree prime root in `z81 CAP_ZERO` HC may vastly exceed this threshold. P at carrier q uses root a positive power of q in the large-q regime, also outside B.

## 5. Constructive round: change the carrier in the cubic pairing

A direct attempt at HC (`notes/z81/CAP_ZERO.md` §6) was to trade a cubic factor for its complement **after eliminating the carrier**, then spend the original cofactors at a different window. Here is the resulting transport and its precise limitation. All of this section is at fixed p. It does not need HC distribution.

**Complementary-window lemma (PROVED).** Let `p≡1 (8)` be prime, `t≡2 (4)`, and `j,b` positive odd integers with `(j,tp)=1`, `p∤bk`. Suppose

    k=(b+j)/t ∈ 4ℕ,       j | tp+b,       b h = (tp)²−tpj+j²

with positive integer h. These equations hold at large HC hits: take `t=2d`, `s=(tp+b)/j`, `m=b(s+1)/t` so `p+m=ks`; `b|Φ₆(s)` gives the norm divisibility. In the HC boxes `b` is prime larger than t and `j<t<p`, ensuring the stated coprimalities. No primality of the new carrier is needed.

The partner

    k'=(h+j)/t,       s'=(tp+h)/j,       u=(s'+1)/t=(p+k')/j

is integral, with `k'≡3 (4)`, `4|u` and `gcd(h,u/4)=gcd(h,3)`. At the new window `k'` the side `K'=(p+k')/4=j u/4` supports the exact target via `j/h` **iff** `h=1` or `3`. This is a genuine cap-zero transfer on this subfamily, not new ES coverage beyond the classical Type II parametrization. The criterion is for this particular ratio, not the whole box.

Indeed `b≡−j mod t`, `b≡−tp mod j`. The norm identity then gives the same congruences for h. Since `j≡−b mod 8`, `h≡5b+t mod 8`; thus `h+j≡3t mod 8`, proving the parity assertions. We have `h| (tu)²−3tu+3` by substituting `tp≡j(tu−1) mod h`, as `(h,j)=1`. Any common divisor with u therefore divides 3; if `3|h`, `3∤t` and reduction mod 3 forces `3|u`. Also `bk'=tp²−jp+jk`, so `p∤k'`. Now `j/h≡−1 mod k'` as `(h,j)=1` and `j+h=tk'`. Spending the two digits requires `jh|K'` (the p-axis cannot help since `p∤jh`), exactly the stated criterion. In the permitted cases use

    x=K',     y=pK'(1+j/h)/k',     z=yh/j.

The construction is visible without a cubic seed: e.g. if `p≡1 (24)` and `2p+3` has a divisor `j≡19 (24)`, then `k'=(j+3)/2≡3 (4)` and `p+k'=j((2p+3)/j+1)/2`, with the complementary divisor `23 mod 24`. Hence `12j|p+k'` and `j/3` pays. Here `k'<p`. This is the Type II line with `a=3,c=2`, not a statement that factorization in such classes is forced.

**Why even other signed words at this partner do not rescue the HC boxes (PROVED).** For `j<t`, `t≤2p^.02`, `k≤p^.04` and sufficiently large p, the **entire** integral completion box at `x=K'` is empty. This includes the stated HC range. Indeed

    (p²−p)/k ≤ k' = (tp²−jp+jk)/b < tp²/b.

Thus `k'>p` and `K'+1<k'`. A neutral paid ratio `U/V` with `UV|K'` cannot hit since `U+V≤K'+1`. After inversion, a hit on the p-axis would require `k'|pU+V`. Write `l=K'/U`, so `V|l`, and `pK'/l ≥ k'−V ≥ k'−K'` gives `l≤p`. Then

    e=(p²+4lV)/k' ∈ ℕ,       e≡3 (4),       k−1 < b/t < e ≤ 6k.

In particular `e≥k+3`, so `4l²≥4lV>3k'`. On the other hand `l|p+k'`, `(l,p)=1` gives `l|p+e` by the displayed equation. Eliminating p modulo l now forces

    l | t e(e−k) + j(2e+k),

by `b(p+k')=tp²+(b−j)p+jk`. This positive number is `O(t k²)`. In the HC application `t≤2p^.02`, so this contradicts `l≫p/√k`.

No conclusion on the original HC discrepancy sum, nor on windows obtained by further changes, is drawn. In particular this is not the earlier obstruction to preserving a large-prime ratio in `notes/z82/CAP_TO_ES.md` C: the new x changes with the two factors, and even ratios using unrelated primes were tested.

## 6. Large factors, scope and replay

The unconditional part of A really leaves an escape. Holding **the very same finite progression** from §3, one can arrange integral completions at every moving window simultaneously by exposing one new prime per side. For each such side pick a different prime `L>H`, `L≡−1 mod m`, prime to M, by Dirichlet. At L prescribe the unique unit digit making the side divisible by L. The enlarged progression is reduced, so there are infinitely many arbitrarily large prime inputs as before. On either side the single digit L pays `−1` with exponent 1, giving `y=B(1+L)/m, z=y/L`. These are different p's than the Dickson failures. This comparison shows exactly what cannot be inferred from small factors and one common tail; it does not let us prescribe such a factor at a given p.

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit digit q; in (1) a square at all relevant primes makes the whole left side Jacobi-positive. Static-side positivity for `3≤m≤499`, `m≡3 (4)`, replayed. No statement about composite scaling.|
|F2 numerator eight|The side equations and divisibility `4∣u` are for 4 only; no `8∣u` deduction. Direct sorted search gives no positive triple for `8/n`, `n=11,17,131,241`. No even-C conclusion on `data/z58/screens/r8_zeros_1e10.txt` or the two later record zeros.|
|F3 composites|The prime-input split does not assert a letter or a solution for the 285 composites in `data/z58/screens`, `4545`, any `Z₇` or `17401609`.|
|F4 primes|The moving reduction (1) is tested at all fourteen `(★)` zeros in `data/z58/screens/star_prime_zeros.txt`, plus `2521,3361,21841,76441`. No `(★)` or good-word positivity assertion at any prime, including the 38 restricted zeros or `3153419441929`.|

**CERTIFIED, finite controls (one lane engine, no independent replay).** `ulimit -v 1000000; timeout 60 uv run --offline --no-project python -B scripts/z86_payment.py`. Trial division, integer modular arithmetic and exact Fractions. For F4 the script checks one exposed prime power at a time with a complementary block, on both sides for `m≤127`, not solution counts. At `p=5174401`, `m=3`, `K=1013·1277`, both p and the whole cofactor are 1 mod 3, but one actual large factor pays. The two cubic examples `(p,s,h)=(51241,1761665729,1),(74761,577853209,3)` have exact reduced denominator `s²` and transfer to integral `x=12814,18708` with ratios `149/1,1559/3`. The broader cubic pairing at `p=13441,t=74,j=15,b=60961,s=70373,h=16228111` gives a miss at `x=58185,k'=219299` by testing all 189 divisors of `(px)²` against `−px mod k'`. These are checks of the algebra, not examples in the asymptotic HC boxes or tests of Dickson.

**FRONTIER §4.** B1–B2: A permits a growing list, testing divisibility in one integer, not pooling primes across shifts. B3–B4: no two-sided estimate or uniform mark budget; the denominator cost is an upper bound on the chance of a *particular-target* hit in the specified box, summed over legal words including collisions. B5–B6: the square screen and the random-digit argument above are for an obstruction, not a positive inference at a prescribed prime. No reflection, logic, Brauer argument or near-square exception is used. At fixed p the missing constructive ingredient is a residue of a proper factor of the unplanted part of one side, or a later window than A, not merely an order in its generated subgroup. Neither cap zero nor uniformly bounded cap is proved.

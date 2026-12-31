# AGGREGATE — when X and S share the p-letter

## §0

Result: On selected hard primes the optimal order `log p/log log p` of prime labels can share **the very same and only** doubled word on X and S up to inversion while all three faces miss; at each prescribed prime all such overlaps have polynomial height, and some launch orbits are separated from any prescribed finite collection of rational targets even with a free slot or ray change.

Label: PROVED elementary §§1,3. §2 PROVED rel. PNT in fixed progressions, Bombieri–Vinogradov, Siegel–Walfisz, divisor bound, reciprocity; growing count also rel. Gallagher (G0),(G1) with Landau–Page as qualified in [H4](../../H4_NOT_POLYLOG.md) §5 Lemma 7b. §4 PROVED rel. Dirichlet, Chebotarev, Brun–Titchmarsh, PNT and the prime ideal theorem with GRH error under Lean-checked Dedekind ERH ([z99](../z99/LIT_UPDATE.md) §1, unrefereed) for `ℚ(ζ_ℓ,p^{1/ℓ})`, used only in the Hooley tail for existence of q. Pivot statements also rel. [HSUPPLY](../z113/HSUPPLY.md) §§7–10. CERTIFIED small tests §§1,3: [Python](../../scripts/z136_aggregate.py), independent checks below.

Scope: Method counterexamples, not ES failures. §2 chooses p last; §4 chooses sources, not all sources. No priority claim. The grade-two idea for Y is from the concurrent PORCH lane via the director; the calculation needed here is included.

Review: Cross-lab Opus 5.5 [A](../../data/z136/xreview/REVIEW_AGGREGATE_OPUS.md) `bab9ebb75` and [B](../../data/z136/xreview/REVIEW_AGGREGATE_OPUSB.md) `efacb0443`, both ACCEPT-WITH-FIXES on `1e2342888`. A checked §§0–3 by hand, B §§1–4 including the exit and prime input; both ran the author script and independently checked all 12 slot misses. A's second C engine covered the entire 3361 product test (shared, rederived high-h reduction; different enumeration), plus small-prime comparisons. B brute-forced boxes at five smaller primes and `x,y≤2400` at 3361 (beyond the box B relied on the hand-checked split); also checked four toy lowerings without the full marker/primitive-root requirements. No end-to-end §2 array or §4 marked construction replay; estimates checked to orders of magnitude, not explicit constants, original input proofs/literature or priority. Post-review edits not separately audited.

Triage: METHOD-CX / BARRIER-SCOPED.

STATUS delta: none.

**Actual exit.** For a prime `p≡1 (4)` take positive integers `x,y` prime to p, `R=4x−p>0`, `T=4y−1`. A positive reduced word `w≡−1` at R or T pays if its cost (numerator times denominator) divides `px` or `py` respectively: it splits `4/p−1/x=R/(px)` or `4/p−1/(py)=T/(py)` as in [BRACE](../z135/BRACE.md) §1. To pay **both** slots x and py in one triple, the exact requirement is

    H=(RT−p)/4 > 0,       H | h²,       h=gcd(x,y).                  (1)

Indeed the remainder is `H/(pxy)`, `p∤H` when T is prime to p, and `H=4xy−x−py` has gcd h with each of x,y, so `H|xy` iff `H|h²`. We require `p∤T` throughout. There is no upper cutoff on R,T unless stated. In particular we are not treating the unbounded auxiliary launches as in-range labels.

## 1. The armed test

An armed overlap means, up to inversion,

    w=U/(pV),    (U,V)=1,      UV | h²,      R,T | F=U+pV.          (2)

These are exactly common doubled words on X and S: every prime dividing y has Jacobi sign + at T by reciprocity (for 2 use `T≡7 (8)` if y is even). Thus S must use the p-letter to odd exponent, exactly once. A word exists for fixed U,V precisely by taking divisors R and T of F congruent to `−p,−1` respectively modulo `4d`, where `d=∏ℓ^{⌈v_ℓ(UV)/2⌉}`; retain the p-unit conditions. This costs a **class**, not just a sign. With `UV|4h²` in place of `UV|h²` call (2) enlarged, still requiring the displayed p-letter.

In particular (1) is equivalent to an **enlarged** overlap with `V=1, F=RT`: take `U=4H`. In the ordinary test this diagonal even pays `16/p`, since `h|H` and `4H|h²` imply `4|h,4|xy/H`. The general product test `F=aRT` (automatic for some integer a when R,T coprime) does **not** enjoy the [BRACE §1](../z135/BRACE.md) X/Y descent. Its sign split is exact in (2):

* `a=V` gives `a=V=1` by coprimality.
* `a<V` gives `RT>p`, but (1) can still fail.
* `a>V` gives `RT<p`. Indeed `u=(U,h)` divides `a−V` by reduction modulo u and `U|u²`. If `u<p` then `U<p(a−V)`; if `u≥p` then `RT≥(4h−p)(4h−1)>h²` whereas `U+pV≤h²+pV<aRT` (use `RT>h²,p`), impossible.

**Two overlaps with positive remainder, all six slots missing at each.** Each entry is `(p; R,T; U,V; a)`:

    (193; 127,19; 1,25; 2),          (2521; 611,347; 9,841; 10).

Both have coprime labels `<p`, `UV=h²`, `RT>p`. All X,Y,S at **each** label miss. At L those budgets are `p(p+L)/4,(pL+1)/4,p(L+1)/4`. The script checks the sets of divisor residues for disjointness from their negatives, equivalent to absence of an affordable ratio. Their sizes in order are respectively `(16,6,12),(4,4,4)` and `(16,6,12),(8,8,8)`. Even either launch at 193 followed by arbitrary share pivots fails: [HSUPPLY §10](../z113/HSUPPLY.md) gives centered `(H,t,d)=(608,63,2432−193·63)` on X and `(254,5,51)` on S, both rejecting. This concerns those orbits, not the global truth of ES given an overlap.

**Screens.** F1: keeping an odd square as the p-letter kills (2) by the S sign; even (1) would require `4H≡−p mod T` with `H|y²`. F2: the enlarged test with slots `R=8x−p,T=8y−1` has `U=1,(p,R,T,V)=(131,5,7,4),(241,7,23,2)` despite both numerator-eight failures; the first has `p≡3 (4)`. No claim for eight. F3: p is an indivisible prime letter, not a Type II assertion for 4545. F4: neither ★ at 409 nor López A at 2521 is required; see §3 for 3361.

## 2. A complete array of the same word, with no second word

For each fixed `I≥1`, infinitely many primes `p≡1 (840)` have ★ and disjoint sets of I primes each, `𝓡,𝒯`, and one further prime q, all `3 mod 8`, `<p`, negative at p. The **entire** list of doubled words at these `2I+1` labels on the three faces is, up to reciprocation,

    p q²   on X at every R∈𝓡 and S at every T∈𝒯.                   (3)

Here doubled means cost dividing the square of the relevant budget. Each indicated budget has **one** q, so no slot pays, even on testing q itself as a label. The product of all `2I` labels divides `1+p q²`. The root `q` with reserve `1/p` is actually funded at every indicated occurrence (`q²≡−1/p`); among primes in the budget one extra copy of q is the unique one-prime repair. Relative also to (G) one can take `I ≍ log p/log log p` along a sequence. The order is optimal for the number of distinct **prime** labels sharing any one armed ratio across X and S, even without a range cutoff or any miss requirements: their product divides `F≤64p⁷` by §3 and dominates their count's factorial. This is order only: I below is asymptotic to `η/20000` times `log p/log log p` per face, versus the upper constant `7+o(1)` for the union. Compare BRACE §§2–6: there the repair prime can be shared but the words differ. Here even a *complete* bipartite graph sharing one whole ratio is possible.

### Static exclusion and choice of labels

Let `Q→∞`, `Z=Q^40`. Choose `q∈(Q,2Q]` and the other labels in `(Z,2Z]`, all prime and

    3 mod 8,    1 mod 105,     −1 mod 11.

Require `R≡−2 mod q, T≡−1 mod q` but **not** the respective equalities modulo `q²`. For p we shall use

    p≡1 mod 840,   −1 mod 11,   2 mod q²,   −q^(−2) mod L for L∈𝓡∪𝒯.       (4)

These imply the signs by reciprocity. First ensure the claimed S lists using only (4). For L in `𝓡∪𝒯` write `(L+1)/4=q^δ W` with `δ=0,1` respectively, W odd and q-free. For `L=q` put `δ=0, W=(q+1)/4`. At either scale `L∈(D,2D]` there are `O(D^{4/5+o(1)})` bad L (at scale Z, for fixed q).

Indeed give p digit e, q digit f (`f=0` when `δ=0`), and each prime occurrence of W a digit, all between −2 and 2. Group the occurrences by digit into five products `b_i`, product W. This suffices even at prime powers. Erase a largest group `b_k` using the total product mod L. The word must now be `−1 mod L` in the form

    p^e q^(f−δ k) 4^(−k) ∏_{i≠k} b_i^(i−k).                       (5)

Substitute 2 for p at q and `−q^(−2)` elsewhere. If this equals −1 **rationally**, we cannot be at q; at the other labels oddness forces `k=0`, the q-valuation forces `f=2e`, and the sign forces `e=±1`. Thus `δ=1` and the rest of the signed product equals 1, exactly (3). Otherwise L divides the nonzero numerator after adding 1, of size `D^{O(1)}`. For the larger scale q is fixed; at the smaller scale q disappears from (5). The four retained groups have product `≤W^{4/5}≤D^{4/5}`, so have `D^{4/5+o(1)}` choices by the ordinary divisor bound. Each allows `D^{o(1)}` labels, as claimed.

PNT in the fixed class supplies `≫Q/log Q` choices of q. By Bombieri–Vinogradov at `2Z,Z`, outside `O(Q/log^3 Q)` such q both APs for the other labels (modulo `840·11·q`) contain `≫Z/(Q log Z)` primes: a failure costs at least a constant times that in the BV error, and the moduli are far below its cutoff. Excluding the unwanted classes mod `q²` costs `O(Z/Q²)` integers and the static exceptions cost less than the main term. Choose the labels successively, avoiding `L≡q²,q^(−2) mod L′` in both directions for every earlier large label L′. Each costs `O(1)` candidates by spacing or by counting prime divisors `>Z` of the nonzero `L′−q²,L′q²−1`. This works for both sizes of I below.

### Moving budgets and p

Put `P=exp(Q^(1/200))`, `P<p≤2P`; let M be the product modulus of (4). For fixed I, `M≤(log P)^{O_I(1)}`, so Siegel–Walfisz gives `≫P/(φ(M) log P)` primes. In either version ★ holds from `11|p+1` with outer letters `1,(p+1)/11` and middle letter 3.

For the growing version fix sufficiently small `0<η<.09` and take `I=⌊η Q^(1/200)/(100 log Q)⌋`, so `M≤P^η`. Apply (G0),(G1) as stated and qualified in [H4 §5 Lemma 7b](../../H4_NOT_POLYLOG.md) with conductor cutoff `U=P^η` at `P,2P`; c is its absolute constant in the range condition `U^(6c)≤x`. If exceptional, avoid **one** prime of its conductor outside `840·11` when selecting q and the other labels above. Such a prime exists for Q large since only finitely many primitive real characters are supported on the fixed primes and none has a zero at 1. This eliminates the exceptional term from the AP. The total primitive-character error in (G0) or (G1) at either endpoint is `<P/10`: take `6cη<1`, and use respectively `O(exp(−1/(κ_G η)))+o(1)` or `O(η^(−1) exp(−1/η))+o(1)` for the relative bounds, since `(1−β) log(2P)≪1/η` in (G1). Each primitive character induces at most one modulo M; passing to induced sums costs at most `O(φ(M) log M log P)` before division by `φ(M)` (at most `O(log M)` omitted primes per character, each costing at most `log(2P)`). Thus character orthogonality gives the same lower bound for primes in (4).

At any selected L write the X or Y budget as `p^ε q^δ W`, with `ε=1` on X and 0 on Y, and now `δ=1` only on X at `𝓡`. Then `(W,M)=1`: use the fixed small classes, the exact q valuations, the cross-avoidance and, for the q label against the larger ones, `1<q²,q³<Z`. In particular W is odd. This coprimality is for X,Y only; the S budgets contain 11. Group and erase as above: the expression to be `−1 mod L` becomes

    p^(e+ε k) q^(f−δ k) 4^(−k) ∏_{i≠k} b_i^(i−k),                 (6)

with `e=0` on Y, `f=0` if `δ=0`. When every retained `b_i≤Q^(1/20)`, (4) makes congruence rational equality: numerator and denominator are `O(Q^.8)` at q and `O(Q^12.8)` elsewhere. The same argument as for (5) leaves only (3).

Otherwise fix the digits e,f,k and four retained groups, of product `D₀≤W^{4/5}≤P^.81`. The divisibility of the moving factor by `D₀` puts p in one class modulo `D₀`, coprime to M. Since `M D₀≤P^.90`, counting integers there and in (4) costs proportion `O((log P)/D₀)` of the supplied primes. After substitution, (6) leaves at most four residues modulo the prime L for any one retained large group with the other three fixed. Their harmonic weight above `Q^(1/20)` is `O(Q^(−1/20)+(log P)/L)`. Summing the other three harmonically, total loss is

    O((I+1)(log P)^4 (Q^(−1/20)+(log P)/Q)) = o(1).

Thus (3) is exact. Even unrestricted pivots from these launches do not pay. For `L=R` or T let `G=(1+p q²)/L`. With `U=1,V=q²`, HSUPPLY §10 on X either rejects before centering or has `d=(p+R)G/q−p(q²+G)<0`. On S it has `t=q`, `d=(T+1+p q²)/(q T)>1`. All other labels are free; in particular this is not a failure array covering the whole search.

## 3. All-height cutoff, even for noncoprime labels

For **every** enlarged armed overlap we have `F≤64p⁷`. The point is finiteness at fixed p even if the labels can grow without bound individually; no sharp exponent is claimed.

Write `u=∏ℓ^{⌈v_ℓ(U)/2⌉}`, and v likewise for V. Then `U≤u²,V≤v²,uv|2h`. If `uv<p` the conclusion is immediate. Otherwise write

    R=2uv m−p ≥ uv m,     T=2uv n−1 ≥ uv n,
    g=(R,T),    r=R/g,    s=T/g,     F=b r T=b s R.

Here `g|m−pn` since `R−pT=2uv(m−pn)` and g is coprime to `2uv`; `m=pn` is impossible as `p∤R`. Thus `g≤max(m,pn)` and

    b/p ≤ bmn/g ≤ F/(uv)² ≤ 1/v² + p/u².                             (7)

In particular both arms cannot be large: `1/V+p/U≥1/p` by (7) and `U≤u², V≤v²`. Reduction of the two formulas for F and `gF=bRT` gives

    u | pV+b r, V+b s, gV−b;     v | U+b r, U+p b s, gU−p b.         (8)

* `U≥pV`: by (7) with `F≤2u²`, `b v²≤2p`. If `u>2pV` then `b r,b s>u/2` by (8). Since `b r=F/T≤2u/(vn)` and similarly `b s≤2u/(vm)`, we get `g<4p/v`. Also `gV≠b`: else `F=VRT`, hence `V=1` by coprimality, but `RT≥u(2u−1)>u²+p` at `v=1,u≥p`. So `u≤max(gV,b)`. Here `V≤v²≤2p/b≤2p`, giving `gV<4pv≤4p√(2p)` and `b≤2p`. Including `u≤2pV` this gives `u≤4p²`, hence `F≤32p⁴`.
* `U<pV`: now `b u²≤2p²`. If `v>2U` then `b r,p b s>v/2`, giving `n<4p/u,m<4p²/u` and `g<4p²/u`. Since `gU−p b≠0` modulo p, `v≤max(gU,p b)≤max(4p²u,2p³/u²)` using `U/u≤u`. Here `U≤u²≤2p²/b≤2p²`. Including `v≤2U` this gives `v≤4√2 p³`, hence `F<64p⁷`.

These estimates imply the cutoff. The primitive share vectors of (2), also when enlarged, are `(U,pV,pF/R)` and `(U,pV,F/T)`; either sum is `≤pF`. These encode triples by taking the shares proportional to the displayed entries and the denominators equal to p divided by four times each share. In particular **no** pivot word out of the original [HSUPPLY §8](../z113/HSUPPLY.md) seed at odd grade `i≥11` can yield an X launch whose word also occurs on S, or vice versa, even allowing the opposite occurrence outside the orbit. By §7 (8) there the primitive sum throughout is a multiple of `4CJ=1+p C+p^i>64p⁸`. The cutoff uses **both** labels; it excludes neither X-only nor S-only launches.

**A product-test zero at 3361.** With ordinary budgets and `RT|F`, the complete list `(U,V,R,T,a=F/(RT))` is

    (1,9,11,11,250),    (1,9,11,275,10),    (1,9,275,11,10).

Thus **no ordinary coprime overlap at any height**, not even outside the range of the two Type II solutions. Here is the substantially shorter enumeration behind the certificate. For `h<p/2` try `UV|h²`, then `a≡F/p mod 4h` up to `F/((4h−1)r₀)` with `r₀` the least positive representative of `−p mod 4h`. For `h≥p/2`, `RT≥6h²` and `6a≤F/h²≤1+p/U`, so `aU≤p/5`. Also `V|(ap−U)²` because `V|h², h|F−ap` and `ap−U≠0`. Now `4h|F−ap>0`. In both parts scan `R≡−p mod 4h` up to `F/(a(4h−1))` and check `T=F/(aR)` exactly. Replay both small tests:

```
(ulimit -v 850000; timeout 90 uv run --offline --no-project python -B scripts/z136_aggregate.py)
```

## 4. A separated supply at each prescribed prime

**Theorem.** Fix a prime `p≡1 (4)` and **any finite set of positive rational triples** for `4/p`. There are arbitrarily high ordinary doubled launches on X and S, and separately on Y, from which the pivot orbits of those targets cannot be reached even with **one** free slot or ray resplit. One may take all ES solutions and all rational triples of §§1,3's enlarged overlaps as targets, by finiteness (for ES, bound the least denominator by `3p/4` and then use the two-term divisor test). This extends the *scope* of [HSUPPLY §11](../z113/HSUPPLY.md) at the expense of changing the seeds and using Dedekind ERH. It is not a universal obstruction to switching. In particular one can keep adding previously chosen launches to the target set to get infinitely many pairwise separated orbits.

Here a pivot on a share `s_i=p/(4X_i)` replaces it by `1−s_i` and rescales the other shares by `s_i/(1−s_i)`; allow permutations. A slot resplit retains one denominator variable, a ray resplit the ratio of two (in either direction), otherwise unconstrained. There may be arbitrary pivots before, between and after changes. With the **intermediate** orbits required to pass step 1 of HSUPPLY §10, even up to **three ray resplits**, or a ray then a slot, cannot reach the targets. No obstruction is claimed to two arbitrary slot changes; see HSUPPLY §11.

### Separation by three primes

The auxiliary-prime squareclass obstruction away from numerator and denominator is from [z82 CAP_TO_ES §1](../z82/CAP_TO_ES.md), as quoted in HSUPPLY §7. Here we use negative-valuation sources, markers on three distinct positions and the step-1 odd-leg argument for chains.

Choose three distinct odd primes D,A,B larger than `p²+1` and than all prime factors of the target shares, each `−1` modulo 8p and modulo every odd prime dividing any target share numerator or denominator. By reciprocity each target share is a unit square modulo each marker (a square in the residue field). Throughout its orbit all shares remain units and all ratios remain squares there: no two shares sum to zero modulo a marker since `−1` is nonsquare, and pivots change ratios by rational squares.

Consider instead a source with all share valuations **negative** at each marker, and, for each marker, one share having valuation one greater than the other two, on three distinct positions for the three markers. Under pivots every valuation stays exactly the same since `v(1−s_i)=v(s_i)` for `v(s_i)<0`. Thus there is no slot contact, and every source ray has valuation 1 and −1 at two different markers, precluding ray contact as well.

For the longer assertion, write primitive share numerators as `u_i`, sum W. Step 1 is `W²/(16u₁u₂u₃)∈ℤ[1/p]`, pivot invariant by HSUPPLY §10. At a marker z dividing any numerator, `z|W`, so exactly one numerator is divisible by z by primitivity. If a pair ratio has odd valuation, the divisible leg is uniquely identified by the **two** odd differences among the three valuation pairs, invariant up to permutation throughout that orbit. The remaining pair consists of units with ratio `−1 mod z`. Consequently **no** ray there is a z-adic square: two have odd valuation, the other has nonsquare residue.

After the first ray change the two opposite valuations therefore put odd markers on two distinct legs of the intermediate orbit. Every slot has nonzero valuation at at least one of these markers (for a leg not carrying z, the denominator `pW/(4u_i)` is divisible by z). Every ray has an odd valuation at at least one. After the second ray change, the intermediate orbit then has no square ray at one marker. This proves both asserted exclusions.

### Constructing the sources

Use `e=1` for the two armed faces and `e=2` for Y, with separate q choices (D,A,B may be shared). Choose D first, then `A,B>D²` as above, also requiring `B≡−A/p+D mod D²`, by Dirichlet. Take q prime with p a primitive root and

    q≡−p^e mod 4A²B²D,      (q/p)=−1,
    q≡−1 mod ℓ for odd primes ℓ|D−1.

These prescriptions are compatible (`p∤D−1`). The prime input is justified below. Since `(A/q)=(−q/A)=(p^e/A)=1` and likewise for B, `−A/B` is nonsquare mod q. Thus we can take arbitrarily large **odd** i with `p^i≡−A/B mod q`, and also `i≡1 mod D(D−1)` since `(q−1,D(D−1))=2`. Put

    C=(A+p^i B)/q,      J=(p^e+q)/(4AB).

Then `D∥C` by reduction modulo `D²`; `A,B,C` are pairwise coprime and `p∤ABCJ`. The primitive source

    A,  p^e C,  p^i B        of sum 4ABCJ

has exactly the required three markings since `ABD|J`.

Here is the graded lowering, adapting HSUPPLY §8 and the PORCH idea. Start `α=A, β=C, s=t=1, j=i`. Maintain

    αs²+p^e βt²+p^j B = 4ABCJ s t,        αβ=AC,
    (αs,βt)=(st,BJ)=1,      p∤st.

For `j≥e` pivot the first share, divide by `p^e` and reorder:

    r=(4βBJt−s)/p^e = (βt²+p^(j−e) B)/(αs),
    (α,β,s,t,j) ← (β,α,t,r,j−e).

The denominators of the two equal expressions are coprime. Positivity and the gcd conditions follow from them (reduce `p^e r=4βBJt−s` at primes of `βtBJ`). For `j>e` r is a p-unit; `j=e` only occurs for `e=1`, then `β=C` by odd i and `(−BC/p)=−1`, again sufficient. Thus for `e=1` the last two stages `j=1,0` give respectively X and S with

    N=ACJst,     U=αs²,  V=βt²,      U+pV=B(4N−p) or B(4N−1).

For `e=2` we get to `j=1`; pivot the first share once more, now dividing by p. Use `r=(4βBJt−s)/p=(pβt²+B)/(αs)`, again integral, positive, a p-unit with the same gcd checks. The new entries are `pαr²,pβt²,B`. With `N=ACJrt, U=αr²,V=βt²`, this gives

    4N=pL+1,          L=(U+V)/B

with L integral since `p∤B`. This is a Y launch. In all cases `UV|N²`, and even the root `s/t` (last case `r/t`) and reserve `p^η β/α` fit jointly, where `η=1` on X,S and 0 on Y. Their cost is `p^η ACst` (replace s by r on Y), and the root squared divided by the reserve is the word. Take i sufficiently large that `C>A`. The roots are then nontrivial: at each ordinary step `r>βt²/(αs)` makes the weighted ratio `βt²/(αs²)` strictly increase after the swap, starting at `C/A→∞`. As `α,β∈{A,C}`, equality `s=t=1` cannot recur. The last special step has `r>pβt²/(αs)` so `r=t=1` is excluded as well. The levels tend to infinity since `N≥ACJ`.

### Prime input

For an explicit p and finite target set, exhibiting q meeting the conditions above for each required e makes that instance unconditional; only the universal supply uses the ERH tail.

Fix one nonsquare class at p, so the conditions on q specify one reduced class modulo M (the lcm of all the moduli) which is **not 1 at any odd prime of M**. By reciprocity p is nonsquare at q. For each odd prime `ℓ∤M`, the bad condition `ℓ|q−1` and p an ℓ-th power at q has relative density `1/(ℓ(ℓ−1))` in this progression by Chebotarev: the splitting field `K_ℓ=ℚ(ζ_ℓ,p^(1/ℓ))` has degree `ℓ(ℓ−1)` (Eisenstein at p over the cyclotomic field) with group the full affine group. Thus its maximal abelian subfield is `ℚ(ζ_ℓ)`, disjoint from `ℚ(ζ_M)`. Even the sum of those densities is at most `∑_{j≥3}1/(j(j−1))=1/2`.

For the infinite union use the Hooley tail as in [z111 MIRROR §16](../z111/MIRROR.md): rel. Dedekind ERH the number of split q up to X for each `ℓ∤M` is `≪X/(ℓ(ℓ−1) log X)+√X log²(2pℓ X)` by the prime ideal theorem, counting the degree-one ideals over each split prime and using `log |disc K_ℓ|/[K_ℓ:ℚ]≪log(pℓ)` from the cyclotomic and binomial discriminants. Sum for `y<ℓ≤√X/log⁴X`. Up to `√X log X` next, Brun–Titchmarsh at `1 mod ℓ` costs `O(X log log X/log²X)` by partial summation over primes. Above that range q divides some `p^j−1`, `j≤√X/log X`, whose product has log `O_p(X/log² X)`. Thus the upper prime density of the tail tends to zero as `y→∞`, also relatively in the fixed class. This supplies q without any uniformity in p or the target set.

**Gap.** The product test loses the X/Y implication even at the labels of the shared word; (1) needs an actual positive residual divisor. A high launch by itself gives neither a collision nor a resplit into the finite search. These obstructions do not exclude selecting a different source using arithmetic of the prescribed p, or a mechanism not retaining slots or rays.

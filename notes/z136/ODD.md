# ODD — leaving the prime support of a solution

## §0

Result: At 12289 even the **output ratio** of a disjoint pair on any of X,Y,S must leave one ES triple's prime support. Infinitely often every other solution needs a fresh prime **in each denominator**, with fresh radical `>p^(1/4−ε)` in each p-free or sufficiently large stripped slot. The isolated triple is not a disjoint-pair output.

Label: PROVED (computer-assisted) relative to [ALLOY](../z135/ALLOY.md) §§1–3,6, [Z57_COMPLEMENT](../../Z57_COMPLEMENT.md) §4.6 for the prior census only, Bombieri–Vinogradov, the dimension-one linear sieve, the elementary Selberg upper-bound sieve, Mertens, Dirichlet's theorem on reciprocal prime sums and standard divisor bounds. Exact finite steps §§2,6: [Python](../../scripts/z136_odd.py), author replay; independent check pending. No priority claim.

Scope: All labels, global ±, no bound on reserve, repetitions permitted, the rational 1 forbidden as a root. The infinite obstruction is on **denominators**, hence on the receiving budget, not necessarily on the money actually spent. The finite one is on **money spent**, even after cancellation. Both are at primes admitting other disjoint pairs. No unrestricted prime falsifier or implication `ES ⇒ pair` found; ES open.

Review: none.

Triage: BARRIER-SCOPED (rescaling a supplied solution).

STATUS delta: none.

## 1. Exit and the unrestricted question

Take a prime `p≡1 (8)` and positive `R≡3 (4)`. Use `B(a/b)=ab` in lowest terms, `Z=p(p+R)/4` on X, `(pR+1)/4` on Y, `p(R+1)/4` on S, with `R<p` except on Y. A sufficient exit is

    M,r,s ∈ ℚ_{>0},   r,s ≠ 1,   B(M)B(r)B(s) | Z,
    r² ≡ s² ≡ −M,    r ≡ ±s  (mod R)   globally.                   (1)

Then `w=r/s` for minus, `rs/M` for plus has `w≡−1`, `B(w)|Z`. [ALLOY](../z135/ALLOY.md) §§1–2 gives an ES triple, and also compresses any disjoint paying dependence to a pair. With `U<V`, `U+V=Lt`, `U,V,t` pairwise coprime, the primitive coordinates for *all* triples are

    II:   AUV, pAUt, pAVt ;        4AUV=p+L,
     I:   AUt, AVt, pAUV ;         4AUV=pL+1,                      (2)

where `p∤AUVt`. The receiving denominator is `(p+R)/4`, `p(pR+1)/4` or `p(R+1)/4` respectively on X,Y,S.

**Prior guard.** By ALLOY §3, **every** Type I `U=1` gives a distinct pair. This includes the entire I1 line of Z57_COMPLEMENT §4.6: write `p=(ij−1)k−i` with `4|ij−1`, so `i,j≡3 mod 4`; take `U=1,V=jk−1,L=j,t=k,A=(ij−1)/4`, also for `k=1`. Thus that census already excludes an unrestricted falsifier at any hard prime through `4·10⁶` (see also [CONDITIONAL_ES](../../CONDITIONAL_ES.md) §8 for evidence through `10⁷`). A new counterexample would in particular be a new zero of that line. I tested the rescaling premise instead: **given any solution, can (1) be attained just by redistributing and reusing its primes, at any new label?**

**Screens.** F1: the supply of (1) on our examples uses actual Type I data, impossible at odd squares in the strict model. The obstruction does not rule out scaled mixed solutions there. F2: the level and the factor 2 in §6 use four, not an additional halving as would be needed at 8/131 or 8/241. F3: primality in (2), no extension to 105 or 4545. F4: neither ★, López nor a single field is assumed universal; 409,2521,3361 already have the Type I exits of ALLOY §3. Only the obstruction varies p, not a purported proof of existence.

## 2. A finite obstruction even with free slack

At `p=12289≡529 (840)` take I with `(A,U,V,t,L)=(134,13,97,2,55)`. Let `S₀={2,13,67,97,p}`, exactly the denominator support. **No pair (1) on any label can have `B(w)` supported on `S₀`**, even if the reserve and roots use arbitrary other primes. In particular the entire budget need not be supported on `S₀` for this obstruction. A rescue outside is Y at `R=15, r=1/2, s=562, M=1/41` with opposite signs.

Here is the complete small certificate. Up to inversion, all ratios `w≡−1 mod R` supported on `S₀` with `B(w)|Z` are

|face|R|w|`Z/B(w)`|
|---|---:|---|---:|
|S|535|`2/(67p)`|1|
|Y|55|`13/97`|134|
|X|1647|`13p/2`|134|

Replay `uv run --offline --no-project python -B scripts/z136_odd.py`. X,S: for each allowed R take coprime factors with product dividing `Z/p`, insert p on one side or neither, test the sum. Y: by (2) I take `w=U/V`. Put `k=4AUt−p`; then `kL=4AU²+1, kV=pU+t, 0<k<p` (the last follows from `4AU²+1<4AUV−1`). Thus `U<p/2,V<p²`. For all coprime supported `U<V` in these bounds enumerate `R|U+V` with `4UV|pR+1`. There is no `R<p` cutoff on Y.

S is impossible since its budget is squarefree and (1) on S requires a repeat (ALLOY §1). Elsewhere `B(w)` and the slack are squarefree. For plus, r,s must be nonempty disjoint subproducts of the directed letters of w: cancellation costs two slack copies at a prime. For minus, r and `1/s` partition those letters, and `B(M)` divides the slack. Inversion of r,s,M permits either orientation. On Y the proper nonempty subproduct residues are `13,38`, on X `760,13,824,1645,380,830`. These are distinct on each row, and their negative squares avoid every ratio of divisors of 134: modulo 55 the latter residues are `1,2,6,12,23,24,28,39,46`, modulo 1647 they are `1,2,67,134,295,590,824,857,971`. This rules out both signs.

## 3. Infinite isolation theorem

Fix `0<ε<1/4`. For all sufficiently large X, at `≫_ε X/log²X` primes `X<p≤2X`, `p≡1 (840)`, the following hold together:

* `2p+1=69Q` with Q squarefree and coprime to 6. The Type II triple

      T:  (A,U,V,t,L)=(3,1,3Q,2,(3Q+1)/2)

  has denominator support exactly the primes of `6pQ`. It is **not** an output of (1), but there is a distinct disjoint pair elsewhere.
* For **every** denominator D of **every other** unordered ES triple, write `C=D` if `p∤D`, `C=D/p` otherwise. Its fresh radical satisfies

      F(C) := ∏_{q|C prime, q∤6Q} q  >  max(1, p^(−ε) min(C,p^(1/4))).  (3)

Indeed `L≡3 mod 4` by `4·3·3Q=p+L`. The small static label of T is 23, `3(6Q)²` is fourth-power-free, and `3Q` is odd, so ALLOY §6 applies for large p. By (3) T is an isolated vertex even under arbitrary moves preserving just **one whole denominator**. No finite chain of such moves and rescalings using the current prime support can reach a pair output from T. In fact to depart by rescaling, the new primes across the result must have product `>p^(1/4−ε)` since some denominator is p-free. Each receiving budget of a pair must import a prime, even if the pair can leave it unspent. Compare [EVERY](../z135/EVERY.md): that result forces large factors absolutely in all slots, not fresh factors relative to a supplied solution. Here there is even a small slot `6p` in T itself.

We prove (3) in two steps. Put `δ=1/4−ε/2`. We will use `Q` with all primes `>X^δ`. Sections 4–5 remove a power-saving exceptional set for large fresh-radical requirements. Section 6 supplies the primes and treats small slots, where the bound 1 matters.

## 4. Freeing a missing prime

Every C is `≪X³`. In II this follows from `AUV<p/2` and `t<p`; in I use `AUt<p/2`, `V<p²` from §2. We first target the second term on the right of (3). Write `h=1/4−ε`. In a failing slot, `F(C)≪X^h`, with `F(C)≪X^(−ε) C` also.

**Counting convention.** If `q|Q` is singled out, write `Q=qQ₀`, `C=q^b C₀`. For `F(C)≤B` we may fix `Q₀,C₀,b` and a splitting of C into any fixed number of factors, specifying powers of q on each but not q itself, in

    ≪ X^(1−δ+o(1)) B                                                  (4)

ways. Indeed `Q₀≪X^(1−δ)`, `b=O_ε(1)`. For each of the `≤B` possible fresh radicals, `C₀` is supported on the primes of `6Q₀ F(C)`; there are `X^{o(1)}` choices. For any fixed `η>0` use Rankin at η: the product of `(1−ℓ^(−η))⁻¹` over these primes is `X^{o(1)}` since their number is `O(log X/log log X)`. The count is `≪X^{3η+o(1)}`, and η is arbitrary. Factor splittings have divisor cost. Hence recovering q up to `X^{o(1)}` possibilities costs only `X^(1−ε/2+o(1))` inputs when `B≪X^h`.

**p-free C.** Write `k=4C−p`, not necessarily less than p. In II, `k|U+V`. In I, `C=AWt`, `W∈{U,V}`, and `kL=4AW²+1`. If `q|Q` is missing from C, the dividend is independent of q, so divisor counting recovers k, hence q.

**p-slot in I.** Here `p|4C−1`. For any `q|Q`, since `69Q≡1 mod p` we have

    p | 4 C₀ − (69Q₀)^b.

The right side is odd and independent of q; again (4) applies.

**p-slot in II.** Write `C=AWt`, with `W` one arm and `W′` the other. Then

    m=4C−1,             m W′=pt+W.                                   (5)

If `Q∤C`, free *all* missing primes at once. Set `D=(Q,C)`, `Q=DE`. In a dyad `Y≤C<2Y`, fix D up to `O(X^(1−δ))`. For each D we have `≪ X^{o(1)} min(X^h,Y X^(−ε))` choices of C and its splitting by the same support argument, since `F(C)` and `6D` now contain all prime factors. Equation (5) restricts E by `69Dt E≡t−2W mod m`, with `(Dt,m)=1`. This gives `O(1+X/(DY))` choices. Summing over D and the dyads gives `≪X^(1−ε/2+o(1))` inputs. These bounds count possible primes, with no attempt to use the exceptional-set estimates to produce solutions.

## 5. The visible primes and exact identities

It remains to consider `Q|C` in the p-free and II p-slot cases. We first dispose of `Q²|C` **pointwise**.

* A p-free slot this large can only be `C=AVt` in I. Set `k=4AUt−p`, so `kV=pU+t` and `4kC=p(p+k)+4At²`. Thus `C≪X²` and `k=O(1)` since `AUt<p/2` and `C≥Q²`. No `q|Q` divides `At` as it would divide `2k−1`; hence `Q²|V` and `At=O(1)`. Multiplying by 4 and substituting for `2p` gives

      0 ≡ 1−2k+16At² + 69Q(2k−2)  (mod Q²),

  impossible for large Q since `k≥3`.
* In a II p-slot, `C=AWt≤2AV²/L≪X²/(AU²L)`. Thus `A,U,L=O(1)`, and `8AUV=69Q+2L−1` excludes even a single `q|Q` in V. This would require `Q²|t`, impossible since `t<p`.

So some `q|Q` occurs just once in C. Use (4) with `b=1`. For p-free C,

    2k=α q+1,             α=8C₀−69Q₀

with α odd and nonzero. Any nonzero integer below from which k or m can be recovered by divisors has size `X^{O_ε(1)}`, and k or m fixes q.

* In I, `k|1+Dq^j`, with `D≡0 mod 4` and `j=0,1,2`, by `kL=4AW²+1`. Thus `k|α^j+(−1)^j D`, an odd, nonzero integer independent of q.
* In II, if q is in A then `k|U+V` suffices. Otherwise write the arms as `u,qv`, with u,v fixed. Then `k|αu−v`. If this vanishes, `u+qv=2ku` gives `t=2u`; coprimality forces `u=1`.

For the remaining II p-slot, `m=4C₀q−1` divides `(69Q₀q−1)t+2W`. Evaluate the polynomial on the right at `q=1/(4C₀)` and clear denominators by `(4C₀)²`. This yields a multiple of m independent of q. If it vanishes:

* q in A would give `69Q₀=4(C₀/t)(t−2W)`, impossible by parity.
* For `t=q t₀` it gives `69Q₀=4C₀(1−8AW²)<0`, impossible.
* For `W=qW₀` the polynomial is linear, identically `t(4C₀q−1)` by its constant term. Thus `W′=t/2`, so `W′=1,t=2` by coprimality.

In either surviving identity `U=1,t=2` and

    (8A−1)V=69Q,         Q|AV.

The last divisibility uses `Q|C` and odd Q. Each prime of Q divides V (if in A, use the equality); hence `Q|V`. The only divisor of 69 that is `7 mod 8` is 23, giving exactly T. This finishes the power-saving deletion.

## 6. Preventing the small old slots

A p-free C exceeds `p/4`, and the I p-slot has `C≥(3p+1)/4`. In a II p-slot, if any `q|Q` divides C then `C>X^δ`. In all these cases the second term in (3) already exceeds 1 for large X. Thus we need only avoid (5) for

    C=2^i 3^j,       Wt|C,       (W,t)=1,
    4C−1 | pt+W,     (C,W,t)≠(6,1,2).                                (6)

The omitted case fixes the other arm by (5) and is exactly T.

**Local choices.** Fix an integer `N>4·2^180`. Prescribe p equal to 1 modulo `ℓ^N` for each prime `ℓ≤N` except 5 and 23; prescribe `p≡6 mod 25, p≡11 mod 529`. Call the product modulus H. This fixes `p≡1 mod 840`, `v₃(2p+1)=v₂₃(2p+1)=1` and allows no other prime `≤N` in `2p+1`. Elsewhere take independent uniform classes modulo ℓ avoiding `0,−1/2` with uniform further lifts, also uniform further lifts at the fixed primes. We need probabilities only on finite sets of conditions.

For (6) put `m=4C−1`. Every divisor d of m with `p≡1 mod d` must divide `W+t` and satisfies

    d³≤20C².                                                         (7)

Indeed with `C=AWt` and `W≥t`, it divides `4At²+1` as well, so `d³≤(2W)²(4At²+1)≤20C²`; otherwise interchange W and t.

Through `C≤2^180` we can take d to be all of m away from 5,23. This leaves 14 of the 10,368 values by (7). The compatible tuples under

    d | W+t,    (m,25) | W+6t,    (m,23) | W+11t

are exactly `(6,1,2)`; see `smooth_slots()` in the §2 script (only exponent loops, no construction of H). Beyond this range put `g=(m,H)`. Its part away from 5,23 satisfies (7) for any compatible tuple, so `g≤13225·3C^(2/3)`. The extra probability of (6) for fixed W,t is at most

    (m/g)^(−.9) ≤ 13225 C^(−.3).

Indeed at a new prime `ℓ>N` of exponent e, one class costs at most `1/((ℓ−2)ℓ^(e−1))≤ℓ^(−.9e)`, and additional lifts at old primes have full reciprocal cost. Summing over `C>2^180` costs at most

    13225 · 2^(−36) Σ_{i,j≥0} (2i+1)(2j+1) (2^i 3^j)^(−.1) < .03

by geometric sums (the two factors in the sum are `<600,<200`).

Take also a finite list of primes `r>N`, `r≡3 mod 4`, large enough that with probability `> .9` at least one divides `p+1` (divergent reciprocal sum). Such an r gives a Type I solution with `U=1,V=(p+1)/r,t=1,L=V+1,A=(p+r)/4`, and a distinct Y pair `V/2,1/2` with reserve A when p is large. For any fixed cutoff J, a proportion at least `1/2` of the local choices thus give a rescue and avoid (6) through J.

**Transfer to primes.** For fixed J and this list, take the resulting finite union of classes modulo a common multiple K of H, all `4C−1` tested and the list primes, imposing the admissible classes at every additional prime of K. In each class apply the lower linear sieve to primes in `(X,2X]` excluding `ℓ|2p+1` for `ℓ≤X^δ`, `ℓ∤K`. The density is `1/(ℓ−1)`; Mertens gives dimension one. Bombieri–Vinogradov supplies the remainders at `D=X^(1/2−ε/2)` (fixed K, one reduced class modulo `Kd` for each squarefree `d≤D` coprime to K). Since `log D/log(X^δ)>2`, the lower bound per class is

    ≫_ε X/(φ(K) log X) · ∏_{ℓ≤X^δ, ℓ∤K} (1−1/(ℓ−1)).

The constant may be taken independently of fixed K once X is sufficiently large depending on K: deletion of primes from the dimension bound only helps. On summing, the fraction of reduced classes above the base class is at least `½ ∏_{ℓ|K, ℓ∤H}(1−1/(ℓ−1))` by the local calculation. These factors cancel the omissions from the product. Thus there are `≫_{ε,H} X/log²X` candidates independently of fixed J, with the onset depending on J. Squares in Q cost `O(X^(1−δ)+√X)` inputs by summing over primes above `X^δ`.

Finally for `J<C≤X^.1` in (6), one fixed W,t prescribes a class modulo m. The number of candidates in it is

    ≪_ε X/(m log²X) · ∏_{ℓ|m, ℓ>2}(1−2/ℓ)^(-1) ≪_ε X/(C^.9 log²X).

Indeed sieve the integers in this class against the two roots of `p(2p+1)` at primes `ℓ≤X^σ`, `ℓ∤6·23m`, for `0<σ<min(δ,.05)`. The ordinary Selberg upper-bound sieve of dimension two applies at level `X^.4`: for each squarefree d the remainder is `O(2^ω(d))`, also summable with the standard `3^ω(d)` weight at that level. Mertens gives the displayed product estimate; primes dividing m cost `O(m^.1)` in total. The tail summed over `(2i+1)(2j+1)` choices is arbitrarily small relative to `X/log²X` by choosing fixed J large enough. Larger C through `O(X²)` for II cost `O(X^.9+1)` per congruence with only `O(log⁴X)` tuples. This proves the asserted supply after §§4–5's deletions.

**Limit.** At a prescribed prime a paid ratio without support restrictions is still missing. In the infinite family the new factors in (3) can belong to unused slack: a method importing new denominators by a congruence and not explicitly buying their prime factors is not excluded. Even §2 only bars a particular starting alphabet. No unrestricted failure is inferred from either obstruction.

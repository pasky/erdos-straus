# ODD — leaving the prime support of a solution

## §0

Result: At 12289 even the **output ratio** of any disjoint pair must leave one ES triple's prime support. For `≫_ε X/log²X` primes `X<p≤2X` with `2p+1=69Q` as in §3, `T=(9Q,6p,18pQ)` is not a pair output. Every other solution needs a fresh prime (one not dividing `6pQ`) **in each denominator** and at least **two distinct fresh primes** overall. The fresh radical exceeds `p^(1/4−ε)` in each p-free or sufficiently large stripped slot.

Label: §2 CERTIFIED; §§3–7 PROVED (computer-assisted) relative to [ALLOY](../z135/ALLOY.md) §§1–3,6 including [VEER](../z134/VEER.md) §6 and [OFFSET](../z135/OFFSET.md) §1, Bombieri–Vinogradov, the dimension-one linear sieve, the Selberg upper-bound sieve, Mertens, Dirichlet's theorem on reciprocal prime sums and standard divisor bounds. [Z57_COMPLEMENT](../../Z57_COMPLEMENT.md) §4.6 for the prior guard only. Exact finite steps §§2,6: [Python](../../scripts/z136_odd.py) and independent checks below. No priority claim.

Scope: All labels, global ±, no bound on reserve, repetitions permitted, the rational 1 forbidden as a root. The infinite obstruction is on **denominators**, hence on the receiving budget, not necessarily on factors actually spent. The finite one is on the reduced output ratio. Both are at primes admitting other pairs. The §3 family is existential: the onset is ineffective (BV via Siegel–Walfisz) and astronomically large. Section 6 fixes `p≡1 mod ℓ^N` for primes `ℓ≤N` except 5,23, with `N>4·2^180`, and uses rescue primes above N. No instance of the full family is exhibited. No unrestricted prime falsifier or implication `ES ⇒ pair` found; ES open.

Review: Internal hostile cross-lab Opus [A](../../data/z136/xreview/REVIEW_ODD_OPUS.md) `2779685cc`, [B](../../data/z136/xreview/REVIEW_ODD_OPUSB.md) `f15fe51fe`, [C](../../data/z136/xreview/REVIEW_ODD_OPUSC.md) `344fa4f33`, all ACCEPT-WITH-FIXES at `60ef0cd57`. All checked §§1–7 by hand, replayed the author script, independently recovered the three §2 ratios and exhausted **all pairs** on those budgets (none). For §6 A independently checked through `2^180` with (7) and the full 529 condition, unfiltered through `2^40`; B checked the weaker 23 test through `2^180` **without (7)** (71,665,756 tuples); C independently checked unfiltered through `2^60`. Their small-prime stress tests concern only coarse family conditions. The sieve checks covered structure and parameters, not full BV/linear-sieve uniformity in K, all Selberg remainder details or implied constants. No re-audit of imported payment results, prior censuses or priority. Post-review edits not independently re-audited.

Triage: BARRIER-SCOPED (rescaling a supplied solution).

STATUS delta: none.

## 1. Exit and the unrestricted question

Take a prime `p≡1 (8)` and a positive label (modulus) `R≡3 (4)`. The three faces X,Y,S are the following choices of receiving budget Z: `p(p+R)/4` on X, `(pR+1)/4` on Y, `p(R+1)/4` on S, with `R<p` except on Y. Put `B(a/b)=ab` in lowest terms. A reserve M and roots r,s spend `B(M)B(r)B(s)` in prime factors, including multiplicity. A sufficient exit is

    M,r,s ∈ ℚ_{>0},   r,s ≠ 1,   B(M)B(r)B(s) | Z,
    r² ≡ s² ≡ −M,    r ≡ ±s  (mod R)   globally.                   (1)

Then `w=r/s` for minus, `rs/M` for plus has `w≡−1`, `B(w)|Z`. [ALLOY](../z135/ALLOY.md) §§1–2 gives an ES triple, and also compresses any disjoint paying dependence to a pair. With `U<V`, `U+V=Lt`, `U,V,t` pairwise coprime, the primitive coordinates for *all* triples are

    II:   AUV, pAUt, pAVt ;        4AUV=p+L,
     I:   AUt, AVt, pAUV ;         4AUV=pL+1,                      (2)

where `p∤AUVt`. The receiving denominator is `(p+R)/4`, `p(pR+1)/4` or `p(R+1)/4` respectively on X,Y,S.

**Prior guard.** By ALLOY §3, **every** Type I `U=1` gives a distinct pair. This includes the entire I1 line of Z57_COMPLEMENT §4.6: write `p=(ij−1)k−i` with `4|ij−1`, so `i,j≡3 mod 4`; take `U=1,V=jk−1,L=j,t=k,A=(ij−1)/4`, also for `k=1`. That census reports no I1 zero at any prime `p≡1 (4)` through `4·10⁶`, hence excludes an unrestricted falsifier there in the Mordell hard classes `{1,121,169,289,361,529} mod 840` (see also [CONDITIONAL_ES](../../CONDITIONAL_ES.md) §8 for evidence through `10⁷` in these classes). A new counterexample would in particular be a new zero of that line. I tested the rescaling premise instead: **given any solution, can (1) be attained just by redistributing and reusing its primes, at any new label?**

**Screens.** F1: the §6 rescue needs a prime `r≡3 (4)` dividing `p+1`, impossible for `p=n²` since `n²≡−1 mod r` has no solution at such r. This does not exclude scaled mixed solutions at squares. F2: `(p+r)/4` is integral in that rescue, but division by 8 need not work (`r≡3 (8)` is allowed); the proof gives no numerator-eight representation at 131 or 241. F3: (2) uses prime p to concentrate its divisibility in one or two slots, so the classification and obstruction are not asserted at composites such as 105 and 4545. F4: no universal ★, López or single-field claim is needed; 409,2521,3361 already have the Type I exits of ALLOY §3. Only the obstruction varies p, not a purported proof of existence.

## 2. A finite obstruction even with free slack

At `p=12289≡529 (840)` take I with `(A,U,V,t,L)=(134,13,97,2,55)`. Let `S₀={2,13,67,97,p}`, exactly the denominator support. **No pair (1) on any label can have `B(w)` supported on `S₀`**. Only w is filtered; in fact all three surviving budgets are themselves supported on `S₀`, so cancellation of outside primes is not an extra issue here. One new spent prime suffices: on Y at `R=15`, take `r=s=1/2, M=281`, costing `1124` in budget `46084`. Distinct roots also work there: `r=1/2, s=562, M=1/41` with opposite signs.

Here is the complete small certificate. Up to inversion, all ratios `w≡−1 mod R` supported on `S₀` with `B(w)|Z` are

|face|R|w|`Z/B(w)`|
|---|---:|---|---:|
|S|535|`2/(67p)`|1|
|Y|55|`13/97`|134|
|X|1647|`13p/2`|134|

Replay `uv run --offline --no-project python -B scripts/z136_odd.py`. X,S: for each allowed R take coprime factors with product dividing `Z/p`, insert p on one side or neither, test the sum. Y: by (2) I take `w=U/V`. Put `k=4AUt−p`; then `kL=4AU²+1, kV=pU+t, 0<k<p` (the last follows from `4AU²+1<4AUV−1`). Thus `U<p/2,V<p²`. For all coprime supported `U<V` in these bounds enumerate `R|U+V` with `4UV|pR+1`. There is no `R<p` cutoff on Y.

S is impossible since its budget is squarefree and (1) on S requires a repeat (ALLOY §1). Elsewhere `B(w)` and the slack are squarefree. For plus, r,s must be nonempty disjoint subproducts of the directed letters of w (numerator primes and reciprocals of denominator primes): cancellation costs two slack copies at a prime. For minus, r and `1/s` partition those letters, and `B(M)` divides the slack. Inversion of r,s,M permits either orientation. On Y the proper nonempty subproduct residues are `13,38`, on X `760,13,824,1645,380,830`. These are distinct on each row, and their negative squares avoid every ratio of divisors of 134: modulo 55 the latter residues are `1,2,6,12,23,24,28,39,46`, modulo 1647 they are `1,2,67,134,295,590,824,857,971`. This rules out both signs.

## 3. Infinite isolation theorem

Fix `0<ε<1/4`. For all sufficiently large X, at `≫_ε X/log²X` primes `X<p≤2X`, `p≡1 (840)`, the following hold together:

* `2p+1=69Q` with Q squarefree and coprime to `6·23`, all its prime factors above `X^(1/4−ε/2)`. The Type II triple

      T:  (A,U,V,t,L)=(3,1,3Q,2,(3Q+1)/2)

  has denominator support exactly the primes of `6pQ`. It is **not** an output of (1), but there is a distinct disjoint pair elsewhere by the extra rescue condition of §6.
* For **every** denominator D of **every other** unordered ES triple, write `C=D` if `p∤D`, `C=D/p` otherwise. Its fresh radical satisfies

      F(C) := ∏_{q|C prime, q∤6Q} q  >  max(1, p^(−ε) min(C,p^(1/4))).  (3)

* There are at least two distinct fresh primes across the three denominators of each other solution (§7).

Indeed `L≡3 mod 4` by `4·3·3Q=p+L`. The small static label of T is 23, `3(6Q)²` is fourth-power-free, and `3Q` is odd, so ALLOY §6 applies for large p. By (3) T is an isolated vertex even under arbitrary moves preserving just **one whole denominator**. No chain of ES solutions from T can reach a pair output if each move either preserves a denominator or uses the current prime support plus at most one new prime. In fact to depart by rescaling, the new primes across the result must have product `>p^(1/4−ε)` since some denominator is p-free. Each receiving budget of a pair must import a prime, even if the pair can leave it unspent. Compare [EVERY](../z135/EVERY.md): that result forces large factors absolutely in all slots, not fresh factors relative to a supplied solution. Here there is even a small slot `6p` in T itself.

We prove (3) in two steps. By monotonicity we may assume `0<ε<1/8`. Put `δ=1/4−ε/2`. We will use `Q` with all primes `>X^δ`. Sections 4–5 remove a power-saving exceptional set for large fresh-radical requirements. Section 6 supplies the primes and treats small slots, where the bound 1 matters.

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

If `Q∤C`, free *all* missing primes at once. Set `D=(Q,C)`, `Q=DE`. In a dyad `Z₀≤C<2Z₀`, fix D up to `O(X^(1−δ))`. For each D we have `≪ X^{o(1)} min(X^h,Z₀ X^(−ε))` choices of C and its splitting by the same support argument, since `F(C)` and `6D` now contain all prime factors of C. Equation (5) restricts E by `69Dt E≡t−2W mod m`. Since `(Dt,m)=1`, the coefficient has gcd `g=(69,m)≤69` with m. Unless `g|t−2W` there is no solution; otherwise division by g gives exactly one class modulo `m/g`. Thus `E≪X/D` gives `O(1+gX/(DZ₀))=O(1+X/(DZ₀))` choices. Summing over D and the dyads gives `≪X^(1−ε/2+o(1))` inputs. These bounds count possible primes, with no attempt to use the exceptional-set estimates to produce solutions.

## 5. The visible primes and exact identities

It remains to consider `Q|C` in the p-free and II p-slot cases. We first dispose of `Q²|C` **pointwise**.

* A p-free slot this large can only be `C=AVt` in I. Set `k=4AUt−p`, so `kV=pU+t` and `4kC=p(p+k)+4At²`. Thus `C≪X²` and `k=O(1)` since `AUt<p/2` and `C≥Q²`. No `q|Q` divides `At` as it would divide `2k−1`; hence `Q²|V` and `At=O(1)`. Multiplying by 4 and substituting for `2p` gives

      0 ≡ 1−2k+16At² + 69Q(2k−2)  (mod Q²),

  impossible even modulo Q: `1−2k+16At²` is bounded and odd, hence nonzero.
* In a Type II p-slot, `C=AWt≤2AV²/L≪X²/(AU²L)`. Thus `A,U,L=O(1)`, and `8AUV=69Q+2L−1` excludes even a single `q|Q` in V. This would require `Q²|t`, impossible since `t<p`.

So some `q|Q` occurs just once in C. Use (4) with `b=1`. For p-free C,

    2k=α q+1,             α=8C₀−69Q₀

with α odd and nonzero. Any nonzero integer below from which k or m can be recovered by divisors has size `X^{O_ε(1)}`, and k or m fixes q.

* In I, `k|1+Gq^j`, with `G≡0 mod 4` and `j=0,1,2`, by `kL=4AW²+1`. Thus `k|α^j+(−1)^j G`, an odd, nonzero integer independent of q.
* In II, if q is in A then `k|U+V` suffices. Otherwise write the arms as `u,qv`, with u,v fixed. Then `k|αu−v`. If this vanishes, `u+qv=2ku` gives `t=2u`; coprimality forces `u=1`.

For the remaining II p-slot, `m=4C₀q−1` divides `(69Q₀q−1)t+2W`. Evaluate the polynomial on the right at `q=1/(4C₀)` and clear denominators by `(4C₀)²`. This yields a multiple of m independent of q. If it vanishes:

* q in A would give `69Q₀=4(C₀/t)(t−2W)`, impossible by parity.
* For `t=q t₀` it gives `69Q₀=4C₀(1−8AW²)<0`, impossible.
* For `W=qW₀` the polynomial is linear, identically `t(4C₀q−1)` by its constant term. Thus `W′=t/2`, so `W′=1,t=2` by coprimality.

In either surviving identity `U=1,t=2` and, since `2L=1+V`,

    (8A−1)V=69Q,         Q|AV.

The last divisibility uses `Q|C` and odd Q. Each prime of Q divides V (if in A, use the equality); hence `Q|V`. The only divisor of 69 that is `7 mod 8` is 23, giving exactly T. This finishes the power-saving deletion.

## 6. Preventing the small old slots

A p-free C exceeds `p/4`, and the I p-slot has `C≥(3p+1)/4`. In a Type II p-slot, if any `q|Q` divides C then `C>X^δ`. In all these cases the second term in (3) already exceeds 1 for large X. Thus we need only avoid (5) for

    C=2^i 3^j,       Wt|C,       (W,t)=1,
    4C−1 | pt+W,     (C,W,t)≠(6,1,2).                                (6)

The omitted case fixes the other arm by (5) and is exactly T.

**Local choices.** Fix an integer `N>4·2^180`. Prescribe p equal to 1 modulo `ℓ^N` for each prime `ℓ≤N` except 5 and 23; prescribe `p≡6 mod 25, p≡11 mod 529`. Call the product modulus H. This fixes `p≡1 mod 840`, `v₃(2p+1)=v₂₃(2p+1)=1` and allows no other prime `≤N` in `2p+1`. Elsewhere take independent uniform classes modulo ℓ avoiding `0,−1/2` with uniform further lifts, also uniform further lifts at the fixed primes. We need probabilities only on finite sets of conditions.

For (6) put `m=4C−1`. Every divisor d of m with `p≡1 mod d` must divide `W+t` and satisfies

    d³≤20C².                                                         (7)

Indeed with `C=AWt` and `W≥t`, it divides `4At²+1` as well, so `d³≤(2W)²(4At²+1)≤20C²`; otherwise interchange W and t.

Through `C≤2^180` we can take d to be all of m away from 5,23. This leaves 14 of the 10,368 values by (7). The compatible tuples under

    d | W+t,    (m,25) | W+6t,    (m,23) | W+11t

are exactly `(6,1,2)`; see `smooth_slots()` in the §2 script (only exponent loops, no construction of H). The 23 condition deliberately weakens the prescribed `(m,529)|W+11t`, so this test is conservative. The script also checks that the sole survivor passes the full condition. Review B reproduced the weaker test even without the size filter. Beyond this range put `g=(m,H)`. Its part away from 5,23 satisfies (7) for any compatible tuple, so `g≤13225·3C^(2/3)`. The extra probability of (6) for fixed W,t is at most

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

## 7. Adding just one prime does not suffice

We remove `o(X/log²X)` further inputs. Suppose r is the only fresh prime in a solution other than T. By (3) it occurs in every denominator, so `r|A` by pairwise coprimality in (2), and `r>p^h`, `h=1/4−ε`, by the p-free slot. Use

    x=AUV (II) or AUt (I),        p/4<x<p/2,       k=4x−p.

Each x fixes p up to `X^{o(1)}` possibilities by the two divisor tests of §4 after splitting x. Choose `0<γ<min(.01,h/2)`. We may discard all x divisible by a square `n²` with `n≥X^γ` or by a 3-smooth number `≥X^γ`; there are `O(X^(1−γ+o(1)))` such x by summation. Here 3-smooth means supported on 2 and 3; r in this section is unrelated to the rescue prime in §6. Consequently

    x=r D w,       D=(x,Q),       w<X^γ   3-smooth,

because r and the primes of Q occur at most once in x. In particular `D≪X^(1−h)` and `2k≡1 mod D`.

**II.** When `D=1`, `UV|w`, `k|U+V`, giving the first sieve row below. When `D>1`, `k>D/2`, so `U+V>D/2` and `UV≤Dw`. No `q|D` can occur in A, since that gives `UV≤Dw/q` and `U+V≤UV+1`. Also `V>D/4`, `U≤4w`, `t≤4w`. Thus `D|V`, `D|t−2U`; the latter forces `t=2U`, so `U=1,t=2`. Then `(8A−1)V=69Q` gives `V=cD`, `c=1` or 3 (V divides x, r is in A and 23 is not in `6Q`). Write `A=ar` with a 3-smooth. This gives row two.

**I.** Here `kV=pU+t`. If `U=2t`, then `U=2,t=1`, `kV=69Q`. Any `q|D` must divide V since `2k≡1 mod D`. Thus `D|2k−1`, and k divides `69Q/D`. If `D>1`, choosing `Q/D≪X^(1−δ)` and then k and D by divisors costs a power saving. Otherwise `A=ar` with a 3-smooth, giving row three.

Assume `U≠2t`. If any `q|Q` divides V then `q|U−2t`. This recovers q by divisors after fixing `Q/q` and the exponents giving `A,U,V,t` as products of `2,3,r` and the primes of Q: q is absent from `U,t` by coprimality, r by `r|A` and the single copy in x. There are only log powers of choices of exponents since `ω(Q)≤1/δ` and the variables have polynomial size. Once Q is known, `p=(69Q−1)/2` is fixed. This again costs a power saving.

Hence `V=s r^e` with s 3-smooth and `e=O_ε(1)`. For `D>1` take `q|D`; then `V≡2t−U mod q`. If `e=0`, this recovers q by divisors as before. In fact if q occurs in U, t, or neither, the independent dividend is respectively `V−2t`, `V+U`, or `V+U−2t`. None is zero: `V=2t` forces `V=2` and contradicts `V>U≥q` in the first case, and `L≥3` in the last. For `e>0` instead fix D, w, s, e and the splitting of `x/r` into `A/r,U,t`. The congruence permits at most e classes of r modulo q since `q∤s`, costing `O_ε(1+X/(Dq))` r. Summing over `D≪X^(1−h)` with `q>X^δ`, and the other choices at `X^{o(1)}` cost per D, gives a power saving.

With `D=1` and `e>0`, `U,t≤w`, `V≥r≫X/w`, so `k≪w²`. Then `r|kU−t` and `|kU−t|≪w³<r` force `kU=t`. Coprimality gives `U=1,t=k`, hence `k|p`. This is impossible: `k=4x−p≡3 mod 4` rules out 1, and `0<k<p` since `p/4<x<p/2`. This leaves `D=1,e=0`, row four.

**Sieve rows.** Each costs `O_ε(X(log log X)^B/log³X)` for an absolute B. In each row the three listed affine forms in the free parameter equal p, r or positive divisors of `2p+1=69Q`. They have nonzero slopes and no proportional pair. If the parameter has interval length bounded by J₀ with `J₀≥X^b` for a fixed `b>0`, the count is

    ≪_{b,ε} J₀ (log log X)^B / log³ X.                             (8)

Indeed sieve through `X^σ`, `0<σ<min(δ,h,b/20)` by the Selberg upper bound as in §6, now with three roots, level `X^(b/2)`, remainders `O(3^ω(d))`. Omit 2,3,23 and the primes dividing the nonzero product of the slopes and pairwise determinants. This product is polynomially bounded; the omitted Euler factors lose at most a fixed power of `log log X` by Mertens (separate primes above `log X`). All linear forms below are integral after any indicated progression substitution.

1. II, `D=1`: sieve r, `p=4wr−k`, `2p+1` in r with `J₀≍X/w`. The choices of arms and k cost `O_η(w^η)` for any `η>0`. Sum `w^(−1+η)` over 3-smooth w, with `η<1`.
2. II, `D>1`: sieve r, `8ar−1`, `p=4aVr−(V+1)/2` in r with `J₀≍X/(aV)≫X^h`. Sum `1/a` over 3-smooth a and `1/D` over possible D. The latter sum is bounded by the Euler product for primes in `(X^δ,2X]`, hence `O_ε(1)` by Mertens.
3. I, `U=2,t=1,D=1`: `2p=kV−1`, `16ar=k(V+2)−1`. Fix `n=min(k,V)≪√X` and which it is. The other factor lies in one progression modulo `16a` by the second relation (no solutions unless its coefficient is a unit). Sieve that factor, p and r on the progression with `J₀≍X/(an)≫X^(.5−γ)`. The determinants are nonzero: for variable k the two numerators have different slopes and constant −1; for variable V their constants are −1 and `2k−1`. Sum `1/a` as before and `1/n` as in row two, also allowing 3,23 since `n|69Q`.
4. I, `D=1,V` 3-smooth: fix `a=A/r,U,t,V`, with `w=aUt` and `L=(U+V)/t`. Sieve r, `p=(4aUVr−1)/L`, `2p+1` in the one progression of r modulo L, with `J₀≍X/(wL)` (note `L≥3`). If `wL>√X` just count `O(1+√X)` possibilities per tuple, with only log powers of tuples. Otherwise the sum of `1/(wL)=1/(aU(U+V))` is bounded: use `U+V≥V`, and at most `τ(U+V)≪(UV)^(.1)` choices of t for each U,V, summing over 3-smooth `a,U,V`.

This completes the proof of the third bullet. The two fresh primes need not both be large or both be spent by a pair.

**Limit.** At a prescribed prime a paid ratio without support restrictions is still missing. In the infinite family the new factors in (3) can belong to unused slack: a method importing new denominators by a congruence and not explicitly buying their prime factors is not excluded. Even §2 only bars a particular starting alphabet. No unrestricted failure is inferred from either obstruction.

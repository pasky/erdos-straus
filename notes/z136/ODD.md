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

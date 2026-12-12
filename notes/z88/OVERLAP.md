## §0
Result: Every balanced central label in the z86 WILD box occurs at a signed match, and the same method prescribes individual exterior defects; even the failed 11119687681 pool has a genuine crossed escape at a lower threshold.            Label: PROVED (rel. Burgess, Mertens, PNT and Weil–Estermann) + finite checks
Scope: At fixed sufficiently large hard p, exact realizability of separate coordinates, not a simultaneous exterior pair or any general ES solution.
Review: none
Triage: NULL
STATUS delta: none

# Cross-word completion

## 1. Prescribe a coordinate, including its sign context

Fix a large prime p, write χ=(·/p), Δ=p^{−.01}. No p-average. The trick is to build **two** possible completions with the required slope before reading their signs. This avoids an exceptional set even for balanced labels in `notes/z86/WILD.md` §7.1. The frequencies to avoid when choosing the two multiplicative dilates matter for composite labels.

**Rectangle lemma.** Suppose `p^.49 ≪ M ≪ p^.5`, M integral. Let I,J be intervals of length `≫ΔM` with J at positive height `≍√p`. For either sign of c=±p and either prescribed character σ there exist integers

    A∈I, B∈J,      AB≡c mod M,       χ(B)=σ.

In fact there are `≫ p^{.274−o(1)}` distinct B (a coarse bound used only to avoid any bounded list). The ordinary congruence without character control would be insufficient.

*Auxiliary nonresidue.* There is a prime `q≤p^.16` not dividing M with χ(q)=−1. Indeed put `L=p^.251`, `ρ=φ(M)/M`. Among integers up to L prime to M the negative count is `(1/2+o(1))ρL` by Burgess and inclusion-exclusion (use Burgess up to divisor `d≤p^.0005` on lengths `L/d`; the remaining mass is at most `L τ(M)p^{−.0005}`). If there is no such q, every negative counted has a prime factor exceeding `p^.16`. The primes up to `p^.249` above that threshold cost at most `(log(.249/.16)+o(1))ρL` by Mertens and counting the coprime cofactors with error `O(τ(M))` per prime. Larger primes cost at most

    (1+o(1)) L/(.249 log p)  ∑_{n≤p^.002, (n,M)=1} 1/n
      ≤ (e^γ·.002/.249 + o(1)) ρL

by PNT and Mertens' product (omitting the prime factors of M, those larger than `p^.002` change the product by `1+o(1)`). The two constants sum to less than .5.

*Dilation choice.* Take `r=q m² ≍ p^.186`, `(m,M)=1` by interval inclusion-exclusion (the m-scale is at least `p^.013`). Choose `s=n²` with `(n,M)=1` and `s/r=1+O(Δ M/√p)`, the implied constant so small that `rZ,sZ∈J` on an interval of length `H≍Δ M/p^.186` (first shrink J to length a small fixed multiple of ΔM). We can choose n in an interval of length `N≍p^.093 Δ M/√p ≫ p^.073` and require

    gcd(a r+b s,M) ≤ p^.05     for 0<max(|a|,|b|)≤p^.011.        (1)

Indeed for each such pair and `d|M, d>p^.05` a forbidden congruence with `d|ar+bs` on units is impossible if a or b is zero; otherwise dividing through by `g=(b,d)=(a,d)≤p^.011` gives a unit square-root condition mod d/g, at most `p^{o(1)}` roots. Total exclusions are `≪p^{.022+o(1)}(Np^{−.039}+1)=o(Nφ(M)/M)`. Coprimality is available as for m.

*Complete the rectangle.* For Z in that interval prime to M, put `z=c/(rsZ) mod M`. Require both `r z/M, s z/M mod 1` in the image of I/M. Use in each variable a nonnegative smooth bump ≤1 supported there of width `≍Δ`, integral `≍Δ` and Fourier coefficients `≪_j Δ(1+Δ|a|)^{−j}` for every fixed j, by rescaling. Truncating at `p^.011` costs `O(H/p)` by taking j large. The constant contribution is `≫ Δ² H ρ ≫ p^{.274−o(1)}`. At each other frequency the incomplete inverse sum on Z is `≪p^{o(1)}√(M gcd(ar+bs,M)) ≪p^{.275+o(1)}` by Fourier completion and Weil–Estermann (c is a unit). To compare, retain the dependence on M: the main term is `≫ M p^{−.216−o(1)}`, the error `≪ √M p^{.025+o(1)}` including the bounded coefficient ℓ¹ norms; their ratio is at least `p^{.004−o(1)}`. Both candidate B work for the congruence, their characters are opposite, and any chosen B comes from at most two Z. This proves the lemma.

## 2. Transfer to actual matched words

Use `p=XT−sY`, `T=5Y−t`, with X,Y in

    I₀=(√p/2)[1+Δ,1+1.01Δ],    s/X ∈ a/h+[3Δ,4Δ],

and χ(XY)=−1. These are precisely the orientated boxes of `WILD` §7.1: `0<a<h≤p^.0025`, `(a,h)=1`. Then `t/Y=1−a/h+(3.9 to 5.2)Δ` by the identity. The determinant gives coprimality and the actual HJ word with the prescribed complementary runs and large outside digits, by that section's elementary continuation calculation.

**Every X in I₀** works: apply §1 with M=X, A=s, B=Y, c=−p, σ=−χ(X). It is important here that I can be far below height √p. For **every Y** one can instead prescribe the orientation after reversal and replacing a by h−a. Thus for any X,Y from that interval, *including X=Y or arbitrarily large common factors*, there are two different matched words supplying X and Y as the two left labels. Nothing imposes χ(XY)=−1 across words. To see distinctness even after choices of centre, at most `O(log p)` centres in one word have digit 5 (prefix growth); §1 leaves more than enough choices.

At `h=2` one can also prescribe the first tail `e=2s−X` itself. For instance let `P=√p/2`, and take **any integer** `e∈[6.9,7.1]ΔP`. At the real midpoint `X₀=Y₀=(1+1.005Δ)P` take `s₀=(X₀+e)/2`, `R₀=(2p+eY₀)/X₀`. Apply §1 with `M=e, A=s, B=R` in intervals of radius `c₀ Δ²P` around those real values, `sR≡p mod e`, `χ(R)=−χ(e)`. Put

    T=(sR−p)/e,   Y=2T−R,   X=2s−e.

Then `XT−sY=p`. Since `Y=(XR−2p)/e`, its error is `O(c₀ΔP)` and X's error `O(c₀Δ²P)`, so choosing the absolute constant small keeps both in I₀, and `s/X=1/2+e/(2X)` has the required slope. Also `XR≡eY mod p`, so χ(XY)=χ(eR)=−1. In particular **any previously represented integer in this tail interval** can be made the opposite exterior defect by reversing this new word. This is not a two-defect theorem.

**In fact, all six positions, away from the boundary.** Fix `h=2` and any real point in this box satisfying `XT−sY=p`, a fixed positive fraction of the interval widths away from the edges in the three coordinates `X,Y,s/X`. If *any one* of `X,s,5X−s,Y,t,5Y−t` or `2s−X,2t−Y` is integral there, it occurs with that exact value at an integral signed match. For a left coordinate, write `M=αX+βs, B=αY+βT` with the corresponding fixed primitive pair and choose a fixed complementary pair `A=γX+δs, D=γY+δT` giving `MD−AB=p`. Here `M≫Δ√p, B≍√p` and all variables are `O(√p)` (for the label `5X−s` the dual B is t). Apply §1 at c=−p around the real A,B with radii `c₀ΔM`, prescribing `χ(B)=−χ(M)`. Then `D=(p+AB)/M` moves by `O(c₀Δ√p)`, hence all original coordinates do too. This stays in the box for small enough c₀, and `XB≡YM mod p` gives the sign. For the right coordinates use the reversed real point `(Y,t,X,5X−s)` instead of `(X,s,Y,T)` and transfer the small perturbations back before checking the original inequalities. Thus even a *specified pair of distinct positions* can be used, one per word, including requiring shared labels or any arithmetically possible common factors. This says nothing about a label exactly on a real-projection endpoint; the central case needs no interior margin by the earlier direct proof.

**Arithmetic gap.** The central pooled-product question in this precise box is now exactly the following unsigned question, not a sign-correlation question: does any denominator of an ES triple have a factorization XY with *both* factors in I₀? One direction is inclusion and the other is the two-word construction, not a probabilistic inference. Prescribing one exterior via the same lemma does not prescribe the other: `e=2s−X, f=2t−Y` must obey `(8X−e)(8Y−f)=16p+ef`, an actual factorization, not just the two independent inverse congruences. Even sharing e by reversal between two words says nothing about either f. `WILD` §7.2's `p^{.9+o(1)}` ceiling concerns same-word cuts and does not apply to the construction here. Neither a contradiction to it nor a direct existence argument results.

## 3. Kill tests: remove *all* projection failures

Use the finite `WILD` §8 convention `P=√p/2`, `P<X,Y≤(1+1/w)P`. First allow every integer in that interval independently, with repetitions, no sign or coprimality test. For each `n=XY` try all residues of divisors of pn modulo `k=4n−p`. At `(p,n)=1` (p odd), a pair of opposites, reduced by its gcd to u,v, has `uv|pn` and `u+v=lk`; use

    n, lpn/u, lpn/v.

Conversely a two-term completion of `k/(pn)` by denominators `g u,g v` with `(u,v)=1` gives `k g u v=pn(u+v)` so `uv|pn` and `k|u+v`. Thus the test is exhaustive, even with repeated or common factors. On a hit ask how large a threshold L on both outside digits can be achieved, separately at X and Y, requiring a negative matched `(2,5,2)` word as in `WILD` §8. The table lists **all** hits in the two full central boxes; `(u,v)` is one payment (order arbitrary), not necessarily unique. All three are Type I.

|p,w|pairs tested|X,Y|gcd|χ(XY)|u,v|l|best L at X,Y|
|---|---:|---|---:|---:|---|---:|---|
|11119687681,80|218130|52734,52750|2|+|3300,211p|326489|11,12|
|322030801,10|402753|8976,9009|33|−|104,231p|52081|7,6|
|same|same|8980,9010|10|+|5,30532p|6113063|5,13|

So the first full-box escape at `11119687681` is **actually realizable** without widening the box. Take `(X,Y,s,t)=(52734,53239,27701,27365)` and `(52750,53259,27591,27638)`; both words meet `L=11`, but `L=16` loses the hit, consistent with `WILD` §8. Here the crossed product even has positive sign: it is not the native split and its payment uses a private factor 211. At `322030801` only the second row works at `L=6` as expected. None of the three pairs could be the two central wings of a single p-word.

**An overfull pool still fails.** At `(w,L)=(10,6)` take *every* central X in the box plus every integer s with `0<9(2s−X)<X` and every `5X−s` for those s. This contains all possible six-position labels together, even allowing unmatched and non-unit ones. Among all two-label products with repetition there is **no** completion at `229849,471241,8089` (pool sizes `167,239,22`). These finite failures do not concern the asymptotic onset of §1, nor do they rule out changing the geometry or taking multiples of products.

### Screens and replay

`CERTIFIED` here means exact integer arithmetic, one lane engine; positive triples checked by cross multiplication; no independent replay of the nulls. Use width 80 and the **full central** box, not letter-filtered, for the following controls; in composites test only n prime to the input. All panel files are in `data/z58/screens`.

|screen|controls and relevance|
|---|---|
|F1 odd squares|No nonresidue on units, so §1 cannot start. Of `3²,…,103²` (odd roots), 12 nonempty boxes, zero hits treating the input as indivisible, **six** unrestricted hits; see below.|
|F2 numerator eight|The box is empty at 11,17,131,241. 11/12 of the `r8_zeros_1e10` primes have product hits **at 4**. Centre 5, the slope sum and k here are for 4 only; the rectangle lemma is numerator-blind and cannot imply positivity.|
|F3 composites|257/285 nonempty boxes in `composite_zeros_le8e6`, 161 inputs have an unrestricted product hit. No claim for strict types, in particular none of Type II at 4545.|
|F4 restricted primes|`star_prime_zeros`: 11/14 nonempty boxes, 0 hits; `gstar_zeros`: 31/38 nonempty, 7 hits. The seven extra controls `3361,229849,471241,2031121,266401,8089,260089` have seven nonempty, three hits. No assertion requiring either restricted line.|

**F1 caution.** `notes/z86/CARRY.md` §7 F1's phrase “all divisors of px” at a square must be restricted to *not splitting the square input*. For example at `p=83²`, `n=42²`, `k=167`, divisors 1 and 166 of pn are opposite despite `(p,n)=1`. For the intended prime-style test, every divisor of n and p as a whole have positive Jacobi symbol mod k by reciprocity and squareness, so no opposite of that restricted kind is possible. The quoted master result (`WAVES.md` z86 CARRY §§2–3) is unaffected.

```
ulimit -v 1000000
timeout 180 uv run --offline --no-project python -B scripts/z88_overlap.py
```

**Assessment.** This is a fixed-p flexibility result (B6, not an independence or private-prime pooling argument). The sign-pair device is not a finite selector (B1), the power supply only concerns aliases of each prescribed coordinate (B3), and there is no coverage from small factors (B4). In particular §2 supplies no factorization of `16p+ef` and no opposite divisors at the actual `4XY−p` (B2). In `CARRY` §5 terms a Type I exit still needs a genuine `D|n²`, and in §7 the *same* hidden tuple of digits must be paid; having both marginal labels does not imply the simultaneous exclusions. I see no way to extract a direct proof from the projection argument alone.

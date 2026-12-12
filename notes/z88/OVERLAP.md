## §0
Result: Every balanced central label in the z86 WILD box occurs at a signed match; label-preserving rank descent can stall (§5), but joint lifts force signed rank ≤4 when 11 or 13 is negative and genuine hits in §9's families.            Label: PROVED (rel. Burgess, Mertens, PNT, Weil–Estermann and the elementary WILD §7.1 continuation; §7 also lower linear sieve) + CERTIFIED finite checks
Scope: At fixed sufficiently large hard p, separate coordinates (tail interval at h=2 or interior points); the descent trap is for a specific prime and specified moves. §§8–9 force small signed ranks and exact Type I solutions on specified families only. No simultaneous exterior-pair or general ES theorem.
Review: cross-model §§1–3 (`data/z88/xreview/REVIEW_OVERLAP_OPUS.md`, W1–W2 wording fixes applied); §§4–7 (`data/z88/xreview/REVIEW_OVERLAP_R1B_OPUS.md`, independent §§5–6 replay, N1 notation fix applied); §8 onward none
Triage: METHOD-CX (§5); NULL for ES overall; no novelty claimed for finite congruence families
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

**Every X in I₀** works: apply §1 with M=X, A=s, B=Y, c=−p, σ=−χ(X). It is important here that I can be far below height √p. For **every Y** apply §1 directly with `M=Y, A=t∈Y(1−a/h+[4.25Δ,4.85Δ]), B=X∈I₀, c=−p, σ=−χ(Y)`. Then `s/X=1−t/Y+(4−p/(XY))` lies in `a/h+(3.05Δ,3.95Δ)`, in the original box. Thus for any X,Y from that interval, *including X=Y or arbitrarily large common factors*, there are two different matched words in this very orientation supplying X as a left label and Y as a right label (or both as left labels by applying the every-X result twice). Nothing imposes χ(XY)=−1 across words. To see distinctness even after choices of centre, at most `O(log p)` centres in one word have digit 5 (prefix growth); §1 leaves more than enough choices.

At `h=2` one can also prescribe the first tail `e=2s−X` itself. For instance let `P=√p/2`, and take **any integer** `e∈[6.9,7.1]ΔP`. At the real midpoint `X₀=Y₀=(1+1.005Δ)P` take `s₀=(X₀+e)/2`, `R₀=(2p+eY₀)/X₀`. Apply §1 with `M=e, A=s, B=R` in intervals of radius `c₀ Δ²P` around those real values, `sR≡p mod e`, `χ(R)=−χ(e)`. Put

    T=(sR−p)/e,   Y=2T−R,   X=2s−e.

Then `XT−sY=p`. Since `Y=(XR−2p)/e`, its error is `O(c₀ΔP)` and X's error `O(c₀Δ²P)`, so choosing the absolute constant small keeps both in I₀, and `s/X=1/2+e/(2X)` has the required slope. Also `XR≡eY mod p`, so χ(XY)=χ(eR)=−1. In particular **any previously represented integer in this tail interval** can be made the opposite exterior defect **in the mirror-orientated box** by reversing this new word. Reversal need not preserve the original slope interval. This is not a two-defect theorem.

**In fact, all six positions, away from the boundary.** Fix `h=2` and any real point in this box satisfying `XT−sY=p`, a fixed positive fraction of the interval widths away from the edges in the three coordinates `X,Y,s/X`. If *any one* of `X,s,5X−s,Y,t,5Y−t` or `2s−X,2t−Y` is integral there, it occurs with that exact value at an integral signed match. For a left coordinate, write `M=αX+βs, B=αY+βT` with the corresponding fixed primitive pair and choose a fixed complementary pair `A=γX+δs, D=γY+δT` giving `MD−AB=p`. Here `M≫Δ√p, B≍√p` and all variables are `O(√p)` (for the label `5X−s` the dual B is t). Apply §1 at c=−p around the real A,B with radii `c₀ΔM`, prescribing `χ(B)=−χ(M)`. Then `D=(p+AB)/M` moves by `O(c₀Δ√p)`, hence all original coordinates do too. This stays in the box for small enough c₀, and `XB≡YM mod p` gives the sign. For the right coordinates use the reversed real point `(Y,t,X,5X−s)` instead of `(X,s,Y,T)` and transfer the small perturbations back before checking the original inequalities. Thus even a *specified pair of distinct positions* can be used, one per word, including requiring shared labels or any arithmetically possible common factors. This says nothing about a label exactly on a real-projection endpoint; the central case needs no interior margin by the earlier direct proof.

**Arithmetic gap.** The central pooled-product question in this precise box is now exactly the following unsigned question, not a sign-correlation question: does any denominator of an ES triple equal XY with *both* factors in I₀? The corresponding equivalence also holds if one replaces equality by divisibility. For equality the box gives only `O(Δ²p)` pairs and `4XY−p≍Δp`; nothing here justifies a random-residue law at that scale. One direction is inclusion and the other is the two-word construction, not a probabilistic inference. Prescribing one exterior via the same lemma does not prescribe the other: `e=2s−X, f=2t−Y` must obey `(8X−e)(8Y−f)=16p+ef`, an actual factorization, not just the two independent inverse congruences. Even sharing e by reversal between two words says nothing about either f. `WILD` §7.2's `p^{.9+o(1)}` ceiling concerns same-word cuts and does not apply to the construction here. Neither a contradiction to it nor a direct existence argument results.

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

`CERTIFIED` here means exact integer arithmetic; positive triples checked by cross multiplication. Opus independently replayed the counts and nulls by a different divisor test (`data/z88/xreview/REVIEW_OVERLAP_OPUS.md` §4). Use width 80 and the **full central** box, not letter-filtered, for the following controls; in composites test only n prime to the input. All panel files are in `data/z58/screens`.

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

## 4. R1b: minimum unpaid cofactor, with the full positive moves

Return to one hard prime p, q its least nonresidue. Take positive `a,b≡3 mod 4` and put

    X=(p+a)/4,  Y=(pb+1)/4,  D=(ab−1)/4=bX−Y.

Row order throughout this note and the scripts is `(a,b,u,d)`; triples omit d. Call `D=u d`, `d|X²` a partial payment, with u the unpaid cofactor; allow smaller-than-maximal payments. Equivalently `d|Y²` since `(b,D)=1`. At rank `u=1` use `E=X²/D` and the integral triple `X,bE−X,pY` (`CARRY` §5); indeed `bE−X=XY/D>0`. Conversely every Type I point has such data. Initially require χ(d)=−1, essential against the trivial `a=b=3,d=1,u=2` and automatic at any real payment by reciprocity. The signed minimum exists and is `<4q` by `d=q`, `a=−p mod 4q`, `b=−1/p mod 4q` (least positive representatives). No conclusion about ES from its size. A global minimum >1 would rule out every strict reduction simultaneously; the question is how much that joint failure forces.

**All three kinds of retained data.** At fixed a, take every `d'|X²` and every positive `u'≤u` with `4u'd'≡−1 mod a`. Then `b'=(4u'd'+1)/a` works, including the sign if requested and χ(d')=−1. Likewise at b use **all** `d'|Y²`. In particular there is an actual involution on divisors: `d↔Y²/d`, with the least rank residue `u↔1/u mod b`; at a the duality `d↔X²/d` gives `u↔1/(p²u) mod a` when a is prime to p. This uses actual divisors and positive representatives, not an inverse in a group generated by their residues. It need not lower the rank. Even transpose can be tested: retain the integer a or b but use it in the other slot, replacing its divisor supply appropriately.

At fixed signed d write `d=T v²` with T squarefree. Then `M=T v` is the least integer whose multiples are exactly the X with `d|X²`; `T≥q`. For **any** rank `u'≤u<4q`,

    a'b'=4u'd+1 <16 M²,   a'≡−p mod 4M,    b'≡−1/p mod 4M.

Thus **one of the two ends is forced to be least**. It suffices to try those two orientations against the actual product, keeping the other end positive; this includes changing *both* a and b. In particular with `d=q` at the initial row even one-label freedom cannot move either lift at nonincreasing rank: both ends already have their least values. This restriction comes from the positive height and disappears if one keeps only a sign and two congruences. In the small-rank case `u≤4` the same bound holds also for any unsigned d with `T≥2` (at `T=1` use direct factoring).

**Sharp caution on saturated primes.** If `u=ℓ` for ℓ=2 or 3 at a signed payment, reciprocity gives `(ℓ/a)=+1`, so `ℓ|X`; this alone is not enough. Unless `v_ℓ(d)=2v_ℓ(X)` it pays immediately. But at `p=229849,a=59,b=2063,u=3,d=10143` we have `3∥X`, `9|d`. This is outside the coprime one-step rule of `CARRY` §5. A different strict path is `(59,39,25)→(59,131,4)→(1991,131,1)` (triples are a,b,u).

## 5. R1b: joint failure of every such descent at a least-nonresidue start

**Example.** Use

    w=2097503564353303, p=356w−19=746711268909775849,
    t=75w−4, J=89w+14, K=1691w−90.

All five integers `p,w,t,J,K` are prime, q=89. The least start `(a,b,u,d)=(19,75,4,89)` has `X=89w, Y=89t`. At the transposed labels the two new supplies are `(p+75)/4=J`, `(19p+1)/4=K`. The following lists the **least positive** `−1/(4d')` residues at all square divisors, even allowing either sign. For the first two lines use `d'=89^i z^j` (i slow, j fast, both 0..2); last two use powers 0..2 of the indicated prime.

|retained slot|supply|least ranks|
|---|---|---|
|a=19|89w|14,9,18, **4**,8,16,12,5,10|
|b=75|89t|56,61,41, **4**,74,19,11,16,71|
|b=19|K|14,18,15|
|a=75|J|56,26,71|

So the only nonincreasing row is the start itself, even dropping the sign test and allowing transposition. Fixed d was covered in §4. There is no unrestricted two-term completion at either p-free X: at a=19 the residues of divisors of X are `1,13,10,16`, no opposites; at a=75 the prime J is not −1 mod 75. These tests cover Type II, Type I having already been excluded at both X. At a retained p-multiple `pY` the residual is `b/Y` in lowest terms, so the fixed-b check is exhaustive as well.

**Actual escape.** Keep q as a factor, not the entire paid part. Change **both** lifts to `a=19+2·356=731`, `b=75+356=431`. Then `D=89·885`, `X=89(w+2)` and `885|w+2`. This is an integral Type I point. The radius two in lift steps is minimal here: among `a=19+356j,b=75+356i`, `0≤i,j≤1`, the rows with a zero index were already excluded and the remaining `D=89·454` has 227 absent from `X=89(w+1)` (`w+1≡183 mod 227`). Thus the failure of every move preserving a whole label or the paid divisor is not a failure of all negative-seed multiples. In particular this is a local minimum, not a global minimum, and not an obstruction to ES.

## 6. Neutral involutions and checks

Dropping the sign requirement suggests always starting with `(3,3,2,1)`. Even *all* same-slot nonincreasing moves (keeping a or b or d, **not** transposition in this example) close into just five rows at `p=322030801`. Put `x=(p+3)/4, y=(3p+1)/4`. The other four rows have rank 2, either `a=3,d=x or x²`, or `b=3,d=y or y²`, with the other end `(8d+1)/3`. Exactly these choices at 3 follow from primality and `x,y≡1 mod 3`. The new Y values are `x(2p+1)/3, x(p+1)(p+2)/6`, respectively, and the new X values are `y,y(p+1)/2`. All the factors `x,y,(2p+1)/3,(p+1)/2,(p+2)/3` are primes. The script exhausts the other ends and fixed-d moves as in §§4–5 and even excludes Type II completions at every retained X. This example still has the genuine escape in §3.

**Replay §§4–6 (CERTIFIED finite, one engine).** `scripts/z88_overlap_rank.py` proves primality via trial division or complete `n−1` factorization and a unit of order `n−1`. It exhausts the local moves in §§5–6 and checks successes by integer cross multiplication. `229849` takes the two strict signed steps in §4, `471241` goes from `(35,63,29)` to `(35,367,1)`, and `8089` starts at rank one. Also checked are strict paths at `11119687681,322030801,2031121,266401,260089,9601,26041,1672609,3153419441929`. `3361` starts at `(27,31,19)`; no assertion here about its full descent graph.

```
ulimit -v 700000
timeout 40 uv run --offline --no-project python -B scripts/z88_overlap_rank.py
```

F1–F4 supplements to §3: no signed d for an odd square, and even an unsigned exact payment would require `(D/a)=−1` although every prime divisor of X coprime to a gives +1 (here `D|X²` and `(D,a)=1`). No statement transferring a rank-one solution at 4 to numerator 8; e.g. the triple formula uses `4D=ab−1`, not 8. Among the `1 mod 8` controls the *initial* signed rank is one on 1/11 R₈ zeros, 2/14 (★) prime zeros and 12/30 restricted prime zeros. No strict-type assertion for composites.

## 7. Preserving an unpaid prime over a complete cross-word grid

Here is a limit to the opposite idea: retain only the small primes of a lift and take the labels a,b **independently**, as §2 allows. One can indeed keep a real unpaid prime through every pairing and even force exactly the same *maximal* payment. But that flexibility is at high rank.

**Proposition (PROVED relative also to the lower linear sieve).** For every sufficiently large hard p and each odd prime `r≤p^.02` different from q, there are sets A,B of at least `⌊p^.015⌋` central labels each in I₀ such that for **all** `a∈A,b∈B`,

    gcd(D,X²)=q,       v₂(D)=2,       r∥D.

In particular both 2 and r are unpaid in the actual cofactor, not just in a guessed progression. No independence of prime factors is used.

*Proof.* By §1's auxiliary bound (choose any admissible M) `q≤p^.16`. Work modulo `L=32q²r²`. Choose a unit class `a≡3 mod 8`, `a≡−p mod q`, `a≢−p mod r` and take `b≡(1+16qr)/a mod L`. Then `a,b≡3 mod 8`, so X,Y are odd. We have `q∥D`, `v₂(D)=2`, `r∥D`, `q|X,Y`, and `r∤X`. Both progressions have lengths in parameter space `N≍p^.49/L ≫ p^.13` inside I₀.

On the a progression sieve X free of primes `ℓ≤p^.02` outside `2qr`: each such ℓ deletes one residue, with count `N/d+O(1)` on squarefree products d of these primes. The dimension-one lower linear sieve with level `p^.08`, s=4 gives `≫N/log p` choices (Mertens, summed floor error `O(p^.08)`); omitting primes only improves the dimension bound. Select `⌊p^.015⌋` of them. Outside `2qr` each X has `O(1)` prime factors, all larger than `p^.02` and below p. Delete from the b progression all choices with Y divisible by any of these primes. The coefficient `pL/4` is invertible there, so the cost is `O(p^.015(Np^{−.02}+1))=o(N)`. For all remaining pairs, no prime outside q divides both X and Y. Since `D=bX−Y` and `q∥D`, this proves the claim. Each integer label is supplied by its own signed word under §2, even if they would not form a native matched pair.

**Where the ranks separate.** In I₀, `D≍p`. Any signed payment at rank `u<4q` requires `d≫p/q`, and `M=√(Td)≫√p` in §4 since `T≥q`. Thus `M|X,Y` is an actual large common divisor; for a fixed a, each such `M|X` allows at most **one** b in the interval (`b≡−1/p mod 4M`), hence at most `p^{o(1)}` possibilities in total. The grid preserves the small unpaid prime but has rank `D/q≍p/q`, far above that scale. It does not show that *all* pairings are bad outside the chosen grid. Conversely the complementary-divisor involutions at one paid label do function at the correct scale, but §5 falsifies forcing descent by them, even augmented as there. To attack the actual minimum one must still change both ends and the paid divisor together. No proof of ES.

## 8. R2a: paying from a *new* window

A structural difference from enumerating fixed pairs `(a,b)` is that the payment d can use an entire private cofactor of X (or Y), with multiplicity 0, 1 or 2. At a fixed a put `X=M R`. For each `d₀|M²`, try `d=d₀ R^e`, `0≤e≤2`, and `u≡−1/(4d) mod a`. If the p-class is known mod `4Ma`, then R mod a is known. The sign of d is negative iff `(u/a)=1`, by §4; no unknown factor sign is imposed. The same applies to b with `Y=MR`, only needing p mod `4M` since `4MR≡1 mod b`. No distribution input. Crucially this is a test of actual positive divisibility, not a demanded residue of an unavailable divisor.

**First reduction.** For every hard prime p with q=11, the signed minimum is at most 4. In fact at `p≡3361 mod 9240` one can force an integral Type I solution except possibly `p≡1 mod 27`. At this class set `a=27`, `M=77`. In order of `p mod 27 = 1,4,7,10,13,16,19,22,25`, use `(u,d₀,e)`

    (4,11,2), (1,77,2), (1,5929,1), (1,49,1), special,
    (1,7,1), (1,539,2), (1,847,1), (1,11,2).

At 13 use `(a,b)=(599,119)` since `p≡3361 mod 3960`, `990|X` and `D=17820|990²`. The changed payment need not retain the primer 11: the `49R` row really does use R. At `p≡2521 mod 9240` one can take `b=27`, `M=77`, `d=11(Y/77)²`, `u=4`. At `2041,5161 mod 9240` use `d=11·49`, `u=4` and `a=115,75` respectively. The other 26 hard classes with negative 11 already have rank-one fixed pairs, checked below.

**Joint change at the §5 trap.** The escape can also be effected by a payment genuinely depending on a new private factor. Use `b=431`, `M=153944190=2·3²·5·89·19219`, `d₀=28836=2²·3⁴·89`, `u=e=1`. These are selected by `b|d₀+M`, the e=1 test, not by requiring `b|4d₀+1`. The true `R=Y/M=59·8858387413`, hence the new `d=d₀R` is **even** (2 was unpaid), `a=139869949949279`, and the whole row pays. This includes the prime 89 but changes both ends and d. The same formula works on the class mod `4M`.

## 9. Two negative primers: rank and surviving factor restrictions

**Proposition (PROVED by finite symbolic checks).** Let p be any prime in the six hard classes. If **either** 11 or 13 is a nonresidue, the signed minimum is ≤4. If **both** are nonresidues, this construction gives an actual Type I hit on 172 of the 180 classes mod 120120, and after refining by the two further ternary digits, on at least 1581 of the 1620 classes mod `9·120120`. The unsolved classes have additional factor restrictions below. This is a fixed-input implication, not a frequency assertion; the two negative primes need not be the only ones. These small-primer statements are not claimed to be new congruence records.

*Proof and replay details.* In the right version of §8, `4MR≡1 mod b` and the three tests are respectively

    b|4u d₀+1,      b|u d₀+M,      b|u d₀+4M².

For d dividing Y², `(d/b)=χ(d)` by reciprocity using `pb≡−1` at each prime dividing Y (and `b≡7 mod 8` when Y even). Thus `χ(d)=−1` iff `(u/b)=1`. At either slot, given the polynomial congruences, the other end is a positive integer `≡3 mod 4` and `d|X²,Y²`; at `u=1` the §4 formula applies. Primality of R or any independence between its factors is never assumed.

First for `q₀=11,13` separately, let `K=840q₀`. For every `m|210` put `M=q₀ m` and take every `h|M, a|4Mh+1` with `a≡3 mod 4`. Use `u=1,d=Mh` on all classes `p≡−a mod 4M`. Among the 30 and 36 eligible classes mod K, respectively, the residue tests in `single()` cover all but 4 and 12 this way. For the exceptions that function lists the right-hand recipes `(b,M,d₀,e,u)` explicitly, checked with `d₀|M²`. The numbers assigned ranks 1,2,3,4 (not asserting minimality) become `(26,0,2,2)` and `(26,4,4,2)`. This includes the improvement at `p≡2041,3361 mod 9240` to rank 3 via `b=119,M=330,d₀=9,e=1`.

Next take the better assignment when both primers are negative and allow both at once in M. Four further classes join rank one by right-hand `u=1,e=2` recipes: `49561,66721 mod 120120` via `(b,M,d₀)=(31,286,52)` and `60601,94921` via `(203,429,117)`. The remaining eight are shown below. This is not a claim that every successful payment retains both primers.

**Saturation.** At `u=ℓ=2,3` and `d=d₀R^e` we need exactly

    2v_ℓ(M)−v_ℓ(d₀)+(2−e)v_ℓ(R) ≥ 1

for that row to pay; the other primes are already paid. Thus at `b=47,M=78,d₀=52,e=2,u=2` the 2 is *always* saturated. In contrast all three rank-3 recipes `b,M,d₀=(119,330,9),(11,39,9),(239,390,6084)` have e=1 and pay when `3|R`, an actual ternary digit condition. Combining those digits with §8 at `3361 mod 9240` gives 33 additional classes. Here `P=p mod 120120`; the third column lists the sufficient additional residues of p mod 27, not residues of a lift index.

|P|assigned u|additional paid digits|window for the remaining rows|
|---|---:|---|---|
|3361|3|all `1 mod 3` except 1|`b=11,M=39`|
|20521|3|4,13,22|`b=11,M=39`|
|40321|2|all `1 mod 3` except 1|`a=27,M=77`|
|57961|3|4,13,22|`b=11,M=39`|
|58801|3|all `1 mod 3` except 1|`b=19,M=65`|
|79081|4|none|`b=19,M=65`|
|104161|3|7,16,25|`b=239,M=390`|
|113401|4|none|`b=19,M=65`|

**Use *all* factors of the new window.** Write r for the indicated endpoint and R for its cofactor as in §8. On any remaining input, the failure of every rank-one row retaining that endpoint implies the following restrictions on the prime factors of R, counted with multiplicity:

* At `b=11` every prime factor is `1 mod 11` except **exactly one** `6 mod 11`.
* At `b=19` or `a=27`, put `z=3 mod 19` or `z=5 mod 27`, respectively. The non-1 residues are exactly one of the multisets `(z)`, `(z⁻¹,z,z)`, `(z⁻¹,z²)`.
* At `b=239` every divisor is in the 94-element set defined by the next test. No analogous small list claimed there.

Indeed, for **every** divisor F of R, try `d=d₀ F^i (R/F)^j`, `d₀|M², 0≤i,j≤2`. These are true divisors, even if F and its complement share primes. The surviving F residues satisfy `4d+1≠0 mod r` for all these choices. At `r=11,19,27,239` the R residues are `6,3,5,184`. The finite checks in `remaining()` give survivor sets `{1,6}`, `{1,3,9,13}`, `{1,5,11,25}` and the stated size 94. Two factors 6 are impossible in the first case. In the middle cases z has order 18 and all subset exponent sums must stay in `{-1,0,1,2}` mod 18. Hence there is at most one negative exponent, positive exponents sum to at most 2, and the total exponent must be 1. This gives the lists. Conversely the listed multisets really do avoid all `4d+1≡0 mod r` at that endpoint (checked by multiplying the small residue sets back). A point elsewhere is not excluded. Unlike a congruence refinement, this last implication can use a prime divisor of R of arbitrary size.

```
ulimit -v 700000
timeout 30 uv run --offline --no-project python -B scripts/z88_overlap_shift.py
```

One exact lane check, no independent replay yet. Each recipe is checked for **all** `p=P+kK` via the constant term and vanishing of the step of R mod r when e>0. §8's named prime triple is checked by cross multiplication. F1–F4: as in §6, these rows require a negative primer, are specific to 4, use no composite extension, and are not restricted (★) or R₈ rows. The factor sets concern actual Type I payments; neither a bound on the number of untested classes nor small u implies a missing hit. There is still no argument forcing a contradiction to all remaining factorizations or treating arbitrary least nonresidues.

## §0
Result: At every large hard p, force strict chains of Type I rank drops through pairwise coprime negative cofactor supports (§10); any global-minimum payment on all but at most six of the h+1 right endpoints per chain must split both sides (§11; asymptotic only, astronomically large p).            Label: PROVED (rel. Burgess, Mertens, PNT, Weil–Estermann and the elementary WILD §7.1 continuation; §7 also lower linear sieve; §§10–11 Burgess, Mertens, PNT and Bourgain–Garaev Thm 8) + CERTIFIED finite checks
Scope: At fixed sufficiently large hard p, separate coordinates (tail interval at h=2 or interior points); the descent trap is for a specific prime and specified moves. §§8–9 force small signed ranks and exact Type I solutions on specified families only. §§10–11 are real rank drops on selected rows, not a decrease of the best global upper bound. §§12–14 characterize only the positive-charge split (13), including unrestricted companions. No simultaneous exterior-pair or general ES theorem.
Review: cross-model §§1–3 (`data/z88/xreview/REVIEW_OVERLAP_OPUS.md`, W1–W2 wording fixes applied); §§4–7 (`data/z88/xreview/REVIEW_OVERLAP_R1B_OPUS.md`, independent §§5–6 replay, N1 notation fix applied); §§8–9 (`data/z88/xreview/REVIEW_OVERLAP_R2_OPUS.md`, independent symbolic recipe and factor-set replay, R2-1 scope clarified); §§10–11 (`data/z88/xreview/REVIEW_OVERLAP_R2B_OPUS.md`, R2b-1 precision applied); §§12–14 `data/z88/xreview/REVIEW_OVERLAP_R3_OPUS.md` (independent enumeration and R3-1 correction below)
Triage: METHOD-CX (§5); BARRIER-SCOPED (§13); NULL for ES overall; no novelty claimed for finite congruence families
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

**First reduction.** For every hard prime p with χ(11)=−1, the signed minimum is at most 4. In fact at `p≡3361 mod 9240` one can force an integral Type I solution except possibly `p≡1 mod 27`. At this class set `a=27`, `M=77`. In order of `p mod 27 = 1,4,7,10,13,16,19,22,25`, use `(u,d₀,e)`

    (4,11,2), (1,77,2), (1,5929,1), (1,49,1), special,
    (1,7,1), (1,539,2), (1,847,1), (1,11,2).

At 13 use `(a,b)=(599,119)` since `p≡3361 mod 3960`, `990|X` and `D=17820|990²`. The changed payment need not retain the primer 11: the `49R` row really does use R. At `p≡2521 mod 9240` one can take `b=27`, `M=77`, `d=11(Y/77)²`, `u=4`. At `2041,5161 mod 9240` use `d=11·49`, `u=4` and `a=115,75` respectively. The other 26 hard classes with negative 11 already have rank-one fixed pairs, checked below.

**Joint change at the §5 trap.** The escape can also be effected by a payment genuinely depending on a new private factor. Use `b=431`, `M=153944190=2·3²·5·89·19219`, `d₀=28836=2²·3⁴·89`, `u=e=1`. These are selected by `b|d₀+M`, the e=1 test, not by requiring `b|4d₀+1`. The true `R=Y/M=59·8858387413`, hence the new `d=d₀R` is **even** (2 was unpaid), `a=139869949949279`, and the whole row pays. This includes the prime 89 but changes both ends and d. The same formula works on the class mod `4M`.

## 9. Two negative primers: rank and surviving factor restrictions

**Proposition (PROVED by finite symbolic checks).** Let p be any prime in the six hard classes. If **either** 11 or 13 is a nonresidue, the signed minimum is ≤4. If **both** are nonresidues, this construction gives an actual Type I hit on 172 of the 180 classes mod 120120, and after refining by the two further ternary digits, on at least 1581 of the 1620 classes mod `9·120120`. The classes left by these particular recipes have additional endpoint restrictions below. These are **not** survivors of the full §8 family: the broader Opus search (`REVIEW_OVERLAP_R2_OPUS.md` §3) reports 1609/1620 hits already in that family. This is a fixed-input implication, not a frequency assertion; the two negative primes need not be the only ones. These small-primer statements are not claimed to be new congruence records.

*Proof and replay details.* In the right version of §8, `4MR≡1 mod b` and the three tests are respectively

    b|4u d₀+1,      b|u d₀+M,      b|u d₀+4M².

For d dividing Y², `(d/b)=χ(d)` by reciprocity using `pb≡−1` at each prime dividing Y (and `b≡7 mod 8` when Y even). Thus `χ(d)=−1` iff `(u/b)=1`. At either slot, given the polynomial congruences, the other end is a positive integer `≡3 mod 4` and `d|X²,Y²`; at `u=1` the §4 formula applies. Primality of R or any independence between its factors is never assumed.

First for `q₀=11,13` separately, let `K=840q₀`. For every `m|210` put `M=q₀ m` and take every `h|M, a|4Mh+1` with `a≡3 mod 4`. Use `u=1,d=Mh` on all classes `p≡−a mod 4M`. Among the 30 and 36 eligible classes mod K, respectively, the residue tests in `single()` cover all but 4 and 12 this way. For the exceptions that function lists the right-hand recipes `(b,M,d₀,e,u)` explicitly, checked with `d₀|M²`. The numbers assigned ranks 1,2,3,4 (not asserting minimality) become `(26,0,2,2)` and `(26,4,4,2)`. This includes the improvement at `p≡2041,3361 mod 9240` to rank 3 via `b=119,M=330,d₀=9,e=1`.

Next take the better assignment when both primers are negative and allow both at once in M. Four further classes join rank one by right-hand `u=1,e=2` recipes: `49561,66721 mod 120120` via `(b,M,d₀)=(31,286,52)` and `60601,94921` via `(203,429,117)`. The eight left by this particular list are shown below, not all minimal even within §8. This is not a claim that every successful payment retains both primers.

**Saturation.** At `u=ℓ=2,3` and `d=d₀R^e` we need exactly

    2v_ℓ(M)−v_ℓ(d₀)+(2−e)v_ℓ(R) ≥ 1

for that row to pay; the other primes are already paid. Thus at `b=47,M=78,d₀=52,e=2,u=2` the 2 is *always* saturated. In contrast all three rank-3 recipes `b,M,d₀=(119,330,9),(11,39,9),(239,390,6084)` have e=1 and pay when `3|R`, an actual ternary digit condition. Combining those digits with §8 at `3361 mod 9240` gives 33 additional classes. Here `P=p mod 120120`; the third column lists the sufficient additional residues of p mod 27, not residues of a lift index.

|P|u from this list|additional paid digits|window for rows left by this list|
|---|---:|---|---|
|3361|3|all `1 mod 3` except 1|`b=11,M=39`|
|20521|3|4,13,22|`b=11,M=39`|
|40321|2|all `1 mod 3` except 1|`a=27,M=77`|
|57961|3|4,13,22|`b=11,M=39`|
|58801|3|all `1 mod 3` except 1|`b=19,M=65`|
|79081|4|none|`b=19,M=65`|
|104161|3|7,16,25|`b=239,M=390`|
|113401|4|none|`b=19,M=65`|

**Use *all* factors of the new window.** Write r for the indicated endpoint and R for its cofactor as in §8. On any input left by this list (including classes already covered by other recipes), the failure of every rank-one row retaining that endpoint implies the following restrictions on the prime factors of R, counted with multiplicity:

* At `b=11` every prime factor is `1 mod 11` except **exactly one** `6 mod 11`.
* At `b=19` or `a=27`, put `z=3 mod 19` or `z=5 mod 27`, respectively. The non-1 residues are exactly one of the multisets `(z)`, `(z⁻¹,z,z)`, `(z⁻¹,z²)`.
* At `b=239` every divisor is in the 94-element set defined by the next test. No analogous small list claimed there.

Indeed, for **every** divisor F of R, try `d=d₀ F^i (R/F)^j`, `d₀|M², 0≤i,j≤2`. These are true divisors, even if F and its complement share primes. The surviving F residues satisfy `4d+1≠0 mod r` for all these choices. At `r=11,19,27,239` the R residues are `6,3,5,184`. The finite checks in `remaining()` give survivor sets `{1,6}`, `{1,3,9,13}`, `{1,5,11,25}` and the stated size 94. Two factors 6 are impossible in the first case. In the middle cases z has order 18 and all subset exponent sums must stay in `{-1,0,1,2}` mod 18. Hence there is at most one negative exponent, positive exponents sum to at most 2, and the total exponent must be 1. This gives the lists. Conversely the listed multisets really do avoid all `4d+1≡0 mod r` at that endpoint (checked by multiplying the small residue sets back). A point elsewhere is not excluded. Unlike a congruence refinement, this last implication can use a prime divisor of R of arbitrary size.

```
ulimit -v 700000
timeout 30 uv run --offline --no-project python -B scripts/z88_overlap_shift.py
```

Exact lane check plus Opus independent replay of the stated recipes, saturation and factor sets (not a claim of optimal coverage). Each recipe is checked for **all** `p=P+kK` via the constant term and vanishing of the step of R mod r when e>0. §8's named prime triple is checked by cross multiplication. F1–F4: as in §6, these rows require a negative primer, are specific to 4, use no composite extension, and are not restricted (★) or R₈ rows. The factor sets concern actual Type I payments; neither a bound on the number of untested classes nor small u implies a missing hit. There is still no argument forcing a contradiction to all remaining factorizations or treating arbitrary least nonresidues.

## 10. R2b: strict rank descent through distinct negative supports

Write B for a negative cost in `notes/z88/EXTRACT.md` §§9–10 (ef6b1410f), `X=(p+B)/4` (there Y), and `α=−1/p mod B` least positive. The supplied digit gives exactly `(B,s,α,X)` here. Direct payment is `α|X`. I use two-variable inverse equidistribution to start a **chain** in a very narrow band of these digits, not to assume the cofactor independent of its row. In particular there is no hypothesis on 11 or 13.

**Theorem (relative to Burgess, Mertens and Bourgain–Garaev Thm 8).** For each sufficiently large hard p put

    P=p^.3325,   δ=p^{−.001},   h=⌊10^{−8} log p / log log p⌋,   D=2^h.

Let F be 1 or the square of **any prescribed prime** `f>D` with `F≤p^.00008`. For at least `p^.3312` distinct costs `P/5≤B≤P` the following hold. One has `DF|X`. With `u₀=α` and `u_j=2u_{j−1}−B` through j=h put

    d_j=X/2^j,   b_j=(4u_j d_j+1)/B,   V_j=(p u_j+2^j)/B.

These are signed rows `(B,b_j,u_j,d_j)` at strictly decreasing positive ranks and strictly decreasing positive right endpoints. One has `δB≤u_h≤2δB`, `F|u_h`. Thus one can additionally pay F at the last row: `d'=F d_h|X²`, `u'=u_h/F`, still with χ(d′)=−1. Moreover

    (p b_j+1)/4=d_j V_j,     χ(V_j)=−1,
    V_j=p−2^j(p−V₀),          gcd(V_i,V_j)=1   (0≤i<j≤h).

In particular the new right supports have pairwise distinct negative prime factors available in their V-parts. This is not a claim that the **whole** right supports are coprime. The terminal rank **upper** bound remains much larger than the global `<4q` of §4. Within each chain all V-parts are pairwise coprime, not across different chains; but all b endpoints are distinct even across the chosen costs.

*Algebra.* Require `α/B∈1−1/D+[δ,2δ]/D`. Then the positivity and rank inequalities hold, `b_j=b_{j−1}−4d_j`, and `B b₀=4αX+1`. The signs follow from `χ(2)=+1`, `χ(B)=−1`. The displayed formulas follow by substitution. For the distinctness assertion, with `L=2^j`, `b_j=p·u_j/(LB)+u_j/L+1/B`. The first coefficient is reduced since `(u_j,B)=1` and `u_j` is odd for j>0. Its denominator distinguishes the pair (B,j); the gap after scaling is at least `p/(DP)²≫P` since `P³=p^.9975` and `D=p^{o(1)}`. This exceeds the possible error from the last two terms. Since `V_j` is a p-unit, every common prime at i,j divides `2^{j−i}−1`. It suffices to keep every V off the primes in `S={ℓ prime : ℓ|∏_{k=1}^h(2^k−1)}`. This costs control at only `O(h²)` primes, each `<D`.

*Supply of the chain.* Take B=xy in two origin-based dyadic intervals at exponents .28 and .0525. For a modulus m small enough, prescribing `α mod m` at fixed B mod m and `(B,m)=1` is one inverse arc: choose `0≤k<m` with `α+kB≡0 mod m`. Then `z=(α+kB)/m` is the least positive representative of `−1/(pm) mod B`, and

    z/B=(α/B+k)/m = (B^{-1} mod pm)/(pm) − 1/(pmB).

The inverse on the right splits by CRT into a fixed term and the bilinear phase `m^{-1} x^{-1} y^{-1}/p` with inverses mod p. This is the gain over merely counting supported B: Bourgain–Garaev applies with both coefficient sets freely restricted. It will even let us impose the simultaneous no-collision conditions above.

Here are details. Put `W=F ∏_{3≤ℓ≤20h} ℓ` (products over primes), `Q=4DW`, and `N₁=⌊p^.28⌋`, `N₂=⌊p^.0525⌋`. Work with

    N₁/2<x≤N₁,    N₂/2<y≤N₂,   x≡−p mod Q,   y≡1 mod Q,
    χ(xy)=−1,     (xy,∏_{ℓ∈S}ℓ)=1.

Thus `Q≤p^{.00008+o(1)}`, `DF|X`. Before restricting α there are `N≫P/Q²` such pairs. Indeed we may even delete all primes in `(20h,h⁶]` from each variable. Their reciprocal sum is ≤`log 6+o(1)`; inclusion-exclusion through 21 factors gives a positive constant lower bound relative to the progression length, since the product of the local densities is `≥exp(−2+o(1))` and the truncation error ≤`2^22/22!`. Products at this truncation are `p^{o(1)}`, so all accumulated counting errors are negligible. For x the same lower bound up to a constant holds on *either* character sign by Burgess on the progression indices (length `≥p^{.2799}` for large p, step a unit); y needs no sign. The remaining primes of S are larger than h⁶, so deleting their multiples by the union bound costs relative `O(h²/h⁶+h²Q/N_i)=o(1)`.

For `m≤p^.00009` supported on W and S and divisible by W, prescribe any collection of α residues mod m depending on B mod m, of the same size J in every occupied class. The number of pairs also meeting the required arc for α/B is

    N (δ/D) J/m + O(P m³ p^{−.00211}).                         (10)

Indeed fix x,y separately mod m and one α residue, and use the inverse arc above, of length `δ/(Dm)`; the converse is exact since `m z=kB+α`, `0<α<B`, and k fixes its residue. The perturbation `1/(pmB)` is absorbed by enlarging and shrinking the arc by `1/p`. Apply Erdős–Turán through `⌊p^.01⌋`. Each nonzero frequency is a unit mod p. The sign projector splits into two products of bounded weights, and all restrictions on x,y including the S filter are separable. Bourgain–Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, Thm 8 (`sources/lit2026/arxiv-1211.4184-bour-gar-reciprocals.pdf`), on `[1,N₁]×[1,N₂]` with `k₁=2,k₂=10` gives `≪P p^{−.002125+o(1)}`: in the two factors `N_i^{k_i−1}/√p+√p/N_i^{k_i}` the savings are .06 and .025, both raised to `1/40`. Sum the logarithmic weights and at most m³ choices. No assertion about a **single** arbitrarily short interval sum of inverses is needed.

Prescribe α mod W by `α≡B−1/p` at the small odd primes and `Dα≡(D−1)B mod F`. Then `V₀≡p`, hence every `V_j≡p` at the small primes, and `F|u_h`. For each remaining `ℓ∈S` delete α residues giving `ℓ|V_j` at any j. Their number `ρ_ℓ≤h+1` is independent of B: the forbidden residues are

    α ≡ B−1/p−2^{−j}B mod ℓ.

For `20h<ℓ≤h⁶` in S impose these deletions by Bonferroni, through `100h−1` terms for the lower bound and `100h` for the upper. The density product `Π=∏(1−ρ_ℓ/ℓ)` is `≥exp(−5h)` for large p since `∑ρ_ℓ/ℓ≤(h+1)(log 6+o(1))≤2h` by Mertens on `(20h,h⁶]` (only that range here) and every fraction is below 1/10. The next elementary symmetric sum at either truncation is `≤(2eh/(100h))^{100h}=o(Π)` (or smaller). In each intersection use (10) with `m=W` times the selected prime product, `J` the product of their ρ's. The same calculation gives an upper bound if one further `ℓ>h⁶` of S is required to be bad, with the density multiplied by `ρ_ℓ/ℓ`. Those multipliers sum to `O(h³/h⁶)=o(1)`, so the union bound now works *relative* to Π.

In all applications `m≤W(h⁶)^{100h}D≤p^.00009`, with at most `p^.00001` terms in total (use `log h≤log log p`). Thus the combined errors are `≪P p^{−.00183}`, negligible against `NδΠ/(DW) ≥ P p^{−.00124−o(1)}`. Divide by maximal divisor multiplicity `p^{o(1)}` for distinct B to obtain the stated bound. This completes the proof at the fixed p.

## 11. Global-rank pressure at both supports

Write `L=2^j`, `u=u_j`, `b=b_j`, `d=d_j`, `V=V_j`. Thus `V=L b−u`, `4u d=B b−1`, `4dV=pb+1`. For j≥1, `(u,V)=1` by `BV=p u+L` and oddness of u. Across the chain, `(u_i,u_j)|2^{j−i}−1` because `(u_i,B)=1`. Consequently at most **five** indices with j≥1 have `u/(u,d)≤p^.16`: otherwise at six indices `(u,d)≥p^{.1715−o(1)}` since `u≥δB`, and their lcm divides X yet is `≥p^{6·.1715−o(1)}>X`, by the pairwise gcd bound `≤D=p^{o(1)}`. This rules out simply repaying the remaining cofactor in the same row at all other indices. Including j=0 there are at most six exceptions among h+1 endpoints per chain. This is purely asymptotic: even h≥1 needs log p of order billions or more; the growing chain has no nontrivial length on computationally accessible primes.

A stronger target is **every** new payment of rank `n≤p^.16` keeping only b. Such a payment requires `n A+E≡0 mod b` with `AE|dV`: reduce the paid divisor divided by dV to A/E. Indeed that divisor divides `(dV)²` and `4dV≡1 mod b`. This includes every possible signed global minimizer at b since `4q<p^.16` eventually by Burgess–Vinogradov. The sign need not be imposed for the obstruction.

**At every nonexceptional index above, in every such payment, the occurrences of V in *each* of the three bins A, E and `dV/(AE)` have complementary product `>p^.003`. The same is true separately for d.** For an actual hit (`n=1`) the lower bound becomes `>p^.08`. Any allocation of common primes is allowed. In particular a prime V cannot work. This extends EXTRACT §9 (3) to many ranks and a whole chain, rather than only testing the initial right endpoint.

*Proof.* Suppose a bin contains `Q'=V/C` with C below or equal to the threshold. In every case write `dC=e r t`, with r,t the A,E factors after removing Q′ from its bin if necessary. We have `4u e r t=C(Bb−1)`, `C` a unit mod b since `(b,V)=1` by `4dV=pb+1`. The following table gives the congruence, the bound on one small factor obtained by dividing the product by the dominant side (which is ≥b, or ≥b/2 for sums), and a multiple of b by substitution.

|Q′ in|comparison|bound|multiple|
|---|---|---|---|
|unused: `nr+t≡0`|`nr≥t`|`et<nBC/(2u)`|`4u e t²−nC`|
|same|`t>nr`|`er<BC/(2u)`|`4u n e r²−C`|
|A: `nu r≡Ct`|`nu r>Ct`|`et<nBC/4`|`4e t²+n`|
|same|`Ct>nu r`|`er<BC²/(4u)`|`4n u² e r²+C²`|
|E: `nCr≡ut`|`nCr>ut`|`et<nBC²/(4u)`|`4u² e t²+nC²`|
|same|`ut>nCr`|`er<BC/4`|`4n e r²+1`|

Equality in either difference comparison gives `u|nd` since `(u,C)=1`, impossible by the index choice. The two signed multiples cannot vanish since `u>nC`. All six have absolute value `≪ n² B² C⁴`, at most `O(p^.997)` for general n, `O(p^.985)` at n=1. Yet `b=(4u X/L+1)/B ≥ p^{.999−o(1)}`. Contradiction.

For **d** write instead `Q'=d/C`, `VC=e r t`. Now `4uCQ'≡−1 mod b`, `ert≡−u C mod b`, `VC<LCb`. The table becomes

|Q′ in|comparison|bound|multiple|
|---|---|---|---|
|unused: `nr+t≡0`|`nr≥t`|`et<2nLC`|`e t²−n u C`|
|same|`t>nr`|`er<2LC`|`n e r²−u C`|
|A: `nr≡4uCt`|`nr>4uCt`|`et<nLC`|`4e t²+n`|
|same|`4uCt>nr`|`er<4uLC²`|`n e r²+4u² C²`|
|E: `4unCr≡t`|`4unCr>t`|`et<4unLC²`|`e t²+4n u² C²`|
|same|`t>4unCr`|`er<LC`|`4n e r²+1`|

Equality of the compared differences would imply `u|nC` since `(u,V)=1`. Vanishing in either of the first two lines also implies `u|nC`: use `e t²,e r² | (VC)²` and cancel C. But `C|d` and `u/(u,d)>n`. All bounds now cost at most `O(n² B² L² C⁴)` with `L=p^{o(1)}`, again strictly below b. This proves both assertions.

**Actual common vs private parts.** All `d_j` come from X and contain W. But even allowing all of the divisors of `DW` does not bypass the need to redistribute the rest of d, since `DW≤p^{.00008+o(1)}`. The V's are pairwise coprime, so all but at most 1000 have `(V_j,X)≤p^.001` (multiply the gcds). At any such nonexceptional index, a putative global-rank witness must put V factors of total size `>p^.002` outside each bin even after deleting `gcd(V_j,X)` from the V budget. More literally, the part left after dividing by this gcd can still contain primes of X with higher valuation; the assertion concerns copies in excess of the X budget, not necessarily different primes from X. The required contributions from different V's are coprime. This is a simultaneous constraint on possible **payments**, not a claim that absence of a payment forces balanced factors to exist.

**Controls (one exact lane script).** For `B≤200000, B³<p`, start only on a failed direct test and follow the chain as long as it is positive, integral and the V's pairwise coprime, without the asymptotic narrow-band requirement. At `746711268909775849`, `B=3143` gives `2358→1573→3`; `X=186677817227444748` pays at `b₂=178184362609715`. Thus even two consecutive real displacements of the right endpoint and the paid divisor can lead from a failed start to a hit. Neither this actual exit nor coprimality is guaranteed in small boxes: there is no such successful path at `1299601,229849,471241,8089,322030801`. At `11119687681` the descent `20→1` at `B=39` pays. These finite checks are not estimates of asymptotic onset.

```
ulimit -v 700000
timeout 30 uv run --offline --no-project python -B scripts/z88_overlap_chain.py
```

F1–F4: no negative B at squares; the centre and factor 4 in `4u_j d_j+1` are for numerator 4 (and even the prescribed 2-power in X need not make all other denominators even). These arguments are for primes, not strict-type claims at 4545. The finite chain test hits 2/14 (★), 5/30 restricted and 7/11 R₈-zero controls among `p≡1 mod 8`. B1–6: the cost and chain lengths grow, at one p; all character and sum estimates concern x and y, not p. The power count is for signed *partial* payments only; no pigeonhole covering or counting-to-existence step. The new pressure goes in a specific direction: moving to these b-endpoints, even a rank as small as the unconditional global ceiling demands two separate balanced allocations. It does **not** show that any b is a global minimizer, that the whole space of rows outside these chains is exhausted, or that a chain can continue through the remaining cofactor after F. The latter is still the exact tied factor condition, B2. ES is open.

## 12. R3: exact endpoint collisions, changing type

Consider **any** cost B≡3 mod 4, `X=(p+B)/4=Ld`, with `u>0`, `B|p u+L`, and `b=(4u d+1)/B` integral. Thus `V=(p u+L)/B=Lb−u`, `dV=(pb+1)/4=Y`. We no longer assume short costs or negative signs. Seek a second cost C at exactly the **same b**, with data `X'=(p+C)/4=Jd'`, rank v, `V'=Jb−v`, `d'V'=Y`. Equating the products and retaining all common factors gives

    d=g r,    V=h t,     d'=g t,    V'=h r.

Here h is local notation unrelated to chain length. Such an allocation always exists (take `g=gcd(d,d')`); any positive integral allocation is allowed. As `4ghrt≡1 mod b`, `u≡−ht`, `v≡−hr`, the charge `k=(4g u v−h)/b` is integral. Substitution gives

    h B=4g J u−k,      h C=4g L v−k,
    k t+L=u C,         k r+J=v B,       h B C=p k+4g L J.       (12)

This produces an actual exit, *without* making b a successful Type I endpoint, when

    k>0,     k L | g J.                                            (13)

Indeed `k t` and L have product dividing `X'=gJt` and sum `u C`, a Type II hit. The denominators are `X', u p X'/(kt), u p X'/L`. If `(L,up)=1` (as in §10), this product condition is exact for integrality of **these two proposed denominators** when `k>0` and `p∤k`. Indeed integrality forces `L|X'`, hence `(C,L)=1`. Then `kt+L=uC` gives `(kt,L)=(kt,u)=1`, and `t|V` with `BV=pu+L` gives `p∤t`. Thus `kt|X'` too when `p∤k`.

> **Correction (z88 Opus R3-1):** `kt|N` cannot be assumed here. With the same coprimality and `k>0` but `p|k`, integrality requires and suffices that `(k/p)L|gJ` by cancelling one p in the first proposed denominator. Here `p∤uC` by `kt+L=uC`, so `p∤X'`. This gives a Type I branch outside (13): e.g. `p=193, b=3, d=5, V=29, L=10, u=1, B=7`, with `g=1, d'=29, J=50, v=145`, gives `k=193`, `C=5607`, `4/193=1/1450+1/50+1/27985`. The following classification concerns (13) only.

Not every possible split or route through a different denominator is tested. For k=0, (12) gives `L=uC`, `J=vB`, so the original and companion rows both already pay. A negative k gives no positive split by (13).

**All compatible collisions.** Keeping the original `(B,L,u)` fixed, a companion (not necessarily distinct) satisfying (13) exists iff

    N=p u+L  has a divisor  H≡−1 mod 4uL.                          (14)

Necessity: put `e=gJ/(kL)`, so `hB=k(4uLe−1)=kH` and `N=BV=kHt`. In particular `C=(p+4eL²)/H`. Conversely for such H write

    z=gcd(B,H),   k₀=B/z,   h₀=H/z,    t₀=N/(k₀H)=V/h₀,
    e=(H+1)/(4uL),          v₀=(d+Le)/z.

These are positive integers: `lcm(B,H)|N` and `4u d≡−1`, `4uLe≡1 mod z`. Take `g=1, r=d, k=k₀, h=h₀, t=t₀, J=k₀Le, v=v₀`. Then `C=4Jt−p=(kt+L)/u>0` and `Jb−v=hd`, so the second row really has the same b. More generally **all** choices over H are

    s|t₀,    g|gcd(d,s k₀ L e,s v₀),
    k=s k₀,   h=s h₀,    t=t₀/s,   r=d/g,   J=s k₀ L e/g,   v=s v₀/g.

Indeed `hB=kH` forces the common scale s, and (12) then gives the formulas; conversely the second window and row identities are unchanged after scaling. This includes repeated primes and common factors. If a distinct cost, a sign, or a reduced rank `v<C` is required it must still be checked in this list. The least J is `k₀Le/gcd(d,k₀Le,v₀)`: divide g by `(s,g)` to bound `g/s`, with equality available at s=1.

For the dyadic L of §10, `χ(H)=−1`: indeed `p u≡−L mod H`, `(uL/H)=1` by reciprocity and `H≡−1 mod 4uL`, and `H≡3 mod 4`. In general (14) implies `e,L<p` by `4euL−1≤pu+L`, so p divides neither H nor `kt` and the output really has Type II. For negative B and dyadic L, `χ(C)=−χ(e)` by `HC=p+4eL²`, and `χ(d')=χ(g s z)` since `χ(t₀)=χ(z)`. The sign requirement on the companion payment can thus be checked on the actual allocation, without extrapolating from its endpoint.

The key loss is now explicit: **the possible exits C and triples at given (u,L) are independent of the chosen negative label B** for unrestricted companions. Indeed `kt=N/H` and `X'=eL(kt)` are fixed by H. Many different composite labels B can be aliases of the very same hit. Conversely using all B's cannot create that hit without the actual divisor (14).

## 13. Testing the whole chain for compatible breaks

There are two separate problems with trying to force (13) by the §10 construction, even leaving the companion cost unbounded.

**Reduced dyadic companions.** For any nonterminal j of §10, if `J` is a power of 2 and `v<C` (the least-rank convention at C), any (13) exit already gives a Type II solution at the original X. Thus this variant cannot rescue even *one* initially failed unrestricted X. Indeed `k₀|J` by §12 since `g|d` and `(d,B)=1`. As B is odd we have `k₀=1`. By (14),

    C=(p+4eL²)/H = p/H + (L/u)(1+1/H) ≪ p/u,
    J=(p+C)v/(Cb−1) < (1+O(1/u+1/b)) p/b.

Here `p/b≤LB/u`, and `u/B≥(1+δ)/2` for j<h of §10. Since `1/u+1/b=o(δ)`, we get `J<2L`, hence `J|L`. In §12 we may now cancel s from both g and h (`g=sLe/J`), keeping the same J, v and both costs, taking `k=1`, `r` and `t` multiplied by s. In these new variables `r+J=vB`, `rJ|gLr=X`, giving the original-window solution. This argument imposes no sign on the second label. It does not exclude terminal collisions, non-dyadic J or unreduced v.

**Even unrestricted companions must split V.** Resume §10 notation, writing `D=2^h`, `w=u_h`, so `D u=(D−L)B+Lw` (the h of §10 is not the common factor of §12). For every nonterminal j, any H of (14) must split V into `h₀,t₀>p^.0009`, irrespective of how much of B it contains. Indeed `B t₀+Lz=u C z` and `B h₀+k₀=4uLe k₀`. Eliminating B mod u, using `(u,L)=1`, gives

    u | (D−L)z − w t₀,        u | (D−L)k₀ − L w h₀.

We have `z≤B t₀/(u−L)≤3t₀`, `k₀≤B h₀/(4uL−1)≤h₀`. Thus either small factor would give a **nonzero** multiple of u (since `w≫D`) smaller than u in absolute value (since `w≤2δB`, `u>B/2`, `D=p^{o(1)}`). This contradicts integrality. In particular neither an opaque V nor any prescribed factor as small as the supports installed in §10 suffices. Shared primes between B and V cause no exception: the decomposition `H=z h₀`, `N/H=k₀ t₀` already accounted for them.

There is also a simple uniform test including the terminal step. Even if one discards every cost where a collision can use a small part `min(h₀,t₀)≤p^{1/4}` at *any* step, one retains all but `O(p^{.251+o(1)})` of the ≥`p^.3312` costs. In fact `H≤B h₀`, `N/H≤B t₀`, and `u≥δB`, so respectively `e≪p^.251` or `C≪p^.251`. For fixed e and L, `H|p+4eL²` determines u up to divisor-many choices; for fixed C and L use `N/H=uC−L | (p+C)/4`. In either case `B|pu+L` leaves only divisor-many labels, and L has `p^{o(1)}` choices. This pruning does not imply the remaining costs hit. In particular the terminal step need not obey the stronger *exception-free* geometric argument above.

## 14. A genuine nonnative collision and its aliases

A compatible break can bypass §11 by **changing type**, not by finding an overlooked split at the same Type I endpoint. At the §5 prime `p=746711268909775849`, use two different composite costs whose first doublings give the **same** `(u,L)=(327,2)`:

|B|initial α|b after doubling|`(d,V)` gcd|k|J|v|
|---|---:|---:|---:|---:|---:|---:|
|2575|1451|47412540763785931|7|5|182260|181240599250017|
|4223|2275|28910085831576851|1|41|1494532|906202996250087|

Neither X nor pY after doubling has **any** two-term completion in either row. Both have a signed companion in §12 above `H=47679215=5·103·92581`, `e=18226`; here `z=515,103`, respectively, and `s=g=1`. The companions have negative cost C and negative paid divisor t. In both cases the output is **the same** `C=15661148551`, `kt=N/H`, hence the same actual triple from (13). The large unreduced v is unavoidable here: the minimum J formula gives the displayed J in both cases, already forcing `v>C`. The complete H list is `1729175,47679215,1074414158633375`, independent of the chosen B. At these finite parameters the initial and once-doubled ranks fail direct payment; no assertion about the asymptotic bands of §10.

```
ulimit -v 700000
timeout 30 uv run --offline --no-project python -B scripts/z88_overlap_collision.py
```

CERTIFIED finite scope, one lane engine: prime factors checked by the §6 procedure, all H from the actual factorization of N, all outputs cross-multiplied. At X and pY the null tests enumerate divisors of `(pX)²` and `Y²` looking for `−pX mod B` and `−Y mod b`, respectively (`(ka−n)(kc−n)=n²` for a putative split of `k/n`). For `p=193,241,409`, `b≡3 mod 4` through 39, `d|Y`, `L=⌊V/b⌋+1`, the script enumerates companions with `J≤35` directly and by (14); the sets agree (56 compatible cases, counting allocations).

**Final assessment.** (14) is literally a Type II divisor problem: `t*=N/H`, `p=4eL t*−C`, `t*+L=u C`. Conversely these equations supply H without any auxiliary labels. For `L=1` it asks for a divisor of `pu+1` in `−1 mod 4u`, **not** the (★) test on `4up+1`. Letting u vary, this is precisely the López b=1 line `H|p+4e, H≡−1 mod 4e` (`FRONTIER.md` §2.1): from the latter put `u=(H+1)/(4e)` to recover (14). Even the signed starts impose no loss if size restrictions are dropped: take `B=H`, `L=1`, `0<u<B`, and the canonical companion has `k=1`, negative paid divisor. More generally the same choice works on any dyadic L with `4L|p−1` (then `L|X`); the second cost itself need not be negative. Thus even *all* these L=1 charges cannot force a hit at the known b=1 misses 193, 2521 and 66529. The script rechecks this through `H≤(p+1)/2`, sufficient because `C≡3 mod 4` and `p=HC−4e≥2H−1`. This distinguishes the arithmetic issue from sign supply: arbitrary composite B, full square-payment data and common divisors can change how a given output is reached but do not change the remaining divisor test for this split. B1–6: p stays fixed; the alias count does not imply independence or a positive lower bound. At odd squares no negative label starts the construction and (14) fails by the strict Type II obstruction; the factor 4 is essential, with no transfer to 8. No generalization to composites or prediction of hits at the restricted zeros (F1–F4 in §§3,11). The charge test does not exhaust other possible collisions or solutions outside this method. No proof or disproof of ES.

## §0
Result: A positive packet with a rational last denominator splits injectively at the precise cost of its uncleared factors; Hu's proposed bound would make even the whole locally clearable bank subpower. Label: PROVED (elementary split and lower construction; PNT for its size), CONDITIONAL (counts, on Hu's stated estimates).
Scope: One prescribed n, *all* positive numerators simultaneously; also short continued fractions. Upper bounds, not existence, cap zero, or a method to reach the integral subset.
Review: cross-model `data/z108/xreview/REVIEW_REFINE_OPUS.md` (0fcd9e79d on 2fdf63b92, deductions accepted; scope, triage and pointers updated). Not a review of Hu itself.
Triage: RECORD (conditional count for the relaxation only); no priority claim
STATUS delta: none separately; at most an overflow-one clause under Hu. The counts are ineffective, conditional on Hu Thms 1.1/2.2, whose unrefereed deduction uses rational truncated Vojta (OpenAI Thm A over ℚ, degree 1, unrefereed); Hu discloses partial understanding, not full author verification.

# Splitting the last coordinate without paying for its full denominator

## 1. The input and the question

Xiyu Hu, [Hexagon 2612.02171v1](https://hexagonmath.org/abs/2612.02171v1), Theorem 1.1, asserts for each fixed j, ε>0 that the number of ordered positive integer expansions of **all** `m/N`, `m≥1`, into j unit fractions, including repetitions, is `≪_{j,ε} N^ε`. Here and below passing from sorted to ordered costs at most `j!`. See `notes/z108/HU.md` and `notes/z108/FIBRE.md` on the truncated Vojta input and audit status. The corollaries here assume the stated estimates, not any claimed ES theorem. Their application to `4/n` itself is immediate. The point here is to treat *variable debt without paying for its size*, including packets whose last coordinate could have denominator of order `n⁴` (`notes/z82/CAP_TO_ES.md` §3, Theorem D; see there for the precise progression and hypotheses).

Fix `k≥1`, `n≥2`. Take positive integers `m,x₁,…,x_k,D,Z`, `(D,Z)=1`, with

    m/n = Σ 1/x_i + D/Z.                                        (1)

Write `T=mZ−nD>0` and define the overflow

    L = D / gcd(D,m x₁,…,m x_k).

At `m=4`, `k=2`, odd D prime to n, the primes of L and their exponents measure exactly the uncleared local debt from `notes/z82/CAP_TO_ES.md` §1 A. In particular **L=1 iff all original denominator primes can be cleared simultaneously by those pivots**, possibly introducing new primes elsewhere. This is *not* the same as `rad D | x₂`, and does not imply an integral orbit point. The example `(870,100830,97469/3)` at 3361 in that note has L=1 and misses the integral orbits.

## 2. A rank-one refinement (PROVED)

For any integer H≥1, the numbers `b_i=H x_i T/D` are all integral iff `L|H`: reduce modulo D and use `(Z,D)=1`. We have

    m/(H n²) = Σ 1/(H n x_i) + Σ 1/b_i.                        (2)

Indeed `Σ 1/x_i=T/(nZ)`, so `Σ 1/b_i=D/(H n Z)`. The array with rows `(H n x_i)` and `(b_i)` has rank one. Conversely from an ordered integral expansion (2) with first row divisible by Hn and rank one, take x from that row and reduce `D/Z = H n Σ 1/b_i`. Then (1) holds. The ratios `b_i/x_i` are constant and their value follows on dividing the two half sums: it is `HT/D`. Thus `L|H` and we recover the same packet and array. No choices of factorizations or shared-label assumptions are involved.

At k=2, [`scripts/z108_refine.lean`](../../scripts/z108_refine.lean) checks positivity of T and the two new denominators, the cross-product, the recovery identity for the last reciprocal and (2) over ℚ. From `lean/ES` run `systemd-run --user --scope -p MemoryMax=16G timeout 200 lake env lean ../../scripts/z108_refine.lean`; `#print axioms` gives `propext, Classical.choice, Quot.sound`. Not a formalization of the counting input, divisibility, or converse.

**Corollaries (CONDITIONAL on Hu Thm 1.1 for j=2k).** At fixed n the total number of packets (1), even summing over m and D, with overflow dividing H is `≪_{k,ε}(nH)^ε`. The same estimate holds multiplied by B if one allows L in an arbitrary set of B integers up to H (use (2) for each L). No a priori height bound on any variable, including m, is needed. In particular **all L=1** packets together cost `n^{o(1)}`. That includes all linked squarefree D for `m=4,k=2,(D,2n)=1`, by the two negative valuations in `CAP_TO_ES` A. The real restriction on a reduced denominator `D=r²` for L=1 is `r²|gcd(x₁,x₂)` when r is odd; one copy of each prime is not enough.

**Sharpness in the number of possible overflows (PROVED).** Already at `m=4,k=2`, each prime `p≡1 (24)` admits `≫_δ H/log H` such packets with *different prime* `L≤H` whenever `H≥p^δ` is sufficiently large, δ>0 fixed. Take `x=(p+3)/4`, so `p x≡1 (3)`. For each prime `d≡5 (6)` in `(H/2,H]` not dividing `p x`, set

    y=(px+d)/3,        Z=pxy,       D=d.

Then `gcd(d,Z)=1` and `4xy−p(x+y)=3y−px=d`, proving the assertion since `L=d`. The PNT in the fixed progression gives the count after removing at most `O_δ(1)` primes. These examples are *unlinked* (compare `notes/z82/CAP_TO_ES.md` §6); `p≡1 (12)` already suffices. In particular many small overflows with unrelated supports at the same prime would not by themselves mean any are 1, let alone that `D=1`.

## 3. Short paths at prescribed n (CONDITIONAL)

For fixed r the number of `0<A<n` coprime to n with Hirzebruch–Jung length of `n/A` at most r is `≪_{r,ε} n^ε` under Hu Thm 1.1. In fact write the convergents of `A/n` as `P_i/Q_i` starting at `0/1`, then `1/b₁`, … where `n/A=[[b₁,…,b_j]]` has negative digits `b_i≥2`, `j≤r`. The recurrence `Q_i=b_i Q_{i−1}−Q_{i−2}` and its numerator analogue give determinant one, hence

    A/n = Σ_{i=1}^j 1/(Q_{i−1} Q_i).

Apply the all-numerators estimate separately at each j. At length three this covers all interior `tuv−u−v=n` words by `DEDEKIND_ES.md` §1, even without any parity restriction. It neither singles out a negative character nor gives any uniform upper bound for the *minimum* length of a negative word.

The same count holds for ordinary simple continued fractions of bounded length under Hu Thm 2.2 (rational rows). Now take the canonical expansion `[0;b₁,…,b_j]`. The displayed summands alternate signs starting with +. Their absolute ratios are `Q_{i−1}/Q_{i+1}≤1/2` by the positive recurrence, so even the entire finite tail is strictly smaller than its predecessor. Hence there is no nonempty zero subsum. The reciprocal row `t_i=(−1)^{i−1} A Q_{i−1} Q_i/n` has height at most `3 log n`, denominator primes dividing n, and `Σ 1/t_i=1`. Given the ordered row the possible reduced numerators A divide the positive integer `n t₁≤n³`, hence there are at most `n^{o(1)}` choices per row, which is all we need. Use Thm 2.2 at `H=n,S={p|n}`. This last bounded-multiplicity argument is essential if normalizing the row instead of applying an all-m estimate.

## 4. Falsifiers and direction

| Test | Scope |
|---|---|
| F1 odd squares | Neither (2) nor the count forces a strict triple or nonresidue. |
| F2 8/131, 8/241 and C-even | Upper bounds may be uniform in the numerator. The example uses 4 and still leaves D>1. |
| F3 composites | The split needs no primality; orbit interpretation uses the narrower §1 conditions. |
| F4 known zeros | Empty subsets are allowed; 3361 is a concrete obstruction to clearing globally by this group. |

B2 is untouched. In particular using many powers of one fixed support in a local-clearing construction does not entitle one to a power-sized set of distinct packets, and the final rank-one condition is not a free consequence of having some Egyptian expansion.

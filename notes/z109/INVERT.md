## §0

Result: At a fixed failure, three roughly doubling contacts cost an explicit minimum timing defect; even two exactly doubling contacts are confined to finitely many Pell orbits with recurrent holes, and cannot approximate one arbitrary fixed real target at power rate. Label: PROVED (common-ratio arithmetic; classical Pell theorem for the orbit version); CONDITIONAL (power-contact implications on RETURN §1 under rational truncated Vojta).
Scope: Necessary restrictions under failure and sufficient sparse returns for `E(h,p)`, h=4 or 8. No construction at a prescribed unsolved prime and no ES proof.
Review: cross-model, `data/z109/xreview/REVIEW_INVERT_OPUS.md` (`f828d8058`, ACCEPT on R1 `a5e62a4c6`, phase and timing clarifications applied at integration). Geometric claims require RETURN §1, **not** GEOM §8 alone; separately accepted conditional on (V) in `data/z109/xreview/REVIEW_RETURN_OPUS.md` (`ba322727f` on `02301bb80`).
Triage: BARRIER-SCOPED
STATUS delta: none

# INVERT — compressing the order, rather than counting at height pʲ

## 1. Set-up and conclusions

Fix a prime `p≥5`, `h∈{4,8}`. Use `notes/z108/GEOM.md` §§1–2,8: `E(h,p)` means three positive integral unit denominators for `h/p`. At order j use positive `u_i∈ℤ[1/p]`, shares `t_i=1/u_i` summing to h, valuations `v_p(t_i)∈{0,j}` taking both values with the terms of valuation j summing to valuation exactly j. Require `t₁,t₂≥η` for some fixed `η>0` (existential in each test). For the **geometric** conclusions require `max u_i≤(p^j)^{1+o(1)}` in the real embedding, and all indicated orders tend to infinity and to 1 profinitely. Contacts in a pair of orders `j<s` mean max distance between shares `O(p^{−δj})` for fixed `δ>0` (for triples use successive pairs).

An infinite subsequence of one-pole rows already gives E by GEOM §8. Otherwise the **arithmetic** input at each large order is only

    v=t₁/t₂=A/B,    (A,B)=1,   N=A+B,   AB≥c N²,    c>0,
    k_j | N,        hAB | 1+k_j p^j,     p∤N k_j AB.                (1)

Here `A,B,N,k_j` are positive integers. These are GEOM (3) for two poles; take `c=(η/h)²` since `A/N=t₁/(t₁+t₂)≥η/h` and similarly for B. Then `u₃=(1+k_j p^j)/h`, so `log k_j=o(j)` under the geometric height hypothesis. Conversely (1) gives rows by GEOM (3). If `N` is bounded on any subsequence, pass to fixed `A,B,k_j`; eventually `p^j≡p mod hAB`, so (1) specializes to E. In particular at a failure `N→∞`.

The **only** repulsion used below is the no-change implication of `notes/z109/RETURN.md` §1 (R1 `02301bb80`, inputs there, in particular rational-point truncated Vojta (V)). For contacts with bounded `s/j`, it gives **the same reduced ratio** at both orders eventually, since both phases tend to 1. The rest does not use (V). In the arithmetic statements equality of ratios can instead be assumed outright; neither a height bound nor comparability of orders is needed there. The profinite phase is still needed to specialize bounded N.

**Sparse tests.** Each condition is sufficient for E, conditionally for the geometric versions just specified. In each, just an infinite sequence of configurations is needed, with no bound at all on gaps **between** configurations.

1. A contact triple at `1+M,1+2M,1+4M`, or at `1+M,1+2M,1+3M`. No common limit over the sequence; k may grow. §2 also permits growing timing errors for the `1:2:4` pattern only.
2. A pair `j=1+M, s=1+2M` with both rows power-close to **one fixed real** open-edge point `h(ξ,1−ξ,0)`, `0<ξ<1`, not necessarily algebraic. More precisely, given a contacting pair it suffices that the first ratio approach one fixed real number with error `o(N^{−2})` (§3). Alternatively, with no target, it suffices to bound the first coefficient `k_j` (equivalently `u₃=O(p^j)` at the first two-pole row). In fact `k_j=o(N)` or `k_s→∞` is impossible for common-ratio dyadic pairs even at a soluble p.

Conversely E supplies both the exact triples and the fixed-target pair by a single lift in GEOM §2, for example along `M=n!`. These lifts have bounded k when two-pole. Neither a whole chain nor a fixed additive delay is required. With **only** a dyadic contact pair (no target or extra condition), the surviving arithmetic alternative at failure is §3–4, not excluded here.

**Why not apply Hu directly?** Hu, Hexagon 2612.02171v1 Thm 2.2 (`notes/z108/HU.md` §§1,7, `FIBRE.md` §4 and `REFINE.md` §2), counts the nondegenerate reciprocal rows `h u_i` at height scale `p^j`, with pole weight `log p`. Even one per order is too few; changing the coefficients for free is not permitted. Here (1) lets us eliminate the exponentially high power **between** rows: the remaining count for **common-ratio** dyadic pairs of `N≤X` is `O_{p,h,c}(1+log X)` distinct reduced ratios (`X≥1`), and at a failure sufficiently deep phases give arbitrarily long recurring gaps in logarithmic height. Even this count overstates the actual supply needed for a contradiction: the third contact can require one of the same coefficients to be both bounded and large.

## 2. Two successive additive relations (elementary)

Work with a common ratio in (1). For `r+t=u+1`, the three congruences give

    hAB | p k_r k_t + k_u.                                       (2)

Since each k is at most N and `AB≥c N²`, for N large both inputs are `≫N`, constants here depending on `p,h,c`. Thus `d_r=N/k_r, d_t=N/k_t` and the positive quotient by `hAB` are bounded. The output is **bounded**: `k_u | N`, hence `k_u | d_r k_r`, and `(k_r,k_u)` divides the product of h with the quotient, by (2) and `(N,AB)=1`. This gives the incompatible roles in either triple: first double `1+M` about 1, then use `1+2M` as an input with itself or with `1+M`. The same rule works on arbitrary order sets: at large N the sumset of the offsets `j−1`, intersected with those offsets, consists only of outputs that cannot participate as either input in another internal sum. Relations modulo `ord_{hAB}(p)` work just as well.

**Timing error.** For any three orders `j<s<r` sharing the ratio put `a=2j−s, b=2s−r`, `x_+=max(x,0)`, `x_−=max(−x,0)`. Then

    N ≪_{h,c} p^{a_−} + p^{b_−} + p^{a_+ + b_+/2}.              (3)

Indeed `hAB | p^{a_+} k_j² + p^{a_−} k_s`, and similarly at b. Unless the second term on the right of (3) suffices, the b relation forces `k_s ≫ N p^{−b_+/2}`. Put `g=(k_j,k_s)`, so `k_j k_s≤gN`. Because `(g,AB)=1`,

    c N² ≤ AB ≤ p^{a_+} k_j²/g + p^{a_−} k_s/g
                  ≤ p^{a_+} N²/k_s + p^{a_−} N.

This proves (3). In particular all three powers on the right cannot be `o(N)` at failure. For example `max(|a|,|b|)≤(2/3−ε)log_p N` suffices to force bounded N for any `0<ε<2/3`. In this last geometric test `log N=O(j)` by the first congruence and `log k_j=o(j)`, so the needed multiplicative gaps are indeed bounded. This is not a uniform-in-p bound.

## 3. What one dyadic pair costs (elementary; Pell theorem for the count)

Set `s=2j−1, k=k_j, l=k_s`. From (2) there are only finitely many possibilities for

    d=N/k,      E=(p k²+l)/(hAB),      l,      C=h E d².

The common ratio must solve

    C AB = p N² + l d²,            C>4p.                          (4)

Consequently `v=A/B` obeys

    v+2+1/v = C/p − l d²/(pAB).

At unbounded N (passing to fixed parameters and one side of 1), v tends to one of the two positive roots of `v+2+1/v=C/p` and differs from it by `Θ(N^{−2})`: the limiting derivative is nonzero. This is incompatible with `o(N^{−2})` approximation to **any** fixed real. At geometric height `log N=log d+log k=o(j)` here, so power contact to the fixed target suffices. Also the first coefficient is `≫N` and the second bounded, as claimed. Without the second row, a fixed Liouville target can work even at actual failures (GEOM §11, with its GRH hypotheses).

Compare the related elimination and quadratic limits in `notes/z109/PAIR.md` §7, for fixed additive rather than dyadic delay.

For the count let `F=C−4p>0`, `D=C F` and write

    X₀=F N,      Y₀=A−B,      X₀²−D Y₀² = 4 F l d².               (5)

Square D gives finitely many points by factoring. Otherwise take a positive Pell unit `ε=x+y√D>1`, `x,y` integers, norm one (classical Pell theorem). There are finitely many orbits of (5) with `X₀>0`: multiply `X₀+Y₀√D` by powers of ε to put it in `[1,ε)`, where its conjugate is bounded as well. In each orbit write `X₀+Y₀√D=α ε^n`, `n∈ℤ`, `α>0`. Then `log N=|n| log ε+O(1)`. This proves the claimed count, even before imposing that the same p have the required discrete logarithms. We count **ratios**, not occurrences or orders. The square-D case also shows that only irrational quadratic limits can survive at unbounded N.

## 4. Local holes in every surviving Pell orbit (elementary after §3)

Assume failure. In each orbit the possible limiting profinite indices n of dyadic pairs as `j→1` profinitely lie in a **closed nowhere dense set disjoint from ℤ**. Concretely, for each fixed integer `n₀` a residue neighborhood of `n₀` is excluded as soon as `j≡1` modulo a suitable fixed integer. The integer can depend on the neighborhood.

To see this, the integral vectors in (5) repeat modulo every modulus (the Pell matrix has determinant 1). The reconstructions of `A,B,k` have fixed denominators, so by multiplying the modulus by `2Fd` we can also preserve their differences modulo any desired integer. If `n→n₀` profinitely, the values at `n₀` must then be integral, coprime for `A,B`, and p-units for `A,B,N,k`. Otherwise some fixed modulus already excludes the neighborhood. They are positive since `X₀>0` and (4) gives `AB>0`. Write the values as `A₀,B₀,k₀`. Preserve them modulo `h A₀ B₀`. Then `h A₀ B₀ | hAB`, and taking `j≡1 mod ord_{h A₀ B₀}(p)` forces

    h A₀ B₀ | 1+p k₀.

But `k₀ | A₀+B₀`, giving E by (1) at order 1. This proves the neighborhood exclusion. The complement of their union is as stated since ℤ is dense in `ℤ̂`. In particular a candidate Pell index given by an integer polynomial in M, or any recipe tending profinitely to an ordinary integer, cannot realize unbounded dyadic return pairs at failure.

**Uniform holes.** For every `L>0` there are `T,Q` such that every interval of length T in `[0,∞)` contains a subinterval of length L avoiding **all** `log N` of common-ratio dyadic pairs with `j≡1 mod Q`. Indeed, exclude any finite run of consecutive integer indices, using a common period for the neighborhoods and a common phase modulus. That run repeats as a forbidden run in both directions. To account for `|n|` simultaneously take a run symmetric about zero, repeated periodically. By `log N=|n|log ε+O(1)` this gives recurring holes of any chosen length with bounded gaps in each orbit. For finitely many orbits nest the holes: ask the first for intervals long enough to contain the requisite hole for the next, working backwards, and take a common multiple of the finitely many phase moduli. Finitely many leftover ratios can be excluded directly by phase. This argument does **not** make the residual set empty or prove it has measure zero. A sequence of Pell indices need not have an ordinary integer accumulation point in `ℤ̂`.

## 5. Controls and decision

A changing coefficient is real, not an artifact of eliminating the power. At `h=4,p=1153,A:B=17:46`, take `j=3,s=5,k=63,l=7`. Both divide 63, all required p-units hold and `p³,p⁵≡993,2681 mod 3128=4AB`, respectively. The two congruences hold, neither coefficient works at 1 on this ratio, and `C=5852`, `D=7256480` is nonsquare. Replay by integer substitution (primality by trial division through 33). This is one finite pair at a soluble prime (`4/p=1/289+1/(6·17p)+1/(6·289p)`), not a recurrent counterexample.

| Screen (`data/z58/screens`) | Check |
|---|---|
| F1 odd squares | Fixed prime p, single-place normalization; orders are eventually odd. No strict solution deduced at squares. |
| F2 numerator 8 | Same restrictions, not uniform supply. `8/131,8/241` genuinely fail (GEOM §7); even its §11 blocks cannot supply these patterns under (V). No assertion about C-even (★). |
| F3 composites | The 285 composite zeros and 4545 are outside the prime sector. |
| F4 prime line zeros | The 14 (★), 38 𝔊* and 12 R₈ zeros do not impose absence of unrestricted lifts; full-solution control in GEOM §7. |

B2 is not removed: we have no way to force aligned contacts for h=4. In particular the Artin/CRT blocks in GEOM §11 have no guaranteed doubling about **1**, however many terms they contain. The arithmetic tests require neither averaging over p nor a Hu estimate for variable k. Reference checks: `notes/z108/{HU,FIBRE,REFINE,GEOM}.md`; local Hu text, Hexagon 2612.02171v1 §§2–3, unrefereed. No independent audit of (V), Hu or RETURN here. No computation is needed for the proofs.

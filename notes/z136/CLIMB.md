# CLIMB — which Type I solutions can be reached by two opposite roots?

## §0

Result: Rational sharing on Y reduces the identity criterion from HELIX’s integral `A=4c²M³` to `4|A` for the primitive Type I gcd A, but even changing first slots cannot recover all Type I triples by opposite pairs, and at 2521 no Y payment admits product overrun.

Label: PROVED (§§1–3 elementary; §§4–6 rel. PNT in fixed progressions, Bombieri–Vinogradov and the elementary divisor bound). §7 CERTIFIED (author’s elementary argument and Python replay, independent exhaustive Opus replay below). Internal, no priority or effective onset claim.

Scope: Individual valuation budgets, net ratio paid in the total budget. At density one among primes `p≡1 (8)` there are at least `w(p)` triples for any fixed positive `w(p)=o(log log p)` with both in-range labels `≥exp(.05√log p)` and no opposite pair for **any target** on either whole shift. X at K has **no** funded root different from 1, Y at R just **one** up to simultaneous inversion of root and reserve. At the out-of-range X slot H only the triple’s own target is excluded. Other labels and triples at these primes are untouched. §7: at 2521 no overrunning opposite pair recovers a Type I triple on Y, or on either X presentation with `B(M)|A`, even allowing unit roots and paying reserves. Disjoint Y pairs and X overruns with the ratio paid from the total budget do occur. No ES conclusion.

Review: Internal hostile cross-lab Opus, both ACCEPT-WITH-FIXES. [A](../../data/z136/xreview/REVIEW_CLIMB_OPUS.md) `0f8de58d0` on `796836a1a`: hand audit §§1–5, structural audit §6 including congruences and BV/PNT ranges; replayed §3 residues and direct (2), §2 on 140 triples below 420, §§4–5 on 12 small instances outside the asymptotic range, and numerator controls. No explicit constants/log powers, onset, priority or independent audit of z135 inputs. [B](../../data/z136/xreview/REVIEW_CLIMB_OPUSB.md) `d08ebfe3a` on `b5395ff98`: §7 hand audit and two independent six-row enumerations, exhaustive direct valuation search of (2) on all 18 presentations, §1 local dictionary for `α,n≤3`, §§3,7 products and X example. Not §§4–6, §2 beyond consistency, screens, z135 interfaces or priority. Post-review fixes not separately re-audited.

Triage: BARRIER-SCOPED / METHOD-CX.

STATUS delta: none.

**Actual exit and gap.** At a specified prime one opposite pair on a single funded row, paying its reduced ratio, suffices; one can change the reserve after choosing both representatives. The square identity in §2 escapes an extra congruence, but to force it one must still force the Type I divisibility at a gcd divisible by four — in effect a Type I solution of **16/p**. It is not enough just to supply a funded square root: §§4–6 give a shift that pays and has one, yet on which **no** such pair can do so. We give no forcing of the identity or of a nonidentity pair on a different shift.

**Comparison.** [RANKS §0](../z135/RANKS.md) already limits mixed signs even with overlap on large X shifts, and [ALLOY §§3–4](../z135/ALLOY.md) and [OFFSET §1](../z135/OFFSET.md) bound distinct disjoint pairs outside their escapes on large X and Y shifts, respectively, off small exceptional sets of primes. Here §2 classifies rational identity choices, not a rational analogue of HELIX’s large-label forcing theorem. §§4–6 instead construct triples and test their own paying labels, allowing arbitrary rational sharing and unit roots, including the out-of-range slot H for the specified target.

Screens: F1, on substituting an odd square for p all prime divisors of the Y budget `N=(pR+1)/4` have Jacobi + at R by reciprocity (`2|N` forces `R≡7 (8)`); a root requires `(M/R)=−1`. This does not address scaled solutions. F2, 4 is used in the shift and the dyadic expense; the factor-four gcd needed for the identity would imply 8/p by halving denominators. Neither 8/241 nor 8/131 has any three-term representation (131 outside the class; review A). F3, the slot and p-letter arguments use primality, with no transfer to 4545. F4, no restricted line is presumed at 409, 2521 or 3361; §3 gives a countertest at 2521 itself. No estimate varying p is used to infer a solution at one prescribed input, near a square or otherwise.

## 1. Inverting the budget

Use [ALLOY §2](../z135/ALLOY.md) notation with `a<b` for the arms of a primitive Type I triple at prime `p≡1 (8)`:

    Aat, Abt, pAab;      (a,b)=1,     a+b=Rt,    4Aab=pR+1.         (1)

Here A is the full gcd, not assumed squarefree. The possible first denominators, moduli L and budgets Z for the opposite-ratio test are

| first | L | Z | reduced target `u/v` |
|---|---|---|---|
| `pAab` (Y) | `R` | `Aab` | `a/b` |
| `Aat` (X) | `K=4Aat−p=(4Aa²+1)/R` | `Apat` | `pa/t` |
| `Abt` (extended X) | `H=4Abt−p=(4Ab²+1)/R` | `Apbt` | `pb/t` |

Indeed the remainder is `L/Z`; the reduced ratio of the two remaining denominators fixes the target up to inversion. Conversely `L|u+v`, `uv|Z`, `(u,v)=1` suffice to split that remainder into two unit fractions `1/(A u z)+1/(A v z)` with `A=Z/(uv), z=(u+v)/L`. These are all presentations of the **given** triple. We include H even though `K<p<H` by (1). All budgets are units at L. Write `B(r)` for the product of numerator and denominator of a reduced positive rational.

We test arbitrary positive rational `g,M` with

    r=gu,   s=gv,     r²≡s²≡−M (L),     B(M) lcm(B(r),B(s)) | Z.     (2)

The lcm budget alone does **not** imply `uv|Z` (at a prime, `u=4,v=1,g=1/2` would use one 2-slot individually but two in the ratio). Payment requires `uv|Z` separately, automatic here for a given triple. No reserve is charged twice, nor do we require `B(M)uv|Z`. When asking for genuine overlap require both roots different from 1 and `B(M)B(r)B(s)∤Z` (product overrun). If the reserve must not already pay, also require `M≢−1 (L)`. Our exclusions even allow the corresponding relaxations; the ratio need not be paid in the budget left after reserving M. We are testing two roots with **opposite** sign, not just squaring a known paid word or taking two unit roots on the plus branch.

**Exact inverse.** Choose `d|uv`, set `g=c/d` and `C=M/c²`, with c positive rational. We can and do normalize c by projecting each valuation of g onto `[-ν(uv),0]`, taking the projected value as `−ν(d)`. Thus positive valuations of c occur only where `ν(d)=0`, negative ones only where `ν(d)=ν(uv)`. Then (2) is exactly

    C d² ≡ uv (L),        B(M)B(c) | A gcd(d,uv/d).                 (3)

Indeed `−u²≡uv`. Write `α=ν(A)`, `n=ν(uv)`, `k=ν(d)`, `h=ν(c)`, `m=ν(M)`, `j=ν(C)`. The larger absolute exponent on the roots is `n−min(k,n−k)+|h|`; their sum of absolute exponents is `n+2|h|`. Thus the disjoint condition fails iff at some prime `|m|+2|h|>α`. If required, `B(M)uv|Z` means `B(M)|A`.

In particular the full list of C to try, before such optional filters, has **independent** prime ranges

| condition | j |
|---|---|
| `n=0` | `[-2α,2α]` |
| `0=k<n` | `[-2α,α]` |
| `0<k=n` | `[-α,2α]` |
| `0<k<n` | `[-α−min(k,n−k), α+min(k,n−k)]` |

For the interior take `h=0`. At the endpoints `j=m−2h`, `|m|+|h|≤α`; `h=0` covers the central interval, and for `−2α≤j<−α` use `h=−j−α, m=−2α−j` when the positive direction is allowed, with the negative direction by negation. To recover every c simply use the displayed constraints on h with `m=j+2h`. Only the already present prime powers appear. In particular, if `Auv` is squarefree with **prime A**, the only possibilities are `C=A^j, |j|≤2`.

## 2. Three ways the extra congruence can disappear on Y

Here `4Aab≡1 (R)`, so the missing square is `g²≡4AM`. The following are exact tests for **identities**, not claims that one of them must hold for an arbitrary congruence solution.

* `g²=4AM`, i.e. `4A C d²=1`, is possible iff `4|A`. Indeed `j=−ν(4)−α−2k` forces `k=0` everywhere by §1, and then `ν(4)≤α`. Conversely take `g=4, M=4/A`. Each root fits with the reserve and `B(M)ab|N`, `N=Aab`; the product of both costs with the reserve is `4N`, so the sharing is real. More precisely **every** identity choice is `g=4z, M=4z²/A` with integral `z³|(A/4)²`. Indeed with `d=1` one has `h=ν(g)≥0` (if `n=0` too, negative h would already overspend), and `|2h−ν(4)−α|+h≤α` gives `ν(4)≤h≤(2α+ν(4))/3`. All overlap at 2. Thus a reserve not paying on its own is possible on this branch iff `R∤A+4` or there is a prime `q²|A/4` with `q²≢1 (R)` (try `z=1,q`, respectively). [HELIX §2](../z135/HELIX.md) with integral g and M instead has `g=4cM²`, `A=4c²M³`: substitute `A=gMc` in the identity. Its exceptional surface does not describe the rational case. Dividing the three denominators by four in (1) shows the numerator-16 price; conversely multiplying Type I denominators for 16/p by four gives (1) with this divisibility. In particular the upgrade is not a free lift from 4/p. Nor can arbitrarily large shifts be kept: `K<p` gives `Aa<p/2` and `R≤4Aa²+1≤p²+1` for **any** Y payment.
* `C d²=ab` is possible iff **each prime occurring exactly once in ab divides A**. At `n=1` either endpoint demands `α≥1` for `j=n−2k`. Else take `k=⌊n/2⌋`; at `n≥2` there is room even for `j=1`. With `B(M)ab|N` required, the criterion is instead `sf(ab)|A`, where `sf` is the squarefree kernel modulo squares: j and m have the parity of n, and `c=1` with the same d suffices. This identity need not entail genuine overlap.
* `C d²=4A b⁴` (so `M=4A b⁴g²`) also gives the congruence since `4Ab²≡−1`. It is possible iff `b²|A` and either `2|a` or `4b²|A`; likewise with the arms exchanged. At primes of b the required `j=ν(4)+α+4n−2k` forces `k=n, α≥ν(4)+2n`; at primes outside ab use the first row of the table. At odd primes of a use `k=0`, and at 2 dividing a use `k=1`. Equivalently for even a take `g=1/(2b³), M=A/b²`; for odd a take `g=1/(4b³), M=A/(4b²)`. For `b>1` these overlap genuinely at b. The `b=1`, even-a variant is the disjoint escape of [OFFSET §1](../z135/OFFSET.md).

These calculations isolate the factorization needed before using a square identity. The remaining congruence (3) on Y is not always soluble even on an already paid triple.

## 3. A by-hand countertest on all three slots

For (1) with `Aabt` squarefree and A prime, a necessary condition in each presentation is

    A^j y² ≡ −h² (L),    |j|≤2,    y|D,    h|f,                    (4)

with `(L,D,f)=(R,b,a),(K,t,a),(H,t,b)` respectively. Indeed on Y write `d=d₀y, d₀|a`, giving `h=a/d₀`. On X by inversion take `p|d` (replace `d,C` by `uv/d,1/C` in (3)); then `d=p d₀ y`, `d₀|f`, and `pf≡−t` gives `h=f/d₀`. The full divisor range matters on the third slot.

At `p=2521`, take `A=47, a=7, b=159, t=2`, so (1) gives `658,14946,131876031`. On the first two slots `(L,D,f)=(83,159,7),(111,2,7)`. In order `j=−2,…,2` the products `∏_{y|D,h|f} (47^j y²+h²)` modulo L are respectively

    18, 4, 37, 65, 74 ;      16, 78, 82, 90, 4.

The extended slot has `H=57263, D=2, f=159=3·53`, giving `15751,26013,29975,5102,19342`. No product is zero, excluding (2) on every presentation of this triple, without a search over other solutions.

## 4. A stronger separation, including every rational reserve

**Theorem.** For any fixed `w(p)>0` with `w(p)=o(log log p)`, outside a relative `o(1)` of primes `p≡1 (8)` there are at least `w(p)` distinct triples (1), with `min(K,R)≥exp(.05√log p)`, having all the following properties. A funded root on a row means `r²≡−M (L), B(r)B(M)|Z`, with positive rationals r and M.

* On the entire X row at K there is **no** funded `r≠1`.
* On the entire Y row at R the only funded `r≠1` are `(r,M)=(2a,1/A)` and its simultaneous reciprocal, at **different** reserves. Neither can pair with a unit root there.
* Even on the extended X row at H no opposite pair with the displayed target of §1 is individually funded.

Thus arbitrary rational sharing, including cancellation after spending each root only individually and permitting a unit root, cannot recover these triples. The first two conclusions exclude every opposite pair on the whole shifts at K and R, regardless of target; the third concerns only this triple’s target at H. In fact on each of the two in-range shifts only the two canonical unit-root words survive besides the stated Y exception. The proof varies the prime to test a proposed method, not to infer prescribed-prime supply.

**Shape.** Let `X<p≤2X`, `a=11`. Use large primes A and R, with

    A≡1 (4),   A^.09≤R≤A^.21,    K=(4Aa²+1)/R integral,
    exp(√log X)≤A≤X^.01,         t=(p+K)/(4Aa) integral,
    b=Rt−a,            t odd,       Aabt squarefree.                (5)

We impose `R≡7 (8)`. Then `K≡3 (8)` and (1) follows. Write `T=X/A`; thus `t≍T`, `b≍RT`, `T≥A^99`. The budgets are squarefree, since p cannot divide `Aabt` (`4Aab=pR+1` and `t<p`).

**Extended X is already excluded.** In (4) put `P=A^max(j,0), Q=A^max(−j,0), r₀=t/y, e=b/h`. Then `P y²+Q h²=ℓH`, with ℓ a positive integer. Since `H=4ARt²−8Aat+K`,

    ℓ = P/(4AR r₀²) + Q R/(4A e²) + O(A³/t).                     (6)

Each term by itself is nonintegral (A and R are odd). At least one of `r₀,e` is `≤A²`, since otherwise the right side is below 1. Its term has distance `≥1/(4A⁶)` from any integer. If the other variable exceeds `A⁶` its term is `O(A^−10)`, impossible. Thus both are `≤A⁶`, and (6) must be exact by denominator `≤4A^26`. But the numerator `P e²+Q R² r₀²` over the common denominator `4AR r₀² e²` is `1` or `2 mod 4`: `P,Q≡1 (4)` and `r₀` is odd. This contradiction includes splits of any composite b.

## 5. All words on the two remaining rows

Fix `A,R` in (5) before choosing t. Among integers `t≍T` satisfying the shape and coprimalities in §4, the number with additional funded words on either row is

    ≪ T (log X)^5 (R^−.005 + K^−.005).                             (7)

Primality of p is not needed to count t after assigning p one letter, as it is for every prime p of interest. For a funded root write `W=r²/M≡−1`. On each prime of a squarefree budget the exponent of W is one of `−2,−1,0,1,2`; it uniquely determines the root and reserve valuations. We must test **all** assignments of these digits, not just block substitutions for b or t. We use the grouping argument of [HELIX §§3–4](../z135/HELIX.md).

**Y.** Write `W=A^j a^i ∏ Z_l^l`, where `Z_l` groups the primes of b having digit l. Let `Z_η` be largest. Using `b≡−a` and `A≡−1/(4a²)` modulo R gives

    (−1)^(j+η) 2^(−2j) a^(i+η−2j) ∏_{l≠η} Z_l^(l−η) ≡ −1 (R).     (8)

If all four remaining groups are `<R^.01`, clearing gives equality over the rationals: each side after clearing has magnitude `O(R^.16)`. Since `(a,b)=1`, all odd primes of b must be in `Z_η`. As `2∥b`, with its digit denoted by z, this requires

    i=2j−η,      z=2j+η,      j+η odd.

The digit bounds give only `j=0, η=±1` or `j=±1, η=0`. Thus W is `a/b` or `A(2a)²` up to inversion. The first gives only a unit root, the second is the stated nonunit root (really funded since `2|b`). A unit root would have reserve `≡−1`, impossible at either nonunit reserve since `4a²≢1` for large R.

Otherwise some `Z_l≥R^.01`, `l≠η`. Fix the three groups other than `Z_l,Z_η`; (8) puts `Z_l` in at most four classes modulo the prime R. Its reciprocal sum up to `O(RT)` is `≪R^−.01+log X/R` by spacing. For fixed product v of all four groups apart from `Z_η`, this largest group is prescribed modulo R by `b≡−a`. It exceeds R since `b≫RT` and `T≥A^99`, so costs `O(T/v)` possibilities, each fixing t. Summing the other three groups harmonically gives (7).

**X at K.** Here `W=A^j a^i p^k ∏ Z_l^l` with the groups on t. Since `p≡−t/a` and `A≡−1/(4a²)`,

    (−1)^(j+k) 2^(−2j) a^(i−k−2j) ∏ Z_l^(l+k) ≡ −1 (K).

If every group with `l+k≠0` is `<K^.01`, clearing gives equality by the same estimate with exponent at most .20. Now `(t,2a)=1`, so `j=0, i=k=±1` and all of t is in group `−k`. This gives only `(pa/t)^±1`, again a unit root. Otherwise fix four groups apart from a group with `l+k≠0` of size `≥K^.01`. Its class modulo K has `≤4^ω(K)=K^o(1)` choices by cyclicity at odd prime powers. For fixed other product v it has `≪K^o(1)(T/(Kv)+1)≪K^(−.01+o(1))T/v` possibilities in range: the group is `≥K^.01`, hence `v≤T K^−.01` since `t≤T`, absorbing the +1. Harmonic summation proves (7).

## 6. Many choices of the two labels

Here are details giving the density-one quantifier, in particular allowing the squarefree restrictions on **both** dependent factors. Let `D₀>11` be fixed, to be sent to infinity after X. Condition p on any fixed unit class `p₀≡1 (8)` modulo

    Q₀=16a² ∏_{3≤q≤D₀, q prime, q≠a} q.

Prescribe the primes A and R as follows, besides their relation in (5):

* Modulo `16a²` take `A≡1`, and choose `R≡(4a²+1)/(4a t₀−p₀)`, where `t₀≡3 (4), t₀≡1 (a)`. This is a unit `7 mod 8` and fixes `t≡t₀ (4a)` at any hit below. In particular `2∥b`, `a∤tb`.
* At the other q of Q₀ take `A≡−1/(4a²)`, `R≡1/p₀`. Then `K≡0`, `t≡−ap₀`, `b≡−2a`, so `q∤tb`.

Use disjoint dyads `V<A≤2V` wholly inside (5), `V^.10≤R≤V^.20`, requiring `R|4Aa²+1`. An A occurs with bounded multiplicity since each such R divides `4Aa²+1`. Write

    μ = ∑_{A,R} 1/(A−1) ≍_{D₀} log log X.                         (9)

Indeed, the sum of `1/(R−1)` in each range is asymptotic to `log(2)/φ(Q₀)` by PNT in the fixed class. Bombieri–Vinogradov in the A dyad at moduli `Q₀R≤Q₀ V^.20`, one reduced class each, gives `∼log(2) V/(φ(Q₀)² log V)` pairs there. Divide by the A scale and sum. Thus the comparison constants in (9) have scale `φ(Q₀)^−2` as D₀ grows (X sufficiently large depending on D₀); this loss is why we ask for `w=o(log log p)`, not a fixed positive multiple.

For primes p in our class call a pair a hit if `p≡−1/R (A)`. This makes t integral by the small congruences, since `K≡1/R (A)`. The hit count has mean `μ+o(1)` and variance `≤μ+o(1)` by Bombieri–Vinogradov at moduli `Q₀ A` and `Q₀ A A′`, with arbitrary fixed log savings (including for normalization by the fixed class count). Indeed all are `≤Q₀ X^.02`, with bounded multiplicities by unique factorization and (9)’s multiplicity observation. Distinct R for the same A require disjoint residues, and different A require one reduced class by CRT. Thus all but `o(1)` in relative count have at least `μ/2` hits.

Discard hits with `q²|tb` at `D₀<q≤(log X)³`, q prime. Here `(t,b)=1`. At each q there are at most two further residues modulo `q²` (nonunit residues cannot contribute), since `4AaR` is a unit there. Bombieri–Vinogradov at `Q₀Aq²`, again bounded multiplicity, gives mean loss at most

    2 μ ∑_{q>D₀, q prime} 1/φ(q²) + o(1) ≪ μ/D₀ + o(1).

For larger q count t directly. Each square costs `O(T/q²+1)` per pair up to `q≪√(RT)` (at `q=R` the b condition is impossible). Thus the cost per pair is `≪ T/(log X)³+√(RT)`. Also remove `A|tb` at cost `O(T/A+1)`, and all exceptions (7). Together these latter costs sum to `o(μ X/log X)` by the size ranges in (5) and (9). Thus after all deletions at least `μ/4` hits remain off a relative `O(1/D₀)+o_{D₀}(1)` of primes in the class, by Markov; the constant on `1/D₀` is absolute.

Each retained hit gives the asserted triple, distinct since A is its gcd and two different R at one A cannot both hit. The labels satisfy the stated lower bound by (5). For fixed D₀ the surviving multiplicity eventually exceeds `w(p)` in every one of finitely many classes. Combine them and let D₀ grow to prove the theorem. No diagonal lower bound for all primes, no conclusion that every solution at one prime is missed, and no supply of the extra congruence in (3) follow.

## 7. Separate prescribed-prime falsifier: genuine overlap on **all** Y rows at 2521

**CERTIFIED (elementary calculation and Python replay; independent exhaustive Opus replay, §0 review B).** At `p=2521` there is no Y payment by an opposite pair with **product overrun**, `B(M)B(r)B(s)∤Z`, even allowing one unit root and a reserve that already pays. This excludes genuine overlap in §1’s sense. If the net ratio must fit *after* reserving M, i.e. `B(M)|A`, then there is no such recovery of **any Type I triple** even on either X presentation. This is not a failure of disjoint pairs, other recombinations or Type II.

The six primitive rows `(A,a,b,t)` are

    (53,3,329,4), (29,2,163,11), (326,1,29,2),
    (47,7,159,2), (11,17,91,4), (19,27,43,2).

Small integer replay: by `0<K<p`, `x=Aat` runs from 631 to 1260. For each x set `K=4x−2521`; for each `d|x, a|d` with `K|4da+1`, put `A=d/a, t=x/d, R=(4da+1)/K, b=Rt−a`. Keep `a<b, (a,b)=1`. This uses (1) in both directions. Conversely any Y payment in the full range gives (1) by splitting its reduced ratio; `p∤Aab` and `t<p` by the displayed bounds for x.

Disjoint Y pairs do exist on rows 2, 3, 5 and 6 (review B). For example on row 5 at `R=27`, `r=17/13, s=7, M=1/11` give opposite roots with `B(M)B(r)B(s)=Z`, **not** overrun.

For each of the five prime-A rows, `A∤uv` in all three presentations by inspection. At a prime not dividing A the normalization in §1 forces `h=ν(c)=0`: this holds in the interior by projection and at either endpoint by the budget. Thus if `B(M)|A`, overrun requires c to use A. At A, `n=0` gives `|m|+|h|≤1`, so `M=1`, impossible since `L≡3 (4)` on every slot. On Y this argument applies automatically whenever ab is squarefree, leaving only the last row among prime A. There `B(M)B(c)|19·3` with `ν₃(c)=0`; to escape one must use 3 in M. But `C d²≡−a² (35)` is then impossible modulo 5: 19 and −1 are squares, 3 is not.

On the `A=326` row **uv** is squarefree on all three slots (`29,2p,58p`), not the X budgets, which contain `2²`. Hence `gcd(d,uv/d)=1` and `B(M)B(c)|326=2·163`. Overrun requires c to spend one prime and the nontrivial M the other. Thus `C=2^i 163^j, |ij|=2`. At `R=15,K=87`, respectively modulo 5 and 29, `163≡−1/8`. Since −1 is a square and 2 a nonsquare, C cannot be a negative square there. At `H=73111` use (4) with `C` replacing `A^j`. In lexicographic order of `(i,j)` the products `∏_{y|2,h|29}(C y²+h²)` modulo H are

    21979, 4831, 43373, 18766, 16757, 23843, 48509, 35850.

The residual qualifier on X is essential. On the first row at `K=23`, take `r=3/2, s=2/p, M=53/2`. Both roots fit separately and are opposite, with squares `−M`; `B(r/s)=12p` divides the total `636p`, but not the residual `6p`.

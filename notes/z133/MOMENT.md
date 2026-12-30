# MOMENT — pay for crowded outputs; test only a sparse lower tail

## §0

Result: For the fixed-p iteration, (MT) of [SMOOTH](../z132/SMOOTH.md) §8 can be replaced by **two positive tests**. One is an upper moment on crowded labels, implied by [QUADRATIC](../z132/QUADRATIC.md) (B). For the other it suffices to bound one **negative** exponential moment of the **total** extra-hit count on sparse landings. No upper-deviation test on extras, per-block lower bound, or single extra c-prime estimate is needed. The quantitative restriction to sparse landings in the latter test uses an actual-integer inverse bound (§3).

Label: CONDITIONAL on (S),(C) below, **both open**, and the indicated inputs. §3 PROVED relative to Mertens, Brun–Titchmarsh (BT), Stirling, CRT, elementary linear algebra and the matrix argument in SMOOTH §3 / [MESH](../z131/MESH.md) §§3–4. §4's implication from (B) uses QUADRATIC §§2–3,5. §5 uses the launch, forward and profile-count inputs of SMOOTH §§1–4,7 at `64dabdfcc`, including [CHARGE](../z129/CHARGE.md) §3, and for growing length [REFRESH](REFRESH.md) §§1–2,4 at `d1473cfc5` under its §0 hypotheses other than the inverse estimates replaced here. In particular these include Dirichlet GRH (external Lean verification reported in [LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Hughes arXiv:2612.15815v1 proof internals and the unrefereed z131 adaptations [INTERSECT](../z131/INTERSECT.md) (9) and [SIDESTEP](../z131/SIDESTEP.md) (4). No independent audit of those inputs.

Scope: Strict whole-debt decreases among unrestricted minima at individually selected levels, with the same conclusions and limitations as SMOOTH (1) or REFRESH (1), respectively. Not an iteration from arbitrary states, no level-global minimum, payment, ES, effective onset, priority claim or resolution of (MT).

Review: none.

Triage: NULL (conditional analytic reduction).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime in class 3 mod 4 at a unit square. Prime ramification in the signed supply. The upper bounds themselves do not force a sign.|
|F2 numerator eight|The label `4bs−1` and square coefficient 4 enter literally, no even-factor assertion or prediction at 131,241.|
|F3 composite controls|Primality in gcd and character arguments; nothing asserted at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also near squares, fixes p. Power populations count unpaid states, not solutions. The new step here is to charge the **actual output profile** by the *prefix* entropy of the union of the incident labels; this avoids requiring regularity of crowded outputs at the giant-prime roots. It does not pay the terminal moving divisor (B2).

## 1. Interface before counting

Take p a sufficiently large prime in the six Mordell classes. At a direct level `k≡3 (4)`, `0<k<p`, put `x=(p+k)/4`. Minimize over `T=1` or p, `G|x`, `u₀>0`, `k|T+4Gu₀²`, credit `Gd`, debt `u₀/d`, `d=(u₀,x/G)`, all integral and positive. Launch with the first two levels of MESH. Each further arrow uses

    A=bs,   g|b squarefree,   n₀=4A−1 | F_g(c)=c²+4pg.

Use `T=p`, `G=g`, `u₀=(A/g)c`, `k=(p+4Gu₀²)/n₀`. This is integral by multiplying the numerator by `4g` modulo `n₀`. Then `x=A V` where `n₀ V=p+(A/g)c²`, `(V,c)=1`. Thus credit A covers the preceding debt b, releasing any previous credit, and the new debt is c. On the ranges below `k≡3 (4)`, `p^{.95−o(1)}≤k<p`, `x/k≤p^{.05+o(1)}`, `Gu₀²≤p^{.2+o(1)}`. Both inequalities in CHARGE §3 (2) hold with left sides `≤p^{.7+o(1)}` (debt `>1`); this is an unrestricted minimizer. No old slot is required to stay fixed.

Use either of these schedules with `L=log p, w=log L, X=p^.05`, step `i≥2`:

* SMOOTH §§1–4, `X_j=X/4^{j−1}`, any fixed length, with QUADRATIC §1's restriction `ω(s)≤w^.7`; put `T_i=w^{α_i}=wδ_i²`.
* REFRESH §§1–2 with the same restriction, `X_j=X exp(−(j−1)w^.98)` and its growing length, banks and cuts. In particular its `T_i=wδ_i²` is not the fixed-length schedule's.

Use the respective `D=D_{i−1}`, `E=D_i`, `V_j=(X_j,2X_j)`, and common medium set 𝓜, disjoint bands, block width `h=(1−η)/⌈w^.1⌉`, `η=w^−.02` of SMOOTH §2. At the current step set

    δ=δ_i,  T_*=wδ²,  σ=σ_i,  m=(1−η)w,  n=⌈w^.1⌉,
    j=⌊hw(1+δ)⌋,  a=j/(hw),  J=nj,  S=2^J exp(−σ)/E,
    𝒟(z)=1−z+z log z,  I(v)=∑ h𝒟(v_l),  I₀=𝒟(2),  B=m𝒟(a)≤T_*.

Use `0 log 0=0`. In both schedules `w^.98=O(σ)`, `σ=o(T_*)`, `T_*=o(wδ)`, `η=o(δ)`, `log D=o(wδ)`, `δ_{i−1}=o(δ)` and `log(X/X_i)=o(T_*)`. All comparisons for growing length are uniform. The preceding key f and retained profile t of `F_f(b)` have `t_l≥1−1/(hw)` and `I=I(t)≤I₀+C₀δ_{i−1}`. Profiles count distinct medium hits in block l divided by `hw`; retained means total `≤100w`. The per-block lower bound comes from the launch or the mandatory P below.

At **one** `g|D` count all records

    b∈V_{i−1},  D|b,  F_f(b) of profile t,
    S/2<s≤S,  ω(s)≤w^.7,  Pq=4bs−1 | F_g(c),  c∈V_i,  E|c,       (1)

where P has exactly j distinct primes in each medium block and one in each band, no other factors, squarefree; q prime `>X^{1/w²}`. There are no earlier-arrival, history-cut or forward-selection conditions here. At `(c,q)` write `K(c,q)` for the number of these records, equivalently tags `(P,s)`, since b is then determined. Each c supports only `O(1)` q because `q=p^{.05+o(1)}` by SMOOTH (5). Write u for the output `F_g(c)` profile, so `u_l≥a`. The number of extra distinct hits off P is

    N(c)=ω_𝓜(F_g(c))−J = ∑ hw(u_l−a).

It is the same at all labels arriving at c for this g. Define

    H_a(z)=z log z−a log a−(z−a) log(z−a),
    Δ(v)=max_{prefixes} ∑ h[H_a(v_l)−1],        v_l≥a,
    Z(v)=max(Δ(v), (log D)/w).

Include the empty prefix. Both functions are nondecreasing in each coordinate, and `Δ(v)≤I(v)` since `H_a(z)−1=𝒟(z)−𝒟(a)−𝒟(z−a)`.

## 2. Two tests

Uniformly at the steps and choices above let `R_*≥exp(w^.97)` with `log R_*=O(T_*)`. Call `(c,q)` sparse if `K(c,q)≤R_*` and crowded otherwise. Use a fixed `κ>0` and `λ=δ/4`.

**(S) Sparse tilt.** With mass exactly the count in (1), require

    ∑_{sparse c,q} K(c,q) exp(−λ N(c))
        ≤ X/(DE) exp(−wI−B + m(e^−λ−1) + o(T_*)).                 (S)

Equivalently, test survival after independently blacklisting each medium prime off P with probability `1−e^−λ` and forbidding all extra hits there, **averaged over the blacklist**. This interpretation is an identity of nonnegative weights. A sufficient weaker test used below is

    ∑_{sparse c,q : N(c)<m−wδ/2} K(c,q)
        ≤ X/(DE) exp(−wI−B−κT_*).                                  (S−)

Indeed (S) gives (S−) with `κ=1/16` by `e^−λ−1≤−λ+λ²/2`. More generally a saving `exp(−Ω(A_*))` with `σ=o(A_*)` suffices. No comparison to every translated grid, two-sided discrepancy, or upper-deviation estimate. The tests can be enlarged to all records if convenient.

**(C) Crowded pressure.** With `(K)_n=K(K−1)⋯(K−n+1)`, require

    ∑_{crowded c,q : u retained} (K(c,q))_n exp(−nw Z(u))
        ≤ X/(E D^n) exp(−nwI+o(n T_*)).                             (C)

Replacing Z by Δ alone only strengthens the test. The tests are sufficient, not asserted necessary. In particular a bound for q-digits alone after dropping the observed profile t is missing the factor `exp(−nwI)`.

## 3. Actual inverse bound

For each g the total number of records on `u` not retained is `O(X L^−20)`. Outside another `O(X L^−20)` records, every crowded pair satisfies

    Δ(u)≥(log D)/w.                                                    (2)

**Proof.** Throughout, c is an actual integer in the progression `E|c`. For the tail use the `⌊100w⌋`-hit list bound in MESH §3 with weights `2/l` for prime l: probability `O(L^−100)` by the factorial and `∑2/l≤(2+o(1))w` on 𝓜. Every product of `O(w)` primes of the medium set and bands is `p^{o(1)}`. The squared number of all possible P dividing `F_g(c)` has mean `≤L^{6+o(1)}` by CRT at the union of two lists (at most three nonempty memberships per prime), as in SMOOTH §7. Here the number of possible lists is `p^{o(1)}` and the rounding error per residue is `O(E/X_i)`. The `O(L)` choices of s per P,q and bounded q multiplicity now permit Cauchy deletion of any c-exception of probability `O(L^−100)` at the stated cost.

Let `W_D(c)` be the maximum number of profiled **medium** products dividing `F_g(c)` in one dyad and one unit class modulo D. For retained profiles, outside probability `O(L^−100)`, we have

    W_D(c) ≤ exp(O(w^.9)) max(1,exp(wΔ(u))/φ(D)).                      (3)

This is the actual-integer counterpart of SMOOTH §3 (6); *that statement itself only claims the independent model*. To see the transfer, use its pre-Markov expansion on the list of all medium hits of a retained profile, dropping the no-other-hit condition. At most `100w` columns occur, and with `n` rows the number of binary matrices per list is `≤exp(O(nw))`. On each distinct-prime list, requiring the indicated c hits has probability at most the product of `2/l`, plus `O(2^{100w}E/X_i)`, since E has no such prime factor. All rounding errors over the lists and matrices are power-small. The matrix and harmonic sum is then exactly bounded as in SMOOTH §3: tail ranks over a field minimizing projected rank give real log pivots and a fraction `≤φ(D)^{−rank}` of unit assignments by the unit-group homomorphism, with BT in the unit log intervals. The n-th moment on the profile is `≤exp(O(w)) max(1,exp(nw(Δ(u)+h))/φ(D)^n)`. Use Markov and the `exp(O(w^.1 log w))` profiles, proving (3).

The band factors give at most `(100w)^{⌈w^.3⌉}` choices outside another `O(L^−100)` of c, by the same hit-list estimate for the bands. For each q and band part the medium product is in a bounded number of dyads by (1), and one unit class by `Pq≡−1 mod D`. Finally discard every `n₀=4bs−1≤8XL` with more than `⌈w²⌉` distinct prime factors of `n₀+1` through L. The integer list bound costs `O_A(X L^−A)` for every fixed A by Mertens and the factorial. Each `n₀` has at most one decomposition `Pq` of the indicated type, at most L choices of s, and at most `O(2^{J+⌈w^.3⌉+1})` choices of c by CRT and `X_i≪n₀`. Each remaining `n₀` admits `≤exp(O(w^.7 log w))` choices of s, by selecting `≤w^.7` small primes and their exponents `O(w)`. For clarity, if the exceptional `n₀` occur at the same `(c,q)` as nonexceptional ones, discard the **entire pair** whenever at least half its tags are exceptional, at twice the cost. Otherwise `K(c,q)` is at most twice the bound for nonexceptional tags. Thus `K(c,q)≤exp(O(w^.9)) max(1,exp(wΔ(u))/φ(D))`; `D/φ(D)≪w^{O(1)}`. This proves (2). ∎

## 4. (B) implies (C)

Use (B) and the easy ranges of QUADRATIC §§1–2, at the schedule in use (REFRESH §2 in the growing case). Repeat QUADRATIC §5's proof of (6), now dropping the regularity hypothesis. For the union of n distinct tags let y be the medium profile of `R=lcm P_l`. Then `a≤y_l≤u_l`, and `Z(u)≥Z(y)`. Substitute this latter penalty, retain `∑hw y_l≤100w`, and drop all other c restrictions except `E|c, Rq|F_g(c)` and `0<c≤2X`. These are upper bounds for the positive calculation before the q-mark expansion. QUADRATIC (3) gives `exp(−nwI+O(nw^.6))/φ(4D lcm s_l)` on the q-digit side, and (B) allows `exp(w^1.05)` loss. Use the same `ω(s)` restriction, multiplier sum and band partitions as in QUADRATIC §5. The change to its (7) is that after the matrix count one multiplies

    exp(O(w)) max(1,exp(nw(Δ(y)+h)) φ(D)^−n)

by `exp(−nw Z(y))`. This still gives `D^−n exp(O(w))` since `nwh=O(w)`, `n log(D/φ(D))=o(w)` and `wZ(y)≥log D`. All the remaining factors are as there; this gives (C) even with `O(n w^.96)` instead of `o(nT_*)`. No use of (A). ∎

## 5. Reset without an output upper-tail hypothesis

Use the incoming invariant of SMOOTH (2) or REFRESH (8) and the forward estimates there, including the multiplier restriction. The launch, forward exceptions, selection of offers and pigeonhole of one key g are unchanged, including REFRESH's adversarial cuts (at its scales). Thus at one g at least

    M = X/(DE) exp(−wI−B−O(σ))                                       (4)

actual records (1) have survived. The tests concerned **all** records, not an independence assumption on this selection. The §3 deletions cost `o(M)`. So does (S−).

In fact the remaining sparse pairs cannot carry a positive fraction of (4). Indeed when `N(c)≥m−wδ/2`, Jensen or the tangent to 𝒟 at 2 gives

    I(u)≥ I₀+.30δ

for large p: the total normalized hits are at least `(1−η)(2+δ)−δ/2−O(n/w)`, `η=o(δ)` and `𝒟′(2)=log 2`. The actual c count on this tail is at most `(X/E)exp(−wI₀−.30 wδ+O(w^.6))` by SMOOTH §2's CRT count and the retained-profile count. Each such c has `O(1)` possible q and at most `R_*` sparse labels per q. This costs `o(M)` since `I≤I₀+C₀δ_{i−1}`, `δ_{i−1}=o(δ)`, `log D=o(wδ)` and `T_*=o(wδ)`.

Pigeonhole one retained u among the crowded records not deleted, costing `exp(O(w^.1 log w))` absorbed in (4). For these records `Z(u)=Δ(u)` by (2). Hölder with (C), `K^n≤2^n(K)_n` for `K≥2n`, and bounded q multiplicity show the number of distinct reached c is at least

    (X/E) exp(−(n/(n−1))(wΔ(u)+B+O(σ)+o(T_*)))
      ≥ (X_i/E) exp(−wΔ(u)−3T_*).

Indeed the `D^n` cancels, `Δ(u)≤100 log 2` by binary entropy and `w/n=O(w^.9)`. Since `Δ(u)≤I(u)`, this resets the required population size. **In the other direction**, the actual CRT count on u forces `w(I(u)−Δ(u))≤4T_*`. On a maximizing prefix this difference in rate equals

    ∑_{prefix} h [𝒟(a)+𝒟(u_l−a)] + ∑_{suffix} h 𝒟(u_l).

As in MESH §5, on the prefix use `𝒟(a+y)≤ I₀+O(δ+√𝒟(y)+𝒟(y))` for `y≥0`, and Cauchy. The suffix is already bounded, so `I(u)≤I₀+O(δ)`, with an absolute constant independent of all previous losses. This is the full reset, permitting either iteration with the same locks and length as in the source notes. It is not a bound for an arbitrary growing length. ∎

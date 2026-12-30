# MOMENT — pay for crowded outputs; test only a sparse lower tail

## §0

Result: For the fixed-p iteration, an **alternative** to (MT) of [SMOOTH](../z132/SMOOTH.md) §8 uses **two positive tests**. One is an upper moment on crowded labels, implied by [QUADRATIC](../z132/QUADRATIC.md) (B). For the other it suffices to bound one lower tail of the **total** extra-hit count on sparse landings. No upper-deviation test on extras, per-block lower bound, or single extra c-prime estimate appears in these hypotheses (the scale issue remains, §2). The quantitative restriction to sparse landings in the latter test uses an actual-integer inverse bound (§3). **Join (§6):** on both schedules and the unmodified labels, one exceptional-list hypothesis (RL₀) of [CROWD](CROWD.md) §4 suffices for both **inverse** jobs, replacing QUADRATIC (A),(B) or REFRESH (A′),(B) with no separate one-tag hypothesis. The forward inputs are unchanged. §§7.1–7.2's independent harmonic thinning (HL) is superseded by CROWD (RL₁); §7.3 adds a one-good-root selection. **Single positive target (§8):** when we choose c, it suffices to bound the number of offers with excessive *minimum* local multiplicity score over their actual outputs c. The score uses all medium hits including extras, but assumes no separate average or equidistribution estimate for extra hits. A convex root measure version of CROWD's (RL₁) suffices.

Label: CONDITIONAL on the general-saving form of (S−) (implied by (S)) and (C) (implied by (B)), **open**, and the indicated inputs. §3 PROVED relative to Mertens, Brun–Titchmarsh (BT), Stirling, CRT, elementary linear algebra and the matrix argument in SMOOTH §3 / [MESH](../z131/MESH.md) §§3–4. §4's implication from (B) uses QUADRATIC §§2–3,5. §5 uses the launch, forward and profile-count inputs of SMOOTH §§1–4,7 at `64dabdfcc`, including [CHARGE](../z129/CHARGE.md) §3, and for growing length [REFRESH](REFRESH.md) §§1–2,4 at `d1473cfc5` under its §0 hypotheses other than the inverse estimates replaced here. In particular these include Dirichlet GRH (external Lean verification reported in [LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Hughes arXiv:2612.15815v1 proof internals and the unrefereed z131 adaptations [INTERSECT](../z131/INTERSECT.md) (9) and [SIDESTEP](../z131/SIDESTEP.md) (4).

§6 label: CONDITIONAL on **open** (RL₀) at every step, key and eligible base dyad, plus the same launch and forward inputs on both schedules. Uses §§3,5 here and the list and matrix transfers of CROWD `c4ee8cc52` §§2–4. In particular CROWD (7), the composite-modulus adaptation of [RECIP](RECIP.md) §2 at `911640503`, is load-bearing; CROWD was marked unreviewed at that pin. The low-prefix crowded estimate and (S) over all records take the place of (C),(S−) in the reset. This also removes CROWD §2's fixed-length use of REFRESH §3 for the output profile.

§§7–8 label: CONDITIONAL on the same forward inputs with **open** (HL) in §7 or **open** (PT) in §8. The direct (PT) transfer needs only CROWD `f3b1a1c2e` §6 (9)'s sharpened supply, the binomial cell bound and the CRT profile comparison for the reset. The alternative **open** (HC) route through §8.1 also uses QUADRATIC §2's grid lemma as in §7.3, the CROWD §§2–4 list construction and (7) at `c4ee8cc52` and the machinery of §§6.1–6.2 here. No independent audit of the inherited inputs.

Scope: Strict whole-debt decreases among unrestricted minima at individually selected levels, with the same lengths and endpoint scales as SMOOTH (1) or REFRESH (1). In §§7.3,8,8.1 **the constructor chooses c after the parent and offer cuts**; those routes do not permit an adversarial c choice. Not an iteration from arbitrary states, no level-global minimum, payment, ES, effective onset, priority claim or resolution of (MT).

Review: Internal cross-lab Opus, all ACCEPT-WITH-FIXES in the scopes below. Links to same-wave notes and reviews resolve on integration; pins are authoritative. REFRESH `d1473cfc5` on `side-agent/z133-refresh`, CROWD on `side-agent/z133-crowd` and RECIP on `side-agent/z133-recip` are not in this lane's base tree. The growing variant assumes REFRESH at that then-unreviewed pin.

* `c35893769`, §§0–5: [A](../../data/z133/xreview/REVIEW_MOMENT_OPUS.md) `8836a038e` and [B](../../data/z133/xreview/REVIEW_MOMENT_OPUSB.md) `7f58fd915` checked arithmetic, both schedules, CRT transfer, moment and pressure bookkeeping with entropy/exponent replays. Inherited matrix and forward estimates taken at their interfaces.
* `b5074d9cb`: [C](../../data/z133/xreview/REVIEW_MOMENT_OPUSC.md) `bf4383414` checked §0, §2's widened cut, §5 and §6 against CROWD `c4ee8cc52`, REFRESH `d1473cfc5`, QUADRATIC §3 and SMOOTH §2; [D](../../data/z133/xreview/REVIEW_MOMENT_OPUSD.md) `e8344ae7c` checked §§1–3,5–6, §4 at interface level and the elimination of separate inverse hypotheses. Both replayed entropy, tilt and Bonferroni checks, not the CROWD list proof.
* `cf375fa2d`, §§7–8 and §0 delta: [E](../../data/z133/xreview/REVIEW_MOMENT_OPUSE.md) `6c5af1307` checked deletion, low-grid selection, the (PT) reset and (HC) implication against CROWD `9ff965f4b` (including the diff from `f3b1a1c2e`), REFRESH, SMOOTH and QUADRATIC. Replayed entropy, binomial and factorial comparisons; CROWD (9) taken as input.
* No actual-root verification or audit here of the full inherited analytic stack. Independent rechecks of the QUADRATIC §5 and CROWD (7) internals remain outside these reviews; cross-review owed at those interfaces if not separately supplied. Post-pin edits not independently re-audited.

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

Use `0 log 0=0`. In both schedules `w^.98≤T_{i−1}=o(σ)`, `σ=o(T_*)`, `T_*=o(wδ)`, `η=o(δ)`, `log D=o(wδ)`, `δ_{i−1}=o(δ)` and `log(X/X_i)=o(T_*)`. All comparisons for growing length are uniform. In particular SMOOTH has `α₁=.98<α₂<⋯` and `σ_i=w^{(α_{i−1}+α_i)/2}`; REFRESH has `T_{i−1}=σ_i/τ` with `τ=log log w`. §6 takes `R_*=exp(w^.98(log w)²)` on both schedules. The preceding key f and retained profile t of `F_f(b)` have `t_l≥1−1/(hw)` and `I=I(t)≤I₀+C₀δ_{i−1}`. Profiles count distinct medium hits in block l divided by `hw`; retained means total `≤100w`. The per-block lower bound comes from the launch or the mandatory P below.

At **one** `g|D` count all records

    b∈V_{i−1},  D|b,  F_f(b) of profile t,
    S/2<s≤S,  ω(s)≤w^.7,  Pq=4bs−1 | F_g(c),  c∈V_i,  E|c,       (1)

where P has exactly j distinct primes in each medium block and one in each band, no other factors, squarefree; q prime `>X^{1/w²}`. There are no earlier-arrival, history-cut or forward-selection conditions here. At `(c,q)` write `K(c,q)` for the number of these records, equivalently tags `(P,s)`, since b is then determined. Each c supports only `O(1)` q because `q=p^{.05−o(1)}` by SMOOTH (5). Write u for the output `F_g(c)` profile, so `u_l≥a`. The number of extra distinct hits off P is

    N(c)=ω_𝓜(F_g(c))−J = ∑ hw(u_l−a).

It is the same at all labels arriving at c for this g. Define

    H_a(z)=z log z−a log a−(z−a) log(z−a),
    Δ(v)=max_{prefixes} ∑ h[H_a(v_l)−1],        v_l≥a,
    Z(v)=max(Δ(v), (log D)/w).

Include the empty prefix. Both functions are nondecreasing in each coordinate, and `Δ(v)≤I(v)` since `H_a(z)−1=𝒟(z)−𝒟(a)−𝒟(z−a)`.

## 2. Two tests

Uniformly at the steps and choices above require the two tests for **some common** `R_*≥exp(w^.97)` with `log R_*=o(wδ)` (the smallest choice suffices if one retains (B)). Call `(c,q)` sparse if `K(c,q)≤R_*` and crowded otherwise. Increasing `R_*` strengthens (S) and (S−) but weakens (C). Use a fixed `κ>0` and `λ=δ/4`.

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

**Comparison.** With the respective inputs, QUADRATIC (A) implies the general (S−): `N<m−wδ/2` gives `∑h|u_l−a−1|>δ/2` or an unretained output, so its (5) gives the saving `exp(−Ω(k log w))`, `σ=o(k log w)`. Likewise at REFRESH scales (A′) gives the saving in its §3 (6), after summing via its §4: Jensen gives `w∑h𝒟(u_l−a)≥T_*/8` on the retained low tail, and `σ=o(k_* log τ)` in its notation. Thus the old pair of hypotheses implies the new sufficient pair; no strict separation is proved. At fixed length (Q) gives even (S) by weighting SMOOTH (13) on one label by `exp(−λN)` and summing as in (18). The independent extra-hit mean there contributes `∏_{l∤P}(1−(1−e^−λ)ρ_g(l)/l)≤exp(m(e^−λ−1)+O(λw^.4))` over medium primes. The unretained tail and additive cushions are negligible, and the log cost `O(w^.98)` fits `o(T_*)`. The same one-label model tail and SMOOTH §8's Hölder clause give (S−) under (MT): the model cost for low N gains `exp(−(3/32−o(1))T_*)` by the same Laplace bound, this upper budget exceeds `XL^−5` and the transfer loses `exp(O(w^.97))`. No deduction of the n-label (C) from (MT)'s at-most-two-label tests is claimed.

**Scale (Assessment).** Even the untilted total of (1) is `≪X/(DE) exp(−wI−B+O(w^.98))` from QUADRATIC §§2–3's single-tag bound and SMOOTH (17). The genuinely missing part of (S−) is to exclude concentration on sparse c whose cofactor `F_g(c)/(Pq)=4gV−c²` has a shortfall of about `wδ/2` or more in distinct off-P medium primes relative to m. Expanding (S)'s blacklist reads such hits at sieve mass roughly `wδ/4` on the actual roots. Already one extra medium prime gives a c-modulus M with `Mq/X≫S`, at most one c per joint class; a direct termwise attack still has SMOOTH §8's large-discriminant obstruction. The one-sided pooling does not by itself beat that barrier.

## 3. Actual inverse bound

For each g the total number of records on `u` not retained is `O(X L^−20)`. Outside another `O(X L^−20)` records, every crowded pair satisfies

    Δ(u)≥(log D)/w.                                                    (2)

**Proof.** Throughout, c is an actual integer in the progression `E|c`. For the tail use the `⌊100w⌋`-hit list bound in MESH §3 with weights `2/l` for prime l: probability `O(L^−100)` by the factorial and `∑2/l≤(2+o(1))w` on 𝓜. Every product of `O(w)` primes of the medium set and bands is `p^{o(1)}`. The squared number of all possible P dividing `F_g(c)` has mean `≤L^{6+o(1)}` by CRT at the union of two lists (at most three nonempty memberships per prime), as in SMOOTH §7. Here the number of possible lists is `p^{o(1)}` and the rounding error per residue is `O(E/X_i)`. The `O(L)` choices of s per P,q and bounded q multiplicity now permit Cauchy deletion of any c-exception of probability `O(L^−100)` at the stated cost.

Let `W_D(c)` be the maximum number of profiled **medium** products dividing `F_g(c)` in one dyad and one unit class modulo D. For retained profiles, outside probability `O(L^−100)`, we have

    W_D(c) ≤ exp(O(w^.9)) max(1,exp(wΔ(u))/φ(D)).                      (3)

This is the actual-integer counterpart of SMOOTH §3 (6); *that statement itself only claims the independent model*. To see the transfer, use its pre-Markov expansion on the list of all medium hits of a retained profile, dropping the no-other-hit condition. Explicitly, let `T(ℒ)` count ordered n-tuples of profiled products on the list ℒ with log-products within `log 2` of the first and equal unit residues. Then `∑_{c of profile u} W_D(c)^n ≤ ∑_{ℒ of profile u} T(ℒ) #{c : ℒ⊆hits(c)}` on the progression, first using the exact hit list at each c. The n-th moment normalizes by `X_i/E`. At most `100w` columns occur, and with `n` rows the number of binary matrices per list is `≤exp(O(nw))`. On each distinct-prime list, requiring the indicated c hits has probability at most the product of `2/l`, plus `O(2^{100w}E/X_i)`, since E has no such prime factor. All rounding errors over the lists and matrices are power-small. The crude `exp(O(nw))` count is used **only** on rounding errors; the following main-term bound already includes the matrix sum. The matrix and harmonic sum is then exactly bounded as in SMOOTH §3: tail ranks over a field minimizing projected rank give real log pivots and a fraction `≤φ(D)^{−rank}` of unit assignments by the unit-group homomorphism, with BT in the unit log intervals. The n-th moment on the profile is `≤exp(O(w)) max(1,exp(nw(Δ(u)+h))/φ(D)^n)`. Use Markov and the `exp(O(w^.1 log w))` profiles, proving (3).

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

Pigeonhole one retained u among the crowded records not deleted, costing `exp(O(w^.1 log w))` absorbed in (4). For these records `Z(u)=Δ(u)` by (2). Take the support of **selected** records on these pairs, counting each pair once, with selected multiplicity `K_sel≤K`. Apply `(∑K_sel)^n≤|support|^{n−1}∑K^n` there; the left side uses the surviving portion of (4), while (C) bounds the right via `K^n≤2^n(K)_n` for `K≥2n`. With bounded q multiplicity this shows the number of distinct reached c is at least

    (X/E) exp(−(n/(n−1))(wΔ(u)+B+O(σ)+o(T_*)))
      ≥ (X_i/E) exp(−wΔ(u)−3T_*).

Indeed the `D^n` cancels, `Δ(u)≤100 log 2` by binary entropy and `w/n=O(w^.9)`. Since `Δ(u)≤I(u)`, this resets the required population size. **In the other direction**, the actual CRT count on u forces `w(I(u)−Δ(u))≤4T_*`. On a maximizing prefix this difference in rate equals

    ∑_{prefix} h [𝒟(a)+𝒟(u_l−a)] + ∑_{suffix} h 𝒟(u_l).

As in MESH §5, on the prefix use `𝒟(a+y)≤ I₀+O(δ+√𝒟(y)+𝒟(y))` for `y≥0`, and Cauchy. The suffix is already bounded, so `I(u)≤I₀+O(δ)`, with an absolute constant independent of all previous losses. This is the full reset, permitting either iteration with the same locks and length as in the source notes. It is not a bound for an arbitrary growing length. ∎

## 6. One list test for both jobs

This section is an **alternative join** at the same p. Assume CROWD §4 (RL₀) at that one p for every step i, every eligible squarefree key `g≤L` (`g|D` for a possible bank), and every eligible base dyad, uniformly over post-cut bank choices. Use the history-independent lists constructed there, simultaneous in the allowed small classes and moduli. The point of the sparse tilt is that **all** the one-tag extra-prime tests can now be taken below the moving anchor in CROWD, without a new forward supply. There is no need to test high output digits or assume a priori regularity there. Use CROWD §§2–4 as pinned in §0, **not** its use of a one-tag hypothesis for (1) there. We give the changes explicitly. Notation in §§6–8: `B` is the entropy cost, `B₀` one low label part; parenthesized (B),(B₀) denote the hypotheses in QUADRATIC and CROWD. `K(c,q)` counts tags, `K₀` is the low progression modulus. `Z(v)` is a penalty, `Z₀` a size cutoff. `H` is a product, `H_a,H_*` entropy functions. `U` denotes only the Bonferroni product here; `U₀` is CROWD's l-dyad scale.

Split off CROWD's high blocks, the final `⌈9w^.98/(hw)⌉` blocks. Their total width times w is `O(w^.98)`. Write

    P=H B₀,   H the high product,   B₀ the low product including the bands,
    m₀=qH,    Z₀=exp(L exp(−8w^.98)),    Y₀=exp(L exp(−2w^.98)).

Thus any product of `O(w²)` low primes and bands is `Z₀^{o(1)}`, and every last-block prime exceeds `Y₀`. Besides the ordinary invariant, carry `w I_high(t)=O(T_{i−1})`, where `I_high` is the high-block portion of I. This holds at launch by `I−Δ≪w^−.02` and the maximizing-prefix identity of MESH §5: on the prefix use `𝒟(a+y)≪1+𝒟(y)` uniformly for `1/2≤a≤2`, and off it use the identity directly. Below we reset this high-block bound without assuming it for u yet.

Take `R_* = exp(w^.98 (log w)²)` in §2. For the growing schedule in particular `log R_*=o(wδ)` but not necessarily `O(T_*)`. The sparse and crowded tests always refer to the full records (1).

### 6.1. The sparse estimate from (RL₀)

Drop **all high marks** in the incoming test of t. Use the positive q-mark expansion in the `m₀`-coordinate on just the low blocks, as in CROWD (4) with one tag: the low hit tests are on `(B₀m₀+1)²+64pf s²`, at primes not dividing `4Ds`. The sum of coefficients times `1/φ(K₀)` over the resulting unit classes `m₀≡v (K₀)`, including the `4Ds` congruence, is

    ≤ exp(−wI+O(T_{i−1}+w^.6))/φ(4Ds).

This works because `m₀` is always a unit at the low primes. The omitted incoming cost uses just the carried high-block bound. For the outgoing observation overestimate `exp(−λN(c))` by `exp(−λN_low(c))`, counting only low extra hits, off `B₀`. This costs nothing in the inequality and the **model** loss in the exponent is only `O(λ w^.98)`.

At fixed `B₀,s,K₀,v` enlarge the possible `m₀` to a bounded number of dyads `(M₀,2M₀]`, `M₀≍X_{i−1} S/B₀`, and the c-range to `0<c≤2X`, **before** any signed expansion. Use every `m₀=qH` there, with q prime, H the exact high quota at this step. For a squarefree product U of at most `100w+2` low medium primes off `B₀`, possibly sharing primes with `K₀`, put

    Λ(V)=∏_{l|V prime} ρ_g(l)/l,   ρ_g(l)=#{z mod l : l|F_g(z)},
    𝒥(U)=∑_{m₀≡v (K₀)} #{0<c≤2X : E|c, m₀ B₀ U | F_g(c)}.

On one such dyad (RL₀) gives

    𝒥(U) = (2X/E) Λ(B₀) Λ(U) ∑_{m₀≡v (K₀)} ρ_g(m₀)/m₀ + O(X Z₀^−100),       (5)

where `ρ_g` at composite squarefree moduli has the same root-count meaning. Crucially the m₀-sum is **identical** for all U. Here is the precise list use. Take l to be the **largest** prime of H, `d=m₀/l`; thus l is in the last block and `l>max{r:r|H/l}` (vacuous for the empty product). The remaining high quota in d is fixed after removing one last-block prime. d determines q as its largest prime factor. Subdivide d and l dyadically, retaining only boxes meeting the m₀ range. At each such d the extra cuts on l are an interval and the progression `dl≡v mod K₀`, minus the SMOOTH §2 omissions. The omitted bands are below the last block; the remaining omissions divide some `1+64pfs²`, `f,s≤L`, hence number `O(L³)`. Use differences of prefixes in CROWD (7), subtracting the omissions trivially if necessary: they cost `O(L³)` per d, root and class in the count and main term, negligible against `U₀ Z₀^−110` since `U₀≥Y₀/2`. The c-classes there are the `B₀U Λ(B₀U)` choices mod `A=E B₀U` with `E|c, B₀U|F_g(c)`. We have `A,K₀≤Z₀`, `(d,A K₀)=1`, and at the lower end of the l-dyad `d A l ≫ X_{i−1} S≫2X`. These d are in the lists of CROWD §4. For d outside the root exceptions, sum (7) there over the actual roots at d and these classes. The main term is precisely (5) since this choice of l is unique. At the exceptional d bound the error by a constant per l, root at d and class (at most one c per orientation). The two errors on one box cost at most

    ≪ D′ U₀ Z₀^−110 · 2^{O(w)} · ρ_g(B₀U)

with `D′,U₀` the d,l dyad lengths, `ρ_g(B₀U)≤2^{O(w)}` the class count, and `D′ Z₀^−120` the allowance of (RL₀). Since `D′ U₀≪XL`, the `O(L²)` boxes fit (5). This argument uses the simultaneous lists as defined by CROWD, not an avoidance assertion beyond their range.

Put `θ=1−e^−λ`. Expand the avoidance weight `∏_{l low, l∤B₀}(1−θ 1_{l|F_g(c)})` by upper Bonferroni to an even order in `[100w,100w+2]` (here l runs over low medium primes). Use (5) termwise. The total number of U is `Z₀^{o(1)}`. On the main term the truncation differs from the product with `ρ_g(l)/l` by `O(L^−100)` by the factorial bound with sum of masses `≤(2+o(1))w`. Thus the U-summed multiplier of the common main term is at most

    exp(m(e^−λ−1)+O(λ w^.98)) + O(L^−100),

using the low block root masses of SMOOTH §2 and the negligible mass of `B₀`. At each H, BT at `q≍M₀/H`, `q≡v/H mod K₀`, gives

    ∑_{m₀≡v (K₀)} ρ_g(m₀)/m₀ ≪ (L φ(K₀))^−1 ∑_H Λ(H).

Indeed `K₀=p^{o(1)}`, `q=p^{.05+o(1)}`, and `(H,K₀)=1`. We retain the **full prime denominator L** here; the slack of the crowded estimate (B₀) would not suffice.

Summing now uses `∑_{B₀,H}Λ(B₀)Λ(H)≤L exp(−B+O(w^.98))` from SMOOTH (17), and `∑_s 1/φ(4Ds)≪w^{O(1)}/D`. All the errors `X Z₀^−100` remain negligible: there are `Z₀^{o(1)}` choices of low lists, multiplier, low part and classes, even counting ordered lists, and the coefficients of the single positive expansion before combination are at most `exp(O(w log w))` by the `100w`-hit truncation. This proves (S) even over **all** records, since `T_{i−1}+w^.98=o(T_*)`. No high extra hit was tested.

### 6.2. The crowded reset with no advance bound on high occupancy

Apply §5 through the sparse deletion, and select a retained output profile u among the remaining crowded occurrences of (4). Group at fixed `(c,q)` by H, equivalently use the cells `(c,m₀)` of CROWD (2). Let `C(c,m₀)` count all records in the cell with the given incoming profile. Two different upper bounds for the number of cells are needed:

* Per `(c,q)` there are at most `exp(O(w^.98 log w))` choices H, because H uses `O(w^.98)` high prime factors out of `≤100w` hits. Thus cells of size `≤exp(w^.97)` together account for `o(K(c,q))` on each crowded pair. In using this observation on a selected subset, simply use the **full** per-pair count K in the subsequent Hölder bound whenever that pair was selected. At least half the full count there is in large cells, regardless of which labels survived. The same applies to the exceptional-label deletions below.
* For taking the support back to c, the bound per `(c,q)` is `exp(w H_*(u))`, where `H_*(u)=∑_{high} h H_a(u_l)`, by the product of the binomial bounds. The first, cruder bound need not fit this step's deficit budget.

Use §3 at the low prefix only: `Δ_low≤Δ` and the pivot count restricts literally to this initial segment of blocks. The profile-count, band, exceptional-`n₀` and moment proofs apply verbatim with only low medium products in (3); H is fixed in a cell, so `B₀m₀≡−1 mod D` prescribes the required unit class. In discarding exceptional `n₀`, discard a pair if at least a quarter of its labels are exceptional, at four times the negligible cost. Else bound the good labels within each cell by the low-prefix analogue of (3) times `exp(O(w^.7 log w))` for multipliers and `exp(O(w^.3 log w))` for bands. If `wΔ_low(u)<log D` this would bound the whole pair by `exp(O(w^.98 log w))`, contradicting the crowded threshold. Here `Δ_low` uses just prefixes contained in the low blocks. Consequently each selected pair not discarded satisfies `wΔ_low(u)≥log D`.

By CROWD §4, (RL₀) gives (B₀). In CROWD §3 replace the weight in its (5) by `exp(−nw max(Δ_low(u),(log D)/w))` as in §4 above. Monotonicity passes it to the low union y. The resulting bound is

    ∑_{c of profile u,m₀} (C(c,m₀))_n exp(−nw max(Δ_low(u),(log D)/w))
        ≤ X/(E D^n) exp(−nwI+O(n(T_{i−1}+w^.96))).

Only the **incoming** part of CROWD (1) is used for this application, via its (4); comparability within one cell and the low matrix bound do not need any small high-profile cost. The full-cell counting convention above is harmless: apply Hölder on the cells belonging to the selected `(c,q)` pairs only, so every c so counted was reached, even if a different tag there produced it. As in §5 the resulting number of distinct reached c is at least

    (X_i/E) exp(−wΔ_low(u)−w H_*(u)−O(T_*)).

Compare this to the actual CRT count on u. It forces

    w [I_low(u)−Δ_low(u)] + w∑_{high} h[𝒟(a)+𝒟(u_l−a)] ≤ O(T_*),

since `𝒟(u_l)−H_a(u_l)=𝒟(a)+𝒟(u_l−a)−1` and the total lost high width costs only `O(w^.98)`. Both quantities on the left are nonnegative. In particular `w I_high(u)≪T_*` **a posteriori**, and `w H_*(u)≪T_*` as well. On the low prefix the argument of §5 gives `I_low(u)≤I₀+O(δ)`; the population bound resets with `I(u)` and `O(T_*)` deficit. The constants can be fixed uniformly: the preceding deficit and high-block bound enter multiplied by `T_{i−1}=o(σ)` only. This proves the claimed joint substitution. ∎

**Limit (Assessment).** The list test remains open: the sum of list sizes in CROWD §4 (6) is allowed to exceed the number of actual roots. The scale barrier in §2 has moved into (RL₀), not disappeared: alignment of roots with exceptional lists on more than the allowed proportion of d would defeat this input. The iteration is conditional even for three bounded-ratio arrows with the prescribed banks; the growing schedule gives only REFRESH's `O(log w/τ)` arrows, far from payment length.

## 7. Charge the exceptional d on the offer side, not at every progression

The very small exceptional allowance in (RL₀) need not be paid inside (5). §§7.1–7.2 (`1caa8dd6e`) and CROWD `f3b1a1c2e` §6 are simultaneous independent derivations of this thinning. On the same bad-d range (HL) imposes a **strictly stronger numerical requirement** than CROWD (RL₁), since `T_{i−1}=o(σ_i)` and `σ_i=o(A_i)`. CROWD keeps the explicit `−σ` in the supply (used in §8 below). Thus §§7.1–7.2 are superseded; §7.3 adds the one-good-root selection. Use the same `Z₀,Y₀`, high/low split and list construction as §6. On each schedule the following weaker hypothesis suffices for the iteration, still at the original p. Again no proof of the hypothesis.

For each i,g use all d of the form `qH′`, q prime as above and `H′` split on the high primes with the high quotas except for one less prime in the last block. Restrict to d for which some dyad of §6.1 (or the corresponding crowded calculation) can occur, whether or not a c is selected. Thus

    |log(d/X)| ≪ w L exp(−w^.98),

and d determines q and `H′`. In taking the CROWD §4 lists `𝔈_d`, use the union over the allowed l-dyads, frequencies, small moduli, classes and prefixes there, requiring the estimate whenever the stated size and coprimality hypotheses hold. In particular these lists do not depend on which `B₀,s` or incoming q-marks are later used. One can take consecutive dyads with endpoints powers of two for d and l. Mark d bad when a root of `F_g` mod d lies on the list.

**(HL)** For each step and key let

    ∑_{bad d} 1/d ≤ exp(−A_i),                σ_i=o(A_i),                (HL)

uniformly; the RHS need not contain any negative power of `Z₀`. For example at most `O(D′ L^−1−ε)` bad d on every d-dyad of length `D′` suffices for any fixed `ε>0`, by summing `O(L)` dyads. Even `D′ L^−1 exp(−A_i)` suffices by the same calculation with an immaterial constant. By contrast (RL₀) has `D′ Z₀^−120`; `log Z₀/w→∞`. The comparison here uses the same lists including the simultaneous l-dyads. (HL) is a test of the **actual roots**, not a consequence of the list-size estimate.

### 7.1. Deletion

At each selected (1) use the largest l of H, `d=qH/l`. At most one c is taken per incoming b and offer `(s,g)`. Thus in (4) it suffices to discard bad d at the cost of the number of `(b,s)` before counting **any** c. Keep the compulsory splitting of `B₀` for `−pg` (clear from any admissible c). For each `B₀,s`, use the low incoming positive class expansion of §6.1 exactly as there. Fix d and one resulting class `dl≡v (K₀)`. The necessary primes l lie in a bounded-ratio interval at scale

    U₀ ≍ X_{i−1} S/(d B₀),               log U₀ ≫ L exp(−2w^.98).

The second bound uses `l>Y₀` on any nonempty interval. Since `K₀≤Z₀` and `(d,K₀)=1`, BT bounds their count by

    ≪ X_{i−1} S exp(2w^.98)/(d B₀ L φ(K₀)).

One l determines b. No condition on `d mod K₀` is needed, and no primality of d is used in this BT estimate. Now, with `J_H` the number of high factors, `J_H=O(w^.98)` and

    ∑_{B₀ split} 1/B₀ ≤ 2^{−J+J_H} ∑_{B₀} Λ(B₀)
                       ≤ 2^{−J} L exp(−B+O(w^.98)).

Indeed the band orientations only improve the first bound and the second is SMOOTH (17)'s factorial estimate on the low prefix, omitting a log contribution of order at most `w^.98`. The multiplier sum, positive expansion, and `S=2^J exp(−σ)/E` therefore bound the discarded selected records by

    ≪ X/(DE) exp(−wI−B−σ+O(T_{i−1}+w^.98)) ∑_{bad d} 1/d.

By (HL) this is `o(M)` in (4), after the cuts and key selection, independently of all earlier choices. This cancellation would be lost by bounding the contributions of a bad d separately for each expanded c-mark list.

### 7.2. The remaining records

Now in **both** inverse calculations of §6 use only `m₀=qH=dl` with d not bad. Define K and all cell counts using just these records. The sparse/crowded partition may change; none of the arguments required it to be fixed in advance.

* In (5) restrict the sum on both sides to this same mask. The proof uses only good d; in particular this restriction, made before any signed expansion, is independent of U. The last-block and canonical-largest cuts on l are still intervals up to the omissions charged in §6.1. All main-term upper bounds in §6.1 are unchanged.
* In §6.2 use the analogous (B₀) upper bound only for this mask. Split off the **same largest** l as in §6.1, so that the mask is a function of d. Apply (7) of CROWD on good d with `A=EW`, W the low lcm, and the low progression modulus. Its main term is bounded as in CROWD §4 by the l-progression count; there is no exceptional-d term. Alternatively the analogue of (5) with `B₀U` replaced by W and the same absolute error works directly, since the low product and progression bounds are unchanged and `W≥B₀` for each constituent. The error fits even the smallest positive density by `A,K₀≤Z₀`.

Hence (HL) alone replaces (RL₀) in the join, relative to the other inputs there. This is a smaller **required saving** on the translating-root exceptional set, not a proof of any saving on it. ∎

### 7.3. Optional: one good root per d instead of all

If one may choose the output c **after** the parent and offer cuts, one may weaken (HL) further, marking d bad only if **all** its roots are on the list. There is no assertion here about an adversarial choice of c. Use the same §7.1 deletion on these d. For other d keep only c with `c mod d` off the list. The argument in §7.2 works unchanged: retain the same subcollection of roots at each d in every term of (5) and the crowded estimate. It is independent of all the c-mark expansions. The main terms have `ρ_g(d)` replaced by the number of retained roots at d, independent of U; on the sparse calculation this is crucial before Bonferroni. No gain from an unconditional fraction of z off the list is being used.

Here are the additional forward checks. On an offered label all components split. Fix any good root at d, any orientation at l and on the bands. Vary just the `J−J_H` **low** medium orientations in QUADRATIC §2's grid lemma, for the interval `c∈V_i`, `E|c`. The arc length times `2^{J−J_H}` is

    ≍ exp(σ) (X_i/X_{i−1}) 2^{−J_H} ≥ exp(.9σ)

for large p since `w^.98=o(σ)` on both schedules. The logarithm of the number of low orientations is `(log 2+o(1))w`, so the same grid proof (including the moment order `2⌈exp(500)w/σ⌉`) applies. Its failure probability is `O(L^−20)` for uniform q-digits modulo the low medium product, simultaneously in the translating arc. Thus the choice of good root at d may depend on q. As in the alternative spacing handoff of QUADRATIC §2, BT at fixed `P,g,s` costs `O(L^−20 X S/(P L))` exceptional primes q even without the `4Ds` congruence, each fixing at most one b. Summing over `P,s,g` gives `O(X L^−17)` exceptional b, negligible in the forward exceptions. We can therefore make the required c selection on all remaining offers from d with at least one good root, and choose arbitrarily on offers to be deleted. This auxiliary arc use only guarantees reachability of a chosen d-root, not extra-prime equidistribution at a uniform translate. ∎

## 8. A single positive test on actual offers

Here **we choose c** after the parent and offer cuts, as in §7.3. We can combine the costs into one upper bound. The minimum in (6) uses each actual output's full profile, including its extra medium hits, and the actual cell count. No separate average or equidistribution estimate of extra hits is assumed, nor is the same orientation of the large factor d required for different labels. This is a sufficient local multiplicity criterion; no proof of the required saving.

Use §6's high/low split and invariants, `X₋=X_{i−1}`. For one g call `(b,s)` a label if it satisfies the input, multiplier, quota and giant-prime requirements of (1) with `Pq=4bs−1` split at every factor. Count all such labels, not just reached b. Given q the decomposition is unique, and in fact q is the largest prime factor. Put `m₀=qH` as in §6, and `C(c,m₀)` equal to the full number of labels in this cell satisfying (1). For each label, at its **actual** choices of `c∈V_i`, `E|c`, `Pq|F_g(c)`, with u retained, take the minimum score

    Π(b,s)= min_c  D · C(c,m₀) · exp(w[I−Δ_low(u(c))]).                (6)

The empty minimum is infinite. All quantities are computable at p, with no preceding reachability, hidden selection or translated-grid supremum. The upper estimate needed, at all steps, admissible t, f, banks and g, for sufficiently large fixed `C_PT`, is

    #{labels : Π(b,s)>exp(T_*)} ≤ 𝓝 exp(−C_PT T_{i−1}),                (PT)
    𝓝 = X₋/(DE) exp(−wI−B−σ).

**Actual baseline.** The count of *all* these labels is `≤𝓝 exp(O(T_{i−1}))`. In §7.1 retain `X₋` instead of X and sum over all eligible d. Their reciprocal sum is `≤exp(O(w^.98))`: the q-primes are in `[p^.049,p^.051]` and the high factors with the quota removed at one position have harmonic sum at most `∏_{high primes r}(1+1/r)≤exp(O(w^.98))` by Mertens. This proves the baseline, not a lower bound or an independence prediction at any key. In particular the requested saving relative to this scale is subpower in L.

**Why (PT) suffices.** Use the sharpened supply (9) in CROWD §6: after cuts and key selection, `≥𝓝 exp(−O(T_{i−1}))` labels are available at one g, before making any c choice. That normalization keeps the explicit `−σ` in the forward mean, with only `O(w^.98)` in its log error. Take `C_PT` larger than the fixed supply loss constant. Delete (PT), choose one qualifying c per remaining label and pigeonhole one u. At each reached c the number of these labels is at most

    O(1) exp(w H_*(u)) · D^−1 exp(w[Δ_low(u)−I]+T_*),

by (6), the second cell bound in §6.2 and the bounded number of q. Thus the number of **distinct** reached c is at least

    (X_i/E) exp(−wΔ_low(u)−w H_*(u)−O(T_*)).

This is exactly the reset of §6.2, including the posterior bound on high occupancy. No floor on the cap in (6) is necessary. For example, when `wΔ_low(u)<wI+log D−T_*`, not even one label is allowed at such a chosen c. The constants for the next profile and population may be fixed first since the old constant multiplies `T_{i−1}=o(T_*)`; then choose `C_PT` uniformly. All rates here are for one fixed p at each step. ∎

### 8.1. A convex root test implies (PT)

Here is one route to (PT), weakening the individual-root requirement while keeping the sharper exceptional weight (RL₁) of CROWD §6. The convex test remains open. Work at each d as in §7, ignoring nonsplit d. Let `𝓡_d` be the set of actual roots z mod d. In each applicable test of CROWD §4 (7), with l restricted to a prefix of its dyad at scale `U₀`, let `G_t(z)` be the left side minus the main term there, divided by `U₀`; t here indexes the test, not the incoming profile. Use the same `Z₀` as §6. The tests include the small classes and moduli but **not** the value of the actual root. In particular both sets of low tests in §6 use this one family. Intervals can then be imposed by differences of prefixes.

Call d obstructed if there is **no** probability measure `μ_d` on `𝓡_d` such that

    |∑_{z∈𝓡_d} μ_d(z) G_t(z)| ≤ C₂ Z₀^−110       for every t,

with `C₂` a fixed sufficiently large constant. Equivalently, for an obstructed d a real linear combination of the `G_t` with coefficient absolute sum one exceeds `C₂ Z₀^−110` **at every actual root**. This follows by strict separation of the finite convex hull of the test vectors from the closed cube, and its converse by averaging. A root off the list gives a feasible point mass. Require for each step and key

    ∑_{obstructed d} 1/d ≤ exp(−C₃ T_{i−1}),                          (HC)

with `C₃` sufficiently large after `C_PT`. This condition asks about the actual root set, not any translate. In particular it follows from (RL₁) at that constant, also if (RL₁) counts only d where **every** actual root lies on the list.

**Proof of implication.** The §7.1 argument for all labels with obstructed d costs `≤𝓝 exp(−(C₃−O(1))T_{i−1})`, negligible in (PT). On all others give each record (1) weight `μ_d(c mod d)`, a common weight inside each `(c,m₀)` cell. Every label, except for `O(X L^−17)` of them, has total weight at least one: by §7.3's low grid it offers at least one c **for each** prescribed d-root. The same count there bounds exceptional labels themselves by the sum over `P,g,s,q`. This use does not yet impose the retained-u restriction.

The argument of §6.1 and the moment bound of §6.2 apply to **weighted** sums, keeping only unobstructed d. Indeed at the fixed d stage sum the interval estimate against `μ_d` instead of summing over the roots; by feasibility the same absolute error suffices. In (5) the main term now uses `ρ_g(l)` in place of `ρ_g(m₀)=ρ_g(d)ρ_g(l)`, still independent of U and bounded by the previous root count. The sparse estimate follows for the weight on **all records**, including the exact low Bonferroni comparison. In the crowded calculation the n-tuple weight is just **one** copy of `μ_d(c mod d)`; all its labels share `m₀` and thus d. In detail the resulting estimates are

    ∑_{records} μ_d(c mod d) 1_{N(c)<m−wδ/2} ≪ 𝓝 exp(−Ω(T_*)),
    ∑_{c,m₀ : u retained} μ_d(c mod d) (C(c,m₀))_n exp(−nw Z_low(u))
        ≤ X/(E D^n) exp(−nwI+o(nT_*)),
    Z_low(u)=max(Δ_low(u),(log D)/w).

The first uses (S) to (S−), absorbing `σ+log(X/X₋)=o(T_*)`. The second sums over the `exp(O(w^.1 log w))` profiles if necessary. Neither estimate requires a particular root to pass all tests. The omitted unretained output tail costs `O(XL^−20)` even before weighting by §3.

It remains to charge the weight of all retained records failing the score cutoff. Write

    R(u)=D^−1 exp(w[Z_low(u)−I]+T_*).

On cells with `C>max(2n,R(u))`, use `C≤2^n (C)_n/R(u)^{n−1}`. Thus the second estimate charges these records at most

    X/(DE) exp(−wI−(n−1)T_*+o(nT_*)+O(w)),

since `Z_low(u)≤100 log 2+1`. This is negligible in (PT), as `nT_*≫w^{1.08}` in the sense of a lower bound by a fixed positive multiple. On other cells failure of (6)'s cutoff implies `C≤max(2n,exp(T_*))`: either `Z_low=Δ_low` and `C≤2n`, or `Z_low=log D/w`, giving `R≤exp(T_*)`. Their records with low N have already been charged. Those with `N≥m−wδ/2` are negligible even without weights by the tangent and CRT bound in §5, now allowing `exp(O(w^.98 log w))` cells per c and `max(2n,exp(T_*))` records per cell. Both log costs are `o(wδ)` and `δ_{i−1}=o(δ)`. Every failing label outside the grid exceptions contributed at least one unit of weight to these deletions, whether or not its c choices coincided with those of other labels. This proves (PT). ∎

**Residual question.** Neither upper estimate for the weighted sums is known here without the missing root input. In particular (PT)'s baseline cannot simply be used instead of the tail estimate: the reached labels may cost `exp(−O(T_{i−1}))` even within the profile, and nothing makes their minimum score typical. The function in (6) still tests a divisor among actual roots; it is not an ES witness or a local-to-global principle.

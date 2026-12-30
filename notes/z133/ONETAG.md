# ONETAG — a common-mark deletion at the actual roots

## §0

Result: In [z132 QUADRATIC](../z132/QUADRATIC.md) the conditional descent only needs (A) for **`(U,K)=1`** on a narrow strip of **large** `ω(U)` (§7), and (B) only for `(R,K)=1`. Every strip test still uses at least `⌊w^.99⌋` extra medium primes (`⌊w^.985⌋` for [REFRESH](REFRESH.md)): a logical weakening, not an easier or partially proved discrepancy estimate. The large-discriminant problem persists. At all but `≪L^{−100}Q/(L φ(K))` primes q in the prescribed progression, **simultaneously every prime off the label above the medium cutoff puts at most four actual outputs in each residue**. In the conditional descent (§6) this permits adaptive exclusions and pairwise disjoint medium hit lists throughout a history, also on the growing REFRESH scales.

Label: PROVED relative to Brun–Titchmarsh (BT), Mertens and CRT in §§2,5; §3 uses QUADRATIC §2's grid lemma, [z132 SMOOTH](../z132/SMOOTH.md) (17) and its inputs including Dirichlet GRH. The selection implication in §§3–4,6 is CONDITIONAL on the forward and other inputs of those notes (§0 of each, at `64dabdfcc`, including their unrefereed analytic adaptations), (A) and (B) restricted as above. §3 re-derives the cost in QUADRATIC's alternative spacing handoff (`76a629a19`, not re-audited there); reviews A and B below checked that cost here. The §6 two-key exclusion is a new sketch relative to SMOOTH (9), its three GRH twists, Mertens, unsigned CRT transfer and [MESH](../z131/MESH.md) §3 even Bonferroni (`471e59584`). The growing variant inherits the scales, hypotheses **and induction** of REFRESH §§1–4 at `d1473cfc5` (then `Review: none`, unmerged sibling `side-agent/z133-refresh`), with (A′) likewise restricted. §7 proves the further restriction on (A)/(A′) using elementary moments, binomial interpolation and the cited model bounds.

Separate result (§§8–9): In [z132 HUB](../z132/HUB.md) §5's two strict drops one can take **`H,b,b²+4pg,c,c²+4pe` pairwise coprime** even with the adaptive large-prime bans of §8, retaining `≥X L^−.13` distinct b in either row. The row-2 gain to `≥X L^.10` distinct `(c,e)` comes from keeping `⌊L^.006⌋` corrections per `(b,s)` at the old `≫X L^.095` supply of `(b,s)`, not a new distinct-c bound.

Label: PROVED relative to HUB §§1–5 with its §0 inputs, including Dirichlet GRH and Hughes v1 proof internals via [CORREL](../z131/CORREL.md) §§1–5 (both unrefereed); relative also to the lower linear sieve and bounded differences as in [MANY](../z131/MANY.md) §4, §5 here, QUADRATIC §2's arc sandwich, [COVER](../z131/COVER.md) §2's CRT transfer pattern, [HARMONIC](../z131/HARMONIC.md) §§2–3, CRT, Mertens, Stirling, fixed-AP PNT, Sperner's inequality (Erdős–Littlewood–Offord argument) and Bonferroni. Pre-z133 sources here at `64dabdfcc`. §8.1 restates the Haar argument of [MATCH](MATCH.md) §4 (`0c47f3c7f`, then `Review: none`; reviewed version integrated at `56c178df7`) with its own rounding transfer, not relying on its grid conclusion. No (A), (B) or REFRESH hypothesis in this result. Ineffective, numerically vacuous (already `w>9216` for the HARMONIC discard, besides the large fixed Sperner orders).

Scope: Each prescribed sufficiently large hard prime; fixed length or §6's growing length conditionally, two drops separately in §§8–9. One exhibited Type II minimizer at each selected level, not every minimizer of that level or a minimum across levels. No integral triple, effective onset or priority claim.

Review: Five independent internal cross-lab Opus reviews, all ACCEPT-WITH-FIXES in their respective scopes. Links to sibling notes and reviews resolve on integration.

* At `1f8b93247`, [A](../../data/z133/xreview/REVIEW_ONETAG_OPUS.md) `1d0163902` and [B](../../data/z133/xreview/REVIEW_ONETAG_OPUSB.md) `75463f0da` checked §§1–5 line by line, §6 at sketch level (A) and line by line (B), including REFRESH interfaces but not its induction. Toy replays included transfer identities, 876 (A) and 540 (B) three-row collisions, and unit-grid checks. Neither reviewed the later restriction on (B).
* At `400c6e87d`, [C](../../data/z133/xreview/REVIEW_ONETAG_OPUSC.md) `351d0afe1` checked the §§4,6 crowded deletion and §7 line by line, re-checked §5 by hand and replayed the Newton identities and model moments. Single review of §7.
* At `7ebef18e8`, [D](../../data/z133/xreview/REVIEW_ONETAG_OPUSD.md) `1b35d7e0f` and [E](../../data/z133/xreview/REVIEW_ONETAG_OPUSE.md) `206f7b64f` checked §§8–9 only, including the roughness insertion, coprimality, pair thinning and numerical margins. D checked the grid proof and flagged the §8.1 coupling; E checked that transfer at logic level, not the Sperner proof. Replays included 1,268 toy chains (D) and 6,000 shift identities (E).
* No independent reproof of the inherited analytic stack, MESH's usable-t estimate with the extra prescription, the open estimates or priority. Post-review edits not re-audited; the substantive local change is §8.1's single full-grid coupling and its simultaneous error budget.

Triage: NULL for STATUS. Proposed FRONTIER §7: “ONETAG §§8–9 adds five-way coprimality (10) and adaptive large-prime bans to HUB's two moves at the same b count; row 2 gives `≥X L^.10` distinct `(c,e)` by keeping `⌊L^.006⌋` corrections per `(b,s)` (HUB: `.09`), not a new distinct-c bound.” The restricted conditional tests remain open.

STATUS delta: none.

## 1. Input and output

Take precisely the setting of QUADRATIC §§1–4 at a fixed prime `p mod 840 ∈ {1,121,169,289,361,529}`. Write `L=log p, w=log L, X=p^.05`; the length is fixed. At step `i≥2` take the incoming and next banks D,E, keys f and `g|D`, `F_g(c)=c²+4pg`. Use its medium set 𝓜, lower cutoff `L^{10⁹}`; there are `N=⌈w^.1⌉` blocks. Take a single profiled tag `(P,s)`: P has j distinct primes per block, `J=Nj∼w`, and one prime from each of the `⌈w^.3⌉` omitted bands, no others. Thus `2^{ω(P)}=L^{log 2+o(1)}`. Use its multiplier `S/2<s≤S`, `S=2^J exp(−σ_i)/E`, `σ_i=w^{(α_{i−1}+α_i)/2}`, `α_i=.99−.01/2^{i−1}`. Other restrictions, including `ω(s)≤w^.7`, stay in force. Let

    Q≍XS/P,   Q<q≤2Q prime,    q≡v (mod K),   (v,K)=1,
    Pq≡−1 (mod 4Ds),    b=(Pq+1)/(4s),
    C(q)={0<c≤2X : E|c, Pq|F_g(c)}.

Here K,v are as in QUADRATIC §1 including the base class modulo `4Ds` and up to `100w` extra medium q-marks. In particular `(P,K)=1`. We have `Q=p^{.05+o(1)}` and `KP=p^{o(1)}`. Put `C_l(q)={c∈C(q):l|F_g(c)}` for a medium prime `l∤P`. These are **actual** integer c and prime q. Define `H(P)=∑_q |C(q)|` and `H(Pl)=∑_q |C_l(q)|` on this same progression. We use both `0<c≤2X` and the smaller `c∈V_i=(X/4^{i−1},2X/4^{i−1})` below.

**Arithmetic transfer before averaging.** On an actual tuple with `b∈V_{i−1}`, `c∈V_i`, put `A=bs`, `u=(A/g)c`, `k=(p+4gu²)/(4A−1)`. It is integral by `4A≡1 (mod 4A−1)` and `4A−1=Pq|F_g(c)`, with `k≡3 mod 4` and `0<k<p`. Then `x=(p+k)/4=A V` where `(4A−1)V=p+(A/g)c²` and `(V,c)=1`. This gives Type II (`T=p,G=g`), credit `g(u,x/g)=A`, debt c. [CHARGE §3](../z129/CHARGE.md) (2) applies by SMOOTH §7: `gu²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `k≥p^{.95−o(1)}`, both test left sides `≤p^{.7+o(1)}`. It gives an unrestricted minimum at k. The preceding whole debt b is covered; earlier credit and slots need not be kept. The additional output requirement is

    no l∈𝓜 divides both F_f(b) and F_g(c).                              (1)

## 2. At most four, with the progression kept

For each l, even if `l|K`, we have

    #{q: |C_l(q)|>4} ≪ Q/(L φ(K)) · 3^{ω(P)}/(ES l).                     (2)

In fact it suffices to count a repeated pair of signs at q and l, i.e. two distinct `c,d∈C_l(q)` with `c≡d` at both these primes. There are at most four residue pairs, and we may suppose that every prime of P splits; otherwise there are no c. All roots on P are nonzero and opposite in pairs.

Let B be the product of primes of P at which the two roots differ. Then `B>1`: otherwise `E q P l|c−d` is impossible by size. Since E is coprime to `qPl`,

    c−d = E q l (P/B) m,      0<|m|≪ B/(ES l).

For fixed B there are `2^{ω(B)}` choices of the **difference** modulo B, each a unit at every prime divisor. For each such difference and each m this determines q modulo B or is impossible. The class remains combined with `v mod K`, since `(K,B)=1`. BT costs `≪ Q/(L φ(K) φ(B))` per class, with `B/φ(B)≪1` by the sizes and number of the primes. There is no `+1` loss when summing over m because it is nonzero. Sum `2^{ω(B)}` over `B|P` to prove (2). In particular, as `|C(q)|≤2·2^{ω(P)}` by `E q P>2X`,

    H(Pl) ≤ 4 #{q} + O( Q/(L φ(K)) · 6^{ω(P)}/(ES l) ).                  (3)

This controls the high multiplicity contribution, **not** the occurrence of even one hit. For example, with `Λ(P)=2^{ω(P)}/P` when split, the model scale `M(Pl)=X Λ(P)ρ_g(l)/(l E L φ(K))` at a splitting l is of order `Q/(L φ(K)) · exp(σ_i) 2^{⌈w^.3⌉}/l`; (3)'s first term is far larger.

**Simultaneous adaptive version.** Except for `≪ L^{−100} Q/(L φ(K))` primes in the original progression, `|C_l(q)|≤4` for **every** `l∈𝓜` dividing `F_f(b)` at this q. Indeed no such prime divides P: multiplying by `16s²` gives the polynomial

    (Pq+1)²+64pf s²,                                                     (4)

whose constant is nonzero modulo each prime of P in 𝓜 by the omissions in SMOOTH §2. Use (2) directly on the `≤100w` marked primes of K. At an unmarked l the polynomial (4) gives at most two q-classes; impose each unit class in (2) by increasing K to Kl, with the same BT proof. This costs a further factor `≤2/(l−1)` and the sum of `1/(l(l−1))` is `O(L^{−10⁹})`. All moduli stay `p^{o(1)}`. The proof uses the congruence at the actual q in the difference step; it needs no distribution hypothesis for the location of that root.

## 3. Deletion on the forward population

Take just the base class `K=4Ds` in the adaptive version. When the incoming profile t is retained, there are `≤100w` primes to avoid. At most `400w` members of `C(q)` are then forbidden, unless q is exceptional in §2. By QUADRATIC §2's grid lemma on `V_i`, if q and P split, outside `O(L^{−20} Q/(L φ(K)))` further primes, that interval contains `≫exp(σ_i)` members of `C(q)` (it suffices to use one q root and one fixed band orientation). This is more than `400w`. The proof of the cited grid lemma tolerates the actual translation. Therefore on such tuples we may select c **after** the incoming t, the label and the correction g, with (1).

We re-derive QUADRATIC §2's alternative spacing handoff in the forward, unweighted exceptional-b measure of SMOOTH (7). For each `(P,s,g)` a q fixes at most one b and we need only boundedly many dyads. Dropping `φ(K)` in the denominator, summing over the splitting P by `∑1/P≤∑Λ(P)≤L exp(O(w^.98))` from SMOOTH (17), and then over at most `S 2^{d_{i−1}}` choices of `s,g` (`2^{d_{i−1}}=L^{o(1)}`), the new exclusions cost

    ≪ X S² L^{−20+o(1)} = X L^{−20+2 log 2+o(1)} ≪ X L^{−17}.

This fits SMOOTH (7), decreasing its absolute constant if needed since `I(t)<1` eventually. Thus SMOOTH (8) still holds with (1); as in QUADRATIC §6, after choosing one such c per offered pair and pigeonholing g the lower count is

    X/(DE) exp(−w I(t)−B_i−O(σ_i)),      B_i=(1−w^{−.02})w 𝒟(j/(hw)),

in the notation of SMOOTH §§2,4. The launch remains unchanged.

## 4. Why shared tests can be removed from (A)

In QUADRATIC §4 bound only nonregular tuples satisfying (1). Expand the positive q-majorant of its §3. For each resulting class K,v use the signed deviation `Z_ε` there with the primes of K removed as well as those of P. On a counted tuple this changes the statistic by `O(w L^{−10⁹})`: each medium prime of K marks a hit of (4), hence **not** of `F_g(c)` by (1). The threshold `T=wδ_i/(2(log w)²)` in that proof is unchanged, since the total centering error is still `O(w^.4)=o(T)` and the initial deviation exceeds `2T`. Now take the upper even moment over **all** `H(P)` pairs in that class, forgetting (1) after applying the threshold. In its expansion the nontrivial U satisfy `(U,KP)=1`. The independent centered-moment estimate and absolute coefficient bound of QUADRATIC §4 apply without change to this sublist. Thus its (5) for tuples satisfying (1) follows from (A) only off K. For QUADRATIC (6), redefine `𝒦(c,q)` in its §§5–6 to count only tags of retained tuples satisfying (1). Hölder there applies to any such subpopulation: its total count to the nth power is bounded by the support size to power `n−1` times `∑𝒦^n`. Keep (1) for every counted tag up to the positive q-mark expansion in QUADRATIC §§3,5. A prime of R already divides `F_g(c)`, so it cannot be a medium q-mark for **any** of these tags. Discard marked terms with `(K,R)>1` as identically zero (`k₀` has primes below the medium and band ranges). Now drop (1) and use (B) only with `(K,R)=1`. The q-mark cost can only decrease since the expansion is positive. QUADRATIC §6 proves the claimed conditional iteration. In particular this does not charge a relative `exp(−w^.99)` error for an individual shared test: we changed the selection before taking moments.

**Screens.** F1: launch splitting at `3 mod 4` fails on odd unit squares; §2 is only an upper bound and need not fail there. F2: the lock uses `4bs−1` and the literal square coefficient 4, not a numerator-8 lift at 131 or 241. F3: prime p enters the gcd and inherited twists, no conclusion for 4545. F4: no payment on ★, López or II₁, in particular none predicted at 409, 2521 or 3361. All averaging is over auxiliary labels, primes and roots at this p, also for near-squares. This removes a prime-overlap cost in an unpaid descent, not the terminal B2 condition.

## 5. All extra primes simultaneously, without a q-mark

Here and in §6 also allow the REFRESH scales: `Q≍X_{i−1}S/P`, `X_i=X exp(−(i−1)w^.98)`, `2≤i≤⌊.009 log w/log log w⌋`, j, S, D, E, `σ_i` as in its (3)–(4). The c-range for an upper bound stays `0<c≤2X`. In the fixed-length version put `X_i=X/4^{i−1}` as before. In both cases write `A₀=X/(E Q P)≍X/(ES X_{i−1})=L^{−log 2+o(1)}`. All primes of P exceed `Y=L^{10⁹}` eventually (also in the omitted bands).

**Simultaneous separation.** For all but `≪L^{−100} Q/(L φ(K))` of the q in §1, the following holds for *every prime* `l≥Y, l∤Pq`, chosen even after finding the integer outputs. At most four members of `C(q)` lie in **any one** class modulo l. In fact at most two with any one prescribed q-root lie in any such class. No q-digit at l is needed; l may also divide K.

**Proof.** It suffices to take `l≤2X`. Fix three distinct outputs `c₁,c₂,c₃` in one class modulo l, all with the same q-root. Their sign rows on the prime divisors of P must be pairwise distinct since `E q P>2X`. Fix these three binary rows (at most `8^{ω(P)}` choices). Group the primes of P by which row differs from the other two. Call the product in group j `B_j`, ignoring primes where all agree. At least two groups are nonempty; permute rows to have `B₂,B₃>1`.

Consider the normalized differences `(c₂−c₁)/(E q l P)` and `(c₃−c₁)/(E q l P)` modulo one. They equal

    Z₁+Z₂,     Z₁+Z₃,

respectively, by CRT applied to `(c_j−c₁)/(E q l)` modulo P. Indeed at each prime t in group j the corresponding difference of residues is a fixed nonzero `d_t` (row 2 minus row 1 in groups 1 and 2, row 3 minus row 1 in group 3). The group-1 contribution is identical in the two differences. Here Z_j sums the terms `([d_t (E q l (P/t))⁻¹]_t)/t` on group j, modulo one. Both differences must have distance at most `2A₀/l` from zero.

Under uniform unit digits q modulo P the `Z_j` are independent uniform reduced residues divided by `B_j`, with zero for empty group. Thus `Z₁+Z₂` has a uniform reduced numerator over the denominator `B₁B₂>1`. As zero is excluded, the first distance condition has probability `≪A₀/l`, without a rounding term. Conditional on the full first two groups, the second has probability `≪A₀/l+1/B₃`. All ratios `B/φ(B)` for `B|P` are bounded. Hence the overall exceptional fraction modulo P, with the union taken **before** BT, is at most

    ≪ 8^{ω(P)} ∑_{Y≤l≤2X prime} (A₀/l) (A₀/l + 1/Y) ≪ L^{−100}

by Mertens. This calculation sums over l, not its residue classes: the class used by the three c's disappeared on subtraction. Transfer by BT in the unit classes modulo `KP`, using `(K,P)=1`. Finally there are at most two q-roots. ∎

In particular the worst mass that any one residue can capture among the `≫exp(.9σ_i)` genuine candidates below is `O(exp(−.9σ_i))` relatively. This is a maximum load, not a relative asymptotic on the much smaller model scale `1/l`.

## 6. History, adaptive exclusions, growing length

**Allowed extra choices.** At each step ending at `b_i`, `i≥2`, after seeing the retained incoming b and its chosen history, ban any set of `≤exp(.5σ_i)` medium primes from `F_g(c)`. The set is common to the offers for this parent; it may depend on the full offer list. Then, separately for each surviving offer, ban any `≤exp(.5σ_i)` pairs `(l, residue)` from c with `l≥Y` prime off `Pq`, even after seeing all the possible c. Select a c meeting the bans and (1) per retained offer. In REFRESH use its parent and offer cuts, making the list bans before the offer cut and the individual bans afterwards. Its conditional conclusion, including the final count of distinct debts, still follows with (A′) restricted to `(U,K)=1` and (B) to `(R,K)=1`. The fixed-length result of §§3–4 likewise permits the additional bans. For `1≤k≤r` the list at `b_k` means `{l∈𝓜 : l|F_{g_k}(b_k)}`, with `g_k` the key of the arrow ending at `b_k` (1 at `b₁`, and the next step's f if there is one). Include the union of **all preceding** retained lists along this history, of size `≤100rw`, in the first bans. The resulting lists are pairwise disjoint. This excludes H and makes no disjointness promise on the bands, omitted primes, other primes outside 𝓜 or between different histories.

**Proof.** On either scale use §5 and the grid lemma for `V_i`: the length times `2^J` is `≍exp(σ_i)X_i/X_{i−1}≥exp(.95σ_i)` eventually, since `w^.98=o(σ_i)` uniformly at the REFRESH steps. In that case the same grid proof applies as in its §2: `m²=o(w)`, arc length `L^{−log 2+o(1)}`, after rounding `2^J δ_arc≥exp(.7σ_i)`. Hence require `≥exp(.9σ_i)` candidates on the shorter interval and the simultaneous separation property, at the same `≪XL^{−17}` unweighted exceptional-b cost as in §3. It fits REFRESH (9) too since `X_{i−1}=XL^{−o(1)}` and `I(t)≤I₀+o(1)` with `I₀=2 log 2−1`.

**Two-key exclusion (new sketch).** We must not assume a banned label prime destroys only one correction. First exclude b admitting two different keys `g,g′|D` at the same s on the offered labels. For fixed `s,g,g′` the normalized count of such b in the full `D|b` progression is `≤L^{−2 log 2+o(1)}`. Indeed `4bs−1` then has **exactly** j distinct primes in each medium block (the other factors are in the bands and a giant prime), all split for both keys. Use the double-splitting estimate SMOOTH (9), retaining the small tests of its construction, and its unsigned CRT transfer, with the uniformities detailed in REFRESH §4. For this upper bound on integer b we need not test primality of the remaining cofactor q. On the medium primes alone in the independent model the no-hit factor is `exp(−(1−η)w+O(w^.4))`, `η=w^−.02`, by the medium mass. The both-split harmonic mass per block is `hw/4+O(w^.4)` by Mertens and GRH for the three nonprincipal twists for distinct squarefree keys. Thus the factorial bound with j choices per block gives log cost `−2J log 2−B_i+O(w^.98)`, using `J=Nj`. Exact first powers are allowed as in the original labels. To transfer an upper bound use even Bonferroni at `10⁴ w+O(1)` on unlisted primes as in MESH §3; all moduli and numbers of terms are `p^{o(1)}` and the normalized rounding is `p^{−.05+o(1)}`. The mandatory lists and exclusions are evaluated on `4bs−1`, a bijective digit at the medium primes. Summing over `S 4^{d_{i−1}}` choices leaves normalized cost `≤L^{−log 2+o(1)}`, negligible in both forward exceptional budgets because `I₀<log 2`.

Now each medium prime divides `4bs−1` for at most one s, since `s≤S<Y`. Thus the parent bans delete at most `exp(.5σ_i)` offers in order to have them off P, before making any c choice. This is negligible in the offer bound `(2^{d_{i−1}}/E) exp(−B_i−O(σ_i))`, which still exceeds `exp(.6d_{i−1})` by the scale comparisons of SMOOTH (4) or REFRESH §2. All medium primes are below q. Each parent ban now forbids at most two classes of c; the same holds for each of the `≤100w` primes used for (1), off P by (4). By §5 each such prime costs at most eight candidates; together with the separate individual bans the cost is `O(exp(.5σ_i)+w)` per remaining offer. Thus at least one choice survives on each, also if arbitrary offers were discarded under REFRESH's rule. No independence of the bans is used.

For the growing variant replace `Z_c` in REFRESH §3 by its sum off K. As in §4 this changes its value on (1) by `O(w log w/Y)`, since `max|z_v|≪log w`. The threshold can be decreased from `G_*/2` to `G_*/3` without changing the order in its (6). The independent moment and coefficient estimates of its (7) remain valid on the reduced list, so (A′) off K suffices for (6) **on (1)**. Equivalently one can assume (7) itself with the sum off K. Use this in the inverse-step upper bound with (1), dropping the further bans. As in §4, restrict REFRESH's crowded count at `(c,q)` to the retained (1)-tuples, use the same zero-term deletion, and apply Hölder on that subpopulation. Thus all these selections incur no new logarithmic cost order in the induction. ∎

## 7. A narrow strip of high factorial orders suffices

There is a different way to remove **all** the one-extra-prime tests, not to prove them. In fact one can leave a gap at the bottom of the factorial expansion whose width is much larger than the width of the retained strip. The main obstacle to simply padding by extra hits is that tuples with few such hits could vanish under the new weight. We account for these tuples by an interpolation polynomial which is identically 1 at the low integer counts. This argument works in a single fixed q-progression, with no change to the actual observations.

**Claim.** In §§4,6 assume (A) or (A′) only for `(U,K)=1` and

    b₀ ≤ ω(U) ≤ b₀+2k,                                                   (7.1)

where `b₀=⌊w^.99⌋` and `k=⌊w^{(α_{i−1}+3α_i)/4}⌋` in the fixed-length case, `b₀=⌊w^.985⌋` and `k=⌊T_i/√τ⌋` in REFRESH (`T_i=wδ_i²`, `τ=log log w` there). Keep (B) off K. The corresponding conditional conclusions still follow. The bounds in (7.1) are within the original ranges since `k=o(b₀)`; `k log w=o(b₀)` will absorb absolute errors. There is no claim of comparability with other sufficient tests on *pooled* observations.

Write `m=m(c)` for the total distinct medium hits of `F_g(c)` off KP, `μ=∑_{l∈𝓜, l∤KP} ρ_g(l)/l=(1−w^−.02)w+O(w^.4)` by SMOOTH §2. Use `δ=δ_i` on the respective scale. In either case

    b₀²/μ + b₀δ = o(k),         k=o(wδ²),          log(1/δ)=O(log w).        (7.2)

For instance in the fixed case the exponent of `b₀δ` is `.49+α_i/2`, smaller than that of k by `(α_{i−1}+α_i)/4−.49>0`; `b₀²/μ≪w^.98`. In REFRESH `b₀δ=w^{.975+o(1)}`, `b₀²/μ≪w^.97`, `k≥w^.98` eventually and `k=w^{.98+o(1)}`.

Use the independent c-model on primes off KP with Bernoulli means `θ_l=ρ_g(l)/l`, denoting its expectation by 𝔼. Let `𝒮` be the sum over all actual pairs in `H(P)` in this q-progression. For a multilinear polynomial Φ in the hit indicators let `Φ⁺` be obtained by taking absolute coefficients. The consequence of (7.1) is simply

    |𝒮 Φ − H(P) 𝔼 Φ| ≤ M(P) exp(−b₀) 𝔼 Φ⁺                              (7.3)

when every nonconstant monomial has degree in (7.1), using the idempotence of the indicators. Indeed `M(PU)=M(P)Λ(U)`, and `exp(−w^.99)≤exp(−b₀)` in (A); in (A′) the error factor is `exp(−w^.985)≤exp(−b₀)` with `b₀=⌊w^.985⌋`. The constant term cancels, even when it is 1. We also use `H(P)≪M(P)` from the grid lemma as before. If P does not split there is nothing to show.

### 7.1. Low totals without a low-degree test

Let `f(x)=(1−x/μ)^{−2k}` for `0≤x<μ`. Use the forward difference operator `Δ` and put

    𝒯(x)=∑_{0≤j<b₀} binom(x,j) Δ^j f(0),       Φ(x)=(1−x/μ)^{2k} 𝒯(x).

The coefficients `Δ^j f(0)` are positive: they are integrals of the positive jth derivative over sums of j unit intervals, or one may expand at zero. Thus Φ is nonnegative on nonnegative integers. Newton's finite difference identity gives `Φ(m)=1` for `0≤m<b₀`. In particular Φ as a polynomial of the indicators has **no terms of degrees 1 through `b₀−1`**: its coefficient on any set of d indicators is `Δ^d Φ(0)` by inclusion-exclusion. Its degree is at most `b₀−1+2k`.

Moreover `Φ(m)` is nonincreasing on integers `0≤m<μ`. Indeed the full sum through `j=m` in 𝒯 is `f(m)`. Form probabilities given by these summands divided by `f(m)`. When m increases by one, the old summands are multiplied by `(m+1)/(m+1−j)`, increasing in j, and a new last term is added. Thus the probability of `j<b₀` cannot increase: this probability is Φ(m). For `m₀=⌊μ−.4wδ⌋` we have `m₀>b₀` eventually. On `m≤m₀`,

    Φ(m) ≥ Φ(m₀) ≥ (.3δ)^{2k} 𝒯(μ) exp(−O(b₀δ)).                         (7.4)

Indeed `binom(m₀,j)/binom(μ,j)≥exp(−O(b₀δ))` uniformly for `j<b₀` by product comparison. Here and below `binom(μ,j)` uses real μ and is positive.

In the model `𝔼 exp(t(m−μ))≤exp(O(μt²))` for `|t|≤1`, by independence. For `ζ(m)=𝒯(m)/𝒯(μ)`, or `ζ(m)=binom(m,b₀)/binom(μ,b₀)`, we have

    0≤ζ(m)≤exp(O(b₀²/μ)) max(1,(m/μ)^{b₀}),     𝔼 ζ(m)² ≤ exp(O(1+b₀²/μ)).

The first follows termwise by factorial comparison and the second from `log x≤x−1` and the exponential bound. The same exponential bound gives `𝔼 |m−μ|^{4k} ≤ (C k μ)^{2k}` by using cosh at `t=√(k/μ)`. Hence by Cauchy

    𝔼 Φ(m) ≤ 𝒯(μ) exp(o(k)) (C k/μ)^k.

For the absolute cost `𝔼 Φ⁺`, the coefficients of `𝒯(m)` in the indicators are nonnegative (`binom(m,j)` is the jth elementary symmetric sum). Expand the other factor with `+` instead of `−` before making the indicators idempotent. This bounds `𝔼 Φ⁺` by `𝔼[(1+m/μ)^{2k} 𝒯(m)]≤𝒯(μ) exp(O(k))`, using the same exponential and square-mean bounds. Consequently (7.3), (7.4) give

    𝒮 1_{m≤m₀} ≪ M(P) [ exp(o(k))(C₁ k/(wδ²))^k + exp(−b₀/2) ].          (7.5)

Here the division by `(.3δ)^{2k}` costs `exp(O(k log w))` against the absolute error. In the fixed case (7.5) is `≪ M(P) exp(−Ω(k log w))`, with the constant allowed to depend on the fixed length; in REFRESH it is `≪ M(P) exp(−Ω(k log τ))`. Thus even if *only* a lower tail on total extra hits is needed, this part works separately (also for any other fixed positive constant in place of `.4`, adjusting `.3`).

### 7.2. Pad the remaining profile moment

Now suppose `m>m₀`. Put `W(m)=binom(m,b₀)/binom(μ,b₀)≥exp(−O(b₀δ))=exp(−o(k))` in this range. For the centered sums Z of §4 or §6 (off KP), use

    Φ=W(m) Z^{2k}.

Every term has degree in (7.1) after idempotence, regardless of repeated indices. In the fixed case `𝔼 Φ ≤ exp(o(k))(C₂ k w)^k` by Cauchy, the square-mean bound on W, and the same centered moment at order `4k` as in QUADRATIC §4. In REFRESH it is `≤exp(o(k))(C₂ k G_*)^k` by the identical argument from its §3 with `4k` (the exponential parameter `√(2k/G_*)≤1/2` eventually). The absolute polynomial cost in both cases is `𝔼 Φ⁺≤exp(O(k log w))`: as W has nonnegative coefficients use `W(C log w)^{2k}(m+μ)^{2k}` before collecting, then Cauchy and the moment bound for `m−μ`. Thus (7.3) again costs `≪ M(P) exp(−b₀/2)` in absolute error.

After dividing by the lower bound for W, Markov at the thresholds of §§4,6 gives the same reductions as there. Explicitly, in the fixed case the main bound per sign vector is `M(P) exp(o(k))(C₃ k(log w)^4/(wδ²))^k`; in REFRESH per test it is `M(P) exp(o(k))(C₃ k/G_*)^k`, `G_*≫wδ²` on the tested profiles. The number of tests is `≤exp(O(w^.1 log w))` on either scale; the error and the loss `exp(o(k))` fit inside the savings of (7.5). This proves the claim. ∎

## 8. Two drops with five coprime integers: a use without (A) or (B)

Return to `p` fixed in the six Mordell classes and `X=p^.05`, `L=log p`, `w=log L`. On each row of HUB §5 separately take

    (σ,θ)=(.27,.09) or (.362,.0002),   Z=L^.47,
    X<b<2X,   S=L^σ,   S/2<s≤S,   X L^−θ<c<2X L^−θ.

**Theorem.** One can require all five integers

    H,  b,  F_g(b)=b²+4pg,  c,  F_e(c)=c²+4pe                              (10)

to be pairwise coprime in the two-drop supply of HUB §5. There are `≥X L^−.13` distinct b with this property, and on the second row there are `≥X L^.10` distinct **pairs** `(c,e)` (not necessarily so many c). These bounds hold even with the following extra deletions. At each of the two arrows one may ban `≤L^.0005` pairs (prime `l≥L²⁰` off that arrow's label, residue mod l) on the outgoing debt, per fixed label and coefficient, before choosing that debt. The lists may see all its candidate roots and, on the second arrow, the already chosen history. No assertion for banning a different list on each individual root. The gain over HUB's `X L^.09` pairs comes from `⌊L^.006⌋` corrections per `(b,s)` in §9, not more distinct c or a larger lower bound on the number of `(b,s)`.

**Transfer.** As in HUB, `m=4H−1∈(32ZX,64ZX]` divides `F_g(b)`, `n=4bs−1` divides `F_e(c)`, `g|H` prime in `(L^.0679,2L^.0679]`, `e|b` squarefree and `e≥exp(w^{3/2})`. Use §1 twice at `(A,G,debt)=(H,g,b),(bs,e,c)` with labels m,n respectively. The same lock bounds hold since `A≤p^{.05+o(1)}`, `G≥1`; no single prime cofactor is needed for this identity. Use HUB's initial level `(p+4H²)/t` with `t≡3 mod 8` as there, `t|p+4H²`, `(H,(t+1)/4)=1`, giving exact credit 1 and unrestricted minimum debt H. Thus `(1,H)→(H,b)→(bs,c)` are choices of Type II minimizers, `H>4Zb`, `b/c>L^θ/2`. In particular (10) is **not** coprimality of credits and previous debts; these must share factors. The extra conditions concern the debts and the two quadratics whose divisors supply the labels.

### 8.1. A fixed-slack version of the separation and grid argument

Write N for a label here. Vary orientations at `j_*` distinct primes `r≥Y₀=L²⁰` dividing N exactly once. Fix any one root of the relevant quadratic (`F_g` or `F_e`) modulo the remaining cofactor. Assume unit roots at the variable primes and use the normalized `2^{j_*}` CRT roots modulo N. We give bounds in the independent nonzero shift law of QUADRATIC §2: the orientation changes are independent uniform nonzero grids at the `j_*` primes. The exceptional set uses **only those shifts**, not the translation or the cofactor. We will transfer the estimates twice. In the first application `2^{j_*}=L^{.4729486…+o(1)}`, as evaluated in HUB §2. In the second `j_*=⌊.525w⌋`, so `2^{j_*}=L^{.363902…+o(1)}`. In each application use an interval inside `[0,N)` of normalized length λ bounded below by a fixed positive multiple of `L^−a`, with

    (a,a′)=(.47,.472) or (.3622,.3635),

respectively. Assume `N≤p²`, `(6,N)=1`. Except on shift probability `O(L^−12)`, one may select

    ≫ 2^{j_*} λ / (log w)³                                              (11)

actual roots there congruent to `1 mod 6`, avoiding any `O(w)` primes `l≥5` off N with **up to three forbidden classes each** and any additional list as in the theorem.

Here are details of the slack and the floor `L²⁰`. For every integer `d≤L²⁰` coprime to N, multiply the shifts by `d⁻¹` at the respective primes. On the resulting circle every arc of length `≥L^−a′` has relative error `O(w^−20)` in the subset count, except on probability `O(L^−15)` simultaneously. Use MATCH §4.1 on independent **continuous** uniform shifts: for each arc of length `λ′≥L^−a′/2` centered moments over nonempty subsets give any fixed log saving. Indeed at even order h surviving binary row matrices of rank k have no row outside the span of the others. Their absolute moment is `≤2^h (λ′)^k` by independence on a basis and expansion of the centering. Each of `O_h(1)` column spaces has at most `2^k` binary column choices (coordinate projection), giving a normalized gain `(2^{j_*}λ′)^{−(h−k)}`. First cover `h−k≥K_*` with large fixed `K_*` by the fixed slack. For smaller deficit there is a row relation with all coefficients nonzero (avoid a finite union of proper subspaces in the relation space). The binary columns then have at most `C 2^h/√h` choices by flipping negative coefficients and Sperner, so take h sufficiently large after `K_*` to save any required power from `(C 2^{K_*}/√h)^{j_*}`. The empty subset costs one. Use Markov and a mesh of width `≤L^−2` with `O(L²)` points.

Use a **single coupling** for the simultaneous claim. Replace the original nonzero digits by independent full-grid digits `k_r∈{0,…,r−1}`. This costs at most `∑_r 1/r=O(w L^−20)` in total variation **once**, before testing d. Sample independent `V_r` uniform on `[0,1)`, independent of the digits. For every `d≤L²⁰` coprime to the variable primes, use the same `k_r,V_r` and put

    U_r^{(d)} = ([d⁻¹ k_r]_r + V_r)/r.

For each d these shifts are independent Haar across r. Every subset sum differs from its corresponding rescaled full-grid sum by at most `∑_r 1/r`, deterministically for **all** d. Apply the continuous estimate on the mesh with failure `O(L^−40)` per d including all endpoint pairs, then enlarge and shrink arcs for this motion as in QUADRATIC §2. The relative length error is `O((L^−2+w L^−20)L^{a′})=o(w^−20)`. Only Haar failures are union-bounded over d; the total exceptional probability including the one law change is `O(L^−20+w L^−20)≪L^−15`. Restricting to d coprime to N is legitimate even if the remaining cofactor depends on the shifts. This transfers the event, not the normalized moment, so no `(λ′)^{−h}` multiplies the rounding error. Even in the second application `2^{j_*}L^−a′=L^{.000402…+o(1)}`; this slack is asymptotic only.

For a specified class mod d, the arc for the transformed roots has length `λ/d` by writing the integer as `v+d z`. When shorter than `L^−a′` use an upper bound by enlargement. Sieve first through `w⁴`, including the class mod 6: consecutive Bonferroni cutoffs near `100 log w` use only products `d=exp(O((log w)²))`. The relative errors on the scale `2^{j_*}λ` cost `O(w^−20 (log w)^3)` by Mertens, the independent truncation error is `≤(O(log log w))^h/h!` at cutoff h, and the main factor is at least `(1/6)∏_{5≤l≤w⁴}(1−3/l)≫(log w)^{−3}` on primes. For `w⁴<l≤L²⁰`, ignore the mod 6 condition and use the upper bound per residue, losing relatively `O(w(w^−4+L^{a−a′}))`. For `l≥L²⁰` off N, each residue contains at most two roots in the whole cube, except at shift cost `≪8^{j_*} w/L²⁰≪L^−15`: this is §5 with one fixed outside orientation, equivalently MATCH §4.2. In detail the differences divided by `lN` must be within `1/l` of zero, their circle values use just the differing shifts divided modulo the variable primes by l, and the two group estimates give `O(l⁻¹(l⁻¹+1/Y₀))`; sum up to `p²`. Thus even removing `O(w)+L^.0005` individual large-prime classes fits the power slack in (11). This proves (11).

### 8.2. The first arrow

Use HUB §§1–4 at `B=1,Z=L^.47`. Restrict Γ to `g≡1 mod 3`, retaining the same harmonic order by fixed-AP PNT. In the launch `m=Pq=4H−1`, require also `m≡3 mod 8`, `m≡1 mod 3`, so H is odd and prime to 3. These are compatible unit prescriptions added to `m≡−1 mod 4g`. The q-law in HUB §2 still has the same lower order and relative uniformity among units modulo P, with the same argument under Dirichlet GRH: the new progression price is bounded and the twist retains p. Since now `3∤H`, the condition `(H,(t+1)/4)=1` holds automatically at 3, so no extra ban on the class of m mod 3 is needed. The remaining primes in that avoidance test are odd, different from g, and all test moduli are still `p^{o(1)}`. Thus the proportion `≫ w^−4` with a usable t is unchanged in order by MESH §2 as used in HUB §2. This checks the added progression cost, not a new derivation of the second moment.

For each fixed profiled split P use all its primes as variable orientations. The digit law of q modulo P makes the switches uniform nonzero grids by CRT, so (11)'s exceptional proportion is negligible even before imposing t. Also discard H with `ω(H)>100w`: by `∑_{H≤16ZX}2^{ω(H)}≪ZX L` there are `≪X L^{1.47−100 log 2}` such H. For fixed g each H fixes m with at most one possible giant q (it is `p^{.05−o(1)}`), hence at most `2^{j_*+1}` b. This costs negligibly in the **summed** launch lower bound, not by a per-P assertion. At any remaining H avoid every `l≥5` dividing H on both b and `F_g(b)`, at most three classes each; `(m,H)=1`. The interval for b has `λ=X/m≫L^−.47`. Thus (11) applies even with the additional bans. We obtain `b≡1 mod 6`, hence `F_g(b)≡2 mod 3`, and `H,b,F_g(b)` are pairwise coprime (`g|H`, `p>b`).

This changes HUB (1), summed over g, by at most sub-log-power factors: the normalized lower count is still `≥L^{−δ+o(1)}` there, including the loss `(log w)^{−3}`. Its upper bounds on multiplicities and arbitrary deleted sets only discard restrictions. Thus by its §§3–4 we retain `≥X L^−.13` distinct b even after any further `O(X L^−.13)` deletions with fixed constant.

## 9. The second arrow and the pair count

### 9.1. Rough labels at the sign-selection step

We need `n_s=4bs−1` coprime to every old integer in (10). First enforce **no prime through S** on `n_s`. This costs a sieve factor in HUB §5's sign step, but no new signed hypothesis. We give the adaptation because the actual b are not equidistributed on a prescribed small-prime progression.

Use [CORREL](../z131/CORREL.md) §§1,3–5 at `A=B=1` with HUB §5's same Boolean prime-list test (medium set `M′=[L²⁰,exp(L^{1−10⁻⁷})]`, `ρ=.525`, exactly `⌊ρw⌋−K` hits on `P₀∩M′`, none on `P₀∖M′`, K marked bands). Let `W_s=W(n_s)` be its unsigned weight with the large-prime count, `m₀` its independent mean, `χ=(·/p)` and `I_s` the no-prime-through-S indicator. Then

    m₀=L^{−D_τ(.525)−(1−τ)+o(1)} ≥ L^−.1368 eventually,  τ=1−10⁻⁷,
    D_τ(u)=τ−u+u log(u/τ)     (τ local to §9).

In CORREL §3 (3) at distinct `s,u`, multiply each `W` by its `I`. In that proof `mk=u n_s`, `mk+u−s=s n_u=a h`; the prime k and every band prime in a exceed S. Thus put the first avoidance test on `m/u` in α and the second on `h/s` in the coefficient there called γ. These are fixed bounded coefficient restrictions; factors u and s are divided out first. The same class, support and Perron separation apply. This keeps the signed pair error `O(L^−16)` after normalizing by X, with K chosen as there.

For the unsigned analogue condition first on the digits of b through S in the full interval `X<b<2X`. Their full period is `exp(O(S))=X^{o(1)}`. Uniformly in each such progression, CORREL (4) still holds: the primes tested in W exceed S, and `X^{.38+o(1)}` CRT terms with normalized rounding `X^{−1+o(1)}` still suffice. Thus, for uniform b in the interval,

    𝔼(∑_s I_s(W_s−m₀))² + 𝔼(∑_s I_s W_s χ(n_s))² ≪ S m₀,

using `0≤W_s≤6` on the diagonals. By MANY §4 `∑ I_s≫ S/log S` off mass `O(L^−100)`. Here the dimension-one lower sieve on the s dyad up to `S^{1/50}` has level `S^{1/2}`, excluding one class per odd prime not dividing b. Conditional on b at these primes, the remaining independent b-digits through S keep a positive fraction in expectation, and the sum of squared bounded differences is `O(S^{2−1/50})` from `2(S/l+1)` per prime. Transfer using the full period above. Chebyshev now gives `≥2L^{σ−.137}` usable s with negative bit off mass `O((log S)²/(S m₀)+L^−100)≪L^−.133`, as in HUB §5. In row 1 the exponent of `S m₀` is `.27−.136712618…+o(1)=.13328738…+o(1)`. The exception exponent exceeds `.133` and the count exponent exceeds `σ−.137` by just `.00028738…` in the limit, sufficient for the log losses only asymptotically. No exceptional estimate has been conditioned on the first arrow.

### 9.2. Making the disjointness simultaneous

Use the remaining **unweighted** b deletions in HUB §5: no `M′` squares on the labels, `ω(n_s)≤.526w` on the tested labels, full sign rank on at least `L^{σ−.137}` of the good s, `ω_{M′}(b)≤100w`. The rank-failure bound there counts a superset since no `I_s` is needed for it, with the same threshold for the number of failed s. Raise its lower demand on `ω_{M′}(b)` from `.53w` to `.535w`; the cost by the same CRT list estimate is `≤X L^{−D_τ(.535)+o(1)}=o(X L^−.13)` since `D_τ(.535)=.13036358…`, only about `.00036` above `.13`. This is a deletion on b, **not** a change to the rank bound on the larger set.

Also retain `ω(b),ω(F_g(b))≪w` for all g in Γ, at negligible additional cost. Indeed among primes `≤X^{1/(500w)}` count unordered selections of `h=⌈300w⌉` distinct prime factors. For either polynomial the count is `≤X (2w+O(1))^h/h!+X^{.61}` per g by CRT with at most two roots and rounding over products `≤X^{.61}` (more precisely, `X^{.60+o(1)}` terms including the choices of roots). Larger prime factors are deterministically `O(w)` since these polynomials have size `≤X²²`. Summing over `≤2L^.0679` keys is harmless.

For each surviving b choose its earlier data. Every prime of `H b F_g(b)` above S can divide at most one `n_s` because `s≤S`; the smaller primes are already excluded. Delete these `O(w)` multipliers. Now `≫L^{σ−.137}` s remain. As in HUB §5 the signed rank condition supplies at least `2^{.009w}` squarefree correcting products e of `M′` primes of b for which `−4pe` is a unit square at `n_s` (`.535−.526=.009`). Keep `⌊L^.006⌋` different such e with `e≥exp(w^{3/2})`: `.009 log 2>.006` and smaller products use at most `√w/20` out of `≤100w` primes, hence number `L^{o(1)}`.

For each e and s apply (11) with label `N=n_s` and `j_*=⌊.525w⌋` variable primes of `M′` dividing it exactly once. Roughness gives `(6,n_s)=1`, and the roots at other prime powers are unit lifts by Hensel since `(n_s,4pe)=1`. To verify the transfer, repeat [COVER](../z131/COVER.md) §2. For fixed e and product J₀ of the variable primes require `e|b`, `J₀|n_s` with exact first powers, hence `(J₀,es)=1`. Under CRT modulo `eJ₀²` the residues `n_s/l mod l` at `l|J₀` are independent uniform nonzero digits conditional on these requirements. The inverse digits times the fixed signed root changes give precisely the switch law in §8.1; the root off J₀ may be fixed arbitrarily. Thus the exceptional cost per choice is `O(X L^−12/(eJ₀))` plus summable rounding. All products, moduli and counts of choices are `p^{o(1)}` because at most `101w` primes `≤exp(L^τ)` occur. Summing uses `∑1/(eJ₀)≤∏_{l∈M′}(1+1/l)^2≪L²` and `s≤S`. This costs `o(X L^−.13)` b in the full interval, so it can be included in the deletions **before** choosing the histories.

The target length has `λ=X L^−θ/n_s≫L^{−σ−θ}≥L^−.3622`. Avoid each prime `l≥5` of `H b F_g(b)` on c and `F_e(c)`, at most three classes, all primes off the label. Both c and `F_e(c)` are odd; none of the earlier three numbers has factor 3. Finally `(c,F_e(c))=1` because `c<p`, `e|b`, `(c,b)=1`. By (11) this proves (10), even after the stated additional exclusions.

### 9.3. Thinning

In row 2 retain one c for each selected `(b,s,e)`; this gives `≫X L^{−.13+.362−.137+.006}=X L^.101` tuples. Use [HARMONIC](../z131/HARMONIC.md) §§2–3 as in HUB §5 to count pairs. The `O(X L^−20)` exceptional n in HARMONIC (4) cost at most `L·L^.006` tuples each, allowing for the new selection count. At fixed `(c,e)` there are still `L^{o(1)}` choices of large part of n (`F_e(c)≤X²²`); per n there are `L^{o(1)}` s, each determining b with **no multiplicity for the fixed e**. For fixed large part all small parts of n lie in one unit class mod e since `e|b`, and have `ω≤2w`, size `≤X^.1`. Thus triples of distinct small parts cost `≪X L^{12} e^{−4/3}` per e by its (3), whose proof uses no upper range for e beyond the size check above. Summing for `e≥exp(w^{3/2})` with the two `L^{o(1)}` multiplicities discards `O(X L^−20)` tuples. The rest have at most `L^{o(1)}` occurrences per `(c,e)`. The `.101−.10=.001` margin absorbs this loss only asymptotically. This proves the claimed `X L^.10` pair count, not a bound for collisions between different e at one c. ∎

**Remaining gap (Assessment).** The individual (A) comparison is still open here even for one unmarked splitting prime l. The four-per-residue bound gives a sparse exclusion tool at the actual q-root, not the frequency at which that residue is occupied as q varies. The shorter list of hypotheses in §7 still asks for genuine cancellation in the large-discriminant problem. In (10) the guaranteed disjointness is **within** a history. It does not force two histories with the same c to share a key or label, and the final tied divisor is unspecified. No iteration of the two-drop supply or payment follows.

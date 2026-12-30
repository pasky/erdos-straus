# RECIP — fixing p and moving a second prime through the root test

## §0

Result: The signed reciprocal test (SD₀) implies (RL₀) on eligible top-block dyads at the original CROWD/MOMENT scales, without an extra prime. Alternatively, inserting a split prime m confines failures to lists of `Q^{o(1)}` translations mod q on average; (SD) with `|t|≤Q M^−.5` and **no q-root**, plus the other SMOOTH/QUADRATIC inputs (including Dirichlet GRH and Hughes adaptations), would give SMOOTH (1), a fixed-length chain ending at debt `p^{.05+o(1)}`. Neither signed test is proved.

Label: PROVED §1 lift rel. z132 SMOOTH §7 and z129 CHARGE §3; §2 lists; §3 implication (RL) ⇒ (7); §4 implication (SD) ⇒ (RL) on the modified dyads; §6 implication (SD₀) ⇒ (RL₀) on the eligible dyads (CRT, Fourier orthogonality, Erdős–Turán, Gauss sums, §6 also CROWD §4); coherent-model examples rel. PNT and Mertens. **The estimates (RL), (SD), (SD₀), (RL₀) are open.** §4 split band masses CONDITIONAL on Dirichlet GRH (external Lean verification reported, unrefereed). §5 CONDITIONAL on (SD) or (RL) with the other inputs of z132 SMOOTH and QUADRATIC §§0, including Dirichlet GRH, z131 INTERSECT (9) and SIDESTEP (4) via Hughes arXiv:2612.15815v1 proof internals (unrefereed). §6 iteration CONDITIONAL on (SD₀) and the other inputs of MOMENT `a7692376a` §0 Label, clauses for §§3,5,6: low matrix and list transfers, SMOOTH launch, forward and profile bounds with the same GRH and Hughes inputs, and for growing length REFRESH `d1473cfc5` §§1–2,4 excluding the replaced inverse estimates. Assessment for the spectral implications.

Scope: Prescribed sufficiently large p, not varying p or averaging over alternative discriminants. A quantitative first-extra-prime estimate **off explicit lists** on a modified label family. §6 uses the original scales with one eligibility restriction. Both the fixed and growing schedules count strict drops of unpaid minima only. No bound proved on the number of q with the actual translating root on the list. This does not prove (A), (B), an unconditional new descent, or ES. No adoption of any GLN clause or priority claim.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z133/xreview/REVIEW_RECIP_OPUS.md) `032d423a0` on `911640503`: §§1–3 line by line, CRT and toy moments; for F2 see §3 (failure needs many listed primes, not conversely). [B](../../data/z133/xreview/REVIEW_RECIP_OPUSB.md) `262b3fe5a` on `36690c90e`: §0, §4 and §4.1 line by line, moment and Salié replays, §5 interfaces only, not the spacing or determinant proofs. [C](../../data/z133/xreview/REVIEW_RECIP_OPUSC.md) `abdf3c910` on `25faefed9`: §0, §§2–3 fixes, §§4,6 line by line, composite-switch replay; CROWD `f3b1a1c2e` and MOMENT `1caa8dd6e` interfaces only. No verification of the signed estimates, inherited analytic stack or final edits including the anchor clarification and MOMENT re-pin. Same-wave links resolve on integration; pins are authoritative.

Triage: NULL

STATUS delta: none.

**Screens.** F1: replacing p by `a²` with a odd and coprime to the label n would make `−a²g` a nonsquare modulo `n=4bs−1`: its Jacobi symbol is −1 since odd `g|b` gives `(g/n)=1` by reciprocity. Thus all-split supply fails; the list bound itself need not. F2: the literal 4 in this interface gives no numerator-eight output, in particular none at 131,241. F3: no positivity at composite 4545. F4: no ★, López or II₁ lower bound at 409,2521,3361. At primes near squares (`p=a²+j` with small j), the incidence test (RL) still requires `z²≡−4g(a²+j) (q)`; no small-j exclusion or extrapolation is used. B1–6: the free m family grows, and the large counts are of *unpaid* observations; no sign or reciprocity law is asserted to give a tied divisor at p. The new thinning below concerns the auxiliary error, not the last move.

## 1. Size and arithmetic interface

Use [z132 SMOOTH](../z132/SMOOTH.md) §§1–2 and [z132 QUADRATIC](../z132/QUADRATIC.md) §1. Fix the large hard prime p, step i, `L=log p, w=log L, X=p^.05`, squarefree `g|D`, `F_g(c)=c²+4pg`. Set

    T = exp(L exp(−.9 w^.98)),    Y = exp(L exp(−.8 w^.98)).

Add exactly one auxiliary prime `Y<m≤Y²` to each profiled part P, so that the full label is `m P q=4bs−1` with **q still prime**. The m must split for `−pg`. Restrict q to dyads `Q<q≤2Q` with `Q=p^{.05+o(1)}`, and m to dyads `M<m≤2M` intersecting this range. In applications `M Q ≍_r X S/P`, where S is the multiplier dyad. Enlarging the final z132 tests by such dyads must be done before taking a signed expansion. For one or several tags with the **same m**, each allowed progression test now has the form

    m q ≡ v  (K),      E | c,     m q W | F_g(c),     0<c≤2X.          (1)

Indeed `P_a m q≡−1 mod 4Ds_a` and the incoming polynomial marks involve only `m q` through `(P_a m q+1)²+64pf s_a²`. As there, W is the product P or PU for a single tag, or the lcm of the P's for a crowd, not including m. Both `K` and `A=EW` are ≤T by the `O(w^{1.1})` factors of log size `≤L exp(−w^.98)` and smaller bank and multiplier costs. This includes shared primes of U and K. In §§1–3 T is SMOOTH's Z (not the type parameter of its lift); §§4–5 change both T and the medium cutoff together. Since `S<L≤T`, `S→∞`, `P≤T` and `M≤Y²`, one has `Q≥X/(T Y²)` eventually on the application dyads, so `q>T^260,A,2M`. The q range here need **not** respect the lower cutoff `X/Z` of SMOOTH (Q).

Before counting anything, a success in the actual intervals and with the required label identity gives the same lift as SMOOTH §7. Write `a=bs, u=(a/g)c, k=(p+4gu²)/(4a−1)`. It is integral by `4a≡1 (4a−1)` and (1); `k≡3 (4)`, `0<k<p`. Then `x=(p+k)/4=aV`, `(4a−1)V=p+(a/g)c²`, `(V,c)=1`, so the Type II lift has credit `a` paying all of b, and debt c. When `b∈V_{i−1}, c∈V_i`, these are a strict decrease and an unrestricted minimum at k relative to [z129 CHARGE](../z129/CHARGE.md) §3: `x/k≤p^{.05+o(1)}, gu²≤p^{.2+o(1)}, c>1`, so the left sides in its (2) are `≤p^{.70+o(1)}` against `k≥p^{.95−o(1)}`. This does not retain previous credit or require an earlier paid slot. The enlarged observation (1) by itself does not impose all the requirements on b and c.

## 2. Reciprocal list theorem

Write `e_d(x)=exp(2πi x/d)`, bars denoting inverses at the indicated modulus; take the factor at modulus one to be 1. At each q allow **all** `A,K≤T`, any classes y mod A and v mod K. For a translation `z mod q`, count over the indicated m-dyad with `m q≡v (K)`, and over `r²≡−4pg (m)`, the positive c up to `2X` with

    c≡z (q),   c≡y (A),   c≡r (m).

Call this number `N_q(z)`, retaining the implicit parameters. Assume `2X≤q A M`, as automatically holds for (1) since `q A M/X ≫_r S`. For fixed g there are lists `𝔈_q⊂ℤ/q` such that

    ∑_{q prime in dyad} |𝔈_q| ≤ Q exp(O(L exp(−.1 w^.98))) = Q^{1+o(1)},           (2)
    z∉𝔈_q  ⇒  N_q(z) = ∑_{m in test} 2X ρ_g(m)/(q A m) + O(M T^−110).             (3)

Here and below `m in test` includes primality, the indicated range, and the progression; `ρ_g` counts roots. Lists can be simultaneous in all the m-dyads. Their definition needs p only for the size parameters and for the roots at m, **not** for its residue at q. In particular for any fixed ε>0 all but `O(Q^{1−ε/2})` primes of the dyad have `|𝔈_q|≤Q^ε`. At a typical q this reduces a space of q possible translations to a subpower list, but there are just two *actual* translations at a splitting q. For comparison, already Parseval over z at each q gives `|𝔈_q|≤q Y^{−1+o(1)}`: for each choice the square sum is `q∑|b_{qm}|²≤8qM` by distinct reciprocal frequencies in (4), with `O(log² M)` extra for the maximal version below. Union and Markov cost `T^{O(1)} L=Y^{o(1)}`. The higher moment in (2) improves only the q-average; §4 uses its signed expansion rather than (2).

**Proof.** By CRT the phase of a representative divided by `qAm` has exponential at frequency h

    e_q(h z overline{A m}) · e_A(h y overline{q m}) · e_m(h r overline{q A}).      (4)

After summing over r and inserting the m-mask, the last two factors form coefficients `b_{qm}` with `|b_{qm}|≤2`. The only z-dependence is now a reciprocal frequency in m modulo the prime q. This is the finite additive reciprocity step, not an independence assertion on the two roots. We bound large values uniformly even with q-dependent coefficients.

Take frequency `1≤h≤T^260`, half-moment order `k=⌈log Q/log M⌉` (not the direct level of §1), and any initial segment I of the m-dyad. Form the sum of `b_{qm} e_q(h z overline{A m})` on I. Expanding its `2k`-th absolute moment over z forces

    ∑_{j=1}^k 1/m_j − ∑_{j=k+1}^{2k} 1/m_j ≡ 0  (q).                           (5)

Here `q>h,A,2M`. If the rational sum is zero then the two prime multisets agree: clear the product of **distinct** primes and reduce modulo each, using `k<M`. Thus at most `k! (2M)^k` tuples are diagonal. Otherwise the numerator after clearing is nonzero of size `≤2k(2M)^{2k}` and is divisible by only `O(1)` primes of this dyad, since `k log M≤log Q+log M`. Orthogonality thus bounds the summed moment over q and z by

    ≪ Q 4^k [ Q k! (2M)^k + (2M)^{2k} ].                                      (6)

This also works for the **maximum over I**, with a factor `(C log(2M))^{2k}`. Pad the integer interval by zeroes to a power of two, dominate a prefix by the sum of at most `O(log(2M))` binary blocks and use Hölder. At each block size sum the expanded absolute tuple costs over the disjoint blocks before applying the same diagonal and nonzero-numerator bounds: a tuple is charged at most once at that size.

Put z on the list if any prefix sum for any of the stated parameters has absolute value `> M T^−260`. Markov, `M^k≥Q` and a union over `≤T^{265}` parameter choices per m-dyad give (2): the log cost beyond Q is

    O(k(log T + log(2k) + log log(3M))) = O(L exp(−.1 w^.98)).

The `O(L)` choices of M are harmless. This estimate sums over actual prime denominators, not all residues of p.

For (3) the required interval on the circle at m is `(0,δ_m]`, `δ_m=2X/(qAm)≤1`. Round these lengths up and down to multiples of `1/⌈T^115⌉`. They are monotone in m, so this gives `O(T^115)` subintervals of the m-dyad. On each, ordinary Erdős–Turán with the two fixed rounded intervals and cutoff `⌊T^260⌋` costs the number of orientations divided by the cutoff, plus `O(M T^−260 log T)` by taking differences of prefixes. The summed cost is `O(M T^−140)`, and the mesh error `O(M T^−115)` gives (3). ∎

## 3. First-extra-prime transfer

Here is the remaining incidence test, **not proved**:

    #{Q<q≤2Q prime : some z∈𝔈_q satisfies z²≡−4pg (q)}  ≤ Q T^−120.            (RL)

Use the same g and lists as in §2. This first criterion **re-encodes**, not resolves, SMOOTH §8's root-position barrier at discriminant of size `Q^{20+o(1)}`. It would follow for instance from the bound `≪ Q M² T^−1500` for the q-sum over actual roots of the squared modulus of §2's reciprocal sum on any one prefix, uniformly with those parameters: use `O(T^{262})` mesh prefixes as in §4 and pay `T^{265}` for parameters and `O(T^{520})` in Markov. Conversely a discrepancy in (7) exceeding `Q M T^−100` by a sufficiently large factor needs `≫ Q T^−101` q with a listed root, by the accounting below. This is a necessary condition for **failure**; (RL) is not shown necessary for (7), since listed primes could still cancel.

For `W=P,PU` or a crowded lcm, take `y` through the `WΛ(W)` compatible classes mod `A=EW`, `z` through the roots mod q, and m as in (1). Under (RL) the resulting count summed over m,q is

    WΛ(W) ∑_{q,m in test} 2X ρ_g(m)ρ_g(q)/(q E W m) + O(Q M T^−100).           (7)

Indeed `δ_m<1` in this range, so for each y and q even a failed test costs `O(M)` on counting all orientations. There are `≤T` choices of y. This uses the actual root before any model replacement. For the comparison between `PU` and P, keep the same mask on m,q. The main terms in (7) are in ratio `Λ(U)` identically, even for marked primes shared with K. At `Q M≍_r XS/P`, `W≤T`, `K≤T`, the absolute error is `≪X T^−98`, smaller than `exp(−w^.99) X Λ(W)/(E L φ(K) log M)` for nonzero density. This applies to one extra medium prime or the entire allowed product of them. There is no claim of an individual estimate for each m.

For a crowd, at fixed `(c,q)` at most `log F_g(c)/log Y ≪ exp(.8w^.98)` choices of the new m can occur. Thus one may group the tags by the same m before counting high multiplicities; passage from support on `(c,q,m)` to support on c loses only `exp(O(w^.98))` since there are also `O(1)` choices of q. At this stage no analytic statement about forward supply of the modified labels or about a full induction is used.

## 4. A dual sum with no q-root, even without prime detection

One can go further than (2). The following signed estimate (SD) on *smooth moduli* would imply (RL) for all needed dyads at once. There is a genuine shortening of the new index t, not sufficient by itself. There is also a cost: the new modulus is roughly squared, with a special divisor condition. No estimate (SD) is proved.

For this variant shorten the medium range to `η=2w^−.02` in SMOOTH, end its last block at `1−η`, and in §§1–3 take `T=exp(L exp(−1.9 w^.98))`, leaving Y unchanged. This still absorbs all the m-free products `A,K` there. Use only dyads `(M,2M]` contained in `(Y,Y²]` such that

    .80 ≤ {log X/log M} ≤ .84.                                                (8)

There is positive bounded harmonic mass in these dyads: on writing `u=log X/log M`, `d log log M=−du/u`, the continuous subbands cover `.04 log 2+o(1)` in absolute log-log length, by summing over periods. Dyadic boundaries cost `O((log X)/(log Y)²)=o(1)`. For either one splitting sign or two independent splitting signs the prime harmonic estimate on every dyad is the corresponding `1/2` or `1/4` times the full prime harmonic mass to relative `o(1)` by Dirichlet GRH as in SMOOTH §4 (twists of conductor `p^{O(1)}`, lower endpoint Y). This sign statement is only needed for forward supply in §5.

Use only Q satisfying `X/T ≤ MQ ≤ XT`. This contains the dyads of §1 for every fixed length. Since `log T=o(log M)` and `k=⌈log Q/log M⌉`,

    M^.14 ≤ M^k/Q ≤ M^.22,     k log T + k log k = o(log M).                   (9)

Indeed `log Q/log M=log X/log M−1+o(1)`, and `k≪exp(.8w^.98)`. Lists in (RL) now take the union over **just these** M.

**Dual test (SD).** Use §2's `A,K,y,v,h` and any prefix I of one dyad as above. Write ε as k plus signs followed by k minus signs. Sum over ordered `2k` **distinct primes** mⱼ in I, and put

    N = ∏ mⱼ,      H = ∑ εⱼ N/mⱼ.

For that tuple sum over signed divisors `t|H` such that `q=H/t` is in the positive Q-dyad, `mⱼ q≡v (K)` for every j, and `q` has no prime divisor `≤Z_s=X^{1/w²}`. An alternative test is to require q prime instead of rough. Finally ξ runs modulo AN through `ξ≡y (A), ξ²≡−4pg (N)`. For some fixed `δ>0`, ask for

    Re ∑_{tuples} ∑_t q ∑_ξ e_{A N}(h t ξ)  ≪ Q M^{2k−δ}.                      (SD)

Uniform constants are meant for the dyads above and all the indicated tests at a prescribed prime. No lower bound is requested. The real part is actually redundant by interchanging the halves. Every summand has

    0<|t| ≤ 2k (2M)^{2k}/(MQ) ≤ Q M^−.5,      (t,N)=1.                        (10)

Indeed `H≡εⱼ N/mⱼ ≠0 mod mⱼ`, and (9) absorbs `2k 4^k`. Even `|ht|≪Q M^−.49`. There is **no** test of splitting or location of a root at q. The bound without saving, `Q M^{2k+o(1)}`, follows term by term: H has size at most `Q^{O(1)}`, hence at most `O(w²)` prime factors above `Z_s` with multiplicity; each q is a product of some of these. In particular there are at most `exp(O(w²))` possible q, not `Q/M^.5` free t-values.

**Proof of sufficiency.** Take the nonnegative moment of §2 on this I, summed over all z mod q and **all** the indicated rough q (or just primes in the alternative test). They are units at all m and at `A,h`. The rational diagonals cost at most `O(Q²4^k k! (2M)^k) ≤ Q M^{2k−.14+o(1)}`. On any non-diagonal (5), q divides the nonzero cleared numerator; the same rough-divisor estimate as in (10) applies. Thus tuples with any repeated prime cost `≤Q M^{2k−1+o(1)}`, by choosing the repeated positions and paying `4^k` for orientations.

On distinct tuples (5) says exactly `H=tq`. Multiplying the last two factors in (4) with signs ε, the exponent at A becomes `h y t overline N` mod A because `∑ εⱼ overline{mⱼ}≡H overline N`. At mⱼ it becomes `h rⱼ t overline{A(N/mⱼ)}` since `t q≡εⱼ N/mⱼ`. These are precisely the CRT projections in `e_{A N}(h t ξ)` with `ξ≡rⱼ (mⱼ)`. Orthogonality in z has contributed q. Hence the remaining moment is **exactly** the sum in (SD).

For some `δ′>0` this bounds the moment by `O(Q M^{2k−δ′})`. It suffices to bound it at `O(T^{262})` prefixes for each choice of parameters, on a mesh of `⌈M/T^{262}⌉` integers in I. At a listed z there is a mesh prefix with size `≥M T^−260/2`, since the coefficients are bounded by 2. Thus for all these dyads together the total list size over **prime q** is at most

    ≪ Q M_min^{−δ′/2} ≪ Q T^−120,

where `M_min≥Y` is the smallest included M: the Markov and union costs `O(L) T^{530}(2T^260)^{2k}` per dyad are `M^{o(1)}` by (9). This proves (RL) for this selection of M even if every listed translation is a true root. ∎

### 4.1 Salié form and the scale of the missing estimate

The inner sum in (SD) is

    e_A(h t y overline N) · τ_N/N · ∑_{d mod N}* χ_N(d) e_N(4pg d − β² overline{4d}),
    β ≡ h t overline A (N),     χ_N=(·/N),     τ_N=∑_{x mod N} e_N(x²).             (11)

Indeed impose `r²+4pg≡0 (N)` by additive orthogonality and complete the square. Nonunit d vanish since β is a unit; CRT and the odd-prime Gauss identity give the displayed factor (`|τ_N|=√N`). This is the finite metaplectic Kloosterman kernel. It is not a trace formula for the outer weight. Already at `A=1` the square-product scale of the Bessel argument, up to constants, is

    √(pg) h |t|/N = √(pg) h |∑ εⱼ/mⱼ| /q ≤ 2k √(pg) h/(M Q).

Thus (10) shortens the reciprocal index, but the upper scale available without more cancellation is still `Q^{9+o(1)}`. This re-encodes SMOOTH §8's root-position barrier rather than reducing it to a known or standard conjecture: for `A=1` the original roots modulo `qm` give real parts up to sign of Heegner points of discriminant `−16pg` at height `2√(pg)/(qm)=p^{.45+o(1)}`. Moreover the prime factors of N carry the signed reciprocal condition `H=t q`; this is not a smooth test solely of N, or of t and N. Taking the absolute local Salié bound `≤2^{2k}` after normalization gives just the no-saving estimate following (10). In particular the last conjunct of `ramanujan_selberg` at [GLN Challenge.lean:37630–32](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632) and the standard and pair RH clauses at lines 37634–37 are not estimates of this weighted sum. I have no bridge via Kuznetsov, a functional equation or GLN. Compare [z132 GLN](../z132/GLN.md) §3 and [POINTWISE_TYPEII_SPECTRAL](../../POINTWISE_TYPEII_SPECTRAL.md) §4; the latter's shell concerns actual payment and is a separate problem.

**Why a generic bound for arbitrary pairs of local roots won't do (PROVED rel. PNT).** Put the two artificial roots `±1` on all `B≫M/log M` primes of the dyad. Take `I` the dyad, `A=K=h=1`. At every prime q the z=1 term of the moment has inner sum

    ∑_{m prime in dyad} e(1/(qm)) (1+e_m(−2 overline q)).

The second part, ignoring the factor `1+O(1/(QM))` in front, has square sum `≪ Q B + B² (Q/M² + M²)` over all integers q in the dyad, extending each term by zero at nonunits. Indeed on a full period at distinct m,m′ the off-diagonal sum is 1 by the two Ramanujan sums, with remainder `O(M²)`. Thus on `≫Q/log Q` primes the whole inner sum has absolute value `≥B/2`. This single translation contributes `≥ Q M^{2k−o(1)}` to the moment by (9); both discarded parts are negligible. Consequently (SD) fails in this coherent model, even using rough q. The proof also works retaining only the actual split primes if their count is `≫M/log M` (here relative to Dirichlet GRH). It is not an example at the actual roots. At the actual signs any *one* given small rational `a/b`, with `|a|,|b|≤p`, `b≠0`, is a root at only `O(L/log M)` m by the size of `a²+4pg b²>0`. That eliminates the displayed resonance, not arbitrary additive correlations.

## 5. Handoff to a fixed-length chain

**Conditional implication.** Use SMOOTH §1's theorem with its banks, quantifiers (any fixed length `r≥3`, onset not evaluated) and conclusion, but replace (Q) by (SD) of §4 for each needed `g|D` at p. The other analytic inputs of SMOOTH §0 and QUADRATIC §0 are still assumed, including their adaptations of Hughes' unrefereed arguments. The same chain follows. In fact (RL) for this selection of M suffices. Here are the changes to the earlier proofs; this is a deduction relative to those inputs, not an independent verification. Below h denotes block width, not frequency. The signed numerator H of §4 is neither the first debt nor the count `H(W)` of QUADRATIC. Reserve m for the anchor; write `m_det` for SIDESTEP's short variable.

1. **Launch and quotas.** Use `η=2w^−.02` and the resulting block width `h=(1−η)/⌈w^.1⌉` throughout. The launch uses no anchor. In [MESH](../z131/MESH.md) §§2–5 the harmonic sum in the last display of §2 now has log `(1−η)w+O(w^.4)`: identical per-block estimates since `hw∼w^.9` and all products have only decreased upper limits. Thus the loss in its (1) is `2w^.98+O(w^.4)`. Its profile and near-subset proofs use the actual block width, with `nh=O(1)` in the latter (`n=⌈w^.1⌉`). The argument of SMOOTH §2 gives its (2) at launch unchanged, since `I−Δ=O(w^−.02)` and `α₁=.98`. The matrix proof of SMOOTH §3 likewise uses the actual h, and `η=o(δ_i)` still holds in QUADRATIC (4). The old lower limit in SMOOTH (5) is **not** used for P: every step `i≥2` carries an anchor and uses **mP** for the short factor before dilation. `J∼w`, `S=L^{log 2+o(1)}`, all bank and slack comparisons (4) of SMOOTH are unchanged.

2. **Forward test (anchor correction after review B, R1).** Delete SIDESTEP §1's upper-subinterval requirement on **both** the s and u sides of its §7. Here the medium ceiling is exactly `exp(L exp(−2w^.98))`, so no medium prime can strictly exceed that cutoff. Neither SMOOTH §4's last-block justification nor SIDESTEP §2's upper-subinterval mass or miss estimate applies. Replace the test in each label by **exactly one** prime m from the dyads (8), occurring to exponent one and split for the label's own `−pg`. Distinct shifts s and u in fact cannot share an anchor, as any common prime divisor of `4bs−1` and `4bu−1` divides `u−s`, and `0<|u−s|<Y`. On `(S,Z_s]` allow only the prescribed medium hits, band hits **and this anchor**; require no other hits and keep the original small-prime test through S. Remove m along with P before forming q. Indeed `L exp(−2w^.98)<log Y≤log m≤2 log Y<log Z_s=.05L/w²` eventually. Impose QUADRATIC's `ω(s)≤w^.7`. The added factor in the single and intersection means of SMOOTH (9), relative to no hit, is the sum of `1/m` over allowed split anchors, bounded above and below by positive constants by §4. The extra omitted top range costs `O(w^.98)` in the log. The unsigned two-label comparisons and equal-s diagonal use the same bounds: each new prime is above the medium range, with distinct label classes, and the additional relative collision cost is `O(∑_{l≥Y}1/l²)`. In the CRT transfer the extra test is on primes already through `Z_s`, so even its prime squares fit the original truncation. For split m, the extra sign requirement leaves the Jacobi check on q unchanged.

   For the distinct-s signed comparison (10) of SMOOTH, at shifts `s,u` and **fixed** `g,g′|D`, use [SIDESTEP](../z131/SIDESTEP.md) §§5–7 with `4suD` as in SMOOTH §4. On the first side `m_det=u m P` and the long variable is `q=n_s/(m P)`, now `Z_s`-rough. Thus `m_det q=u n_s`, and the anchor alone supplies the length floor. Its short dyad lies in `[exp(L exp(−3w^.98)),exp(L exp(−.5w^.98))]` since `Y<m≤Y²`, `log P≪w L exp(−2w^.98)` and `u≤L`. The complete split and shape requirements for `mP` are in the coefficient on that short variable. On the shifted side `m_det q+u−s=s n_u=a′ h′` with `a′` the band product. Require `s|h′`, no band primes in `h′/s`, the prescribed medium part and exactly one anchor m′ there, with no other factors through `Z_s`. These factors and the remaining rough cofactor are read **uniquely from `h′/s`**. Put also the anchor's sign test there, in `γ(h′)`; the correction `g′` is fixed in this application. No register has to observe factors above the old medium cutoff and there is no arbitrary dependence of γ on the current F-profile. This is not SIDESTEP's Anchor convention with a factor above the sieve cutoff. The old ordinary marks are a subset of those allowed in [INTERSECT](../z131/INTERSECT.md) §6 (9). Hence no new range in that input or SIDESTEP (4) is needed. The separation, dyad counts, class counts and `O(w²)` bound on the prime weight are as in SMOOTH §4.

   Consequently SMOOTH (7)–(8) follow before spacing by the same variance argument. For spacing use QUADRATIC §2's alternative handoff: at fixed m replace every q-digit at a medium prime of P by m times that digit, still uniform over units under the reference law. The signs at m and q affect the translate, allowed to be arbitrary. The arc length is still `≍_r exp(σ_i) 2^{-J}`. In its exceptional estimate via Brun–Titchmarsh one sums `O_r(L^−20 XS/(m P L))` over m as well, costing `∑1/m=O(1)` by Mertens. This handles actual arrivals without (RL). A toy arithmetic check used `s=2,u=3`, band primes 11,13 respectively, distinct medium choices from `17,19,23,29` and distinct anchors from `47,53,59,61`, cutoff 67. For each of 144 ordered assignments, solve `4bs≡1 (11·medium·anchor)`, `4bu≡1 (13·medium′·anchor′)` by CRT and try the first 200 positive period shifts of the least representative until both quotients are 67-rough. All 144 succeeded and recovered both lists and the displayed determinant identity despite no medium prime above 29. This checks only the extraction, not signs, primality, mass or the analytic estimates.

3. **Inverse bounds.** For one or n fixed tags `(P_a,s_a)`, always grouping by a **common m** and a common q, let the analogue of `H(W)` be summed over the anchor dyads (8) and, for each such dyad, all the `O_r(1)` q-dyads meeting the windows at that M. Take unions of complete rectangles with no repetitions; comparability of P's is imposed first, and these rectangles are kept identical for P and PU. In QUADRATIC §3's positive class expansion the tested digit is now `m q`. The polynomial in that digit and the unit-class weights `1/φ(K)` are unchanged. In particular there is no m in the resultants. Apply (7) on each rectangle. Its main term summed over the rectangles is

       ≪_r X Λ(W)/(E L φ(K)).

   Indeed, at each fixed m, use Brun–Titchmarsh at q in the unit class `v/m`, `ρ_g(q)≤2`, `K≤T=Q^{o(1)}`, and then sum `2/m` over m. The errors in (7) cost in total `≪_r L X T^−98`. This is less than `exp(−2w^.99) X Λ(W)/(E L φ(K))` when `Λ(W)>0`, as `E W,K≤T`; zero density is exact. Thus the **pooled** form of (A) follows by cancellation of the main terms and the pooled upper bound of (B) follows even without its permitted exponential loss. These are counts of all observations, not conditional counts among earlier arrivals.

4. **Summing and supporting.** The single-label centered moment in QUADRATIC §4 operates on these pooled sums; all coefficients in it depend only on the m-free tags and the marked digits. The new anchor is outside the profile. Thus its (5) discards the same nonregular mass. For QUADRATIC §5 apply (6) to `𝒦(c,q,m)` with the sum over `c,q,m`, using the orders of n **distinct m-free tags within the group**. The weight depends on their m-free union. This union still divides `F_g(c)`, and its prime-profile bound, matrix count, `P_a≡P_1 mod D` and multiplier-lcm costs in (7) there are unchanged. The entire sum over m has been paid for in step 3. Apply the diagonal count or Hölder as in QUADRATIC §6 on support `(c,q,m)`; converting to c costs `exp(O(w^.98))` by §3 above, absorbed in `exp(O(w^{α_i}))` at every `i≥2`. Thus the iteration invariant (2) of SMOOTH holds and the lifts are exactly those in §1. The last debt is still `p^{.05+o(1)}`. ∎

**Limit.** The unknown (SD) asks only for a power of the short scale M, not a power of Q. But the new ordered tuple has growing length, and the reciprocal divisibility is essential to the identity. Neither a count of the splitting primes nor the actual shortness of t in (10) proves cancellation. The signed dual average still needs more than pointwise absolute bounds for the kernels (11).

## 6. Alternative: a pivot inside the original top block

This version uses [CROWD](CROWD.md) `f3b1a1c2e` §§2–4 and [MOMENT](MOMENT.md) `a7692376a` §§5–6 at their interfaces. Its revised §5 Hölder step uses the support of selected pairs, once per pair, with selected multiplicity `K_sel≤K`; the upper bounds below retain the full K on that support. The **signed switch** also works for their composite translating modulus. It costs a minor eligibility restriction in the forward choice, **not** an additional prime. This is a separate conditional route; (SD) of §4 with its original prime or rough q is not being applied to composite d.

Use the original `η=w^−.02`, the high suffix of CROWD §2 with `P=H B`, `Z=exp(L exp(−8w^.98))` as there. Here Z is MOMENT §6's `Z₀`, not the sieve cutoff `Z_s` above; U is a prime dyad length, not MOMENT's extra low product. H now denotes the high part, not the signed numerator. On every noninitial label require at least one last-block prime in a full last-block dyad `(U,2U]` with

    .80 ≤ {log X/log U} ≤ .84.                                                (12)

Call such primes eligible, and choose ℓ the **largest eligible** one in H. Write `d=q H/ℓ`, with `D₀<d≤2D₀` a dyad as there. Over all needed dyad pairs `X/Z≤U D₀≤X Z`: the low parts and `X/X_{i−1}` cost `Z^{o(1)}`. Both `k=⌈log D₀/log U⌉` and `Z` therefore satisfy (9) with `(M,Q,T)` replaced by `(U,D₀,Z)`, since `log U≥L exp(−2w^.98)` eventually. In this section I is any prefix of this ℓ-dyad, restricted to the allowed last-block primes.

**Composite dual test (SD₀).** For fixed step and g, use `A,K≤Z`, `y mod A, v mod K`, `1≤j≤Z^260`. Run over `2k` **distinct primes** ℓᵢ in I. Set `N=∏ℓᵢ, H_* = ∑ εᵢ N/ℓᵢ` with signs as in §4. Use signed divisors `t|j H_*` with

    d=j H_*/t ∈ (D₀,2D₀],    (d,A K N)=1,    dℓᵢ≡v (K) for every i.

Use the full candidate carrier set of CROWD §4 for d: any giant prime in `[p^.049,p^.051]` times any high product with one fewer last-block prime, in the indicated d-dyad before testing splitting, any translating root, or largest eligibility. Extra carriers are harmless because their moments over z are nonnegative. As in §4, ξ runs modulo AN through `ξ≡y (A), ξ²≡−4pg (N)`. Ask for a fixed positive δ and the uniform bound

    Re ∑_{tuples} ∑_t d ∑_ξ e_{A N}(t ξ) ≪ D₀ U^{2k−δ}.                        (SD₀)

Again `(t,N)=1`, `0<|t|≤D₀ U^−.49`, and no root at d occurs. The coherent `±1` obstruction in §4.1 applies here too, with `j=A=K=1`, `z=1` and I the whole eligible dyad (the medium omissions discard only `O(L³)` primes there). Over the prospective carriers before splitting, the number of d is `≥D₀ U^{−o(1)}`. Indeed the harmonic mass of allowed high products with one fewer last-block prime is `≥exp(−O(w log w))` by Mertens and the block factorials (each block has mass `≍hw`, repetitions negligible). For each product, the giant prime in the corresponding dyad gives the remaining density `≫1/L` by PNT, and the factorization is unique. The all-integer square-sum argument of §4.1 with `Q,M` replaced by `D₀,U` loses only `O(D₀ U^{−1+o(1)})` exceptional d; skipping `ℓ|d` costs `O(w)` terms per d. Thus arbitrary root assignments cannot satisfy this saving in general.

**Eligible lists.** In this section (RL₀) refers only to the lists `𝔈_d` of CROWD §4 restricted to the eligible ℓ-dyads (12) in the indicated `D₀ U` range, taking the union over those dyads and their tests. Keep all prefixes, controlling them by mesh prefixes of spacing `⌈U/Z^262⌉` and the factor-two threshold allowance of §4. CROWD (6) and its (7) for eligible tests hold unchanged, since the parameter family only shrank. The implication (SD₀) ⇒ (RL₀) is for these lists, not the all-last-block lists. Indeed expand the moment of §2 on the d-residue space as in CROWD §4 with frequency j. The orthogonality condition on distinct tuples is `d|j H_*`, not necessarily `d|H_*`. Using `t d=j H_*` in the projections of §4 gives exactly the new kernel, **without** an extra j. For every nonzero cleared numerator the number of possible d is `≤exp(O(w²))`: its product with j has `O(L)` prime factors and d uses only `O(w)` of them. Thus the rational diagonal and repeated-prime bounds of §4 still hold, as does the Markov argument giving (RL₀). For the latter use a mesh in each eligible dyad, so all prefixes including any imposed by the largest-eligible rule are covered. This argument does not assert (RL₀) outside the eligible dyads and indicated D₀ ranges.

**Forward and inverse interfaces (conditional).** Either schedule in MOMENT §0 can use this additional test, subject to all its §6 inputs other than (RL₀):

* The eligible dyads have asymptotically `.04` of the last-block harmonic mass, before splitting and up to relative `o(1)` also after the split restriction. In the proof of (8) the endpoints of the u-range now have ratio `exp(hw)` in the block notation, and integrating on full unit periods still has error `O(1/u_min)`. Rounding to dyads costs `O((log X)/(log U_min)²)=o(1)`; the low bands are disjoint, the other omissions cost negligible reciprocal mass, and Dirichlet GRH gives the same split comparison. Drawing j primes (`j=⌊hw(1+δ_i)⌋` here, not the frequency) under those split weights misses all eligible ones with probability `≤exp(−Ω(w^.9))`, also after conditioning distinct since that event has probability `1−o(1)`. Insert eligibility **in** the single-label forward means, not as a deletion charged to an unweighted incoming set. It changes their lower bounds by `1+o(1)`. In the centered forward second moments keep eligibility in **both** the pair term and the product of means; the `exp(−Ω(w^.9))` miss bound alone is not a sufficient variance error. Only uncentered intersection upper bounds may drop the restriction. The unsigned product comparisons of SMOOTH §4 transfer this same restriction on the hit lists, and the distinct-shift signed comparison sees it in the first short coefficient and the shifted `γ(h′)` respectively (fixed corrections, as in §5 here). It is a property of the medium prime list alone. Thus the forward variance and spacing errors remain as in that proof and [REFRESH](REFRESH.md) `d1473cfc5` §4. The launch needs no eligibility test.
* In the upper-count records retain the eligibility restriction throughout. For fixed d the additional cut on ℓ is a lower bound from the other eligible primes in d; the m-window of CROWD (2) is another interval. Thus after dyadic subdivision, differences of prefixes give the inner calculation of MOMENT §6.1 and CROWD §4. Reconstruction `q H=dℓ` is unique, including for the signed expansion: the same H restriction applies before and after each extra low-prime test. The upper sums over H can then drop the restriction. The low-prefix matrix and support arguments of MOMENT §6.2 have no other dependence on the choice of ℓ. This proves the claimed handoff with (SD₀); in particular the lift and minima interpretations are those of MOMENT §1. No proof of the required saving at any of the schedules. ∎

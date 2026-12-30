# BARY — cancellation on an arithmetic progression of root frequencies

## §0

Result: At a prescribed hard prime, (2) bounds an individual frequency packet in the actual-root comparisons, including [ONETAG](ONETAG.md)'s high-order strip. Its length there exceeds the original `2^{ω(P)}` orientations but is far below the Fourier width `1/D_q≍(X₋/X_i) U·2^J exp(−σ)`: the extra signs buy `2^{ω(U)}`, not U. Separately, restricted ψ-weighted (A) at saving `exp(−ω(k₁ log w))` plus ψ-weighted CROWD (B₀) on `(K,W)=1` classes implies (PT). The weaker saving uses ONETAG §7.1's slack, **not** (2). Given (2) and the tail bound, erasing packets in (R1),(Rn) is equivalent up to constants to the corresponding unerased restricted (A),(B) tests. It does not weaken the hypotheses of §§4–5.

Label: **PROVED** (2), the §2.1 identities, tail and equivalences, and §3 relative to CRT, Fourier analysis, Sperner, Brun–Titchmarsh (BT) and the block quotas and cutoffs of MOMENT §§1,6, CROWD §2 and SMOOTH (5). (R1),(Rn) in §2.1 are **open hypotheses**. The passage to [MOMENT](MOMENT.md)'s positive test (PT) in §§4–5 is **CONDITIONAL** on (Aψ),(B₀ψ) there, also open. It uses [QUADRATIC](../z132/QUADRATIC.md) §§2–5, [SMOOTH](../z132/SMOOTH.md) §§2–3,6, [ONETAG](ONETAG.md) §§2–5,7, [CROWD](CROWD.md) §§2–3,6 and [MOMENT](MOMENT.md) §§3,5–6,8 at their indicated interfaces, including the GRH and elementary inputs in those notes. The further descent implication has the same forward dependencies as MOMENT §0, including Dirichlet GRH (external Lean verification reported, unrefereed), Hughes v1 internals as adapted in z131 INTERSECT (9) and SIDESTEP (4), and, for the growing version, REFRESH on its stated inputs. No re-audit of those inputs here. Pins: base `64dabdfcc`, MOMENT `2feab59b6`, CROWD `2c6526d7b`, ONETAG `dcb546e53`, [REFRESH](REFRESH.md) `d1473cfc5`. Same-wave links on integration.

Scope: Individual packets only; no improvement to full (A),(B), no proof of (HC), (PT), or the last divisor. Neither an unconditional new chain nor payment, ES, effective onset or a priority claim.

Review: Internal cross-lab Opus [ACCEPT-WITH-FIXES](../../data/z133/xreview/REVIEW_BARY_OPUS.md) `a6626e5de` on `7545b2315`. Line-by-line §1 arithmetic, §§2–3 including the inhomogeneous moment, §§4–5 contamination, polynomial, crowd and charging arguments at the cited interfaces, and scale checks for both schedules. Small-grid FFT Monte Carlo for scaling only, not the asymptotic constant or actual-root tests. No reproof of the inherited grid, positive expansion, separation, matrix, profile, supply or GRH/Hughes/REFRESH inputs; no priority check. Post-review edits (including explicit equivalences and stating the direct hypotheses) not re-audited.

Triage: NULL (packet estimate and conditional comparison).

STATUS delta: none.

## 1. Arithmetic interface and screens

Fix a sufficiently large prime `p mod 840 ∈ {1,121,169,289,361,529}`. Write k and d locally in this section only for the level and the lift gcd (in §3 they are a matrix rank and codimension). At a direct level `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize debt over `T∈{1,p}`, `G|x`, positive `u₀` with `k|T+4Gu₀²`, credit `Gd`, debt `u₀/d`, `d=(u₀,x/G)`. Use [MOMENT](MOMENT.md) §1's actual input and windows, before any enlargements. For `i≥2` take an offer `b∈V_{i−1}`, `D|b`, `g|D` squarefree, `A₀=bs`, `Pq=4A₀−1` with q the giant prime. If `c∈V_i`, `E|c`, `Pq|F_g(c)=c²+4pg`, put

    T=p,    G=g,    u₀=(A₀/g)c,    k=(p+4gu₀²)/(4A₀−1).

Multiplication by `4g` modulo `4A₀−1` proves integrality. Then `x=A₀V`, `(4A₀−1)V=p+(A₀/g)c²`, `(V,c)=1` since `c<p`. Hence `d=A₀/g`: credit `bs` covers b, debt `c<b`. As in SMOOTH §7, `k≡3 (4)`, `p^{.95−o(1)}≤k<p`, `x/k≤p^{.05+o(1)}`, `gu₀²≤p^{.2+o(1)}`, `1<c≤p^{.05+o(1)}`. Both left sides in [CHARGE](../z129/CHARGE.md) §3 (2) are `≤p^{.7+o(1)}`. This is an unrestricted minimum **at k**. Earlier slots and credit can be released; the offer is fixed before choosing c.

F1: at an odd unit square there is no split launch prime in class 3 mod 4 for the negative discriminant. F2: the literal 4 and label `4bs−1` give no inference at `8/131,8/241`. F3: primality in the gcd and the sign supply; no claim at 105,4545. F4: neither ★, López nor II₁ is predicted at 409,2521,3361. Also near squares p never varies. Power counts concern **unpaid** states, not ES. The new ingredient for this intermediate problem is an inhomogeneous modular moment for **modulated** sign grids, even in very thin arcs. No B2 conclusion.

## 2. The actual tests and a packet bound

Write `L=log p`, `w=log L`, `X=p^.05`. Use either schedule in MOMENT §1, `X₋=X_{i−1}`, `X_i` the landing scale, `J∼w` medium primes per P, `S=2^J exp(−σ)/E`, `S/2<s≤S`, `ω(s)≤w^.7`, `X/X_i=L^{o(1)}`. Write `n=⌈w^.1⌉`, `h=(1−w^−.02)/n` for the block width. All P have the same quotas, including one prime apiece from the `⌈w^.3⌉` bands. Use `ρ_g(a)=#{r mod a:F_g(r)≡0 (a)}`, `Λ(a)=ρ_g(a)/a` for squarefree a. Take a fixed nonnegative smooth `ψ≤1` supported in `(1,2)` equal to 1 on `[4/3,5/3]`.

On one dyad `Q<q≤2Q`, `Q≍X₋ S/P`, q **prime**, use one unit progression `q≡v (K)`. Define

    H(A) = ∑_q ∑_{E|c, qA|F_g(c)} ψ(c/X_i),
    M(A) = X_i Λ(A)/(E L φ(K)).

Here A is squarefree, split, prime to `E K`, and consists of medium and band primes. If nonsplit the count vanishes. The K's are the positive incoming-mark classes of QUADRATIC §3 or CROWD (4) below. Always `AK=p^{o(1)}`, `Q=p^{.05+o(1)}`. In particular **every prime of A** exceeds `L^{10⁹}` eventually. We use these cases:

* **One.** `A=P U`, U a product of distinct medium primes off `P K`, P a single tag part. Take

      b₀≤ω(U)≤b₀+2k₁,
      b₀=⌊w^.99⌋,  k₁=⌊w^{(α_{i−1}+3α_i)/4}⌋      (SMOOTH),
      b₀=⌊w^.985⌋, k₁=⌊T_i/√τ⌋                       (REFRESH),
      R=b₀/log w.

  These are ONETAG §7's orders; `T_i=wδ_i²`, `τ=log log w` in REFRESH. Omit from the **extra** primes only the top `⌈4b₀/(hw)⌉` blocks. This costs `O(b₀)=o(wδ_i)` in the mean, not a change to P or any label. Here `K` includes `4Ds` and any allowed incoming marks at b in QUADRATIC §3 (thus `(K,P)=1`).
* **Many.** Use CROWD §§2–3's n distinct tags in one cell. Write `P_j=H₀ B_j`, `H₀` common high part, `W=lcm B_j`, `A=H₀ W`; B includes the band factors. H₀ uses the top `⌈9w^.98/(hw)⌉` blocks. Keep the union quota bound of CROWD (B₀), in particular at most `100w` low medium union primes. At fixed H₀ impose CROWD (4)'s progression on `qH₀` as one on q; require `(K,W)=1`. Take `R=w^.97`. Here `Q≍X₋ S/P_j` for all tags. These are **not** arbitrary n-tag tests without a common high part. The Many case of (2) is not used in the chain.

Set `v_A=ω(A)`, `D_q=X_i/(E q A)`, `D₀=X_i/(2E Q A)`, `F=⌈L^100 D₀^−2⌉`. For `e(x)=exp(2πi x)` put

    B_q(t) = (qA Λ(qA))^−1 ∑_{0≤z<qA : qA|F_g(Ez)} e(t z/(qA)),
    a_q(t) = ∫ ψ(x) e(−t D_q x) dx.

Only use `B_q` on split q. For a finite set of signed frequencies define

    Pkt(𝒥) = ∑_{q split} ρ_g(qA) D_q ∑_{t∈𝒥} a_q(t) B_q(t).              (1)

**Packet theorem.** A packet 𝒥 is **any subset** of an arithmetic progression of length at most

    N_pkt = ⌊2^{v_A} exp(−R)⌋

and step coprime to A, inside `0<|t|≤F` (only the subset must lie inside). Fix 𝒥 before q varies. For some absolute `c₀>0`,

    ∑_{q split} ρ_g(qA) D_q |∑_{t∈𝒥} b_t a_q(t) B_q(t)|
       ≪ M(A) exp(−c₀ R),                                         (2)

for **arbitrary fixed** complex `|b_t|≤1`. Thus cancellation inside one packet suffices; no cancellation between q's is used. Even taking a maximum over `≤exp(w)` preassigned packets and weights inside the q sum works, decreasing `c₀` if necessary, **if** every retained frequency is nonzero modulo at least `v_A/2` primes of A. At One this deletes a packet of length `≥2^J exp((log 2−o(1))b₀)` with `c₀ R≫k₁ log w` (ratio tends to infinity). This is a relative saving on the scale of the thinnest tested main term, irrespective of how small `D_q` is. There is also a first-extra-prime version: take `ω(U)=1` below the same top cutoff with `R=b₀/log w`. It does not settle even that full comparison.

For clarity, `B_q` averages **actual** roots. In terms of the high carrier `d_car=qH₀/ℓ` of MOMENT §7 this includes the uniform probability on its actual roots; no list avoidance is required for (2). The proof even permits fixing one q-root arbitrarily for each q instead of averaging the two. Uniformity here is after summation over the other root signs, not in an individual A-root.

### 2.1. Erasure is equivalent to the unerased tests

Poisson summation in `c/E` on each root class gives H(A) as (1) with all frequencies, including zero. The tail `|t|>F` is `≪L^−100 M(A)` even by summing absolute values, since `|a_q(t)|≪(1+D_q|t|)^−4`, `D₀≤D_q≤2D₀<1` eventually and BT gives `∑ρ_g(qA)D_q≪M(A)`. In One the entire subseries `U|t` is **exactly** `Λ(U) H(P)`: project onto the roots modulo qP, each with `ρ_g(U)` lifts, and replace t by `U t′`. This is a comparison to the empirical base at the *same* q. In Many the zero term is `≪M(A)`.

In each comparison erase the two packets `0<|t|≤N_pkt` and optionally `≤exp(c₀ R/4)` further fixed packets. Intersect each with the frequencies being tested and make them disjoint by subtraction. The erased parts cost `≪M(A)exp(−3c₀ R/4)` by (2). Consider the **open** hypotheses:

    One:  |Pkt({0<|t|≤F, U∤t} minus erased)| ≤ M(A) exp(−c₀ R/2),  (R1)
    Many: Re Pkt({0<|t|≤F} minus erased) ≤ M(A) exp(w^1.05).       (Rn)

By the identities, (2) and the tail bound, **in both directions**, up to a constant factor on the right, these are equivalent respectively to

    |H(PU)−Λ(U)H(P)| ≪ M(PU) exp(−c₀ R/2),
    H(H₀ W) ≪ M(H₀ W) exp(w^1.05).

Indeed the first difference from the packet expression is `o(M(PU)exp(−c₀ R/2))`; the second is `O(M(H₀ W))`, including the zero mode. Allowing some erasure for each test instead of every erasure makes no difference at these scales. The first is a ψ-weighted QUADRATIC (A) comparison restricted to the high-order ONETAG strip, off PK and below the extra-prime cutoff, at a weaker saving; the second is the ψ-weighted QUADRATIC (B) bound for common-H₀ cells with `(K,W)=1`. Neither comparison is proved, even the first-extra-prime analogue of the first. In (R1) one can equally ask for **some** saving `exp(−ω(k₁ log w))` on either side: the erasure and tail errors themselves have this saving. Thus (2) does no work in the conditional transfer below. `F/N_pkt` can exceed every fixed power of L.

## 3. Proof of the packet theorem

Here is the size check on the active signs. In One, the log of any extra prime is `≤L exp(−w^.98−4b₀)` by the block coordinates. Also `D₀^−1≪L² U` eventually. All primes in the top `⌈2b₀/(hw)⌉` blocks of P exceed F: their logs are `≥L exp(−w^.98−2b₀−hw)`, and `hw=o(b₀)`. There are `≥b₀` such primes. In Many the low factors have logs `≤L exp(−10w^.98)` and `D₀^−1≪L² W`. The top `⌈2w^.98/(hw)⌉` blocks of H₀ therefore have `≥w^.98` primes above F eventually. Thus every frequency has at least `b₀` or `w^.98` nonzero prime coordinates respectively. In either case `w/2≤v_A≤102w`, and the active lower bound divided by R tends to infinity.

By CRT, for fixed q-root and any t the phase average is a translate of the product sign grid

    2^−v ∑_{ε∈{−1,1}^v} e(t ε·x),         v=v_A,
    x_r = [z_r (E q (A/r))^−1]_r / r,       r|A prime,

where `z_r` is one unit root of `F_g` modulo r. The translate is the contribution at q. Under uniform unit digits of q modulo A, the x's are independent uniform **nonzero** grids. BT per class modulo `KA` transfers upper bounds for expectations of nonnegative functions of the digits to the q sum, with factor `O(Q/(L φ(K)))`. This uses `KA=p^{o(1)}` and `(K,A)=1`. In (1), integration against ψ simply changes the translate; it is enough to bound the maximum over translates. Both actual q-roots are covered by this maximum.

Write `t=t₀+j a`, `1≤j≤N_pkt`, `(a,A)=1`. Since `N_pkt<r` at every coordinate, at most one j can have `t≡0 mod r` for each r. Thus at most one j has fewer than `v/2` active coordinates. For such an index the expectation of the absolute product of cosines is `≤2^{−active/2}` by the second moment at each active coordinate. This gives (2) for the singleton. The maximum claim is only for packets without this exceptional index. The single-packet and erasure estimates include the singleton without this proviso.

For the remaining j use independent **full** grids: conditioning on the nonzero digits costs `∏_{r|A}(1−1/r)^−1=1+o(1)` in expectation. Ignoring a common phase it suffices to bound

    max_{θ∈ℝ/ℤ} |∑_j b_j e(jθ) 2^−v ∑_ε e((t₀+j a) ε·x)|.          (3)

Here weights include zero extensions and have modulus at most 1; θ absorbs the translate times a. The initial modulation `t₀` need **not** be small. For fixed θ take even moment `m=2⌈exp(1000)v/R⌉`. Thus `m² log m=o(w)` and `m log N_pkt≪w m`. Expand, absorb conjugations into the signs, and drop the coefficient phases **after** orthogonality. For the m-row sign matrix with columns `c_r∈{−1,1}^m` and the m indices `j_i`, the necessary conditions are

    ∑_i c_{r,i}(t₀+j_i a) ≡ 0 mod r,       every r|A.                 (4)

The normalization is `2^{−mv}`. Group matrices by their real column rank `k=m−d`. Choose k pivot positions and their columns, at cost `exp(O(m log v+m²))`. For fixed pivots there are `≤N_pkt^d` possible index tuples: choose d indices freely so that the k remaining columns of the transposed pivot system make a nonsingular minor. Each pivot fixes the integer `∑ c_{r,i} j_i` since its range has length `≤2m N_pkt<r`. The right sides can differ at every pivot. Now solve over the reals for the remaining k indices. This is the inhomogeneous step.

For each nonpivot position its column lies in the k-space of the pivots, hence has at most `2^k` possibilities by projecting onto k injective coordinates. The total moment at d is therefore

    ≤ exp(O(m²+m log v)) (N_pkt/2^v)^d.

If `d≥100v/R` this is `≤exp(−100v+o(v))`. Otherwise we claim an additional factor `exp(−200)` in the column count at `≥v/3−m` nonpivot positions. Choose k injective coordinates. The other d are linear forms in those k signs. If one form involves at least `exp(500)` coordinates, its being ±1 has proportion `≤2 binom(t,⌊t/2⌋)2^−t≤4/√t` for t involved signs, by flipping negative coefficients and Sperner. This suffices at every position. Otherwise `≤d exp(500)<m/100` injective coordinates occur in those forms. The remaining free coordinates are unaffected by any dependent row. By activity of each index, at least `v/3` positions have `≥m/4` active rows (count active entries). At each such nonpivot position at least `m/5` active rows are free. Fix the nonfree injective signs. Condition (4) for the free signs costs proportion `O(m^−1/2)<exp(−200)`.

Indeed, for `s≥m/5` independent signs with nonzero coefficients mod r, Fourier inversion and Hölder bound every atom by

    (1/r) ∑_{u mod r} |cos(2πu/r)|^s ≪ s^−1/2 + r^−1

since each coefficient permutes the residues and the cosine power has Gaussian decay away from half-integers in the argument divided by `2π`. This modular bound avoids assuming that an exact real relation survives the modulation. This gives a fixed-θ moment `≤exp(−60v)` for large p, summing over ranks. In (3) the derivative is `O(N_pkt²)` so use a mesh of `⌈exp(8v)⌉` points at negligible additive loss. Since `w≤2v`, taking the m-th root after the mesh and packet union gives `≪exp(−c₀R)` for some absolute `c₀>0`. This proves (2). ∎

## 4. Conditional transfer to the positive minimum test

We record the passage because (PT) uses the **full** crowd, not just tags where the incoming and outgoing marks are disjoint. Use MOMENT §§1,6,8, with costs `I=I(t)` on the previous profile, `B=m₀𝒟(j/(hw))`, `m₀=(1−w^−.02)w`, and label scale

    𝓝 = X₋/(DE) exp(−wI−B−σ).

Use the incoming invariant including `w I_high(t)=O(T_{i−1})` of MOMENT §6. The letter m below denotes a **cell variable** `m=qH₀`, not a moment order. For each c put `u` its profile, and `N(c)=ω_𝓜(F_g(c))−J` as in MOMENT (1). Give each record weight `ψ(c/X_i)` inside the real windows. We use exactly one g throughout. We use direct counting hypotheses below, uniformly in the choices at each step and key. Neither part of the packet theorem is needed.

### 4.1. Contamination is cheap for offers

Call a record contaminated if `F_f(b)` and `F_g(c)` share a medium prime. Except on `O(X L^−17)` labels, each label has `≫exp(.9σ)` choices with ψ equal to 1, but `O(w)` contaminated choices by ONETAG §§2,3,5–6 and QUADRATIC §2. Indeed the shorter interval costs only a constant in the expected grid occupancy, and there are at most `100w` primes to ban, all off P by the constant-term omission; the same BT summation over `(P,s,g)` bounds exceptional **labels**, since each q fixes b. Each exceptional label has at most `2^{1+ω(P)}≤L` outputs by `Pq>2X` eventually. MOMENT §8's actual upper baseline on all labels gives total contaminated mass

    ≪ X L^−16 + w 𝓝 exp(O(T_{i−1})).                                (5)

Write C and C′ for full and uncontaminated label counts at `(c,m)`. Remove entire cells with `C>2C′`. This costs at most twice (5) since records in the same cell have identical weight. Importantly, (5) need not be small compared with 𝓝. It will be divided by the **actual number of output choices** per failed label. This avoids replacing C by a smaller count in the definition of (PT).

### 4.2. Low extras

Assume the following restricted ψ-weighted (A) comparison for every One test of §2 on the high-order strip, at some uniform saving with `k₁ log w=o(A_*)`:

    |H(PU)−Λ(U)H(P)| ≪ M(PU) exp(−A_*).                           (Aψ)

Also `H(P)≪M(P)` by QUADRATIC §2 (the larger window costs a bounded factor using `X_i` in the grid argument, since `log(X₋/X_i)=O(w^.98)=o(σ)`). Use the positive expansion of QUADRATIC §3 for the incoming profile. For each resulting class K count extra hits off PK below the cutoff of One. This total is always at most N(c). Cleanliness is needed only for C′ and the `(K,W)=1` restriction of §4.3. The mass mean μ under the independent Bernoulli model is `m₀+O(b₀+w^.4)`: only the top blocks and `O(w)` individual primes were omitted. Hence `N(c)<m₀−wδ_i/2` forces total `<μ−.4wδ_i` eventually.

Use ONETAG §7.1's nonnegative polynomial Φ of this total. Its proof applies to the ψ-weighted actual measure: the constant term cancels, every other multilinear monomial has degree in the stated strip, and the error on a monomial is bounded by the preceding display. In that proof `b₀δ_i+b₀²/μ=o(k₁)` is unchanged; after division by the tail threshold the absolute coefficient loss is `exp(O(k₁ log w))`, absorbed by `k₁ log w=o(A_*)`. This slack in ONETAG, not packet cancellation, permits the weaker saving than in (A). Thus the weighted low-tail count in each class is

    ≪ M(P) [ exp(o(k₁)) (C₁ k₁/T_i)^{k₁} + exp(−A_*/2) ]

for some constant C₁. Both savings have negative logs `≫σ` with ratio tending to infinity: for the first, use `k₁ log w` up to fixed factors in SMOOTH, `k₁ log τ` in REFRESH. Summing with QUADRATIC (3), the multiplier bound `∑_s φ(4Ds)^−1≪w^{O(1)}/D` and SMOOTH (17), at `O(1)` q-dyads per tag, gives

    ∑_{records, N(c)<m₀−wδ_i/2} ψ(c/X_i) ≤ 𝓝 exp(−Ω(σ)).             (6)

Here the cost relative to 𝓝 before the savings is at most `exp(σ+O(w^.98))`. The calculation uses upper windows before taking any signed expansion. In particular it uses no distribution of choices conditional on surviving a prior cut.

### 4.3. Crowded cells with the full penalty

Assume only the following ψ-weighted CROWD (B₀) for each fixed comparable low tuple `B_j` in Many, each common m-dyad at scale `X₋ S/B_j`, and each corresponding low-mark class `m≡v (K)` in CROWD (4) with `(K,W)=1`:

    ∑_{m=qH₀ in dyad, m≡v (K)} ∑_{E|c, mW|F_g(c)} ψ(c/X_i)
        ≪ exp(w^1.05) X Λ(W)/(E φ(K)).                            (B₀ψ)

Here H₀ has the high quotas, q is prime, and the sum pools all H₀. Only such classes enter on a tuple of clean records: any medium prime of W hits `F_g(c)` and cannot mark an incoming hit; the band primes are not marked. Drop zero terms before dropping cleanliness. As a comparison, (Rn) implies (B₀ψ) by summing the §2.1 bound over H₀, taking the corresponding q-dyad at each H₀: `Λ(A)=Λ(H₀)Λ(W)` and `∑_{H₀}Λ(H₀)≤exp(O(w^.98))≪L` by `∏_{r high}(1+2/r)`. That per-H₀ demand with its extra `1/L` is stronger than the pooled upper bound needed here; no converse is used.

Put `Z(u)=max(Δ_low(u),log D/w)`. The low-prefix matrix calculation of CROWD §3 and MOMENT §6.2 now yields

    ∑_{c,m : u retained} ψ(c/X_i) (C′)_n exp(−nw Z(u))
        ≤ X/(E D^n) exp(−nwI+o(nT_i)).                              (7)

To see the penalty, take n distinct tags in one cell and y the low union profile, so `Δ_low(y)≤Δ_low(u)`. After the positive expansion use (B₀ψ), with one ψ per common c, not n. The product sum with weight Λ(W) before penalty is bounded by `exp(O(w)) max(1,exp(nw(Δ_low(y)+h)) φ(D)^−n)`. Multiplying by `exp(−nw Z(y))` gives `D^−n exp(O(w))`. The remaining costs of the progression expansion, multiplier sum, Many loss and profile union are `exp(O(n(T_{i−1}+w^.96)+w^1.05))=exp(o(nT_i))` as there. This uses the high-profile bound only on the **input**.

## 5. Conclusion and scale of the gap

Outside (5)'s cell deletion, `C≤2C′`. The unretained output cost is `O(XL^−20)` by MOMENT §3. For retained profiles let `R_u=D^−1 exp(w[Z(u)−I]+T_i)`. On cells with `C>max(4n,R_u)`, use `C≤4^n(C′)_n/R_u^{n−1}`. By (7) the weighted mass there is at most

    X/(DE) exp(−wI−(n−1)T_i+o(nT_i)+O(w)),

negligible since `nT_i≫w^1.08`, `B≤T_i`, `σ=o(T_i)`. On the rest, failure of MOMENT §8's score bound `D C exp(w[I−Δ_low(u)])≤exp(T_i)` implies `C≤max(4n,exp(T_i))` (if the floor is active use `I≥0`). Low N has been charged in (5),(6). The high-N condition gives `I(u)≥I₀+.30δ_i` by MOMENT §5, with `I₀=2 log 2−1`. Thus even before weighting, the CRT profile count for c, `O(1)` giant divisors and `exp(O(w^.98 log w))` high-factor choices per c bound the remaining failures by

    (X/E) exp(−wI₀−.30 wδ_i+O(w^.98 log w+T_i)).

This is negligible against `𝓝 exp(−C_PT T_{i−1})` for every fixed `C_PT` by the strict scale separations and `I≤I₀+O(δ_{i−1})` in MOMENT §1. Every failed label outside the grid exceptions contributed `≫exp(.9σ)` mass to the deletions and failed-score bounds. Divide by this quantity, in particular in (5), and add back the exceptional labels. This proves **(PT) conditional on (Aψ),(B₀ψ)**. The entire argument bounding failures used the ambient label family, with no reachedness restrictions. MOMENT §8 therefore allows the c choice after its parent and offer cuts and gives its conditional reset and chain. ∎

**Assessment.** The erased hypotheses are equivalent up to constants to unerased restricted (A),(B) at their respective savings (§2.1). Thus (2) does not weaken the hypotheses of §§4–5 or advance full (A),(B) or (HC). In One the packet length gains about `2^{ω(U)}`, while the Fourier width grows by U; no control of the sum across packets follows. Likewise a crowded lcm can exceed every individual tag by more than any log power. No passage to payment, or iteration to debt one at fixed p, follows.

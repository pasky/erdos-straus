# SMOOTH — a conditional iteration with fixed correction banks

## §0

Result: At one sufficiently large hard prime, **any fixed number** of strict whole-debt decreases follows from the one-prime root-discrepancy estimate (Q) below and the z131 analytic inputs. Each correction comes from a predetermined set of `(log p)^{o(1)}` integers. The AP refinement of the inverse profile bound (§3) does not need (Q).

Label: CONDITIONAL on (Q), [z131 INTERSECT](../z131/INTERSECT.md) §6 (9), [SIDESTEP](../z131/SIDESTEP.md) §5 (4), and the applicable inputs in §§1–7 below. In particular these include Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Hughes arXiv:2612.15815v1 proof internals as adapted in z131 (unrefereed), PNT, Mertens, Stirling, CRT, elementary moments and sieve bounds, Brun–Titchmarsh; §3 PROVED relative to MESH §§3–4 and these elementary, prime-progression and GRH inputs alone. All z131 references use tree `471e59584`. Unlike the two z131 estimates, **(Q) is an open hypothesis here, with no proposed proof**.

Scope: The minimum is over both types, all credits and lifts at each selected level. One exhibited minimizer credits the preceding whole debt; older credit may be released. No minimum over levels, starting at an arbitrary state, debt one, ES or effective onset. Even a chain of any fixed length ends at debt `p^(.05+o(1))`.

Review: none.

Triage: NULL (conditional partial descent; new inverse transfer target).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime of class 3 mod 4 at an odd unit square. SIDESTEP's twist uses ramification at p. The inverse upper bound itself does not force any negative sign.|
|F2 C-even / numerator eight|The square coefficient 4 and label `4bs−1` give the sign parity. No even-factor assertion or prediction at 131,241.|
|F3 composites|Prime p used for the twists and gcds. No prediction at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also near squares, fixes p. The large counts are of unpaid minima: no estimate at a terminal tied divisor. Compare [THREE](../z131/THREE.md) §§1–2: it does **not** require (Q) for the third drop with a freely varying last correction. [THIRD](../z131/THIRD.md) §§6–9 and [HARMONIC](../z131/HARMONIC.md) §6 limit small menus on other populations. Here a separate bank is planted in the current debt at every nonterminal step, and root entropy is used nearly up to the number of labels times the next progression modulus.

## 1. Statement and new hypothesis

Let `p` be prime in `{1,121,169,289,361,529} mod 840`,

    L=log p,   w=log L,   X=p^.05,   Z=exp(L/exp(.9 w^.98)),
    F_g(c)=c²+4pg,    ρ_g(q)=#{c mod q : F_g(c)=0 mod q}.

**(Q).** For squarefree `1≤g≤L`, positive integers `M,K≤Z`, any `a mod M`, any unit `v mod K`, and `X/Z≤Q≤X L^−20000`, use primes `Q<q≤2Q, q≡v mod K`. Assume uniformly

    |∑_q ( #{0<c≤2X : c≡a mod M, q|F_g(c)} − 2X ρ_g(q)/(qM) )|
        ≪ X L^−1000 / (M φ(K)).                                      (Q)

There is no requirement that M,K be coprime. This is a question about roots at **one large prime** with the large discriminant `−16pg` held fixed. No level, earlier arrival, multiplier, split sign of another label, or subsequent move is in the test. The difficulty, and weakenings, are discussed in §8.

Fix any integer `r≥3`. A direct level is `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`. Minimize the debt over

    T=1 or p,    G|x,    u>0,    k|T+4Gu²,
    d=(u,x/G),   credit Gd,   debt u/d,

with all variables positive integers. Put `X_i=X/4^{i−1}`, `V_i=(X_i,2X_i)` for `1≤i≤r`. For `i<r` use any product `D_i` of

    d_i=⌊w^.991/(log w)^{2i}⌋

distinct primes from `(w²,2w²]`; set `D_r=1`. All the banks may be fixed in advance.

**Conditional theorem.** For sufficiently large p there are `r+1` levels with Type II (`T=p`) lifts attaining their unrestricted minima, with successive (credit, debt)

    (1,H) → (H,b₁) → (b₁s₂,b₂) → … → (b_{r−1}s_r,b_r),
    H>4b₁,     b_i∈V_i,     D_i|b_i,     1≤s_i≤L.                     (1)

The coefficients G are 1, 1, then divisors of `D_{i−1}` at the steps ending in `b_i`. The last debt takes at least `X L^{−(2 log 2−1)−o(1)}` distinct values. In particular for `r=3` the last correction also belongs to a fixed small menu, not a product of an arbitrary subset of the medium prime divisors of the current debt.

**Idea.** A first landing at b may concentrate at cost `exp(−.386…w)`. At a subsequent landing c use labels `Pq=4bs−1` with **one** giant prime q. Two labels at the same c cost only a bounded factor to restrict to the same q. Now fixing `P,P′` makes both b's affine in q. Under (Q) their prime-factor tests can be charged *twice* in the off-diagonal, even while observing the prime factors of `F_g(c)`. The congruence `Pq≡−1 mod D` recovers the price of the old bank D via §3. The diagonal is real: if new debts had larger ordinary density than old debts, a second moment alone could lose that gain. Tilt the quotas slightly upward from step to step so the typical new profile costs more than the old one **including its bank**. This changes neither leading exponent in (1).

## 2. Scales and invariant

Use the [MESH](../z131/MESH.md) partition: `η=w^−.02`, `N=⌈w^.1⌉`, `h=(1−η)/N`. In `[L^{10⁹},exp(L/exp(w^.98))]` take primes in the N successive blocks of width h in `(log log l)/w`. Omit the `K₀=⌈w^.3⌉` bands `(exp(w_j),exp(2w_j)]`, `w₁=exp(w^.7)`, `w_{j+1}=16w_j`, and all factors of `1+64p f s²` for `1≤f,s≤L`. Call this medium set 𝓜. Band hits are always counted separately. The omissions have reciprocal mass `O(w^.3)` and the nonband omissions have mass `O(L^{3−10⁹})`. For any squarefree `f≤L`, the profile t of `F_f(b)` has `hw t_j` distinct hits in block j of 𝓜. Set

    𝒟(z)=1−z+z log z,    I(t)=∑ h 𝒟(t_j),    0 log 0=0.

Only profiles with total `≤100w` are retained; there are `exp(O(w^.1 log w))` of them. As in MESH (2), a fixed profile has probability `≤exp(−w I+O(w^.4))` for independent uniform digits, also as an upper bound on the integer progressions used here. The proof uses the block root masses `hw+O(K₀+log w)` with sum of absolute errors `O(w^.4)` by GRH and Mertens, upper Bonferroni and CRT. One may use `O(w^.6)` in every such error below.

Write `λ=log 2`, `I₀=𝒟(2)=2λ−1`, and

    α_i=.99−.01/2^{i−1},       δ_i=w^{(α_i−1)/2},
    σ_i=w^{(α_{i−1}+α_i)/2}  (i≥2).

Thus `α₁=.98`. The invariant at i is one fixed key `f≤L` (1 at launch, later a divisor of `D_{i−1}`), and **one** retained profile t of `F_f(b_i)` with

    I(t)≤I₀+O(δ_i),
    #{reached b_i of this profile} ≥ (X/D_i) exp(−wI(t)−O(w^{α_i})). (2)

Constants may depend on r. There is no assumption of independence within the profile. For `i≥2`, use the output label quota

    j=⌊hw(1+δ_i)⌋,   a=j/(hw),   J=Nj,
    B_i=(1−η)w 𝒟(a)=O(w^{α_i}),
    S=2^J exp(−σ_i)/D_i,      S/2<s≤S.                               (3)

In particular `S=L^{λ+o(1)}<L`. For the step write `D=D_{i−1}, E=D_i`, `b=b_{i−1}, c=b_i`. These choices use

    w^.98 ≤ w^{α_{i−1}} = o(σ_i),    σ_i=o(w^{α_i}),
    w^{α_i}+log E=o(d_{i−1}),    log D=o(wδ_i),    δ_{i−1}=o(δ_i).    (4)

The second last comparison uses `α₂=.985`, so `wδ₂=w^.9925`. A *profiled label part* P consists of exactly j distinct primes in each 𝓜 block and one in each band, all to exponent one. In particular

    exp(L/exp(2w^.98)) ≤ P ≤ exp(2w L/exp(w^.98)).                   (5)

For the lower bound even the bottom of the last block suffices, as `hw=O(w^.9)`.

**Launch.** Apply MESH §§1–5 at `g₀=1, B=D₁, v=0`, with the above 𝓜; `D₁≤L^.01` eventually. Its first two locks have the first arrow of (1). By (1)–(3) there, some retained profile contributes normalized W-mass `≥exp(−O(w^.98))` from actual arrivals after the exceptional deletion. For its prefix exponent Δ, `0≤I−Δ≪w^−.02`, so MESH §5 gives `I≤I₀+O(w^−.01)` by Cauchy (sum the displayed square-root bound there on the maximizing prefix). Since `W≤exp(wI+O(w^.9))`, this proves (2) at i=1. The value of d in MESH (4) is not used.

## 3. AP refinement of the inverse bound

In the independent uniform c-digit model take any squarefree `g≤L`. Given the profile u of `F_g(c)` on 𝓜 let `W_D` be the largest number of medium products with quota j per block dividing `F_g(c)` in one dyad and **one common unit class modulo D**. No bands in this definition. For `u_j≥a` put

    H_a(z)=z log z−a log a−(z−a)log(z−a),
    Δ= max over prefixes of ∑ h [H_a(u_j)−1].

For retained u, off probability `O(L^−100)`, uniformly in the choice of dyad and class,

    W_D ≤ exp(O(w^.9)) max(1,exp(wΔ)/φ(D)).                          (6)

Here `Δ≤I(u)` by the identity `H_a(z)−1=𝒟(z)−𝒟(a)−𝒟(z−a)`. This is also a bound off the same order of exceptional proportion for actual c in `V_i`, even within `E|c`, by the positive moment below and the CRT rounding in MESH §3. In particular it does not use (Q).

**Proof.** Follow MESH §4 with moment `n=⌈w^.1⌉`. Order the hit primes per block, dividing by the block factorials. Expand ordered n-row binary matrices for n products counted by the maximum, so the log-products differ from the first by at most `log 2` and their residues equal the first. Subtract the first row in every other row, dropping the first to give the projected matrix A. We may drop no-other-hit restrictions after specifying the list, and use prime weights `2/l` as there.

If `φ(D)>1` choose a prime `l₀|φ(D)` minimizing the rank of A modulo `l₀`, say k. Count matrices via the successive tail spaces of the projected columns over this **one** field, with dimensions `d_j` (so `d₁=k`). There are `≤(1+2^n)^{nN}` sequences of spaces for each field since a basis consists of projected binary columns. The preimage of a tail space under row subtraction has dimension `d_j+1`; projection onto that many coordinate rows can be injective. Since 0 and 1 are distinct in every such field, and each row in the block has j-quota as in (3) (that is, the fixed quota, not its block index), the log count is at most

    w ∑ (d_v+1) h H_a(u_v)

using v as block index. There are `O(1+log D)` choices for the field. Extend independent columns from higher blocks downward in this field. The k pivots are also independent over the reals. Fixing nonpivots restricts each pivot log to an interval of length `O(1+n!)` by the cofactor argument of MESH §4 using a nonzero k-row minor. The intervals depend only on the nonpivots, not on the residue assignments of the pivot primes.

The map on these k pivot units into `(ℤ/D)^×` to the power `n−1` given by the corresponding columns need **not** be injective. Instead use the power map A on **all columns**. Its image has size at least `φ(D)^k`: on each primary cyclic factor of the unit group some k-minor is a unit at that prime, and the domain choices in these primary factors are independent. Thus the admissible assignments of unit classes to all columns are at most a fraction `φ(D)^{−k}`. For each assignment the harmonic upper bounds can be divided by `φ(D)` per prime at constant cost per prime by Brun–Titchmarsh on unit log intervals (`l≥L^{10⁹}≫D²`); each nonpivot whole block costs `O(1+hw)/φ(D)`, and each pivot costs `O((1+n!) L^{−(v−1)h})/φ(D)` in block v. To apply these bounds first sum pivot primes for fixed actual nonpivots, then the latter in their assigned classes. This order avoids assuming that an interval is fixed when choosing the residue of some other moving pivot. Summing assignments recovers the stated fraction **without** a determinant loss per prime of D.

As in MESH (7), the factorial-divided nonpivot mass, space count, unmultiplied entropy sum and `n!` costs are `exp(O(w))`. The log pivot saving is `wh∑_{v≥2}d_v`; by partial summation the remaining variable entropy is at most `kw(Δ+h)`. Hence the n-th moment on the profile is at most

    exp(O(w)) max(1,exp(nw(Δ+h)) φ(D)^{−n}).

Markov with a sufficiently large absolute constant in (6) and summation over the profiles proves it. If `φ(D)=1` use real ranks directly. The CRT rounding uses `O(w)` primes per list and `exp(O(nw))` possible matrices, as in MESH. ∎

## 4. A one-prime forward label supply

At step i fix the preceding key f and profile t in (2), write `I=I(t)`, and let `b∈V_{i−1}, D|b`. Outside at most

    (X/D) exp(−wI−c₀ σ_i)                                           (7)

such b of that profile, there are at least

    (2^{d_{i−1}}/E) exp(−B_i−O(σ_i))                                (8)

distinct pairs `(s,g)` with s as in (3), `g|D`, such that `n=4bs−1=Pq` with P profiled, q a prime larger than `Z₀=X^{1/w²}`, and `n|F_g(c)` for at least one `c∈V_i`, `E|c`. Here `c₀>0` is absolute. **No (Q)** in this claim. We give the changes to the signed and unsigned arguments as the loss scales matter.

Use the Single test of SIDESTEP §§1–3,7, now at fixed `(s,g)` with the medium hits prescribed per block by (3), one per band, all to exponent one and split for `−pg`, no other prime through `Z₀`, including none through S (`I_s`). Write `M_{sg}` for this small test above S and `P` for its hit product. With `k=n/P`, use

    A_{sg}=I_s M_{sg},    E_{sg}=A_{sg}[(log k)1_{k prime}(1−(n/p))/c_{Z₀}−1],
    c_{Z₀}=∏_{l≤Z₀ prime}(1−1/l)^{−1}.

Set the terms to zero on failed tests. The multiplier involving k is `O(w²)`. For actual b, positivity of `A_{sg}+E_{sg}` implies k prime and split: `(g/n)=1` since `g|b` is odd and `n≡3 mod 4`, so `(−pg/n)=−(n/p)=1`. Also `(E,n)=1` since `E<S` and `I_s=1`.

Let Φ denote the incoming profile test, π its independent probability, and m_g the independent mean of `M_{sg}` on one integer. Uniformly

    π≤exp(−wI+O(w^.6)),
    m_g=exp(−λJ−B_i+O(w^.98)),
    m_{gg′}≤exp(−2λJ−B_i+O(w^.98))       (g≠g′),                     (9)

where the last mean requires both signs on one integer. Indeed the log no-hit product is `−w+O(log w)`; per-block factorials use harmonic masses `hw/2` or `hw/4` up to the errors of §2 (distinct squarefree g give nonprincipal product twists). This is [MANY](../z131/MANY.md) §3 (5) with j changed, and exact exponent one uses weight `1/l` relative to no hit. The `ηw` missing from the medium range is absorbed in `O(w^.98)`. The same single-key bound holds on requiring just the exact split medium profile, ignoring the other tests.

For expectation over this progression, at distinct `s,u` and any `g,g′|D` we have

    |𝔼 1_Φ E_{sg} E_{ug′}| ≪ L^−100.                                (10)

This uses INTERSECT (9) and SIDESTEP (4) exactly via SIDESTEP §§6–7, not a GRH prime-pair claim. To check changes: in `mk=u n_s`, `m=uP`, the short factor has the bounds there by (5); `x≍Xsu=p^{.05+o(1)}`. Use classes modulo `4suD≤L^3` instead of `4su`, with `mk≡−u` in this modulus; k is a unit there by roughness. The u-side band product is unique and the remaining tests of block quotas go on the other cofactor after removing the bands, as in §7 there. The cell marks for `b²+4pf` are at most two and avoid `0,s−u` by the omissions in §2. There is no need to observe variable corrections on the c-column register: both g's are fixed when applying the estimate. The two rough β choices, height and interval restrictions are unchanged; the lower end of (5) includes SIDESTEP's upper-subinterval requirement. The Perron split and Cauchy bound `x L^−499` there have room for the enlarged class count and normalization by `X/D` (`L^{30}` total losses suffice). Thus no new determinant uniformity is being assumed beyond those stated inputs.

Write `m=∑_{g|D}m_g`. The unsigned and diagonal estimates of MANY §§3–4 and SIDESTEP §2 give

    𝔼 1_Φ [∑_{s,g} I_s(M_{sg}−m_g)]² + 𝔼 1_Φ [∑_{s,g} E_{sg}]²
       ≪ π S m w^{O(1)} + O(L^−40).

Indeed the first variance has diagonal `≪π S m` by (9) since `d_{i−1}=o(w)`; the distinct-s above-S joint avoidances have relative error `O(1/S)` below `L^{10⁹}` and the medium tests separate with absolute error `O(L^{1−10⁹})`. The I factors are independent of these digits. For the second variance use (10) and the `O(w²)` multiplier bound at equal s. The CRT transfer errors for the unsigned terms are `O(L^−80)` per pair by SIDESTEP (3): primes at D have fixed digits, the remaining class costs are `O(D/X)` with `Z₀^{O(w^{3/2})}=X^{o(1)}` terms. MANY §4's lower sieve and bounded differences give `∑ I_s≫S/log S` off relative mass `O(L^−100)`, as `S^{1/50}>D` and the full period through S is `X^{o(1)}`. Now `Sm=2^{d_{i−1}} E^{-1} exp(−B_i−σ_i+O(w^.98))`. Chebyshev and (4) give (8) before spacing with an exception smaller than (7); `I<1` eventually.

For spacing use MANY §5 on J shifts, normalized arc length `2^{-J} exp(σ_i/2)`. In that proof take the slack parameter there equal to `⌊3σ_i⌋` (its target `2^{-w+d/6}` becomes `2^{-J+d/6}`), first-stage growth tolerance `d/(100w)`, and keep `w^−.1, ⌈w^.1⌉` in its other stages. Since `J∼w` and `w^.982≤σ_i≤w^.99`, at least `d/20` failures are needed, each of conditional probability `≤w^−.04`; `log(w/d)≤.018 log w` eventually. This gives failure probability `exp(−Ω(σ_i log w))` uniform in translations. Multiply each shift by `E⁻¹ mod l` at the corresponding medium prime; these are still uniform independent nonzero digits given the exact hits. As in MANY §5 the second-digit transfer costs `O(L^−80)` per pair, so the expected number of failed pairs on Φ is at most

    π S m exp(O(w^.98)−Ω(σ_i log w)) + O(L^−60).

Use Markov for loss of **half** the bound (8), not a union bound over the bank. This fits (7). The roots scaled by `E⁻¹` now meet the interval for `c/E`: `n E 2^{-J} exp(σ_i/2)≪X exp(−σ_i/2)<|V_i|`. This proves the forward supply. ∎

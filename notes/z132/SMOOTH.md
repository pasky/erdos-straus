# SMOOTH — a conditional iteration with fixed correction banks

## §0

Result: At one sufficiently large hard prime, **any fixed number** of strict bounded-factor whole-debt decreases follows from the one-prime root-discrepancy estimate (Q) and the analytic inputs below. Only the correcting coefficient G comes from a predetermined set of `(log p)^{o(1)}` integers, not the credit multiplier. The AP refinement of the inverse profile bound (§3) does not need (Q).

Label: CONDITIONAL on (Q) (or the weaker positive-moment test (MT) of §8), [INTERSECT](../z131/INTERSECT.md) §6 (9), [SIDESTEP](../z131/SIDESTEP.md) §5 (4) and the following inputs. The latter two estimates have proposed internally reviewed proofs, unrefereed; **(Q) and (MT) are open here, with no proposed proof**. The sufficiency implications in §8 are sketches relative to the same inputs; the comparisons there are Assessment.

* At tree `471e59584` throughout: [MESH](../z131/MESH.md) §§1–5 for launch and §3; [MANY](../z131/MANY.md) §§3–5 for unsigned and diagonal moments, lower sieve and spacing; SIDESTEP §§1–3,6–7 with the `4su → 4suD` class-modulus adaptation in §4 below, using INTERSECT §6 (9), **not** §1 (1). SIDESTEP (4) uses INTERSECT §2 (unmasked), [REGISTER](../z131/REGISTER.md) §2, [WIDE](../z131/WIDE.md) §§2,7, [CORREL](../z131/CORREL.md) §§2–3,6 and [SIEVE](../z131/SIEVE.md) §2.1. The lock is [z129 CHARGE](../z129/CHARGE.md) §3 at the same pin. See each note's §0 for its own inputs and internal cross-lab review coverage; not all post-review edits were re-audited.
* These include Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Hughes arXiv:2612.15815v1 proof internals as adapted in z131 (unrefereed), PNT, Mertens, Stirling, CRT, elementary moments and sieve bounds, Brun–Titchmarsh. §3 PROVED internally relative to MESH §§3–4 and the elementary, prime-progression and GRH inputs alone.

Scope: The minimum is over both types, all credits and lifts at each selected level. One exhibited minimizer credits the preceding whole debt; older credit may be released. `H/b₁∈(4,17)` by the MESH launch `32X<4H−1≤64X`; all subsequent ratios lie in `(2,8)`. No minimum over levels, starting at an arbitrary state, debt one, ES or effective onset. Every fixed-length chain here ends at debt `p^(.05+o(1))`. Numerically vacuous: already (4) needs `w^{.991−α_r}≫(log w)^{2r−2}`, and the spacing comparison uses `w^.0425>33` eventually.

Review: Internal cross-lab Opus, ACCEPT-WITH-FIXES in the following scopes (links resolve on integration).

* Checkpoint `54da75e07`, §§0–4 only: [A](../../data/z132/xreview/REVIEW_SMOOTH_OPUS.md) `a8b63ed6b` checked §§1–3, parameter and sign/spacing checks in §4 but not the signed transfer (10); [B](../../data/z132/xreview/REVIEW_SMOOTH_OPUSB.md) `c6814fefa` checked §§2–4 including the modulus/mark interfaces and spacing substitution. Both held the overall theorem pending the then absent §§5–8.
* Full proof `e93a0524a`: [C](../../data/z132/xreview/REVIEW_SMOOTH_OPUSC.md) `eb4c28438` checked §§5–8, (Q) transfer, induction and lock at careful-sketch level, taking §§2–4 at their interfaces. [D](../../data/z132/xreview/REVIEW_SMOOTH_OPUSD.md) `1f97ac88a` checked §§0–8 and input interfaces at line/exponent level, transfer constants at order of magnitude. [E](../../data/z132/xreview/REVIEW_SMOOTH_OPUSE.md) `27f2127cf` checked §§2–3, §§5–7 including the lock and §4 spacing/exponents, signed inputs at range level. Replays included group images, exponents, reciprocity, toy locks (C also checked minima) and toy (Q) screens, not asymptotic verification.
* [F](../../data/z132/xreview/REVIEW_SMOOTH_OPUSF.md) `79e47c5b9` checked only the `e93a0524a..cc2067698` delta including (MT), margins and normalization, not the literature. No review here re-proved the inherited determinant inputs or established (Q); no priority check or independent audit of subsequent edits.

Triage: NULL for STATUS (conditional partial descent; §3 reusable method; (Q) at most a FRONTIER §7 subproblem, not a STATUS target or record).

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

**(Q).** Fix an absolute constant `C_Q>0`. For this p alone assume the following uniformly for squarefree `1≤g≤L`, positive integers `M,K≤Z`, any `a₀ mod M`, any unit `v₀ mod K`, and `X/Z≤Q≤X L^−20000`, using primes `Q<q≤2Q, q≡v₀ mod K`:

    |∑_q ( #{0<c≤2X : c≡a₀ mod M, q|F_g(c)} − 2X ρ_g(q)/(qM) )|
        ≤ C_Q X L^−1000 / (M φ(K)).                                  (Q)

There is no requirement that M,K be coprime. This is a question about roots at **one large prime** with the large discriminant `−16pg` held fixed. No level, earlier arrival, multiplier, split sign of another label, or subsequent move is in the test. The difficulty, and weakenings, are discussed in §8.

Fix any integer `r≥3`. A direct level is `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`. Minimize the debt over

    T=1 or p,    G|x,    u₀>0,   k|T+4Gu₀²,
    d₀=(u₀,x/G),   credit Gd₀,   debt u₀/d₀,

with all variables positive integers. Put `X_i=X/4^{i−1}`, `V_i=(X_i,2X_i)` for `1≤i≤r`. For `i<r` use any product `D_i` of

    d_i=⌊w^.991/(log w)^{2i}⌋

distinct primes from `(w²,2w²]`; set `D_r=1`. Fix the banks at this p before selecting the chain. Shared bank primes are harmless: D restricts b and E restricts c in (11), and `4bs−1` is a unit at every old bank prime; the two digits are distinct coordinates in §5.

**Conditional theorem.** For each fixed r and `C_Q`, at every such prime `p≥p₀(r,C_Q)` satisfying (Q) and the indicated inputs, there are `r+1` levels with Type II (`T=p`) lifts attaining their unrestricted minima, with successive (credit, debt)

    (1,H) → (H,b₁) → (b₁s₂,b₂) → … → (b_{r−1}s_r,b_r),
    H>4b₁,     b_i∈V_i,     D_i|b_i,     1≤s_i≤L.                     (1)

The coefficients G are 1, 1, then divisors of `D_{i−1}` at the steps ending in `b_i`. This menu of `2^{d_{i−1}}=L^{o(1)}` coefficients grows with p, unlike a fixed finite menu in FRONTIER §3. The multipliers `s_i` range over `(S/2,S]` in (3), of size `L^{log 2+o(1)}`. The last debt takes at least `X L^{−(2 log 2−1)−o(1)}` distinct values. In particular for `r=3` even the last correction belongs to a predetermined menu. THIRD §9's threshold `2^{ω(n)}/s≥L^.30` fails here: (3),(5) give `2^{ω(n)}/s≍2^{K₀+1}exp(σ_i)D_i=L^{o(1)}`. HARMONIC §6 tests products of medium primes in another profile, not these planted primes `≤2w²`.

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

In the independent uniform c-digit model take any squarefree `g≤L` and any positive integer `D≤L` (we use `D=D_{i−1}`). A medium product is squarefree with exactly j distinct primes from each 𝓜 block, no other primes, at the quota (3) for this step. Here `a>1` eventually; the moment argument needs only that the quota fits in each hit list. Given the profile u of `F_g(c)` on 𝓜 let `W_D` be the maximum, over all dyads `(y,2y]` and unit classes modulo D, of the number of these products dividing `F_g(c)` in the specified dyad and class. For `u_j≥a` put

    H_a(z)=z log z−a log a−(z−a)log(z−a),
    Δ= max over prefixes (including empty) of ∑ h [H_a(u_j)−1].

For retained u, off probability `O(L^−100)`,

    W_D ≤ exp(O(w^.9)) max(1,exp(wΔ)/φ(D)).                          (6)

Here `Δ≤I(u)` by the identity `H_a(z)−1=𝒟(z)−𝒟(a)−𝒟(z−a)`. We use and assert (6) only in the independent model; it does not use (Q).

**Proof.** Follow MESH §4 with moment `n=⌈w^.1⌉`. Order the hit primes per block, dividing by the block factorials. Expand ordered n-row binary matrices for n products counted by the maximum, so the log-products differ from the first by at most `log 2` and their residues equal the first. Subtract the first row in every other row, dropping the first to give the projected matrix A. We may drop no-other-hit restrictions after specifying the list, and use prime weights `2/l` as there.

If `φ(D)>1` choose a prime `l₀|φ(D)` minimizing the rank of A modulo `l₀`, say κ. Count matrices via the successive tail spaces of the projected columns over this **one** field, with dimensions `r_v` (so `r₁=κ`). There are `≤(1+2^n)^{nN}` sequences of spaces for each field since a basis consists of projected binary columns. The preimage of a tail space under row subtraction has dimension `r_v+1`; projection onto that many coordinate rows can be injective. Since 0 and 1 are distinct in every such field, and each row in block v has j ones as in (3), the log count is at most

    w ∑ (r_v+1) h H_a(u_v)

using v as block index. There are `O(1+log D)` choices for the field. Extend independent columns from higher blocks downward in this field. The κ pivots are also independent over the reals. Fixing nonpivots restricts each pivot log to an interval of length `O(1+n!)` by the cofactor argument of MESH §4 using a nonzero κ-row minor. The intervals depend only on the nonpivots, not on the residue assignments of the pivot primes.

The map on these κ pivot units into `(ℤ/D)^×` to the power `n−1` given by the corresponding columns need **not** be injective. Instead use the homomorphism `z ↦ (∏_j z_j^{A_{t,j}})_t` on **all columns** (here j indexes columns). On each primary cyclic factor `ℤ/ℓ^e` of the unit group, Smith normal form gives image size at least `ℓ^{e·rank_ℓ A}≥ℓ^{eκ}`. The choices in these factors are independent, so the image has size at least `φ(D)^κ`. Thus the admissible assignments of unit classes to all columns are at most a fraction `φ(D)^{−κ}`. For each assignment the harmonic upper bounds can be divided by `φ(D)` per prime at constant cost per prime by Brun–Titchmarsh on unit log intervals (`l≥L^{10⁹}≫D²`); each nonpivot whole block costs `O(1+hw)/φ(D)`, and each pivot costs `O((1+n!) L^{−(v−1)h})/φ(D)` in block v. To apply these bounds first sum pivot primes for fixed actual nonpivots, then the latter in their assigned classes. This order avoids assuming that an interval is fixed when choosing the residue of some other moving pivot. Summing assignments recovers the stated fraction **without** a determinant loss per prime of D.

As in MESH (7), the factorial-divided nonpivot mass, space count, unmultiplied entropy sum and `n!` costs are `exp(O(w))`. The log pivot saving is `wh∑_{v≥2}r_v`; by partial summation the remaining variable entropy is at most `κw(Δ+h)`. Hence the n-th moment on the profile is at most

    exp(O(w)) max(1,exp(nw(Δ+h)) φ(D)^{−n}).

Markov with a sufficiently large absolute constant in (6) and summation over the profiles proves it. If `φ(D)=1` use real ranks directly. ∎

## 4. A one-prime forward label supply

At step i fix the preceding key f and profile t in (2), write `I=I(t)`, and let `b∈V_{i−1}, D|b`. Outside at most

    (X/D) exp(−wI−c₀ σ_i)                                           (7)

such b of that profile, there are at least

    (2^{d_{i−1}}/E) exp(−B_i−O(σ_i))                                (8)

distinct pairs `(s,g)` with s as in (3), `g|D`, such that `n=4bs−1=Pq` with P profiled, q a prime larger than `Z₀=X^{1/w²}`, and `n|F_g(c)` for at least one `c∈V_i`, `E|c`. Here `c₀>0` is absolute. **No (Q)** in this claim. We give the changes to the signed and unsigned arguments as the loss scales matter.

Use the Single test of SIDESTEP §§1–3,7, now at fixed `(s,g)` with the medium hits prescribed per block by (3), one per band, all to exponent one and split for `−pg`, no other prime through `Z₀`, including none through S (`I_s`). Write `M_{sg}` for this small test above S and `P` for its hit product. With `q=n/P` (not yet assumed prime), use

    A_{sg}=I_s M_{sg},    Y_{sg}=A_{sg}[(log q)1_{q prime}(1−(n/p))/c_{Z₀}−1],
    c_{Z₀}=∏_{l≤Z₀ prime}(1−1/l)^{−1}.

Set the terms to zero on failed tests. The multiplier involving q is `O(w²)`. For actual b, positivity of `A_{sg}+Y_{sg}` implies q prime and split: `(g/n)=1` since `g|b` is odd and `n≡3 mod 4`, so `(−pg/n)=−(n/p)=1`. Also `(E,n)=1` since `E<S` and `I_s=1`.

Let Φ test **only** the 𝓜 hit counts of `F_f(b)` for profile t, not band hits, b's own hits or reachedness. Write π for its independent probability and `m_g` the independent mean of `M_{sg}` on one integer. Uniformly

    π≤exp(−wI+O(w^.6)),
    m_g=exp(−λJ−B_i+O(w^.98)),
    m_{gg′}≤exp(−2λJ−B_i+O(w^.98))       (g≠g′),                     (9)

where the last mean requires both signs on one integer. Indeed the log no-hit product is `−w+O(log w)`; per-block factorials use harmonic masses `hw/2` or `hw/4` up to the errors of §2 (distinct squarefree g give nonprincipal product twists). This is [MANY](../z131/MANY.md) §3 (5) with j changed, and exact exponent one uses weight `1/l` relative to no hit. The `ηw` missing from the medium range is absorbed in `O(w^.98)`. The same single-key bound holds on requiring just the exact split medium profile, ignoring the other tests.

For expectation over this progression, at distinct `s,u` and any `g,g′|D` we have

    |𝔼 1_Φ Y_{sg} Y_{ug′}| ≪ L^−100.                                (10)

This uses INTERSECT (9) and SIDESTEP (4) exactly via SIDESTEP §§6–7, not a GRH prime-pair claim. To check changes: in the determinant notation `mq=u n_s`, `m=uP` (u a second multiplier, q the cofactor), (5) puts the short dyads inside the INTERSECT §6 (9) window `exp(L/exp(3w^.98))≤M≤exp(L/exp(.5w^.98))`; `x≍Xsu=p^{.05+o(1)}`. Use classes modulo `4suD≤L^3` instead of `4su`, with `mq≡−u` in this modulus. Since q is a unit there by roughness, this forces `u|m` and `D|b` for `b=(mq+u)/(4su)`. The u-side band product is unique and the remaining tests of block quotas go on the other cofactor after removing the bands, as in §7 there. The cell marks for `b²+4pf` are at most two and avoid `0,s−u` by the omissions in §2. There is no need to observe variable corrections on the c-column register: both g's are fixed when applying the estimate. The two rough β choices, height and interval restrictions are unchanged; the last block contains a prime above SIDESTEP's upper-subinterval cutoff by the argument for (5). The Perron split and Cauchy bound `x L^−499` there have room for the enlarged class count and normalization `x/(X_{i−1}/D)≪L²D` (`L^{30}` total losses suffice). Summing (10) over at most `S² 4^{d_{i−1}}≤L^{2+o(1)}` index pairs costs `≪L^−97`. Thus no new determinant uniformity is being assumed beyond those stated inputs.

Write `m̄=∑_{g|D}m_g`. The unsigned and diagonal estimates of MANY §§3–4 and SIDESTEP §2 give

    𝔼 1_Φ [∑_{s,g} I_s(M_{sg}−m_g)]² + 𝔼 1_Φ [∑_{s,g} Y_{sg}]²
       ≪ π S m̄ w^{O(1)} + O(L^−40).

Indeed the first variance has diagonal `≪π S m̄` by (9) since `d_{i−1}=o(w)`; the distinct-s above-S joint avoidances have relative error `O(1/S)` below `L^{10⁹}` and the medium tests separate with absolute error `O(L^{1−10⁹})`. The I factors are independent of these digits. For the second variance use (10) and the `O(w²)` multiplier bound at equal s. The CRT transfer errors for the unsigned terms are `O(L^−80)` per pair by SIDESTEP (3): primes at D have fixed digits, the remaining class costs are `O(D/X)` with `Z₀^{O(w^{3/2})}=X^{o(1)}` terms. MANY §4's lower sieve and bounded differences give `∑ I_s≫S/log S` off relative mass `O(L^−100)`, as `S^{1/50}>D` and the full period through S is `X^{o(1)}`. Now `S m̄=2^{d_{i−1}} E^{-1} exp(−B_i−σ_i+O(w^.98))`. Chebyshev and (4) give (8) before spacing (the `1/log S` sieve factor and the `O(w²)` weight per pair both fit inside `exp(O(σ_i))`) with an exception smaller than (7); `I<1` eventually.

For spacing use MANY §5 on J shifts, normalized arc length `2^{-J} exp(σ_i/2)`. Throughout that proof take its slack parameter `d_sp=⌊3σ_i⌋` (its target `2^{-w+d_sp/6}` becomes `2^{-J+d_sp/6}`), first-stage growth tolerance `d_sp/(100w)`, and keep `w^−.1, ⌈w^.1⌉` in its other stages. Since `J∼w` and `w^.982≤σ_i≤w^.99`, at least `d_sp/20` failures are needed, each of conditional probability `≤w^−.04`; `log(w/d_sp)≤.018 log w` eventually. This gives failure probability `exp(−Ω(σ_i log w))` uniform in translations. Multiply each shift by `E⁻¹ mod l` at the corresponding medium prime; these are still uniform independent nonzero digits given the exact hits. As in MANY §5 the second-digit transfer costs `O(L^−80)` per pair, so the expected number of failed pairs on Φ is at most

    π S m̄ exp(O(w^.98)−Ω(σ_i log w)) + O(L^−60).

Use Markov for loss of **half** the bound (8), not a union bound over the bank. This fits (7). The roots scaled by `E⁻¹` now meet the interval for `c/E`: `n<32X_i S`, so `X_i/(En)≥2^{−J}exp(σ_i)/32` and `n E 2^{-J} exp(σ_i/2)≪X_i exp(−σ_i/2)<|V_i|`. This proves the forward supply. ∎

## 5. Conditional inverse counting rule

Hereafter assume (Q). Fix the step, the preceding profile t and key f as in §4 and one `g|D`. Count *all* tuples

    b∈V_{i−1},   D|b,    F_f(b) of profile t,
    c∈V_i,       E|c,    Pq=4bs−1 | F_g(c),                         (11)

with P profiled as in (5), q prime `>Z₀`, s as in (3). There are no earlier-arrival conditions here. Write `u=u(c)` for the 𝓜 profile of `F_g(c)`. Use either one label `(P,s)` or two distinct labels `(P,s),(P′,s′)` at **the same q**. Let `j₀=1,2` denote the number of labels, `R=P` or `[P,P′]` their lcm, and `k₀=4Ds` or `4D[s,s′]`. Necessarily

    q≡−1/P  (mod 4Ds),    q≡−1/P′  (mod 4Ds′) if present.            (12)

Incompatible requirements give zero. In particular with two labels `P≡P′ mod D`; the size windows give `P′/P∈[1/5,5]` eventually. Retain both restrictions. The possible q lie in a bounded number of dyads `Q<q≤2Q` at `Q≍X S/P`, satisfying (Q) by (5). Enlarge the q and c intervals to these dyads and `0<c≤2X` as a pointwise upper bound **before** the signed Bonferroni expansion. Constants in this section may depend on r and `C_Q`.

Let `θ_v=ρ_g(v)/v` on the medium and band primes v, `Λ(R)=∏_{v|R}θ_v`. If zero there is no tuple. Independently at these primes sample uniform c-digits; let `𝔓_R` denote their law conditioned on `R|F_g(c)`. For **any** set 𝒰 of retained output profiles, also allowing the whole event `∑hw u_j>100w`, the number of `(q,c)` with the indicated labels in (11) and `u∈𝒰` is at most

    ≪ X Λ(R)/(E L φ(k₀)) · [ exp(−j₀ wI+O(w^.6)) 𝔓_R(u∈𝒰) + L^−500 ]. (13)

**Proof.** The model is a uniform c-digit and, independently, a uniform **unit** q-digit at each medium prime. The c-conditions `E|c, R|F_g(c)` and (12) are mandatory; all primes in `E k₀` are below 𝓜 and the bands. For a fixed extra list of hits specifying both digits where needed, apply (Q) with c modulus M the lcm of `ER` and its marked-prime product and q modulus K the lcm of `k₀` and its marked-prime product. Only `O(w)` primes are used, so both moduli are `≤Z` even with the large fixed truncation below. In particular `q>Q≥X/Z>Z≥M,K`, so `q∤MK`; the CRT count over complete c-periods has density `ρ_g(q)/(qM)` in any `a₀ mod M`. By GRH and partial summation for the split sign at q,

    ∑_{Q<q≤2Q, q≡v₀ mod K} ρ_g(q)/q
      = (1/φ(K)) [∫_Q^{2Q} dt/(t log t) + O(L^−1100)].

The projection with `ρ_g(q)−1` retains ramification at p; the relative power saving uses `K=p^{o(1)}`, `Q=p^{.05+o(1)}`. Thus the main term for each digit specification is its model probability times the **same** real factor `2X∫_Q^{2Q} dt/(t log t)≍X/L`, with error `O(X L^−1000)` times that probability. In particular overlaps of M and K do not identify their two digits.

Here are details on transferring exact profiles. On 𝓜 the incoming tests are the hit lists of

    (Pq+1)²+64pf s²,     (P′q+1)²+64pf s′²  if present.

Each gives at most two q-classes, including when a prime divides P (the constant then is nonzero by the §2 omission). At c-primes in R the forced hits are substituted before expansion. For the other hits use inclusion-exclusion for exact lists: specify the hit primes and which tests hit there, and exclude all hits at the remaining primes. Evaluate the latter exclusion by upper and lower Bonferroni at consecutive orders near `10⁴ w`. In the model the remaining union mass is `≤10w`, and the two bounds differ by at most `(10w)^k/k!` at that order k, times the mandatory and listed probabilities. The sums of absolute model probabilities of all terms after factoring out `Λ(R)/(E φ(k₀))` are `≤exp(30w)` for large p: at each prime there are the listed-hit and inclusion-exclusion options with total probability at most twice its hit probability. This applies also at forced c-primes where only q-hits are tested. For the output tail one can subtract the whole retained range from the test without c counts. In particular the (Q) error per class pair, multiplied by the number of specified pairs, is at most `C_Q X L^−1000` times the term probability. After the absolute sum this costs `O(X L^−970 Λ(R)/(E φ(k₀)))`. Both this and the truncation fit inside the stated additive remainder. This argument uses two-sided discrepancy, not an arbitrary constant upper bound on the positive terms.

Finally replace the incoming q-hit lists by j₀ independent uniform-digit `F_f` lists. At primes not dividing `PP′` each affine argument ranges over the field except for its constant, so single-hit probabilities differ by `O(1/v²)` by the omissions in §2. For two labels the two quadratics in q have no common complex root: comparing real parts forces `P=P′`, then imaginary parts force `s=s′`. Thus common roots modulo v are confined to prime factors of a nonzero resultant of log size `O(L)`. There, and at primes of `PP′`, use the crude `O(1/v)` error. (For one label ignore the primed data.) Total variation is `O(L^{1−10⁹})`, since elsewhere the two hit classes are disjoint and the independent simultaneous probability is `O(1/v²)`. The q-test is independent of c in the model. Apply (9) for the wanted probability and absorb the errors, proving (13). ∎

## 6. Which output profiles can be charged?

Call u good if retained, each `u_j≥a`, and

    ∑ h 𝒟(u_j−a) ≤ .001 δ_i².                                       (14)

Then

    I₀+.55δ_i ≤ I(u) ≤ I₀+O(δ_i),       Δ(u)≥.3.                    (15)

For the lower bound apply Jensen to the mean of `u_j−a`, using `𝒟(1−x)≥x²/2` for `0≤x≤1`. This mean is at least `1−.05δ_i`. Use the tangent to 𝒟 at 2, `a=1+δ_i+O(1/(hw))`, and `η=o(δ_i)`. For the upper bound use `𝒟(a+y)≤I₀+O(|a−1|+√𝒟(y)+𝒟(y))` for `1≤a≤1.1, y≥0`, by bounded derivative near y=1 and comparison away from 1. For Δ use the full prefix, whose value is `I(u)−B_i/w−∑ h 𝒟(u_j−a)`. This proves (15).

For any single P with `Λ(P)>0`,

    𝔓_P(u not good) ≤ exp(−.0009 w^{α_i}).                          (16)

Indeed the j hits per block are already present, and off P we have the independent model with the same block masses up to negligible changes. The proof of (9) for profile probabilities gives `exp(−w∑h 𝒟(u_j−a)+O(w^.6))` per retained profile; the tail above `100w` costs `O(L^−100)` by the unordered list bound with the forced primes removed. Summing proves (16). Also

    ∑_{P profiled} Λ(P) ≤ L exp(−B_i+O(w^.98)).                      (17)

Use the block masses `hw` with the errors of §2 and divide by `j!` per block: the leading log is `(1−η)w−B_i`, while the bands cost `O(K₀)`. Thus (13) with one label gives the total number of tuples (11) on nongood outputs at most

    ≪ X/(DE) exp(−wI−B_i−.0008 w^{α_i}).                             (18)

Here use `∑_{S/2<s≤S}1/φ(4Ds)≪w^{O(1)}/D` by Mertens; `I<1` absorbs the additive remainder. The change `.0009 → .0008` absorbs `O(w^.98)` since `i≥2` and `α_i>.98`. This is a relative tail estimate: the `B_i` cost has to occur on both sides of the comparison with (8).

## 7. Off-diagonal cost and iteration

For c in (11) let `ℛ(c)` count all such tuples at c, still with g fixed. For a good profile u, write `I′=I(u)`. We claim

    ∑_{c of profile u} ℛ(c)² ≤ X/(E D²) exp(w I′−2w I+O(w^.98)).     (19)

Each c has at most 21 possible giant primes q for sufficiently large p by `q=p^{.05−o(1)}`, `F_g(c)≪pL`. Cauchy therefore reduces (19) to the same-q count up to a constant. The diagonal is bounded by the unrestricted single-label count `≪X/(DE) exp(−wI+O(w^.98))` from (13),(17). By (2),(4),(15) we have `w(I′−I)≥.55wδ_i−Cwδ_{i−1}≥.5w^{(1+α_i)/2}≥log D+C′w^.98` for any fixed C′ eventually: `(1+α_i)/2≥.9925` and C comes only from launch or (15) for large p, so this fits. This is where the tilt in (3) is used.

For distinct labels use (13) with j₀=2. Summation over the two multipliers costs at most `w^{O(1)}/D` in the factor `1/φ(k₀)`: indeed `∑_{s,s′≤S}1/[s,s′]≪(1+log S)^3` by pulling out the gcd. We keep `P′/P∈[1/5,5]`, `P′≡P mod D`. The additive remainder is harmless even without these restrictions, since summing `Λ([P,P′])` over both products costs at most `∏_v(1+3θ_v)≤L^{6+o(1)}` on the medium and band primes.

The remaining P-sum with `Λ([P,P′])𝔓_{[P,P′]}(u)` is exactly an **unconditioned** independent c-digit expectation of the number of allowed ordered product pairs dividing `F_g(c)` at profile u. In that model let `A_M` count all profiled medium products dividing `F_g(c)` and `H_B` all profiled band products. These variables are independent. At any first product and any band part of the second, the second medium part has one required unit class modulo D and lies in a bounded number of dyads. Indeed P is a unit modulo D by (12), also immediate from its prime sizes. There are `A_M H_B` first choices, then `H_B` choices of the second band part and `O(W_D)` of its medium part. Thus the expectation is at most

    O(𝔼 H_B²) · 𝔼[1_u A_M W_D] ≪ L exp(w I′+O(w^.98))/D.                (20)

Indeed `𝔼 H_B²≤exp(O(K₀))` by the unrestricted divisor-pair product. Off (6)'s exceptions use `W_D≤exp(w I′+O(w^.9))/φ(D)` by (15), and `𝔼 A_M≤L exp(O(w^.98))` by (17)'s proof. On those exceptions use `W_D≤A_M` and Cauchy with `𝔼 A_M⁴≤∏_{v∈𝓜}(1+15θ_v)≤L^{30+o(1)}`. The exceptional `L^−100` suffices. This proves (20) and, restoring the `1/L` in (13), proves (19).

**Induction.** Use (7) on the arriving set of (2) at `i−1`; by (4) at least half the lower bound survives. Take one c per offered pair `(s,g)` for each surviving b. By (8) and pigeonholing the `2^{d_{i−1}}` keys, a single g gives at least

    X/(DE) exp(−w I−B_i−O(σ_i))

tuples. No conditioning on that g or choice of c has been used in (18),(19). Discard (18), then pigeonhole a good output profile u at a cost `exp(O(w^.1 log w))`. Cauchy with (19) gives at least

    (X/E) exp(−w I′−2B_i−O(σ_i+w^.98))

distinct c, since **both** powers of D cancel. This is (2) at i by (15). All multiplicative constants here may depend on i and r, fixed before p grows.

For a retained tuple set `A=bs`, `G=g`, `U=(A/g)c`, `k=(p+4gU²)/(4A−1)`. It is integral by `4A≡1 mod 4A−1` and `4A−1|F_g(c)`; `k≡3 mod 4`, `0<k<p`. Then `x=A V` where `(4A−1)V=p+(A/g)c²`, `(V,c)=1`. This gives the displayed credit A and debt c. In [CHARGE](../z129/CHARGE.md) §3 (2), `gU²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `k≥p^{.95−o(1)}`, `1<c≤p^{.05+o(1)}`, so both left sides are `≤p^{.7+o(1)}`. Thus this is an unrestricted minimum at k. The launch uses the same lock via MESH. The intervals in (1) force strict drops. This finishes the conditional theorem. ∎

## 8. What would actually be needed at q? (Assessment, except the implication sketches)

**Ranges.** It suffices to take the dyads `Q≍XS/P` covering the q-windows in §5 and `M=ER M₁`, `K=k₀ K₁` with `M₁,K₁` products of at most `11000w` distinct 𝓜-primes apiece, `M₁` coprime to R. Indeed there are at most `300w` listed hits before the truncation near `10⁴w`; only the compatible classes in §5 enter. Thus `log max(M,K)≪w L exp(−w^.98)`, a smaller range than `log Z` but still much larger than `log L`.

**One-sided and averaged versions.** For (13) a one-sided upper bound suffices **after** forming the observations: q is in (12), c in the zero class modulo E, `R|F_g(c)`, and the exact lists give t (on each incoming argument) and 𝒰 (on c). The required upper bound is the independent model times `X/L`, with the explicit mandatory factors in (13), not a claim of independence on an arriving subset. For raw AP counts, an upper bound with arbitrary constant does not transfer absences by this proof. A sufficient one-sided variant of (Q) replaces the continuous term inside the sum by the actual unrestricted c count at that q divided by M and assumes the upper bound `X L^−1000/(Z M φ(K))`. At fixed q-class, summing the upper bounds on all **other c-classes** yields the lower bound with the Z removed, since the centered terms sum to zero and `M≤Z`. The error in replacing the unrestricted total by its continuous mean after division by M is `O(Q/(M φ(K)))` by counting q in a progression, negligible here.

An averaged version also suffices. Keep only the dyads and classes used in (13). For each desired test 𝒰 (`not good`, unrestricted, or an individual good u), expand by the stated Bonferroni procedure. Let `Err(P,s;𝒰)` be the sum of absolute (Q) discrepancies over all terms and dyads used for one label, with multiplicity, and `Err(P,s;P′,s′;𝒰)` the same for two distinct labels. Only include compatible labels of the stated relative sizes. Uniformly at each allowed t,f,g it suffices to have

    ∑_{P,s} Err(P,s;𝒰) + ∑_{P,s,P′,s′} Err(P,s;P′,s′;𝒰) ≪ X L^−10.

Indeed these errors enter only by addition in (18),(19) and in the diagonal estimate there; `I<1`, `D,E=L^{o(1)}`. Cancellation of signed errors in each of those upper bounds would suffice too. The summation uses smooth P and P′ with the prescribed quotas, not all small multipliers. There is no request for two different giant primes to divide a given quadratic value.

**A weaker positive moment test (sufficient, not proved).** Require this uniformly at each step `i≥2`, each preceding key f and each `g|D` for the fixed banks D and E. For each `j₀=1,2` separately pool the compatible one- or two-label tags from §5 and their O(1) dyads, counting the enlarged q and c intervals. Observe at each tag only the incoming and outgoing **profiles**, merging counts above `100w` into a tail symbol for each polynomial. Give each atom mass μ equal to `X Λ(R)/(E L φ(k₀))` times its model probability in §5 (before the independent-copy replacement), plus that same prefactor times `L^−200`. Let ν be its actual count; omit `Λ(R)=0`. For `k=⌈w^.03⌉` it would suffice that

    ∑ μ (ν/μ)^k ≤ X exp(O(k w^.97)).                                 (MT)

Indeed `∑ μ≤X L^{O(1)}` by (17) and §7. By the Bonferroni argument of §5 **before** replacing q-lists (taking complements for any tail symbols), (Q) gives `ν≪μ` per atom, implying (MT) since `kw^.97≥w`. Conversely, for any union of atoms of mass at most B, with `B≥X L^−5`, Hölder bounds its count by `B exp(O(w^.97))`. Apply this to the total one-label count, (18), and the distinct-label part of (19) at each u. Their model upper bounds B from §§6–7 exceed that floor and transfer back to pre-replacement mass up to negligible cushions by §5's `O(L^{1−10⁹})` total variation, smaller than `L^−200`. The summed cushions cost `≪X L^−100`, since each tag has only `exp(O(w^.1 log w))` profile atoms. The loss fits (4),(18),(19). Thus no small *absolute* discrepancy is required by this test, only limited concentration. But a moment for a freely translated progression `c=z+jq` averaged over z is not this bound at the two actual roots: taking a supremum by the k-th moment alone loses `q^{1/k}`, far larger than the permitted factor.

**Scale barrier.** For fixed q and one root `z_q` write `c=z_q+jq`; there are `O(1+X/q)` possible j. Counting them in one class modulo M has endpoint error `O(1)` per root. Thus GRH for the q-classes plus this count gives (Q) with room if `M Q≤X L^−1100`, but at a single label `Q≍XS/P` already the required `M≥P` gives `M Q/X≫S`. Thus each class modulo Mq contains at most one c in range: the normalized interval length is `2X/(Mq)≪1/S`. For two coprime comparable parts `P,P′`, `MQ/X≫SP` is already super-polylogarithmic; extra prime tests can increase the ratio further. Heuristically, uniform independent lifted roots would give expected counts of order `X/(M φ(K)L)=p^{.05−o(1)}` per class pair with square-root fluctuations, much smaller than the allowed relative error `O(L^−999)`. This is not a proof of independence. I know no deduction from GRH or another standard hypothesis; the character estimates above control the counts of roots, not their positions.

Treating every frequency separately at moduli `M≤Z` would, for instance, be covered by power cancellation in q for incomplete quadratic-root phases `e(h (z_q−a₀) M⁻¹/q)` with inverse taken modulo q (apply the elementary discrepancy inequality to consecutive j, or smooth with the appropriate moving endpoints). I know of no estimate at `p=Q^{20+o(1)}` of this strength. A fixed positive power saving over Q would more than absorb all `Z^{O(1)}` costs. For scope only, the director's literature screen (not independently audited here) reports `O_{F,ε}(Q^{55/56+ε})` at fixed F in [Pouly, Hexagon 2612.08697](https://hexagonmath.org/abs/2612.08697) and a parameter range around `h≤Q^{1+o(1)}` in [Grimmelt–Merikoski, arXiv:2505.00493v2](https://arxiv.org/abs/2505.00493v2), not uniform control at the present quadratic parameter `4pg=Q^{20+o(1)}`. No fixed-discriminant theorem is being extrapolated. Even (Q) for no q-class condition and just c classes probes a distribution of lifted roots far beyond the spacing at logarithmic scales used in §4.

**Why separate the two costs?** Removing the incoming tests from (13) is not harmless. It drops a factor near `L^{−.386}` per incoming argument in the doubled-profile regime. And omitting `P≡P′ mod D` in (20) loses a factor D at the next debt, larger than its bank's entire number of subsets. Conversely (Q) alone supplies neither signed labels on actual b nor roots in the designated arc for them. The argument uses it only for **upper bounds on multiplicity and bad-profile loss**, including all possible c and without retaining the incoming selection. No conclusion here forces (Q), or reaches payment by making r arbitrarily large after fixing p.

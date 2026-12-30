# ONETAG — a common-mark deletion at the actual roots

## §0

Result: In [z132 QUADRATIC](../z132/QUADRATIC.md) the conditional descent only needs (A) for **`(U,K)=1`**, with the original (B). In addition one can require disjoint successive medium hit lists. This uses a bound for one extra medium prime at the actual translating root and in the prescribed q-progression, not a proof of the required two-sided discrepancy.

Label: PROVED relative to Brun–Titchmarsh (BT) and CRT in §2; §3 uses QUADRATIC §2's grid lemma, [z132 SMOOTH](../z132/SMOOTH.md) (17) and its inputs including Dirichlet GRH. The selection implication in §§3–4 is CONDITIONAL on the forward and other inputs of those notes (§0 of each, at `64dabdfcc`, including their unrefereed analytic adaptations), (A) restricted as above and (B).

Scope: Each prescribed sufficiently large hard prime, each fixed length. One exhibited Type II minimizer at each selected level, not every minimizer of that level or a minimum across levels. No integral triple, effective onset or priority claim.

Review: none.

Triage: NULL (conditional-input reduction; no record).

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

Here is the cost in the forward, unweighted exceptional-b measure of SMOOTH (7). For each `(P,s,g)` a q fixes at most one b and we need only boundedly many dyads. Dropping `φ(K)` in the denominator, summing over the splitting P by `∑1/P≤∑Λ(P)≤L exp(O(w^.98))` from SMOOTH (17), and then over at most `S 2^{d_{i−1}}` choices of `s,g` (`2^{d_{i−1}}=L^{o(1)}`), the new exclusions cost `≪X L^{−17}`. This fits (7), decreasing its absolute constant if needed since `I(t)<1` eventually. Thus (8) still holds with (1); as in QUADRATIC §6, after choosing one such c per offered pair and pigeonholing g the lower count is

    X/(DE) exp(−w I(t)−B_i−O(σ_i)),      B_i=(1−w^{−.02})w 𝒟(j/(hw)),

in the notation of SMOOTH §§2,4. The launch remains unchanged.

## 4. Why shared tests can be removed from (A)

In QUADRATIC §4 bound only nonregular tuples satisfying (1). Expand the positive q-majorant of its §3. For each resulting class K,v use the signed deviation `Z_ε` there with the primes of K removed as well as those of P. On a counted tuple this changes the statistic by `O(w L^{−10⁹})`: each medium prime of K marks a hit of (4), hence **not** of `F_g(c)` by (1). The threshold `T=wδ_i/(2(log w)²)` in that proof is unchanged, since the total centering error is still `O(w^.4)=o(T)` and the initial deviation exceeds `2T`. Now take the upper even moment over **all** `H(P)` pairs in that class, forgetting (1) after applying the threshold. In its expansion the nontrivial U satisfy `(U,KP)=1`. The independent centered-moment estimate and absolute coefficient bound of QUADRATIC §4 apply without change to this sublist. Thus its (5) for tuples satisfying (1) follows from (A) only off K. The crowded bound (6) may simply drop (1) and use (B) as stated. QUADRATIC §6 proves the claimed conditional iteration. In particular this does not charge a relative `exp(−w^.99)` error for an individual shared test: we changed the selection before taking moments.

**Screens.** F1: launch splitting at `3 mod 4` fails on odd unit squares; §2 is only an upper bound and need not fail there. F2: the lock uses `4bs−1` and the literal square coefficient 4, not a numerator-8 lift at 131 or 241. F3: prime p enters the gcd and inherited twists, no conclusion for 4545. F4: no payment on ★, López or II₁, in particular none predicted at 409, 2521 or 3361. All averaging is over auxiliary labels, primes and roots at this p, also for near-squares. This removes a prime-overlap cost in an unpaid descent, not the terminal B2 condition.

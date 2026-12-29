# KIT — small quotients on the actual preceding debts

## §0

Result (§§1–4): At every sufficiently large hard prime either CUT's two strict decreases occur with the modified spacing below, or the large-prime banks simultaneously cover **every quotient of order ≤exp(w^.1)** on actual earlier arrivals, `w=log log X`, `X=(log p)^1000`. Here one subset per quotient is allowed. At this first scale the earlier debts have size `exp(10⁸ log X · w)`. No claim of coverage in the full group.

Label: PROVED relative to [CUT](CUT.md) §§1–4 `31da71e96` and its §0 inputs, in particular the GRH prime-character estimate for Dirichlet characters (external Lean verification of Dirichlet GRH reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), the fixed-AP PNT, Mertens, reciprocity, CRT, Erdős–Turán, the dimension-one lower linear sieve, finite abelian Fourier analysis, elementary Hilbert-space inequalities and [z129 CHARGE](../z129/CHARGE.md) §3 at `a0563abc2`. Only the diffuse conclusion of §1 uses the internal adaptations of Hughes arXiv:2612.15815v1 in CUT §3 including the proof internals and its cited z131 inputs, unrefereed. The bank supply, earlier arrivals and quotient results do not use Hughes.

Scope: At each selected direct level minimize over both types, all lifts and all credits. On the concentrated side there are two **separate** populations of first transfers; a class in a proper quotient need not join them. No minimum over levels, iterative descent, payment at debt one or ES. Numerically vacuous (already `4·10¹⁰ (log(w^1.2))² < w^.05` in §1); no effective onset or priority claim.

Review: none.

Triage: NULL (pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch t of class 3 mod 4 at an odd unit square. Nor would CUT's negative bit be available. The character comparison on its own does not detect squares.|
|F2 numerator eight|The labels `4H−1`, the square 4 and corresponding lifts are used, not an additional even-factor prescription or a prediction at 131,241.|
|F3 composites|Prime p used in the twist and gcds. No prediction at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

All sampling, also near squares, fixes p. We use simultaneous information over many banks but **never multiply primes from different banks** to make a label. The remaining full-group problem would be a bridge to another unpaid level, not yet the tied payment test [z131 MICRO](../z131/MICRO.md) §5.

## 1. Cutting the incidences into banks

Let p be prime in `{1,121,169,289,361,529} mod 840`. At each direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, use the minimum debt over

    T₀=1 or p,    G|x,    u>0,    k|T₀+4Gu²,
    d=(u,x/G),    credit Gd,     debt u/d

in positive integers. Write `L=log p`, `X=L^1000`, `l=log X`, `w=log l`, and use

    Z=w^1.2,       T=exp(Z),       n=⌈T⌉.

At every sufficiently large such p at least one of the following holds.

* **Diffuse:** At least `X^(1−o(1))` distinct `X<b<2X` occur with three unrestricted Type II (`T₀=p`) minimizing lifts of (exhibited credit, minimum debt)

      (1,H) → (H,b) → (bs,c),    4b<H≤17X,   X/T<c<2X/T.

* **Banks:** With one common `g∈{1,2}` and odd `P=X^o(1)` there is a family of banks indexed by i, each with a debt `X<b_i<2X`, `4g|b_i`, and a set `A_i` of n distinct primes q in `(Q,2Q]`, `Q=32X/P`. Every `q∈A_i` satisfies

      Pq | b_i²+4pg,       Pq ≡ −1 mod 4g.

  Each such pair gives the first two minimizing lifts with `H=(Pq+1)/4`. Different banks at a common b are disjoint. With N the number of **all primes** in `(Q,2Q]`, for some `D≥1`,

      max_q #{i:q∈A_i} ≤ D,          ∑ᵢ |A_i| ≫ ND.                     (1)

  In particular there are `≥X^(.999−o(1))` distinct b, since at each b the total number of q is `O(L/l)` by size.

**Proof.** In CUT §§2–4 replace `Z=10w` by `w^1.2` and take `T=exp(Z)`, retaining `S=⌊T²⌋`, `U=exp(w^(5/4))`, `K=⌊√w⌋`. Write R, P, J and Ω as there. The same parameter check applies: `log(RP)≤4·10¹⁰ Z(log Z)²=o(log U)`, `l+Z=O(T)`, `K≥10⁵ log Z`, `l^.05/2≥Z(log Z)³` eventually. The progression, multiplier and frequency costs in CUT §3 stay within the same U powers (`4suRP≤U⁴`), K and the bands are unchanged, and `exp(−O(K))=T^−o(1)`. Thus the minor arcs, major arcs with the conductor saving on the large prime, unsigned truncation and the second moment there have unchanged margins. In CUT §4 the costs `T^−8,T^−100` and `T^−1.98` in the progressions are still `o(1/(ln))`, where `ln` here means `l·n`.

In CUT (5) count **only** the q retained by its discrepancy test and launch t condition. This still gives `≫|Ω|/l` incidences. Each q contributes `O(2^J/R)` incidences, by the same discrepancy bound `exp(−10⁷ Z log Z)=o(1/R)` and interval length `≤1/(32R)`; `|Ω|/l ≍ N 2^J/R`. If at least half the incidences have multiplicity `<n` at b, we have `≫|Ω|/(l·n)` distinct b, so CUT §§3–4 give the diffuse conclusion. Otherwise partition at each b of multiplicity `≥n` into sets of n, discarding the remainder, which retains at least half of this mass. This proves (1) with `D=C 2^J/R` for an absolute C. No upper estimate on the **mean** multiplicity is used to delete a high tail. ∎

## 2. A rough earlier arrival

We construct earlier debts `B′∈(Y,2Y]`, using any

    2l ≤ V=log Y ≤ 10⁸ l w,      Z₀=exp(10^−6 V/w),     J′=⌈V/(100w)⌉.

They will have no prime divisor `≤Z₀`. Here and below `V=o(L)` uniformly. Take `g′∈{1,2}` and `P′` the product of J′ distinct primes in `(l²,2l²]` split for `−pg′`, so `log P′=(.02+o(1))V`. There are enough by choosing among primes with `(2/r)=−1` as in CUT §2, since `J′=O(l)`. Put `Q′=32Y/P′`, `N′=# {primes in (Q′,2Q′]}`, `D′=2^J′`.

**Supply.** There is a nonempty family of pairs `(B′,q′)` with q′ a prime in that dyad, `m′=P′q′|B′²+4pg′`, `m′≡−1 mod 4g′`, and `B′` rough as above. Each pair gives a locked first arrow `(1,H′) → (H′,B′)`, `4B′<H′=(m′+1)/4≤17Y`. The count of pairs is `≫N′D′/l` and no q′ occurs more than `2D′` times. Give the pairs equal mass, and project to `B′` to define a probability law μ. For each integer `d>1`,

    μ{d|B′} ≪ l (1/d + Z₀^−900).                                  (2)

Thus the number of **distinct** earlier arrivals is `≫ Y D′/(P′ L l)`, since q′ multiplicity at a given B′ is `O(L/V)` by size. This is a lower bound, not an assertion that μ is uniform on the distinct debts.

**Proof.** On the whole dyad of split q′ for `−pg′`, impose CUT §2's launch t test with P′ in place of P and `H′=(P′q′+1)/4`, including the class mod `4g′`. Here `t∈(L⁸,L¹⁶]` exceeds every prime dividing P′; a factor of P′ in `(t+1)/4` still requires no exclusion. A positive proportion is retained: all GRH projections in CUT §2 apply, separately modulo P′ and at the launch moduli `≤8L³²`. Relative errors are exponentially small in V since

    (P′+8L³²)L² / √Q′ ≤ exp(−.4V)

for large p (logarithmic losses in V harmless). All the size checks for the two direct minima apply since `V=o(L)`: `x/k, Gu²` and debts are `p^o(1)`, `k=p^{1−o(1)}` in CHARGE §3, and the same algebra gives exact credits and gcds.

Before the t test, for any fixed d coprime to P′, ignore q′ dividing d, which cannot occur when `d|B′` since `B′²≡−4pg′ mod q′`. On the remaining split q′ the normalized discrepancy of the `2D′` roots `z/m′` of

    d²z² ≡ −4pg′ mod m′

has mean `O(Z₀^−999)`, using the full split population as denominator. Indeed truncate Erdős–Turán at `⌈Z₀^1000⌉`; at each positive frequency at most `O(V/w²)=o(J′)` primes of P′ divide the frequency. Omit the q′ factor from the absolute Fourier product. The P′ product of absolute cosines is defined for all q′, and as in CUT §2 its mean is at most `(1+o(1))2^{−(J′−o(J′))/2}` by relative uniformity on units modulo P′, independence there and the cosine second moment. The multiplier d only permutes units. This bound is `≤Z₀^−3000` eventually. The truncation and harmonic frequency sum give the claim. If d shares a prime with P′ then `d|B′` is impossible.

By Markov and a union bound, off `o(N′)` primes the discrepancy is `≤Z₀^−500` simultaneously for all `1≤d≤Z₀^100` coprime to P′ (here `q′>Z₀^100`). At such a q′ the counts of B′ in the prescribed interval divisible by d are

    2D′ (Y/(d m′) + O(Z₀^−500)),

by taking `z=B′/d`. Sieve out primes `≤Z₀` not dividing P′. This is the lower linear sieve with densities `1/r`, product `≫1/log Z₀` by Mertens, level `Z₀^100` and negligible sum of errors `O(D′ Z₀^−400)`. Its dimension-one upper product bound follows by inclusion in all primes. Hence `≫D′/l` roots survive (`log Z₀=O(l)`); they are already coprime to P′. Keep all such pairs with the t test also passed. This proves the claimed supply. For (2) use the **mean** discrepancy at the single d, even if d exceeds the sieve level. The count is `O(N′D′(1/d+Z₀^−999))` before any sieve or t restrictions, proving (2) by division. ∎

## 3. Comparing banks with many characters

Use any collection of banks of common size n on the N primes in `(Q,2Q]`, with overlap at most D as in (1). Write `W=∑ᵢ |A_i|`, `ρ=W/(ND)`. Let ν be any law of mass at most 1 on **distinct primitive** Dirichlet characters of conductors `≤exp(l³)` (the principal character has conductor 1). Allow zeros at primes not coprime to the conductor. Assume `X^.9<Q<X⁴`, and let `δ` bound each atom of ν. Then

    ∫ ∑ᵢ (|A_i|/W) |avg_{q∈A_i} χ(q)|² dν(χ)
        ≪ (1/(ρ√n)) (√(Nδ) + l¹⁰).                                (3)

**Proof.** In the N coordinates put `a_i=1_{A_i}/√n`, `u_χ=(χ(q))_q/√N`, and

    A=∑ᵢ a_i a_i*,            C=∫ u_χ u_χ* dν(χ).

By Cauchy and overlap, `‖A‖op≤D`, since `∑ᵢ |⟨a_i,v⟩|² ≤ ∑ᵢ∑_{q∈A_i}|v_q|²`. Thus `tr A²≤D W/n≤ND²/n`. For distinct primitive characters the product with the conjugate is nonprincipal, of modulus at most `exp(2l³)`. The GRH prime-character bound in CUT §1 and partial summation give `|⟨u_χ,u_ψ⟩|≪ l^9 /√N` (sum over **all** the primes, not over the split subset). These conductor costs involve l, not L. The diagonal costs at most δ after integration, hence `tr C² ≪ δ+l^18/N`. The left side of (3) is `N tr(AC)/W`. Apply Hilbert–Schmidt Cauchy. ∎

## 4. Every small quotient, separately

In the banks outcome of §1 take `V=10⁸ l w` in §2, so `Z₀=X^100`. For μ-almost all earlier arrivals and almost all banks jointly (i.e. product probability `1−o(1)` under μ and the weights `|A_i|/W`),

    |avg_{q∈A_i} χ(q)| ≤ 1−w^−4                                   (4)

for **all** nonprincipal characters of `G=(ℤ/B′)^×` of order `≤K₀=exp(w^.1)`. The same holds for any list of up to `n^.1` nonprincipal characters per B′ fixed independently of i, without the order restriction.

Indeed, the number of prime factors of B′ counted with multiplicity is `≤2·10⁶ w`. The local groups are cyclic since B′ is odd. Hence the number of characters of order at most K₀ is `≤K₀^{1+2·10⁶w}≤n^.1`. For any single position of the list (omit if absent), the induced primitive character has conductor d dividing B′ and `d>Z₀`. Its law has atoms `≪ l/Z₀` by (2). All bank primes are coprime to B′. Apply (3) with `ρ≫1` and Markov at `(1−w^−4)²`. Even summed over all positions the failure probability is `O(n^−.4 l¹⁰)=o(1)`. Independence of i here means only that the lists are specified before the product-law draw, not that p or the primes were randomly chosen.

**Coverage and what remains.** For any pair satisfying (4), in every quotient of G of order `≤K₀` the classes

    m=P ∏_{q∈S} q,            S⊆A_i, |S| odd,                         (5)

cover every element. More generally the same works on a quotient for which (4) holds on all nonprincipal characters, even of larger order. Indeed `P` and the q are units, and for uniform odd subsets the Fourier coefficient up to the factor `χ(P)` is

    ∏_{q∈A_i} (1+χ(q))/2 − ∏_{q∈A_i} (1−χ(q))/2,

where division by 2 is **per factor**. Its absolute value is at most `2 exp(−n/(4w⁴))` by `|(1±z)/2|²=(1±Re z)/2` for `|z|=1`. This beats even `1/(2Y)` since `n≫V w⁴`. Orthogonality now suffices. All (5) satisfy `m≡−1 mod 4g` by the common q class, and divide `b_i²+4pg`. Also `log m=O(nl)=o(L)`.

A hit on `−1` in **G itself** would give `B′|(m+1)/4`, since B′ is odd. Then append CUT §1's second level alone with `H=(m+1)/4`, `G_lift=g`, `u=(H/g)b_i`; `H≥B′>b_i` and the same CHARGE lock applies. Thus `H′→B′→b_i` would be two strict whole-debt decreases among unrestricted minima. This would not pay `b_i`. The necessity of a *single* S for the full group cannot be dropped. Indeed if this append fails for the products (5), some character χ of order `>K₀` must satisfy

    ∑_{q∈A_i} (1−ε Re χ(q)) ≤ 4 log(4Y),        ε∈{1,−1},          (6)

by the same Fourier bound, since otherwise the sum of absolute nonprincipal coefficients is less than 1. Its j-th power has the corresponding bound `4j² log(4Y)` with `ε^j`, by telescoping on the unit circle. This alone gives no upper bound for its order. It may depend on **both** i and B′; (3) has not charged such a choice.

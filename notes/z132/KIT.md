# KIT — small quotients on the actual preceding debts

## §0

Result (§§1–4): At every sufficiently large hard prime either the two strict decreases in §1 occur, or the banks of §1 cover **every quotient of order ≤exp(w^.1)** for a `1−o(1)` proportion of pairs `(B′,i)` under `μ×(|A_i|/W)` at `V=10⁸ l w`, the top of §2's range (`X=(log p)^1000`, `l=log X`, `w=log l`). Here `B′≍exp(V)` is the debt of a separately supplied locked arrow `H′→B′`; μ weights by incidence, not uniformly over distinct debts. The subset may depend on both quotient and target class. No single subset hitting −1 in the full group, hence no link from B′ to `b_i`, is asserted.

Result (§§5–6): At **polylogarithmic scales**, at least one of: diffuse (§1), §1 banks with A=1, or A=2 (§6). In A=1 the order bound above holds for `1−o(1)` of the pairs at `X,X²` with the §1 bank weights and β equal to μ conditioned on `I(B′)<n_*` (at least half its mass). In A=2 the order bound becomes `exp(10^−26 l/w³)` for `1−o(1)` of the pairs under the new bank weights and fresh incidence law at `X²,X⁴`. These destinations at X² are **not** the §1 b's at X; we do not impose `4g|b` or `R|b` there or obtain CUT's third level from them.

Label (§§1–6): PROVED relative to the **proofs** of [CUT](CUT.md) §§1–4 `31da71e96` and their §0 inputs, re-run as applicable at modified parameters, not an invocation of CUT's stated dichotomy. These include the GRH prime-character estimate for Dirichlet characters (external Lean verification of Dirichlet GRH reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), fixed-AP PNT, Mertens, reciprocity, CRT including multiplicativity of primitive conductors on coprime moduli, Erdős–Turán, the dimension-one lower linear sieve, finite abelian Fourier analysis, Jensen, elementary Hilbert-space inequalities and [z129 CHARGE](../z129/CHARGE.md) §3 at `a0563abc2`.

The §1 dichotomy as a whole is conditional on the internal adaptations of Hughes arXiv:2612.15815v1 including proof internals, unrefereed: the diffuse third lift needs CUT §3. At `Z=w^1.2`, `T=exp(Z)` we follow CUT §§2–4 including the cited z131 PRIMITIVE, DENSE, WIDE and CORREL proofs. The scale changes below are checked at the interface, not a new derivation of the Hughes machinery; CUT's reviews did not cover them. Without that machinery the diffuse case supplies just the first two lifts at many b. Bank construction, earlier arrivals and quotient arguments do not use Hughes. A=1 needs §1's banks; A=2 uses §§2,3,5 and the elementary coverage argument of §4, not §1.

Result (§7): In the §1 banks outcome at the longer scale of §4, with `μ×(|A_i|/W)` probability `1−o(1)`, pair products from one bank **generate the entire group** and (6) fails for every character of prime order `≤X^.01` or product of nontrivial local orders `≤X^.01`. Label: CONDITIONAL on the applicable §§1–4 inputs (including Dirichlet GRH, also used in §7.1) and additionally on **Dedekind ERH for all number fields** (external Lean verification reported in [z99 LIT_UPDATE](../z99/LIT_UPDATE.md) §1, unrefereed; no formalization or independent verification here), classical Kummer and abelian class field theory, conductor-discriminant and the uniform GRH explicit-formula bound specified in §7.2. No Hughes input here.

Scope: At each selected direct level minimize over both types, all lifts and all credits. On the concentrated side there are two **separate** populations of first transfers; generation with repetitions or a class in a proper quotient need not join them. No minimum over levels, iterative descent, payment at debt one or ES. Numerically vacuous (already `4·10¹⁰ (log(w^1.2))² < w^.05` in §1 needs `log w>760` on the large branch); no effective onset or priority claim.

Review: Independent cross-lab Opus, all ACCEPT-WITH-FIXES.

* [A](../../data/z132/xreview/REVIEW_KIT_OPUS.md) `907faa735` and [B](../../data/z132/xreview/REVIEW_KIT_OPUSB.md) `14f8e4ae9` on `99b57a0c9` §§0–4: bank counting and parameter interfaces, rough supply, frame, coverage and append algebra. Toy checks included odd-subset identities, frame inequalities and 462 and 28,234 lift identities respectively, not minimality.
* [C](../../data/z132/xreview/REVIEW_KIT_OPUSC.md) `e0d7595ea` and [D](../../data/z132/xreview/REVIEW_KIT_OPUSD.md) `37739efb3` on `d08def5d9` §§5–6 and §0 additions: tensor lemma, both attempts, support ranges, (3), supply interfaces and bridge. Toy checks included conductor products, phase inequalities and Fourier identities; not full reviews of §§1–4.
* [E](../../data/z132/xreview/REVIEW_KIT_OPUSE.md) `18ccf8fad`, [F](../../data/z132/xreview/REVIEW_KIT_OPUSF.md) `7f313d872` and [G](../../data/z132/xreview/REVIEW_KIT_OPUSG.md) `40ec121ad` on `5f6d09278` §7 and §0 changes: ambient counts, Kummer identification, ramification, conductor and error budgets, Fourier test, generation and §4 interfaces. Toy checks included power symbols and exceptional twists. All three identified the missing union in §7.3 for nonconstant order tuples, corrected below.

* [H](../../data/z132/xreview/REVIEW_KIT_OPUSH.md) `cce9bd46b` on `b5cf31d64`: re-audit of §7.3 (union fix confirmed, bounds unchanged), §7.2 (including the explicit-formula input as stated) and §0, also the §7 preamble and §7.4 tail. Not a re-audit of §§1–6, §7.1 or the rest of §7.4.

The post-review edits to §§1, 5 and 6, including the new **List limit** paragraph, remain unreviewed. These audits do not include a reproof of the inherited lock or Hughes machinery, independent verification of the GRH inputs or uniform explicit-formula source, external Lean checks, effective onset or priority. CUT and review links resolve on integration; pins identify the texts on separate branches.

Triage: NULL (pointwise partial transfer; §§5–6 shorten the scales for the bounded-order quotients, not necessarily §4's arbitrary lists; §7 works only at the longer scale).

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

**Proof.** In CUT §§2–4 replace `Z=10w` by `w^1.2` and take `T=exp(Z)`, retaining `S=⌊T²⌋`, `U=exp(w^(5/4))`, `K=⌊√w⌋`. Write R, P, J and Ω as there; D here denotes overlap, not the square bank inside CUT's R. The same parameter check applies: `log(RP)≤4·10¹⁰ Z(log Z)²=o(log U)`, `l+Z=O(T)`, `K≥10⁵ log Z`, `l^.05/2≥Z(log Z)³` eventually. The progression, multiplier and frequency costs in CUT §3 stay within the same U powers (`4suRP≤U⁴`), K and the bands are unchanged, and `exp(−O(K))=T^−o(1)`. In particular `log(Xsu)=(1+o(1))l`, `S²=U^o(1)` and `1/(S exp(−O(K)))=T^{−2+o(1)}`. Thus the displayed margins in CUT §3 for the minor arcs, major arcs with the conductor saving on the large prime, unsigned truncation and the second moment still suffice at this interface. In CUT §4 the costs `T^−8,T^−100` and `T^−1.98` in the progressions are still `o(1/(l·n))`.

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

A hit on `−1` in **G itself** would give `B′|(m+1)/4`, since B′ is odd. Then append CUT §1's second level alone with `H=(m+1)/4`, `G_lift=g`, `u=(H/g)b_i`; `H≥B′>b_i` and the same CHARGE lock applies. Thus `H′→B′→b_i` would be two strict whole-debt decreases among unrestricted minima. This would not pay `b_i`. Coverage in all the small quotients does not imply a hit on −1 in G. At a pair satisfying (4), if **no** product (5) is `≡−1 mod B′`, some character χ of order `>K₀` and some `ε=ε(χ)` must satisfy

    ∑_{q∈A_i} (1−ε Re χ(q)) ≤ 4 log(4Y),        ε∈{1,−1},          (6)

by the same Fourier bound, since otherwise the sum of absolute nonprincipal coefficients is less than 1. Its j-th power has the corresponding bound `4j² log(4Y)` with `ε^j`, by telescoping on the unit circle. This alone gives no upper bound for its order. It may depend on **both** i and B′; (3) has not charged such a choice.

## 5. Multiplying characters, keeping the bank fixed

Stratifying by conductor lets us charge only the corresponding number of possible supports. To make that work with the elementary `O(L/V)` multiplicity loss, either we reduce that loss on half of the §2 population, or the very same population supplies much larger destination banks for a second attempt. We first give the character estimate used on both attempts.

Use the notation of §3 with `ρ≫1/l`, `log n≥w^1.2`. Let β be a probability law on odd integers `B∈(1,2X⁴]` with at most `2·10⁶ w` prime factors counted with multiplicity, and assume

    max_{primes z} β{z|B} ≤ exp(−c l/w)

for some absolute `c>0`. For each B, before choosing a bank, give a list of at most J nonprincipal characters mod B. In any one position (skip B if absent) suppose that the law of the inducing primitive character has atoms at most `exp(−h)`, where `c′l/w ≤ h ≤ l` for some absolute `c′>0`. Set `r=⌈10l/h⌉` and assume

    r log J ≤ (log n)/8.                                             (7)

Then for sufficiently large p (depending on c, c′ and the lower constant in the ρ bound), with probability `≥1−w^−3` under β and the independent bank weights `|A_i|/W`, all characters on the list satisfy

    |avg_{q∈A_i, q∤B} χ(q)| ≤ 1−w^−4.                              (8)

**Proof.** Suppose the failure probability is `>w^−3`. Sample r independent B's at a **common** i. By Jensen, with probability `>w^(−3r)` each B has some failing position. Require the r moduli pairwise coprime. This deletes at most `O(r² w exp(−c l/w))=o(w^(−3r))` by independence and the prime-factor count. There is a tuple of fixed positions with joint failure and coprimality probability at least `w^(−3r)/(2J^r)`.

Take the law ν of the product of those r primitive characters, retaining only coprimality and the existence of the positions, **not** any test based on i. This is primitive of conductor the product of the r conductors, by CRT. It is of conductor `≤(2X⁴)^r≤exp(l³)` eventually. A given product permits at most `r^{2·10⁶ r w}` assignments of the prime powers in its conductor to r slots, and each assignment determines each primitive character by restriction to the local factors. By independence each atom is therefore at most

    r^{2·10⁶ r w} exp(−r h) ≤ X^−9.

On the joint failure event the mean of the product on the whole bank has absolute value `≥1/2`. Indeed each failing character on its available primes has mean squared distance from a unit constant `<2w^−4`, choosing its mean phase. On the common available primes the product differs from the product of these constants by at most the sum of the individual distances; normalized by n the total difference is at most `r√2 w^−2=o(1)` by Cauchy, using the absolute lower constant c′ to ensure `r=O(w)`. There the primitive values agree. Each B has at most four bank prime divisors because `B≤2X⁴` and `q>X^.9`. The removed primes cost at most `8r/n` in the whole-bank comparison, even if some primitive values are nonzero there. Thus (3) and Markov bound the joint probability by `O(l¹¹/√n)`, smaller than `w^(−3r)/(2J^r)` by (7), `r=O(w)` and `log n≥w^1.2`. Contradiction. ∎

## 6. Two attempts within fixed powers of X

At least one of the following holds: the §1 diffuse conclusion; the §1 banks with A=1 below; or A=2 below (using only §§2,3,5 and the elementary coverage argument of §4, independently of §1 and Hughes). For the two bank cases write `X₀=X^A`. At each destination `X₀<b_i≤2X₀` there is a locked first arrow as in §1 and the bank primes satisfy `Pq|b_i²+4pg`, `Pq≡−1 mod 4g` with common `g∈{1,2}` and common odd P. We require `4g|b_i` only in A=1. Write B for the earlier arrival in `(X₀²,2X₀²]` supplied by §2: `B=B′` at X² in A=1, `B=B″` at X⁴ in A=2. For a `1−o(1)` proportion of pairs under the laws below, (8) holds simultaneously on all nonprincipal characters modulo B of order at most

    K₁=exp(w^.1)           if A=1,
    K₂=exp(10^−26 l/w³)    if A=2.                                   (9)

Consequently (5) with `S⊆A_i∖{q:q|B}` covers every quotient of `(ℤ/B)^×` of order at most the corresponding bound, separately. More precisely in the two cases:

**First attempt.** Use §2 with `Y=X²`, so `Z₀=exp(2·10^−6 l/w)`. Set `n_*=⌈exp(10^−8 l/w)⌉` and denote by `I(B′)` the number of counted q′ for that B′. If at least half the pairs have `I(B′)<n_*`, invoke §1. Either its diffuse conclusion holds or we use its banks, `A=1`, with β equal to μ conditioned on this restriction and the product law of β and the bank weights of §4. The prime probability bound of §5 follows from roughness and (2), and the factor count from `log(2Y)/log Z₀ ≤ 2·10⁶ w`.

For any `d>1` coprime to P′, the number of possible B′ divisible by d is at most `D′(Y/(P′d)+1)`: they are in `D′` classes modulo P′. With the new multiplicity bound and the §2 lower count this gives

    β{d|B′} ≪ n_* l² (1/d+P′/Y).                                    (10)

If d shares a prime with P′ the probability is zero. In applying (10) the loss is `n_*`, **not** `L/V`, and P′ cancels from the first term.

Divide the characters under test by conductor into lists indexed by

    Z₀^j ≤ d < Z₀^{j+1},      1≤j≤2·10⁶ w.

There is no smaller nonprincipal conductor. Ignore empty ranges with `Z₀^j>2Y`. In this list the atom bound of §5 holds with `h=min(l,.39j log Z₀)` by (10): `log(P′/Y)=−(1.96+o(1))l`, `log n_*=(.005+o(1))log Z₀` and `2 log l + O(1)=o(log Z₀)`, absorbing the implied constant. Each character in the list is supported on at most j of the prime factors of B′. There are at most `(1+2·10⁶w)^j` support choices, and for each given order at most `K₁^j` choices of local characters there, by cyclicity even at prime powers. Thus `J=⌈(1+2·10⁶w)^j K₁^{j+1}⌉` suffices. Here `r=O(w/j)` and

    r log J = O(w (log w + w^.1)) = o(log n).

Apply (8) on each list: the total failure probability is `O(w^−2)`. This proves (9) in the first case.

**Second attempt.** Otherwise at least half the §2 pairs at `Y=X²` have `I(B′)≥n_*`. Make **these** B′ the destinations `b_i` at `X₀=X²`, with `g,P,Q` now the parameters `g′,P′,Q′` of that §2 application. As in §1, partition their q′ into banks of size `n_*`, discarding the remainder at each b. From §2 the retained mass is `≫N′D′/l` and the overlap is `≤2D′`, giving `ρ≫1/l`. In particular `X^.9<Q′<X⁴`. No assertion that the original b's have these larger banks is needed.

Take the earlier arrow `H″→B″` from a **fresh** application of §2 with `Y=X⁴` and β its entire incidence law μ, independently of the new bank weights `|A_i|/W`. We have `Z₀=exp(4·10^−6 l/w)`. Roughness and (2) give the required prime probability bound and even for arbitrary lists the atom bound with `h=10^−6 l/w` since every nonprincipal conductor exceeds Z₀. Again B″ has at most `2·10⁶ w` prime factors with multiplicity. With `r=⌈10⁷ w⌉`, even `J=⌊exp(10^−18 l/w²)⌋` gives `r log J≤(log n_*)/8` for large p. The full list through order K₂ has size at most `K₂^{1+2·10⁶w}≤J`. Apply §5 with `n_*` in place of n, proving (9) for `A=2` under this new product law.

**Class and size checks.** In both cases P has only prime factors below the roughness threshold for the current B (`O(Z³⁰)` or `≤2l²`). The removal `q|B` costs at most four primes per bank as in §5, leaving at least `n−4` or `n_*−4`. The argument of §4 with these lengths and (8) therefore still gives the stated coverage. The logs of the label products are `O(l·max(n,n_*))=o(L)`, and `4g|m+1` in each case. The large-P bank in case 2 need not have `4g|b_i`; that restriction was not used in (2) of CUT or in the bridge. The earlier arrow is `H′→B′` or `H″→B″` respectively, both debts at most `17X⁴`; a full-group hit would append a strict decrease to `b_i` by a whole power of `X₀`. This last assertion concerns debts, **not** the size of the new credit `(m+1)/4`. No such hit follows yet: (6) only forces the obstructing character to have order above (9), even in the large-bank case. ∎

**List limit.** If the bank size is `n₀`, the number of distinct prime divisors available gives `log n₀≤(.001+o(1))l`, whereas `log φ(B)≥(2−o(1))l` by roughness. Even `log J≤(log n₀)/(8r)` in (7) cannot approach the logarithm of the full character count. With the crude `K^{1+2·10⁶w}` list allowance, this route to all orders through K can afford only `K≤exp(O(l/w))`. A character chosen after seeing both B and i is not controlled by merely applying (3) to a list chosen before i.

## 7. Exact generation at the longer scale

Use the §1 banks and **§4** product law (`V=10⁸ l w`, `Y=exp(V)`, `Z₀=X^100`). We use **Dedekind ERH**, not just the Dirichlet prime bound. With probability `1−o(1)`:

1. The products `qq′` of distinct members of the bank generate `G=(ℤ/B′)^×`.
2. No nonprincipal character χ of **prime** order `≤X^.01` satisfies (6). The same holds for any nonprincipal χ with product of its nontrivial local orders `≤X^.01`.

This rules out exact subgroup containment for all pair products, not a simultaneous choice of exponents 0 or 1. We do not obtain assertions 1–2 at the §6 scale: there `Z₀<X`, so the bank primes need not lie below all the prime factors of the earlier debt, and `U≥Z₀` no longer supplies the margin in §7.3. In §7 only, D denotes a dyad product, h a sample size and r a prime index.

### 7.1. Ambient upper bound and large repeated prime indices

Write `P₀=P′`, `D₀=D′` from §2. B′ lies in one of `D₀` fixed unit classes modulo P₀. By the multiplicity bound and the supply in §2, any set of `≤(D₀Y/P₀) X^−.005` such integers has μ-mass `O(L l X^−.005)=o(1)`. Recall `P₀=Y^{.02+o(1)}`. We may assume B′ squarefree: for `z>Z₀` prime, `z²≤Y/P₀`, count multiples of `z²` in each class at cost `≤3Y/(z²P₀)`; for `z²>Y/P₀` use `2Y/z²` without classes. The summed costs fit the displayed bound.

We can also exclude a prime `r>X^.01` dividing both `z₁−1,z₂−1` for distinct primes `z_j|B′`. First for `r>Y^.05` count without the classes: `∑_{1<z≤2Y,z≡1 (r)}1/z ≪ V/r`, so the sum over r of the two-factor cost is `O(Y^.95 V²)`. For the remaining r take dyads `z_j∈(U_j,2U_j]` starting at `Z₀`, `D=U₁U₂≤2Y`. There are `O(V²)` choices. Ignoring primality costs `O(U_j/r)` choices on each nonempty dyad, since `r<2U_j`. For `D≤Y/P₀` the complementary integer `e=B′/(z₁z₂)` costs `≤3Y/(DP₀)` per class by CRT. Thus summing over r costs `O((Y/P₀)X^−.01)` per dyad and class.

For `D>Y/P₀` fix `e≤2Y/D` coprime to P₀. Drop both distinctness and the coupling `Y<ez₁z₂≤2Y` **before** expanding, which only increases the nonnegative count. Impose the resulting product class on `z₁z₂` by Dirichlet characters ξ modulo P₀. The principal part costs `O(D/(φ(P₀)r²))`; for nonprincipal ξ the sum of `ξ(z_j)` over primes in each dyad `≡1 (r)` is `≪√U_j V³` by projecting the class mod r and using Dirichlet GRH (`r∤P₀`, so all twists remain nonprincipal). The nonprincipal error after summing and dividing by `φ(P₀)` is `O(√D V⁶)` per r. Even after multiplying this latter bound by `Y^.05`, it is `o(D Y^−.3)`. Summing the main parts over r and using `P₀/φ(P₀)≪ V` gives the same sufficient saving as above up to powers of V. These bounds prove the exclusion after summing classes, dyads and e.

### 7.2. A local Fourier estimate on a prime factor

Fix one bank, and any `h=⌈10l⌉` distinct primes `q₁,…,q_h` in it; `X^.9<q_j<64X`. For `a∈{−1,0,1}^h` put `A_a=∏ q_j^{a_j}`. For any dyad `Z₀≤U≤2Y`, `2≤s≤X^.01`, and character ξ modulo P₀, define

    S_s(a,ξ;U) = ∑_{U<z≤2U, z prime, z≡1 (s)} ξ(z) ∑_{ord θ=s mod z} θ(A_a).

Rational arguments use inversion in the units. We have `|S_s|≤2U` trivially, and

    |S_s(a,ξ;U)| ≪ √U X^.2                                            (11)

unless `a=0` and `ξ∘Norm` is principal on the cyclotomic field `K=ℚ(ζ_s)`. For each s there are at most `φ(s)` exceptional ξ: on rational primes `z≡1 (s)` prime to P₀ such a ξ is trivial, hence it factors through `gcd(s,P₀)` by Dirichlet's theorem and CRT.

**Proof.** Each z in the sum splits completely in K. Fix an embedding `ι:K→ℂ`. The `φ(s)` degree-one primes 𝔷 over z identify the s-th roots of unity with those mod z in all possible ways, so `ι((A_a/𝔷)_s)` as 𝔷 varies are exactly the values `θ(A_a)` in the inner sum, including multiplicity. For `a≠0` the extension `K(A_a^{1/s})/K` is cyclic of degree s: at any q with nonzero exponent the valuation is `±1` since `q∤s`, forcing total ramification. The corresponding Hecke character times `ξ∘Norm` is nonprincipal, since q does not divide P₀. For `a=0` just take `ξ∘Norm`.

Here are the uniformity details. Reduce the exponents mod s to obtain a positive integral radicand with log `O(s l²)`. The relative discriminant divides the binomial polynomial discriminant, of absolute norm with log `O(s³ l²)` by `[K:ℚ]≤s`. Conductor-discriminant bounds the symbol conductor by this relative discriminant in norm; the norm-lift of ξ has finite conductor dividing `P₀𝒪_K` (a principal unit congruent to 1 there has norm 1 mod P₀, with the appropriate infinite signs). Also `log |disc K|≤s log s`. Dedekind ERH implies GRH for these finite-order Hecke characters by abelian factorization. We use the following uniform classical GRH explicit-formula input for the **primitive** nonprincipal Hecke character of conductor 𝔣 (cf. Iwaniec–Kowalski, *Analytic Number Theory*, Ch. 5, Thm 5.15, applied to the Hecke L-function; Lagarias–Odlyzko, *Effective versions of the Chebotarev density theorem*, 1977, Hecke explicit formula). The log-weighted sum over prime ideal powers of norm in `(U,2U]` is

    ≪ √U (log(|disc K| Norm 𝔣) + [K:ℚ] log(2U))²

with an absolute constant, also for partial dyads. This is the bound assumed here, not a quotation from z126 UNROLL §11; the exact theorem numbering and degree dependence in the cited sources have not been independently checked here. Prime powers of exponent ≥2 and primes of residue degree ≥2 cost `O(s√U log²(2U))` by counting underlying rational primes. Remove the omitted ramified and imprimitive factors over primes dividing `sP₀∏q_j`; at degree one they lie below U, and at higher degree they are already covered by that error (at most `s(ω(s)+ω(P₀)+h)` prime ideals). Partial summation gives (11) since `V=10⁸ l w` and `s≤X^.01`. No Chebotarev assertion with a fixed-field implicit constant is used. ∎

### 7.3. Averaging the near-character test

It suffices to handle squarefree B′. Any nonprincipal χ in assertion 2 is a product of local characters of orders `s_j>1` supported at distinct primes `z_j|B′`, `1≤j≤k`, `k≤2·10⁶ w`. The tuple of orders is either constant equal to a prime `≤X^.01` or has product `≤X^.01`. For fixed k there are at most `X^.01 + X^.02(π²/6−1)^k` ordered tuples: in the product case sum the majorant `X^.02/(∏s_j)²` over all `s_j≥2`. There are also `exp(O(w²))=X^o(1)` choices of k and dyads `(U_j,2U_j]` starting at `Z₀`. Put `D=∏U_j≤2Y`. For fixed `ε=±1` and the sample in §7.2 use the nonnegative weight

    F(χ)=∏_{t=1}^h [(1+ε Re χ(q_t))/2].

Expanding gives `∑_a c_a χ(A_a)`, `c_0=2^−h`, `∑|c_a|=1`. For fixed orders, dyads and sample, sum F over all tuples of support primes and local characters, with an optional twist `ξ(∏z_j)`. We may enlarge to allow repeated primes **before** any Fourier expansion of the nonnegative count, interpreting χ as the product even then. The resulting twisted sum factors as

    ∑_a c_a ∏_j S_{s_j}(a,ξ;U_j).

Its nonconstant (`a≠0`) terms cost `≤√D (C X^.2)^k` by (11). For the constant term exclude the **union over all j** of the exceptional lists for `s_j` in §7.2. Testing only `s₁` would miss twists principal after norm-lift to a different cyclotomic field. Outside the union **every factor** satisfies (11), giving the same product bound. In the prime-order case all lists coincide, so their union has size at most `φ(s₁)≤X^.01`. In the product case its size is bounded by

    ∑_j φ(gcd(s_j,P₀)) ≤ ∑_j s_j ≤ ∏_j s_j ≤ X^.01,

where `u+v≤uv` for integers `u,v≥2` gives the middle inequality by induction (equality for one entry). For each ξ in the union use the trivial constant-term bound `2^−h 2^k D`. The square-root product bound above is `≤D X^−40` by `U_j≥X^100`; when `D>Y/P₀` it is also `≤D Y^−.45` by `k≤2·10⁶ w`.

For `D≤Y/P₀`, the complementary integer e costs `≤3Y/(DP₀)` per class of B′, as in §7.1. Use the unrestricted sum of the nonnegative weights over supports (ξ principal). For `D>Y/P₀`, fix any `e≤2Y/D` coprime to P₀, again dropping the coupling `Y<e∏z_j≤2Y` before expansion, and impose the product class by averaging the twisted sums over ξ. Thus the respective costs per class, including e, are at most

    (3Y/P₀) (X^−40 + 2^{k−h}),
    2Y (Y^−.45 + X^.01 2^{k−h}/φ(P₀)).

Since `2^−h≤X^−6`, even summing over order tuples, k, dyads, signs and classes gives `O((D₀Y/P₀) X^−5)`. This is uniform in the h distinct q's. In particular it holds for their uniform average without replacement. If (6) holds, the averaged weight for that χ and sign is at least `1−2h log(4Y)/n>1/2` by the union bound on the deficits. Hence the number of exceptional B′ fits the budget of §7.1, **uniformly for each bank**. This proves assertion 2 after passing to μ.

### 7.4. Finishing generation

If pair products do not generate, there is a nontrivial character of prime order r killing all of them. Its values on the bank are then all the same sign, since there are at least three primes. This is excluded for `r≤X^.01` by assertion 2. At larger r, off the §7.1 exceptions, at most one cyclic prime component of G has order divisible by r. All order-r characters have the same kernel. For each B′ choose a single representative per such r **before choosing the bank**. There are `O(V)` choices, fewer than `n^.1`. Killing all pair products would give modulus-one average on the bank for the representative too, contrary to §4's arbitrary-list conclusion outside `o(1)` pair probability. This proves assertion 1. ∎

Generation does not bound the number of times a bank prime needs to be used. On these good pairs (6) could still occur for a composite order with product of nontrivial local orders `>X^.01`, or for a prime order `r>X^.01` at a character other than the chosen representative. The representative itself is excluded by (4), since `4 log(4Y)/n<w^−4`. A near obstruction need not pass to a generator with the same kernel: raising to a large power can destroy the concentration.

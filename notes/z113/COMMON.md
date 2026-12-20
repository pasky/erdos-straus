## §0

Result: At prime `p≡1 (8)`, `h∈{4,8}`, at **any** even delay the four sign factors of a common pair on the positive branch satisfy `max < 4p⁷ min³`, and infinitely many HINGE2 B, B′, B″, one-defect E and **Theorem 5 below** supplies can use **one joint set of primes** from which no common pair can be made, even using their multiplier primes and **all** primes common to the two mark integers. Even with unrestricted new primes the selected k have no common pair at k or at moderately sized near-multiples (§19, last corollary). C's labels can join the set under Dickson in its prime domain. There are at most `C_p^{|S|+1}` common pairs supported on a prescribed set S on **one sign side only**, independently of the sizes of those primes (Theorem 13). Through multiplier Z there are at most `exp(O_p(√log(2Z)))` triples even without fixing any prime support or phase (Lemma 16, retaining the nondegenerate conic).

Result 2: At every fixed prime `p≡1 (8)` a prime multiplier k can accompany a common product `P≥k^{3/2−ε}`, one **identical** label and two prime-power changes to the other, retaining both full marks and the single-defect residual congruence with a changed exponent matrix; even this P is **provably too small** to contain any common pair at the same k (Proposition 6). The nondegenerate prime-k two-exponent bridge fails outright at deep phase at 241 and 5569.

Result 3: A quotient test on a **partial** overlap pays numerator four only; it can work at the first positive determinant even with both input marks at `8/241`, and there with arbitrarily large prime multipliers subject to Dickson. Its first output test is an HJ certificate, not a way around B2. Separately, a shallow common pair can pay on (★) via RAW §14 while missing HINGE2 A's divisor test (end of §10).

Result 4: For an odd prime-power multiplier, equal product square classes and `FG<Q+1` force coincident unordered labels, where F,G are the sum quotients and Q is the least nonresidue; the threshold is sharp at arbitrarily large Q (p chosen last) and also at the fixed failure `8/241`. A unit label permits payment for four even on the first boundary at deep phase, but this entire unit-label criterion already misses 2521. For exact sums and coordinatewise square-class agreement, unequal pairs require a cofactor of at least `(Q+3)/2`, or `Q+2` with parity alignment, off the largest prime power. Both cutoffs are sharp.

Result 5: At a fixed p, sufficiently large k admits **at most one** unordered common pair, conditionally on rational truncated Vojta. Thus even composite k cannot give an unbounded nondegenerate two-exponent bridge under that hypothesis. Unconditionally two pairs at unbounded k require a power-scale separation in the *height of the ratio* of their conic parameters.

Label: PROVED (elementary obstruction §§1–2,4; §3 relative to CONTACT §11 and MIRROR §§7,11 including the number-field Subspace Theorem; §§17–19 also relative to Evertse's quantitative Subspace Theorem and, in §19, the inputs of Result 2; old supplies relative to the prime inputs of HINGE2 §5); CONDITIONAL for C on Dickson as in §§5,18. Result 2 PROVED rel. Siegel–Walfisz, quadratic reciprocity, Bombieri–Vinogradov, linear and upper-bound sieves, Brun–Titchmarsh; see §§6–9. Result 3 PROVED rel. quadratic reciprocity, DEDEKIND_ES §4, HINGE2 §11 and RAW §14, with the §11 infinite example CONDITIONAL on Dickson for five forms. Result 4 PROVED (elementary identity; relative to quadratic reciprocity, CONTACT §11 and DEDEKIND_ES §4 for transfer, ray class prime theorem and Dirichlet for sharpness). Result 5: §15 CONDITIONAL on (V) as specified there; §16 PROVED relative to Siegel on integral points, both also relative to CONTACT §11 and MIRROR §7.1.

Scope: Reuse allows changing powers, partition, common multiplier, orientation and even delay, on the primes of the four supplied labels in §§4–5, and their union over the selected supplies including the prime multipliers and mark-gcd primes of B/B′/B″/E and Theorem 5 in §§18–19. No automatic use of the factors of C's multiplier. The external-prime corollary concerns a restricted set of **replacement multipliers**. Counterexamples to an implication from the supply properties, **not** exclusion for every B or B′ instance. No supply meeting the coincidence condition: Theorem 5 has large FG and HINGE2 C lacks the square class. No impossibility for a new prime supply or for ES.

Finite controls: CERTIFIED for the four displayed pairs of rows at `8/241` in §§11,13,14 by Python trial division and direct modular powers, independently replayed by RCOMMON. The same script and an independent reviewer replay check the additional RAW example at 4328641. The obstruction at 2521 in §12 uses small factorizations and reciprocity, also independently checked. The deep-bridge misses in §6 are CERTIFIED by `deep_bridge()` (Python trial division and exhaustive bounded search). No search-completeness claim beyond the stated cases.

Review: RCOMMON cross-lab live review on §§1–19, including the mark-gcd and external-prime refinements, Lemma 16, the RAW transfer and the finite controls (`data/z113/xreview/REVIEW_COMMON.md`).

Triage: BARRIER-SCOPED (Theorems 1–4, 8, 10–15, Proposition 6 and Lemma 16) / METHOD-CX (Theorems 5, 7, 9, the §10 RAW test and the finite controls)

STATUS delta: none

# COMMON — can the primes of two complete rows be used again?

| Screen | Scope |
|---|---|
| F1 odd squares | The character identity in §1 fails on units at an odd square. No exclusion of scaled solutions. |
| F2 numerator eight | The obstruction and all the supplies coexist at `8/241` (C subject to Dickson). Theorem 5 is numerator-blind supply only. Theorem 7 instead uses the numerator-four five-slice theorem or the factor 4 in the square-divisibility test; §11 separates its conclusion from eight. The additional RAW example has marks at eight but `p+e+u=4eu`. The one-sign count and the sparse-multiplier bound are obstructions uniform in h, not positivity mechanisms. |
| F3 composite zeros | Prime base only; no supply asserted at 4545 or on the 285 composites in `data/z58/screens/`. |
| F4 restricted zeros | The §10 RAW output lies on (★), so its hypotheses cannot hold at the listed (★) zeros in the prime domain, e.g. 5569 (`FRONTIER.md` §§2.1,4). The §12 unit-label criterion fails at 2521, also the obstruction to HINGE2 G. The deep prime-k bridge with both residual pairs nontrivial fails at 5569 even allowing new primes. No universal restricted-line claim. |

## 1. Comparison with one missing column

Let `p≡1 (8)` be prime, `h=4 or 8`. A common pair has positive coprime labels A,B, positive `k|A+B`, `p∤ABk(A+B)`, and an even delay `M≥2`. With `W=p^M`, take `(μ,ν)=(p,1)` or `(1,p)`. We require

    μ k ≡ −ν W ≡ −ν/W   mod hAB.                                (1)

These are exactly the opposite marks at `M±1` of [CONTACT](../z110/CONTACT.md) §11 with equal multipliers. Thus `W²≡1` and `hAB | μ² k²−ν²`. In particular `k≡3 mod 4`. If `μk<ν` already `hAB<p²`; equality is impossible. Otherwise split, as in CONTACT,

    (μk−ν)/2=e ab,     (μk+ν)/2=u a′b′,     A=aa′,     B=bb′.    (2)

The half-factors are coprime, the first odd, and their product is a multiple of AB. On the odd prime powers in `ab` the sign of W is negative and on those in `a′b′` positive. In particular every prime of `ab` has `v₂(ord_q p)=1+v₂(M)`; every odd prime of `a′b′` has `v₂(ord_q p)≤v₂(M)`. A sign always refers to W, **not** to the character `χ=(·/p)`.

**Theorem 1 (elementary).** On (2), put `T=min(a,b,a′,b′)`. Then

    max(a,b,a′,b′) < 4 p⁷ T³.                                  (3)

In particular if one sign has at most one distinct prime in its support (counting the prime 2 on the positive side if present), **each** prime on the labels is below `4p⁷`. This last conclusion includes the small branch `μk<ν`. Neither depth nor compact shape is needed. This is a restriction on the sets of primes, not just on the size of the particular multiplier used to construct the two rows.

**Character and split equations.** One has `χ(AB)=−1`. Indeed at odd `q|AB` the element `−pk` is square by (1), so `(q/k)=(q/p)` by reciprocity, also for composite k. At 2 if needed `k≡7 mod 8` and the same holds. Now `AB≡−B² mod k`, with B a unit. Thus `A≠B`, and writing `F=(A+B)/k, H=eu F²`, (2) also gives `χ(H)=−1` since `4euAB≡−1 or k² mod p`. In particular `H>1`. For `μ=p` in fact `H>p²`: otherwise

    μ²(A+B)²−4HAB=ν² F²                                         (4)

would give `p²≤p²(A−B)²≤F²≤H≤p²`, impossible since `p∤F`.

Order `A>B`. We can put `n=ν` or `n=−ν`, taking `(μk−n)/2=eab` and `(μk+n)/2=ua′b′`, i.e. interchanging the sides and e,u in (2) for the second choice. In either notation

    Fu a′=μ b+d a,        Fu b′=μ a−s b,       d s=H−μ²,
    μ a=Fu b′+s b,        μ a′=Fe b+d b′,      u d b′²−e s b²=n μ. (5)

Here d,s are positive integers. Indeed reduce `μ(aa′+bb′)=F(eab+u a′b′)` modulo a,b and use coprimality. The differences `Fu a′−μ b, Fu b′−μ a` multiply to `(μ²−H)ab`; their signs are as indicated since the reverse signs imply `aa′<bb′`. Substitution gives the second line. Compare [MIRROR](../z111/MIRROR.md) §18 and [HINGE2](../z112/HINGE2.md) §1.

## 2. A second division

First `F≤p² B`. Only `ν F>μ B` needs checking. Then

    D=(ν² F²−μ² B²)/A=μ²(A+2B)−4H B

is a positive integer by (4). Since `4AB≤μ² k²−ν²`,

    D < ν² F²/A < p²(A+B)²/(4A²B) ≤ p²/B.

But `D−μ² B=F(μ² k−4eu F B)` is nonzero by parity. This proves the bound.

Now put `r=Fe b−d b′`. Expanding (5),

    r a=μ B−n F,          u a′ r=μ e b²−n d.

Thus `r≠0` by p-units. Put `c=μ² b−2u F r`. Substituting `μa′=2Fe b−r` gives

    n μ d=e b c+u r².

In particular `c≠0`: zero would require `n>0`, in which case b is odd. Using `d b′=Fe b−r` and then the first formula for r gives

    c b′=n μ F−r(μ² b+c)/(2d),
    a=n(μ² b−c)²/(2u r² c)−μ b(μ² b+c)/(2d c).                 (6)

If `|c|≤μ² b` the last formula gives `a≤(2ν μ⁴+μ³)b²≤3p⁴ b²`. Otherwise `b′<p`: for `c>μ² b` one has `r<0`, so `u a′<n d` and `μa′>d b′`; for `c<−μ² b` one has `r>0`, so `|c|b′<p F` and `|c|>u F r`. Consequently `a≤μ B+ν F≤(μ+ν p²)B<2p⁴ b`. We have proved `a≤3p⁴ b²` in either notation.

Use the interchange to put the least entry T in a or b. If `b=T`, then `a≤3p⁴ T²`, `b′<μ a`, and `a′≤(μ+ν p²)B` by the r formula in the other notation. This gives (3) since `3μ(μ+ν p²)p⁴<4p⁷`. If `a=T`, both b and `b′` are at most `μ T` by (5), and the same bound on `a′` suffices. This proves Theorem 1.

## 3. Fixing only the negative primes

**Theorem 2 (relative to CONTACT §11, MIRROR §§7,11).** At a fixed p and any fixed finite set of primes S, only finitely many different labelled tuples `(A,B,k)` in (1) can have **one** of `ab, a′b′` supported on S. The other side may use entirely new primes. Even bounded sums of rational S-units for both entries on the selected side are impossible at unbounded k; each summand may be multiplied by its own rational of logarithmic height `o(log k)`.

**Proof.** It suffices to exclude `k→∞` since (1) bounds the labels at bounded k. Use (5), with the selected entries called a,b. One has `log H=o(log k)`. Indeed in orientation `μ=1`, CONTACT §11.1 gives `H≤p⁴/16`. In orientation `μ=p`, MIRROR §7.1 applies with `K=4eu, G=F`, conic parameter `4H`. It gives `log H=o(log A)` since when H grows A exceeds every fixed power of H. As `F²≤H` and `A≤Fk` this suffices. In either case all of `e,u,F,d,s` have logarithmic height `o(log k)`. Each of `a,b,a′,b′` has log size `(1/2+o(1))log k`: (2) gives the product sizes, and `u d b′²−e s b²=n μ` makes b and `b′` comparable up to `k^{o(1)}`. The two positive sums in (5) give the same log size for a and `a′`.

The equation to use is **not** the conic on A,B. Substituting the first two equations of (5) into `u a′b′−e ab=n` gives

    μ d a²−2ds ab−μ s b²=n F² u.                              (7)

For S-unit a,b alone, a minimal zero subsum containing the right hand side is impossible by the almost-unit lemma of MIRROR §11 at scale `log k`: it would make some monomial of size `k^{1+o(1)}` have small height. For the sums version use that section's Laurent consequence on the fixed list of rational summands. On a subsequence a,b are Laurent polynomials in the resulting independent variables with rational coefficients of height `o(log k)`, and (7) holds identically for all sufficiently late indices. One quarter of the discriminant of the left hand quadratic is `H(H−μ²)`, nonsquare because `gcd(H,μ)=1` and `χ(H)=−1`. Thus the two linear factors are conjugate over a quadratic extension. Since their product is a nonzero constant each is a scalar times a Laurent monomial. Conjugation exchanges them without changing exponents because the polynomials for a,b have **rational** coefficients. The exponents must therefore both vanish, making a,b constant polynomials. Their evaluations then have height `o(log k)`, a contradiction. This is a finiteness proof, not an effective cutoff. ∎

## 4. Consequences for the actual supplies

Here the **alphabet** is the union of the primes dividing the four labels of the two supplied rows, not their sums or the multiplier. Reuse permits arbitrary positive integer labels over the alphabet, i.e. any nonnegative powers, with either assignment to the two labels subject to primitivity. It permits changing the common multiplier to any positive integer, and the even delay to **any** even delay.

**Theorem 3.** For every fixed `p≡1 (8)` prime and `h=4,8`, the supplies B, B′, B″, E of HINGE2 §§5,8,9 can be made with all their stated properties and with **no** reuse giving (1) in either orientation, even for the other h. For B″ and E this is automatic for all sufficiently large w in the displayed constructions.

* B″ and E use exactly one character nonresidue Q, with `Q≥1+2^{w+1}`. All other primes are `3 mod 4`, so at an even delay none can have negative W sign. In a common pair Q must occur by `χ(AB)=−1`. But there is at most one prime of negative sign, which by (3) forbids Q once `2^w>4p⁷`.
* In B and B′ put `U=(p^{2^w}+1)/2` as in HINGE2. Every prime of U exceeds `2^{w+1}` and has order exactly `2^{w+1}` for p. Take `2^w>4p⁷`. Keep V as there. Choose the sixteen additional primes q in the required short relative interval with **the same** `v₂(ord_q p)≤w`, and larger than every label in Theorem 2 for the fixed set of primes of U (both orientations and both h). This is legitimate: after U,V are fixed, use the fixed reduced progression of §5.1 with the exact prescribed `v₂(q−1)≤w`. The fixed-AP PNT gives arbitrarily many candidates even in such an interval, so use pigeonhole on at most `w+1` values. No uniformity in w or the earlier choices is needed. This does not change the sieve, groups or CRT for k and the original delay.
* On reuse, the small branch is impossible by the sizes of all alphabet primes. V can only have positive sign. If no prime of U is retained, all retained q must have the same sign, so one side contains at most one prime. If a prime of U is retained the new delay has dyadic valuation at least w, hence all q can only have positive sign. Now the negative side is supported on U, so Theorem 2 excludes every q. With only U,V left, the primes of U all have the same sign, leaving at most one prime on one side. Each such one-prime case is impossible by (3).

These are supply statements relative to the inputs in HINGE2 (quadratic reciprocity, Dirichlet, fixed-progression PNT, Bombieri–Vinogradov, linear sieve). Only the choice of sufficiently large q in B and B′ used the ineffective Theorem 2. At the original delay on divisors of the shared product, the threshold can instead be explicit: in B the negative part divides U, in B′ it divides `U^S` with the odd S there. By (3) it suffices to choose every q above `4p⁷ U^{3S}` (use `S=1` for B); the rest of the exclusion is the same. In this shared-product case even **unequal** multipliers cannot help: `W²≡1 mod hAB` from the supplied rows at their h, so the two new multipliers must agree modulo `hAB`, and both are at most `A+B≤AB+1`.

Theorem 3 is about the indicated supplies, **not** about all pairs with the abstract properties of B, B′, B″ or E. In particular it does not exclude adding new primes from outside both rows or using a genuinely different construction at a smaller k. Sections 1–4 are paper proofs; no computational or manuscript hypothesis is used.

## 5. Even the first positive determinant

**Theorem 4 (conditional on Dickson).** The no-reuse conclusion of Theorem 3 can also accompany HINGE2 C, including the exact common sum, first positive determinant, limiting shape, overlap `k^{1−o(1)}` and prescribed `p^j` residues of **both** anchors. Here the prime domain is that of C (`p>30`, `p≡1 (24)`, `p≡1 or 4 (5)`, `p≢−1 (7)`), including 241. This uses Dickson for **ten** affine forms. With C's original **eight** forms the same conclusion is possible if the replacing even delay has at least the dyadic valuation of the original one.

**Proof.** Use HINGE2 §§6.1–6.3, retaining its notation. Recall

    U=x, V=Lx+1,  L≡1 mod 840,   E=p+n+t,
    pb=tU−1,    pc=nV+L,    d=b+U,    a=c+V.

The alphabet of the two supplied pairs `(Ua,Vb)` and `(Uc,Vd)` is supported on `2UV` and the four private primes `q=a,b,c/2,d`, which are all `3 mod 4` and positive in χ. The eight forms there are the q and `(q−1)/2`. We add

    U/g, V,      g=24 if p≡4 (5),    g=120 if p≡1 (5).

Require `U/g≡3 mod 4`. This works with the prescribed residues at p and the original local preparation, as follows.

* At 2 retain `x≡0 mod 8`, fixing `x≡3g mod 32`. At 3 impose `x≡3 mod 9`. When `p≡1 (5)` impose `x≡5 mod 25`; otherwise `x≡1 mod 5` was used already. Thus `U/g,V` are units at all three places. The restrictions on n,t at these places need no change.
* At 7 put `x=1` and for `p=1,2,3,4,5 mod 7` respectively use `(n,t)=(0,3),(0,0),(1,0),(2,0),(0,0)` modulo 7. Both new forms are units. The eight old forms are units by comparing `2(n+p)+1,t−1,(2n+1)/2,t+p−1` to `0,p` modulo 7. These are all the cases in the stated domain.
* At p, U,V are prescribed units. At any remaining prime the extra forms remove at most two classes of x (the constant V is 1 if that prime divides L). The old constant checks stand and `10<11`; at the two primes R,S setting the signs in HINGE2 (10) take `(R−1)/2,(S−1)/2>10`. Thus the sign choices still work. The extra roots `0,−1/L` are distinct from the original eight roots for large n,t: each of the latter tends to one of the new roots without attaining it, by the list in HINGE2 §6.2. The progression step is sufficiently divisible at 2,3,5 to give integral affine forms and keep the units just imposed.

This proves admissibility for Dickson. Take x large enough that all six primes on the labels other than primes of g exceed `4p⁷`. The marks, determinant and limits follow unchanged: `pk+1=EUV`, and the four private half-periods still exceed U,V and the fixed divisibility requirements on the original delay.

Now the primes of g are positive in χ since `p≡1 (24)` and `p≡±1 (5)`. The only possible negative sign at an even delay is at V: all the other odd primes except possibly 5 are `3 mod 4`, and `ord₅ p≤2`. Thus on reuse a large prime is mandatory by χ and impossible by (3). For eight forms keep the same local tests, additionally avoiding zeros of `U/g,V` modulo **all** primes through `4p⁷` (the same exclusion count for primes above 7). Do not require these two forms to be prime. Again every prime of negative character is large. Every prime of `UV` has order with dyadic part dividing the original delay since `W≡1 mod 4hUV`. Thus none can have negative sign at any replacement delay of at least the same dyadic valuation. The private primes cannot either. This proves both versions. ∎

## 6. Choosing the multiplier **below** the shared product

The lead at the end of the z112 HINGE2 inventory asks to keep the residual factors the same at different exponents. The supply in HINGE2 §9 chose k large **after** the residuals. Instead we will use a divisor of `pk−1` and **all** of `(pk+1)/h`. There are two separate problems: the primes of this last integer are not chosen by us, and some factors have to support much higher powers on just one row. We solve these two problems simultaneously. This does not resolve the exponent constraint.

**Theorem 5.** Fix a prime `p≡1 (8)`, `h=4 or 8`, and `0<ε<1/10`. There is a sequence of primes `k→∞` and positive even delays `M→0` profinitely with the following properties. Put `W=p^M`. There are positive integers U,V, distinct odd primes q,v dividing U, positive z and odd `m≥3` with

    (U,V)=1,      P=UV,      k^{3/2−ε}<P<k^{3/2},
    A=U v^{m−1},       C=U q^{z(m−1)},       B=D=V,
    k | A+B, C+D,             p∤ABCDk(A+B)(C+D),
    hAB | 1+pkW,             hCD | W+pk,                              (8)
    gcd(m²−1,k−1)=2.

The second divisibility is exactly `hCD|p^{M−1}+k`. Both fail with `2h`. Here `gcd(AB,CD)=P`; the supports match and there are only **two** primes with unequal valuations. With only one unequal valuation one row product would divide the other, yielding a common pair on the smaller row immediately. In (8) both U and V have a factor `>k^{ε/10}` of **each** sign of W, with W equal to that sign on the full power in the anchor. In fact

    P=Y (pk+1)/h,     Y | pk−1,     W≡−1 mod Y,    W≡1 mod pk+1.

The exponent m can be chosen arbitrarily large in a progression, even `3 mod ⌊k^{ε/100}⌋!`. The private primes q,v are only of order `log log k`.

**Which one-defect equation?** Use the matrix with rows `(1,m),(1,1)` instead of `(m,1),(1,m)` in HINGE2 (14):

    A=R T^m, C=R T, B=S Z^m, D=S Z,
    R=R₀ Q^m,  T=T₀/Q,        R₀=U/v,  S=V,  T₀=v,  Z=1,   Q=q^z.

The sole nonintegral factor T has one denominator prime; `T/Z≡1` and `R/S≡−1 mod k`. In general with this matrix, prime k and `gcd(m−1,k−1)=2`, the two sum conditions alone imply that the two ratios are opposite signs, by division (all factors assumed k-units). The new matrix still gives

    R₀ T₀^m ≡ −S Z^m mod k.                                         (9)

**Proposition 6 (the two-exponent bridge, relative to HINGE2 §10, MIRROR §7.1 and CONTACT §11.1).** Suppose both full marks in (8) hold on primitive, p-unit rows with k prime dividing both sums, and (9) holds with positive integral residuals and odd m. Suppose `R₀T₀` divides both A,C and `SZ` divides both B,D, as here or in the one-defect model of HINGE2 (14) with `R=R₀ Q^m,T=T₀/Q`, Q integral. Just a **second congruence** (9) with the same residuals and odd n, `gcd(m−n,k−1)=2`, gives a common pair on `R₀T₀,SZ`. If both `(R₀,S),(T₀,Z)` are nontrivial then `k≤4p⁴+1`. In either case, at fixed p and `k→∞`, the required residual product is `k^{2+o(1)}`.

Indeed division forces `T₀/Z=±1 mod k` and `R₀/S` has the opposite sign. Thus `k|R₀T₀+SZ`; both marks descend by divisibility and the p-unit sum follows by §1's character test. The two nontrivial signs give the asserted bound by HINGE2 §10. If one pair is trivial, the other is already the common pair. At **any** phase a common pair in orientation `μ=p` at unbounded k has product `k^{2+o(1)}` by MIRROR §7.1 as used in §3. Even in the other orientation the product is at least `4(k²−p²)/p⁴` by CONTACT §11.1 and (2).

Thus the same-k bridge cannot be used with the fixed residuals of the HINGE2 §9 supply and k taken arbitrarily large afterwards. In Theorem 5, `v` generates the group of squares mod k, so m is fixed modulo `(k−1)/2`. Even disregarding this and looking for *any* common pair on a product dividing P at this k cannot succeed: P is short by a factor at least `k^{1/2−o(1)}`. This retires the bridge for both supplies, but this size comparison alone does not address bounded k.

**Even bounded k at two prescribed primes.** In the nondegenerate prime-k case of Proposition 6, assume `W≡1 mod hR₀ST₀Z`, automatic if `2^{v₂(M)}>p²(4p⁴+1)²` since the order divides `2M` and the modulus is smaller by the k bound. Following up the z112 HINGE2 lead inventory, rename and invert the two ratios as necessary to write `R>S, T>Z` with

    k|R+S,   k|T−Z,    RSTZ | N=(pk+1)/4.

In particular `RS≥k−1`, `TZ≥k+1`, so `k²−1≤N` and `k≤p/4+5/(4k)`, hence `k≤⌊p/4⌋` since `p≡1 mod 4` and `k≥3`. At 241 and 5569 there is **no** such split. For `p=241` the only `(k,T,Z,N/(TZ))` with k prime `3 mod 4`, coprime `T>Z`, `k|T−Z`, `TZ|N` and `TZ≤N/(k−1)` is `(47,48,1,59)`. For `p=5569` the list is

    (7,22,1,443),   (7,443,2,11),   (191,192,1,1385),   (271,275,4,343).

None of the last entries has two factors `R>S` with product dividing it and sum a multiple of k. Replay by `deep_bridge()` in the §11 script: loop `k≤⌊p/4⌋`, `Z≤√(N/(k−1))`, `T=Z+k,Z+2k,…≤N/((k−1)Z)`, then all `RS≤N/(TZ)`. This excludes even differently supplied prime-k bridges under those hypotheses, not a degenerate projection, an arbitrary shallow phase or ordinary ES.

## 7. A weighted prime choice at fixed p

All logarithms in the construction are natural. Put `δ=ε/40`, take X large, `λ=log log X` and `λ²≤2^w<2λ²`. The number n of auxiliary primes will be a sufficiently large constant depending on δ only (§9). Take H a sufficiently large constant depending on n,p,δ; the choices below work for all sufficiently large X depending also on H. These letters start afresh. Choose n distinct primes `q_i` in `(Hλ,2Hλ)`, all `3 mod 4` and positive in χ, by fixed-progression PNT. Define

    s_i=v_{q_i}(p^{q_i−1}−1),   D₀=∏ q_i^{s_i},   D=2h D₀∏ q_i.

Crucially `D≤(log X)^{O_{H,n,p}(1)}` since `q_i^{s_i}<p^{q_i}`. We impose

    pk+1 ≡ h D₀ mod D,         Z₀=(pk+1)/(h D₀) ≡1 mod 2∏ q_i.         (10)

Here Z₀ is a cofactor, not Z of (9). The class of k is reduced, `k≡3 mod 4`, and `q_i∤k−1` since `q_i>p+1`.

Use ordered tuples of distinct primes `Y₁,Y₂,Y₃,ℓ`. For the four primes respectively take ranges `X^a<r≤X^{a+δ}` with

    a=1/4−10δ,     1/8−5δ,     1/8−5δ,     5δ.

Require `χ(Y_j)=−1`, `Y_j≡1+2^{w+1} mod 2^{w+2}`, and `ℓ≡3 mod 4`. Require `q_i∤r−1` for every tuple prime r and every i. Write `Y=Y₁Y₂Y₃`, `L=Yℓ`. Then `L≤X^{1/2−11δ}`. Siegel–Walfisz and partial summation give

    ∑_{tuples} 1/L ≍_{p,δ,n} 2^{−3w}.                            (11)

Indeed each prime interval has harmonic weight asymptotic to `log((a+δ)/a)` before restrictions. The classes are reduced with relative proportion `≍2^{−w}` for each Y-prime and `≍1` for ℓ, since deleting the classes 1 at the `q_i` costs a factor `∏(1−1/(q_i−1))→1`. All progression moduli are polylogarithmic; the possible diagonal costs a power saving. The constants in (11) can be taken independent of H.

Count tuples together with primes `X<k≤2X` satisfying (10),

    pk≡1 mod Y,      pk≡−1 mod ℓ,     (k−1)/2 free of primes ≤X^δ.   (12)

The count is

    ≫_{p,δ,n}  X 2^{−3w} / (D log² X).                             (13)

For each tuple the primes k are in one reduced class modulo DL; no odd prime in DL divides `k−1`. Use the lower linear sieve on `k−1` with those primes and 2 omitted, level `X^{4δ}`. The density at each remaining odd r is `1/(r−1)`, giving the dimension-one product and a lower constant uniform in the tuples (deleting factors only increases the sieve product and decreases the inverse interval products). The s-parameter is 4. Thus the main lower bound per tuple is `≫X/(φ(DL)log² X)` with the usual sum of absolute remainders subtracted. These remainders together are `≪_A X/log^A X` for any fixed A by Bombieri–Vinogradov: all moduli `DLd` are below `X^{1/2−6δ}` eventually, and the tuple primes exceed `X^{4δ}`, giving bounded multiplicity since D is fixed within the sum. Take A large after H is fixed and apply (11). The implied lower constant is independent of H. This is averaging over auxiliary primes at the given p, not over p.

## 8. Keeping **every** prime of the unchosen cofactor

We can retain a positive fraction of (13) with `ℓ∥Z₀` and

    r prime dividing Z₀  ⇒   q_i∤r−1 for all i,   2^{w+1}∤r−1.     (14)

The condition `ℓ²|Z₀` costs `O(X/(DLℓ))` per tuple even without sieving since `DLℓ<X`; ℓ itself satisfies (14). We bound the other losses **per tuple** relative to `X/(DL log² X)`, with constants uniform in H. In particular we need not give up a large factor of `pk+1` if it is outside the distribution range in (13).

Here are the upper-sieve conventions. On a progression of length `N≫X^{9δ}` for k, we sieve two or three linear expressions up to `X^{δ/2}`. If there are j distinct roots for their product at each prime outside the divisors of `6p(p+1)DLt`, `j=2 or 3`, the upper bound we use is

    ≪_{p,δ,n} N (t/φ(t))^j / log^j X.                              (15)

Indeed ignore the exceptional primes; the dimension-j upper sieve with level `X^{4δ}` and Mertens gives that product bound since `DL/φ(DL)` is bounded uniformly. The remainder on squarefree d is at most `j^{ω(d)}` by counting classes, negligible in total by the divisor bound. For `k−1` ignore the prime 2. All conditions used below do pass this sieve.

**Primes `r≤√X`.** For a bad r other than ℓ, `(r,DLp)=1` by (10),(12), and `r>p+1` eventually. Requiring `r|Z₀` restricts k to a progression of step `DLr`. Apply (15) to `k,k−1` with `t=r`, costing relative `O(1/r)`. For `b=q_i` or `2^{w+1}`, Brun–Titchmarsh and partial summation give

    ∑_{r≤√X prime, r≡1 (b)} 1/r ≪ λ/φ(b)

(use the trivial count up to `2b`). Hence the cost is `O(n/H+1/λ)`.

**Primes `r>√X`.** Switch to `t=Z₀/(ℓ r)`, at most `O_p(√X/ℓ)` and coprime to `2pDL` since `ℓ∥Z₀`. For each such t the step of k is `DLt`. If `r≡1 mod q_i` we require `t≡1/ℓ mod q_i` by (10); if `r≡1 mod 2^{w+1}` we instead increase the step by `2^w`, since `r=(pk+1)/(h D₀ ℓ t)` is odd and its increment has dyadic valuation one. The resulting progressions have length `≫X^{9δ}` in either case. Apply (15) to `k,k−1,r` with this t: outside the stated exceptional primes, k is a nonconstant affine function and the three roots in k are `0,1,−1/p`. The additional sieve factor `1/log X` pays for summing the switched variable. Indeed

    ∑_{t≤O_p(√X), t≡b (q_i)} (t/φ(t))³/t ≪_p 1+(log X)/q_i

for any unit b, and without the restriction the bound is `O_p(log X)`. Expand `(t/φ(t))³=∑_{d|t} β(d)` with β multiplicative, supported on squarefrees, `0≤β(r)≪1/r` at primes. Sum `1/j` on the single allowed class of `j=t/d` for `q_i∤d`, and use `∑β(d)/d<∞`. This proves the estimates. The relative loss for large r is therefore `O(n/log X+∑1/q_i+2^{−w})`.

Taking H large and then X large proves the assertion by (11)–(13). No assumption on non-Wieferich primes was made; both the actual initial lifting depths and all possible cross-divisibilities of orders at the cofactor matter.

## 9. Two generators and two lifts

The group of squares modulo k has odd order `N=(k−1)/2`, with at most `R=⌈2/δ⌉` distinct prime factors. Every `q_i` belongs to this group by (10), reciprocity and `χ(q_i)=1`. We may assume **every** subset of `d=⌈4/δ⌉` pool primes generates the whole group. Indeed the collision argument of HINGE2 §5.2 works here with the moving pool: if its subgroup is proper it has size `≤X^{1−δ/2}` by (12). Monomials up to exponent `⌈X^{(1−δ/2)/d}⌉` in each generator collide mod k. Taking exponent differences gives `O_d(X^{1−δ/2})` nonzero integers of log size `O_d(X^{(1−δ/2)/d} log(2Hλ))` whose prime divisors include all such k. Their number of prime divisors is power-saving against (13), even summing over the fixed number of subsets. Each k occurs with bounded multiplicity in (13) since tuple primes divide `p²k²−1` and exceed `X^{5δ}`. Thus the deletion is harmless. Each maximal proper subgroup contains at most `d−1` pool primes, so at most `R(d−1)` pool primes fail to be individual generators.

Set `P=h^{−1}(pk+1)Y=D₀ Z₀ Y`. Start with

    U=D₀ (Z₀/ℓ) Y₁,         V=ℓ Y₂ Y₃.

These are coprime by (10),(12) and `ℓ∥Z₀`. The size bounds in §6 follow from the ranges in §7. The ratio `g=−V/U mod k` is square: `P≡Y/h mod k`, `χ(Y)=−1`, `(Y/k)=χ(Y)` by `pk≡1 mod Y`, `Y_j≡1 mod 4` and reciprocity. Also `(h/k)=1` (for eight use `k≡7 mod 8`). Each of U,V can change by moving entire powers `q_i^{s_i}` from U to V. This does not change the large factors of either sign.

Keep two individual generators q,v in U. By choosing n sufficiently large in advance we can move an arbitrary subset of b further individual generators, with b any sufficiently large constant in terms of R. Make the choices independently with probability `1/2`. Each move multiplies g by `q_i^{2s_i}`, still a generator since `s_i=O_p(Hλ)<X^δ`. At each prime `r|N`, the probability of landing in any given class modulo the index-r subgroup is at most

    (1/r)∑_{j=0}^{r−1} |cos(πj/r)|^b ≪ 1/r+1/√b.

Indeed use Fourier inversion in the cyclic quotient and Hölder: each generator permutes the frequencies, and the absolute transform for one choice is the absolute cosine. The bound follows by symmetry and a Gaussian majorant on `[0,π/2]`. Avoid the classes of 1 and `v^{−2}` at all r by the union bound. This fixes a partition with g a generator and permits

    v^{m−1}≡g,       q^z≡v mod k,       gcd(m²−1,N)=1.

Choose z positive and m large with the extra congruence in §6 by CRT using (12); the latter makes m odd. Thus both sums in (8) vanish mod k. Their products have character −1 modulo p since `χ(P)=−1` and the extra primes have positive character. Hence the sums are p-units.

Finally fix any divisibility requirement J on M, taking X sufficiently large after J. Choose a step B₀ with `v₂(B₀)=w`, divisible by J, by the orders of p at `2h,Z₀` and all `q_i`, and by the odd parts of the orders at the three Y-primes. This is possible by (14); moreover no `q_i` divides the step if we take just the lcm with `2^w`: use (14), the tuple restrictions and the common factor-two interval of the odd pool primes. Thus `v_{q_i}(p^{B₀}−1)=s_i` by lifting. Each Y-prime has order with dyadic part `2^{w+1}` by its negative character. For `M=B₀ j` with j odd we therefore have `W=−1 mod Y, W=1 mod pk+1`.

It remains to prescribe

    W≡−1/(pk) mod v^{s_v+m−1},        W≡−pk mod q^{s_q+z(m−1)},

using subscripts for the corresponding pool valuations. Both targets are 1 to the initial precision by (10). Powers of `p^{B₀}` fill each such principal-unit group at any higher precision by odd-prime binomial lifting. This imposes just one congruence on j modulo a power of v and one modulo a power of q, compatible with oddness. The low powers on the other row are already covered. The two full marks now follow from the signs on P, using `pk≡1 mod Y`; the dyadic precision is exact by (10) and `W≡1 mod 2h`. Letting J run through factorials proves Theorem 5. ∎

## 10. A four-only exit at a partial overlap

Keep the two full marks in (8) and the primitivity, p-unit and sum conditions, but discard its factorization and size requirements. Take `D=1` on the second row, with arbitrary `B` on the first. The reverse orientation `hAB | pW+k, hC | 1+k p^{M−1}` is allowed throughout. Neither k prime nor large phase is required. HINGE2 G used the **sum** `k=C+D` and an even dyadic label D. Instead consider the **quotient**

    F=(C+1)/k,    f | gcd(C,AB),    W≡1 mod f,     n=C/f.

In particular we may use the entire positive part of the overlap, or any of its divisors. The integer n includes **all the private part** of C; no sign condition on W there is assumed. The marks imply

    f | p+F      (reverse: f | pF+1),      f n≡−1 mod F.            (16)

**Theorem 7.** Either of these tests suffices for ES at p:

1. `F|n−1` and `χ(n)=1`. Given this divisibility the sign test costs only the dyadic data: for `F=2^a F₀,n=2^b n₀` with odd parts `F₀,n₀`,

       χ(n)=(−1/n₀)^{(F₀+1)/2} (2/n₀)^a (2/F₀)^b.                (17)

2. `4|F` and `4F|(n−1)²`.

There is a test of the first divisibility just on the two quotients and the determinant when `B=1`. Put `G=(A+1)/k, j=(A−C)/(f k)`, an integer since `gcd(k,f)=1`. When `(F,j)=1`, `F|n−1` is equivalent to `F|G+j`. In particular at the first positive determinant `A/f−C/f=k`, the test is `F|G+1`. The quotients need not coincide.

**Proof.** The marks give (16) by reducing modulo f and multiplying by F. For odd `r|C` prime, `p^{M−1}≡−1/F` there (reverse: `−F`), so `χ(r)=(−F/r)`. Also `χ(C)=−1` by the Jacobi calculation of §1 using just the second mark: `−pk` is square at each such prime, `C≡−1 mod k`, and even C requires `k≡7 mod 8`. Thus `χ(n)=(−F/n₀)`. Reciprocity and `2^b n₀≡1 mod F₀` give (17).

In test 1, `χ(f)=−1` and `F|f+1` by (16). In the first orientation write `f=F t−1, p+F=f g`; this is the word `p=F t g−F−g`. In reverse write `pF+1=f g` with `f=Ft−1,g=Fs−1`, giving `p=F t s−t−s`. In either case apply the negative-character five-slice theorem of [DEDEKIND_ES](../../DEDEKIND_ES.md) §4 (including its boundary case, as in DRIFT §7). For the determinant version use `G=F+f j` and (16). In test 2, `f+1≡(n−1)/n mod F` implies `4F|(f+1)²`: changing by a multiple of F preserves the required divisibilities at each prime since `4|F`. Apply the elementary payment in HINGE2 §11 with D there replaced by F. These are payments for **four**, not a claim that the original k or the stripped label f yields an ordinary mark at eight. ∎

**Size of the target.** Test 1 requires `F≤p+2` (not a bound on k). In the first orientation either `f=F−1` and `f|p+1`, or `f≥2F−1` and `f≤p+F`. In reverse both factors of `pF+1` are `≥F−1`. Test 2 requires `F≤(p+2)²`. In the first orientation let `g=(p+F)/f`; then `4F|(p+g)²` by `p+g=g(f+1)−F`. If `√F>p`, then `g≤(p+F)/(2√F−1)<√F`, impossible. In reverse `F′=(f+1)²/F` is a multiple of four with `f|p+F′` and `4F′|(f+1)²`, so `F′≤p²`. Thus `√F≤√F′+(p+1)/√F′≤p+2` by the endpoints on `[2,p]`.

So the quotient has to be chosen on a scale depending on p even when k is freely moving. For a new source the key missing condition is the divisibility on n, **including** the private factors. The resulting f in test 1 is itself an HJ certificate, not a way around B2. Neither HINGE2 B/E nor Theorem 5 supplies the test: they leave a nonunit D, and even moving all of the P of (8) into C with `D=1` would make F unbounded as k grows. Conversely a **full** overlap `C|AB` here would give a common pair on `(C,1)` with one empty column, bounded by §1. The example in §11 has genuine partial overlap and can have k unbounded.

### Once common labels are supplied: a different four-only exit

For an actual common pair on the **other** orientation `μ=1,k>p`, use (2),(5) with `n=p`. Suppose `s=1`, F even and `2euF>p`. Then there is a Type II solution at four, with no phase cutoff and **without** asking for the HINGE2 §2 test `H−1|p+r` at a divisor r of H.

Indeed `b=a−Fu b′` and `p=u(H−1)b′²−e b²` give a doubled-budget launch in the sense of [RAW](../z112/RAW.md) §14:

    x=eu(F/2)a b′,    U=e a²,    V=u b′²,     4x−p=U+V,    UV|x².

The half-factors in (2) give `(U,V)=1`. Also `(ab′,F)=1` by primitivity, so `UV/gcd(UV,x)=ab′`. Thus the price in RAW is `euF/2>p/4`; its quotient `(U+V)/(4x−p)` is one and its stripped labels are e,u. RAW gives `2euF=p+e+u`, paying with denominators `euF/2, peF/2, puF/2`. This is exactly a (★) certificate with parameters `e,u,F/2`, so this test cannot work on the known zeros of that line.

For a control at `p=4328641≡121 mod 840`, use

    F=2, e=92099, u=12, k=63615477820785023691287,
    (a,b,a′,b′)=(831101281,415550617,153087176443027,17314611),
    M=165338519152219247890341920846940.

Both marks hold at **eight** and fail at sixteen, with `v₂(M)=2`; neither specializes at four on the original labels. But `p+e+u=4eu` pays four, not eight by this identity. The HINGE2 test misses: `H=4420752` and the only possible r is `H−1−p=92110`, not a divisor. The control was built **from** the payment by three root exchanges starting at `(a,b′)=(1,1)` (see `raw_exit()` in the §11 replay); no way of forcing this price at an arbitrary prime is claimed.

## 11. First determinant at a numerator-eight failure

At `p=241,h=8` take

    B=D=1,     A=1100461335,     C=370347564,     k=10581359,
    M=266490678087616840073216,    v₂(M)=36.

Both full marks hold at least at eight (no sharp valuation asserted), with `f=gcd(A,C)=69` and `W≡1 mod f`. Here `F=35,G=104`, `j=1`. In particular `F|G+1`, while `C/f` is even with dyadic valuation two, giving `χ(C/f)=1` by (17). The output uses `p+35=4·69`, giving denominators `69,482,33258`. There is no solution for `8/241`. Also the shared product 69 is too small to give any label sum divisible by this k. The output changes k, the labels and the numerator. The F in this example is odd; test 2 and HINGE2 G do not apply on these rows.

Finite replay (one Python engine, trial division and direct modular powers; the second command reuses HINGE2 §3 for the independent question of nonexistence of an eight-triple):

```
ulimit -v 600000
timeout 12 uv run --offline --no-project python -B scripts/z113_common_transfer.py
timeout 12 uv run --offline --no-project python -B scripts/z112_hinge2_reflect.py
```

**Unbounded example, conditional on Dickson for five affine forms.** Keep p,h,f,F,G and the first determinant. Write

    r₀=1341839,   r=r₀+L x,    L=8·175·3·5·7·13·23·241,
    s=(416r+1)/175,     k=(276r+1)/35,
    C=276r,             A=345s.

Ask for simultaneous primality of `r,s,(r−1)/2,(s−1)/2,k`. The five forms of x are integral of positive slope, with distinct roots viewed in r (`0,−1/416,1,174/416,−1/276`). At primes dividing L all five are constant modulo the prime and units by the checked instance: the step remains a multiple of each prime after division by `2·175`. Outside the step all slopes are units (the only prime factors in the numerators of slopes in r are 2,3,13,23), giving at most five exclusions at primes `>5`. This proves admissibility.

For arbitrarily large solutions, `r,s≡7 mod 8` and `k≡15 mod 32` (the increment of k contains `4·8`), and the residues of `r,s,k` mod p are `192,108,13`, respectively. The first two are squares different from 1. We have `C+1=35k,A+1=104k, A−C=69k`, and `gcd(A,C)=69` since the large primes r,s are distinct. The orders of p at r,s are the distinct odd primes `(r−1)/2,(s−1)/2`. At r require `W=−pk`, at s require `W=−1/(pk)`. Both targets are squares: `k≡1/35 mod r` and `k≡1/104 mod s`, and `(-35/r)=(-104/s)=1`. Indeed `4r≡1 mod 35`, so `(-35/r)=(r/35)=1`; also `s≡11 mod 13` by the affine formula, and `(-104/s)=(-2/s)(s/13)=1` since s is `7 mod 8` and 11 is nonsquare mod 13. Thus both conditions are attainable independently.

At `3,23,5` require `W=1`; `pk≡−1` there by the sum identities and `p+35=276, p+104=345`. At 2 take `W≡1 mod 32`; `pk≡−1 mod 32`. Choose M by CRT, imposing any preassigned divisibility and these small periods, taking r,s so large that their prime periods are coprime to this requirement. This pays at every prime power of `8A,8C`. The labels, sums and multiplier are p-units by their fixed residues. Taking the divisibility through factorials yields the claimed family. This demonstrates that the partial-overlap test need not be confined to small rows. It is built **from** the known payment at 241, not a way to force the test at an arbitrary prime.

## 12. Coincidence from a single square class

Here the input retained from HINGE2 B with even powers is **only** that `ABCD` is a square. Neither `A/C` nor `A/D` individually has to be a rational square. The second input is a bound on the two sum quotients; for instance it suffices to have the exact sums in C, if k is a prime power. Compare the conditional dihedral comparison of DRIFT §12: no rate, closeness, powerful anchors or manuscript hypothesis here, but the square class and the multiplier restriction matter.

**Theorem 8.** Use two opposite primitive rows as in (8) (either orientation as in §10), with the sum, unit and full mark requirements only. Write

    F=(A+B)/k,   G=(C+D)/k,   P=gcd(AB,CD),
    a=gcd(A,C),   b=gcd(B,D),   u=gcd(A,D),   v=gcd(B,C).

Let Q be the least positive quadratic nonresidue mod p. If `ABCD` is square and k is an odd prime power, then either the unordered labels coincide or

    FG = ab i²+uv j²  for some nonzero integers i,j,
    FG ≥ ab+uv ≥ max(2√P, Q+1).                                  (18)

In particular `FG<Q+1` forces the common pair. At general k, (18) holds for the unequal case with left side `d²FG` for a unitary divisor `d≤√k` (i.e. `(d,k/d)=1`). Thus if k contains a large prime power `l^e`, the factor `d²` costs at most `(k/l^e)²`. No depth or shape hypothesis for (18).

**Proof.** By primitivity the four gcds are pairwise coprime, `P=abuv`. After dividing out the two gcds in each label, each remaining prime occurs in only one of the four remainders: one row used at most one label at this prime and its common exponent with the other row has been removed. Hence all remainders are squares. Write

    A=a u x²,   B=b v y²,   C=a v z²,   D=b u t².

Modulo k the ratio `u x t/(v y z)` has square `AD/(BC)=1`. All entries are units. Moreover multiplying it by `a x z/(b y t)` gives `A/B=−1`. Thus at each prime power exactly dividing k the ratios are opposite signs. Choose `σ=±1` so the product of prime powers giving the first ratio σ is at least `√k`; denote it by `k/d`. In particular `d=1` for prime-power k. We have

    (A+B)(C+D) = ab (u x t−σ v y z)² + uv (a x z+σ b y t)².

Both parentheses are divisible by `k/d`. A zero gives `AD=BC` or `AC=BD`, hence coincident unordered labels by primitivity. Otherwise division by `(k/d)²` gives the asserted representation. Finally `χ(P)=χ(AB)=−1` by the odd-order mark as in §1, so at least one of `ab,uv` is a nonresidue and is at least Q. This proves (18). ∎

**What this pays.** In the coincidence case either alignment gives both marks on the same pair. Under the phase and shape conditions of CONTACT §11 this suffices at the given h; in particular compact ratios and unbounded dyadic depth suffice. Coincidence **alone** does not remove a shallow phase. At fixed p, if one label is 1, no shape assumption is needed at unbounded dyadic depth: in the coincidence case (3) bounds the labels, so eventually the order of p modulo `hAB` divides M since it divides `2M`. This already yields the ordinary mark.

With **one label 1**, for prime-power k the non-strict `FG≤Q+1` also suffices at unbounded dyadic depth, now for **four**. Indeed in the unequal case (18) forces `{ab,uv}={1,Q}`, so `P=Q`. Once `v₂(M)≥v₂(Q−1)`, W must be positive at Q (its order there as a residue is at most two, and the order of p divides `2M`). Say `B=1`; the other cases just swap rows or coordinates. Then Q divides A, so `kF≡1 mod Q`. The marks give `Q|p+F` in orientation `μ=p` or `Q|pF+1` in the reverse orientation. But `F|Q+1` and `χ(Q)=−1`, giving the same HJ exit as in §10. In fact at this boundary one only needs that the label opposite the Q-divisible label in one row be 1 **modulo Q**, using that row's sum quotient. The proof does not give a numerator-eight exit on the boundary (see §13 for the failure without the extra label condition).

**A prescribed-prime failure of this sufficient input.** At `p=2521`, also the control for HINGE2 G, there are **no** rows with one label 1, prime-power k, `ABCD` square and `FG≤Q+1`, even at shallow phase. Here `Q=11`. In the unequal case `W≡1 mod 11` already at any even delay since `W²≡1` and `4∤10`. The quotient on the row with the unit label would have to divide 12 and be `−p` or `−1/p` modulo 11, i.e. 9 or 5, impossible. In the coincident case put `B=1`; then `A=kF−1`, `F≤3`, `χ(A)=−1` and `A|μ²−ν²F²` by (1). The small factorizations below are by trial division.

* For `F=1`, `(F,μ)=(2,1)` or `(3,p)`, respectively, the possible prime factors of A lie in `{2,3,5,7,13,97}`, `{3,41,71}` or `{2,631,1259}`. All are residues by reciprocity.
* For `(3,1)`, even A requires `k≡7 mod 8`, hence `A≡4 mod 8`. The odd primes of `9p²−1` are `19,31,61,199`, all `1 mod 3`, contradicting `A≡−1 mod 3`.
* For `(2,p)` the divisors of `p²−4=3·11·29²·229` with negative character and `A≡5 mod 8` are `29,229,192589` (only 3 among the primes is a residue). Then `k=15,115,96295` respectively, all divisible by 5 exactly once and larger than 5. In fact `A=29,k=15` gives an ordinary mark `4A|pk+1`; the failure concerns the proposed input, not ES.

**Scope.** The product in (18) is `FG`, not the product of numerator and denominator of the reduced ratio F/G. Even `F=G` need not give a small product. For aligned anchors and even private powers, `u=v=1` and (18) costs at least `P+1`. Theorem 5 has this square-class agreement but pays enormous quotients; HINGE2 C has `F=G=1` but not square-class agreement, and k there need not be a prime power. The barrier to combining the two inputs has not been overcome.

## 13. Sharpness with both actual marks

**Theorem 9 (relative to primes in ray classes and Dirichlet).** For every sufficiently large prime `Q≡7 mod 8` there are arbitrarily large primes k and then arbitrarily large primes p with least nonresidue Q, giving actual rows in Theorem 8 at both h, with

    FG=Q+1,      P=Q,       ABCD square,      {A,B}≠{C,D}.

The delay can have arbitrarily large dyadic valuation at each such fixed p. Neither original pair pays the ordinary mark at k in either orientation, and **no** common pair (1) can use a product dividing P, even changing k, the orientation and the even delay. This proves sharpness of the coincidence threshold, not failure of ES at these primes.

**Choosing k.** Seek

    k=Q x²+y²,    A=Q x²,    B=y²,    C=Q(x−y)²,    D=(Qx+y)².     (19)

Impose the following fixed congruences on x,y.

* Take x odd, `4|y`. At every odd prime `r<Q`, impose `Qx²+y²≡−1 mod r`: the sets of possible `Qx²` and `−1−y²` both have `(r+1)/2` members. At Q take y a unit with `y²` and `1/y²` avoiding all the divisors of `Q+1` modulo Q, possible since `2τ(Q+1)<(Q−1)/2` for large Q by the elementary divisor bound.
* Choose distinct odd primes `l₁,l₂>Q+1` within a factor two of each other. Require `l₁∥x` and `l₂∥Qx+y`, and at each l require

      k≠0,1,−1 mod l,        k^{l−1}≠1 mod l².

  For the first prime set `x=l₁ mod l₁²`, vary y. For the second set `y=−Qx+l₂ mod l₂²`, vary x. Modulo l the norm is a nonzero constant times the square of the free variable. Exclude the indicated residues, then vary the next digit: the derivative of the norm and that of the power map are nonzero. These primes occur on just the indicated labels.

Realize arbitrarily large prime values of the norm in these congruences by the prime ideal theorem in ray classes. Explicitly take the combined modulus m divisible by 4 and representatives with `α=y+x√(−Q)` of norm prime to `2m`. In the field `ℚ(√(−Q))` take degree-one prime ideals in the ray class of `(α)` modulo `2m`. Such primes have unbounded norm: higher residue degrees contribute `O(√X)` prime ideals of norm at most X. A generator β can be chosen with `β≡α mod 2m` in the ring of integers, by the definition of the ray class and integrality of β. Since `2m` times that ring is contained in `m ℤ[√(−Q)]`, the required two coordinate classes are retained. The signs of x,y are immaterial.

The sums in (19) are `k,(Q+1)k`. We have `(x,y)=1`, `Q∤y` and `(x−y,Qx+y)=1`: a common prime in the latter gcd divides `Q+1` and then k, impossible with k sufficiently large. None of the four squared bases vanish for such k. This gives primitive rows, and the two products have gcd exactly Q since `xy` is coprime to `(x−y)(Qx+y)`. In particular the labels are unequal. We also have `k≡7 mod 8`.

**Choosing p and the delay.** Let `J=lcm(φ(8AB),φ(8CD),Q−1,l₁−1,l₂−1)`. Take `M≡2 mod l_i` and divisible by the entire part of J away from those two primes. This is compatible with divisibility by `Q−1,l₁−1,l₂−1` by their sizes and the choice of interval. Then `M±1` are units modulo J. Prescribe p in the unique reduced classes solving

    p^{M+1}≡−1/k mod 8AB,     p^{M−1}≡−k mod 8CD.

Raising to either power is an automorphism on the respective unit group. On the overlap `8Q` both require `p≡−1/k` since `M≡0 mod φ(Q)` and M is even. This gives `p≡1 mod 8`. Require also `p≡1` at all odd primes `r<Q`, compatible by `k≡−1` there. Dirichlet gives arbitrarily large primes p in the resulting progression, which we take above the labels and sums. Then `(Q/p)=(p/Q)=(−1/Q)=−1` since `k≡y² mod Q`; all smaller primes are residues. We may increase the dyadic depth of M at fixed p by adding multiples of J, since M was already divisible by its whole dyadic part.

At `l₁` on the first row and `l₂` on the second, `p≡−1/k mod l`, so `p+k` cannot vanish there. If `pk+1` vanished mod `l²` the corresponding mark would force `p^M≡1 mod l²`, impossible since `k^{l−1}≢1 mod l²` and `l∤M`. Thus no original pair pays at k. Finally a common pair over a product dividing Q cannot have product 1 by the character test. At Q, `v₂(ord_Q p)≤1`, so at an even delay a common pair there would require a multiplier dividing `Q+1` congruent to `−p` or `−1/p` modulo Q, excluded by the choice of y. This proves the theorem. ∎

**Sharpness at a prescribed prime (finite witness and elementary period extension).** At `p=241,h=8`, take (19) with

    Q=7, x=5549, y=24868, k=833957231,
    M=18531955304778599634567433296159668273984569344.

This k is prime and Q is the least nonresidue. Both full marks hold, `F=1,G=8`, and `gcd(AB,CD)=7`. The rows do not coincide. The labels B,D are both 2 modulo Q, not 1. No common pair can use a product dividing 7 since the positive divisors of 8 are not `3 mod 4` and product 1 is excluded. In particular failure is not confined to large Q chosen before the input prime. Here

    8AB=2⁷·7·(31·179·6217)²,      8CD=8·7·3⁴·(19319·7079)².

Every prime-power order of p in these products has dyadic part at most `2^15`, whereas `v₂(M)=56`. We may add multiples of a common period to reach arbitrarily large dyadic depth with p **fixed**. The second test in `scripts/z113_common_transfer.py` (§11 commands, trial division and direct modular powers) checks the finite witness; the powers and labels suffice, not completeness of a search. Thus dropping strictness without another input, even keeping fixed positive ratios, cannot give a transfer uniform in the numerator.

## 14. How composite can k be with exact sums?

**Theorem 10.** Retain the setting of Theorem 8 with `F=G=1`. Write `k=L c` where L is the largest prime power dividing k. If the unordered labels differ then:

* For product-square agreement `ABCD` square, `c≥√(Q+1)`. Even `c=3` can occur at `8/241`.
* For **coordinatewise** square-class agreement (`A/C` and `B/D` rational squares), `c≥(Q+3)/2`. If in addition `A≡C mod 2` then `c≥Q+2`. Both bounds are sharp with arbitrarily large Q (p chosen last, relative to the same theorems as §13); the parity-aligned bound also at `8/241`.

This controls the loss for a composite k **without** bounding the sizes of the individual labels beyond the exact sums. As in §12, coincidence and transfer are separate steps.

**Lower bounds.** In (18), `d≤c` since one of the two CRT parts contains L, and `d²=ab i²+uv j²`. This proves the first assertion. In the coordinatewise case `u/v` is a rational square; hence u,v are squares, and `χ(ab)=−1`. Thus

    (d−J)(d+J)=ab i²,          J=√(uv) |j|.

At least one of the factors contains a prime nonresidue and is at least Q. If `A≡C mod 2` the two even labels align, so `2|ab`. Both factors are even. The one containing a prime nonresidue is therefore at least `2Q` and the other at least two. Since d is odd this gives `d≥Q+2`.

Otherwise, up to simultaneous interchange, A,D are even and B,C odd. Here `a,b` are odd, `A=a X²`, `B=b Y²`, `C=a Z²`, `D=b T²` with Y,Z odd and X,T even. Thus `a≡b≡3 mod 4` by the sums modulo four. In particular `ab≥3Q`. Since u is an even square, J is even, so the two factors are odd. If the smaller factor is 1 the sum is at least `3Q+1`; otherwise each factor is at least 3 and one at least Q. This proves `d≥(Q+3)/2`.

**Sharpness constructions.** In both cases use

    A=Q x²,   B=s y²,   C=Q z²,   D=s t²,   k=c L.

Choose Q prime and L arbitrarily large prime, with the following parameters b,m (unrelated to the gcd notation):

| case | parity aligned | parity crossed |
|---|---|---|
| Q | `7 mod 8` | `11 mod 24` |
| s | 2 | 3 |
| c | `Q+2` | `(Q+3)/2` |
| L | `b²+2Qm²` | `(b²+3Qm²)/2` |
| `x,z` | `b±2m` | `(b±3m)/2` |
| `y,t` | `b∓Qm` | `(b∓Qm)/2` |
| `P` | `8Q` | `12Q` |

Use `b≡m≡1 mod 8` in both columns. The sums are both k, `k≡7 mod 8`; in the first column x,z are odd and `v₂(gcd(y,t))=1`, in the second x,t have dyadic valuation one and y,z are odd. Use `m≡0,b≡1` at every odd prime `r≤Q+3` other than Q. At Q take b a unit with `k≡s b²` or `s b²/4` respectively, to be specified below. This gives `(−k/Q)=−1` in each column; in the second use `(−3/Q)=(Q/3)`. Also `k≡−1 mod 3` in the second column.

These congruences give the stated P and primitive rows once L is prime: no odd prime divides both b,m since its square would divide L; the pairwise determinants of the four linear forms before division have prime divisors only among those at most `Q+3` (they divide `2sQ(Q+s)(Q−s)`). All the corresponding odd primes except Q were avoided in all four bases, and at Q both y,t are units. In particular `gcd(A,C)=Q` since x,z cannot both vanish mod Q. The labels are nonzero and the two pairs are distinct for large L.

As in §13, choose private primes `l₁,l₂>Q+3` within a factor two, the first exactly dividing x and the second exactly dividing z, with `k≠0,±1 mod l_i` and `k^{l_i−1}≢1 mod l_i²`. Indeed prescribe `b±sm=l_i mod l_i²` respectively. Then k reduces modulo that prime to a nonzero constant times `m²`, so the same next-digit argument works.

To realize L, use §13's ray class argument in `ℚ(√(−sQ))`, with `α=b+m√(−sQ)`. For `s=2` the norm is coprime to the combined congruence modulus: in particular `b²+2Qm²` is odd. For `s=3` the norm has just one factor 2 and is prime to the odd part of the modulus. The ring of integers here is `ℤ[√(−3Q)]`, and 2 ramifies, say `(2)=𝔭²`. Take prime ideals of degree one in the ray class of the integral ideal `(α)/𝔭` instead. For each such prime ideal `𝔩`, the ideal `𝔭𝔩` then has generator `β=α γ` with γ congruent to 1 locally at the ray modulus. Thus β has norm `2L` and retains both coordinate classes (integrality and local congruences imply the required global congruence). This proves existence with L arbitrarily large in both cases.

Now choose M and p as in §13 with the lcm J there. On `gcd(8AB,8CD)=8P` the two prescriptions for p both reduce to `p≡−1/k` since M is divisible by the exponent of the units there (the only prime factors of `8P` are among `2,3,Q`). In particular `p≡1 mod 8`. At odd primes below Q all label bases are units; the additional label factor 3 in the second column is consistent with `p≡1 mod 3`. Thus Dirichlet with `p≡1` at the smaller primes again gives least nonresidue Q, unbounded dyadic valuation of M at fixed p, and both marks. The two private primes again obstruct either ordinary mark on each original pair at k.

One may also forbid all common pairs with product dividing P. Such a product must contain Q by the character and the smaller primes; at Q a common pair needs a multiplier `≡−p` or `−1/p` because `Q≡3 mod 4`. These residues are k and `1/k`. At the choice of b modulo Q avoid all divisors of all possible sums of two labels whose product divides P. There are boundedly many such sums `O(Q)`, hence only `O(√Q)` excluded residues and their inverses. This works for sufficiently large Q.

**Exact sums at the fixed eight-failure.** Both lines in the following table satisfy the opposite full marks (8) at `p=241,h=8` with `F=G=1`, `Q=7`, `k=c L`.

| c | L prime | A | B | C | D | P |
|---|---|---|---|---|---|---|
| 3 | 39517733 | `7·1391²` | `2·7246²` | `14·2879²` | `1585²` | 14 |
| 9 | 3649437751 | `7·2891²` | `2·128036²` | `7·58511²` | `2·66634²` | 56 |

Use respectively

    M=3607556125585759907441809496989683941376,
    M=52813015563586066401995824745001019866239308136448.

The first has product-square agreement only; the second has coordinatewise agreement and aligned parity. In both, `v₂(M)≥56`, more than enough to add common periods for arbitrarily large depth since each prime power on either modulus is at most eight times the largest label. Neither example even admits a common pair over a product dividing 56: the product must contain 7, so the multiplier must be 2 or 4 modulo 7. Product 7 allows no `3 mod 4` multiplier. For even product the multiplier must be `7 mod 8` and divide one of `9,15,11,29,15,57` (the sums for products `14,28,56`); none works. For finite replay use `scripts/z113_common_transfer.py` as in §11. Hence a small composite multiplier cofactor can defeat coincidence **even with both exact sums** at a fixed bad input; this is not just a failure for the unbounded sum quotients in the earlier supplies. ∎

## 15. The other composite-k issue: can a projection have **two** answers?

Return to the bridge of Proposition 6. This time k can be arbitrarily composite; the residual factors can be as large as desired. A second exponent with `gcd(m−n,λ(k))=2`, where λ is the exponent of the unit group, now gives a square root of unity, not necessarily a sign modulo k. But it gives **two** negative ratios:

    r=R₀/S, t=T₀/Z,      t²≡1,     rt≡r/t≡−1 mod k.

Consequently **both** `(R₀ T₀,S Z)` and `(R₀ Z,S T₀)` after reduction are common pairs (1). Indeed k is prime to every factor, both reduced products divide `R₀ S T₀ Z`, and the character argument of §1 gives the p-unit sums. And unless r or t equals 1 as a rational number these two unordered pairs differ. The same issue arises for the integral matrix (14) of HINGE2 when its exponent test implies `t²≡1` at composite k. A cutoff in k here would be qualitatively different from bounding the shared product in a particular supply.

**Theorem 11 (conditional on (V)).** Fix p as in §1. For all sufficiently large k there is at most one unordered pair of primitive labels giving (1), **even ranging over both orientations, both h and arbitrary even delays**. In fact there can be only one orientation as well. In particular the nondegenerate two-exponent bridge just described has bounded k depending only on p. Equivalently for the uniqueness assertion on a given overlap, all negative vectors in the common box of HINGE2 §10, if present, must coincide up to negation. There is no effective bound here.

**Proof.** Write `F,H,μ,ν` as in §1. For each pair along `k→∞`,

    H>μ²,   χ(H)=−1,   log H=o(log k),
    H (A−B)²/F²=(H−μ²) k²+ν².                                  (20)

These are (4) and the estimates in §§1,3; in particular `F≤√H` and `A,B≤Fk`. Write `c=−ν²/(H−μ²)`. Distinct pairs or orientations give distinct c. At equal orientation equality of H fixes `AB/(A+B)²` by (4), hence the unordered primitive pair. Across orientations equality would require `H_{μ=1}≡1 mod p`, impossible by χ.

Suppose we have two answers on an unbounded sequence, using indices 1,2. Take `x_i=k²/c_i`. Their log heights are `(2+o(1))log k`. The **union** of the primes meeting `0,1,∞` in either coordinate has log weight at most `(3+o(1))log k`: outside primes of the small integers `H_i,F_i,H_i−μ_i²,p`, the zero primes divide k in both coordinates, there are no poles, and the one primes divide `A_i−B_i` respectively by (20).

Use the rational truncated Vojta conjecture (V) of [DRIFT](../z112/DRIFT.md) §4, only on the following two kinds of varieties. For a reduced simple normal crossings divisor D and ample L it gives `h_{K+D}≤N^{(1)}(D)+ε h_L+O(1)` off a proper closed subset, for each positive rational ε.

* If `x₂/x₁` takes infinitely many values, pass to distinct ones. These points avoid any fixed proper closed subset of `ℙ¹×ℙ¹` eventually. Indeed, substitute `x₂=(x₂/x₁)x₁` in a nonzero polynomial. Its coefficients have log height `o(log k)` and not all vanish eventually, giving a contradiction by the root height bound at any remaining zero. Take D the six coordinate sections at `0,1,∞`. Then `K+D=𝒪(1,1)`, of height `(4+o(1))log k`.
* Otherwise fix `b=x₂/x₁≠1` on a subsequence and use `ℙ¹` with `D={0,1,∞,1/b}` in the first coordinate, so `K+D` has degree two and again height `(4+o(1))log k`. The same prime union suffices up to the fixed primes of b. The exceptional set is finite.

In each case use `L=K+D, ε=1/8`. At a prime hitting both components the truncated count pays just once, so the weight bound contradicts (V). This proves the theorem. No assertion for varying p or for two separate rows lacking the common marks. ∎

## 16. Unconditional separation by simultaneous approximation

**Theorem 12.** At fixed p suppose there are two answers as in the proof of Theorem 11 on a sequence `k→∞`. Order `H₁≥H₂` and put

    N=gcd(H₁,H₂),     r=H₁/N,    s=H₂/N.

Then `r→∞` and for every fixed `η>0` eventually `N<r^{7+η}`. In particular `r>H₁^{1/(8+η)}`. This does **not** assert large `H₁/H₂` in the real metric. For the two reduced residual pairings in §15 when neither needs cancellation the ratio of their H's is the **square** of the ratio of their sum quotients. Thus, for example, fixing the ratio of the two quotients already prohibits unbounded k without (V), even allowing the common product and both quotients to grow.

**Bounded parameters.** If `H₁` stays bounded on a subsequence, fix both H's and the orientations. By (20),

    H₁H₂ ∏_{i=1,2} ((H_i−μ_i²)k²+ν_i²)

is an integer square. This quartic has four simple roots since the c's differ. The resulting smooth affine curve of genus one has only finitely many integral points by Siegel. Thus `H₁→∞`. Since `μ=1` has bounded H by CONTACT §11.1, we need only consider `μ₁=μ₂=p` if `N→∞`. In this case `r>s` by (20).

**Approximation lemma (proof included).** Set `t=p²/N`, assume `0<t<1/2`, and write `a₀=0,a₁=1/r,a₂=1/s`, `α_i=√(1−a_i t)`. For each integer `n≥2` there are three linearly independent triples of integers u such that for each triple

    max |u_i| ≤ (C N r⁴ s)^n,
    |Σ u_i α_i| ≤ N³ (C_p (r−s)²/N²)^n,                          (21)

where C is absolute and `C_p` depends only on p.

For `j=0,1,2` take the residues at the three nodes of

    z^j (1−tz)^{n+1/2} / P(z)^n,       P(z)=∏(z−a_i),

using the branch positive on the nodes. Write each residue as `U_{ji}(t) α_i`. These U's are polynomials of degree at most n: take the coefficient of order `n−1` at `a_i` after removing its pole. A term differentiating the fractional power l times (Taylor coefficient convention) gives `binom(n+1/2,l)(−t)^l (1−a_i t)^{n−l}` after removing `α_i`. The binomial denominator divides `4^l` by multiplying the series for an integer power and a square root (for `l≥1`, `4^l binom(1/2,l)` is a signed twice-Catalan number).

Multiply the matrix by `[4N(r−s)²]^n`. The entries become integers. Indeed, after clearing `4^n N^n`, at zero all other inverse node differences are integers. At `1/r` they contribute powers `r^{n+m}(rs/(s−r))^{n+o}` where `m,o` count the Taylor orders used at the two other factors, `m+o≤n−1`. This clears even the denominator `r^{n+2}` potentially contributed by the two numerator factors, and `(r−s)^{2n}` suffices for the remaining denominator. Likewise at `1/s`.

The coefficients before clearing have absolute values at most `[C r⁴ s/(r−s)²]^n`. All binomials and term counts cost at most an absolute exponential. For the inverse differences at `1/r`, writing `D=r−s`, use

    r (rs/D) max(r,rs/D) ≤ r⁴ s/D²;

at `1/s` use `s (rs/D) max(s,rs/D)≤r⁴ s/D²`, and at zero `r²s≤r⁴s/D²`. This yields the first bound of (21). To bound the sums of residues integrate on `|z|=3/(4t)`: each distance to a node is at least `1/(4t)`. The unscaled sums are therefore at most `C^n t^{3n−3}`. This gives the second bound after scaling.

For independence, regard t temporarily as a variable. The determinant of U has degree at most `3n−1` since the column at zero has degree at most `n−1`. It contains the factors `1−a_i t` for `i=1,2` by the displayed Taylor coefficients. Replace the first column by the sums of residues, leaving the determinant unchanged since `α₀=1`. At zero in t the j-th sum has order exactly `3n−1−j`: in the expansion the rational function `z^{j+l}/P(z)^n` has sum of finite residues zero for `j+l<3n−1` and one at equality, and the binomial coefficient there does not vanish. The first two rows restricted to the last two columns have nonzero minor at zero. Otherwise a nonzero linear combination `(a+bz)/P(z)^n` has zero residues at all three nodes (the sum is zero), hence is a derivative of a proper fraction `V(z)/P(z)^{n−1}` by partial fractions. Its numerator after differentiation over `P^n` would have degree `deg V+2≥2` by properness, impossible. Thus the determinant has order exactly `3n−3` at zero and is a nonzero constant times `t^{3n−3}(1−a₁t)(1−a₂t)`. This proves (21).

**Application.** Suppose `N≥r^{7+η}` on a subsequence, so `N→∞` as `Nr→∞`. Put `w=7+η` and choose

    1/(2−2/w) < γ < 1/(1+5/w),          n=⌊γ log k / log N⌋.

Here `log N=o(log k)` by (20), so `n→∞`. As `s≤r≤N^{1/w}`, (21) gives `max|u_i|≤k^{1−δ}`, `|Σu_iα_i|≤k^{−1−δ}` for some fixed positive δ eventually; the constants to the n-th power and the rounding cost `k^{o(1)}`. But `α_i` for i=1,2 differ by `O(k^{-2})` from `|A_i−B_i|/(k F_i)` by (20), since their squares differ by `1/(H_i k²)`. Use these two rationals and 1 in the three forms. Each value now has size `O(k^{−1−δ})` with denominator dividing `k F₁F₂=k^{1+o(1)}`. All must vanish, contradicting independence. This proves the power bound and hence `r→∞`. ∎

## 17. A bound independent of the primes on one side

The examples in §§4–5 leave open using **several** supplies at once. There is a difficulty with iterating Theorem 2: in B the new positive prime V must be comparable to the new negative anchor U. We cannot simply choose one above the exceptional range for the other. The following uniform version for prime supports avoids any height bound for those exceptions.

**Theorem 13.** For each p as in §1 there is a constant `C_p` such that for every finite prime set S, at most `C_p^{1+|S|}` distinct triples `(A,B,k)` in (1) on the positive branch have one sign side `ab` or `a′b′` supported on S. This counts labels and multipliers, not delays, and imposes no condition on the primes on the other side. The finitely many small-branch triples with `μk<ν` can also be included, with no restriction there.

**Proof.** Fix the orientation and the choice of sign side, using the interchange in §1 so the selected entries are a,b. Keep `n=±ν` in (7). For `k→∞`, uniformly without any restriction on S, the proof of Theorem 2 gave

    e,u,F,d,s=k^{o(1)},      a,b=k^{1/2+o(1)}.

Throughout this proof bounded initial k depending on p may be discarded; by (1) they cost only a constant number of triples. Consider the integer vector

    X=(μ d a², −2ds ab, −μ s b²),            Σ X_i=n F²u.

A projective X determines the triple with `A>B`. Indeed `−μ² X₂²/(4 X₁ X₃)=ds` fixes H, and `X₂/Σ X_i=−2ds e ab/(nH)` fixes `eab`, hence k. Equation (4) fixes `AB/(A+B)²`, hence the ordered primitive pair.

We use the rational fixed-form specialization of Evertse's quantitative Subspace Theorem (*An improvement of the quantitative subspace theorem*, Compositio Math. 101 (1996), Theorem 3, large solutions). Here is the full input needed. At each place v of `T=S∪{∞}` use a unimodular triple of integral forms `L_{iv}` from a **fixed finite list**. For primitive `x∈ℤ³` let `H(x)` be its multiplicative height. The solutions of

    ∏_{v∈T} ∏_{i=1}³ (|L_{iv}(x)|_v / ‖x‖_v) < H(x)^{−3−1/2},      H(x) ≥ H₀,

lie in at most `C^{|T|}` proper rational subspaces. Both C and the large-height threshold `H₀` are independent of T: the form heights and degrees are bounded and the dimension and saving are fixed. The determinant factors are 1. One may use the Euclidean norm at infinity in both the inequality and the height, and the maximum norm at finite places.

Take `X₁,X₂,Σ X_i` at infinity and the three coordinates at the primes of S. At infinity the product is `k^{2+o(1)}`. At S the product is at most `(ab)^{-3}=k^{-3+o(1)}` by support. Dividing by the common gcd does not increase the combined product, by the product formula. That gcd divides `n F²u`, so the primitive height is `k^{1+o(1)}`. This gives the asserted cover by planes, enlarging any smaller subspace.

**Counting within a plane.** If the plane contains two independent solution vectors let `k₂` be the smallest cutoff up to which this occurs. Below it the projective point is unique. The plane has an integer normal of height at most `k₂^3` by a cross product. For any solution in it the ratio `a/b` is a root of a nonzero polynomial of degree at most two with integer coefficients of size `≤k₂^3 k^{o(1)}`, by inserting X. Since `(a,b)=1`, the rational root bound shows `k≤k₂^{10}` for sufficiently large initial cutoff. If there are no two independent vectors the plane contributes at most one triple.

On `k₂≤k≤k₂^{10}`, put `Z=log k₂`. The real vectors with coordinates `v_q(a) log q,v_q(b) log q` for q in S have ℓ¹ norm at most `12 Z`. Cover this ball by `C^{1+|S|}` cells of diameter at most `Z/100` in that norm, by the usual maximal separated set and volume comparison in dimension `2|S|`. For two solutions in one cell write `ã=α a, b̃=β b`. Both α and β have logarithmic height at most `Z/100`. Divide (7) by its right side for each solution, substitute the ratios and subtract. This gives a homogeneous quadratic in a,b. If nonzero, clearing the denominators of `α²,αβ,β²` by a common square of the product of the two denominators gives integer coefficients of size at most `exp(4Z/100+o(Z))` (the other coefficients have log height `o(Z)` uniformly in the band). This contradicts the rational root bound since `log max(a,b)=(1/2+o(1))log k`. Hence all coefficients coincide after normalization. The projective X is the same, and so is the triple. Multiplying the two exponential counts proves the theorem. ∎

## 18. An infinite alphabet forbidding even joint reuse

**Theorem 14.** At every fixed p of §1 there exists a set of primes `𝒜` such that:

1. No common pair (1) at either h, orientation or even delay uses only primes of `𝒜` in its two labels. This allows arbitrary products and powers and a new multiplier, with no restriction on the multiplier's primes.
2. The set contains all label primes, **the prime multipliers**, and all primes of `gcd(1+kp^{M+1},k+p^{M−1})` in infinite selections of the B, B′, B″ and one-defect E supplies of HINGE2, for both h. One may meet arbitrary fixed divisibility and valuation requests as there at arbitrarily large w, with arbitrarily large k at each selected stage; all the allowed shape limits are retained. For B one can even keep jointly **all but `U^{o(1)}`** of the eligible primes V in `(U,2U)` at each selected w (`V≡3 mod 4, χ(V)=−1`). This is along a chosen sequence of w, not at every w.
3. In the domain of Theorem 4, conditionally on Dickson for ten affine forms, the set may also include all **label** primes from C sequences with the stated shape limits and prescriptions on both anchors. No requirement here on the primes of k in C.

**Proof.** Begin with 2, also 3 if `p≡1 mod 3`, and in the C domain the primes of g in §5; these are all positive in χ so cannot give (1). At each finite stage let S be the old alphabet, already excluding (1). Call the depth of an odd prime q the valuation `v₂(ord_q p)`. A new block of primes all of one depth, or all of depth at most one, can always be joined if all are large enough in terms of S. Indeed in any actual pair all new primes used have one sign: at even delay depths at most one only permit positive sign, and at a single depth the sign is determined by the delay if admissible at all. The other side is supported on S. By Theorem 2 we can place the new primes above every prime of every such triple, also above the small branch. The threshold is chosen **before** the new primes are specified.

**The two simultaneous blocks in B and B′.** Choose w large compared to the old depths, and so large that every prime of `U=(p^{2^w}+1)/2` exceeds the preceding threshold (all have depth `w+1`), as does every eligible V. A new counterexample would have to use primes of U **and** at least one of the eligible V's: either block alone is safe. Since the V's have depth at most one, a prime of U must be negative; if it were positive all old primes would also have positive sign. Thus the whole negative side is supported on the primes of U. Theorem 13 bounds the number of possible offending triples, independently of the positive side, by

    C_p^{1+ω(U)} = U^{o(1)},

since all primes of U exceed `2^w`. For each such offending triple remove **one** of its eligible V primes from the block. The eligible V's are disjoint from S and the primes of U. This leaves the enlarged finite alphabet safe. By fixed-progression PNT it still contains many choices even within `(U,(1+ε)U)` for any preassigned `ε>0` and w sufficiently large. Thus comparability in B′ is retained.

For each choice being served choose the auxiliary q's as in §4, in one depth block beyond the new threshold. The prime k is `3 mod 4`, so can be added later by the same rule. In B″ and E choose the new prime Q beyond the old threshold, then the `3 mod 4` auxiliary primes beyond the threshold for that extension, and then k. These choices do not affect the fixed-prime arguments for k in HINGE2. For each fixed preparation use an unbounded sequence of selected k by revisiting the request and choosing the next k above the then-current threshold. All resulting private powers use only primes already admitted.

**Primes common to the two mark integers.** In each of these HINGE2 constructions the delay is `M=L y`, with L fixed before k. Before choosing k, for every prime `r≥5` of `p^{2L}−1` not already admitted, also avoid `0,1` for k and `±1` for `pk` modulo r. There is a class left. These new primes are disjoint from the progression factors (the entire auxiliary pool was admitted), and the fixed-progression sieve still applies. At 3 it gives `k≡2 mod 3` by roughness of `(k−1)/2`; if `p≡2 mod 3` the mark gcd is then prime to 3.

After k and the private exponents are chosen, require y coprime to the orders of p at **all** primes of `p²k²−1`. This is consistent: the only conditions on y were oddness and classes modulo powers of primes used for the high lifts. Each prescribed class of positive precision is a unit, since the base and target principal units both have the same **exact** initial depth at that prime by the progression for k (in E at Q take the negative of both). At the other order primes impose `y≡1` by CRT. A prime of the mark gcd divides `p²k²−1` and `p^{2Ly}−1`, hence divides `p^{2L}−1` by this choice. Thus it was already admitted.

**C, conditionally.** Use the ten forms in §5 with one alteration. After choosing L choose a new prime `l≡3 mod 4` larger than all previous exclusions and than `10pL`. Use the form `V/l` instead of V, prescribing `V=Lx+1≡l mod l²`. At l the forms `a,c/2` are automatically different from 0 and 1 modulo l by their constants `L/p,L/(2p)`. For `b,d` avoid those two values each by the choice of t modulo l, possible since x is a unit. The forms `U/g,V/l` are units. Take R,S of the sign choice different from l. At every other prime the zero exclusions are unchanged (at R and S the same sign choices are available). The new form has the same root as V and is integral on the progression. The rest of the Dickson and period argument in §5 and HINGE2 §6 is unchanged, with the half-periods still larger than **V**. Now `V/l≡3 mod 4` because `V≡1 mod 4`. Hence all new primes on the labels, including l, are `3 mod 4` and can be taken above the old threshold together. The choice at l does not alter either prescribed p-adic residue.

Finally use countably many finite stages, alternating all desired integer parameters, both h, and the requests for further multipliers. Each selected finite V block requires only finitely many new preparations per fixed request. Real targets in B, B′ are retained by varying powers; in C one may approximate all positive targets along subsequences by scheduling rational targets and successively smaller errors. A pair over the union would use finitely many primes and would already have occurred at a finite stage. This proves Theorem 14. ∎

## 19. Including the unchosen factors of the large overlap

**Theorem 15.** The **same** alphabet in Theorem 14 can also contain all the label primes, multiplier primes and primes of the mark gcd from sequences in Theorem 5, for both h and every permitted ε. In particular this includes all primes of `(pk+1)/h` on those sequences, not merely a preselected subset. The exclusion of common pairs still holds after arbitrary mixing, repartitioning, taking new powers and changing k and the even delay.

This is not a consequence of the shortfall in Proposition 6: the new multiplier need have no size relation to any of the old ones. Nor can we decide one prime block at a time as in §18, since the unchosen cofactor can carry many depths.

**Proof.** We show how to add one arbitrarily large Theorem 5 instance to the current finite alphabet S without permitting any common pair. If `p≡1 mod 3`, put 3 into the **initial** alphabet before starting any construction: this is safe since `χ(3)=1`. Assume all previously required primes have already been included. The parameters `δ,n` in §§7–9 are fixed, as are S and a divisibility requirement J. The constants in Theorem 13 are independent of the primes chosen in the following argument.

**Sieve preparations.** Fix a large cutoff R, then the constant H of §7, then take X sufficiently large. Enlarge the progression modulus D in the counting argument to

    D′=D ∏_{3≤r≤R, r prime} r.

Use `k≡2 mod 3` and avoid `k≡0,1` and `pk≡−1` at each other new prime (at p the last is automatic). These classes exist, the new primes are disjoint from D for large X, and no new odd divisor of the progression modulus divides `k−1`. Thus every prime of `Z₀` through R belongs to S: only 3 is possible and then only if `p≡1 mod 3`. The formulas for `D₀,Z₀` themselves do not change.

As before choose the pool `q_i`. Adding the entire pool to S is safe once X is large by the one-block rule in §18. In (11) also require that adding all four tuple primes to this enlarged alphabet is safe. For the three Y-primes first, the new primes have the same depth. Hence the other sign side in any offending triple is supported on S and the pool. There are `O_{p,S,n}(1)` such triples by Theorem 13, including the small branch. Only those with at most three primes outside the old set and pool could occur; discard their outside primes from the Y choices. After fixing the Y's do the same for ℓ, with at most one outside prime. These deletions change (11) by a power-saving error in X since each tuple prime exceeds `X^{5δ}` and the other harmonic interval sums are bounded. Write `S₁` for this safe finite set, of size at most `|S|+n+4`.

The lower bound (13) still holds with `D′` for D and an implied constant independent of R,H. Indeed the only changes are the safe tuple selection, the lower bound `1/φ(D′L)≥1/(D′L)` and deletion of further local factors in the lower sieve. The extra fixed multiplier keeps the same level bound and bounded multiplicity. The upper bounds of §8 now cost at most an additional factor `O((log R)^3)` by Mertens since `D′L/φ(D′L)≪log R`; the other constants are independent of R,H. The losses for bad order primes are still small by taking H sufficiently large **after** R. In particular such bad primes exceed R and are coprime to the added progression factor. Keep (14) and `ℓ∥Z₀` throughout.

**All the remaining factors of `Z₀`.** First exclude offenders not using the new k as a label prime. Any such offender needs primes of `Z₀/ℓ` outside `S₁`. Write m and b for the two squarefree products of these outside primes actually used on the two sign sides, smaller first, allowing the empty product. The small branch cannot use such a prime for `R>p²`. Put `t=mb`. Then

    t | Z₀/ℓ,       (t,p D′L)=1,         b≥max(m,R),       m≪_p √X.

For **each** m the number of possible offending triples, hence also the number of candidate b's, is at most

    C_p^{1+|S|+n+4+ω(m)}

by Theorem 13 with support `S₁∪{r:r|m}` on one side. This list can be taken independently of k once the tuple is fixed. Here and below a candidate in the list imposes `pk≡−1 mod t` on the **construction** multiplier k; its own attempted common multiplier is arbitrary.

Measure the loss for a fixed tuple relative to `X/(D′L log² X)`. When `t≤X^δ` apply (15) to `k,k−1` on the progression with step `D′L t`; its length is more than sufficient there. The loss per candidate is

    ≪ (log R)² (t/φ(t))² / t ≪ (log R)² R^{−1/4} m^{−3/2},

using `(t/φ(t))²≪t^{1/8}`, `t≥m max(m,R)`. Since `∑ C_p^{ω(m)} m^{−3/2}` converges by its Euler product, these losses are as small as needed after choosing R in terms of `p,S,n,δ`.

When `t>X^δ`, count all integers in that progression, at relative cost `O((log X)²(1/t+D′L/X))`. Here `1/t≤X^{−δ/4}m^{−3/2}`. For the endpoint, `∑_{m≪√X} C_p^{ω(m)}≤X^{1/2+o(1)}` by the divisor bound, and `D′L≤X^{1/2−10δ}`. Thus the remaining cost tends to zero. Summing over the tuples uses just (11), so a fixed fraction of (13) survives.

**Even the construction multiplier.** The previous count would have an endpoint problem if we simply put k into `S₁` while counting k. Instead, suppose an offender now uses k. The prime k must be its **largest label prime**: the tuple and pool primes are smaller and `Z₀/ℓ≪_p X^{1−5δ}`. The small branch is impossible and k has positive sign since `k≡3 mod 4`. Outside S all negative primes have a single depth at least two. The pool primes and ℓ are therefore excluded, and either all such primes divide Y or all divide `Z₀/ℓ`, because (14) separates the depths. In either case their radical m is at most `X^{1−4δ}`. Count over m **before fixing any tuple**. By Theorem 13 there are at most

    ∑_{m≤X^{1−4δ}} C_p^{1+|S|+ω(m)} ≤ X^{1−4δ+o(1)}

possible offending triples, each determining the construction k by its largest prime. This is negligible in (13) even counting tuple multiplicities by §9. All remaining choices of §9 work as before. In particular a prime from the pool may move between U and V without invalidating the exclusion.

This permits each extension in the scheduling of §18. Let J tend through factorials and ε decrease to zero on suitable subsequences. This proves the assertion about the labels and multipliers. For the mark gcd in Theorem 14, the following choice even gives

    gcd(1+kp^{M+1}, k+p^{M−1}) = hP.                               (22)

**Keeping the whole mark gcd.** In the new progression at `3<r≤R` avoid also `pk≡1` (still at most four exclusions). Require `Y_i∥pk−1` for each of the three Y-primes and no prime `r|T=(pk−1)/(2Y)` with `r≡1 mod 2^{w+1}`. The first failures cost `O(X/(D′L Y_i))` per tuple, as `D′L Y_i<X`. For the second, the small r estimate in §8 for `r≤√X` works unchanged with the class `pk≡1 mod r`. Such a bad prime is coprime to `D′L` after the exactness conditions.

For `r>√X` put `t=T/r≪_p X^{20δ}`. Then `(t,D′L)|3`: T is odd, avoids all three Y-primes, and no pool prime or ℓ divides it. The congruence `2Yt | pk−1` thus gives, if compatible, a step between `D′Lt/3` and `D′Lt`. Along that progression the increment of `r=(pk−1)/(2Yt)` has dyadic valuation `v₂(h)`, so its required class increases the step by `2^{w+1}/h`. The length still exceeds `X^{9δ}`. For the upper sieve on `k,k−1,r` the three roots away from the exceptional primes are `0,1,1/p`, adding only the fixed primes of `p−1` to the exceptions of (15). Summing as in §8 gives a relative cost `O_{p,δ,n}((log R)^3 2^{−w})` here; that for the small r was `O_{p,δ,n}((log R)^3 λ/2^w)`. Both vanish.

Now an odd prime power in the gcd divides `pk−1` or `pk+1`. In the first case W must be negative there, impossible on T. Thus the odd part divides `Y(pk+1)`, and the dyadic precision is exactly h. Conversely `hP` divides the gcd by (8). This proves (22) and finishes Theorem 15. In fact at this k for any even delay of dyadic valuation **at least** w the gcd still divides `hP`, since the obstruction on T persists and the dyadic mark precision is unchanged. We do not include arbitrary primes of `pk−1` in the alphabet. ∎

### Trying new primes

**Lemma 16 (phase-free sparsity).** For prime `p≡1 mod 8` the number of triples `(A,B,k)` in (1) with `k≤Z`, `Z≥1`, is at most

    C p^{10} log(2Z) exp(√(32(log p)²+8 log p log Z))              (23)

with an absolute constant C. This counts both h and both orientations, not delays. It is enough to keep the coprimality, sum and p-unit requirements, `4AB|μ²k²−ν²`, and on the positive branch `H>μ²`, where `H=(μ²k²−ν²)F²/(4AB)`, `F=(A+B)/k`. The last condition cannot just be dropped from this unmarked version: for `μ=1` take `A=(k+p)/2,B=(k−p)/2` at any odd p-unit `k>p`, giving `H=1`.

**Proof.** The small branch costs `O(p⁵)` even by trivial counting. Otherwise order `A>B`. We have `H≤p⁴/16` if `μ=1` by the descent in CONTACT §11.1. For `μ=p` the descent in MIRROR §7.1 gives

    4H≤p^{8i},     B≥(ρ/p²)^{i−1},      ρ+1/ρ=4H/p²−2,    ρ>1

with integer flip index i and conic parameter `4H` there. These descents need only the unmarked conditions stated. Thus `ρ≥H/p²`. For `H>p⁸` write `z=log H, L=log p`. As `B≤√H k`,

    (z/(8L)−1)(z−4L) ≤ log B ≤ z/2+log k,
    z ≤ 8L+√(32L²+8L log k).

The last inequality also holds for `H≤p⁸`. Now fix **only** `H,μ` and restrict `k∈[Y,2Y]`. By (20) the rationals `|A−B|/(F k)` are distinct for distinct k and lie in an interval of length at most `ν²/(2√(H(H−μ²)) Y²)` by the difference of square roots. Their spacing is at least `1/(4HY²)` since `F≤√H`. Thus at most `1+2ν²√(H/(H−μ²))=O(p²)` values occur. At each k there is at most one unordered primitive pair by (4). Summing over H and dyads gives (23). ∎

**Corollary (external primes, unrestricted size of labels).** For any fixed `0<α<1` there is `c=c(p,α)>0` such that the selected prime multipliers k in B/B′/B″/E and Theorem 5 can simultaneously be required to have **no** common pair (1) at any

    k′=jk+b,      j≥1,     |b|≤k^α,      log k′≤c (log k)²,

with j,b integers. Here **all** label primes are allowed, and either orientation, either h and any even delay. In particular lifting the modulus by an arbitrary polynomially bounded integer factor, or perturbing it at a fixed power saving, need not repair the missing common label even with new primes.

For `X<k≤2X` apply (23) with `Z=exp(c log²(2X))`. Each pair `k′,b` with `|b|≤(2X)^α` and `k′>b` excludes only `O(log X)` primes k, by divisibility into `k′−b`. Choosing c small enough thus costs `O_{p,α}(X^{(1+α)/2})` primes k. This power saving is negligible in both the fixed-progression HINGE2 sieve and (13) with the modifications above. ∎

**Remaining gap (Assessment).** It is the selection of k, not just the precision of the two marks, that must change in these supplies. The sparse set in (23) is an upper bound, not a way to find an admissible multiplier and impose all its orders. A new construction could instead use primes outside the joint alphabet and multipliers outside the corollary, or try to pay four without coincidence. The partial transfer in §10 still needs a divisibility on private factors, and the unit-label route in §12 does not even have the required input at 2521. No general four-specific supply follows.

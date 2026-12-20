## §0

Result: The HINGE2 B, B′, B″, C and one-defect E supplies can each use a set of primes from which **no** common pair can be made, even changing all powers, the partition into labels, the common multiplier, the orientation and the even delay.

Label: PROVED (elementary obstruction §§1–2,4; §3 relative to CONTACT §11 and MIRROR §§7,11 including the number-field Subspace Theorem; supply relative to the prime inputs of HINGE2 §5); CONDITIONAL for C on Dickson as in §5.

Scope: Same positive integer multiplier on both marks, no primality or size requirement on it. No impossibility for a new prime supply or for ES.

Review: none yet.

Triage: BARRIER-SCOPED

STATUS delta: none

# COMMON — can the primes of two complete rows be used again?

| Screen | Scope |
|---|---|
| F1 odd squares | The character identity in §1 fails on units at an odd square. No exclusion of scaled solutions. |
| F2 numerator eight | The obstruction and the supplies coexist at `8/241`. Neither the common multiplier in HINGE2 nor the absence of a common pair over its primes decides ES. No argument for positivity from these data. |
| F3 composite zeros | Prime base only; no supply asserted at 4545 or on the 285 composites in `data/z58/screens/`. |
| F4 restricted zeros | No line-positivity claim. The restrictions below hold at the fourteen (★) zeros, the 38 restricted zeros and the twelve C-even controls in `data/z58/screens/` whenever in the prime domain. |

## 1. Comparison with one missing column

Let `p≡1 (8)` be prime, `h=4 or 8`. A common pair has positive coprime labels A,B, positive `k|A+B`, `p∤ABk(A+B)`, and an even delay `M≥2`. With `W=p^M`, take `(μ,ν)=(p,1)` or `(1,p)`. We require

    μ k ≡ −ν W ≡ −ν/W   mod hAB.                                (1)

These are exactly the opposite marks at `M±1` of [CONTACT](../z110/CONTACT.md) §11 with equal multipliers. Thus `W²≡1` and `hAB | μ² k²−ν²`. In particular `k≡3 mod 4`. If `μk<ν` already `hAB<p²`; equality is impossible. Otherwise split, as in CONTACT,

    (μk−ν)/2=e ab,     (μk+ν)/2=u a′b′,     A=aa′,     B=bb′.    (2)

The half-factors are coprime, the first odd, and their product is a multiple of AB. On the odd prime powers in `ab` the sign of W is negative and on those in `a′b′` positive. In particular every prime of `ab` has `v₂(ord_q p)=1+v₂(M)`; every odd prime of `a′b′` has `v₂(ord_q p)≤v₂(M)`. A sign always refers to W, **not** to the character `χ=(·/p)`.

**Theorem 1 (elementary).** On (2), put `T=min(a,b,a′,b′)`. Then

    max(a,b,a′,b′) < 4 p⁷ T³.                                  (3)

In particular if one sign has at most one distinct prime in its support (count 2 on the positive side), **each** prime on the labels is below `4p⁷`. This last conclusion includes the small branch `μk<ν`. Neither depth nor compact shape is needed. This is a restriction on the sets of primes, not just on the size of the particular multiplier used to construct the two rows.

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

For S-unit a,b alone, a minimal zero subsum containing the right hand side is impossible by the almost-unit lemma of MIRROR §11 at scale `log k`: it would make some monomial of size `k^{1+o(1)}` have small height. For the sums version use that section's Laurent consequence on the fixed list of rational summands. On a subsequence a,b are Laurent polynomials in the resulting independent variables with rational coefficients of height `o(log k)`, and (7) holds identically for all sufficiently late indices. One quarter of the discriminant of the left hand quadratic is `H(H−μ²)`, nonsquare because `gcd(H,μ)=1` and `χ(H)=−1`. Thus the two linear factors are conjugate over a quadratic extension. Since their product is a nonzero constant each is a scalar times a Laurent monomial, and conjugation fixes the exponents. The exponents must therefore both vanish, making a,b constant polynomials. Their evaluations then have height `o(log k)`, a contradiction. This is a finiteness proof, not an effective cutoff. ∎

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

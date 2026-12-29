# FORCE — activated shifts can all miss the square class

## §0

Result: For every fixed positive integer J, at arbitrarily large prime least nonresidues ℓ one can have a hard prime `p≡1 (840)` with an active inverse shift below ℓ but **no** `m|ap+b` with `m≡−y²` or `−p y² mod 4ab` at **any** price `ab≤Jℓ`. No size restriction on m or y. Activation means a divisor of negative sign modulo p. A separate ★ hit (§1) can be planted at a prescribed price `R>Jℓ`, even `Jℓ+1`.

Label: §1's simultaneous existence theorem, including the exact first activations and ★, is CONDITIONAL on qualitative Dickson for finite admissible lists of positive-leading-coefficient affine forms, plus reciprocity, CRT and Dirichlet's theorem. One use suffices (§4.3); the two-stage proof in §§2–3 also gives the special factorization (7) with `p≡1` at all small primes except ℓ. §1's transfer identities, sign lemma and common-factor reduction are unconditional and elementary.

Result (§4): Unconditionally, at `ab≤Jℓ`, (1) requires a prime **on each side** of `m d=ap+b` above `p^{1/(10000K)}`, `K=∑_{a≤Jℓ}⌊Jℓ/a⌋`, at infinitely many p per selected ℓ. Thus **every full-credit Type I quotient** `a=(1+p d y²)/k` at a direct level `k<p` exceeds `Jℓ` there (already on a fixed reduced progression for each such ℓ). Retains activation by the least nonresidue; exact first activation here only for divisors supported on primes through the cutoff. Label: PROVED relative to Dirichlet's theorem, reciprocity, CRT, elementary Bonferroni, Mertens, PNT and Bombieri–Vinogradov. The input-prime threshold and count constants may depend arbitrarily on J,C,ℓ. No claim about the exponent at growing J or ℓ without that order of choices.

Scope: All positive integers a,b including noncoprime pairs, even y allowed. **Under Dickson**, excludes [PUSH](PUSH.md) (3) through `h≤Jℓ` and every direct lift of either type at **shift price** `ab≤Jℓ`, where `x=Gdb` and b is the uncredited factor (§1). Only for full credit is this price the quotient a alone (PUSH §§1,6 at `da8854de0`). **Without Dickson**, §4 gives no blanket Type II exclusion by price alone. No obstruction to other prices or ES, no general strict-drop supply.

Regime: J, then C, then a sufficiently large admissible ℓ, then arbitrarily large p; the range `Jℓ` is `o(log p)` at each fixed ℓ. We may and do take `log p>2Jℓ`, and in the sieved construction `log p>10000K log B₁` so the cutoff exceeds B₁. No assertion through `log p` or `ℓ^{1+ε}`. For fixed auxiliary choices the unsieved progression has relative prime density `1/φ(M)`; the sieved and Dickson constructions select sets of density zero (§4.4). This does not estimate the prevalence of the obstruction itself.

Review: Cross-lab hostile Opus, all ACCEPT-WITH-FIXES. At `56c7c4578`, [A](../../data/z132/xreview/REVIEW_FORCE_OPUS.md) `0bac42ff1`, [B](../../data/z132/xreview/REVIEW_FORCE_OPUSB.md) `b9dfefdfa` and [C](../../data/z132/xreview/REVIEW_FORCE_OPUSC.md) `e09c0329f` checked §§1–3 by hand, including Dickson admissibility, PUSH interface, signs, ray coverage and minima. All three replayed sign and gcd tests; A also tested reciprocity, A/B the ray enumeration and prices, B the zero incidences, C the general-credit converse (28,044 lifts). At `967658814`, [D](../../data/z132/xreview/REVIEW_FORCE_OPUSD.md) `50e9d15a1` checked §1, all §4 arguments including the sieve and single Dickson alternative, and rechecked the cases and signs in §§2–3; [E](../../data/z132/xreview/REVIEW_FORCE_OPUSE.md) `4356f2e77` checked §1 and §4 including that alternative and PUSH scope, not the separate §§2–3 construction beyond overlaps. D/E replayed sign, gcd and price tests, D also numerical sieve bounds and E the Type I baseline and small examples of §4's cases A/B (case C by hand). No end-to-end numerical realization, proof of Dickson or priority claim. Review fixes here, including explicit converse and scope, not separately audited.

Triage: BARRIER-SCOPED (small-price inverse-shift proposal, conditional all-divisor trap and unconditional bounded-support trap).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The active labels use a prime ℓ with `(ℓ/p)=−1`; there is no such Jacobi sign at a unit square.|
|F2 numerator eight|The sign calculation uses `4ab` and p's dyadic class. The separate ★ has a factor four, not necessarily eight. No prediction at 131,241.|
|F3 composites|p is prime, with reciprocity and an actual least nonresidue. No assertion at 4545.|
|F4 restricted|The ★ hit is planted separately on the constructed sequence, not inferred universally. No prediction at 409,2521,3361.|

**Screen.** The required sign modulo p need not force the square class at the primes dividing `4ab`, even when both negative divisors and their large complements are available. The obstruction holds at each constructed p, not by transfer of an average to a prescribed p. Compare [z127 WILD](../z127/WILD.md) §§1–2 on HJ payment and [z126 WILD](../z126/WILD.md) §§1–2 on the one-digit profile. The question about general `ap+b` was suggested by the director.

## 1. Statement and sign test

Let `χ=(·/p)` at a prime `p≡1 (840)`. Call `ap+b` **active** if it has a divisor with χ negative, and its price `ab`. Fix `J≥1` integral and an odd prime `C>3J` with `(2/C)=−1`. There are arbitrarily large primes ℓ and for each such ℓ infinitely many primes `p≡1 (840)` with the following simultaneous properties, subject to §0:

* ℓ is the least nonresidue at p, `p≡1/C mod ℓ`. The first active `hp+1` has `h=ℓ−C`, and the least active price over all shifts is `(2ℓ−1)/C`.
* For all positive integers `a,b` with `ab≤Jℓ`, neither choice `α=1,p` admits

      m | ap+b,        m>0,        m≡−α y² mod 4ab                       (1)

  for **any** integer y.
* **★** `4uBC₀−u−B=p` has a solution in positive integers, giving `4/p=1/(uBC₀)+1/(pBC₀)+1/(puC₀)`. One may prescribe one `R>Jℓ` before choosing p: §3 gives (1) at `(a,b)=(1,R)`, `m=f`, `α=y=1`.

**All-credit translation.** At a direct `0<k<p`, `k≡3 mod 4`, write `x=(p+k)/4`. A lift has `G|x`, root `u>0`, `k|T+4Gu²` with `(T,α)=(1,p)` in I and `(p,1)` in II. Set

    d=(u,x/G),   y=u/d,   b=x/(Gd),   credit Gd,   debt y.

Then `(b,y)=1` and `(k,p x)=1`. Multiplying the congruence by b and using `4x≡p mod k` gives `k|b+α d y²` after cancelling T. Thus **every** lift gives (1):

    a=(b+α d y²)/k,    m=4abG−α y²,    m d=a(p+k)−(ka−b)=ap+b>0.

Full credit means `b=1`. At other credits it is `ab`, not the quotient a, which measures this shift; it is not the lift price `Gu` either. Conversely for (1) at coprime `a,b` with `ab<p`, `y>0`, put `G=(m+α y²)/(4ab)`, `d=(ap+b)/m`, `x=Gdb`, `k=4x−p`. Then `ka=b+α d y²`. If `k<p`, this gives the indicated lift by reversing the congruence, since `k≡−p mod b` gives `(b,k)=1` and `(m,ab)=1` gives `(b,y)=1`. No minimality or link to a previous debt is needed.

**Common factors.** It suffices to exclude (1) for coprime a,b. Indeed write `g=(a,b)`, `a=gA, b=gB`, `s=(g,y)`. Then `s²|m`, and `m₀=m/s²≡−α (y/s)² mod 4(g/s)²AB`. Hence `(m₀,g/s)=1` since `(g/s,y/s)=1` and `g<p`. From `s²m₀ | s(g/s)(Ap+B)` we get `m₀|(g/s)(Ap+B)` and hence `m₀|Ap+B`, giving (1) for A,B. There is no assumption that m itself is prime to g.

**Sign lemma (coprime case).** Suppose `(a,b)=1`, `ab<p`, and (1) holds. Then `(m,ab)=1` and

    χ(m)=−1     if α=1,              χ(m)=−χ(ab)     if α=p.         (2)

In fact `(m,p)=1` too. Write `m=2^e M` with M odd. By reciprocity and `ap≡−b mod M`,

    χ(m)=(−ab/M).

If y is odd then `m≡3 mod 4`, so `(−ab/m)=−(ab/m)`. For each odd prime `r|ab`, `(r/m)=(−m/r)=(α/r)`; when `2|ab`, `m≡−1 mod 8`, giving `(2/m)=1`. This gives (2). If y is even, `4|m` and `(m,ab)=1` force a,b odd. Then `4|ap+b` and `p≡1 mod 4` give `ab≡−a²≡3 mod 4`. Thus `(−ab/M)=(M/ab)=(2/ab)^e (−α/ab)`. If e is odd then `8|m`, hence `ab≡7 mod 8` and `(2/ab)=1`. Again (2) follows. ∎

## 2. A prime ℓ with clocks at all the active rays

Here Z denotes the prime variable which will become ℓ. Require

    Z≡1 mod 8,      Z≡1/2 mod C.                                    (3)

For coprime a,b with `ab≤Jℓ` and `ℓ|a+Cb`, write `a+Cb=cℓ`. Since `ℓ/(C+1)≤max(a,b)≤Jℓ`, we have `min(a,b),c≤(C+1)J`; in fact `cℓ≤C(ab+1)` gives `c≤CJ` for large ℓ. For large ℓ only one coordinate can be bounded by `(C+1)J`, so the applicable ray below is unique. Use the following finite list of pairs, including even those not needed later. Write `N=(C+1)J`, take `1≤c,e≤N`, and use

    (cZ−Ce,e),      (e,(cZ−e)/C),                                    (4)

omitting the second pair if nonintegral in (3). In each pair call the growing coordinate L_i and the sum S_i. Add to the **sum list only** the forms

    S=e+jZ,         1≤e,j≤J.                                         (5)

Choose a finite cutoff B₀ larger than `840,N,C` and the number of forms including Z. For all primes `q≤B₀` other than C prescribe `Z≡1 mod q`, and keep (3). In (5) no value is divisible by C because `0<2e+j≤3J<C`.

For each pair i in (4), let `z_i>0` be the rational zero of L_i. We will use a distinct auxiliary prime `r_i>B₀`, with

    Z≡z_i mod r_i,       r_i≡−1 mod 8∏_{2<q≤B₀ prime} q.              (6)

In particular `r_i|L_i(Z)`, and `Z` is a nonzero square mod `r_i`: every prime through B₀ is a square there by reciprocity and `z_i=Ce/c` or `e/c`. But `−1` is nonsquare. Take these primes sufficiently large that every nonzero rational value of one of (4)'s sums or (5) at any `z_i` is a unit at the selected primes. The only possible zeros of sums there are of first kind in (4). If `S_j(z_i)=0`, then

    z_i=(C−1)e_j/c_j < Ce_j/c_j=z_j.

Thus in order of increasing `z_i` we may additionally require `r_j≡−1 mod r_i` for **each** such incidence. As both primes are `3 mod 4`, this ensures `(r_i/r_j)=−(r_j/r_i)=1`. Dirichlet's theorem gives the primes with all the requirements, including in the case of repeated `z_i` (there is no edge within a tie). No prime `r_i` divides a sum in (5) on our progression.

Call the `r_i` and the primes `≤B₀` fixed. Use CRT and refine the progression to fix the exact valuations in every sum at these primes. Choose an ordinary positive representative with all sums nonzero and freeze enough digits at each prime (also beyond any loss to the denominator C), retaining the prescribed first digits including `Z≡z_i mod r_i` and `Z≡1 mod q` for primes `q≤B₀` other than C. Write `S_i(Z)=F_i R_i(Z)` where `F_i` is its entire fixed factor supported on these primes, likewise in (5). The affine forms Z and all the R's are integral on the progression, of positive slope and simultaneously admissible: at the fixed primes they are units; at every other prime no nonconstant slope vanishes since its numerator apart from progression factors is `≤N`, and the number of forms is below the prime. In particular the forms are primitive (a content prime would violate admissibility), so proportional forms are equal and included just once. By Dickson take arbitrarily large primes `ℓ=Z` with all the R's prime, larger than all the fixed primes.

This ensures two useful facts:

1. In (4) **every prime** of `S_i(ℓ)` is square modulo `r_i`. Indeed all fixed primes occurring there are squares by (6) and the extra prescriptions in increasing order; the remaining prime is a square too since `S_i(ℓ)≡e_i mod r_i`.
2. In (5) **every prime** of `e+jℓ` is square modulo ℓ. The fixed factors are from primes `≤B₀` other than C, all squares at ℓ by (3), reciprocity and the Z classes. The remaining prime is a square since the sum reduces to `e mod ℓ`.

## 3. The second prime and the coprime exclusion

Fix one of these ℓ sufficiently large compared with all previous constants. Use **all** coprime pairs `ab≤Jℓ`. Require `p≡1/C mod ℓ`; then `χ(ℓ)=(C/ℓ)=(2/C)=−1`. Prescribe p equal to 1 locally at every other small prime as follows. Choose a cutoff `B₁` larger than `2Jℓ`, all the `r_i` and the total number of pairs plus one. For each prime `q≤B₁`, `q≠ℓ`, take `p≡1` to sufficiently high order that `v_q(ap+b)=v_q(a+b)` throughout this finite list. Include `p≡1 mod 840`. At ℓ, forced divisibility occurs exactly on (4)'s applicable rays, at most a fixed number depending on J,C. A refinement mod `ℓ²` ensures the exact valuation there is one for all these pairs since each excludes one next digit and `ℓ∤a`. Consequently we may ask for

    ap+b=(a+b)_{ℓ′} ℓ^{[ℓ|a+Cb]} Q_{a,b},                          (7)

with Q prime, where the subscript removes all powers of ℓ. To plant ★ take an integer `R>Jℓ` and a prime `f≡−1 mod 4R` larger than `B₁` and every `|aR−b|`, and set `p≡−R mod f`. None of our forms vanishes there. The integral affine forms p and all the Q's on the progression are admissible by the same reasoning as in §2 (the remaining primes exceed every slope factor from a). Dickson supplies infinitely many simultaneous primes, which we take sufficiently large that every Q exceeds `B₁`. We have ★ with `u=R, B=(p+R)/f, C₀=(f+1)/(4R)` since `4uBC₀−u−B=Bf−R=p`. This is the promised hit `m=f|p+R`, `f≡−1 mod 4R` at price R. By reciprocity ℓ is the least nonresidue.

For a coprime pair in (7) denote the first factor by S. Every prime of S has positive χ. Also `χ(ap+b)=χ(b)`.

* If `ℓ∤ab` and `ℓ∤a+Cb` then Q has positive χ too. This excludes (2).
* If `ℓ|a+Cb`, then `ℓ∤ab` and `S=a+b`. The two negative factors are ℓ and Q. In (4) take the corresponding i. Every prime of S is a square at `r_i` by §2. Moreover `Q≡1/ℓ mod r_i`, since p is 1 there. Thus **every** divisor in (7) is a square unit at `r_i`. But `r_i|ab` and `−α` is nonsquare there. This excludes (1) directly.
* If `ℓ|ab` then `ℓ∤a+Cb` and `S=a+b` is of type (5). If `ℓ|a`, then Q has positive χ, excluding α=1. Also `Q≡1 mod ℓ`; every divisor is a square there by §2, excluding α=p as `−p` is nonsquare modulo ℓ. If `ℓ|b`, then Q has negative χ and `Q≡p mod ℓ`. For α=1 the required m must contain Q, but would then be nonsquare modulo ℓ whereas `−1` is square there. For α=p it must omit Q by (2), and would be square there whereas `−p` is not.

For these same primes (7) shows the first active inverse price is `ℓ−C`. The least **coprime** active price is `(2ℓ−1)/C`: this value occurs with `a=1`, and any cheaper active pair must be on (4), since shifts with `ℓ|b` are active via `ap+b` itself but cost at least ℓ. The first kind has price `e(cℓ−Ce)≥ℓ−O_{J,C}(1)`. The second has price `e(cℓ−e)/C`, which could be cheaper only if `ec≤2` for sufficiently large ℓ. The condition `c≡2e mod C` then allows only `e=1,c=2`; in particular `(e,c)=(2,1)` would require `C|3`, impossible since `C≥5`. A noncoprime pair `g(A,B)` costs `g²AB>AB` and is active iff `(A,B)` is, since `g≤√(Jℓ)<ℓ` and all its prime factors have positive χ.

## 4. A power range without Dickson

This is a **separate construction**. Take J,C as before, and arbitrarily large prime ℓ in the progression specified below. Set

    K=∑_{a≤Jℓ}⌊Jℓ/a⌋,         Z_p=p^{1/(10000K)}.

For each such fixed ℓ, on `≫_{J,C,ℓ} X/(log X)^{K+1}` primes `X<p≤2X` as X grows, p is `1 mod 840`, has least nonresidue ℓ, satisfies ★ and has **no** (1) at `ab≤Jℓ` with either m **or** `d=(ap+b)/m` supported on primes `≤Z_p`. This includes the full size range `min(m,d)≤Z_p`. In particular a full-credit Type I lift at `k<p` with quotient `a≤Jℓ` is impossible: `k a=1+p d y²` would force `d<a≤Jℓ<Z_p`, and `b=1` in (1). More generally the same deduction `d<a` from `ka=b+p d y²` excludes Type I at any credit **if `ab≤Jℓ`**, not by a alone for arbitrary b. Restricting activation to negative divisors supported there gives precisely the first prices of §1, both attained via ℓ. In particular there really is a negative divisor at `(ℓ−C)p+1`, without any support convention. A negative large prime could activate a cheaper shift. All choices preceding X are fixed, including the dimension K in the sieve. We give details for the absolute constant in the stated exponent.

### 4.1. Only a bounded list needs special digits

Use the list (4), with at most `2N²` pairs. In addition at `ab≤Jℓ` the pairs with `ℓ|ab` number at most `2J²`, since one coordinate is `jℓ` and the other is `e`, with `1≤e,j≤J` (choose `ℓ>J`). Take `B₀>max(840,N,C,4N²+4J²+3)`. As in §2 choose the primes `r_i>B₀` satisfying (6)'s class condition and require `ℓ≡z_i mod r_i`; we do **not** need the extra prescriptions among the `r_i`. Take ℓ arbitrarily large by Dirichlet, with these conditions, (3) and `ℓ≡1 mod q` for primes `q≤B₀` other than C. No primality of the remaining factors of any sums is required.

Fix `B₁>max(2Jℓ,2K+2,max_i r_i)` sufficiently large also for §4.2's Mertens estimate. Use CRT to prescribe p as follows:

* `p≡1 mod 840` and `p≡1 mod q` for all primes `q≤B₀`. Require `p≡1/C mod ℓ`.
* At every other prime `q≤B₁` choose p a square unit so that **none** of the coprime pairs `ab≤Jℓ` with `ℓ|a+Cb` or `ℓ|ab` has `q|ap+b`. This costs at most `2N²+2J²` classes: when `q|ab` there is no condition since `(a,b)=1` and p is a unit. Thus the choice exists even at the `r_i`. In particular p need not equal 1 at the `r_i` but is a square there.
* Plant ★ at a prime `f>B₁` by the prescription of §3 using `R>Jℓ` and `f>max|aR−b|` over all coprime `ab≤Jℓ`. In particular f divides no tested `ap+b`.

These give one reduced class modulo a fixed M supported at the primes through B₁ and f. They already imply least nonresidue ℓ. Suppose further that **no** tested coprime `ap+b` has a prime factor in `(B₁,Z_p]`.

Call a divisor small-supported if all its prime factors are `≤Z_p`. Suppose m or d is small-supported, and `(a,b)=1`.

* For `ℓ∤ab(a+Cb)`, every small-supported divisor of `ap+b` has positive χ: its primes are through B₁ and not ℓ. Also `χ(ap+b)=χ(b)=1`. Thus m has positive χ in either case, contradicting (2).
* On (4)'s active pairs (`ℓ|a+Cb`), every small-supported divisor uses only ℓ or primes through B₀. These are square units at `r_i|ab`, as is `ap+b` since it reduces to `e_i` or `e_i p` there. Thus m is square there in either case; neither `−1` nor `−p` is square.
* For `ℓ|ab`, every small-supported divisor uses only primes through B₀, and not C since `ap+b≡a+b=e+jℓ≢0 mod C`. All those primes have positive χ **and** are squares modulo ℓ. For `ℓ|a`, the same holds for `ap+b` by reduction to b modulo p and modulo ℓ, so m fails for both α as in §3. For `ℓ|b`, `ap+b` has negative χ and is nonsquare mod ℓ since it reduces to `ep` there. Thus m has χ equal to its sign modulo ℓ in either case. But α=1 requires negative χ and square mod ℓ, while α=p requires positive χ and nonsquare mod ℓ.

The common-factor reduction in §1 only removes factors from m; the new complement `d s²/g` is integral and has no additional prime beyond `Jℓ<Z_p`. On the support considered, the only available negative prime at coprime pairs is ℓ itself, exactly on (4)'s active pairs. This proves the claimed activation assertions by the same comparisons as in §3 and the fact `ℓ²>Jℓ`.

**Before any sieve**, the identical proof works with B₁ in place of `Z_p` on the entire prescribed progression. This already excludes the full-credit Type I quotients through `Jℓ` on a progression of relative prime density `1/φ(M)` at each fixed choice of M by the fixed-AP PNT. For comparison every prime `p≡1 (8)` has full-credit Type I quotients `a≥ℓ(p)` at direct levels: if `d<a<ℓ(p)` then `χ(d)=χ(a)=1` and `χ(ap+1)=1`, contradicting (2) for `b=1` (its proof only needs `p≡1 (8)`). For full-credit Type II the identity `k a=1+d y²` does not force d small. After the sieve, such a lift with `a≤Jℓ` would instead satisfy `k=1/a+(p+1/a)y²/m<1+(p+1)y²/Z_p`.

### 4.2. Sieve for the remaining primes

Use primes p in `(X,2X]` of this class modulo M. Put `Y=(2X)^{1/(10000K)}`. For each prime `B₁<q≤Y`, `q≠f`, exclude the `ρ(q)≤K` reduced residue classes from divisibility of some tested coprime `ap+b`. The model probability `g(q)=ρ(q)/(q−1)` is at most 1/2. For any squarefree product d of these primes, the simultaneous bad set consists of `ρ(d)=∏_{q|d}ρ(q)` reduced classes on `Md`. The model probability is multiplicative `g(d)`, against mass `(Li(2X)−Li(X))/φ(M)`.

Here is an elementary lower sieve to keep the dependence on K explicit. Split the primes into bins `(Y^{2^{−i−1}},Y^{2^{−i}}]`, `i=0,1,…` up to the last needed bin. With `w=max(B₁,Y^{2^{−i−1}})`, including the shortened last bin, Mertens gives `λ_i=∑g(q)≤K ∑_{w<q≤w²}1/(q−1)≤2K` since B₁ is sufficiently large. Thus its model avoidance probability `P_i=∏(1−g(q))` is at least `exp(−4K)` using `1−x≥exp(−2x)` on `[0,1/2]`. Let `n_i=100(K+i+1)`. Use the even-order Bonferroni upper truncation `U_i` through order `n_i` and the lower truncation `L_i` through `n_i−1` for the no-bad-prime indicator `I_i` in this bin. These are functions of the individual bad-event indicators. In the independent model

    E(U_i−L_i) ≤ λ_i^{n_i}/n_i! ≤ (2eK/n_i)^{n_i}.

Consequently `∑ E(U_i−L_i)/P_i < 1/2`. Pointwise `0≤I_i≤U_i`, `I_i≥L_i`, so by telescoping

    ∏ I_i ≥ ∏ U_i − ∑_i (U_i−L_i) ∏_{j≠i} U_j.

By independence across bins, the right side has model expectation `∏ E(U_i) · (1−∑ E(U_i−L_i)/E(U_i)) ≥ ½∏ P_i ≫_K (log Y)^{−K}`, since `E(U_i)≥P_i` (for the last inequality use `g(q)≤K/(q−1)` and Mertens at fixed K). On expansion, the right side has coefficients `O(1+log log X)` at squarefree d and support

    d≤Y^{∑ 2^{−i} n_i} ≤ Y^{200K+400} ≤ Y^{600K} ≤ X^{.07}

for large X. Each monomial occurs at most once in each product since the bins are disjoint.

For completeness, write `E_D` for the maximal error over reduced classes mod D in the prime count on `(X,2X]` compared with the logarithmic integral main term. Ignoring the coefficient bound for a moment, the remainder costs at most

    ∑_d ρ(d) E_{Md} ≤ (∑_d E_{Md})^{1/2} (∑_d K^{2ω(d)} E_{Md})^{1/2}.

The first sum inside parentheses is `≪_A X/(log X)^A` for any fixed A by Bombieri–Vinogradov since M is fixed. Using `E_{Md}≪ X/φ(d)` by elementary counting in this range, the second is `≪_K X (log X)^{K²}` by the Euler product and Mertens. Taking A sufficiently large in terms of K absorbs the coefficient bound and gives negligible error compared with the model lower bound times the starting mass. Since `Y≥Z_p`, this proves §4's unconditional bound. ∎

### 4.3. Alternative under one use of Dickson

Even the primes ℓ chosen just by Dirichlet in §4.1 work for §1 if we give up §3's extra digits `p≡1` at all small primes other than ℓ. Instead of the sieve, refine the class of §4.1 to fix all valuations through B₁ (one can keep the valuation at ℓ equal to one on the forced list by the same count as §3). As in §3 apply Dickson to p and the residual prime Q for each coprime pair: all forms are units at the fixed primes, including f, and every remaining prime exceeds the number of forms and divides none of their slopes. One side of every factorization then uses only the fixed primes through B₁. So the same small-support proof works, and the negative primes of the coprime shifts are as in §3 by (7)'s sign argument, even though the fixed factors can now differ from (7). This single use of Dickson suffices for §1 including the unrestricted first activations and the prescribed ★.

### 4.4. Limits of the comparison

For each choice of fixed parameters, the actual sieve survivors of §4.2 have relative prime density zero. Indeed even for `a=b=1` they avoid `p≡−1 mod q` at every prime `B₁<q≤Y`, `q≠f`. On any fixed initial segment of these primes the avoidance proportion among primes tends by CRT and fixed-AP PNT to the product of `1−1/(q−1)`, tending to zero as that segment grows. For both Dickson constructions the same argument applies: the single remaining prime Q of `p+1` tends to infinity. This is not a density-zero claim for the unsieved progression in §4.1 or for all primes with the stated obstructions.

These are **not** seven-period records. [z111 STEER](../z111/STEER.md) §1 and [z126 WILD](../z126/WILD.md) §1 exclude actual short-period hits (the latter even up to any prescribed function of selected least nonresidues), not these square-class tests for unpaid lifts. Here the price may be a multiple of the least nonresidue, and y is free: even after finding the required negative divisor, the *entire* square class with the correct sign can fail. The unconditional bound is a power in p for each fixed selected ℓ, not uniform in ℓ. It does **not** exclude PUSH (4)'s window even at fixed ℓ: both m and d there exceed `Z_p`, and size alone does not force small prime support. Only under Dickson do we exclude **all** m there on the constructed sequence.

The unsieved §4.1 statement at fixed ℓ is a local congruence obstruction in the spirit of [FRONTIER](../../FRONTIER.md) §3 B1. Compare [z126 WILD3](../z126/WILD3.md) §5 Theorem C: progressions of soluble primes at prescribed sufficiently large fixed least nonresidue L defeat specified finite adaptive trees **fixed before L** with adversarial smaller-input witnesses. Here the menu `ab≤Jℓ` scales with the input's own selected least nonresidue at each fixed J. We require actual activation, and the sieve forces a power-sized prime on **both** sides of any surviving test. Neither construction rules out another use of the same shift or a proof using a longer adaptive search.

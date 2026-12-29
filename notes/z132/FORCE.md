# FORCE — activated shifts can all miss the square class

## §0

Result: For every fixed positive integer J, at arbitrarily large prime least nonresidues ℓ one can have a hard prime p with an active inverse shift below ℓ but **no** `m|ap+b` with `m≡−y²` or `−p y² mod 4ab` at **any** price `ab≤Jℓ`. No size restriction on m or y. These p have ★ elsewhere.

Label: CONDITIONAL on qualitative Dickson for finite admissible lists of positive-leading-coefficient affine forms, in two successive uses. Elementary reciprocity, CRT and Dirichlet's theorem. §1's sign lemma unconditional.

Scope: All positive integral a,b including noncoprime pairs; both square classes, even y allowed, giant divisors included. In particular excludes [PUSH](PUSH.md) (3) and full-credit quotients of both types through `Jℓ` (PUSH §§1,6 at `da8854de0`), and the two-parameter version in §1. Not a barrier to larger prices, other transfers at the same levels, or ES. No general strict-drop supply or payment.

Review: none.

Triage: BARRIER-SCOPED (conditional trap for the small-price inverse-shift proposal).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The active labels use a prime ℓ with `(ℓ/p)=−1`; there is no such Jacobi sign at a unit square.|
|F2 numerator eight|The sign calculation uses `4ab` and p's dyadic class. The separate ★ has a factor four, not necessarily eight. No prediction at 131,241.|
|F3 composites|p is prime, with reciprocity and an actual least nonresidue. No assertion at 4545.|
|F4 restricted|The ★ hit is planted separately on the constructed sequence, not inferred universally. No prediction at 409,2521,3361.|

**Screen.** I tried to use the negative divisors of the *first* active inverse shift and their forced large complements. The sign of a divisor modulo p is necessary but does not force the local signs at the prime divisors of the price. Even a growing menu of prices relative to ℓ can miss these tests simultaneously. This is a fixed-input obstruction on the constructed primes, with no transfer from an average, including no inferred prevalence of traps. The modulus of the final hit still moves. Compare [z127 WILD](../z127/WILD.md) §§1–2 on HJ payment and [z126 WILD](../z126/WILD.md) §§1–2 on the one-digit profile. The question about general `ap+b` was suggested by the director.

## 1. Statement and sign test

Let `χ=(·/p)` at a prime `p≡1 (840)`. Call `ap+b` **active** if it has a divisor with χ negative, and its price `ab`. Fix `J≥1` integral and an odd prime `C>3J` with `(2/C)=−1`. There are arbitrarily large primes ℓ and for each such ℓ infinitely many primes `p≡1 (840)` with the following simultaneous properties, subject to §0:

* ℓ is the least nonresidue at p, `p≡1/C mod ℓ`. The first active `hp+1` has `h=ℓ−C`, and the least active price over all shifts is `(2ℓ−1)/C`.
* For all positive integers `a,b` with `ab≤Jℓ`, neither choice `α=1,p` admits

      m | ap+b,        m>0,        m≡−α y² mod 4ab                       (1)

  for **any** integer y.
* `4uBC₀−u−B=p` has a solution in positive integers, so ES holds.

To see the transfer in question, for `m=4abG−y²>0`, put `d=(ap+b)/m`. Then

    x=Gdb,        k=4x−p,        k a=b+d y².

For coprime a,b this produces a Type II lift with coefficient G, root `d y`, credit `Gd` and debt y when positive and direct (`k<p`): indeed `(m,ab)=1`, hence `(b,y)=1`, and multiplication by b converts the lift congruence into the last identity using `4x≡p (k)`. For either type at **full credit** x, write `x=Gd, u=d y`, so `k|1+α d y²` with α equal to 1 in II and p in I. Then `a=(1+α d y²)/k` gives `(4Ga−α y²)d=ap+1`. The obstruction to (1) is before testing size, minimality or a link to a previous debt.

**Common factors.** It suffices to exclude (1) for coprime a,b. Indeed write `g=(a,b)`, `a=gA, b=gB`, `s=(g,y)`. Then `s²|m`, and `N=m/s²≡−α (y/s)² mod 4(g/s)²AB`. Hence `(N,g/s)=1` since `g<p`. From `s²N | g(Ap+B)` it follows that `N|Ap+B`, giving (1) for A,B. There is no assumption that m itself is prime to g.

**Sign lemma (coprime case).** Suppose `(a,b)=1`, `ab<p`, and (1) holds. Then `(m,ab)=1` and

    χ(m)=−1     if α=1,              χ(m)=−χ(ab)     if α=p.         (2)

In fact `(m,p)=1` too. Write `m=2^e M` with M odd. By reciprocity and `ap≡−b mod M`,

    χ(m)=(−ab/M).

If y is odd then `m≡3 mod 4`, so `(−ab/m)=−(ab/m)`. For each odd prime `r|ab`, `(r/m)=(−m/r)=(α/r)`; when `2|ab`, `m≡−1 mod 8`, giving `(2/m)=1`. This gives (2). If y is even, `4|m`, so a,b are odd and `ab≡3 mod 4`. Thus `(−ab/M)=(M/ab)=(2/ab)^e (−α/ab)`. If e is odd then `8|m`, hence `ab≡7 mod 8` and `(2/ab)=1`. Again (2) follows. ∎

## 2. A prime ℓ with clocks at all the active rays

Here Z denotes the prime variable which will become ℓ. Require

    Z≡1 mod 8,      Z≡1/2 mod C.                                    (3)

For coprime a,b with `ab≤Jℓ` and `ℓ|a+Cb`, write `a+Cb=cℓ`. We have `min(a,b),c≤(C+1)J`. Use the following finite list of pairs, including even those not needed later. Write `N=(C+1)J`, take `1≤c,e≤N`, and use

    (cZ−Ce,e),      (e,(cZ−e)/C),                                    (4)

omitting the second pair if nonintegral in (3). In each pair call the growing coordinate L_i and the sum S_i. Add to the **sum list only** the forms

    S=e+jZ,         1≤e,j≤J.                                         (5)

Choose a finite cutoff B₀ larger than `840,N,C` and the number of forms including Z. For all primes `q≤B₀` other than C prescribe `Z≡1 mod q`, and keep (3). In (5) no value is divisible by C because `0<2e+j≤3J<C`.

For each pair i in (4), let `z_i>0` be the rational zero of L_i. We will use a distinct auxiliary prime `r_i>B₀`, with

    Z≡z_i mod r_i,       r_i≡−1 mod 8∏_{2<q≤B₀ prime} q.              (6)

In particular `r_i|L_i(Z)`, and `Z` is a nonzero square mod `r_i`: every prime through B₀ is a square there by reciprocity and `z_i=Ce/c` or `e/c`. But `−1` is nonsquare. Take these primes sufficiently large that every nonzero rational value of one of (4)'s sums or (5) at any `z_i` is a unit at the selected primes. The only possible zeros of sums there are of first kind in (4). If `S_j(z_i)=0`, then

    z_i=(C−1)e_j/c_j < Ce_j/c_j=z_j.

Thus in order of increasing `z_i` we may additionally require `r_j≡−1 mod r_i` for **each** such incidence. This ensures `(r_i/r_j)=1`. Dirichlet's theorem gives the primes with all the requirements, including in the case of repeated `z_i` (there is no edge within a tie). No prime `r_i` divides a sum in (5) on our progression.

Use CRT and, at the selected primes including those `≤B₀`, refine the progression to fix the exact valuations in every sum. Indeed choose an ordinary positive representative with all sums nonzero and freeze enough digits at each prime (also beyond any loss to the denominator C). Write `S_i(Z)=F_i R_i(Z)` where `F_i` is its entire fixed factor supported on these primes, likewise in (5). The affine forms Z and all the R's are integral on the progression, of positive slope and simultaneously admissible: at the fixed primes they are units; at every other prime no nonconstant slope vanishes since its numerator apart from progression factors is `≤N`, and the number of forms is below the prime. Coincident primitive forms may be included just once. By Dickson take arbitrarily large primes `ℓ=Z` with all the R's prime, larger than all the fixed primes.

This ensures two useful facts:

1. In (4) **every prime** of `S_i(ℓ)` is square modulo `r_i`. Indeed all fixed primes occurring there are squares by (6) and the extra prescriptions in increasing order; the remaining prime is a square too since `S_i(ℓ)≡e_i mod r_i`.
2. In (5) **every prime** of `e+jℓ` is square modulo ℓ. The fixed factors are from primes `≤B₀` other than C, all squares at ℓ by (3), reciprocity and the Z classes. The remaining prime is a square since the sum reduces to `e mod ℓ`.

## 3. The second prime and the coprime exclusion

Fix one of these ℓ sufficiently large compared with all previous constants. Use **all** coprime pairs `ab≤Jℓ`. Require `p≡1/C mod ℓ`; then `χ(ℓ)=(C/ℓ)=(2/C)=−1`. Prescribe p equal to 1 locally at every other small prime as follows. Choose a cutoff `B₁` larger than `2Jℓ`, all the `r_i` and the total number of pairs plus one. For each prime `q≤B₁`, `q≠ℓ`, take `p≡1` to sufficiently high order that `v_q(ap+b)=v_q(a+b)` throughout this finite list. Include `p≡1 mod 840`. At ℓ, forced divisibility occurs exactly on (4)'s applicable rays, at most a fixed number depending on J,C. A refinement mod `ℓ²` ensures the exact valuation there is one for all these pairs since each excludes one next digit and `ℓ∤a`. Consequently we may ask for

    ap+b=(a+b)_{ℓ′} ℓ^{[ℓ|a+Cb]} Q_{a,b},                          (7)

with Q prime, where the subscript removes all powers of ℓ. To plant ★ take an integer `R>Jℓ` and a prime `f≡−1 mod 4R` larger than `B₁` and every `|aR−b|`, and set `p≡−R mod f`. None of our forms vanishes there. The integral affine forms p and all the Q's on the progression are admissible by the same reasoning as in §2 (the remaining primes exceed every slope factor from a). Dickson supplies infinitely many simultaneous primes, which we take sufficiently large that every Q exceeds `B₁`. We have ★ with `u=R, B=(p+R)/f, C₀=(f+1)/(4R)`. By reciprocity ℓ is the least nonresidue.

For a coprime pair in (7) denote the first factor by S. Every prime of S has positive χ. Also `χ(ap+b)=χ(b)`.

* If `ℓ∤ab` and `ℓ∤a+Cb` then Q has positive χ too. This excludes (2).
* If `ℓ|a+Cb`, then `ℓ∤ab` and `S=a+b`. The two negative factors are ℓ and Q. In (4) take the corresponding i. Every prime of S is a square at `r_i` by §2. Moreover `Q≡1/ℓ mod r_i`, since p is 1 there. Thus **every** divisor in (7) is a square unit at `r_i`. But `r_i|ab` and `−α` is nonsquare there. This excludes (1) directly.
* If `ℓ|ab` then `ℓ∤a+Cb` and `S=a+b` is of type (5). If `ℓ|a`, then Q has positive χ, excluding α=1. Also `Q≡1 mod ℓ`; every divisor is a square there by §2, excluding α=p as `−p` is nonsquare modulo ℓ. If `ℓ|b`, then Q has negative χ and `Q≡p mod ℓ`. For α=1 the required m must contain Q, but would then be nonsquare modulo ℓ whereas `−1` is square there. For α=p it must omit Q by (2), and would be square there whereas `−p` is not.

For these same primes (7) shows the first active inverse price is `ℓ−C`. The least **coprime** active price is `(2ℓ−1)/C`: this value occurs with `a=1`, and any cheaper active pair must be on (4). The first kind has price `e(cℓ−Ce)≥ℓ−O_{J,C}(1)`. The second has price `e(cℓ−e)/C`, which could be cheaper only if `ec≤2` for sufficiently large ℓ. The condition `c≡2e mod C` then allows only `e=1,c=2`. A common factor at a smaller price has positive χ on all its prime factors, so cannot change the active minimum.

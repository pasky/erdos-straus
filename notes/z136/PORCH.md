# PORCH — unweighted one-root supply on Y by a two-grade pivot

## §0

Result: At every prime `p≡1 (4)` one can force an actually funded rational root on Y, with norm quotient one, both sides of the fraction greater than one and the unused factor fixed as the label grows. One can even force infinitely many different real quadratic fields of the norm form at this same p.

Label: PROVED rel. Dirichlet for the seed, Siegel for the field assertion. The large-label exclusion is elementary; the pivot-orbit exclusion uses [HSUPPLY](../z113/HSUPPLY.md) §7.

Scope: A doubled word, **not** a payment, with unbounded composite-allowed labels; no height bound for a useful label and no proof or disproof of ordinary ES. No priority claim.

Review: none.

Triage: NULL (pointwise supply for a method, not cap-zero or a listed record).

STATUS delta: none.

**Exit.** At a fixed prime `p≡1 (4)` take `R>0, R≡3 (4)` and `N=(pR+1)/4`. Write `B(a/b)=ab` in lowest terms, all rationals positive. A payment `w≡−1 mod R, B(w)|N` gives

    4/p = 1/(pN) + R/[N(1+w)] + R/[N(1+1/w)]

with three unit fractions. In particular it would suffice to find `r,s,M` with `r²≡s²≡−M`, `r≡s` or `r≡−s mod R` globally, `B(r)B(s)B(M)|N`: use `w=rs/M` or `r/s`, respectively. We supply just **one** root `r²≡−M, B(r)B(M)|N` (so `w=r²/M` has `B(w)|N²`), not necessarily a unit of payment. Conversely for any doubled w, split each signed exponent into twice its half rounded towards zero and the remaining digit, with that digit negated in M; this funds one root. The distinction between one and two copies is essential here.

## 1. Skipping two grades until the last move

**Theorem.** For each prescribed such p, choose a prime `q≡3 (4)` with `(q/p)=−1`. For any odd `i≥3` with `q|p^i+1`, put

    C=(p^i+1)/q,     J=(p²+q)/4.

Then there are `u,t,A,B` positive integers with

    {A,B}={1,C},    (Au,Bt)=(ut,J)=1,      p∤CJut,
    R=Au²+Bt²,      4N=4CJut=pR+1.                                  (1)

Hence `R≡3 (4)` and `r=u/t, M=B/A` are funded, with unused factor J and norm quotient `(Au²+Bt²)/R=1`. For fixed p,q one can take arbitrarily large i: q exists by CRT and Dirichlet, and by reciprocity and Euler take odd multiples of `(q−1)/2`. In particular `p∤C` and `(C/p)=−1`. We may require `q≥7`. In that case `J>p²/4` while `R≥(p^i+1−1)/p=p^{i−1}` (using `4CJ≥p^i+1`). The construction imposes no cutoff on R.

**Proof.** This modifies [HSUPPLY](../z113/HSUPPLY.md) §8, where the middle exponent is one and the untouched last letter does not become the unit at the desired time. Write `m=4` for now. Maintain

    A s² + p² B t² + p^k = m C J s t,       {A,B}={1,C},
    (As,Bt)=(st,J)=1,                     p∤st,

starting with `k=i, (A,B,s,t)=(1,C,1,1)`. For odd `k≥3` put

    h = (mBJt−s)/p² = (Bt²+p^{k−2})/(As).

This is integral since `p∤As`, positive and prime to p. A divisor common to h and `BtJ` divides s, so `h` is coprime to `BtJ`. Replace `(A,B,s,t,k)` by `(B,A,t,h,k−2)`. The equation holds since `Bt²+p^{k−2}=Ash` and `s+p²h=mBJt`; the gcd conditions follow as well. This is the share pivot on the first entry followed by division by `p²` and interchange of the first two entries.

At `k=1` use instead

    u = (mBJt−s)/p = (pBt²+1)/(As).

Again u is integral, positive, prime to p and coprime to `BtJ`. Now `mCJut=Au(s+pu)=1+p(Bt²+Au²)`, proving (1). Equivalently division after this last pivot is by p, so the untouched letter is **one**, while each other letter has exactly one factor p. All primes of `AuBt` are units modulo R since they divide N. Thus the rational root congruence uses actual divisors with no cancellation assumed. ∎

**The two entries really grow in size.** At `k≥3`, if `s≤t`, then `h≥(mBJ−1)t/p²>t` for `q≥7`. At the last step `u≥(mBJ−1)t/p>pt`. Thus `u>t>1`, and both tend to infinity for fixed p,q with i. Indeed the per-step lower ratio is at least `1+(q−1)/p²`. In particular the displayed word `Au²/(Bt²)` is reduced and overruns N by exactly `ut`, since `(ut,J)=1`. No lower bound on the number of distinct primes in u or t is intended.

**Many fields.** In [LADDER](../z135/LADDER.md) §6 the equation here is

    p A u² − 4 C J u t + p B t² = −1,       Δ = C(4CJ²−p²).

The positive Δ has exactly the valuation of C at every prime dividing C. Along i divisible by 3 in the same progression, the squarefree parts of C cannot belong to a finite set: otherwise, for some fixed positive squarefree D, `x³+1=q D y²` would hold for infinitely many `x=p^{i/3}`, contrary to Siegel on this smooth genus-one affine curve. Thus the sets of primes of odd valuation in Δ together include infinitely many primes. This implies infinitely many distinct fields `ℚ(√Δ)` at this same p (whether or not a particular Δ is a square also follows from `(C/p)=−1` and the valuation statement). This is not climbing in a single fixed norm form.

## 2. Why it is not already a payment

For `q≥7` no payment works at this same R, **even with different letters**. Indeed if `w=V/U` pays with `V>U`, then `N=GUV`, `R|(U+V)`, so

    R | 4 G U²+1,          pR=4GUV−1,          R≤U+V<2V.

Consequently `2GU<p+1`, so `R≤4GU²+1≤p²+1`; this is the elementary Y ceiling of [LADDER](../z135/LADDER.md) §1 up to constants. Equality of U and V is impossible. In (1), `u>pt` and `t>1` exclude this for every i. And for any second root sharing M on the displayed product budget, `B(s)|J` forces `R≤(A+B)J²` by the root congruence.

At the seed the primitive share numerators are `1,p²C,p^i` with sum `4CJ`. The corresponding three denominator variables for `4/p` are `pCJ, J/p, CJ/p^{i−1}`. They belong to `ℤ[1/p]` but are not all integral. By [HSUPPLY](../z113/HSUPPLY.md) §7 **no** word of share pivots and permutations from them can pay. This includes the pivot sequence above; the same theorem does not forbid a new splitting outside that orbit.

**Screens.** F1: q requires a negative sign at p, not available at odd squares. In fact at an odd square every prime of N has positive Jacobi sign at R by reciprocity (at 2 use `R≡7 mod 8` when `2|N`), whereas a funded M must have negative sign. F2: the supply itself does **not** distinguish four. For `8/131,8/241` use `m=8, q=7, J=(p²+7)/8`, i odd multiples of 3 (`p³≡−1 mod 7`), and the same recurrence. Then `8N=pR+1`, with `R≡−1/p mod 8` as required on this version of Y. Both admit one funded root despite the known lack of payment. F3–4: no composite or restricted-family claim; the construction applies without exceptions at 409, 2521 and 3361 without asserting ★, López or a field-restricted exit.

# PORCH — unweighted one-root supply on Y by a two-grade pivot

## §0

Result: At every prime `p≡1 (4)` one can force an actually funded rational root on Y, with norm quotient one, both sides of the fraction greater than one and the unused factor fixed as the label grows. One can even force infinitely many different real quadratic fields of the norm form at this same p.

Further result (§3): At every prime `p≡1 (8)` the reserve can be fixed at `2ℓ` for **any** prime `ℓ≡3 (4)` negative at p, with infinitely many fields and with no point even in `ℤ[1/p]³` anywhere in the share-pivot orbit.

Label: PROVED rel. Dirichlet for the seed, Siegel for the field assertions, Chebotarev also in §3. The large-label exclusion is elementary; the pivot-orbit tests use [HSUPPLY](../z113/HSUPPLY.md) §7.

Scope: A doubled word, **not** a payment, with unbounded composite-allowed labels; no height bound for a useful label and no proof or disproof of ordinary ES. No priority claim.

Review: Cross-lab [Opus](../../data/z136/xreview/REVIEW_PORCH_OPUS.md), `c9fa3c286` on `48ff1204b` §§0–2, ACCEPT-WITH-FIXES. Hand checks including the HSUPPLY interface and Siegel genus check, independent recurrence replays at 17 (including `q=3`), 2521 and both eight-controls, exhaustive same-label checks at two 17 launches and 8/p checks at 131,241. Not an audit of HSUPPLY or LADDER in full, or a priority search. Wording fixes, second-root exclusion and §3 not in that audit.

Triage: NULL (pointwise supply for a method, not cap-zero or a listed record).

STATUS delta: none.

**Exit.** At a fixed prime `p≡1 (4)` take `R>0, R≡3 (4)` and `N=(pR+1)/4`. Write `B(a/b)=ab` in lowest terms, all rationals positive. A payment `w≡−1 mod R, B(w)|N` gives

    4/p = 1/(pN) + R/[N(1+w)] + R/[N(1+1/w)]

with three unit fractions. In particular it would suffice to find `r,s,M` with `r²≡s²≡−M`, `r≡s` or `r≡−s mod R` globally, `B(r)B(s)B(M)|N`: use `w=rs/M` or `r/s`, respectively. We supply just **one** root `r²≡−M, B(r)B(M)|N` (so `w=r²/M` has `B(w)|N²`), not necessarily a unit of payment. Conversely for any doubled w, split each signed exponent into twice its half rounded towards zero and the remaining digit, with that digit negated in M; this funds one root. The distinction between one and two copies is essential here. The substantive case is `p≡1 (8)`; primes `5 mod 8` are classically soluble.

**Comparison.** [LADDER](../z135/LADDER.md) §6 climbs from an assumed Y seed by Pell (example at 2521); §1 below supplies a seed at each p. Our §1 family fixes J but varies M. Applying LADDER §6 to any one seed fixes both J and M, in one field. [TOLL](../z135/TOLL.md) §2 part 3 supplies many actually funded roots at forced shifts of **constructed** primes, not one at a prescribed prime.

## 1. Skipping two grades until the last move

**Theorem.** For each prescribed such p, choose a prime `q≡3 (4)` with `(q/p)=−1`. For any odd `i≥3` with `q|p^i+1`, put

    C=(p^i+1)/q,     J=(p²+q)/4.

Then there are `u,t,A,B` positive integers with

    {A,B}={1,C},    (Au,Bt)=(ut,J)=1,      p∤CJut,
    R=Au²+Bt²,      4N=4CJut=pR+1.                                  (1)

Hence `R≡3 (4)` and `r=u/t, M=B/A` are funded, with unused factor J and norm quotient `(Au²+Bt²)/R=1`. For fixed p,q one can take arbitrarily large i: q exists by CRT and Dirichlet, and by reciprocity and Euler take odd multiples of `(q−1)/2`. In particular `p∤C` and `(C/p)=−1`. For every such q, `J>p²/4` while `R≥(p^i+1−1)/p=p^{i−1}` (using `4CJ≥p^i+1`). The construction imposes no cutoff on R.

**Proof.** This modifies [HSUPPLY](../z113/HSUPPLY.md) §8, where the middle exponent is one and the untouched last letter does not become the unit at the desired time. Write `m=4` for now. Maintain

    A s² + p² B t² + p^k = m C J s t,       {A,B}={1,C},
    (As,Bt)=(st,J)=1,                     p∤st,

starting with `k=i, (A,B,s,t)=(1,C,1,1)`. For odd `k≥3` put

    h = (mBJt−s)/p² = (Bt²+p^{k−2})/(As).

This is integral since `p∤As`, positive and prime to p. A divisor common to h and `BtJ` divides s, so `h` is coprime to `BtJ`. Replace `(A,B,s,t,k)` by `(B,A,t,h,k−2)`. The equation holds since `Bt²+p^{k−2}=Ash` and `s+p²h=mBJt`; the gcd conditions follow as well. This is the share pivot on the first entry followed by division by `p²` and interchange of the first two entries.

At `k=1` use instead

    u = (mBJt−s)/p = (pBt²+1)/(As).

Again u is integral, positive, prime to p and coprime to `BtJ`. Now `mCJut=Au(s+pu)=1+p(Bt²+Au²)`, proving (1). Equivalently division after this last pivot is by p, so the untouched letter is **one**, while each other letter has exactly one factor p. All primes of `AuBt` are units modulo R since they divide N. Thus the rational root congruence uses actual divisors with no cancellation assumed. ∎

**The two entries really grow in size.** At `k≥3`, if `s≤t`, then `h≥(mBJ−1)t/p²>t`. At the last step `u≥(mBJ−1)t/p>pt`. Thus `u>t>1`, and both tend to infinity for fixed p,q with i. Indeed the per-step lower ratio is at least `1+(q−1)/p²`. In particular the displayed word `Au²/(Bt²)` is reduced and overruns N by exactly `ut`, since `(ut,J)=1`. No lower bound on the number of distinct primes in u or t is intended.

**Many fields.** In [LADDER](../z135/LADDER.md) §6 the equation here is

    p A u² − 4 C J u t + p B t² = −1,       Δ = C(4CJ²−p²).

The positive Δ has exactly the valuation of C at every prime dividing C. Along i divisible by 3 in the same progression, the squarefree parts of C cannot belong to a finite set: otherwise, for some fixed positive squarefree D, `x³+1=q D y²` would hold for infinitely many `x=p^{i/3}`, contrary to Siegel on this smooth genus-one affine curve. Thus the sets of primes of odd valuation in Δ together include infinitely many primes. This implies infinitely many distinct fields `ℚ(√Δ)` at this same p. Each Δ is a nonsquare since `(C/p)=−1` and `v_ℓ(Δ)=v_ℓ(C)` at primes `ℓ|C`. This is not climbing in a single fixed norm form.

## 2. Why it is not already a payment

No payment works at this same R, **even with different letters**. Indeed if `w=V/U` pays with `V>U`, then `N=GUV`, `R|(U+V)`, so

    R | 4 G U²+1,          pR=4GUV−1,          R≤U+V<2V.

Consequently `2GU<p+1`, so `R≤4GU²+1≤p²+1`; this is the elementary Y ceiling of [LADDER](../z135/LADDER.md) §1 up to constants. Equality of U and V is impossible. In (1), `u>pt` and `t>1` exclude this for every i. Even a second root sharing M on the displayed product budget, without requiring the same global orientation, is impossible. Indeed `B(s)|J` would force `R≤(A+B)J²` by the root congruence ([LADDER](../z135/LADDER.md) §6). But the first update gives `t=C+p^{i−2}>p`, which only increases. Thus `u≥(4BJ−1)t/p>3BJ`, so `R>9AB²J²>(A+B)J²`.

At the seed the primitive share numerators are `1,p²C,p^i` with sum `4CJ`. The corresponding three denominator variables for `4/p` are `pCJ, J/p, CJ/p^{i−1}`. They belong to `ℤ[1/p]` but are not all integral. By [HSUPPLY](../z113/HSUPPLY.md) §7 **no** word of share pivots and permutations from them can pay. This includes the pivot sequence above; the same theorem does not forbid a new splitting outside that orbit.

**Screens.** F1: q requires a negative sign at p, not available at odd squares. In fact at an odd square every prime of N has positive Jacobi sign at R by reciprocity (at 2 use `R≡7 mod 8` when `2|N`), whereas a funded M must have negative sign. F2: the supply itself does **not** distinguish four. For `8/131,8/241` use `m=8, q=7, J=(p²+7)/8`, i odd multiples of 3 (`p³≡−1 mod 7`), and the same recurrence. Then `8N=pR+1`, with `R≡−1/p mod 8` as required on this version of Y. Both admit one funded root despite the known lack of payment. F3–4: no composite or restricted-family claim; the construction applies without exceptions at 409, 2521 and 3361 without asserting ★, López or a field-restricted exit.

## 3. Fixed reserve, outside *every* p-local start under share pivots

Call a triple p-local here if all three denominator variables lie in `ℤ[1/p]`. This section excludes such a triple in the *entire* orbit of each supplied root, not just at one particular start. The construction also separates the choice of reserve from the growing auxiliary exponent i.

**Theorem.** Fix a prime `p≡1 (8)` and a positive `a≡3 (4)` dividing `p^{i₀}+1` for some odd positive `i₀`. For instance take **any** prime `a=ℓ≡3 (4)` with `(ℓ/p)=−1` and `i₀=(ℓ−1)/2`. With `C=2a` fixed there are infinitely many different fields of (1) with a funded Y root of reserve `M=C` and norm quotient one, satisfying both exclusions of §2 (no payment at the given label and no disjoint second root at this M). None of the corresponding share-pivot orbits meets the p-local triples. Here J varies. The theorem does not preclude *different* orbits from p-local triples at the same p or M.

**Flexible seed.** Seek an odd `i≥3` and an odd integer `T>1` such that

    C T q=p^i+1,          (q,T)=1,           J=(p²T+q)/4.

Here q need not be prime. Because `(p^i+1)/2≡1 mod 4` and `a≡3 mod 4`, we have `Tq≡3 mod 4`, so J is an integer; also `p∤CJ`. Start §1 instead at `s=1,t=T,A=1,B=C`, using

    1+p² C T²+p^i=4CJ T,        (T,J)=1.

The proof there applies verbatim from the invariant on, with `4J>p²`; the first update now gives `t=C T²+p^{i−2}>p`, so both size exclusions in §2 hold. If needed interchange `(A,u)` and `(B,t)` *after* those tests, inverting both the root and M, to use `M=C`.

**A marker to prevent all p-local starts.** It suffices to have a prime `λ|J` at which `−1,p` are squares but T is a nonsquare. Indeed the starting primitive share numerators are `1,p² C T²,p^i` with sum `4CJ T`. Throughout the orbit use the canonical labels from [HSUPPLY](../z113/HSUPPLY.md) §7 (8):

    w_j=p^{e_j} a_j R_j²,      ∑w_j=p^h 4 a₁a₂a₃ J R₁R₂R₃,
    p∤a_j J R_j,      (J,R_j)=1,      (a_j R_j,a_k R_k)=1  for j≠k.

These hold initially with coefficients `1,C,1`, roots `1,T,1` and `h=0`. To recall the induction, pivot on j with other indices k,l. Put

    Q=p^h 4 a_k a_l J R_k R_l−p^{e_j} R_j>0.

The unnormalized new entry is `a_j Q²/p^{e_j}`; `Q` is coprime away from p to `a_k a_l J R_k R_l`. So normalization changes only p powers, the new root at j is Q stripped of its p powers, all other roots stay fixed and the sum identity follows by multiplying the old sum by `(∑w_i−w_j)/w_j` before normalization. Thus each root changes modulo λ at most by a signed power of p. In particular the tracked second root remains a nonsquare. Yet in any p-local triple all roots must equal one: the denominator variable at j is `p^{h+1−e_j} a_k a_l J R_k R_l/R_j` with no cancellation at primes of `R_j`. Permutations merely track the labels. This also proves the exclusion for the final Y root since the whole construction uses only these pivots.

**Forcing the marker.** Put

    z=−(p^{i₀}+1)/(C p²).

This is not a square in `K=ℚ(√−1,√p)`: up to sign and rational squares its positive representative `(p^{i₀}+1)/C` is `3 mod 4`, whereas the only rational square classes becoming squares in K are `1,−1,p,−p` by its quadratic subfields. By Chebotarev we may choose an odd prime λ away from all numerator and denominator primes and p, with `−1,p` squares and z a square but **not** a fourth power modulo λ. Indeed `K(√[4]z)/K` is cyclic of order four: its group embeds into the fourth roots of unity and order at most two would fix `√z`. Take the class of its order-two element in the Galois extension over ℚ; conjugation preserves this unique element of order two in the normal subgroup. The resulting Frobenius fixes `√z` but negates each fourth root. Thus `λ≡1 (4)` and either root `r₀` of z modulo λ is a nonsquare.

By Dirichlet and CRT choose an arbitrarily large prime b with

    b≡3 (4),   (b/p)=−1,   b≡r₀ mod λ,   ((b−1)/2,λ−1)=1.

For the last condition avoid 1 modulo each odd prime of `λ−1`; this is compatible even at p because of the negative sign. Take b larger than `C,p,λ,i₀`. Put `v=(b−1)/2`, `e₀=v_b(p^v+1)≥1` by Euler and reciprocity. Fix `e≥e₀` congruent to 1 modulo `λ−1` and put `T=b^e`. Fix also an odd prime d not dividing `b(λ−1)`. Take `i=i₀ n`, where n runs through arbitrarily large integers

    n≡1 mod λ−1,         d v | n,         v_b(n)=e−e₀.

These are compatible by CRT, and i is odd. The lifting-the-exponent identity at b gives `v_b(p^i+1)=e`, exactly. Also `C|p^i+1` since `i/i₀` is odd. This gives q as required, **including** `(q,T)=1`. Finally `T≡r₀ mod λ` and `i≡i₀ mod λ−1`, so

    4CT J=C p²T²+p^i+1≡0 mod λ,

as desired. This use of an adjustable full b-power avoids any non-Wieferich assumption.

**Fields.** Here `(C/p)=(p/a)=−1` by reciprocity and `p^{i₀}≡−1 mod a`, so Δ is nonsquare as before. With `x=p^{i/d}` we have

    4T² Δ=(x^d+1+C p²T²)²−4C p²T².

The right side is a fixed separable polynomial of degree `2d≥6` (its two translated d-th powers have distinct nonzero constant terms). Finitely many quadratic fields would give, for some squarefree D, infinitely many integral points on `D y²` equal to that polynomial, contrary to Siegel. No height estimate or payment follows: the prescribed reserve and absence of p-local sources do not reduce the overrun or supply the second copy.

# PORCH — unweighted one-root supply on Y by a two-grade pivot

## §0

Result: At every prime `p≡1 (4)` one can force an actually funded rational root on Y, with norm quotient one, both sides of the fraction greater than one and the unused factor fixed as the label grows. One can even force infinitely many different real quadratic fields of the norm form at this same p.

Further result (§3): At every prime `p≡1 (8)` the reserve can be fixed at `2ℓ` for **any** prime `ℓ≡3 (4)` negative at p, with infinitely many fields and with no point even in `ℤ[1/p]³` anywhere in the share-pivot orbit.

Further result (§§4–5): For globally equal or opposite, individually funded, distinct roots on Y, `R≪p³/B(M)` unless `rs=M` in ℚ. The dual case `rs=M` can be forced at every hard p, with arbitrarily many copies of its reserve, but need not pay.

Label: PROVED rel. Dirichlet for the seeds, Siegel for the field assertions, Chebotarev also in §3. The large-label exclusions and §4 are elementary; the pivot-orbit tests use [HSUPPLY](../z113/HSUPPLY.md) §7.

Scope: A doubled word, **not** a payment, with unbounded composite-allowed labels; no height bound for a useful label and no proof or disproof of ordinary ES. No priority claim.

Review: Cross-lab [Opus](../../data/z136/xreview/REVIEW_PORCH_OPUS.md), `c9fa3c286` on `48ff1204b` §§0–2, ACCEPT-WITH-FIXES. Hand checks including the HSUPPLY interface and Siegel genus check, independent recurrence replays at 17 (including `q=3`), 2521 and both eight-controls, exhaustive same-label checks at two 17 launches and 8/p checks at 131,241. Not an audit of HSUPPLY or LADDER in full, or a priority search. Wording fixes, second-root exclusion and §§3–5 not in that audit.

Triage: BARRIER-SCOPED for §§4–5 (individual root budgets); pointwise supply for a method, not cap-zero or a listed record.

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

## 4. Two roots on the actual budget: a height dichotomy

Here **allow overlap**: require only `B(M)B(r)|N` and `B(M)B(s)|N`, not the product test of §0. Require `r²≡s²≡−M mod R` and **one global sign** `r≡±s mod R`. The plus and minus word costs need not separately fit N, unlike an involution test that assumes both fit. Assume `r≠s`. The symmetry `s=M/r` automatically gives a globally opposite representative when it fits; we call this pair *dual*. This is an equality over the rationals. A dual pair need not pay, as shown below.

**Theorem.** For any nondual pair, set

    T = N²/[B(r/s) B(rs/M)].

Then `T/B(M)` is a positive integer square and `R≤4p²/T+4p³/(Tuw)`, with positive integers u,w defined below. In particular every distinct such pair with `R>4p²+4p³` is dual, **for every reserve**, not just in (1). No assumption that the pair came from the construction is needed. This statement does not concern mixed local signs.

**Proof.** At any prime, write i,j,m for the signed valuations of r,s,M, and n for the valuation of N. Then

    |i−j|+|i+j−m| ≤ 2 max(|i|,|j|)+|m| ≤ 2n−|m|,

and the left side equals `|m|` modulo two. This proves the claim on T. Exactly one of the two ratios `r/s,rs/M` is minus one modulo R, the other plus one. Neither is one over the rationals. Invert separately when needed to write them in lowest terms with larger numerators as

    (uR−V)/V   and   (wR+Z)/Z,

respectively in minus and plus order. This defines u,w; put `a=uw`, `L=16T VZ`. Then

    (pR+1)² = L (uR−V)(wR+Z),         L a ≤ 3p²,                      (2)

using `uR−V>uR/2`, `p≥5`, `R≥3`. Set

    F=(1+L VZ)/R,          D=L a−p².

By reduction modulo R in (2), F is a positive integer. Expanding (2) and then multiplying by F gives the integer gap

    D R = 2p+F+L(wV−uZ),
    K=(2pF+F²−D)/L = D VZ−F(wV−uZ) ∈ ℤ.                              (3)

Already `F≥1` gives `R≪p⁴`, but K rules out the top range. Suppose `R>4p²/T+4p³/(Ta)`. Then

    VZ/R ≤ 3 min(1,p/a)/(64p),      a VZ/R ≤ 3/64,
    F ≤ 2 L VZ/R ≤ 18p/64.

In the first inequality use `VZ≤3p²/(16Ta)` and both summands of the assumed bound. Hence `|D|≤3p/R+L a VZ/R<2p` since `L a≤3p²` and `R≥3`. But

    |K| ≤ 3p F/L + 3p/(L R) + a VZ/R
        ≤ 9p VZ/R + a VZ/R < 1,

using `LVZ≥1`. This gives `D=2pF+F²≥2p`, impossible. ∎

## 5. Forcing the dual pair, even with arbitrarily many copies of its reserve

Fix `p≡1 (8)` prime and **any** integer `m≥1` (now m counts copies; the numerator stays four). There are integers `C>1` and arbitrarily large Y labels with (1), oriented `A=1,B=C`, satisfying

    C^m | J,        (ut,CJ)=1,        u,t>1.

The share orbit can still avoid every p-local point. Thus for **each** divisor d of C at the very same label take

    M_d=C/d²,         r_d=u/(dt),          s_d=(C/d)t/u.

These are two distinct genuinely fractional representatives (neither an integer nor its reciprocal), individually funded and globally opposite, but `r_d s_d=M_d`. Indeed `r_d²/M_d=u²/(Ct²)≡−1`, and the two root costs are `dut,(C/d)ut`, with `B(M_d)|C` and `C²ut|N`. Equality of the two roots contradicts their opposite residues. The payment word `r_d/s_d` still overruns N by exactly `ut`, and there is no payment at these labels by §2. The substantive content is the simultaneous cost condition, **not** an independent second square root modulo R. Theorem 4 shows that at these large labels one cannot break that symmetry by changing the reserve or the pair.

**Proof.** Use the flexible seed of §3 with `C=2ℓ^e`, `T=b^f`. We now arrange high divisibility of J by C and use a dyadic marker instead of Chebotarev. Choose a prime ℓ with `(ℓ/p)=−1` and

    ℓ ≡ −((p+1)/2) · (9p²)⁻¹ mod 2^{m+2}.

In particular `ℓ≡3 mod 4`. Choose a prime b larger than `p,ℓ` with `(b/p)=−1`, `b≡3 mod 2^{m+2}`, `b≡−1 mod ℓ`. These choices use CRT and Dirichlet. Write

    v=(ℓ−1)/2,     w=(b−1)/2,
    e₀=v_ℓ(p^v+1),     f₀=v_b(p^w+1).

These are half group sizes, not necessarily multiplicative orders. Both valuations are positive by reciprocity and Euler. Fix `e≥e₀, f≥f₀` both congruent to 1 modulo `2^{m+2}`. Thus `C/2≡ℓ, T≡3 mod 2^{m+2}`. Seek odd i divisible by v,w with

    p^i+1+C p²T² ≡0 mod 4C^{m+1},         v_b(p^i+1)=f.              (4)

For the dyadic part take `i≡1 mod 2^{m+3}`. Dividing the desired congruence by two reduces it to the choice of ℓ. For the ℓ part take `i=v n`, imposing

    (−p^v)^n ≡ 1+C p² T² mod ℓ^{e(m+1)}.

This prescribes a class for n modulo a power of ℓ: `−p^v` generates the subgroup congruent to 1 modulo `ℓ^{e₀}` by lifting the exponent (the order modulo `ℓ^k`, `k>e₀`, is `ℓ^{k−e₀}`). For odd n this is the desired congruence. Finally impose `w|n` and `v_b(n)=f−f₀`, giving the exact b-valuation in (4) by lifting the exponent since `b∤v w`. These prescriptions on n are compatible by CRT (`ℓ∤w`, b and ℓ odd and distinct, v and w odd). In particular there are arbitrarily large i.

Thus `q=(p^i+1)/(CT)` is an integer coprime to T, and `4CTJ=p^i+1+C p²T²` gives `C^m|J`. Section 3 now gives (1); `C|J` implies `(ut,C)=1` too. Since J is even, the tracked root T initially `3 mod 8` can only change by signed powers of p **modulo eight** in the §3 pivot induction. Thus it stays `3` or `5 mod 8` and never one. This proves the p-local exclusion. ∎

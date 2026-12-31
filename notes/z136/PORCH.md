# PORCH — unweighted one-root supply on Y by a two-grade pivot

## §0

Result: At every prime `p≡1 (4)` one can force an actually funded rational root on Y, with norm quotient one, both sides of the fraction greater than one and the unused factor fixed as the label grows. One can even force infinitely many different real quadratic fields of the norm form at this same p.

Further result (§3): At every prime `p≡1 (8)` the reserve can be fixed at `2ℓ` for **any** prime `ℓ≡3 (4)` negative at p, with infinitely many fields and with no point even in `ℤ[1/p]³` anywhere in the share-pivot orbit. [LADDER](../z135/LADDER.md) §6 already fixes the reserve from one seed in one field; here it is prescribed together with field variation and the orbit exclusion.

Further result (§§4–6): At every prime `p≡1 (4)`, distinct, individually funded roots on Y **sharing M** with `r≡±s mod R` globally and `rs≠M` in ℚ satisfy `R≤4p²/τ+4p³/(τμν)≤4p²(p+1)/B(M)` (§4 notation) and `R≪p^(17/6)` (absolute effective constant, not computed). Above `4p²+4p³` only dual pairs `rs=M` remain. At every prime `p≡1 (8)` §5 forces dual pairs at arbitrarily large labels, but **no payment** there: `R>p²+1` (§2). Their quotient is just the single-root doubled word `r²/M`; extra reserve copies do not reduce its overrun `ut`.

Label: PROVED rel. Dirichlet for the seeds, Siegel for the field assertions (§3: Dirichlet, Chebotarev and Siegel). The large-label exclusions and §§4,6 are elementary; the pivot-orbit tests use [HSUPPLY](../z113/HSUPPLY.md) §7.

Scope: A doubled word, **not** a payment, with unbounded composite-allowed labels; no height bound for a useful label and no proof or disproof of ordinary ES. No priority claim.

Review: Four internal hostile cross-lab reviews, all ACCEPT-WITH-FIXES. No priority search, full re-audit of predecessor notes or separate audit of the final wording, variable renaming and hand examples. In §§4,6 the reports' `u,w,T,K,D` are now `μ,ν,τ,κ,δ`; in §6 `A,B,Y` are `𝒜,β,η`.

* [Opus A](../../data/z136/xreview/REVIEW_PORCH_OPUS.md) `c9fa3c286` on `48ff1204b`: §§0–2 by hand, including the HSUPPLY interface and Siegel genus check. Independent recurrence replays at 17 (including `q=3`), 2521 and both eight-controls, exhaustive same-label checks at two 17 launches and 8/p checks at 131,241.
* [Opus B](../../data/z136/xreview/REVIEW_PORCH_OPUSB.md) `612663949` on `3996d8e4f`: §§0–2 edits and §3 by hand, including the marker induction. Four replays at 41 and 89 with smaller b satisfying the necessary coprimalities, including sampled pivot words; no numerical field-distinctness check.
* [Opus C](../../data/z136/xreview/REVIEW_PORCH_OPUSC.md) `ce9ea340f` on `30034b5b3`: §§4–5 and their §0 claims by hand, including the §3 imports. Exhaustive §4 replay at 5,13 (`R<3000`), 17 (`R<2500`); §5 seeds and four tracking steps at 41,17 with `m=1` (not the full recurrence, no `m≥2` example); full dual-pair checks on 19 smaller instances at 41 with `C|J`.
* [Opus D](../../data/z136/xreview/REVIEW_PORCH_OPUSD.md) `689fb4d18` on `b6cbf635e`: §6 in full and all edits since `30034b5b3` by hand, not §4's height proof or §5. Exhaustive replay of (2)–(3), §4's inequality and integrality of E through `R=20000,30000` at 5,13 respectively, and through `4p²+4p³` at 17,29,37; not a numerical test of the asymptotic regime.

Triage: BARRIER-SCOPED for §§4–6 (individual root budgets); pointwise supply for a method, not cap-zero or a listed record.

STATUS delta: none.

**Exit.** At a fixed prime `p≡1 (4)` take `R>0, R≡3 (4)` and `N=(pR+1)/4`. Write `B(a/b)=ab` in lowest terms, all rationals positive. A payment `w≡−1 mod R, B(w)|N` gives

    4/p = 1/(pN) + R/[N(1+w)] + R/[N(1+1/w)]

with three unit fractions. In particular it would suffice to find `r,s,M` with `r²≡s²≡−M`, `r≡s` or `r≡−s mod R` globally, `B(r)B(s)B(M)|N`: use `w=rs/M` or `r/s`, respectively. We supply just **one** root `r²≡−M, B(r)B(M)|N` (so `w=r²/M` has `B(w)|N²`), not necessarily a unit of payment. Conversely for any doubled w, split each signed exponent into twice its half rounded towards zero and the remaining digit, with that digit negated in M; this funds one root. The distinction between one and two copies is essential here. The substantive case is `p≡1 (8)`; primes `5 mod 8` are classically soluble.

**Comparison.** [LADDER](../z135/LADDER.md) §6 climbs from an assumed Y seed by Pell (integral root 4 at 2521); §1 below supplies a seed at each p. Our §1 family fixes J but varies M. Applying LADDER §6 to any one seed fixes both J and M, in one field. [TOLL](../z135/TOLL.md) §2 part 3 supplies many actually funded roots at forced shifts of **constructed** primes, not one at a prescribed prime.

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

**Theorem.** Fix a prime `p≡1 (8)` and a positive `a≡3 (4)` dividing `p^{i₀}+1` for some odd positive `i₀`. For instance take **any** prime `a=ℓ≡3 (4)` with `(ℓ/p)=−1` and `i₀=(ℓ−1)/2`. With `C=2a` fixed there are infinitely many different fields of (1) with a funded Y root of reserve `M=C` and norm quotient one, satisfying both exclusions of §2 (no payment at the given label and no disjoint second root alongside the displayed root at this M). None of the corresponding share-pivot orbits meets the p-local triples. Here J varies. The theorem does not preclude *different* orbits from p-local triples at the same p or M.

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

The unnormalized new entry is `a_j Q²/p^{e_j}`; `Q` is coprime away from p to `a_k a_l J R_k R_l`. So normalization changes only p powers, the new root at j is Q stripped of its p powers, all other roots stay fixed and the sum identity follows by multiplying the old sum by `(∑w_i−w_j)/w_j` before normalization. Thus each root changes modulo λ at most by a signed power of p. In particular the tracked second root remains a nonsquare. Yet in any p-local triple all roots must equal one: the denominator variable at j is `p^{h+1−e_j} a_k a_l J R_k R_l/R_j` with no cancellation at primes of `R_j`. Permutations merely track the labels. This also proves the exclusion for the final Y root since the whole construction uses only these pivots. In particular **no integral triple** lies in its pivot orbit. This marker argument replaces §2's invocation of HSUPPLY §7: that p-local-start hypothesis fails here.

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

The right side is a fixed separable polynomial of degree `2d≥6` (its two translated d-th powers have distinct nonzero constant terms). Finitely many quadratic fields would give, for some squarefree D, infinitely many integral points on `D y²` equal to that polynomial, contrary to Siegel. No height estimate or payment follows: the prescribed reserve and absence of p-local sources do not reduce the overrun or supply the second copy. F1: at a square input `p^{i₀}≡−1 mod a` is impossible for this a. F2: the character obstruction is negative, not a way to pay at numerator eight. F3–4 as in §2. The same screens apply to the negative tests and §5's choice of a negative prime.

## 4. Two roots on the actual budget: a height dichotomy

Here **allow overlap**: require only `B(M)B(r)|N` and `B(M)B(s)|N`, not the product test of §0. Require `r²≡s²≡−M mod R` and **one global sign** `r≡±s mod R`. The two ratios `r/s,rs/M` each square to one modulo R; we do **not** assume their individual costs divide N. Assume `r≠s`. The symmetry `s=M/r` automatically gives a globally opposite representative when it fits; we call this pair *dual*. This is an equality over the rationals.

**Comparison.** [RANKS](../z135/RANKS.md) §1 gives `R≤p` on Y for four distinct roots on a product budget. Its §5, second bullet, gives rigidity up to `r↔M/r` even with mixed signs on the p-free **X** budget at almost all primes for labels between a sufficiently high log power and p. Here the ceiling is pointwise on **Y**, for every prime `p≡1 (4)`, with arbitrary overlap but a global sign. The large-R mixed-sign case of RANKS §4 “Uncovered” is not settled by this argument.

**Theorem.** For any nondual pair, set

    τ = N²/[B(r/s) B(rs/M)].

Then `τ/B(M)` is a positive integer square and `R≤4p²/τ+4p³/(τμν)≤4p²(p+1)/B(M)`, with positive integers μ,ν defined below. In particular every distinct such pair with `R>4p²+4p³` is dual, **for every reserve**, not just in (1). No assumption that the pair came from the construction is needed.

**Proof.** At any prime, write i,j,e for the signed valuations of r,s,M, and n for the valuation of N. Then

    |i−j|+|i+j−e| ≤ 2 max(|i|,|j|)+|e| ≤ 2n−|e|,

and the left side equals `|e|` modulo two. This proves the claim on τ. Since `4N−pR=1`, the funded letters are units at R. As R is odd and greater than one, exactly one of the two ratios `r/s,rs/M` is minus one modulo R, the other plus one. Neither is one over the rationals. Invert separately when needed to write them in lowest terms with larger numerators as

    (μR−V)/V   and   (νR+Z)/Z,

respectively in minus and plus order. This defines μ,ν; put `a=μν`, `L=16τ VZ`. Then

    (pR+1)² = L (μR−V)(νR+Z),         L a ≤ 3p²,                      (2)

using `μR−V>μR/2`, `p≥5`, `R≥3`. Set

    F=(1+L VZ)/R,          δ=L a−p².

By reduction modulo R in (2), F is a positive integer. Expanding (2) and then multiplying by F gives the integer gap

    δ R = 2p+F+L(νV−μZ),
    κ=(2pF+F²−δ)/L = δ VZ−F(νV−μZ) ∈ ℤ.                              (3)

Already `F≥1` gives `R≪p⁴`, but κ rules out the top range. Suppose `R>4p²/τ+4p³/(τa)`. Then

    VZ/R ≤ 3 min(1,p/a)/(64p),      a VZ/R ≤ 3/64,
    F ≤ 2 L VZ/R ≤ 18p/64.

In the first inequality use `VZ≤3p²/(16τa)` and both summands of the assumed bound; for F use `L≤3p²/a`. Since `|νV−μZ|≤μνVZ=aVZ`, we get `|δ|≤3p/R+L a VZ/R<2p` by `L a≤3p²` and `R≥3`. But

    |κ| ≤ 3p F/L + 3p/(L R) + a VZ/R
        ≤ 9p VZ/R + a VZ/R < 1,

using `LVZ≥1`. This gives `δ=2pF+F²≥2p`, impossible. ∎

**Small nondual control (by hand).** At `p=17, R=247, N=1050`, take `M=3, r=175, s=10/7`. The costs including M are 525 and 210. We have `r²+3=124R`, `7(r+s)=5R`, `rs/M=250/3≠1`, but `r/s=245/2` overruns N by a factor 7. There is no other payment at this R either. In §2's notation `V≥124` forces `U≤8`, hence `V≥239` and `U≤4`. Since `4∤1050` only 1,2,3 remain. The possible `V=kR−U≤1050/U` are respectively `246,493,740,987`; `245,492`; and `244`. None divides `1050/U`.

## 5. Forcing the dual pair, even with arbitrarily many copies of its reserve

An isolated dual example already occurs at `p=5, R=1987=23²+2·27²`: `N=2484=4·23·27`, so `M=2` funds `23/27` and `54/23` individually. The point here is uniform supply, not the formal symmetry. Fix `p≡1 (8)` prime and **any** integer `m≥1` (now m counts copies; the numerator stays four). For some integer `C>1`, allowed to depend on p and m, there are arbitrarily large Y labels with (1), oriented `A=1,B=C`, satisfying

    C^m | J,        (ut,CJ)=1,        u,t>1.

The share orbit can still avoid every p-local point. Thus for **each** divisor d of C at the very same label take

    M_d=C/d²,         r_d=u/(dt),          s_d=(C/d)t/u.

These are two distinct genuinely fractional representatives (neither an integer nor its reciprocal), individually funded and globally opposite, but `r_d s_d=M_d`. Indeed `r_d²/M_d=u²/(Ct²)≡−1`, and the two root costs are `dut,(C/d)ut`, with `B(M_d)|C` and `C²ut|N`. Equality of the two roots contradicts their opposite residues. At `d=1` funding the second root requires exactly `C|J` in addition to the first root's funding.

All d give **one and the same word** `r_d/s_d=r_d²/M_d=u²/(Ct²)`. It has cost `Cu²t²` against `N=CJut`; at each prime l the excess exponent is `max(0,v_l(ut)−v_l(J))=v_l(ut)` since `(ut,J)=1`. Thus the overrun is exactly `ut`, untouched by the extra copies of C. There is no payment at these labels by §2. The substantive content is simultaneous individual funding, **not** an independent second square root modulo R. Above `4p²+4p³`, §4 rules out breaking that symmetry by changing the reserve or the globally signed pair.

**Proof.** Use the flexible seed of §3 with `C=2ℓ^e`, `T=b^f`. We now arrange high divisibility of J by C and use a dyadic marker instead of Chebotarev. Choose a prime ℓ with `(ℓ/p)=−1` and

    ℓ ≡ −((p+1)/2) · (9p²)⁻¹ mod 2^{m+2}.

In particular `ℓ≡3 mod 4`. Choose a prime b larger than `p,ℓ` with `(b/p)=−1`, `b≡3 mod 2^{m+2}`, `b≡−1 mod ℓ`. These choices use CRT and Dirichlet. Write

    v=(ℓ−1)/2,     w=(b−1)/2,
    e₀=v_ℓ(p^v+1),     f₀=v_b(p^w+1).

These are half group sizes, not necessarily multiplicative orders. Both valuations are positive by reciprocity and Euler. Fix `e≥e₀, f≥f₀` both congruent to 1 modulo `2^{m+2}`. Thus `C/2≡ℓ, T≡3 mod 2^{m+2}`. Seek odd i divisible by v,w with

    p^i+1+C p²T² ≡0 mod 4C^{m+1},         v_b(p^i+1)=f.              (4)

For the dyadic part take `i≡1 mod 2^{m+3}`. Dividing the desired congruence by two reduces it to the choice of ℓ. For the ℓ part take `i=v n`, imposing

    (−p^v)^n ≡ 1+C p² T² mod ℓ^{e(m+1)}.

This prescribes a class for n modulo a power of ℓ: `−p^v` generates the subgroup congruent to 1 modulo `ℓ^{e₀}` by lifting the exponent (the order modulo `ℓ^k`, `k>e₀`, is `ℓ^{k−e₀}`). The target is 1 modulo `ℓ^e`, with `e≥e₀`, so lies in this subgroup. For odd n this is the desired congruence. Finally impose `w|n` and `v_b(n)=f−f₀`. Since `b>ℓ` gives `b∤v` and `b∤w`, lifting the exponent gives `v_b(p^i+1)=f₀+v_b(i/w)=f`. These prescriptions on n are compatible by CRT (`ℓ∤w`, b and ℓ odd and distinct, v and w odd). In particular there are arbitrarily large i.

Thus `q=(p^i+1)/(CT)` is an integer coprime to T (not assumed prime), and `4CTJ=p^i+1+C p²T²` gives `C^m|J` by `(C,T)=1` and (4). The flexible seed in §3 now gives (1); `C|J` implies `(ut,C)=1` too. Since `m≥1`, `C^m|J` makes J even and `T≡3 mod 2^{m+2}` gives `T≡3 mod 8`. The tracked root T can therefore only change by signed powers of p **modulo eight** in the §3 pivot induction. Thus it stays `3` or `5 mod 8` and never one. This proves the p-local exclusion. ∎

## 6. A second integer gap for nondual pairs

**Theorem.** Under §4's hypotheses, nondual pairs (`rs≠M`) sharing the same reserve M satisfy `R≪p^(17/6)`, with an absolute effective constant not computed here. The bound requires one global sign but allows the two roots to share arbitrarily much of the budget. It is not a bound for one root or for the dual pairs of §5. Actual Y payments already have `R≤p²+1` by §2; this theorem concerns the overlap relaxation.

**Proof.** Keep §4's notation, in particular `a=μν`, `L=16τ VZ` and (2)–(3). Suppose on a sequence `R/p^(17/6)→∞`. By §4 we have `p→∞`. Put `η=p³/R`. Then

    1 ≪ η = o(p^(1/6)),              τ a ≪ η.

Indeed `R≤4p²+4p³` gives the lower bound. Since `1≤τ≤4η/p+4η/a` and `η/p→0`, first `a≪η` and then `τa≤4ηa/p+4η≪η`. From (2), `VZ≪p²/(τa)`, so `Z=o(R)`. Now `μR−V∈(μR/2,μR]` and `νR+Z=νR(1+o(1))`, so (2) gives `La≍p²`. Thus

    L ≍ p²/a,       VZ ≍ p²/(τa),        F ≍ pη/(τ a²).               (5)

**The leading gap is short.** Both large factors `μR−V,νR+Z` divide `(pR+1)²`. Multiplying by μ² or ν² and reducing modulo the respective factors gives divisibility of `(pV+μ)²,(pZ−ν)²`, respectively. Neither square is zero since `ν≤a≪η<p`. Likewise `μ≪η`, so

    V ≫ √(p μ/η),        Z ≫ √(p ν/η).

Consequently (3) and `LVZ/R<F` give

    |δ| ≤ (2p+F)/R + F(ν/Z+μ/V) ≪ √p η^(3/2)/(τ a^(3/2)) = o(p).   (6)

δ is odd, so it cannot be zero. In particular **`La=p²+δ` is not a square** for all sufficiently late terms of the sequence, since then `0<|δ|<2p−1`.

**An extra divisor.** By (3), `δ VZ≡κ` and `16τ VZ κ≡−δ mod F`, so `16τκ²≡δ·16τ VZ κ≡−δ² mod F`. Hence

    E=(δ²+16τ κ²)/F ∈ ℕ.

Write `ρ=η³/(p a²)`. For future errors, (3), (5) and (6) imply

    |κ|/F ≪ (p+F)/L ≪ η/p,
    τ κ²/F ≪ η/p + η³/(p τ² a⁴) ≪ ρ = o(1).

For the second bound use `|κ|≪η/(τa)·(1+η/(τa²))` and `a≪η`. Since `E≥1`, we have `δ²≥F(1−o(1))≥F/2` and `F E/δ²=1+O(ρ)`.

Put `σ=sign δ, δ₀=|δ|`. If `δ<0` exchange `μ,ν` and `V,Z` simultaneously **from here on**, preserving a, VZ and both lower bounds. The equation for κ now reads `δ₀ VZ−F(νV−μZ)=σκ`. Define the integer

    𝒜=ν F−δ₀ Z=(μ F Z−σκ)/V >0,

where positivity holds eventually by `|κ|/F=o(1)`. Since `Z<νF/δ₀`,

    𝒜/(ν F) ≪ μ Z/(ν V) ≪ a F²/(δ² VZ) ≪ a F/(VZ) ≪ η/p.

The rational with small denominator `y=𝒜 E/(16τ ν)` now approximates `β=a F²/L`. More precisely, substituting the two expressions for 𝒜 gives

    y/β = (1−𝒜/(ν F))² · (F E/δ²) · (1−σκ/(μ F Z)) = 1+O(ρ).       (7)

**Integer gap.** Use `g(x)=(a κ−x)²−4a² x`. Directly from (3),

    a κ−β = a(2pF−δ)/L ≪ η/τ,
    g(β) = a²(δ²−4pFδ−4F²δ)/L².

Thus by `|δ|≤p`, (5), `ν≤a`, and `τa≪η`,

    (16τ ν)² |g(β)| ≪ τ² a⁶ F(p+F)/p³
                     ≪ (τ a⁴ η + a² η²)/p ≪ η⁵/p.

Moreover `β≪η²/(τ² a²)` and `β ρ=o(1)`. By (7) and the exact difference identity,

    g(y)−g(β) = (y−β)(y+β−2aκ−4a²),
    (16τ ν)² |g(y)−g(β)| ≪ τ² a² β ρ (β ρ + η/τ + a²)
                         ≪ η² ρ (η+a²) ≪ η⁶/p.

This last term requires `η⁶=o(p)` in the worst case and sets the exponent `17/6`. The integer

    (16τ ν)²g(y) = (16τν aκ−𝒜 E)²−64a²τν·𝒜 E

therefore tends to zero and vanishes. But `g(y)=0` gives `(y−aκ−2a²)²=4a³(a+κ)`, making `a(a+κ)` a rational square. Since `L(a+κ)=(p+F)²>0` by (3), the positive integer `La=(p+F)²a(a+κ)/(a+κ)²` must be a square, contradicting (6). ∎

**Gap at p.** Seeking a second individually affordable, globally opposite representative (without requiring payment of the reduced ratio) splits into a symmetry which one can force at every prime `p≡1 (8)`, and a bounded-height problem even with arbitrary overlap. The new seeds are in the symmetry regime; they do not supply a nondual pair, nor a cancellation of even one prime of their overrun in the quotient. A payment at a different slot, a shorter seed or a mixed orientation is not excluded. Nothing here gives a universal second copy.

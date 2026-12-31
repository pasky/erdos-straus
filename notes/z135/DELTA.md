# DELTA — repairing a signed error while changing both inverse labels

## §0

Result: For a [LOOP](../z133/LOOP.md) packet at a prescribed prime, let `d≠0` be its signed error. To repair it by changing the first denominator, both p-slots and the carry, either the input first denominator **already pays with one input p-slot**, or `p ≪ H⁵ d²`, where H is the maximum change in the two p-slots **after removing p**. No bound on the change of first denominator. At every prime of §5’s quintic family the unit-error repair has `H≍p^(1/5)` and the old inverse class is barren. Asymptotic `1/5` sharpness is **CONDITIONAL on Bunyakovsky** for that single quintic; to exclude even a payment retaining X alone at the sharp scale we use **two-polynomial Schinzel H**. Unconditionally, both exclusions coexist with unit-error repair by power-sublinear changes on infinitely many hard primes of least nonresidue `≫log p` (§6; not at the sharp exponent).

Label: PROVED elementary, including the pointwise test, bound and boundary alternatives (§§1–4), using the classical ET identities and LOOP §§1–2 (as rederived below); §5 also quadratic reciprocity, with the two infinitude claims CONDITIONAL as above; no sharpness claim for the d-dependence; §6 PROVED relative to Linnik's least prime theorem, the elementary Chebyshev bound, CRT and quadratic reciprocity. Individual checks by trial division and the displayed divisor-box replay. No priority claim.

Scope: Actual positive triples `x,pA,pB` (Type II); the error is in the reciprocal sum, not a negative denominator. Not a bound on moving from a packet to Type I, changing residues with arbitrary p-lifts, or using unrelated denominators. No supply at an arbitrary p, and no ES proof.

Review: independent cross-lab [Opus](../../data/z135/xreview/REVIEW_DELTA_OPUS.md) `3fb699904` on `1e7dade9d`, **ACCEPT-WITH-FIXES**. Hand audit §§1–6 including (5), both boundary orders and the CRT/Linnik deduction; symbolic checks of (1), (2) and (6). Replays: §2 example, §5 t=1…29 and polynomial tests, inline and independent first-slot exclusion at both examples, §6 at c=141,1191 with sample v. Not all §4 constants, §2 divisor-bound bookkeeping, full-range §5 positivity/remainder checks beyond t=29 (asymptotics only), numerical CRT/Linnik supply, priority or consistency with prior notes. Post-review edits not separately audited.

Triage: BARRIER-SCOPED (merge with LOOP/TURN); STATUS delta: none.

**Exit first.** At the fixed p one may look for an input packet and an integer displacement passing (2) below. This gives an integral triple there, not a sign test. We exclude `w=0` trivially: then X itself pays. Even moving **all** slots, an error `±1` and a tiny displacement of the two p-slots leave only a refactorization at the **old** carry (§2) unless one of the slots already pays. At the boundary §5 gives an actual repair changing the carry by five, not requiring a funded dependence at the old shift. I cannot force this, or any of the boundary configurations, at a prescribed general prime.

**Comparison.** The turns of LOOP §§1–3 and [TURN](../z134/TURN.md) use retention of an actual p-slot, not displacement of both. TURN can exit its inverse class at a proper divisor; [PLAIN](../z134/PLAIN.md) §1 rules out many positive lifts in the original class. [RELEASE](../z133/RELEASE.md) §2 requires a retained slot and small heights in a square-debt lift, [STITCH](../z134/STITCH.md) §2 large common divisors with two shifts. Here neither overlap nor a common factor is required. The carry is `(nm−1)/(4p)`, not the coefficient D of the ET triple. The change of inverse labels is **additive in the actual integers**, not cyclic distance modulo p.

|Screen|Check|
|---|---|
|F1 odd squares|The input in §5 is marked by a negative unit character; the output Type II label must have that sign too (§1), impossible at a unit square. No exclusion of near-squares.|
|F2 numerator eight|The coefficient 4 in (1), (2) and the quintic construction is literal. No extra factor of two, no prediction for 8/131 or 8/241.|
|F3 composites|Prime p throughout; no Type II transfer to 4545.|
|F4 restricted|Not a ★, López or single-field forcing at 409,2521,3361. Neither a fixed menu nor a count of approximations is used to infer existence.|

## 1. Read the displacement from the approximate packet

Fix a prime `p≡1 (4)`. Use **primes on symbols for the input**, unprimed symbols for the desired repair. In a LOOP packet `X,pA′,pB′` put

    k′=4X−p,   n′=4A′−1,   m′=4B′−1,   n′m′=1+4pF′,
    d=XF′−A′B′,   4d=k′F′−A′−B′,   E′=k′A′−X,   E′F′=A′²+n′d.      (1)

Require positive integers `X,A′,B′,F′,E′,k′B′−X`. The last notation means the B′-analogue of E′ is positive. The inverse congruence `n′m′≡1 mod p` follows from (1), so both labels are units modulo p. The reciprocal error `4/p−1/X−1/(pA′)−1/(pB′)` is `d/(XA′B′)`. We use `d≠0`. The optional mark is `(n′/p)=−1`; §§1–4 do not need it.

For any integers u,v with `A=A′−u>0, B=B′−v>0` and `A≤B` after ordering, test

    p q=u m′+v n′−4uv,   F=F′−q>0,
    4w F=4d+u+v−q k′,    x=X−w>0.                                  (2)

Require q and w integral. These tests are necessary and sufficient for `x,pA,pB` to pay, with the displayed displacements. Indeed `n=4A−1, m=4B−1` then satisfy `nm=1+4pF`, and `k=4x−p` satisfies `k F=A+B`. Thus `xF=AB`, with **all** valuations funded. Here `F|AB` is equivalent to `F|A²`: `nB=A+pF`, `(n,F)=1`. In particular p cannot divide x (else `4≤3`). Conversely at payment `x(A+B)=k AB` with `(k,x)=1`, so `F=AB/x` is integral and both identities hold. Also `p/4<x<p/2` by the reciprocal equation.

For the proof use the primitive ET parameters. Write `A=g a, B=g b`, `(a,b)=1`. From `x(a+b)=k g a b` we get `x=Dab`, then `D|g` since `(D,k)=1`. With `c=g/D` we have

    A=Dac,   B=Dbc,   F=D c²,   k c=a+b,   p=4Dab−k,
    E=kA−x=D a²,   n k=p+4E,   n b=pc+a.                           (3)

This is the NF1 divisor `n≡−1 mod 4ac`, now at the output ([TRYHARD](../z113/TRYHARD.md) §2). All three of a,b,c are below p since `k≥3` and `Dab<p/2`; in particular `p∤AB`. At primes `ℓ|A`, `(ℓ/n)=1` by reciprocity from `n≡−1 mod 4ℓ` (supplement at two). Thus `(n/p)=(p/n)=(−4E/n)=−1` using `E|A²`. This step does not infer a class hit from the sign of a label.

## 2. Same carry is different

Take `H=max(|u|,|v|)≥1` and require `w≠0`. At `q=0`, exactly the following factorizations can work:

    n=g₀ s₀,  m=t₀ r₀,  n′=g₀ r₀,  m′=t₀ s₀,  (r₀,s₀)=1,
    r₀−s₀=4h₀≠0,   u=g₀ h₀,  v=−t₀ h₀,  w F′=d+(g₀−t₀)h₀/4.       (4)

Use positive factors, require `n,m≡3 mod 4` and integral w with `X>w`; order as needed. This is (2) on taking `g₀=(n,n′)` and using `nm=n′m′`. In particular `F′≤|d|+H/2`. For `|d|=1`, among `p≤P` the union with `H≤Y` costs `O_ε(P^(1/2) Y^(3/2+ε))` possible integers for `Y≥1`. Indeed choose `1≤|h₀|≤Y, g₀,t₀≤Y/|h₀|`; F′ divides the nonzero integer on the right, with `O_ε(Y^(ε/2))` choices by the divisor bound. Then `min(r₀,s₀)≪√(PY/(g₀ t₀))` fixes the pair and p. Sum with `∑_{g₀,t₀≤Y/|h₀|} (g₀ t₀)^(−1/2)≪Y/|h₀|` and `∑_{1≤|h₀|≤Y} 1/|h₀|≪_ε Y^(ε/2)`. This count only tests the scope of the method.

For instance at `p=569209` take `(g₀,t₀,s₀,r₀)=(13,1,835,839)`, `F′=4, d=1`. The input `(X,A′,B′)=(142486,2727,209)` gives `(x,A,B)=(142485,2714,210)` before ordering. Both labels are marked by (1) and reciprocity since F′ is a square. The old X does not pay (§5 replay). The proof below requires a **change** of carry.

## 3. Changed carry: pointwise rigidity

**Theorem.** Assume `q≠0, w≠0` in (2). Then

    p ≪ H⁵ |d|²,                                                    (5)

with an absolute constant, unless `X,pA′` already pay together in a Type II triple. In fact the exception needed in the proof keeps `E′=E` and changes `B′` by a multiple of p. There is no upper bound on `|w|` in this theorem.

**Nonlinear terms.** Assume `H<p`, since otherwise (5) is trivial. This suffices for `uv≠0`: if either displacement vanishes, (2) and `p∤n′m′` force the other to vanish modulo p, hence identically, contrary to `q≠0`. Put

    j=q a−u c,      r=q n−4u F=4D c j−q,       h=4D a j−u.

Here r,h are signed. Expansion gives

    p r=u+v n n′,          k r=h+v n′,          h c=a r+j,
    (w r+u v) F′=d r−D j².                                         (6)

Indeed `p q=u m+v n′`; multiply by n and use `nm=1+4pF`. Then `n k=p+4D a²` gives the second identity, as `r a+j=h c` and `n h=4D a² r+u`. For the last, multiply `4d=4wF′+q k−u−v` by r and use `q h−u r=4D j²`, `q n′−r=4u F′`. Dropping `uv` would change the integral test. We have `r≠0` since `|u|=|n−n′|/4<nn′`.

**Size argument.** If the asserted bound fails, take a sequence of nonexceptional repairs with `p/(H⁵ |d|²)→∞`. Write `R=|r|`. By (6), `pR≪H(A+H)²`, so `A/H→∞` and

    p R ≪ H A².                                                       (7)

Eventually `p>8H²`. From `p q=u m+v n+4uv`, `p>2Dab` and `4H²/p<1/2`, we have `1≤|q|≤8H c/a=8H F/A`, hence `A≤8H F`. As `|w|≥1`, the error identity gives

    F ≤ F′+|q| ≤ |d|+H/2+|q|(1+k/4) ≪ |d|+H b/a.

In fact `F/|d|→∞` by (7) and the sequence assumption. Thus `F≪H b/a` and `R≪H A²/p≪H F a/b≪H²`. Again by (7),

    A/(H |d| R)→∞,    F/(|d| R)→∞,    |q|/F→0.

Consequently `D j²=(q+r)²/(16F)=o(F)`. In the last identity of (6) the right side is `o(F′)`. Integrality forces

    w r=−u v,       D j²=d r.                                       (8)

In particular `|q+r|=4√(F |d| R)` and `|q|≫√(F |d| R)`. Comparing with `8H c/a` gives `D a² |d| R≪H²`. If `h≠0`, (6) now yields

    A=D a c ≤ D a² R + D a |j| ≪ H²/|d|+H,

contradicting (7). This is where the exact square in (6) is useful even for a signed error.

**Exceptional repair.** When `h=0` and (8) holds, `j=−a r`, `u=−4E r`, `d=E r`, `k r=v n′`, `w=4E v`. Hence `E′=E+k u+w n′=E` and

    A′=Da(c−4ar),       X=Da(b+4av),       B′−p r=X A′/E>0.

The last identity uses `E′B′=XA′+p d`, immediate from (1). Thus `X,pA′,p(B′−pr)` pay by substitution, contradicting nonexceptionality. This proves (5). ∎

## 4. At the unit-error boundary

The alternatives in (6) also describe the first scale where changing carries can help. Fix `C>0`. Suppose `|d|=1`, `1≤H≤C p^(1/5)`, `q w≠0`, and `X,pA′` do **not** pay together. For sufficiently large p, `p≍H⁵`. With `S=w r+uv`, one of the following must hold (all comparison constants may depend on C):

* `S≠0`: `D,|q|,|w|,|S|≪1`, `c,|j|≍H`, `|r|≍H²`, and

      D(j−2dc)²=(4−S)D c²−(S+d)q.                                  (9)

* `S=0`: `D,|r|,|j|,|h|≪1`, `h≠0`, `a,c,|q|≍H`, `|w|≍H²`, with `c=(ar+j)/h` and (8).

Thus a test that assumes bounded first-slot drift need only consider the first branch. **Proof.** As in §3, `A≫H²√R`, `F≫H√R`, `R≪H²` and `|q|/F≪H/A=o(1)`. For `S≠0` one must have `F≪R`, else take a subsequence with `F/R→∞` and (6) forces `S=0`. Thus `R,F≍H²`, `A≍H³`, `q=O(1)`, and `|j|≍c` by (6). Now `S=O(1)` by its product identity, so `w=O(1)`. Completing the square gives (9). Since `S=−d` would require `4+d` to be a square, `D|(S+d)q≠0`, proving this branch.

For `S=0`, (8) and the exceptional repair give `h≠0`. If `R≥F`, then `R,F≍H²`, `q=O(1)` but `q=D j(4c−d j)≠0` and `D j²=R`, impossible. Thus `R<F` and `|q|≥3√(FR)`. As in §3, `D a² R≪H²` and `A≪H²`, so `R≪1`. Then D,j are bounded, `a≪H`, `c≤aR+|j|≪H`, forcing both `≍H` and h bounded. Use `q=4D c j−r`, `u=4D a j−h`, and `v n′=k r−h` with `k=(p+4D a²)/n≍H³`; these give `|q|,|u|,|v|≍H`, hence the stated w. ∎

## 5. A changed-carry repair at that scale

**Constructing from (9).** The square test can actually run backwards, even with `S=0`. Take integers `q≠0,w,S,D,c,j,d` with `D,c>0` and `|d|=1`, enforce (9), set `r=4D c j−q`, `F=D c²`, `F′=F+q`, and split `uv=S−w r`. Form

    a=(u c+j)/q,   k=(4d+u+v−4w F′)/q,   b=c k−a,   p=4Dab−k.       (10)

Require positive integral `a,b,k,p,F′,A′=Dac+u,B′=Dbc+v,X=Dab+w`, check both E′'s positive, and keep `p≡1 mod 4` prime. There is no hidden final congruence. Indeed (9) gives `S F′=d r−D j²`; the calculation of the last line of (6) in reverse gives `q k r=q(h+v n′)`. Thus `p r=u+v n n′` by `n h=4D a² r+u`, whence `p q=u m+v n′`. This proves (1) at the constructed packet. The output (3) pays. This also explains why an arbitrary pair satisfying just a negative-character test at p is not a substitute for the displacement data.

**Example family.** Let `t≥1` be integral. Use

    c=10t+3,      D=d=1,      q=−5,     w=8,     S=4,
    j=2c+5,       u=−16c−4,   v=4c+9.

Indeed `r=8c²+20c+5`, `uv=4−8r` and both sides of (9) equal 25. Thus

    a=(16c²+2c−5)/5,      k=(32c²+12c−169)/5,     b=c k−a,
    p=4ab−k,      X=ab+8,      F′=c²−5.                              (11)

These are integer polynomials in t. All required entries are positive (`a>16`, `b>a`, `d=1` gives positivity at both ends by (1)); `k≡7 mod 8` and `a,b` have opposite parity, so `p≡1 mod 8`. At any prime p obtained, (2) moves **all three slots**, with `p≍H⁵`. The old carry F′ is coprime to `A′B′`: whenever `|d|=1`, a prime common to F′ and A′ divides `n′d=±(4A′−1)` by (1), impossible; likewise for B′. The input is marked: write `F′=4f`, f odd. Reciprocity gives `(n′/p)=−(F′/n′)=−(−n′/f)`. Since

    5(−n′−(c+2)²)=−(64c+13)(c²−5),

and `5∤f`, this is −1. In particular squaring a residue class has not been used to infer funding.

**No solution in the old Type II inverse class.** This means no solution with a p-slot whose label is `n′` or `m′` modulo p. Since `A′,B′<p` by (11), and the smaller reduced p-slot at payment is `≤2x/k<p` by the reciprocal equation, such a solution must keep at least one of the two actual p-slots. Type I cannot use either actual p-slot since its only p-slot label must vanish modulo p.

At `A′` any payment has positive factors of `A′²` congruent to `E′,F′` respectively modulo `n′`, by (1); one is at most A′. But `F′<n′` does not divide `A′²` by (1), and the least positive remainder of E′ is **larger** than A′. Indeed

    E′=(8t+5/2)n′−320t²−124t−13/2,
    A′=3200t³+2920t²+718t+35,   n′=12800t³+11680t²+2872t+139,
    E′−(8t+2)n′=6400t³+5520t²+1312t+63,

so the last remainder lies in `(A′,n′)` coefficient by coefficient. At `B′` we have `B′>F′²` by (11). The new carry must be `F′+l m′` for an integer `l≥0`, dividing `B′²`. Again `l=0` is impossible by (1); for `l>0`, `l<B′` and `F′+l m′` divides `(F′−l)²`, which is smaller than `l m′`. Thus `l=F′`, implying `4B′F′|B′²`, also impossible. This is the short-lift test of [PLAIN](../z134/PLAIN.md) §1 at the larger slot.

**Two distinct infinitude claims.** The preceding inverse-class exclusion is unconditional at every prime in (11): the exception in (5) is impossible. Thus for unit error the exponent `1/5` is sharp **conditionally on Bunyakovsky for the single quintic p(t)** (use `p(91+840z)` for sharpness within `1 mod 840`). Separately, conditionally on two-polynomial Schinzel H, infinitely many `t≡91 mod 840` give primes p and `L=X/2` simultaneously; this will rule out retaining even X alone. Here `p≡1, L≡379 mod 840`. Both quintics in t have irreducible reduction modulo 17: their monic reductions, respectively, are

    t⁵−7t⁴+t³−5t²+4t−6,          t⁵−7t⁴+t³−6t²+4t−4.

The successive monic remainders starting with `t^289−t` reduced by these quintics are respectively

    t⁴+6t³+7t²−6t+7,  t³+6t²+t,    t²−t+4,    t−7,  1;
    t⁴−5t³+2t−2,       t³−t²−3t−1,  t²−8t+6,   t−2,  1.

This excludes factors of degrees 1 and 2. Substitution `t=91+840z` preserves irreducibility over the rationals. No common fixed-prime obstruction: the stated residues handle 2,3,5,7 and the product has degree ten with leading coefficient supported only there. Both leading coefficients are positive.

To keep X one must split `k′/(pX)`, `k′=k+32=(8t+3)(80t+21)`. Since `(k′,pX)=1`, writing the two denominators as a common factor times coprime legs forces their product **after removing the common factor** to divide pX, and their sum to be 0 modulo k′. Thus some `p^i 2^j₀ L^l` with exponents in `{−1,0,1}` must be −1 modulo k′ (here `j₀` denotes the exponent of 2). But modulo `8t+3`, `L≡p/8` and `p≡79` by evaluating the integer polynomial at `t=−3/8`. None of the finitely many fixed positive rationals `79^(i+l) 2^(j₀−3l)` can be −1 modulo this growing integer for large t. This rules out keeping X even by I. In particular the `1/5` exponent in (5) for unit error cannot be increased on the no-retention population under this prime hypothesis.

**Single-prime checks, unconditional.** At `t=28`, `p=148693283954209≡169 mod 840` is prime and X also misses. The replay below checks primality and the entire signed divisor box on pX for this example and §2's smaller one; hand identities above supply the repairs. Use `uv run --offline --no-project python -B`.

```python
from math import isqrt, prod
from itertools import product
for p,X,fac in [(148693283954209,37173321116864,[(2,6),(41,1),(353,1),(2887,1),(13901,1)]),
                (569209,142486,[(2,1),(191,1),(373,1)])]:
    assert prod(l**v for l,v in fac)==X
    fac=fac+[(p,1)]
    assert all(all(l%i for i in range(2,isqrt(l)+1)) for l,_ in fac)
    K=4*X-p
    for e in product(*(range(-v,v+1) for _,v in fac)):
        assert prod(pow(l,j,K) for (l,_),j in zip(fac,e))%K != K-1
```

## 6. A second escape, without a prime-values conjecture

**Proposition.** Infinitely many primes `p≡1 mod 840` of least nonresidue `≫log p` admit a marked packet at error `+1` with **no** ES solution retaining any slot, and with no Type II solution even in the old inverse class, but a successful (2) with `q≠0` and `|u|,|v|,|w|≪p^(1−1/(4λ))` for an absolute Linnik exponent `λ≥1`. This uses `S=0` away from the boundary. Like §5 the prime **is constructed**.

Use a large odd c. Set

    D=d=r=j=1,   S=0,    h=2,   a=2c−1,   n=8c²−4c−1,
    u=8c−6,     n′=n+4u,     q=4c−1,       w=−uv.

Take a positive `v≥c⁷−2` giving `p=u+v n n′` prime `1 mod 840`. Then `v≡3 mod 4`. Formula (10) gives

    k=2+v n′,     b=c k−a,      k′=2+v n,     F′=c²+4c−1,
    A′=2c²+7c−6,     E′=4c²+12c−11.

Indeed `q a=uc+1`, `r=4c−q=1`, (9) holds, `k q=4+u+v+4uv F′` and `n k−4a²=p`. The packet and payment follow as before: `X=(p+k′)/4` and `A′, B′=bc+v` are positive, and `d=1` ensures both E′'s positive. The mark is `(n′/p)=(u/n′)=−1` since `n′≡3 mod 8`, `4c−3≡1 mod 8` and `2 n′≡1 mod 4c−3`. The inverse class is barren exactly as in §5: `A′,B′<p`, `B′>F′²`, `A′<E′<n′` and `F′<n′`.

**Excluding X.** Here `X/k′≍c²`, `k′≫c⁹`, `n′ k′=p+4E′`. A Type II solution with first denominator X has smaller reduced p-slot `C≤2X/k′≪c²`, so `k′(4C−1)=p+4E₀` with `E₀|C²` by (3). As `|E₀−E′|≪c⁴`, this forces `4C−1=n′`, impossible. In Type I the two-leg criterion of §5 gives `X=Gαβ`, `k′|pα+β` in positive integers, so `k′|β−4E′α`. Equality `β=4E′α` requires `E′|X`, impossible since `E′=k′A′−X`, `(k′,X)=1` and `E′>A′`. Otherwise:

* `β≥k′` gives `Gα≪c²`. Multiplication by `4Gα` and `4X≡p mod k′` give `k′|1+4Gα²≪c⁴`, impossible.
* `4E′α≥k′` gives `Gβ≪c⁴`. Multiplication by `4Gβ` gives `k′|p²+4Gβ²`, hence `k′|16E′²+4Gβ²≪c⁸`, again impossible.

**Supply.** Let Y grow, `W=lcm(840,∏_{ℓ≤Y prime} ℓ)`. Choose `W≤c<2W` by CRT with `c≡141 mod 210` and `c n n′` a unit at all other primes of W: at each such prime the product polynomial has at most five roots. Thus `(W,c⁷ n n′)=3`. Also `(u,n n′)=1` by oddness of the labels and `2 n≡2 n′≡1 mod 4c−3`. Choose a prime by Linnik in the classes

    p≡1 mod W,       p≡u−2 n n′ mod c⁷ n n′.

These agree at 3 and are reduced: `u−2 n n′≡−56 mod c` and `(c,56)=1`. Hence `p≪(W c⁷ n n′)^λ≪c^(12λ)`; `v=(p−u)/(n n′)≡−2 mod c⁷` is at least `c⁷−2` by positivity of p. Now `|w|=uv≪p/c³`, giving the claimed changes, and all primes through Y have positive symbol at p with `log p≪log W≪Y`. ∎

**Gap.** At a prescribed prime this repair needs (2), or in (10) the given p must be obtained exactly. A sign alone does not furnish the arithmetic relation on u,v. The families choose p last; their examples and prime supplies are not a reverse existence theorem. I have no general refit or change of type.

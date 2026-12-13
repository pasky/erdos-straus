## §0
Result: The unreduced norm bounds every paid common factor by O(ℓ^{1/2}p^{7/8}); even arbitrary products of whole signed coordinates from both roots, up to squares and small positive-character twists, miss on density one. Label: PROVED (relative to PNT, divisor bound, QR; least-nonresidue power corollary relative to Burgess–Vinogradov)
Scope: Necessary conditions on one-copy Type I payments, not a proof or counterexample to the signed prime selection; no ES conclusion from the exclusions.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

# What survives the unreduced rotation norm?

## 1. Payment and the second norm

Fix a prime p in the six Mordell classes and let ℓ be its least positive quadratic nonresidue. Follow `notes/z99/RECORDS.md` §4 and [NormRotation](https://github.com/cktang88/erdos-strauss-conjecture/blob/1a8921852059473890d4013f9869c494e35c52ce/research/NormRotation.md) (Dec 13 snapshot, including the two linked reviews). Use either primitive root `0<U<p`, `ℓ∤U`, `U²+5ℓ²=pN`. Put

    L = 2ℓ+bU,     b ∈ {±1,±3},      D = 4+5b² ∈ {9,49}.

The signed selection Q consists of ℓ and all negative-character prime factors of the absolute L's. These labels are nonzero and of negative character by z99. At q the goal is

    4qW=p+s,   0<s<p,   s | p²+4qv,   v | W²,    v>0.             (1)

Since `(4qW,s)=1`, with `r=W²/v` the third test becomes `st=4qr+1` for positive t. Thus `pr+W=s(tW−r)`. Set `C=tW−r`; then `sC=pr+W`, `4qC=pt+1`. The denominators `qW, qWC/r, pqC` are integral (`WC/r=t v−W`) and give 4/p. This is Type I (the first two are units at p, using `W<p` and `4qC=pt+1`). Nothing requires `v≤W` for this implication. A payment somewhere in Q at every hard p, even only assuming there is no Type II solution, would suffice for ordinary ES by Mordell and scaling. No necessity of this selection is claimed.

**Overlap lemma.** Allow any positive integer q dividing L, not necessarily prime or negative, and suppose (1). Set

    H=L/q,    J=|H|,    B=4√D ℓ,
    F(x,y)=(x−2ℓy)²+5b²ℓ²y².

Then the following M is a **positive integer**:

    M p = H²s − 16ℓHW + B²WC,           M ≡ −H² (mod 4W).        (2)

Indeed `F(qH,1)=b²pN`. Substitution at `4qW=p+s`, `4qC=pt+1` gives the two positive integers

    Z=F(Hs,4W)/p,    Z'=F(H,4C)/p.

Since `sC=pr+W` we have `sM=Z+B²Wr` and `CM=WZ'+H²r` as rational identities. In particular M is positive. Its integrality and congruence follow from the *unreduced* equality

    M+H² = 4W (b²N+Dℓ²t)/q,

because `b²Np≡Dℓ² (mod q)`, `pt≡−1 (mod q)` and `q<p`. This integer does not come from just comparing the two signs.

For fixed `ℓ,b,H,W,r,M` there are `p^{o(1)}` possibilities for p (uniformly in dyadic intervals). In fact `Z=Ms−B²Wr` divides the positive integer

    F(H B²Wr,4WM)

by scaling `F(Hs,4W)` by `M²` and reducing modulo Z. Each divisor determines s and then p. This uses only the ordinary divisor bound: all entries here have polynomial size in p.

## 2. Large factors cannot pay

From `√p ≤ Js+BW`, `√p ≤ J+BC`, when `max(J,BW)≤√p/2` we get

    s ≤ 2B(pr+W)/√p,         C ≤ 2J(pr+W)/√p.

Hence by (2), using `W<p`, `r≥1`, `16ℓ≤2B`,

    1 ≤ M ≤ 6 B J (J+BW) r /√p.                                (3)

In particular `√p ≤ 6 B J (J+BW)r` always, since it is automatic in the omitted case. Now `J≤5p/q`, `W<p/(2q)`, `r≤W²`, so

    q ≪ ℓ^{1/2} p^{7/8}.                                        (4)

This applies to the **entire common part** `gcd(|L|,ρ,σ)` on any short reflected mark `0<s<p`, `X=(p+s)/4`, `ρσ=X²`, `s|4ρ+1`: this gcd divides X and can serve as q with `r=ρ/q`, `v=σ/q`, `W=X/q`. At the least nonresidue (4) gives exponent `7/8+1/(8√e)+o(1)<1` by Burgess–Vinogradov, and `7/8+o(1)` for bounded or subpower ℓ. It does not bound prime factors of L which need not pay, nor factors appearing on only one side of the mark.

## 3. Paying the square class of a whole coordinate

**Theorem.** For any `ε>0`, at most `O_ε(X^{17/20+ε})` hard primes in `[X,2X]` have a reflected mark with `ρ` in the rational square class of `|L|` for any of the signed coordinates from either root. This includes using a rotated prime `q₀|L` and `v` in the square class of `|L|/q₀` in (1). Here we exclude neither arbitrary prime-factor selections nor using ℓ alone with an unrelated payment.

First we may restrict to `ℓ≤X^η` for arbitrarily small fixed η, at a cost `O_η(X^{2/3+o(1)})` exceptions. To see this take a fixed k with `1/(3k)<η` and let A consist of products of k distinct primes in `[Y/2,Y]`, `Y=X^{1/(3k)}`. Then `|A|=X^{1/3+o(1)}` by PNT. For the exceptional p all Jacobi symbols `(p/a)` for `a∈A` equal one by reciprocity. Sum the square of `∑_{a∈A}(n/a)` over all `X≤n≤2X`. Diagonals cost `O(X|A|)` and distinct pairs `O(X^{2/3}|A|²)` by complete-period cancellation modulo the product (some prime occurs once). Divide by `|A|²`.

Write `L=±q y²` with q squarefree positive. For `q≤X^{7/10}` there are `O(X^{17/20})` such L by summing `O(√(X/q))` choices of y. Each fixes p up to `O(1)` possibilities for each ℓ and b, since `p|F(L,1)` and `0<F(L,1)≪X²`.

Otherwise, q divides **both** ρ and σ by square class, so the lemma applies with `H=±y²`. Put `T=X^{3/10}`; we have `J,W≪T`, and `r|W²`. There are `O(√T)` choices for H. For each W and r, (2)–(3) give at most

    O(1+X^{2η} T³ W /√X)

choices of M, using `r≤W²` and the step `4W`. We may use (3) for all these inputs once X is large since `η<1/10`. Summing the divisor reconstruction bound of §1 costs

    ≪ X^{3η+o(1)} (T^{3/2} + T^{9/2}/√X).

This proves the claim upon choosing η small. No average is used to infer anything at a prescribed prime.

**Why check this lift?** `F(q₀H,1)=b²pN` naturally leaves the signed cofactor H; taking `v=|H|` or adjusting by arbitrary rational squares preserves the correct negative character of `q₀v`. This entire strategy nevertheless misses on density one. Conversely trying `4q₀v=5w²` to retain the seed norm in `p²+4q₀v` already has the wrong character: any reflected mark has `χ(ρ)=χ(σ)=−1` by Jacobi reciprocity. Indeed `(ρ/s)=−1` since `4ρ≡−1 mod s`, `s≡3 mod 4`. For each odd prime `a|ρ` we have `a|X`, `s≡−p mod a`, so `(a/s)=(p/a)=(a/p)`. If `2|ρ` then `2|X` and `s≡−1 mod 8` also gives `(2/s)=(2/p)`. Finally `ρσ=X²`.

## 4. Both roots and products of whole coordinates

**Theorem.** Outside `O(X^{215/216})` hard primes in `[X,2X]`, no reflected mark has ρ (equivalently σ) in the rational square class of

    d ∏ |L_i|^{e_i},      e_i ∈ ℤ,   1≤d≤X^{1/216},   χ(d)=+1.

Here the product uses any of the up to eight signed forms from both primitive roots, and d is integral. Thus the whole-coordinate lift is not rescued by recombining the forms, even though taking *individual factors* of the forms may work. The proof does not postulate independence of any of the eight factorizations.

Use `η=1/216`, `ℓ≤X^η` by §3. Also discard primes where any form has squarefree kernel (positive representative of its rational square class) `≤X^{1−4η}`. As in §3 there are `O(X^{1−2η})` possible absolute values of such a form, hence `O(X^{1−η})` primes allowing ℓ to vary. All products reduce to subsets by parity; by §3 the subset size is odd. Group the surviving factors by root. Call the product of absolute values from the larger group P and from the smaller group R (possibly 1), with sizes k and j. Thus `k>j`, `k≤4`. Use

    P=A y²,     d R=E z²,      g=gcd(A,E),     h=E/g,     q=AE/g²

with A and E squarefree. The kernel q divides both ρ and σ, so `q≤(p+s)/4<X` and supplies (1) on its own. Within the larger group every pairwise gcd divides `2(b−b')` up to sign by primitivity. Hence `A ≫ X^{k(1−4η)}`: in multiplying the individual kernels we lose at most the product of squared pairwise gcds. Since `E≪X^{j+η}` and `q≥A/E`, the case `k−j≥2` is impossible for large X. For `k−j=1`, we have

    W≪X^{(4k+1)η},    y²≪X^{4kη},    h² z²=q d R/A ≪ X^{(4k+1)η}.

The last bound controls *all* cancellation across the two roots; treating their gcds as bounded would not be justified.

Write U for the root of the larger group. Modulo p the ratio `P/R` is `ℓ (a+c U/ℓ)/f`, with bounded integers a,c,f, `f>0`, `c≠0`. To see this compute the ratio in `ℚ(√−5)` using the factors `±(2+b√−5)`, with b reversed on the other root, and rationalize denominators (norms 9 or 49). An odd product of these factors cannot be rational. Remove opposite pairs, which give 9 or 49. If a `|b|=1` factor remains, one may specialize `√−5` to a root mod 3 keeping this factor and every remaining factor nonzero; a rational product would be an integer divisible by 3 by its norm. If only `|b|=3` factors remain, do the same mod 7. These specializations exist since each surviving slope has just one sign, and the two roots are distinct in each field.

Now `P/R=d q y²/(h²z²)`. Thus

    q H ≡ α + β U  (mod p),    H=f d y²,    α=aℓ h²z²,    β=c h²z².

Apply (3) in its unconditional lower-bound form with `F(x,y)=(x−αy)²+5β²ℓ²y²`, `B=4√(α²+5β²ℓ²)`, `J=H`. Indeed `p|F(qH,1)`, this F is positive definite, and §§1–2 hold verbatim replacing `2ℓ` by α in the cross term (`8|α|≤2B`), `Dℓ²` by `B²/16` and `b²N` by `F(qH,1)/p`. In particular

    √p ≪ BJ(J+BW)W² ≪ X^{(24k+8)η},

since `B≪X^{(4k+2)η}`, `W,J≪X^{(4k+1)η}`. This contradicts `104η<1/2` and proves the theorem.

## 5. Before payment: what Type II exclusion can remove

Keep a rotated prime `q|L`, the short offset s and all of (1) **except** divisibility by v, now with `v≤W`. Write

    g=gcd(v,W²),   e=v/g,   r=W²/g,   st=4qr+e,   C=tW−r.

Indeed `s|4qW²+v` and `(g,s)=1`. We have `sC=pr+eW`, `4qC=pt+e`. Deficit `e=1` is payment. Already `e|q` gives an unlabelled reflected solution: `ρ=qr/e` and `σ=qv` are then integers, `ρσ=(qW)²`, `s|4ρ+1` since `(s,e)=1`. The distinguished q need not remain on both sides.

The norm bound has a version that does **not** assume the missing step. With the original H,J,B,F of §1,

    M_e p = eH²s−16ℓHeW+B²WC,    M_e ≡ −eH² (mod 4W),
    √p ≤ 6 B J (eJ+BW) r.                                       (5)

In fact `M_e+eH²=4W(e b²N+Dℓ²t)/q`, integral with the stated congruence using `pt≡−e mod q`. Positivity follows from `s M_e=e Z+B²Wr` with the same Z as before. Use `p|F(eH,4C)` and `p|F(Hs,4W)` to obtain `√p≤eJ+BC`, `√p≤Js+BW`. If `max(eJ,BW)≤√p/2` then `s≤2B(pr+eW)/√p`, `C≤2J(pr+eW)/√p`; now `eW≤r` since `v≤W`. Substitution gives (5) as in §2, and otherwise the inequality is automatic. In particular with `T=p/q`, `e≤W<T`, we get `√p ≪ ℓ T⁵+ℓ²T⁴`. No complementary trial of *any* deficit exists when `q` exceeds a sufficiently large constant times `max(ℓ^{1/5}p^{9/10},ℓ^{1/2}p^{7/8})`.

For Type II at this s, put `X=qW`. Failure forbids `s|X+R` for every `R|X²`: indeed with `S=X²/R`, `s|X+S` too, and `s/X=1/((X+R)/s)+1/((X+S)/s)` gives Type II after dividing by p and restoring `1/X`. The obvious multiplicative exchange cannot exploit this even before payment. Namely the trial supplies the positive ratio `v/(4qW²)≡−1 mod s`. Writing that *same rational number* as `R/X` requires `R=v/(4W)≤1/4`; inverting would require `R>X²`. Thus cancellation and scaling alone do not turn such a trial into a forbidden pair. Replacing the ratio by a different representative in its residue class, or changing the offset, is not ruled out.

**Concrete near miss (one-engine point check).** At `p=120121`, `ℓ=19`, the primitive root 92697 gives `L=38−3·92697=−278053=−2753·101`; `q=101` is negative. At `W=324`, `s=10775`, the only short complementary representative is `v=96`. It has `χ(v)=+1` and deficit just 2: `r=2187`, `t=82`, `C=24381`, `M_e=19976542`. Neither direct test `s|X+R`, `R|X²` or `s|p+4R`, `R|((s+1)/4)²` succeeds. The prime 101 has **no paid row**. This only tests exclusions at the very same offset: there is a direct hit already at `s=3`, `R=59`. The full Type II exclusion is not simulated.

**Reciprocal switch test.** At `e=2` and odd q we have r odd, hence `t≡2 mod 8`. Two nearby legal offsets are `t+1` and `t/2+2`. At the 120121 control the former works (`83`, `R=1323` in the X test). But at `p=196081` the rotated trials `(q,W,v)=(13,3839,22),(37,1368,384)` have deficit 2 and *both* direct tests miss at s and at both reciprocal offsets. In the latter trial `s=6383, t=226, C=299421`; even using all `3 mod 4` divisors below p of `s, t+1, t/2+2, C+2` gives nothing. This does not exclude testing divisors of C itself (3 works here), and both primes q have other paid rows.

## 6. Hostile checks and pivot

`scripts/z102_rotate.py` uses trial division, Tonelli–Shanks, and the two progressions in `notes/z99/RECORDS.md` §4 (where the lists are long, actual divisor enumeration instead). Exact integer and Fraction checks, one engine; **EVIDENCE**. No interval coverage claimed.

```
(ulimit -v 1000000; timeout 60 uv run --offline --no-project python -B scripts/z102_rotate.py)
```

|Screen|Result or scope|
|---|---|
|F1 odd squares|No negative Jacobi prime on a square unit; no ℓ. Norm inequalities by themselves are only necessary conditions.|
|F2 numerator 8|The bridge spends `p+s=4qW`, `st=4qr+1`, not 8. At all four hard members of the 12 `r8_zeros_1e10` controls an actual Type I row for 4 checks. No assertion for 8/131 or 8/241.|
|F3 composites|No extension to the 285 `composite_zeros_le8e6` or to 4545; field roots, negative labels and prime factor exclusions use primality.|
|F4 restricted zeros|All hard members of `star_prime_zeros` (9/14) and `gstar_zeros` (20/38) check by actual Type I rows. The other inputs are outside the claim.|

* At 3072001 the sole signed hit `(q,W,r,v)=(109,7084,4232,11858)` **requires `v>W`**, so even the entire short complementary proposal cannot be universal. At 21079081 the sole hit is `(73,72189,193009323,27)`, which needs the other orientation. Both reproduce the upstream controls, not new counterexamples.
* Targeting simultaneous expensive least offsets `s₀=−p mod 4ℓ`, `k=−1/p mod 4ℓ` turned up `p=718966609` (`ℓ=43`, `s₀=99`, `k=139`). Although ℓ misses, **nine** payments survive on 137,139,167, including two at `q=137, W=1311984, s=623`. A time-limited exploratory probe selected this control; only the individual prime and rows are used. Increasing the range is not the proposed pivot.

**Assessment / checklist.** B1, B4: no fixed menu is claimed sufficient, no use of opaque factors as if their classes were known. B2: the tied test remains `s|p²+4qv`, `4q|p+s`, **and** `e=1`, not just χ or the new norms. B3, B6: pointwise inequalities above, counts only for a negative method result; no averaged estimate imported at fixed p. B5: F1. No signed ES reflection, BM-to-integral lift, cap transport, or theorem about formal arithmetic. The ± signs here are on labels, not denominators.

The decisive gap is a mechanism selecting a **proper factor** and the missing divisibility, or an implication from simultaneous failure at *different* Type II offsets. A next pivot would be to use the exact factors of C itself, not just its legal neighbor, on the deficit-2 trials: does at least one such trial give a direct hit on a `3 mod 4` divisor of `sC` when the prime label has no paid row? Test first where 3 and 7 fail. This would still need a supply theorem for those trials; the same-offset and reciprocal-neighbor exchanges are insufficient. Neither the unconditional signed selection Q nor the version conditional on full Type II failure is settled.

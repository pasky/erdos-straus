## §0
Result: For a short reflected mark, `gcd(|L|,ρ,σ) ≪ ℓ^{1/2}p^{7/8}`; whole-coordinate square classes miss on density one. Under H, specified deficit-2 trials across the labels can defeat the bounded pooling of §8. True minimum trials pay through 3 but can fail at 4; the first complementary value pays at ℓ for almost all hard primes, with simultaneous exact-row supply at small negative labels. Label: PROVED §§1–5,11–13 mathematical statements (relative to PNT, divisor bound, QR, Burgess–Vinogradov for the least nonresidue, GEOM_LATTICE Thm 1 and Siegel–Walfisz as indicated); CONDITIONAL §§8–10 (Schinzel H, Dirichlet, QR); finite controls EVIDENCE
Scope: Necessary conditions on one-copy Type I payments and a sufficient test with almost-all supply, not a pointwise proof. The §8 barrier fixes K,n,J and slot counts first, then takes ℓ larger than both §10.1 bounds; no battery scaling with ℓ, no assumption all other rows miss. Neither a proof nor a counterexample to the signed prime selection.
Review: cross-model §§1–6 at `ec329cc30` (`2928a12f3:data/z102/xreview/REVIEW_ROTATE_OPUS.md`, R1 and O1–3 addressed); cross-model §§7–10 at `afb7f8bfa` (`93445f7d3:data/z102/xreview/REVIEW_ROTATE_R1B_OPUS.md`, W1 and P1–3 addressed); cross-model §§11–13 at `bd0d1cd19` (`c200975e6:data/z102/xreview/REVIEW_ROTATE_R1C_OPUS.md`, W1 verified). This note ends at the reviewed R1c checkpoint.
Triage: BARRIER-SCOPED; METHOD-CX / scoped positive §§11–13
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

Write `L=±q y²` with q squarefree positive. For `q≤X^{7/10}` there are `O(X^{17/20})` such L by summing `O(√(X/q))` choices of y. Each fixes p up to `O(1)` possibilities for each ℓ and b, since `p|F(L,1)` and `0<F(L,1)≪X²`. The extra factor `X^η` for ℓ is absorbed in ε.

Otherwise, q divides **both** ρ and σ by square class, so the lemma applies with `H=±y²`. Put `T=X^{3/10}`; we have `J,W≪T`, and `r|W²`. There are `O(√T)` choices for H. For each W and r, (2)–(3) give at most

    O(1+X^{2η} T² W /√X)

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

For this remaining `k−j=1` case write U for the root of the larger group. Modulo p the ratio `P/R` is `ℓ (a+c U/ℓ)/f`, with bounded integers a,c,f, `f>0`, `c≠0`. To see this compute the ratio in `ℚ(√−5)` using the factors `±(2+b√−5)`, with b reversed on the other root, and rationalize denominators (norms 9 or 49). An odd product of these factors cannot be rational. Remove opposite pairs, which give 9 or 49. If a `|b|=1` factor remains, one may specialize `√−5` to a root mod 3 keeping this factor and every remaining factor nonzero; a rational product would be an integer divisible by 3 by its norm. If only `|b|=3` factors remain, do the same mod 7. These specializations exist since each surviving slope has just one sign, and the two roots are distinct in each field.

Now `P/R=d q y²/(h²z²)`. Thus

    q H ≡ α + β U  (mod p),    H=f d y²,    α=aℓ h²z²,    β=c h²z².

Apply (3) in its unconditional lower-bound form with `F(x,y)=(x−αy)²+5β²ℓ²y²`, `B=4√(α²+5β²ℓ²)`, `J=H`. Indeed `p|F(qH,1)`, this F is positive definite, and §§1–2 hold verbatim replacing `2ℓ` by α in the cross term (`8|α|≤2B`), `Dℓ²` by `B²/16` and `b²N` by `F(qH,1)/p`. Integrality uses `F(qH,1)≡α²+5β²ℓ² mod q`, without requiring `q|L`. In particular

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

* At 3072001 the sole signed hit `(q,W,r,v)=(109,7084,4232,11858)` **requires `v>W`**, so even the entire short complementary proposal cannot be universal. At 21079081 the sole hit is `(73,72189,193009323,27)`, with `r>W`, `v≤W`: together these defeat each single orientation. Both reproduce the upstream controls, not new counterexamples.
* Targeting simultaneous expensive least offsets `s₀=−p mod 4ℓ`, `k=−1/p mod 4ℓ` turned up `p=718966609` (`ℓ=43`, `s₀=99`, `k=139`). Although ℓ misses, **nine** payments survive on 137,139,167, including two at `q=137, W=1311984, s=623`. A time-limited exploratory probe selected this control; only the individual prime and rows are used. Increasing the range is not the proposed pivot.

**Assessment / checklist.** B1, B4: no fixed menu is claimed sufficient, no use of opaque factors as if their classes were known. B2: the tied test remains `s|p²+4qv`, `4q|p+s`, **and** `e=1`, not just χ or the new norms. B3, B6: pointwise inequalities above, counts only for a negative method result; no averaged estimate imported at fixed p. B5: F1. No signed ES reflection, BM-to-integral lift, cap transport, or theorem about formal arithmetic. The ± signs here are on labels, not denominators.

The decisive gap is a mechanism selecting a **proper factor** and the missing divisibility, or an implication from simultaneous failure at *different* Type II offsets. The following round tests the exact factors of C itself, not just its legal neighbor. Neither the unconditional signed selection Q nor the version conditional on full Type II failure is settled.

## 7. A failed transfer beyond offsets 3 and 7

For `0<f<p`, `f≡3 mod 4`, write `x=(p+f)/4`, `j=(1+f)/4`. Test **all three**:

    f | x+R,    R|x²;        f | p+4R,    R|j²;       f | 4R+1,    R|x².    (6)

The first two are the direct tests (both even beyond the usual short cutoff), the third is an arbitrary reflected mark, not restricted to Q. See §5 and [Remaining](https://github.com/cktang88/erdos-strauss-conjecture/blob/1a8921852059473890d4013f9869c494e35c52ce/research/Remaining.md). Also test the reciprocal offset `t=f` by `f|Y+R`, `R|Y²`, `Y=(pf+1)/4`: necessary since `Y=t x₀−ρ` on any mark at `x₀` with that t, `ρ|x₀²`.

**Unconditional point test (one-engine EVIDENCE).** At `41018041` the label 71 from `2·47−14080033=−14079939` gives

    q=71, W=154458, s=2848031, v=24, e=2, χ(v)=+1,
    r=1988106147, t=198250, C=28633192353.

All (6) miss at **every** `f|sC` in range. Indeed they miss on all 67 offsets `f=mF`, `m≤19`, `F|sC`, and separately on all 34 offsets supported on the primes of `sC` with arbitrary multiplicities (bounded only by `f<p`). Not both extensions at once: `1215=15·81`, `81|(sC)²`, has a reflected hit `R=374239182116`. The reciprocal test misses through 19. Moreover the displayed trial is the **only** deficit-2 trial in the union of those two offset sets, allowing every label in Q and even `v>W`. At 71 alone it is also the only deficit-2 trial with `v≤W` over **all** `0<s<p`. The script uses odd `r|W²`, `f|4qr+2` (then `v=2W²/r`) for the closure test, and scans `v≡−pW mod s` for the all-offset statement. This is not a failure of 71: there are payments already at `s=79`. Replay via `transfer_control()` in the §6 script. Could this failure of transfer be restricted to one label or one trial?

## 8. Simultaneous construction (R1b)

**Theorem (CONDITIONAL on Schinzel H for integer polynomials; also uses Dirichlet and quadratic reciprocity).** Fix integers K≥2, n≥1, J≥1 and the numbers of labels per slot (item 2). **After these choices** take the least nonresidue ℓ sufficiently large as in §10.1, in particular larger than `max(100(L₀+K+n₀+10)(Jn₀+2),10K·2^{Jn₀})`, where `n₀` counts all trials and `L₀=K(J+1)^{2n₀}`. This does **not** cover tests through `4ℓ` or even the first offset in each label's progression. There are infinitely many hard primes p with this least nonresidue, **both roots primitive**, and the following properties simultaneously:

1. All tests (6) and the reciprocal test miss for `f≤K`.
2. Each of the eight signed forms has exactly one negative prime factor, different for all eight, and different from ℓ. One can instead specify any fixed **odd** number of distinct negative primes per form, still disjoint. The primes are chosen in the construction and then fixed throughout the infinite family.
3. For **every** label in the resulting Q (including ℓ) there are n distinct trials in the sense of (1) without `v|W²`, with `e=2`, `v≤W`, `χ(v)=+1`. All their offsets s are distinct and larger than K. All three tests (6) miss at **every** in-range f of the form

       f = m F,     1≤m≤K,    F | (∏_i s_i C_i)^J,                 (8)

   where i runs over **all** the displayed trials. This permits pooling across labels, bounded repetition of prime factors and an arbitrary bounded multiplier. The reciprocal test misses on this same set up through `√p`.

4. **Closure:** at offsets (8) the *only* complementary trials with deficit `e≤K` at *any* label of Q are the displayed trials. Even rerunning the transfer indefinitely (using (8) with the same bounds on the set of available trials, testing (6) and admitting only deficit `≤K` successors) cannot generate a new trial or a payment. This does not allow collecting arbitrary previous offsets as new factors, or feeding a trial's t or unrelated divisors of W into (8).

Thus any bounded initial battery plus these complete divisor sets need not contradict simultaneous failure. The quantifiers matter: these are *specified* trials, not every possible trial at a label. It is not assumed that the label has no paid row at other offsets. No hypothesis of global Type II failure is simulated. The argument uses individual negative prime factors of the actual primitive rotations, not a surrogate with the same signs.

### 8.1. Trial geometry

For each intended trial i choose an odd prime `a=a_i>4ℓ+1` with `a≡1 mod 8`, and a much larger prime `s=s_i≡7 mod 16`, `s≡−1 mod a`. In §10 we arrange, with q the assigned label, that

    d=(p+s)/(8aℓq),       h=(a p+4ℓ)/s

are large odd primes. Use `s>100(2aℓq)^6`. We will have `p≡1 mod a`, `(p/ℓ)=(p/q)=−1`. Thus `(a/s)=1`, `(ℓ/s)=(q/s)=−1` (use `p≡−s mod ℓq`), and `(p/s)=1` by `p≡−4ℓ/a mod s` and `s≡3 mod 4`. The two appearances of a negative prime count twice also when `q=ℓ`. Take

    W=2d aℓ,    v=8dℓ²,   g=4dℓ²,   r=d a²,   t=(h+a)/(2ℓ),   C=d a h.

Indeed `g=gcd(W²,v)` since d,a are odd, and `s(h+a)=2ℓ(4qr+2)` so t is integral, `st=4qr+2` and `C=tW−r`. These are genuine complementary trials: `s|p²+4qv`, `4qW=p+s`, `e=v/g=2`, `v<W`. Also `d≡−1/(2qa²) mod s`, so `(d/s)=1`. As `d|p+s`, reciprocity gives `χ(d)=1`, thus `χ(v)=1` too.

### 8.2. Fixed offsets

For every f, `3 mod 4`, the primes dividing j have Jacobi symbol +1 modulo f: for odd primes use `f≡−1` at each such prime and reciprocity, and for 2 use `f≡7 mod 8`. Consequently if `(p/f)=1` the middle test in (6) fails. If in addition `x/j` is prime, **all** three fail, since `(x/f)=1` shows that the new prime also has symbol +1. The test at Y similarly fails if `Y/j` is prime and `(p/f)=1` (in fact `4Y≡1 mod f`). We impose `p≡1 mod f` and both primality conditions through K. For larger fixed f one can replace j in these prime conditions by **any** divisor of j, by the same sign argument.

Let `𝔉` consist of the **odd** constants `m∏_i (a_i^{u_i} s_i^{v_i})`, `1≤m≤K`, `0≤u_i,v_i≤J`. For every member `(p/f)=1` by §8.1 and `p≡1 mod m`, imposed below. We arrange the prime condition on Y divided by a divisor of j for every `3 mod 4` member, and the analogous condition on x for all **except** the singletons `s_i`. At such an s itself `x=2aℓq d` has negative factors. A direct hit would require a ratio of two divisors with product dividing x, congruent to `−1 mod s` (reduce `R/x` in the first test). If d is absent this is impossible by size. Otherwise invert as needed to obtain `d A/B≡−1`, `AB|2aℓq`. By the formula for d this forces `A=2qa²B` by size, impossible since `a²∤2aℓq`. For the reflected test write `R=d^i T`, `0≤i≤2`, `T|(2aℓq)²`. Substitution gives `4(−1)^i T+(2qa²)^i≡0 mod s`; by size this is equality, impossible even for i=1 since `2qa²≡2 mod 4`. The middle test was excluded by sign. These arguments require no primality of the auxiliary x at s.

For closure, consider a new trial at `q′∈Q` and `f∈𝔉`. Outside the singletons, no such q′ even divides x: `x=b_f P_f` with `b_f|j` supported on primes below ℓ or the a's and `P_f` a prime tending to infinity (§10.2; use `b_f=j` through K). At a singleton s, a trial at deficit `e≤K` gives `R=q′r′|x²`, `s|4R+e`, with `(r′,e)=1` by reduction of the deficit (§5). Thus `(R,e)=1` since `q′>K`. Write `R=d^i T` as before. By size (using `K<ℓ`) we must have `4(−1)^i T+e(2qa²)^i=0`, so `i=1` and `2T=eqa²`. Coprimality forces `e=2`: a simultaneous scaling of `(R,e)` preserving the congruence would not be a reduced deficit. Then `R=dqa²` forces `q′=q` since d tends to infinity and a is not a label. Now `W=x/q` and `r′=da²` recover exactly the original v. This also excludes trials with `v>W` at bounded deficit, if those are allowed.

## 9. Moving prime factors of C

All `d_i,h_i` grow linearly in p. Hence for all sufficiently large specializations any in-range (8) not already treated has `f=cD`, `c∈𝔉`, `D=d_i` or `h_i` for some i, even if a moving prime occurs more than once in the pool. All these moving offsets exceed `√p` eventually, so for them we consider only (6). Suppress i. Then `p=A D−B` with fixed positive rationals

    (A,B)=(8aℓq,s)    or    (s/a,4ℓ/a), respectively.

We detail the size argument because these offsets and their test divisors are *not* fixed. In any test, write `Z=x` or j for the square root of the divisor budget. Test the smaller of `R,Z²/R`, at most `Z=O(D)`. Modulo the prime D the required residues, multiplied by 4, are

    test                 R            Z²/R
    x+R                  B              B
    p+4R                 B             1/B
    4R+1                −1             −B².

This follows from `4x≡−B, 4j≡1`; denominators are units at D for large p. Clearing fixed denominators, the small divisor must be one of finitely many rational affine functions of D, with constant term the displayed entry divided by 4. A constant candidate is negative or nonintegral in every case. A nonconstant candidate dividing `Z²` infinitely often must be proportional to Z: otherwise its integer multiple clearing denominators divides a fixed nonzero integer after eliminating D against Z (square the linear resultant). The proportionality must be positive.

The first row has the wrong sign since the constant term of x is `−B/4`. The second forces `R=B j` in either orientation, the third `R=x/B`. Hence the reduced numerator and denominator of B must both divide j in the second row, or x in the third. For `D=h` this would require `a|j` or `a|x`, i.e. `1+c h≡0 mod a` since `p≡1 mod a`. But modulo `a=a_i`, c is zero or up to sign `m∏_{j<i} a_j^{u_j}` by the choices in §10.1. The latter is below `(a−1)/(4ℓ)`, while `h≡−4ℓ mod a`. For `D=d` it would require `s|j` or `s|x`. By `d≡−1/(2qa²) mod s` these require respectively `c≡2qa²` or `c≡−8aℓq mod s`. Modulo `s=s_i`, c is zero or has representative `m∏_j a_j^{u_j} ∏_{j<i} s_j^{v_j}`. This odd number is too small to be `s−8aℓq` and cannot equal the even `2qa²`. This eliminates every moving offset for all sufficiently large specializations.

For closure on these moving offsets, use the third row with `4R+e`, `R=q′r′|x²`. The entries become `−e,−B²/e`. Again constants are impossible and proportionality now forces `R=e x/B`. For `D=d` this still requires `s|x` since `s>K`. For `D=h` the integrality of `x²/R=4ℓx/(ae)` still requires `a|x`. Both have already been excluded.

## 10. Simultaneous prime supply

Fix K,n,J and the odd positive number of labels for each signed form. Let I be the finite set of trials (n copies for each label, including ℓ), with i assigned label `q(i)`. For brevity keep `s_i,a_i` distinct across trials even at one label. We use H only for a finite set of univariate polynomials of degree at most two. The following construction includes the local checks.

### 10.1. Labels and offsets

Write `n₀=|I|`, `L₀=K(J+1)^{2n₀}≥|𝔉|`. Choose a prime ℓ larger than both `100(L₀+K+n₀+10)(Jn₀+2)` and `10K·2^{Jn₀}`. Choose primes `a_i>100Kℓ∏_{j<i}a_j^J`, each `1 mod 8`, `2 mod ℓ`, `1` modulo all earlier a's and avoiding `0,−4ℓ` modulo every odd prime below ℓ. Use Dirichlet with CRT. For each negative label other than ℓ choose a different prime q much larger than `K 2^{Jn₀}∏_j a_j^J`. The eight slots are indexed by `(b,V)` with `V=U` or `p−U`; each q is assigned to exactly one slot. Symbols below with a prime denominator denote Legendre symbols.

Prescribe `p≡δ mod ℓ³` with δ nonsquare mod ℓ avoiding `1/2,−k,−1/k` for `1≤k≤K`, and `U≡1 mod ℓ³`. At each other label q prescribe `p≡δ_q mod q²`, a nonsquare mod q avoiding

    −k, −1/k (1≤k≤K),      −4ℓ/a_i, 1/a_i (all i).

Set `V≡−2ℓ/b+q mod q²` for its assigned slot. Exclude also the values of δ_q giving `U²+5ℓ²≡0 mod q` or any other slot zero mod q. These exclusions cost at most two more values for the norm (none when `V=U`, since `4+5b²` is a unit) and one per slot on the other root; slopes on the same root are distinct. There is ample room for each choice. Thus the intended q occurs exactly once in its slot.

The following prescriptions for `s_i` are made in conjunction with the choices of δ and the δ_q's (further exclusions below). Choose the primes in order by Dirichlet and CRT, exceeding the bound in §8.1 and also `100 K ℓ q(i) a_i² ∏_j a_j^J ∏_{j<i}s_j^J`.

* `s_i≡7 mod 16`, `1` at odd primes below ℓ, `−δ+ℓ^{1+[q(i)=ℓ]} mod ℓ³`.
* At the other labels q: if `q=q(i)` use `−δ_q+q mod q²`; otherwise use `2 mod q` (also exclude `δ_q≡−2`).
* At `a_i` use `−1+a_i mod a_i²`, at the other a's and all earlier s's use 1 modulo those primes.

Require `p+f≠0` modulo ℓ and all the q's for `f∈𝔉` other than the singletons. This is possible before choosing the s's. Indeed modulo ℓ, f reduces to `C(−δ)^w`, with `C=m 2^{∑u_i}`, `w=∑v_i`. Modulo q replace δ by δ_q, use `w=∑_{q(i)=q}v_i` and `C=m 2^{∑_{q(i)≠q}v_i}∏a_i^{u_i}`. In each case C is positive and smaller than the prime. The forbidden equation `z+C(−z)^w=0` is an identity only if `w=C=1`, i.e. for a singleton. Also require `p f+1≠0` at these primes for *all* `f∈𝔉` including the singletons: `1+z C(−z)^w` is never identically zero. These two conditions together exclude at most `2L₀(Jn₀+1)` values per prime, leaving nonsquares available.

### 10.2. The required prime polynomials

In addition to p and all `d_i,h_i` require prime values of

    (p+f)/(1+f), (pf+1)/(1+f)   for 0<f≤K, f≡3 mod 4;
    (pf+1)/(4b_f)   for f∈𝔉, f≡3 mod 4, f>K;
    (p+f)/(4b_f)    for the same f except the singletons s_i.    (7)

Here `b_f` is the part of `(1+f)/4` supported on `S₁={primes below ℓ}∪{a_i}` with full multiplicities. Prescribe `p≡1` to sufficiently high prime powers at every prime in `S₁`. Finally prescribe `a_i p+4ℓ≡s_i mod s_i²` at each s. Call the resulting finite set of prescription primes S (including ℓ and all q). At each `r∈S` the prescribed p is a unit, and is a square modulo r except at ℓ and the labels q; at `s_i` this is the symbol calculation in §8.1. Here and below we may lift prescribed residues to arbitrarily high precision without changing their lower digits.

Check that `d_i,h_i` and (7) are integral units at every r in S:

* At the `p≡1` primes r, (7) reduces to 1 or `(1+f)/(4b_f)` modulo r after using sufficiently high precision; these are units by definition of `b_f`. For d, `p+s_i` has exactly three factors 2 and exactly one `a_i`; it avoids the remaining odd primes here by §10.1. For h use `a_i+4ℓ` coprime to all these primes by choice and spacing of the a's.
* At ℓ, `p+s_i` has precisely the required valuation, `1+[q(i)=ℓ]`, and at the other q's its valuation is exactly `[q=q(i)]`. The h numerators and all (7) numerators are units by the exclusions on δ and δ_q.
* At `s_i`, p reduces to `−4ℓ/a_i`. The valuation in h is exactly one for i and zero for other indices by distinctness of the a's. Every `p+f` and `pf+1` with `f∈𝔉` is a unit: reduce f as for c at the end of §9. For the small nonnegative representative c the integers `a_i c−4ℓ` and `a_i−4ℓ c` are nonzero and of absolute value below `s_i`.

### 10.3. Prescribing the unreduced norm and exhausting Q

We can realize these digits with a single irreducible quadratic, not just assume that integral roots equidistribute. Complete the prescriptions for U at primes of S by using 0 at primes other than the labels, ℓ and 5, and 1 at 5. Thus `U²+5ℓ²` is a unit at every prescribed prime. For a common product M of sufficiently high powers of S use Dirichlet to choose an arbitrarily large prime N with

    N ≡ (U²+5ℓ²)/p mod M

in the prescribed digits. Then `N≡1 mod 4` and `1 mod 5`, so `−5` is square mod N. Choose `U_*` with the prescribed residues modulo M and `U_*²≡−5ℓ² mod N`. Use the progression

    U=U_*+NM T,              p=P(T)=(U²+5ℓ²)/N.

This gives integral polynomials for p and all of §10.2 by taking M with sufficient excess precision at the denominators. They are irreducible over ℚ by positivity for real U and degree two. For large T both U and `p−U` are in `(0,p)` and prime to ℓ.

For each of the eight labels `2ℓ+bV` use its eventual sign so it is positive for large T. For `V=U` it is linear, and for `V=p−U` it is irreducible quadratic: as a polynomial of U after multiplying by N the discriminant is

    (bN−4ℓ)²−(16+20b²)ℓ²,

nonsquare for sufficiently large N. Choose the starting point large enough that none vanish. Divide each signed label polynomial by the full S-part of **its starting value**; restrict T to multiples of a sufficiently high product of primes in S so the divided polynomials are integral and units on that progression at all those primes. This keeps all earlier unit conditions.

Apply H to the combined list (including these eight divided polynomials). At S every value is a unit. At every outside prime except N each polynomial retains a nonzero leading coefficient: the slopes, removed factors and denominators have support in S and N. At N the polynomial P is affine with nonzero slope `2U_* M` modulo N before the final progression restriction. The other §10.2 expressions have nonzero slope too. First-root labels are nonzero constants there (otherwise `N| (4+5b²)ℓ²`); second-root labels have nonzero slope. Every outside prime exceeds the sum of degrees, by the choice of ℓ. Thus there is no fixed prime divisor of the product. If two primitive polynomials coincide one may drop the duplicate; primitivity follows from the same local check.

At resulting prime values the only negative prime factor in S of a signed form is its assigned q, or exactly its assigned odd list in the multi-label variant. Indeed the ℓ slot is avoided since `U≡1`, `p−U≡δ−1` modulo ℓ; the other signs follow by reciprocity and `p≡1 mod 8`. The remaining prime factor is positive-character since the whole form has negative character. This proves exhaustion of Q and completes the construction. In particular p is `1 mod 840`, the least nonresidue really is ℓ (all smaller primes are squares), and all instances in (8) use the **same p**.

**Optional control: soluble inputs.** One can ensure a Type II solution at an offset outside the pool. Add to S a prime `G≡3 mod 4` much larger than all the fixed constants (including all of 𝔉), imposing `p≡−4`, `U≡0 mod G`. The new prime is negative but divides none of the labels (on the second root check `2ℓ−4b`); the norm remains a unit. All of §10.2 stays nonzero mod G: the numerators reduce to `s_i−4`, `4(ℓ−a_i)`, `f−4` or `1−4f`. Nothing else changes. Then `x=(p+G)/4` satisfies `G|x+1`, giving the first test at G, and for large p no moving factor can enter G.

**Screens / next pivot.** F1–F4 as in §6; the new simultaneous falsifier uses true negative factors, is prime-only, asymptotic and for the exact 4-offset tests. It establishes no general positive result on the screen primes. B1: prime supply conditional on H, not a search upper bound. B2–6: actual divisors and congruences, no averaging, no assumption of independence, no model of full failure. The construction makes each trial v a small *fraction* of W (`v/W=4ℓ/a<1/(25K)`) but still linear in p. A next test must distinguish other trials, for example by taking the smallest actual v over **all Q** among deficit-2 trials (not merely at a fixed label: §7), or must use a direct offset not assembled as in (8). No amount of pooling alone with the fixed bounds and quantifier order in §8 turns the displayed trials into the missing paid divisor.

## 11. True extrema across Q (R1c)

At every actual `q∈Q`, let `p+s=4qW`, `0<s<p`. Admit *both* short residues, i.e. every `1≤d≤W` satisfying either

    s | 4q d+1      or      s | p²+4q d.

In either arm payment is `d|W²`. Take the minimum d across **all** q and W, retaining ties. This is different from minimizing normalized deficit, which would already need to decide payment. The set is nonempty for large hard p: at `q=ℓ`, take the least positive offset s and `d=(ks−1)/(4ℓ)` where `k=−1/p mod 4ℓ` is least positive. Then `1≤d<s<4ℓ` and `W≥s` eventually by Burgess–Vinogradov.

**Automatic payment through 3.** For either arm `(d/s)=1`, since `(q/s)=(−s/q)=(p/q)=−1` and `s≡3 mod 4`. Moreover `(H/s)=(H/p)` for every `H|W²` by the calculation in §3. Hence if `d=H b` with `H|W²`, `χ(H)=1`, `b∈{2,3}` and `(H,b)=1`, payment follows. Indeed `(b/s)=1`; for 2 this forces `s≡7 mod 8`, hence `2|W`, and for 3 it forces `s≡−1 mod 3`, hence `3|W`. Here `p≡1 mod 24` and `q>7`. In particular a global minimum through 3 pays, without a Type II assumption. These are sufficient small-mark cases, not a way to force such a mark.

**Sharp counterexamples to payment *at* the minimum (point tests, EVIDENCE).** `scripts/z102_rotate_extrema.py` recomputes Q, then compares only the least positive representative in each arm for every W. This suffices for the absolute minimum and **all** its ties. Here `(q,W,s)` is the minimizing row; unpaid means d does not divide `W²`.

|p|d|all minimizers|first direct offset by (6)|
|---|---|---|---|
|9601|4|first arm `(13,185,19)` unpaid|19|
|92401|4|complement `(17,1361,147)` unpaid|11|
|3072001|7|complement `(29,26483,27)` unpaid; **no** payment at 29|15|
|718966609|13|first arm `(137,1311983,75)` and complement `(137,1311998,8295)`, both unpaid|31|

All have `χ(d)=1`. Thus the full tie convention does not save either arm, nor does allowing a switch to an arbitrary row of a minimizing label (3072001). Each input has other payments in Q. In contrast `41018041` has four complementary minimizers at d=4, three paid and one not. None of these checks assumes full failure of Type II.

**The §10 pivot also fails at 41018041.** Over **all** of Q the complete `e=2`, `v≤W` list `(v,q,W,s)` is `(24,71,154458,2848031)` and `(31258,59,234435,14308619)`. Thus the unique smallest v is precisely the §7 obstruction. This uses all terms of the second progression, not just its start. The minimum alone supplies neither an (8) exit at `J=1,K=19` using this one trial nor a different deficit-2 trial in that set, by §7. Not a failure of the construction using both trials together.

```
(ulimit -v 1000000; timeout 60 uv run --offline --no-project python -B scripts/z102_rotate_extrema.py)
```

## 12. Forced payment from individual prime factors, including a full-failure test

The next approach does not pick a near trial first. It fixes a genuine label q, using **every** divisor in a small range of potential complementary values. The test is pointwise. Its supply estimate (§13) is separate and does not settle the pointwise question.

For an odd prime `q∈Q` and `j≥1`, `4qj²<p`, put `m=4qj`. Use three integers, with target residues modulo m:

|integer|target|group G containing all factors and target|
|---|---|---|
|`N=p²+4qj²`|`−p`|kernel of the quadratic character `χ_{−4q}` in `(ℤ/m)×`|
|`A=p+4qj²`|`−1`|`(ℤ/m)×`|
|`B=4qj²p+1`|`−1`|`(ℤ/m)×`|

The character is induced from modulus `4q`. The first line holds because `p²≡−4qj²` modulo each prime factor, all factors are units, and `χ_{−4q}(−p)=−(q/p)=+1`. **This is where using the true negative factors of the primitive forms matters.** A divisor in class in the first row makes an actual one-copy payment at q with `v=j²`: its complement has the same class, so take `s≤√N<p+1`; `s≠p`, `j|W`, and (1) holds. In the other rows such a divisor pays Type II, by `notes/z84/GEOM_LATTICE.md` Thm 1, II.b and II.d with the fixed parameter e=q, respectively. Neither implication is asserted necessary. In particular failure of *all* Type II removes **both** other exits at **every** j. The conversion from N is the square-v specialization of I.d in the same source.

**Pointwise certificate.** At any of the three integers take any list of its distinct prime divisors (or occurrences within multiplicity). For each nontrivial character ψ of the indicated group put

    Z(ψ) = ∏_{r in list} (1+Re ψ(r))/2.

If the row misses, then

    ∑_{ψ≠1} Z(ψ) ≥ 1/(|G|−1).                               (9)

Indeed, the Fourier coefficient of a uniformly random labelled subproduct is `∏(1+ψ(r))/2`, with squared magnitude Z. Zero mass at the target forces the sum of nontrivial magnitudes to be at least one, so use Cauchy. The strict reverse inequality gives an actual divisor, not just subgroup membership. Thus under full Type II failure and no Q payment the three lower bounds hold simultaneously for **every** such q,j, including when keeping only prime factors from a common band. This uses full residue information; no assertion that a large factor count alone guarantees a row. Compare the subset Fourier method of `notes/z81/CAP_ZERO.md` §1. The advantage here is that its obstruction can be estimated jointly on the actual divisor lists.

**A literal payment test.** By Parseval the strict reverse of (9) is equivalent to `( |G|−1 )∑ n_a² < 4^h`, with `n_a` the number of the `2^h` subproducts in each class. For example take `p≡470401 mod 598920`, `p>11`, `χ_p(11)=−1`. This gives `p≡1 mod 840`, `q=ℓ=11`; the progression is reduced with step prime to 11, so the extra character condition is compatible. At `j=1`, the factors `3,5,23,31` divide `p²+44`. Their subproducts mod 44 have counts two at `1,3,5,23,25,27` and one at `9,15,31,37`. Thus `9·28<256`: the true minimum pays even using these four factors alone. This illustrates the criterion, not a purported advance on congruence coverings.

## 13. Supply for the three exact rows (almost all, not pointwise)

**Proposition (PROVED relative to Siegel–Walfisz, PNT, QR and §12 inputs).** Fix positive α,β with `5α+4β<1`. Put `L=log X`, `k=⌊L^α⌋`. Outside

    O_{α,β}(X exp(−c k log L))

exceptional integers in `[X,2X]`, at every hard prime p, **simultaneously for all negative primes `q≤L^β`**, more than half of `1≤j≤k` pass the strict reverse of (9) in **all three rows at once**, using the same band specified below. In particular there are that many distinct actual complementary values `v≤L^{2α}` paying at each such q, not necessarily minimizing v. An averaged result only. It applies to the actual small prime factors in Q, regardless of which primitive root supplied them. No claim about larger labels or about typicality conditional on Type II failure.

*Proof.* Take ε positive so small that `5α+4β+ε<1`. Use only the prime factors r in

    exp(L^ε) < r ≤ z = X^{1/(1000 k log L)}.

Fix q in range, and select `b=⌈k/2⌉` distinct j's and one failing row at each. For large X all parameters fit §12. By (9), their joint indicator on the primes of interest is bounded by the product of `(|G|−1)∑_{ψ≠1}Z(ψ)` over selected rows. Expand it, bounding each nonnegative term by summation over **all integers** P in the interval, without the character condition on P. For this enlargement extend the products by using the polynomial values at P and keeping just the primes in the band; at N, all such prime factors are in the kernel even for nonprime P, since the leading root equation still holds. The total prefactor times number of terms is at most `(4L^{α+β})^{2b}`.

Fix one character per selected row. At each r the forbidden roots modulo r of the selected polynomials are disjoint: the polynomials `P²+4qj²`, `P+4qj²`, `4qj²P+1` are pairwise coprime over ℚ for the chosen indices and their nonzero resultants are `L^{O(1)}`. On roots of a row attach deletion probability `w_i(r)=(1−Re ψ_i(r))/2`, and zero elsewhere. For N there are two roots at each split prime and none otherwise (use zero weight outside the group). The linear rows have one each. The product of Z's on P is exactly the product of survival weights at these primes. Write `a_r=∑_i ν_i(r) w_i(r)/r`, where ν counts roots. Uniformly,

    ∑_r a_r = (b/2)(1−α−ε+o(1)) log L.                      (10)

Indeed each row has mean deletion weight 1/2 over unit classes by character orthogonality: for N the kernel has index two, offset by the two roots. Use Siegel–Walfisz and partial summation for each class, since `m≤4L^{α+β}` is at most a fixed power of the logarithm of the lower endpoint. Taking the error exponent sufficiently large absorbs summation over classes. The reciprocal-prime mass is `log log z−ε log L+o(1)`.

For clarity, no stochastic independence across rows or across r on the interval is assumed. Use Bonferroni through an even `D=2⌈50k log L⌉` on the survival product (pointwise, by interpreting the weights as independent auxiliary coin probabilities). For every term with h primes, CRT counts its sum as the interval length times the product of the `a_r`, with error `O((2b)^h)` by counting individual residue choices. Total error `≪(D+1)(2bz)^D≪X^{1/4}` for large X. For the main terms Bonferroni differs from the full product by at most `(∑ a_r)^{D+1}/(D+1)!`, less than `exp(−100k log L)` by (10). The full product is at most `exp(−∑ a_r)`. Thus, even allowing `L^β` choices of q and at most `4^k` choices of failures, the log cost per selected row from the prefactor is at most `(2α+2β+o(1))log L`, strictly below `(1−α−ε)log L/2`. This proves the proposition.

**Consequences for the actual minimum.** With `α=β<1/9`, the least nonresidue lies in range apart from `O(X exp(−c L^β/log L))` further primes: use all square-unit constraints modulo odd primes up to `L^β`, whose product is `X^{o(1)}`, then CRT and PNT. Thus the least *paid* short value across Q is at most `L^{2β}` outside the combined sets. **The first value itself.** For every fixed `0<δ<1/2`, among hard primes in the interval, except for `O_δ(X/L^{3/2−δ})`, the actual minimum is 1 and the complementary trial `v=1` pays at ℓ. More generally, fix a nonempty finite set D of distinct positive integers, `b=|D|`. Except for `O_{D,δ}(X/L^{1+b/2−δ})` primes, every hard p with `χ_p(d)=1` for all `d∈D` pays at ℓ with `v∈D`. In particular `D={1,2,3}` has no extra condition and gives `5/2−δ`. These claims concern one-copy payments, not a global exceptional-set improvement for ES.

Indeed take one N-type test for each `p²+4qd`, with modulus `4qd` and kernel of `χ_{−4qd}`. This character is nontrivial (negative discriminant), and `−p` is in its kernel by `χ_p(qd)=−1`. A divisor in class again gives `s<p` and now `d|W`, so `v=d` pays. Use q through `L^γ`, `γ=δ/(10(b+1))`, using the CRT tail above for ℓ. In the proof of (10) put `k=b` fixed, `ε=γ`, and **also delete the zero residue at each r with probability 1**, since the original inputs p are primes greater than z. This root is disjoint from all others. The sum in (10) becomes `(1+b/2)(1−γ+o(1))log L`, and use `2b+1` in the CRT error in place of `2b`. The prefactor and q choices together cost `O_D(L^{(2b+1)γ})`, so the claimed exponent follows. This argument bounds the exceptional primes by a sum over integers with the added prime sieve, not a claim that the exceptional fraction among integers equals that among primes.

**Missing step / screens.** The pointwise implication (9) does not show that one list has enough spread at a prescribed prime. Even (10) is an average over potential factors before checking the particular polynomial values, and the CRT bound explicitly averages over P. No inference from these estimates at a fixed failure. F1: on square units the first target is outside the kernel; F2: the tied modulus and decoder use exactly `4qj`, not a numerator-uniform conversion; F3: no extension to composite zeros; F4: 9601 itself is a star zero and has the displayed paid row. No claim for a restricted Type II line on the other screens (see §6).

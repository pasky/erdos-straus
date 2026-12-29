# LAST — leaving the last two: reuse of a divisor of p+16

## §0

Result (§§1–4): Take Mordell-class primes `X<p≤2X` with no `7 mod 8` divisor of `p+16` (condition (1)). For fixed `0<ε<.01`, outside `O_ε(X^{1−δ})` primes for some `δ>0`, every paid label r on the three faces of §1 has `(r,p+16)≤X^ε` on direct and static, `≤X^(.70+ε)` on inverse. This omits p-free denominators `≥p/2`, in particular the larger p-free denominator in Type I. Inverse labels retaining a large divisor with a tiny new cofactor are confined to (9).

Result (§§5–7): For **each fixed M,H**, a constructed family of `≫X/(log X)^d` primes per sufficiently large dyad (`d=2+2|𝒥|` in §5) has `p≡1 mod M` and `p+16=17qB`. Every divisor `m≡3 mod 4` gives exact direct minimum two, yet no `r=m z≡3 mod 4` with `z≤H` pays on any of the three faces. Sharing even one prime of B excludes arbitrary direct and static labels and inverse labels with `r/(r,p+16)≤X^θ`. The family depends on H, including `β(H),θ(H)` and the selected least nonresidue `q=q(M,H)`; no single family for all H. An independent payment is planted.

Result (§§8–10): Vertices are the unordered denominator triples (10) of direct lifts `0<k<p`, both types, debt `h≤U`, with edges for an exactly equal denominator, integral or not. Under (1), outside `O_ε(X^{1−δ})` primes, simultaneously for every split `p+16=nz`, `n,z≡3 mod 4`, `min(n,z)>X^ε`, and every `8≤U≤X^{ε/100}`, the launch at `k=z` lies in a component of **exactly three triples**. Their direct levels `z,z+16,z+16(n+2)` have unrestricted minima 2, 4, 8 respectively. None of their four integral denominators admits any ES completion.

Label: §§1–4 and the component theorem PROVED relative to the divisor bound, the coprime two-divisor criterion ([SCARCITY](../z128/SCARCITY.md) §1, [SMALL](../z131/SMALL.md) §1), and for §3 the quadratic-order norm counts specified there. [CHARGE](../z129/CHARGE.md) §1 supplies the lift convention and §1 debt statement (not needed for (2)). §§5–7 and §10 nonvacuity PROVED at careful-sketch level for the sieve and deletions, relative to (2), (9), [UNLOCK](../z131/UNLOCK.md) §§1–4 (including its CHARGE and SMALL inputs), Dirichlet, reciprocity, fixed-progression PNT and Mertens, Bombieri–Vinogradov, the fundamental lemma and the semilinear sieve.

Scope: Absolute exceptional counts, not assertions at a prescribed prime. §10 supplies `≫X/(log X)^d` soluble inputs with a qualifying split, not a typicality result. No obstruction to moves outside the graph (§8), no result on the global debt minimum or ES exceptional set. No priority claim or effective onset. The asymptotics are numerically vacuous at accessible scales: already `U≥8` needs `X≥8^{100/ε}`, and in §5 `Y>n≥4a` with a divisible by all odd primes through `1000q(H+1)`.

Review: Internal cross-lab Claude Opus, all ACCEPT-WITH-FIXES. Review links give the exact finite ranges and exclusions; the checks are not asymptotic tests. Subsequent edits not separately audited.

* At `b8edad98c`, [A](../../data/z132/xreview/REVIEW_LAST_OPUS.md) `13ed57108` and [B](../../data/z132/xreview/REVIEW_LAST_OPUSB.md) `21ecaab0a`: §§1–4 by hand, A excluding CHARGE's debt statement. A replayed bounded faces at 386 Mordell primes below 150,000; B enumerated solutions at all 273 Mordell primes through 100,000, including face checks under (1).
* At `dd02ffa60`, [C](../../data/z132/xreview/REVIEW_LAST_OPUSC.md) `c105cdb63` and [D](../../data/z132/xreview/REVIEW_LAST_OPUSD.md) `88843fe05`: §§5–7 by hand, §6 at sieve bookkeeping level; C also checked §§3–4 bounds and replayed randomized §§2–5 identities, D checked §§1–4, symbolic §3 identities, bounded faces below 2,600 and §5 recurrence. No reproof of the sieve or upstream inputs.
* At `036f59453`, [E](../../data/z132/xreview/REVIEW_LAST_OPUSE.md) `0edd45037`, [F](../../data/z132/xreview/REVIEW_LAST_OPUSF.md) `5f471ed50`, [G](../../data/z132/xreview/REVIEW_LAST_OPUSG.md) `0cba2f287`: §§8–10 by hand, nonvacuity at exponent level only, not §§1–7 beyond checks of the static interface. E tested the rows and shared slots, including six small full components; F tested the graph at eight primes and 420 splits at 140 larger primes; G tested the slots, small and random splits and an out-of-range rational-slot exception (§10). No audit of priority.

Triage: BARRIER-SCOPED (§§1–4, §§8–10); METHOD-CX (§§5–7). Merge with UNLOCK's off-level recycling line.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No `3 mod 4` prime factor of an odd square plus 16, since such a prime cannot divide 4. The launch in §1 fails.|
|F2 numerator eight|At `r≡7 mod 8`, `x=(p+r)/4` is even; §1 uses this factor of two to pay root 2 for **4/p**. It does not show all three denominators can be halved for 8/p. No prediction at 131,241.|
|F3 composites|p prime in the denominator dictionary; no positive claim for 4545.|
|F4 restricted|Faces of arbitrary solutions, no universal claim on ★, López or `II₁` at 409,2521,3361.|

The algebra keeps p fixed, also near squares. The upper counts then **vary** p: they exclude a universal strategy only when combined with a sufficiently large supply of inputs with the specified launch. As in [UNLOCK](../z131/UNLOCK.md), an ES solution elsewhere need not reflect any factor of this launch. No divisor class is inferred just from the quadratic character.

## 1. Statement

Take p in the six Mordell classes. At a divisor `r≡3 mod 4` of `p+16`, set `x=(p+r)/4`. Both r and its complement are direct (`<p`), and the lift at direct r of Type II with coefficient 1 and root 2 has debt `2/(2,x)` ([CHARGE](../z129/CHARGE.md) §1). A `7 mod 8` divisor thus pays ES. More explicitly write `x=2b`; then `r|b+2` by `r|p+16` and `4x≡p`, so `c=(b+2)/r` gives denominators `x,2pc,bpc`.

Assume henceforth

    p+16 has no divisor 7 modulo 8.                                   (1)

At each such divisor the **displayed** lift `G=1,u=2` has debt two since x is odd, not necessarily minimum debt. For example at `p=8761`, `r=131` the triple `(2223,148694,901874862)` pays directly ([B §C2](../../data/z132/xreview/REVIEW_LAST_OPUSB.md)). We test **changing both old denominators**, retaining just a common divisor with the product of the two launch labels. As in [JOIN](../z131/JOIN.md) §3, a positive odd `r≡3 mod 4` is called paid on one of the following faces if the indicated integer occurs in **some** ES solution (any order):

    direct   (p+r)/4, r<p;   static   p(r+1)/4, p∤r;   inverse   p(pr+1)/4.

For static and inverse there is no size restriction on r. We separate out `p|r` on the static face since it is the **inverse** face with label `r/p` and the same common divisor. For each fixed `0<ε<.01`, except at `O_ε(X^{1−δ})` primes satisfying (1) in `X<p≤2X` with some `δ=δ(ε)>0`, every paid r satisfies

    (r,p+16) ≤ X^ε                 direct or static,
    (r,p+16) ≤ X^(.70+ε)           inverse.                          (2)

Counts below allow `X^{o(1)}` losses for divisors, dyad partitions, logarithms and square roots of units modulo odd integers of polynomial size (at most two roots per prime power). The primes eliminated in these bounds need not be insoluble; in fact a paid label expressly requires solubility.

## 2. Direct and static changes

Write `g=(r,p+16)`, suppose `g>X^ε`. At a direct payment, `x=G a b` with either `r|a+b` or `r|b+p a`, by [SCARCITY](../z128/SCARCITY.md) §1. In either case `p=4Gab−r` and `Gab≡−4 mod g`. In the first case

    g|G a²−4,      g|G b²−4,       a+b≡0 mod g;

in the second

    g|4G a²+1,     g|G b²+64,      b−16a≡0 mod g.

In the second case `r|4Ga²+1`, since `b+pa≡b(1+4Ga²) mod r` and `(r,b)=1` by `(r,x)=1`. In the first case `G a²=4` would give `p+16=r(4G a j−1)` with `j=(a+b)/r` and `2|G a`; this contradicts (1). Likewise for b. In the second case `b=16a` gives `p+16=16(4G a²+1)−r`, and `r|4G a²+1` by the original congruence, again contradicting (1). Hence `a+b≥g` or `|b−16a|≥g`, so at least one of a,b exceeds `X^{ε/2}`. Fix G and the other variable, choose g by the nonzero divisibility above, then the large variable in its class. Finally r has only divisor-many choices since it divides `a+b` or `4G a²+1`. Summing the progression counts on dyads of product `≪X` gives `O(X^{1−ε/2+o(1)})`.

At a static payment write

    r=4Ga c−1,   rb=pc+a,   k=4Gab−p,   kc=a+b.

Indeed splitting `r/[p(r+1)/4]` requires coprime `u,v` with `uv|p(r+1)/4`, `r|u+v` by [SMALL](../z131/SMALL.md) §1. Without p in the product, `u+v≤uv+1≤(r+5)/4<r`. Thus take `u=pc,v=a` up to order, giving `ac|(r+1)/4, r|pc+a`. The identities imply `0<k≤a+b≤ab+1`, so `Gab≪X` (since `4Gab=p+k`). We have

    g|a−16c,       g|G a²−4,       g|64G c²−1.

Here `a=16c` forces `r|p+16` since `(r,c)=1` and then `r≡7 mod 8`. Also `G a²=4` gives `rk=p+16` with `2|Ga`, impossible.

* For `a≤b`, the dyadic product `G a c k≪X`. Either a or c exceeds `X^{ε/2}`. The other and G fix divisor-many g, then take the large variable in its class and k arbitrarily. This costs `O(X^{1−ε/2+o(1)})`.
* For `a>b` use `G b c k≪X` and `g|(k−16)c−b`, nonzero. Thus at least one of `k,c,b` exceeds `X^{ε/3}`. When b or k does, fix the other three variables, with `g|64G c²−1` and `(c,g)=1`, and count in a single class. For large c fix `G,b,k`; then `g|(k−16)²−64G b²`, nonzero by oddness of k. Use `64G c²≡1 mod g` for c. This costs `O(X^{1−ε/3+o(1)})`.

The parameters recover p in each case. This proves the first line of (2).

## 3. Inverse changes

If `p(pr+1)/4` occurs, the remaining two reciprocals sum to `4r/(pr+1)=r/Y`, where `Y=(pr+1)/4` and `(Y,r)=1`. Thus `4Gab=pr+1, a+b=tr` for some positive integers `G,a,b,t` by the two-divisor criterion. Conversely these equations suffice. Order `a≤b`; write

    k=(4G a²+1)/r=4Gat−p,    g=(r,p+16),     r=g l,    p+16=g s.

Then `1≤k≤p+2/r` by `a≤b`, `k≡3 mod 4`, `Gat≍X`, `kr=4G a²+1`, and `a` is a unit modulo `kr`. Put

    e=((k−16)a+t)/g=k l t−s a.                                     (3)

Here `e≠0`: otherwise `t=(16−k)a` forces `k<16`, so `p+16=(16−k)(4G a²+1)=(16−k)kr`, and `(16−k)k≡7 mod 8`. More generally

    z²−16z+s/l=0      has no rational root.                         (4)

Indeed the roots would be in `(0,16)`; writing one as `u/v` in lowest terms gives `s v²=l u(16v−u)`. As the product is prime to v, it divides s, so u is odd and this is a `7 mod 8` divisor of `p+16`.

We count on dyads `a≍A, r≍R, g≍D, t≍T`. All parameters have polynomial size. The following three bounds hold, with `X^{o(1)}` losses:

    X/D + X/T,       X/D + X²/R,       X/D + R A T.                  (5)

For the first fix `G,a`; then `r|4G a²+1`, k is fixed, and each `g|r` fixes t modulo g from `4Gat≡k−16`. For the second fix `G,t,k`; then `g|(k−16)²+4G t²` by `g|4G a²+1` and the preceding congruence. Count a by `4G a²≡−1 mod kg`, valid even when `(k,g)>1` since `kg|kr`. Here `k≪XA/(RT)`; for the main term sum `A/(kD)` over k and the `O(X/A)` pairs `G,t`. Finally for the third fix `r,a,t`; for each `g|r`, `b=tr−a` and

    4Gab≡1−16r mod rg

fix G modulo `rg` (both a and b are units). This proves (5).

We give two inverse counts at small t. Fix `s,l,t,G`, put `J=G t² l−s`. Then

    G(a−b)²=J l g²+16 l g−1.                                        (6)

At `D>X^.1`, J cannot be negative. For `J>0`,

    [l(Jg+8)]²−lGJ(a−b)²=l(64l+J).

There are `X^{o(1)}` choices per fixed tuple. If `lGJ` is a square, the left side factors over the integers and the right side is nonzero. Otherwise use the real quadratic maximal order: the element with these two coordinates has polynomially bounded nonzero norm and both embeddings polynomially bounded, so there are at most divisor-many ideals (at most two prime ideals per rational prime), and `O(log X)` generators per ideal in range by the absolute golden-ratio lower bound for a real quadratic unit above one. The pair determines g and p. For `J=0`, s fixes `G,t,l` up to divisor-many options and `|a−b|≪√R` determines g. Thus (6) costs at most

    X^{o(1)} [ X² R/(D² A) + (X/D) √R ].                            (7)

The second count shortens (3) once more. Put

    f=(e²−16lt e+s l t²)/a.

This is an integer: `e≡klt mod a`, `ge≡t mod a`, `gs≡16−k mod a`, so `g(st+(k−16)e)≡0 mod a`, and `(g,a)=1` permits cancelling g. Moreover

    f=4Glt² e−s(2e+sa)+16slt,       e | f²−16slt f+s³lt².

The equality follows by substituting (3) and `gs+k−16=4Gat`; for divisibility multiply `f+s²a−16slt≡0 mod e` by f. Both f and the last dividend are nonzero by (4), applied to `e/(lt)` and `f/(slt)` respectively. Thus fixed `s,l,t,f` allow only divisor-many e, then recover a, k, g and p by (3). Since

    |e| ≪ X A²/(R T D) + (A+T)/D,
    |f| ≪ (|e|²+(R/D)T |e|+(X R/D²)T²)/A,

the cost, when `T≤X^η, R≤X^(1+η)`, is

    ≪ X^{6η+o(1)} [ X³ A³/(R D⁴) + X² R²/(A D⁴) ].                  (8)

Indeed `|e|≪ X^(1+2η) A²/(RD)` since `A≥1`; use `2uv≤u²+v²` on the mixed term, then sum over `≪X R T/D²` triples.

**Conclusion.** Let `η=ε/100` and `D≥X^(.70+ε)/2`. By (5) discard `T>X^η` or `R>X^(1+η)` with power savings. If `A> X^(1+η) R/D²`, (7) saves a power. Otherwise (8)'s first term is at most `X^{6+9η+o(1)} R²/D¹⁰`, hence `≤X^{1−10ε+11η+o(1)}`. For the second term use the following additional elementary bound: fix `a,k,t`, take `g|(k−16)a+t`, and determine G modulo `kg` by `kg|4Ga²+1`. This costs

    X^{o(1)} (X/D + X A²/R)

by `k≪XA/(RT)` and the harmonic sum over k. Thus one may assume `A≥√R X^(−η)`. The second term of (8) is now at most `X^{2+7η+o(1)} R^(3/2)/D⁴ ≪ X^{.70+8.5η−4ε+o(1)}`. This proves (2). The `.70` comes only from balancing `X⁶R²/D¹⁰` against X near `R=X` in the first term, not a sharpness claim. ∎

## 4. A very small new cofactor

Let `0<θ<.01`. Except at `O_θ(X^{1−δ′})` primes satisfying (1), any paid inverse label with `g>X^θ` and `l=r/g≤X^θ` has

    X^(.5−4θ) ≤ r ≤ X^(.5+4θ).                                      (9)

Indeed discard `T>X^θ` and `R>X^(1+θ)` by (5); below the interval use `a≤tr` and the third bound of (5). Above the interval, (7)'s degenerate term saves a power since `D≫R/X^θ`. For `A>X^(1+θ)R/D²` use (7). Otherwise fix `s,l,t,a`; then

    b | s a²−16lta+l t²

by multiplying `pr+1=slg²−16gl+1` by `lt²` and using `glt≡a mod b`. The dividend is nonzero by (4) at `z=t/a`. Each b fixes r. This costs `≪ X^{o(1)} X R T A/D² ≪ X^{2+6θ+o(1)}/R²`, saving a power. ∎

In particular at labels `r|p+16`, `r>X^θ`, the third (inverse) face left untreated by UNLOCK is already confined to a narrow strip. We now arrange for this strip to contain no possible old factor. Nothing here guarantees any payment at a prescribed prime.

## 5. All launch divisors, all three roles, and genuinely changed levels

**Theorem.** Fix any positive integers M and H. There are constants `β>θ>0`, an arbitrarily large fixed prime `q≡3 mod 8`, and `≫X/(log X)^d` primes `X<p≤2X`, for all sufficiently large X, with these properties (`d=2+2|𝒥|`, `𝒥={1≤j≤17H : j≡1 mod 4}`):

* `p≡1 mod lcm(M,840)`, q is the least nonresidue, `p+16=17q B`, and all primes of B exceed `X^β`. Condition (1) holds.
* Every `m≡3 mod 4` dividing `p+16` has minimum direct debt **two**, over both types, all lifts and all credits at m. **No** label `r=m z≡3 mod 4`, `1≤z≤H`, pays on any of the three faces of §1. All these r really are `<p`: the complement `(p+16)/m` is `3 mod 4`, hence at least `q>2H` since every prime of B exceeds q eventually.
* For any r sharing **even one prime of B**, neither direct nor static can pay, and inverse cannot pay if `r/(r,p+16)≤X^θ`. No size restriction on added factors in the first two roles, apart from the face conventions of §1. In particular for m divisible by a prime of B the preceding multiplier exclusion holds through `X^θ`.
* One can keep UNLOCK §2's prescribed payment at any fixed positive even depth and arbitrarily large selected odd parameter: it changes the direct level at another exact two, retaining its complementary denominator with label coprime to `p+16`.

The improvement over UNLOCK §§2–4 is the inverse test, **multiples**, and the unrestricted cofactor exclusion on the first two faces for large common factors. For exactness of the minima, use just the direct exclusion at `z=1` in the second bullet: debt one would pay by CHARGE §1, and §1's lift `G=1,u=2` has debt two since x is odd.

**Preparation.** Enlarge M by the factors in UNLOCK §2 (`840·17²·27`), all odd primes `≤1000(H+1)` and a power of 2 greater than `1000(H+1)`. Take `q≡1` modulo the odd part, `q≡3` modulo this power of 2, larger than M and sufficiently large in terms of H. The lower bound needed on q in §7 will not depend on the progression built after choosing q. Choose by Dirichlet. For `j∈𝒥` set

    D_j = oddpart(j+1) · 2^{v₂(3j+1)},
    F_j=(p+qj)/D_j,     I_j=(p q j+1)/D_j.

Here `4|D_j`, `D_j≪(H+1)²`. In particular `D₁=4`, `D₁₇=36`.

As in UNLOCK §2 choose the plant `n=4UL−1` from its (1), at the stated depth. Require n coprime to every prime through `1000q(H+1)` and every prime dividing M. In addition require `16U²` different from `16, qj, 1/(qj)` at every prime dividing n for every `j∈𝒥`. Indeed at such a prime `16U²=w` forces `a=w²/4` by `4UL=1, 4U²=a L²` there. View n as the integer polynomial in a of UNLOCK (1). The rationals `n(w²/4)` are nonzero: for `w≥16` they are positive, while at `w=1/(qj)` the denominator of the proposed root has an odd factor q and the leading coefficient of n is a power of two by the recurrence. Make a divisible by all odd prime factors of the numerators of these rationals and by the primes in the preceding coprimality requirement **except 2**. This works since `n(0)=−1`; take a arbitrarily large and odd.

Take fixed `Y>n+M+(17Hq+16)²`, and a reduced progression modulo W supported on exactly the primes through Y, with

    p≡1 mod M,    p≡−16 mod q,    p≡−16U² mod n.

Choose the lift at q with `q∥p+16`. At odd primes of M, `q≡1` and `p≡1` give `p+16≡17` and `p+qj, p q j+1≡1+j`; impose sufficiently high powers in M **before** choosing q to get exact valuations. Thus `17∥p+16` and all `F_j,I_j` are units there. The dyadic choices give exact valuations at 2. At q the forms are units after division; at n use the additional conditions above. At all remaining primes through Y avoid

    0, −16, −qj, −1/(qj)    (j∈𝒥)

and take p a nonzero square at every such prime below q. There is room by the initial prime cutoff, and W includes all required powers (including M, n, `q²`, `17q` and every `D_j` as divisors). This gives q as least nonresidue by reciprocity. We have made all d forms `p,B,F_j,I_j` integral with no prime factors through Y and distinct roots above Y; `B≡3 mod 8`. The prescriptions `p≡−16U² mod n`, `(p+16,n)=1` and `p≡1 mod 840` give the last bullet for sufficiently large p by the very last paragraph of the proof in UNLOCK §4, independently of the rest of the sieve.

## 6. Size and the missing strip

Here are the changes to UNLOCK §3. The choice order matters. Given M,H, first fix a sufficiently small upper-sieve exponent `η=η(H)>0`, then `0<δ₀<.01` sufficiently small compared with `η²`, `β=δ₀²`, and θ sufficiently small compared with `β^{5/2}√δ₀` (in particular `θ<β/10`). Only then choose q, the plant, Y and W, and finally let X grow. The sieve parameter δ₀ is distinct from the power-saving exponents in §§1–4. Here H bounds the multipliers, not the logarithm in UNLOCK; write `L₀=log X` and put

    𝒱=(X/W)(log Y/L₀)^d β^{−(d−1)+1/2}.

For fixed preparation and sufficiently large X there are `≫_H √δ₀ 𝒱` primes with all the other `d−1` forms `X^β`-rough and B supported on primes `1,3 mod 8`. Indeed sieve on primes with `d−1` forbidden classes above Y through `X^β`, then just one (`−16`) at primes `5,7 mod 8` through `X^(.5−δ₀)` above that. Mertens gives the displayed normalization, the second range costing order `√β`. Use the same lower product inequality, levels `X^{δ₀/4}` and `X^(.5−δ₀/2)` as in UNLOCK: the small-prime relative error `O_H(exp(−c_H/δ₀))` is absorbed by the semilinear lower coefficient `≫√δ₀`; the combined modulus `≤W X^(.5−δ₀/4)` permits Bombieri–Vinogradov with fixed divisor weights by Cauchy. All constants here may depend on H but not q or the subsequent choices, once X is sufficiently large.

A remaining pair of inert factors gives `B=m₀ r₁ r₂`, `r_i>X^(.5−δ₀)` prime and `m₀≪X^{2δ₀}` rough and split, since B has positive `−2` character. Fix `m₀,r₁` and count `r₂` in its one class modulo `W/(17q)` by the upper fundamental lemma as in UNLOCK §3. Sieve `r₂,p` through `X^η` and the `d−2` forms `F_j,I_j` through `X^β`, above Y in each case. The length is `≫_W X^(.5−δ₀)` whenever relevant. At level `X^.2` this costs

    ≪_H X/(W m₀ r₁) (log Y/L₀)^d η^{−2} β^{−(d−2)} ∏_{l|m₀ r₁ prime}(1+O_H(1/l));

the extra product allows discarding those primes. The `r₁` reciprocal sum is `O(δ₀)`; the weighted m₀ sum is `O_H(√(δ₀/β))` by Mertens starting at `X^β`. Thus the tail costs `O_H(η^{−2} δ₀^{3/2} 𝒱)`, absorbed for δ₀ sufficiently small at fixed η.

In addition exclude every p for which B has a divisor u in

    X^(.5−6θ) ≤ u ≤ X^(.5+6θ),    0<θ<β/10.

The cost is `O_{H,β}(θ 𝒱)`. Indeed u must be `X^β`-rough. For each such u the extra progression `p≡−16 mod u` leaves length `≍X/(W u)`. Sieve the d forms through `X^β` above Y with the upper fundamental lemma at level `X^.2`; none of the new primes divides u. This costs `≪_{H,β}(X/(W u))(log Y/L₀)^d`. The reciprocal sum of the possible u is `O_β(θ)` since on each dyad of this strip the rough count is `≪_β U/log X` at scale U by the same upper sieve on integers. Take θ sufficiently small. A divisor g of `p+16` in `[X^(.5−5θ),X^(.5+5θ)]` would produce just such a u by removing the factors of `17q`, impossible for large X.

Each remaining prime satisfies (1). Discard the power-small exceptional sets of (2) with `ε=θ` and (9). For any label r sharing a prime of B, `g>X^β`; direct and static are excluded, and inverse with `r/g≤X^θ` would require g in the deleted interval. This proves the third bullet. The restrictions on m still to be checked concern only `m=q,17q` since `17≡1 mod 4`.

## 7. Small markers, even on multiples

Take `r=q j`, `j∈𝒥`. This contains all remaining required labels. The static face is impossible at large q: with §2's parameters, `q|a−16c` and `Gac=(r+1)/4`. Equality `a=16c` contradicts (1). Otherwise `max(a,c)≥q/16`, so G times the smaller is bounded in terms of H. But q then divides one of the nonzero bounded dividends `G a²−4`, `64G c²−1` of §2.

On the direct or inverse face write `Gab=D_j Z/4`, `Z=F_j,I_j` respectively. The ratio `b/a` is `−1` or 16 modulo q on the direct face, `−1` on the inverse face. Z has boundedly many prime factors with multiplicity (at most `2/β` eventually); assign these to the three slots and distribute `D_j/4` as well. If all large factors are in one slot, we have two bounded slots. For direct this is impossible at large q using §2's nonzero relations in those two slots, now modulo q. For inverse the corresponding nonzero dividends are `a+b, 4G a²+1, 4G b²+1` since `4Gab≡1 mod q`.

Otherwise call a largest occurrence P and take a prime occurrence P′ assigned to a different slot, treating them as independent even at repetitions. After fixing all other occurrences, `PP′` is fixed and nonzero modulo q by the product condition. The distinct exponents among `−1,0,1` in the ratio thus give at most two nonzero classes for P′ per target. By fixed-AP PNT their reciprocal sum over `X^β<P′≤X²` is `O_β(1/q)` for X sufficiently large in terms of q. Each other occurrence except P costs `O_β(1)` in reciprocal weight.

Indeed with `J=Z/P` fixed, write `C p+E=D_j J P` where `(C,E)=(1,qj)` or `(qj,1)`. P lies in one progression modulo `CW/D_j` since `(J,CW)=1`. Its length is comparable to `X/(W J)` and `≫_{W,q,H}X^β` when relevant; the factor C in the modulus cancels the larger length in the inverse case. Sieve P and the other `d−1` forms through `X^{β/1000}` above Y at level `X^{β/2}` (decrease the cutoff exponent further in terms of H if needed). The roots are distinct: this is a linear change with invertible slope there, since J is rough, and P takes the role of Z. This gives `≪_{H,β}(X/(W J))(log Y/L₀)^d`. The reciprocal estimates and bounded assignments give `O_{H,β}(𝒱/q)` after summing, also over j. Thus taking q sufficiently large leaves the asserted number of primes. ∎

**Limitation.** The planted exit is not deduced from the launch. We have no general exclusion for multiples `qz,17qz` beyond `z=H`, for labels with `g=(r,p+16)≤X^θ` (including the planted static label), or for inverse labels sharing a prime of B with `r/g>X^θ` and `X^β<g≤X^(.70+θ)`. Even if neither old denominator survives, the stated bounded multiples are excluded, but a different last two is still possible. No decrease follows at a prescribed p.

## 8. Three levels in the direct, bounded-debt graph

Use all direct lifts in CHARGE §1, **both** types, with no restriction on credit or coefficient. Write `α=1` for II or `α=p` for I, and use

    0<k<p,   x=(p+k)/4=G a b,   k c=b+α h²a,   (h,b)=1.

Indeed `u=ah`, `a=(u,x/G)` and multiplication by b gives this version of `k|p/α+4Gu²` (all factors of x are units at k). The identity is

    4/p = 1/x + 1/(p G a c) + h²/((p/α)G b c).                     (10)

The third denominator in (10) is the rational number `(p/α)G b c/h²`. For a bound U, vertices are the unordered triples of denominators admitting such a lift with `0<k<p` and `h≤U`, merging identical triples. Two distinct vertices are adjacent exactly when they share **any one** denominator as a rational number, not just a factor. We bound the reduced root h after cancelling the paid divisor, not the raw root u or the remainder cost in [REMDESC](../z116/REMDESC.md) §§11–13. There is no sorting or compactness requirement on u. By contrast [RAW](../z112/RAW.md) §§1–5 connects its p-unit Type II labels by moves retaining x or Y, with neither our debt bound nor our restriction to direct levels on the path. We do not infer connectivity just by lifting the debt bound at `k<p`.

**Theorem.** Fix `0<ε<.01`, `ρ=ε/100`, `U=X^ρ`. Take X sufficiently large in terms of ε, in particular `U≥8`. Except at `O_ε(X^{1−δ})` Mordell-class primes satisfying (1) in `X<p≤2X` for some `δ>0`, the following holds simultaneously for **every**

    n z=p+16,     n,z≡3 mod 4,     min(n,z)>X^ε.

Put `C=(n+1)/4`, `Z=z+16`, `x₀=(p+z)/4=C z−4`. There is a whole component consisting of the following three triples. The table gives **all** lifts at their direct k through U, all Type II. Parameters `v,w` are positive integers.

    k                x       pGac    third denominator   h     (G,a,b,c)
    z                x₀      pC      p x₀ C /4           2     (1,1,x₀,C)
    z+16             C z     pC      p C z /16           4     (C/v²,v,z v,v), v²|C
    z+16(n+2)        C Z     pC      p Z /64             8w    (w²,C/w²,Z,1), w²|C, 8w≤U.

In particular the unrestricted direct minima at these three levels are exactly **2, 4, 8**, respectively: every cheaper lift would already be below U. None of the three integral direct denominators or the common `pC` admits **any** ES completion. One can change k twice to visit all three triples, but further steps retaining a denominator stay among the same three. The component is a clique, not a directed descent. It persists for every smaller cap down to 8, since all three vertices remain and no edges can be added. Escaping it requires exceeding the cap, leaving the direct shape (10), or releasing all three denominators.

**The common slot; no averaging.** Both n and z are `3 mod 8` by (1). Thus C, Z and `x₀` are odd. Also `(C,Z)=1`: `k=Z+64C, x=C Z` gives `4x−k=p`, and both factors are smaller than p. The largest k is below p since `(n−1)(z−16)>64` for large X. The entries verify (10) by substitution; the choices `v=w=1` always work. Varying v or w does not change the respective triple, and `x₀<Cz<CZ` distinguishes the three. All third denominators are nonintegral.

Suppose a lift has `Gac=C`. In Type I, `k c=b+p a h²` gives `b(4Gac−1)=p(c+a h²)`. Since `b≤x<p`, this forces `p|4Gac−1=n`, impossible as `0<n<p`. In Type II, `n b=p c+h² a`, so

    n|h²a−16c,       n|G a²h²−4,       n|64G c²−h².                (11)

Also `(h,c)=1` by `k c=b+h² a`. If the first dividend vanishes, a and c odd force `4|h`, and `h²|16` since `(h,c)=1`. Then `h=4,a=c`, giving row two. Otherwise `max(a,c)≥n/(16+h²)`. Thus G times the smaller factor is `O(U²)`. The respective second or third dividend in (11) has size `O(U^6)<n`, so vanishes. The second gives `G=a=1,h=2` by oddness, hence row one. The third gives `G=w²,c=1,h=8w` by `(h,c)=1`, hence row three. No squarefreeness of G is needed.

## 9. Locking both new direct denominators

We rule out all other cheap lifts at each of the three k. All counts over p here are absolute `O(X^{1−δ})` with constants depending on ε. Each k in a row is odd, and `h` in a proposed lift is prime to k by `k c=b+α h²a`.

**First row.** As in §2, now modulo z and allowing h, the congruences are

    II:  b≡−h²a,   G a²h²≡4,    G b²≡4h²;
    I:   b≡16h²a,  4G a²h²≡−1,  G b²≡−64h².

Equality `G a²h²=4` gives row one by oddness. Equality `G b²=4h²` is impossible by parity since G,b are odd. All other dividends are nonzero, including `b−16h²a`. Thus `max(a,b)≫z/U²`. Fix G, h and the smaller factor; the corresponding nonzero dividend gives divisor-many z. Count the larger factor in its class modulo z, then `p=4Gab−z`. On a dyad of scale V for the larger factor, `V/z+1≪U²V/z` by `V≫z/U²`. Thus `Gab≪X` gives `≪X^{1−ε+o(1)} U³` inputs including the choice of h and rounding.

**Second row.** Assign the factors of `x=C z` to slots

    G=γ z₁,  a=A z₂,  b=B z₃,       C=γ A B,  z=z₁ z₂ z₃.

Such a refinement always exists by distributing each prime's valuation among the slots, even if `(C,z)>1`; nonuniqueness can only overcount. At `k=z+16` we have `p≡−64C mod k`. Hence the tests are

    II:  k|B z₃+h² A z₂;        I:  k|z₃−64γ A²h² z₂.             (12)

All factors of x are units at k; in I cancel B. In II if either A or B exceeds `U²`, or in I if either γ or A exceeds `U²`, fix z with its factorization, h and the other two factors of C. The large variable is restricted to divisor-many classes modulo k (a unit square-root test in A in I), giving `≪X^{1+o(1)}/U` choices since `γ A B z≪X`: before counting h the main term costs `≪X^{1−ε+o(1)}` and rounding costs `≪X^{1+o(1)}/U²` since the other factors have product `≪X/U²`. These data determine n and p.

Otherwise write the dividend as `D z₃+E z₂` with nonzero `|D|,|E|≪ U⁸`. It cannot vanish by positivity in II, parity in I. Thus the larger of `z₂,z₃` is `≫k/U⁸` and z₁ times the smaller is `O(U⁸)`. If `z₃≥z₂`, multiply by `z₁z₂` and use `z≡−16 mod k`. We get `E z₁ z₂²=16D` since the sizes are `O(U^24)<k`. When `z₂>z₃` similarly `D z₁ z₃²=16E`. Both identities are impossible in I by sign; the second is impossible in II by oddness of `D=B`. The first in II says `G a²h²=16 C`. Thus `h=4v₀` by oddness and `b=z a v₀²`, forcing `v₀=1` since `(h,b)=1`. This gives exactly row two.

**Third row.** Here `x=C Z` but `k=Z+64C`. Make the same assignments as above with `Z=Z₁ Z₂ Z₃` in place of z. Keep h fixed and take a largest factor among `γ,A,B,Z₁,Z₂,Z₃`, calling it y; it is `≫X^{1/6}`. With the other five fixed, k is linear `L y+M₀` with positive coefficients. It must divide the value at y of

    F=b+h²a     (II),       F=4G a²h²+1      (I).

Unless `F(−M₀/L)=0`, k divides a fixed nonzero integer of polynomial size, namely `L^{deg F}F(−M₀/L)`. This costs `≪X^{5/6+o(1)} U` inputs: count the five factors of product `≪X^{5/6}`, h, and the divisor choices for k recovering y. No coprimality with L is required.

In II the zero requires b and a to occupy opposite terms of `Z+64C`, in the following precise sense. If y occurs in a and C, the ratio `h²a/b` must be `64C/Z`; if y occurs in b and Z, the same ratio follows. The other two ways to occupy a or b give `h²a/b=Z/(64C)`, impossible by parity. A y in G does not occur in F. Thus `G a² h²=64 C²`, giving `G=w²`, `w a h=8 C`. Write `h=8u`, so `w a u=C`, `w b=u Z`. Now `u|w` by `(h,b)=1` and `w/u` divides both C and Z, hence `w=u` and we obtain row three.

In I a zero at a negative argument requires degree one, so y occurs in G. When it occurs in Z this requires `4G a²h²=Z/(64C)`, impossible by parity. When it occurs in C it requires `G a²h² Z=16C`, hence `Z|C` by oddness of Z, impossible since `Z>1` and `(Z,C)=1`. This finishes the direct tests.

## 10. Sharing the rational slot; actual supply

None of the four integral slots of the table can occur in an ES triple. For `pC`, a static completion in §2 gives `Gac=C, nb=pc+a`, exactly the Type II calculation (11) at `h=1`, which requires no bound on k. This was excluded in §8 for all these large n, without exceptions. For the direct slots use §9: any completion gives a debt-one lift by the direct criterion in §2. Thus in a neighboring rational triple none can be the third argument in (10), since an integral third argument already gives ES. The other two integral arguments, one a p-unit and one divisible by p, are distinguished. So §§8–9 handle every neighbor sharing an integral slot.

Suppose instead the shared denominator is the third, `p/W` with W rational. It must be the new third as well, by nonintegrality. Write the new first arguments as `x′,pY′` and put `R=4−W`. Then

    p/x′+1/Y′=R,          R Y′≡1 mod p.

In the congruence W is a p-integral rational, as seen directly from the three rows. Thus `Y′≡C mod p`. In fact `Y′<p`. In the three cases respectively,

    4p/R = p+p/(x₀ C−1),      p+16 p/(p+z),      p+16n−256/z.

Here `n≥19, z>256` suffice: `x₀ C>p+1`, `15z<p` and `256/z<1`. Thus the displayed expressions differ by less than one from `p, p+16, p+16n` respectively, each `1 mod 4`, and `R>3`. As `x′>p/R`, this gives `4x′−4p/R>2`, so `Y′=x′/(R x′−p)<p/R<p` using `x′<p/2`. Hence `Y′=C`, so the triple itself was unchanged. This proves the claimed component theorem. ∎

The size restriction matters for this argument. [G §2](../../data/z132/xreview/REVIEW_LAST_OPUSG.md) gives an out-of-range example at `p=51137, n=1003, z=51` (also outside the Mordell classes): the different triple `(16795,1125265p,67p/64)` shares the third row's rational denominator, with `Y′>p`.

**Nonvacuity.** In §§5–7 one can require B composite. In §6 discard prime B by the upper fundamental lemma at level `X^.2` on the W-progression, sieving B and p through `X^η` with the fixed `η(H)` of §6, the remaining `d−2` forms through `X^β`, all above Y. This costs `≪_H (X/W)(log Y/L₀)^d η^{−2} β^{−(d−2)}=O_H(√β 𝒱)`, absorbed against `√δ₀ 𝒱` by taking δ₀ small before fixing β and q. B contains a prime `3 mod 8` since B itself is `3 mod 8` with split support. Use this prime as n and the rest of `p+16` as z; both are `3 mod 8` and exceed `X^β`. Apply §8 with `ε=β/2`, discarding the power-small exceptional set, negligible on the fixed-progression scale. This gives `≫X/(log X)^d` primes as in §5 with at least one such split. Here a qualifying split must have a prime of B on **both** sides, so both exceed `X^β`; splits with one side `q` or `17q` are not covered. Every constructed prime is soluble by the independent §5 payment: the component is an obstruction to those moves, not to ES. Even `z+16` and `z+16(n+2)` fail as direct payment levels for the chosen split, not a consequence of the bounded-multiplier exclusions alone.

**Gap.** Only denominators, not the numbers labeling their prime factors, generate the graph of §8. One can try nonlocal changes involving the small factors of the old labels or a new ray as in RAW §1. The conclusion does not obstruct these in general; it concerns a controlled starting population at soluble p, not every minimizing two at a hypothetical counterexample.

# PERIOD — the signed period can leak only onto small shifts

## §0

Result: At each prime `p≡1 (4)`, outside a simultaneous list of divisor exceptions (1), a nonzero signed θ-period at tilt `D≥11` forces Type II with multiplier divisible by D; in particular this tests tilts well **below** the head threshold of [TWIST](../z123/TWIST.md), and a sharper version works at 2521 where **all** its head-admissible periods vanish.

Second result (§§7–8): Even **partial** products of the entire collection of silent signed three-run pairs and simultaneous parabolics at the common base have zero period when switched at exact two-tape cuts.

Label: PROVED rel. TWIST §§1–3,5 (strip, sign, geometry), [EISEN](../z114/EISEN.md) §§5–6 (period and Type II), elementary divisor bound; §5 nonvacuity also Bombieri–Vinogradov, §§7–8 signed run count as in [LOAN](../z122/LOAN.md) §3 and EISEN (5). The 2521 check is by small integer lists in §4.

Scope: A necessary restriction on **all** tilted signed periods if Type II fails; no theorem giving a nonzero period outside the list at a prescribed prime. No assertion about a positive monoid normal form, star centers, minimum winding, ES or eventual ES.

Review: none

Triage: BARRIER-SCOPED / signed transfer criterion

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The χ-negative version uses the prime sign character, trivial on units at odd squares. The strip also uses primality.|
|F2 numerator eight|The original `2×2` shears and the factor `4D` enter. No even D or even multiplier is forced. No 8-Type-II assertion at 241; 131 outside the prime class.|
|F3 composite zeros|The zero-coordinate portal reduction uses `e∣p` and primality. No inference at 4545.|
|F4 restricted|Neither ★ nor `II₁` is assumed; the output is full II with multiplier divisible by the supplied D. The 2521 example is at a López `b=1` zero. At 3361 one may still take D=29 by TWIST; no `II₁` or even-multiplier inference there.|

## 1. Fixed-p theorem

Use original coordinates. Set `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `Δ=diag(p,1)`, `Δ′=diag(1,p)`. At any split `D=km` put

    L=4D,   K=p/L²,   F₀=〈A^k,B^m〉,   H=F₀ ∩ Δ⁻¹ F₀ Δ.

Thus X in H gives the signed pair `X,Y=ΔXΔ⁻¹` in F₀. Let ν be EISEN's integral θ-period on `Θ=Γ(2)∩Γ₀(p)` projectively. Call D **listed** if some integers s,v,w satisfy

    1 ≤ |s| ≤ 4K,      1 ≤ |v| ≤ 2K,      2 ≤ |w| ≤ 160 K²,
    w ∤ v,              Ls+1 | vp+w.                               (1)

There is no need to specify which factors of `vp+w` come from an ES window. Both signs of all three variables are allowed.

**Theorem.** For every unlisted `D≥11`, the following are equivalent:

* `ν|H` is nonzero;
* some `X∈H` has `χ_p(X₁₁)=−1`;
* H has a positive pair of winding one;
* `p=4D₀ab−(a+b)/d` in positive integers with `D|D₀` (Type II).

More precisely the generation in TWIST §1 by simultaneous parabolics, portal changes and signed three-run pairs still holds. We claim **generation**, not TWIST's stronger normal form or positive stripping. Conversely the last three conditions imply the first with no test, and the last two are equivalent without one, by TWIST §§1–3.

Thus if II fails, all signed nonzero periods simultaneously require (1), regardless of the split or word length. For example among **all** `D≥p^(9/20)` the exceptional list has size `O_ε(p^(3/10+ε))` at each sufficiently large p. Indeed `K≤p^(1/10)`, so there are `O(p^(3/10))` possible integers `vp+w`, each nonzero and of polynomial height. Take divisors, then divisors of their signed shifts by one (ignore divisors of absolute value 1). In general, above `D≥Y≥11` the same bound is `O_ε((1+p/Y²)³ p^ε)` when `160(p/(4Y)²)²<p`. Close to `√p`, even the list of **shift formulas** is bounded. This is not a proposed lower bound on the number of paying tilts.

## 2. A strip which may change the second run on just one tape

Use TWIST's paths of markings `P X=Y Q` with `P,Q∈{Δ,Δ′}`. As there, exchange markings if necessary by the scaled inversion, and remove simultaneous parabolics. At Δ write the two complete heads as

    X=A^(ka) B^(mi) X₁,       Y=B^(−mb) A^(−kj) Y₁,
    N=ab,    e=LN−p,   C=ej−a,   F=ei−b,   h=eij−ai−bj,   r=Lh+1.

All four exponents are nonzero. Let `λ=(1−√(1−4/L))/2`, `τ=1/(1−λ)=Lλ`. The two-empty-tail special case is already a portal change. Otherwise TWIST (1)–(2) and §5 give, after reflecting both sign lists if needed,

    a,b>0,     |e| ≤ τ(a+b+λ),       CF=N+eh,
    i C=bj+h,    j F=ai+h,
    r=L(Cα+Fβ−eαβ),                  |α|,|β|≤λ.                     (2)

Here `α=X₁(z)/(2m)`, `β=1/(2k Y₁(Qz))` on suitable imaginary input. If `CF=0` strip a portal as in TWIST §3: `e|p`, `|e|<p` and `e≡3 mod 4` give `e=−1`.

**New strip.** Whenever `F≠0` and `F|h`, set

    j′=j−h/F=ai/F,          C′=e j′−a=ab/F.

Both are nonzero integers. With j replaced by j′ the defect is zero. Remove the signed three-run leg of TWIST (3) using `(a,b,i,j′,C′,F)`. On X this deletes the first two runs and costs at most one new run; on Y the new prefix before `Y₁` is `B^(mF) A^(k(j′−j))`, at most two runs. Thus **the total drops**, whether the new j agrees with the old one or not. Likewise use `i′=i−h/C` when `C|h`. This is a signed step, not a cheap directed loan. In particular it works for arbitrary nonzero h if either nonzero coordinate is a unit.

If all heads strip, termination and the additive leg weights of TWIST §3 prove the theorem. A nonzero total requires a nonzero-weight signed three-run factor; after changing portal charts and inverting as needed it is a positive pair of winding one at Δ. Conjugating back from the sign reflection negates the weight and does not change this implication. No cancellation of weights at **partial** heads is assumed.

It remains to show that even **one** blocked head puts D on (1). From now on assume `CF≠0`, `C∤h`, `F∤h`; in particular `h≠0`. Take `|F|≤|C|` by exchanging `(a,i)` and `(b,j)` and the corresponding coordinates. This symmetry also exchanges α and β in (2). Write `f=|F|`, `t=|h|`, `R=|r|`; then `f≥2` and

    f² ≤ N+|e|t,       R ≤ τ(|C|+f+λ|e|).                         (3)

## 3. Two small shifts, not just an error bound on h

For `L≥44` one has `λ<.024`, `τ<1.025`. Hence `|e|≤τ(N+1+λ)<2.1N`, so

    N≤1.06 KL,     |e|≤2.23 KL,     λ|e|≤2.3 K,     R≥(43/44)Lt.

In particular `f≤10K`. Indeed for `R≥10K`, (3) gives `|C|≥.37 R` and `f|C|≤3.29 KLt`; for `R<10K` use `f²≤3.29 KLt<34K²`.

**Large e.** If `|e|≥Lf/2`, take `s=−ai, v=i, w=F`. Indeed

    pi+F=(Lai−1)b,          F∤i   since   h=jF−ai.

Also `|i|≤2(b+f)/(Lf)≤2K`, `|ai|≤2(N/f+a)/L≤4K`, and `f≤10K≤160K²` since `K≥1/5`. This is (1).

**Smaller e.** Otherwise `|C|≤N/f+Lt/2`. From (3),

    (L/τ−L/2)t ≤ N/f+f+λ|e|+1/τ ≤ (.53 L+17.3) K.

Thus `t≤2K`, `R≤2.12 KL<p`. We will use the **actual next digit** to get a nonzero integer G with

    G≡C mod r,       |G|≤16 K.                                     (4)

Indeed `p=L CF−e r`, so `r | hp+FG`. This also shows that no representative G can be zero, by primality and `1<R<p`, since `(r,h)=1`.

When `R≤2τ f` a nearest representative works. Otherwise a nonempty tail on the α side has

    α=1/[L(n−δ)],        n∈ℤ∖{0},      |δ|≤λ.

For X₁ this is the next A power followed by an empty or B-leading word, using TWIST §5's disks; on exchanging sides use the next inverse B power instead. If that tail is empty take the limit `α→0` on the imaginary axis (the other tail is nonempty), which would give `R≤τ f`. Therefore the digit exists. Equation (2) reads

    C=(n−δ)(r−L Fβ)+eβ,         |n−δ|≤(|C|+λ|e|)/(R−τ f).

With `G=C−rn` this gives

    |G| ≤ λR + τ f (|C|+λ|e|)/(R−τ f) + λ|e|                      (5)
         ≤ λR + 2τ(N+|e|t)/R + 2λ|e| < 16 K.

Take `s=v=h`, `w=FG` in (1). The exclusion `w∤v` uses `F∤h`, not just a size estimate. This proves the theorem. ∎

**Additional asymmetric exit.** Even before testing (1), in any orientation with `i,F>0` and `F | D h`, one can pay at a possibly **smaller** tilt: `F | D a i`. Put `g=gcd(i,F)`, so `g|b` and `F/g | D a`. Then

    x=b/g,    y=F/g,    d=i/g,    D₀=D a g²/F

are positive integers with `4D₀xy−(x+y)/d=p`. For example one can discard that orientation of any candidate obstruction to full II, not merely those where `F|h`. The exchanged version applies too. This last operation is a payment, **not** a signed strip in H. It is the same divisor arithmetic as [LOAN](../z122/LOAN.md) §3, here applied to a head of an arbitrary signed word with no specified terminal shape.

## 4. A hard failure of the old universal supply, and a sharper test

Let `p=2521≡1 (840)` (prime by trial division through 50). **Every** D passing TWIST §5's head test has zero signed period. Indeed for any nonzero period there would be a payment `p=4D₀ab−e` with `D|D₀`, `e=(a+b)/d`. Use `N=(D₀/D)ab`, so `e≤N+1`. At `2≤D≤12` one has `N>p/(4D)>4D`; the TWIST head `(1,N)` and `h=1` then pass inequality (6) there, contradicting its test since `λ>1/(4D)`. At `D≥13`, `N≤(p+1)/51≤49.46`. In `1..49` the only `N` with `e=(−p mod 4N)≤N+1` are `8,40,49`, respectively `e=7,39,27`. For `D₀≥13` apply this last list directly with `N=ab`, `D=D₀`. The possible sums are `{9,6}`, `{41,22,14,13}`, `{50,14}`, respectively, none divisible by its e. This proves the assertion, including multiples of the supplied D.

**Retaining the actual inequalities.** At `D=11`, (1) alone is a coarse overestimate; (3),(5) suffice instead. Here `L=44`, `N≤(2521+1.025·1.024)/(44−1.025)<59`, `|e|≤1.025(59+.024)<61`. Thus

    44t−1 ≤ R ≤ 1.025 ((58+60t)/f + f + 1.44).

The right side decreases for `2≤f≤√(58+60t)`; using 2 gives `t≤2`. At `t=2`, `f≥3` by nondivisibility and substituting 3 is impossible. At `t=1`, substituting 4 is impossible, so `2≤f≤3`. In (5) use `|C|≤118/f`, `43≤R≤45`; the bound gives `|G|<6`. But `hp mod R` is 1 at `h=1` and 16 at `h=−1` (centered residues). Neither can equal `−FG mod R` with `2≤|FG|≤15`. Thus even allowing both defect signs the signed generation and transfer hold at 11. The period is actually nonzero via `(a,b,d,D₀)=(2,29,1,11)`. This last **nonvacuity** check uses a known payment; the transfer proof does not.

## 5. How far below the old threshold? A nonvacuity check on prime families

There are infinitely many primes `p≡1 (840)` with an **unlisted** `D≍p^(9/20)` admitting a nonzero signed period. This is an existence example using a known word, not supply at every prime. In fact for `X<p≤2X` take `X^(9/20)≤D≤2X^(9/20)`, `210|D`, `q=4D−1`. Impose

    p≡1 (840),      p≡−1 (q).

Since `(q,840)=1`, these are reduced classes of distinct moduli `840q`. Bombieri–Vinogradov gives `≫X/log X` prime pairs: sum the prime-count main terms using `φ(840q)≤840q`, with total error `O(X/log² X)`. The moduli are below `√X/log^A X` for each fixed A at large X. Here `b=(p+1)/q` gives the payment `(1,b,1,D)`, and D necessarily fails the old test by the same `N>4D` observation as at 2521.

For each D and each of the `O(X^(4/10))` triples in (1), if `s=−1` the extra divisibility requires `q|w−v`, impossible by size and `w∤v`. Otherwise `gcd(q,Ls+1)≤|s+1|` since `L≡1 mod q`. A common divisor with v when solving the second condition could reduce the modulus. For `g=gcd(v,Ls+1)` the simultaneous classes on p, if consistent, have modulus `≥cD²/g` and necessarily `g|w`. Summing the resulting upper bound `O((1+X/D²)g)` over w costs **no extra factor**: there are `O(X^(2/10)/g)` nonzero multiples in range. Thus the listed pairs cost `O(X^(9/20+4/10+1/10))=O(X^.95)` even counting integers. This proves the assertion. ∎

## 6. The missing input

At a prescribed prime where II fails, the normal subgroup of Θ generated by **all** the unlisted groups is in `ker ν`. This also holds with the sharper unblocked tilts of §4 and with arbitrary restrictions of those groups. Any product of their entire loops, with arbitrary changes of base path by conjugation, is silent. One genuinely different test would be to find a χ-negative class in this normal subgroup by a **decomposition of an ambient period**, not by enumerating signed heads. The number of all paying tilts need not exceed the quarantine bound; mere abundance of ambient returns or congruence surjectivity of the tilted groups does not give that decomposition. No such input is proved here.

## 7. A partial product test across the collection of tilts

We now use the **normalized** second tape: conjugate Y by `[0,1;1,0]`. Both alphabets use A,B. Write

    H₀=[0,1;p,0],      H₀ X=Z H₀.

Use the lifts with diagonals 1 modulo 4. Take **all** the following elementary loops at this base, with arbitrary splits, allowing even tilt 1:

* signed three-run pairs `X=[u,v,w]`, `Z=[s,t,z]` with `ν=0`, where brackets denote the successive powers in `A B A` and all powers are nonzero;
* simultaneous parabolics `(A^(pj),B^(−j))` and `(B^j,A^(−pj))` for arbitrary j.

For cuts take **any independent prefixes** `P,Q` of X,Z in letters. They need not be feasible in one geometric retiming. Label the cut by the **exact** matrix `M=Q⁻¹ H₀ P`. It is not a congruence, or one projected equality. Include the base cut with both words empty.

**Theorem.** Two such cuts with the same M have

    ν(P₁ P₂⁻¹)=0.                                                  (6)

Thus arbitrary pieces of these elementary loops, traversed in either direction and glued at equal M, yield only zero period on returning to the base. This includes partial use of portal changes from Δ to `Δ′`: the normalized pair `[u,−s]`, `[s,−u]` with `4us=p−1` is a prefix of `[u,−2s,u]`, `[s,−2u,s]`, a neutral three-run pair. These statements hold whether or not II is available elsewhere at p.

To see the gluing consequence, a piece on the first tape has word `P_start⁻¹ P_end`. Multiply pieces around the return including empty prefixes at the base at both ends. The product groups as successive differences `P_end P_next⁻¹` at the switches; each belongs to Θ by the exact equality of M. Hence (6) suffices. No product of zero-weight loops was silently assumed to have zero weight on each of its pieces.

### Run rules

For signed three-run pairs the elementary consequences of EISEN (7) are

    v w=t s,      v u=t z,      pt=4uvw−u−w,
    4us−p=u/t+s/v.                                                 (7)

The signs of u and s agree since `sgn(t)=sgn(uvw)`. The signs of w and z are `sgn(uvt)`. The list `u,v,w,t` has sign sum zero on our silent pairs: by EISEN (5) its sum is `4ν`. In particular neither `u,v,w` nor `u,v,t` can all have one sign. The same rules hold after exchanging tapes or reflecting all exponents.

Call `U=P₁ P₂⁻¹`, `V=Q₁ Q₂⁻¹`. We have `H₀ U=V H₀`. For any such pair,

    4ν(U) = (sum of run signs on U) + (sum of run signs on V),

**omitting** on U an initial or terminal B-run and on V an initial or terminal A-run (omit a pure such power once). This is the signed count of LOAN §3: in `(Φ+2e_sum)/3` initial and terminal original B powers contribute zero, and each alternating run left after dropping them contributes its sign by the Φ product law. In particular a product of an A-leading prefix of a three-run word with another such prefix inverted has at most five runs, and at most **three** signs counted when on the V tape: there are at most two B-runs and at most one A between them.

We also use parity separately. Write `d(T)=T₂₂`. Since `U₂₁,V₂₁` are divisible by p and `V₂₂=U₁₁`,

    d(P₁)≡d(U)d(P₂),     d(Q₁)≡d(V)d(Q₂)    mod p,
    χ_p(d(U))=χ_p(d(V))=(−1)^ν(U).                                (8)

A prefix of length **in runs** 0 or 1 has d equal to 1. For a three-run prefix d equals the full d of that tape (unchanged on appending A), hence has sign +1, by silence. **This applies to a prefix ending partway through the third run.** For a parabolic cut d is always 1 on each tape. If one cut is parabolic, for odd parity the other must therefore have two runs on each tape.

If one cut is parabolic and the other a three-run pair, the products have at most three runs on the tape where the parabolic uses A, at most four on the other. When the three-run prefix on that other tape has two runs, the product there has at most two, by the B merge. Its diagonals include 1, so parity is even. By (8) this already excludes odd parity in all cases. The count has absolute value at most seven, so ν vanishes. For two parabolics the same conclusion follows from (8) and the count. Henceforth both cuts are on silent three-run pairs.

## 8. Proof of (6) for the signed three-run pairs

**The mixed five-run case.** Complementing both cuts means using the prefixes of the inverse loops given by the inverse suffixes. The new comparison is `X₁⁻¹ U X₂`, of the **same period** as U. In either comparison a product with more than three runs on a tape requires both prefix lengths there at least two runs and at least one of them three. Indeed prefixes of length three and one meet at A, and two runs against two meet at B. A prefix of at least two runs has complementary length at most two; one of three runs has complementary length at most one.

If neither comparison gives at most three runs on **both** tapes, then after choosing which cut or complement to use, U has more than three and the complementary V has more than three. Thus the original Q prefixes have lengths at most two, at least one at most one. The V count has at most one sign. Hence `|4ν|≤6`, so even parity suffices. If both P lengths are three, or both Q lengths at most one, (8) gives even parity. Otherwise number the pairs so the P lengths are three and two (interchanging just inverts the comparison). Exactly one Q length is two. Write `u_i,v_i,w_i,s_i,t_i,z_i` for the **whole** exponents in pair i. Since signs of partial runs equal their full signs, the five U signs are those of

    u₁, v₁, w₁, −v₂, −u₂.

If the first Q has two runs, its `t₁` contributes the remaining sign in V. The first three U signs together with this sign sum to zero. If the second Q has two runs, `−t₂` contributes instead. Neither of the triples `u₁,v₁,w₁` and `−v₂,−u₂,−t₂` is constant in sign, so together they have absolute sum at most two. In both cases integrality gives zero period. This also handles a missing initial A prefix on the short Q side.

**The short case.** We may now suppose both products have at most three runs. A nonzero period would require absolute sign count four: on V the count is at most one, since a three-run product here can only have shape `A B A` (an empty prefix or a full cancellation on one side leaves a prefix or its inverse). Thus U must have three runs of one sign. Both its diagonals differ from 1, forcing V to have three runs too. By EISEN §6 and inverting the comparison if needed these are **positive** pairs.

Write the two prefixes from their outer ends inward. Reflect all signs in the **second** elementary pair for this notation, so the products now read

    U=A^u₁ B^v₁ A^(w₁+w₂) B^v₂ A^u₂,
    V=A^s₁ B^t₁ A^(z₁+z₂) B^t₂ A^s₂.

Here the indexed letters are **cut** exponents (zero for absent runs); a bar will denote the corresponding full exponent, not absolute value. No prefix is empty, since otherwise the other prefix gives the entire three-run tape, whose d has positive character by (8), contradicting odd period. Write the resulting positive words as `[a₁,b,a₂]`, `[c₁,d,c₂]`. We claim

    b=v₁+v₂,   d=t₁+t₂,      u_i≥a_i,    s_i≥c_i,                  (9)

with equality `u_i=a_i` when `v_i≠0` and `s_i=c_i` when `t_i≠0`.

Indeed if both v's are present then `w₁+w₂=0` or the displayed product has five runs. The outer runs and the sum of the two v's then give exactly the claimed exponents. If only `v₁` is present then `v₁=b>0`, `u₁=a₁>0`. Silence of the full pair forces `w̄₁<0` by (7), so `a₂=w₁+u₂≤u₂`. The other index and the other tape are identical by symmetry. This proves (9).

Choose any i with `v_i>0`. We have `ū_i=a_i`, `s̄_i≥s_i≥c_i>0`, `v̄_i≥v_i`, and `t̄_i<0` by silence. Therefore (7) on the elementary pair and on the positive product gives

    4a_i s̄_i−p < s̄_i/v_i,        4a_i c_i−p = a_i/d+c_i/b > c_i/b.

(The second formula at the right endpoint uses reversal.) Since `4a_i−1/b>0` and `s̄_i≥c_i`, this implies `v_i<b`. So (9) forces **both** v's positive. By tape exchange both t's are positive too. This contradicts silence in either elementary pair. Thus the nonzero case was impossible, proving (6). ∎

**Remaining gap.** The gluing theorem does not require the cuts to be actual geometric meetings, but does require each piece to come from **one** elementary loop at this common base. It does not include unrestricted skew cuts straddling several factors on different tapes, all pieces based at the other portal, or comparisons with only one tape matched. A successful use of such larger systems would need period control after converting the new loop back into a tested tilt; simply manufacturing an odd ambient period would not suffice.

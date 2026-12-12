Result: At a prescribed large hard prime, a longer progression forces actual signed prime divisors near p^.49 with part of the complementary class, but not the complete class. Label: PROVED rel. Dirichlet GRH, PNT, elementary square sieve, Brun–Titchmarsh, Weil, Vaughan, second derivative and Vaaler as specified in §§2,5–7; §8 cutoff extension CONDITIONAL on EPC; Assessment of transfer; finite tests EVIDENCE
Scope: §5 supplies ≍log³Q sign-compatible replacement digits at each of ≫Q/log Q eligible q, not the original digit q|p+4eb². §7 gets actual divisibility by changing sizes, without forcing 4eb|qR+1. No conditional proof of eventual ES.
Review: §§1–6 cross-model (Opus `data/z90/xreview/REVIEW_BRIDGE_OPUS.md`, reviewed 799336ecb, R1–3 wording fixes incorporated); §§7 onward none
Triage: NULL pending transfer
STATUS delta: none

# BRIDGE — forcing a positive split coupling

## 1. Directional test

Fix a prime p ≡ 1 mod 8. Use the actual CM set of integral matrices `[A,B;B,C]` with `AC−B²=p`, `A>0`, `A≡3 (4)`, `2|B`, represented by `z=(B+i√p)/A`. Include all bases, not just reduced ones. For each f≥1 consider the vertical geodesic `Re z=1/(2f)`. Write d for hyperbolic distance to the geodesic.

**Quantized tube lemma.** Any point in the *open* tube `sinh d < 3/(2f√p)` gives ES(p). Indeed `2f√p sinh d=|2fB−A|`, and the signed integer inside the absolute value is 1 mod 4, so it is 1. Thus B=2b>0, `A=4fb−1`, `A|p+4b²`. To check positivity directly put `D=f C−b`; then `4bD=p+C` and `b+D=fC`, hence the positive denominators `bD,pbf,pDf` work. Conversely every hit of (II.b) at e=1 of `notes/z84/GEOM_LATTICE.md` Thm 1 gives exactly that inner shell (`sinh d=1/(2f√p)`). This sharpens the shell interpretation of `notes/z84/GEOM_LATTICE.md` Prop 6 and §14 (their middle coefficient equals −2B up to sign convention). The factor-three gap here uses the marked 4-condition, not a reflected signed solution.

A bad p therefore creates simultaneous empty tubes, not merely a missing point of an averaged distribution. For `p≡1 (8)` and `p∤A` (automatic on the inner shell, since `p|A` forces `p|B`), any odd prime r|A has `(r/p)=(-1/r)` by `−p=B² mod r`, so A carries negative sign. At coprime odd squares that sign is impossible. The tie is precision transverse to an entire geodesic, at *one discriminant*. I am testing whether passage to various bases can convert this to ordinary covering of balls (compare `CONDITIONAL_ES.md` §§2,4,5,7 and `notes/z84/GEOM_LATTICE.md` §§6,8); the latter works with isotropic neighborhoods, whose area is quadratic in the radius, not linear. Merely positing the displayed covering is not a standard conjecture.

## 2. Positive approach from the cusp, not by equidistribution of the CM set

**Lemma (relative to Dirichlet GRH as in `notes/z84/LIT_SCOUT.md`, unrefereed; same two-sign prime input as `notes/z82/BEYOND_34.md` §9.4).** Put `R=C₀ log² p` with an absolute sufficiently large C₀. At every sufficiently large prime `p≡1 (8)` there are `≫R/log R` distinct prime leading coefficients `r∈[R/2,R]` in the marked set, *each* giving:

* simultaneously for **every** f≥1, `sinh d < R/√p` using the same representative;
* for one f depending on that representative, `2f√p sinh d < R`. This is a bound on the integer error, not just on the unscaled distance.

Indeed count primes with `r≡3 (4)` and `(r/p)=−1`. Multiply the two character projectors, with a fixed nonnegative smooth weight supported inside `(1/2,1)`, integral positive, applied to `r/R`. The three nontrivial characters are primitive of conductors `4,p,4p`. As in `notes/z76/ALPO_TRANSFER.md` §6 the weighted Λ-sums are `O(√R log(4p))`, by the smoothed explicit formula (zero count on each unit interval and rapid Mellin decay); prime powers cost `O(√R log² R)`; PNT supplies a positive multiple of R before division by log R. The implied constants precede the choice of C₀. Here GRH is only used for these Dirichlet characters, with no angular error assumed and no numerical onset inferred.

By reciprocity `−p` has two opposite nonzero roots modulo r. Take the unique even representative B from them in `(0,r)`. Then `C=(p+B²)/r` is integral. For all f, `|2fB−r|<2fr`; for f nearest `r/(2B)` (always positive since the ratio exceeds 1/2) the error is at most B. For this r, the rounded f finds **every possibility of success** in the sense that if the shell is attained with A=r it succeeds: any positive even root giving `2fB=r+1` is less than r, hence the chosen B, and the residual 1 is below B. The points have distinct heights `√p/r` tending to infinity. A single failure at p avoids *all* these rounding opportunities, without contradicting the explicit formula, whose entire main term concerns **r** and says nothing of its selected B. The estimate `R/log R` does not even outnumber the `~R/2` possible signed shells `k≡1 (4), |k|<R`. Multiplicity of the same k across coefficients would not be a contradiction either.

## 3. Testing isotropic transfer by changing every basis

I tested the other extreme: start from compact balls, but allow *all* modular translates of *all* tubes, even ignoring their markings. The geometry is especially simple here. In the half-plane `y>1` every translate of the axis at `1/(2f)` is either a vertical through `n±1/(2f)` or a semicircle of radius f centered at an integer. In fact set `m=2f`. For a matrix `[a,b;c,d]` in SL₂(ℤ), the endpoints are `a/c,(a+mb)/(c+md)`. If a denominator vanishes the other has absolute value m and the vertical description follows from determinant one. If `d=0` then `c=±1` and the endpoints are integers separated by m. Otherwise the radius is `m/(2|c(c+md)|)≤m/(2(m−1))≤1`: the two nonzero absolute denominators have sum at least m, hence product at least m−1.

Consequently in any fixed compact rectangle inside `y>1`, a hyperbolic ball of radius `0<ρ≤1/10` contained there has at most `O(ρ log(2p)/√p)` area covered by those tubes for `1≤f≤p`, provided `ρ≥p^(-1/2)`. The implied constant may depend on the rectangle. Indeed thicken the rectangle slightly, still inside `y>1`; every axis involved meets the thickening at large p. For fixed f only O(1) verticals meet it and only O(1) circles do: when f exceeds twice the upper height the abscissae are integer centers plus `±(f+O(1/f))`. A geodesic inside the ball enlarged by its tube width w has length at most `2(ρ+w)`; integrating normal distance gives area `O((ρ+w)sinh w)` with `sinh w=3/(2f√p)`. Sum. The cutoff loses no genuine shell: from §1, `p=4bD−(b+D)/f≥2bD` and `f≤b+D≤2bD`. Thus even the optimistic radius `p^(−1/4)` (one-point ball scale up to subpowers for ≍`p^(1/2+o(1))` points) has covered fraction `O(p^(−1/4) log p)` there. A miss does **not** geometrically empty such a ball. This comparison does not assert a standard optimal covering theorem for this marked CM set, nor rule out an arithmetic constraint on where its points sit *inside* the ball. A single fixed tube has transverse scale `p^(−1/2)`, not `p^(−1/4)`. It would be inappropriate to continue by assuming a tube-shaped analogue of a covering conjecture.

## 4. Pressure test and gap

Replay: `ulimit -v 1000000; timeout 60 uv run --offline --no-project python -B scripts/z90_bridge.py`. Single-engine exact integer root, nearest-shell and triple checks; floating `floor(log² n)` is only the illustrative cutoff, not the C₀ in §2. For composite or non-hard controls use exactly the same algebraic filter `r≡3 (4), (n/r)=−1`. No uniform asymptotic is tested.

| Screen | Outcome |
|---|---|
| F1 odd squares | No such r. Even the unmarked coprime-root argument would not supply negative A. |
| F2 numerator 8 | No even normalized level required here: at 241 the marked hit is `(r,B,f)=(7,2,2)`, giving `b=1,D=69` and in particular an odd first denominator, so halving fails. Of 12 R₈ zeros all have eligible r and 11 hit. |
| F3 composite zeros | 284/285 have eligible r; 183 hit. The proof of supply does not cover composites. |
| F4 prime controls | Of 14 star zeros all have eligible r and 11 hit; of 38 G-star zeros 37 and 30 respectively. At 3153419441929 a hit is `(239,12,10)`. |

At `3361` and `11119687681` the signed error **−3** occurs respectively at `(r,B,f)=(11,4,1),(59,4,7)`; by `notes/z84/GEOM_LATTICE.md` §7 both have empty II₁ even with unbounded f and composite A. Thus one may not close the open tube or convert proximity by rounding. No contradiction to full ES. The current gap is a change from proximity supplied at one prime by an independently standard input to **equality**. Only a single-field target has been attempted, not a bespoke covering assumption. B1/B4: a growing set, but the small-r end alone is vulnerable to the known superpolylog period traps. B2 remains `2B|r+1`; B3: no power main term for final hits; B5 and B6 as in §§1–2. No transfer from signs, independent local solubility, signed reflection or the screen data.

Next pivot: rather than improve a ball exponent, test a multiplicative amplification using many split primes at the same p. For `M=∏r_i` CRT roots are signed sums of `b_i(M/r_i)⁻¹/r_i` modulo 1, `b_i²≡−p mod r_i`. On subtracting two even representatives and halving the integer root difference, vanished signs cost a factor `D` (product of those primes); the resulting integer is a multiple of D and a root only modulo `M/D`. Dividing by D twists the required square by `D⁻²`. A viable argument must recover a divisor of the actual `M/D+1`, not just a small signed sum. No reason yet to assume this preserves exact payment.

## 5. R1b: sign-compatible replacements, not actual divisibility

Use the **standard** Dirichlet GRH (every primitive Dirichlet character, all its nontrivial zeros on Re s=1/2, cf. §2). No hypothesis about equidistribution of roots, digit profiles or ES. Fix any sufficiently large prime `p≡1 (8)` and any real `(log p)^2000 ≤ Q ≤ p`. Write `T=Q^(1/1000)`. Call q eligible if it is prime in `[Q,2Q]`, `q≡3 (4)` and `(p/q)=−1`. For an eligible q consider the following set H(q) of **distinct** unit digits modulo q:

* `a=−4eb² mod q`, `e∈[T^32,T^33]` squarefree, `b∈[T^8,T^9]`. There are odd squarefree `R∈[T²,T⁴]`, `(R/p)=1`, `R≡1 (4)`, and a prime `D∈[T²,T³]`, `D|b`, `D∤eR`, `(-ep/D)=1`, such that

      R | p+4eb²,          A=qR ≡ −1 mod 4eb.

**Theorem.** Uniformly in that range, `|H(q)| ≍ log³Q` for `≫ Q/log Q` eligible q. In particular this counts a logarithmic cube of distinct replacements at each such q, not just triples over one replacement. Every such digit is a nonresidue. Every positive n agreeing with p mod R and with a mod q has ES. Agreement also mod D permits the CRT interpretation below. If the original p fails, `(p mod q) ∉ H(q)` simultaneously for all q. This theorem concerns a sufficient Type II family, not necessity.

**Genuine payment for each replacement n.** Put `b=Dt`, `f=(A+1)/(4eb)`. For any such n we have `A | n+4eD²t²`. To see the CRT interpretation suppose also `n≡p mod D`. Choose an even U divisible by A with `eU²≡−p mod D` (possible by the split condition). Then `X=U+2Dt`, `Y=U−2Dt` are even CRT roots of `eZ²≡−n mod M=DA`, with `gcd((X−Y)/2,M)=D`. The occurrence of D² in the square merely re-reads `4eb|A+1` with `b=Dt`. For `s=(n+4eb²)/A`, `d=fs−b`, we have `4ebd=n+s`, `b+d=fs`; the positive triple is `ebd, nebf, nedf`. This is the general e version of §1, cf. `notes/z84/GEOM_LATTICE.md` Thm 1. For the actual p the two signs at q can always be formed, since `(-e/R)=(p/R)=1` and `(-e/qR)=−1` (the Kronecker character has conductor dividing 4e and is odd). Thus `(-e/q)=−1=(a/q)` and `(-ep/q)=1`. But requiring the *actual* half-difference 2Dt with opposite signs at q forces `p≡a mod q`, stronger than the sign. This is the entire II.b divisibility problem in this family: `R|p+4eb²` is a choice of e in one class, and q is free to be set in the required class modulo 4eb. No multiplicative amplification from CRT roots is achieved. D serves only to exhibit those roots; it is idle for both the implication to ES and the order of the count (the upper second moment even omits D).

**Supply.** Generate odd squarefree `R=hr`, h≤T odd squarefree with `φ(h)/h≥c` for a sufficiently small fixed c, r a prime in `[T²,T³]` chosen with `r≡h mod 4`, `(r/p)=(h/p)`. Thus `Σ_R 1/R ≫ log T`, without multiplicity since r is the only factor exceeding T. Indeed odd squarefrees have positive lower density by the elementary square sieve, and `Σ_{l|h, l prime}1/l` has bounded mean, so the φ restriction retains a positive lower density. For each h the r sum of reciprocals is ≫1 by dyadic smoothed PNT in the two prescribed signs, as in §2: the error `O(√x log p)` is o(x) from x≥T². Choose D in the same interval except r, with no sign condition yet, again harmonic sum ≫1. Choose t with `b=Dt` in range and `(t,R)=1`; inclusion-exclusion with error `O(τ(R))` on each dyad and `φ(R)/R ≫1` give `Σ_t 1/b ≫ (log T)/D`.

At these choices e has one prescribed unit digit modulo R and `(D−1)/2` allowed unit digits at D. Each combined class has `≫ E/(RD)` squarefree entries on every dyad `[E,2E]` inside the range: subtract multiples of squares j² for `2≤j≤√(2E)` coprime to RD, costing at most `(Σ_{j≥2}j^(−2)) E/(RD)+O(√E)` with `RD≤T⁷`. Hence `Σ_e 1/e ≫ (log T)/R`.

Finally choose primes `q≡−1/R mod 4eb`, `(q/p)=−1`. The class is reduced and 3 mod 4. Their number in `[Q,2Q]` is `≫ Q/(eb log Q)` by smoothed Dirichlet orthogonality with the sign projector. The principal term is a positive constant times `Q/φ(4eb)`; the error before log division is `O(√Q log(4ebpQ)+√Q log² Q)` as in §2, since the nontrivial p twist cannot be principal, the imprimitive prime-power deletions are logarithmic up to log powers, and division by φ cancels the number of characters. This suffices since `eb≤Q^.042`. Multiplying and summing proves `Σ |H(q)| ≫ (Q/log Q) log³Q`: for fixed q and a, `4eb²<q` determines eb² and hence e,b, then `R<4eb` determines R, and there are at most four choices for D by size. No average over p.

**Second moment: preventing concentration on rare q.** Put `L=log T`. Drop D entirely. Index by triples (e,b,R) in the indicated ranges satisfying `R|p+4eb²`, keep squarefree e and `(R,4eb)=1`, put `m=eb`. Each contributes only on one q progression modulo 4m. Two such progressions with `g=(m,m′)` can meet only if `R≡R′ mod g`. Their joint prime count is `≪ Q/(log Q · φ([m,m′]))` by Brun–Titchmarsh (alternatively the same smoothed GRH upper bound with a majorizing bump), since `4[m,m′]≤4T^84`. We show that the sum of these reciprocal φ weights over compatible pairs is `≪L⁶`.

First take `g≤T^23`. Use `1/φ([m,m′])=φ(g)/(φ(m)φ(m′))` and overcount by summing d up to T^23 with `d|m,m′`, `R≡R′ mod d`, weighting by `d/(φ(m)φ(m′))`. For fixed R, the weight `Σ_{e,b:d|eb}1/φ(eb)` with our R divisibility is at most

    ≪ L² σ(d)/R,    σ(d)=Σ_{ij=d} 1/(φ(i)φ(j)) = d^(−1+o(1)).

Indeed use `i|e, j|b` and `1/φ(ab)≤1/(φ(a)φ(b))`. At given b, `e/i` runs in a single unit class modulo R in `[T^32/i,T^33/i]` with lower endpoint ≥T⁹. On each dyad `[V,2V]` in that range the sum of `1/φ(n)` in a unit class modulo R is `≪1/R+(log V)/V≪1/R`: expand `n/φ(n)=Σ_{l|n} μ²(l)/φ(l)`, sum with count `≤V/(Rl)+1`, use `Σ_{l≤x}1/φ(l)≪log(2x)` from the same identity and convergence of `Σ 1/(lφ(l))`. The unrestricted b/j sum is `≪ L`. This proves the bound.

Over R in one residue class modulo d the sum of `1/R` is `≪ L/d+T^(−2)` by spacing; over all classes it is `≪L`. Hence this pair contribution is

    ≪ L⁶ Σ_{d≤T^23} d σ(d)² (1/d+T^(−2)) ≪ L⁶.

For `g>T^23` we must have `R=R′`. Identical triples over all g cost `O(L³)` by the d=1 estimate. Otherwise write `m=gu, m′=gv`. From `R|p+4gub,p+4gvb′` we have `R | ub−vb′`, which is **nonzero** because equality forces `eb²=e′b′²` and e,e′ squarefree. Now hold u,v,b,b′ fixed. There are `T^o(1)` possible R, each ≥T². The g coordinate is one unit class modulo R and a multiple of

    J = lcm(b/(b,u), b′/(b′,v)) ≤ T^18.

These moduli are coprime whenever possible. Since `g>T^23>RJ`, the sum of `1/g` for that R is `≪ L/(RJ)` by spacing on dyads. The pair weight `1/φ(guv)` is `≤ T^o(1)/(guv)`. Finally at given u,v,

    Σ_{b,b′≤T⁹} 1/J ≤ τ(u)τ(v) Σ_{x,y≤T⁹} 1/[x,y] ≪ T^o(1),

by grouping on the two gcds and writing x,y as their gcd times coprime factors (the double sum is `O(L³)`). Summing `1/(uv)` up to `u,v≤T^42` therefore leaves `T^(−2+o(1))` for this off-diagonal. This proves `Σ |H(q)|² ≪ (Q/log Q) log⁶Q`. The first moment lower bound, `π(2Q)≪Q/log Q` and Cauchy–Schwarz give the assertion (discard also values above a sufficiently large constant times log³Q by the second moment). ∎

## 6. R1b: test against simultaneous failure

**Contrapositive and scale.** Use disjoint half-open dyads `p^(1/4)≤Q, 2Q≤p^(1/2)`. Here all R,D are below `p^.0021` and `qR≤p^.503`, so there is no gross height loss and none of the varied digits contributes to any R or D test. Form unit profiles with all local components fixed to p away from the varied q (take 1 at p), and vary just the eligible q independently uniformly on their nonresidue digits. Keep the signs fixed. All H(q) stay the same, since eligibility, `(R/p)=(p/R)` and the D split test use only retained information. A hit catches the whole profile in a genuine ET II-2 class, modulus `qR`, without a lower threshold on a positive integer in that class. By §5 the avoidance probability for these tests is

    ∏_q (1−2|H(q)|/(q−1)) = exp(−Θ(log³p)).

Indeed each dyad contributes `≍log²Q` to the sum of removed fractions (upper by Cauchy and the second moment); every removed fraction is `≪ Q^(.051−1)` since `4eb²≤4T^51`. There are `≍log p` dyads. Thus a single ES failure would prescribe a surviving word of digits in an `exp(−Θ(log³p))` fraction of a sign fiber, but **not** make the fiber empty. The expected number in the independent-digit model is of the familiar Type II mean order log³p (compare `notes/z79/LOWER_TAIL.md`); it is not evidence controlling the prescribed digit. The q product itself has log of order `√p` for a maximal sequence of these dyads by PNT with the two signs (rel. GRH as in §2), far above `log p`. The estimate is for independent replacements, not for averaging p or for a random interpretation of its own digits. The sign supply is real at this p; the relative primality of the changed integer is immaterial to the identity.

**Hostile control.** The natural intermediate “in a dyad with this many different sign-compatible replacements, at least one original digit is caught” is false without a height condition. In the very same theorem take `Q=p`. All actual digits miss: `qR≥p^1.002 > p+4eb²` for large p. The same proof gives `exp(−Θ(log²p))` avoidance probability on the replacement space in that dyad alone. This is a deterministic check on why the original digits cannot simply be counted as independent. In the in-height band the unresolved step is to force an actual prime factor q of `(p+4eb²)/R` in the required class, for at least one slot (or use a different rung); §5 counts the class before imposing this last divisibility. It would be circular to call a lower bound for that intersection a standard conjecture.

**Prior screens.** The period lower bound of `notes/z79/WILD_ES.md` §8 concerns the minimum over seven charts (exponent `<1/4`), §9 the distinct HJ denominator (`<1/3`); fixing Q at a log power cannot be the answer, and varying over the in-height band uses polynomial periods. `Z68_PC2.md` §3.4 allows survival with a sparse nonresidue set; §4's profile covering is itself not a standard hypothesis. Here the eligible set in each dyad has positive relative density, but we have explicitly **not** proved that one cannot avoid all charts. The first-moment mechanism resembles the prime-class supply of `notes/z79/WILD_ES.md` §§1–3; the distinct-label and concentration issue involves colliding local digits, hence the squarefree-e selection and large-g argument. No priority claim.

**Finite pressure test, EVIDENCE.** `ulimit -v 1000000; timeout 60 uv run --offline --no-project python -B scripts/z90_bridge_cut.py`. The scaled-down analogue uses `Q=12000`, `1≤e≤8`, `3≤b≤18`, `5≤R<4eb`, any odd prime D|b with the same tests. These are not the theorem's ranges. For every distinct digit found the script constructs `n≡p mod RD`, `n≡a mod q`, both CRT roots, checks the exact gcd and verifies the triple by cross multiplication. Single engine. Counts in order (eligible q, nonempty q, distinct (q,a), maximal size, actual matches):

    3361                    308   86   94   2  0
    8813281                 328   24   26   2  0
    854655481               301  104  119   2  1
    11119687681             288   85  103   2  0
    3153419441929           339  176  226   4  0
    3189177846574333650961  297   60   63   2  0

The positive control was engineered by `p≡1 mod 840, p≡−100 mod 13·12043` and has `(q,R,e,b,D)=(12043,13,1,5,5)`; `2Dt=10`, `4eDt|qR+1`. The control at `11119687681` is well inside height even for `2Q·4eb` yet has no actual hit in this miniature. F1: no eligible q at an odd square. F2: no even-level restriction. F3: no supply claimed at composite n; modified n need not be prime. F4: includes a star zero and two II₁ zeros; misses concern this selection only, not failure of ES.

**Next bottleneck.** Switch the unpaid q with a genuine complementary divisor: write `N=p+4eb²=R q S`. At an actual q, `qR≡−1 mod4eb` is equivalent to `S≡−p mod4eb` (N and p are units there). One can drop primality of q for the positive implication. Test whether a second simultaneous-failure test on S, rather than a second independent q supply, gives a forced small cofactor. In particular S would supply the additive window `x=(p+S)/4` (when `S≡−p mod4eb`); to exploit it *before* a hit one must also use the other divisors. A falsifiable size checkpoint for the reversal, **not an input**, is whether the in-height slots from §6 even have a q with `q | N/R` when the final `qR≡−1 mod4eb` condition is deleted. This asks for large prime factors of the actual shifted products, not their distribution in the winning progression. Examine the log of their product and the exact share of prime powers up to the level controlled by varying e; do not infer a class hit from size. No such deduction from GRH is in §5.

## 7. R1c. Reversal with actual prime factors

Here the input stays p throughout, including in the equations modulo q. The switch is to a longer progression in e. This **does** force actual prime divisors at an in-height scale and a prescribed part of the final class, not the whole class. We first give that result; §8 compares the much shorter original slots.

**Theorem (relative to Dirichlet GRH, Weil's multiplicative character bound, elementary exponential-sum inputs specified below).** For every sufficiently large prime `p≡1 (8)` take

    Q=p^.49,   T=p^(1/10000000),   E=Q/T^20.

Choose any squarefree `R≡1 (4)` in `[T²,T⁴]` with `(R/p)=1`, a prime `D∈[T²,T³]` prime to R, and `b∈[T^8,T^9]` divisible by D and prime to R. Take W=1 or any prime in `[T²,T⁴]` coprime to bR. These choices exist: e.g. choose R prime by the §2 argument with both signs positive, D and W distinct other primes by PNT, then a multiple b avoiding R,W. There are `≫p^.48998` **different e** with

    E<e≤2E,   e squarefree,   W|e,   D∤e,   (−ep/D)=1,
    N=p+4eb²=q R S,     Q<q≤2Q prime,    (p/q)=−1,
    A=qR ≡ −1 mod 4bW.                                         (7.1)

Thus the full CRT difference `2Dt=2b` of §5 really occurs for p at **both R and q**, with `M=DA`: apply the construction of U there with n=p. The CRT rewriting still contributes no amplification. It is the price `4eb|A+1` that is now only partially paid. The intervals for b,D,R are relative to the **new** T, and e has been substantially enlarged. Here `A/(4eb)≫T^13`, `S≍p/(Q R)`, `N∼p`; neither the height check nor the opposite-to-square sign is being omitted.

**A prime estimate used in the proof.** Write `e₀(x)=exp(2πix)` in this paragraph only. Uniformly for intervals inside `[Q,2Q]`, Dirichlet characters ψ modulo `l≤p^.00002`, `χ=1` or `χ=(·/p)`, and `p^.5099≤|z|/Q≤p^.5101`,

    |Σ_n Λ(n) ψ(n) χ(n) e₀(z/n)| ≪ p^(.49−.00012).              (7.2)

This estimate itself needs no GRH. Here are details so the short lengths and the twist by this very p can be checked.

1. On an interval of length `V=⌊p^.29⌋` we have `|Σ χ(n)e₀(P(n))| ≪ V p^(−.00017)` for the Legendre χ and any real polynomial P of degree ≤3. An elementary Burgess proof with ample loss suffices. Take `r=64, B=⌊p^(1/(2r))⌋, U=⌊V p^(−.00024)/B⌋`. Average shifts ab, `1≤a≤U,1≤b≤B`, at endpoint cost `O(UB)`. Write ν(x) for the number of `(n,a)` with `x=n/a mod p`. Then `Σν=VU, Σν²≪VU log p`: for a,a′ fixed, the congruence `na′−n′a=0 mod p` gives at most one multiple of p since `2VU<p`, and at most `1+V(a,a′)/max(a,a′)` pairs for that multiple. Sum over the gcd. For `F(x)=sup_P |Σ_{b≤B} χ(x+b)e₀(P(b))|`,

       Σ_x F(x)^(2r) ≪_r B^6 (p B^r+√p B^(2r)).

   Indeed for fixed x, the nonnegative trigonometric polynomial in the three coefficients after the 2r-th power has `O_r(B^(1+2+3))` frequencies, each Fourier coefficient bounded by the mean. Sum the mean over x: expanding at any fixed coefficients, tuples with every shift repeated evenly number `O_r(B^r)`, and all others cost `O_r(√p)` by Weil (delete repeated roots if needed). The shifted average is bounded by `Σν F/(UB)`, since `χ(n+ab)=χ(a)χ(x+b)` and the shifted phase is polynomial in b. Hölder gives the ratio to V at most

       ≪ (log p)^O(1) p^((r+7)/(4r²)−.29/r+.00024/(2r))

   besides the endpoint error. This proves the claimed saving. This is just a short hybrid Burgess argument; no novelty claimed.

2. Use Vaughan's identity at both cutoffs `p^.03`. Explicitly for convolution, write `Λ=Λ_s+μ_s*log−μ_s*1*Λ_s+μ_l*1*Λ_l`, with s,l denoting the small and remaining parts. The first term vanishes here. The next two terms have short factor m≤p^.06 and long variable n of size `N₁≍Q/m≫p^.43`, with weight 1 or log n. Split n modulo l, writing `n=n₀+l j`. The ψ weight is constant, and the Legendre twist, if present, is a constant times `χ(j+c)` for an integer c. On length V pieces the reciprocal phase `z/(mn)` differs from a cubic Taylor polynomial in j by `O(p^.5101(lV/N₁)^4)≪p^(−.04)`. Use step 1 (translation changes the polynomial), and bound the last short piece trivially. Without the Legendre twist, the ordinary second derivative estimate on this progression gives `≪ √F+(N₁/l)/√F`, `F=|z|/Q`. Partial summation absorbs the logarithm; the short coefficients are divisor bounded up to logs. These terms have the asserted saving after summing, also on subintervals.

3. The last term groups into dyadic bilinear sums with lengths `M₁≥N₁≫p^.03`, `M₁N₁≍Q`, divisor-bounded coefficients up to logs, and product restricted to an interval. Keep both characters in the coefficients. Split the shorter side n into blocks of length `J=⌊p^.01⌋`, use Cauchy in m on each block and expand the square. For a nondiagonal pair the m sum over the intersection interval costs `≪√G+M₁/√G`, `G≍F|n−n′|/N₁`, again by second derivatives. Here `G≫p^.26` and `G/M₁²≪p^(−.21)` since `N₁≪p^.245`. The diagonal costs `O(M₁)` per n. Summing blocks gives `≪Q p^o(1)(J^(−1/2)+p^(−.05))`, enough. This proves (7.2).

**Proof of (7.1).** Fix a single class of `e=W h`, given by

* `h≡1 mod W`, `4W h b²≡−p mod R`, and h in one unit class modulo D such that `(−W h p/D)=1`.

Let `H=E/(R D W²)≥Q/T^35`, `G=4bW`. First count with d²|h for `d≤T^25` coprime to RDW. Then `N/R` runs along one progression of step `l=4b² D W² d² ≤4T^79` in an interval `(V₀,V₁]` of length `lH/d²`, both endpoints `∼p/R`. For q in the desired class `q≡−1/R mod G` (hence 3 mod 4), split further by q modulo l; `G|l`. Divisibility by q asks for an integer S in `(V₀/q,V₁/q]` in a single progression mod l determined by that q digit. The number is `H/(q d²)` plus two signed sawtooth functions with arguments `V_i/(l q)` minus a constant depending on q mod l. Use nonnegative prime weights `Λ(q) 1[(q/p)=−1]` on each reduced class. The total weighted error is

    ≪ Q/T^80 + l log p · p^(.49−.00012)

by the degree `⌊T^80⌋` Vaaler majorant/minorant of the sawtooth (or the weighted discrepancy inequality, including endpoint masses). The constant error sums over the partition of q only once. Nonzero frequencies have `z=jV_i/l`, `1≤j≤T^80`, within (7.2), and the class projector is an average over ψ modulo l. The log absorbs the coefficient sum. Prime-power contributions may be removed at cost `O(√Q log² Q)` since the interval length in S units divided by l is `<1`; the same bound suffices for the main term. All estimates are uniform in d.

Now sum with μ(d). The main term is

    H · (Σ_{d≤T^25,(d,RDW)=1} μ(d)/d²) · Σ_{q prime in the signed G-class} (log q)/q ≫ H/φ(G).

The first factor in parentheses is bounded below by the convergent Euler product for `1/ζ(2)` up to a vanishing tail; the last estimate follows from the smoothed explicit formula of §5 (GRH), since `G≤4T^13` and the p twist of a character mod G is nonprincipal. The summed errors are `o(H/G)` by the exponents above. Larger d cost `O((H/T^25+√E) log p)` by counting h in the progression and using at most two such prime divisors per `N/R<2p`; this too is `o(H/G)`. Thus h is squarefree and coprime to W. Dividing by `2 log(2Q)` gives the claim, uniformly, without averaging p. ∎

### 7.1. Normalization and the other orientation

Use JOINT §§4–5 at `44cb85c03`, with `r=(N−1)/4`, `s=eb²`, labels k=A,S, both 3 mod 4. Set `J_k=(s,C_k)`, `E_k=s/J_k`, `L_k=(r,X_k)`, `B_k=r/L_k` with `C_k=(k+1)/4`, `X_k=(p+k)/4`. The static test `s|C_k²` is equivalent to `eb|C_k` **even when e and b overlap**, by squarefreeness of e and taking ceilings of half the valuations. Without squarefreeness, writing `e=e₁u²` with e₁ squarefree changes the actual price to `e₁ub`; one cannot just discard u. Thus (7.1) pays bW at A but need not pay the remaining h. At S, static payment would ask `S≡−1 mod4eb`. The complementary class for the A test is instead `S≡−p mod4eb`, since `AS≡p mod4eb`. There is no automatic conversion.

**Both prices at actual factors (elementary).** All pairs (7.1) have `B_A,B_S≫p^.48`. For each fixed auxiliary choice in (7.1), all but `O(p^.47)` pairs also have `E_A,E_S>p^.22`. This is a fixed-p comparison with the JOINT charges, not just a count of the unpriced congruences. Indeed `X_k−r=C_k−s`, and `s≪Q/T²` whereas `k≫Q T²` and `k≪p^.51`. Thus the nonzero difference bounds `L_k≪p^.51`. For the static test put `u=E_k, v=C_k/J_k`; then

    k | p v+u,       v/u=C_k/s ≪ p^.021.

This follows from `k|p+4s`, `4C_k≡1 mod k`, `(J_k,k)=1`. For `u≤p^.22` there are `O(p^(.44+.021))` ordered pairs (u,v). Each has `p^o(1)` possible k by the divisor bound, and then `s=u C_k/v`, e and the other label are fixed, yielding the asserted count. In particular no collision among two low moving charges from these orientations is forced. A paid label, if produced, has `E_k≤√s` or `B_k≤√r`, so the last bounds by themselves do **not** preclude payment. In fact for A the sharper `B_A≫p/A≫p^.509` already precludes moving payment. At S, moving payment requires `r | (C_S−s)²`, with nonzero quotient `≪p^.02`. The squarefree part of r must then divide this quotient. But all r lie in an interval of length `O(Q/T²)=o(√p)` near p/4; each squarefree part a gives at most one such r, since consecutive `a j²` there are separated by `≫√p`. Thus at most `O(p^.02)` distinct e could pay via S on the moving side. The static equivalence gives a stronger bound on the count of actual static payments: for k paid, `v₀=C_k/(eb)≪p^.021` and `k|p v₀+b` by multiplying `k|p+4eb²` by v₀. Hence `≤p^(.021+o(1))` such pairs for fixed b and R, since k and v₀ recover e. This upper bound does not force any.

## 8. Original sizes: the collective logarithmic test

Here return to §5's scale, **not** §7's. Take `Q=p^(1/4)`, `T=Q^.001=p^(1/4000)`. Choose primes R,D in `[T²,2T²]` distinct, `R≡1 (4)`, `(R/p)=1`, and `T^8≤b≤2T^8` divisible by D and prime to R. Fix them. For `T^33/2<e≤T^33`, take the single class modulo R giving `R|N=p+4eb²`. Call the resulting set of integers `n=N/R` the progression; its step is `L=4b²`, coprime to every member, and its real length in steps is `H=T^33/(2R)≍T^31`. Call e good when it is also squarefree and satisfies `(−ep/D)=1`.

**Log lemma (conditional on the standard exponent pair conjecture, EPC, only for the upper cutoff extension; GRH for choosing R as above).** At least `.1H` good e have a prime divisor of n **above** `T^40`, for all sufficiently large p. In particular that prime times R exceeds `4eb`, so the last congruence is no longer excluded by a price bigger than the divisor. Without EPC the same conclusion with cutoff H needs only elementary inputs after choosing the parameters. Neither result puts that prime into `[Q,2Q]` or gives either of its signs. The point of the extension is crossing the price `4eb/R≍T^39`, not reaching the assigned band `Q=T^1000`.

*Proof.* The elementary squarefree sieve used in §5 on the allowed classes modulo RD leaves at least `.17H` good e (liminf ≥`(2−ζ(2))/2`). Thus the log of the product of their n is at least `(.17·3998+o(1))H log T`. Charge the following upper bounds even over the **entire** progression. Prime powers with base `l≤H` cost at most

    H Σ_{l≤H prime} log(l)/(l−1) + O(π(H) log p) = (31+o(1)) H log T

by counting at most `H/l^j+1` in each class and Mertens. This gives the elementary assertion, since each n contributes ≤log p for large p.

For the extension assume EPC in its usual exponent-pair sense: for every ε>0 pairs arbitrarily close to `(0,1/2)` are available. The only application is to reciprocal or inverse-square phases and their translates on dyads: for `f(x)=F ((x+θ)/U)^(−a)` with `a=1,2`, `0≤θ≤1`, `U≤|F|≤T^5000`, `U` between fixed positive powers of T, `x≍U`, the sum of `e₀(f(j))` over integers j in a subinterval is `≪_ε T^ε √U` (choose the first coordinate sufficiently small before taking p large). All frequency truncations below remain in this range. There is no prime-sum extrapolation of EPC.

**Medium bases, first powers.** For `H≤X≤Y=T^40`, take a dyad `[X,2X)`. Weight each integer m there by the number of n divisible by m. For `d≤T^4` prime to L the sum with `d|m` is

    H log(2) φ(L)/(Ld) + O_ε(H τ(L)/X + X/(d T^16) + T^ε √(XL/d)).          (8.1)

Indeed restrict to `(m,L)=1`. The main term before summing is `H/m`; use inclusion-exclusion on L. In each unit class modulo L, `n=mj` asks that j lie in a fixed class mod L in an interval with endpoints `V_i/m`, where `V_i` are the endpoints of the progression in n units. As in §7 the sawtooth phases are `h V_i/(Lm)` minus a constant. On the step dL, the length is `≍X/(dL)`, the phase size `≍h p/(RLX)`; apply EPC up to `h≤T^16` and Vaaler. Summing the square-root errors over at most L classes costs the final term of (8.1). Rounding the intervals or using partial dyads does not affect the argument (full dyads suffice for this upper bound).

Use the elementary Selberg upper-bound sieve on these m with squarefree weights supported up to `Z=T²` prime to L and local densities `1/l` for primes not dividing L. The main term is bounded by the unrestricted main term divided by `G=Σ_{j≤Z,(j,L)=1} μ²(j)/φ(j)`. For clarity, the quadratic form `Σ λ_a λ_b/[a,b]` equals `Σ φ(j)(Σ_{j|a} λ_a/a)²`; choose the inner sums for squarefree j prime to L to be `μ(j)/(Gφ(j))` on this support, zero elsewhere. Inversion gives `λ_1=1`, `|λ_a|≤a/φ(a)` and objective `1/G`. The square majorizes primes in the dyad. Also `G≥Σ_{n≤Z,(n,L)=1}1/n≥(φ(L)/L)log Z`, grouping by radical for the first inequality and extracting the L-supported part for the second. The errors in (8.1) summed over d≤T⁴, even multiplied by the `T^o(1)` lcm multiplicity and weight bound, are `o(H/log T)` (the square-root term totals `≤T^(30+o(1))`). Thus each dyad costs at most `(1+o(1))H log(2)/log Z` prime occurrences. Summing `9 log T/log(2)+O(1)` dyads through Y and multiplying by `log(2Y)` gives at most `(180+o(1))H log T`.

**Medium bases, repeated powers.** Do not pay for them by assigning log p to every first occurrence. If `H<l≤Y` and `l²|n`, then some integer multiple of l² lies in `[p,p+O(T^49)]`. Forget even primality, progression and b. On a dyad `[X,2X)` the number of such pairs (base, multiple) is `≪_ε T^49/X+X/T^25+T^ε √X`, by the two endpoint sawtooths with inverse-square phase, EPC and truncation `T^25` (a possible equality at p costs nothing since p is prime). This is `o(H/log T)` on every dyad; paying log p per pair suffices. Subtraction leaves more than `.1H log p` above Y, as claimed. ∎

## 9. R1c checks and decision

**Replay (EVIDENCE, single engine).** `(ulimit -v 1000000; timeout 60 uv run --offline --no-project python -B scripts/z90_bridge_reversal.py)`. Scaled-down §7: `Q=⌊√p/2⌋`, `E=⌊Q/50⌋`, `b=D=3,R=5`, W=1 or 7. Enumerate q first, recovering e by `4eb²≡−p mod q`, then test the full (7.1) equalities and both orientations, including the static and moving square tests and the integer triple for any static hit. This tests the algebra, not the asymptotic exponents. W=7 gives no rows here. At W=1 the numbers of rows at `40524390481,11119687681,3153419441929,6955940568721` are `1,0,5,5`. The first is a constructed positive control, `p=5·120331·67355−36·2279`, with A paid at `e=2279,f=22`. At `3153419441929` both minimum static charges are 19181 and both minimum moving charges are 87595003679. At `6955940568721` they are respectively `1371,14167,34097755991,289830896921`. No other payment in the panel. This last number is an R₈ zero, not an ES failure.

|Screen|§§7–8|
|---|---|
|F1 odd squares|The signed q supply in §7 would need a nonprincipal p twist; no eligible q at a square. The size estimate in §8 alone is not a sign argument.|
|F2 numerator 8|The signed factor and charge bounds force no actual solution; §7 does not impose even normalized level.|
|F3 composite zeros|No assertion of the prime character estimate for composite p. The square-price equivalences are elementary.|
|F4 restricted zeros|The controls include the last reported II₁ zero and an R₈ zero; neither forces sparse paid labels.|

**Quantified opening, then stop R1.** There is genuine fixed-p room to impose auxiliary congruences: e.g. (7.1) allows any W prime of size through `T⁴`, bW is paid, and one still gets `≫p^.48998` actual e. But `h=e/W≥Q/T^24` is left, and *all* exact static payments on these labels combined cost at most `p^(.021+o(1))` pairs for fixed b,R. No relative-density argument on this supply can do the job. At the shorter original e-scale the conditional logarithmic test crosses the size threshold but not the interval or class. These are different conclusions, neither an implication to eventual ES. Repeating the same discrepancy analysis with smaller errors is not a promising next round.

**R2 candidate (not proved).** Reverse the direction of GRH: from simultaneous misses try to manufacture an odd Dirichlet character obstruction at *one common conductor*, rather than ask for prime distribution on a bespoke locus. For an odd common M and each `k|M`, `k≡3 mod 4`, `k<p`, lift the divisor residues of `(p+k)/4` to the units mod M by full inverse image (use just the preimage of the residue set, not arbitrary integer divisors mod M). A miss makes this set disjoint from its negative, so its indicator minus the reflected indicator is a nonzero odd function. The precise contradiction to target is a unit odd vector in this group algebra with Rayleigh quotient ≥1/2 for the symmetrized average of translations by primes `l∤M` weighted by `log(l) w(l/Y)`, `Y=C log²M`, fixed smooth nonnegative w in `(1/2,1)` with positive integral and sufficiently large absolute C. Indeed all eigenvalues on the odd subspace have absolute value <1/2 by the very same GRH explicit formula as §2, uniformly for large M (imprimitive factors deleted). The new step would have to be a **joint** lower bound for that quotient from the arithmetic of misses, not an any-order inverse claim at a single k (`Z52D_FOURIER.md` §§3.4–3.6). First hostile test: compute the lost correlations on projecting to nested moduli and the cross terms between incomparable k. A prime l dividing one row gives no translation control on the others, and mere oddness supplies no large quotient. A fixed M or a proof using only small prime factors is not proposed. This is a direction for an attempted contradiction, not an additional distribution hypothesis.

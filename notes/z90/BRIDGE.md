Result: At fixed p, varying the CRT product and cancelled part together pays both factors exactly except for one prime digit, with ≍log³Q distinct winning replacements each at a positive proportion of primes at scale Q. Label: PROVED rel. Dirichlet GRH, PNT and Brun–Titchmarsh for §§2,5–6; Assessment of transfer; finite tests EVIDENCE
Scope: Hamming neighbors preserving the quadratic sign, not the original p. No conditional proof of eventual ES.
Review: none
Triage: NULL pending transfer
STATUS delta: none

# BRIDGE — forcing a positive split coupling

## 1. Directional test

Fix a prime p ≡ 1 mod 8. Use the actual CM set of integral matrices `[A,B;B,C]` with `AC−B²=p`, `A>0`, `A≡3 (4)`, `2|B`, represented by `z=(B+i√p)/A`. Include all bases, not just reduced ones. For each f≥1 consider the vertical geodesic `Re z=1/(2f)`. Write d for hyperbolic distance to the geodesic.

**Quantized tube lemma.** Any point in the *open* tube `sinh d < 3/(2f√p)` gives ES(p). Indeed `2f√p sinh d=|2fB−A|`, and the signed integer inside the absolute value is 1 mod 4, so it is 1. Thus B=2b>0, `A=4fb−1`, `A|p+4b²`. To check positivity directly put `D=f C−b`; then `4bD=p+C` and `b+D=fC`, hence the positive denominators `bD,pbf,pDf` work. Conversely every hit of (II.b) at e=1 of `notes/z84/GEOM_LATTICE.md` Thm 1 gives exactly that inner shell (`sinh d=1/(2f√p)`). This sharpens the shell interpretation of `notes/z84/GEOM_LATTICE.md` Prop 6 and §14 (their middle coefficient equals −2B up to sign convention). The factor-three gap here uses the marked 4-condition, not a reflected signed solution.

A bad p therefore creates simultaneous empty tubes, not merely a missing point of an averaged distribution. For `p≡1 (8)` and `p∤A` (automatic on the inner shell, since `p|A` forces `p|B`), any odd prime r|A has `(r/p)=(-1/r)` by `−p=B² mod r`, so A carries negative sign. At coprime odd squares that sign is impossible. The tie is precision transverse to an entire geodesic, at *one discriminant*. I am testing whether passage to various bases can convert this to ordinary covering of balls (compare `CONDITIONAL_ES.md` §§2,4,5,7 and `notes/z84/GEOM_LATTICE.md` §§6,8); the latter works with isotropic neighborhoods, whose area is quadratic in the radius, not linear. Merely positing the displayed covering is not a standard conjecture.

## 2. Positive approach from the cusp, not by equidistribution of the CM set

**Lemma (relative to Dirichlet GRH as in `notes/z84/LIT_SCOUT.md`, unrefereed).** Put `R=C₀ log² p` with an absolute sufficiently large C₀. At every sufficiently large prime `p≡1 (8)` there are `≫R/log R` distinct prime leading coefficients `r∈[R/2,R]` in the marked set, *each* giving:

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

## 5. R1b: the cancellation factor can be paid — one missing prime digit

Use the **standard** Dirichlet GRH (every primitive Dirichlet character, all its nontrivial zeros on Re s=1/2, cf. §2). No hypothesis about equidistribution of roots, digit profiles or ES. Fix any sufficiently large prime `p≡1 (8)` and any real `(log p)^2000 ≤ Q ≤ p`. Write `T=Q^(1/1000)`. Call q eligible if it is prime in `[Q,2Q]`, `q≡3 (4)` and `(p/q)=−1`. For an eligible q consider the following set H(q) of **distinct** unit digits modulo q:

* `a=−4eb² mod q`, `e∈[T^32,T^33]` squarefree, `b∈[T^8,T^9]`. There are odd squarefree `R∈[T²,T⁴]`, `(R/p)=1`, `R≡1 (4)`, and a prime `D∈[T²,T³]`, `D|b`, `D∤eR`, `(-ep/D)=1`, such that

      R | p+4eb²,          A=qR ≡ −1 mod 4eb.

**Theorem.** Uniformly in that range, `|H(q)| ≍ log³Q` for `≫ Q/log Q` eligible q. In particular this counts a logarithmic cube of distinct replacements at each such q, not just triples over one replacement. Every such digit is a nonresidue. Every positive n agreeing with p mod RD and with a mod q has ES, *with the specified cancelled factor D*. If the original p fails, `(p mod q) ∉ H(q)` simultaneously for all q. This theorem concerns a sufficient Type II family, not necessity.

**Actual payment.** Put `b=Dt`, `f=(A+1)/(4eb)`. For any such n we have `A | n+4eD²t²`. Choose an even U divisible by A with `eU²≡−p mod D` (possible by the split condition). Then `X=U+2Dt`, `Y=U−2Dt` are even CRT roots of `eZ²≡−n mod M=DA`, with `gcd((X−Y)/2,M)=D`. The twist of t by D² is *retained*: `4eDt|A+1`, not just `4et|A+1`. Neither factor is negligible. For `s=(n+4eb²)/A`, `d=fs−b`, we have `4ebd=n+s`, `b+d=fs`; the positive triple is `ebd, nebf, nedf`. This is the general e version of §1, cf. `notes/z84/GEOM_LATTICE.md` Thm 1. For the actual p the two signs at q can always be formed, since `(-e/R)=(p/R)=1` and `(-e/qR)=−1` (the Kronecker character has conductor dividing 4e and is odd). Thus `(-e/q)=−1=(a/q)` and `(-ep/q)=1`. But requiring the *actual* half-difference 2Dt with opposite signs at q forces `p≡a mod q`, stronger than the sign. This is the unpaid digit.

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

Indeed each dyad contributes `≍log²Q` to the sum of removed fractions (upper by Cauchy and the second moment); every removed fraction is `≪ Q^(.051−1)` since `4eb²≤4T^51`. There are `≍log p` dyads. Thus a single ES failure would prescribe a surviving word of digits in an exponentially small fraction of a sign fiber, but **not** make the fiber empty. The q product itself has log of order `√p` for a maximal sequence of these dyads by PNT with the two signs (§2), far above `log p`. The estimate is for independent replacements, not for averaging p or for a random interpretation of its own digits. The sign supply is real at this p; the relative primality of the changed integer is immaterial to the identity.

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

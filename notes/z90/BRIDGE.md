Result: For every sufficiently large prime p≡1 (8), ≫p^.48998 levels e have an actual prime q in (p^.49,2p^.49], (p/q)=−1, qR|p+4eb², but the A-class qR≡−1 is imposed only mod 4bW≤4T¹³ (T=p^(1/10000000)), leaving e/W≥p^.49/T²⁴ unpaid (§7). Label: PROVED rel. Dirichlet GRH, PNT, elementary square sieve, Brun–Titchmarsh, Weil, Vaughan, second derivative and Vaaler as specified in §§2,5–7; §8 cutoff extension CONDITIONAL on EPC for shifted dyadic reciprocal and inverse-square phases as specified there, using Selberg's sieve; Assessment of transfer; finite tests EVIDENCE
Scope: §5 supplies ≍log³Q sign-compatible replacement digits at each of ≫Q/log Q eligible q, not the original digit q|p+4eb². §7 gets actual divisibility by changing sizes, without forcing 4eb|qR+1. No conditional proof of eventual ES. R2a: common-conductor support, packet and cotangent bounds PROVED (rel. PNT, Pólya–Vinogradov, and for §10's small eigenvalues Dirichlet GRH); no Rayleigh lower bound from full failure. R2b: exact joint recovery and positive-semidefinite constraint PROVED (family sizes rel. Shiu, Mertens and PNT in fixed progressions); no contradiction to the constraint. R2c: §17 arithmetic saturation PROVED rel. Dirichlet GRH, PNT and divisor bound; §18 twin masks PROVED rel. Dirichlet, prime-input version CONDITIONAL on Dickson. §19: elementary reuse, also PNT in progressions and Linnik, simultaneous two-factor packets CONDITIONAL on Dickson. §§20–25: for every pair of primes p≡1 (8), q≡7 (8), (q/p)=−1 the twist pq has rank one and marked points exist, PROVED rel. Tian Thm 1.3 and Lemma 5.1; simultaneous divisibility and orientation control PROVED rel. also to standard elliptic reduction, 2-descent, Mordell–Weil, and the prime ideal theorem in narrow ray classes. No BSD or general congruent number conjecture needed. §§26–27: composite descent and orientations PROVED rel. Tian and the §22 inputs; §28 exact carrier prescription on a Tian path CONDITIONAL on Schinzel H (two quadratics suffice); squarefree control without a graph prescription elementary. No global ES claim.
Review: §§1–6 cross-model (Opus `data/z90/xreview/REVIEW_BRIDGE_OPUS.md`, reviewed 799336ecb, R1–3 wording fixes incorporated); §§7–9 cross-model (Opus `data/z90/xreview/REVIEW_BRIDGE_R1C_OPUS.md`, reviewed f1b05e8f0, RC1 incorporated); §§10–13 cross-model (Opus `data/z90/xreview/REVIEW_BRIDGE_R2_OPUS.md`, reviewed 018ee817f, RS1 incorporated); §§14–16 cross-model (Opus `data/z90/xreview/REVIEW_BRIDGE_R2B_OPUS.md`, reviewed 4b12d84bb); §§17–18 cross-model (Opus `data/z90/xreview/REVIEW_BRIDGE_R2C_OPUS.md`, reviewed e9de73b0c, §F clarification incorporated); §§19–21 cross-model (Opus `data/z90/xreview/REVIEW_BRIDGE_R3_OPUS.md`, reviewed 740687d9f, Tian upgrade in c3657df31); §§22–25 and Tian upgrade cross-model (Opus `data/z90/xreview/REVIEW_BRIDGE_R3B_OPUS.md`, reviewed c3657df31); §§26–29 cross-model (Opus `data/z90/xreview/REVIEW_BRIDGE_R3C_OPUS.md`, reviewed 10b2bca1f, O1 applied)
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

## 10. R2a. Primitive support under arbitrary cancellation

Fix a prime p≡1 (4). Use an odd common conductor M coprime to p, and any family of rows `k|M`, `k≡3 (4)`, `k<p`. Write `X_k=(p+k)/4`, `V_k={a mod k : a|X_k, a>0}`. A Type II miss at k says `V_k∩(−V_k)=∅`: opposite divisors give the positive split of `k/(pX_k)` (`Z52D_FOURIER.md` §1). On a miss let `f_k=1_{V_k}−1_{−V_k}`, inflated to `G_M=(ℤ/M)^×`; `||f_k||²=2|V_k|/φ(k)` in uniform probability. Norm alone is **not** a translation correlation.

**A common phase fixed by p (PROVED).** All rows satisfy `f_k(x)=f_k(c/x)` for `c=p/4 mod M` by pairing complementary divisors, even when some residues occur many times. Thus `f̂_k(χ)=χ̄(c) conjugate(f̂_k(χ))` with the conjugated-character Fourier convention. All nonzero contributions at a given χ are collinear over ℝ, not necessarily of the same sign. Every real χ with `χ(c)=−1` disappears from **every** row. In particular at forced k, `(p/k)=−1`, the odd Jacobi character at k is absent, not a witness. This differs from the signed exponent-box kernel in `Z52D_FOURIER.md` §3.2; here the ordinary divisor support (or its multiplicity function) is paired before taking powers.

**Cross terms (PROVED).** Let `P_c` hereafter denote conditional expectation to modulus c, `Π_d=Σ_{c|d} μ(d/c) P_c` the primitive projector at d. For `c|k` put `n_{k,c}(x)=#{a∈V_k:a≡x (c)}−#{a∈V_k:a≡−x (c)}`. With `T_l f(x)=f(lx)` for a unit l, `g=(k,k′)`,

    ⟨f_k,T_l f_{k′}⟩ = φ(g)/(φ(k)φ(k′)) Σ_{x∈G_g} n_{k,g}(x)n_{k′,g}(lx).

Indeed the two lifts are independent conditional on the common digit by CRT, and the conditional means are `φ(g)n/φ(k)` and its analogue. At primitive d the cross term vanishes unless `d|g`; then take the Möbius combination of the right side evaluated at c|d in place of g. In particular coprime rows do not exchange any mass. For a single miss the fraction of energy pulled back from modulus `c|k` is at most `2|V_k|φ(c)/φ(k)` by bounding the absolute counts. This last estimate need not be summable over many rows and does not survive division by the norm of an arbitrary cancelling combination.

**Rectangle lemma (PROVED).** Let `F=Σ_k α_k f_k`, coefficients arbitrary, and `g_d=Π_d F`, read on `G_d`. Let `s_d` be the size of the union of the images of `±V_k` in `G_d` over the rows with `d|k`. For `d>1` one has

    ||g_d||₁ ≤ 2^ω(d) √(s_d/φ(d)) ||g_d||₂.                         (10.1)

In particular every Fourier coefficient has this upper bound. This is relative to the **projected norm**, even if the Gram matrix of the rows is singular. To see it, rows with `d∤k` contribute no primitive coefficient. The sum of the others conditioned to d, say h, is supported on at most s_d points. The primitive projector is the product over primes r|d of `I−P_{d/r}`. Given the lower digits `mod d/rad(d)`, the top digits are independent uniform on their local fibers (size r or r−1), and each factor subtracts the mean in one coordinate. Form a random rectangle by taking two independent copies of each top digit given the same lower digits. Write Δ for the alternating sum on its `2^ω(d)` corners with initial sign positive. Then `Δh=Δg_d`, and the conditional expectation of this sum given the first corner is g_d there. Also `E|Δg_d|²=2^ω(d)||g_d||²` because any two different corners have at least one independently resampled coordinate with zero conditional mean. The probability of a nonzero difference is at most `2^ω(d)s_d/φ(d)` by the support of h. Jensen then Cauchy–Schwarz proves (10.1).

**What a common-conductor argument would have to produce.** Take `Y=C(log M)²`, C fixed positive, a fixed nonnegative smooth w compactly supported inside `(0,1)` with positive integral, and average `(T_l+T_l^*)/2` over primes l∤M with probability weights proportional to `log(l) w(l/Y)`. Call this operator P. For any fixed δ,η>0, uniformly for `d|M, d≥M^δ, s_d≤d^(1/2−η)`, as M grows,

    ||P g_d||₂ = o(||g_d||₂).                                        (10.2)

This statement is **unconditional**, relative to PNT, and applies even to signed combinations of the actual rows. Let `j=⌊log(d/2)/log Y⌋`, so products of j test primes are below d. For the complex average λ(χ) of χ(l), before taking real parts, the mean of `|λ|^(2j)` over characters modulo d is at most `j! (O(log Y/Y))^j`: equality of two products modulo d entails integer equality, only permutations count, and the largest prime weight is `O(log Y/Y)` by PNT (discarded primes cost `O(log M)`). The bound is `d^(−1/2+o(1))` or smaller, uniformly since `log d ≍ log M`. Thus the number of characters with `|λ|≥ε` for fixed ε>0 is `≤d^(1/2+o(1))`. By (10.1) those characters take at most `d^(−η+o(1))` of the primitive energy. Let ε decrease after M grows. This proves (10.2).

The structural restriction is **unconditional** (10.2): if `log M/(log p/log log p)→∞`, all conductors d≥M^δ have negligible operator norm on the indicated projected vectors for any fixed δ>0, by the divisor bound. A contradiction in that regime would have to arise at smaller conductors from the misses themselves. For `1<d<M^δ` the smoothed explicit formula under Dirichlet GRH bounds every odd eigenvalue in absolute value by `O_w(δ/√C)+o(1)`: use the conductor d, not M, for the primitive character and charge the other excluded primes `O(log M)` before normalization. If `log M≫log p` then `s_d≤2τ(M)max τ(X_k)=M^o(1)`; more generally this holds whenever `log M/(log p/log log p)→∞`. Thus the Rayleigh quotients on the entire row span then tend uniformly to zero relative to GRH, by taking δ arbitrarily small. Compared with the direct GRH upper bound `O_w(1/√C)`, it works even for small fixed C. To try to contradict GRH at fixed large C by forcing a positive constant Rayleigh quotient, the large-d sector must escape the sparsity estimate, or the argument must force a correlation already on some small conductor. For any fixed δ and η and M large, the former requires an individual row with `|V_k|≥d^(1/2−η)/(2τ(M))` at a contributing `d≥M^δ`; just producing many different rows with nonzero projections does not suffice. This is about the indicated vector strategy only, not a necessary condition for ES.

## 11. Actual cross terms: shared divisors and the complement

The phase constraint of §10 admits a concrete test where the *whole packet* misses and includes forced rows. Let `D=p^(3/4)`, `H=⌊log p⌋`, use `D<d≤2D`, `d≡3 (4)`, and all `k=dh` for `h≤H`, `h≡1 (4)`. Put `M=d·lcm(h)` over those h, so `log M≍log p` by the elementary Chebyshev bound, and take P as in §10. In this section abbreviate `X_{dh}` to `X(h)`. No divisibility between h and d is assumed or excluded.

**Packet lemma (PROVED rel. PNT, divisor bound, Pólya–Vinogradov for the sign count).** At every sufficiently large fixed p, outside `o(D)` choices of d, *all* these rows miss. For all `l=1` or primes l tested by P, their cross terms are **nonnegative** and exactly

    ⟨f_{dh}, T_l f_{dh′}⟩ = 2/φ([dh,dh′]) ×
        (# {a|X(h) : la|X(h′)} + 1[h≠h′] # {a|X(h′) : la|X(h)}).

Nevertheless `|⟨F,PF⟩|=o(||F||²)` uniformly for every combination in this packet. One may require `(p/d)=−1` on `≫D` such d: by reciprocity and Pólya–Vinogradov on this progression roughly half qualify. In particular every square h in these packets gives a forced row, including h=1. These are simultaneous misses at growingly many rows, **not** at all k, and give no evidence for ES failure.

*Proof.* Take all integers `1≤l≤L=C′(log p)²` coprime to d (C′ fixed large enough for Y). We show that for almost all d, if `x|X(h)`, `x′|X(h′)`, and `x′≡σ l x mod d` with σ=±1 then σ=+1 and either `x′=l x` or `X(h)/x=l X(h′)/x′`. Indeed both x,x′ small (≤ their respective square roots) give the first alternative immediately since `L√p=o(D)`. Both large give the second by the complement involution modulo d.

For the mixed case write `x=a` small and `x′=X(h′)/b` large with b small. Then `x′=j d+σ l a`, `0≤j≪p/(bD)` since `la<d`. Zero gives exact equality. Otherwise

    p = 4σ l a b + d(4bj−h′),     a | 4bj−h′+h.

The divisibility follows by reducing `p+dh` modulo a and using `(a,d)=1`. The coefficient of d is nonzero (else p divides a product of smaller factors). If the right side of the divisibility were zero then `4bj≤H` and `p+dh=4σ l a b` would be too small in absolute value. Thus each b,j leaves `p^o(1)` choices of a, and these fix d. In the other mixed case `x=X(h)/a` large and `x′=b` small, write `l x=j d+σ b` with `0≤j≪l p/(aD)`. For j positive use

    l p = 4σ a b + d(4aj−l h),     b | 4aj−l h+l h′.

Again the coefficient cannot vanish, and vanishing of the integer on the right would give `a≤l H/4`, `l(p+dh′)=4σ a b`, impossible. These two counts together exclude `≪p^(1+o(1)) H² L² /D=o(D)` values after summing h,h′,l, both signs and the small denominator b or a. No independence of rows or of their actual factors was used.

At l=1 this excludes opposite residues even mod d and proves injectivity within each row. Each exact positive equality also gives the congruence modulo `g=(dh,dh′)` since `X(h)≡X(h′) mod g`. Both equalities can occur together only when h=h′, when they are equivalent. Thus CRT gives the formula including its factor two for the reflected copies. For h≠h′ a direct equality uses `a|(h−h′)`; the complementary one has the same restriction on the smaller complementary divisor. In particular Gram entries can be positive just from endpoints, but both translated terms for prime l are zero unless `l|X(h)X(h′)`.

Finally for these unit primes the total logarithmic weight of the union of such prime divisors has mean `O(H log L+HL/D)` over d (sum over h,l, noting `l∤h` when l is a unit modulo M, so at most `D/l+1` choices of d). This is `o(log²p)`. For all but `o(D)` d the fraction of total operator weight is therefore o(1) by Markov and PNT; Cauchy–Schwarz bounds the contribution of *each* such translation by `||F||²`. This step also holds for arbitrary complex coefficients and does not divide by a Gram lower bound. ∎

## 12. Change direction: project a long progression onto one small d

Here there is **no** cost of taking the lcm of h. We push even rows whose modulus does not divide the testing conductor down to d. We can compute the entire pooled vector rather than estimate its odd norm. Use divisor **multiplicity**, not support, and fixed `δ>0`, `d≡3 (4)`, `d→∞`, `d≤p^(1/2−δ)`. Take `c=p/4 mod d` and all `k=dh≡3 (4)` in `(p/2,p)`. There are `H+O(1)` rows, `H=p/(8d)`. Put

    F(x) = H⁻¹ Σ_k Σ_{a|X_k} (1[a≡x (d)]−1[a≡−x (d)]),    x∈G_d.

This is the sum of the signed **pushforwards** (each divisor contributes one, with no division by the fiber size). With counting rather than probability norms for this paragraph:

**Cotangent law (PROVED, elementary + PNT for the translation weights).** Uniformly in p,d,

    ||F − B||₁ ≪ d/√p,         B(x)=b(x)+b(c/x),        b(x)=(π/d)cot(πx/d).

If the row k=d misses, `c≠−1` (else X_d and 1 are opposite), so `||F||₂≫1`. Nevertheless for P as in §10 at `M=d, Y=C log²d`,

    |⟨F,PF⟩| / ||F||₂² ≪_w log³(2Y)/Y + d/√p.                         (12.1)

This accounts for all primitive conductors and their overlap for this vector. No cancellation conjecture on shifted divisors is needed.

*Proof.* Pair divisors at `√X_k`, counting each square midpoint with half weight before adding the reflected term. For each `a≤√(p/2)`, `(a,d)=1`, `a|X_k` is one class of h modulo `4a` since `dh≡−p mod4a`, already imposing `h≡1 (4)`. Restrict further by `a²≤X_k`. Its count is `H W(a)/a+O(1)`, where W is the fraction of the real k interval `(p/2,p)` satisfying that restriction. W decreases from 1 through `[√(3p/8),√(p/2)]` to zero, and midpoint corrections cost O(1) per a. After normalization and pairing, the total rounding cost in ℓ¹ is `O(√p/H)`. The unweighted signed sum of `1/a` in classes ±x is exactly b(x) by the partial fractions for cotangent. The difference on inserting W is `O(1/√p)` per x by summation by parts (partial sums of the difference of class indicators are bounded by 1). Reflection permutes the units. This proves the norm estimate. At x=1 we have `b(1)=1+O(d^(−2))` whereas `b(c)≥−1/2` unless `c=−1`; this gives the lower bound. Also `|b(x)|≤1/min(x,d−x)` for `1≤x<d`. Cut b and its reflected copy at distance `Y²` from the endpoints **in their respective arguments**. The deleted ℓ² norm is `O(1/Y)`, the retained ℓ¹ norm `O(log(2Y))`, and the entire ℓ² norm `O(1)`. For large d each pair of units can be connected by at most one forward prime l≤Y, of weight `O_w(log(2Y)/Y)` by PNT. Apply this bound to the retained vector, and contractivity to the errors. ∎

The shared inversion phase is thus visible in the leading term at every fixed p. It is not created by simultaneous misses. On a miss no divisor cancels its opposite **upstairs**, but taking this first moment downstairs erases that distinction. In particular a strategy using just the many small conductors in this particular projection would have to manufacture correlations not present in the exact kernel.

## 13. R2a pressure tests and next question

**EVIDENCE (one lane, exact factorization and incidence checks; floating FFT, optimization and error sizes).** Replay separately:

    (ulimit -v 1200000; OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 80 uv run --offline --no-project --with numpy python -B scripts/z90_bridge_spectrum.py)
    (ulimit -v 1200000; OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 80 uv run --offline --no-project --with numpy python -B scripts/z90_bridge_spectrum.py --packet)
    (ulimit -v 1200000; timeout 60 uv run --offline --no-project python -B scripts/z90_bridge_pool.py)

Take `M=45045`, all indicated k coprime to the input n with `k<n`, keeping exactly the misses at k. There are 24 possible k. The test P uses `Y=round(4 log² M)=459` for illustration, not a GRH constant, `w(t)=exp(1−1/(4t(1−t)))` on `(0,1)` and zero elsewhere (smooth to the boundary; the tabulation does not use (10.2)). The script expands each **unit-normalized** row in all 17280 Fourier coordinates and checks the common phase (on coprime divisors for composite n) and real-negative vanishing. For each panel take medians over inputs with a nonempty family: `N` is the number of such inputs, `G` the squared norm of the sum divided by row count, `low` its energy fraction at primitive conductors `d≤√M`, `diag` the mean of the individual prime correlations, `sum` the actual Rayleigh quotient of the sum, `span` the maximum quotient over all linear combinations by the Gram pencil (discard eigenvalues below `10^−10`).

    panel                    N        G      low      diag       sum     span
    F4 star                 14    1.962     .750    −.0068    −.0085    .0510
    F4 G-star               38    1.982     .735    −.0055    −.0061    .0425
    F2 R8                   12    1.646     .679    −.0028    −.0053    .0409
    F3 composite           271    1.293     .889    −.0107    −.0145    .0219
    F1 nearby odd squares   64    1.991     .785    −.0085    −.0121    .0584

F4, F2, F3 are the files in `data/z58/screens/`; 14 composites have no eligible miss. F1 uses the first three lists with repetitions, replacing each n by a nearby odd square coprime to M (start at `floor(√n) OR 1` and increase the root by 2 as necessary). All their rows miss and no row has `(n/k)=−1`; e.g. at `332929` the unit rows for k=7 and 63 even coincide. At primes, the forced-only restriction gives a nonempty family on 10/14, 27/38 and 9/12 respectively, with median sum quotients `−.0066,−.0049,−.0060`. No 8/p claim follows. At `31121` (`Z52D_FOURIER.md`'s any-order control, not a test of k=43 here), using only `k>√M`, there are 11 missed rows and the span maximum is `.0211`. The panels are **not** known failures of ES and most include successful rows omitted from the calculation.

**An entire packet, not a postselected miss set.** At `M=20295=9·5·11·41`, `Y=393`, `p=3153419441929`, all twelve rows miss; `123,451,615,2255,4059,20295` are forced. `G=1.41086`, `low=.65367`, with fractions `.06527,.02206,.00229,.13850,.13127,.05588` at `d=3,5,9,11,41,123` respectively. The actual sum quotient is `−.00761`, the forced-only quotient `.00223`, and the two span maxima `.06450,.02069`. For comparison the largest signed odd eigenvalue is `.28811`. The nearby square `3153426572521` also misses all twelve; `low=.65888`, sum `−.01329`, span `.05922`. This detects real overlap and small-conductor support but no favorable coherent prime correlation. It is not a test at a hypothesized globally bad p.

**Arithmetic checks.** At `8813281`, for d=43,103,211,431 the §12 pooled divisor counts agree entrywise with the hyperbola progression formula using exact endpoints; the ℓ¹ errors divided by `d/√p` are `.625,.835,1.617,1.860`. Of 400 consecutive d≡3 (4) starting near `p^.75`, 397 satisfy the §11 no-opposite, injectivity and direct/complement count checks at the tested translations (1 and unit primes through 19); 3 do not. This checks examples, not the asymptotic exceptional bound.

**What survives.** The escape from §10 most worth testing is to keep a genuinely small d and project *many* larger rows without paying their lcm. The unweighted multiplicity first moment in §12 cannot do this: opposite divisors at different rows cancel after projection regardless of misses. Next test the centered second moment on d, subtracting the cotangent term before projecting. For `k=dh` write `z_h(x)=Σ_{a|X_k}(1[a≡x (d)]−1[a≡−x (d)])`. A concrete diagnostic is the prime-translation trace `Σ_h ⟨z_h−B,P(z_h−B)⟩` relative to the centered energy, expanded before projection by pairs of divisors of **one** `X_k`. A negative term at `a≡−l b (d)` is not forbidden by failure: only `a≡−b (dh)` is. The open question for this direction is whether incorporating the h-component of the pair can enforce an excess over the square controls without putting all h back into the conductor. One must distinguish a correlation due merely to shared integer factors (as in §11) from one due to actual simultaneous failure. No inverse theorem or contradiction to a standard input is asserted here.

## 14. R2b. Lossless reconstruction from low-order second moments

Take an actual row `X=(p+k)/4`, `3≤k<p`, `k≡3 (4)`. Partition k into **coprime** blocks `k=∏_{i=1}^m k_i` (prime powers for instance), and let `d_J=∏_{i∈J} k_i`. For each *unordered pair of distinct* positive divisors a,b of X, record the subset `S={i:k_i|a+b}`. Give each mask S mass `w(S)` equal to its number of pairs. These are simultaneous tests on exactly the same divisors, not independent samples. Let `n_J=Σ_{S⊇J}w(S)`. Here `n_∅=N=binom(τ(X),2)` and `n_[m]` counts the pairs that give genuine ES at this row. In particular any prime failure forces **no** full mask at any row. This is the Type II ratio test, not a necessity statement for ES.

**How the centered second moment enters.** On `G_{d_J}`, J nonempty, use counting measure. Let `v(x)=#{a|X:a≡x}`, `z(x)=v(x)−v(−x)` as in §13. Write `B` for the cotangent vector in §12 with this modulus (or any known center). Then

    2n_J = ⟨v,v(−·)⟩ = ||v||² − (||z−B||²+2⟨z−B,B⟩+||B||²)/2.

All divisors are units, so no diagonal is opposite. The first term is a second moment as well; the odd norm by itself need not distinguish an ordinary collision from a missing opposite. Equivalently `2n_J=Σ_χ χ(−1)|Σ_{a|X}χ(a)|²/φ(d_J)`. It would lose the joint information to sum over h in `k=d_J h` **before** reconstruction. We will not assume an estimate on any of these moments.

**Lemma (elementary integer reconstruction, PROVED).** Suppose `N<2^t`. The moments with `|J|≤t` determine the full histogram and in particular the exact integer `n_[m]`. To prove it, split on a coordinate. The two slices (that bit equal to 0 or 1) have known total masses from the degree-one data. Both have known moments through degree t−1 by subtraction. Reconstruct the lighter slice by induction: its mass is `<2^(t−1)`. Remove its complete histogram from the moments on all the other bits, leaving order t data for the remaining slice. Use induction on dimension, ending at dimension zero or zero mass. This works even when all higher-order correlations are unknown, and exhibits the role of **integrality**, not approximation. On abstract histograms the threshold is sharp: the even and odd classes of a `(t+1)`-cube each have mass `2^t` and agree through order t. This example is not claimed to be a divisor histogram.

**Odd-only variant with arithmetic tags (PROVED).** Put `ε(a)=(a/p)` and split the multiplicity vectors into `v_+,v_-` accordingly. By quadratic reciprocity on each factor of X, `ε(a)=(a/k)` (`Z52D_FOURIER.md` Lemma T; this includes 2). For pairs `ε(a)=+,ε(b)=−` count a positive unit in a second histogram at the mask of `a≡b` and subtract a unit at the mask of `a≡−b`. The resulting signed histogram has total variation at most `2N_*` with `N_*=(Σv_+)(Σv_−)`. Its full-mask value is precisely `−n_[m]`: the positive alignment is impossible and every genuine hit has opposite tags. Its moments are

    ⟨v_+,v_-−v_-(−·)⟩ = (1/2)⟨z_+,z_-⟩,       z_±=v_±−v_±(−·),

with empty moment zero; again these can be centered with the exact linear corrections. Only odd frequencies **at the projection** occur, though the tags require information at p (or the full Jacobi symbol at k). If `2N_*<2^t` the signed moments through t suffice: two different such histograms with those moments would have difference of variation ≤4N_* with equal positive and negative integer masses ≤2N_* and identical moments, impossible by the lemma. This uses the sign input lost on squaring in a single untagged norm. At a coprime odd square, use Jacobi tags; all are positive. Even at a prime the odd-only test can be empty, namely when every factor is positive.

**Uniform application at one prescribed prime (PROVED rel. PNT in fixed progressions and Shiu's theorem).** Fix positive α,β with `α+β<1`. Let P be the product of odd primes up to `α log p`, deleting 3 if necessary to have `P≡3 (4)`; thus `P=p^(α+o(1))`. Use `k=P h` with h a prime `1 (4)` in `[p^β,2p^β]`, blocks the primes including h. For `1−o(1)` of these **rows at every sufficiently large p**, both reconstructions work with `t=⌈6 log₂(log p)⌉` (log₂ here base two). Indeed the sum of τ(X) over the larger progression of integer h≡1 (4) in this interval is `≪p^β log p ·P/φ(P)` by Shiu: X is in one unit class mod P near p/4 in an interval of length `≍P p^β`, with a fixed power margin over P. Since `P/φ(P)≪log log p`, all but a vanishing fraction of the prime rows have `τ(X)≤(log p)^(5/2)` by Markov. This suffices. Every queried `d_J` is at most

    2p^β (α log p)^t = p^(β+o(1)),

compared with `k=p^(α+β+o(1))`. In particular β may be any fixed arbitrarily small positive constant. What is preserved is **exact row information by nonlinear postprocessing**, not a short linear character expansion. No sign bias or probabilistic independence of prime h was needed. No claim follows that the surviving rows contain any hit, much less that the projections are available from a standard equidistribution bound. Typically a single small marginal already vanishes in the finite tests below.

## 15. A pooled positive-semidefinite constraint

**Proposition (PROVED, elementary).** One can also sum before reconstructing if one retains *joint* statistics and accounts for the larger support. Use one coordinate list for an arbitrary packet of rows; a coordinate may be a different block in each row, and may be absent, in which case mark it as always agreeing. Let `n_J` now be sums of the §14 counts over the packet, with any strictly positive row weights. The empty-block count is always N for that row. Define Δ on subsets B by

    Δ_B = (m−|B|−1)n_B − Σ_{i∉B} n_{B∪{i}}.

At a global ES failure, for **every** packet, the real matrix `(Δ_{I∪J})_{|I|,|J|≤t}` is positive semidefinite for every t. Only moments through order `2t+1` are used. Conversely if `s` is the number of distinct occurring masks across this packet and `s<2^(t+1)`, a single full match forces a strictly negative eigenvalue, even against all the other rows combined. If s=0 there is nothing to test.

Indeed with z the Boolean agreement vector, write `D(z)=m−Σ z_i` for the number of missing blocks. The quadratic form at coefficients of a multilinear polynomial F of degree ≤t is exactly

    Σ_z w(z) (D(z)−1) F(z)²,

where w is the pooled histogram. Thus a miss implies positivity. To see the converse, restriction of degree ≤t polynomials to *any* fewer than `2^(t+1)` points of a Boolean cube is surjective, over any field. Otherwise a nonzero signed linear relation on those points annihilates all degree ≤t monomials. In degree zero it has support at least two. In higher degree choose a varying coordinate of the support and multiply each lower-degree monomial by the bit or its complement: both slices are nonzero relations in degree t−1, requiring at least `2^t` points each. This proves the claim by duality. Interpolate the indicator of the full point on the observed support over ℝ: it gives minus the weighted number of full matches. No need to know these points to compute the matrix or to test its sign. This is a low-degree interpolation argument, not a heuristic on the independence of moduli.

**Quantitative joint version.** Even packets growing faster than every power of log p are possible in the §14 family. Give all h the same terminal coordinate; the other coordinates are the primes of P. Fix `0<η<α(log 2)/2`, `L=log p`. Split the rows with `τ(X)≤L^(5/2)` into arbitrary packets of size up to `exp(ηL/log L)`. Then `s≤L^5 exp(ηL/log L)`. Taking `t=⌊log(s_bound)/log 2⌋` gives exact detection of any hit in the packet from the **pooled** low-order second moments. The individual moduli used are at most

    2p^β (α log p)^(2t+1) = p^(β+2η/log 2+o(1)),

strictly below the row scale `p^(α+β+o(1))`. A terminal projection still uses h; there is no claim to evaluate *all* data on a single small modulus or using one smoothed prime sum. The integer algorithm of §14 similarly applies to integer packet sums, with order t+1 and no square on the interpolation order. The semidefinite version tolerates arbitrary strictly positive weights. These are conditions a violation of the conjecture must satisfy simultaneously at any one input, not a new unproved distribution hypothesis.

**Trying to violate the inequality.** Even the diagonal gives a useful test with small moduli: at an anchor B, if `Σ_{i∉B}(n_B−n_{B∪{i}})<n_B`, the pair sets cannot cover the loss, and `−Δ_B` is a lower bound for full pairs. At large anchors there is arithmetic rigidity. If `d_B>2√X` and `d_B³>4X²`, there is at most one reduced opposite ratio at the anchor up to orientation. Indeed divide out the gcd and write `u<v`, `X=a u v`, `d_B|u+v`. Then `v≥d_B/2`, `au≤2X/d_B`, `au²≡−X mod d_B` and `0<au²≤(2X/d_B)²<d_B`. Thus `u/v=au²/X` is fixed. Every further block either retains *all* those pairs or none, because the removed gcd is a unit. In particular survival at each one-block extension then pays the full row. This is exact, but it does not force survival. In particular, if `k=d_B h`, setting `T=(p+4au²)/d_B`, the anchor implies `4au|(T+h)` and `u+v=d_B(T+h)/(4au)`. Since `(h,4au)=1`, full survival is precisely `h|T`; that is an actual divisor condition again. The small-anchor diagonal is tested separately below.

### 15.1. Attempt at a forced negative direction

A Delsarte-style test is to try the low-degree polynomial concentrating most at the all-ones point against the expected second moments; a negative direction surviving the moment errors would contradict positive semidefiniteness. Here is a scale check **before** proposing any estimates. Put the uniform unit-ratio law on each row, so the agreement bits are independent with probabilities `1/φ(k_i)`. This is a comparator, not an assumption about divisors. Suppose one can choose `t+2` blocks with `φ(k_i)−1≥2(t+2)`. Then the **entire order t matrix for this law is positive semidefinite**, even though the law has positive full mass. Indeed vary just these bits, holding the others at 1. The alternating sum of `(D−1)F` on this subcube is zero by degree. Thus

    F(1)² ≤ (Σ_{D≥2} (D−1) w(z) F(z)² / w(1)) · (Σ_{D≥2} (D−1) w(1)/w(z))

on this subcube, the single-loss layer dropping out identically. The second parenthesis is bounded by `Σ_{j≥2} (j−1) (1/2)^j / j! <1`. Thus the first suffices to cover the negative term. The condition holds in the primorial family for the single-row §14 logarithmic order (and the same proof works packet by packet if the specified blocks are common). What the integer reconstruction uses and a smooth leading term does not provide is the *sparse* arithmetic support of the pair distribution. I have not deduced a negative direction from GRH or any other named theorem. In particular no discrepancy law on the entries is being assumed.

## 16. R2b pressure and checkpoint

**EVIDENCE (one lane, exact integers).** `(ulimit -v 1200000; timeout 60 uv run --offline --no-project --with sympy python -B scripts/z90_bridge_joint.py)`. Enumerate divisor pairs, check **every** marginal by separate projected counts and tagged differences, erase the moments above `bit_length(N)` and reconstruct. The script also tests separation over the two-element field by row reduction (this tests interpolation, not a real PSD calculation).

* At `k=(3·5·7·11·13·17·19)r` with `23≤r<320` prime 3 mod 4, all 30 rows miss at `3153419441929`, including nine forced, and at its nearby odd square `3153426572521`, with no forced row. The integer recovery order is strictly less than eight in 28 and 25 cases respectively. At the prime a single-coordinate marginal vanishes at 29 rows; for the square, 27. In both cases two coordinates always suffice to find an empty marginal.
* Positive control `p=280636280569`, constructed by `p=4·89(k−1)−k`, `k=790524735` (`r=163`). Eight divisors, 28 unordered pairs, two exact hits. Order five recovers the histogram. But already the order-one anchor at **19** gives `Δ=−2`: the tests at 19 and at its products with each one of the other primes, at most **3097**, suffice to prove ES here. This is the only hit row of 30 at this p, not an assertion about other rows. It is not Jacobi-forced; a positive total Jacobi sign does not exclude opposite tags on individual divisors.
* Interior controls: among the 104 k≡3 (4) formed from four distinct primes through 31 (odd primes only), `3153419441929` has hits at `1155,8855,24871`. Respectively the anchors `15,253,187` give `Δ=−2,−16,−2`, and actual counts are 2,16,8. At k=6783 all one- and two-block opposite marginals are positive but the row misses; there are 11 masks and a degree-two separating polynomial over the two-element field. The nearby square and the restricted zeros 8813281 and 11119687681 all miss these 104 rows. All checks concern the Type II ratio, not the even-level variant and not full ES at composites. The integer recovery lemma itself is combinatorial and also applies at composite coprime controls.

**Decision.** Exact inclusion on several d really can preserve h-information without taking one large conductor, and even low-order positivity is falsifiable on actual interior hits. The open step is to force an **arithmetic** occupancy at enough intersecting projections of the same rows. For example, to make the one-block anchor test work one must control losses `n_B−n_{B∪{i}}` relative to the *actual* n_B, not their single averages; at the high anchor this returns the tied cofactor condition. The sparse inversion by itself also succeeds on rows with an empty marginal and on squares. A further round would need a reason that the projected divisor supports violate positivity at primes but not squares, not more efficient recovery from known exact counts.

## 17. R2c. Simultaneous arithmetic saturation on the low cuts

The comparator in §15.1 is not an integer histogram and does not have the reciprocal symmetry of divisor pairs. Can the exact arithmetic at one prescribed prime enforce a large deviation from it? The following construction gets uniformity for **actual factorizations**, including the Jacobi tag, and a contrasting deficit at the other end of the block range. It uses no random model of the prescribed p. All small exponents below are fixed constants.

**Theorem (PROVED relative to Dirichlet GRH as in §2, PNT, and the divisor bound).** Fix a sufficiently large prime `p≡1 (8)`. Set `L=log p`, `V=L/log L`, `n=⌊V/1000⌋`, m the largest odd integer ≤`.04V`, `Z=exp(.01n)`. There are at least `p^.75` different squarefree rows k, each a product of m primes r in `(L^20,2L^20)`, **all** `r≡3 (4)`, `(p/r)=−1`, with

    k=p^(.8+o(1)),   k≡3 (4),   (p/k)=−1,

having the following simultaneous properties. Use `X=(p+k)/4`.

* For **every** divisor `d|k`, `d≤Z`, a uniform divisor of X is distributed on `G_d × {±1}` by its residue and its Jacobi tag `(a/p)` with every probability `(1+O(exp(−.08n)))/(2φ(d))`. In particular every residue is occupied in both tags and all projected opposite counts with opposite tags are positive. This holds jointly over all cuts without fixing them in advance. The uniform coprime-ratio box (one instance of each signed exponent vector) satisfies the same estimate, using the product of the tags of its numerator and denominator.
* For **every** `d|k` with `d≥p^.26` there is no opposite pair of divisors, even without the tag test. In particular these are all genuine misses of the Type II ratio test, at actual primes p with the non-square sign, not substitute digits. It is not asserted that the primes fail ES, nor that almost all rows have these properties.

**Planting an arithmetic distribution.** Independently sample n primes l in `(L⁴,2L⁴)` with weights proportional to `log(l) w(l/L⁴)`, where w is a fixed nonnegative smooth bump of positive integral supported inside `(1,2)`. For each integer `d≤Z` and each nontrivial character ψ of `G_d × {±1}`, its value at `(l mod d,(l/p))`, extended by zero at nonunits, is a nonprincipal Dirichlet character of modulus dividing dp. The smooth explicit formula of §2 gives expectation `o(1)` uniformly (error before normalization `O_w(L² log(dpL) + L² log² L)`, weight sum `≍L⁴`). The same holds for ψ² unless principal, in which case its mean is at most 1.

For unit l put `z=ψ(l,(l/p))`. The one-prime Fourier factors are `(1+z)/2` for a uniform divisor and `(1+z+z̄)/3` for the signed box. Their mean squares, setting the *factors* to zero at nonunits, are at most `1/2+o(1)` and `5/9+o(1)` respectively by expansion. Hence the probability that either product over n draws exceeds `exp(−.1n)` in magnitude for any such ψ,d is `O(Z² exp(.2n) · .6^n)=o(1)`. A repeat costs `O(n² log L/L⁴)=o(1)`. Fix a successful distinct choice of product Q, so `Q=p^(.004+o(1))`. Fourier inversion now gives the asserted relative errors for Q in both models at every d≤Z **coprime to Q** (at most `2Z` coefficients). If `X=Q t`, `(Q,t)=1`, these bounds persist exactly by convolution with the actual distribution for t. This last assertion needs no assumption on that opaque factor. Conditioning on coprimality is not used to estimate the character means; only the final eligible moduli are read out.

**Forcing actual X.** Sample m primes independently with the analogous weights on `(L^20,2L^20)` restricted to `r≡3 (4)`, `(p/r)=−1`. Require the product k to have the unit digit `4Q−p mod Q²`; its digit 3 mod 4 is automatic by odd m. By the same formula, all nontrivial Fourier coefficients of one draw on `G_{Q²}` are `O(L^(−9))`: expand the two sign projectors (as in §2), leaving only nonprincipal twists in the numerator since `(Q,4p)=1`, with conductor at most `4pQ²` and normalization `≫L^20`. Thus the probability of the target is `(1+o(1))/φ(Q²)`: the relative error is at most `φ(Q²)·O(L^(−9))^m=p^(−.352+o(1))`. The same relative estimate holds for every target with m−2 draws. Conditioning a specified pair of draws to coincide, then applying this uniform estimate to the remainder, shows that repeats cost only `O(m² log L/L^20)=o(1)` of the target probability. Each distinct k has mass ≤`m! (O(log L/L^20))^m=p^(−.76+o(1))`. Hence at least `p^(.752−o(1))` different k work before the high-cut deletion. They are prime to Q, and the imposed digit gives `X≡Q mod Q²`, precisely the single-occurrence requirement. By reciprocity they are forced rows. This proves the low-cut claim.

**High-cut deletion (elementary, no GRH).** At a fixed p and any `1≤D≤p`, the number of k in the full range `k<p`, `k≡3 (4)` with some `d|k`, `d≥D` supporting an opposite pair is `≪_ε p^ε·p/D` for each ε>0. Indeed write `k=dh` and, removing the pair gcd, `X=a u v`, `u≤v`, `d|u+v`. Then `v≥d/2`, `au≤p/d`, and

    d | p+4au²,            h ≡ −p/d mod 4au.

Here `/d` means inversion since `(d,4au)=1`, and the bound is used for d>1. Each `(a,u)` has `p^o(1)` possible d, and each d at most `1+p/(4Dau)` choices of h. The divisor bound and harmonic summation give the assertion (D=1 is trivial). At `D=p^.26` this removes at most `p^(.74+o(1))` rows. ∎

Thus the same p gives genuinely sparse masks of a different sort than independent data: their *entire* high-agreement region is empty. A hit would have to belong to the arithmetically exceptional rows of the deletion estimate. That estimate bounds rows rather than solutions; it is not an improvement to a witness count or an exceptional-set result over p.

### 17.1. Exact reciprocal symmetry and the centered tests

**Corollary (same inputs).** For each constructed row consider any of three uniform samples: unordered distinct divisor pairs, divisor pairs with opposite tags, or the complementary pairs `{a,X/a}` alone. For any cut `d_J≤Z` their joint agreement probabilities are

    Pr[J⊆S] = (1+O(exp(−.08n))) ∏_{i∈J} θ_i,

where `θ_i=1/(r_i−1)` for the first two samples and `θ_i=2/(r_i−1)` for the third. The second sample has `τ(X)²/4` pairs, since `X≡p/4 mod k` has negative tag by reciprocity and the complement swaps tags, so also X is not a square. Thus for the first two samples use the uniform distributions from §17, counting the two orientations appropriately; replacing `τ(X)−1` by `τ(X)` costs a relative `O(2^(−n))`, and no diagonal is opposite at d>1. For the third, `a²≡−p/4 mod d_J` has exactly `2^|J|` roots by our choice of every prime factor. Hence even the masks of the **fixed pairs of the reciprocal involution on unordered pairs** are not losing any sign-compatible low coordinate. By §17, no one of the three samples has even a single agreement mask supporting a divisor ≥`p^.26`.

For all three cases the actual order-t matrix of §15, divided by the number of sampled pairs, has quadratic form at least

    (m−2t−1−o(1)) ||F||_θ²       for t=⌊.0001 n/log L⌋,

where the reference norm uses the corresponding independent Bernoulli means θ. In particular every nonzero real polynomial of this order on the Boolean cube, not only monomials or first moments, gives **strictly positive** value on these actual rows. This persists for any pooling with nonnegative weights not all zero, with the corresponding weighted sum of reference norms.

*Proof.* First use independent coordinates and expand F in the orthonormal basis of products of `y_i=(z_i−θ_i)/√(θ_i(1−θ_i))`. In `F=F₀+y_i F₁`, the contribution `E[z_i F²]` is `||√θ_i F₀+√(1−θ_i) F₁||²≤2θ_i||F||²+2||F₁||²`. The norms of the F₁ terms squared sum to at most `t||F||²` by degree; `Σθ_i=o(1)`. Subtract these bounds from `(m−1)||F||²`. Now compare the actual form on the same basis. All monomials of degree ≤2t+1 have product modulus at most `(2L^20)^(2t+1)≤Z`. The coefficient ℓ¹ norm of a single y_i in z_i is ≤`L^11` eventually. Thus each matrix entry changes by at most `O(m L^(22t) exp(−.08n))`, including the linear multiplier `D−1`. There are at most `(m+1)^t` basis vectors, so even the operator norm of the change is o(1). ∎

## 18. An exact unit of pooled mass, with the actual reciprocal involution

The saturation above leaves many empty high cuts. Test the much stronger demand that *every proper projection* contains a true compatible pair. There is an arithmetic realization, even for complementary pairs alone. Moreover the change from missing to hitting can consist of moving just **one unit** in **both** histograms of §14 (ordinary unordered) and §17.1 (complementary). This is not a matching of the inputs or of individual factorizations; their counts on every nonempty proper cut differ by exactly one, not zero.

**Construction (PROVED rel. Dirichlet for integer inputs; prime inputs CONDITIONAL on the ordinary two-linear-form Dickson conjecture).** Fix any odd m≥3. Choose distinct primes `r_i≡3 mod 8`, `r_i≡1 mod 105` so the odd numbers `b_i=(r_i−1)/2` each have a private prime divisor. For example fix m further distinct primes `s_i>7`, require `r_i≡1 mod s_i` and `r_j≡−1 mod s_i` for j≠i; use CRT and Dirichlet with all r larger than all s. Put

    k=∏r_i,   L=lcm_i b_i,   B=L−2.

Choose a prime `q>7` primitive modulo each r_i by CRT and Dirichlet. For `j=0,1` take an arbitrarily large prime t in the progression

    t ≡ q^(2j) mod k,      4q^B t−k ≡ 1 mod 840,       t odd,

and set `p_j=4q^B t−k`, `X=q^B t`. These are separate choices of t. Indeed `k≡3 mod 8`, `k≡1 mod 105`, and modulo 105 the class of t is a unit. Thus these are reduced classes modulo `210k`. To demand p_j prime too, the two linear forms in the progression parameter are nonproportional and admissible: both units at primes dividing the step (at r_i, `p_j≡4q^(B+2j)`); any remaining prime is odd and excludes at most two classes, with the second form a nonzero constant modulo q. Hence the stated Dickson input suffices. For each j, `p_j≡1 mod 840`, `(p_j/r_i)=−1` at every coordinate. As with all single-row examples, no failure at other rows is required or inferred.

For nonempty J write `b_J=lcm_{i∈J} b_i`. Powers `q^a` on the J projection have period `2b_J`, and `−1` corresponds to exponent `b_J`, since all half-orders are odd. At j=0 the divisors have exponents `0,…,L−2` twice modulo `2L`. No two differ by L. At j=1 there is one opposite pair (exponents 0 and L, each unique). At each proper nonempty J, `b_J≤L/3`; even the ordinary divisor support projects onto the entire cyclic subgroup generated by q.

**Complementary counts.** Orient by the factor not containing t, `q^a` for `0≤a≤L−2`. The exponent differences `2a−B−2j` at j=0 run through the odd digits modulo 2L except L, and changing to j=1 trades the digit `L−2` for `−L`. The former agrees at no coordinate and the latter at every coordinate. Thus the opposite count at J is `L/b_J−1+j`, always positive for proper J. In fact every proper mask occurs already at j=0: take the odd difference `b_J` (1 at the empty set), using private factors to exclude any other block.

**All pairs.** At a given nonempty J let C count `0,…,L−2` modulo `2b_J`. The two groups of divisors, according to presence of t, have counts C and C translated by 2j. Within-group opposite counts do not change. Across groups the counts are autocorrelations of C at shifts `b_J` and `b_J±2`. C is a constant plus the indicator of the interval `0,…,b_J−2` since `L/b_J` is odd. This interval has overlap zero at shift `b_J`, exactly one at `b_J±2`. Thus **every** nonempty joint moment increases by 1. The total is unchanged; by inclusion-exclusion this is precisely moving one pair from the empty mask to the full one. In particular with any F the change of the §15 form is `−F(1)²−(m−1)F(0)²`. This exact arithmetic effect survives the reciprocal symmetry, multiplicative generation and the nonresidue sign on all prime blocks. It does not show two inputs are indistinguishable by exact moments; §14's recovery can use an integer difference of one.

**Pressure (EVIDENCE, exact single-engine integer checks).** `(ulimit -v 1200000; timeout 60 uv run --offline --no-project --with sympy python -B scripts/z90_bridge_reciprocal.py)`. For `r_i=19,31,79`, `q=53`, `L=585`, `t=67842199,8378389`, it checks two **integer** inputs 1 mod 840. This finite instance uses only the weaker sufficient properties: all `b_i` odd and `b_i ∤ lcm_{j≠i} b_j` (in particular `9∤195`), `k≡3 mod 8`, `1+k` a unit mod 105. The stronger construction conditions are not all met: 31 and 79 are 7 mod 8, none of the primes is 1 mod 105, and 9 has no private prime factor. The other-block lcm condition still makes every proper `b_J<L` and excludes each omitted block at the mask witness. In these checks primality of the large shifted inputs neither tested nor used. Both have 1168 divisors of X. The seven nonempty counts in binary mask order at j=0 are `37888,22724,7536,8708,2800,1556,0`; at j=1 all increase by one. The complementary histogram at masks 0 through 7 is `486,48,24,12,8,4,2,0` with exactly the predicted transfer. At the actual prime `3153419441929`, `k=163·179·223`, all three one-coordinate complement counts are positive (5,5,4) and the images of the 864 divisors occupy 162,176,222 classes respectively, but not even one pair agrees on two coordinates. The script also checks split triples at two restricted zeros and §16's control. Coprime odd squares cannot have these split signs at the 3 mod 4 primes. No even normalized level is imposed, and the integer twins do not model simultaneous prime failure.

**Decision (Assessment).** GRH does give a substantial joint arithmetic statement about the low cuts (§17), but not the needed sign of the pooled form. Even forcing individual compatibility at every proper cut would leave a genuine one-unit effect (§18). This does not justify another analytic-error iteration on the pooled forms. The remaining substantive condition would have to connect the exceptionally few *high*-cut rows of §17 to prices in other rows. I do not have a standard theorem doing so. No reduction of ES to a standard conjecture was obtained.

**R3 proposal (not a theorem).** Leave the projections. Try the dual *high-cut* family `d|p+4au²` with the actual varying prime-power prices, using Hall's marriage theorem as a precise simultaneous test. A static miss at `d≡3 (4)` means `au²∤((d+1)/4)²`. It has to charge at least one deficient prime power of `au²`. The test must first derive a nontrivial capacity on reuse of a charged prime across different prices from the original divisibility (one cannot assume disjointness). Try it on prices with a common smooth core and mutually different large parts: a divisor shared across two prices divides four times their difference, but the deficient prime need not divide that divisor. Unless these two kinds of reuse can be related this is not a Hall argument. Check JOINT before proceeding, and abandon this candidate if it repeats their charges.

## 19. R3a. The Hall test reverses direction

`ad3687dae:notes/z90/JOINT.md` §§4–6 bound repetition in a packet and repetition of whole left/right factors of different linear products. Here the proposed resources were instead individual prime powers ℓ^j at which `s∤C_k²`, where `C_k=(k+1)/4`, `k|p+4s`, `k≡3 (4)`. In particular they need not divide k. No unit capacity is implicit in this test.

**At the prescribed input (PROVED).** Suppose even just the additive row 3 misses at `p≡1 (24)`, and put `T=(p+3)/4`. Then all its prime factors are 1 mod 3: 3∤T and a factor 2 mod 3 would pair with 1. For **every** prime ℓ≡2 mod 3 and every `t|T` put

    s=ℓt,   k=(p+4s)/3,   C_k=t(T/t+ℓ)/3.

Here k is integral, 3 mod 4, and the formula for C_k shows `t|C_k` and `ℓ∤C_k`. Hence **each of the τ(T) prices has the unique deficient prime power ℓ¹**. If `t≤p/(4ℓ)` these k are high but below p. Thus the absence assumption itself supplies a reuse mechanism. The right factors `f=T/t` in JOINT §6 mode II are distinct, and the complement h is always 3. This does not imply that τ(T) is large at a putative failure.

**Distinct complements too (PROVED rel. PNT in fixed progressions and Linnik; final strengthening conditional on ordinary Dickson).** Fix ℓ=11. For large W take disjoint lists of `J≫W/log W` distinct primes `t_i∈(W,2W]` and `D_i∈(3W,6W]` with `D_i≡3 mod 4, D_i≡1 mod 11`. Impose

    p≡1 mod 840,   p≡2 mod 11,   p≡−44t_i mod D_i,   p≡−D_i mod t_i.

These are compatible unit conditions. A further coprime prime modulus in `(W⁶,2W⁶)` with digit −1 ensures `p≫W⁶`. Linnik gives a prime with `log p≪W` since the combined modulus has log `O(W)` (take J of order W/log W). At all prices `s_i=11t_i` the different labels `k_i=(p+4s_i)/D_i` satisfy `k_i≡−1 mod 4t_i`, `k_i≡2 mod 11`, so again **only 11¹** can be charged. They are distinct since any equality would force a common divisor of size ≫p/W to divide `44(t_i−t_j)`. Both sides of the factorization `p+4s_i=k_i D_i` miss the static test at 11. Neither orientation pays JOINT's moving square test either: `r=(p−1)/4+s_i`, `X_d−r=C_d−s_i` for either d, `D_i(X_{k_i}−r)−r=C_{D_i}−D_i s_i` by expansion, and these last small differences at `D_i` and after multiplication and reduction modulo r at `k_i` are nonzero of size `O(W²)` with square below r. Even after excluding the easy mixed channel, for `k_i` the mode II coefficients `B=11, m=C_{k_i}/t_i` both fail to divide `(p−1)/4`: m is ≫p/W² but would divide `1+D_i+44t_i` by subtraction. Thus unconditionally `≫log p/log log p` different such high-label demands can share a single deficient prime.

**Separately**, for any fixed J one can make every selected packet miss in its entirety, with no bound on p, conditional on Dickson. Take W sufficiently large depending on J. Require each t_i to equal 2 modulo each odd prime up to `max(11,J+1)`, before choosing D_i. At t_i exclude `D_i≡44t_j mod t_i` for all j, removing only `O(J)` candidates per i. The prime supplies remain by fixed-AP PNT. In the p progression above refine p modulo `D_i²` so k_i is nonzero mod D_i. At `D_i` the other numerators `p+44t_j` are nonzero by distinctness and the t range. At 2,3,5,7 they are units (`1+44·2=89`), also at 11 and the large auxiliary modulus. At each other prime ≤J+1 pin p to a unit avoiding the single forbidden digit −88. Thus the J+1 linear forms p,k_i have no local obstruction; at the remaining primes each has at most one root. Their rational roots are distinct. Dickson now gives simultaneous primes and the only eligible divisors of each product are the two checked above. This does not impose global failure. A Hall argument on these resources alone has no supply of distinct neighbors; in particular the observed scarcity of shared **whole** complementary factors is inapplicable. I drop this route.

## 20. R3a pivot: two-descent on congruent-number twists

**Standard input and purpose.** We need a pointwise source of rational right triangles of area pq. For the precise prime pairs below this is a theorem, not an assumption of BSD or of the general congruent number conjecture. No quantitative height bound is used or inferred. The intended target is the union of the X and Y rows, not (★). This is not a map by regular functions on an elliptic curve: we use integral primitive legs and squareclass descent.

Fix p≡1 (8) prime. Use **any** prime `q≡7 (8)` with `(q/p)=−1`; there are infinitely many by Dirichlet and one `≪log²p` relative to Dirichlet GRH by the smoothed explicit formula in §2 with the fixed mod-8 projector. Let `D=pq`.

**Prime-twist supply (PROVED relative to Ye Tian, [*Congruent Numbers and Heegner Points*](https://arxiv.org/pdf/1210.8231), arXiv:1210.8231v1, Thm 1.3 p. 2 and Lemma 5.1 p. 28; source and shortcut supplied by the main campaign session).** Take Tian's `k=1`, `p₀=q`, `p₁=p`, `n=m=pq≡7 mod 8`. These are distinct odd primes with `p₀≢1 (8)` and `p₁≡1 (8)`. Lemma 5.1's graph has precisely the **two odd primes** as vertices. By reciprocity `(p/q)=(q/p)=−1`, so it has one edge and exactly one spanning tree. Thus Tian's (1.1) holds (the dimension in this case is 1). Thm 1.3 gives `rank E^(m)(ℚ)=1` for `m y²=x³−x`. The isomorphism `(X,Y)=(m x,m² y)` gives the curve `Y²=X³−D²X` of §22. A nontorsion rational point gives legs `|(X²−D²)/Y|, |2DX/Y|` and hypotenuse `|(X²+D²)/Y|`, of area D. This uses exactly the prime-pair theorem instantiation, not a rank assertion for general twists. We checked the two statements and their hypotheses, not Tian's proof. The GRH clause above is only for the optional bound on the size of one q.

Define

    ε_p=( (1+√2)/p ),

with inner entry in the prime field and outer Legendre symbol. Either square root gives the same value since `(1+√2)(1−√2)=−1`.

**Branch lemma (elementary given congruence of D in the right-triangle sense).** There exist coprime positive integers r odd, s even, and positive a,b such that, writing

    A=r²+2rs−s²,        B=−r²+2rs+s²,       A+B=4rs,

we have exactly the following shape selected at p:

    ε_p=−1:      A=p a²,     B=q b²;             (split)
    ε_p=+1:      A=a²,       B=p q b².           (joined)

In particular these formulas do not ask for independent positive ranks on two twists or for prescribed coordinates on a real component. All quantities are ordinary integers. Conversely either representation yields congruence of D: `x=2rs`, `y=|r²−s²|` have `x>y`, `x²+y²` a square and `x²−y²=D(ab)²`. Taking Euclidean parameters `x²,y²` gives area D times a square.

*Proof.* Take a primitive integral right triangle of area D times a square with minimal hypotenuse. Such triangles exist by scaling a rational triangle and removing the gcd: an integer of squarefree class D is D times an integer square. For Euclidean parameters `m>n>0` coprime of opposite parity, `mn(m+n)(m−n)` is D times a square, and the four factors are pairwise coprime. Modulo p the three factors not divisible by p differ by units in `⟨−1,2⟩` (their pairwise ratios lie in this group), hence have the same quadratic sign. As q is negative, it must divide the p factor: otherwise two of the other three are squares and one is q times a square.

Neither m nor m+n can be the D factor. In the first case `2m=(m+n)+(m−n)` is a sum of two coprime squares, in the second `m+n` is; the prime q≡3 (4) forbids both. If `n=D u²` and `m=v², m±n=w_±²`, then n is even (m even square would make the odd squares m±n sum to 0 mod 8 rather than 2). The legs `(w_++w_−)/2,(w_+−w_−)/2` have hypotenuse v and area `n/4=D(u/2)²`, contradicting minimality after primitive reduction. Thus `m=x²,n=y²,m+n=z²,m−n=D w²`. Since the last difference is 7 mod 8, x is even. Parametrize the primitive triple x,y,z by r,s ordered by parity, not by size. Then `A,B=x±(r²−s²)` are positive coprime odd numbers with product `D w²`; A≡1 and B≡7 mod 8 (use `s≡0,2 mod4`). Thus q is in B and p may at first be in either.

If `p|A` then `r/s≡−1±√2 mod p` and `B≡4rs`; so `(B/p)=ε_p`. But `B=q b²` in this case. If `p|B` then `r/s≡1±√2` and `A≡4rs`, so `(A/p)=ε_p`, and A is a square. The quotients are legitimate because `(rs,AB)=1`. This gives the two branches. ∎

## 21. What the triangle would have to deliver

Use `(P,Q)=(p,q)` or `(1,pq)` on the two branches. The natural additive or inverse window is

    K=(P+Q)/4,   K = rs − P(a²−1)/4 − Q(b²−1)/4.

The first denominator is K on the split branch and pK on the joined branch. The residual is respectively `q/(pK)` or `q/K`. Consequently it suffices to find coprime positive u,v with `uv|K`, `u+v=q f` for some positive f. With residual denominator N (`pK` or K), the other two denominators are `Nf/u, Nf/v`. The point of the branch lemma is that Tian's rank theorem supplies the **same marked numerator q** for two distinct ES rows selected by p itself. It does not say those rows succeed.

**Price and height (PROVED).** Raw `r,s` do not supply this pair: if q divided `r+s`, reduction of `B=(r+s)²−2r²` would force `q|r,s`. Also `rs` does not even divide K unless `a=b=1`. However, for *arbitrary heights* the exact amount of the raw product inherited is

    G = gcd(rs,K) = gcd(rs, |a²−b²|/4).

Indeed `rs=b²K+P(a²−b²)/4` and `(rs,P b)=1`. Thus an opposite pair of divisors of G is sufficient (reduce by their gcd); it may come from just parts of r and s. At odd primes `l|G`, those from r have `(−P/l)=1`, those from s have `(P/l)=1`, by the two expressions for A. Moreover `(l/q)=(p/l)` since `q≡−p` or `−1/p mod l` and q≡3 (4). The factor 2 has positive symbol at both primes. Therefore in the split case any successful pair from G must use a prime `l≡3 (4)` from r with `(p/l)=−1`. This is a restriction on the **location** of an inherited factor, not a way to generate one.

Even without the inheritance restriction, q must be finite at fixed p. In the split case `q≤u+v≤uv+1≤K+1`, so `3q≤p+4`. In the joined case set `K=euv`, `u≤v`. Then `v≥q/2`, `4euv=1+pq`, `eu≤(p−1)/2`, and `q(4euf−p)=1+4eu²`. Hence `q≤1+(p−1)²`. Infinite supply over q cannot substitute for success in these ranges. The small nonresidue estimate in §20 does lie within both ranges for large p. If one insists on `a=b=1` then `rs=K`, `√2−1<r/s<√2+1` by positivity, so heights of r,s must even be `O(√p)` or `O(p^(3/2))` respectively. The congruent number conjecture gives no such heights. The rational-point approach here concerns divisors surviving the displayed subtraction, not a morphism from a complete elliptic curve to a torus (`BRAINSTORM/z52b_pass1_L00.md`, Z0423).

**Checks (single-engine EVIDENCE).** `(ulimit -v 1200000; timeout 60 uv run --offline --no-project --with sympy python -B scripts/z90_bridge_twist.py)`. The §19 fixed-row calculation gives 2 and 8 charges, respectively, per tested prime at `3153419441929,6955940568721`. For §20 the script checks coprimality, the quartics, branch character, gcd and actual opposite residues. Some exact data `(p,q;r,s;a,b;K,G)`:

    joined (113,47; 25,56; 17,1; 1328,8), (313,7; 85,44; 113,1; 548,4)
    split  (193,3607; 71,46; 7,1; 950,2)
    split  (1009,463; 23,16; 1,1; 368,368), (125329,71; 275,114; 1,1; 31350,31350).

The last control has `5+66=71`, `5·66|31350`; the other four have no opposite pair even at full K. In the finite square `1≤r,s≤500`, 1537 primitive split inputs of this `a=b=1` form with the two required prime classes and negative symbol occur; 8 have a pair, and 1 of 186 in Mordell classes does. This is not a rank or ES census. F1: no such negative symbol at a square. F2: no halving assumption; the price is the displayed factor 4. F3: primality and squarefreeness are used in descent. F4: includes a known b=1-line zero (193), not an obstruction to other ES rows. The minimality argument produces *some* triangle in the stated class, not necessarily one of minimal quartic height.

**Gap and next test.** The current arrow is to primitive integral marked data at fixed p and q, not to an ES solution. A bad p would require every such point, on every eligible twist, to avoid the divisor ratio in G. The next test is arithmetic rather than a height estimate: at a fixed eligible q, for `l^j|K` compute which reductions on the quartic force `l^j|rs` and whether one progression of rational points can impose several such reductions simultaneously. Positive rank by itself does **not** give weak approximation in the finite groups; the same multiplier has to work at all l. Even full inheritance cannot help at a q with no pair in K. A continuation needs a way to use variation of q or different denominators, not just better rational-point supply.

## 22. R3b. Simultaneous inheritance along one rational point

Keep §§20–21 notation, in particular `D=pq=PQ`, `P∈{p,1}` and `K=(P+Q)/4`. In §§22–23 start with **one** marked solution r,s,a,b for the chosen q, supplied unconditionally relative to Tian by §20. The following reduction is independent of how that solution is obtained. The standard elliptic inputs used below are the good reduction homomorphism, the elliptic formal group, the group law and rational 2-descent for a split cubic (Kummer coordinates `X−e_i` modulo squares, replaced at a root by the product of the other differences). See e.g. Silverman, *Arithmetic of Elliptic Curves*, for the group law, reduction and formal group, and the classical full rational 2-descent criterion. We make the half-point calculation explicit.

Set `x=2rs`, `y=r²−s²`, `z=r²+s²`, `w=ab`. Thus `x²+y²=z²`, `x²−y²=D w²`. On `E: Y²=X(X−D)(X+D)` put

    R = (D x²/y², D² x z w/y³),   T₀=(0,0),   W=R+T₀.

Every odd multiple `jR` gives another marked solution with the **same branch**. Indeed R is nontorsion: for primes `l≡3 mod 4` away from 2D the reduced curve has `l+1` points by pairing abscissae of opposite sign. Dirichlet and prime-to-l torsion injection exclude any odd torsion (take l≡1 modulo the putative odd prime) and bound the rational 2-part by 4 (take `l≡3 mod 8`); all four torsion points are accounted for. The Kummer coordinates of `jR` remain `(D,1,D)`. Therefore one can write `X(jR)=D x_j²/y_j²` for coprime positive x_j,y_j, with `x_j²+y_j²` an integer square and `x_j²−y_j²=D w_j²>0` (squarefree D). Reapply the last part of §20: `x_j=2r_j s_j`, `y_j=|r_j²−s_j²|` with r_j odd, s_j even. In particular signs of rational ordinates do not affect the recovered product.

**Maximal inheritance theorem (PROVED relative to those standard inputs).** For odd l|K let `o_l` be the order of the reduction of W in `E(𝔽_l)`. Then among all odd j the largest by divisibility of `G_j=gcd(r_j s_j,K)` is

    H(R,K) = 2^min(v₂(s),v₂(K)) · ∏_{l odd, l^e∥K, o_l odd} l^e.           (22.1)

It is attained on a single arithmetic progression of j. In particular this is a one-point statement, not an appeal to weak approximation or an independence assertion on different residue fields.

*Proof.* For any odd j, `jW=jR+T₀` has abscissa `−D y_j²/x_j²`. At every odd l|K, `l∤D`; reduction to infinity is equivalent to `l|x_j`. So if `o_l` is even this is impossible. Otherwise choose j divisible by `o_l l^(e−1)`: after multiplication by `o_l` the formal parameter at infinity has valuation at least 1, and multiplication by l raises it by at least 1. Its valuation equals `−v_l(X(jW))/2=v_l(x_j)` there. The lcm of all required multipliers is odd; take all its odd multiples. At 2, W already has formal parameter valuation `v₂(x)=1+v₂(s)` by its abscissa on the integral Weierstrass equation, and multiplication by an odd integer preserves this valuation (linear coefficient a unit). This proves (22.1), including simultaneous attainment. ∎

Thus any pair on H gives a positive integral triple by §21. Sometimes one point gains an actual pair this way (§24). For a specific q this is a test of a *subfamily* of the K criterion; even growth to H=K does not establish a pair.

### 22.1. Good primes of small 2-depth

For odd `l≡3 mod 4` dividing K we have `D≡−P² mod l`. Then `o_l` is automatically odd if `l≡3 mod 8`. For `l≡7 mod 16`, choose a square root t of 2 mod l with `z+t x` nonzero. Then

    o_l odd  ⟺  ( (z+t x)/l ) = +1.                              (22.2)

The sign does not depend on the choice when both are nonzero. More generally the same sign tests `W∈4E(𝔽_l)` for `l≡7 mod 8`. The stronger odd-order assertion is not made for `l≡15 mod 16`.

*Proof.* If l|x then W reduces to infinity and z is a nonzero square mod l. Otherwise take `i²=−D mod l`. At W the three abscissa differences in the order `0,D,−D` have square roots

    u=i y/x,        v=i z/x,        w₀=D w/x.

Thus W is twice a point by the Kummer criterion. For `l≡3 mod 8` this suffices since `#E(𝔽_l)=l+1` has 2-part 4 and all 2-torsion is rational. For `l≡7 mod 8` the 2-Sylow subgroup is `C₂ × C_{2^(v₂(l+1)−1)}` (finite-field elliptic group structure and full 2-torsion). Every half J of W has the same Kummer sign at `X(J)−D` because all rational 2-torsion has positive sign there: the relevant squareclasses are `−D,2,−2D`. The kernel of that sign on `E/2E` is precisely the image of 2-torsion: the sign is nontrivial since the Kummer map onto pairs of squareclasses has order four on both sides, and the image of 2-torsion has order two. Thus W is four-divisible iff this sign is positive.

By the half-point formula one half has `X(J)−D=(u+v)(v+w₀)` (choose root signs to give a half of W or of −W, which has the same abscissa). Indeed put `X(J)=X(W)+uv+uw₀+vw₀`; the three differences are products of the three pairwise sums, and the tangent with slope `±(u+v+w₀)` gives double abscissa X(W). No pairwise sum vanishes since the roots of the cubic are distinct. As `y+z=2r²`, the tested sign is that of `z−i w`. Now `2(z−i w)(z+t x)=(z−i w+t x)²` since `z²+D w²=2x²`; the right side is nonzero for the chosen t. This gives (22.2), since at `l≡7 mod 16` the 2-Sylow exponent is four. ∎

### 22.2. Why one point suffices for the *entire* marked family

**Lemma (PROVED rel. Mordell–Weil and the same inputs).** For the p and q in §20, the rank is at most one. If there is a marked point, the rank is one and (22.1) is independent of the choice of marked point. Consequently it is the largest G obtainable from **any** of the marked triangles at p,q, not only along one odd orbit. No new rank theorem is claimed; the bound is a small full-2-descent calculation.

*Proof.* Take any nontorsion rational point. By adding T₀ if necessary, get abscissa X>D (when `−D<X<0`, the new one is `−D²/X`). Write `X/D=m/n` in lowest terms, `m>n>0`. If m,n are both odd, adding `(D,0)` replaces their ratio by `(m+n)/(m−n)`; reduce by 2 to get opposite parities. The equation gives `mn(m+n)(m−n)=Y² n⁴/D³`, so this integer is D times a square. As in §20 (no minimality here), either n is D times a square or m−n is, with the three other factors squares. In the first case X and X±D are all squares; in the second their squareclasses in the order `X,X−D,X+D` are `(D,1,D)`. Therefore modulo `2E(ℚ)+E[2](ℚ)` there are at most two classes. This gives the rank bound. A marked point is nontorsion and its class `(D,1,D)` is not the class of any 2-torsion point: compare `(1,1,1)`, `(−1,−D,D)`, `(D,2,2D)` and their group products.

Write any two marked points `R_i=n_i R_*+T_i` in terms of a free generator and rational 2-torsion. Both n_i are odd, and equality of their Kummer classes implies `T_1=T_2` (no rational 4-torsion). Hence `n₂ R₁=n₁ R₂` is a common odd multiple. Odd multiplication preserves the odd-order test on W at every odd prime, as well as the formal valuation at 2 in §22. This proves independence. ∎

## 23. Varying q: an actual simultaneous prescription

**Theorem.** Fix p as in §20. Prescribe an arbitrary positive M supported on primes `l≡3 mod 8` or `l≡7 mod 16`, and a subset S of the latter prime factors. There are infinitely many eligible q with `M|K`, such that for **every** marked point from §20 the integer H of (22.1) contains the full M-part outside S and is coprime to all primes in S. Thus for S empty a **single odd multiple** of any marked point gives `M|rs`. For l in S even changing the marked point cannot give `l|rs`. Existence of the q and the assertion about any supplied point are unconditional, relative to the prime ideal theorem in narrow ray classes and §22. Nonvacuous existence of such points at every one of these q follows from Tian as in §20, since the construction enforces all the prime-pair hypotheses. No upper bound on the selected q is asserted.

**Proof.** Write `u=√2`, `η=1+u`, `c=1+u/2`. Work in `O=ℤ[u]`, writing a bar for conjugation. This is norm Euclidean (round both rational coefficients, leaving absolute norm ≤1/2), and every totally positive unit is a square: η is a unit of norm −1 and is the smallest positive unit >1 in the chosen embedding, by bounding both coefficients using the conjugate. Fix a totally positive prime π of norm p; there are two orientations π and π̄ up to totally positive units since 2 splits as a quadratic residue at p. Write `χ_π` for the quadratic character modulo the prime ideal (π). The point yields

    U=r+s+u s,       V=r+s+u r,
    N(U)=A,          N(V)=B,      UV=η(z+u x),
    V=(u/2)U+cŪ,     U=(u/2)V+cV̄.                                  (23.1)

Both factors are totally positive. U is coprime to Ū (no common odd prime ideal by `(r,s)=1` and none above 2); likewise V and V̄. Also `(A,B)=1`. Thus, for any totally positive ρ of norm q, we have up to squares in O

    split:     U~π*,   V~ρ*;         joined:    U~1,   V~π*ρ*,

where stars denote possibly conjugate orientations. Here and below a unit ambiguity in a totally positive generator contributes only a square.

**Fixing the orientations simultaneously for all points.** Choose the class of ρ mod 4 to have scalar coefficient 1 and odd u-coefficient. This guarantees `q≡7 mod 8`. A square of odd norm is 1 or `3+2u` mod 4. Multiplication by either preserves the difference of the two coefficients mod 4 for an element with odd scalar and even u-coefficient, and preserves the u-coefficient for an element with both coefficients odd. Write `π=a₀+b₀u`, `a₀` odd and `b₀` even. In the split case `r≡a₀−b₀ mod 4` from U, unchanged by conjugating π. Require the u-coefficient of ρ to equal this residue: since V has u-coefficient r, the orientation ρ* must then be ρ. In the joined case `r≡1 mod 4` from U. Choose the u-coefficient of ρ so that the u-coefficient of πρ is 1 mod 4; again π and π̄ give the same condition and conjugating ρ would reverse the odd residue. Thus in both cases no point can choose the other orientation at q.

Put `σ=χ_π(c π̄)`. Then `χ_{π̄}(c π)=σ` because `N(c)=1/2` is a square modulo p. Specify the two signs `χ_π(ρ),χ_{π̄}(ρ)` to be `σ,−σ` in the split case and `−σ,σ` in the joined case. Their product is `(q/p)=−1`. At the actual orientation π* in the split case, reduce V in (23.1) modulo π*: necessarily `χ_{π*}(ρ)=χ_{π*}(c overline(π*))=σ`. In the joined case reduce U there: necessarily `χ_{π*}(ρ̄)=σ`. The factors reduced in these sign equalities are units by the coprimalities already proved. Thus `π*=π` as well. In particular for **all** marked points

    z+u x ~ πρ/η.                                                    (23.2)

**Remaining local choices.** Require the norm q of ρ modulo M to be `−p` in the split case or `−1/p` in the joined case. This gives `M|K`. For `l≡3 mod 8` the local ring is unramified quadratic and its norm on units onto `(ℤ/l^e)^×` is surjective: start with finite-field norms and lift one digit at a time by the trace. For `l≡7 mod 16` choose one of the two roots of 2 mod `l^e` and prescribe the sign of `πρ/η` in this component, negative for l in S and positive otherwise. The other component of ρ is determined by the required product, and the sign of `πρ/η` there is the **same**, since its norm is `−pq`, a square modulo l. In (23.2) the square multiplier can be zero at one component, but not both, since x and z are coprime. Use the nonzero component in (22.2). This proves the claimed behavior for both types of l, independent of the marked point.

All choices are compatible unit classes modulo `4pM`. Use the prime ideal theorem in narrow ray classes (equivalently the ray class field and Chebotarev) in this fixed field and fixed modulus. A totally positive representative exists by adding a large rational multiple of the modulus. Prime ideals in its narrow ray class have totally positive generators in that residue class; infinitely many have degree one since degree-two primes have density zero by norm. Each gives the required rational prime q. This finishes the proof. ∎

## 24. Gains and losses at an entire twist

Replay `(ulimit -v 1200000; timeout 60 uv run --offline --no-project --with sympy python -B scripts/z90_bridge_reductions.py)`. Single-engine EVIDENCE from finite reductions; the concrete triples, obstruction at 7 and divisibility transfers also follow by the displayed arithmetic. No enumeration of rational points is assumed.

* **Gain at an actual prime.** `p=3697,q=79`, `(r,s,a,b)=(43,44,1,7)`. The split point has `K=944`, `G=4`. The 2-part retained is 4 and `59≡3 mod 8`, so H=236. The odd multiplier 15 already works since `#E(𝔽₅₉)=60` and W has odd order there. There is no pair on G, but `1+236=3·79` works on H, giving the positive triple `944, 3697·944·3, 3697·4·3`. Thus one triangle can do more than its original factors. This example did already have an opposite pair in K — it has to.
* **Global obstruction not seen by testing at 7 alone.** `p=3049,q=31`, split, `(215,514,1,119)` is a marked point. Here `K=770`, `G=10`, and `1+154=5·31` gives a pair on K. But for (22.2) at 7, `z=215²+514²`, `x=2·215·514` give a negative sign at a nonzero component. Thus 7 never divides the recovered product (by §22.2, or §23 with `π=57−10u, ρ=7+3u`). There is no pair on `K/7=110`: its divisor residues mod 31 are `1,2,5,10,11,22,24,17`, disjoint from their negatives. The congruent triangle exists and the row itself works, yet the inheritance transfer fails for **all** marked points of this twist. Locally at 7, `r=1,s=0` solves the conics with `P a²=1, Q b²=−1` over `ℚ₇` since `P,−Q` are square units. One can also take s nonzero sufficiently close to zero. This is a genuine simultaneous-global issue, not just a failure to find a local root.
* **Joined analogue on a star zero.** `p=577,q=79`, `K=11396`. The predicted orientations are `π=33+16u,ρ=9+u`, with `πρ/η=25+152u`, nonsquare in both components at 7. Again `P,−Q` are squares at 7. The pair 2,77 works on K; no pair works on `K/7=1628`. Thus no marked point can transfer via G here. Their existence follows from §20, though the exclusion itself needs no rank claim.
* **Local tests alone can also lose.** In the split case any prime `l≡1 (4)` with `(p/l)=−1` is excluded from G by §21. At `125329,311` deleting such factors reduces K from 31410 to 90; at `11119687681,239` from 2779921980 to 199980. Both full K tests succeed and the reduced tests fail.

In the primitive `1≤r,s≤150` panel of the script, factor A,B, retain the two shapes with p,q in the two prime classes, `(q/p)=−1`. There are 285 inputs (not distinct primes); 43 have H>G, and 10,15,21 have a pair on G,H,K respectively. The 161 prime-position tests `l≡7 mod 16` compare the order of the actual reduced W (elliptic group law) with (22.2) and both predicted orientation signs, with no discrepancy. The group count in this bounded panel is obtained by a direct loop for l≡1 mod 4; no table of pairs is stored.

## 25. Choosing the denominator after reduction

Distinguish two tests. With the original q the exact question for this route is whether at least one eligible q in the finite bounds of §21 has H supporting an opposite pair. Every such D has rank one by §20; the rank statement itself does not select q. In particular no transfer from the *least* eligible prime follows from §22. The second test allows changing the residual numerator and first denominator **after** collecting the factors.

Write `L(m)=(p+m)/4` on the split branch and `(1+pm)/4` on the joined branch. Choose positive coprime u,v with `uv|H`, and allow the new denominator `L(m)` or `p L(m)` respectively, with m positive and `m≡3 (4)`. It suffices that

    m | u+v,              uv | L(m).                                (25.1)

Indeed the §21 formula applies with m replacing q. Since `uv|K=L(q)`, the second condition is exactly `m≡q mod 4uv` (p is a unit modulo uv). Therefore there is **at most one** such m for each u,v: `m≤u+v≤uv+1<4uv`. Lifting q arbitrarily far does not buy additional attempts on that pair.

For example `p=1009` is split, and `q=2087` is an eligible prime too large for *any* split K success at q. Here `K=774` is divisible by 3·43. By §§20,22 these primes are simultaneously available on a marked point; taking `u=3,v=43` gives `m=23`, `L(23)=258`, `3+43=2·23`. This gives the legal postselection, **not** an independent proof at this p; the same pair already proves it without the twist.

**Quantifier check (PROVED relative to the §23 inputs, including Tian for existence).** On restricting `uv` to the primes in §23, with also one factor of 2 allowed, the existence of *any* successful postselection (25.1) among all eligible q and all marked triangles is equivalent to existence of a pair and an m with that support satisfying (25.1) **with no H condition**. Necessity is direct. Conversely impose the odd part of uv as M, take S empty, and use §23. The single factor 2 is automatic since s and K are even. This is the exact payoff of varying q for these primes: the availability of the raw factors can be made unconditional in the pair variables given the rank input, but the winning congruence is still a tied divisor condition on the original integer p. It is not a reduction to a standard conjecture alone.

F1–F4: the prime nonresidue twist has no Jacobi-square analogue. The actual denominator formulas are for 4 only and do not impose an even normalized level. No prime-twist descent is inferred for composite screen inputs. §24 includes hard-class and restricted-zero controls and actual losses even at a soluble row. **Remaining implication:** obtain some admissible q with a winning pair on H, or force (25.1) for some pair rather than condition on it. The direct prime prescription in §23 has the wrong quantifier for the first, and the second cannot follow merely from the ability to impose the local factors. I would not continue expanding the list of controllable reductions without a different source of the pair.

## 26. R3c. Which branch is actually forced for a composite twist?

**Setup.** Take distinct primes `r₀≡7 (8)` and `r_i≡1 (8)` for `1≤i≤n`, one of the latter being the fixed p. Write `D=∏r_i=p q`. Use edges `ij` when `(r_i/r_j)=−1`; this is symmetric. Require an **odd number of spanning trees**. We can impose `(q/p)=−1` too, exactly the condition that p has odd degree; this is not needed for the rank or descent statements. Tian's Lemma 5.1 and Thm 1.3, as in §20, apply with his `m=n_Tian=D`, giving rank one. Let L be the mod-two graph Laplacian, `(Lx)_i=Σ_{j∼i}(x_i+x_j)` and `L₀` its reduced matrix deleting vertex 0. `L₀` is invertible by the matrix-tree theorem; equivalently the only even partitions are trivial.

**Branch theorem (PROVED relative to those inputs and §20).** All marked solutions obtained by the descent, including those from odd multiples in §22, have

    A=r²+2rs−s²=P a²,    B=−r²+2rs+s²=Q b²,     P Q=D,
    P=∏_{x_i=1} r_i,     Q=∏_{x_i=0} r_i,
    x₀=0,    (Lx)_i=[( (1+√2)/r_i )=−1]        (i>0).                (26.1)

In particular the odd-tree condition does **not** license assigning all auxiliary primes to the side opposite p, or even assigning all of them to Q.

*Proof.* Begin with the minimal primitive triangle as in §20. Color each vertex by the unique one of `m,n,m+n,m−n` containing its prime. The four factors are pairwise coprime. For `i>0` the other three factors have equal Legendre signs modulo r_i since their pairwise ratios are in `⟨−1,2⟩`. Each such sign is the parity sign of the edges to the corresponding color class. For **any** two-versus-two grouping of the colors, every vertex except possibly 0 therefore has even cross degree; vertex 0 does too by summing degrees across the cut. Invertibility forces the grouped partition to be trivial. Any two distinct colors could be separated this way, so there is only one nonempty color. This generalizes the step in §20 where a single nonresidue q was used; equality of three signs does not mean all three are positive.

The 3 mod 4 prime r₀ still excludes the two sums of squares; the smaller-triangle argument still excludes n. Thus `m=x²,n=y²,m+n=z²,m−n=D w²` in the triangle notation of §20. Parametrize as there. Coprimality of A,B and their residues 1,7 mod 8 give a partition with r₀ in Q. If `r_i|P` then `r/s≡−1±√2 mod r_i`, `B≡4rs`; if `r_i|Q` then `r/s≡1±√2`, `A≡4rs`. Hence on either side at `i>0` the quadratic sign of the opposite factor is that of `1+√2`, giving exactly (26.1). Uniqueness follows. This last calculation also applies directly to any primitive r,s with AB of squareclass D. The proof of §22 with this D now goes through: it only uses `D≡7 (8)`, the two squareclasses in the marked triple, and rank one for §22.2. In (22.1) take `K=(P+Q)/4` (prime to D); as before `D≡−P²` at its odd factors and `K` is even. This K is a **carrier**, not necessarily either ES row from §21. ∎

### 26.1. The second linear system: orientations

**PROVED.** Even the orientations in §23 are uniquely determined. Choose a totally positive prime `π_i` of norm r_i for each i. Let `π_i*` be π_i or its conjugate according as `y_i=0,1`, and let `U₀,V₀` be their respective products on the P,Q sides. Then `U=U₀ α²,V=V₀ β²` in §23. These follow from (23.1), coprimality and the unit calculation there, now allowing several prime ideals in each product.

First determine the bit y₀ using coefficients modulo 4. In `U₀=a₀+b₀√2`, the difference `a₀−b₀ mod 4` is independent of all the choices (all the u-coefficients of primes on this side are even, writing `u=√2`). In `V₀` the u-coefficient mod 4 is independent of the choices at positive indices and is odd, reversing sign upon conjugating π₀. These quantities must agree since both give r mod 4 after multiplication by the respective unit-norm-at-2 squares, as in §23. Thus y₀ is fixed.

For `i>0`, take C the product on i's own side and F the opposite product, both using the chosen orientations. By (23.1) we require

    χ_{π_i*}(c · conjugate(C) · F)=+1,          c=1+u/2.              (26.2)

All arguments are units at this prime ideal. Relative to the all-zero choices, the sign changes by `(-1)^((Ly)_i)`: conjugating a different prime j changes its character by `(r_j/r_i)`, and changing the evaluating orientation conjugates every argument back, with self factor unchanged and `N(c)=1/2` a square modulo r_i. Thus the bits at `i>0` solve a system with the same invertible `L₀`. Existence was already guaranteed by Tian and descent. Consequently the sign in (22.2) is computed from `U₀ V₀/η` in a nonzero component at l, exactly as before. No choice of a second marked point on the same composite twist can vary these bits.

## 27. Pair selection: what is new beyond single-prime rows?

**A genuine extra hit.** Take `p=1297`, `q=7·17`. The graph on 7,p,17 is the path `7—17—p`. Both positive-index signs in (26.1) are negative (bit 1), hence `P=p,Q=119`. Then `K=354=2·3·59`, with `59≡3 mod 8`. The simultaneous inheritance theorem ensures `118|rs` at one point. The pair `1,118` has sum q and gives an actual ES triple `354,1297·354,1297·3`. Yet **no** eligible prime q in the original §20 family has any such pair on full K for this p: the split bound in §21 leaves eight eligible primes, checked in §29. This is a distinction between the two transfer families, not new ES coverage (1297 is not even Mordell-hard). The same composite q also works at the hard prime 21121, though prime rows work there too. No elliptic input is needed to verify the triples once the appropriate pair is known.

**Recovery across twists at 7.** At the respective failures of §24, append `w=29569` to `(q₀,p)=(31,3049)`, or `w=18481` to `(79,577)`. This adds a leaf adjacent just to q₀, with bit 0 on the right in (26.1). Thus the old P remains and Q is multiplied by w. In both cases `w≡1 mod 77`. The new K is respectively 229922 and 210604856, both divisible by 154. The sign (22.2) at 7 changes to positive (§29); 11 is 3 mod 8 and 2 is automatic, so `154|H`. Postselect the original m=31 or 79 using `1+154=5·31` or `2+77=79`; these are legitimate pairs on both the new H and the corresponding old denominator. Here P is p or 1, so §25 applies with the new composite q in place of the old auxiliary prime. This really reverses the inheritance obstruction, but does not create the original pair.

**The other branch.** Appending 17 instead produces `P=17p,Q=31` and `P=17,Q=79p` respectively. In general with `P=pU,Q=V` one has `4K−p=p(U−1)+V`, not UV; with `P=U,Q=pV`, `4K−1=U−1+pV` need not even be divisible by p. It would be incorrect to attach an additive or inverse numerator UV to these K. Instead use the following unambiguous postselection test, in either branch:

    uv|H,   (u,v)=1,   m≡3 (4) positive,   m|u+v,
    uv | (p+m)/4    or    uv | (1+pm)/4.                            (27.1)

These are the two sufficient residual splits, with first denominator `(p+m)/4` or `p(1+pm)/4`. No reduction of p in the definition of H is performed. The next construction tests the *entire* set of choices of m,u,v at once.

## 28. A standard input giving exact control of the postselection space

**Theorem (CONDITIONAL on Schinzel's Hypothesis H for two linear and two quadratic polynomials).** Fix *any* prime `p≡1 (8)` and positive coprime integers U,V with `4|V`, `p∤UV`. There are infinitely many twists in §26, already with just three vertices, satisfying all of the following:

1. `q=q₀ t`, `q₀≡7 (8)`, `t≡1 (8)` are primes, `(q/p)=−1`; the graph is a path and the forced branch is `P=p t`, `Q=q₀`.
2. There is a marked point with `a=b=1`, `r−s=±1`, `r=U R`, `s=V S`, where R,S are primes **larger than `p³`**. Thus `H=K=rs`: these factors occur already before any change of point.
3. The **whole** set of admissible choices `(u,v,m)` in (27.1), permitting either denominator and every marked point, is exactly the same as when the carrier H is replaced by UV. The construction controls not just some divisibility but every allowable pair price simultaneously.

Here the input is the ordinary conjecture: for any finite list of distinct (up to associates) irreducible positive-leading integer polynomials with no fixed prime divisor of the product, there are infinitely many positive integer arguments making all values prime. The polynomials may be fixed after p,U,V; no uniform rate, short interval or size bound is invoked.

*Proof.* Write `ε=ε_p` as a sign, and put `δ=−ε`, `r=s+δ`. Then **identically**

    A=2r²−1,     B=2s²−1,     A+B=4rs.

Confine s to a fixed progression as follows. At primes dividing V impose `v_l(s)=v_l(V)`; at those dividing U impose `v_l(r)=v_l(U)`, by prescribing a residue one digit deeper. This gives `s≡0 mod 4`, so `A≡1, B≡7 mod 8`. At p prescribe one root `2r²≡1 mod p`. It is simple, so lift mod p² to give `A/p` any desired nonzero digit of sign `−ε` at p. Both r,s are units there, and `B≡2−4δr mod p` is nonzero (else `r=δ/2` would violate the root condition). Use only these prime powers in the step.

In this progression require the four integer polynomials

    R=r/U,   S=s/V,   t=A/p,   q₀=B

to be prime. The linear polynomials are nonproportional and the quadratic ones are irreducible over ℚ by nonsquareness of 2; constants and affine substitution do not change this, and the two quadratics have different centers. At every pinned prime all four values are units by construction (at a prime dividing one leg the other is ±1, so A,B are ±1). At 3 and 5, if unpinned, the quadratics have no root since 2 is nonsquare; the two linear forms leave a residue. At any remaining prime ≥7 at most six roots are forbidden. This also proves primitivity. Schinzel H applies. Take s sufficiently large, so R,S exceed p³, the prime vertices are distinct, and `A,B>0`.

To verify the graph without prescribing the t–q₀ edge, first `B≡4rs mod p` gives `(q₀/p)=ε` by the root calculation in §20. We prescribed `(t/p)=−ε`. Now

    (q₀/A)=(rs/A)=(−1/r)=δ.

Indeed `A≡1 (8)`, `A≡−1 mod r`, `A≡1 mod s`, and reciprocity applies to the odd parts. Hence `(q₀/t)=δ ε=−1`. This gives the path and the required product sign. The primitive r,s give a marked point directly, and (26.1) shows its branch is forced. Tian is not needed to *supply* this point.

Finally in (27.1) `m≤uv+1`. In the first mode `3m≤p+4`. In the other, the §21 proof that `m≤1+(p−1)²` uses only `m|u+v`, `4euv=1+pm`, not primality of m. Consequently `uv≤p³` in both modes. Since R,S are larger, `uv|H` is equivalent to `uv|UV` for every candidate. This also holds if one permits taking divisors on different marked points of this twist, since the total possible carrier is already K. ∎

**Quantifiers, including the extreme choices.**

* With `U=1,V=4` the carrier has no valid pair: `uv=1,2,4` gives, up to swapping, sums 2,3,5 respectively. Only m=3 at price 2 could work, but both `(p+3)/4` and `(1+3p)/4` are odd. Thus even full inheritance on a Tian path with `(q/p)=−1` cannot guarantee any winning pair *after* reduction. For p=17 and 41 such examples exist without assuming H (§29).
* With U=1 and V the lcm of all integers ≤p³ prime to p, the constructed **single** twist allows every possible pair for p in (27.1). Indeed `p|uv` is impossible in the second mode, and in the first would imply `p|m`, whence `p|u+v`, contradicting coprimality. There is no circular requirement to know a solution in order to choose this twist. Conversely an actual split still requires `m|u+v` and `4uv|p+m` or `4uv|1+pm`. The two price tests without `uv|H` exhaust the prime problem: by `notes/z84/GEOM_LATTICE.md` Thm 1, the Type II core gives `m=4ebd−p`, `m|b+d`, `bd|(p+m)/4`; the Type I core gives `m=(4ebt−1)/p`, `m|b+t`, `bt|(1+pm)/4`. Reduce a common factor of either pair since both entries are units at m. The converse is the elementary residual split. Thus **relative to H, postselection on the universal twist is equivalent to ES(p), not a deduction of ES(p) from H.**

There is no bound here saying q itself is small; it can be arbitrarily large on both sides of this comparison. This distinguishes the price of generating a pair from the price of furnishing a carrier for it.

**Weakening the input.** For conclusions 1 and 3 and the full-inheritance point in 2, one need not insist that R,S themselves be prime. Pin s at each additional prime ≤p³ to avoid the four zeros, possible by the same root counts. This finite, possibly enormous, refinement leaves R,S with no prime factor ≤p³, which is all that the price argument used. Apply Schinzel H just to the two quadratics in the new progression: at pinned primes they are units and at all others their four possible roots cannot cover the field. Thus the exact postselection space already follows for Tian paths from the ordinary two-quadratic case.

**Unconditional squarefree control, not a Tian path claim.** In this last progression one can make `A/p` and B squarefree simultaneously by elementary sieving. In terms of the progression parameter n, at an unpinned prime l the roots of both quadratics are simple (before substitution they are roots of `2x²−1`); at most four classes mod l² are lost. For fixed Z the surviving density after primes ≤Z is therefore bounded below by an absolute positive constant by CRT and the convergent Euler product (2 is pinned). On `1≤n≤H₀` a larger prime with square dividing one of the values is at most `C H₀`, C depending on the fixed progression. Thus their total cost is `O(H₀/Z)+O(π(C H₀))`; take Z large, then H₀ large. Since A and B are coprime and `p∥A`, this yields an actual squarefree D=AB and an explicit triangle with this same K and the exact same price options **at this branch**. It does not impose the prime classes on the factors of `D/p`, a tree condition, rank one, or uniqueness of the branch. This control isolates what the Schinzel input gains: the prime shape and forced branch, not the solution of the divisor test.

## 29. R3c checks and decision

**Replay (single-engine EVIDENCE).** `(ulimit -v 1200000; timeout 60 uv run --offline --no-project --with sympy python -B scripts/z90_bridge_composite.py)`. The small graphs are checked by exhausting the mod-two reduced Laplacian inputs for injectivity and the two choices of orientation at each vertex for (26.2) and the mod-four rule. The appended primes, 7 signs and inherited pairs in §27 are checked, including the opposite outcomes with 17. On the fixed §20 prime-q test, 0 of 8 eligible q at 1297, and 5 of 115 at 21121 (`23,79,223,359,919`) work even with full K. The q=119 triples are checked by integer cross multiplication. For the empty postselection case `U=1,V=4`, two direct instances `(p,r,s,t,q₀)` of §28 are

    (17,92789,92788,1012917473,17219225887)
    (41,1398211,1398212,95365561001,3909993593887).

These have both large prime cofactors and the forced partition. F1: the descent uses squarefree D with p a prime vertex, and the illustrations require the nonresidue sign, unavailable at a square. F2: the pairs give 4/p, not a transport to 8/p. F3: no prime-rank assertion for arbitrary composite replacements of p. F4: 577 is a star zero, and 3049 tests the other obstruction branch; neither row repair gives a new range of ES.

**Decision.** The extra vertices can produce a new winning pair and reverse an actual reduction loss, but do not by themselves distinguish the empty and universal prices. Even an existential choice of one twist containing *all* candidate prices has been furnished under a named standard conjecture independent of ES. What remains is still to force one of the *matching pairs* in (27.1). That is not supplied by the rank statement, the graph construction, or the prescribed primality. I would retire enlargements of this carrier approach: to use the elliptic point beyond its full factor set would require a genuinely different transport, not more controlled orientations or more twists. No implication to ES at every sufficiently large prime is claimed.

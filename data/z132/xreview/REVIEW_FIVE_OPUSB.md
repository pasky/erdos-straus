# Hostile review B of z132 FIVE (Opus) — `notes/z132/FIVE.md` at `19688fb61`

Reviewer: Claude Opus (side agent z132-rfiveb). This is an independent cross-lab review of Astra work. I read the note via `git show 19688fb61:notes/z132/FIVE.md`. The diff `471e59584..19688fb61` touches only that file: there are no scripts or data to replay.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor and presentational, plus two required precision fixes (R1, R2). I found no fatal flaw, no fatal fixed divisor and no square obstruction. Nothing here is a claimed proof of ES, and nothing needs to be flagged. **Triage: NULL** (I agree with the note). The labels are correct as stated: §§1–2 PROVED, elementary; §§3–4 CONDITIONAL on Schinzel H.

## 1. What I checked by hand, line by line

**§1, the retaining criterion (2).** Everything below checks out.
* The setup: `G=(m+Y)/20` is integral because `Y≡9 mod 20` for `y≡±3 mod 10`. I checked `k=(1+dY)/5`, `n=5p+dY` and identity (1).
* The two-unit-fraction criterion `ab|pC, n|a+b`. If `ab|C` then `a+b≤C+1<n`. `p²∤ab` because `p∤C`.
* Passing to `R′=Cr/t`: `rt|C` follows from `r|C`, `t|C` and `(r,t)=1`. I checked `R′|C²` both ways, and that t is invertible because `(C,n)=1`.
* `k′`, `x′=Ck′−R′` and the remainder `R′/(pCx′)`. The third denominator is integral: `R′|C²k′` and `R′|CR′`.
* `R′<R`. From `R′−R=C(5r−dYt)/(5t)` with denominators prime to n we get `n|dYt−5r`.
  * In the negative case, `r>(4C−1)/5` forces `r=C`, `t=1`. Then `dY−5C∈(−5C,0)` can only be `−n`, so `dY=C+1`, which is false mod d.
  * In the equality case, `R=R′|C²` gives `Y|25G`, so `Y|m` (because `5∤Y` and `20G=m+Y`). This is impossible, since `Y≡4` while the divisors of m are `≡1 mod 5`.
* `A`, `M=dY−20A`, `R′=GdM+A` and `B=25GA/R′`. B is integral via `20R′≡−M (mod d)`.
* The derivation of `5GJ=B(dY−M)` and `M|d(25G−B)`, and the converse. A is integral because `dY≡14≡M mod 20` (`d≡6 mod 20`). I checked `25G>B` and `n|p+4R′`.
* The factorization `J(5GL−YB)=(2MB)²`.
* `y=3`: `4MB≥56>45=5Y`, so no completion exists, with no size hypothesis, for any §1 input.

**§2.** I checked all the identities in (3) and (4), and `A=zG`, `C²/R′=5sd²`, `B=5sz`, `L=5`, `J=20sz²`. As stated, (4) is an ES identity for any integral parameters with `d>z`; p need not be prime.

**§3, inputs to Schinzel H.**
* **Price.** I compared against the definition in z127 WILD §0: an active shift has a positive divisor with `(q/p)=−1`. For `p≡1 mod 840` we have `(2/p)=(3/p)=(5/p)=1`. So every divisor of each shift in (5) is positive. The cofactors `i+1` are products of 2, 3 and 4, 5, 6. The list of `bc≤5` is complete: (1,1..5), (2,1), (2,2), (3,1), (4,1), (5,1). At m and W, `(·/p)=(−5/·)=−1` because `m,W≡11 mod 20`. So `H=5`, with only `5p+1=6mW` active. This also places p in the all-one residual of WILD §2: every prime of `mW` is `≡1 mod 5`.
* **Local data.** I verified all four recipes by hand:
  * Outside 2, 3, 5: `M=d=6`, `y=1`, `m=1`, `p=1`, `U=36/5`.
  * At 3: `M=5`, `d=6`, `y=0`, `U=5`, `m=1`.
  * At 5: `m=4s(31−20s)−1`. The Hensel root is simple with derivative `≡2`, and `s≡3 mod 25`, so `U=(37−24s)/5≡3` is a unit. We have `1+4Ms≡4`, `M≡14 mod 20` and `y≡±3 mod 10`.
  * At 2: `m=4s(3−4s)−1=3`. `W=1/3≡3 mod 4`. The quantity `1+4Ms≡9 mod 16` is a 2-adic square. `M≡2 mod 4`.
  * Hence `m,W≡11 mod 20`. Also `e` is integral at 2, 3 and 5 (`7|e` is harmless, since e need not be a unit).
* **No fixed prime divisor elsewhere.** At ℓ>100, ℓ∤N, the leading coefficients are `4s⁴z³/5` (p), `4s³z²` (m), `s²z²/5` (U) and `sz/6` (W). The degenerate reductions at `ℓ|sz` are also correct (`m≡−1` at ℓ=s; `m≡4sa²−1` when `z≡0`). The degree is 64<101.
* **Irreducibility.**
  * I checked the transforms `Rd=Y+P`, `5R²U`, `Qm`, `5RQp` and the nine constants c. The largest is `c=24`; `c=2/3` puts a 3 in the denominator, since `3∤RQ`.
  * I checked the root windows: endpoint bounds and sign changes at `−P±¼`, `−T±¼` and `±¼`.
  * A rational root must have denominator dividing 3, which forces it to be at a centre. The centre values are `cRQ`, `Q+1+cRQ` and `RQ−1+cRQ`, all nonzero.
  * The `Y=y²` step is correct: one negative real root θ shows that θ is not a square in `Q(θ)`.
* **Squares.** Every polynomial in the list is irreducible of degree ≥2 in a, so none is a square.

**§4, the lock.**
* (6) follows from `4x≡p` and `(FA,k)=1`. Here `(x,k)=(x,p)=1` for prime p, because `x<p`.
* The h=1 case equals the two-divisor criterion for completions retaining x (both orientations), so "no ES solution retaining x" is correct.
* The enumeration over `a₀v₀|6s`, `b+f, c+g≤1` is complete, because `x=6sWU` is squarefree with 5 distinct primes.
* The field reduction is correct: `U≡(Q−1−D)/(5R)` uses `Rz=Q`. The discriminant lies strictly between `(RQ−2)²` and `(RQ−1)²`, and `D₊∈(Q−½,Q)`.
* `B₀` is needed. See §2 below: it is not cosmetic.
* The conjugate-ratio argument holds: with `ρ_D=RD₊²>4(Q−1)²>ρ_U²` and `ρ_U∈(1,2(Q−1))`, `D^iU^j∈Q` with `|i|,|j|≤2` forces `i=j=0`.
* The case analysis for II/I and the valuation arguments both hold: `6v₀/a₀` square ⇒ `≥1`, and in case I, `v₂(λ)<0` with y odd.

## 2. Independent replays

All replays ran in the scratch directory `mktemp -d`, using uv, `ulimit -v ≤3 GB`, one process each and runs of 90 s or less.

* **A. Symbolic (sympy).** All of (1), (3) and (4) hold identically in s, z, a. So do the §1 quantities on the family (`A`, `R′`, `C²/R′`, `B`, `L`, `J`, the factorization, `x′=G(d−z)`), every §3 transform (`Rd`, `5R²U`, `Qm`, `5RQp`, and all eight c-shifts) and the §4 identities `Y=H(d)`, `5k=dH+1` and the U reduction. The degrees are 2/4/4/6, and the leading coefficients match.
* **B. Criterion (2) against direct enumeration** of every ES completion retaining `pC`, by coprime divisor pairs of `pC`:
  * Hard-shaped primes `p≡1 mod 24·5` below about 6.5·10⁵, with every `m|(5p+1)/6` that is `≡11 mod 20` and has all primes `≡1 mod 5`, `W≡11 mod 20`, and every `y≡±3 mod 10` with `Y<m`. This gave 626 cases under the strict all-one branch and 3021 under the relaxed one.
  * The two methods agreed exactly in all cases, and every completion set was empty. This includes all cases with `y=3`.
  * Positive cases: I searched the §2 family for p prime meeting all of §1's hypotheses. I found three: `(s,z,a)=(133,1,1)` with p=6314619193, `(223,1,7)` and `(368,1,26)`. In each, direct enumeration finds exactly one completion, `x′=G(d−z)`, and the criterion agrees.
* **C. Local preparation.** I built s, z and a₀ by CRT for N=1, and for `N=2⁵3³5³7²·103·10007`. This used brute-force Hensel roots and square roots mod `2¹⁴`, `5⁸` and `3⁸`, and `ℓ³` elsewhere. In both cases s is a prime of 121 or 152 digits, and Λ has 119 or 150 digits.
  * For `t=0..3` all 12 values are integral and are units at every local prime.
  * The congruences hold: `p≡1 mod lcm(N,840)`, `m,W≡11 mod 20`, `M≡14 mod 20`, `y≡±3 mod 10`, `y≡1 mod s` and `Y<m`.
  * Fixed-divisor scan: for every prime from 101 to 4000 outside Λ, some `t` (the first good t was at most 2) makes all 12 values nonzero mod ℓ.
* **D. Irreducibility and windows.**
  * `factor_list` shows that all 12 polynomials in a are irreducible over Q, with total degree 64, for `(s,z)=(101,1)`, `(103,3)`, `(127,10)` and `(101,35)`.
  * mpmath, 60 digits: all 27 cubics have their three real roots in the claimed ¼-windows, for `(101,1)`, `(103,3)` and `(997,13)`. The discriminant is not a square, and `D₊`, the U-ratio and the D-ratio inequalities all hold.
* **E. Classification of l in §4.** I worked in exact arithmetic in `Q(D)` for `(s,z)=(101,1)`, `(103,3)` and `(107,2)`. Each has 486 tuples. The pattern is the same for all three:
  * 6 are square polynomials. Writing `h²=λY`, they have `λ∈{36,9,4,1}` (case II, giving `h=6y, 3y, 2y` and the original `y`) and `λ∈{1/4, 1/(4s²)}` (case I, where h is not integral since y is odd). This is exactly the note's conclusion.
  * 54 are constants, and all of them are **negative**.
  * 48 are non-square rational multiples of Y.
  * 378 are genuinely quadratic with nonzero discriminant. These are the only ones that need the fresh-prime congruences.
* **F. Lock against actual integers.**
  * Setup: 160 values of a at `(s,z)=(103,1)` and `(113,1)` passing integrality, with W and U not necessarily prime, giving 68,040 tuple evaluations.
  * The congruence `r≡l(d) mod k` held in 67,068 cases. In each of the 972 others, the failing part of k consisted only of fixed denominator primes, i.e. it was absorbed by `B₀`. For example, `41 | RQ−Q−R = N(Q−1−D)·R` at s=103, z=1, and 41 divides k for some a.
  * So the note's formulation `k|B₀(h²−l(d))` is correct and is genuinely needed. A plain congruence mod k would be false.
  * There were zero rivals with `h<y`. A separate run on 6 a-values with W and U prime also found no rivals.

## 3. Debate and stress points

* **Simultaneous primality.** There are 12 polynomials, with positive leading coefficients, all irreducible, and no fixed divisor: at local primes the values are units for every t; at ℓ>100 the degree is 64<ℓ and nothing vanishes identically. H applies as stated. The extra §4 congruences sit at fresh primes, with about ℓ/2 nonsquare classes against at most 64 forbidden ones, so they preserve these conditions.
* **"p≡1 mod arbitrary N".** This is correct: the recipe "outside 2,3,5" applies uniformly at primes of N. s∤N is forced because s must be a unit there. This is not a contradiction with the Mordell obstructions: (4) is a polynomial family in a new variable, not an identity in p. The note says so.
* **Value.** (4) is an explicit ES identity, so the conditional primes are ES-paid by construction. Their interest lies only in the taxonomy (price five, residual branch, rigidity at k). NULL is right; no STATUS or FRONTIER movement.
  * Side remark: on this family `m≈Y²/Q > 400W²≈400Y²/(36R²)`, since `s>3`. So WILD §2.1's NF1 can pay only at W, not at m. This is consistent with "beyond the PUSH lock range" (`m≍p^{2/3}`).
* **Sharpest claim**: "the unrestricted minimum is y≍p^{1/6} at its own level". It is proved only for **sufficiently large** a in the H-supplied set, after the §4 exclusions. The §3 theorem text says "their minimum debt at k is y (§4)" without the "large a" qualifier. See R1.
* **Links.** `PUSH.md` is absent from the tree at `19688fb61`, but it is on `main` (`3aa5beb8f`), so the link will resolve after the merge. PUSH §1 uses the same lift and debt notation as FIVE §4.

## 4. Required fixes (by location)

* **R1 (§3 theorem, sentence "their minimum debt at k is y (§4)"; §0 "attains the unrestricted minimum").** Add "for all sufficiently large a in the supplied set". Also state that the §4 fresh-prime congruences belong to the progression to which H is applied (§4 says this; the theorem should too).
* **R2 (§3 "no local obstruction").** Say explicitly that every remaining prime exceeds 100>64, the total degree. A product that does not vanish identically therefore has a non-root residue class. At present this is only implicit.

## 5. Recommended (non-blocking)

* **N1 (§4, constant/`c·H` case).** The replay shows that the constant reductions are always negative (forced by the sign in (7)). A non-square multiple `c·Y` can never equal `h²` over Q. So the reciprocity/Dirichlet step for "a nonsquare constant or constant times a polynomial square" is vacuous, and only genuinely quadratic l need fresh primes. Simplify, or say so.
* **N2 (§4).** Add one sentence saying that `B₀` absorbs fixed primes such as those dividing `RQ−Q−R`, which can divide k. Without it the reader might think a plain congruence mod k holds; it does not (see 2F).
* **N3 (notation).** R is reused (§1 `Gd²Y` vs §3 `4sz`), A is reused three times (§1, §2, §4), and U clashes with WILD's set U. In §4's first sentence, `u=Ah` is used before A is defined. Rename or reorder.
* **N4 (§3).** State `s∤N` and that the prime values exceed 5 (both are implicit).

## 6. Coverage and what was not checked

Checked: every displayed deduction in §§1–4 by hand, with the replays in §2 above. Not checked:
* Schinzel H itself (the hypothesis).
* Any numerical instance with all 12 values prime. This is infeasible, since Λ has about 10¹¹⁹. Only the local and fixed-divisor conditions were checked.
* An execution of the §4 fresh-prime choices for a concrete (s,z).
* The upstream WILD, PUSH and SMALL results beyond their interface definitions (price, negative divisor, lift and debt, the two-divisor criterion).
* Priority or novelty.

The replay scripts lived in scratch only and are not committed, per the task.

Result: At a prescribed large hard prime, ≫log²p/log log p distinct prime leading coefficients each approach some exact CM target to within O(log²p) in signed integral error, without forcing the innermost shell. Label: PROVED rel. Dirichlet GRH and PNT for §2; Assessment of transfer; finite tests EVIDENCE
Scope: A proposed bridge at prescribed p, not ES at every large p, not even conditionally.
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

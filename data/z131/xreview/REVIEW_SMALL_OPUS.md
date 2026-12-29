# Hostile cross-lab review of z131 SMALL (Opus)

Reviewed: `notes/z131/SMALL.md` at `5ef6433e8` (diff `a0563abc2..5ef6433e8` touches only that note; no scripts or data).
Reviewer: Claude Opus (other lab than the Astra author). Context read: CHARGE §§1,3 and HEIR §§1,3 at `5ef6433e8`.

**Verdict: ACCEPT-WITH-FIXES** (all fixes expository; no mathematical error found).
**Triage:** NULL as proposed is acceptable. Optionally one BARRIER-SCOPED line in FRONTIER §6 for §5 ("the factor-two
exit from a locked debt-two Type II level is not automatic: past the cubic cutoff `pC` completes iff `λ|d`").
Merge it with an existing locked-debt line if one has the same root cause. STATUS delta: none (agreed).
**No CLAIMED proof of ES. Nothing here bears on ES at any prime beyond the stated pointwise scope.**

## 1. What was checked by hand, line by line

**§1.**
* Setup (1)→(2): `kC=Gd(V+dh²)`, and `(k,x)=1` (from `4x=p+k`, `k<p`), so `λ=(V+dh²)/k` is integral.
* `nV=pλ+dh²` (I expanded it via `4x=4GdV`); `(h,V)=(h,λ)=1`.
* `p∤n`, `(h,n)=(C,n)=1`. Jacobi symbols `(r/n)=1` for `r|C` (including `r=2` when `8|n+1`), so `(p/n)=−1`.
* The three-term identity for `4/p`, verified exactly.
* Completion criterion for `n/(pC)`. The standard two-divisor reduction gives `ab|pC` and `n|M(a+b)` with `M|pC`.
  Since `(M,n)=1`, this becomes `n|a+b`. The case `ab|C` is impossible as `a+b≤C+1<n`. Removing one `p` then gives
  (3) at `t=1`. The converse holds without coprimality. This is robust even if `p|C`.
* (4): `n|p+4wy²t²` via `4C≡1`; the identity `x′=wy(pz+yt²)/n`; `k′≡3 mod 4` (note `p≡1 mod 4`); `w|x′` since
  `(w,n)=1`; `d′≥y`, so the debt is at most `t`; squarefree reduction `w=ga²` gives gcd ≥ `a·d′`.

**§2 Lemma.**
* `E` and `L` are integral, and both relations in (6) hold.
* Position `E=0` gives `R′=R` and forces `h|t`. The valuation check uses `ord G≤1` and `(λ,h)=1`.
* Position `L=0` gives `R′=dh²/(4λ)=R/(4C)`.
* Case `E<0`: `szw≤BC/n≤B/3`, and the displayed identity is exact. If nonzero, `d|zws`, so `d,z,zw≤B/3` and
  `|B−4zws|≥1`, which gives `C≤AB³/27+B/3`. In the zero case `λt²=4h²dz²w`, so `h|t`.
* Case `L<0`: symmetric, giving `F|yws` and `C≤4A³B/27+A/3`. Its zero case `A=16FBy²w` gives `R′=h²/(16Gλ²)=R/(4C)²`.
* Case analysis complete: `E<0` (any L), `L<0` (any E), `E=0`, `L=0`, and the remaining case `E,L>0`.
* Double positive wrap: `KC=w(dL²+4FE²+EL)`, `ad=wE·Az`, `bF=wL·By`, `ab=HW`, `λ|b` via `B|dL+E`. The congruence
  `λ|16wE²a+K²` gives `K²X≥λ/17` with `X=wE²a`. The identity for `K²C` and both reciprocal identities `XY=W³H`
  (`Y=wL²b`) hold.
* Final bound: `Y/K²≤17W³H/λ` and `4X/K²≤4W³H/Y≤4W³H/λ` (using `Y≥b≥λ`). With `W<H/4` this gives exactly `21/64`, and
  `H²/2<(43/64)H⁴/λ` since `H≥4λ`.
* The "no prime/squarefree n" remark is correct: only `n≥3C` and `4C≡1 (mod n)` are used.

**§3.**
* (8): `y/z=v²/(4Gλ²u₀²)`, and the reduced numerator·denominator divides C iff `λu₀²B(v)|d`. I checked that `G` always
  divides `4Gv²/gcd(v²,4G)²` at odd primes and at 2. That is exactly why the quotient is `B(v)`.
* The valuation table of `B(v)` (odd primes and 2) is correct, giving `v|2G s(d/λ)` plus parity.
* Sufficiency: for the reduced ratio, (3) holds by `dh²≡−pλ` and `4C≡1` (verified).
* Second position: `λ=1`, `w=Ga²`, `h/t=4Gya`, `ya²|d`. In the converse with `y=v/(4G)`, (3) holds via
  `16G²d²−1=(4C−1)(4C+1)`.
* Lower bound: `t=hu₀/v≥h/v`, and every Type II competitor at this n yields (3). Exactness `h/D` and the completion
  test `D=h` at `C>λ³h⁸` follow. Global consequences: correct as stated.

**§4.**
* Case 1: `k′=k−4d/λ`, `x′=x−d/λ`.
* Case 2: `n+1=(λ−1)λ(λ+1)` and `4Gd²=B₀(n+λ²)`. I checked directly that `λ(pz+y)≡−n≡0 (mod n)`. Also `λ∤d` in
  case 2, so the case is genuinely extra.
* Necessity:
  * `4|L` since n is odd, and `L<0` is impossible as `syw≤4/3<4≤s`.
  * The constant comparison for `E<0` holds for `λ²>63/11`, i.e. `λ≥3`.
  * Rescaling by 4: `ab=λW`, `λ|b`, `λ|4X+K²`, identity (9), `a≤W`, `X≤W³`.
  * `K≥3`: coefficient `53/576<1/4`.
  * `K=1`: convexity on `[W,W³]`, with `f(W)−f(W³)=(W²−1)(4λ−W)≥0`.
  * Equality forces `G=l/E`, `B₀=wE²`, `λ=4GB₀+1`, `d=B₀(λ+1)`.

**§5.**
* Example 1: CRT compatibility (`210|G` makes `(n,840)=1`). `p≡−4λ²` gives `n|p+16Gd²` and `n|pλ+4d`. `V` is odd,
  so the debt is exactly 2. CHARGE §3 (2) holds for large p since R and `x/k≈n/4` are fixed.
* Example 2: `n=20d−1≥839>119`, `λ∤d`. With `r≡3 (mod 4)`, `r|p+1`, the divisors `1,p` of `px` give a completion at
  level `k=r`, so p is soluble.
* CHARGE §3 hypotheses match (1) with `t=n`, `U=u`, `W=h`, `D=d`.
* HEIR remark: after reducing HEIR's `G=ga²` to `g`, its λ becomes exactly `a` (credit `g·ad`, `C=ga²d`). This
  confirms the note's caution.

## 2. Independent computation (sampling only; scratch `/tmp/z131small.HbVm`, one process, <1 GB, each run <90 s)

The criteria depend only on `(G,d,λ,h)` and `p mod n`, with `p≡−dh²λ⁻¹ (mod n)` forced by (2). I brute-forced every
`yzw=C` and every `t<h` in (3):

* **§4 theorem:** 29,640 cases (λ odd 3…39, squarefree G≤39, 60 consecutive d from the cutoff upward), **0
  mismatches**. All 19 case-2 instances complete.
* **Sharpness:** below or at the cutoff (λ<30, G<20) there are 16 exotic completions with `λ∤d`. 15 are exactly case
  2 at equality; one is strictly below the cutoff (ratio 1/6).
* **Lemma:** 18,669 solutions of (3) at small C (h≤6). 1,326 lie off the two positions, all with
  `C≤0.028·H⁴/λ`, so there is no counterexample.
* **(7), sufficiency without size hypothesis:** 65,560 cases. The constructed drop is always realised, and `D|h`
  always holds. There are 1,790 strictly better drops below the cutoff, as expected.
* **(7) exactness above `C>λ³h¹⁶`:** 106 random samples (h∈{3,4,5}, λ∈{1,2,3,5}, C up to ~2·10¹¹), 62 of them with
  `D>1`. **106/106 agree.**
* **Realised case 2:** at `G=1, λ=5, d=6, n=119` with actual primes `p≈3·10¹²` (3 primes) I checked:
  * the lift and the debt 2;
  * CHARGE (2), and the absence of any completion retaining `x` by full divisor search;
  * a completion retaining `pC` via `(a,b)=(5,6p)`, matching `(y,z,w)=(λ,G(λ+1),B₀)`;
  * that `x−1` pays at `k−4`.

  (This uses G=1, not the note's `210|G` Mordell-class version.)

**Not checked:**
* §5 examples at their actual sizes or in the Mordell classes.
* Example 2 numerically.
* CHARGE §3's proof, beyond confirming that its hypotheses are met.
* Whether "★" denotes exactly the `r|p+1` family.
* Priority or literature.
* Any global-minimum or supply claim, since none is made.

## 3. Required fixes (by location)

1. **§0 Result**: replace "sufficiently short λ" with the explicit cutoff `C>λ³h¹⁶` (`C>λ³h⁸` for completion only).
   Replace "pays at a neighboring level" with "pays at level `k−4B₀` (new x `x−B₀`)".
2. **§2, `E<0` and `L<0` bullets**: add the one-line derivation of `C≤AB³/27+B/3`: `d|zws` gives
   `d,z,zw≤B/3`, and `|B−4zws|≥1`, `|Adz−s|≤Adz+s`. Do the same for the symmetric bound.
3. **§2, final display**: state the two bounds actually used. The first is `wL²b≥b≥λ` (from `λ|b`), so
   `4wE²a≤4W³H/λ`. The second is `K²wE²a≥λ/17`, so `wL²b/K²≤17W³H/λ`. Otherwise the role of `λ|b` is invisible.
4. **§3 "Global consequence"**: "an odd prime debt dividing G pays in full when 4|d" holds at `λ=1` (in general
   `4λ|d`). Say so.
5. **§4 Necessity**: add "(n odd)" to "L is a multiple of 4".
6. **§1, HEIR remark**: say explicitly that the squarefree reduction of HEIR's `G=ga²` has `λ=a`.
7. **§5**: "These examples are soluble elsewhere" should name which ones. Example 1 pays at `x−1`; example 2 is
   soluble via `r|p+1`.
8. **Review line**: update to cite this file once fixes land.

None of these changes any statement or label. PROVED (elementary; §5 rel. Dirichlet and CHARGE §3) is correct.

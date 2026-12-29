# REVIEW_ONE_OPUSE — hostile cross-lab review of z131 ONE §8 at `c32a71246`

Reviewer: Claude Opus (side agent z131-ronee). Author lab: Astra (GPT). Reviewed: `git show c32a71246:notes/z131/ONE.md`,
diff `32cdc090e..c32a71246`. Only `notes/z131/ONE.md` changed: two §0 lines, the F4 screen, the scope range and the new §8.
The diff adds no scripts and no data. Context read at `c32a71246`: ONE §§0–7, z129 BIT §1 (the definition of Ω) and
REVIEW_ONE_OPUSC (for the earlier findings). I treated §§1–7 as already under review and checked them only where §8
depends on them.

**Verdict: ACCEPT-WITH-FIXES.** I agree with triage NULL (a strengthening of a partial transfer) and with STATUS delta
none. There is no CLAIMED proof and no major flaw. I found no mathematical error in §8. The exact separation (15) holds, and
its uniqueness clause holds too. The changes in (16) to the counting of §§3–4 and §6 work as stated. The fixes are about
scoping, the §0 bookkeeping and two small gaps in the exposition.

## 1. Coverage

| part | depth | outcome |
|---|---|---|
| (14), the I→II transfer | by hand; numerically at 15 toy levels | correct; credit x, gcd G, debt 2u |
| §7 corollary (no I lift with `u≤Y^.0001/2`) | deduction only; §7.2 itself not audited | follows from §7 item 1 and (14) |
| §8.1, (15) | line by line, all four branches with W; uniqueness; H=1; brute force (below) | correct |
| §8.2 marker density in b, at most 26 markers per b, compatibility with Ω and §5 | by hand | correct |
| §8.3 integrality, `k≡3 (4)`, `v|x`, the exhibited lift and its gcd d | by hand; toy CRT construction | correct |
| §8.3 exponents (x/k, q, W, left sides of (1), k, GRH moduli in both applications) | recomputed | correct; see §3.4 |
| §8.3 sieve changes (marker in H, root classes, `(J,dH²−1)=1`) | by hand | correct; see §3.5 |
| §8.3 second moment (the `g|H²−H'²` congruence, equal-H spacing, the `g>v` and `L<g≤v` ranges) | recomputed against §3.3 | carries over verbatim |
| §8.3 thin claim (`(a₁+1,M₁)=2`, (9), no shortcut, multiplicity, upper count, the terminal (15)) | by hand | correct |
| external | Dirichlet GRH, the GRH ψ(x,χ) bound, PNT in progressions, CHARGE §3, BIT, §7.2 | not audited |

## 2. Replays

Scratch was `mktemp -d` (`/tmp/opuse_one.SIyoSt`). I used `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`
and `timeout 90`, with one process and each run under 70 s. The scripts were not committed. These are finite checks of the
exact lemma and of the algebra. They do not reach the asymptotic range.

* **(15) by brute force** (`t81.py` seed 1, `t81b.py` seeds 2 and 7). I took random primes `p≡1 (4)` in `(10¹²,10¹⁴)`,
  `d∈{1,3,5,7,73}` and `H∈{1,2,3,5,7,9,11,13}`, with levels `k=(pdH²+1)/j`, j even and below 200, `k≡3 (4)`, `d|x`,
  `(H,x)=1`, and (1) holding with W=2dH. At each level I enumerated every G|x, every D|x/G and every `h≤W` with `(h,V)=1`,
  of both types. This gave 141 levels (21+60+60), with 15 distinct pairs (d,H), including d=73 and H up to 13, and at least 38
  levels with H=d=1 (the `t81b` runs alone), which is the terminal case of the thin claim. At every level the following held:
  * all Type I debts `≤W` are multiples of H, and the minimum is H;
  * all Type II debts `≤W` are multiples of 2dH, and the minimum is 2dH;
  * the Type II minimizer is exactly `(G,D)=(d,x/d)`.

  There were no failures.
* **§8.3 toy construction** (`t83.py`). I used d=73 and v∈{146, 438, 1460}, with `M=lcm(8v,840)`, `a≡1 (24)`, `(a+1,M)=2`,
  and H∈{11,…,23} avoiding the root classes. J satisfied (16), `(J,dH²−1)=1`, and p was the first prime in the CRT class.
  Over 15 trials, k is integral, `≡3 (4)` and in `(0,p)`. Also `v|x`, `k|1+4(x/d)(dH)²`, and the (14) image
  `k|p+4d(2xH)²` holds. I brute-forced 13 of these levels with `(H,x)=1`, even though (1) fails at toy size. All 13 have I
  minimum H and II minimum 2dH.
* **Marker density.** `(1/φ(24))·log(.003/.002)=0.0507>0`, as the PNT gives for the reciprocal sum.

## 3. Line-by-line findings

### 3.1 (14) and its corollary
`p+4(x/G)(2Gu)²=p+16xGu²≡p+4pGu²=p(1+4Gu²) (mod k)`, because `4x≡p`. The gcd is `(2Gu,G)=G`, the credit is
`(x/G)·G=x` and the debt is 2u. The corollary is correct as a deduction. If an I lift with `u≤Y^.0001/2` existed at a §7
level with `b|x`, its image would be a II lift of debt `≤Y^.0001` at the same level, and §7 item 1 excludes that. Note
that this makes §7 item 2's "no unit exit" (G=x, u=1) a consequence of item 1. That is consistent, and worth one clause.
The corollary inherits §7.2's status, which I did not audit.

**Structural remark (recommended, R1).** (14) gives a general inequality at every level:

    II minimum ≤ 2·min{u : Type I lift}.

So a Type I-locked level whose II minimum exceeds the incoming v must have **all** its I minimizers with gcd `D≥v/(2h)`.
This is a necessary condition, and §8 meets it exactly with D=d. The separation ratio is exactly 2d, so it is bought
entirely by the marker size `Y^.002`. Saying this once would make clear why the construction must carry a large gcd. It
also shows that no G=x construction (§§3,6,7) can ever do better than a ratio of 2.

### 3.2 §8.1
I reran (2) with competitor debt `h≤W`, y=1, `q=dH²`.
* **Congruences.** I: `k|qV−Dh²`. II: `k|V+Dh²`.
* **Equality in I.** `dH²V=Dh²` with `(H,D)=1`, since D|x and `(H,x)=1`; so H|h.
* **Dichotomy.** Either `V≥k/(2q)` or `D≥k/(2W²)`. This covers both types, since in II `V+Dh²≥k`.
* **Case 1.** `4Gu²≤4x²h²/V²≤16q²x²W²/k²`, which excludes I. II goes through `k|4qGu²−1`, using `16q³x²W²/k²+2<k`. The
  quantity is even, so it is impossible.
* **Case 2.** `GV²≤x²/D²≤4W⁴x²/k²`. I: `k|4q²GV²+h²`, with left side below k, so it is excluded. II: `k|4qGV²−h²`, where
  both terms lie in `[0,k)`, so equality holds. Then `4dH²GV²=h²`. Hence 2H|h, and `m=h/2H` satisfies `m²=dGV²`. For d
  squarefree this gives d|m, so `2dH|h`.

At `h=2dH`, `GV²=d`, so G=d and V=1 for d prime (G=V=1 for d=1). That is a single lift with `D=x/d`, `u=2xH`, which is the
(14) image of the exhibited I lift. Both minima are attained within W, since `H≤2dH≤W`. The H=1 remark is fine. **Correct.**
Note that §8.1 is elementary and unconditional, with no GRH; the §0 label should say so (F3).

### 3.3 §8.2
* **Marker density.** b=Bc with `c≍Z/B`. Markers are coprime to B, because they are much larger than A. The b divisible
  by a marker e number `≈0.6Z/(Be)`, with `Be≤Y^(.003+o(1))≪Z`. Summing over e and dividing by the bound of at most 26
  marker factors per b leaves a positive fraction. (In fact at most 25, since `(Y^.002)^25=Y^.05`.)
* **Compatibility with Ω and §5.** Ω requires only B|b and `b²≡−4p mod P`. P, t and Q avoid divisors of b by
  construction, and their primes lie outside the marker range: P's primes are `≍L²⁰`, t is `≍L⁸`, Q is `≍Y^.045`.
* **Rank check.** It deletes `o(Z/B)` b, so a positive fraction survives. **Correct.**

The theorem's bound `2dH>2·Y^.002·v/(2√L)` holds. It exceeds v because `Y^.002/√L→∞`. **Correct.**

### 3.4 §8.3 algebra and exponents
* **Integrality and the class of k.** `2J(p+k)=p(2J+dH²)+1`. Mod J this is 0 by the last congruence of (16). Mod 8v it is
  `a(−a⁻¹)+1=0`. With `(J,8v)=1` this gives `v|x` and `4|p+k`, so `k≡3 (4)`. Also `k<p` since `J>dv^2.02>dH²`.
* **At 2.** `d≡1 (8)`, `a≡1 (8)` and H odd give `2J≡−2 (8)`, so `J≡3 (4)`. Note that this uses `d≡1 (4)`: d≡3 or 7 mod 8
  would make J even. The text cites `d≡1 (24)` only "at 3" (F5).
* **At 3 and at d.** At 3: `dH²≡1≢−a⁻¹≡2`. At d: `dH²≡0≢−a⁻¹`. So J's class is a unit mod 4v.
* **Exponents.** I recomputed:
  * `x/k≈J/(2dH²)≤2Lv^.08≤Y^(.004+o(1))`;
  * `q≤Y^(.003+.1)`, `W≤Y^(.053+o(1))`;
  * left sides of (1): `q³(x/k)²W²≤Y^.423` and `q²W⁴(x/k)²≤Y^.426`;
  * `k≥Y/(8Lv^.08)≥Y^(.996−o(1))`;
  * `J≤Y^(.107+o(1))`, `MJJ'≤Y^(.264+.214)=Y^.478<Y^.48`, `MJl≤Y^.421`;
  * second application: `MJH≤Y^(.103+.107+.05)=Y^.260≤Y^.264`, and `M'J'J''≤Y^.474`.

  All are as stated.
* **The second application.** `v=H>Z/L²`, `8H|M'`, M' coprime to R, `a₁≡1 (24)`. The lemma's hypotheses hold.

### 3.5 §8.3 counting
* **Marker in H.** H=em, with m in the band `(U/2e,U/e]` and `U/e≥Y^(.047−o(1))`. Rounding `Y^o(1)` is absorbed. The root
  classes for m are the e-rescaled ones, still at most two. The markers dividing MR number `O(L/w)` and are each
  `>Y^.002`. Multiplicity is at most 26, so `≫U/w³` holds.
* **`(J,dH²−1)=1`.** No prime is forced into J. J's class mod 4v is a unit class, by the root avoidance, and the primes of
  `dH²−1` outside 4v are unconstrained. I checked the potential trap at `l|H` in the second application, where `a₁≡−1 mod
  l` is allowed by §4's "each class mod H". It is harmless: the root avoidance at l then forbids `d'H'²≡1 mod l` itself.
* **Covariance and second moment.** The covariance needs `(d,g)=1`, which holds since J is coprime to v∋d. Equal-H spacing
  is 4vg. The `g>v` bound is `max(L²/v³, v^−2.04)` per pair. The `L<g≤v` range uses only `g|H²−H'²`. **Verbatim.**
* **Thin claim.** At J, `a₁+1≡1−(dH²)⁻¹`, which vanishes mod l iff `l|dH²−1`. This is excluded, so `(a₁+1,M₁)=2`. A
  terminal `r|J` forces `r|dH²−1`, again excluded. The multiplicity is fine because d is fixed with b.
* **Terminal (15) with H=d=1, W=2.** `x/k≈r/2≍b^2.06=Y^(.103+o(1))` gives left sides `Y^(.21+o(1))≪k≍Y^.9`. So the II
  minimum is 2. The brute force covers exactly this case.

**Correct.**

## 4. Required fixes (by location)

* **F1, §0 Result (§8).** "At **both** new Type I levels even lowering the incoming debt by Type II is impossible" drops
  the quantifiers. Replace it with something like: "In §5's population with b carrying a marker, outside proportion
  `O(w⁴/√L)` and varying p, the two selected Type I levels of §4 can be chosen so that the pure Type II minimum at each
  exceeds `Y^.002 v/√L>v`. The exact separation (15) is elementary. Not a statement about other levels." Rewrite "Also
  available at the first new level on a thin route to 1" to say: "§6's thin `b^(−1+o(1))` family has the separation at
  its first new level and II minimum 2 at its terminal level."
* **F2, §0 Triage.** Add a §8 entry, NULL (a strengthening of the partial transfer). The current line covers only
  §§1–7.
* **F3, §0 Label.** State that §8.1 and (14) are elementary and unconditional. GRH enters only in §§8.2–8.3.
* **F4, §8.1.** Display the modified inequalities (1') instead of "H outside q replaced by W". Also define "through debt
  W" as "among lifts of debt ≤W".
* **F5, §8.3 first bullet.** Say that `d≡1 (8)` is also needed at 2, for J odd. Currently `d≡1 (24)` is invoked only at 3.
* **F6, §8 opening.** The §7 corollary depends on §7.2. Mark it "given §7" and note that it subsumes §7 item 2's no-unit-exit
  clause.

## 5. Recommended (not required)

* **R1.** Add the inequality `II min ≤ 2·min u over Type I lifts` (§3.1 above) with its consequence: separation needs gcd
  `≥v/(2h)`, and G=x constructions are capped at ratio 2.
* **R2.** Put a one-line forward pointer in §4 or §5 ("both new steps are Type I") saying that by (14) each §3 level also
  carries a II lift of debt 2H with credit x. Readers of §4's paragraph on blocked BIT signs might otherwise infer that
  Type II is unavailable at the next levels.
* **R3.** Carry REVIEW_ONE_OPUSC F1 over to §8's thin claim: the integral endpoint is the classical `k|p+1, k≡3 (4)`
  family, so there is no ES-coverage content.
* **R4.** In §8.3, "Require H to contain some marker" also binds H' in the second application, where it is not needed.
  Harmless, but say "first-level H".

## 6. Not checked

* §7.2's incidence estimate, which the (14) corollary relies on.
* The GRH inputs and the PNT constant for markers.
* CHARGE §3, BIT, SIGN §4.
* Any effective onset.
* Priority: (14) is elementary. A grep for `2Gu` and `x/G, 2G` in `notes/` turned up nothing earlier in the repo, so I did
  no external search.

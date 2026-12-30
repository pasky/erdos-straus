# REVIEW_COST_OPUSC — hostile cross-lab review of `notes/z133/COST.md` at `c5d2d20ce`

Reviewer: Claude Opus (Pi side agent z133-rcostc), independent of the Astra author. Object: `git show c5d2d20ce:notes/z133/COST.md`
and `git diff e883bdcd8..c5d2d20ce`. That diff touches only the note (18+/15−). There are no lane scripts or data for COST. Focus:
the squarefree sieve that forces x squarefree (§§1, 3, 5) and the claims that follow from it.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the new squarefree route. The main issue is a stale §0 Result
sentence, plus some quantifier and notation fixes. The label (CONDITIONAL on (CM) and the listed inputs), the scope and the
proposed triage NULL are appropriate. No proof of ES is claimed, and the note does not claim one.

## 1. What changed and why it matters

The note no longer writes `A=gλ²` with `r=(b,λ)` and a middle Type II minimum of `b/r`. Instead:
(i) it forbids `q≡−p mod l²` for primes `5≤l≤L^R`, so that `l²∤N` there;
(ii) it sieves `l²|x` by applying (CM) at level `Ml²` for split primes `l≤L^R`, and at `t²` for t;
(iii) it handles `L^R<l≤p^.4` by CRT and `l>p^.4` with Pell.

With x squarefree and `q∥x`, every divisor of x is squarefree. The old step that reduced coefficients to squarefree ones is
gone, and the Type II minimum becomes exactly b with the unique lift `(G,u)=(A,b)`. This is a real strengthening over
`e883bdcd8` (`b/r`). The note scopes it correctly: an exact minimum within Type II, not an unrestricted lock.

## 2. Line-by-line checks (hand)

**(1) and setup.** I checked these by hand.
* `x=(p+k)/4=B²+N=HC`, and `q(4A−1)=p+b²`, so `(4A−1)k=p+4Ab²`.
* `36|b` holds, since B is even and `9|B`.
* `k≡3 mod 4`: q≡3 mod 8 holds because every hard class has p≡1 mod 8 and `q≡4−p mod 16`.
* `N≡2 mod 3`, `l₀∥N`, and `−N` is a square mod q, since `(−p/q)=−(q/p)=1`. All hold.

**§3, choice of q.** For each l, forbidding one class mod l² costs `1/φ(l²)` of the main term `≫L^{6K}`.
* The losses sum to `Σ_{j≥5}1/(j(j−1))=1/4`; replayed as 0.249999.
* The errors total `O(L^{R+4K+2})`, which is `o(L^{6K})` because `K>R+100`.
* The new residue conditions are compatible with `16·3·l₀²` because the primes are distinct.

**§3, triple count and (5).** I recounted the local factors:
* `φ(9PF)` at 9PF;
* `φ(q²)(q−1)` at q², since B runs over the q lifts of a root minus the one with `q²|B²+N`;
* `t` at t.

The product is `φ(M₀q)t(q−1)`, and `I_J≍M²`. For the mass, `dx dy/y²=dB dH/(√N H)`, so `μ≍X/√p=L^{−60}`. Together these give
`h·μ·#/I_J ≍ X/(M₀ t L²) = X/(M₀L^{10})`.

**§3, (6) and the l₀ deletion.**
* After Cauchy the loss is `(X/M₀)L^{(C₀−K)/2}`, which is `o(X/(M₀L^{10}))`.
* C₀ comes from a divisor-weighted Euler product and depends on neither K nor R.
* With `ρ(l^a)≤4l^{⌊a/2⌋}` the local factors are `1+O(1/l)`.

**§5, the squarefree sieve, primes l ≤ L^R.** Each class of prime is handled as follows.
* 2: x is odd.
* 3: `x≡2 mod 3`.
* P and F: x is a unit at both. At f use `4x≡p`.
* q: `q∥x` by the `q²∤B²+N` restriction.
* Primes `l|N`: since `l²∤N`, `l²|x` would force `l|B` and then `l²|N`, a contradiction.
* Non-split `l∤N`: there is no root.
* l₀: it exceeds `L^R`, and `l₀∥N`.

For a split prime l I brute-forced all residue triples mod l² with `HC−B²≡N` at l = 5, 7, 11 and 13.
* The total number of triples is **exactly `l⁴+l³`**, which equals the index ratio. So the per-triple normalization in (3) is
  consistent.
* The bad triples (`l²|B²+N`) number **exactly `2(3l²−2l)`**: 130, 266, 682 and 962.
* Hence the loss is `<6/l²`.

At t the loss is `2t/(t·t²)=2/t²`, checked by hand. The total loss is `≤6Σ_{odd n≥5}n^{−2}≈0.736≤0.84`; I replayed both the
sum and the integral bound. So a constant fraction of the main term survives. Errors from about `L^R` applications are
polylog times `p^{1/2−δ+o(1)}`.

**§5, primes `L^R<l≤p^.4`.**
* `ρ(l²)≤2` off N.
* At primes of N, `ρ(l²)` is 0 if `l∥N` and l if `l²|N`.
* This gives `(X/M₀)L^{1−R}+Lp^{.4}` in b. In forms (Cauchy with (6)) that is `(X/M₀)L^{(1−R+C₀)/2}`, negligible since `R>C₀+100`.
* q and l₀ fall in this range but are already excluded.

**§5, primes `l>p^.4`.** `B²−ml²=−N` with `m≤p^.2` costs `p^{.2+o(1)}` b. Correct.

**Coefficients.**
* Type I: `(−G/f)=1` and `(−1/f)=(q/f)=1`, so `(e/f)=1` for all f. Then e is a square by (7), and e=1 since A is squarefree.
  `G=1` is excluded because `k≡3 mod 4`.
* Type II: `(G/f)=(p/f)=−1` and `(A/f)=−1` (via `4qA≡p mod f`), so `A/e` is a square and e=A. `G=qA=x` gives `k|p(1+u²)`,
  which is impossible.
* `(G,k)=1` because `(x,k)|p`.

All correct.

**Type II minimum.**
* `(A,k)=1`, so `u²≡b² mod k`.
* With d=1, `u≤b` forces `u=b`.
* With d=q, `0≤j<q²`, and j=0 is incompatible with `q∤b`.
* For `j≠0`, `U²−(1+j)V²=jq` is handled by the Pell/ideal count with polylog many j. The z=b case (`u=qb`) is included, so
  "exactly b, uniquely" holds on the retained b.

**Type I minimum (2) and the bound `>p^{1/8−ε}`.** I rederived all of the following.
* The constraint `(z,A/d)=1` in (2) is correct.
* `j≤p^{.5−ε+o(1)}` for `u≤p^{.75−ε/2}`, together with `(2qu)²−qjb²=q(jq−1)`.
* `v≤p^{3/8−ε/2}` in the other case.
* (8) follows from `16q²A²≡p² mod k`.
* The deletions are `p^{.5−ε}` and `p^{.5−3ε/2}` against `p^{1/2−o(1)}`.

The residual case named in §6, `u>p^{.75−ε/2}` with `p^{1/8−ε}<z<b`, is exactly what remains.

**§4, deriving (7).**
* The content y is odd, `y|B`, `y²|N` and `(y,3M₀)=1`. So `N′≡1 mod 4`, `N′≡2 mod 3` (nonsquare), and the CM point is unchanged.
* The heights `√q/2…L^{60}M₀` are subpower.
* Total strip mass is `O(X/√p)` per dyad in both regimes, and there are `≤2φ(M₀)2^{−n}` triples.
* The small-divisor Hölder bound holds: the worst local term at `l|N` is `8l^{−1/2}` (a=2). `2^{−m/3}` beats `exp(O(√L))`.

**§2 ledger.** The arithmetic `N^{−δ}J^{β+3/2}` with `J=N^{2α}` gives `(2β+3)α<δ`, and `α<1/12` at `δ=1/4`, `β=0`. The
`L^{120s+30}` norm-to-mass ratio is correct. All of this is labelled hypothetical.

**Bank sizes.** P (`L^.75`) is larger than F (`L^.65`), and the cutoff `L^.70` is consistent. The sign-rank loss
`2^{−L^.7}` beats the distinct-level count `(X/P)exp(−O(wL^.65))`. I checked the latter by Cauchy:
`(X/M₀)²/(X/P)=(X/P)/(81F²q²)`.

## 3. Replays (reviewer-side; scratch `/tmp/costrev.Qbjf0K`, not committed)

**Local counts.** `loc.py` (sha256 prefix `9dfe93089777273f`, pure Python, under 45 s) produced the l⁴+l³ and 2(3l²−2l)
counts and the 0.84 / 1/4 sums above.

**Toy check of §5's deductions.** `toy.py` (prefix `d865d222d8040899`, sympy, `ulimit -v 2e6`, under 45 s), with its variant
`toy2.py` for the necessity count.
* Setup: 25 primes `p∈[10⁹,10⁹+2·10⁵]` in the six classes, the first 6 admissible q<3000 for each, and B≡0 mod 18 with `q|x`.
  This gives **974 instances** with x squarefree and `q∥x`.
* Toy F: all `f|k` with `f≡1 mod 4` and `(p/f)=−1`. For each such f the script asserted `(q/f)=1` and `(A/f)=−1`.
* **98 instances** satisfy the toy analogue of (7).
* On all 98:
  * the solvable coefficient sets over **all** `G|x` are exactly `{q}` (I) and `{A}` (II);
  * the Type II minimum debt is exactly b, with no Pell exceptions met;
  * formula (2) agreed with a direct u-enumeration. That enumeration was bounded by `u≤min(bA,4·10⁶)`, so it is only a partial
    check.
* (7) is load-bearing: 743 of the 876 instances that fail it have extra coefficients.

The toys check only the finite deductions conditional on (7). They do not check the asymptotic counts.

## 4. Required fixes

1. **§0 Result (stale).** "every competing **squarefree** coefficient … to the Type II **squareclass** of A" is a relic of the
   `gλ²` version. Replace it with: every coefficient G|x admitting a lift is `G=A` (II) or `G=q` (I) on the retained b. Also
   update `Review:` after the reviews.
2. **§3 (6).** C₀ must be "independent of K **and R**", because R is fixed after C₀ (`R>C₀+100`) and K after R.
3. **§5, squarefree sieve, wording.**
   * "the number of **extra** triples is `2(3l²−2l)`": say "the residue triples modulo l² with `l²|x`, out of `l⁴+l³`
     admissible ones".
   * "At t use `Mt`": say "replace M by Mt (so `t²∥M`)".
   * State once that x squarefree implies A squarefree and `q∥x` (from `q²∤B²+N`). This is the sole input to "e=1 / e=A".
4. **§5 (optional).** Say explicitly that the sieve combines the lower bound (3) for the full family with upper bounds (3) for
   each of the `≤L^R` bad sub-families, so that the errors total `L^{O(R)}p^{1/2−δ+o(1)}`.
5. **§1 (optional).** Make "attained uniquely" read "attained uniquely on the retained b" (after the Pell deletion of `j≠0`).

None of these changes a claim.

## 5. Coverage and what I did not check

**Checked by hand:** all of §§1, 3 and 5 that the diff touches, the §5 coefficient, Type II and Type I deductions, §4's
deletion arithmetic, the §2 ledger arithmetic, and the §5 bank-size consistency.

**Not checked:**
* (CM)/(3) itself, including the translated-strip and subpower extension of SCALE (1); it is assumed as labelled;
* the GRH prime supplies for q, t, P and F beyond their main-versus-error exponents;
* SCALE §§3–5 inputs reused verbatim (the CHARGE guard and the P bank proof);
* the Pell/ideal bound's uniformity (taken from SCALE §4);
* the GLN comparison beyond arithmetic;
* priority.

No external sources were consulted.

**Triage:** NULL (partial descent; one remaining Type I region for the middle lock) is appropriate. STATUS delta: none.

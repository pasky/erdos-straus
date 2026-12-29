# Hostile cross-lab review D of z132 PUSH at `cf719fe83` (§5, interfaces)

Reviewer: Claude Opus (side agent z132-rpushd), independent of the Astra author. I read `git show cf719fe83:notes/z132/PUSH.md`
and the diff `f4b35986b..cf719fe83`. That diff touches only `notes/z132/PUSH.md`: §0 and the new §5. No scripts or data were added.
I also consulted, at the same pin, CHARGE §§1,3, RELAY §0, RANK §0, THREE §§0–1 and z127 WILD §§1–2.

**Verdict: ACCEPT-WITH-FIXES.** §5's mathematics is correct as stated: the deterministic lock, the common gcd, the size and gap
bookkeeping and the moment arguments. The main fix is about scope. By §4's own "Earlier exits" paragraph, which relies on z127
WILD §2, **every prime in the §5.2 and §5.3 families already has an elementary ES solution**. The note does not say this. Its
current disclaimer ("no claim of positive proportion after excluding earlier ES exits") understates the point: after those exits
are removed, the constructed families are **empty**. I found no CLAIMED proof and no flaw that invalidates the stated results.

Triage: I agree with NULL and STATUS delta none.

## 1. What I checked, line by line

### 1.1 §5.1, the deterministic criterion (checked by hand and replayed)

* **`6|d`, `4∤d`.** All six hard classes are `1 mod 24`, so `5p+1≡6 mod 24`. Because m is odd and prime to 3, d keeps the
  exact factor 2 and the factor 3. Hence `d/6` is odd, a is odd, and `3a|d`. So every y divides d. ✓
* **`20|m+y²`.** From `a≡1 (5)` and `a` odd, `y=3a≡3 (10)`, so `y²≡9 (20)`. With `m≡11 (20)` this gives `20|m+y²`. ✓
* **`(G_y,y)=1`.** A common prime divides `20G−y²=m`. But `m∤y` because `y<√m`. ✓
* **Parametrization (3) at `h=5`.** I verified the following symbolically:
  * `k=4Gd−p=(py²+4G)/m`;
  * `5k=1+dy²`;
  * `x=(p+k)/4=Gd`;
  * `k≡3 (4)`;
  * `0<k<p` from `y²<m` and `4G<p`.

  All ✓.
* **The bound `C≤m/(2y²)`.** It holds exactly, not just up to `1+O(1/p)`. We have `C≤G(5p+1)/(py²)` and `G≤(2m−1)/20`, so
  `G(5+1/p)≤m/2`. The left side of (2) is at most `0.04m⁴y⁴+0.04m²y²`. Dividing by `k≥py²/m` gives `O(m⁵y²/p)=O(m⁶/p)`.
  Indeed (2) holds for every `m≤p^{1/6−ε}`, so `.124` has room to spare. ✓
* **The Lemma in the case used (`4∤d`, `(G,y)=1`, so `W=W₂=y`).** I re-derived each step.
  * The congruences: `py²≡−4G`, then I `k|y²v−4Gaz²` and II `k|v+az²`. II uses `(Fa,k)|(x,k)=1`.
  * Equality in I forces `4|dy²`, which is impossible.
  * The alternatives `v≥k/(2y²)` and `a≥k/(4GW²)`. In I, a nonzero difference of positive terms forces one of them to be ≥k.
  * The two multiplied congruences `Fv²y⁴+4G²z²` and `Fv²y²−Gz²`, via `xy²≡−G`.
  * The final step `(y/(y,z))²|G`, which gives `z≥W₂`.

  All ✓. The exhibited II lift `F=G,u=dy` works, with `a=(dy,d)=d` exactly. ✓
* **Further claims.** The k's increase with y. The arrows run both ways in the "complete graph", since `y|d|x_{y′}`. Each x is
  sterile: its minimum is at least 3. All ✓.

### 1.2 §5.1, the alternative tail (interface with §3 and THREE)

* At the H-level the credit is `Gd` with the same `d=(5p+1)/m`. Hence any `y|d` divides it. ✓
* The decrease from `y>17X` to H is strict, since `H≤(64X+1)/4<17X`. ✓
* The H-level `k₁` is the (3)-level with `y=H`. Its lock needs only `H≡3 (10)`, `(H,m)=1` (which gives `(H,G)=1`), `d≡2 (4)` and
  `H²<m`. All of these are supplied by (5) and (4). ✓
* It is distinct from every `k_y`, because `H<y`. ✓
* §3 is asserted at **each** sufficiently large p satisfying (4), and THREE at each sufficiently large hard prime. So nothing
  needs the y-chain population to be "generic" for MESH/THREE. Pointwise composition is legitimate, and the tail keeps the
  CONDITIONAL label as §0 says. ✓
* "Not both in succession" is correct: `3∤cj` is not known. ✓

I did **not** re-verify §§2–3 themselves: the MESH supply, the t-conditioning or the THREE assembly. I take them as the note
labels them.

### 1.3 §5.2 (checked by hand)

* **Disjoint ranges.** Z₈ < `Y^{.002/j}` and `Y^{.003/j}` < `Y^{.052}`, so the ranges are disjoint. The primes are distinct from
  m and from 2, 3, 5 and 7. 5 never divides `5p+1`. 7 does divide it for `p≡4 (7)` (classes 361 and 529), but it is harmlessly
  excluded. ✓
* **Sizes.**
  * `3Y^{.052}>p^{.051}`.
  * `y≤Y^{.056+o(1)}<p^{.057}`.
  * `y<Y^{.0595}≤√m`.
  * `y>17X`, since `17(2Y)^{.05}<Y^{.052}`.
  * `m∈(Y^{.119},Y^{.12}]` satisfies (4).

  All ✓.
* **Gaps.** Within groups the ratio is at least `r_{i+1}/Z₇≥Y^{.002/j−o(1)}≥p^{.001/j}`, and there are j such gaps. ✓
* **The residue correction.** With reserved primes `≡2`, n of them contribute `2ⁿ`, and `2ⁿ` for `n=0,…,3` runs through 1, 2, 4, 3.
  So the correction is unique. Distinct subsets give distinct B. ✓
* **The anchor density.**
  * Each modulus is at most `840Y^{.176}` and is counted once, so BV applies.
  * The masses are `(1/8)log(.12/.119)`, `(1/4)log(.053/.052)` and `((1/4)log 1.5)^j/j!`, all positive.
  * The multiplicity per p is `O_j(1)`.

  All ✓.
* **Small primes.** The means are `log log Z₈+O(1)=w₀−8log w₀+O(1)~w₀` and `~w₀/4`. The variances are `O(w₀)`. The Markov ratio for
  the product bound `≤Z₇` is `(U/w₀⁸)/(U/w₀⁷)=1/w₀`. All ✓.
* **The BV range.** BV is genuinely needed here: the moduli reach `Z₈²=Y^{o(1)}`, which exceeds Siegel–Walfisz's range.
  BV covers this. ✓

### 1.4 §5.3 (checked by hand)

* The means are `(1/8)log w₀` for m in `(Z₃,Z₂]` and `(1/4)log w₀` for `r₀` in `(2Z₅,Z₄]`. Both tend to infinity, with variance of
  the order of the mean. ✓
* `3Z₄Z₇<√Z₃` holds for large `w₀`. ✓
* `y≥6Z₅≥exp(log p/(log log p)⁵)` follows from `log p≤U+log 2` and `log log p≥log U`. ✓
* The count is `2^{(1+o(1))w₀−3}=(log p)^{log 2−o(1)}`. ✓

## 2. Required fixes

**R1 (§0 Result (§5) and Scope; §5.2 last sentence of the first paragraph; §5.3) — containment in the elementary exits. This is
the main fix.**

* **`p≡4 (5)` (classes 169, 289, 529).** Any divisor `m≡11 (20)` of `5p+1` pays at once. This needs neither primality nor sign:
  `20|p+m`, and

  `x=(p+m)/4`, `y=x(5p+1)/(5m)`, `z=px(5p+1)/m` give `4/p=1/x+1/y+1/z`.

  This is WILD §2.1's Type I with `X=5`, `Y=1`. I replayed it exactly on 1,500 primes below 6.5·10⁶. So in these three classes
  every prime meeting §4's, §5.1's, §5.2's or §5.3's hypotheses is paid.
* **`p≡1 (5)`.** §5.2 and §5.3 *require* at least three reserved primes `ρ≡2 (5)` dividing `5p+1`. Either `2ρ` (if `χ(ρ)=−1`)
  or `2mρ` (if `χ(ρ)=+1`) is then a negative divisor `≡4 (5)` of `5p+1`, because `χ(2)=1` (`p≡1 (8)`), `χ(m)=−1` and so `χ(2mρ)=−1` in the second case. That divisor pays by WILD §2
  and DEDEKIND_ES Thm 4.5. I replayed the existence and sign of this divisor on 525 instances.

Hence after the exits of §4, the §5.2 and §5.3 populations are empty, not merely "not claimed positive". State this in §0 and in
§§5.2–5.3. Say that these results describe the structure of direct-level minima at primes already solved elementarily, and carry
no information about unpaid primes.

The only §5 regime outside WILD is §5.1 at `p≡1 (5)` with every prime factor of `d/6` congruent to `1 (5)`. There `a≡1 (5)` is
automatic. That set has relative density 0: an upper-bound sieve on the primes `≢1 (5)` gives a factor `(log z)^{−3/4}`. If the
author wants a non-vacuous density statement, it would have to be on that thin set. Rebuilding B from primes `≡1 (5)` alone
would give `(log p)^{(log 2)/4}` and would at least not force payment by construction. Optionally, sharpen §4's "not necessarily
on a positive proportion without the easier exits" to relative density zero (by the same sieve).

**R2 (§5 intro, the RANK comparison).** RANK §§4–7 is **CONDITIONAL on Dirichlet GRH**. Say "(rel. GRH)" there, and note that
§5.2's version ending at 3 is unconditional (BV). Without this the comparison is unbalanced. It would also not mislead about
WILD; see R1.

**R3 (§1 Lemma, general form; this does not affect §§2, 5).** In the large-v II step one needs `|Fa²z²y²−G|<k`, and the bound
available is `Fa²z²y²≤4C²y⁶W²`. Condition (2) controls `16C²G²W⁴y⁴`. That suffices only when `y≤2GW`.
* When `W=W₂` this holds, since `G≥s²` gives `GW₂≥y`.
* When `W=W₁<W₂` it can fail. For example, `(y,Gt)>2G` gives `GW₁<y/2`.

Either add `4C²y⁶W²` to the left side of (2), or restrict the Lemma's general statement to `W=W₂` (or to `y≤2GW`). Every use in
the note has `4∤d`, `(G,y)=1`, `W=y`, where the proof is complete.

**R4 (minor wording and labels).**
* §5.1 "Use all the debts" → "Use the debts". Any odd `y|d` with `y≡±3 (10)`, `y<√m` works equally, for example `a≡4 (5)`.
* Explain or drop the restriction `11<m`. With `m=11`, `y=3` still gives `G=1` and the lemma applies.
* §0 Label for §5: add §1 (elementary), Mertens in fixed APs, Chebyshev and Markov. "Elementary moments" is vague.
* The Review line will need updating.

## 3. Critique of substance (no fix required)

The §5 chain is structurally weak. All credits contain the same d, so "credit pays the preceding debt" is automatic. The
(log p)^{log 2} length just counts divisors of `5p+1` below `√m` in one residue class. The ordering adds nothing beyond the
deterministic lock at `h=5`. The terminal debt 3 never pays: its x is sterile. The distinctions from RELAY (one common actual gcd,
non-polylogarithmic small debts) are accurate but cosmetic. With R1 in place the §0 wording should not suggest descent progress.
NULL is the right triage.

## 4. Replays (`uv`, `ulimit -v 2000000`, `timeout 85`, one process, `mktemp -d` scratch, sympy 1.14)

The brute-force engine checks every lift for each level `k_y`. It ranges over `T∈{1,p}`, every `F|x`, every `a|x/F` and every
`z<y` with `(z,x/(Fa))=1`, testing `k|T+4Fa²z²`. It also asserts the identities of (3), the exhibited II lift with gcd exactly d,
and that the k's increase.

| set | instances | levels | (2) holds | competitors below y |
|---|---|---|---|---|
| A: m prime `11 (20)`, 31…311, y=3, p just above the (2) threshold | 27 | 27 | all | **0** |
| B: m = 1091, 1151, 1171, 1231, 1291, `11·m∣5p+1`, `y∈{3,33}`, p≈1.0–2.3·10¹⁷ | 10 | 20 | all | **0** |
| C: robustness, the first 400 incidences with p>10⁵ (outside (2)) | 401 | 469 | none | 97 levels |

* A and B confirm that the unrestricted minimum is y with a common gcd d on two-element chains `33→3`.
* C shows that (2) is a real hypothesis. For example, p=108649, m=8231, y=3 has a Type I competitor of debt 1.
* The WILD containment check (R1) passed on all 3,000 primes tested (1,500 explicit identities and 525 negative divisors).

**Not checked:**
* §§2–3 and THREE's conditional inputs (MESH, INTERSECT, SIDESTEP, Hughes adaptations, GRH);
* the BV and moment arguments beyond exponent and mass bookkeeping;
* WILD §2's `p≡1 (5)` payment itself (DEDEKIND_ES Thm 4.5), which I took as reviewed;
* any asymptotic range numerically, since it is vacuous;
* external priority.

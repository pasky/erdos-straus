# REVIEW — z133 COLLISION (hostile, cross-lab, Opus B)

Target: `notes/z133/COLLISION.md` at `c32372b92`. The diff `64dabdfcc..c32372b92` touches only that note: no scripts or data.
Sources read at `64dabdfcc`: HUB §§0–4, TAIL in full, CHARGE §3, LIT_SCOUT §2 and the MANY band definitions (§1, l.37–40, 108, 163).

**Verdict: ACCEPT-WITH-FIXES.** All fixes concern form, scope and labels. I found no mathematical error in §1, no CLAIMED proof and no
overclaim about ES. Triage NULL (partial transfer) is correct; STATUS delta none is correct.

## 1. What the note claims, restated

Take any nonnegative family on tuples (1), with one unit per b and total mass M. Here `g=rd`, r is a prime of size `L^α` dividing the
multiplier s, d divides b and lies on a short fixed list, and `n=4bs−1=PAq` divides `F_g(c)`. After deleting `O(XL^−10)` mass,
`∑_c R(c)² ≤ M L^{α+o(1)} + X L^{K₂−α+o(1)}` with `K₂=.58046`. This is a worst-case bound on the maximum multiplicity and holds for
**every** family. No supply of (1) is asserted.

## 2. Line-by-line checks

**Arithmetic transfer (CHECKED by hand and replayed).**
* Integrality: `4g·(p+4gu²) ≡ 4gp+c² = F_g(c) ≡ 0 (mod n)`, using `16(bs)²≡1`. Also `(4g,n)=1` because `g|bs` and `n=4bs−1`. The note
  leaves this coprimality implicit; it is harmless.
* Residue and size: `p≡1 mod 8` holds in all six classes, so `k≡3 mod 4`. Also `x=bs·V′`, `nV′=p+(bs/g)c²`, and
  `(u,x/G)=(bs/g)(c,V′)=bs/g` because `(c,V′)|p` and `c<p`. Hence the credit is exactly bs and the debt exactly c, and `c<X/2<b`
  makes the move strict and whole-debt.
* CHARGE §3 lock hypotheses: `R=gu²`, `U=u`, `D=bs/g`, `W=c>1`, g squarefree and `g|x`. The left sides of (2) are at most
  `p^{.2}` and `p^{.7}` respectively, both below `k≥p^{.95−o(1)}`.
* Replay: 1,501 random cases with `p∈[10¹²,10¹⁴]` in the six classes, `r` a prime in `[23,400)`, `d∈{1,3,…,105}` with `r∤d`,
  `r|s`, `d|b`, and all roots c of `n|c²+4pg` found by brute force (`n≤3·10⁵`). All of the following passed with 0 failures: k
  integral, `k≡3 mod 4`, `0<k<p`, `G|x`, `x=bsV′`, `nV′=p+(bs/g)c²`, `(V′,c)=1`, credit bs, debt c, and `n≡−1 mod r`.

**Class of P (CHECKED).** `r|s` gives `n≡−1 mod r`. So at fixed `(q,A)`, `P≡−1/(Aq) mod r`. P and A are prime to r: block primes
are at least `L^{10⁹}`, and MANY's band primes exceed `exp(exp(w^.7))≫r`. The fixed `(q,A)` leaves P in `O(w)` dyads because
`n∈(4X−1,8XL)`.

**Nuisance counts (CHECKED).**
* Multipliers s: the tail with `ω_{≤L}(n+1)>w/√log w` has density `≤(log w+O(1))^k/k! = L^{−(1−o(1))√log w}`, and each deleted n
  costs at most L units. On the rest the number of s is `L^{o(1)}` by the exponent-vector count.
* Giant prime q: since `F_g(c)≤X^{21}` and `q≥X^.9`, there are `O(1)` choices.
* Band product A: the K bands have total harmonic mass `O(K)`, since MANY l.37 gives each band mass about log 2. So the
  `>100w` tail is negligible, and `binom(100w,K)=exp(O(w^.3 log w))=L^{o(1)}`.
* Divisor second moment: `∏(1+6/l)≈L^6` on the blocks and `L^{o(1)}` on the bands. CRT is valid because
  `PA≤exp(O(w)L/exp(w^.98))=X^{o(1)}`, so "rounding `X^{o(1)}`" is right.
* Charging the exceptional c: Cauchy gives `L^{O(1)}(X L^{−100}·X L^6)^{1/2}·L^{α}≪X L^{−10}` per family. The charge is
  deterministic, so an adversarial family cannot hide on exceptional c. "L of r" overcounts, since g fixes r when `α≥.1`; this is
  harmless.

**Profile inequalities (CHECKED and replayed).**
* `H_a(y)−1=D(y)−D(a)−D(y−a)` holds (verified numerically at random points), which gives `Δ≤I`.
* Taking the maximum over the prefix, `2Δ−I≤(prefix width)·K₂≤K₂`, using `D≥0`, `K₂≥0` and total width `<1`.
* Grid replay of `max_y 2(H_a(y)−1)−D(y)`:

  | a | maximum | at y |
  |---|---|---|
  | 1 | .5804576 | φ²=2.61803 |
  | .999 | .57949 | |
  | .99 | .57076 | |
  | .95 | .53049 | |

  The maximum increases in a, so `a=⌊hw⌋/(hw)≤1` is safely bounded by the a=1 value, and `.58046` holds with a margin of
  `2.4·10⁻⁶`.

**Pointwise bound (4) via HUB §3 (3) (CHECKED at the interface only, not reproved).** The pivot step uses only three facts:
* the class condition is on the primes themselves (Brun–Titchmarsh with prime modulus r, lower endpoint `L^{10⁹}≫r²`);
* each listed prime has weight at most 2/l, independently of whether `r|g`;
* the adjugate root bound needs a prime modulus, and r is prime.

None of this uses `modulus = the g of F_g`, so substituting r is legitimate. The block geometry is HUB's, with
`u_i≈(log w+21)/w→0` at the bottom. The other ingredients carry over unchanged: `N=n=⌈w^.1⌉`, the `binom(hw t_i,j₀)` row count,
Markov at order n to `L^{−200}`, and the `L^{o(1)}` profiles.

**Light/heavy split, (5), and the conditioning issue (CHECKED).**
* Light term: `#g≤L^{α+o(1)}`, so `∑R_light²≤max R_light·∑R≤M L^{α+o(1)}`.
* This is close to the worst case, not wasteful. The all-ones profile has `I=0`, so about `L^{α−o(1)}` corrections can meet the
  quotas at a typical c.
* Heavy term at fixed t: `∑_c N_t²≤X L^{α−I}+X L^{2α−2I}`. The roots of `F_g`, `F_{g′}` are disjoint at every block prime because
  `l∤4p(g−g′)`, with `|g−g′|≤2L^{.457}` and `l≠p`.
* Combining, `L^{2Δ−2α}·X L^{α−I}=X L^{2Δ−I−α}≤X L^{K₂−α}`. Using the same t in both factors is what makes this work, as with
  TAIL §4's use of "the same v". Cauchy over the `L^{o(1)}` profiles costs `L^{o(1)}`.
* No conditioning on arrival is used anywhere. `N_t` is an unweighted count over all c in V, and (4) is pointwise. So unlike HUB §4
  (an exceptional set E) and TAIL §6 (where (10) is an open off-diagonal estimate), adversarial selection cannot beat (2).
* The masses for (5) need GRH for the twist by `−prd`, with conductor at most `8pL^{.457}` and primes at least `L^{10⁹}`. That is
  the project's Dirichlet-GRH convention (LIT_SCOUT §2), as in HUB.

**Specific hostile probes.**
* (a) Double count: one unit per b, `(n,s)` determines b, and `R_g(c)≤#(n,s)`. Spreading one b over several `(c,g)` or several s
  does not inflate anything. No issue.
* (b) Distinct outputs: `M²/∑R²=X L^{−.49146}` distinct values of c, not distinct levels k. This is correctly worded.
* (c) Loss at the same r: pairs `(rd,rd′)` at one c fall under the same disjointness argument and are inside `N_t`. The number of
  multipliers `s=r s′` per n is `L^{o(1)}`, not `L^{1−α}`, because n is fixed. No issue.
* (d) Small α: for `α<.1`, r can divide d or be ambiguous in g. The hypothesis "prime to the r's" covers the first case, and the
  ambiguity costs a factor `ω(g)`. For α near .8, `g≤2L^{.9}<L` still holds. No issue.
* (e) Exponent replay:
  * The terms are `.223` (light) and `.22346` (heavy). The budget is `.232`, the margin `.00854`, and the distinct-c exponent
    `−.49146`.
  * Fourth-move arithmetic: `−.5+.22346=−.27654<−.268=−2θ`.
  * Optimum: `α=(K₂+θ)/2=.35723`, which gives `(K₂−θ)/2`. The comparison with the budget therefore holds exactly when
    `θ<(1−K₂)/3=.13985`, a margin of only `.0058` over `.134`.

## 3. Required fixes (by location)

* **F1 (§0 Result, "enough for the budget … TAIL (10)").**
  * Say explicitly what this enables and on what it depends. A fourth strict move would need all of the following, none
    established:
    1. a supply of (1) at `θ≤.134`;
    2. an analogue of TAIL (9) at the c-scale V, which is conditional on THREE's SIDESTEP, INTERSECT and Hughes inputs;
    3. the lock at the next level.
  * State that HUB §6's conditional `.134` supply does **not** supply (1). It delivers TAIL (1), with g in a fixed `L^{o(1)}` list,
    whereas (1) needs prime `r≈L^{.357}` dividing s from an `L^{.357}` menu, plus the d, A and q shape. So (1) has no supply even
    conditionally.
  * Currently this is only implicit in "No supply at this cost asserted" and the Limit paragraph.
* **F2 (§0 Label).** Narrow the PROVED label in two ways.
  * Say "relative to … **and the adaptations sketched in §1**". These are the HUB §3 (3) pivot with prime class modulus `r|g`, run
    over c on V with TAIL's uniform blocks, the bands and the extra factor d, and HUB §3's two-point profile bound at j=2 on this
    partition. They are not direct citations at these parameters (compare TAIL's label wording).
  * State that only TAIL's definitional §2 partition and elementary §4 maximisation are used, not TAIL's conditional THREE,
    SIDESTEP and INTERSECT inputs. Otherwise a reader may inherit TAIL's CONDITIONAL label, or wrongly drop it.
* **F3 (Pool lemma, after (2)).** Record the admissible range: the estimate meets `.5−2θ` iff `θ<(1−K₂)/3≈.1398` (with
  `α=(K₂+θ)/2`). This makes the thin margin at `.134` visible.

Optional:
* Add "`(4g,n)=1` since `g|bs`" to the integrality line.
* Drop "L of r" (r is determined by g).
* Say "for any such family" before the distinct-c count.

## 4. Coverage and what was not checked

**Coverage.**
* §0, the screens, §1 statement, transfer, Pool lemma, proof and Limit, line by line.
* All exponents replayed.
* The `K₂` maximisation on a `10⁻⁵` grid at four values of a.
* 1,501 transfer and class identities.

Scratch was `mktemp -d` (`/tmp/tmp.M5inXAAkNh`). I used one process per run, under 1 s for the constants and about 60 s for the
transfer, with less than 100 MB.

**Not checked.**
* No reproof of HUB §3 (3), only its interface. I did not check its matrix-space count, the summation by parts or the Markov step.
* No reproof of HUB §3's two-point Bonferroni and independent-digit transfer.
* No reproof of MESH §§3–4, GRH, Brun–Titchmarsh, or the CHARGE §3 proof (only its hypotheses).
* No check of MANY beyond the band definitions.
* No asymptotic-scale test; the claim is purely asymptotic.
* No priority check.
* No attempt to construct a supply of (1).

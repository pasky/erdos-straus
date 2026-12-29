# REVIEW_FILL_OPUSD — independent hostile cross-lab review of z129 FILL at `6086cd697`

Target: `notes/z129/FILL.md` at `6086cd697` (diff `1de590e94..6086cd697`: the only lane file is this 95-line note. There
are no scripts or data, and the four PIVOTS reviews in the diff are not part of FILL). Interface: `notes/z129/RELAY.md`
§§2–7 at `397dfcfb6`, which I read in full. I also skimmed the later RELAY revision `d08f9eaf3` (diff only).
Author lab: Astra (GPT). Reviewer: Claude Opus, side agent z129-rfilld, in a separate worktree. I made no change to FILL
and did not read any other FILL review.

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof of ES. I found no mathematical flaw in the main deductions:
* the W-uniform mean (2);
* the moment exponents giving the ranges `U^{3/2}/V^{2+ε}` and `U³/V^{4+ε}`;
* the multiplicity bound (1), including the `d₀` gain;
* the denominator disjointness of the whole union;
* the exact count `M²∏_{l|M odd}(1+1/l²)`;
* the two upper comparisons.

The fixes concern pins, one uniformity sentence, how the exception rate is stated in §0, wording and STATUS budget (§4).
**Triage:** RECORD (a refinement), to be merged into the RELAY row. It does not get a row of its own (§5).

## 1. What was checked by hand

**Scale and moment (§3).** I set `I=⌈V⌉` and `L=cU/I`. Then the following hold:
* `Z^{O(I)}=e^{O(cU)}=H^{O(c)}`, so the transfer error is `≤H^{−.8}` for small c. ✔
* With b and B′ from (2), `I B′/b² = I⁴ R W^{O(1)}/(c³U³)`. For residues, `R≤2M²W/d₀` and `M²≤U³/V^{4+2ε}` give
  `V^{−2ε}W^{O(1)}`. For valuations, `R≤D_*≤U³/V^{4+ε}` gives `V^{−ε}W^{O(1)}`.
* `I²/b²` is smaller still, because `b≫V^{1+ε}/W^{C}→∞`.
* Raising the ratio to the power `I≈V` gives `exp(−εVW(1+o(1)))=U^{−εW(1+o(1))}`, which is `O_N(U^{−N})`. The union over
  `U^{O(1)}` requests then gives `O(H/U^{A₀})`. ✔ In fact this is better than any fixed power of U, so the stated bound is
  conservative.
* The exponents `2+ε` and `4+ε` come exactly from `I⁴=V⁴`. A smaller I gains only powers of W, so these exponents are
  artefacts of the method, not losses in the proof.
* δ-ranges: with I fixed, `L=cU/I` still keeps the transfer at `H^{O(c)}`, independently of I. The ratio is
  `U^{−δ}W^{O(1)}`, raised to a fixed power I. ✔

**(2): every source of `log L≍V` loss replaced by powers of W.** This is the crux, because `log L = V−W+O(1)` here. I
listed every log loss in RELAY §§2,4–7 and checked FILL's replacement for each:

| RELAY loss | FILL replacement | check |
|---|---|---|
| `φ(N)/N`, `N=2DWa`, in the G sieve (`≫L/(s log L)`) | keep only a with `a/φ(a)≤W³` | the removed mass is `≤W^{−3}Σ_{a≤Z}1/φ(a)≪L/W³`, against `≫L/W` ✔ |
| a and s coprime to the marked data | `φ(6P)/6P≫1/W`, with `P≤U^{O(1)}` | `log log P ≤ W+O(1)` ✔ |
| Mertens products `∏(1−3/l)`, `∏(1−1/l)`, `∏(1−1/(l−1))` over `l\|P` (RELAY §§4, 6.2) | split at `log U` | `∏_{l≤V}≪W^{O(1)}`; at most `O(V/W)` larger factors, each `1+O(1/V)` ✔ (l=3 and l=2 are treated explicitly in RELAY §4) |
| `1/φ(4Gd)≪(log L)/(Gd)`, pointwise (BT step) | the mean of `g/φ(g)` over one unit class mod `Q≤s₀U^{O(1)}`, plus `Σ1/φ(a)≪L` and `φ(4AD)≫AD/W` | `v\|g ⇒ (v,Q)=1`. The counts `Y/(vQ)+O(1)` have `Y/(vQ)≥Z^{.007−o(1)}` for `v≤Z^{.002}`; the tail is `Z^{−.002+o(1)}` by τ ✔ |
| `M/φ(M)` in R (RELAY §7) | `≪log log M≪W` | ✔ |
| BT on r | `≪1/φ(q)` with an absolute constant (since `q≤Z^{.11}`) | no loss ✔ |

I also checked the following points:
* The squarefree progression error `√Y τ` against the main term `Y/Q` at `Y≥Z^{.011}`, `Q≤Z^{.002+o(1)}`: the error is
  smaller by `Z^{−.0035}`. ✔
* The four-s moment: the lcm is `≤Z^{.008}`, below the g dyads `≥Z^{.011}`. ✔
* `q≤Z^{.11}` lies inside the BV range for r up to `Z²`. ✔
* The BV error `O_N(L^{−N})` is far below `b`. ✔

**Cost R (§3).** I rederived the cost column by column from RELAY §7:
* Non-all-zero column, `t′>0`: the cost is `l^{e+2t−(t−t′)}=l^{2u−γ}`.
* Non-all-zero column, `t′=0`: the cost is `l^{2u−γ}/(1−1/l)`.
* All-zero column at odd l, valuations `(u,u,u)`: A gets `l^u`, which equals `l^{2u}/l^u`.
* All-zero column at 2, valuations `(u+1,u+1,u)`: A gets `2^u` and D gets 2, so the cost is `2^{u+1}=2·2^{2u}/2^u`.

In every case the local `d₀` equals `l^γ`, or `l^u` for an all-zero column. This proves `R≤2M²/d₀·M/φ(M)`. ✔ For
valuations, `ADBJ` at l is `l^{e}≤l^{max(1,e)}`, so `R≤D_*`. ✔

**Hits are triples.** I checked these steps:
* Within one request there is at most one successful index per r, including the K alternatives (RELAY §6.2).
* `s=n s₀<Z<r`, so r is the unique prime factor of m above Z. Hence distinct r give distinct m, hence distinct y.

So the count N counts distinct triples, and there is no hidden multiplicity. ✔

**Disjointness (§3), line by line.**
* Sizes: `x<p<y=pGdj≤pZ^{2.002+o(1)}<pZ³<z`. So no value is shared across slots. ✔
* Same y ⇒ same m. Then `0<4Gd²≤Z^{.058+o(1)}<Z<m` makes `4Gd²` the least positive residue of `−p` mod m, which gives
  k, hence x, hence the triple. ✔
* Same x ⇒ same k. `k≥p/m≥Z^{97}>4Gd²` gives m in the same way. ✔
* Same z: `4z/p²=(j/d)(1+k/p)` is an exact identity, because `C=(p+k)/(4Gd)`. The error is
  `ε=j(p+4Gd²)/(dpm)≤(1+o(1))/(4Gd²)≤1/(Gd²)`. If `j₁/d₁≠j₂/d₂`, these differ by at least `1/(d₁d₂)`, while
  `|ε₁−ε₂|<max ε_i≤1/min(G_i d_i²)`.
* The z step therefore needs `d_{3−i}<G_i d_i`. The narrowed ranges give
  `max d/(min d·min G)≤Z^{.009+o(1)}/Z^{.011}`. ✔
* Equal `j/d` together with equal z gives equal k. ✔

When parameter tuples differ but give the same `4Gd²` (G need not be squarefree, `G=Ag`), they give the **same** triple.
This is harmless, because the union is deduplicated.

**Exact count of locally liftable triples (§4).**
* Mod l: 3(l−1) triples with one unit coordinate, none with two units, and `(l−1)²−(l−2)` (w a unit) or `(l−1)²−(l−1)`
  (w not a unit) all-unit triples. This totals `l²` or `l²−1` nonzero triples, all smooth.
* Each nonzero triple has `l^{2(u−1)}` Hensel lifts modulo `l^u`.
* The origin recursion `w→lw` gives `N′(u)=l^{2u}` for a non-unit coefficient and `l^{2u}+l^{2u−2}` for a unit one. The
  base case `N′(0)=1` holds: take `x=y=l^v`, `v≥2`.
* At 2, `w=4/p≡0 (4)`. ✔

**Upper comparisons (§4).**
* ET Thm 1.1 (upper bound `Σ_{p≤N}f(p)≪N log²N log log N`, quoted from memory, not re-read) gives a mean of `U³V` on
  the dyad. Markov at `U³V²` leaves a `1/V` exceptional fraction.
* There are at least `M²` liftable classes, so the least multiplicity is `≤U³V²/M²` and the least missed modulus is
  `≪U^{3/2}V`. ✔
* Valuations: SCARCITY §2 (read at `6086cd697`) gives `τ(x)≤log^{B′}X` for every `x≤Cp` prime to p, outside
  `O(X/log^A X)` primes. So `ω(x)=O(V)`, and the least sorted x is `<3p/4`.
* There are `≫U³V⁴` primes `l∈(U³V⁵,2U³V⁵]`, against `O(U³V³)` incidences. So some column `(1,1,0)` is missed. ✔

**Screens.** F1: at a hit, `−p≡4Gd²` mod m, so `(−p/m)=(G/m)=1`, because `m≡−1 (4G)` (and `≡−1 (8)` if G is even).
This is incompatible with a perfect-square input, where `(−n/m)=(−1/m)=−1`. ✔ F2–F4 are adequate.

## 2. Replays

All replays ran in `mktemp -d` scratch `/tmp/fillrev.yDRwqK/`, with uv, `ulimit -v ≤3 GB`, `timeout`, one process,
nothing committed.

**Liftable-class count.** I brute-forced `x,y∈[1,l^N)` and solved for z, requiring z to be an l-adic integer. This
enumeration can only under-count, so too small an N shows up as a deficit.

| (l,u) | p tested | result |
|---|---|---|
| (2,1), (2,2), (3,1), (5,1), (7,1) | 13, 29, 101 | exact match |
| (2,3) | 13 | 64 at N=8, 9 (62 at N=7) |
| (2,4) | 13 | 256 at N=10 |
| (3,2) | 13, 29 | 90 at N=6, 7 (88 at N=5) |
| (5,2) | 13, 29 | 650 at N=6 |
| (3,3) | 13 | 804 at N=7, 808 at N=8, against 810 |

The (3,3) row is converging toward 810 and is not complete. It is not a counterexample.

**Toy disjointness.** For `p∈{9999991, 10000019, 10000079}`, I took all G squarefree ≤40, d≤40 and all divisors m of
`p+4Gd²` with `m≡−1 (4Gd)`, `4|p+k` and `Gd|x`. This gave 318 distinct triples.
* The ES identity and `4z/p²=(j/d)+ε` were verified exactly with Fractions.
* There are 12,192 same-x pairs and 1 same-y pair, and **every** one violates a hypothesis that FILL uses
  (`4Gd²<m` or `4Gd²<k`).
* There are 0 values shared across slots.
* No z-collisions occurred, so the z-spacing step is checked by hand only.

## 3. Challenges and debate (no fix unless listed in §4)

* **The upper bound at non-unit digits.** The W-uniform upper bound in §2 assumes that g lies in a *unit* class mod Q.
  At a digit where p shares a prime with `s₀`, a non-unit class would cost `s₀/φ(s₀)≍V`, which is fatal at this scale.
  I resolved this: RELAY §6.1 requires a, g, `s₀` to be pairwise coprime, and `(s₀,2Ad)=1`. So `l|p, l|s₀` forces
  `l|g`, and such an index is void. Together with "p unit mod P", which is imposed explicitly, every live index has a
  unit class. The text never says this. Its "Only the upper bound is needed away from unit small digits" and "discard
  the rest" read as if a non-unit upper bound were needed and available (Fix 2).
* **The §0 sentence "the local supply in RELAY §§4–7 can be taken from one family" leaves the rate open.** Every FILL
  family, including the δ-ranges, comes with `O(H/U^{A₀})` exceptions. FILL's Scope says "for the new ranges", which
  suggests that the δ-family has RELAY's rate. It does not, because the fixed-I moment gives only `U^{−δI}`. Disjointness
  is a deterministic property of the narrowed table, so running RELAY's own moment on that table should give
  disjointness at RELAY's stretched-exponential rate too. FILL does not claim this (Fix 3).
* **Interval scope.** The bound is absolute, so for intervals `[N,N+H]` with `log N≫U^{A₀}` it is vacuous. FILL states
  this. The §0 statement "in log p" is right in natural density, taking `H=X`.
* **Is "close to the local threshold" fair?** The residue modulus is pinned to within a factor `V^{3+ε}`
  (`U^{3/2}/V^{2+ε}` to `U^{3/2}V`). The valuation height is pinned only to within `V^{9+ε}`. The worst-triple
  multiplicity is pinned to within `V⁵W^{C}`. The commit title is acceptable. §0 rightly states no upper bound for
  valuation multiplicity, and no upper side that shows the `d₀` gain.
* **What counts as a request.** The quantifiers are right. Simultaneity holds for every request separately, but not for
  a single triple across requests, and residue and valuation requests are not mixed. The "forbidden denominators chosen
  after seeing p" corollary follows correctly from disjointness: each forbidden value lies in at most one triple of the
  family.

## 4. Required fixes

1. **Label (pin).** RELAY was revised after `397dfcfb6` (`d08f9eaf3`: HIJK audits, the mixed-index detail and the local
   lifting criterion). Pin the revised and reviewed version, or state that the cited (5), (8)–(12), §6.2 and §7 are
   unchanged in substance. My diff skim found no change to the estimates FILL uses. The link `RELAY.md` dangles in
   FILL's own tree until the merge.
2. **§3, "At prime inputs … discard the rest at cost ≤H^{.1}", and §2, "Only the upper bound is needed away from unit
   small digits".** Say that pairwise coprimality of `g,s₀` and p being a unit mod P make every index at a non-unit
   digit void. So the unit-class upper bound in (2) covers every live index, and "the rest" means the primes `≤Z^{100}`.
3. **§0 Result, first sentence, and Scope.** State that the disjoint families come with `O(H/U^{A₀})` exceptions,
   including the δ-family at RELAY's ranges. Optionally add the one-line remark that RELAY's own table, narrowed to these
   ranges, is disjoint at RELAY's rate.
4. **§1, last sentence.** "Fewer than the bound in (1)" should read "fewer than c times the bound (1), with c the
   implied constant".
5. **Notation.** C is both an absolute constant (`W^C`) and the cofactor `C=x/(Gd)` in §3. W clashes with RELAY §2's
   radical W. U and V are redefined from X in §4. Rename one of each pair, or flag the clash.
6. **STATUS delta.** STATUS is at its 250-line cap at `6086cd697`. Fold FILL into RELAY's §1D row as one clause, for
   example "also via disjoint witnesses to `U^{3/2}/V^{2+ε}` / `U³/V^{4+ε}` off `H/U^A`". Mark it "cross-review owed"
   until a second review.
7. **Label, minor.** List Hensel's lemma (for the §4 count) and Markov among the elementary inputs.

## 5. Triage and STATUS

This is a RECORD-class *refinement*. The log exponents 3/2 and 3 are unchanged. The new content is:
* iterated-log ranges;
* uniform multiplicities with a `d₀` gain;
* a structural disjointness statement.

None of it is HEADLINE. It passes the STATUS test only as a clause in RELAY's row. It needs no separate row, and no
FRONTIER §3 change.

## 6. Coverage and what was not checked

* **Read in full:** FILL; RELAY §§2–7 at `397dfcfb6`; SCARCITY §§0–2. I skimmed the `397dfcfb6..d08f9eaf3` RELAY diff.
* **Not re-audited:**
  * RELAY's weighted-BV and Cauchy/V⁴ error argument; I accepted its `L^{−A}` with polynomial multiplicities.
  * The independence model and transfer of RELAY §3, beyond the exponent bookkeeping above.
  * The Bernstein/Rosenthal moment inequality, which is standard.
  * The z80 EXTREME moment behind SCARCITY §2.
  * The exact text of Elsholtz–Tao Thm 1.1, which I quoted from memory.
  * Priority.
* **Not tested numerically:** the asymptotic ranges. The toy checks are arithmetic only. The (3,3) liftable count was not
  run to convergence.

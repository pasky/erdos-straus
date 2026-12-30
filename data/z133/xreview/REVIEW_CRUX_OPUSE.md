# Hostile cross-lab review: `notes/z133/CRUX.md` at pin 7a0882802

Reviewer: Claude Opus (independent; author lane is Astra/GPT). Scope: the whole note at `7a0882802`, with emphasis
on the material new since `5260b7709` (§0 Result/Label/Triage/STATUS delta for §§6–7, §6 signed extension, §7
statistics). The commit touches only `notes/z133/CRUX.md`. It adds no scripts or data. I made no changes to the work.

## Verdict

**ACCEPT-WITH-FIXES.** The fixes are minor, and nearly all concern triage and form. I found no mathematical error.
There is no claimed proof of ES and none is implied: the note says plainly that it gives no solution at a prescribed
prime (§§0, 4, 5, 7). The labels are honest.

Suggested triage: **§6 is BARRIER-SCOPED / structural** (a sharpening of SIGNED_REFACTOR §5, which is internal).
**§7 is NULL/DATA for STATUS.** It needs a WAVES line and at most a one-clause FRONTIER pointer. It is **not RECORD**
(see F1).

## 1. Signed extension (§6): checked line by line, and correct

* **x range.** For a signed Type II triple `x,pA,pB` with x p-free, `1/A+1/B=4−p/x`. Since `|1/A+1/B|≤2`, we get
  `0<x≤p/2`. ✓
* **At least one quotient is centred.** If both `|A|,|B|≥(p+1)/2`, then `|4−p/x|≤4/(p+1)`. At `x≤(p−1)/4` the gap is
  `≥4/(p−1)`, and at `x≥(p+3)/4` it is `≥12/(p+3)>4/(p+1)`. `x=(p+1)/4` is not an integer. ✓
* **At most one noncentred partner per A.** `|F|=|nB−A|/p`. The bound `((4|A|−1)(p+1)/2−|A|)/p>|A|` reduces to
  `|A|(p+1)>(p+1)/2`. ✓ Hence `|E|<|A|`, and `4E≡−p (mod n)` fixes E in an interval of length `2|A|−1<|n|`. E then
  determines k, x and B. ✓ So noncentred slots are private. ✓
* **No double-shared triple.** The alternate triple at A has a noncentred partner and `|e|<C`. For the central
  triple, `|F|≥C` would give `|E|≤C` and `|E−e|<2C<|n|`, which forces the same triple. So `|f|<C`. ✓
  * `16ef≡1 (mod M)` follows from `4e≡−p` and `4pF≡−1 (mod n)`. ✓
  * `Q=(C²−ef)/M` is a positive integer, because `M | 16C²−1` and `|ef|<C²`. ✓
  * `ef=(4d−σ)Q+d²` holds by expansion. ✓
  * `e,f|Q`, since they are units mod M. ✓
  * `Q<C/2` reduces to `1<3C/2`. ✓
  * `|f|>2|d|`. For `d≥1`: `|f|≥ef/Q≥4d−1>2d`. For `d=0` it is trivial. For `d=−h<0`: `|f|>2h−1`, so `|f|≥2h`,
    so `Q≥2h`, so `|f|≥3.5h−1>2h`. ✓
  * Hence `A/F=±(4Q/f+d/f)` lies within `<1/2` of 4ℤ. The same holds at B with the same (symmetric) F. Then
    `(A+B)/F=k≡3 (mod 4)` would have to lie within `<1` of 4ℤ, a contradiction. ✓
* **Self-pair.** `A=B` forces `k=−1`, which gives the seed `x=(p−1)/4`, `A=B=−(p−1)/2`. That case is covered:
  the seed has `|F|=4t>C`, so its slot is private. The convention "a repeated coordinate belongs to that triple only"
  is consistent. ✓
* **At most two triples per inverse label.** There are at most two centred quotients α, β, one per residue, and
  every triple contains one of them.
  * Without an `{α,β}` triple, each centred quotient has at most one noncentred partner, so there are ≤2 triples.
  * With an `{α,β}` triple, that triple has a private slot. The other slot lies in ≤2 triples, so the total is again
    ≤2.
  * The self-inverse case `n≡±1` has one residue and is fine. ✓
* **p=17 example.** `(4,−20,−5)` and `(4,−3,12)` both solve, both have label `{4,13}`, and they share no p-multiple. ✓

**Independent replay (CERTIFIED for the stated range).** I wrote my own brute-force enumerator of all signed Type II
triples. It enumerates x in `[1,(p−1)/2]` and all signed divisors d of x², with `A=(x+d)/k` and `B=(x+x²/d)/k`
nonzero integers, and checks each identity exactly. It covered every prime `p≡1 (4)` with `p≤6000`, plus `p=6089`.

| quantity | result |
|---|---|
| signed Type II triples found | 30,480 |
| triples without a centred quotient | 0 |
| shared noncentred slots | 0 |
| p-slots lying in ≥3 triples | 0 |
| triples with no private slot | 0 |
| components of size >2 (no stars) | 0 |
| labels with >2 triples | 0 |
| two-triple labels with no shared p-multiple | 609 (confirms the "unlike WINDSEMI §13" remark) |
| edges joining a positive triple to a nonpositive one | 0 of 3,079 (consistent with SIGNED_REFACTOR's sign theorem) |
| SIGNED_REFACTOR's `p=6089, m=−60` double fibre | reproduced: `(1515,−404,−60)` and `(1516,−60,5685)` |

The run took about 3 s and used under 1 GB of memory.

**Priority and graph scope.** SIGNED_REFACTOR §5 bounds the components of the Type II p-slot graph by three vertices
(a point, an edge or a star). It does not assert that stars occur, so CRUX §6 is a genuine internal sharpening, not a
correction. Components are points or edges even in the signed setting. WINDSEMI §13 is positive-only, so the signed
per-label bound of two is new internally. The comparison text is accurate. I did not search the external literature;
"no external priority claim" stands.

## 2. Statistics (§7): the argument is sound, but the triage is wrong

I checked the logical chain step by step. I did not re-derive every implicit constant.

* **`U≤1` and the meaning of U.** A repeated slot lies in exactly two triples (§1 allows at most two completions per
  A), and each triple shares at most one slot (§2). So the number of triples with a shared slot is exactly 2J, and
  U is a proportion. ✓
  * Nit: this uses §1 as well as §2. The text cites only §2.
* **E T ≪ L³.** I checked this against the archived source (`sources/lit2026/audit-elsholtz-tao-1107.1010.txt`,
  Thm 1.1). It states `Σ_{p≤N} f_II(p) ≪ N log²N` with **no** log log factor; that factor appears only for f_I(p).
  Restricting to a fixed AP and to `(P,2P]` costs constants. ✓
* **T ≫ L³ off relative probability O(L⁻³).** This is R_BELOW_619 §4 (6) with s=3, a result reviewed several times.
  Its exception count over all primes up to 2P stays at relative size `O(L⁻³)` inside an AP of density 1/192.
  Ordered versus unordered counting costs a constant. ✓
* **E J ≪ L².** The inequality `J≤R/2+N` holds because a (10) hit has a unique even endpoint, so both orderings lie
  in R. `E N≪1` follows from §4.
  * The direct `E R≪L²` proof splits into three cases:
    * t largest: `uv≪P^{2/3}`, then Brun–Titchmarsh and `Σ1/φ`.
    * v largest: `p=v(4ut−1)−u`, with the box sum of `j/φ(j)` bounded by `O(W+log W)`.
    * u largest: symmetric.
  * Occupied classes are reduced because `p∤4uv` and parity. ✓
* **Lower count.** The rows satisfy `n=16ab−1≤16H^{2.2}≤P^{.12}` and are units mod 840 because `840|a`.
  * Distinct hits give distinct slots even when ab is the same: `n | 4(a−a′)` with `|a−a′|<n/4`. ✓
  * The weights `φ(n)/n` make each pair contribute exactly `φ(d)1[a_i≡a_j (d)]/(n_i n_j)`, via
    `φ(lcm)φ(gcd)=φ(n_i)φ(n_j)`. ✓
  * Conditional expectation given p mod M: I checked `P(p≡c (n) | p≡c (h))=φ(h)/φ(n)`. ✓
  * The map `(a,b)→(ua,u⁻¹b)` preserves h and acts transitively on unit digits. ✓
  * The modification is exact at `d≤Y`, because d is coprime to 840 and `d≤Y` gives `d|M`. ✓
  * Off-diagonal pairs with `d>Y` force `b_i≡b_j (d)`, so `d≤H^{1.1}`. The box costs are `O(1/d²)` for `d≤H` and
    `O(H^{.4}/d²)` above H, so the total is `O(L⁴/Y)+o(L⁴)`. ✓
* **Prime transfer.** The moduli are `840z≤P^{.24+o(1)}`. BV with Cauchy and `Σm_z²/z≪L^C` works: m_z² is a fourth
  power, so the Hölder bound `m_z²≤τ(z)³Στ(d+1)⁴` is right. ✓
* **Conclusion.** Every claim in (13), the `w→∞` statement, the conditioning on `T>0` and the ratio of totals
  follows. ✓

**Empirical sanity check (not evidence for the asymptotics).** Over all 1,125 primes `p≡1 (4)` with `p≤20000`:
T = 25,479 and J = 2,147, so 2J/T ≈ 0.17 against `1/log p≈0.1`. The order is consistent.

## 3. §§1–5 at this pin (this note has no earlier review in `data/z133/xreview/`)

* **Positive classification (§3), CERTIFIED replay.** For all 1,125 primes `p≡1 (4)` with `p≤20000`, I compared two
  sets:
  * the exact set of shared positive p-slots, from brute-force enumeration;
  * the slots generated by recursion (6)–(7) under the test `n|p+4e`, with `n<p`.

  They are **equal** at every prime. The generated A are never duplicated, which confirms "each shared slot occurs
  once". In every case the x-slots differ by exactly a, as in (8). N=0 throughout: the first nonbase modulus is
  4895, and this range contains no qualifying prime.
* **§5 controls**, checked in exact rationals:
  * Both `p=8521` triples hold, and `8521≡121 (840)`.
  * Both `p=679249` triples hold. Here `679249+1156≡0 (4895)`, p is prime, and `p≡529 (840)`.
* **§4.** The mean constant evaluates to `0.1065<1/5`, with `ζ(5/2)≈1.3415≤5/3`. The ingredients are right:
  `n/φ(n)≤(5/4)n^{1/6}` (tight at 3: `1.5≤1.501`), `(n,840)|105` and the i=2 leading row. ✓
* **§4 (11), hand-checked:**
  * For `i≥6`, `(16λ)⁷<p+1`. ✓
  * For `i=2,4`, `(ab)³k≪p` forces `min(a,b,k)≪p^{1/7}`. ✓
  * In the fixed-k branch, `S|e|x²` because `x≡Ak (mod e)` and `e|A²`. ✓
  * The fixed-a resultant is nonzero mod p via `n_i | 16TS_i²−1`, and the leading coefficient is a power of 16. ✓

## 4. Required fixes, by location

* **F1 (§0 Triage and STATUS delta).** Change the triage from "RECORD" to **NULL/DATA for STATUS**, with §6 as
  BARRIER-SCOPED / structural, and set the STATUS delta to *none*. If the orchestrator insists, allow at most one
  clause merged into an existing §1D row.
  * By the AGENTS §3 test, a reader of STATUS alone loses nothing about ES without the 1/log P sharing proportion.
    It is a statement about the shape of the solution graph, with no bearing on existence or the exceptional set.
  * No earlier record is improved, so "RECORD" does not fit the class definition.
  * STATUS.md is already at the 250-line cap, so the proposed new §1D row would need compression elsewhere.
  * The natural homes are a WAVES line and a short FRONTIER §2.1 pointer: Type II p-slot graph components are points
    or edges (signed too, §6), the sharing proportion is ≍1/log P on average (§7), and the repeated-slot count
    equals the (10) count plus `O(p^{1/7+ε})` (§4).
* **F2 (§0 Label lines).** The first Label line now covers §§1–5 only, while §0 has two Result/Label pairs. Prefix
  the first with "§§1–5:".
* **F3 (§0 Review line).** Cite this file.
* **F4 (§7, first paragraph).** "By §2 this counts…" should read "By §§1–2 (at most two completions per slot, and a
  private slot per triple)".

## 5. Recommended, optional

* **O1.** The note ships no replay. A ≤80-line signed/positive enumerator like the one used here would make §§3 and 6
  CERTIFIED on a range at no cost. I can describe it on request: for each x, enumerate the signed divisors of x²,
  build the slot→triples map, then check components, labels and the recursion set.
* **O2.** §7 never uses the Mordell-class restriction. The rows are units mod 840 for every reduced class, and
  R_BELOW and Elsholtz–Tao hold over all primes. So (13) holds on every reduced class mod 840 with p≡1 (4), and hence
  for all such primes. Either say so or say why the restriction is kept.
  * Also note the change of measure: §4 averages over `p≤P`, while §7 averages over `(P,2P]`.
* **O3.** Notation is overloaded: M (in §3, §6 and the §7 lcm modulus), W (both the weighted count and a scale in the
  §7 "Upper mean") and d (§3 versus the §7 gcd). Renaming the §7 ones would help.
* **O4.** The probability statement is in fact `U·L` tight and bounded away from 0 in probability, which is stronger
  than `L^{−1+o(1)}`. The §0 STATUS-style sentence could say so.
* **O5.** An optional pointer next to the SIGNED_REFACTOR §5 "three-vertex star" sentence (stars do not occur, CRUX
  §6). It is not an error there, so this is orchestrator's choice under the errata-only rule.

## 6. Coverage: what was and was not checked

* **Checked by hand, line by line:** §6 entirely; §7 logic entirely; the §4 (11) branches, the §4 mean constant and
  Markov; the §0 statements against the body; the priority paragraphs against SIGNED_REFACTOR §5 and WINDSEMI §13;
  Elsholtz–Tao Thm 1.1 against the archived source text; R_BELOW_619 §4 (6) statement and scope.
* **Computed**, each run in a unique `mktemp -d` directory under `ulimit -v 1000000` and `timeout 45`, one process:
  * the signed enumerator for p≤6000 and p=6089 (about 3 s);
  * the positive classification for p≤20000 (about 15 s);
  * the exact-rational controls;
  * the numeric §4 constant.
* **Not checked:**
  * the §4 dyadic count (12) in detail, and the total-variation convergence in the §4 limiting law;
  * the §2 "simultaneous choices" orientation lemma (only skimmed);
  * the internals of R_BELOW_619 §4, NONCRT_POINTWISE §8 and LOWER_TAIL (relied on their own reviews);
  * the constants of the BV application;
  * any external literature search for priority;
  * no computation of N(p)>0 instances beyond the §5 control at 679249.

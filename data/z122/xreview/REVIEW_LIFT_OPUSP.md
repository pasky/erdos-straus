# Hostile cross-lab review: z122 `notes/z122/LIFT.md` at `b457328c1` (priority and second audit)

Reviewer: Claude Opus (side agent z122-rliftp), reviewing Astra work. Read via `git show b457328c1:notes/z122/LIFT.md`. The
diff `b417d43b5..b457328c1` contains only this note: no scripts or data were added.

## Verdict

**ACCEPT-WITH-FIXES for the mathematics. REJECT the HEADLINE triage. STATUS delta: none.**

The proofs of §§1–4 look correct (§3 below). The headline content, however, is already in an earlier external manuscript:

* **Liu I**, Lijia Liu, *Heights and the Distribution of Successful Denominators in the Erdős–Straus Equation*, Zenodo
  [25677126](https://doi.org/10.5281/zenodo.25677126), v1, published 2026-12-27, unrefereed. I checked the Zenodo record
  page. Its md5 `adc402b07a0cfd1c08d35a9cac8336b8` equals that of the repository cache
  `.pi/side-agents/campaign-z120/src/25677126.md`. The abstract ends: *"we classify the generic coincidence of the two
  types at the same smallest denominator and obtain the mean constant 3/(4π²) in short logarithmic windows."*

Liu I §9, "Common offsets and rigidity", Theorem 9.1, contains LIFT's pointwise criterion (2), its family (3), Theorem B
and Theorem C. Its §9.3 proof uses the same bin/elimination method as LIFT's Theorem A. The campaign already knew this
paper:

* `notes/z119/SWEEP.md:35` lists Liu I (Dec 27).
* `notes/z120/LIULIFT.md` Theorem H (around line 713) says "Adapt Liu I §9.3", and it already proves a "logarithmic
  version of the divisor estimate" of the kind in LIFT (4).

LIFT cites neither Liu I nor LIULIFT Thm H. Its "No priority claim" disclaimer does not fix a HEADLINE triage for a result
that is an earlier external theorem, which the campaign has already used.

## 1. Priority: LIFT against Liu I Theorem 9.1 (cache line numbers of `25677126.md`)

| LIFT | Liu I | Relation |
|---|---|---|
| §1 (2): both types at x ⇔ ∃ d=4m, d∣x, k∣d+1 (given uniqueness) | Thm 9.1 bullet 1, display (9.1): `∃d: 4d∣x, t∣4d+1` (l.1085–1090); "diagonal" pairs §9.2 (l.1126) | Identical (LIFT d = 4·Liu d) |
| §1 (3): `p=kj(4Z)−k−4Z`, k≡j≡3 (4) | (9.4): `p=4kth−t−4k`, `ht≡1 (4)` | Identical (Z↔k, k↔t, j↔h) |
| §1 pairs `pZj, 4mpZj` (II), `x(4Zj−1), pm(4Zj−1)` (I) | (9.5): `I:(x,xw,pdw)`, `II:(x,pkh,4dpkh)`, `w=4kh−1` | Identical |
| §1 reduction of completions to rational ratios ≡ −1 mod k, with the projection p↦4x | (9.3): "the objects to count … are positive rational numbers as numbers": `I: U=4d, d∣x²`; `II: U=r/s, rs∣x` | Same device. LIFT's Type I projection `4x a₀/b` is Liu's `4d` with `d=x a₀/b`, which divides x² |
| Thm B: outside `O_B(X/log^B X)` primes, at every x with `k>(log X)^C`, at most one completion per type, and both occur iff (2) | Thm 9.1 bullet 1: outside `O_A(X/L^A)` primes, simultaneously for all `L^{B(A)}≤t≤2p`, "each type has at most one completion at x. Both types occur there iff (9.1)". Power saving `O_η(X^{1−η/11})` for `t≥X^η` (l.1286) | Same theorem. Liu also has the power-saving form and, in §9.6, examples where uniqueness fails |
| Thm A (rank of `Λ_H` ≤ 1) and its proof: label bins, eliminate the largest coordinate, `k ∣ A±D`, root counts by cyclicity, polylog divisor average | §9.3 pair bound (9.7) `≪X(log 2X)^9 S^{−1/10}`: nine coordinates `n_ij` with labels (9.8), rank two versus rank one among large coordinates, elimination (9.9), and the remark that `X^{o(1)}` "would not establish the polylogarithmic threshold" | Same method. LIFT's generalization: any fixed H, both signs ±1, and rank of all short relations rather than pairs of hits. LIULIFT Thm H already generalized it to partial matches, with a polylog divisor-moment lemma |
| Thm C: outside `O(X/log³X)` primes, `≫log²X` distinct x with `X^.02<k≤X^.04`, exactly one completion of each type, by the triples `s≤X^.01`, `k∣4sℓ+1`, prime ℓ, hit `p≡−k mod 16sℓ` | Thm 9.1 bullet 3 and §9.5 "Density-one lower bound with explicit witnesses at the same denominator" (l.1296–1300): odd `a≤z`, `Z^u<t≤Z^v`, prime ℓ with `4aℓ≡−1 mod t`, hit `16a∣p+t, ℓ∣p+t`, conditional Bernoulli variance ≤ mean, collisions excluded by (9.7). Exceptions `O_δ(X/L²)` | Same construction and moment method. LIFT's exceptional bound `X/log³X` is a small quantitative improvement (log-power BV transfer instead of Liu's interval transfer). "Exactly one of each type" already follows from Liu's bullet 1 at these offsets |

Liu I also gives results that LIFT does not: the mean constant `3/(4π²)` (9.2)/(9.10), an `≍L²` upper bound for the full
intersection (§9.5), and explicit multiple-completion examples (§9.6).

Related work that should also be cited:

* The same 16a/ℓ "row C" certificate for both types at the same x appears in **Liu II** (Zenodo 25677214) Thm 9.2, third
  bullet ("common-offset conclusion … `≫L²` distinct offsets each giving both types at the same x"), on polynomial
  sequences with offsets `t ≤ exp(O((log H)^{1/3}))`.
* Liu II Thm 8.1 shows the opposite regime: at small offsets `t≤(log X)^κ`, completions are numerous (`≍τ(x²)/φ(t)`).
  This makes LIFT's "polylogarithmic gap" sharp in shape (see §4 below).
* (3) is the Type I `a=1` family of **Elsholtz–Tao Remark 2.5** (`n=cef−c−f`, `ef≡1 (4)`, credited there to
  Bello-Hernández–Benito–Fernández, arXiv:1010.2035), restricted to `4∣c` (c=4Z, e=j, f=k). I checked the archived ET
  PDF, `sources/elsholtz-tao-1107.1010.pdf` p.13. The note's pointer to DEDEKIND_ES §§1,4 is fine but should name this
  external source.
* The O146 twin-slice distinction (LIFT §1) is correct: Lemma 3.1 there keeps the ET indices, whereas (2) keeps x.

**What is left for LIFT:**

1. Theorem A as stated: any fixed H, both signs, rank ≤ 1 of all bounded-charge relations. This is a routine but genuine
   generalization of Liu I (9.7) and LIULIFT Thm H.
2. Its consequence for z121 BUDGET-type sign-lift systems (§1, second bullet). This is internal methodological value
   (BARRIER-SCOPED / METHOD).
3. The slightly smaller exceptional set `O(X/log³X)` in the Theorem C count.

None of these passes the STATUS test (AGENTS §3): a number theorist reading STATUS would miss nothing important.

Search coverage: the repository (git grep for least/common denominators, both types, coincidence, Liu, 25677…), the cached
Liu I, Liu II and Kastoris texts, the ET PDF, and one Zenodo record fetch. No further literature search was done. Priority
is decided by Liu I's earlier date, not by searching and finding nothing.

## 2. Line-by-line audit of the mathematics

**§1, the bijection and types.**

* `1/y+1/z=k/(px)` with `y/z=b/a` reduced gives `y=px(a+b)/(ka)`. Integrality is equivalent to `ab∣px` and `k∣a+b`,
  using `(k,px)=1`, which follows from `(k,4x)=(p,4x)=1`.
* `p∤k`, because `k=p` or `k=2p` would make x non-integral or equal to `p/2` or `3p/4`.
* Type II ⇔ `p∤ab`. With `p∣a`, `y=x(a+b)/(k a₀)` is prime to p since `a+b≡b≢0 (p)`. Both checks are correct.
* Projection: `p≡4x mod k`. The Type I image `4x a₀/b` is an integer divisible by 4, since `a₀b∣x`, and it lies in `Λ₂`
  (at `r∣a₀`, `v_r≤2v_r(4x)`; at r=2 also). Correct.

**§1, the pointwise criterion.** Equal projections force `b_{II}=1`, `a=d=4m∣x`, `k∣d+1`. Coprimality forces `a₀=1`. The
converse holds. The pair formulas and (3) were re-derived by hand.

**§1, rank ≤ 1 implies uniqueness.**

* Hits lie in `Λ₂` and are >1, so they are positive integral powers of the primitive U.
* `U≡U²≡−1` forces `k∣2`.
* A hit `U^f` with `f≥3` is an f-th power with coprime `u,v`, which Theorem B excludes.
* So there is at most one projected hit, and undoing (1) gives at most one completion per type. Correct.

The second bullet of §1 (flows and the long column) is stated loosely. It is an Assessment-level corollary of BUDGET §§1,
2B, not a theorem with hypotheses. Label it as such (fix F4).

**Thm A, checked step by step.**

* Digit splitting gives `4x=∏n_i`, `R=∏n_i^{a_i}`, `S=∏n_i^{b_i}`.
* `R≠1`, `R≡±1` imply `max(num,den)≥k/2`, hence `n_j≥(k/2)^{1/(Hm)}`.
* `T≠1` by independence, `T≡±1`, `A±D≠0`.
* Root count `≤|a_j|^{ω(k)}≪_H k^{δ/2}`, so the count is `≪V K^{−δ/2}`, which uses `V≥n_j≥(k/2)^δ`.
* `k∣N` gives `≤2τ(N)` moduli.
* (4):
  * `N≤(2Y)^L` with `L>∑|c_i|`, at most L prime factors above 2Y, greedy groups ≤ `2L+1`, and the Landreau-type bound
    `τ(N)≤2^L∑_{d∣N,d≤2Y}τ(d)^{2L+1}`.
  * Since d is coprime to y and to every other bin, `y^{|c_y|}≡`unit mod d has `O_H(1)^{ω(d)}` roots, including at
    2-powers.
  * Swapping sums gives `∑_{d≤2Y}τ(d)^{2L+1}O(1)^{ω(d)}/d≪(log Y)^{O_H(1)}`.
* Correct. One point to make explicit: N is defined using coprimality to y itself. This is what makes y a unit mod d.

**Thm B.**

* `|v_r((u/v)^l)|=l v_r(uv)≤2v_r(4x)` gives `∏r^{⌈l v_r(d)/2⌉}∣4x`, which is `≥d^{l/2}`.
* `τ(u^l+v^l)≪d^{l/24}`, and `k≤2d^l` gives `d^l≥K/2`.
* The exponent bookkeeping `−l/2+l/24+l/12=−3l/8` holds and the sums converge. Correct.

**Thm C.**

* CRT independence across ℓ: `ℓ>X^{1/8}>` every prime of `16s`, and `k<ℓ`, so `−k≢0 (ℓ)`.
* One hit per ℓ: k is fixed mod ℓ, then `s<k` is fixed by `4sℓ≡−1 (k)`.
* `E M≪log²X` by BT, with `k≤X^{.04}≤ℓ^{1/3}`.
* Moduli `q≤16X^{.02+1/3}` are within BV.
* The `b_q` bound: the choices of s, s′, ℓ, ℓ′ are divisors of q, and k has `τ(4sℓ+1)` choices. The M-weights are summed
  over integers ℓ, which gives `log²X`.
* The Cauchy step uses `E_q≪X log X/q`.
* `M₀≫log²X`: each class mod 16s in `(X^.02,X^.04]` has harmonic sum `≍(log X)/s`.
* `∑_k e_k≪(log X)^{−A}` by partial summation of BV at level `X^{.04}<(X^{1/8})^{1/2}`.
* Chebyshev: `X log X/log⁴X=X/log³X`.
* Distinctness: same k means same x, and two d's would contradict Thm B. `m=sℓ` determines `(s,ℓ)`, since ℓ is the
  largest prime and `ℓ>s`.
* No gap found.

## 3. Independent replays (CERTIFIED for the cases stated; one engine, my own; not part of the note)

Code: a small C enumerator (copy below), and Python/sympy for the example. Run under `ulimit -v 2000000` with a single
process; each run took under 20 minutes.

* **Example `p=4201, k=23, x=1056`.**
  * p is prime, and both displayed triples sum to 4/p exactly.
  * At this x there are **three completions of each type**: I `(192885,8643305440), (192896,2431068288),
    (193248,101479356)`; II `(193246,102033888), (201648,4436256), (369688,403296)`.
  * So the example sits in the small-k regime where Theorems A/B do not apply. The note should say so (fix F5), or a
    reader will take it as an instance of "exactly one each".
* **Exhaustive per-x counts over all x in `(p/4,3p/4]`.** The samples were:
  * 43 primes `≡1 (4)` in `[10⁵,1.1·10⁵]`;
  * 98 in `[10⁶,1.01·10⁶]`;
  * 14 in `[10⁷,10⁷+3000]`.

  In total about 1.2·10⁸ windows. Findings:
  * (2) ⇒ both types: no violation.
  * The maximum k carrying two completions of one type had median 363, 1007 and 2779 in the three samples, with maxima
    3083, 42543 and 24571. This is `(log p)^{2.3…3.6}`, and the local growth exponent in `log p` is about 6. Many
    windows with `k>10³` have both types *without* (2) (19 at `10⁷`).
  * This is consistent with an asymptotic polylog threshold with a large unspecified C. It gives no numerical content to
    Theorems A/B at accessible sizes, and no numerical check of Theorem C is possible (`X^{.02}<2` here). EVIDENCE only.

Not checked: Liu I's proofs (used as a priority comparator, not audited); Thm A's constants; the "flow" corollary against
BUDGET's actual systems; any computation of Λ_H ranks.

## 4. Required fixes (by location)

* **F1, §0 Triage/STATUS delta (required).** Replace "HEADLINE candidate" with: "NULL/rediscovery for (2), (3), Thm B
  and Thm C (independent re-proof of Liu I Thm 9.1 bullets 1, 3; §§9.1–9.3, 9.5); METHOD lemma for Thm A (generalization
  of Liu I (9.7) and LIULIFT Thm H to any H and both signs); BARRIER-SCOPED for positive circuits." Set STATUS delta:
  none. If anything, a WAVES line crediting Liu I.
* **F2, §0 Result/Scope and §§1–4 (required).**
  * Cite Liu I Thm 9.1, (9.1), (9.3)–(9.5), (9.7), §9.5 and §9.6 at each corresponding statement.
  * Cite Liu II Thm 9.2 row C, Liu II Thm 8.1 (small offsets), and LIULIFT Thm H.
  * Change "No priority claim" to an explicit statement that §§1,3,4 are anticipated.
* **F3, §1 (required).** Credit (3) to ET Remark 2.5 / Bello-Hernández–Benito–Fernández as the `a=1` Type I family with
  `4∣c`.
* **F4, §1 second bullet (recommended).** Label the flow/long-column paragraph Assessment, or state it as a corollary with
  explicit hypotheses (which BUDGET system, which columns). As written it is not checkable.
* **F5, §1 example (required).** Say that at `x=1056` there are three completions of each type (k=23 is below any
  threshold of Thm A/B).
* **F6, §0 Scope (recommended).** Replace "No assertion that a large gap is necessary". Liu II Thm 8.1, together with the
  heuristic `τ(x²)/φ(k)`, shows that many completions occur at small k, so a growing threshold is necessary. Its
  polylog shape is right up to the value of C.
* **F7, Thm A proof (minor).** State that N is coprime to y too (this is what makes y a unit mod d). State that k ranges
  over at most `2τ(N)` divisors per sign pattern.

## 5. Triage and promotion recommendation

* No promotion to STATUS.
* At most one WAVES line: "LIFT re-proves Liu I Thm 9.1 (uniqueness and diagonal criterion above polylog offsets; ≫L²
  common offsets), with a rank-≤1 generalization (Thm A)".
* Optionally one FRONTIER §6 line for Thm A's consequence for BUDGET sign lifts. Merge it with the BUDGET line if one
  exists.
* No CLAIMED proof of ES.

## Appendix: replay engine (`/tmp/liftrev/lift.c`, abridged)

For each sampled prime `p≡1 (4)` and each `x∈(p/4,3p/4]`, set `k=4x−p`. Factor x by an spf sieve and enumerate all
coprime ratios `a/b`, `ab∣x` (∏(2e+1) of them).

* Count Type II as `#{a+b≡0 (k)}/2`.
* Count Type I as `#{p·a+b≡0 (k)}`, with Type I ratio `p a₀/b`.
* Flag (2) as `b=1, 4∣a, k∣a+1`.

Report per p the maximum k with ≥2 completions of a type, the common windows, and the common windows without (2).

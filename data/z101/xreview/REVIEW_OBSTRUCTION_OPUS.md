# Hostile cross-model review (Claude Opus) of z101 `OBSTRUCTION` (Astra), through `92df49370` (incl. `3ee107046`)

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated no new results.

**What was read:** `notes/z101/OBSTRUCTION.md`, `scripts/z101_obstruction{.py,_rows.py,_cones.c}` and
`data/z101/obstruction/rows.json`. All were extracted with `git archive 92df49370` into `/tmp/obs`. `data/z58/screens` was symlinked
from the worktree.

**Limits:** `ulimit -v` ≤ 4 GB and one process at a time. The reviewer scripts are throwaway files in `/tmp/obs/rev`.

## 0. Verdict

**ACCEPT-WITH-FIXES**, at the note's own labels. I found no mathematical error and no certificate error. There are scope and wording
fixes in §6. The headline is "758,472,020 late windows at `p=19·lcm(1..37)+1` with both types excluded". It is **correct** and
independently confirmed (§§3–4). It needs one interpretive caveat: random labels in the band almost never host a triple anyway (0 of
3000 in my sample). So the count certifies cheap exclusions; it is not evidence of a rare phenomenon.

**What was checked separately:**

| item | how checked | result |
|---|---|---|
| author `exact`/controls replay (`z101_obstruction.py`) | ran as-is, 34 s | passes: Pell prime, short and long hits, hidden 200041 triple via `I-ed`, Type II hits on 14 + 38 + 12 screen zeros |
| author rows replay (`z101_obstruction_rows.py`, reading `rows.json`) | ran as-is | passes; tables reproduced exactly: I `sign 726 / whole 7 / peeled 7 / factored 267 / hit 17`, 22 triples; II `whole 42 / peeled 99 / factored 839 / hit 44`, 58 triples; extrema, `late32` and `3361`/`200041` controls |
| author C enumeration (`z101_obstruction_cones.c`) | compiled `-O3 -Wall -Wextra -Werror`, ran 45 s | reproduces `5,891,117; 94,750,602; 758,472,020` at `v≤2^20,2^24,2^27`; its internal two-direction cross-check holds per `v` |
| label count, independent code | own Python, definition-based (`k≡−r v⁻¹ mod p`, `k≡3 (4)`, `p/4<k<p`, `r∈{1}∪primes≤127`, `(r,v)=1`) | `5,891,117` at `2^20` (matches); `357,877` distinct at `2^16`; at `v≤400`, brute enumeration over all `(u,v)` equals the formula set (1569). `2^24` and `2^27` were **not** recounted independently (C replay only) |
| proofs (§§1–6 math) | read and re-derived by hand | see §§1–5 below |
| direct label test, independent of inequality (1) and of the rows | for each label, factor `x=(p+k)/4` (SymPy) and enumerate **every** Type I and Type II triple with least denominator `x` | **0 of 8000** certified labels host a triple. The 8000 are all labels with `v<2^9` plus a random sample up to `v≤2^27`. Positive control: label `k=80421508219765859` correctly returns the `D=179` I-triple |
| completeness of my label test | compared with author `direct()` at 193, 409, 577, 2521, 3361 | identical triple sets |

**Not done** (stopped per instruction):
- independent factoring of the `sign`/`whole`/`peeled` rows (I checked their logic, not by factoring);
- independent recounts at `2^24` and `2^27`.

The optional sample is complete as reported: 8000 labels plus 3000 random band labels. Nothing timed out.

## 1. §§1–2 (bridge, reciprocal Pell)

* The §1 two-target bookkeeping is exact; the converse via least denominator and `(b,t)=1` is fine. Pell prime: SymPy confirms
  `isprime` and `≡1 (840)`. The author's replay checks the Lucas certificate and the `(1,45,179)`, `(3,7)` and `e=79,b=2,k=23` hits.
* §2 character kill, re-derived:
  - Every odd prime `ℓ|N` sees `W≡(vZ)²`.
  - With `W=−cs²`, `c|uv` and `(s,N)=1`, `(−c/r)=+1` on all odd divisors.
  - `(−c/·)` is an odd character with period dividing `4uv`. At `−p` it equals `−(c/p)=−1`.
  - The `X_k`/`Y_k` extension holds by reciprocity for `k≡3 (4)`, and at 2 because then `k≡7 (8)`.

  **Correct.** The leaf is killed by explicit hits, as the note says.

## 2. §3 row lemma and GRH prime stress test

**Row lemma (PROVED rel. PNT and Weil): correct.**
* The 𝔽₂-duality reduction to a product character that descends to `T` is right.
* The odd kernel primes must divide `uv`. Write `H=u^a v^b G`. Since `(u,v)=1`, the support of `G(u,v)` lies in `2G(0,1)G(1,0)`.
* The square case splits two ways. With `a,b` even, evaluate at `(−p,1)` (a positive square), so the character is trivial. With
  `a,b` odd the squareclass is `−p`, which needs `p|uv`; impossible.
* The non-square case is a second moment over primes `q∈[P,2P]`. I re-derived the cost as
  `≪ log^{O(1)}·(U/P+P²)` with `P=U^{1/3}`:
  - the diagonal costs `UP`;
  - the off-diagonal complete sums mod `qq'` cost `O(deg²P)` by CRT and Weil;
  - the incomplete tail costs `P²` per pair;
  - the lower bound is `(P/log P)²`.
* Exclusions are polylogarithmic, by the discriminant/height bound.
* The total `U^{5/3}p^{1/200+o(1)}=o(U²)` follows from `2^J≤p^{1/200}` and `U=p^{.03}`.

**Prime-interval test (PROVED rel. row lemma and Dirichlet GRH): correct, with quantifiers as stated.** I checked each step:
1. `S≤p^{.01}` off `o(U²)` pairs: average `log S` is `O(U log log p + |B|log p)` per `v`.
2. `R` is coprime to `L` and the `H_i`: common primes divide `z_i`, so they lie in `B`.
3. The prime `r~p^{.28}` exists in the lifted class mod `L≤p^{.13}`: main term `p^{.15}/log` against GRH error `p^{.14}log²`.
4. The class mod `Q=MSLr≤2p^{.45}` is reduced.
5. `w≡R/r (mod ML)`.
6. Each sieve prime excludes one class of `n`, since `w` has slope `vML`; exact `B`-valuations are restored by the sieve.
7. Bonferroni at order `K≈(log log p)²`. GRH errors are uniform in the modulus, `p^{o(1)}` terms give `p^{.5+o(1)}`, against a main
   term `p^{.53−o(1)}`.

**Coverage quantifiers.** The exceptions are an absolute `o(U²)`. The statement is "for each type separately, ∃ a prime `q`". It is
**not** a common `q` for many rows, and **not** a statement at `q=p`.

**Nonvacuity.** It is nonvacuous for the §2 pencil (`L≪U⁴=p^{.12}`). For general pencils the `L≤p^{.13}` subset could be small,
and the note says so.

**Caveats (fixes F1–F2):**
* Asymptotic only: no effective `p₀`.
* "Kill this projected-tree approach" is justified only for the stated class of projections:
  - common `B`;
  - period `M≤p^{.03}`;
  - box `u,v∈[U,2U]`;
  - `J≤log₂p/200`.

## 3. §§4–5 finite fallback and rows

* §4:
  - `(kH−1)ed²=4(ebd)²≤9p²/4` is right.
  - The `b`/`e` split is right.
  - Divisor congruences `k≡−p (mod 4bd)` on `pb+d`, and `k≡−p (mod 4ed)` on `p²+4ed²`, are right.
  - The `p^{.6}` cost estimate is right.
  - The author's `exact` equals `direct` at the 5 controls (replayed).
* §5.1:
  - Norm rows: `(4ebd−p)(4etd−p)=p²+4ed²` and `(4ebf−1)(4etf−1)=1+4pef²` re-derived. Squarefree consolidation `e=e₀g²` is right.
  - Every split with a given `D` is in row `D`. Using the complement and `r≤√N` loses nothing.
* **Sign exclusion** (726 I rows): `(e/p)=−1` for every Type I triple. This follows because `−e` is a square modulo each prime of
  `k|p²+4ed²`, `k≡−p (mod 4e)`, and `χ_{−4e}` is odd. Independently verified: `(e/p)=−1` on all **11,099** Type I triples at all
  primes `p≡1 (4)` below 4000. Also `jA=p+4eb²` (with `b≤t`) holds on all 8,994 Type II triples there.
* **Character screen** (`whole`/`peeled`): sound as coded.
  - `root()` accepts only after an exact `x²≡a (mod R)` with `(a/R)=1`, hence `gcd(a,R)=1`.
  - Every letter's period divides `T`.
  - Divisors of `R` then have symbol `+1`, so the check over divisors of the peeled part is a conservative superset test.
  - `R=1` takes the exact class test.
* `factored`/`hit`: product checks and recursive Lucas proofs replay. The 80 triples are checked by `Fraction`.
* **Global extrema:**
  - I max of `min(k,H)`: `depth_bound(m,m)≈322≤1024`, and the bound function has no interior maximum on `[K,2p]` (`k≤2p` since
    `x≤3p/4`).
  - II max of `j`: `j≥p/63⇒D≤B`, and the observed maximum `j≈p/47>p/63`.

  Both are correct, so "no II split with `32j>p`" is global at this `p`.

## 4. §6 late band (main certificate)

* (1) re-derived: `ut−vb=(rb+ud)/k` (also checked numerically on all small-prime triples), `E²=eD>qB` since `e≥q=47` by the sign
  law, `d²≤(p+k)²/(4q(kJ−1))`, and `H≡3 (4)⇒J=3`.
* Numerically: `640/877+5·2^27/(2·1.89·10^9)≈0.73+0.18<1` on `p/4<k<p` with `r≤128` and `u≤2^27`.
* So no I triple with `D>B` exists at a certified label. I triples with `D≤B` are the 22 enumerated, and none sits at a certified
  label: the `−r/k mod p>2^27` check is replayed. II triples in the band have `D≤6` and `j<p/32`.

  The "both types excluded" claim at each certified label is **PROVED** rel. the row certificates.
* **Distinctness:** `|r₁v₂−r₂v₁|<p` and `(u,v)=1`, forced by `(r,v)=1`. **Correct.**
* **Height cost:** `r<2√(qB)`, `u<√(qpJ)`, `v<4u`, giving at most `8q√(pBJ)≈6.6·10^{12}` labels against `≈1.9·10^{16}`. Correct as an
  upper bound for (1) alone.
* **Minor imprecision (F3).** The C first direction tests `v<4u`, i.e. `k>p/4−r/v`, not `4k>p`. The two differ only on
  `k∈(p/4−r/v,p/4]`; the per-`v` count equality asserted in C, and my definition-based recount, show no discrepancy. Reword
  "equivalently" as "checked equal".

## 5. Both late tails

* **Type II tail.** Every II split with `j≥p/63` is in the exact rows. The global maximum is `j=2159908461365975<p/32`. This tail is
  fully settled at this `p`; there are no late II splits beyond `p/47`.
* **Type I tail.**
  - The global maximum `min(k,H)` is certified.
  - Three I triples have `32k>p` and `100H>p`, so deep late I splits exist at this very `p`.
  - The band `(p/4,p)` is certified empty on 758,472,020 labels, about `4·10^{−8}` of the ~`1.9·10^{16}` band labels.

  The rest of the band remains open, and by the height-cost bound (1) cannot reach it at this `B,J`. The note's negative decision
  ("pivot") is therefore correct.

## 6. Required fixes

* **F1.** §3 "Kill this projected-tree approach": scope it to common-`B`, `M≤p^{.03}` projections on the `[U,2U]²` box with
  `J≤log₂p/200`. The theorem says nothing about row-adaptive lists, as §3 "Interpretation" already partly says.
* **F2.** Mark §3 as ineffective (asymptotic in `p`, no explicit `p₀`). Say explicitly that it is never applied at the two concrete
  primes.
* **F3.** §6 C-counting text: replace "equivalently `p/4<k<p`" with "checked equal per `v` (`k>p/4−r/v` vs `4k>p`)".
* **F4.** §0/§6: add that random band labels at this `p` are almost always empty (reviewer sample: 0 of 3000). The 758M count
  measures how many emptiness proofs (1) supplies without factoring; it is not a density statement about misses.
* **F5.** `Review:` should point to this file. Single-lane EVIDENCE now has an independent replay of `2^20`, of the `(e/p)` law and
  of a direct 8000-label test. `2^24`/`2^27` are C-only, and the `sign`/`whole`/`peeled` rows were not factored independently.

**Triage:** NULL (agree). STATUS delta: none. Nothing here bears on ES in ℕ or on provability.

## Appendix: reviewer replay (throwaway scripts in `/tmp/obs/rev`, not committed)

* `indep1.py`, 9 s:
  - BPSW primality of both primes; least nonresidue 47;
  - complete least-denominator enumeration at primes `≡1 (4)` below 4000;
  - checks of `(e/p)=−1`, `jA=p+4eb²`, the identity behind (1) and the `D` formula.
* `indep2.py`, 15 s:
  - enumeration equals author `direct()` at the 5 controls;
  - brute force equals the formula at `v≤400`;
  - counts at `2^16` and `2^20`.
* `indep3.py`, 22 min: direct factor-and-enumerate test of 8000 certified labels and 3000 random band labels, with a positive control.

# Cross-lab hostile review (Claude Opus) of `notes/z99/DESCENT.md` at Astra commit 5168d6c0c

Reviewer: Claude Opus 5.5 (side agent, worktree `side-agent/z99-walkref`). Reviewed files were taken by
`git archive 5168d6c0c notes/z99 scripts/z99_pwalk_short.cpp scripts/z99_pwalk_long.c data/z99/pwalk`. This is a
review only. It is not another research idea and makes no master-file edits. A second reviewer is doing independent
re-implementations; my own independent checks below are deliberately small-scale or use reformulated criteria.

**Verdict: ACCEPT.** I found no mathematical error, exhaustiveness gap, arithmetic overflow or engine bug. Every
identity in §§1–3 checks symbolically. Both author runs reproduce byte-for-byte. An independent exact long-walk test
(different criterion: it uses the exact `K`, not `340H²+80`) and an independent brute-force stop enumeration
(T≤25, with no A-divisor pruning and loosened bounds) agree. Positive controls on 16 relaxed (non-power-of-17)
solutions pass. The fixes below are optional wording points. The label PROVED (descent) + CERTIFIED (finite search)
is justified for the stated scope: P test only, both orientations of 5 and 1/5 at r=17, depths 17–39, with earlier depths
inherited. It is not ES and not all-depth sterility.

## 1. Algebra and invariants (all verified)

Symbolic check (sympy, `uv run --offline --no-project --with sympy`). For β∈{1,5}, α=5/β and D=β−α, with e eliminated via (1):

* initial state from the P data (`mab=N+e`, `pa+qb=UH`, `U²=17N`): (1) holds with `x=pa, R=B, T=1`;
  `eC=17βHB−D·pa=5(a+b)`; and `(pa−qb)²=(UH)²−20(N+e)/m`. ✔
* X (`x←17HR−x`, weights swapped) preserves (1) and C. Y (`(x,R,T)←(5x,mHx−5R,5T)`, weights swapped) preserves (1).
  The new C equals `α(K/e)x−α²C`, which is the identity `16α+α²D=5D` for both α. ✔
* `16eC+DxK=17H·(DmHx+16βR)`, so A is integral because `gcd(e,17H)=1`: e is odd since e≡3 (4), 17∤e, and a common
  prime of e and H would divide 16. ✔
* (3a) `17αAR=Du−80T²` and (3b) `e(u−5βT²)=mαx²+85βR²`. Both use `D²=16` and `αβ=5`. ✔ Conversely, (3b) together with the
  H-recovery formula gives back (1). So the engine's filtered tuples satisfy (1) automatically, and the
  `mH≤4000T⁴` assert cannot fire on a spurious tuple. ✔
* `e≡3 (4)` follows from `N=17B²≡1 (4)` with B odd. `e|K` follows from `m(UH)²≡16ma²≡−16N (e)` and `U²=17N`. ✔

Walk logic. Both Vieta roots are positive: their product is `(85R²+5eT²)/m>0` (resp. `(mx²+5eT²)/85>0`) and their sum is
positive. A strict test makes the changed unscaled coordinate exceed the half-sum, so the move strictly lowers it and the
same test fails immediately afterwards. Both tests together would force `20>17mH²≥68`. At the start the X test is
`pa>qb`, which is false after the WLOG swap; that swap is legitimate because the P system is invariant under
`(a,p)↔(b,q)` (equality `pa=qb` is harmless since the test is strict). Hence the walk is deterministic, starts with Y and
alternates. No termination is assumed, and **{stop with i≤5 Y moves} ∪ {≥6 Y moves}** is exhaustive. ✔
5|C after any Y, and 5 | x,R,C after the first Y when β=5 initially. 17∤x. ✔

§2 stop bounds. With `s=x/(17HR)`, `t=5R/(mHx)` we have `st=5/(17mH²)≤5/68`. Since `(½−s)(½−t)≥0`, `s+t≤11/17`, and
(1) reads `5eT²=17mHxR(1−s−t)`. So `5eT²≥6mHxR` holds. `eC≤85HR` holds in both β cases (β=1 uses `x≤17HR/2`). A≠0 by
sign. `|eA|≤12mHx`, using `80R≤8mHx` for β=5. This gives `6u≤425T²` and `R≤10T²`. `mH≤(5/6)T²(αmx/R+85βR/x)≤3837.5T⁴≤4000T⁴`. ✔

§3 long walks. The recurrences and the strict inequality `x_j<10R_j/(mH)` hold because Y number j+1 occurs from state j,
and `17mH²/5−3≥5mH²/2` holds as soon as `mH²≥10/3`. `x_k≥5^{−k}` holds by integrality of the scaled x. Together these
give (4), `m^{k+1}H^{2k+1}<10·2^kB`. The square interval uses `1≤e≤K`. Then `w=(UH)²−⌊20N/m⌋−1` is the correct
integer ceiling (`(pa−qb)²≤w` because the upper end is strict), and `w−s²<20K/m≤340H²+80`. ✔ The test depends only on
(m,H,L) and `pq=5`, so it covers both orientations. ✔

Complexity (§3, "all-depth algorithm"): sound as stated. Short walks cost `exp(O(k))`, and reverse iterates have
`O(k²)` bit length. In long walks, (4) gives `m,H≤exp(O(L/k))`, the divisors of K are enumerable, and `pa,qb` are
recovered from the sum and the difference. With `k≍√L` the total is `exp(O(√L))`. Every hit has `m,H,e≤exp(O(√L))`:
short walks give `e≤12mHx`, and long walks give `e≤K`. ✔ No abc or Subspace input is used. ✔

Positive control (§2). Checked by hand and by script: `m=4,H=7,e=31,β=1,x=22,R=123`, giving `a,b=22,2923`, `mab=257224=17·123²+31`,
`a+b=31·95` and `K=3348=31·108`. The walk is Y `(110,1,5)` then X `(9,1,5)`, which stops. At the stop `C=5`, `A=−32` and `u=180`.
(3) recovers `e=31` and the H formula recovers 7. This is the **unique** T=5 stop in the engine (instrumented dump).
Exact reversal with last move X returns `R0=123`. ✔

## 2. Engines: code audit and integer arithmetic

`z99_pwalk_short.cpp` is a correct superset implementation of §2.
* The u loop has step `4·scale` with `6u≤425T²`. Forcing `j | u/(4·scale)` makes 5|C when T>1. `j=dx` with 17∤j enumerates every
  factorization `u=m·x·C`. R is restricted to divisors of `|num/(17α)|`, after skipping `num=0` (A≠0).
* Sieve range: `u/4≤17.7T²` and `P=|AR|≤max(203.3/17, 363.3/85)T²≈11.96T²` over the whole u range (≤10T² at true stops).
  Both fit inside `18T²+2` cells. Every composite ≤1.76·10⁸ has least prime ≤13,258, which fits uint16. The `spf`
  construction and divisor generation are standard and correct. Measured peak RSS was 347 MB.
* Overflow: `q≤250.8T⁴+42500T⁴≈4.08·10¹⁸<9.22·10¹⁸` (i≥1; i=0 trivial). `mH·x` and `eC` are formed in int128, at most
  about 10³⁶. `17mH²+16<7·10³⁵`. In the reverse loop `17HY`, `mHX` are int128 with `|X|,|Y|<17⁵`. Negative C++ remainders
  do not affect the `==0` and `%17==0` tests. The run was compiled with UBSan (`-fno-sanitize-recover`) and was clean.
* Reverse order: lastX=1 undoes `(YX)^i`, lastX=0 undoes `(YX)^{i−1}Y`. Relative to the exact rational reversal each
  inverse Y multiplies by 25, a 17-unit. I checked this by exact `Fraction` reversal of all 1,974 stops (3,948 paths):
  there were **0 mismatches** between the engine's mod-17⁵ value and `25^i·R0 mod 17⁵`. Per T, the v17≥1 counts equal
  the engine's `mod17` column (0,0,2,19,64,165). ✔

`z99_pwalk_long.c` is a correct implementation of §3 with k=5.
* `cap=320B−1` and `bound=⌊((320B−1)/h¹¹)^{1/6}⌋` give exactly `m⁶h¹¹<320B`. `bound` is monotone in h, so the
  `bound<4` break is safe.
* `s2=289h²B²=(UH)²` and `target=340B²=20N`. `tmp=s2−⌊20N/m⌋−1=w`, and survivors are those with `rem≤340h²+80`
  (conservative). `289h²` and `340h²+80` fit in 64 bits under `h<10⁶`. The observed `h_max≈1.4·10⁴` and `m_max≈1.6·10⁸`
  (L=39) are inside the asserts. ✔

## 3. Replays (repo limits: `ulimit -v`, `timeout`, ≤2 concurrent processes)

| run | result |
|---|---|
| author's exact §4 command (g++/gcc with UBSan), `pws99 5` | 54 s, RSS 347 MB, `diff` against `short.txt`: **identical** |
| author's `pwl99 17 39` | 23 s, `diff` against `long.txt`: **identical**; pairs total 186,059,853 = §4 figure |
| independent long check (Python/gmpy2, own `iroot` bound with exactness assert, **exact K** interval `m s²≥mS²−20(N+K)`, `m s²<mS²−20N`) L=17..39 | pair counts identical at every L, **0 survivors** |
| instrumented short engine (only a `printf` added at each stop) | 1,974 stops (0/1/23/136/604/1210) |
| independent brute-force stop enumeration in C over `(β,m,x,C,R)`, no A-pruning, **loosened** bounds `u≤150T²`, `R≤30T²`, T∈{1,5,25} | exactly the same 24 stops (`diff` empty). The proven bounds `6u≤425T²` and `R≤10T²` are thus confirmed empirically there |
| exact `Fraction` reversal of all 3,948 reverse paths | every path is a legitimate forward walk (strict tests replayed), max `v17(R0)=2`, no `R0` is a power of 17 |
| relaxed positive controls: an independent C generator (B odd ≤2·10⁷, m≤100, H≤12, e∣K, integer discriminant) gave 51 conic points and **16 genuine relaxed P solutions** | walks with i=1,2,3,4,5 Y moves (1,8,4,1,1 cases): every stop is present in the engine's stop list, and (1), C>0, A∈ℤ, 5∣C, 17∤x and all §2 stop bounds hold at every step. The single ≥6-Y walk satisfies (4) and is flagged by the long engine's square criterion |

## 4. Remarks and optional fixes (none blocking)

1. §2, "Thus A is nonzero": add "(for D=4 both terms are positive)". This is trivial, but only the D=−4 case is written.
2. §2 step 3, "multiplying **both** coordinates by 5 at each inverse Y": correct for the unscaled formula
   `(X, mHX/5−Y)`. Relative to the exact scaled triple the factor is 25. Either way it is a 17-unit, so a clause would avoid
   a reader's double-take.
3. §0 "independent check pending" → cite this review and the second reviewer's report when they are merged.
4. **Reviewer cross-check, offered as information and not as a requested claim change.** By exact reversal, the short-walk part
   (i≤5) already excludes every depth L≥1, since max `v17(R0)=2` and no reconstructed `R0` equals any `17^(L−1)`. The
   exact-K long test at L=1..16 has a single interval survivor (L=2, m=4, H=1). Exact enumeration of `e|84` kills it, because
   `(UH)²−20(N+e)/m` is a nonsquare for every divisor. So the descent alone re-derives P avoidance through depth 16 without
   z78's e ceiling or the z79 four-index cover. If the author wants a self-contained "P through 39 by descent" statement, the
   engines need only lift `first≥17`, use exact reversal or a check for L<6, and handle the L=2 interval survivor
   exactly. My scripts here are reviewer-side and single-run, so I give this as EVIDENCE only.
5. Scope wording in §0, F1–F4 and the STATUS delta is accurate: P test only, the specified endpoint, not the cylinder
   (`R17_PUSH` §2), Q inherited, 40…ceiling open, no ES consequence. The triage (RECORD, internal finite covering test)
   is appropriate. Nothing here is a claimed proof of ES.

Resource note: at most 2 compute processes at any time, `ulimit -v ≤ 2·10⁶` KB, `timeout ≤ 1800 s`. My reviewer scripts
(`alg.py`, `long_check.py`, `brute.c`, `gen.c`, `relaxed2.py`, `reverse.py`) were run under `/tmp/rv_descent/rv`
and are not committed, per the brief. Their logic is described above in enough detail to re-create them. No
provider/auth/quota error occurred.

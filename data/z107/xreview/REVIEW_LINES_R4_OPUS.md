# Cross-lab hostile review R4 (Claude Opus): z107 `notes/z107/LINES.md` §8 and fixes, c67fd6fe3..97fa35016

**Reviewer:** Claude Opus 5.5.

**Assigned diff:** `git diff c67fd6fe3 97fa35016`. It covers:
* §0;
* the fixes from R2 (`74f089fa1:REVIEW_LINES_R2_OPUS.md`) and R3 (`REVIEW_LINES_R3_OPUS.md`);
* the new §8;
* `scripts/z107_lines_neighbor.py`.

**Limits:** STOP was absent at the start and at the end. I ran only throwaway exact checks (§4) and originated nothing.

## 0. Verdict

**§8: ACCEPT as single-prime EVIDENCE with correct elementary algebra.** The two selectors work as stated.

**No mathematical error. No unearned coverage. No silent payment by assumption.**
* Both selectors are canonical functions of the seed (p,k,n), i.e. of p alone.
* The script imports no solution enumerator.
* The payment conditions are tested, not assumed.
* §0 claims nothing beyond "a paid 5-neighbor at 2521 without using a solution as input".

**One required data/code fix (D1):** the §8 replay has no committed output to diff against (see §3).

**Prior fixes: all applied.**

| item | status |
|---|---|
| R2 S1 (§4 "whole initial row" → "whole k=39 (resp. k=47) row") | applied |
| R2 optional (replay checks small-k squarefree equality at 5569 k=47 e≥12 and 577 k=47 e=12) | applied |
| R3 P1 (the (3) coordinate renamed `I`; `J` reserved for the index) | applied in (3), §4 and §7 |
| R3 P2 (§0 Result clause for §7; quadratic ideal/unit facts in Label) | applied |
| R3 P3 (meaning of "summable": Σ1/φ(A) over listed classes converges) | applied |
| R3 P4 (finite attack does not concern parallel exits) | applied |
| R3 P5 (swap realizes each u=1 exit "by some §3 seed (the order can depend on the exit)") | applied |

The Review line records the R2 and R3 reviews, and "§8 none".

## 1. §8 first selector (neighbor flip), re-derived

* **Seed.** With e=1 the §3 condition `n²≡−m (k)` with `m=(p+k)/4` is equivalent to `4n²≡−p (k)`. Least k and least n≤k/2 are canonical.
  * `A=(p+4n²)/k=4N(R)−1`.
  * `gcd(n,A)=1`, since a common prime would divide p and n<p.
* **Flip.** Take the smallest unitary factorization `A=dj`, and `z` by CRT. Then `z²≡n² (A)` and `K=(p+4z²)/A` is an integer.
  * `⟨T,W⟩=2⟨R,W⟩=−2n`, since W has trace 0. So `⟨T,W′⟩=−2n+2(n−z)=−2z`.
  * `N(W′)=k−4(n²−z²)/A=K`, using `N(W)=k`.
  * `T×W′=T×W`, so `[R,R+W′]=[R,S]` and the commutator norm is unchanged (= p).
  * `R+W′` has trace one and integral norm `N(R)+K−2z`. So `ℤ⟨1,R,R+W′,R(R+W′)⟩` is an order of reduced discriminant p, i.e. maximal.
* **Neighbor.**
  * `RT=(T−A)/2`, so the new fractional parts are multiples of `(n−z)T/A`.
  * `j|n−z`, while `2(n−z)≡4n` is a unit mod d. So the denominator is exactly d.
  * The cokernel is cyclic of order d. Equal discriminants give the reverse index. ✔
* **Reduction.** For `T′=T+2cW′`, `N(T′)K−⟨T′,W′⟩²=AK−4z²=p` is invariant. So `B=(p+4u²)/K` with `u=z−cK` least in magnitude. ✔
* **The test `4u|B+1`.** O′ is the e=1 §3 seed `(K,u)`; note `K≡3 (4)` since `AK≡1 (4)`. Its new trace-one base has `a′=(B+1)/4=(m′+u²)/K`.
  * The L=1 line exit with the orientation `u≡n′` needs `m′=uv` with `v≡−u (K)`.
  * Since `m′=a′K−u²`, this holds **iff** `u|a′`, i.e. `4u|B+1`.
  * So the test is a genuine exit criterion for one orientation in O′, not decrease alone, as the note says.
* **2521.**
  * Seed: `(k,n,A)=(11,4,235)` (k=3 and k=7 admit no root).
  * Flip: `d=5`, `j=47`, `z=51`, `K=55`, `u=−4`, `B=47`, with `48/16=3`.
  * `P=R+W′` and `Q=R−2W′` have norms 12 and 483, `⟨2P−1,2Q−1⟩=−1`, and `4ab−a−b=22689=9p`, so the index is 9 = F² with F=3.
  * `3|12` and `3|483`, so `u=4`, `v=161`, and `pF+u+v=7728=4·3·4·161`.
  * Triple `(644,30252,1217643)`: exact sum 4/2521. ✔
  * **This is a parallel (line) exit in O′, with separation 3.** That is consistent with §7, where no nonparallel exit exists at 2521. Suggest saying "parallel" explicitly (O1).
* **66529 and 200041.** I verified that A drops (3515→1303 and 18187→13079) and that the payment remainders are 1304 and 13080, both nonzero. "Descent does not force payment" is accurate.

## 2. §8 second selector (canonical quotient), re-derived

* **Definitions.** `h=(A+1)/4`, `t=⌈h/n⌉` and `D=1+4(nt−h)`, so `D∈[1,4n−3]` and `A+D=4nt`.
* **If `D|t`.**
  * `A=D(4nF−1)`.
  * `p=kA−4n²`, so `p+kD=4n(FK−n)=4nv`, and `v>0`.
  * `pF+n+v=4nFv`, so `(nv,pnF,pvF)` pays exactly. The script checks this with fractions.
* **Minimality.** A transfer keeping n, multiplying k by d with `d|A` and `A/d≡−1 (4n)`, forces `d≡−A≡D (4n)`. D is the least positive such residue.
* **Residual B2.** `D|t ⇒ D|A`. Conversely `D|A ⇒ D|4nt`, `gcd(D,n)|gcd(A,n)=1` and D is odd, so `D|t`.
  * So the selector is just the divisibility test `D|A` on the seed: a fixed-residue criterion of B2 type (FRONTIER §3 B2 sense, "ends at B2").
  * The note says this and does not propose neighbor supply or connectivity.
* **Values.** It pays at 2521 (K=55, F=3, same triple) and at 66529 (K=95, F=22, triple (16656, 11709104, 3047294316)). It misses at 200041 (t=2274, D=5∤2274). All verified by the replay.

**Coverage audit.**
* Both 2521 and 66529 are b=1 zeros. That neither selector pays at 200041 is reported.
* No statement extrapolates beyond these three primes.
* The second selector is explicitly identified as a B2-type residual test, so it is not new coverage.

## 3. Data, code and scope

* **D1 (required, small).** Unlike the other replays (R1 F3 convention), §8's replay command has no committed output and no `diff`. Add `data/z107/lines/neighbor.txt`, the current stdout (8 lines, reproduced below), and replay with `| diff -u data/z107/lines/neighbor.txt -`.
* The script uses only `gcd`, `isqrt` and `Fraction`. It takes `seed(p)` (least k, then least n), the smallest unitary divisor, the CRT `z` and the least residue `u`. It does not import `z107_lines.py`'s enumerators. ✔
* **§0.**
  * The Result and Label lines do not mention §8. That is appropriate for EVIDENCE.
  * The Scope sentence "§8 constructs a paid 5-neighbor at 2521 without using a solution as input" is accurate.
  * Optionally add "EVIDENCE (single prime)" to that sentence.
* **Old replays.** `seed.txt` (with `data/z58/screens` present), `turn.txt` and `level.txt` all replay byte-identically at 97fa35016.

Output reproduced at 97fa35016:
```
seed 2521 11 4 235 ceiling 15 5
  paid 55 3 4 161 (644, 30252, 1217643)
  flip 5 51 55 4 47 payment remainder 0
seed 66529 19 8 3515 ceiling 110 5
  paid 95 22 8 2082 (16656, 11709104, 3047294316)
  flip 5 -1398 2243 845 1303 payment remainder 1304
seed 200041 11 2 18187 ceiling 2274 5
  flip 13 8396 15515 7119 13079 payment remainder 13080
```

## 4. Independent checks (throwaway, not committed)

**Explicit quaternion algebra at 2521** (i²=−235, j²=−2521, seed e=1, k=11, n=4; exact rationals):
* `N(W′)=55` and `⟨T,W′⟩=−102`.
* `N(R+W′)=12`.
* `N([R,R+W′])=2521`.
* The O′ basis expressed in O has determinant 1 and denominators {1,5}.
* `[O+O′:O]=5`.
* P and Q have norms 12 and 483 and are orthogonal. The suborder `⟨P,Q⟩` has index 9 in O′, with integral coordinates.

**Fractions:** the 2521 triple sums to 4/2521.

**Replay:** the §8 script output matches every number in §8. The `seed`, `turn` and `level` replays are identical.

## 5. Optional

* **O1.** In §8, call the 2521 payment a **parallel** exit (L=1 line, separation 3) in the neighbor O′. This ties it to §7's statement that 2521 has no nonparallel exit.
* **O2.** Say explicitly that `4u|B+1` tests one orientation of the L=1 line in O′ (the `u≡n′` choice), not all exits of O′.
* **O3.** Cite where B2 is defined (FRONTIER §3).

No provider, auth or quota error occurred.

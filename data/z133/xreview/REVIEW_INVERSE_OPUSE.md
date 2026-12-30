# Hostile cross-lab review E: z133 INVERSE §§8–10 (Opus, of Astra work)

Pin: `e2d8fbce1` (`notes/z133/INVERSE.md`). Diff reviewed: `3616e78e8..e2d8fbce1`. The only file changed is the note: +54 lines, i.e. the §0 "Extension (§8…)" paragraph and §§8–10. No scripts or data were added.
Reviewer: Claude Opus (cross-lab; the author is Astra). Hostile, internal, unrefereed.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES and no major flaw. §8 is correct as an elementary theorem. §9 is correct relative to Dirichlet GRH. §10 is correct conditional on Schinzel H. The fixes concern form, links and one missing hypothesis. **Triage: NULL** (agree). STATUS delta: none (agree).

## 1. Coverage

**Hand-checked line by line:**
* §8, all of it:
  * the definitions against ISLAND §1 (lift `k | T+4Fu²`, `u=az`, `x=Fav`, debt z);
  * directness and `k_y≡3 mod 4`;
  * the Type II argument in all three placements of Q, including the reduction to `G_y z²=F y²V²` and `G_y=F y²A²z²` and the squarefree/valuation step;
  * the three Type I identities `WLK=4D²z²+CW`, including `t≡3 mod 4 ⇒ j≥1`, the integrality of `l` and `lK=4Fa²z²+n²`;
  * `K−n²>nQ/6`, both lines of (17), the separation of `J/z²` and the separation of n;
  * the "longer range" case, including `m=11`.
* §9:
  * the reciprocity `(−m/q)=(q/m)`;
  * the nonprincipality of the twisted characters;
  * the six-residue table (all 10 classes of `r mod 10`);
  * the exception and multiplicity count (`O(log m/log U)`) and the bound on distinct arrivals;
  * the composite `q=3^{2a}` variant, including the negated table for `q≡−1 mod 10`.
* §10:
  * the CRT step `B≡(19−y²)/10 ⇒ m≡−y² mod y_i ⇒ y_i | G_{y_{i+1}}`;
  * the B=1 centre values and the large-negative later centres;
  * admissibility (leading coefficients only have primes ≤5; the new primes are disjoint from the §7 table);
  * the applicability of §8, including why `U≥5` is needed;
  * the chain length count (j−1 Type II moves plus the final Type I move).
* §6 identity reused by §8: `(114Q+1)/5=6B²−19`.

**Not checked:**
* §§1–7 as a whole. They predate the diff; only the pieces that §§8–10 consume were checked.
* The constants in the GRH smooth explicit formula (standard).
* The §7 Schinzel admissibility table (pre-existing).
* Priority.
* Any instance actually satisfying (15) on the §6/§10 locus. That needs `m ≳ 3.8·10⁷U⁶`, `p ~ 10²⁹`, together with the full prime list, so it was out of scope.

## 2. Mathematical audit

### §8 (PROVED elementary): correct

* **Type II.** `Q∤G_y` since `G_y<m/10<Q`. With `Q|F`, `V+Az²≤D(1+z²)<k_y`, where `D=x_y/Q=6G_y`. Otherwise `h<mU²/9<Q`. From `5k_y≡1 mod Q` we get `h≡5V` (when `Q|A`) and `h≡5Az²` (when `Q|V`). Both right-hand sides are `≤5DU²<3mU²<Q`, so the congruences are equalities.
  * The first equality gives `a′z²=6Vy²`, hence `G_y z²=F y² V²`. For `ℓ^e‖y` we have `v_ℓ(G_y)≤1`: m is squarefree and `ℓ∤20`, so `ℓ‖m+y²` if `ℓ|m`, and otherwise `ℓ∤G_y`. This forces `y|z`.
  * The second equality gives `y²|G_y`, which is impossible.
  * Verified.
* **Type I rigidity.** I re-derived all three identities.
  * `Q|V`: `(W,L,C)=(F(V/Q)²,t,1)`.
  * `Q|F`: `n+jK=4fA²z²`, so `C=−n`.
  * `Q|A`: `l=(j+5n)/Q=20Fa²z²−jn` and `lK=4Fa²z²+n²`, so `C=n²`.

  Since `C≤n²` in every case, we get `WL(K−n²)≤4D²z²`. Then `QJ=(5K−1)WL` gives (17) exactly. The bound `|5C−L|W≤6n²WL` holds, and `(6m+n)²/20=9m²/5+.6mn+n²/20` gives `≤2mn`.

  Two distinct values `J_i/z_i²` differ by at least `1/(z₁²z₂²)≥1/U⁴`. The proven gap is `24mU²/Q≤24/(10⁵U⁴)`. Then `(n₁−n₂)(12m+n₁+n₂)/20≥.6m`, against `648U²m²/Q`. Verified.
* **Longer range.** `Q>30n` holds via `10m²>180m`. The contradiction comes from `J/z²≥n/z²>6`, where z<y and `n=6y²`, against `J/z²<.864`. Verified. The case `m=11` also holds: `K−n²≥13068−2916>576`.
* **Numerical replay** (§4 below), using a script that brute-forces every lift with debt at most the bound, over all factorizations `x=Fav`:
  * Under (15): 4 random instances, all with Q prime, p prime, `p mod 840` allowed, m squarefree with all factors ≡1 mod 5, and `m≡11 mod 20`:
    * `m=1171,U=13`;
    * `m=3191,U=17`;
    * `m=11·31·71=24211,U=23` (composite, squarefree);
    * `m=10111,U=7`.

    In every instance: no exception at any listed y, and **zero** levels `n≤6U²` support a Type I lift of debt ≤U.
  * Under `Q≥10m²` with `y²<m`: 18 primes `m=11…811`, and 2 more instances at `m≈10⁴` (20 values of y each). Every y had minimum y.
  * Falsification probe **outside** the hypotheses (440 instances with small Q):
    * 1 genuine exception: `m=491, Q=10711, y=7`, a Type I lift of debt 6 with F=Q.
    * Instances with ≥2 Type I levels, e.g. `m=271, Q=331, p=107641`, with levels `n=54,754,834`.
    * **No Type II exception in any instance.**

  So the size hypothesis is needed for the Type I half, and the Type II half looks robust.

### §9 (rel. Dirichlet GRH): correct

`m≡3 mod 4` gives `(−m/q)=(q/m)`. The character `(·/m)·ψ`, for ψ a character mod 10, is nonprincipal since `(m,10)=1` and m>1. The smooth GRH error is `O(√U log(mU))`, which is `o(U)` once `U≥log³m` (`(log m)^{2+ε}` would already suffice).

The six-residue table is complete:

| `r mod 10` | candidate | lands in |
|---|---|---|
| 3, 7 | `r` | 3, 7 |
| 2, 6 | `r+q` | 3, 7 |
| 1, 5 | `r+2q` | 3, 7 |
| 8, 4 | `q−r` | 3, 7 |
| 9, 5 | `2q−r` | 3, 7 |
| 0, 6 | `3q−r` | 3, 7 |

For the exception budget: the q mapping to a fixed z divide `m+z²<2m` and are `>U/4`, so there are `O(log m/log U)` of them. This gives `≫U/log m` distinct arrivals.

Replay: at `m=10391` the move is `93→67`, and at `m=10531` it is `93→3`. In both cases `3q | 6QG_z` and both endpoints are true minima.

Substantive remark: the move itself is bookkeeping, since `q|m+z²` is all that is used. All of the content is in §8. Every arrival has minimum at least 3, so §9 can never pay. The note says so ("None of these strict moves forces the terminal divisor"), and that is adequate.

### §10 (CONDITIONAL on Schinzel H): correct

* B=1 values: `Q=−11/19`, `m=−9`, `p=115/19`, `B=1`, `R=−1/38`, `T=−26`, `U=−14/19`. The cubics `aP+19b` take the values `115,134,153,172,191,210,249,364,479`. All are nonzero, so a Dirichlet choice of `y_{j−1}≡3 mod 10` avoiding their primes works.
* Later centres are large negative integers, which avoid the finitely many roots.
* Since `Q≍m²/380`, (15) holds eventually for fixed `U=max(5,y₁)`. With `n=114≤6U²` the rigidity removes the exception.
* m is prime on this supply, so it is squarefree.
* The final credit `3QB` contains 3.
* The disclaimer "completion does not depend on the chain" is accurate and important.

### Non-implications and edge cases

The scope statements in §§9–10 are adequate:
* §9 is at one supplied split;
* the primality of Q and the squarefree support are inputs;
* §10 is a programmed family.

What is not stated, and should be: no example in the note satisfies (15). On the §6 locus this needs `m≳3.8·10⁷U⁶`. The note exhibits no instance where an exception actually occurs under (15), so "at most one" is not shown sharp; my probe found one only outside (15).

There is a genuine positive point. Compared with ISLAND §1, whose (2) needs `m⁵U⁴≤py²/10⁴`, i.e. `m≲p^{1/5}`, §8 reaches `m≲√p/U³`, and `m≲p^{1/3}` without exception, for splits with **prime** cofactor Q. The note does not state this comparison. It would be worth one sentence (priority not checked).

## 3. Required fixes (by location)

1. **§4 and §9, `[SKEW §…](SKEW.md)`.** These links are dangling at `e2d8fbce1`: `notes/z133/SKEW.md` exists only on `side-agent/z133-skew` (`de7a7cce0`). Pin that commit or the post-merge path. Neither use is load-bearing:
   * §4 makes a comparison only.
   * §9's "cf." is for the smooth GRH estimate. Better, state that estimate self-contained in one line, as SKEW §3 does.
2. **§8, "In particular at the §6 split … no exception".** The Type II half needs m squarefree, which §6 does not assume. Add "with m squarefree (e.g. the §7/§10 supply, where m is prime)".
3. **§0 Label line.** It still lists only §§1–7. Fold in "§8 PROVED elementary; §9 PROVED rel. Dirichlet GRH (Lean-checked per z84 `LIT_SCOUT.md` §2; unrefereed; deduction not formalised); §10 CONDITIONAL on Schinzel H (plus CRT, Dirichlet)". Use that wording in §0's Extension paragraph as well; "LIT_SCOUT" there has no section pointer.

## 4. Recommended (not required)

* **§8 Type I rigidity.** Make two steps explicit, one clause each:
  * "C≤n² in all three cases, so `WL(K−n²)≤4D²z²`";
  * "distinct values of `J/z²` with `z≤U` differ by ≥`1/U⁴`".
* **§8.** Define `D:=x_y/Q=6G_y` in the Type II paragraph. D is otherwise inherited from (8) with `n=6y²`.
* **§0 Extension, "A Type I payment in the range at another level".** Replace with "any Type I lift of debt ≤U at a level `n≤6U²` with `n≠6y²` for every listed y".
* **§9.** Add one sentence:
  * no instance on the §6 locus satisfying (15) is exhibited;
  * an exception under (15) is not exhibited either;
  * outside (15) exceptions do occur (e.g. `m=491, Q=10711, y=7`).
* **Screen table F1–F4.** It was not revisited for §§8–10. One line suffices, e.g. "F1–F4 unchanged for §§8–10: residual branch only, prime-level rigidity, no restricted family claim".

## 5. Replay script (scratch, `mktemp -d`, ~1–25 s, <200 MB, one process)

`uv run --offline --no-project --with sympy python chk.py {main|long|stress2|stress3|sec9}`.

The core is `lifts_min(p,k,x,zmax)`. It loops over all `F | x`, `a | x/F`, `v=x/(Fa)` and `z≤zmax`, testing II (`k | v+az²`) and I (`k | 1+4Fa²z²`). The function `check` asserts `5p+1=6Qm`, the prime and class conditions, and `4x_y−p=k_y`. It returns the exceptions among the listed y and the Type I-supported levels `n≤6U²`.

The instances are found by stepping Q≡11 mod 20 from the threshold until Q and `p=(6Qm−1)/5` are prime and `p mod 840∈{1,121,361}`.

Outputs are as quoted in §2:
* main: `Q=565219333973431`, `p=794246208099465241` (m=1171), …;
* m=24211: `Q=358409690858009191`.

# REVIEW_SHELTER_OPUSP — hostile cross-lab review of SHELTER §11 (Height loss without BP)

Reviewer: Claude Opus (Pi side agent z136-rshelterp). Author lane: Astra. Object: `notes/z136/SHELTER.md` §11 at `1e807a840`
(the only change of that commit), plus §0 "Supplement §11" and the proposed FRONTIER sentence quoted by the director.
§10 assumed as previously reviewed (N, O). No BP input is used in §11, and none is assumed here.

**Verdict: ACCEPT-WITH-FIXES** (wording/scope only; no mathematical gap found). Triage BARRIER-SCOPED is right; no STATUS delta.
Label "PROVED (elementary divisor bounds and Mertens)" is right for the theorem. For the last paragraph it is PROVED rel. Dirichlet GRH (via §10).
No claimed proof of ES; nothing to escalate.

## 1. Line-by-line check of the deductions

**Setup.** Faces S, X, Y: `N=(R+1)/4, (R+p)/4, (pR+1)/4`, `Z=pN, pN, N` (matches §5's budgets). All N are integers since `R≡3 (4)`, `p≡1 (4)`.
`gcd(N,R)=1` on every face, and `gcd(p,R)=1` (`R≤2T≤p`, and `R≠p` by the classes mod 4). So Z, and every m|N, are units mod R.
`p∤N` on every face (`N<p` on S and X; `N≡1/4 (p)` on Y). Checked by hand.

**Divisor test.** `4N≡1, p, 1 (mod R)` on S, X, Y. Then `D=N/m≡c/(4m)` mod R and `w=D^e v≡v(c/4m)^e`. Hence `w≡−1` gives
`R | num(1+v(c/4m)^e)`. The quantity is a positive rational whose denominator is a unit mod R, so the step is valid.
Size: `num ≤ 2·B(v)·(4p²)^{|e|}·p^{|e|} = p^{O(1+E+F)}`. Correct.

**Bound (5).** I recomputed it.
* There are `k=ω(pm)≪log p/log log p` primes. For primes `>√log p`, `Σ|f_l| ≤ F log p/((1/2)log log p)`.
  Signed weak compositions give at most `2^k·2^{M+k}`.
* For primes `≤√log p`, the count is `(O(F log p))^{π(√log p)} = exp(O(√log p))` when `F≤L²`. This is `o(log p/L)`.
* The divisor bound for an integer `≤p^{C(1+E+F)}` is `exp(O((1+E+F)log p/log log p))`, using monotonicity of `log x/log log x`.
* The factor `2E+1` for e is harmless. D is recovered as N/m, and N is determined by R (and p).

So (5) is right. On Y: c=1 and `rad B(v)|m`, so the dividend is p-free. The condition `m | (pR+1)/4` puts p in at most one class mod 4m,
giving `≤2P/(4m)+1` choices. Correct, and primality of p is not needed for the upper bound.

**Fixed-A allocation (the key step).** I checked:
* The weighted cost is `Σ_q |v_q(w)| log q ≤ log B(w) ≤ A log p`.
* Mass at allocation `|t|>4A/δ` is `<(δ/4)log p ≤ (1/2)log N` (with `log N≥(δ/2)log p`; S is the binding case, `N>p^δ/4`).
* The surviving values of t number at most `8A/δ+1`. So `ρ=(δ/4)/(8A/δ+1)` works.
* Allocations of one prime are same-sign floor/ceil parts. Removing all j copies with value t gives `|v_q(w)−jt| ≤ |v_q(w)|`, so `B(v)≤B(w)` (F=A).
* A nonzero residual comes from a copy with allocation ≠ t, and that copy stays in m. So `rad B(v)|pm` (resp. m).
* The t=0 group is also fine (e=0, v=w).
* Primes of w outside N can only be p (S, X), or do not exist (Y).

Sums:
* S: `Σ_{m≤Tp^{−ρ}} p^{o(1)} ≤ T^{1−ρ/4}`, using T≤p.
* X: `p^{1−ρ+o(1)} ≤ T^{1−η}` when `T≥p^{1−η}` and `η=ρ/4`, since `(1−ρ/4)²>1−ρ`.
* Y: `P^{o(1)}(P log P+PT P^{−ρ})` is `≪(P/log P)T^{1−ρ/4}`, since `T≥P^δ` and `T^{ρ/4}≤P^{ρ−o(1)}`.

All correct. "Decreasing ρ below δ" is unnecessary but harmless.

**Growing A.** `α=(A/L)^{1/4}=o(1)`, and `α≥L^{−1/4}`, so `α log p/log log p→∞`.
* Smooth labels: sum over prime powers `q^j≤p³`, `q≤p^α`, with one class mod `4q^j` (q≠p) on each face. This gives
  `T·O(α log p)+O(p^α log p)`. Dividing by `(δ/2)log p` leaves `O(αT/δ)+O(p^α)=o(T)`, uniformly in `T≥p^δ`.
* On X with α enlarged, `p^α≤max(p^{α₀},(p/T)²)` is still `o(T)` when `T=p^{1−o(1)}`.
* Exponent of (5): `(1+A/α+A)/L ≤ 3α₀³ ≤ 3α₀²·α = o(α)`. The note justifies only the `A/α` term ("A/(α²L)→0"). The `1/L` and `A/L` terms
  also need `1/L ≤ α₀⁴ = o(α)`. True, but unstated (fix 3).
* S: `Tp^{−α+o(α)}=o(T)`.
* X: I checked by hand that `p^{1−α+o(α)}=o(T)` in both regimes, `p^{α}=p^{α₀}` and `p^α=(p/T)²`. Write `K=p/T`:
  * if `K²≥p^{α₀}`, then `K→∞` and `K·K^{−2+o(1)}→0`;
  * otherwise `K·p^{−α₀(1−o(1))}≤p^{−α₀/2+o(α₀)}→0`.

  So the enlargement is exactly what makes X work, and the hypothesis `T=p^{1−o(1)}` is exactly what keeps α=o(1).
* Y: `P^{o(α)}(P log P+PT P^{−α})=o(PT/log P)`, which needs `α log P−log log P→∞`. This is the stated "dominates" property.
* Smooth pairs on Y: per-p bound times π(2P). Fine.
* The word with a single large prime: `D=q` (one copy, even if `q^a∥N` with a≥2, in which case q stays in m), `|e|≤A/α`, `F≤A`. Correct.

**Final paragraph.** Removing `o(T)` labels from §10's `1/8+o_δ(1)` set keeps `1/8+o(1)` at `T=p^{1−o(1)}`. This is correct, but the label
there is "rel. Dirichlet GRH" for the generation part. The no-word part is unconditional. Correctly scoped: not extended to Y at a
prescribed p, and no exclusion of rare paying labels.

## 2. Replay (independent, small)
Scratch dir `mktemp -d`, uv + sympy, `ulimit -v 2e6`, under 45 s, one process. `p=10009`, `A=1`, `δ=0.5`. Dyads:
* S at T=300: 1 label, 2 words.
* X at T=2500: 5 labels, 10 words.
* Y at T=300: 6 labels, 16 words.

Words were enumerated exhaustively (reduced u/v, `uv≤p`, `rad(uv)|Z`, `R|u+v`). For every hit and **every** allocation group, not only the
best one, I verified:
* `D|N`;
* `B(v)≤B(w)`;
* `rad B(v)|pm` (resp. m);
* `R | num(1+v(c/4m)^e)`;
* that the mass at `|t|≤4A/δ` is at least half of log N.

There were 0 failures. This tests the algebra of the reduction and allocation only, not the asymptotics (which are hand-checked above).

## 3. Required fixes (by location)
1. **§11 "Eliminating a whole group", first paragraph.** "for the proof use just the integer exponent `e=v_q(w)`" contradicts
   Fixed A, which uses the *allocated* integer, about `v_q(w)/a`. Only Growing A (D=q, one copy) uses `e=v_q(w)`. Reword it, e.g. "e is a
   common integer exponent assigned to the copies in D (the allocated value in Fixed A; `v_q(w)` in Growing A)". Delete the
   "rational slope if desired" aside or mark it as unused.
2. **§11 (5), "Here v costs no more than this".** This should say that the *number* of v is within (5).
3. **§11 Growing A, "(5) is p^{o(α)} since A/(α²L)→0".** Add that the `1` and `A` terms contribute `O(1/L+A/L)·log p`, which is also `o(α log p)`
   because `α≥L^{−1/4}` (uses A≥1).
4. **§11 last paragraph.** State the label explicitly. Generation is rel. Dirichlet GRH via §10, the exclusion is unconditional, and the
   proportion is exactly `1/8+o(1)`.
5. **§0 Supplement §11.**
   * "X at the full scale" means `T≥p^{1−η(A,δ)}` at fixed A, with η depending on A, but `T=p^{1−o(1)}` for growing A. Say so.
   * Replace "even much larger costs" with "costs `p^{A(p)}`, `1≤A(p)=o(log log p)` (S; X at `T=p^{1−o(1)}`; Y only on average over p)".
   * Update "review owed".
6. **Proposed FRONTIER sentence.** It is acceptable after these changes:
   * "full-scale X" → "X at `T≥p^{1−η(A,δ)}`" (fixed A) and "X at `T=p^{1−o(1)}`" (growing cost);
   * add the label "PROVED elementary (SHELTER §11)";
   * name the labels (`R≡3 (4)` in dyads `p^δ≤T≤p/2`, `p≡1 (4)` large);
   * define "supported" as `rad B(w)|Z`, no exponent cap;
   * add "does not exclude sparse paying labels".
   * Optionally note that it is the unconditional weakening of the BP-conditional `p^{o(1)}` statement in §10.

## 4. Coverage
* Checked: every step of §11 by hand (setup, divisor test, (5), allocation and ρ, the fixed-A sums on S, X and Y, the smooth-label
  Mertens bound, the α calibration including the X enlargement, the Y average, the final paragraph). Also §0 Supplement §11 and the
  FRONTIER sentence. Plus the small replay.
* Not checked: §§1–10 (assumed; §10 per N/O); BP; any numerics at asymptotic scale; effective constants.
* Assessment: the theorem is correct and modest. It is a power saving (not `p^{o(1)}`), proved by divisor counting after removing one
  large block of N.

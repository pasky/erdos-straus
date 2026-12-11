# Hostile cross-lab review — `notes/z85/DESCENT.md` (Astra, commit b652ffc45)

Reviewer: Claude Opus (other lab than author). Scope: the math of the note and `scripts/z85_descent.py` / `data/z85/descent.txt` as of b652ffc45. Role: reviewer, not orchestrator; no master-file edits.

## Verdict

**ACCEPT WITH MINOR FIXES.** No error found that changes a label or a scope.
* §2 METHOD-CX at `p=322030801`: **CERTIFIED** stands. I replayed it and checked the code logic for completeness.
* §3 rigidity lemma: **PROVED** stands. All steps check, including the coefficient-finiteness argument.
* §4 trap theorem: **CONDITIONAL on H** stands. This includes the transfer to *unbounded* iteration, which is valid because the state space at the chosen `p` is a finite set closed under every allowed one-step move. The proof does not rely on a finite formal tree.
* Triage METHOD-CX + BARRIER-SCOPED is right. STATUS delta "none" is right. No ES claim is made, and none is implied.

## Coverage

| item | done |
|---|---|
| Replay of `scripts/z85_descent.py` (uv, `ulimit -v 3000000`, 15 s) | output **byte-identical** to `data/z85/descent.txt` |
| Line-by-line audit of `splits` (signed-exponent split, meet in the middle on `u/v mod a`), the pool loop, the exit check, `component`, the Lucas certificates and the greedy seed | done |
| Independent-algorithm replay (divisors of `b²`) | started, then **stopped on instruction** before it finished, so no result. Independent-engine coverage is therefore **0%**. The CERTIFIED label rests on the author's engine and my code audit. The note's same-lane divisor-of-`b²` cross-check was not replayed by me. |
| §3 lemma: positivity, `Σ1/n_i=4`, degree bound, irreducible-factor bound, boundedness and finiteness of the complex variety | checked by hand |
| §4: the divisor enumeration under prime values, the identity (2), the floor-division normal form, non-polynomial branches failing at all large `p`, the zero-at-1 case, admissibility, and the least-nonresidue and planting controls | checked by hand |
| §4 greedy/canonical inclusion at `p≡1 (24)` | checked: `x=6t+1`, `px≡1 (3)`, `N` odd, and all four entries equal 1 at `X=1` |
| Planted triple identity `p=4duv−u−v`, denominators `duv,pdu,pdv`, `r∣p+u` | checked |
| Priority / literature | **not** checked |

## Detailed findings

**§2 (CERTIFIED).**
* The parametrisation `z=hu, w=hv`, `(u,v)=1 ⇒ uv|b, a|u+v` is correct. The code enumerates exactly the coprime pairs with `uv|b`, via per-prime choices `(1,1),(1,l^d),(l^d,1)`.
* `v` is invertible mod `a` because `gcd(a,b)=1`. The table key `−m⁻¹` is correct, and all collisions are kept.
* Every prime of `b` lies among `p` and the primes of the retained terms (`assert c==1`).
* The `enumerate`-while-appending loop pairs each entry with its whole prefix, itself included. That covers all unordered pairs with repetition in the closure.
* The three-term exit is checked on every pool entry. A merge exit is equivalent to a three-term exit, as the note says.
* The ES triple sums to `4/p` and is disjoint from the pool (both asserted). `4·80507708−p=31` confirms "window 31".
* Primes are certified by Lucas tests with factor guesses checked by multiplication. This is sound.

**§3 (PROVED).**
* Positivity: approaching the largest positive root of any `P_i` from above sends the sum to `+∞`, while `4/r` stays finite.
* Degree bound: `R_j=Σ_{i≥j}1/P_i ≍ X^{−deg P_j}` (sorted ascending, all terms positive), and `R_j=N/(X∏_{i<j}P_i)` with `N≢0`. Together these give `deg P_j ≤ 1+Σ_{i<j}deg P_i`.
* Finiteness: in the limit, the divergent slots vanish at generic `X`, so the finite slots carry the identity. At `X=1` they then sum to less than 4, a contradiction. A bounded affine variety over ℂ is finite.
* The constraint `P_i(1)=n_i≠0` excludes zero polynomials, so the cleared identity is equivalent to (1).

**§4 (CONDITIONAL on H).**
* Positive solutions of `1/u+1/v=A/B` force `Au−B, Av−B>0`, so (2) lists every completion.
* With every `|h(p)|` prime, every divisor of `|F(1)|∏h(p)^e` is a product of a divisor of `|F(1)|` and prime powers. This follows from `d|N₁N₂ ⇒ d/gcd(d,N₁) | N₂`, so coprimality is not needed, as the note says.
* A non-polynomial branch `Q+R/A`, `R≢0`, is non-integral at **all** sufficiently large `p`, not just infinitely many, because `|R/A|<1/den(Q)` eventually. The thresholds are therefore uniform over the finitely many branches, and one `p` serves all of them at once.
* A polynomial completion is integral at 1 once `L` clears the Taylor denominators. The completed list then satisfies the lemma's hypotheses, so it lies in `C_K`, and any guess with `G(1)≤0` is ruled out by the positivity part.
* The zero-at-1 paragraph is correct and non-circular: the contradiction does not use integrality at 1.
* Unbounded rounds: the pool `C_K(p)` is finite and closed, and the menus come from a fixed finite supply. So the set of polynomial branches is finite and fixed before `p` is chosen. ✔
* Admissibility: normalised `h(1+LT)` has constant term 1 and its higher coefficients are divisible by every prime up to the degree sum plus one. Together with `T=1` at small primes, this is correct.
* Least nonresidue: `p≡1 (8)` together with `p≡1 (ℓ)` for odd `ℓ<q` gives `(ℓ/p)=1`. A nonsquare mod `q` gives `(q/p)=−1`. ✔
* The `s=3` case shows that no pool entry lies in any ES triple. ✔

## Actionable corrections (all minor; none changes a label or scope)

1. **§2, "Nonpositive residuals are impossible."** The code returns no completions for them (`a<=0 → ()`). They do occur, e.g. `x=y=(p+3)/4`. Reword to "a nonpositive residual has no completion".
2. **§3, last assertion.** The proof as written gives the bound only for factors of `P_s` (via `P_s | X∏_{i<s}P_i`). Add half a sentence: factors of `P_i` with `i<s` are bounded by `deg P_i ≤ 2^{s−2}`.
3. **§4 planting.** State explicitly that each `r` satisfies `r∤L` and `r∤4d+1`. The second is needed so that `T=(p−1)/L` is a unit mod `r`. It is currently only implicit in "bad reductions".
4. **§4 stronger rule, scope visibility.** The guard is a real restriction for natural moves, not only for factoring `p−1`. Most width-4 entries take the value 1 at `X=1`, so divisors of differences such as `y−x` or `x−p` between pool entries are excluded whenever the two values at 1 coincide, and that is the typical case. Name this example next to "excludes directly factoring `p−1`" so that readers do not overread the theorem's coverage.
5. **Coverage line.** "No independent-lab replay yet" can now read: "Opus replay of the author's script byte-identical; no independent-engine replay."
6. **Priority.** The finiteness of polynomial identities `Σ1/P_i(X)=4/X` of bounded length may be known (cf. Elsholtz–Tao, and the classical results on polynomial ES families). Check this before any promotion beyond FRONTIER §6.

## Promotion advice

FRONTIER §6 gets one line (BARRIER-SCOPED). The barrier is: fixed-width pooled two-term rerooting with guarded polynomial proposal menus is trapped on `C_K(p)` under H; it holds at any depth and needs degree ≤4 at width 4. Carry the scope gaps from the note's last paragraph: new failed guesses stored without completing a representation, non-polynomial seeds, and unbounded width. The §2 prime is METHOD-CX data. Nothing goes to STATUS.

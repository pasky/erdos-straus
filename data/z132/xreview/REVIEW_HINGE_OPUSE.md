# Hostile cross-lab review E (Opus) of HINGE §5 at `0565630e4`

**Verdict: ACCEPT-WITH-FIXES** (form and scope only; no mathematical error found). **Triage:** NULL, as proposed. STATUS delta none. No CLAIMED proof of ES.

## Coverage
* **Checked line by line:** the `4a3e5c3b1..0565630e4` diff, i.e. the §0 edits and all of §5; plus the §2 lock as §5 uses it (re-derived). That means the arithmetic (10), the payment identity, the levels, the coprimality, the uniqueness extension, CHARGE §3 (2) applied at `k₀`, the λ condition (11), the q target (12), the test (13), the first moment (14), the variance bound, the BV transfer, and the finite-λ-list limsup.
* **Not checked:** §§1, 3, 4 (other reviewers have them). CHARGE §3 is taken as reviewed (CHARGE §0), and the BV, Mertens-in-AP and PNT inputs are not re-proved. The asymptotic supply ranges cannot be tested numerically: `P^.002<r` needs astronomically large P. No priority audit.

## Hand checks (all pass)
* (10) gives `x=rtv=(p+k)/4` with `k=v+4r²t`. `r≡1 (4)` and `2|t` give `p≡1`, `k≡3 (4)`. `v` is odd and `(v,r)=1`. The third denominator is `pv/(4r)`, which is not an integer.
* **Final lift:** `x′=2rtq`, `F=t`, `a=(r,2rq)=r`, `V′=2q`, `c=1`. From `p+4tr²=(4rt−1)v` it is Type II. The identity `4/p=1/(2rtq)+1/(prt)+1/(2pqt)` holds because the numerator is `p+r+2q=8rtq`. The second denominator `prt` equals the middle `pC`. The credits are `1|rt|rt`. The middle credit is a multiple of the debt `2rc` iff `2c|t`, and the final credit is a multiple of `2r` since `t` is even.
* **§2 lock re-derived:** it uses `pY≡−4Gv²` and `xY≡−Gv² (mod k)`, `k≥dY>p/(4Gv)`, and the four size cases. `Y|Gz²` with G squarefree gives `y|z` without needing y squarefree, so `y=2r` is fine.
* **Uniqueness:** `FV²=Gv²` gives `F=Gb²`, `V=v/b`, `ab=d`. Then `(t,v)=1` because `p=(4Gv−Y)t−v` is prime, so the unique minimizer is `(F,u)=(r,2rt)`.
* **At `k₀`:** `λ≡3 (8)` makes `(λ+1)/4` odd (this is why the even `W` is allowed) and gives `k₀≡3 (4)`. `λx₀=p(λ+1)/4+W²` gives `D=1`. Note that `λ∤W` is automatic. Condition (2) holds strictly since `W⁸≪P^.096`. The unique minimizer is `F=1, u=W`.
* **(12)/(13):** with `16,r,c,q` pairwise coprime (`r<c<q`), the condition `16rcq | p+r+2q` is equivalent to the conjunction stated. The q-class is odd, prime to r, and a unit mod c unless `c|p+r`.
* **Moments:**
  * The moduli `8rc` are distinct, and `8rc≤8P^.012` is below `P^.015`, so BV applies. The main term is `log(4/3)/φ(8rc)`.
  * `Σ_r 1/φ(8r)·Σ_c 1/(c−1) ≍_λ log P`.
  * For each q, at most one r qualifies. The off-diagonal bound `1/[φ(r)(q−1)(c−1)(c′−1)]` is correct: the mod-8 condition is deterministic and bounded by 1. Summed, it is `O(log P)`. Var(S) is `o(1)`.
  * Pair moduli are `≤16λP^.104` with multiplicity `≤τ^6`. Cauchy–Schwarz with `Στ^{12}/Q≪(log P)^{4096}` is fine. The normalization `φ(16λ)/φ(Q)` matches the model.
* **λ split:** for `p≡1 (4)`, `(−p/λ)=−(p/λ)`. By CRT a fraction `2^{−n}` fails every λ, and taking the limsup and then letting `n→∞` gives density one. This is correct.

## Replay
`uv` + sympy, run in a `mktemp -d` scratch directory with `ulimit -v 2e6`. The script does an exhaustive lift enumeration over all `F|x`, `a|x/F`, `z≤bound`, both types.
* **100 random toys** of shape (10)+(11), with `λ∈{3,11,19,43}` and `p≤4·10⁹`:
  * The `k₀` lock (exact minimum W, unique) held in 99 cases.
  * The middle lock (exact minimum 2r, unique) held in 96 cases.
  * Altogether 95 of 100 matched fully.
  * All 5 failures are sub-asymptotic Type I competitors, far outside the size hypotheses. One middle level is even paid, at p=14352181. This illustrates the "sufficiently large" clause.
* **6 instances near `p≈10²¹`** with `(r,c,q)` small:
  * 4 satisfy the exact proof inequalities of both locks, and all 4 confirm the minima and uniqueness.
  * 2 more, at `r=17`, fall below the inequalities and still match.
  * Some other runs timed out (factoring) and are not counted.

## Required fixes (form)
1. **§5 Theorem/Scope:** say explicitly, as CHARGE §0 does, that `k₀` and the middle level are linked **only** by the numerical divisibility `2rc|rt`. No root or denominator is shared, and c is free to choose, so the first "drop" is engineered.
2. **§0 Scope:** add §5 explicitly:
   * no exceptional-set rate (the λ-list argument loses it, unlike §3's `O(P/log²P)`);
   * counts of triples `(r,c,q)`;
   * the final triple is itself a ★ ES solution, so the theorem is in particular a weak almost-all ES statement.
3. **§0 Label:** list HINGE §2 and its uniqueness extension among §5's inputs. Brun–Titchmarsh is not needed there.
4. **§0 Review:** update from "none".

## Optional
In (14), the omitted mass is deterministically `O(P^{−.002+o(1)})` (each c has at most one r with `c|p+r`). This is simpler than the expectation argument.

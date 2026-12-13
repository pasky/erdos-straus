# Cross-lab hostile review (Claude Opus): z107 `notes/z107/LINES.md` and `scripts/z107_lines.py` at 9f4b6920b

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated nothing new.

**Limits:**
- STOP was absent at the start and the end.
- Bounded throwaway checks only, in `/tmp/z107`.
- The replay ran in under one second.

## 0. Verdict

**ACCEPT. No mathematical error. Three wording/scope fixes are required; one of them corrects a factual slip in the F2 screen row.**

| item | verdict | check |
|---|---|---|
| §1 presentation (quarter-turn i, symmetric traceless j with `u²+v²=−1`), basis, det = norm, CRT, m with primes 3 mod 4 | correct | re-derived (basis determinant ∝ `16(u²+v²)`) |
| line lattice `I`: right ideal, index `m²`, norms ≡0 (m), Minkowski `2π²m²>16m²` ⇒ Q of norm m, `QH=I`, exactly 8 shortest points, primitivity | correct | **independent check:** for m ∈ {15,21,33,35,45,63,77,99,105} and random lines, exactly 8 norm-m points per line |
| exact denominator of `Q⁻¹R` = `m/gcd(m,det(v,w))` | correct | rank-one mod `ℓ^j`: `adj(vx^T)·wy^T=−det(v,w)·x^⊥y^T` with `x^⊥,y` primitive; **24 random pairs of lines: 0 mismatches** |
| (1) `N([R,S])=4ab−a−b+h−h²` | correct | via `V=(T×U)/2`, Gram identity |
| suborder `ℤ⟨1,R,S,RS⟩`, reduced discriminant `N(V)` | correct | closure `R²=R−a`, `SR=R+S−h−RS`; volume `N(V)/4`, trace form doubles it |
| index formula in the p,∞ maximal order | correct (standard) | |
| §2 forcing: `ef\|a,b`, `M\|a+b`, `M\|h` from the upper-triangular marking; (2) ⇒ `h=0` ⇒ `pf+u+v=4efuv` (Type II, denominators `euv,pa,pb`) | correct | re-derived; (2) gives `h(h−1)<M(M−1)` with `M\|h` |
| no Hamilton order: odd discriminant vs ramification at 2; even `ef` or odd ramified `ℓ\|ef` ⇒ `x²−x+a` splits ⇒ zero divisors | correct | |
| `(A/p)=−1` for `A=4a−1` (z84 §3) | consistent | `A\|1+4pM`, `A≡−1 (4ef)`, `(A/p)=−1` at all 10 exits printed by the replay |
| §3 input existence (m an odd prime nonresidue, `k≡−p mod 4m` prime ⇒ `(m/k)=−1` ⇒ root of `−m`) | correct | reciprocity re-derived |
| explicit `r,a,b,h` satisfy (1) with `N(V)=pe`; `a,b>0` | correct | symbolic identity (SymPy) |
| T, U in `(−(4a−1),−pe)`; ramification ⊂ {p,∞}; split at `ℓ\|e` (and at 2 if `2\|e`); hence the p,∞ algebra | correct | |
| marking: diagonalize R (roots ≡1, ≡0 mod ℓ^v), S diagonal ≡ (1,0) from `h≡0`, diagonal conjugation makes the common line explicit | correct | the §2 consequences `e\|a,b`, `e\|a+b`, `e\|h` hold. The literal `1±eft` diagonal form is not needed and not claimed |
| commutator ideal `=VO` (V anticommutes with T,U, normalizes O); `V′=V·unit`; units of O are ±1 for `p≡1 (12)` | correct | |
| every generating trace-one pair lies in one affine plane; pure norm `(pL²+4eN²)/k`, `L` odd; no orthogonal generating pair if `p²>k²(4ep+1)` | correct | symbolic identity; both 2521/k=11 rows satisfy the inequality |
| `L=1` line: `⟨R_t,R_s⟩=e(m+(n−kt)(n−ks))/k`; orthogonal ⟺ `m=uv`, `u≡∓n`; separation `f=\|s−t\|`; norms `efu,efv`; Type II | correct | note `[R_t,R_s]=(s−t)V`, so the index grows by `f²` (the "dropping generation") |
| finite rows (2521, 3361, 200041, 409, 577, 241, 4545; odd squares; screens) | reproduced | replay output matches every number quoted in §3 and the table |

## 1. Required fixes

* **F1 (factual slip, F2 row).** The row says "At 241 the output e=1,u=1,v=62,f=9 has odd first denominator". In fact the triple is
  `(62, 2169, 134478)`. The **first** denominator `euv=62` is even; it is the second, `pefu=2169`, that is odd. The intended
  conclusion (no halving to `8/241`) still holds, because the triple has an odd denominator. Reword to "has an odd denominator
  (2169)".
* **F2 (scope of §0 Result).**
  - "All generating pairs are confined to one plane" is proved for trace-one pairs generating **the order O** (index e). Overorders
    such as the maximal order have other generators and commutators, so state this scope.
  - "Without any orthogonal exit even after arbitrary separation" is proved for the `L=1` line with integer separation, the
    non-generating pairs `R_t,R_s`. For generating pairs anywhere on the plane it is proved via `p²>k²(4ep+1)`.
  - Non-generating pairs on lines `L≠1` are **not** covered. The note's own pivot says so, but the §0 sentence reads as covering
    all separations.
* **F3 (labels and replay).**
  - §0 Label is "PROVED" only. The finite rows (2521 k=11 failures, the exits at 3361/200041, the odd-square scan to 39², the screen
    rows) are one-engine EVIDENCE, as §3 says; add that to §0.
  - The replay prints to stdout but there is **no committed expected-output file**. Commit, for example,
    `data/z107/lines.txt` and diff against it.

## 2. Optional

* **F1 screen (odd squares).** The reciprocity explanation implicitly needs `gcd(m,k)=1`. It holds because a common prime would
  divide `4em−k=N²`, i.e. `gcd(p,k)>1`, which the script excludes. One clause would close this.
* **§2.** Write "the consequences `ef|a,b`, `M|a+b`, `M|h`" as the operative hypotheses. §3 meets these, not the literal
  `1±eft` diagonal.
* **409.** The exits `(2,2,26,4)` and `(8,1,13,2)` give the same sorted triple. This is harmless, but they should be counted as
  distinct witnesses only if the note does so explicitly.

## 3. Scope

The note makes no supply theorem or ES claim, and its "Missing step" and pivot are honest about the gap: forcing an exit with the
paid index. Triage METHOD-CX and STATUS delta none: agree.

## Appendix (throwaway, `/tmp/z107/chk.py`)

- SymPy identities: the plane norm, and (1) at the §3 parameters.
- `(A/p)`, divisibility and the exact `4/p` identity at all printed exits.
- Brute force of §1: shortest points per line and the denominator formula.

Ran in 1.6 s.

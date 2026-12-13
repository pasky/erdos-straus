# Cross-lab hostile review R2 (Claude Opus): z107 `notes/z107/LINES.md` §§4–6 and edits, 9f4b6920b..a27b22ba9

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated nothing new.

**Assigned diff:** `git diff 9f4b6920b a27b22ba9`, which covers:
- §0;
- the §2 and §3 table edits;
- the new §§4–6;
- `scripts/z107_lines_turn.py`;
- `data/z107/lines/{seed,turn}.txt`.

**Limits:** STOP was absent at the start and the end. Only bounded throwaway checks were run, in `/tmp/z107b`.

## 0. Verdict

**ACCEPT. No mathematical error. One wording slip to fix; nothing else required.**

**Prior R1 fixes:** all applied.
- F1: the 241 row now cites the odd denominator 2169.
- F2: the §0 scope now limits the separation claim to L=1 and the claims to the order O, excluding arbitrary overorders.
- F3: §0 carries "finite rows EVIDENCE", and both replays now diff against committed outputs.
- Optional items: the gcd(m,k)=1 clause and "three divisibility conditions" are included.

**Replay.** Both commands in §4 run with `set -o pipefail` and diff clean against `seed.txt` and `turn.txt`.

| item | verdict | check |
|---|---|---|
| trace-one parametrization (3): `Z=LT+BW+CV`, L odd, `B≡C (2)`, `N(Z)=(pL²+eJ²)/k+peC²`, `J=2nL−kB` | correct | re-derived from `2RS=R+S−h+V`, trace one and h even. It is a bijection onto integral (L,B,C) with those parities |
| paid pair ⇒ Type II `pF+u+v=4eFuv`, `K=4euv−p=(u+v)/F≡3 (4)` | correct | from (1) with h=0 and `discrd=peF²` |
| short leg: `K≤(p+4)/3<p/2` (p>8), `A<4eFu≤2(p+K)/K<p`, hence C=0 for the smaller member | correct | re-derived step by step |
| (4) `N²−u²L²=A(k−L²K)/(4e)`; for `k<min(p,4e)` both sides vanish; k=L²K; squarefree k ⇒ only L=1 outputs | correct | the "strict by primality" step `p≠ku²` (u>1) is valid |
| (5): `H²+AC²=4F²`, `At=−L−2eNH`, `Aj=−2N+pLH`; converse with integrality and parity conditions; `eF\|b` automatic | correct | **SymPy:** Gram determinant `=pe(H²+AC²)` (Lagrange identity); Cramer for t,j |
| 5569 turn (k=47, e=2, n=12): `(1,12,1,−117,3,−3)`, A=143, a=36, F=18, (u,v)=(1,701), K=39, triple `(1402,36p,25236p)` | correct | recomputed by hand |
| finite turn rows (2521, 3361, 200041, 5569, 409, 577) | reproduced | **semi-independent engine** (smaller member in the plane by the short-leg lemma, then Q searched directly by (t,C) with J from orthogonality, not via (5)): all 28 rows match `turn.txt`, including which outputs are nonparallel |
| §5 image theorem: necessity, and the converse (choose n≡−(2eH)⁻¹ mod A; `k=(p+4en²)/A`, `m+n²=kFu`; t odd, `j=2nt+kH`, H≡C (2)) | correct | re-derived all congruences |
| eu=1 ⟺ `A\|p+4`; any inert q\|p+4 gives a turn (`F=(q+1)/4`, H=2F−1, C=1) | correct | |
| (7) factorization and positivity for eu>1: `z²<A≤4z⁴`; `z^ε` choices per z; condition (8) | correct | `g\|4F` is prime to A ⇒ g\|C; the coprime split into rs=A is exact |
| 3361 falsifier | correct | **brute force over all Type II tuples at 3361:** exactly `(u,v,e,F)=(5,34,5,1),(1,29,29,10)`, A=99, 1159, both >4F², so (6) has no solution |
| §6 theorem ≍ X/(log X)^{3/2} | correct | details in §1 below |

## 1. §6 analytic audit

**Upper bound.** A prime with an inert (3 mod 4) prime factor of `p+4` has a nonparallel paid pair in some seed order. The eu=1
construction gives a Type II tuple with C=1, and the §5 converse realizes it in a seed. So the primes counted have `p+4` free of
inert primes, and a dimension-3/2 upper sieve gives `≪X/(log X)^{3/2}`. ✔

**Lower bound.**
* **Classes S.** The classes S are hard: squares of units mod 840 are exactly the six Mordell classes. S is nonempty. Since
  `(a+4,Q)=1`, inert primes ≤Y never divide `p+4`.
* **Semilinear sieve on `p+4`** (dimension ½), level `X^{1/2−δ/2}`, cutoff `X^{1/2−δ}`, `δ=1/log Y`:
  - `f(s)≍√(s−1)≍√δ`, and `V(z)≍√(log Y/L)`;
  - the product gives an absolute constant times `X/(φ(Q)L^{3/2})`;
  - BV applies at modulus `Qd≤X^{1/2}/L^B` because Q is fixed. ✔
* **Residual inert factors.** `p+4≡5 (8)` forces an even number of inert factors, and the size forces at most two, so the residual
  is exactly `hqr`.
  - The Selberg upper bound per (h,q) is fine, since `X/(hqQ)≥X^{.4}`.
  - The sums give `Σ1/φ(h)≪√(δL)` and `Σ1/q≪δ`. The relative error `(Q/φ(Q))δ^{3/2}≍(log Y)^{−1/2}` holds. ✔
* **eu>1 turns.**
  - `(A/p)=−1` (§2) together with the square restrictions forces a prime of A above Y, so `z≫Y^{1/4}`.
  - Per item, the compatible classes in S number `≤|S|A^{o(1)}/gcd(Q,A)`.
  - The upper sieve modulo `U=lcm(Q,A)`, with `X/U≥X^{.7}`, gives a relative cost `≪(log Y)A^{−1+ε}`. Summed over `z≫Y^{1/4}` this
    is `o_Y(1)`.
  - The tail `A>X^{1/4}` uses the short leg `A<p≤2X`. Integer counting gives `X·X^{−1/16+ε}` plus `O(X^{1/2+ε})` list items, which
    is negligible. ✔

**Constants.** The order of choosing constants is correct: fix Y large, then let X grow. The statement is dyadic in the theorem and
cumulative in §0; both are ≍ X/(log X)^{3/2}.

**Analytic dependencies.** All are named:
- Bombieri–Vinogradov;
- the semilinear (half-dimensional) lower sieve, as `G11_OMEGA2` §9;
- the Selberg upper sieve;
- Mertens in fixed progressions.

No uniform fixed-AP lower bound for shifted norms is assumed, as the note says.

**Sharpness claim.** Only the ≍ order is claimed, and both directions are proved. "The dimension loss comes from the exact square
index" is an explanatory Assessment, not a theorem. It should read as such; it does.

## 2. Required fix

* **S1 (wording slip, §4).** "At 409, k=39 and 577, k=47 even the **whole initial row** … has no line exit". At 409 the *initial*
  (first-seeded) row is k=7, which has exits (§3 table, `seed.txt`); likewise k=3 at 577. Replace "initial row" with "the whole
  k=39 (resp. k=47) row".

## 3. Optional

* State explicitly in §4 that the replay's `line == paid` assertion covers the rows with `k<min(p,4e)` and squarefree k: at 5569 the
  k=47 rows with e≥12, and at 577 the e=12 row. It is a check of the short-leg theorem, not only of containment.
* §5 "pooled over all the orders": the list of conditions (8) is indeed independent of the seed. A sentence saying the list depends
  only on (e,u,F,H,C), not on (k,n), would help readers.

## 4. Scope

* BARRIER-SCOPED is right. The barrier covers nonparallel paid pairs at fixed level inside the seed orders. It does not cover:
  - level-changing turns (`EF|a,b`, which the note leaves open);
  - parallel exits in other orders.
* The §3 screens are unchanged.
* No ES, numerator-8 or composite claim.
* STATUS delta none: agree.

## Appendix (throwaway, `/tmp/z107b/indep.py`)

- SymPy Gram-determinant identity.
- Semi-independent paid-pair search on all 28 replay rows.
- Brute-force enumeration of all Type II tuples at 3361 with the (6) test.

Ran in 0.6 s.

# Hostile cross-lab review R3 (final): z88 OVERLAP §§12–14 (Claude Opus)

**Assigned range:** `e5a3d63c8..31764328d`, a single commit 31764328d. It changes `notes/z88/OVERLAP.md` (§0, the R2b fixes, new §§12–14) and adds `scripts/z88_overlap_collision.py`.
**Exact replay:** `git archive 31764328d` of the collision, rank and wild scripts into `/tmp/rov4`, run with `ulimit -v 2000000` (0.3 s). The output is identical to the note: for both costs (2575, 4223) the signed companion is `C=15661148551`; the shared H list is `1729175, 47679215, 1074414158633375` with identical triples; `inverse dictionary compatible cases 56`; and the López line misses at 193, 2521, 66529.
**Independent replay** (sympy only, no lane imports):
- **§14 rebuilt from scratch:** factored N, recomputed rows and the H list, computed the null completion tests by a different two-term routine, and checked all triples with exact `Fraction`.
- **§12 dictionary checked by brute force:** direct companion enumeration against the H parametrization at p = 193, 241, 409, 577, 1201, 2521, for b ≤ 43, **three** L values per divisor (the lane uses only the least), and J ≤ 80 (the lane uses J ≤ 35).
- **Signs:** the §12 sign claims checked on 69 H's at seven primes.
- **López:** the b=1 line rechecked independently, with hit controls at 241 and 409.

## Verdict summary

| item | verdict |
|---|---|
| R2b fixes | **Applied.** R2b-1: "all but at most six of the h+1 endpoints per chain", plus the asymptotic/astronomical caveat in §0 and §11. R2b-2: a Mertens justification over (20h,h⁶] giving `(h+1)(log 6+o(1))≤2h` for large h (a valid, cruder bound than mine). PNT is added to the label. |
| §12 charge algebra (12), Type II exit under (13), k=0 case | **Correct.** |
| §12 "(13) is exact for integrality … when k>0" | **False as stated** (R3-1): it fails exactly when `p∣k`, and those cases are genuine **Type I** exits. |
| §12 classification (14) ⇔ (13), full (s,g) list, least J | **Correct**: 0 mismatches in the extended brute force. |
| §12 signs (χ(H)=−1, χ(C)=−χ(e), χ(t₀)=χ(z)) and the alias independence of B | **Correct.** At the §14 parameters there are in fact **62** negative costs B∣N aliasing (u,L)=(327,2). |
| §13 reduced dyadic companions → Type II at the original X | **Correct** (asymptotic algebra checked by hand). |
| §13 "unrestricted companions must split V" (h₀,t₀ > p^{.0009}) | **Correct.** |
| §13 pruning count `O(p^{.251+o(1)})` | **Correct.** |
| §14 finite example, nulls, the López reduction | **Correct, independently replayed.** |
| Scope / triage BARRIER-SCOPED (§13) | **Appropriate** once R3-1 is applied. No ES claim. |

**Overall: ACCEPT with one required correction (R3-1).** It is a false side claim; it does not affect the §§12–14 theorems, but it must be fixed because it misstates which exits the charge test sees.

## 1. §12 checks

* The four-number allocation `d=gr, V=ht, d′=gt, V′=hr` always exists ✓. `u≡−ht`, `v≡−hr (mod b)`, and `k=(4guv−h)/b` is integral ✓.
* (12) re-derived from `Bb=4ugr+1`, `Cb=4vgt+1`, `ht=Lb−u`, `hr=Jb−v`: `hB=4gJu−k`, `hC=4gLv−k`, `kt+L=uC`, `kr+J=vB`, `hBC=pk+4gLJ` (using `4gJt=p+C`) ✓. Also `N=pu+L=t·hB` ✓.
* (13) ⇒ Type II: `kt·L|X′=gJt` and `kt+L=uC` give `X′, upX′/(kt), upX′/L` ✓ (exact Fraction check on every enumerated case). k=0 ⇒ `L=uC, J=vB` ⇒ both rows pay ✓.
* **R3-1 (required).** The claim "If (L,up)=1 … this product condition is exact for integrality of these two proposed denominators when k>0" is false.
  * The proof's step "`kt|N=pu+L` gives `(kt,p)=1`" is unsupported: `kt|N` does not follow.
  * Counterexample: `p=193, b=3, d=5, V=29, L=10, u=1, B=7`, companion `d′=29, g=1, J=50, v=145`, which gives `k=193=p`, `C=5607`, `X′=1450`. Both denominators `upX′/(kt)=50` and `upX′/L=27985` are integral, yet `kL∤gJ`. The triple `4/193=1/1450+1/50+1/27985` is valid, and it is **Type I**.
  * In my enumeration (p = 193 … 2521, J ≤ 80) all 191 mismatches have `p|k`. There is no case where (13) holds without integrality, and every mismatch output is Type I.
  * With `p∤k` the argument goes through: `L|X′`, `(C,L)=1`, `(kt,L)=(kt,u)=1`, and `p∤t` since `t|V` and V is a p-unit. That gives `kt|X′`, hence `kL|gJ`.
  * Fix: say "when `k>0` and `p∤k`". Add that `p|k` gives a further Type I exit branch, `X′, uX′/((k/p)t), upX′/L`, which (13)/(14) do not capture. The Scope line ("characterize only the positive-charge split (13)") then reads correctly, and the "Final assessment" ("(14) is literally a Type II divisor problem") remains true for (13) alone.
* Classification (14): necessity (`hB=kH`, `N=tkH`, `C=(p+4eL²)/H`) and sufficiency are both correct: `lcm(B,H)|N`, `(u,B)=1` (a common prime would divide `4ud+1`), `z|d+Le`, `uC=N/H+L`, `Jb−v₀=h₀d`, `Cb=4t₀v₀+1`. The s-scaling and the g-range give all allocations, and every one has the same companion row (C,b), with only the split `vd′=D′` changing ✓. Least J via `g/(s,g)` ✓.
  Brute force: **0 mismatches** between direct enumeration and the H dictionary at six primes, with three L per divisor and J ≤ 80 (lane: least L, J ≤ 35).
* Signs: `(p/H)=−(uL/H)` and `(uL/H)=+1` by reciprocity with `H≡−1 (4uL)`, so `χ(H)=−1` for **any** L, not only dyadic. Then `χ(C)=−χ(e)` from `HC≡4eL² (p)`, and `χ(t₀)=χ(V)χ(z)χ(H)=χ(z)` when `χ(V)=−1` ✓. Empirically there were 0 failures over 69 H at seven primes.
* "Exits independent of B": N, H, C, the companion X′ and the triple depend only on (u,L) ✓. At the §14 parameters, 62 distinct negative composite B∣N with `2α−B=327`, `2|X` all alias the same three outputs, which strengthens the note's point.
* `e,L<p` and `p∤H, p∤kt` ⇒ the output is genuinely Type II ✓.

## 2. §13 checks

* **Reduced dyadic companions.**
  * `(d,B)=(X,B)=1` (a common prime would divide p) ⇒ `(g,k₀)=1` ⇒ `k₀|J`. With J a power of 2, `k₀=1`.
  * `C=p/H+(L/u)(1+1/H)≪p/u` ✓; `J=(p+C)v/(Cb−1)<(1+O(1/u+1/b))p/b` when `v<C` ✓; `p/b≤LB/u` ✓.
  * Nonterminal: `u_j≥B(1+δ)/2` ✓ ⇒ `J<2L` ⇒ `J|L`.
  * Rescaling `g′=Le/J, k′=1, r′=sr, t′=st` keeps (12), and `r′+J=vB` with `r′|X`, `J|X` gives the Type II triple `X, vpX/r′, vpX/J` at the original X ✓.
* **Split of V.**
  * `Bt₀+Lz=uCz` and `Bh₀+k₀=4uLek₀` ✓. With `Du=(D−L)B+Lw` this gives `u|(D−L)z−wt₀` and `u|(D−L)k₀−Lwh₀` ✓.
  * `z≤Bt₀/(u−L)≤3t₀`, `k₀≤h₀` ✓.
  * If `t₀` or `h₀≤p^{.0009}`, the expression is nonzero (`w≥δB≫3D`), yet smaller than u in absolute value (`2δBp^{.0009}=2Bp^{−.0001}<u`, `Dz=p^{o(1)}t₀`). That is a contradiction ✓.
* **Pruning.** `H≤Bh₀`, `N/H≤Bt₀`, `u≥δB` ⇒ `e≪p^{.251}` or `C≪p^{.251}`. Fixed (e,L) or (C,L) leaves divisor-many u (`H|p+4eL²`, resp. `uC−L|(p+C)/4`), then divisor-many B∣N, and `p^{o(1)}` choices of L ✓. Hence `O(p^{.251+o(1)})` exceptions against `≥p^{.3312}` costs ✓.
* R3-1 does not affect §13: its statements are about (13)/(14) only. The note should not, however, read as if every companion exit has been analysed.

## 3. §14 and the López reduction

* N factors as `5³·7·23·41·103·241·92581·128767` ✓. For both costs: α, u=327, `gcd(d,V)=7` and 1, no direct payment, and **no** two-term completion at X or pY ✓ (independent `(kA−n)(kB−n)=n²` routine).
* At `H=47679215`: e=18226; z=515 and 103; k₀=5 and 41; the same C=15661148551; χ(C)=χ(t₀)=χ(H)=−1; `gcd(d,J,v)=1`, so J is minimal; `v>C` ✓. The H list is complete ✓ and the triples are identical ✓.
* López: at L=1, (14) ⇔ `H|p+4e`, `H≡−1 (4e)` via `u=(H+1)/(4e)` ✓. This matches the FRONTIER §2.1 b=1 line. The search bound `H≤(p+1)/2` (from C≥3, `e≤(H+1)/4`) is valid ✓. There are no hits at 193, 2521, 66529, and the controls 241 and 409 do hit ✓.
* "Signed starts impose no loss": B=H, L=1, `0<u=(H+1)/(4e)<B`; `B|pu+1` and b is integral; χ(B)=−1; k₀=1; `χ(d′)=χ(z)=χ(H)=−1` ✓. The dyadic version with `4L|p−1` ⇒ `L|X` ✓.

## 4. Scope

* The §0 Result, Scope and Triage (BARRIER-SCOPED §13) match the body, provided R3-1 is applied. The note correctly states that the charge test does not exhaust other collisions. R3-1 identifies one concrete missed branch (p|k, Type I).
* The key conceptual output is right and worth keeping: for unrestricted companions the exits depend only on (u,L) and reduce (at L=1 exactly) to the known López b=1 Type II line. Composite or negative labels B are mere aliases (62 of them in the §14 instance), so label supply cannot create hits.
* No STATUS impact. FRONTIER §6 could carry one merged line: "charge collisions at a fixed b reduce to a Type II divisor condition independent of the label; = López b=1 at L=1".

## 5. Required and optional

* **Required:** R3-1, i.e. restrict the exactness claim to `p∤k` and mention the Type I branch at `p|k` (with the p=193 example).
* Optional: say `χ(H)=−1` for every L, not only dyadic. Mention the 62-alias count at (327,2). Extend the inverse check to non-least L (my replay shows it still agrees).

## 6. Not checked

* §13's asymptotic inequalities numerically (they are meaningful only at astronomically large p); they were checked by hand only.
* Literature priority.
* Whether the p|k Type I branch can be forced on the §10 chains.
* Earlier sections, apart from the R2b fix diff.

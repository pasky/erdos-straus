# Hostile review B of z133 ONETAG (`1f8b93247`)

Reviewer: Opus (Claude), side-agent z133-ronetagb. Author lane: Astra (GPT). Object: `notes/z133/ONETAG.md` at `1f8b93247` (delta `64dabdfcc..1f8b93247` touches only this note; no scripts or data in the lane). Interfaces read: QUADRATIC, SMOOTH (§§1–2,4–7) at `64dabdfcc`; REFRESH at `d1473cfc5`; MESH §3 (grep only).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no claim of ES or a relaxation; no major flaw found. §5 (the new unconditional separation lemma) is correct, and I checked it line by line. The §6 adaptive-ban and REFRESH interface is sound as a conditional deduction. The fixes are label, pin and precision fixes. **Triage: NULL** as proposed. **STATUS delta: none** (agree).

## 1. Coverage

| part | depth | result |
|---|---|---|
| §0 | full | fixes F1–F3 |
| §1 transfer | line by line + toy replay (536 cases, 0 failures: integrality, `k≡3 mod 4`, `x=AV`, `(V,c)=1`) | OK (inherited from REFRESH (2)) |
| §2 (2),(3), adaptive version | line by line | OK |
| §3 deletion and forward cost | line by line, exponent arithmetic redone | OK; F5 |
| §4 removal of shared tests from (A) | line by line against QUADRATIC §§3–4 | OK |
| §5 separation lemma | line by line + exact-rational replay of the CRT identity + brute-force check of the probability bound | OK |
| §6 bans, two-key exclusion, REFRESH interface | line by line against REFRESH §§1–4 and SMOOTH (4),(9) | OK; F4, F6 |
| not checked | QUADRATIC grid lemma (taken at its reviewed interface), SMOOTH/REFRESH inherited stack, MESH §3 Bonferroni beyond its quoted form, the truth of (A),(A′),(B), REFRESH's own induction (unreviewed), priority | — |

## 2. Main deductions checked

**§2 (2).** If `|C_l(q)|>4`, then by pigeonhole two distinct `c,d` share the q-root and the l-root, so `Eql|c−d`. Let B be the product of the P-primes where the rows differ. Then `B>1`, because otherwise `EqlP|c−d` with `|c−d|<2X<EqP`. At `t|B` the difference is `±2z_t`, a unit, which gives `2^{ω(B)}` difference classes. Also `m` must be a unit mod B, so `q mod B` is determined. The number of nonzero `m` with `|m|≤y` is at most `2y`, so there is no +1. BT applies at modulus `KB=p^{o(1)}` with `B/φ(B)=1+o(1)`, since the primes are `≥Y` and `ω≤2w`. Summing `2^{ω(B)}` over `B|P` gives `3^{ω(P)}`. The size check: `3^{ω(P)}/(ES)=L^{log(3/2)+o(1)}=L^{.405}`, killed by `l≥L^{10⁹}`. The unmarked-l version uses unit q-classes, because `l∤1+64pfs²` by the SMOOTH §2 omission. The cost is `∑2/(l(l−1))≪1/Y`. Correct.

**§3.** Off §2-exceptional q, at most `4·100w` members are forbidden. The grid count on `V_i` is `≍exp(σ_i)`. I redid the forward cost. Per `(P,s,g)` there are `L^{−20}·Q/L` bad q, each fixing one b. Summing over `s,g` multiplies by `S·2^d`, and `∑1/P≤L^{1+o(1)}` (SMOOTH (17)). This gives `X·S²·L^{−20+o(1)}=X L^{−18.61+o(1)}≤XL^{−17}`, which fits SMOOTH (7) because `exp(−wI)≥L^{−1}` and `D,exp(σ_i)=L^{o(1)}`. Correct.

**§4.** A marked prime of K fixes a root of (4) for q, hence divides `F_f(b)`. Under (1) it therefore does not divide `F_g(c)`. Deleting K-primes from `Z_ε` moves the statistic on (1)-tuples by at most `100w·2/Y`. Markov is then applied to the moment over **all** pairs in the class. Its expansion only has `(U,KP)=1`, and the model moment off `P∪K` is no larger. The crowded bound (6) and the Hölder step are upper bounds over supersets. So the §0 headline ((A) needed only for `(U,K)=1`) holds, given that §3 imposes (1). Correct.

**§5 (key new lemma).** I checked each step:
* `l>2X` is trivial.
* Three outputs with the same q-root and l-class have pairwise distinct P-rows, by `EqP>2X`.
* With 3 binary rows, each prime is either all-agree or has exactly one odd row. At least two groups are nonempty, since otherwise two rows coincide. Rows are interchangeable, so one may take `B₂,B₃>1`.
* `x/P mod 1 = ∑_t [x(P/t)⁻¹]_t/t` (CRT). The group-1 terms coincide in both differences, because rows 2 and 3 agree there.
* As q runs over units mod t, `d_t(Eql(P/t))⁻¹q⁻¹` runs over units. So `Z_j=N_j/B_j` with `N_j` uniform among units, independent across groups. Then `Z₁+Z₂` has a uniform unit numerator mod `B₁B₂>1`.
* `P(‖Z₁+Z₂‖≤ε)≤2εB₁₂/φ(B₁₂)` (zero excluded). Conditionally on groups 1 and 2, the probability is at most `(2εB₃+1)/φ(B₃)`, with `ε=2A₀/l`.
* Union over `8^{ω(P)}=L^{2.08}` rows and over l (Mertens, `∑1/l≈w`): `≪L^{2.08}·A₀(A₀+w)/Y=L^{−10⁹+O(1)}`.
* BT applies at modulus `KP=p^{o(1)}`, `(K,P)=1`.

The exceptional set is a fixed set of q-classes, independent of any later choice. So "every l, chosen after seeing the outputs" is a legitimate quantifier. Band primes exceed Y: `log log` of a band prime is `≥w^.7≫log(10⁹w)`. Medium primes lie below `q>Z₀=X^{1/w²}` (SMOOTH §2,(5)), and `A₀=L^{−log2+o(1)}` on both scales.

**§6.**
* *Grid on REFRESH `V_i`.* `2^Jδ_arc≍exp(σ_i−(i−1)w^.98+(i−2)w^.98)=exp(σ_i−w^.98)`, and `w^.98=σ_i/τ^{2i−3}=o(σ_i)`. Correct.
* *Two-key exclusion (needed and correct).* Without it, one banned `l|P` could kill all `2^d` keys at that s. The block-factorial estimate gives `−2J log2−B_i+O(w^.98)` per `(s,g,g′)` (SMOOTH (9), which has exactly this both-signs mean). Times `S·4^d` this is `L^{−log2+o(1)}`. That is below both budgets SMOOTH (7) and REFRESH (9), which are `≥L^{−I₀−o(1)}·L^{−o(1)}`, `I₀=.386<.693`.
* *Bans.* `l|4bs−1` for at most one s, since `|s−s′|<S<Y`. After the exclusion, each banned prime deletes at most 1 offer. `exp(.5σ_i)=o(exp(.6d_{i−1}))` by SMOOTH (4) and REFRESH §2 (`d_{i−1}≫T_i≥σ_i`). A medium prime off P (not q, since it is below q) forbids at most 2 classes, so at most 8 candidates by §5. The (1)-primes are off P by (4). Individual bans cost at most 4 each. The remainder is still `≫exp(.9σ_i)`, so a candidate survives.
* *Quantifiers.* E is chosen after the REFRESH cut. Every exceptional set is `≤XL^{−17}` for each E, so no union over E is needed. The retained set (`≥exp(−T_i)` fraction) is still `≫XL^{−17}`. An adversarial cut cannot be concentrated on exceptions.
* *Z off K in REFRESH §3.* The shift is `O(w log w/Y)` and the threshold moves from `G_*/2` to `G_*/3`. The cost is `(3/2)^{2k_*}=exp(O(k_*))` against the gain `exp(−Ω(k_* log τ))`. The order is unchanged.
* *Inverse and crowded steps.* These are selection-agnostic upper bounds. No independence of the bans is used. Correct.

## 3. Replays (scratch `/tmp/onetag_rev.ikFFaW`, `ulimit -v 2e6`, <60 s each)

1. Exact-rational check of the §5 identity on actual integer outputs: `p=1000081, g=1, E=3`, eight split primes 29–61, 25 split primes `q∈[1000,4000]`, `X=EqP/10`, `l∈[200,3000]`. There were 540 same-root, same-class triples. Every triple satisfied `(c_j−c₁)/(EqlP)≡Z₁+Z_j mod 1`, the distance bound `≤2X/(EqlP)`, and "≥2 nonempty groups". 0 failures.
2. Exact distribution over all units `q mod B₁B₂B₃`, with primes {7,11,13,17,19}, 40 random (rows, l, ε, roots). The bad fraction was always `≤ (2εB₁₂/φ(B₁₂))·((2εB₃+1)/φ(B₃))`, with max ratio 0.859.
3. The §1 transfer, as in the table.
4. Exponent arithmetic: `log(3/2)=.405`, `3log2=2.079`, §3 total `−18.61`, two-key `−.693` against `I₀=.386`.

## 4. Required fixes

* **F1 (§0 Label/Scope, §5–6 links).** Pin and review status of REFRESH. `d1473cfc5` is on a sibling branch and is not an ancestor of `1f8b93247`, so `[REFRESH](REFRESH.md)` dangles in this tree. REFRESH's own §0 says "Review: none". The growing variant uses REFRESH's **induction**, not only its "scales and hypotheses". Say so: "inherits the unreviewed REFRESH §§1–4 deduction; links resolve on integration".
* **F2 (§0 Label).** Name the inputs of §6's two-key exclusion. They are SMOOTH (9) (both-sign block masses via GRH and Mertens), its unsigned CRT transfer, and [MESH](../z131/MESH.md) §3 even Bonferroni (z131 pin `471e59584`, currently unlinked and unpinned). Also give §3's forward-cost count its own explicit line (`X S² L^{−20+o(1)}=XL^{−18.6}`). QUADRATIC's review record says its analogous "alternative spacing handoff" was **not re-audited**, so ONETAG must not lean on it by citation.
* **F3 (§0 Result).** "This permits adaptive exclusions and pairwise disjoint medium hit lists" should read "**In the conditional descent (§6, CONDITIONAL)** this permits …". Only §5 is PROVED.
* **F4 (§6 statement).** Define "lists": the 𝓜-hit list of `F_{g_k}(b_k)`, `1≤k≤r`, where `g_k` is the key of the arrow ending at `b_k` (the next step's f). Disjointness is on 𝓜 only. Bands, omitted primes and primes outside 𝓜 may repeat, and the launch value H is not included.

## 5. Optional

* **F5.** §3 says "unless q is exceptional in §2". It could cite §5 directly, which subsumes §2's adaptive version for all `l≥Y`. Keep §2 only for (2),(3).
* **F6.** In §6, "forbids at most two classes of c" could add "hence ≤8 candidates by §5" to make the count explicit.

## 6. Debate points (no change required)

* §5 is a spacing and anti-concentration statement about the actual root set at almost every q. It says nothing about the hit probability at l, which is the model scale `1/l`. The note says so correctly. It does not touch the two-sided discrepancy (A′),(B), which stay open.
* The §0 improvement (dropping shared K-primes from (A)) is real but narrow. The hard large-discriminant content of (A) at `(U,K)=1` is unchanged. NULL is the right triage.
* Falsifier screens F1–F4 are as in QUADRATIC/REFRESH. §5 is a property of q-digits only and makes no prediction at 131, 241, 409, 2521, 3361 or 4545. Consistent.

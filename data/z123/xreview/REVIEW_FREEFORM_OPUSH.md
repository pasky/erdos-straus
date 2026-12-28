# REVIEW_FREEFORM_OPUSH — hostile specialist audit of FREEFORM §12 (c260b2ff0) and §13 (c2271e4fb)

Reviewer: Claude Opus (side agent z123-rfreeformh), cross-lab review of Astra work. Internal only; not refereed.
Object: `notes/z123/FREEFORM.md`. **Commit 1** `c260b2ff0` adds §12 on top of `23be3f5bf`. **Commit 2** `c2271e4fb` adds §13 and
leaves §12 unchanged; I checked `git diff c260b2ff0..c2271e4fb` and it touches only the new §13. **The final verdict is on
`c2271e4fb`.**

Mandate: an audit of the new §12 (A=1 / two-point distances, all quantifiers and exceptions, the density-one statement
relative to Duke, with genus counting, boundary and multiplicity) and of §13. For hypotheses and logic I read §§0–11. I did
**not** re-audit the round-2 machinery (§§6–11: the cut estimates (6), (7) and the capacity argument), which carries its own
CLAIMED status and audits.

## Verdict

**ACCEPT-WITH-FIXES**, for §12 and §13 *relative to* §§6–11 (CLAIMED) and, for the density statement, Duke 1988 Thm 1(i).
Both deductions are correct. I found no substantive flaw and no CLAIMED proof of ES; this is a relaxation. All fixes concern
form, scope and precision. None changes a statement.

Proposed triage: a supporting lemma plus a scoped density/regime extension of the round-2 candidate RECORD on the odd-winding
relaxation. **No separate STATUS row.** If round 2 is promoted, the odd-winding row may add one clause: "…and for all but o(1)
of the negative midpoints (rel. Duke), and for every midpoint with |z|≤c_ε√p".

## 1. §12 (14): the A=1 two-point bound — checked line by line

Claim: for any ordered pair (s,t) of stage-zero ordinary cells in the signed cover, there is a directed path of
`≪ p^{4ξ} log p` actual edges, uniformly in the pair, for large p.

1. **Every separating cut has Q₁≫1.** Ordinary cells are both J′-compact and outside r₀, so their f labels are retained:
   condition 1 holds by choice of the short-row cutoff, and they lie outside r₀. In the proof of (7) each ordinary cell in X
   is either joined to its own label's anchor across the cut, or that anchor lies in the minority X. The minority-anchor
   bound `(1/|S|)Σ_{a∈S}P^l(a,S) ≤ |S|/N+λ^l` is an *average over S*, so it is valid for |S|=1. Together with the 2/100
   failure rate and the 1/4 sector loss it gives ≫1 crossings. So `N₀(X)≥1 ⇒ Q₁≥c>0` on whichever side the minority rule
   picks. Since s and t lie on opposite sides, the phrase "whichever side is selected" is exactly right.
2. **No additive +1.** The A=1 case dies if (7) keeps its "+1" alternative. The note kills it by excluding common slits from
   the fixed joint compact, using `|b₀|=log p` on common slits against bounded `b₀` there (consistent with `UNWIND` §2,
   l.97). I accept this. It is the one place where the A=1 case leans on a fact that was not needed before (see Fix 3).
3. **Hierarchy index.** `Q_i` is nondecreasing in i: K_i increases, while σ_i and ρ_i decrease, so each criterion weakens.
   With `Q₁≫1`, `Q_m≪p` and `m−1>2/ξ` ratios, some `1≤i<m` has `Q_{i+1}≤p^ξQ_i` for large p. Then (6) gives
   `|out−in|≪p^{−2ξ}P_i`, `out_i≫P_i≫1` and `V_i(X)≪p^{4ξ}P_i`. ✓
4. **Capacity with k=0.** The residual graph is the graph itself. The unreachable-cut contradiction gives reachability, and
   the distance cuts `{d≤j}`, j<d(t), separate s from t. Their outgoing tails lie at level exactly j and are disjoint across
   levels. The minority rule at stage i is fixed (a global anchor set independent of s and t), so it switches at most once
   along nested cuts. Bins number O(log p) per index (P from ≫1 to O(p)), with O(p^{4ξ}) levels per bin. Hence
   `d(t)≪_ξ p^{4ξ}log p`. ✓ The weights w_i do not depend on the cut or on (s,t). ✓
5. **Uniformity and quantifiers.** The constant depends only on the hierarchy. The p-threshold comes from (6) and (7) and the
   ratio pigeonhole, not from the pair. ✓ "Not a diameter bound in the induced subgraph" is correct and important.
6. **Strong anchors as endpoints.** A sandwich puts every compact point of its closure within `O_J(t)` of both axes
   (`STRIP` §2 at `82ff013d9`). So uniform clearance from g slits at a point in a fixed joint compact excludes a sandwich for
   small θ, and clearance in one chart suffices. ✓
7. **"More generally one can replace either cell by a set of ≥A"**: the proof needs **both** ends to be sets of size ≥A
   (and the A/2-in, A/2-out condition). The word "either" conflicts with the next clause. See Fix 4.

## 2. §12 density-one statement relative to Duke — checked, with an independent replay

Statement: for fixed ε, for large p≡1 (4), all but a proportion o(1) of the (16)-matrices with U,K≡3 (4), z even have
`r_M≤p^ε`.

* **Domain ↔ (16).** For `x=(z+i√p)/U`, being in the open P (`|Re|<1`, `|x∓1/2|>1/2`) is equivalent to `|z|<U` and
  `|z|<K`, which is exactly THREE (16). Walls would need `|z|=U` or `|z|=K`; parity (z even, U and K odd) excludes them. ✓
  Remark: under THREE's lift convention (diagonals 1 mod 4), `U,K≡3 (4)` is forced, and z even follows from
  `UK≡1 (4)`. So the qualifiers in "(16) with U,K≡3 (4), z even" are redundant but harmless.
* **Genus and multiplicity.** All forms of discriminant −4p are primitive: content 2 would need discriminant −p≡3 (4). The
  mod-2 Gram pattern is Γ(2)-invariant. Of the three invertible patterns, the pattern "U,K odd, z even" has stabilizer of
  order 2 in S₃=PSL₂(ℤ)/Γ(2), so **each class has exactly 2 such representatives in P**, namely M and `S⁻¹MS=[−K,−z;−z,−U]`.
  The χ₄ sign is a nontrivial genus character, so **exactly h/2 classes are negative**. Hence the denominator is **exactly
  h(−4p)**, not merely "≥h/2"; the note's bound is correct but loose (Fix 2).
  *Replay (exact integers):* by brute force over U≤p (min(U,K)≤p follows from `p=U(K−|z|)+|z|(U−|z|)`) at the first 40
  primes p≡1 (4) up to 421: #(negative (16)) = #(positive analogue) = h(−4p) in every case. The set coincides with the
  Γ(2)-reduction of the 6h coset images of the reduced forms (6h distinct points in the closure of P; 6h−4 lie in the open
  P, the 4 boundary ones have z odd). Every case ok.
* **The Duke step is sound.** It uses only an *upper bound through projection*. The representatives in P∖B number at most
  2·#{classes whose level-one Heegner point lies in π(P∖B)}. π is at most 6-to-1 and locally measure-preserving, so
  `μ(π(P∖B))≤μ(P∖B)`, which is small. Duke Thm 1(i) for the fundamental discriminant −4p, plus the portmanteau upper bound
  on a finite union of continuity sets and a cusp tail, gives O(αh). No per-genus equidistribution is used; the note's
  emphasis on this is correct. *Evidence replay:* at p≈10⁵…4·10⁶, the fraction of negative (16) points in a fixed compact
  proxy B⊂P is 0.42–0.57. The hyperbolic area fraction of the same B, by Monte Carlo, is ≈0.52. The z-sign split is exactly
  1/2.
* **Clearance chain and order of choices.** α fixes B, which fixes J_*, then the hierarchy (K's, J′≥J_*, ℒ). Next come the
  finitely many x∈B with `Γ(2)Z(x)∈ℒ`; this set is finite because `x↦M(x)/√p` is a continuous injection of a compact into
  SL₂(ℝ), and the left Γ(2)-orbits of the finitely many centers are discrete. Then remove neighbourhoods of area <α, choose
  θ, and finally r₀ = min distance on the compact remainder. I found no circularity: removing points does not enlarge B, and
  ℒ is independent of θ and r₀. Witnesses `f=x`, `g=−1/x` (I verified `g=Mx=−1/x` numerically) lie in a joint compact, and
  S preserves P. ✓
* **Quantifiers.** For each (ε,α) there is p₀(ε,α) beyond which the exceptional proportion is ≤Cα. That yields o(1) as p→∞
  for each fixed ε. The result is ineffective, through Duke/Siegel and (14). It is not "almost all p", and the note says so. ✓
* **Falsifier screen.** The §1 cells N, with `r_N≥(√T−5)/4` by §2, have `x_N` near the cusp: `z_N/√p ≍ √T`. Replay at
  p=1000033: z_N/√p=8.5. So N fall outside B, outside §13's cone and outside §6 part 2, and they are a vanishing proportion
  (≈p^{1/4+η}/h). There is no conflict with the proved lower bound.

## 3. §13 small off-diagonal (c2271e4fb) — checked

Claim: there is c_ε>0 such that **every** negative midpoint with `0<|z|≤c_ε√p` has `r_M≪_ε p^ε`. Duke is not used.

* **Algebra.** I replayed numerically at p=4000037 on 20 cells with z≤0.05√p, with maximum relative error 1e−11. The checks:
  * `g=Mf=−U/z−T/(f−K/z)` with T=p/z²;
  * the midpoint `g=−1/x`;
  * the endpoint `f=K/z+T/(d−it)` with `Im f=Tt/(d²+t²)∈[L/20,L/2]`;
  * `j>0` and the tile `B^{−j}P`;
  * the row coordinates `V₁=(v−uU/z)/√T`, `V₂=(2j−K/z)V₁−u√T` of `ℤ²MB^{−j}/√p`;
  * `SAS⁻¹=B` and `S⁻¹MS=[−K,−z;−z,−U]` (the z<0 case).

  There is exactly one even 2n with `3≤2n−U/z<5`, and `d∈(2,5)`. ✓
* **Itineraries.** A geodesic crosses each slit at most once, so it reads the reduced tree word in each chart: `B^{−j}` in f
  (backward), and B^n followed by the positive bounded-digit word in g (no cancellation, since the latter starts with A).
  The switch count is O(1+log T). ✓ The positivity of the vertical word at the bounded-digit x is inherited from §4 /
  `EISEN` §11 and was not re-derived.
* **Common slits.** The note's orientation remark can be replaced by the explicit determinant check of §4. I did it: the
  f-vertical `Re f=2k−1` (1≤k≤j) maps to the g-line with endpoint columns `(−U,z)` and `(z−U(2k−1), z(2k−1)−K)`, of
  determinant `z²−UK=−p`. Here `gcd(U,z)|p` forces gcd 1. Also `0<|z(2k−1)−K|<p`: nonzero because z|K with gcd(z,K)|p would
  force z=1, contradicting z even; bounded because `z(2j−1)≤K+p/(dz)+O(z)` and K<p. So neither column loses a factor p, the
  image is not a Farey line, and no common slit is crossed (Fix 5).
* **Ordinary clearance.** A bounded nonzero row with V₁→0 forces `u=o(√T)` and `v+uy=O(1/√T)`, contradicting the bad
  approximation of x. So limits have no vertical row and are therefore not rational up to scale; every rational lattice has
  a vertical row. Compactness of the limit set and finiteness of ℒ then give (r₀, T₀(ε)). T₀ depends on ε only through the
  hierarchy (m>2/ξ+1, ξ=ε/8), so `c_ε=T₀(ε)^{−1/2}` is legitimate. One-chart g clearance excludes sandwiches. ✓
* **Scope.** z≠0 holds automatically for (16) (UK=p with U,K≡3 (4) is impossible). The claim covers balanced U,K with
  |z|=o(√p) for every M, not on average. Together with §6 part 2 it leaves only the cells with `|z|≍√p` and
  `min(U,K)>p^{1/2−κ}` to the density statement. Replay at p≈10⁶: ≈62–69% of the (16) points satisfy neither
  `min≤p^{0.4}` nor `|z|≤0.2√p`, so §12's Duke statement is still needed for density one.

## 4. Required fixes (by location)

1. **§0 (form, required).** §0 does not mention §12 or §13. Round 2's Result/Scope must add:
   * (14) for ordinary compact pairs;
   * the density-one statement for (16) midpoints, labelled **CLAIMED rel. §§6–11 and Duke 1988 Thm 1(i), ineffective;
     proportion of matrices at each large p, not almost all p**;
   * §13 (every midpoint with |z|≤c_ε√p).

   The Inputs and Label must list Duke, used only for the density statement. Update the Review line with this audit
   (`REVIEW_FREEFORM_OPUSH.md`). Adjust the STATUS delta wording as in the triage above.
2. **§12, genus paragraph.** Replace "at most six … at least half the h proper classes" with the exact count: exactly h/2
   negative classes, each with exactly two representatives (M and S⁻¹MS), so the total is **h(−4p)**. Change "at least
   h/2" to "= h" (both remain correct as bounds). Optionally note that U,K≡3 (4) and z even are forced by the lift
   convention.
3. **§12, "no additive error".** Say explicitly that the A=1 case *requires* the common-slit exclusion (the "+1" alternative
   of §7 is not available), and cite the formula (`UNWIND` §2 heights at common slits) instead of "the constant-height
   formula". Also state that `Q_i` is nondecreasing in i, which the start from i=1 uses.
4. **§12, "replace either cell by a set".** Change to "replace both cells by sets of size ≥A" to match the proof. Mark the
   EXIT §10 compatibility sentence as an unverified remark (it is not checked here and not needed for (14)).
5. **§13, common slits.** Replace the orientation remark with, or add, the determinant check above (`det=−p`,
   `0<|z(2k−1)−K|<p`).
6. **Duke extract (`sources/lit2026g/duke1988.txt`).** Add Duke's hypothesis on Ω (convex/piecewise smooth subsets of F)
   and the normalization of μ. The note's reduction to finite boxes plus a cusp tail then cites what it uses.
7. **Links (integration).** `STRIP.md`, `REDUCE.md` and `EXIT.md` are referenced as siblings but are absent in
   `c2271e4fb:notes/z123/` (other lanes, pinned by hash). Ensure they land with or before the export.

## 5. Coverage

**Checked:**
* §12: every sentence;
* §13: every sentence;
* how they rest on (6) and (7) at the stated generality, including the A=1 minority/expansion step and the no-+1 point;
* the THREE (16) definition and the existence/lift convention;
* STRIP §2's sandwich criterion;
* the Duke extract.

**Replayed** (uv, ulimit −v 2 GB, under 1 s each, one process): the class-number/genus/multiplicity identity (first 40
primes, exact); Duke-proxy evidence (four primes ≈10⁵–4·10⁶); §13 algebra (numeric); the location of the N family.

**Not checked:**
* §§6–11 proofs ((6), (7), §§8–10 rational blocks, the §11 capacity for general A);
* REDUCE §§7–9;
* STRIP §§3–5;
* expansion in the signed cover;
* the `|b₀|=log p` common-slit formula beyond its UNWIND statement;
* positivity of the bounded-digit vertical itineraries (§4 / EISEN §11);
* Duke's proof and its exact hypotheses beyond the extract;
* no computation of actual minima r_M.

Scripts: kept outside the repository per the mandate (only this file is committed). Their core, for replay:

```python
# forms (a,b,c), root x=(-b+i sqrt(4p))/(2a); (16)-point (U,z,K) <-> form (U,-2z,K)
def act(f,g):  # root x'=g x
    A,B,C=f; a,b,c,d=g
    return (A*d*d-B*d*c+C*c*c, -2*A*d*b+B*(a*d+b*c)-2*C*c*a, A*b*b-B*a*b+C*a*a)
def reduceP(f):  # into closure of P={|Re|<1,|x∓1/2|>1/2} via Γ(2)
    A,B,C=f
    while True:
        if not (-2*A <= -B < 2*A): k=-((-B+2*A)//(4*A)); A,B,C=act((A,B,C),(1,2*k,0,1)); continue
        if 2*C < -B: A,B,C=act((A,B,C),(1,0,-2,1)); continue
        if 2*C <  B: A,B,C=act((A,B,C),(1,0, 2,1)); continue
        return A,B,C
COS=[(1,0,0,1),(0,-1,1,0),(1,1,0,1),(1,0,1,1),(0,-1,1,1),(1,-1,1,0)]  # PSL2(Z)/Γ(2)
# negative (16) set = {reduceP(act(f,g)) : f reduced of disc -4p, g in COS, U,K≡3 (4), B≡0 (4)}; size == h(-4p)
```

---

## S1 — recheck of §§12–13 and §0 at `79e23c78d`

Scope: a recheck of fixes F1–7 and of the label. There were no new experiments and no re-audit of §§6–11; for those I rely
on the full-chain audits Opus E and Opus F §S1 cited in §0. The new §13 **Assessment** subsection was read only to confirm
that it is labelled Assessment and is not used; its content is not audited.

**Verdict at `79e23c78d`: ACCEPT.** The label **PROVED rel. the named round-2 inputs** is appropriate for (14) and §13. For
the §12 density corollary it is appropriate relative *additionally* to Duke 1988 Thm 1(i) and the classical form–ideal
correspondence. Three optional nits remain (below); none blocks.

| fix | status at `79e23c78d` |
|---|---|
| F1 §0 | **Done.** The "Extensions" paragraph states (14), the density-one statement (proportion at each growing p, explicitly not almost all primes) and §13. The Label names Duke and the form–ideal correspondence for the density corollary only; (14) and §13 are declared independent of both. The Review line cites this audit, with Assessment excluded. The STATUS delta carries an optional extension clause. |
| F2 exact h | **Done, and the proof is correct.** A nontrivial χ₄ genus character on the class group gives exactly h/2 negative classes. Each negative class has a basis with Gram I mod 2: lift an orthogonal F₂-basis through the surjection SL₂(ℤ)→SL₂(F₂). Two such bases differ by O(I) over F₂, which is {I, swap}, because (1,1) has norm 0. Their roots therefore differ by Γ(2) or SΓ(2). Since P is an open Γ(2) fundamental region with SP=P, the only representatives are x and Sx, both in P. Total = h, matching my earlier exact replay. |
| F3 additive error | **Done.** The note states the necessity explicitly, cites `UNWIND` §2 (`|b₀|=log p` on common slits), and adds "Q_i nondecreasing by the nested tests" with the pigeonhole starting from i=1. |
| F4 "both" / EXIT | **Done.** The text now says "replace **both** cells". EXIT is moved to a separate interface paragraph marked "not needed for (14)", with its own review pointer. |
| F5 common slit in §13 | **Done, and checked.** The columns `(z−Ul, zl−K)` and `(−U,z)` have determinant −p, so the image of an f vertical is a primitive determinant −p line in g, not a Farey side. `zl−K` is odd, hence nonzero. It lies in `(−p,p)` by `p=K(U−z)+z(K−z)>K` and `zl−K≤p/(dz)+O(z)`. Also `gcd(U,z)\|p` with `0<z<p`. |
| F6 Duke | **Done by stating the input in the note.** The archived extract is unchanged. The required input is spelled out: fixed convex boxes with piecewise smooth boundary, compactly inside the interior of F, normalized measure `(3/π)dxdy/y²`, all classes, no rate, no genus. The argument now uses a *lower* bound on finitely many disjoint closed boxes of total area >1−α. That is cleaner than a cusp-tail upper bound and correct; the bounded multiplicity 2 converts classes to matrices. |
| F7 links | Integration item; nothing changes in the note. REDUCE, STRIP and EXIT are now pinned with review pointers. Their presence at export is still the orchestrator's check. |

**Optional nits (non-blocking):**
* **(a) §12, "they differ since z=0 would give UK=p with both factors 3 mod 4".** The correct reason is primality: UK=p
  forces {U,K}={1,p}, and both are 1 (4). A product of two numbers ≡3 (4) can be ≡1 (4).
* **(b) §12, the removal of neighbourhoods of the finitely many center points "by Duke".** If such a point projects onto ∂F,
  no box compactly inside int F covers it. The simplest phrasing is to shrink the first-step boxes to avoid these finitely
  many projected points (a measure-zero change), keeping area >1−2α. This is equivalent and needs no new input.
* **(c) §0 "Extensions".** Add "for all sufficiently large p" to the (14) sentence, as in §12.

**Label assessment.**
* (14) and §13 use only the §§6–11 machinery, at A=1 and with a single terminal leg, plus §4's bounded-digit geometry. The
  two full-chain audits accepted §§6–11 after correction, and this audit accepts the deductions. So **PROVED rel. the
  §0-listed inputs** is warranted. It is ineffective and not uniform in ε, and it is internal review only.
* The density corollary is PROVED relative to Duke 1988 Thm 1(i) in its fixed-box form and to the form–ideal
  correspondence for the genus step; it does not depend on genus equidistribution.
* The §13 Assessment is correctly labelled and correctly excluded from the claims.

Triage is unchanged: these extend the round-2 RECORD on the odd-winding relaxation, at most the one optional STATUS clause,
with no separate row. No ES or winding-one content.

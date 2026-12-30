# REVIEW — z133 CRUX (commit 52017bc0f), independent hostile review (Opus, Claude lab)

Target: `git show 52017bc0f:notes/z133/CRUX.md` (the commit touches only this note; no scripts/data).
Reviewer: Claude Opus (author: Astra/GPT). No changes to the work.

## Verdict: **ACCEPT-WITH-FIXES** — mathematics correct as stated; novelty and triage must be downgraded

Not a CLAIMED proof of ES; no existence statement is made, and none is implied. No major mathematical flaw found.
The principal defect is **priority**: z116 `notes/z116/WINDSEMI.md` §§12–13 already contains (i) the collision
recursion (its (16)), which is the §3 classification in other coordinates, and (ii) a theorem (≤2 unordered Type II
triples per inverse class `[q]={q,q⁻¹}`) that implies the §2 privacy theorem at once and is strictly stronger.
(This agrees with the parent's caveat; I checked it against the z116 text at 52017bc0f.)

## 1. Line-by-line check (hand)

**§1 setup.** `kAB=x(A+B)`, `k=4x−p≡3 (4)`, `(x,k)=(x,p)=1`; `p/4<x<p/2` (k>0; `k/x=1/A+1/B≤2`, strict by parity) ✓.
`p∤n`: valuation argument (also handles `p|A`, since then `n≡−1 mod p`) ✓. Type I p‑slot has `p|4A−1` (and `p∤A` by
valuation −2) ✓, so no p‑multiple is in both types ✓. `A≠B` (would force `k|2`) ✓.
(1): `x|AB`, `k|A+B` by coprimality so F integral; `E=A²/F=Ak−x=nx−pA` ✓. (2): `nk=4Ak−k=p+4E`; `nm=16AB−4(A+B)+1
=4F(4x−k)+1=1+4pF` ✓. Converse: verified `AB=xF` (via `E+pA=nx`) and `A+B=Fk` (via `4EF=4A²`), `k≡3 (4)` from
`nk≡p`, `m≡3 (4)` so B integral ✓. (3): `gz|A` from `gz²|A²`, g squarefree (prime‑by‑prime, `v(g)=1 ⇒ v(A)≥v(z)+1`) ✓;
x, pB formulas ✓. Jacobi: each prime `q|A` has `(q/n)=+1` (reciprocity with `n≡−1 mod q`, `n≡3 (4)`; `n≡7 (8)` if
`2|A`), so `(p/n)=(−4E/n)=−1` ✓.
**Filter (4).** `4E≡u`, `4F≡v`; `min(4E,4F)≤n+1`, equality iff `E=F=A` iff `u=v=1` (no multiple of 4 in `(0,n)` is ≡1) ✓;
otherwise the smaller is `<n` (4E even, n odd) and equals its residue ✓. `4r|(n+1)² ⇔ 4r|(D−1)²`: `D(n+1)=D−1+uv`,
`(D,4r)=1` (D odd, `Dn≡−1 mod u`), cross term `2(D−1)uv≡0 mod 4u` and `u²v²≡0 mod 4u` ✓. Distinctness of the two
orientations ✓. Hence fibre at a p‑slot ≤2 (as SIGNED_REFACTOR §5; z116 §12).

**§2 privacy theorem.** n>p ⇒ `u=n−p≡2 (4)` ⇒ ≤1 completion ✓; so doubles have `n,m<p`, `A,B≤(p−1)/4<x` ✓;
`E_A=Ax/B>A`, `E_B=Bx/A>B` ✓ (note `F` is symmetric in A,B). Other completions are the small splits, `E′≡E mod n` ✓.
(5): I recomputed `4E_A/n+4E_B/m=2k−p(n+m)/(nm)=k+(2p+k)/(nm)` and `Am+Bn=F(2p+k)`, so equal to
`k+(A/n+B/m)/F` ✓, with `0<(A/n+B/m)/F≤2/3` ✓. LHS ∈(0,2) (`4E′<n+1`, even vs odd ⇒ ratio <1) ✓. RHS mod 4 lies in
`(3,3⅔]`, disjoint from (0,2) ✓. Matching corollary ✓ (two triples sharing two denominators coincide).
**Type I part.** s>p/2 exists ✓; Type II excluded by `x<p/2` ✓; `H≥3`, `H≡3 (4)` ✓; interval‑length bound
recomputed: `< [4/(p(3p+1))]·p²(3p+1)/(2(6p−2)) = p/(3p−1) <1` ✓. (Already in WINDMILL §2.7 Thm 7, signed, `z>2t`.)
**Simultaneous choices.** ⌈r/2⌉ trimming ✓; two‑option orientation (paths, cycles, double edges; in/out edges use
different options because each option is in ≤1 conflict) ✓; spanning‑tree generalisation ✓ (sketchy but correct).

**§3 recursion.** `D≡−σ (4)`; `16(A²−ef)=4M(A−d)` so `Q=(A−d)/4∈ℕ` ✓; `ef=DQ+d²` expanded ✓; `e,f|Q` (units mod M) ✓;
`d=0 ⇒ σ=−1, D=1, A=4ef` = starts ✓. Descent: `e,f>D` (from `f≤Q`) and `D≥4d−1≥3d` ⇒ new entries `<d/3` ✓; new
modulus `D|16e′f′−1` via `16d²≡16ef≡1 mod D` ✓; inverse well defined, `Q′=A²Q/(ef)` integral (`e|Q`, `f|A²`) ✓,
`e′|Q′`, `e′|A′²` (`A′≡A mod Q′`) ✓, `d′=A` ✓; descent injective, so states are disjoint chains from starts ✓.
Invariant `Q²/(ef)=λ`, `Q′=Q+λM`, `S=Q/λ` obeys (6) in the stated update order ✓; ratios alternate, giving (7) at
even indices (σ=−1) ✓. (8): F's differ by `nQ/e=nb`, E's by `nQ/f=na` ✓. Note A, S depend **only on λ**, and in
fact `4λ|A` (stronger than "4|A"). **Base (10)** = `R`‑triple `(u,B,C)=(4a,k,b)` of FRONTIER §2.1 ✓; `u+B` odd so the
even endpoint is unique ✓; base matches ↔ unordered (★) hits with `4|even endpoint`, ≤R(p)/2 ✓.

**§4.** `S_{i+1}≥16λS_i`, `n_i≥(16λ)^{i+1}−1` ✓. λ≤p^{1/4}: `Σ τ(λ)·log p` ✓. λ>p^{1/4}, i≥2: `n≫p^{3/4}`, k≪p^{1/4}
fixes x, `S|e|x²` ✓, S strictly increasing in λ at fixed i ✓ ⇒ (11) ✓ (crude; heuristically N(p)=O(1) typically).
(12): `n_2=1024λ³·4+…` (A₂=1024λ³+192λ²+8λ, A₂(1)=1224 ✓) so i=2 costs `T^{1/3}log T` per dyad, i≥4 `T^{1/5}log²T`,
each class `≤P/n` since `n<p` ✓; geometric sum ✓. The edge‑count identity "distinct p‑multiples = 2·#II − base −
N(p)" ✓.

**§5 controls** all recomputed by hand and/or machine: 8521 (prime, ≡121 mod 840) triples ✓; 679249 (prime,
≡529 mod 840) chain `(4,1,−1),(68,16,+1),(1224,289,−1)`, `4895|680405` (=4895·139) ✓, `16·289²−1=4895·273` ✓;
241 (`u=4,v=2,D=1`, x=69; triple (69,482,33258) verified), 409 (k=59,x=117), 2521 (`−1/p≡44`, `4895…` n=87 | 2697),
3361 (`−1/p≡20`, 99|3861) ✓. lcm/Dirichlet remark ✓ (gcd(4895,840)=5, residues agree mod 5).

## 2. Machine replay (EVIDENCE; Python via uv, `ulimit -v 2000000`, each run <45 s, scratch `mktemp -d`)
* Full Type II enumeration at every prime `p≡1 (4)`, `p<3000`: fibre ≤2 everywhere; **0** triples with both p‑slots
  shared; 229 shared slots, all identified by the recursion; predicted set (all base ★ hits with 4|endpoint plus all
  even‑index chain hits with λ<40, i≤6) **equals** the observed shared‑slot set at every prime (0 mismatches); (8)
  triples checked exactly with `Fraction`; `x+a=4abk` ✓. No nonbase hit below 3000.
* p=8521: 19 Type II, 1 edge, exactly the §5 pair. p=679249: 73 Type II, 7 edges, none both‑shared; A=1224 pair
  matches §5 (x=169847/169848, cofactors 719352/40103); all A divisible by 4 (one nonbase, six base).
* All positive solutions (Types I and II) at all primes `p≡1 (4)`, `p<400`: every solution has a private
  denominator, every Type II a private p‑slot (0 failures).
Not checked: the cited interface claims (ROUTE §1, MICRO §5, FREESLOT §1, FLOW §18.1, WILD (1), LIFT/SMALL/LAST/HINGE
comparisons); the z79 R‑bound (taken as cited); no sweep for the least nonbase prime; §2 spanning‑tree remark not
machine‑tested; z116 §13's own proof not re‑audited (only its statement and its implication for CRUX).

## 3. Substantive critique
1. **Priority (required fix).** z116 WINDSEMI §12 (16) classifies all collisions of two divisors of `C²` in one
   residue mod `q=4C−1` by iterating `(a,c)←(a,c+4Da)`, `(a,c)←(a+4Ec,c)` from `(0,1)`, start `C=4DE` — this is CRUX §3
   with `(D,E)↔(a,b)`, `C↔A`. Spot check D=E=1: z116 gives C=4, 1224 (=72·17), matching CRUX even indices
   4, 1224. z116 §13 Theorem: ≤2 Type II triples per inverse class; triples sharing a p‑slot `pA` share the class
   `[n]`, and since `nm≡1 mod p` the B‑partner is in `[m]=[n]` too, so a doubly shared triple gives three in one class —
   contradiction. Hence CRUX §2's theorem, its "matching", and "We exclude those stars in the positive graph" are
   **corollaries of z116 §13** (cross‑reviewed, `data/z116/xreview/REVIEW_WINDSEMI.md`). The Prior comparison omits
   z116 entirely. What remains genuinely new (Assessment): a short size/mod‑4 proof of the privacy corollary (vs. z116's
   word combinatorics); the λ‑only chain (6)–(8) with explicit triples; the ★‑base bijection; the counts (11)–(12);
   the two‑option orientation lemma. The new proof is nice but does **not** recover z116 §13's stronger per‑class bound.
2. **Relevance.** The note is honest that this is a matching on *available* solutions with no first‑acceptance
   mechanism (B2 untouched). I agree; nothing here restricts a putative counterexample prime (empty matching is
   consistent). The p^{1/4+ε} bound is a crude upper bound on a quantity that is typically O(1); it does not bear on R.
3. **Precision.** (12) says "such moves"; it is only valid for **nonbase** moves (base terms give ≍P log per dyad).
   "Equivalently" in §0 holds only given the fibre bound ≤2. §3 reuses `b` (local factor vs. §1 modulus `4gz`);
   rename. "all such A are divisible by four" can be strengthened to `4ab|A`.
4. **Form.** Dense and jargon‑heavy in the Pointwise interface and F‑screen rows (e.g. F2 "§5 includes 241, not 131
   outside the class", §5 "why a small nonbase label cannot just be ignored in a density claim" are opaque). Labels
   are fine: PROVED elementary (divisor bound), §5 relies on Dirichlet only for the infinitude remark.

## 4. Required fixes (by location)
* §0 Result/Prior comparison: add z116 WINDSEMI §§12–13 as earlier source of the collision recursion and of privacy
  (as a corollary of ≤2 per inverse class); delete/requalify "We exclude those stars"; list only the items in 3.1 as new.
* §0 Triage: **RECORD → NULL/DATA** (structural, non‑existence, largely prior). STATUS delta: **none**. At most merge one
  clause into the existing FRONTIER §6 z116 WINDSEMI line ("z133 CRUX: short mod‑4 proof of positive privacy; nonbase
  collisions `≪_ε p^{1/4+ε}`, base = ★ with 4|endpoint").
* §4 (12): say "nonbase". §0: qualify "Equivalently" by the fibre bound. §3: rename local b; optionally `4λ|A`.
* Review line: cite this file.

## 5. Triage recommendation
NULL/DATA (WAVES line; optional FRONTIER §6 merge). Not STATUS‑worthy: a number theorist reading only STATUS loses
nothing, and the core statement is already implied by z116 §13.

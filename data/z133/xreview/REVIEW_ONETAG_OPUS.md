# ONETAG — independent hostile cross-lab review (Opus 5.5)

Target: `notes/z133/ONETAG.md` at `1f8b93247` (lane diff `64dabdfcc..1f8b93247`: this note only, no scripts or data).
Reviewer: Claude Opus 5.5 side agent `z133-ronetag`, reviewing Astra work. Inspection only; the note was not edited.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §§1–6. The fixes concern labels, scope and provenance. The triage NULL and STATUS delta none are correct. No CLAIMED proof of ES or of any listed relaxation; nothing to escalate.

## 1. Coverage

Read line by line: ONETAG §§0–6; z132 QUADRATIC §§0–6 and SMOOTH §§0–8 at `64dabdfcc`; REFRESH §§0–4 at `d1473cfc5` (branch `side-agent/z133-refresh`).
Hand-checked: every displayed bound in ONETAG §§1–5 and the counting and scale steps of §6. The specific checks are listed in §2.
Replayed: toy exact identities (§3 below).
**Not checked:** the proof internals of the QUADRATIC grid lemma, which I took at its interface (it was reviewed by QUADRATIC A, B, C and E); MESH §3 Bonferroni transfer; SMOOTH §4 forward supply and (9) beyond its stated exponents; INTERSECT, SIDESTEP, MANY and CHARGE; REFRESH's own conclusions, which have no review; truth of (A), (A′) or (B); priority. Nothing asymptotic was verified numerically.

## 2. Line-by-line findings

**§1 (setup and transfer).**
* Checked: `2^{ω(P)}=L^{log 2+o(1)}` (ω(P)=J+⌈w^.3⌉, J∼w); `Q=p^{.05+o(1)}`; `KP=p^{o(1)}` by SMOOTH (5) and at most 100w medium marks; `(K,P)=1` from the §2 omissions.
* The Type II transfer is QUADRATIC/SMOOTH §7 verbatim. I re-derived it: `4g(p+4gu²)≡F_g(c)` mod `4A−1`, `k≡3` mod 4, `x=AV`.
* (4) follows from `16s²F_f(b)=(4bs)²+64pfs²`. Correct.

**§2 (the bound (2) and the adaptive version).** Correct.
* A fifth element forces two outputs with the same q-root and the same l-root (pigeonhole on at most 2×2 pairs).
* B>1 because `EqPl>2X`. The cofactor `m` is nonzero, so the count of admissible `m` is `≤2·(bound)` with no `+1`.
* `|m|≪B/(ESl)` uses `qP≥QP≍XS`. For B>1 the m-range can be empty, and then it contributes nothing.
* At t|B, `c−d≡±2z_t` gives `2^{ω(B)}` units. Here `t∤m` is forced, so q is determined mod B.
* BT applies with modulus `KB≤KP=p^{o(1)}`, and `B/φ(B)=1+O(w L^{−10⁹})`. Summing `2^{ω(B)}` over B|P gives `3^{ω(P)}`.
* (3): `|C(q)|≤2^{ω(P)+1}`. The model-scale comparison `M(Pl)≍Q/(Lφ(K))·e^{σ_i}2^{⌈w^.3⌉}·ρ_g(l)/l` is correct, and the note correctly says that (3) controls only multiplicity.
* Adaptive version:
  * the q-roots of (4) mod l are units by the omission of factors of `1+64pfs²`;
  * the factor is `2/(l−1)` per unmarked l;
  * `3^{ω(P)}/(ES)=L^{log 1.5+o(1)}` against `∑_{l≥L^{10⁹}}1/(l(l−1))` leaves a margin far below `L^{−100}`.
* As the note says, the root location at q is never used. Only `q|c−d` is used.

**§3 (deletion on the forward population).** Correct.
* Each forbidden l has `|C_l(q)|≤4`, so at most 400w outputs are excluded. The grid lemma on `V_i` gives `≫e^{σ_i}≫400w` outputs (fixed length: `2^Jδ_arc≍e^{σ_i}/16`).
* Cost: `∑_{P split}∑_{s,g} L^{−20}·XS/(PL) ≤ X S² 2^{d}L^{−20+o(1)}=X L^{−18.6+o(1)}≪XL^{−17}`. This is far below (7), whose size is `(X/D)L^{−I₀−o(1)}`.
* *Provenance:* this is exactly QUADRATIC's "alternative spacing handoff" (`76a629a19`), which QUADRATIC §0 lists as **not re-audited**. I re-checked its arithmetic here (fix F2).
* Minor: `∑_{P split}1/P≤∑Λ(P)` needs only Mertens-type block masses, not GRH. Citing SMOOTH (17) is harmless over-citation.

**§4 (removing shared primes from (A)) — the main claim. Correct.**
1. In the one-tag case every medium mark in a majorant class `(K,v)` puts q in a root class of (4), so `l|F_f(b)`. On (1)-tuples, therefore, `l∤F_g(c)`.
2. Removing K's primes from `Z_ε` changes only the centering, by `≤∑_{l|K}2/l=O(wL^{−10⁹})=o(T)`. The deviation is still `≥T` up to `o(T)`.
3. The pointwise chain is `1_t·1_{(1)}·1_{nonreg} ≤ ∑coef·1_{(K,v)}·1[Z′_ε≥T′] ≤ ∑coef·1_{(K,v)}Z′^{2k}/T′^{2k}`. After that, (1) is legitimately forgotten.
4. Every U in the expansion is off KP. So (A) for `(U,KP)=1` suffices, and the model moment off KP is at most the old one.
5. QUADRATIC §1 lists §4 as the **only** use of shared-prime (A), and §§3,5,6 use only `H(P)≪M(P)` and (B). (6) is an upper bound over all tuples, so it holds on the (1)-subset.

Hence the reduction is valid at the stated conditional level. **Value:** it removes the digit-coincidence (overlapping-moduli) part of (A). It does **not** touch the large-discriminant core: (A) still needs relative error `e^{−w^.99}` at U containing a medium prime `>e^{σ_i/4}`. The note says this honestly ("Not a proof of the required two-sided discrepancy").

**§5 (simultaneous separation). Correct, and the sharpest new lemma.**
* If `l>2X`, collisions are impossible. Three outputs with the same q-root have pairwise distinct rows, because `EqP>2X` also holds at the REFRESH scales (`ESX_{i−1}≫X`).
* With three binary rows, exactly one row is odd at each non-constant prime. Pairwise distinctness then forces at least two nonempty groups.
* The CRT decomposition `Z₁+Z₂`, `Z₁+Z₃` is correct, and the group-1 term is shared. The `Z_j` depend only on q mod `B_j`, so they are independent and each has a uniform unit numerator.
* `P(‖Z₁+Z₂‖≤2A₀/l)≪A₀/l`: the numerator is a nonzero unit mod `B₁B₂>1`, so there is no rounding term.
* The conditional bound is `≪A₀/l+1/φ(B₃)` with `B₃≥Y`.
* Sum: `8^{ω(P)}=L^{3log2+o(1)}`, `A₀=L^{−log2+o(1)}`, `∑_l A₀/(lY)≪A₀ w/Y`. This gives `≪L^{2.08−0.69−10⁹+o(1)}`, far below `L^{−100}`.
* The q-root never enters the differences, and the union is over l and rows **before** BT, so the statement holds simultaneously in l. l may divide K because no q-digit at l is used.

**§6 (bans, disjoint lists, growing length).** Correct at sketch level.
* *Lengths:* REFRESH gives `σ_2=w^.98τ`, so `w^.98=o(σ_i)`. The grid parameter `m≈2e^{500}w^{.02}/τ` has `m²=o(w)`.
* *Double-key exclusion:* it is needed, because offers `(s,g)`, `(s,g′)` share the label `4bs−1`.
  * Exponent: per block `log((hw/4)^j/j!)−hw = −2jlog2−hw𝒟(a)+O(log)`, giving `−2Jlog2−B_i+O(w^.98)`.
  * After `S·4^{d}` choices the normalized cost is `L^{−log2+o(1)}`. Since `I₀=.386<.693`, this is negligible against the budget `L^{−I₀−o(1)}`.
  * `χ_{gg′}` is nonprincipal for distinct squarefree keys.
* *One s per banned prime:* `l|4bs−1` fixes s mod l, and `s≤S<Y`. So each banned prime kills at most one offer after the exclusion, and `e^{.5σ_i}=o(e^{.6d_{i−1}})`.
* *Candidates lost per ban:*
  * parent and (1) primes: at most 2 classes × 4 each, off Pq because they are medium and `<q`, and off P by (4) or by the offer deletion;
  * individual bans: at most 4 each.
  * The total is `O(e^{.5σ_i}+w)`, against at least `e^{.9σ_i}` candidates.
* *REFRESH modification:* removing K's primes changes `Z_c` by `O(w log w/Y)`. The `G_*/3` threshold keeps the order of (6).

## 3. Replays

Scratch directory `/tmp/onetag_rev.pYSXZo/replay.py`. Run as `uv run --offline --no-project --with sympy`, under `ulimit -v 2e6`, in under 90 s, one process. Exact arithmetic on a toy instance: p=1009, g=3, E=7, P=11·17·23·37 (split for −4pg), q prime in (400,3000] split, `X=⌊EqP/2⌋−1`, split l<200 off P. All checks passed:
* (4) identity: 2000/2000 random (b,s,f).
* §1 transfer (integrality, `k≡3` mod 4, `x=AV`): 6176/6176 random instances.
* §2: 126/126 colliding pairs in `C_l(q)`. In each, B>1, `c−d=Eql(P/B)m` with m≠0, `Δ≡±2z_t` at t|B, and q mod B was recovered by the stated formula.
* §5: 876/876 ordered triples (same q-root, same class mod l). In each, the rows were pairwise distinct, at least two groups were nonempty, `(c_j−c₁)/(EqlP) mod 1` equalled `Z₁+Z₂` and `Z₁+Z₃` exactly, and both distances were `≤2A₀/l`.
* Uniformity: over all units q mod `B₁B₂=11·(17·23)`, the numerator of `Z₁+Z₂` hits each of the 3520 units exactly once.

These replays check the identities only. They do not test the asymptotic sizes.

## 4. Required fixes (by location)

* **F1 §0 Label/Review, §§5–6.** The growing variant rests on REFRESH at `d1473cfc5`.
  * State that REFRESH has **Review: none** and sits on the unmerged branch `side-agent/z133-refresh`.
  * The REFRESH halves of the §0 Result ("also on the growing scales") and of §6 inherit that status.
  * The link `REFRESH.md` resolves only if REFRESH merges.
* **F2 §0 Label, §3.** Say that §3 re-derives QUADRATIC's alternative spacing handoff (`76a629a19`, flagged in QUADRATIC §0 as not re-audited), and cite this review for the cost arithmetic. Do not cite it as an audited input.
* **F3 §0 Result, §5 statement.** "At almost all q" is relative to the BT scale `Q/(Lφ(K))`. Lower-bounding the number of primes in the class for `K=p^{o(1)}` needs GRH (already among the inputs) or must be avoided. Write "all but `≪L^{−100}Q/(Lφ(K))`", or note that the GRH lower bound is used.
* **F4 §6 double-key exclusion.** Label it explicitly as a new sketch, relative to SMOOTH (9), MESH §3 even Bonferroni and the GRH masses of the three twists. State that it is an upper bound on integers b that does not require q prime. The no-hit factor uses the medium mass `(1−η)w`.
* **F5 §6 wording.** Define the "lists": the medium hit sets of `F_{g_k}(b_k)`, where `g_k` is the key used at the next step (key 1 at `b₁`; H is excluded). "Pairwise disjoint" then refers to `k=1..i`.
* **F6 (optional).** Drop "including Dirichlet GRH" from the §3 citation of (17) if only `∑1/P` is meant, or keep it as over-citation. Also note in §2 that (2)/(3) are superseded downstream by the adaptive version and §5.

## 5. Triage

**NULL** stands: it is a weakening of one open conditional input, (A) to `(U,K)=1`, plus a reusable internal separation lemma (§5). **STATUS delta: none.**

Optional FRONTIER §7 "Any fixed length" parenthetical, at the next export: "(A) needed only off the q-marks, z133 `ONETAG.md` §4". It does not change the barrier sentence ("even one extra medium prime … large-discriminant problem"). Do not promote any of this beyond CONDITIONAL. (A), (A′) and (B) remain open.

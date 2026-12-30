# Hostile cross-lab review — `notes/z133/UNIFORM.md` §§0–2 at 21e9cf5a8

Reviewer: Opus (Claude), side agent z133-runiform. Author lane: Astra (GPT). Scope: §0, §1 (the averaged spectral
transfer) and §2 (paying for the level subset) of `git show 21e9cf5a8:notes/z133/UNIFORM.md`. The diff
`64dabdfcc..21e9cf5a8` touches only this note (107 lines). It has no scripts or data, so nothing could be replayed;
all checks below are by hand plus one numeric algebra check. Later claims are out of scope.

**Verdict: ACCEPT-WITH-FIXES.** I found no FATAL or MAJOR flaw. The transfer of HN §9 (Cor. E:DI7, Prop. E:var,
Thm E:perd, Thm E:main(ii)) from the levels `4dq²` to the levels `mdq²` is correct in substance. Within the stated
range `4≤m≤L⁵`, (EFF) as stated in HN Thm A:eff implies exactly what the note uses. The required fixes concern
precision of labels, scope and hypotheses (R1–R7 below), not the mathematics.

**Triage:** RECORD candidate, confirmed for the lower half of the m/p transition. It upgrades STATUS §1A
"Matching lower side CONDITIONAL on (SEL_m)" to "PROVED rel. the same internal, unrefereed (EFF)/(B1)–(B5) chain as
the m=4 Type I theorem (STATUS l.45), plus MN4 §§1–3 and HN §§4–5". This review is one independent hostile review
from the other lab. It is not a published-record improvement, so one review meets the AGENTS §3 gate. Promotion still
inherits HN's caveat "needs expert scrutiny".

## 1. What I checked, line by line

### 1.1 Character, level and congruence group (checked)
* **Group.** MN4 §2.2 has `H_q=Γ₀(t)∩Γ(q)`, `t=md`, `(q,t)=1`. I re-derived that conjugating `u=w/q` gives
  `[[a,b],[c,d]]↦[[a,b/q],[cq,d]]`. Then `c≡0 (t), (q)` together with `(q,t)=1` give `cq≡0 (tq²=M)`; the converse also
  holds. So `G_{M,q}={γ∈Γ₀(M): γ₁₁≡γ₂₂≡±1 (q)}`. The cusp ∞ has width 1, and the group contains `Γ₁(M)`, so it is a
  congruence group. The quotient `Γ₀(M)/G_{M,q}≅(ℤ/q)^×/±1` is surjective via `γ₂₂ mod q`: CRT works because
  `(q,t)=1`. The spectral decomposition is therefore over **even χ mod q** on `(Γ₀(M),χ)`. That is HN's structure with
  `2q→q` and `4d→md`.
* **Level input.** Cor. E:DI7 needs a modulus `q₀` for χ, levels `M≤M₀` with `q₀|M`, `M₀≥q₀`, and `t,Y≥1`. With
  `q₀=q`, `M=mdq²`, `M₀=2mDq²`: `q|M` is trivial and `M≤M₀`. For fixed `(m,q)`, `d↦mdq²` is injective, so each level
  is counted once. The note correctly warns against `4⌊md/4⌋q²`, which would need multiplicities. By positivity any
  subset of levels is allowed, and E:DI7 and Thm A:eff are stated for arbitrary subsets.
* **(EFF) covers this case.** Thm A:eff/hyp:eff give E:DI7 with `C_ε≤exp(exp(A₀/ε))` uniformly in `q₀` and in even
  χ mod `q₀`, at level `M=q₀q'`. Here `q'=mdq`. No divisibility by 4 and no coprimality `(q,M)=1` enter E:DI7 or the
  appendix (`S_χ` sums over `q'∈(Q,16Q]` at level `q₀q'`). Only even χ occur, as R122 requires. (B4)
  (`σ_j≤1/4`) holds for `(Γ₀(M),χ)⊂L²(Γ₁(M)\ℍ)` because `Γ₁(M)⊇Γ(M)`.
* **Reflection.** Conjugating by `diag(1,−1)` sends `[[a,b],[c,d]]` to `[[a,−b],[−c,d]]`. This preserves `Γ₀(M)` and
  `χ(γ₂₂)`. Directly: `ũ(z)=u(−z̄)` satisfies `ũ(γz)=u(γ'(−z̄))=χ(d)ũ(z)`. It preserves σ_j and sends `ρ(n)` to
  `ρ(−n)`. The DI7 left side is a sum over an orthonormal basis of each eigenspace, so it does not depend on the
  basis, and the reflected basis gives the same bound. The note's "reflection preserves the multiplier" is correct.
* **Prefix weight.** The weight `w(u)=max(1,1/(πuY₀))` is used inside Abel summation, with Y in E:DI7 set to `w(u)`
  for each u. Two things make this valid: `Y_d∈[Y₀/√2,Y₀)` (because `t∈(T,2T]`), and `Y₀^{−1/𝓛}≤e` (because
  `𝓛≥log(2+1/(λ₋Y₀))=O(L)`). Then `√(uw)≤√u+Y₀^{−1/2}`, `∫Φ≪𝓛λ₋`, and the Schwartz-decay moment bound is uniform for
  `ε≤1/4`. This is HN Prop. E:var verbatim, with only the level set changed.

### 1.2 The arithmetic of (1)–(3) (checked by hand and numerically)
* `Σ_d #Λ_{d,m}(1)≪m^{1/2}D^{3/2}log=D√T·L` (MN4 §2.5). Cauchy–Schwarz then gives (2).
* Generic part: `λ/Y_d≍A√t`, and `Σ_d q^{1/2}/(MY_d)≍q^{1/2}Y₀^{−1}/(mq²)`. Also `λ^{−ε₁}≤N^{ε₁}`, because
  `1/λ≪q√T≤N` follows from `F'≪A√(mD)`, `q≤N^{1/50}` and `mD²<N/c`.
* Exceptional part: `λ₋M₀Y₀^{−1}≤2q²T·A√T`, `Y₀^{−1}=qF'√T`, `λ₋Y₀^{−3/2}≤A√T(qF'√T)^{1/2}`, and `M₀/λ₋≤N³`.
* The three final terms are `mq²(D/A)^{1/2}(1+λ)^{1/2}`, `m^{1/2}q^{3/2}N^{ε₁/2}F'^{1/2}/A` and
  `m^{5/8}q^{5/4}F'^{1/4}D^{1/8}A^{−1/2}`. With `F'≪A√(mD)` the last two are `≤m^{3/4}q²(D/A)^{1/4}(1+N^{ε₁/2}A^{−1/4})`,
  and `A≥N^{0.30}` makes the bracket `O(1)`. **Numeric replay** (scratch `mktemp -d`, uv, `ulimit -v 1e6`, 60 s):
  I drew 20,000 random parameter points with `L∈[50,150]`, `m∈[4,L⁵]`, `q≤N^{1/50}`, `A∈[N^{.3},N^{.9}]`, `D<A`,
  `F'≤A√T`. On every point the assembled bound was at most `√2`·(the note's three terms), and those terms were at most
  `1.0`·(its final form). The `√2` comes from `M₀=2Tq²`. A first run with `L` up to 400 overflowed doubles and was
  rerun in the smaller range; it was not a mathematical failure.
* Cusp margins. In (b2), `e=(a+b)/c>a/c`, so `A/E<c≤2^{k/2}≤N^{δ/2}` when `k≥2j`. In (b5), `f≥na/b`, so `A/F≲N^{β−1}`,
  which is `≤eN^{δ/2}` when `k'≤k/2`. In (b3), `min(e,f)≫A`, and `min(e,f)≤(ma²d+1)^{1/2}`. All three are correct.
  The first term of (1) is then `≪mq²N^{−δ/4}`. The m-loss is polynomial (`m` and `m^{3/4}`) and is absorbed by `L^B`
  because `m≤L⁵`.

### 1.3 §2 bookkeeping (checked)
* `Σ_{q≤Q}3^{ω(q)}q²≪Q³(log Q)²`, with `Q=N^{δ/64}≤N^{1/64}` (since `δ≤1`). The relative remainder is
  `L^B C_ε^{1/2}N^{2ε−13δ/64}`, and `2ε≤δ/32` turns it into `N^{−11δ/64}`.
* With `ε=w/64` and `w=128A₀/log L`: `C_ε≤exp(exp(log L/2))=exp(√L)`, so `C_ε^{1/2}≤exp(√L/2)`. For `δ≥w`,
  `11δL/64≥22A₀L/log L`, which dominates `√L/2+(B+1)log L`. So the remainder is `≪1/(δL)`. "Sufficiently large N"
  here means roughly `log L≥512A₀`: effective, but astronomically large. That is the same as HN Thm E:main(ii).
* Strip `δ<w`: MN4 (b4) costs `(N/m)L/j` per layer for c-block j≥1 and `(N/m)L` for j=0 (MN4 (2b-0)). That is
  `(N/m)L log L` per layer. There are `wL+1` layers, giving `(N/m)L log L·(128A₀L/log L+1)≪A₀(N/m)L²`. This is within
  Thm I_m's `N L²/m`. (b4) needs `A,D≥N^{1/4}` (MN4 §3.3(a2)), which holds for `δ≤1/3`, and `w≤1/4`.
* MN4 §6 states that (SEL_m) enters only through Thm 6.2_m in (b2),(b3),(b5). Each such use is a sum `Σ_d|E_d(q)|`
  with Selberg weights, so (1) replaces all of them. Sieve dimension and `G(z)≥c h(2mcs)log z` (MN4 §3.5) remain valid
  with `κ=1/16`, because `z=N^{δ/128}≥exp(A₀L/log L)`.

### 1.4 Stress points that held up
* **Hidden density of the level subset.** The sum over all levels up to `M₀` pays `M₀/#levels≍mq²`, versus `8q²` in
  HN. This is exactly the factor `m` on the first term. Nothing is double counted, and no lower bound on the subset
  size is used.
* **ε-uniformity.** `B` and the implied constants come from E:var (which depends only on `φ,W`), from Thm 6.2's
  Sobolev step, and from the large sieve at the fixed exponent `ε₁=1/100`. None depends on ε. The weights are fixed
  across `d` and `q`, as compatible Selberg weights require.
* **Box/cell geometry.** `ψ_d=φ(x/λ)W(y/Y_d)` with `Y_d=1/(qF'√t)` reduces to `W(F'/f')·φ(−a/(qλf'))`. This is
  independent of d and q, as claimed.

## 2. Required fixes (all minor; none changes a theorem)

* **R1 (§1, notation).** `T=mD` collides with MN4's `T=L^{100}`, the low-D cutoff that §2 relies on implicitly
  through MN4 §§3.5 and 4. Rename it (for example to `𝒯`), or state the clash.
* **R2 (§0 Label and §2 ¶1).** "Regular spectral and arithmetic inputs" is too vague for a PROVED label. List them:
  * the Drappeau Prop. 4.7 large sieve at fixed `ε₁`;
  * the residual spectrum of congruence groups being only the constants (HN §9 cites this as a standard fact without
    re-verified locators);
  * HN §4 Sobolev duality and MN4 §2.1 separation on `G_{M,q}`, including orbifold points at q=1 (MN4 R117);
  * the HN §5 generic variance transferred as in MN4 §2.2, minus its (SEL) step;
  * (EFF) = HN App. A, which is itself relative to (B1)–(B5) and the TTL3 derivations. Some absolute majorants there
    were only shape-checked, and (B3) rests on Dr Lemma 4.2's proof sketch.
  * The arithmetic inputs: MN4 §§1–3 (internal review R117 only), MN2 Prop 3.2, MN3 Props 2.3 and 2.5, and TTL Thm
    8.1's cited inputs.
* **R3 (§1).** State the hypotheses of Prop. E:var and the variance proposition explicitly: `Y₀≤1`,
  `Y_d≤λ𝓛^{−3}` (from `A√t≥N^{0.3}`), `𝓛≥log(2+1/(λ₋Y₀))`, `M₀≥q`, q odd and squarefree, and `(q,2mcd)=1`.
* **R4 (§1/§2).** Justify restricting to `(q,d)=1`. The fixed-d sequence sieves only `ℓ∤2mcd`, so its Selberg
  weights vanish on q with `(q,d)>1`. Hence `Σ_d Σ_q` only meets `(q,d)=1`.
* **R5 (§2).** Say that the q=1 case of (1) also covers MN4 §3.5's main-term remainder `|r_σ(1)|`, which carries the
  weight `g(2mcd)≪(log L)³`. Also say that §3.5's denominator bound survives the change `κ=1/4→1/16`.
* **R6 (§0 STATUS delta).** Change "Matching order PROVED" to "Matching **lower side** PROVED (hence sharp order with
  MN2 Thm U, which is ineffective)". Name the same (EFF)/(B1)–(B5) footing as STATUS l.45. Then list the
  consistency targets for export:
  * STATUS l.64;
  * FRONTIER l.1175;
  * HN Remark E:mn4 (`paper/es-typei-heegner-note.tex:2128–2139`, "has not been checked");
  * MN4 §0, §5 and §6 ("Unconditionally the lower side remains MN3 Thm L'");
  * density paper §§8–9.
* **R7 (§2 strip).** Say that cells with `D≤L^{100}` and the bands remain under MN4 (2b-low)/§3.5 and do not change.
  Also cite (b4)'s condition `A,D≥N^{1/4}` (`δ≤1/3`) rather than only "k≤L/3".

## 3. Falsifiers and what would break it
The checks of §1.1 find no failure specific to this note. Such a failure would need, for example, levels outside
`{q₀|M≤M₀}`, a character not defined mod `q|M`, a non-congruence group, or repeated levels. The note's correctness is
otherwise tied to HN §9 and App. A: a flaw in E:var or (EFF) would break the m=4 STATUS l.45 theorem and this note
together. A non-polynomial m-loss would break the transfer, and none is present.

## 4. Coverage, and what I did not check
**Checked:**
* §§0–2 in full;
* HN §9 (lines 1721–2140) and App. A's statement, induction and conversion (lines 2312–2560), as they are used;
* MN4 §§0–2, §§3.4–3.5, §§4–6;
* HN's sieve-group and box-variance set-up (lines 614–722, 927–1060).

**Not checked:**
* the TTL3 derivation files (`scripts/ttl3_*.md`);
* DI and Drappeau against their sources;
* re-derivation of HN §§4–5 (Sobolev duality, generic variance) for `G_{M,q}`;
* MN4 §§3.1–3.3 arithmetic;
* MN2, MN3 and Thm U;
* HN Thm L:8.1's step 1–5 sieve proof.

No Lean. There was no replayable artefact in the commit; the one numeric check is described in §1.2.

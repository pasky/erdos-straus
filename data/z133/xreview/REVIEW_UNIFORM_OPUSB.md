# REVIEW_UNIFORM_OPUSB — independent hostile cross-lab review of `notes/z133/UNIFORM.md` @ `21e9cf5a8`

Reviewer: Claude Opus 5.5 (side agent `z133-runiformb`), reviewing Astra-authored work. Date 2026-12-30.
Object: `git show 21e9cf5a8:notes/z133/UNIFORM.md` (the only file in `git diff 64dabdfcc..21e9cf5a8`; no scripts or data).
Compared against: HN `paper/es-typei-heegner-note.tex` §9 (L1721–2140) and App. A (L2312–2600); `EXCEPTIONAL_MN4.md` (all, esp.
§§2.2–2.7, 3.5, 4, 5); `reviews/exceptional-mn4-review.md` (R117); `reviews/es-mn-short-note-referee-r3.md` (R120);
`paper/es-mn-short-note.tex` §9 remarks (L1871–1879, L2048–2057); `notes/z132/GLN.md`; `STATUS.md` §1A.
Scope as requested: §§0–2 of the note (there is no §3).

## Verdict

**ACCEPT-WITH-FIXES.** No FATAL or MAJOR defect found. The transfer (1) of HN Thm 9.x (`E:perd`, `E:var`) from levels `4dq²` to
`mdq²` is correct line by line, and §2's bookkeeping is a faithful copy of HN `E:main`(ii) with an extra `m≤L⁵` factor that is
absorbed. The fixes below are about form, explicit input lists and the downstream statement. **Not a proof of ES; no CLAIMED
item.** The result is a label upgrade for the lower half of the m/p density-transition order: CONDITIONAL on (SEL_m) becomes
PROVED relative to the internal, unrefereed HN (EFF) and MN4 arithmetic.

Triage: **RECORD (label upgrade of the existing STATUS §1A row)**. This review is one cross-lab hostile review. The work is
internal, not an improvement of a published record, so by AGENTS §3 one other-lab review suffices for promotion. Promotion still
needs the export fixes F1–F4.

## 1. What was checked, line by line

**(a) The cell inequalities (§1, para. 1).**
* (b2): `A/E ≤ 2c/3`, since `e=(a+b)/c` and `b≥a/2`. With `c≤2^j≤2^{k/2}≤e^{k/2}` this gives `(A/E)^{1/2}≪N^{δ/4}`. ✓
* (b5): `A/F≍N^{β−1}≤e·e^{k/2}` for `k'≤k/2`. ✓
* (b3): `F'=min(e,f)≤(ma²d+1)^{1/2}≪A√(mD)` and `λ≪1`. ✓ (MN4 §2.7.)
* In all three cells `F'≪A√(mD)` and `F'≥1`. ✓

**(b) Boxes independent of d.** In `u=(−a+i/√t)/(qf')` with `Y_d=1/(qF'√t)`, we have `y/Y_d=F'/f'` and `x/λ∝(a/f')(F'/A)`. Both
are free of d and of q. This matches HN `E:perd` (`Y_d=1/(2qF'√d)` is the case `t=4d`). The majorisation by boundedly many smooth
boxes is the standard upper-sieve device. ✓

**(c) Display (2).** MN4 Lemma 6.3_m gives `Σ_{d∈(D,2D]}#Λ_{d,m}(1)≪m^{1/2}D^{3/2}log(2mD)=D√T·L`. Cauchy–Schwarz then gives
`q D^{1/2}T^{1/4}L^{1/2}(Σ V_d)^{1/2}`. ✓ The per-d step `|E_d|≪q#Λ^{1/2}V_d^{1/2}` (Sobolev duality and Lemma 6.1_m) is
SEL-free, as HN says for m=4. R117 accepted it for orbifold `Γ₀(md)` (odd md, elliptic elements). ✓

**(d) Generic variance.** Start from HN (E:eq:gen) per d at level `M=mdq²`:
* `λ/Y_d≍A√t`, and `λ²/Y_d≍A√t·λ`;
* the large-sieve term is `Y^{-1}q^{1/2}M^{-1}𝓛^{1+ε₁}λ^{-ε₁}`;
* `Σ_d 1/M_d≤1/(mq²)`;
* `1/λ≪qF'/A≪q√T≤N^{0.4}`.

Together these give `Σ_d V^gen≪L^B[DA√T(1+λ)+m^{-1}N^{ε₁}q^{-3/2}Y₀^{-1}]`. ✓ The residual spectrum is constants only, since the
group is a congruence group; this is the same input as HN. ✓

**(e) Exceptional variance (3).** This is the crux, so I re-derived HN Prop. `E:var` with levels `{mdq²}`:
* `Y_d=1/(qF'√(md))∈(Y₀/√2,Y₀]` for `d∈(D,2D]`. ✓
* `σ_j≤1/4` (B4) holds for every congruence group and nebentypus. ✓
* `|(πtY_d)^{-s}|≪w(t)^{σ_j}` with `w=max(1,1/(πtY₀))`. This needs `Y₀^{-1/𝓛}=O(1)`, and `1/Y₀≤N^{1.1}` gives that. ✓
* `(DI7_ε)` (HN Cor. `E:DI7`, any set `𝓜` of levels `≤M₀` divisible by `q₀`) applies with `q₀=q`, `𝓜={mdq²}`, `M₀=2mDq²`. It
  only needs `q|M`, `M≤M₀`, `M₀≥q₀`, `Y=w(t)≥1`, which all hold.
* Positivity covers the sparse subset. No `4|M` and no density of the subset are needed. ✓

App. A Thm `A:eff` is proved by positivity over dyadic blocks `Q<q≤16Q` of `q=M/q₀`. So **any** subset is covered, uniformly in
`q₀`, χ (even) and `M₀`. `A₀` is absolute: `B_χ` does not actually depend on χ. ✓ No m enters (EFF) except through `M₀`, and only
as `(M₀t)^ε`. `M₀/λ₋≤N³` holds because `M₀≤N^{0.75}` and `1/λ₋≤N^{0.4}`. ✓

**(f) Combination.** I expanded the bracket of (3) times `Y₀^{-1}` and the generic part, took the square root, multiplied by
`qD^{1/2}T^{1/4}` and divided by `AD`. Five raw terms result:
* `q m^{1/2}(D/A)^{1/2}(1+λ)^{1/2}`;
* `m q²(D/A)^{1/2}`;
* `q^{3/2}m^{1/2}F'^{1/2}/A`;
* `N^{ε₁/2}q^{3/4}F'^{1/2}/A`;
* `q^{5/4}m^{5/8}F'^{1/4}D^{1/8}A^{-1/2}`.

They are dominated by the note's three displayed terms. With `F'≪A√(mD)` and `A≥N^{0.3}`, the last two collapse to
`m^{3/4}q²(D/A)^{1/4}(1+N^{ε₁/2}A^{-1/4})` and the first to `mq²N^{-δ/4}`. So **(1) holds as stated**. The only m-loss is the
polynomial factor `m` (versus `qm^{1/2}` under (SEL_m)).

**(g) §2 bookkeeping.**
* With `ε=w/64=2A₀/log L` we get `C_ε^{1/2}≤exp(√L/2)`.
* `Σ_{q≤Q}3^{ω(q)}q²≪Q³log²Q`.
* The exponents give `N^{-δ/4+δ/32+3δ/64}=N^{-11δ/64}`.
* For `δ≥w`: `(11/64)δL≥22A₀L/log L≫√L/2+(B+1)log L`. ✓
* `Q=N^{δ/64}≤N^{1/64}≤N^{1/50}` (`δ≤1`). ✓
* `1/log z=128/(δL)`. MN4 §3.5's `G(z)≥c·h(2mcs)log z` is uniform in the modulus (R117 checked). ✓

The strip `δ<w≤1/4<1/3` gives `A,D≥N^{1/4}`, so MN4 (b4) and §3.3(a2) apply. Each layer costs `Σ_{j≤ηL}(N/m)L/j+(N/m)L` (the
second term is j=0, MN4 (2b-0) trivial c-count). That is `≪(N/m)L log L`. Over `≤wL+1` layers the total is `≪128A₀(N/m)L²`. ✓

Unchanged and SEL-free: (b1) Weil, the bands, `D≤T`, (b2) with `k<2j`, (b5) with `k'>k/2`, §3.4 large c and §3.1. MN4 states that
(SEL_m) enters only through Thm 6.2_m in the spectral cells. Hence MN4 Thm 4.1 (I_m), Thm 5.1 (L″) and Thm 5.2 (lower half)
follow, with the same bound and constants enlarged by an absolute multiple of A₀. ✓

**(h) R117/R120 and HN repairs carried over.** All are respected:
* R118: `Q≤N^{1/64}`; the `(Y_d/λ)²≤1` drop; `𝓛≥log(2+1/(λ₋Y₀))`; `q^{5/4}`; `K≤2+log₂t`.
* R122: even χ only.
* R117: content-2 forms and orbifold weights inside Lemma 6.3_m and Sobolev; the (b3) `N^{-δ/4}` (not `−δ/2`).

R120 §5's statement that "an m-uniform transfer would give only o(1)" concerns HN Thm 1(i) with the unquantified constant. It does
not conflict with this (EFF)-based transfer.

## 2. Independent replay

Scratch dir `mktemp -d` → `/tmp/xrev_uniform.VjC30w/chk.py`. Run with `uv run --offline --no-project python`, `ulimit -v 1e6`,
`timeout 90`, one process, under 2 s. Setup:
* 200 000 random log-scale parameter points;
* `L∈[50,230]`, `4≤m≤L⁵`, `q≤N^{1/50}`, `α∈[0.3,0.99]`, `D<A`;
* `F'∈[max(1,AN^{-δ/2}),A√(mD)]`, so that the cell inequality holds.

The exact pre-simplification expression `qD^{1/2}T^{1/4}(ΣV^gen+ΣExc)^{1/2}/(AD)` was compared with the note's three-term display.
* Maximum ratio **1.49** (an absolute constant, as claimed).
* **0 violations** of the reductions to `mq²N^{-δ/4}` and `m^{3/4}q²(D/A)^{1/4}(1+N^{ε₁/2}A^{-1/4})`.
* `M₀/λ₋≤N³` was asserted at every point.
* The exponent `−16/64+2/64+3/64=−11/64` is confirmed.

This replays the algebra only, not the analytic inputs.

## 3. Required fixes (by location)

* **F1 (§0 Label, "regular spectral inputs").** Name the inputs exactly:
  * HN Thm `A:eff`, relative to (B1)–(B5) and the TTL3 derivations. App. A's own caveat: some absolute majorants are only
    shape-checked; C_W and B_W are not certified.
  * Drappeau's large sieve (HN (B:eq:large-sieve); Drappeau Prop. 1/(4.23)–(4.25)).
  * The congruence residual spectrum (Iwaniec §11, Huxley; locators not re-verified, per HN).
  * Selberg 3/16.
  * MN4 §§1–3 (R117), MN3 Prop. 2.3/2.5, MN2 Prop. 3.2/Lemma 3.5.
  * The sharp order's upper half additionally uses MN2 Thm U (ineffective).
* **F2 (end of §2).** "(1) replaces all uses of (SEL_m)" should become an explicit corollary: MN4 Thm 4.1, Thm 5.1 and the lower
  half of Thm 5.2 hold with the same bounds, PROVED rel. F1, for `4≤m≤L⁵`. For `m>L⁵` they are unconditional (Lemma 0.1). Also
  state:
  * the implied constants grow by an absolute multiple of A₀;
  * the onset N₀ stays absolute but is now at least `exp(exp(512A₀))` (from `w≤1/4`).
* **F3 (§2, strip sentence).** "These O(wL+1) layers per c-block cost in total" is garbled. Say instead: O(wL+1) layers, each
  costing `Σ_{1≤j≤ηL}(N/m)L/j` by (b4) (needs `δ≤1/3` and `D>T`), plus `(N/m)L` for c=1 by MN4 (2b-0). Also list the
  SEL-free parts that are left unchanged ((b1), the bands, `D≤T`, (b2) with `k<2j`, (b5) with `k'>k/2`).
* **F4 (STATUS delta, consistency).** The candidate replacement should:
  * say "matching **lower side** (hence sharp order, with Thm U for the upper half)";
  * keep the scope "`m≤L⁵`; `m>L⁵` unconditional";
  * replace or demote the GLN candidate sentence of STATUS §1A L65 to "separate route via (SEL_m)".

  List the export edits owed under AGENTS §5:
  * FRONTIER §5/§7;
  * `paper/README.md`;
  * `paper/es-mn-short-note.tex` Remark at L1871–1879 and Problem 2 at L2048–2057, which still call the m-uniform (EFF) transfer
    open, plus the labels of Thm 9.2–9.3/Cor 9.4(a);
  * HN Remark `E:mn4` (L2128–2139, "has not been checked");
  * `notes/z132/GLN.md` §2 ("first task on resumption").
* **F5 (nits).**
  * The link `#L1781` should be `#L1784` (Cor. `E:DI7`).
  * §1 writes the shifted line as `σ_j+1/(CL)`, HN as `σ_j+1/𝓛`; this is harmless but should be harmonised.
  * In "(q,2mc)=1, restrict d to (q,d)=1", note that HN `E:var` needs `(q,2d)=1`. It holds here because q is odd.
  * Optional: add a replay of §1's exponent algebra (as in §2 above).

## 4. Challenges considered and rejected

* *Is the "sparse subset" exploited illegitimately?* No. DI Thm 7 and Drappeau Lemma 4.10 are sums of nonnegative terms over all
  levels `≤M₀`. The price of sparsity is that the `M₀` term is paid in full, i.e. a factor `~mq` over the subset size. That price
  is exactly the polynomial m-loss, and `N^{-δ/4}` with `δ≥128A₀/log L` kills any `L^{O(1)}`.
* *Hidden m in (EFF)?* No. The constant is uniform in `q₀`, χ and `M₀`; m enters only via `(M₀t)^ε≤N^{3ε}`.
* *Could m≥L⁵ or a large q break (1)?* m>L⁵ is not used (Lemma 0.1). Only `q≤N^{1/64}` is needed, and the assumed `q≤N^{1/50}`
  covers it.
* *Is the main term (not just the remainder) inflated by the enlarged level set?* No. The note itself warns against enlarging the
  masses. The main terms are MN4 §3.5's unchanged `h`-gain masses.
* *Does the strip still lose a log?* No. `w≍1/log L` exactly cancels the `log L` of the c-block BT sum, as in HN for m=4.

## 5. Not checked

* HN App. A/TTL3 derivations of (EFF), DI/Drappeau originals and the Iwaniec/Huxley locators. These are taken as black boxes, as
  the note does.
* Sobolev duality and the resolvent-kernel step for orbifold levels (relied on R117).
* MN4 §3 arithmetic internals beyond the cited statements.
* Lean (none exists).
* The density-paper text beyond the cited remarks.

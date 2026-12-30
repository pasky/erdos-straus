# Cross-lab hostile review: `notes/z133/UNIFORM.md` at `def434d3b`

Reviewer: Opus 5.5 (Claude), side agent `z133-runiformd`. Author lane: Astra (GPT). Date: 2026-12-30.
Object: `git show def434d3b:notes/z133/UNIFORM.md`, §§0–6 (187 lines). `git diff 21e9cf5a8..def434d3b` touches only that note.
It adds §§3–5 and edits §1. **No scripts or data are in the range.** Every source cited below is identical at `def434d3b` and
in this checkout (`git diff --quiet` was checked per file).

**Verdict: ACCEPT-WITH-FIXES.** All fixes are minor or editorial. There is no FATAL or MAJOR defect and no claimed proof of
ES.
**Triage: RECORD.** This is a label upgrade of the STATUS §1A row "Density transition for m/p": the matching lower side goes
from CONDITIONAL on (SEL_m) to PROVED rel. internal HN (EFF) plus the listed inputs. This review is the one cross-lab hostile
review that AGENTS §3 requires for the RECORD gate. No published record is improved, so a second review is not required.

## 1. What I checked, and how

| item | method | result |
|---|---|---|
| §1: input/output of the level average, (2), the ordinary variance, (3), the three-term bracket, (1) | Line by line against HN §9 (`es-typei-heegner-note.tex` 1721–2106: Cor E:DI7, Prop E:var and its proof, (E:eq:gen), Thm E:perd, Cor E:cases), MN4 §§2.2–2.7 and R117. **Exponent algebra replayed symbolically** (sympy, below). | SOUND |
| §1: the cusp/scale conditions `1≤F'≪A√(mD)` and `(1+A/F')^{1/2}≪N^{δ/4}` in (b2), (b3), (b5) | By hand from (1.1) of MN4, `b≥a/2`, and HN Cor E:cases | SOUND |
| §2: (EFF) bookkeeping, strip cost | By hand against HN Thm E:main(ii), with the extra `m≤L⁵` | SOUND |
| §3: group/character/cusp interface, class counts, local densities, Drappeau conversion, reflection | By hand; compared with MN4 §§2.1–2.5 (R117 brute-forced these) and HN 1050–1062, 1866–1872 | SOUND; the reflection erratum is correct |
| §3 Alternative ((SEL_m) route) | Exponent algebra: the `ord1`/`ord2` lines below | SOUND |
| §4: (4), "Before averaging", (5), items 1–6 | By hand against MN4 §§1, 3.1–3.5, 4 and MN3 Prop 2.3/2.5 | SOUND |
| §5: (6), the coprimality correction | By hand. **Brute force of the Type I/II dichotomy and the Type II parametrization** (below). Checked PW v2 p. 3 (local PDF). | SOUND |
| §6: PW Thm 3.1 quotation | Local PDF, p. 6 | Matches |
| §6: Math Notes 1729 | **Not checked** (external) | — |

**Replays.** Both ran in a `mktemp -d` scratch directory, as one process, under `ulimit -v 2000000` and `timeout 80`; each took
under 5 s. The scripts are not committed, because the brief allows only this file.
* **Symbolic exponent check** (`uv run --offline --no-project --with sympy`). Put `T=mD`, `Y₀=1/(qF'√T)`, `M₀=2Tq²`,
  `λ₋≤A/(qF')`, and take the prefactor of (2) divided by `AD`.
  - Every one of the five contributions (two ordinary, three exceptional) reduces exactly to the displayed term of §1 (ratio 1).
    The only exception is the first exceptional term, where the ratio is the constant `√2` from `M₀=2Tq²`.
  - Substituting `F'=A√(mD)` gives `exc2/[m^{3/4}q²(D/A)^{1/4}] = A^{−1/4}q^{−1/2}` and `exc3/[…] = q^{−3/4}`. This confirms the
    reduction to (1); the `N^{ε₁/2}` sits on `exc2` and `A^{−1/4}N^{.005}<1`.
  - The net N-exponent of §2 is `−δ/4+3δ/64+2δ/64 = −11δ/64`.
* **Brute force** of all solutions of `m/p=1/x+1/y+1/z` (exact rationals) for `4≤m≤13` and primes `p<60`. It found 601 Type I
  and 227 Type II solutions and 13 cases with `p|m`. **0 failures** of the following:
  - every solution with `p∤m` has exactly 1 or 2 denominators divisible by p;
  - every Type II solution equals `(dab,pdac,pdbc)` with a, b, c pairwise coprime, `c|a+b`, `p+e=mabd`, `e≤a+b` and `mab≤2p`;
  - for `p|m`, p is representable iff `m/p∈{1,2,3}`.

## 2. Main deductions: what holds and why

**(a) The level average transfers (§1).** This is the crux, and it is sound. The m-dependence is confined to the
places listed below.
* **The prefix bound.** HN Cor E:DI7 is **already stated** for an arbitrary set 𝓜 of levels `M≤M₀` with `q₀|M` (HN:1786–1790),
  so positivity gives the subset at once. The levels `mdq²` are distinct in d and divisible by q. (EFF) (HN Thm A:eff,
  HN:2340) is uniform in `q₀` and in the even χ, and its level family `q₀q'` contains `mdq² = q·(mdq)`. Hence the open point
  of HN Remark E:mn4 (HN:2128–2139) is closed by citation, not by a new argument. The note does say this, but more loudly than
  the point deserves (fix F3).
* **The proof of Prop E:var** uses the levels only through (DI7). The other ingredients are fixed across d: the Mellin shift,
  the weight `w(t)`, Abel summation, `∫Φ`, and the reflection. This holds because `Y_d=1/(qF'√t)∈[Y₀/√2,Y₀)` for `t∈(T,2T]`,
  and because `W(y/Y_d)=W(F'/f')` and `φ(x/λ)` with `λ=λ₁/q` cut `(a/f', f')` independently of q and d. (HN:675–676 gives
  `supp φ⊂[−2,−1]` and `supp W⊂[1,2]`, so O(1) shifted boxes majorize a dyadic `(a,f')` rectangle.)
* **The m-loss.** It enters only through `M₀=2mDq²` (the `λ₋M₀` term) and through `T=mD` in `Y₀` and in `Σ#Λ≪D√T L`. The
  outcome is the factor `m` (respectively `m^{3/4}`) in (1). I re-derived the ordinary sum `Σ_dV_d^gen`: its second term
  `D·F'λ^{−ε₁}/(q^{1/2}√T)` equals the displayed `m^{−1}N^{ε₁}q^{−3/2}Y₀^{−1}`. I also checked `1/λ≪qF'/A≪q√T≤N`.
* **The cusp conditions.**
  - In (b2), `A/E≪C≤e^{k/2}` for `k≥2j`, and `E≲A` (MN4 §2.7, HN Cor E:cases).
  - In (b5), `A/F≍N^{β−1}≪e^{k/2}` when `k'≤k/2`, and `F<A`.
  - In (b3), `min(e,f)≤(ma²d+1)^{1/2}`, and `λ≪1`.

  Hence `F'≪A√(mD)` and `(1+λ)^{1/2}≪N^{δ/4}` hold in all three cells.
* **Prop 5.1's hypothesis** `Y_d≤λ𝓛^{−3}` holds, since `λ/Y_d≍A√t≥N^{.3}`. It is used but not stated in the note (fix F3).

**(b) The bookkeeping (§2)** is HN Thm E:main(ii) verbatim.
* With `ε=w/64=2A₀/log L` we get `C_ε^{1/2}≤e^{√L/2}`. The factor `m≤L⁵` and the Selberg sum `Σ3^{ω}q²≪L^BQ³` are polylog.
* For `δ≥w` the bound is `N^{−11δ/64}≤exp(−22A₀L/log L)`, which beats `e^{√L/2}L^B·δL`.
* The strip `δ<w` takes at most `wL+1` layers. Each costs `(N/m)L/(1+j)` by (b4), valid since `w≤1/4⇒k≤L/3⇒A,D≥N^{1/4}`.
  The total is `≪(N/m)L·(wL+1)·log L≪A₀NL²/m`. The `j=0` trivial count is included.
* **Input dependence.** The only spectral input is HN (EFF) with HN's regular inputs; m-uniformity needs nothing new. The
  threshold `w` depends on `A₀` alone.

**(c) The simplified bound `NL²/m` for `4≤m≤L⁵` (§4 (4)) is verified, and it is slightly stronger than MN4 Thm 4.1 as
stated.**
* MN4's bound is `N(L²+L log²m)/m+Nm^{−0.35}/L`.
  - The term `L log²m ≤ 25L(log L)²` is harmless.
  - The term `m^{−0.35}/L` exceeds `L²/m` exactly when `m>L^{3/0.65}≈L^{4.62}`.
* The improvement is confined to the **unconditional** large-c range `c>N^η`. Either route below gives
  `N/(Lφ(m))·[hL³+m^{1/10}]≪NL²/m`:
  - MN4 §3.4's own pre-weakening estimate `Nm^{.014}/(Lφ(m))`. The BT denominator is `≍ηL` in every block, as R117 D4 noted.
  - The note's (5), which I re-derived. Its ingredients are: the expansion of g with weights `1/(rsφ(r)φ(s))`, MN3 Prop 2.3 with
    exponent 30 for `K=mr²s` (the coefficient and ω conditions both check), and the exceptional-Λ boxes
    `O(log K+log L)` per U at cost `hL(1+log 2K)`. Then `Σ(log K+log L)²/(rsφ(r)φ(s))≪(log L)²`, using `log m≤5log L`. The
    tiny boxes give `Σ(mr²s)^{1/10}/(rsφ(r)φ(s))≪m^{1/10}≤√L`.
* Every other MN4 component is already `≪NL²/m`: §3.1, the low-D range `NL(log L)³/m`, the bands, and the assembly.
* So (4) depends on the spectral input only through the remainders of (b2)/(b3)/(b5), as claimed.

**(d) The density bound (6) and the sharp order (§5).**
* **Case `m≤L⁵`.** Here `p|m` is impossible in `(N/2,N]` for large N. The Type II count `(N/L)(L³+m^{.02})/m` has
  `m^{.02}≤L^{.1}`. Hence `ρ≪L³/m`. This also improves MN4 Thm 5.1, by dropping `m^{−0.35}` in the range `(L^{4.62},L⁵]`.
* **Case `m>L⁵`.** This is MN3 Thm L′ via MN4 Lemma 0.1, or the corrected MN2 Lemma 3.5. Unconditional.
* **The coprimality correction is right.**
  - `es-mn-short-note.tex:1329` asserts the Type I/II dichotomy for all primes p. It fails for `p|m`: for example `m=3p`
    gives `(1,1,1)`.
  - PW v2 p. 3 states the dichotomy correctly, with `n∤m`.
  - At most three primes `p|m` are representable (`m/p∈{1,2,3}`). They cost `O(N/m)`, and Lemma `lem:hugem`'s bound
    survives up to its constant.
  - The brute force above confirms all three claims.
* **The sharp order.** The lower half follows from (6) (choose `c_ε`, then `m_ε`). The upper half is the existing Theorem U
  (ineffective); no spectral input enters there.

## 3. Points pressed hardest; none breaks

1. *Is the "subset of levels" really free?* Yes. The input is a sum of nonnegative terms over levels, and HN's corollary is
   literally stated for a set 𝓜. Sparsity costs exactly the factor `m` in `λ₋M₀`, which is polynomial.
2. *Does the χ/cusp structure change for odd m or for `4∤M`?*
   - `(q,2md)=1` gives `Γ₀(M)/G_{M,q}≅(ℤ/q)^×/±1` and even characters.
   - Every cusp is singular: `q|rw` from `q²|r²w` with q squarefree, which I checked by hand.
   - Torsion in `Γ₀(md)` is harmless (orbifold weights, R117 D3).
   - Drappeau and DI need no `(q,M)=1`.
3. *Reflection.* `f(z)↦f(−z̄)` conjugates by `diag(1,−1)` and keeps the lower-right entry, so χ is **preserved**. HN:1872
   is right. HN:1061–62 ("or … replacement of χ by χ̄") and TTL:243 are wrong but harmless, because the large sieve is
   symmetric in χ↔χ̄ (fix F6).
4. *Do main terms secretly need a spectral gain to recover `h=φ(m)/m`?* No. The sieve loss `g(2mcs)` is paid by the masses:
   MN4 §3.3(a1)/(b), §3.2(c) for `D,F≥L^{100}`, and `X_a≍Dφ(ma²)/(ma²)`. These are R117-reviewed, and §4 items 3–4 restate
   them correctly.
5. *Uniformity of constants.* The note's claim is accurate: `B`, the implied constants, `η`, `η₁`, `ε₁` and `A₀` are
   absolute, and m enters only polynomially in the remainders.
6. *Is the formal-Selberg (GLN) input being smuggled in?*
   - No. The main route never uses (SEL_m).
   - §3's Alternative only says that (SEL_m), *if* supplied, gives a simpler remainder `q√m N^{−δ/4}`, with `Q=N^{δ/16}`.
     I checked that algebra.
   - The note explicitly separates this from the unaudited projection of the external Lean statement.
   - **This result must not be described as resting on, or as validating, the external formal Selberg check** (fix F2).

## 4. Required fixes (all minor or editorial)

* **F1 (§0, Label/Scope).**
  - List the inputs explicitly:
    - HN Appendix A (EFF), rel. (B1)–(B5) and the TTL3 derivations, with the shape-checked majorants of HN:2586–2602;
    - HN §§4–5 and §9 (Prop 5.1, Cor E:DI7, the proof of Prop E:var);
    - MN4 §§1–3 (R117);
    - MN3 Prop 2.3 rel. ET Thm 7.1, PV, BT, Selberg sieve and Mertens;
    - for (6) additionally: the density paper §8.3 (Type II, Shiu) and MN2 Lemma 3.5 as corrected;
    - for the upper half, Theorem U (ineffective).
  - State "internal, unrefereed".
* **F2 (§0, STATUS delta).** Use precise wording, for example: "Matching lower side `ρ_rep(m,N)≪L³/m` (4≤m≤L⁵), hence sharp
  order with Thm U: PROVED rel. the same spectral inputs as the `N log²N` row (HN incl. App. A (EFF)) plus MN4 §§1–3/MN3
  arithmetic; unrefereed (`notes/z133/UNIFORM.md`, `data/z133/xreview/REVIEW_UNIFORM_OPUSD.md`). Independent of (SEL_m)/GLN."
  Keep the GLN sentence as a separate, unadopted route. Update HN Remark E:mn4 and the density paper §9 status at the same time.
* **F3 (§1).**
  - Say that HN Cor E:DI7 is already stated for arbitrary level sets (HN:1786–1790), so the transfer is a parameter
    substitution `4d→md`, `M₀=8Dq²→2mDq²`.
  - State Prop 5.1's hypothesis `Y_d≤λ𝓛^{−3}` explicitly.
  - Cosmetic: §1 defines δ via `log(A/D)` and §4 item 5 via `log(D/A)`; mark the side.
* **F4 (§4 Conclusion, §5).** Replace "slightly simplifies" with "slightly strengthens, for `L^{4.62}<m≤L⁵`". Say that the
  gain comes only from the unconditional `c>N^η` range (MN4 §3.4's intermediate bound, or (5)) and is independent of the
  spectral input. The same applies to (6) versus MN4 Thm 5.1.
* **F5 (§5, coprimality).** Record this as a marked erratum to `paper/es-mn-short-note.tex:1329`: add `p∤m`, and add an
  O(1)-prime remark to Lemma `lem:hugem`. No bound changes. The orchestrator should apply it, because it is an error in a
  quoted source and falls under AGENTS §2, "Errors".
* **F6 (§3, reflection).** Add the one-line errata at HN:1061–62 and TTL:243, both harmless.
* **F7 (form).** Add a three-line "what is new" paragraph:
  1. (1) via HN §9 at `M=mdq²`;
  2. the `NL²/m` and `L³/m` simplification from the unconditional large-c range;
  3. the coprimality erratum.

  Also mark §3 bullets 1–2 and §4 items 1–6 as restatements of R117-reviewed MN4 with new parameter checks, so that a reader
  does not mistake them for new arguments.

## 5. Coverage limits (not checked)

* HN Appendix A / TTL3 ((EFF) itself), HN §§4–5 internals (Prop 5.1 steps, Sobolev duality), and the residual-spectrum
  citation (Iwaniec §11, Huxley). These are inherited from the fixed-4 theorem and its reviews.
* Drappeau and DI were not re-accessed (R117 and HN quote them).
* MN2 Theorem U, and the density paper §8.3 beyond Prop `typeII` and Lemma `hugem`.
* The Math Notes 1729 comparison, and any literature or priority search.
* The note's TTL:173, 217–219 and 260 shorthand remarks.

**Screens (FRONTIER §4).** The note's F1–F4 statement is accurate. This is a dyadic prime-density result for fixed m. It
produces no point, prescribes no divisor at a given prime, and implies nothing for B2/B6 or for ordinary ES at any
individual prime.

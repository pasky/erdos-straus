# STATUS — the master summary of current results

*Last wave included: **z115** (2026-12-21 UTC). This file is curated, not a log, and is capped at about 250 lines. Rules for
changing it are in `AGENTS.md` §3. When this page and a source note disagree, the source wins; fix this page.
The wave-by-wave history is in `WAVES.md` (z44 onwards) and in `STATUS_HISTORY.md` (through 2026-10-19). The
expert-level deep reference is `FRONTIER.md`. Citations of "STATUS.md §…" written before 2026-11-19 refer to
`STATUS_HISTORY.md`.*

## 0. Bottom line

* **The Erdős–Straus conjecture (ES) is open.** Nothing here proves it, conditionally on any standard conjecture or
  otherwise. Nothing here disproves it either.
* All proofs are reviewed internally only: hostile reviews by other model instances, usually including one cross-lab
  review (Astra for Claude work, Opus for Astra work; some past reviews used Fable; z112 had Astra review, then cross-lab Opus review in z113). **Nothing is externally refereed.** No campaign theorem has been posted or submitted. The only
  external contribution is an audit of other people's claimed proofs, plasma-ai/erdos#65, merged 2026-11-10.
* **Where everything ends (Assessment; FRONTIER one-paragraph summary, §2–3).** About 280 tasks up to 2026-10-19 and about
  30 waves since, across every phase, several advisory boards and three labs' models, all reduce to one statement, called
  **B2**. A single integer, determined by p and the slice parameters, must have a divisor in a residue class whose
  modulus is itself part of the solution. Only polylog(p) winners are expected.
  * A single hit R(p) ≥ 1 on the c = 1 line is *sufficient* for ES(p), not necessary.
  * The counting target H⁻_BM, R(p) ≥ ε·M_BM(p), is stronger still. Like every eventual bound, it gives ES only above a
    threshold, plus a finite check below it.
  * The main term M_BM(p) ≍ log²p is an unconditional theorem (§1B).
  * No standard conjecture is known to imply the lower tail.
  * No precedent of this shape is known for any natural problem.
* **Campaign state.** Paused after z115 (`OPERATIONS.md`). ES in ℕ and its provability in IE₁ remain open. Synchronized returns exist at each prime `p≥5` with a vanishing exponent, **even where numerator 8 fails**; the sufficient fixed rate is missing (`notes/z110/CONTACT.md` §§6–10, PROVED rel. §6 prime inputs; sufficiency CONDITIONAL on truncated Vojta). **Assessment:** even full marks on two different pairs of labels do not yet give the required common pair at a prescribed prime (z112, `WAVES.md`; cross-lab Opus review ACCEPT, `data/z112/xreview/*_OPUS.md`). z113 found no way to force payment at a prescribed prime, and z114's lanes on the board's three open gaps (theta winding at level p, adaptive lattice descent, windmill parity) and z115's ℓ-adic Eisenstein, minimum-winding and CRT-windmill follow-ups ended in scoped barriers (`WAVES.md` z113–z115; `data/z113/board/memo.md`).
  PROVED (rel. inputs in §1A–B,E, §2 item 4): `T_Π` and `T_mix` fail rank-four Euclidean LLL independently of the z84 §8 audit; a norm-seed cut with TS at `P` fails it relative also to that audit. Rank-four LLL is a `∀E₁` theorem of `U`, so none models `U`; see §1E for the power-cut hypotheses. `IOpen+(Exp) ⊬ ES` (rel. Kovalyov `arXiv:2611.32205` Thm 3.1).
  Almost-all lower bound raised to `R(p) ≥ (C₂−ε)M₀(p)`, `C₂ = 6/7 + log(15/14)/937500` (dyadic all-prime limsup mean of `R/M₀` at most `6/7 + 36 log(64/63) < 1.425`; chart-O equilateral budget `X^{7/6+o(1)}` for recombined two-cell modes, not a power saving on `X`). At hard primes with least nonresidue `q→∞`, `log(1+e*) ≪ (log log q)^C` for some absolute C, allowing a composite root (`notes/z85/CAP.md` B; inputs in §1B).
  **Verification event (`notes/z84/LIT_SCOUT.md` §2):** GRH for Dirichlet L-functions (Alpöge–Claude Lean proof; statement/kernel checks of all five headline theorems by Sutherland finished 2026-11-27; RH part also Lean FRO/Mathlib Nov 21; unrefereed) upgrades vetted Dirichlet-only GRH clauses below; it does not touch B2.
  **Verification event 2 (z113, `notes/z113/LIT.md` §§1,3–4):** weak BSD and RH for elliptic curves over ℚ and finiteness of Sha for every abelian variety over a number field are Lean-checked (openai/math 386; Sutherland 48/48 checks, 2026-12-20; unrefereed). They remove finite-Sha hypotheses in z111 logic notes (scopes in LIT §3) but no B2 transfer was found (Assessment, Astra-reviewed).
  CERTIFIED: the `S₁` family has 27 prime zeros in 𝔐 ≤ 10¹¹ (last `11,119,687,681`); `II₁ ∪ I_q` misses only `3361` among primes `p≡1 (4)` ≤ 10¹¹. PC has four misses and FC none among all odd primes ≤ 10¹¹ and 𝔐-primes ≤ 10¹² (engine coverage: §1F).

Notation: 𝔐 = {1, 121, 169, 289, 361, 529} mod 840 (Mordell's hard classes). R(p) = the (★)/c = 1 Type II count.
M₀(p) ∼ (3/(2π²))log²p is its expected size. It is a finite sum with an O(log p) secondary term; the exact form is in
`BM_LVALUE.md`. Definitions are in FRONTIER §2.

## 1. Headline positive results

Each item carries a label, then a pointer. "PROVED rel. X" means proved relative to the published theorems X.

### A. Exceptional set and almost-all results (averages; they say nothing about a given p)
* **E(N) ≪ N exp(−c(log N)^{3/4})**, improving Vaughan's 2/3. INTERNALLY PROVED; `paper/es-threequarter-note`. External 3/4 claims: Kandukoori–Ramesh–Kumar (m=4 and each fixed m; repo commit dates precede ours, `Z58_LIT.md`); Trybushnyi (`arXiv:2611.14167v1`; v2 and Liu's polynomial results in `notes/z99/LIT_UPDATE.md` §2; Lean deposit Zenodo 23188522 dated 2026-10-06, before our 2026-10-08 `m^{−1/4}` statement): `E_K(N) ≤ N exp(−c((log N)³/K)^{1/4})` for `h=⌊log₂(N)⌋≥4096` (base 2), `K≥4`, `Kh≥2⁶¹`, `2⁹⁰K≤h³`, explicit c (1.1(b)), as stated; external proofs and Lean not audited (`notes/z81/LIT.md` §0.4). Our short-interval, AP, exceptional-prime-in-short-interval and m/p-transition variants are not in either (`paper/es-mn-short-note`); Dahan claims 5/7 (`Z71_LIT.md`).
  (z80, PROVED rel. Paredes–Sasyk 1.3, TZ 1.4, Stark, Landau–Page and internal z79 TQ/AP2; `notes/z80/BEYOND_34.md` §§1–4,14.) For fixed d≥1, every nonconstant integral F of degree ≤d, ‖F‖∞≤exp(b_d(log H)^{1/4}): ≪_d H exp(−c_d(log H)^{3/4}) arguments per H consecutive integers have F(j)>0 failing ES; same exponent relatively among prime arguments if their population is ≥H/(log H)^C, C>0 fixed (not relative to prime values); genuine word tails off rational scalars times squares; z79 ramified-pencil/primorial scopes retained (`notes/z79/WILD_ES.md` §§5,7).
  No effective pullback onset or priority claim. Audited CRT/product-law sharpness: `paper/sieve-limits-note.tex`, `notes/z79/ANALYTIC_PUSH.md` §1.
* **Σ_{p≤N} f_I(p) ≪ N log²N**, which removes Elsholtz–Tao's log log N. PROVED rel. the trace formulae, Weil, twisted Weil,
  Selberg 3/16 and λ₁(SL₂(ℤ)) > 1/4; it needs expert scrutiny. `paper/es-typei-heegner-note`.
* **U and ES₅ are sufficient restrictions (U ⟹ ES₅ ⟹ ES).** E_U(N) ≪ N·exp(−c(log N)^{2/3}(log log N)^{−1/3}) over
  n ≡ 1 (4). Without the log log, failures are ≪ N·exp(−c(log N)^{2/3}) at primes p ≡ 1 (4) for U, and at all primes for
  ES₅. 2/3 is sharp for the audited CRT architectures. PROVED; `EXSET_BEYOND_CRT.md`, `EXSET_I3.md` §7.3 (z50).
* **Almost-all lower bound (z84 RECORD, `notes/z84/NONCRT_POINTWISE.md` §§3–4,6):** for fixed `ε>0`, outside `O_ε(π(X)/log²X)` primes `p≤X`, `R(p) ≥ (C₂−ε)M₀(p)` and each middle-letter `C`-parity separately contributes `≥ (C₂/2−ε)M₀(p)`, with **`C₂ = 6/7 + log(15/14)/937500`** (supersedes `238447111/317627388`).
  PROVED rel. internal unrefereed z80 `R_BELOW_619` §§3,4–4.1 (corner transfer and Haar lemma incl. Step 1), 5.1 (BT strips), 5.2–5.3 (parity halves and smooth prime majorant); Weil–Estermann, rational-function Weil and Mertens. Independent Opus audits incl. `REVIEW_NONCRT_POINTWISE_OPUS2.md`.
  The limsup of the mean of `R(p)/M₀(p)` over **all primes in `(X,2X]`** is `≤ 6/7 + 36 log(64/63) < 1.425` (§8, rel. §4 transfer, z80 BT strips, Selberg upper sieve and Weil–Estermann); not a pointwise upper bound or normal order.
* **Other prime lower tails (z79–z80, PROVED as scoped).** For fixed even `v≥2` (z80 `R_BELOW_619` §§4–5, rel. BV/BT, PNT/Mertens, z79 Haar/sieve) the `f_I, f_II` lower coefficients of `log³p` are `b_v−ε` and `b_v+1/(14ζ(3)v³)−ε`, `b_v=log(3/2)/(3·21³ζ(3)v³)`, outside `O_{v,ε}(π(X)/log^{3v/2}X)`.
  PROVED rel. Burgess and `BM_LVALUE`: `|M_BM−M₀|≪_A(log log(3p))²` outside `O_A(π(X)/log^A X)`; Akaka's earlier rate claim is for strict Type II only.
  Normal order `R/M₀→1` in prime probability is CONDITIONAL on Bettin–Chandee–Radziwiłł Conj. 1 (`R_BELOW_619` §5.6) or signed two-cell `(H)(2/3)` (`R_BELOW_619` §5.1).
  Smaller-coefficient arbitrary-log bounds and smaller-count stretched-exponential tails retain the z79 ranges (power fibres rel. `(G)` or rel. Lean-checked Dirichlet GRH, unrefereed, `notes/z79/LOWER_TAIL.md`, `notes/z84/LIT_SCOUT.md` §2).
* **Shift-uniform 2/3 lower tail on both C-parities of (★) and U₇:** outside ≪ H·exp(−c(log H)^{2/3}) primes per
  interval (M, M+H], both R_odd and R₈ separately have ≥ δ(log H)^{2/3} ordered witnesses (improving `Z56_FAMTRY`'s 1/2
  exponent for R(p) = 0 and `Z68_U7O`'s N/(log N)^A for U₇; unspecified c, ineffective onset). PROVED rel. BV, BT and
  Mertens; Opus-reviewed; novelty unverified; `notes/z75/ANALYTIC_PUSH2.md`.
* **Density transition for m/p:**
  * It lies at log N ≍ m^{1/3} up to a (log log N)^{1/3} factor. Thm U is PROVED rel. the internal 3/4 theorem, BV and
    Shiu; Thm L′ is PROVED rel. ET, Brun–Titchmarsh, Shiu and Pólya–Vinogradov.
  * The sharp order on both sides is CONDITIONAL on a uniform (SEL_m) (`paper/es-mn-short-note` §8–§9).

### B. Pointwise at every large prime p ≡ 1 (4): main terms and relaxations, not ES
* **Genus main term:** M_gen(p) ≥ (5/6 − o(1))·M₀(p) unconditionally for large p ≡ 1 (4) (PROVED rel. Burgess and
  Heath-Brown's quadratic large sieve; `Z56_FAMDESIGN.md` Thm V). **PROVED rel. Lean-checked Dirichlet GRH** (Alpöge 2026; Sutherland kernel checks Nov 27; unrefereed; deduction not formalized, `notes/z84/LIT_SCOUT.md` §2): M_gen(p) ∼ M₀(p),
  including the Burgess corner and both edges (no numerical onset; Opus-reviewed, `notes/z76/ALPO_TRANSFER.md` Thm G).
* **Brauer–Manin-corrected main term:**
  * Exact L-value formula T(p) = (σ/4)E(χ_p)L(1,χ_p)² + O(p^{−1/16}log p). PROVED, cross-model reviewed; `BM_LVALUE.md`
    Thm A. For primes p ≡ 1 (4), M_BM ∼ M₀ rel. Lean-checked Dirichlet GRH (Cor 3.2; main term only).
  * Hence M_BM ≥ 0.1402·log²p and M_BM ≥ 0.9225·M₀ at large p ≡ 1 (8) (Cor 3.1).
  * The odd-square obstruction T1 is built in exactly (`BM_CORRECTED_COUNT.md`).
* **Type II genus main term ≥ 10⁻¹⁰·log³p** for large p ≡ 1 (4). PROVED, genus part only; `Z57_BFII.md` Thm G.
* **Upper side:** PROVED unconditionally for every n ≥ 2: **R(n) ≪_ε n^{6801/21497+ε}** (≈ 0.316370, rel. z78 §§7,13,
  Weil, twice-used stationary phase, divisor/2nd-derivative bounds and Trudgian–Yang *Math. Comp.* 2025 Lemma 1.1 +
  B-transform; Bourgain fallback `999/3157`, classical no-exponent-pair fallback **`25/79`**, intermediate `13/41`; two
  independent Opus reviews incl. `REVIEW_ANALYTIC_PUSH_6801_OPUS2.md`, superseding z78 `46/145`). PROVED (`notes/z80/R_BELOW_619.md` §§2–2.1, rel. the z79 bound, divisor bounds, Dirichlet approximation, Erdős–Turán and exponent pairs):
  for integers `M≥1,n≥2`, `D=n/M²`, `θ∈{6801/21497,999/3157,25/79}`, `R_M(n) ≪_ε n^ε[1+min{n^θ M^{1−5θ}, D^{1/3}, n^{1/2}M^{−7/6}, max(D^{55/181},D^{1/2}M^{−1/4})}]`; CONDITIONAL on EPC, `≪_ε n^ε(1+D^{4/13})`.
  No unconditional breach of `6/19` here. The z79 ES₅ word transfer stands; external priority unverified (`notes/z79/ANALYTIC_PUSH.md` §§5–8).
* **All numerators — CONDITIONAL on rational-point truncated Vojta and Hu’s unrefereed deduction** (z108, Hu [Hexagon 2612.02171v1](https://hexagonmath.org/abs/2612.02171v1) Thms 1.1, 2.1; internal audits `notes/z108/HU.md`, `FIBRE.md`; external Lean checks and comparator caveats `NEWS.md` §1): for fixed k and every ε>0, the total k-term count over all numerators at denominator n is `≪ n^ε`, hence `R(n)≤6 f₃(4,n)≪ n^ε`. Under that count input even all positive packets `(x,y,Z/D)` for `4/n` with integral x,y, `(Z,D)=1` and `D|gcd(x,y)` together number `≪ n^ε` (`REFINE.md` §2). No lower bound.
* **Negative continued-fraction length** (z93 RECORD, repository comparison only; `notes/z93/GLUE.md` §§9–11, two independent Opus audits per z93 bound listed in GLUE §0). Let `λ(p)` be the least Hirzebruch–Jung length of `p/A` over `1≤A<p` with `(A/p)=−1`. Logs iterated.
  PROVED at all large primes `λ(p)≤(21/(8π²√e)+o(1)) log p log₂ p` (rel. Aistleitner–Borda–Hauke, Weil–Estermann, Burgess and Mertens); `≤(21/π²+o(1)) log₂ p log₃ p` replacing Burgess and Mertens by PNT and Lean-checked Dirichlet GRH (unrefereed; deduction not formalized).
  For `p≡1 (4)`, `λ(p) ≪ log(2q) log₂(3q)` for **any odd prime nonresidue q** (`notes/z86/WILD.md` §§2–3, rel. ABH, Mertens, reciprocity, lower linear sieve and Weil–Estermann); uniformly as `q→∞`, `λ(p)≤(165/(4π²)+o(1)) log q log₂ q` (z93, rel. also to Pólya–Vinogradov and Katz–Deligne).
  Not a uniform constant or the five-slice criterion `λ≤3` at `p≡1 (8)` (`DEDEKIND_ES.md` Cor. 4.6). No external priority or effectivity claimed.
* **Capped relaxation (pointwise).** 4/n = 1/x + 1/y + 1/z, x, y ∈ ℤ_{>0}, z ∈ ℚ_{>0}, den z = r², r odd, (r, n) = 1, rad r | y, v_ℓ(r) ≤ e. PROVED effective: e*(n) ≤ exp(C√(log R · log₂(3R))), R=rad(n)>1; explicit 4e*(p)+3 ≤ √(4p/3) at primes p≡1 (8) (`notes/z75/ANALYTIC_BREAK.md`). **(z83 RECORD, `notes/z83/CAP_POINTWISE.md` §6, repository comparison only.)** CERTIFIED (two same-lane engines + Opus regeneration and sampled/range-limited Fraction replay; rel. Mordell, the ES check below 2·10⁶ and Sorenson's published `L_{379,2}>10²⁵`): `e*(p) ≤ 10` for every prime with least quadratic nonresidue `n_p ≤ 379` (all six hard classes), in particular for **all primes `p ≤ 10²⁵`**; the atlas gives upper bound 1 at `n_p ∈ {11,13,17,19}`. Not cap 0.
  **(z85 RECORD, `notes/z85/CAP.md` A–B)** PROVED **polylog log-cap** `log(1+e) ≪ (log U)^C` for some absolute C, i.e. `e ≤ exp(O((log U)^C))`, not bounded cap. At `U=log R` with root 1 or prime power; separately for hard primes with least nonresidue `q→∞` at `U=log q` with possibly composite root and `log(4x−p) ≪ U²/log U` (bounded q via z81 P). Rel. Gallagher (G), Heath-Brown identity, primitive large sieve, rational-function Weil, PNT, z80 TZ/Stark and z81/z84 packet algebra. Opus review of A–B plus a second independent audit of §§1–3; no effectivity or priority claimed.
  Rel. Lean-checked Dirichlet GRH (unrefereed) A also holds at `U=log₂R`, B with `4x−p ≤ q^{O(1)}`. Supersedes z81/z84 `exp(o(log U·log₃U/log₂U))` log-cap. The stronger **every** `C>2` in A remains CONDITIONAL on Chowla at the respective scales (also GRH for `U=log₂R`); `p(a,q) ≪ q log^J(2q)` gives `O_J((log U log₂U)²)` there (`notes/z82/CAP_CONST.md` Q).
  **Cap-E exceptional sets (z81–z82, `CAP_ZERO` V, `CAP_CONST` H/C/U/UB/UP/J; independent second review of H/U/UB/UP/J; effectivity/priority unverified):** PROVED (rel. BV, BT, Shiu, Gallagher, Vaughan, internal unrefereed TQ/z79 transfer and `CAP_INTERPOLATION` §1): uniformly for integers `1≤E≤λ=log₂N` (`L=log N`), `#{2≤n≤N : e*(n)>E} ≪ N exp(−c L exp(−λ/(E+4))/log(2E+6))` (fixed-`E` saving `(E+3)/(E+4)`, sharp for polynomial-level whole-avoider single-`f` CRT majorants, Thm C; `E=1` recovers z81 `4/5`, root 1 or prime `(3/4,1/4)` in V; J/`CAP_TO_ES` K: in the same CRT method, allowing all denominator exponents ≤ fixed `d₀` instead of even ones gives `(d₀+3)/(d₀+4)`, cubefree `5/6`). At cap `⌈(log₂X)^{1+ε}⌉`, `O_ε(X^{1−c_ε})` exceptions among odd integers (all exceptions `1 (8)`; `EXSET_LINNIK_CAPS.md` Thms 4.2,4.5). ES ⟺ e*=0; fixed-window δ_p=0 cap 0 is B2 (`CAP_DOWN.md`).

### C. ES proved on infinite thin families (computer-assisted and Lean-checked)
* **All `(4^m−1)2^s + 1` (`1 ≤ m ≤ 30`), `7·4^s + 9`, and `4^s + k`** for k ∈ {9, 33, 57, 81, 105, 129, 153, 177, 201, 225,
  249, 273, 297} (all s ≥ 0). PROVED, computer-assisted (`paper/es-exponential-families`; Opus-reviewed `notes/z75/CONJS_GEN.md`,
  `THIN_CYCLO.md`, `notes/z77/PROOF_S_WILD.md`, `notes/z78/PROTH_ALLM.md` §3, `notes/z79/PROTH_ALLM.md` §4, and m = 13–30 in
  `notes/z80/PROTH_CORE.md` §§2, 9; no primality assumption). **Lean 4** (zero `sorry`/`native_decide`): `3·2^s+1`, `15·2^s+1`,
  `63·2^s+1` for every s (`Proth3`, `Proth15`, `ProthCore.proth63`); `k(z²−1)+1` transfer for positive `k≡15 (16), t≡7 (8)`, `z=t(k−1)−1` (`ProthQuadratic`, z80 §3). Infinitely many non-ET-coverable families: `15·b^s+1` (`b ≡ 2 mod L`), `c_J·2^s+d_J` (`PROOF_S_WILD.md` §3).
  **Lean 4 (z85):** every `m²−11`, `m≥4` (`lean/ES/ES/BelowEleven.lean`, `notes/z85/FACTORS.md` B, two adjacent windows in the hard case).
* **Two varying exponents (z85, PROVED, `notes/z85/CROSS.md` A–B; B computer-assisted).** For `(4^m−1)2^s+1`, all `m≥1` at `s₀=4,6,8,9,10,12,14,16,18`, also at `s=s₀+2Hmt` with H from B; all `m=2+15st` (`s,t≥0`). More generally `m=2+15t` works unless `s>0, 30|s, v₂(s)>v₂(t)` (`v₂(0)=∞`). Not all s at infinitely many fixed m.
* **Good-word cores, not all exponents** (PROVED; `notes/z78/PROTH_ALLM.md`, `notes/z79/PROTH_ALLM.md`, `notes/z80/PROTH_CORE.md` §§1,6,8). For h=2m−1, square-unit core and relative density one in every fixed exponent progression for 2≤m≤200 and m=365,1094;
  also odd h≥5 with 3∤h and equal nonzero v₂(ord_p 2) for p|h. Retain h=4^i+1, 5^j (Lean core only), 2^{12t+6}+13 and qualifying v₃(h)=j≥1 classes (full for qualifying 3∥h; restricted to 3^j|s or 3∤s for j>1). Earlier odd-order h=7^{4t+2} and 8-prime products (h≡−1 mod 5); separately ky³+1 on a progression (h=7^i, z78).
  For m≥11, m≡11 mod τ of z80 §6, ES holds off P₉|s, P₉=497,943,285,840; on a selected infinite subset possible exceptions have relative density zero even within that class.
  Open: core for all h; all s for infinitely many m, or for every m>30.

### D. Structure and obstruction theorems (what a proof has to beat)
* **Brauer–Manin and open-surface exponent dichotomy.** On (★) and Type II models, positive-integral BM is empty iff n is
  a square (`Z58_STRUCT*.md`, 4545 non-BM; sterile fibres Y_{p,c} down to `c = ⌊√n⌋`, `DISPROOF_DEEP.md`). On coordinate
  opens S_n°, X_n°, U_n° (kernel s ≠ 1 for k = 4, s ∉ {1, 2} for k = 8), fixed-exponent Brauer and étale-Brauer tests on
  outer-integral positive adeles fail to obstruct (`DISPROOF_OBSTRUCT.md`, `DISPROOF_KUMMER.md`, FRONTIER §3), whereas
  unbounded 2-power-conductor characters at one prime detect existence (`DISPROOF_OBSTRUCT.md`, `DISPROOF_DEEP.md` §3).
* **Finite procedures fail at trap points** (method barrier). Covers, polynomial menus, and finite oracle programs with a
  finite formal tree at the trap fail: PROVED (`Z53_NONCRTLOGIC.md`; prime failures CONDITIONAL on H); unconditional for
  Gaussian + integral negative-Pell menus (`GAUSSIAN_PELL_MENU.md`; see FRONTIER §6 for the z83 rational-gate extension). The sterile subset of the r-generic line has **positive measure** for
  every prime **r ≥ 83 and r = 73** (PROVED, computer-assisted rel. SE, BBR 2012 Thm 1.2, z76–z79 inputs; exact integer/
  rational ledger on `[83, 283] ∪ {73}`, no libm; inherited z78 libm dependencies only for `r ≥ 919`; `notes/z79/R17_ALLDEPTH.md`,
  `notes/z80/R17_CRUSH.md`, `R17_WALK.md`, full Opus replays each round; 15 primes `17 ≤ r ≤ 79`, `r ≠ 73`, uncrossed).
* **Witness sizes are not polylog.** For fixed κ < 1/12, or κ < 1/6 rel. Gallagher or Lean-checked Dirichlet GRH (same rate, Lemma 7), infinitely many p have no
  forest edge with larger endpoint in [4, exp((log p)^κ)]. Only {1,2} and {2,3} remain. This refutes Conjecture H₂.
  PROVED rel. the internal energy lemma; `H4_NOT_POLYLOG.md`. Both Type II witness moduli are ≥ the least quadratic
  non-residue at p ≡ 1 (4) (`Z57_BFII.md`).
* **Least denominator (z108, PROVED rel. `notes/z108/STANDARD.md` §§6–11: ET, z80 sparse-set transfer, z104 spectral inputs incl. Selberg 3/16, Mertens, Brun–Titchmarsh and Siegel–Walfisz; ineffective).** For fixed B>0 and any one predetermined set of ≤`(log log X)^B` primes, outside `≪ X/(log X)^{1+.05/max(B,2)−o(1)}` primes in `(X,2X]`, **every** ES solution’s least denominator x has two distinct primes outside the set occurring exactly once. Separately `x/P⁺(x)>(log p)^γ` for every solution at almost all primes, for each fixed `0≤γ<2 log 2−1`. Not a statement about one prescribed p. External priority unchecked; Opus analytic reviews `data/z108/xreview/REVIEW_STANDARD_OPUS.md`, `REVIEW_ORBIT_OPUS.md`.
* **Actual additive windows** (z80 `EXTREME.md` §§6–7,10; z81 `GAP_ES.md` §10; z82 `GAP11_JLL.md` §§1–8 & `BEYOND_34.md` §§2,6–8, independent second review of G/G′ and `GAP11_JLL` Thms 5–6; z83 `notes/z83/G11_OMEGA2.md`, `THIN_DISP.md`, `BEYOND34_MOMENTS.md`): PROVED: distinct fixed positive `k_j≡3 (4)` fail jointly on `O_K(X/log^{1+J/2}X)` primes `1 (4)` in `(X,2X]`; `g(p)=3` on density 1 in `1 (840)`. For each fixed positive `k≡3 (4)` the failure count on each hard class `r (840)` is `∼c_{k,r}X/log^{3/2}X` (`c_{k,r}>0` explicit, rel. unrefereed JLL v2 §§2–3,5–8 as specified, MV III reciprocal bound and z80 H; for `k=3,7`, `c_{k,r}=A_k/192`, `A₃=2.2132…, A₇=2.2405…`; independently `≍` on 𝔐 rel. FHRSS 1.1(2), `g≥7` i.o.).
  **(z82–z83 RECORDS, PROVED unconditionally, no JLL):** on `≍X/log²X` primes `1 (840)` in `(X,2X]` window `k=3` fails and `x₇` has **at most 4** 7-inert prime factors with multiplicity, all `≥X^{211/3000}` (rel. BV, Pan; z83 `notes/z83/G11_OMEGA2.md` Thm E, superseding z82 `GAP11_JLL` Thm 5's `0.057`; the cap four is unchanged). Gap-tail phase curve (`BEYOND_34` G/G′, rel. BV, BT, Mertens, linear sieve; parallel `GAP11_JLL` §5 precursor): for `L=log X, l=log L`, `#{p≤X : g(p)>K} ≪ X exp(−cW)` with `W=L^{min((2+α)/3,3/4)}` at `K=exp(L^α)` (`0<α<1` fixed; `3/4` at `exp(C L^{1/4})`), at `K=L^β`, `W=L^{1−β/(z log 3)}/l^{1/(2z)}`, `z=3e·3^{−1/β}`, for fixed `log 3/(1+log 3)<β<log 3` (at `β=1`: `L^{1−1/(e log 3)}/l^{1/(2e)}`), and `W=L^{2/3}l^{1/6}`, `L^{2/3}l^{1/3}` for `β=log 3`, `β>log 3` (z82 G/G′ at the endpoints; z83 `notes/z83/BEYOND34_MOMENTS.md` I improves only the intermediate log-log factor, unchanged at `β=1`); no prescribed-p bound. Model comparison: FRONTIER §6, V.
  Pointwise effective breaks (`GAP_ES` §10): `K_gen(p) ≪ p^{0.187}`, `K_sub(p) ≪ p^{0.198}` (`K_sub ≪ log²p` PROVED rel. Lean-checked Dirichlet GRH, unrefereed, z82 `BEYOND_34` §9.4, `LIT_SCOUT` §2; not a bound on g). CONDITIONAL on ordinary prime level `D(0.9544)` (EH suffices; z83 `G11_OMEGA2` Thm C, no JLL) or thin-sequence `T₃⁻(0.455)` (Thm D, rel. z82 Thm 2 with its unrefereed JLL inputs and z80 G): `≍X/log²X` primes in `(X,2X]`, `p≡1 (840)`, have `g(p)=11`; CONDITIONAL on one signed mixed-root estimate `MR⁻(.578)` (implied by `D(θ)`, `θ>.578`; Thm F) the four-factor cap drops to **two**, all `≥X^{0.09}`, on `≍X/log²X` primes (separately, NZ-B for the original `.579` list). CONDITIONAL on G's signed primitive-weight estimate at `.18`: all `≥X^{.154}`, primitive mass `≫X/log^{3/2}X`, hence `≫X/log³X` distinct primes. Unbounded finite g CONDITIONAL on Dickson. CERTIFIED: max g=127 on 𝔐-primes ≤5·10¹² at 3,153,419,441,929 (first genus break k=27, 4 budget misses). External, unverified and earlier (Aug 2026, `Attitude-Adjuster/erdos-strauss`): max 131 below 10¹³, 155 below 10¹⁵ (`notes/z113/LIT.md` §5).
* **All seven ET period searches and good-word heights can be superpolylog (PROVED rel. inputs below, z78–79, z110–111).** For each large prime `f ≡ 3 (4)` some `p > f` has seven-chart ET minimum `H_ES(p) = f`; infinitely often all seven period searches exceed
  `exp((log p)^κ)`, `κ < 1/8` (PNT) or `κ < 1/4` (Gallagher, or the reduced-AP transfer rel. Dirichlet GRH; also without `(G)` along a clean-scale subsequence;
  `notes/z78/WILD_ES.md` §6, 192 panel minima CERTIFIED). At `0<κ<1/4` the seven-chart bound allows **any** prescribed Legendre signs on all primes `b<q≤c log p` with squares through an absolute b (`notes/z111/STEER.md`, rel. BLIND, z78–79 and log-free density (7) or Gallagher).
  Separately, for **each fixed prime least nonresidue q≥11** and `0<κ<1/3`, infinitely many `p≡1 (840)` have finite least **positive rational height** `max(U,V)>exp((log p)^κ)` for a negative HJ word of length ≤3 at `a≡U/V mod p`.
  `notes/z110/FREE.md` §§1–5, rel. finite check and z79 transfer (Montgomery/Landau–Page subsequence); `notes/z79/WILD_ES.md` §9 retains the `A_min` prescribed-endpoint result rel. `(G)`. Not a bound on all grammars.
* **Function fields:** ES_q(T) has no finite linear covering for q = 3^r, r ≥ 2 ((J)51, (J)56, (J)67). **q = 3, A = T²
  (z78):** both designated slice points x*_c are uncovered (former Conjecture 0.2), so no finite linear covering. PROVED rel.
  the tuple/parity and minimum-level reductions and Mason–Stothers (`notes/z78/F3_CONJ.md`; Opus reviewed §§1–5, then §§6–7
  with dependencies; `F3Endpoint.lean` checks only the large-level §6 algebra under its hypotheses). CERTIFIED separately:
  brute force N = 4..15, filtered census to N = 38. Not a result for A = T or integer ES. (z83, PROVED, monic model `FUNCTIONFIELD_ES.md` Def. 1.1; `notes/z83/ES_JUGULAR.md` Thm E:) for monic `A` of degree `k>0`, fixed `n>2k` and large `q` of characteristic ≥5, the only unit classes mod `A` in which **all** degree-`n` primes succeed are `−2` and `−D`, `D` monic dividing `A+1`; every other class has `O_n(q^{n−k−1})` successes (order attained on a family for `n>2(k+1)`).
* **Numerator blindness:** M^□ is a theorem for every M ≡ 0 (4), while 8/n fails at n = 131 and 241 ((J)41, FRONTIER §1). A proof needs a 4-specific input.

### E. Logic: weak arithmetic does not prove ES (PROVED, internal; nonstandard countermodels)
In each model a nonstandard prime fails ES. The models are *separate* unless stated, so do not combine their axiom lists.
Cross-lab reviews include Astra on z64–z65, Opus on z73–z84, and Fable and Opus on z111 (`data/z111/xreview/`, exact coverage per report).
* **Normal open induction** (+ gcd, irreducible divisors, and all true universal ring sentences) does not prove ES on any
  class of 𝔐; IOpen proves it on every other class mod 840 (`Z64_UNPROV.md`; + T1 and two squares: `Z65_LOGIC2.md`).
* **IOpen + Bézout + (Sep) + DL⁺ + Gram LLL in every fixed rank ⊬ ES** (z111, PROVED rel. the geometric and arithmetic inputs in `notes/z111/GHOST.md` §§1–17, model 3). One countable model has an infinite prime P, `P≡1` at every ordinary modulus, with **no** genus data (G) even without a cutoff. DL⁺ retains a cofactor coprime to the lifting coefficient. Not `U`: e.g. the elliptic window of §14 fails.
  Unlike `T_Π` below, this combines the digit and separation tests with Gram LLL in **all** fixed ranks; it does not retain the full `T_Π` package. Joint audit: `REVIEW_GHOST{,2,3}.md` in `data/z111/xreview/`.
  Extends `Z73_OPEN_BEZOUT.md`, `LOGIC_BEZOUT.md`; a **separate** `IOpen + Bézout` model has full collection, PD and TS (`LOGIC_BEZOUT_NORM_COLLECTION.md`). Prime-tail dichotomy with Dirichlet: `Z73_ES_ROW_DESCENT.md`.
* **External IOpen PIDs (all satisfy unary L(D), `IE1_ES.md`; no nonstandard one satisfies IE₁, `IE1_BREAK.md`):**
  * **Interval QR + TS PID (z76 strengthened z108, PROVED rel. `Z73_PID_SQUARE.md`, `LOGIC_PID_{INTERVAL,DIRICHLET}_AUDIT.md`, z75–76 incl. `notes/z76/QR_TS_BCM.md` and Pollack Thm 1; `notes/z108/COMPLEX.md` §9, two Opus reviews).** One countable external IOpen PID with Bertrand, internal Dirichlet, Lag, L(D), FacRoot, full internal prime QR (both supplements, two squareclasses) and universal TS has ES-failing primes in every interval `(a,a+b)`, `a≥1`, b infinite, in every standard primitive unit-square class. Yet every prime `p≡1 (4)` passes the bounded genus test: primes `d<p` and t, positive u with `p+d=4tu` and `−t` square mod d.
  * Separate full-QR + Dirichlet + Lag + L(D) PID where **P alone** fails least-nonresidue search (`notes/z76/IE1_BREAK.md`).
* **IOpen + Bézout + BCM + Lagrange (four squares) + full internal prime QR + universal TS ⊬ ES (z78, Opus-reviewed):**
  one countable model (recursive rotation repair of the z76 twisted dyadic-axis tower; both supplements, exactly two nonzero
  squareclasses modulo each odd prime, two squares at every prime ≡ 1 (4)) with P ≡ 1 (840) failing ES (`notes/z78/IE1_UNITS.md` §§1–3,
  strengthening `notes/z76/QR_TS_BCM.md`; not an external PID; fails even plain least divisor above a threshold below every BCM bound at P, also in pointed elementary copies and their convex subrings containing P, `notes/z82/BCM_LDIV.md` §2).
* **Variable-radicand Pell-window & power-cut models (z75–z84, Opus-reviewed; `IE1_ES.md`, `IE1_PUSH2.md`, `FAREY_PROOF.md`, `notes/z82/FAREY_IE1.md`, `BCM_LDIV.md`, `notes/z83/IE1_DECIDER.md`, `BCM_TS_LDIV.md`, `notes/z84/IE1_ALGO.md`):** **z82–z83 power cuts (`T_F`, `T_Π`, `T_mix`, twice independently Opus-audited):** countable power cut `T_F` combines `IOpen+Bézout+global (Sep)+Lag+internal Dirichlet+full supplied-unit PW+z80 factorial strings` with full Farey/`Th(n)`/proper binary reduction and `¬ES(P)` (`P≡1 (840)`); `T_F` fails the provable digit-lifting scheme `DL` (`IE1_DECIDER` §§1–3). **`T_Π`** adds all `DL` (scalar and nonscalar moduli); **`T_mix`** also adds proper elementary residue extensions at cut scalar primes `q>C` and Boolean affine least search (`BCM_TS_LDIV` §§6–11); both keep `¬ES(P)` and fail TS at `P`, BCM, and full unary `L(Div)` (smooth-product quintic). Separate earlier `T*` and `T_g` (`FAREY_PROOF`, `BCM_LDIV`) remain scoped as in FRONTIER §4.18.
* **Rank-four LLL excludes three power cuts (z84, PROVED; `notes/z84/IE1_ALGO.md` §§1–2,4,8–9, Opus R1 and Opus2).** Euclidean LLL at each fixed rank and ambient dimension is a `∀E₁` theorem of `U` and `IE₁⁻`. `T_Π` and `T_mix` fail it at rank four, rel. z81–z83 constructions (incl. `BCM_TS_LDIV` §§6.1,7.1,9) and rank-five quadric-field anisotropy, independently of §8.
  In a signed Bézout power cut over PA scalars `B` as in z81 `FAREY_PROOF` §2, with integer division and scalar four-square rigidity, rank-four LLL forces every element to be scalar (`IE1_ALGO` §9).
  The norm-seed cut also fails rank-four LLL, relative **in addition** to the §§2,8 interface audit (z81 `FAREY_PROOF` §§2–5,7,12; z82 `FAREY_IE1` §§2,7–11; z83 `IE1_DECIDER` §§6–8; no replay of z82 §10’s degree-two proof). Thus none of the three models `U` or `IE₁⁻`.
  The norm seed keeps the **positive** `T_Π` package (including its PA flag and factorial strings), with `¬ES(P)`, `P≡1 (840)`. One may embed any fixed finite Galois number field `L` of degree ≥2 in `T/PT`; alternatively choose the field to get TS, both QR supplements, the three `Q₂,₃` roots and any prescribed standard prime `ℓ≥5` as least QNR at `P`. These prescriptions are not independent; global `Q₂,₃` still fails.
  Separately, global `Q₂,₃+TS+supplements+all Th(n)+rational reduction+DL+¬ES(P)` coexist without `IOpen` (§5). `IOpen+(Exp) ⊬ ES` (base-2 exponential axioms, not induction with exp; rel. Kovalyov `arXiv:2611.32205` Thm 3.1, `Z64_UNPROV.md` and the z83 bounded-witness estimate; `LIT_SCOUT` §4, `IE1_ALGO` §11).
* **Window models (PROVED, separate; `notes/z78/IE1_UNITS.md` §§4–9, `notes/z79/IE1_BASE.md` §§3,11, `notes/z80/IE1_SPLIT.md` §§6,9–10,12–19).** z78 separates successive norm/elliptic windows; z79 realizes cofinal-PA Pell, standard balanced norm, positive-rank elliptic and z78 pointed-height windows in normal IOpen+Lag over any countable PA base. (z80) `IE₁⁻ ⊢ T=IOpen+Bézout+global (Sep)+IW₂`, yet `T ⊬ ES`: Model 2 (with Lag, Dirichlet, primary isolation, true-arithmetic cofinal PA ring) has ¬ES(P), `P≡1 (d)` on a nonstandard PA cut, least QNR 2 at P, Pell windows for nonsquares in the cofinal PA ring, standard balanced norm and standard positive-rank elliptic windows, and disc −4 reduction; full Farey, variable reduction, uniform prime short vectors, supplied-unit PW, BCM, `L(Div)` and `IE₁⁻` fail. No separation from `IE₁⁻`.
* **Not claimed:** independence from IE₁, IE₁⁻, IΔ₀, PA or ZFC; a standard counterexample; BCM in a PID (see FRONTIER §3
  for the nonstandard external-PID barrier on IE₁ and IE₁⁻ ES countermodels).

### F. Certified computations (exact, finite; engines and ranges are in the cited files)
* (★) holds at all 355,096,166 primes in 𝔐 ∩ (10¹⁰, 3·10¹¹] (`Z58_SUMMARY.md` §3).
* The non-square zeros of R in 𝔐 up to 10¹² are exactly 9 primes and 18 composites, largest 17,401,609 (one engine;
  `Z59_MSPLUS.md`). **(MS⁺₁₀₅)** (non-square n ≡ 1 (4), gcd(n, 105) = 1, n > 29,210,401) CERTIFIED to **3·10¹¹**: z58 to 10¹⁰, two same-lab engines on (10¹⁰,3·10¹¹],
  cross-lab replay on (10¹¹,2·10¹¹] and separately coded cross-lab verification on (2·10¹¹,3·10¹¹] (`notes/z75/DISPROOF_PUSH2.md`, `notes/z80/EXTREME.md` §§9,13).
* Odd non-square zeros up to **2·10¹⁰** (two engines in (10¹⁰, 2·10¹⁰], `notes/z75/DISPROOF_PUSH2.md`; earlier ≤ 10¹⁰ in
  `Z58_WILDCARD.md`, `Z59_SUMMARY.md`, `Z60_LOPEZ.md`): N_II only 4545; U_II only {105, 4545}; U₇ only the 8 composites of Z₇
  (105-multiples to 5·10¹⁰). On primes `p≡1 (8)`, six-cofactor U₇ Conjecture C (hence B and U₇) is CERTIFIED to **111·10⁹** (z68 to 10⁹; z81 one interval sieve + same-engine Opus replay on `(10⁹,111·10⁹]`, independent enumeration at the two new 3-cofactor exceptions; `notes/z81/S_U7_FORCE.md` §1).
* Among primes p ≡ 1 (4) up to **2·10¹¹**, the b = 1 line (López Type A) fails only at 193, 2521 and 66529 (two engines;
  `B1_LINE.md`, `notes/z75/DISPROOF_PUSH2.md`).
* **R₈ (C-even (★)) threshold floor:** 12 additional certified prime zeros across all classes in z75–z76 and z80 raise the in-𝔐 floor
  to **6,955,940,568,721** (≡ 361 mod 840, R = 42, full 8/p passes; independent exhaustive checks incl. Opus); no later prime zero on
  1 mod 120120 below 10¹⁴ (one AP engine, replayed). Earlier floors 1,590,284,203,561, 1,511,088,831,001, …
  (`notes/z75/DISPROOF_PUSH2.md`, `notes/z76/DISPROOF_COMP.md`, `notes/z80/EXTREME.md`).
* **Single-field and union censuses (z84, CERTIFIED; `notes/z84/GEOM_LATTICE.md` §§7,12).** `S₁(p)>0` iff `II₁(p)≠∅`; there are **27** prime zeros in 𝔐 through 10¹¹, last **`11,119,687,681`**. Three engines across two labs cover this 𝔐 census: divisor search, continued-fraction filter with complete divisor fallback, and the reviewer's segmented sieve.
  `II₁ ∪ I_q` (`q` least nonresidue) misses only **3361** among **all primes `p≡1 (4)` through 10¹¹**: Prop. 7 covers classes outside `𝔐 ∪ C₇`; exact `I_q` checks decide the remaining `II₁` zeros in `𝔐 ∪ C₇`. Above 10⁹ on `C₇`, only the lane's `hunt.c` and the reviewer's independent `II₁` enumeration cover the full range.
* **PC and FC (z84, CERTIFIED; `notes/z84/SUMPROD_EXPAND.md` §5).** Among all odd primes ≤ 10¹¹ and all 𝔐-primes ≤ 10¹², exactly `87481, 944329, 1915201, 5410441` lack a PC window; none lacks an FC window. For integer `p/4<x≤3p/4` put `k=4x−p` and let `S` be the divisor residues of `px` modulo `k`. PC tests `|S|>φ(k)/2`, FC tests `S·S=(ℤ/k)^×`.
  PC: three engines (lane Python and C, cross-lab C++) cover all odd primes ≤ 10⁸ and 𝔐-primes ≤ 1.9·10⁹. FC: Python at the PC misses, lane C and independent cross-lab enumeration cover all odd primes ≤ 10⁸.
  Beyond those respective ranges only lane C classified every prime; cross-lab checks cover 61,759 high-least-nonresidue primes, chunk populations and record windows, and ten histogram slices, not the entire extended census.

## 2. Current open targets (statements whose proof would matter)
Ranked by the campaign (Assessment). Definitions are in the cited files.
1. **(MS-U₇)**: U₇(p) for 𝔐-primes p > 10¹⁷. **(MS⁺₁₀₅)**: R(n) ≥ 1 for non-square n ≡ 1 (4), (n, 105) = 1,
   n > 29,210,401 (CERTIFIED to 3·10¹¹, coverage: §1F). Cleanest sufficient single-sentence targets. (MS) ⟹ (MS-U₇) ⟹ (MS-U) ⟹ (MS-II)
   (`Z57_SYNTH.md`, `Z59_MSPLUS.md`, `Z60_LOPEZ.md` §4.2, `Z60_SUMMARY.md` §5).
2. **H⁻_BM:** R(p) ≥ ε·M_BM(p) for large p (FRONTIER §2.4). Also conjecture **(S)** (`Z63_EUCLID.md`), now PROVED for all
   non-square n ≡ 1 (4) outside the exact **24 odd-square classes mod 840** (`notes/z75/CONJS_GEN.md` Thm 2, Opus-reviewed). For the z83 walk criterion see FRONTIER §6.
3. **Structure / U₇ / class groups:** U₇ Conjecture B and the six-cofactor clause of C remain open; the three-exception clause of C is **false** at `2,238,327,841` and `4,367,159,449` (`notes/z81/S_U7_FORCE.md` §1). `Z70_CLASS.md` open list (Rédei 4-rank, small-split-prime orbits, solution-graph moves); z81 §§4,6 bound abelian exponents of quadratic ring-class menus (dividing `2^r`, sharp via real-only menus; `4` with simultaneous reflection, e.g. common odd ramified `p`; `2` Hilbert-only). Information only, not divisor occurrence.
4. **Logic:** IE₁, IE₁⁻, IΔ₀ and IΔ₀ + exp remain open (no nonstandard external IOpen PID satisfies IE₁; assuming ES in ℕ, any IE₁⁻ ES countermodel is non-PID with nonstandard PA cut and `J ≠ 0`, `IE1_BREAK.md` §4). **One question (z83):** `IE₁⁻ ⊢ ES ⟺ IE₁ ⊢ ES ⟺ U ⊢ ES`, where `U` is the `∀E₁`-axiomatized closure of `IOpen` under bounded-existential induction on theorems (known conservation, credited to Kaye 1990 by Jeřábek 2020 §5; original unseen, exact form proved in `notes/z83/IE1_DECIDER.md` §10). The displayed least-search and numerical leastness schemes are not `∀E₁` tests; that alone does not classify their consequences. Global BCM is dispensable (`notes/z83/BCM_TS_LDIV.md` §10); `IOpen+(Exp) ⊬ ES` (`LIT_SCOUT` §4, rel. Kovalyov `arXiv:2611.32205` Thm 3.1). `IE₁⁻` proves fixed-rank Euclidean LLL (`z84 IE1_ALGO` §4), all digit lifts `DL` (`IE1_DECIDER` §§1,6), parameter-free Farey/Bézout, `(Sep)`, proper binary reduction, conditional Hurwitz descent, factorial strings over non-initial PA subrings, divisibility-minimal failure if ES fails, guarded prime reduction, and positive→negative Pell descent at primes `1 (4)`.
   **z84 (`IE1_ALGO` §9, OPUS2-audited):** the old cuts `T_Π`, `T_mix` and the norm-seed variant all fail rank-four LLL (distinct dependencies in §1E), hence none models `U` or `IE₁⁻`. In a **nonscalar signed Bézout power cut of the z81 §2 shape over PA scalars `B`, with integer division**, `U` would force each scalar cut prime `ℓ>C`, `ℓ≡1 (4)` (hence cofinally many scalar primes), to have a four-square representation with **at least one nonscalar coordinate**. **Equivalent target (z105, PROVED rel. compactness and the z83 comparison; `notes/z105/CLOSURE.md` §§19–25; no novelty claim, precedents in `data/z105/xreview/PRIORITY.md`):** in the signed presentation `U` is axiomatized over discretely ordered rings by existence of coordinate-unit local minima on nonempty integer boxes for all polynomials of state degree ≤5 (each fixed dimension, ring-element coefficients and bounds). Seek a model with this property and `¬ES`, or one polynomial family whose every such local minimum yields ES by the specified readings in every discretely ordered ring. Neither is known.
   **Tests any `U`-model must pass (z110–111, PROVED rel. inputs in the cited notes; no priority claim, limited Smith Q5.3–5.6 search in `notes/z113/LIT.md` §6.2).** `notes/z110/BRAUER.md` §§1–5 gives trivial Azumaya Brauer group and simultaneous external Jacobi laws (no induction with the symbol). `HOLZER.md` gives Legendre–Holzer from the prescribed modular data and fixed-rank Cassels shortening from a zero. `UNITS.md` §§1–5: ordinary number-field ideal classes and units modulo fixed powers persist. **Each fixed ordinary exponent `n>2`** of Fermat’s Last Theorem holds in `U` (not a variable-exponent assertion; Smith 1993 Q5.5–6; `notes/z111/FREY.md` §§1–7, rel. also Serre modularity, modular rank-zero finiteness and ordinary FLT or Mazur–Kenku). Fixed abelian varieties of rank zero gain no fraction-field points (finite Sha now rel. Lean-checked openai/math 386, z113 `notes/z113/LIT.md` §3).
   `QUAD.md` §§2–4: for fixed ordinary `m≥3`, `0<n∣Φ_m(z), (n,m)=1 ⇒ n≡1 (m)` (fixed-order Q5.3). `ARTIN.md` §§1–4: simultaneous ordinary ray-class tests at degree-one points over an infinite prime; embedding the ring class field in the residue field suffices for `P=x²+ny²`, fixed ordinary `n>4` (partial Q5.4).
   **Countermodel target (PROVED rel. the inputs of `notes/z109/MODEL.md` §§2–6 and `notes/z110/RISE.md` §§1–3; no priority claim, precedents in MODEL §0):** `U` proves exclusion K. At a prime `P≡1 (4)` ES supplies bounded genus data `(G)_b`, hence a unit t with **both** `t,−t` nonsquare. A `U`-model missing these data, e.g. one where every nonzero residue is a square or a negative square, would refute IE₁ provability of ES. None constructed. No general nonsquare theorem. In `U` uncut (G) is equivalent to a positive integral ternary Gram matrix of determinant P isotropic at 2; a nonzero vector of squared length `≤δP^{1/5}` for sufficiently small absolute δ suffices for `(G)_b` (z111, PROVED rel. `notes/z111/ORDER.md` §§1–6).
   **All-squares subcase only** (z110, PROVED rel. `QUAD.md` §§3–20 incl. Chang Cor. 11, `FIBRES.md` §§1–6): in a split `P−1=ab`, a odd and b dyadic, both are infinite (Smith p. 430); every positive odd divisor of `P^m+1` is 1 modulo `2^j` for all ordinary positive m,j. Also `P=x^k+c` with fixed ordinary `k=2^r≥2` and nonzero ordinary c forces `1−c` an ordinary k-th power. No contradiction. Also open: whether `IE₁` proves global `Q₂,₃`, TS or the full QR supplements; `L(Div)` in a BCM+TS ES-countermodel (`BCM_LDIV` §§3,8; z83 `BCM_TS_LDIV` §§4,8).
5. **Coverings:** all-depth sterility for the **15 remaining primes** `17 ≤ r ≤ 79`, `r ≠ 73` (each fails the current
   sufficient bound; `r = 13` is fully covered at level 1), above all `r = 17`. CERTIFIED: 5 and its inverse survive all
   seven families through **P depth 39 and Q odd level 39** (`notes/z80/R17_WALK.md` through P16 and Q39; z99 `notes/z99/DESCENT.md` P17–39, C++/GMP; independent Opus engines P1–39). PROVED: P search costs `exp(O(√L))` at depth L for these endpoints, without abc.
   **PROVED rel. explicit integer abc:** at a positive rational nonsquare endpoint `q/p`, `r∤pq`, a P or Q hit needs modulus `≤(10000rpqK)^600` with OpenAI EffectiveABC (`notes/z99/ENDPOINT.md` §1). Alternative `≤B^1000500` with Alpöge–Anonymous–Claude `AbcInequalityRationals` (external Lean check reported, unrefereed; B in `notes/z108/NEWS.md` §2): at 17 and `5,1/5` depth `<2^(2^24091)`. Enormous unchecked interval.
   No all-depth claim: the cylinder `5 mod 17¹⁴` contains P centres at arbitrarily large depths (`notes/z78/R17_PUSH.md` §2). F₃[T] Conj. 0.2 is closed (§1D).
6. **Analytic sub-problems:** FRONTIER §7 (e.g. θ > 3/4 on E(N) — z81 `SPECIFIC_CLASS` gives integer joint miss proportion `(log X)^{-kI_*+o_k(1)}` for fixed `k` distinct `3 mod 4` prime windows in `[log X,2 log X]`, conditional `.751` under (M) or `BEYOND_34` (U)+(P) and `N^{1−δ}` under (DR); no named-conjectural route to `θ>3/4` is known here; chart and comparison limits in FRONTIER §6; bounded cap `e*=O(1)` — uniform `1≤E≤log₂N` saving `L exp(−λ/(E+4))/log(2E+6)`, polylog pointwise log-cap for some absolute exponent without Chowla (`notes/z85/CAP.md`, §1B), `e*(p)≤10` for `n_p≤379`, in particular for all primes `p≤10²⁵` (z83, §1B); unconditional `g(p)≥11` i.o. — now `k=3` failure + `Ω_inert(x₇)≤4` all `≥X^{211/3000}` unconditionally, `≤2` CONDITIONAL on `MR⁻(.578)`, `g=11` on `≍X/log²X` primes `1 (840)` CONDITIONAL on `D(0.9544)` or thin `T₃⁻(.455)` with its unrefereed JLL inputs (§1D); `R(n)` unconditionally past `6/19` toward `3/10`; unconditional normal order `R(p)∼M₀(p)`, chart O at `a,C,b=X^{1/3+o(1)}`: the recombined two-cell nonzero-mode sum is `≪X^{7/6+o(1)}` with vanishing sieve exponent (or `≪_ε X^{7/6+ε}` for small fixed widths and sieve exponent), versus termwise `X^{4/3+o(1)}` and older BC `X^{19/12+o(1)}`. This transfer needs `O(X^{1−δ})`; the budget alone does not enlarge the covered area (`z84 NONCRT_POINTWISE` §7)).

## 3. Negative results: summarised, not listed
Most of the campaign's output is scoped no-gos, meaning "method class X cannot do it". They are kept out of this page on
purpose.
* **Where they live:** the barrier map as theorems is FRONTIER §3, the proof screening checklist is FRONTIER §4, and the
  dead ends are FRONTIER §6, one line each. Every no-go, scope included, is in its own note and in `WAVES.md`.
* **The pattern:** every analytic, sieve, spectral, automorphic, geometric, algebraic, dynamical, logical and cross-field
  re-encoding tried so far ends at B2, at a non-standard hypothesis, or at evidence. So a new memo that "ends at B2 again"
  is not news.
* **Rule for new work:** before starting, run the FRONTIER §4 checklist. A barrier only changes this page if it rules out
  a *broad* class of proofs that the current text does not already rule out (`AGENTS.md` §3).

## 4. Refuted or corrected claims (do not rely on the old versions)
* **Refuted, or refuted in the checked range:**
  * **z68 dense profile covering PC(F,η)** (not z84 PC): REFUTED for all F,η, even without bounding periods on profiles (z111, `notes/z111/BLIND.md` §1, PROVED rel. ET and Mertens). This invalidates a proposed sufficient hypothesis, not ES or the bridge implication.
  * Conjecture H₂ (polylog forest witnesses): `H4_NOT_POLYLOG.md`.
  * The (H⁻_𝔉) inequality fails at the checked primes with R_𝔉 = 0 < M_𝔉. M_𝔉 > 0 was replayed through the 10¹²-range
    scans, and zeros were found up to 10¹⁵. So any true version needs a large p₀, but the eventual statement is **not**
    disproved (`Z55_CROSSF.md` §4(ii)).
  * **Three-exception clause of z68 U₇ Conjecture C** (`c ∈ {1,3,5}` except `{3361, 21841, 76441}`): **false** at `2,238,327,841` and `4,367,159,449` (CERTIFIED, independent Opus enumeration, `notes/z81/S_U7_FORCE.md` §1; both satisfy B and six-cofactor C).
  * Q3 pivot universality, at p = 7,909,441: `Q3_PIVOT.md`.
  * x* sterile, at r = 13: `es-coverings-note`.
  * Former C_SQ, at 288, 336 and 4545: `espaper` v11.
* **z99 literature (Assessment, `notes/z99/LIT_UPDATE.md` §§1–3,6):** Sutherland reports independent Lean checks of explicit integer abc, Dedekind ERH and complex Schanuel (Dec 12; unrefereed; no local replay; fresh whole-closure Lean replay for Schanuel still running at snapshot). Not every companion claim is checked. These inputs do not supply a divisor at a prescribed prime.
* **z84 status updates:** Dirichlet GRH is Lean-checked (`notes/z84/LIT_SCOUT.md` §2; Sutherland Nov 27; unrefereed; vetted Dirichlet-only clauses relabelled above; no B2 transfer, `notes/z76/ALPO_TRANSFER.md` §7, `notes/z78/MASULLO_GRH_TRANSFER.md`). `T_Π` and `T_mix` are no longer `U`/`IE₁⁻`-unknown: both fail rank-four LLL (`notes/z84/IE1_ALGO.md` §9; erratum added to `notes/z83/BCM_TS_LDIV.md` §0).
* **z82 export corrections** (`notes/z82/BCM_LDIV.md` §9; `notes/z82/WALKS_FIBRES.md` §2): the two quadratic least-search failures are in different schedules; 14,476 excludes a small closed miss, not a small successful closure.
* **Corrections:** the coprime form of SQ is false at 105, 345, 561 and 5985 (`Z52_BANKED.md` §1(d)).
  `Z59_MSPLUS.md` Prop 2.2 is withdrawn.
* **Priority:** Do not claim the 3/4 bound, or its initial-segment `m^{−1/4}` form, as first: K-R-K (`m=4`, fixed `m`) and Trybushnyi (`arXiv:2611.14167`; uniform `K`, Zenodo 23188522 dated 2026-10-06 before our 2026-10-08 `m`-uniform commit) are earlier by dated evidence in `notes/z81/LIT.md` §0.4; public-visibility dates unverified. Several "new" items are known (FRONTIER §1, `Z58_LIT.md`).
* **Labels:** `espaper.tex` headlines labelled CLAIMED/PROVISIONAL stay provisional unless restated above.

## 5. Map of master files
| file | role | updated |
|---|---|---|
| `README.md` | orientation for humans | rarely |
| `AGENTS.md` | rules: where results go, anti-deluge policy | when the process changes |
| **`STATUS.md`** | **this page: curated current results** | at wave export if an `AGENTS.md` §3 rule fires; corrections immediately |
| `WAVES.md` | chronological log, at most 12 lines per wave | every wave |
| `FRONTIER.md` | expert reference: reduction, barrier map, checklist, records, dead ends, open problems | at wave export, in place |
| `OPERATIONS.md` | orchestrator directives, models, quota, pause state | when they change |
| `paper/README.md` | status of the write-ups in `paper/` | when a paper changes |
| `DISCOVERIES.md` | ledger (A)–(J)110, frozen 2026-10-19 | frozen |
| `STATUS_HISTORY.md`, `CAMPAIGN_SUMMARY.md`, `Z53_SUMMARY.md`…`Z60_SUMMARY.md` | historical snapshots | frozen |

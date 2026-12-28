# Opus review (second audit, priority): z122 FREEDOM R2 §§6–9

Reviewer: Opus 5.5 (Claude; author lane Astra). Commits reviewed: **`a11e948b0`** (R2 §§6–8) and **`ceecc0be5`** (adds §9, which supersedes the earlier pin; the verdict below applies to `ceecc0be5`).
Scope of this audit: **priority and statement/triage of R2** ("Type II denominators near m=p", §§6–8) and the new §9 ("largest-denominator spectrum"). Compared against Liu I/II (local Dec 27 snapshots `.pi/side-agents/campaign-z120/src/25677126.md`, `25677214.md`), the repository (z75, z119, z120, z121, STATUS, FRONTIER) and a bounded public search. The primary reviewer covers the mathematics. Here I only checked the main deductions as far as the priority/scope verdict needs them.

**Verdict: ACCEPT-WITH-FIXES** as a scoped, internally new formulation. **REJECT the HEADLINE triage.** No priority claim is warranted beyond "exact statement not located". The core existence content is weaker than published or circulated results and the repository's own STATUS §1A.

## 1. What R2 actually is, in the standard parametrisation

(15) is the clean Type II Rosati equation of Liu II §2.2/(2.4), `4ABCD = pA+B+C`, with **(A,B,C,D) = (T,W,u,F)**. The triple is `(BCD, pACD, pABD) = (uWF, pTuF, pTWF)`, and FREEDOM's m is Liu II's Type II modulus `q = 4ABD−1`. In Liu I Lemma 2.1, (2.1)–(2.2), m is `max(r,d)` for `rd = 4sp+1` with `s = T²F`. The largest denominator is `z = p(1+m)/4`, and m is the larger factor because `W>u`. Hence, identically,

    4z/p² = (m+1)/p = T/u + (W+u)/(pu).

So "m on both sides of p at distance ≍p/L^.01" (§6) and "4z/p² within ≍L^(−.01) of every τ∈[a,b]" (§9) are exactly the statement that **Type II solutions exist with a prescribed Rosati pair (A,C)=(T,u)**, uniformly for `T,u ≤ L^.01`, with the ratio T/u chosen near 1 (respectively near τ). The location follows from an algebraic identity. Being near m=p is not an extra phenomenon. For fixed (A,C), the condition is that `N=pA+C` has a divisor W with `N/W ≡ −1 mod 4AC` (FREEDOM also imposes `u|F`). This is the classical fixed-modulus "divisor in a residue class" covering problem. The §7.1 method (Mertens + one-sided `log|L(1+1/log Z,ψ)|` bound + Fourier on subset products of the prime set D, à la Erdős–Rényi) is standard. The note correctly claims no method priority.

**Required fix P1 (§§0, 6, 9):** state the theorem in this form ("uniform prescribed-(A,C) Type II existence; location of m and of the largest denominator via `4z/p² = T/u+(W+u)/(pu)`") and cite Liu II (2.4) and Liu I Lemma 2.1 for the dictionary. At present a reader could take "denominators near m=p" for a new geometric phenomenon.

## 2. Prior art and the internal record for the existence/count part

* **Liu II Thm 9.2** (Zenodo 25677214, unrefereed; local §9.1, first bullet, with F(T)=T, M=1, arbitrary start r; constants "not on the starting index"). In **any** H consecutive integers, outside `O(H exp(−c(log H)^{3/4}))` indices, every prime `>D` has `≫(log H)^{3/4}` distinct offsets t with a **Type II** representation. This makes the same kind of shift-uniform, arbitrary-height, absolute-count claim, and its exceptional set and multiplicity are far stronger than R2's `O(H/L^1.01)` and `≫L^.04`.
* **Internal, z75 `notes/z75/ANALYTIC_PUSH2.md`** (STATUS §1A, Opus-reviewed): per interval `(M,M+H]`, outside `H exp(−c(log H)^{2/3})` primes, both C-parities of (★) have `≫(log H)^{2/3}` Type II witnesses. (★) is the Rosati `A=T=1` slice, so it has `m≈p/u<p`. It gives no two-sided location, but it is a stronger shift-uniform Type II lower tail.
* Shift-uniform ES exceptions: Liu II Thm 9.1, `paper/es-mn-short-note` and the internal 3/4 note. The stretched-exponential bounds there dwarf `H/L^1.01`. Note that `H/L^1.01` is only a `(log H)^(−.01)` saving over the Brun–Titchmarsh majorant `H/log H`.
* Liu I studies the **least** largest denominator `H(p)` at the scale `p^(3/2)` (Thms 3.x, 4.1, 5.1). This is the nearest literature on the largest-denominator statistic, but it sits at a different scale. Nothing there addresses the `p²/4·τ` slice. In arXiv:2609.09204 (Thm 1.2), Type II concentration controls `Y≤K` counts, not the location of Z. Elsholtz–Tao Thm 1.8 (almost-all `f(p)≫(log p)^{0.549}`, relative density one among primes; abstract/statement checked only) is a stronger almost-all multiplicity, but it is neither shift-uniform nor sliced.
* Bounded public search (3 queries + 2 fetches; Elsholtz–Tao, 2609.09204, ES largest-denominator distribution, short intervals). **No statement located** of uniform prescribed-(A,C) Type II existence, of two-sided m around p, or of a dense normalized largest-denominator spectrum on `[a,b]`. This is *absence of evidence* from a bounded search. ET's proof of Thm 1.8, Vaughan 1970, Hall–Tenenbaum *Divisors* (divisors in residue classes) and Kastoris/Trybushnyi full texts were **not** checked for a fixed-(A,C) statement. A fixed-(A,C) almost-all result is plausibly folklore.

**Required fix P2 (§0 Label/Review, §6 lead):** add a prior-art sentence. Liu II Thm 9.2 and z75 give stronger shift-uniform Type II existence/multiplicity. R2's only new content is the uniform prescribed Rosati pair (hence the location of m and z) and the factorization of m used for the mixed source. Wording: "no priority claim; exact statement not located in a bounded search".

## 3. The "mixed exit" layer is a re-encoding

The source (16) is **constructed from the solution**: `q=d²A, Q=cB`, `qQ = um = pT+W`, `r=W`. The payment is REM (12) **row 1** (§6.1 says so). Beyond Type II existence, the mixed requirement only adds that m has two primes `b∈(H^.02,H^.03]`, `b≡d mod T`, to exponent one with equal χ. Reachability uses R1 §2 on top of this solution's existence. It gives no pointwise leverage and does not contradict R1 §5, whose tangent chart (4)–(5) is dropped (the note says so).

**Required fix P3 (§0 R2 sentence):** "reachable from signed short packets by a single strict product-divisor step" must say *which* packet. One step is from the reverse-orientation short packet at `cB` built from the solution, which needs `χ(u)=−1`. From an arbitrary signed short packet with `q₀≤√p/H^.07`, it takes at most three steps, and only in the interval (K=1) statement (§6, last paragraph).

## 4. Statement/cost spot checks (not a full math audit)

* §7.1 exponents: `−3/8+(log 2)/3+.03 = −0.114 < −.10` ✓. The Fourier bound `φ(M)L^(−1/12)=o(1)` with `φ(M)≤4L^.03` ✓, and `(log 2)/6−.03=0.0855>.07` ✓. The one-sided L-value bound avoids Siegel zeros ✓.
* §8 budget is tight but OK. Chebyshev on X costs `L^(−.04)` relative, which gives `Hλ²L^(−1.04)` per triple. The union over `≤L^.025` triples (T,u,d) gives `Hλ²L^(−1.015) = o(H/L^1.01)` ✓. Failure of (17) costs only `L^(−.10)`, so **the 1.01 exponent is set by the variance step**. The note could say this.
* Intervals: `u=d²c∈[.27,.5]L^.01`; `T=u+1, u−3` are `≡0 (4)` and coprime to u since `3∤u` ✓; `m−p = p/u+W/u` and `−3p/u+W/u` ✓.
* §9 (`ceecc0be5`): `u≤L^.01/(2(b+2))` ✓. `[τu±1, τu±13]` has length 12 and contains three multiples of 4, and the large primes c≠d each exclude at most one ✓. `z=pTWF` is largest since `W>L^10>u` and `pT>u` ✓. `|4z/p²−τ|∈[1/u,13/u]+o(1/u)`, i.e. `≍_b L^(−.01)` (the constant depends on b only) ✓. All needed (T,u) are covered by §6's simultaneous statement, so no union over τ ✓. Making d **prime** in §9 (§8 only had `d≡1 mod 6`) is needed and is stated. **Fix P4 (minor):** say that §9's O-constant and the `≍` depend on b alone, and that §9 re-runs §8's CRT selection with the new V (the exceptional count is unchanged).
* **Replay, §6.1 example** (sympy, uv, `ulimit -v 2GB`): p prime, `p≡1 (840)`. `W=31·71 | N`, `W≡−N mod 4u²T`, `F` integral with `u|F`, and the ES identity is exact. `m=103·503·1103·138172391537`, each b `≡3 mod 100` with χ=−1, `χ(m)=−1`. `B=51809`, `A=152404147865311` (composite, which is fine) with `χ(A)=−1`. `q=1371637330787799` and `Q=569899` both have χ=−1, `qQ=pT+W`, the REM site has `r=W=2201` and `w=(q+W)/4`, and the reverse orientation has `w'=5721`, `4v'w'−cB=2201`, `p>200v'²(cB)²` ✓. **Cosmetic (P5):** the example has `d=3` (so `3|u`), which violates §8's two-sided admissibility (`d≡1 mod 6`). Only `T=u+1` is shown, so it is not an instance of the two-sided theorem. Say so.

Not checked: the §7.2 variance/covariance bookkeeping and the §8 Bonferroni transfer (19) line by line; R1 §§1–5 (previous Opus review); Liu I/II proofs; full texts of ET, Vaughan, Kastoris and Trybushnyi.

## 5. Triage recommendation

* R2 + §9: **not HEADLINE, no STATUS delta.** STATUS test: a strong number theorist reading only STATUS loses nothing important. §1A already holds stronger shift-uniform Type II results (z75), and Liu II Thm 9.2 is cited in the repo. What remains is a prescribed-parameter slice plus an internal-chart re-encoding.
* Proposed class: **scoped positive construction / DATA-level**. One WAVES line. Optionally merge one FRONTIER §6 line with R1's §5 entry: "the mixing barrier is chart-specific; with a free source chart, mixed REM-row-1 exits exist outside `O(H/L^1.01)` primes per interval (rel. Mertens, SW, fixed-AP PNT; FREEDOM §§6–9)".
* If the orchestrator wants a STATUS mention anyway, it should be at most one clause inside an existing §1A almost-all bullet ("largest Type II denominators are `L^(−.01)`-dense in `(p²/4)[a,b]` outside `O(H/L^1.01)` primes per interval"). It must carry the "not located; method standard" caveat and must not be its own row.

Required fixes: P1 (restate as prescribed-(A,C), with the Liu II (2.4)/Liu I L2.1 dictionary), P2 (prior-art sentence: Liu II Thm 9.2, z75, ET Thm 1.8), P3 (§0 reachability wording), P4 (minor §9 constants), P5 (example caveat). Change the triage line from "HEADLINE candidate" to the class above.

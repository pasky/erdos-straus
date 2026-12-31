# FRONTIER — the Erdős–Straus problem: expert reference (base text 2026-10-19, inline (zNN) updates through z136)

> **For the short current picture read `STATUS.md` first.** This file is the deep reference: the reduction, the barrier
> map, the checklist, the records, the dead ends and the open problems. Edit it in place, under the rules in `AGENTS.md`
> §4. Do **not** add per-wave blocks at the top; wave news goes to `WAVES.md`. The z61–z70 and z72–z84 wave blocks are at
> the end of §7, including the z84 literature digest (`notes/z84/LIT_SCOUT.md`). For the December 3–15 screens and the scope of external Lean checks see `notes/z99/LIT_UPDATE.md`, `notes/z108/NEWS.md` and `FAMILY.md` (z108, Assessment); earlier literature notes for z58 and z71 are in the box below.

*Audience: a strong number theorist (or a fresh AI team) who has never seen this repository and wants to start from the current
frontier instead of rediscovering it. Task O279 (consolidation C3). No new mathematics here: every statement is a summary of a
repository file, with a pointer. When a summary and its source disagree, the source wins.*

> **The Erdős–Straus conjecture (ES) remains open: no accepted proof found as of the 2026-12-15 snapshot.** No case of "ES for all large primes" is
> proved here, conditionally on any standard conjecture or otherwise. The baseline literature check ran through 2026-09-28
> (`LITERATURE_2026.md`; verification record re-checked 2026-10-18). For gaps in specific December claims and search limits see `notes/z99/LIT_UPDATE.md` §§2,7 and `notes/z108/NEWS.md` §§3–4 (z108, Assessment).
> *(z58: literature addendum in `Z58_LIT.md`, sources accessed/searched 2026-11-05; bounded searches, not a completeness
> guarantee. It includes the priority item under "Exceptional set" in §1; the K-R-K standard-axiom CI closure is at the
> 2026-10-30 commit.)*
> *(z71: literature refresh `Z71_LIT.md`, accessed 2026-11-10 — every arXiv math.NT listing of 2026-09-28 … 11-10 screened by
> title, keyword sweeps elsewhere, bounded web sweep; orchestrator-reviewed, no cross-model review. No new mechanism. New ES
> item: Dahan, arXiv:2611.08717, under "Exceptional set" in §1.)*

*Orchestration directives (papers are campaign artifacts, edit freely; wave mechanics): `OPERATIONS.md`.*

**Labels** (as in `DISCOVERIES.md`). PROVED = complete proof in the repo, possibly *relative to* named inputs (including internal results where specified);
CONDITIONAL = proved assuming a named hypothesis (Dickson, Hypothesis H, SEL, …); CERTIFIED = an exact finite computation,
independently reproduced; EVIDENCE = numerics or heuristics only; CONJECTURE = stated, open; Assessment = a judgement or
interpretation, not a theorem. *(For z58–z60 and z84 data, CERTIFIED denotes the exact finite computation in the cited
memo, with its stated engine and independent-check coverage. It does not mean a second full-range census; the ranges
independently reproduced or checked pointwise are specified separately.)* Everything PROVED here is *internally* reviewed (hostile reviews in `reviews/`), and **none of it
is externally refereed.** Pointers like (J)100 are entries in the ledger `DISCOVERIES.md`.

**One-paragraph summary.** After ~280 tasks, a dozen phases and two advisory boards with seats from three labs, every route the
campaign or its sibling (`../erdos-straus-astra`) tried ends (Assessment, R290 repair) at one statement: *a single specific integer, determined by p,
must have a divisor in a residue class whose modulus is itself part of the solution* ("B2", the tied-modulus divisor
event), with only polylog(p) expected winners. In counting form this is a **one-sided lower tail at one integer**,
R(p) ≥ ε·M_BM(p), where the main term M_BM(p) ≫ (log p)² is now an unconditional theorem and the odd-square obstruction
(T1) is built into it exactly. No standard conjecture is known to imply this lower tail, and a literature survey found no
every-n theorem of this shape (polylog main term, no averaging) for any natural problem. §3 maps the barriers as theorems with scopes,
§4 turns them into a five-minute screening checklist, §7 lists well-posed sub-problems.

## 1. The problem and the known landscape

**The problem.** ES: for every integer n ≥ 2, 4/n = 1/x + 1/y + 1/z has a solution in positive integers. A solution for n
gives one for every multiple of n, and the classes n ≡ 0, 2, 3 (mod 4) have identities, so ES reduces to **primes
p ≡ 1 (mod 4)**, in practice p ≡ 1 (mod 24). Mordell's identities reduce further: a counterexample must lie in
n ≡ 1, 121, 169, 289, 361, 529 (mod 840) — the square classes mod 840. These "Mordell-hard" primes are where all difficulty
sits (`AMPLIFY_EXCEPTION.md:7–12`, `LITERATURE_2026.md`).

**Verification.** ES holds for all n ≤ 10¹⁷ (Salez); Spiridon Mihnea and Dumitru C. Bogdan (arXiv:2509.00128, 2025, unrefereed preprint) report
10¹⁸ (`DISPROOF_AVENUES.md:63`). (z113, external and unrefereed, `notes/z113/LIT.md` §5:) Bushko (Zenodo 10.5281/zenodo.25268224, Dec 2026) reports ES for 2≤n≤10¹⁹ and an ET Type II solution at every prime <10¹⁹; an anonymous Aug-2026 repository reports a sieve over `[255255, 18446744065119614976)`. (z136, `notes/z136/PRIORITY.md` §4, external EVIDENCE only:) Wei Yan [v2.0.0](https://doi.org/10.5281/zenodo.25822794) reports ES through 10²¹, both types used, two CUDA wheels; post-sieve Lean witness checks do not certify sieve/index completeness or I/O, no local replay. Internally (EVIDENCE): f_I(p) ≥ 1 and f_II(p) ≥ 1 for every prime 5 ≤ p ≤ 10⁸ (Type I and Type
II separately); min f_II/log³p ≈ 0.012 (STATUS_HISTORY, phase (I)). Adversarial searches at 10¹⁸–10²⁵ (BPSW-probable primes) never
approached failure: the hardest relative to controls, p = 2054098191162848070241, still has 870 solutions on its cheapest 1024
e-slices alone (0.26× controls); the smallest absolute count seen was 612 (`DISPROOF_AVENUES.md:246–290`, EVIDENCE).

**Parametrisations (Elsholtz–Tao, ET = J. Aust. Math. Soc. 94 (2013)).** ET call a solution (x, y, z) of 4/n Type I if n | x and n is coprime to y, z, and Type II if
n | y, z and n is coprime to x; for a prime p every solution is Type I (p divides exactly one denominator) or Type II (two).
(R290 repair: for composite n the coprimality matters — 4/9 = 1/3 + 1/18 + 1/18 = 1/4 + 1/6 + 1/36 are neither type, and T1
below is false for the naive "n divides one/two denominators" reading.) In divisor form (`CONDITIONAL_ES.md` §1, PROVED):
* Type I ⟺ f | p² + 4c²d with f ≡ −p (mod 4cd); Type II ⟺ ff′ − 4c²dp = 1 with f ≡ f′ ≡ −1 (mod 4cd).
* e-slice form: ES(p) ⟺ ∃ e ≡ −p (mod 4) with −1 ∈ {ab⁻¹ mod e : ab | N}, N = (p+e)/4 (Type II) or (pe+1)/4 (Type I).
* Counts: Σ_{p≤N} f(p) is ≍ N log²N up to a log log N (ET Thm 1.1); the average of f(n) over all n is ≍ log³n; for almost
  all n, f(n) ≥ (log n)^{log 6 + o(1)} (Elsholtz–Planitzer). Expected solutions per prime are therefore *polylogarithmic*.

**The odd-square obstruction T1** (ET Prop 1.6; Yamamoto 1965; Bright–Loughran Cor 1.3–1.4). For odd m,
f_I(m²) = f_II(m²) = 0: odd squares have no Type I/II solutions, although all local, genus and spinor conditions hold there
(`reviews/redteam-automorphic.md` §4, phase (I) Prop 8.3). (This is no obstruction to ES(m²): any solution for m scales to one for m².) T1 is the single most
useful test in this document: **any mechanism producing Type I/II solutions must contain a step that is false at n = m².**

**Brauer–Manin (Bright–Loughran 2020, BL).** U_n : 4xyz = n(xy + xz + yz) has Br U_n / Br ℚ ≅ ℤ/2, there is **no
Brauer–Manin obstruction to ES at any n ≥ 2** (BL Thm 1.1/1.8; n = 1 *is* BM-obstructed), a BM obstruction to strong
approximation always exists, and BM does not explain all failures of strong approximation (`LITERATURE_2026.md:224–230`,
`DISPROOF_AVENUES.md:18–53`). So a counterexample would be a non-BM integral Hasse failure.

**Exceptional set.** Vaughan (1970): E(N) ≪ N exp(−c(log N)^{2/3}). The campaign's original line (all internal, unrefereed):
* E(N) ≪ N exp(−c(log N)^{2/3}(log log N)^{1/3}) (`paper/vaughan-loglog-note.tex`; PROVED).
* **E(N) ≪ N exp(−c(log N)^{3/4})** (`paper/es-threequarter-note.tex`; INTERNALLY PROVED, three reviews incl. a blind
  audit). Extends to every interval of length H (E(I) ≪ H exp(−c(log H)^{3/4}), (D)30) and to m/n uniformly in m ≥ 4
  (E_m(I) ≪ H exp(−c(log H)^{3/4} m^{−1/4}), (D)31).
  *(z58 priority note, `Z58_LIT.md` §2.1; cross-model reviewed.)*
  * **External prior claim.** Kandukoori–Ramesh–Kumar (K-R-K), *An improved bound for the exceptional set of the
    Erdős–Straus equation*, state Theorem 1: E(N) ≪ N exp(−c(log N)^{3/4}) for all N ≥ 3, with the same saving for
    exceptional primes. Theorem 2 covers E_m for each *fixed* m ≥ 4.
  * **Source.** PDF dated 2026-07-29, archived in `data/z58/lit/sources/`; no arXiv record was found; unrefereed as far as known.
  * **Lean repository.** The root commit is dated 2026-07-30 and already has the 3/4 saving, then conditional on nine
    named analytic axioms. HEAD `f6c99eaa` (2026-10-30) closes with Lean's three standard axioms: the CI was verified,
    the project was not rebuilt locally, and the analytic proof was not re-audited.
  * **Chronology.** The campaign's note was first committed 2026-09-06. That date dates the file, not the discovery.
    Exact public priority is unverified (no dated public snapshot).
  * **Required wording.** Cite K-R-K wherever the internal 3/4 bound is mentioned. Do not call the campaign's bound
    first. *(Applied 2026-11-05: the note's abstract and introduction now cite K-R-K and claim no priority.)*
    *(z59 PAPERS, `data/z59/papers/CHANGES.md`: the sweep now covers every note quoting 3/4 — "claimed earlier", no
    priority, "shares this architecture but differs in its details"; false "no 3/4-type bound for m ≠ 4" and "first
    exponent improvement since 1970" claims removed. `es-mn-short-note` claims new only the short-interval/progression
    forms, uniformity in m, Cor D, Thms U, L′, relative to K-R-K's *stated* theorems; the K-R-K analytic proof is still
    not audited.)*
  * **Comparison, not priority** (z133, Assessment): distinguish short intervals and progressions, initial segments and dyadic prime densities. See `paper/README.md`, `notes/z133/UNIFORM.md` §6 and §5 below. Count-note Theorems A–D are separate.
  * *(z81 priority note, `notes/z81/LIT.md` §§0.3–0.4; Astra cross-reviewed.)* **Trybushnyi**, `arXiv:2611.14167v1` (2026-11-10; Zenodo Lean deposit `23188522` dated **2026-10-06**, before our `2026-10-08` `m^{−1/4}` commit), states explicit uniform-`K` bounds `E_K(N) ≤ N exp(−c((log N)³/K)^{1/4})` (part (b): `4 ≤ K ≤ h³/2⁹⁰`, `Kh ≥ 2⁶¹`, `h = ⌊log₂N⌋ ≥ 4096` (base 2); Cor. 1.2 from (a), in the later deposit: `E₄(N) ≤ N exp(−(log N)^{3/4}/8689)` for `N ≥ 2^{2^{64}}`, Lean 4.22 formalised as stated; proofs/Lean not audited here) and an independent-model square-sieve 3/4 barrier (Prop 11.1). K-R-K v3 (2026-11-06) is editorial. Do not claim the initial-segment `m^{−1/4}` form as first. (z99, Assessment, `notes/z99/LIT_UPDATE.md` §2) Trybushnyi v2 (Dec 8) states the same exponent with uniform `4≤K≤(log N)³/B` for `N≥N₀`; see also Liu on fixed polynomial inputs and moving shifts, and Murakami on deep Type II witness moduli. These are not pointwise existence results for ES.
  * Akaka Zenodo v0.8 (22905042, 2026-09-22) claims, as an author claim with a *claimed* Lean certificate and specialist
    review outstanding: there are absolute constants c, C, X₀ > 0 such that for every real X ≥ X₀ and each integer
    4 ≤ m ≤ (log X)³, at most CmX/(log X)⁴ primes in (X, 2X] have R_II,m(p) < c(log X)³/m. This concerns the full
    strict Type II family. If correct it implies the high-representation side (Thm U) by dividing by the prime population and taking `log X≥C_ε m^(1/3)`, not the matching low-representation side (z133, Assessment; `paper/README.md`).
  * *(z71, `Z71_LIT.md` §2.1.)* **Dahan II**, arXiv:2611.08717v1 (2026-11-05, 109 pp., unrefereed; proofs not audited).
    Thm 7.12 states E(N) ≪ N exp(−c′(log N)^{5/7}/(log log N)^{2/7}) — weaker than 3/4; the paper cites neither K-R-K nor
    any 3/4 bound. Its §7 sieve (prime p × rough cofactor q ≤ exp(c√log Z), conditional CRT independence, even Bonferroni
    majorant, Bombieri–Vinogradov) has the architecture of K-R-K and of the campaign's note with a shorter cofactor
    range, which is where 5/7 instead of 3/4 comes from (Assessment). Its "exponent 1 − o(1)" (Cor 6.12) is for a
    structurally defined subset E₂^small of the exceptions, not for E(N); the complementary "diffuse" component is left
    open by the author. Its pointwise part rests on an explicitly open "Hypothesis T" (Thm 9.7(b)): some Type II e-slice
    with prime e ≤ (log n)^A succeeds — B2 with a polylogarithmic cap (Assessment). Dahan I (arXiv:2608.24035) now has a
    v2 (2026-11-05) with shifted theorem numbers; repository citations refer to v1 (map in `Z71_LIT.md` §2.1.4).
* 3/4 is proved *sharp* for every CRT/coefficient-sum sieve architecture analysed (`EXCEPTIONAL_KARY3.md`, (D)24; STATUS_HISTORY
  "Exceptional-set exponent"); θ > 3/4 needs non-CRT input (tuple counts of growing order, residue-dense large sieves, weak
  SPW — each reduced to a precisely stated open statement).
* Elsholtz–Tao's Type I sum: **Σ_{p≤N} f_I(p) ≪ N log²N unconditionally** — removing the log log N that ET list as open
  ((D)32/32a/32b, `paper/es-typei-heegner-note`; PROVED relative to Kuznetsov/Petersson, Weil, twisted Weil, Selberg 3/16,
  λ₁(SL₂(ℤ)) > 1/4; *needs expert scrutiny*).

**Thin infinite families proved here** (PROVED, some computer-assisted; see §5 for the z85 two-exponent and Lean `m²−11` results): ES holds for all
n = 4^s + k, k ∈ {9, 33, 57, 81, 105, 129, 153, 177, 201, 225, 249, 273, 297} ((J)62, (J)69; k ∈ {33, 273, 297} in z75,
Opus-reviewed `notes/z75/THIN_CYCLO.md`), all **`(4^m − 1)·2^s + 1` for `1 ≤ m ≤ 30`** (`3`, `15` and `63` **Lean 4
verified** in `Proth3.lean`, `Proth15.lean`, `ProthCore.lean`; `255, 1023, 4095` in z77 `PROOF_S_WILD.md`; m = 7–10 in z78 `PROTH_ALLM.md` §3; m = 11–12 in z79 `notes/z79/PROTH_ALLM.md` §4; m = 13–30 in z80 `notes/z80/PROTH_CORE.md` §§2, 9 (computer-assisted, no primality assumption);
good-word core progressions and density-one exponents for `2 ≤ m ≤ 200`, `m = 365, 1094` (z80, `notes/z80/PROTH_CORE.md` §§1,8), `h = 4^i+1`, `2^{12t+6}+13`, and z79 qualifying infinite classes at every `v₃(h) = j ≥ 1` (full progression-relative density for qualifying `3 ∥ h`; `3^j|s` or `3∤s` for `j>1`) and odd-order `h = 7^{4t+2}` / 8-prime products (`h ≡ −1 (5)`), plus simultaneous 28-class/density-1 transfer, `notes/z78/PROTH_ALLM.md`, `notes/z79/PROTH_ALLM.md`), all `7·4^s + 9`, `k y³+1` on a progression of positive `y` (`h = 7^i`, z78) and `24(a³+b³)−23` on positive `(1,0) mod 35, (5,17) mod 23` (`N^{2/3+o(1)}` distinct values, `notes/z79/ES_ENGINE.md`), and **infinitely many non-ET-coverable families**:
`15·b^s + 1` (`b ≡ 2 mod L`, `THIN_CYCLO.md` §2) and fixed-base-2 `c_J·2^s + d_J` with distinct odd `c_J` (`PROOF_S_WILD.md`
§3). None of these Proth/`c_J·2^s+d_J` families admits a finite ET/divisor covering, and none transfers to primes ((J)76;
z75 thin-core barrier `notes/z75/PROOF_WILD2.md` §2).

**Other numerators.** m/n for m ≥ 5 has genuine exceptions for large m (Schinzel exceptions n_m ≥ exp(m^{1/3+o(1)}),
Pomerance–Weingartner, *Ramanujan J.* 69 (2026), art. 31, per z58 LIT); **8/n fails at n = 131 and 241** (E₈ ∩ primes < 2000 = {2, 3, 11, 17, 131, 241}; `AMPLIFY_EXCEPTION.md`
Thm 2.5, CERTIFIED; the 8/n failures are known, PW Table 1). 5/n and 7/n have no known exception (7/n: none in [3, 10¹³],
PW). This matters for §4: a numerator-uniform argument without a threshold would prove 8/131 ((J)41).

## 2. The reduction everything ends at: the single-integer lower tail

### 2.1 The (★) count and its exact forms (PROVED; `SINGLE_P_COUNT.md:40–94`, `BM_CORRECTED_COUNT.md:24–25`)

For odd n ≥ 3 let **R(n) := #{(u, B, C) ∈ ℕ³ : 4uBC − u − B = n}.** Each triple gives the Type II solution
4/n = 1/(uBC) + 1/(nBC) + 1/(nuC) (injectively, `PARITY_AUDIT.md` Lemma 2.1′), so **R(p) ≥ 1 ⇒ ES(p).** (★) is the c = 1
line of Elsholtz–Tao Type II (the h = 1 subfamily). Equivalent forms for a prime p:
* pair form: R(p) = #{(u, B) ∈ ℕ² : gcd(u, B) = 1, p ≡ −(u+B) (mod 4uB)};
* divisor form: R(p) = Σ_{C≥1} #{d | 4Cp + 1 : d ≡ −1 (mod 4C)} (twice the count with d < √(4Cp+1); R(p) is even);
* trial form: R(p) = Σ_{(u,C) ∈ 𝓡} 1[(4uC − 1) | p + u], |𝓡| = (p/4) log p + O(p) (`PARITY_AUDIT.md` Lemma 2.1);
* SL₂ form: matrices [[a, p],[c, d]] ∈ SL₂(ℤ) with c ∈ 4ℕ, a, d ≥ 1, a ≡ d ≡ −1 (mod c).

So R(p) is a sum of ≍ p log p rare events with polylog mean: the *tied-modulus divisor event* of §3.

**Genus split.** With 𝒫(n) = {(u,B) : gcd(u,B) = 1, u + B odd, 4uB − u − B ≤ n}, q = 4uB, a = −(u+B):
R*(n) = Σ_{𝒫(n)} 1[n ≡ a (mod q)] = M_gen(n) + X(n), where M_gen is exactly the contribution of the characters of order ≤ 2
mod q and X that of order ≥ 3; R*(p) = R(p). **T1 lives entirely in the genus part:** M_gen(m²) = X(m²) = R*(m²) = 0.

**Census** (CERTIFIED to 10⁸ by two independent engines, extended to 10¹⁰ by one): among primes p ≡ 1 (4), (★) fails at
exactly **14 primes ≤ 10¹⁰**, from 409 to 8 813 281 ((J)89, `B1_LINE.md` §3.6); the b = 1 line (López 2024 Type A: p + 4d has a divisor ≡ −1 (mod 4d)) fails exactly
at 193, 2521, 66529 among primes p ≡ 1 (4) ≤ 10¹¹; the union of the two lines never fails ≤ 10⁸ ((J)89, (J)90). Note: (★)
failing is *not* ES failing. *(z56.)* Two further independent engines (`Z56_FAMDESIGN.md` §4.3 decider, `Z56_PRIMET1.md` §4.2
sieve) reproduce exactly these 14 zeros and find none in (8 813 281, 10¹⁰]; their cross-reviews checked stored outputs and
samples, not a full 10¹⁰ rerun.

### 2.2 The Brauer–Manin main term (PROVED, unconditional; `BM_CORRECTED_COUNT.md` §§1–2, (J)100)

* **BL's Brauer class is one Kronecker character per pair** (Thm 1.1): at the rational point P_{u,B} = (uBC, pBC, puC),
  inv_∞ α = −1 and inv_p α = (−uB/p) = χ_{−4uB}(p), while χ_{−4uB}(−(u+B)) = −1 identically. In the orthogonality expansion of
  1[p ≡ a (mod q)], the pair {1, χ_{−4uB}} contributes φ(q)⁻¹(1 − χ_{−4uB}(p)) = φ(q)⁻¹(1 + inv_∞·inv_p). BM is *one* of the
  s(q) real characters mod q, not the whole genus layer.
* **Definition.** M_BM(n) := Σ_{(u,B) ∈ 𝒫(n), gcd(n,q)=1} (1 − χ_{−4uB}(n))/φ(4uB). Each term is 0 or 2/φ(q); M_BM ≥ 0; it is
  mean-preserving pair by pair; **M_BM(m²) = 0 at every odd square** (T1 exactly); for primes M_BM(p) = M₀(p) − T(p) with
  M₀ = Σ 1/φ(4uB) and T(p) = Σ (−uB/p)/φ(4uB), a single Legendre symbol summed over a hyperbolic region.
* **Theorem 2.2.** M_BM(p) ≥ (3/(16π²) − o(1))(log p)² ≈ 0.0190 (log p)² (Burgess), ≥ (1/(32π²) − o(1))(log p)² (Pólya–
  Vinogradov); M₀(p) = (3/(2π²) + o(1))(log p)²; M_BM ∼ M₀ at primes p ≡ 1 (4) (PROVED rel. Lean-checked Dirichlet GRH, `BM_LVALUE.md` Cor 3.2; z84 `LIT_SCOUT.md` §2).
* *(z52c, `BM_LVALUE.md` Thm A; PROVED, internal, cross-model reviewed.)* T(p) = (σ/4)·E(χ_p)·L(1, χ_p)² + O(p^{−1/16} log p)
  with an explicit Euler product E (sign χ_p(2)); for p ≡ 1 (4), T ≈ E·(h(p) log ε_p)²/p. Hence M_BM(p) ≥ M₀(p) − o(1) at
  p ≡ 5 (8) and M_BM(p) ≥ 0.1402 (log p)² and M_BM(p) ≥ 0.9225·M₀(p) at large p ≡ 1 (8) (Stephens' bound on L(1, χ)), improving Theorem 2.2's
  0.0190. Main term only (B3); it explains only 4–5 % of the variance of R − M₀ (EVIDENCE).
* *(z52c, `RESIDUE_HARDNESS.md`; EVIDENCE + two PROVED lemmas.)* The full residue class of p (not just its characters) shifts
  the expected count: p ≡ 1 (mod q) forces the cheap denominators' shifts into the latest class mod 4q. A parameter-free
  local-density factor F fits all class means mod 3…16, 840 (class 1 is the hardest of 96 mod 840), absorbs the p ≡ 1 (q)
  and "practical p − 1" effects, and raises corr(model, log R) from 0.49 to 0.71. Main-term refinement only.
* **Two-sided asymptotics are false** (Prop 3.1, via Linnik): infinitely many p ≡ 1 (4) have
  R(p) ≥ exp((log 2/L_Lin − o(1)) log p/log log p), so every bound |R − M| ≤ (log p)^{O(1)} fails infinitely often (in the
  harmless direction). Only a one-sided statement can be true.

*Two normalisations of "the main term" — reconciled (R290 repair; `reviews/frontier-review.md` task (2)).* `PARITY_AUDIT.md`
Lemma 2.1 writes R(p) = M(p) + E(p) with M(p) = Σ_𝓡 1/(4uC − 1) = (log p)²/8 + O(log p) (PROVED): the zero Fourier frequency,
i.e. the density for *arbitrary integers* n. For *primes*, −u is a unit mod m = 4uC − 1, so the density is 1/φ(m), and
Σ_𝓡 1/φ(m) ∼ (1/8)∏_{ℓ odd}(1 + ℓ⁻²)(log p)² = (3/(2π²))(log p)² — the same constant as BM_CORRECTED's M₀ = Σ_𝒫 1/φ(4uB)
(which depends on p only through its size). Both count *ordered* triples (u, B, C) (R(p) is even; distinct (★) solutions
are R/2). So 1/8 is right for the all-integer average, 3/(2π²) for primes; at primes E(p) has mean ≈ +0.027(log p)².
EVIDENCE (R290, from scratch, windows of 2·10⁵ at 10⁶ and 10⁷): mean R over primes = 0.165, 0.163 × (log p)² (≈ M₀ + 0.2 log p);
mean R over all n = 0.133, 0.132 × (log p)² (≈ Σ1/m + 0.15 log p). Individual values (R(p) = 44, 52, 68 at p ≈ 10⁸, 10⁹, 10¹⁰)
fluctuate by ± ~15 and support neither constant. Nothing below depends on the constant.

### 2.3 The exact theta-quotient normal form (PROVED; `METAPLECTIC_ES.md` Thm K, (J)101)

Fix the level t ≥ 2 and count *ES words of level t*, R_t(n) := #{(u, v) : u, v ≥ 2, tuv − u − v = n} (for 4 | t, t = 4C,
these are the (★) triples with that C, up to the boundary u or B = 1). Put X = q^{t−1}, Q = q^t, θ(x) = (x; Q)_∞(Q/x; Q)_∞,
D_t^∓(N) := #{d | N : d ≡ ∓1 (mod t)}, σ_χ(N) = Σ_{d|N} χ(d). Then (K1′)
  q^{t−2}(Q;Q)_∞² θ(X²)/θ(X)² = Σ_{n≥0} (D_t⁻ − D_t⁺)(tn + 1) qⁿ = −(2/φ(t)) Σ_{n≥0} Σ_{χ mod t odd} σ_χ(tn + 1) qⁿ,
and R_t(n) = D_t⁻(tn+1) − β_t(n) with the explicit boundary term β_t(n) = 2·1[(t−1) | (n+1)] − 1[n = t−2] (K2). Since R_t =
½(D_t⁻ + D_t⁺) + ½(D_t⁻ − D_t⁺) − β_t, **the odd-character component of each level series is exactly a Kronecker theta
quotient** and the even component is an even-character divisor sum (Eisenstein data; no cusp forms appear in the identity). For 4 | t, T1 is an exact cancellation (D_t⁻(tm² + 1) = 0). The all-level word series is
Σ_{t,u,v≥2} q^{tuv−u−v} = Σ_{u,v≥2} q^{2uv−u−v}/(1 − q^{uv}). Also PROVED: holomorphic weight-½ forms are supported on finitely many square
classes (Serre–Stark), and the five-slice failure set is not such a support. Modular identification after normalisation and
the shifted-d₃ / GL(3)-Eisenstein reading are Assessment. *What this does not do:* an exact automorphic normal form does not
resolve the competition between ≍ log²p events at a single integer (B2/B3).

### 2.4 What would suffice (CONDITIONAL; `BM_CORRECTED_COUNT.md` §3.1)

  **H⁻_BM(ε, p₀):  R(p) ≥ ε·M_BM(p) for every prime p > p₀ (some fixed 0 < ε < 1).**

With Theorem 2.2 this gives R(p) ≥ 1, hence ES(p), for all large p; with a finite census, ES for all n. It is *not refuted by
T1* (both sides vanish at squares). It needs p₀ ≥ 8.9·10⁶ (the (★) census). **Honest reading** (Assessment, the source's own):
H⁻_BM is "ES-(★) in disguise up to ε" — a quantitative strengthening of (★), not a weakening; what the BM analysis buys is that
the main term is now unconditionally of the right size and square-exact. No implication from GRH/GLH, Elliott–Halberstam/BFI,
Montgomery, Kuznetsov/θ or any other standard equidistribution conjecture is established, "and none is known to us"
(`BM_CORRECTED_COUNT.md` §3.3; `SINGLE_P_COUNT` (J)98: the Dirichlet-GRH argument there gives M_gen(p) ≥ (1 − o(1)) log log p, not a ceiling; see z76 Thm G). Each of those
controls averages over the integer, the modulus or the character — never one integer with a polylog main term.

*Numerics for H⁻_BM* (EVIDENCE). Primes ≤ 10⁶: min M_BM/L² = 0.062 (far above the proved 0.019), mean M_BM/L² = 0.149 at p > 5·10⁵ (`BM_CORRECTED_COUNT.md` §3.2). Zero law (measured on odd non-squares
n ∈ [10⁵, 10⁶], with R* and the mod-8-refined main term M_BM8): P(R* = 0 | M)
is ≈ 1.5–2.8 × the swap-Poisson value e^{−M/2} for M < 22, possibly fatter beyond (6 zeros). Whether log P(0 | M(n))/log n → −∞
is "exactly the open question; nothing at 10⁶ decides it." Precedent for caution: for Markoff surfaces (same (log m)²
class-number scale) there are infinitely many integral Hasse failures *with non-empty BM set* (Loughran–Mitankin Thm 1.5;
Ghosh–Sarnak).

*Related exact reductions.* Five-slice ES (ES₅; λ(p) ≤ 3 in continued-fraction length at p ≡ 1 (8), `DEDEKIND_ES.md` Cor. 4.6; z86) has a T1-exact BM main term with
principal constant **45/(8π²)** (`BOARD2_SLATE.md` Prop 3.4: Assessment — Dirichlet-series sketch plus EVIDENCE fit) and
unconditional Burgess bound M(p) ≥ (45/(32π²) − o(1))L² (Thm 3.5, PROVED; (J)105;
this *corrects* the board memo's 33/(8π²), so cite BOARD2_SLATE, not the memo). In level coordinates
M_t^lev(n) = (τ(N) − σ_{χ_{−t}}(N))/φ(t) ≥ 0 (N = tn + 1), and **some 4 | t ≤ 4ℓ(n) has M_t^lev(n) > 0 iff n is not a
square** (ℓ(n) = least odd prime with (n/ℓ) = −1; `SYNTHESIS_SPARKS9.md` Prop 2.2, (J)103): *the BM layer is pointwise free.*
What remains is the class of the divisor inside the coset {χ_{−t} = −1} (size φ(t)/2), where the other genus and higher-order
characters are active. The expected number of "hit" levels is ≈ (0.44 → 0.97)·log p for p ≤ 3·10⁶ (EVIDENCE): critical, not
supercritical.

*(z57, `Z57_SYNTH.md`; two internal hostile reviews + cross-model review ACCEPT-WITH-FIXES; `Z57_SUMMARY.md` §1.)*
**The minimal missing statement (MS) for the (★) route.**
* **(MS)** *For every prime p > 10¹⁷ with p mod 840 ∈ 𝔐 := {1, 121, 169, 289, 361, 529} there is an integer d ≥ 3,
  d ≡ 3 (mod 4), such that r = (−p mod d) ∈ {1, …, d − 1} divides (d + 1)/4* (necessarily d ≤ (4p + 1)/3; d must be
  positive). For a prime p this is equivalent to R(p) ≥ 1, i.e. to X(p) > −M_gen(p) (PROVED; Lemma A.1, essentially
  `Z56_FAMTRY.md` Lemmas 1.1–1.4, and Lemma 1.2).
* **(MS) ⟹ ES** (PROVED relative to Mordell's classical reduction to p mod 840 ∈ 𝔐 and Salez's verification of ES for
  n ≤ 10¹⁷, whose §§4.1–4.3 the cross-review checked; not a fresh certification below 10¹⁷). Threshold 10¹⁰ also
  suffices relative to the internal censuses (§2.1: no (★) zero at primes p ≡ 1 (4) in (8 813 281, 10¹⁰]; the (★) ∪ b = 1
  union has no zero at primes p ≡ 1 (4) ≤ 10⁸).
* Scope: *sufficient, not necessary* (ES could be proved via other Type II lines, Type I, or a non-counting argument).
  "Weakest sufficient target among the (★) subfamily-positivity statements" is Assessment, restricted to that menu; no
  strict separation of the eventual statements is claimed. The proved main terms do not weaken (MS) logically. By this
  route (MS) is needed at *every* p > 10¹⁷: an eventual statement with unspecified or astronomical p₀ does not finish ES
  (a statement about this route, not a necessity theorem).
* **Ladder (Prop 1.1, PROVED; rungs are statements for primes p > P in 𝔐).** L2 = (MS): R ≥ 1. L3: R_𝔊* ≥ 1.
  L3′: R_odd ≥ 1 (C odd). L3″: R₈ ≥ 1 (C even; the c = 1 line of 8/p, §4 item 2). L4: R_H3 ≥ 1 (complete levels
  64C³ ≤ p). L5: X_𝔊* ≥ −(1 − ε)M_𝔊*, fixed 0 < ε < 1. L6(η): X(p) ≥ −(5/(4π²) − η)L², fixed η > 0, L = log p.
  Arrows: L4 ⟹ L3 ⟹ L2; L3′ ⟹ L2; L3″ ⟹ L2; L5 ⟹ L3 wherever M_𝔊*(p) > 0; L6(η) ⟹ R(p) ≥ ηL²/2 > 0 for
  p ≥ p_V(η) (Thm V). **No arrow L6 ⟹ L5 or L5 ⟹ L4 is claimed.** Data at P = 10¹⁰: L2, L3 consistent; L3″ false
  (CERTIFIED, §4 item 2); L4 at risk (model; 873 zeros ≤ 10¹⁰, last 9 466 909 909); L5, L6 not refuted (L5 needs
  P ≥ 564 661 441, being false at every 𝔊*-zero with M_𝔊* > 0).
* Uniform diagnostic (EVIDENCE; long-double evaluation of exact finite genus sums): the η = 0 form X ≥ −(5/(4π²))L²
  fails at 7 of the 334 primes p ≡ 1 (4) in (10⁷, 10⁸] with R(p) ≤ 8, all outside 𝔐; it holds at all 249 tested
  Mordell-class primes (closest +0.0064 L²), where M_gen/L² has mean 0.117 < 5/(4π²). The count is a lower bound (R > 8
  untested). No eventual statement is refuted.
* Effectivity (Assessment: hypothetical Burgess envelope plus fitted zero-tail models; `Z57_SYNTH.md` §3.I). Lemma E1
  (PROVED): on a Theorem-V slice at Burgess margin μ the optimised Burgess bound saves at most p^{−μ²/(1+a)} — for the
  worst allowed conductor in this single Burgess bound expression, not a bound on true cancellation, at smaller actual
  conductors, or for other arguments. For uniform-margin subfamilies F_μ ⊂ 𝔊*_{1/15} (fits on all primes p ≡ 1 (4) in
  [10⁵, 10⁸], Mordell-domain refit as diagnostic): at 50 % of the Burgess-only area the (K, k) = (1, 2) envelope
  crossover is ≈ 10^{39.3} and the fitted zero crossover x* ≈ 10^{23.9} (Mordell domain 10^{23.3}); at 79 % they are
  ≈ 10^{162.8} and x* ≈ 10^{14.4}. Conditionally on monotone model tails, max(envelope crossover, x*) ≳ 10^{23} for every
  uniform-margin family. These are envelope crossovers and model extrapolations, not lower bounds on the threshold of any
  actual theorem. No z53–z56 input controls the remainder X with explicit constants. Also `Z57_BFO.md` §4.2 (Assessment):
  even with constant 1 in Burgess, the relative bound at length q^{1/3} is 0.995 at q = 10¹⁰, so Theorem V's architecture
  as written does not give p₀ ≤ 10¹⁰ (a calibration of the displayed model bound, not a theorem about every Burgess-based
  argument).

*(z58, sixteen lanes on (MS), each with internal hostile review and a cross-model review, all ACCEPT-WITH-FIXES with the
fixes applied and not re-reviewed; `Z58_SUMMARY.md`.)* **(MS) remains open; no HOT LEAD; B2 did not move.** New data and
targets for this section:
* **Census extensions** (CERTIFIED; `Z58_SUMMARY.md` §3).
  * **(★) holds at every prime p ∈ 𝔐 with 10¹⁰ < p ≤ 3·10¹¹**: 355 096 166 primes (`Z58_TRYO.md` §8.6). One
    engine; the cross-review checked 8 732 primes in independent slices. This certifies full (★), not R₈ or R_𝔊*.
  * **Zeros of R on 𝔐, all non-square n ≤ 10¹¹** (`Z58_LADDER.md` §3): exactly 9 primes (the in-𝔐 (★)-zeros, the
    last 8 813 281) and 18 composites, the last 17 401 609 = 47·370 247. None among the 128 491 751 primes and
    585 009 682 non-square composites in 𝔐 ∩ (10⁸, 10¹¹]. One engine; the cross-review decided 42 832 inputs pointwise.
  * `Z58_LOGIC.md` §4 independently sieves this to 10¹⁰: two implementations agree to 4·10⁹.
* **CONJECTURE (MS⁺)** (`Z58_LOGIC.md` §4): *R(n) ≥ 1 for every non-square n > 17 401 609 with n mod 840 ∈ 𝔐.*
  * It is primality-blind on 𝔐, and MS⁺(P) ⟹ (MS) for P ≤ 10¹⁷.
  * It is consistent with the censuses to 10¹¹ (z59: to 10¹², below). In 𝔐 on [10⁷, 10⁸], mean R/L² is 0.1189 for composites against 0.1246 for
    primes (CERTIFIED means).
  * Finite data do not establish it, and do not show that 𝔐 is necessary.
* **CONJECTURE CONV-II** (`Z58_WILDCARD.md` §1): *every odd non-square n ≥ 3 other than n = 4545 has N_II(n) ≥ 1*, where
  N_II(n) = #{(a, b, c, d) ∈ ℕ⁴ : 4abcd = a + b + nc}.
  * Status: CERTIFIED for n ≤ 10¹⁰; PROVED for n ≡ 3 (4).
  * The prime form (MS-II), N_II(p) ≥ 1 for primes p > 10¹⁷ in 𝔐, is implied by (MS) and implies ES relative to
    Mordell + Salez.
  * At the z58 checkpoint this was singled out as the only carried target whose *statement* passes F1–F4 (§4) in the
    tested ranges: a "HOT TARGET" (Assessment about the statement), **not a mechanism**. z59 adds the smaller-family
    CONJECTURE U_II with explicit exceptions {105, 4545} and its sharper census/profile (below; §7 item 19).
  * 4545 = 3²·5·101 is a genuine positive-integral Hasse failure with a nonempty BM set (`Z58_STRUCT2.md` Thm 4.1,
    PROVED + CERTIFIED).
* **Proved surrogate lower bounds, not bounds for R.**
  * `Z58_TRYF2.md` Thm A (PROVED): M₂(p) ≥ c₀ log²p for every prime p ≡ 1 (4), p ≥ p₀ (c₀ = 1/300 works). Here
    M₂ = Σ_C 4m_{2,C}/φ(4C) and R = M₂ + E₂ tautologically. What is missing is exactly E₂ > −M₂ pointwise.
  * `Z58_TRYF.md` Thm 2.1 (PROVED, Burgess; asymptotic, for primes p ≡ 1 (4); in the source's form: for every
    ε ∈ (0, 1/8), p ≥ p₀(ε) and 3 ≤ X ≤ 2p). The Jacobi layer L₂ of the character expansion satisfies
    |L₂| ≤ (1/64 + o(1))log²p against L₀ = (1/8)log²p + O(log p). No numerical onset is evaluated.
  * Thm 3.2 (CONDITIONAL): (★) for all sufficiently large primes p ≡ 1 (24), assuming HCE(δ) for a fixed δ > 0 at all
    sufficiently large such primes. HCE is a non-standard lower bound on L_r + L_n, stronger than the target. Of the
    twelve original R₈ zeros, only six lie in its 1 mod 24 domain.
  * For n = m², on the unit-restricted sum gcd(d, m) = 1, the Jacobi layer cancels the principal layer termwise;
    non-unit d cannot be hits and are excluded.
* **Least witness** (`Z58_WITNESS.md`; CERTIFIED). Every prime p ≡ 1 (4) ≤ 10¹⁰ with R(p) ≥ 1 has a solution with
  min(u, B, C) ≤ 201, and ≤ 0.52 log²p. CONJECTURE W: every prime p ≡ 1 (4), p > 8 813 281, has a (★) solution with
  min(u, B, C) ≤ (log p)². W ⟹ (MS).

*(z59, five math lanes on the z58 survivors, each with internal hostile review and a cross-model review, all
ACCEPT-WITH-FIXES with the fixes applied and not re-reviewed; `Z59_SUMMARY.md`.)* **(MS), (MS⁺), CONV-II remain open; no
HOT LEAD; B2 did not move.** New data and sharper targets:
* **(MS⁺) census to 10¹²** (`Z59_MSPLUS.md` §6; CERTIFIED, one engine = the z58 LADDER decider). No zero among the
  1 046 544 177 primes and 5 381 870 962 non-square composites in 𝔐 ∩ (10¹¹, 10¹²]. So the non-square R-zeros on 𝔐 up to
  10¹² are exactly the 9 primes and 18 composites ending at 17 401 609. Cross-review: chunk reconciliation, an
  independent-engine slice, the extremal input; no second full-range engine.
* **Primality-free variants** (`Z59_MSPLUS.md` §1, §5.3; CONJECTURE; both originally CERTIFIED to 10¹⁰ via z58 LOGIC; for the current (MS⁺₁₀₅) range see §4, z80).
  * **(MS⁺₁₀₅):** R(n) ≥ 1 for every non-square n ≡ 1 (4) with gcd(n, 105) = 1 and n > 29 210 401 (all classes, no
    Mordell input). Strictly stronger than (MS⁺) (which it implies with the finite range to 29 210 401, covered by census).
  * **(R⁺_y), y ≥ 47:** R(n) ≥ 1 for every non-square n ≡ 1 (4) > 8 813 281 with all prime factors > y. For y = 47 there
    are 19 such zeros ≤ 10¹⁰, the last 8 813 281 = the last (★)-zero prime; for y > 47 the domain shrinks, so the same
    cutoff is certified sufficient (count and actual last zero may differ).
  * Reusing an (MS) proof for fixed-y-rough non-squares requires every primality-dependent step to remain valid (fixed-y
    roughness does not force gcd(n, u) = 1 for witnesses: n = 9 553 913 = 1093·8741 has witness (1093, 2186, 1)). This
    initially gives only the Mordell domain and the threshold 10¹⁷. The all-class (R⁺_y) additionally needs removal of any
    Mordell-class dependence and coverage down to 8 813 281; the census to 10¹⁰ does not cover a gap up to 10¹⁷. A proof
    needing y(n) → ∞ is not a proof of (R⁺₄₇).
  * "As good a target as (MS⁺)" is an Assessment. All variants inherit T1 by hypothesis, and R₈ has the same odd local
    factors (half the leading mean).
* **Local mean of R** (`Z59_MSPLUS.md` Thm 1, Remark 2.3; PROVED). For fixed Q = 2^k·Q′ (k ≥ 2, Q′ odd squarefree) and
  a ≡ 1 (4), the class mean is (𝔖_Q(a)/8)log²X + O_Q(log X), 𝔖_Q = ∏_{q|Q′}σ_q with σ_q = 1 + 1/q² (q ∤ a),
  1 − 1/q + 1/q² (q | a); 2-adic factor 1. So the leading term is Jacobi-blind (𝔐 differs from other unit classes only
  at O(log X); the size of that term is not derived — the proposed second-order expansion was WITHDRAWN after review),
  each odd q | n multiplies the leading constant by (q² − q + 1)/(q² + 1) (dead moduli), and R₈ has the same odd
  local factors and exactly half the leading coefficient.
  EVIDENCE: zero law P(R(n) = 0) ≈ exp(−0.3·m(n)), fitted with the proxy m, log n and Jacobi depth as separate
  covariates. Agreement within ≈ 1.5× (worst ≈ 1.63×) concerns the four large *training* groups only; the OOS 21 | n row
  is ≈ 3× off and held-out g7 ≈ 17× off. Later total counts are ≈ 1.4–1.5× low (pre-registered decade [10¹⁰, 10¹¹]:
  18 observed vs 13.0 / 11.5; no pass criterion, not a passed test), and the 𝔐-prime zeros of 10⁶–10⁷ ≈ 6× low
  (unexplained). The R₈ comparison (≈ 5× the R-law at the halved mean) is a rough all-p ≡ 1 (4) Assessment, not an
  in-𝔐 calibrated law; only four of the twelve screen R₈ primes are in 𝔐.
* **CONJECTURE U_II** (`Z59_CONV2.md` §1, where it is called U). U_II := (c = 1) ∪ (a = 1) ⊂ Type II; (MS-U) is its prime
  conjecture label. *U_II is not the older word-family predicate U of the U/ES₅ and RLD-U passages (§§5–7): at n = 4545
  the old U has the word (t, u, v) = (7, 14, 47), while U_II has no witness; old-U theorems are not theorems about U_II.* Lemma 1(iii) (PROVED): U_II(n) ≥ 1 ⟺ ∃ T ≥ 1 such
  that Tn + 1 has a divisor f ≡ −1 (mod L_T), L_T = T if 4 | T, 4T otherwise — **a single one-parameter line** (the a = 1
  half is the known "cn + 1 mod 4c" form). CONJECTURE: every odd non-square n ∉ {105, 4545} has U_II(n) ≥ 1.
  * CERTIFIED for n ≤ 10¹⁰ (zeros exactly 105, 4545; previously to 4·10⁶). Independent direct census to 10⁹; one engine
    above. No prime U_II-zero ≤ 10¹¹ (inherited from the B1_LINE a = 1 census, not recomputed).
  * At primes it is López's Conjecture 1 (prior). U_II ⟹ CONV-II (105 = full-family solution (3, 3, 2, 3)).
    **(MS-U)**: U_II(p) ≥ 1 for primes p > 10¹⁷ in 𝔐; (MS) ⟹ (MS-U) ⟹ (MS-II), so (MS-U) ⟹ ES rel. Mordell + Salez.
  * U_II asks for more than CONV-II; that it is harder to prove is *not* claimed. In the certified range the full family
    beyond U_II is needed only at n = 105; the a = 1 branch of U_II itself uses c ≥ 2.
  * Numerator 8: U_II⁽⁸⁾ has 819 odd non-square zeros ≤ 10⁸ (61 primes, last 3 869 153; 758 composites, last 93 398 595).
* **Minimal ρ for Type II at p ≡ 1 (24)** (`Z59_CONVO.md` §6; CERTIFIED, independently reproduced). With ρ = 4abd − p,
  every prime p ≡ 1 (24) ≤ 10⁸ (719 781 primes) has a witness with ρ ≤ 107 (record 8 803 369 → 107). Under Dickson no
  uniform bound on ρ suffices (Thm 7.7, CONDITIONAL; exact prior result `DISPROOF_AVENUES.md` §3 Prop 3.1).

*(z60, eight lanes — LOPEZ, LOPEZT, MS105, MS105T, SIGNED, RAYCLASS, DYNAMICS, TRACE — each with internal hostile review and a
cross-model review, all ACCEPT-WITH-FIXES with the fixes applied and not re-reviewed; `Z60_SUMMARY.md`.)* **(MS), (MS⁺),
(MS⁺₁₀₅), U_II, (MS-U), CONV-II remain open; no HOT LEAD; B2 did not move.** New data and one sharper target:
* **CONJECTURE U₇** (`Z60_LOPEZ.md` §4.2, Lemma 7). U₇(n): some f ≡ 7 (mod 8) has (−n mod f) | f + 1 ⟺ n has a word
  with 8 | xy ⟺ some gn + 1 has a divisor ≡ −1 (mod lcm(8, g)) (PROVED equivalences). Sign-free (no Jacobi filter, no branch
  split); U₇(m²) = 0 for odd m; U₇ holds on every n ≡ 3 (4); on n ≡ 1 (4), (★) ⊂ U₇ ⊂ U_II and U₇ = (★) ∪ (A-line words
  with cd even) (the A-line agrees with López Type A at primes, not at arbitrary composites); U⁽⁸⁾ ⊂ U₇. CONJECTURE: every odd non-square n ∉ Z₇ := {105, 1465, 3865, 4545, 10305, 12145, 39361, 67425} has
  U₇(n). CERTIFIED (`scripts/z60_lopez_u7.c`): the odd non-square U₇-zeros ≤ 10¹⁰ are exactly Z₇ — among odd non-squares
  n ≤ 10⁸ the zeros are exactly Z₇ (the 4999 odd squares are zeros by T1, skipped), and there is no non-square zero with
  n ≡ 1 (4) in (10⁸, 10¹⁰];
  no zero among the 7 071 222 859 non-square n ∈ 𝔐 ∩ (10¹⁰, 10¹²]. Independent word enumeration ≤ 10⁶, LATE-certificate and
  random-input checks; above 10⁶ one engine. (MS) ⟹ (MS-U₇) ⟹ (MS-U) ⟹ (MS-II) are implications; strictness is not claimed,
  and "sharper" does not mean easier (U₇ has 8 zeros, U_II 2). The union (★) ∪ (A-line with f ≡ 3 (8)) leaves 42
  non-square zeros with n ≡ 1 (4), n ≤ 10⁷, including the sole prime 9601.
* **López branches at hard primes** (`Z60_LOPEZ.md` §3; counts CERTIFIED, reading EVIDENCE, one engine). On all 6 354 932
  primes p ≡ 1 (24) ≤ 10⁹ the two U_II branches' least witnesses are *positively* dependent in the deep tails (99–99.9 %;
  1.2–5.9× conditional independence after stratification, up to 16× raw; 59–107 joint events at the deepest a/f thresholds,
  only 10 in the T-coordinate, so the extreme-tail ratios are rough) and weakly negatively dependent in the bulk (≈ 94 %:
  0.81–0.95). In the modulus coordinate, for each fixed X, the truncated branch vectors are exchangeable in the *limiting* prime
  distribution over 𝔐-primes or p ≡ 1 (24) (Prop E, PROVED; not exact finite-sample symmetry, independence, uniformity in
  growing X, or same-prime rescue). Pooled ratios do not imply positive dependence in every stratum; causal readings are
  hypotheses.
* **Least López witness** (`Z60_LOPEZT.md` §3.1; CERTIFIED). Over the 719 781 primes p ≡ 1 (24) < 10⁸ the least witness
  modulus g* of the union is ≤ 10487 (at p = 9 658 489); g* = 7 for 50.06 %; g* ≥ (1/5 − o(1)) log p infinitely often (PROVED).
* **Near-square threat to (MS⁺₁₀₅)** (`Z60_MS105.md` §2; CERTIFIED first-hit searches, one engine per run, bounded replays
  by the cross-review). Every non-square n = s·m² ≡ 1 (4), gcd(n, 105) = 1, s·m² < 2⁶⁴ with squarefree kernel s ≤ 10⁵ has
  R(n) ≥ 1 except the 16 known zeros < 10⁶ (67 872 056 404 inputs, 11 061 kernels). High-m windows on the 106 admissible
  kernels s ≤ 1000 contain 3 876 571 898 inputs to n ≈ 10³⁷, with no UNK. Near squares m² + c, c ∈ ±{8, 16, …, 200}, odd
  m ≤ 10⁹, restricted to positive non-squares coprime to 105, have UNK only at 15 known zeros ≤ 1.26·10⁷. Among all 52 Lehmer
  pseudosquares ≤ 4.24·10²⁴ only 2641 and 18 001 are zeros. The sampled locally-square inputs to ≈ 4·10³⁵ have no UNK.
  Windows and samples are not interval completeness to the largest n quoted; ≈ 8.3·10¹⁰ counts input occurrences.
  **(MS⁺₁₀₅) is not refuted.** EVIDENCE: maximal square-mimicry only lowers mean hit counts (≈ 30 % pseudosquares,
  ≈ 11–17 % locally square). The R₈ control covers the 106 admissible kernels s ≤ 1000 and 6 086 436 506 inputs (not the
  expanded kernel-≤ 10⁵ domain); it leaves 281 UNK above 10¹⁰, up to 1.84·10¹⁹ (no C-even witness d ≤ 10⁸; not certified
  zeros). R has no UNK above 10⁶ on this domain, or on its larger census.
* **Cover of (MS⁺₁₀₅)-type classes** (`Z60_MS105T.md` Thm 4.1; CERTIFIED, independently reproduced). Every n ≡ 1 (4),
  gcd(n, 105) = 1, n ≥ 1 441 440, outside 6275 of the 164 736 such classes mod 1 441 440 has R(n) ≥ 1 (3024 of the 6275
  uncovered classes are square classes). For n ≡ 1 (4), n ≤ 3·10⁷: 361 non-square R-zeros and 2739 odd squares;
  38 non-square zeros are coprime to 105 (14 primes, 24 composites).
  Fixed covers cannot finish (§3 z60).
* **Single-field family S₁** (`Z60_RAYCLASS.md` §6; extended in z84 `notes/z84/GEOM_LATTICE.md` §§7,12–13). S₁(n) = #{(a, b, c) : 4abc = a + b + nc} (Type II
  with d = 1, equivalently `II₁` of disc `−4p`). CERTIFIED: 160 zeros among primes `p ≡ 1 (4) ≤ 10⁷` (25 in 𝔐), 231 through `10⁹` (26 in 𝔐, last there `18,133,369`). On 𝔐, **27 through `10¹¹`**, last **`11,119,687,681`** (rescued by `I₁₃`): divisor census, CF filter with complete divisor fallback, and independent review census. `II₁` rescues all 14 (★)-zero primes. **`3361` alone misses `II₁ ∪ I_q`** (`q` least nonresidue) among primes `p ≡ 1 (4) ≤ 10¹¹`: Prop 7 reduces this to 𝔐 and `C₇`; both `II₁` lists reproduced cross-lab, `I_q` checked at the zeros (§12). PROVED (z84 `GEOM_LATTICE` Thm 8, rel. BV and Montgomery's arithmetic large sieve): `S₁(n) > 0` for all but `O(N exp(−c√log N))` integers `n ≤ N`, `c = log 3 / (6√2)`. Eventual S₁ positivity on primes remains open; any threshold on 𝔐 needs `P ≥ 11,119,687,681`. EVIDENCE (7 254 primes p ≡ 1 (4) in [10⁶, 1.2·10⁶]): the Spearman
  correlation of S₁ with L(1, χ₋₄ₚ) is 0.875; the part of R at levels C that are not squares (t₀ > 1) has correlation 0.053
  (p-value ≈ 5.9·10⁻⁶: small but non-zero; "uncorrelated" is descriptive), while all of R has correlation 0.426.

## 3. The barrier map, as theorems with exact hypotheses

Format: **statement** · *scope* · rules out · does NOT rule out · pointer. The classic six (B1–B6) come from the automorphic
phase (`reviews/redteam-automorphic.md` §4 collapse tests T1–T8, `reviews/redteam-automorphic-2.md` §2–3); the rest were added
in Waves Y–AC. A barrier "with known technology" is an Assessment about methods, never an impossibility theorem for ES.

**B1 — formal genericity (congruences, identities, bounded search).** `POINTWISE_SIZE.md` Thms M, C, Prop A; (H)-ledger.
* *Statement.* Thm M (PROVED): a deterministic procedure (ring operations, floor division, sign/size tests, full
  factorisations, loops over the resulting lists) whose run at a profinite "square-mimicking" point is finite follows that
  formal run at every admissible p (one congruence class, all polynomials met take prime values). Thm C (CONDITIONAL on
  Hypothesis H): every *correct* bounded witness-producing procedure fails for infinitely many p ≡ 1 (24). Prop A (PROVED):
  eventual-sign size comparisons (against p^θ, divisors in [p^θ, 2p^θ], …) stay inside the scope. Instances: Mordell–Schinzel
  (square classes are not solvable by polynomials), ET's odd-square remark, FORMAL_CLOSURE Thm F (the signed seed component
  is sterile for infinitely many p = 24q + 1, under H for 6402 explicit polynomials; the sibling needs Dickson for only 159
  linear forms). Quantitative form: the least Type II witness modulus satisfies W(p) ≥ exp(c(log p)^{1/4}(log log p)^{−1/4}) for infinitely
  many Mordell-hard primes, so no multiplier mechanism with witness moduli ≤ exp((log p)^{1/4−ε}) proves ES
  (`POINTWISE_OMEGA13.md` Thm 5.1, PROVED modulo Gallagher, Nair–Tenenbaum and the energy bound).
* **Dense profile tests (z111, `notes/z111/BLIND.md` §§1–3, PROVED rel. ET and Mertens).** For each `0<β<1` and sufficiently large B a suitable all-square prefix through B admits adaptive choices from arbitrary sets of relative Haar measure `>2/(log(3q))^β` at each successive prime `q>B`, avoiding **all** seven ET families at **every** period. This permits any tail of quadratic signs. No assertion for the residues of one size-constrained prime.
* **Prime realization.** (z111 `notes/z111/STEER.md` §§1–4; z133 `notes/z133/BYPASS.md` §§6–8, PROVED rel. §0 incl. OMEGA10–11, BLIND, z78–79, FREE and log-free density.) Arbitrary Legendre signs on `b<q≤c log p` after squares through a sufficiently large absolute b are compatible infinitely often with soluble `p≡1 (840)` having seven-chart minimum above `exp((log p)^κ)` **and** least positive rational height of a length-≤3 negative HJ word above `exp((log p)^λ)`, for fixed `0<κ<1/4, 0<λ<1/3`. The matching estimate (7) charges each event its own log period. For large primes `f≡−1 (24), g≡7 (8), log f<log g≤log²f`, the exact endpoints `H_ES=f, J=A_min=g` at `log p≍_η(log f)^(4+η)+(log g)^(3+η)`, `0<η<1`, use additionally Gallagher (G) and Page–Landau unless restricted to the balanced subsequence. Not all orders of endpoints or all searches. (z135 `notes/z135/MESHES.md` §§1–3 and `notes/z135/EVERY.md` §§1–5, PROVED rel. §0 inputs incl. BYPASS, SCARCITY and Weil–Estermann.) With signs only through `(log p)^{max(3κ,2λ)}`, one can additionally have `min_{hit ET m≤p} P⁺(m)=H_ES(p)=f`, and **every slot of every solution**, removing p, must contain a prime above `exp((log p)^κ)`, at least two distinct across the triple. With f,g chosen by averaging (not prescribed) on suitable unbounded scales and the shorter sign prescription, ≥`X exp(−(log X)^{max(3κ,2λ)+ε})` such primes on `(X,2X]` for fixed ε>0. Not a lower bound for all primes.
* **Smaller-input witnesses (z126, `notes/z126/WILD3.md` §§1–5 Thm C, PROVED rel. §0 incl. ET 1.6/1.9, BLIND, PNT/Landau–Page, Hilbert and Chebotarev).** Fix a finite adaptive tree before L and p. For each sufficiently large fixed prime L, all large primes on some reduced progression inside `1 mod 840` have least nonresidue L and ★, yet **adversarial honest** replies defeat it at each p. It may use L, field operations, floors, gcd, modular inverses, arbitrary finite-outcome tests, terminal polynomial-root predictions and bounded requests for representations of `m/q` by three unit fractions at any `2≤q<p` it forms (including composites; fixed finite numerator list). L is fixed above an unspecified threshold; this does not address growing nonresidue data or stronger hypotheses not met by the constructed replies. With full factorization and finite formal tree: infinitely many such primes CONDITIONAL on Schinzel H (§6). (z136 `notes/z136/HOLLOW.md` §§1–4, PROVED rel. §0 unless noted.) Even canonical replies on adaptive smaller inputs can fail: fixed initial lists of least x alone, or triples sorted by decreasing z or xyz (`x≤y≤z`, ascending lex ties). With L as a numerical register, the least-x obstruction persists; adding ascending lex triples then uses affine Dickson. §§5–8 treat a particular lex menu without Dickson. Not a reductio from failure at p. (z136 `notes/z136/`, PROVED rel. each §0.) `REACH.md` §§1–6: even fixed Type II lists across all smaller primes admitting that type can fail direct projective transfer on a positive proportion of soluble targets; one composite-allowed relay changes the test. `NETWORK.md` §§1–6 (sampling rel. Dirichlet GRH): at fixed p even pooling fresh factors from smaller primes on adaptive progressions rarely buys the specified X/Y payments in the stated budgets. Deliberate postselection is different.
* *Rules out:* congruence coverings, finite unions of polynomial/identity families, bounded searches, Haar/CRT majorants. A separate fixed-input barrier (z84 `CAP_TO_ZERO` §§3–4): one-parameter rational functions cannot supply varying root-linked packets at infinitely many **integer** parameters; under Dickson a whole initial reduced-numerator range can miss even with the actual factors (§6). Neither excludes late windows.
* *Does NOT rule out:* (E1) a search over a p-dependent family of integers whose length grows with p, or (E2) non-quasi-
  polynomial primitives (⌊p^θ⌋, the least non-residue, orders) *whose actual factorisations are then used*. Whether fixed
  non-abelian Frobenius data escape was left open there (later: inert on finite witness sets, (J)96, and see B-reciprocity).

**B2 — divisor-class reduction (the tied-modulus divisor event).** `reviews/redteam-automorphic-2.md` Lemma 2.1 / Thm 2.2, (I)8.
* *Statement.* Every two-coordinate slice of ET's varieties is either a finite union of congruence classes of p, or "one
  integer N_θ(p) has a divisor in a residue class mod q_θ" (PROVED, elementary). All encodings tried (Heegner/Hecke, Type II
  shells, ternary forms, quaternion orders in B_{p,∞}, Brauer–Manin, fibrations, class-number identities, GRH/GLH/covering
  conjectures) are such slices (Thm 2.2(i),(ii), PROVED relative to the reviewed statements). Thm 2.2(iii) (CONDITIONAL on H):
  any argument certifying ES(p) through a *fixed* finite set Θ₀ of slices fails for infinitely many p ≡ 1 (24).
* *Scope:* (iii) needs Θ₀ fixed independently of p.
* *Rules out:* any fixed finite menu of slices, however clever the auxiliary input.
* *Does NOT rule out:* growing, p-dependent families of slices (hatch H-A) or a parity-breaking count at fixed p (H-B) — but
  see "tied modulus" below for why both are, so far, the same wall.

**B3 — scale constraint.** `CONDITIONAL_ES.md` Prop 2.3, Remark 2.4; phase (I) Prop 5.4.
* *Statement* (PROVED relative to ET Thm 1.1). If a hypothesis drives an ES-detector with target main term M(p) and error
  ≤ M/2 through an encoding with fibres ≤ μ(p), then M(p) ≤ 2μ(p)f(p); for μ ≤ p^{o(1)} (every natural lattice/Heegner/matrix
  parametrisation), M(p) ≤ p^{o(1)} for all p outside a density-zero set. Thickening a target to width K/p (Prop 5.4) is
  exactly averaging over n with |n − p| ≤ K.
* *Rules out:* every "main term = power of p, error = smaller power" argument (Heegner/CM equidistribution with |D| ≥ p^κ,
  power-scale covering conjectures, termwise GRH).
* *Does NOT rule out* (Remark 2.4): a polylog main term with a power-small error (M ≍ log²p, error ≪ p^{−η}), high-
  multiplicity encodings, families of size p^{o(1)} with unrestricted auxiliaries. This is exactly where §2 sits.

**B4 — deterministic pigeonhole / large fibres.** `LONGSHOT_PIGEONHOLE.md` Thm 2.2, `LONGSHOT_FIBRED.md` Thm 3.1.
* *Statement.* Transparent covering certificates (residues of the prime factors below the modulus, plus one opaque cofactor)
  covering a coset of size ≥ φ(e)e^{−θ}/2 (θ < 1/2; R135 remark: any θ < 1) fail, simultaneously in every e-slice of both
  types, for a set of primes of positive lower relative density inside p ≡ 1 (mod 8∏_{3≤ℓ≤Y}ℓ) (PROVED relative to classical
  inputs; certificates that merely hit −1 or cover smaller cosets are not excluded; R290 repair); pigeonhole collisions give only signed solutions. Algebraic/orbit
  recipes with bounded covolume ratio: the fibre factor cancels and B3 returns (PROVED relative to the counting theorems).
* *Scope:* transparent coset-covering certificates; arithmetic-group orbits with a covolume count. For universal mark-count lifts from a non-hitting seed, even some adaptively chosen large correction axes do not suffice on a positive lower relative density of primes `1 mod 840` (z84 `BUDGET_MULTI` Thms C, E; thresholds in §4 item 17).
* *Does NOT rule out:* CONJECTURE PH (`LONGSHOT_PIGEONHOLE.md` Conj 5.1: for every large p some e ≡ −p (mod 4) with
  φ(e) ≥ 40 has a full-coset cover; EVIDENCE: all Mordell-hard primes < 10⁶ except 3529, 110881 (e ≤ 2000), 300-prime samples
  after 10^k up to 10⁸ (e ≤ 5000), 14 selected hard primes ≤ 3.7·10⁷ (e ≤ 20000); R290 repair) —
  open, and by Thm 2.2 not easier than the lottery it replaces (Assessment).

**B5 = T1 — the odd-square test.** ET Prop 1.6; `PARITY_AUDIT.md` Lemma 3.2; (J)13 (T1 = Kudla's Diff-parity = Hilbert
reciprocity for the incoherent ternary collection).
* *Statement.* f_I(m²) = f_II(m²) = 0 for odd m, while local/genus/spinor conditions all hold; at the level of single events:
  for any square n = m² and every u ≥ 1, n + u has no divisor ≡ −1 (mod 4u) (PROVED). At a prime p ≡ 1 (4), any hit f | p + u,
  f ≡ −1 (mod 4u), has a prime factor ℓ with (ℓ/p) = −1 (Lemma CT / Lemma 3.2).
* *Rules out* (for routes producing Type I/II solutions): every route whose steps are all true at odd squares: "local + spinor ⇒ global", Siegel–Weil/genus averages,
  full-rank theta series, BM-type corrections alone, fibration/descent through finitely many families.
* *Does NOT rule out:* routes that use the quadratic character at p (non-residues) in an essential way.
  T1 is *one* order-2 obstruction; it deforms to near-squares (p = m² + k with tk + 1 = c² forces level t to χ = +1, (J)53,
  (J)55), explaining a 6–7σ deficit there.

**B6 = T7 — the average leak.** Any estimate averaged over p, or over a level/discriminant attached to p (spectral large
sieve, DI Thm 7, Kuznetsov with exceptional eigenvalues, Bombieri–Vinogradov, zero-density), says nothing at a single p.
Concretely: Σ_{p≤N} f_I(p) ≪ N log²N ((D)32b) and the 3/4 exceptional-set bound are theorems *on average*; neither establishes
ES for a prescribed prime. Fixed-p variance diagnostics were tried and fail ((J)103: "critical"). Use T7 against every cited estimate.

**B-fin — ES is a finite search with moving moduli.** (J)23, (J)25, (J)28 (`UNIT_ORBIT_ES.md`, `FIXED_MODULUS_SHOTS.md`,
`SYNTHESIS_SPARKS2.md`).
* *Statement.* Every certifying modulus of ES(p) is O(p²); ES itself has **no infinite fixed-modulus shot family** (scoped
  no-go, PROVED: for a fixed-coefficient affine Type II shot αp + β a divisor h certifies iff h ≡ −1 (mod 4M) with
  M ∈ 𝓜(α, β), and every M ≥ √height/2; any fixed Chebotarev firing set admits only finitely many shots). By contrast the
  T1-bearing cousins with infinitely many fixed-modulus shots are **theorems**: ES^{(S)} (4/n = 1/x + 1/y + Q²/Z, mute primes
  S, |S| ≥ 4) for every n coprime to 2S, unconditionally (Gupta–Murty sieve); V_φ over ℤ[φ] rel. Lenstra and Lean-checked Dedekind ERH (`UNIT_ORBIT_ES.md` Thm 5.2; z99 `notes/z99/LIT_UPDATE.md` §1, unrefereed); and ES^□ (third
  denominator may carry an odd square) from ONE Dirichlet prime r ≡ 3 (4) with (n/r) = −1 (PROVED, elementary).
* *Rules out:* "transport a proved cousin back": the cousins' search at fixed n is infinite with a fixed firing modulus; ES's is
  finite (O(p²)) with moduli that move. A provable T1-bearing variant is by itself weak evidence about ES ((J)28).
* *Does NOT rule out:* a mechanism that transports ES^{(S)}/V_φ certificates into the O(p²) box, or a new finite-search
  mechanism. Neither is known. The gap is an exponent cap: a shot is an ES solution iff Q | (r+1)/4 instead of
  rad(Q) | (r+1)/4 ((J)34).

**Tied modulus / height-dependent target.** `PARITY_AUDIT.md` Lemma 2.1′, Assessment 2.2, Remark 3.1; (J)87.
* *Statement.* Previous elementary pointwise benchmark: |E(p)| = |R(p) − M(p)| ≪ p^{1/3+o(1)} (PROVED, elementary block count
  N(U,V) ≤ p^{o(1)}min(U, V, p/(UV)+1), `Z52D_HYPERBOLA.md` Thm 1; ET Prop 1.7's p^{2/5} is for the full Type II count; no
  cancellation either way), against M(p) ≍ (log p)². *(z53, improved z76, z78 and z79, Opus-reviewed:)* now, PROVED unconditionally for every n ≥ 2, **R(n) ≪_ε n^{6801/21497+ε}**
  (≈ 0.316370, rel. z78 §§7,13, Weil, twice-used stationary phase, divisor/2nd-derivative bounds and Trudgian–Yang *Math. Comp.* 2025 Lemma 1.1 + B-transform; Bourgain fallback `999/3157`, classical no-exponent-pair fallback **`25/79`**, intermediate `13/41`; two independent Opus reviews incl. `REVIEW_ANALYTIC_PUSH_6801_OPUS2.md`, superseding z78's `46/145`, `272/857`, `20/63`; `notes/z79/ANALYTIC_PUSH.md` §§2, 5–8 (z79): exact second conductor difference, signed `ℓ`-pooling, second Poisson transform and `k(Q+k)` product multiplicity; uniform numerator PROVED (z80, `notes/z80/R_BELOW_619.md` §§2–2.1, rel. z79, divisor bounds, Dirichlet approximation, Erdős–Turán and exponent pairs): for integers `M≥1,n≥2`, `D=n/M²`, `θ∈{6801/21497,999/3157,25/79}`, `R_M(n) ≪_ε n^ε[1+min{n^θ M^{1−5θ}, D^{1/3}, n^{1/2}M^{−7/6}, max(D^{55/181},D^{1/2}M^{−1/4})}]`; CONDITIONAL on EPC, `≪_ε n^ε(1+D^{4/13})`; external priority unverified; previously `notes/z78/ANALYTIC_WILD.md` §§7–8, 11–14, z76's 8/25 and 7955/24966 of `notes/z76/ANALYTIC_34.md`, `Z53_SQSIEVE.md` Thm A's 12/37, Bourgain 21/65, `Z53_HYPSUMPROD.md` 1/3 − 1/225): near the cube the tie is a perfect-square condition, detected by Heath-Brown's
  square sieve. Upper bound uniform in n, valid at odd squares — silent on positivity. CONDITIONAL (z108, Hu’s truncated-Vojta route, §7 item 1): even summing over positive numerators gives a subpower upper bound, still no lower bound. (z136 `notes/z136/THROAT.md` §§6–8 and `notes/z136/SHELTER.md` §§1–5, CONDITIONAL on Barreto–Price Cor. 1.4 with empty-boundary rational Vojta.) At each hard prime p, across `4|m`, even all polynomial-height supported signed hits number `p^{o(1)}` without valuation cap (STATUS §1B); not a bound for unrestricted heights. Fix `0<δ,η<1`. Under BP at each large prime `p≡1 (4)`, on each X,S,Y face with `p^δ≤T≤p/2`, `T<R≤2T`, `R≡3 (4)`, `R<p`, the minimum root product for two residual square numerators, if finite, lies in `(T^{1−η},T^{1+η}]` outside `O_{δ,η}(T^{1−η/2})` labels. PROVED rel. Dirichlet GRH (SHELTER §§5,10): at that same prescribed p, both X,Y minima are finite outside a fraction `O_δ(1/log log p)` of prime labels there; on `1/8+o_δ(1)` of **all** labels, simultaneously on X,S,Y, the primes of each budget Z generate a subgroup of `(ℤ/R)^×` containing its Sylow 2-subgroup. All three minima are then finite and −1 is generated. Yet additionally CONDITIONAL on BP Cor. 1.4, for each fixed A all but `p^{o(1)}` of these labels lack even one supported representative of −1 with `B(w)≤p^A` on any face (ineffective; `A=2` rules out payment there, not elsewhere). Unconditionally (SHELTER §11, PROVED rel. elementary inputs), labels there admitting `w≡−1 mod R`, `rad B(w)|Z`, `B(w)≤p^A` for fixed `A≥1` number `≪T^{1−η′}` for some `η′=η′(A,δ)>0` on S and, if `T≥p^{1−η′}`, on X. On Y this holds on average over dyadic p. Even at cost `p^{o(log log p)}` almost all labels miss on S, on X when `T=p^{1−o(1)}`, and on Y on average. Sparse paying labels are not excluded. The subpower no-cap count does not extend to all odd n (sharp uniform `≪_ε H^{1/12+ε}` under BP Thm 1.3 for `4|m`, SHELTER §9, STATUS §1B): PROVED elementary, `notes/z136/SHELTER.md` §6 gives `≫H^{1/12}` slots even at `n=9,m=4,B(w)|Z³`; for `B(w)|Z²` at all n the bound is still CONDITIONAL on BP via `PRIORITY.md` §1 and `THROAT.md` §1. Weil on the modular hyperbola 𝓗 = {xy ≡ 1 (mod 4p)} has error p^{1/2+o(1)}
  even for one box, and (★) is ≍ p height-sub-counts, so Weil does not even bound E(p). Remark 3.1 (Assessment): every result
  beating Weil/Selberg–Hooley averages over a variable *independent of the modulus* (the residue, the moduli q ≤ x^θ with n
  free, the sequence variable). At one p, either the averaged variable *is* the modulus of the class condition ((u,C), (u,B)
  coordinates), or, on 𝓗 where x, y are free, the class condition depends on the height: x ≡ y ≡ −1 (mod 4C),
  C = (xy − 1)/(4p). "These are two descriptions of one obstruction."
* *Rules out* (as Assessment): H-B (parity-breaking à la Friedlander–Iwaniec at fixed p) with known inputs; it collapses into
  H-A. Type II/bilinear fixed-modulus savings (Blomer–Pascadi, KMS, Bourgain–Garaev) need saving p^{1−o(1)} on unit
  coefficients.
* *Does NOT rule out:* cancellation on 𝓗 with a height-dependent target — "the only lead not ruled out". No lower bound for
  the difficulty of (★) is proved; under an independent-incidence model the variance is ≈ M(p).

**Reciprocity forces parity, never class; the Stickelberger m = 2 coincidence.** `CLASS_FORCING.md` Thms 2.1, 5.2 ((J)93);
`TWO_POWER_LADDER.md` Thms 3.1, 3.2 ((J)104); (J)89, (J)96.
* *Statement.* CLASS_FORCING Thm 2.1 (PROVED): on a fixed line with modulus t and G = (ℤ/t)^×, every character ψ(N) of the
  total product is a function of p mod t — the forced quotient is all of G and **no reciprocity law (quadratic, cubic,
  quartic, Eisenstein, Artin for ray class fields mod t) adds information about [N] ∈ G**; Frobenius in a finite Galois Ω sees
  exactly the image of [p] in G/G_G. Thm 5.2 (PROVED, unconditional): for any Chebotarev class C compatible with p ≡ 1 (4),
  any d and any a ∈ (ℤ/4d)^×, infinitely many p with Frob_p ∈ C have p + 4d with a prime factor ℓ ≡ a (mod 4d), ℓ arbitrarily
  large — no class is forbidden for a single large factor. The one individual link is χ_{−4d}(ℓ) = (ℓ/p) (parity). Every
  bounded-level forced rule with small primes fails on all four lines at every p ≡ 1 (mod M). Higher reciprocity:
  TWO_POWER_LADDER Thm 3.2 (PROVED for m = 3, 4): the ES datum is the norm component D = ∏ x_a, forcing sees the
  Stickelberger component S = ∏ x_a^{a⁻¹}; D is determined by S only modulo μ_m^{gcd(2,m)} (m = 3: S says nothing about D;
  m = 4: D² = S², a free sign). Thm 3.1 (PROVED; ℓ ∤ m, 4 | lcm(M, m)): along forced progressions no congruence determines
  a character layer beyond its quadratic part. For **m = 2, S = D** — that coincidence *is* the BM layer and T1 (Assessment);
  there is no odd-order BM layer. 2-group levels alone do not suffice (1,298 primes ≤ 10⁶ have no word at any such level).
* *Rules out:* getting the divisor *class* (as opposed to its quadratic parity) from reciprocity, Chebotarev, Rédei or
  higher power-residue data, at bounded level or along forced progressions with one varying level prime.
* *Does NOT rule out:* joint restrictions on *all* varying prime factors of tn + 1 simultaneously (the "full factor
  multiset" realisation question, CLASS_FORCING §6); the general-m Stickelberger identity is not proved.

**Privacy of large primes.** `SYNTHESIS_SPARKS8.md` Lemma 2.3 (PROVED): gcd(jp + 1, j′p + 1) | j − j′, so a prime ℓ > J
divides at most one of jp + 1 (j ≤ J); likewise p + 4d (d ≤ D) for ℓ > 4D. *Reading (Assessment):* pigeonhole across shifts
can only collide small primes ℓ ≤ J, i.e. congruence (B1) data, blind at the T1 point; the large prime factors that make the
lottery succeed are private to one integer, so a deterministic mechanism must produce a divisor of ONE integer in ONE moving
class (B2) with no cross-shift leverage. *Does NOT rule out:* mechanisms that never pool across shifts.

**Positivity obstruction (and why positivity is not the bottleneck).** (J)52 (`SYNTHESIS_SPARKS4.md`), (J)84 Thm A
(`JOINT_BUDGET.md`), (J)89 Lemma 4.1.
* *Statement.* (J)84 Thm A (PROVED, elementary): with p a free variable and slice parameters polynomial in an auxiliary u,
  every ES side number is (p-free content) × (irreducible in ℚ[u, p]); the only non-trivial input is d > 0 (a signed slice
  d = −w² makes p² + 4c²d split identically). So a thin-family algebraic budget needs a relation p = φ(u) (irreducible top
  part ⇒ the (J)79 collapse; variable-linear φ ⇒ a B2 event). Prop 4.2: windows m with p + m = c·w² are Jacobi-forced iff
  (c/p) = −1; so near-square windows m = w² − p, CF norms |P_k² − pQ_k²| (gcd(Q_k, m) = 1) and m | A² − pB² (gcd(B, m) = 1) have
  (p/m) = +1 and are never forced (general c is not excluded, but then c supplies the non-residue; CF/Pell data used as other
  coordinates is not covered). p is a non-square modulo every class modulus 4ab (Prop 4.3), so auxiliaries handing over
  divisors of p − 1 pin p to the sterile point locally.
  (J)52 (PROVED): positive words ⟺ definite path forms; the three-bit law "certificate ⟺ χ·s_∞ = −1" holds for all words,
  signed included. (J)89 Lemma 4.1 (PROVED; p ≡ 1 (4), gcd(p, cd) = 1, Type I divisibility): signed slices have (|d|/p) = +1,
  positive ones (d/p) = −1; hence no move preserving |d| (or its square class mod p) takes signed points to positive ones
  (Cor 4.2), and there is no Vieta-type involution.
* *Rules out:* "solve the signed problem, then reflect back" by |d|-preserving moves; polynomial algebraic budgets at a
  general prime. A transfer that changes the square class of d is not excluded — it must find a non-residue *and* produce the
  divisor in the new class, i.e. B2 again (Assessment).
* *Does NOT rule out:* anything about ES directly — the signed relaxation SQ_± is *just as much a lottery* (Assessment):
  positivity is T1's anchor (the archimedean Hilbert factor), not the source of difficulty. Residual of Thm A: φ* reducible
  of degree ≥ 2 in every variable.

**Numerator blindness; numerator models with real exceptions.** (J)41 (`SYNTHESIS_SPARKS3.md`), (J)46/(J)49, (J)86
(`AMPLIFY_EXCEPTION.md` Thm 2.5), (J)88 (`NONCONG_LIFTS.md`).
* *Statement.* (J)41 Thm 1.1 (PROVED): for every M ≡ 0 (4) the □-relaxation M^□(n) holds at every odd non-square n prime to
  M (one Dirichlet prime), and the M-shot mechanism keeps T1 exactly. Yet M/p fails at 278 known pairs (M ∈ {8, 12, 16, 20,
  24}; CERTIFIED), e.g. 8/131 has no unit-fraction solution but 8/131 = 1/20 + 1/131 + 9/2620. Threshold-robust form (relative
  to Pomerance–Weingartner Thm 1.2): for every M ≡ 0 (4) with M ≥ 6.52·10⁹ some prime p ∈ (M², 2M²) has M^□(p) and not M/p.
  Full T1 holds for every 4 | M and fails for M = 3, 5, 6, 7, 11, 19 (certified); among failure-free numerators (3, 4, 5, 7)
  only 4 has full T1. (J)86: numerator models k/n have genuine exceptions (8/131, 8/241) and refute every k-uniform law shape
  tested (e.g. the square law p ∈ E_k ⇒ p² ∈ E_k fails: 8/11 is exceptional, 8/121 = 1/18 + 1/99 + 1/2178). (J)88:
  fixed-slice separations between k = 4 and 4 | k ≥ 8 exist but fail for one-parameter polynomial families.
* *Rules out* (Assessment): any argument whose every step — shot identities, overflow duality, T1/BM/Diff-parity, box
  finiteness, sieves, composition, class-group pigeonhole — works uniformly in the numerator **without a threshold**; it
  would prove 8/131.
* *Does NOT rule out:* k-uniform arguments valid only for p > p₀(k); 4-specific inputs. The cleanest known 4-specific input:
  **m = 4 is the unique numerator whose five HJ slices are exactly a quadratic-character fibre** S₄ = {χ = −1} ((J)32), with
  χ = minus the 2-adic isotropy sign of the path form ((J)33); the 2-adic pigeonhole content is used up by a Fano-plane
  argument ((J)57: forcing only for M ∈ {2, 3, 4}).

**No BM obstruction / the shape of a disproof.** (J)97 (`DISPROOF_AVENUES.md`).
* *Statement.* BL Thm 1.8 (PROVED, literature): (U_n(ℝ)₊ × ∏_p U_n(ℤ_p))^{Br} ≠ ∅ for every n ≥ 2. So a counterexample is a
  non-BM integral failure. The "n = 1 shadow" (CONDITIONAL on Dickson/H): primes p ≡ 1 (mod Q) with prime slice cofactors
  empty any *finite* set of ET slices. EVIDENCE: a universal zero law across the numerator ladder m = 4…24,
  P(f = 0) ≈ exp(−0.535 μ^{0.91}) by local cell mean μ (underpredicts top-μ zeros by ×3–5); adversarial BPSW-probable primes at
  10¹⁸–10²⁵ stay far from failure (at least 612 solutions on the cheap slices).
* *Assessment.* P(ES false) "well under 10⁻³", all of it model risk (a floor/mixture or a global non-congruential mechanism);
  model-internal estimates are < 10⁻³⁰. A disproof would need a **"prime T1"**: a global invariant forcing all ≍ (log p)³
  divisor events into the wrong class at one prime. None is known; T1 itself exists only because squares make every relevant
  prime a residue.
* *Does NOT rule out:* non-BM Hasse failures in principle — the Markoff precedent (§2.4) shows they occur at the same scale.

**The power ladder is flat.** (J)108 (`POWER_LADDER_ES.md`). ES_(k): 4/n = 1/x + 1/y + Q^k/Z with Q odd, gcd(Q, n) = 1 and
**gcd(Q, Z) = 1** (lowest terms are essential: without them every rung is the same, Remark 1.2). Odd k (Thm 2.1, PROVED): for
odd n take the least Q ≡ −n (mod 4) prime to n and 4x = n + Q^k: 4/n = 1/(2x) + 1/(2x) + Q^k/(nx); at primes Q ∈ {1, 3}; all
n by a finite covering plus scaling; T1 is dead (odd squares get Type I-shaped solutions). Even k (Thm 2.3): one Dirichlet
prime r ≡ 3 (4) with (n/r) = −1, chosen with r ≢ 1 modulo the odd primes of k, as for ES^□; T1 intact for this Type II-shaped
construction. By scaling every rung holds for every n ≥ 2 (Cor 2.5) — the ladder carries one bit of *mechanism* (k mod 2) and
zero bits of truth; **no rung is strictly between ES^□ and ES in difficulty** (Assessment). Reason (PROVED bits + Assessment):
the relevant single-modulus index is i_k(g) = gcd(k, g − 1), which the construction makes 1 (odd k) or 2 (even k) by choosing
the prime; the ladder is flat because ord(T1) = 2 coincides with the unavoidable 2-part of every shot index — "a coincidence of the prime 2" (over ℤ[ω], TES
separates the two). *Rules out:* climbing from ES^□ to ES through intermediate power relaxations. *By-product:* the variant whose third
numerator may be a power of one fixed prime q (4/n = 1/x + 1/y + q^c/Z, "one mute prime") holds for every n prime to q, PROVED
per q under an elementary hypothesis on q (`POWER_LADDER_ES.md` Thm 5.1; checked for all prime q ≤ 10⁶); for all odd primes q rel. Lenstra and Lean-checked Dedekind ERH (citation-level Artin route there; z99 `notes/z99/LIT_UPDATE.md` §1, unrefereed).

**The M1a/M1b/M2–M5 pattern: B2 is not any solved problem.** (J)94 (`B2_ACROSS_FIELDS.md` "The pattern", Assessment; 13
fields surveyed). Every pointwise existence theorem surveyed uses at least one input that B2 lacks:

| input | used by (examples) | B2 lacks it because |
|---|---|---|
| M1a power-size count of final objects | Duke, ternary forms, 290-thm, Bourgain–Gamburd–Sarnak, Shkredov/Zhang Zaremba (claimed) | count ≍ (log p)²–(log p)³ |
| M1b power-size auxiliary set + pigeonhole/volume | Thue/Minkowski (p = x² + y²), Dirichlet/Pell | target class depends on the exact height; covering needs sub-power windows ((J)85) |
| M2 fixed-modulus character/group event | least QNR (rel. Dirichlet GRH) / primitive roots (Kummer input rel. Lean-checked Dedekind ERH; z99 `notes/z99/LIT_UPDATE.md` §1), Lipshitz LGP | tied modulus (fixed only in CF coordinates, where M1 fails) |
| M3 homogeneity / group action | strong approximation for groups, BGS, one-class genera | U_n not homogeneous; finite automorphism group |
| M5 count congruence (parity / mod-p count) | Zagier windmill, Chevalley–Warning, EGZ | T1: count is 0 at odd squares, so the congruence must see the quadratic character (finite-menu affine involutions barred, (J)2, CONDITIONAL) |
| M4 freedom to choose objects | AGP Carmichael, Bloom/Croot, fibration methods | p and K = (p+q)/4 are forced |

The sharpest test is Zaremba, *claimed* proved pointwise in 2026 (Shkredov arXiv:2603.14116, every prime/squarefree q; X. Zhang
arXiv:2605.02518, all q, building on Shkredov's framework — unrefereed; only selected proof steps examined, see §6 z93): pointwise by M1 + M2; ES₅ keeps M2 but has only
≍ log²p expected certificates (the quadratic non-residues A with HJ-length(p/A) ≤ 3). For p ≡ 1 (8), ES₅ ⟺ λ(p) ≤ 3 (`DEDEKIND_ES.md` Cor. 4.6), λ the minimum HJ length over all nonresidues. Direct application of Aistleitner–Borda–Hauke gives λ(p) ≤ (6/π²) log p log log p + O(log p) ((J)105).
(z93, PROVED `notes/z93/GLUE.md` §§9–11, inputs `STATUS.md` §1B.) An asymmetric cut and a sharp short-list moment give `λ(p)≤(21/(8π²√e)+o(1)) log p log₂ p`, or `≤(21/π²+o(1)) log₂ p log₃ p` rel. Lean-checked Dirichlet GRH (unrefereed; deduction not formalized); at `p≡1 (4)`, `λ(p)≪log(2q) log₂(3q)` for any odd prime nonresidue q (z86 `notes/z86/WILD.md` §3). **(z131 RECORD, repository comparison only)** Uniformly as `q→∞`, `λ(p)≤(C/π²+o(1)) log q log₂q` with `C=36` without GRH, `C=34.4` without GRH for `q≥(log p)^19` and for arbitrary growing q relative to Lean-checked Dirichlet GRH for auxiliary characters (unrefereed; deduction not formalized). PROVED rel. `notes/z131/WILD.md` §§0–5 incl. ABH, Weil, lower linear sieve, z86 WILD §2, `Z68_SIGN.md` Lemma 1, GLUE §§9–10 and for 34.4 z128 WILD §§1–5. Five Opus audits (two of §5); q-form constant only, no priority claim. For `q=p^{t+o(1)}` (GRH comparison: `q=(log p)^{t+o(1)}`), the p-only GLUE bound wins above `t=21/(8√e·C)` (resp. `21/C`). These bounds do not use either pointwise Zaremba claim and do not transfer to length three. Literature survey ((J)103, Assessment): **no every-n theorem was found for any natural
problem with a polylog main term.**

**Rooted constructions and bounded windows die under Dickson.** (J)106 (`LOWER_TAIL_ASTRA.md`), (J)83 (`CAP_BOUNDED.md`).
The positive-word endpoint graph F_n (edge uv iff uv | n + u + v) is a **forest** (each v > 1 has at most one smaller
neighbour, −n mod v; PROVED), and, for unit endpoints and n ≡ 1 (4) (automatic at primes p > 3), five-slice certificates are exactly its
bichromatic edges (χ_n-colouring). Under Dickson,
for every fixed H, infinitely many p ≡ 1 (24) have every component meeting {1,…,H} monochromatic; rooting at the least
non-residue also fails i.o. (p = 2521 + 9240a with (p + 11)/12 prime). For every M, infinitely many p ≡ 1 (8) have no window
certificate with m ≤ M at any cap (CONDITIONAL on Dickson). *Rules out:* fixed finite root sets and bounded windows. *Does NOT
rule out:* growing/p-dependent roots, class-group cycle data, arbitrary functions of Pell-cycle data. (The principal-cycle
root menu itself fails i.o. under H: `Z52D_PELLCYCLE.md` Thm 1.1, see §7.2.)

**(z58) Scoped no-gos from the (MS) probe** (`Z58_SUMMARY.md` §1). Each item is a theorem about a *specified class of
objects or arguments*. None is a necessity theorem for every proof, and none proves or refutes (MS).
* **Fixed-level Hecke proxies** (`Z58_AUTOMORPH.md` Thm A, Cor A1).
  * Setting: 𝓗_M, functions on (n, M) = 1 given by fixed finite combinations of holomorphic newform/Eisenstein eigenvalue
    systems of integral weight k ≥ 1 and level dividing M, their n^j-twists (j ≥ 0 integer), and the specified
    character-weighted real-parameter divisor sums with finitely many derivatives. Not all GL₂ automorphic systems.
  * Thm A (PROVED relative to Deligne/Deligne–Serre, purity and Chebotarev), at odd primes p ∤ M: if
    a(1) = a(p²) = a(p⁴) = … = 0 and the Satake multiset at p has no pair γ, −γ, then a(p^m) = 0 for all m.
    Collision-freeness holds at a positive-density set of primes, all ≡ 1 (mod 840), which depends on the chosen
    combination; no common positive-density set for all 𝓗 is asserted. For all-Eisenstein a, it holds at every
    p ≡ 1 (mod lcm(L, 840)).
  * Cor A1: no a ∈ 𝓗_M is both valid (a(n) ≠ 0 ⟹ R(n) ≥ 1 for every n ≡ 1 (4) coprime to M) and effective (a(p) ≠ 0
    at every sufficiently large 𝔐-prime in the domain); no a ∈ 𝓗_M equals R on all n ≡ 1 (4) coprime to M.
  * Not covered: prime-only support/equality, which does not provide square vanishing and is not excluded by this
    theorem; prime-only arguments whose error lies outside 𝓗. These are escapes E1 (half-integral weight), E2
    (coefficients outside 𝓗, e.g. variable-level sums) and E3 (higher depth / non-GL₂), plus signed minorants.
* **Ternary theta proxies lose the genus term on 𝔐** (`Z58_TERNARY.md` Thm F, Cor F1).
  * Thm F (PROVED relative to (S1)–(S5): Siegel, Duke–Schulze-Pillot, unary/U^⊥ decomposition, Shimura T(ℓ²)). Let
    g ∈ M_{3/2}(Γ₀(4N), ψ) be a combination of positive-definite ternary theta series (one rational determinant square
    class) plus a cusp form. If g(ℓ²) = 0 for all large primes ℓ, then the genus part E vanishes on
    𝒞₁(2N) = {n : n ∈ (ℤ_ℓ^×)² ∀ℓ | 2N}, and g(p) = h⊥(p) (cusp, orthogonal to unary thetas) at primes p ∈ 𝒞₁(2N).
  * Cor F1 (PROVED): the squares of (ℤ/840)^× are exactly 𝔐. So if the odd primes of N lie in {3, 5, 7}, a valid proxy
    has no genus main term at any 𝔐-prime p ∤ N.
  * Scope: one nebentypus, genus-theta combinations, the unit class; prime-only support (no square vanishing) is not
    covered. The square obstruction applies at the identity's own
    modulus; finer-modulus identities and off-𝒞₁ classes are not excluded.
  * What survives is the cusp route. A single eigenform needs Waldspurger nonvanishing (open, Goldfeld-type, when the
    root number is +1), or a new thin-set Heegner-incidence theorem (E1′).
* **Positive-integral Brauer–Manin detects exactly non-squareness on the (★) and Type II models** (`Z58_STRUCT.md` Thm A,
  `Z58_STRUCT2.md` Thm B; PROVED).
  * Both S_n : 4uBC − u − B = n and X_n : 4abcd = a + b + nc have Br/Br(ℚ) ≅ ℤ/2 (a transcendental quaternion class),
    π₁ = 1 and étale-BM = BM.
  * For n ≥ 1, the positive-integral BM set (real region u, B, C > 0, resp. a, b, c, d > 0; displayed ℤ-models) is
    **empty iff n is a square** for numerator 4, and iff n ∈ □ ∪ 2□ for numerator 8. Without the positivity
    restriction these models have integral points at every n.
  * Cor A′ (S_n): BM (even étale-BM) nonemptiness does not give a positive integral point. This fails at the 14 (★)-zero
    primes and the 285 composites, and on the C-even model at the 1 270 R₈-zero primes ≤ 10⁸ and the 12 in [10¹⁰, 1.1·10¹⁰].
    Primality alone does not rescue it.
  * X_n: 4545 has a nonempty BM set and local points (also under ET coprimality) but N_II(4545) = 0 (Thm 4.1). An argument
    using only BM-nonemptiness plus primality, π₁, Br, local solvability and smoothness is refuted at the listed
    parameters if it transfers verbatim to the specified fixed open-closed local classes (CERTIFIED class table).
  * Not covered: further hypotheses, eventual positivity above a larger threshold, the open S°, fibre arithmetic.
  * Contrast with BL (§1): on the all-solution ES surface U_n the BM set is nonempty for n ≥ 2. On the displayed (★)
    surface and Type II threefold, positive-integral BM obstructs exactly the squares (numerator 8: □ ∪ 2□), but
    nonemptiness is not sufficient for a positive integral point.
* **Mordell case splits** (`Z58_MORDELL.md`).
  * Lemma P (PROVED): if nonzero U, B, C ∈ ℚ[t] satisfy 4UBC − U − B = a + Mt identically, with integers a and M ≥ 1,
    then two coordinates are constant. When they give positive-integral certificates, the family is contained in one
    H_d residue or one K_{u,B} class. Arbitrary one-parameter algorithms and rational or piecewise families are not
    covered.
  * Thms S1/S3 and the exact B criterion (PROVED): explicit sterility of the 1-points x_{ℓ,R}; sterile for every
    R ≤ (ℓ − 1)/2.
  * Cor S2 (PROVED, with Dirichlet): let ℓ be an odd prime and M ≥ 1 with ℓ ∤ M. Then every finite union of H_d and
    K_{u,B} classes misses infinitely many primes p ≡ 1 (mod M), p ≡ R (mod ℓ), at non-residues R with x_{ℓ,R} sterile. At M = 840 this applies to class 1; the other five Mordell
    classes are open.
  * Prop C1 (PROVED): polynomial certificates U, B, C ∈ ℚ[x, y] for a degree-2 f with irreducible top form (e.g.
    x² + 840y²) satisfying 4UBC − U − B = f have two constant coordinates. The congruence interpretation (validity is
    then a fixed-modulus congruence on p = f(x, y)) assumes the constant coordinates are positive integers and the
    identity supplies a positive-integral solution at some point with f > 0. Not covered: rational, piecewise or
    divisor uses of (x, y).
* **Function-field analogue** (`Z58_FFIELD.md`; an analogy, not a reduction).
  * Cor 3.2 (PROVED relative to Chebotarev): no fixed N₀ gives MS_q(N₀) for all q ≡ 3 (4). So fixed-degree, large-q
    positivity is impossible and any threshold must grow, N₀(q) → ∞.
  * Prop 3.3 (PROVED relative to function-field RH): witness menus d | M with deg M ≤ (1/2 − δ)n leave ≫ q^n/(n 2^{ω(M)})
    avoiders. A sufficient range, not a sharp barrier.
  * Prop 3.1 (PROVED): local word counts at ℓ ∤ f are residue-blind, also over ℤ.
  * Fixed-q methods are not excluded.
* **Bounded coordinates** (PROVED unless marked).
  * `Z58_TRYF2.md` Prop 2.1: for every U, every prime p ≡ 1 (mod 840·L_U) has no hit with two coordinates ≤ U. A fixed
    finite u with B, C unbounded is not excluded.
  * `Z58_WITNESS.md` Prop 3.1 (CONDITIONAL on Dickson): for every S, infinitely many p ≡ 1 (840) have min(u, B, C) > S.
    Fixed-congruence selectors p mod M ↦ (d or (u, C)) fail on 𝔐 (PROVED).
  * `Z58_LOGIC.md` Prop 5.4: polylog (u, C)/(B, C) menus fail i.o. (modulo the OMEGA13 cited inputs); growing polylog
    (u, B) menus are open.
  * `Z58_LADDER.md` Cor 1.3: no bounded D works for SC(D). Prop 1.2: SC(D) with D ≤ p^θ, θ < 1/(4√e), would give a
    beyond-Burgess n_p bound on 𝔐. Lemma 3.1: R^{(k)}(m₀²) = 0 for every odd m₀ at every exponent cap k ≤ ∞.
* **Logic** (`Z58_LOGIC.md`).
  * Prop 2.1 (PROVED): (MS) is Π⁰₁, so a counterexample p gives a brute-force Q-refutation of length p^{O(1)} (not a
    known poly(log p)-length refutation), and independence from PA/ZFC would imply truth. For a class-restricted rung
    the zero must belong to its domain.
  * Thm 3.1 (PROVED relative to Buss witnessing): S¹₂ ⊢ (MS) yields a polynomial-time hit-or-nontrivial-factor-pair
    algorithm on n > 10¹⁷ with n mod 840 ∈ 𝔐. It must find hits at those primes and split any composite R-zeros in that
    domain. This is neither a general factoring algorithm nor a complete-factorisation guarantee.
  * Thm 6.2 (PROVED): IOpen ⊬ MS⁺★(P) for every numeral P (pseudo-squares n₀ + 840t, Shepherdson's model); CONDITIONAL
    on (MS) for the version with (MS★) added. This is a weak-theory barrier, not a general proof-method barrier.
* **Type II structure** (`Z58_WILDCARD.md` Lemmas 4.1–4.4, PROVED).
  * Numerator nesting: N^{(8)} is the d-even half of N_II.
  * Twisted T1: for K ≡ 0 (mod 4), N^{(K)}(s·m²) = 0 for every odd s | K/4 and every odd m.
  * Inheritance to multiples is conditional on divisibility (N_II(5) > 0, N_II(4545) = 0).
  * Odd N_II-zeros n ≡ 1 (4) have (n + 1)/2, n + 4 and 4n + 1 composed of primes ≡ 1 (4).

**(z59) Scoped no-gos from the survivor probe** (`Z59_SUMMARY.md` §1). Same reading as the z58 block: theorems about
specified classes, none a necessity theorem for every proof, none proves or refutes (MS).
* **The Waldspurger residue of ternary-theta proxies** (`Z59_WALDS.md` §3–§4).
  * Thm W1 (PROVED rel. Waldspurger 1981 Prop 1 / Cor 2, Shimura's T(ℓ²) formula, TERNARY Thm F). Let
    g ∈ M_{3/2}(Γ₀(4N), ψ) be a ternary-theta proxy (one quadratic ψ) with g(m²) = 0 for every m built from primes > ℓ₀
    (every valid proxy). Then every Shimura component has g_φ(1) = 0, and at squarefree t ∈ 𝒞₁(2N), t > 1,
    g(t) = Σ g_φ(t) over the **Gauss-exceptional** φ only: those whose twist G_φ = φ ⊗ ψχ₋₄ has L(G_φ, ½) = 0. T1 pins
    a(1); Waldspurger carries it to the whole square class. Cor W2: no Gauss-exceptional φ ⟹ g vanishes on squarefree 𝒞₁.
  * **One line per component** (z133, `notes/z133/SIGNATURE.md` §2, PROVED rel. Waldspurger 1981 and §0 inputs).
    On squarefree units in the local class of 1, W1′, W3 and the vanishing tests of W4 need neither an L-nonzero
    anchor nor (H2) on the original form. A dyadic auxiliary twist arranges (H2); it cancels in the L-function.
    For a nonzero component restriction on the class, its coefficient at p is nonzero iff `L(½,G_φ ⊗ χ_p)≠0`; constant root
    number −1 kills the class. W4(b) here uses the **modulus** relation `|A|²=|L|`, not the original phase.
    This supplies neither sign nor non-cancellation between components. Only a valid proxy transfers nonvanishing
    to R(p)>0; one nonzero value at a squarefree R-zero in the class refutes that validity.
  * Prop W5 (PROVED, elementary): for g effective on a prime class 𝒞, eventual validity on 𝒞 is equivalent to eventual
    R(p) ≥ 1 on 𝒞 — a reformulation, not a circularity theorem. This does not by itself give (MS), which requires every
    𝔐-prime p > 10¹⁷: the effectiveness and validity thresholds must both be ≤ 10¹⁷, or the finite gap covered. Lemma W0 (PROVED rel. Thm F): a lattice of level 4N with r_L(ℓ²) = 0 for
    large ℓ represents no n ∈ 𝒞₁(2N); so termwise (★)-recipe lattices never reach the square class (any ψ, non-negative
    combinations).
  * CERTIFIED (exact, finite): at 24 levels L | 3360 and every ψ (121 (L, ψ) pairs), every valid proxy vanishes on
    𝒞₁ ∩ [1, B] (B ≈ 10⁴; full space, except L = 840, ψ ∈ {1, χ₈, χ₂₁}: TERNARY class only; χ₁₀₅, χ₈₄₀ full space to
    B = 8000). The 15 non-zero T1-kernels are non-zero at known R-zeros (5569, 9601, 23929; 1969, 2641, 5161).
  * PROVED: "L(G_φ ⊗ χ_p, ½) ≠ 0 at *every* p in the class" is false for the explicitly tested conductor-84 twist at
    (168, χ₁₆₈) (13 𝒞₁-primes, six in 𝔐: 1009, 1129, 1201, 1801, 4201, 4729); not a statement about every eigensystem.
    Eventual non-vanishing is unproved; GRH does not give it (Assessment). For rational G_φ (elliptic curves), a
    residue-class refinement of CKRS with a positive constant in the chosen class predicts infinitely many prime-twist
    zeros; this refinement is not stated in CKRS and is CONJECTURE; irrational eigensystems need a further extension.
  * Not excluded: (E-a) levels with several Gauss-exceptional φ plus a validity identity proved from independent input
    (none supplied); (E-b)–(E-d) residual cusp/validity questions after z133 `SIGNATURE.md` (below); (E-e)
    off-𝒞₁ classes (for a termwise recipe-lattice strategy: growing/adaptive levels with some odd level prime ℓ,
    (p/ℓ) = −1, hence ℓ ≥ n_p — B2 / n_p wall; not a necessity theorem for arbitrary signed multi-eigensystem proxies).
* **Type II coordinate lines** (`Z59_CONV2.md` §§2–4; PROVED).
  * Prop 3.1: within one coordinate system, on a *shared* integer the c = 1 and a = 1 events are nested (T-system: for
    4 | T an a = 1 event on Tn + 1 is a (★) event; shift system: the reverse), so rescue there is one-directional; a (★)-zero
    is rescued by a = 1 only via 4 ∤ T. Not a statement about every coordinate system (n = 193, T = 8).
  * Prop 4.2: all c-line events on 4mn + 1 lie in the greatest event E_{r(m)} (r(m)² the largest square dividing m), whose
    union they are; incomparable c can rescue each other (m = 36).
  * Prop 4.1: equation-scaling transports (inheritance, numerator ladder, ET dilation, compositions) give no descent into
    a prime p (the source must be divisible by p); N_II(p)[k | c] = N^{(4k)}(pk), and no Type II solution at p has p | c.
  * Prop 2.1: Type II relaxes the tie on 4mp + 1 from 4m to ≥ 2√(4m) (never a bounded modulus). §3: fixed finite (T, f)
    menus fail on a congruence class (Z57_BFII Prop 3.2 argument). Adaptive or growing arguments across integers are not excluded.
* **Means and dead moduli** (`Z59_MSPLUS.md`). The fixed-Q leading residue-class coefficient of Thm 1 (§2.4 z59) is
  Jacobi-blind; R₈ has the same odd local factors and half the leading coefficient. These leading means alone supply
  neither non-square discrimination nor pointwise positivity (Assessment); square-sensitive main terms (e.g. M_BM, §2.2),
  other density inputs or additional arithmetic steps are not excluded. Lemma 4.1 (PROVED): for each fixed positive
  non-square s ≡ 1 (4), R(s m²) = 0 on a density-0 set of odd m; thin infinite zero subfamilies are not excluded (no positive-density twisted T1 for (★), unlike numerator K ≥ 8). Unconditional product / divisor /
  q²-scaling closures of R ≥ 1 fail (CERTIFIED: 12 538 801 = 517·24 253; 4545).
* **Witness constraints, rederived** (`Z59_CONVO.md`, `Z59_MSPF.md`; PROVED, largely prior: Z57_BFII, Z58_CONVF,
  JOINT_BUDGET, Z56_FAMTRY, Z57_SYNTH, Z58_WITNESS). Every hit modulus d of a non-square n ≡ 1 (4) has (d/n) = −1, hence
  d ≥ q₁(n) ≥ 11 on 𝔐; for every D infinitely many non-square n in every 𝔐-class have no witness d ≤ D (MSPF Lemma 1.8,
  an incremental strengthening). The one-character "escape ⟹ solution" implication for the ρ-ratio criterion is refuted
  by 4545 and at the prime 8 803 369 (CERTIFIED); other bounded-order character or congruence arguments are not excluded
  (p ≡ 73 mod 168 forces ρ = 7).

**(z60) Scoped no-gos from the clean-statement attack and three new generators** (`Z60_SUMMARY.md` §1). Same reading as
the z58/z59 blocks: theorems about specified classes, none a necessity theorem for every proof, none proves or refutes (MS).
* **Signed and multi-eigensystem automorphic proxies** (`Z60_SIGNED.md` §§2–5; PROVED rel. Siegel, Duke, Waldspurger 1981,
  Rankin–Selberg etc. as cited). A *signed minorant* is valid if g(n) > 0 ⟹ R(n) ≥ 1; T1 then gives only g(m²) ≤ 0.
  Scope: fixed-level theta-class proxies (finite real combinations of positive-lattice theta series plus cusp forms); in weight 3/2 with one or finitely many quadratic ψ, or weight ≥ 5/2 with one quadratic ψ (S1–S3),
  signed T1 forces either eventual negativity at all 𝒞₁-primes (a valid but useless minorant; the genus part need not vanish)
  or the support-form structure, with only Gauss-exceptional components on squarefree 𝒞₁. Non-genus Eisenstein / general
  polynomial-growth objects are not classified.
  * Thm S1 (weight 3/2, ternary-theta class, one quadratic ψ): if g(ℓ²) ≤ 0 at all large primes ℓ, then E(1) ≤ 0; E(1) < 0
    makes g(p) < 0 at every sufficiently large p ∈ 𝒞₁(2N) (ineffective); E(1) = 0 forces the genus part to vanish on 𝒞₁ and
    all Shimura anchors to vanish, so on squarefree t ∈ 𝒞₁, t > 1, only components with L(½, φ ⊗ ψχ₋₄) = 0 survive (recovers
    WALDS W1). Thm S2: the same for any finite mixture of quadratic ψ (support and signed forms), using squares m² of good
    squarefree m including composite m. Prop S3: weight ≥ 5/2, one ψ (mixed-ψ *support* extension also PROVED).
  * **Mixed ψ in weight ≥ 5/2, signed:** on off-`𝔐` progressions (still inside `𝒞₁(4)`) the single-`ψ` dichotomy is FALSE (z60 PROVED counterexample at level 8, rank 5, A₁ = θ₁/10, A₂ = θ₂/8, g = A₂ − (3/2)A₁: g(m²) < 0 for every odd m, g(p) > 0 for every prime p ≡ 17 (24); negative at all 53 𝔐-primes ≤ 20 000). **(z117, PROVED rel. Siegel, Dirichlet and `Z60_SIGNED` inputs, `notes/z117/CAT4.md` §7):** for fixed-level quadratic theta-class mixtures at one half-integral weight `k/2` (odd `k ≥ 5`), put `e = (E_ψ(1))_ψ`. On `1 mod M` (`840 | M`), the prime density vector lies strictly in the square convex cone, so any `e ≠ 0` gives eventual strict negativity on a further reduced progression inside `1 mod M` even with fixed cusp additions; for `e = 0` the genus vanishes on the local unit-square class and prime signs of surviving half-integral cusp sums remain open. (z133 `notes/z133/SIGNATURE.md` §§5–7, PROVED rel. §0 incl. fixed-level Eisenstein expansion and Rankin–Selberg.) For **any finite menu** of real-coefficient holomorphic forms on `Γ₁(N)` in the theta convention, one weight `h+1/2` per member (integer `h≥1` may vary, `4|N`), satisfying signed T1 at all sufficiently large odd squares, every member with **nonzero Eisenstein vector** is strictly negative on a common positive-lower-density set of primes `1 mod M`, `840N|M`. Arbitrary nebentypus mixtures, including coset thetas when realized on this group. A zero vector leaves a cusp form on this progression; at sufficiently large squarefree inputs only base central zeros of even order ≥2 can contribute. Not a prime sign theorem for cusp terms.
  * Cosets: the separate genus conclusions CONDITIONAL on (SWc), for one underlying genus / determinant class, class by class only; no
    global or cusp dichotomy is proved; the termwise-recipe exclusion is also conditional on (SWc). Lemma S4 / Cor S4′ (S4′ CONDITIONAL on (Dom)): if g(n) = F(n)(1 + o(1))
    on n ≡ 1 (M) with F eventually non-zero of constant sign (S4′: an explicit dominant periodic term), and g(m²) ≤ 0 for large
    odd m, then g(p) < 0 at all large primes p ≡ 1 (M) — such exponential objects are square-blind.
  * Prop S5 (PROVED, elementary; support form): for a fixed finite-dimensional real space V, a valid support proxy effective
    at every large p ∈ 𝒞₁ exists iff S(p) ∉ W = span{S(z) : z ∈ 𝒞₁, R(z) = 0} for those p; generic real coefficients then
    avoid all prime cancellations. So **cancellation is not the obstruction**; what is missing is the non-degeneracy plus an
    independent validity mechanism (none known). By z133 `SIGNATURE.md` §2 on squarefree units, with Λ the full
    span of the exceptional lines **and W = 0**, S(p) ∉ W becomes (𝒟_N): for every prime p ∈ 𝒞₁ above the stated threshold
    there exists an exceptional G_φ (possibly depending on p) with L(½, G_φ ⊗ χ_p) ≠ 0. In general the criterion is a linear
    condition on signed square roots of central values, not their mere non-vanishing; validity still needs an independent
    mechanism. Genericity does not transfer to rational
    coefficients or to the signed cone (common-K joint sign feasibility, unresolved).
  * CERTIFIED: at L = 168, 240, 280 every valid mixed-ψ support proxy vanishes on 𝒞₁ ∩ [1, B] (B = 40 000 / 30 000 / 30 000).
  * Not excluded: broad integral-weight polynomial-weighted divisor-sum signed proxies (`AUTOMORPH` B1; under signed T1, no fixed finite real-valued sum of genuine positive integral-weight holomorphic `Γ₁(N)` coefficient sequences is positive at **every** sufficiently large `p ≡ 1 (840)`, z117 `notes/z117/CAT4.md` §13, PROVED rel. newform decomposition, individual Sato–Tate, Rankin–Selberg twists, Deligne/Deligne–Serre and Chebotarev); half-integral pure-cusp signed proxies in weight ≥ 5/2 (mixed-`ψ` `e = (E_ψ(1))_ψ ≠ 0` is closed on a further reduced progression inside `1 mod M`, `840 | M`, z117 `CAT4` §7); off-𝒞₁ primes; varying /
    adaptive levels (open; for the termwise recipe-lattice / off-𝒞₁ strategy, reaching a hard prime outside the level's
    square class requires an odd level prime q with (p/q) = −1, hence q ≥ n_p — not a necessity theorem for arbitrary signed
    or multi-eigensystem proxies); surviving cusp parts including non-quadratic and coset inputs in the z133 scope; general mock /
    Rademacher objects where (Dom) fails; level sums; FJ / indefinite lifts (reductions only, Assessment).
* **No p-independent link law between the U_II branches** (`Z60_LOPEZ.md` Prop D). For every X there are infinitely many
  primes p ≡ 1 (mod 840) at which both branches fail at every witness modulus f ≤ X (PROVED, Dirichlet); in the shift and
  middle-letter coordinates CONDITIONAL on Dickson. One-sided laws are refuted at 5569 (B never fires, A at a = 2). Adaptive /
  p-dependent links and counting arguments are not excluded. Coupling lemma (PROVED): at p ≡ 1 (4) every witness of either
  branch has a prime factor ℓ with (ℓ/p) = −1.
* **Fixed witness menus and covers, again** (`Z60_LOPEZT.md` Lemma 1.2; `Z60_MS105T.md` Prop 3.1, Thm 3.2, Cor 3.3, Cor 3.4;
  PROVED, D-part prior: `Z55_HCF` Thm 3.1 / Cor 3.2–3.3). For every fixed M infinitely many primes p ≡ 1 (4), gcd(p, 105) = 1
  (resp. p ≡ 1 (24)) lie in no good class modulo divisors of M (resp. have no witness g ≤ M); for an odd prime q and a
  positive integer r with q ∤ r and q > 3r + 1, the profinite point x_q = r, x_ℓ = 1 for every prime ℓ ≠ q lies in no good class (∀ M ∃^∞ p — not one prime avoiding every M, not a zero). For every B
  infinitely many such primes have every solution with uk, kC, uC > B (not an existence statement). Growing / size-controlled
  searches are not excluded.
* **Polynomial zero families** (`Z60_MS105.md` Thm 3; PROVED rel. Hilbert irreducibility (Serre, Cohen) and Chebotarev). For
  f ∈ ℤ[t] non-constant with positive leading coefficient: if f = g², g ∈ ℚ[t], then R(f(t)) = 0 whenever g(t) is an odd
  integer; otherwise {t : R(f(t)) = 0} has natural density 0. No positive-density zero family along a non-square univariate
  polynomial; not finiteness, not sporadic zeros, univariate only (compositions can create squares). Holds for R₈ unless f or
  2f is a square. Twisted T1 (Lemma 1, PROVED): for n = s·m² every solution has s ∤ uC, s ∤ BC. Prop 4: for d ≡ 3 (4), if a and
  b are both d-form hits at the same d, ab is not a hit there; more generally, for gcd(ab, d) = 1, a product hit requires
  (a/d)(b/d) = −1 (necessary, not sufficient; no obstruction to all conditional gluing / descent); unconditional scaling ascent fails (12 538 801).
* **Ray-class / class-number information in one field** (`Z60_RAYCLASS.md`; PROVED). Lemma 1: (★), the a = 1 line and full
  Type II are ideal-divisor events of β_r = 1 + r√(−t₀n) with norm ≡ −1 modulo t₀r², 4t₀r², 2t₀r (orders containing β_r; for (★) at
  C = t₀s², r = 2s, the norm modulus is 4C = t₀r²).
  Cor 2.1: for n = s·m², no (★) hit at levels C with s | C (for primes this kills only C ≥ n). Prop 3.1 (standard CFT): for
  prime n = p with p ∤ 4C, the indicator [N𝔞 ≡ −1 (mod 4C)] on all ideals coprime to the modulus and conductor can be
  class-determined in some order only if C ∈ {1, 2, 3, 6} (and even then not necessarily); the residue information is at most
  the real-character shadow, a "visible layer" GV_C (additional information on the particular divisor set of a fixed β is
  not excluded), and Prop 3.2: every odd non-square has a level with GV_C, including all known zeros. Prop 5.1:
  class numbers are T1-blind (squares have large ring class numbers); Siegel is ineffective. Prop 4.1: data of two orders in
  two fields *can* carry information beyond the per-field quadratic shadow — **(z81, BARRIER-BROAD; PROVED rel. CFT, Dirichlet unit theorem and Chebotarev, `notes/z81/S_U7_FORCE.md` §§4, 6):** the z60 mod-17 quartic identification (up to inversion and `χ_{−4}`) is now PROVED beyond its sample, and a `(★)`-internal `p=341041` pair contains `ℚ(ζ₅)`. However, for **any finite compositum `L`** of ordinary/narrow real or imaginary quadratic ring class fields of base rank `r`, `exp(Gal(L/ℚ)^{ab}) | 2^r` (SHARP via real-only menus; CERTIFIED octic at `ℚ(√2,√3,√5), ℓ=264529`; full `-1 mod 4C` detection needs `λ(4C) | 2^r`, so odd part of `C` is a squarefree product of Fermat primes). With a simultaneous inverting reflection — in particular **all mixed real/imaginary bases `ℚ(√±dp)` sharing an odd ramified prime `p`** (or imaginary-only menus) — the sharp ceiling is **4** (`C | 60`); for mixed **Hilbert-only** menus (ordinary/narrow) it is **2** (`C | 6`), also for detection restricted to primes splitting in `ℚ(√−Cp)` when `p∤4C`. Reading a character still does not force a divisor to occur. Prop 4.2 proves Artin
  total-product identities for abelian extensions whose conductor is coprime to (β); on the odd-r a = 1 branch with even Nβ
  the odd-part formula is an elementary norm identity, not Art((β)). No additional forcing relation was found (Assessment);
  this is not a theorem excluding other relations among individual factors. Not excluded: non-CFT relations between individual factors across levels (E1), twist averaging
  (E2), cross-field characters as sieve input (E3); not a blanket no-go for class-group or single-field methods.
* **Single long orbit** (`Z60_DYNAMICS.md` §§2–5). PROVED: R(n) = R°(n) + #{u = 1 or B = 1}, R° = hits of one p-dependent
  Kloosterman / marked Hecke-point orbit (Lemma 1″: for odd n ≥ 5, A with 1 ≤ A < n, gcd(A, n) = 1 and minus continued fraction of n/A of length
  exactly 3, [[c, m, s]], 4 | m) in a
  target T_n of ≤ n(1 + log n)² points; the shell index is the tied modulus. Prop 3 / Cor 3: a Fourier-ℓ¹ (Weil-completion)
  minorant certificate needs |T| > 2p^{5/2}/(p − 1 + 2√p), so none exists for p ≥ 10⁴ (missing exponent ½ up to logs, in
  that norm only). Prop 4′: on Γ\ℍ every hit point is equivalent to a non-hit point — no surface minorant at any rate.
  CONDITIONAL on a Γ\G rate ε ≍ p^{−1/2+θ+o(1)}, θ = 7/64, with an L²-Sobolev norm S ≥ c_K‖·‖∞ on a **fixed compact K**,
  and a certificate supported in K, normalised by max_hits f = 1: the relative margin (∫f − εS(f))/(εS(f)) is
  ≤ p^{−1/6−θ+o(1)}/c_K (exponent −53/192); the resulting orbit-hole condition is necessary, not an impossibility theorem.
  Not excluded: target-specific cancellation, other norms, orbit holes, Γ\G certificates with tiny margin, the QNR
  half-orbit (for n ≡ 1 (4), Prop 6: Σ_x χ_n(x)1_T(x, x̄) = −R°(n)). Not "dynamics impossible".
* **Hecke trace formula on Γ(4C)** (`Z60_TRACE.md`). Lemma 1 (PROVED): Γ = Qγ − I, Q = 4C, maps (★) at level C to positive
  split or repeated-root points (repeated roots only at even n) of the Hecke set {det = 4Cn + 1, ≡ −I (mod Q)}; ES_k(C, m²) = 0 for odd m. Thm 2 (exact elliptic + hyperbolic +
  scalar trace identity; odd weight isolates ES from the trivial points): CERTIFIED on a sparse finite list, **CONDITIONAL
  on the local Lemma 3** in general (Lemma 3 CERTIFIED on 21 044 cases, not proved; Cohen–Strömberg via secondary
  quotation). For odd k ≥ 3, conditional on Thm 2 / Lemma 3, the worst-case Deligne certificate B = D fires only if
  the average normalised eigenvalue exceeds 1 − 6/((k − 1)Q − 6) (Cor 4.3; only (k, Q) = (3, 4) lacks a ρ-free constraint); at
  k = 3 it never fired at C = 2 (n ≤ 3000) or C = 3 (n ≤ 600) — finite evidence, not universal non-firing. A level-uniform
  absolute square-root bound (fixed odd k ≥ 3, all levels, all n) is refuted, CONDITIONAL on Thm 2, by a family at n ≡ 5 (8)
  (outside the Mordell-hard domain). Not excluded: sharper single-N bounds at Mordell-hard primes, one-sided estimates, other C-ranges.

* **Nonstandard external-PID barrier for `IE₁` and `IE₁⁻` ES countermodels (z76, BARRIER-BROAD; PROVED rel. Wilmers and Kaye as reported in D'Aquino 1997; Opus-reviewed `notes/z76/IE1_BREAK.md` §4).**
  * *Statement.* No nonstandard external `IOpen` PID has a nonstandard PA initial segment (forming `t!` inside a PA cut
    contradicts finite factorization of standard primes); hence **no nonstandard external `IOpen` PID satisfies `IE₁`** (ℤ
    itself is standard). Moreover, any nonstandard external `IOpen` PID satisfying parameter-free `IE₁⁻` satisfies every
    true `∀E₁` sentence; since ES is `∀E₁`, a nonstandard external-PID model of `IE₁⁻ + ¬ES(P)` would imply an **ordinary
    counterexample to ES in ℕ**. Thus (if ES holds in ℕ) every `IE₁⁻` ES countermodel must have a nonstandard PA cut, hence
    nonzero dyadic kernel `J = ⋂_{n≥1} 2^n R`, and with Lagrange must satisfy `J² = J` (`notes/z75/BCM4_QR.md` §1).
  * *Rules out:* nonstandard external-PID constructions (and any `⋂ 2^n R = 0` or rank-one order model) for `IE₁ ⊬ ES` or
    (assuming ES in ℕ) `IE₁⁻ ⊬ ES`. Does not exclude `IE₁⁻` alone in a nonstandard external PID.
  * *Does NOT rule out:* non-Noetherian / twisted-axis / `J² = J ≠ 0` models, or first-order Bézout non-PIDs.
* **Window barriers for `IE₁⁻` ES countermodels above a PA cut (z78, BARRIER-BROAD; PROVED rel. the z75–z77 stage lemmas,
  Dirichlet's unit theorem, elliptic duplication and rigidity of curve maps to abelian varieties; Opus-reviewed, three passes,
  `notes/z78/IE1_UNITS.md` §§4–15).**
  * *Statement.* `IE₁⁻` forces parameter-free bounded-existential windows whose base and successor step hold in every
    normal `IOpen` ring: the cubic norm window `C₃` (and `C_k` for standard odd `k ≥ 3`, more generally balanced norm-one
    windows of standard number-field orders) and the duplication window on `y² = x³ − 2`. (i) Towers built from quadratic torus, row, chart and
    circle edges have only scalar units after adjoining `∛2`, so `C₃` defines the cut there even when every multiquadratic
    height hyperplane `H(A*) = Γ⁰[G]` is filled; (ii) a model filling all balanced number-field norm windows (weights 1 at
    real, 2 at complex places) with ¬ES(P) misses the elliptic window; a model filling that one misses the window of the
    nonisogenous `y² = x³ − 36x`; (iii) end extensions cannot repair an old bounded miss (they can only invalidate a
    successor premise at a new height), joint fillability fails for weak arrows even with normality + Lagrange, and the §15
    polynomial-width height windows, under its smooth-boundary and integral-landing hypotheses, cannot force ES at the fresh
    prime (narrower or input-dependent windows are not excluded).
  * *Rules out:* in the §4 towers with regular scalar-unit seed, nonsplit quadratic edges and the stated contraction
    hypotheses, `C₃` fails above the cut; geometrically rational norm-torus towers with no new field points on the specified
    elliptic curve miss its window. *Does NOT rule out:* the no-lock fair-chain route (`IE1_UNITS.md` §14 gives a sufficient
    condition for such a schedule), a base stage that is window-complete at its own heights, or an ES-forcing window (none
    is known); `IE₁⁻` versus ES stays open in both directions.
* **Spectrum, domain-landing and pole-descent barriers for `IE₁⁻` ES countermodels (z79, BARRIER-BROAD; PROVED rel. parameter-free Farey/Bézout and `(Sep)` block induction; Opus-reviewed, three passes, `notes/z79/IE1_BASE.md` §§4, 7–8, 10–13).**
  * *Statement.* Parameter-free `IE₁⁻` proves signed Bézout (Farey brackets, §4) and coprime splitting `(Sep)` (§8: for `(p, q) = 1`, `h = tb` with `(t, q) = (b, p) = (t, b) = 1`). Consequently: (i) in **every** `IE₁⁻` model, every nonzero prime ideal lies in a **unique maximal ideal** (every quotient by a nonzero principal ideal is a Gelfand ring, separated by CRT idempotents); (ii) the single IOpen-step 2–3 split block rules out **every** unital ring map `e : R → Λ` to a domain `Λ` with `0 ≠ ker e ⊆ 2R ∩ 3R` (strengthening `Z66_IE1.md` Thm G from `IE₁` to `IE₁⁻` without Wilmers) and a prime axis shared by 2 and 3, while `(Sep)` rules out replacing a shared BCM axis by any finite number of shared minimal prime axes; (iii) any pole-descent tower over `C[P]` leaves `P − 1` factor-closed; (iv) any discretely ordered `IOpen` domain containing a nonstandard PA subring `B` has an element `h ∈ B` with at least **continuum many (`2^{ℵ₀}`)** distinct minimal primes over `hR` (and over any BCM multiple `LR` with `h | L` under `(Sep)`+Bézout). Separately, for a prime element `p | h` (`h > 0`), prime-primary least testing `t | h ∧ pt ∤ h` in `IE₁⁻` is equivalent to topological isolation of `(p)` in `X_h`.
  * *Rules out:* unital domain-landing architectures with `0 ≠ ker e ⊆ 2R ∩ 3R`, finite-axis BCM repairs, and pole-descent constructions for `IE₁⁻ ⊬ ES`; countably-many-minimal-axes-per-fibre architectures under a PA subring. *Does NOT rule out:* zero-divisor landings with simultaneous translated splits (separate seeds in §§10–11 realize 2–3 `(Sep)` at `P = 1 + UV` and all prime-primary tests at `P − 1 = T! X` with cofinal-PA all-isogeny windows and `¬ES(P)`, shifting the lock to `P − 1 − T!`), nor `IE₁⁻ ⊢ ES` via extractions using global Bézout/`(Sep)` **and additional strength not present in the z80 model**.
  * *(z80, PROVED; `notes/z80/IE1_SPLIT.md` §§1–6,9–19.)* `IE₁⁻` proves `T=IOpen+Bézout+global (Sep)+IW₂`, yet `T ⊬ ES`. Model 1 lacks Lag; Model 2 has Lag, internal Dirichlet and primary isolation. **(z82, BARRIER-BROAD; `notes/z82/FAREY_IE1.md` §§7–11.)** A different power cut `T_F` has the z81 full supplied-unit PW package, full Farey/Thue and proper reduction for all positive definite integral binary forms, yet `¬ES(P)`; (z83) it is **not** an `IE₁⁻` model (next sub-item; screen 18). With true-arithmetic coefficients the older Model 2 is countable and normal, ¬ES(P), P≡1 (d) for every positive d in a nonstandard PA cut, least QNR 2 at P; Pell windows for nonsquares in the cofinal PA ring, all standard balanced norm and positive-rank elliptic windows, proper reduction at discriminant −4. Full Farey, variable-discriminant reduction, uniform prime short vectors, supplied-unit PW for arbitrary radicands, BCM, L(Div) and IE₁⁻ fail.
    **BARRIER-BROAD** (PROVED, §§1,16): IE₁⁻ forces arbitrarily long finite strings of consecutive new divisors of one factorial over each non-initial PA subring (hence arbitrarily many multiplicatively independent localisation units); a chain with elementary PA coefficient inclusions conserving all scalar factors and a persistent positive nonscalar below a scalar fails the test at the coefficient union. This does not rule out towers that split the limit coefficients.
    **BARRIER-SCOPED** (PROVED, §17): in the two geometric towers, for each `(x,y)≠(0,0)` some standard `n=n(x,y)≥1` satisfies `|x−√(P²−1)y|>P^{−n}`; full Farey, variable reduction and uniform prime short vectors fail. In IE₁⁻, **if ES fails**, some failure is divisibility-minimal (prime), not necessarily numerically least (§18). The true-arithmetic geometric towers have smaller bad primes below every positive nonscalar; only the absence of a numerical least failure is CONDITIONAL on ES in ℕ (§12).
  * *(z83, BARRIER-BROAD; PROVED; `notes/z83/IE1_DECIDER.md` §§1–3,6,10–12 (§§1–3, 6–10 twice independently Opus-audited), `notes/z83/BCM_TS_LDIV.md` §§1–2,7,10.)* **Vertical-fibre barrier.** `IE₁⁻` proves every digit lift `DL`: for each fixed degree and `h>0`, `X+bG(X)≡a (mod h)` has a solution `0≤X<h` unless `h` has a divisor `>1` coprime to `b` (unary-block parameter packing; Π is the case `b=2`, `G=X²`). Hence for `h>1` the quotient `R/hR` of an `IE₁⁻` model is henselian along its Jacobson radical (`IE1_DECIDER` §14). The z82 tower `T_F` fails Π at `H=2^L` (its fibre over a maximal ideal of `B'` above `H` is a characteristic-zero domain in whose fraction field `k(p)` is relatively algebraically closed, so `1+8p` is a nonsquare); `C` is its largest convex Π-subring. *Rules out as `IE₁⁻` models:* any tower admitting a field map killing a pure dyadic `h` with `p=image(P)` transcendental over a characteristic-zero `k` and relative algebraic part over `k(p)` trivial, finite-degree or contained in its solvable closure (`X+2X⁵` has group `S₅`). This excludes the indicated z81–z82 schedules. **Reduction.** `U ⊆ IE₁⁻ ⊆ IE₁` (`U` = closure of `IOpen` under the bounded-existential induction rule on theorems) have the same `∀E₁` consequences (known: Kaye 1990 via Jeřábek 2020 §5; direct proof in `IE1_DECIDER` §10) and ES is `∀E₁`; so `IE₁⁻ ⊢ ES ⟺ IE₁ ⊢ ES`, and an ES-countermodel need only satisfy the `∀E₁` theory `U`. BCM fails in every proper power cut of true arithmetic, which satisfies all true `∀E₁`. The displayed least-search, numerical leastness and least-QNR axioms are not of this form; their `∀E₁` consequences may still matter (`BCM_TS_LDIV` §10). *Does not rule out:* a model of `U` with `¬ES`; z84 settles the `U`/`IE₁⁻` status of `T_Π` and `T_mix` negatively (next sub-item).
  * *(z84, BARRIER-BROAD; PROVED; `notes/z84/IE1_ALGO.md` §§4,9; R1 Opus + independent `REVIEW_IE1_ALGO_OPUS2.md`, rel. z81–z83 constructions incl. `BCM_TS_LDIV` §§6.1,7.1,9 and anisotropy over rank-5 quadric fields.)* **Scalar four-square rigidity / rank-four LLL barrier.** In fixed rank and ambient dimension, existence of a Euclidean LLL-reduced basis is `∀E₁` and provable in `U`/`IE₁⁻` (§4). On a quaternion-line lattice at a cut scalar prime `l≡1 (4)`, `l>C`, the LLL short vector would have **squared** norm `∈{l,2l}` and cannot realize a new residue line when scalar four-square rigidity holds. Hence **`T_Π` and `T_mix` fail rank-four LLL independently of §8**; the new norm-seed `TS`-at-`P` cut fails it too, rel. also to §§2,8. None models `U` or `IE₁⁻`. In a signed Bézout power cut over the PA scalars `B` as in z81 §2, with integer division, LLL and scalar four-square rigidity force scalar residues at `l`, hence scalar base-`l` digits for *every* cut element (`BCM_TS_LDIV` §7.1). A nonscalar `U`-model of this shape must represent each such `l` (cofinally many) by four squares with **at least one nonscalar coordinate**. This does not exclude other architectures. Separately, **`IOpen+(Exp) ⊬ ES`** (PROVED rel. Kovalyov `arXiv:2611.32205` Thm 3.1 + `Z64_UNPROV.md` and the PA⁻ ES witness bound of z83 `IE1_DECIDER` §10; `notes/z84/LIT_SCOUT.md` §4, `IE1_ALGO` §11).

* **Unimodular lattices and the genus test (z109, BARRIER-BROAD; PROVED rel. z79 Bézout, z84 Gram LLL, van der Blij and the z108 ES decoder; `notes/z109/MODEL.md` §§2–6).** In every model of `U` each fixed-rank unimodular symmetric form is integrally congruent to an ordinary one, even if indefinite. Consequently, for positive `n,d,t,u`, odd `n,d`, `n+d=4tu`, `(d,t)=1` and `r²≡−t (d)`, the unit `−t` is nonsquare mod n; for `n≡1 (4)` so is `t` (exclusion K). An ES answer at an odd prime supplies a nonsquare in `U` (at `3 mod 4` use `−1`). **(z110, PROVED rel. `notes/z110/RISE.md` §§1–3)** At a prime `P≡1 (4)` it supplies these data with `d≤2P` (`(G)_b`). A `U`-model missing `(G)_b`, in particular one where each nonzero residue is a square or a negative square, would refute IE₁ provability of ES. Even the alternative with `−1` nonsquare is not ruled out: it gives a division quaternion algebra `(−1,P)` split at the chosen real closure (§3). No such model constructed. **(z111, PROVED rel. `notes/z111/ORDER.md` §§1–6.)** Uncut (G) at such a P is equivalent to a positive integral ternary Gram matrix of determinant P isotropic at 2, or a quaternion algebra definite at the chosen ordering and Azumaya off P. One can require `d≪P^{4/3}`, `u≪P^{1/3}`; a vector of nonzero norm `≤δP^{1/5}` in such a lattice, for sufficiently small absolute δ, gives `d≤2P`.
* **What the lattice tests miss (z111, PROVED rel. `notes/z111/GHOST.md` §§1–17, model 3, inputs there).** `IOpen` with Bézout, `(Sep)`, the coprime-cofactor digit lifts DL⁺ (§15) and Gram LLL in every fixed rank still permits an infinite prime congruent to 1 at all ordinary moduli with no (G) and no ES. This is **not** a `U`-model: the elliptic window fails and a rational mark remains. Do not combine it with the older PA power-cut packages.
* **Pell and field images (z111, BARRIER-BROAD; PROVED rel. `notes/z111/PELL.md` §§1–5).** In a nonstandard `U`-model the norm-one positive Pell group for 2 has no nonzero homomorphism to ℤ. Already in a nonstandard model of `IOpen`, the fixed window and the §1 filtered halving search preclude any unital ring map to ℚ or a finitely generated field of characteristic zero, even a noninjective map. An algebraic target F would require non-torsion elements in `F(√2)` of arbitrarily small absolute logarithmic Weil height. In particular a rational anchor fails independently of any exceptional p-adic marks.
* **Horizontal specialization (z111, PROVED rel. `notes/z111/AXIS.md` §§1–2 and `notes/z111/FIBRE.md` §§1–4, inputs there).** For every nonzero prime ideal J of a `U`-model R with `Frac(R/J)` regular over ℚ, reduction is injective on the positive norm-one Pell group of each fixed ordinary squarefree `d>1` and on the fraction-field points of each fixed ordinary abelian variety. The Pell result needs only characteristic zero and no new rational square roots. The generic-torus construction with a compatible regular identity branch therefore cannot give `U` (AXIS §3, conditional on the specified geometry).
* **Arithmetic forced in every `U`-model (z110, BARRIER-BROAD, PROVED rel. §0 inputs of `notes/z110/` notes cited here).** `BRAUER.md` §§1–10: `Br(R)=0` and one coherent external Jacobi expansion including the extra modulus law, not sign detection or induction with that expansion. `HOLZER.md` §§1–4: exact fixed-dimensional Minkowski boxes, oriented Legendre–Holzer from supplied roots and Cassels shortening from a zero. `UNITS.md` §§1–5: for each fixed ordinary number field the class group and units modulo fixed powers persist; the regular-prime FLT cases are extended to **every fixed ordinary exponent >2** by z111 `notes/z111/FREY.md` §§1–7 (PROVED rel. §0 inputs incl. strong Serre modularity, modular rank-zero finiteness and ordinary FLT or Mazur–Kenku, not variable exponent). The latter also gives `π₁(Spec R[1/h]) ≅ π₁(Spec ℤ[1/h])` by base change for ordinary `h>0`, and no new fraction-field points on a fixed rank-zero abelian variety over ℚ (finite Sha now rel. Lean-checked openai/math 386, unrefereed; z113 `notes/z113/LIT.md` §3 row 1). `ARTIN.md` §§1–4: at an infinite prime a single element of the ordinary absolute Galois group in the residue-field image realizes all ordinary ray tests at degree-one points. It generates that image on 2-group quotients given two unit squareclasses and a detected negative sign; embedding the ring class field suffices for `P=x²+ny²` at each fixed ordinary `n>4` even without those hypotheses. No priority claim.
* **Transverse Chabauty in `U` (z111, PROVED rel. `notes/z111/CHAB.md` §§1–4).** At a good p as there with injective localization of the p-power Selmer inverse limit, directions of nonzero points specializing to zero lie in the local Selmer tangent space. A smooth closed subvariety transverse in the sense of (1) has at most one fraction-field point per ordinary local candidate, even at positive rank (criterion, no specific instance claimed). **Rank one (z111, PROVED rel. `notes/z111/JETS.md` §§1–2, inputs there):** for a fixed smooth projective geometrically integral curve of genus ≥2 with a rational basepoint, rank-one Jacobian and finite p-primary Sha at a good p as there (z113: the Sha clause now holds rel. Lean-checked openai/math 386, and localization is injective in Mordell–Weil rank ≤1; the CHAB transversality hypothesis and, in higher rank, log independence remain; `notes/z113/LIT.md` §3 rows 2–4), no transversality is needed for external finiteness of the set of fraction-field points. Normalized jet minors give ≤3 per p-adic candidate. **Higher ranks (z111, PROVED rel. `notes/z111/SECANT.md` §§1–3).** For such a fixed curve of genus g with rational basepoint, replace rank one and finite p-primary Sha by injective p-power Selmer-limit localization with image dimension `r<g` at a good `p>(4g)^g` as there. Then divided differences and Ramsey give uniform external finiteness, not equality with the rational points. This requires more than the rank inequality alone.
* **All-squares test (z110, PROVED rel. `notes/z110/QUAD.md` §§2–20 and `FIBRES.md` §§1–6, inputs there).** For fixed ordinary `m≥3`, `0<n∣Φ_m(z), (n,m)=1 ⇒ n≡1 (m)` in `U`. At a hypothetical odd all-squares prime P both factors in an odd × dyadic split of `P−1` are infinite (rel. also Chang Cor. 11); each positive odd divisor of `P^m+1` for ordinary `m≥1` is 1 at every ordinary dyadic precision. Off 2P every connected finite étale cover with 2-power Galois closure has 2-divisible Picard group. In the pro-2 fundamental group off 2P the decomposition image at each other odd prime with two unit squareclasses and a detected negative sign lies in a conjugate of the dyadic image. PROVED under the same hypothesis (z110 `notes/z110/SECTION.md` §§1–6, rel. also Poitou–Tate and §0 inputs): for any finite ordinary prime set S containing 2, the pro-2 fundamental group off S and P is `Gal(ℚ_S(2)/ℚ) * ℤ₂` with all ordinary local images conjugate into the ordinary factor; §6 matches Pell specializations even at ordinary odd primes dividing the norm.
* **Further constraints at a hypothetical all-squares prime P of `U` (z111, PROVED rel. §0 inputs in `notes/z111/`).** `SIGN.md` §§1–5: for ordinary even `c≥2` and ordinary `s≥1` there are at least `2^{s+1}` unit squareclasses modulo `P−c^{2^s}`; if this modulus is prime and `c≥4`, its residue field has a free pro-2 Galois quotient on `s+1` generators. `TOWER.md` §§1–3: for the normalized Gaussian factor α of P and `t` primitive of odd norm prime to P, each positive divisor of `Re(αt^N)` is `±1 mod 2N` for each fixed power of two `N≥2`; in IE₁ the negative side gives pairwise coprime moduli with prime divisors `q₂=−1` (rel. also Wilmers). `LANDING.md` §§1–4: ordinary Selmer specializations on the indicated 2-covers, at most `256D` points of x-height `≤P^D` on the §2 twists for fixed positive integer D, and quartic exclusions still requiring finite E(ℚ) (Sha now rel. Lean-checked 386; z113 `notes/z113/LIT.md` §3 row 5). These are constraints, not a contradiction.
* **Ternary parity in `U` (z110, PROVED rel. `notes/z110/QUAD.md` §18).** Given one three-square representation at a prime `P≡1 (8)`, both even-coordinate types of QUAD §18 occur iff `−P` is square modulo some positive `d≡3 (4)` with `d²<P`. **Within-type approximation (z111, PROVED internally rel. `notes/z111/PARITY.md` §§1–10, including strong approximation and the §9 entropy argument).** Under the ordinary split-prime supply (12), in particular at all-squares, any supplied integral triple at such an infinite prime reaches every compatible fixed real cap and ordinary congruence patch of its type and odd position by conjugation of norm `≤P^ε` for each ordinary `ε>0`; §10 gives an ineffective finite-test version at ordinary primes. Limited literature comparison only (z113 `notes/z113/LIT.md` §6.1); outside dynamics review still owed, no priority claim. Four-square weak approximation uses left/right intertwiners (§§1–7). Neither supplies the other ternary type.
* **No intermediate test on unsupplied small factors (z109, BARRIER-BROAD; PROVED rel. `notes/z109/CLOCK.md` §§2–5, inputs §0).** Fix one z105 §25 box code reading only n. At infinite primes `p≡1 (24)` call an ordinary prime q good if every local minimum succeeds at every such p with `q|p+k`. In all discretely ordered rings, for `k=3`, infinitely many good `q≡2 (3)` already give unrestricted success on the branch. In `IOpen`, let `g_k` be the relative upper natural density of good primes among `q≡−1 (k)`. `limsup g_k=1` along primes `k≡3 (4)` suffices in `IOpen`. Existence of a code passing either test is equivalent to an IE₁ proof of the prime tail with **some ordinary fixed cutoff** (factor-or-ES form). Not a result for q supplied as input, for separate codes, or for ordinary p alone.

* **Bounded-exponent étale-Brauer blindness on open ES varieties (z77, BARRIER-BROAD; PROVED rel. absolute purity, local/global reciprocity, Chebotarev; Opus-reviewed `notes/z77/DISPROOF_KUMMER.md`).**
  * *Statement.* On `V ∈ {S_n°, X_n°, U_n°}` (`k = 4, 8`; squarefree kernel `s ≠ 1` for `k = 4`, `s ∉ {1, 2}` for `k = 8`),
    for outer-integral positive adeles `D` (integral on the original equation at every finite place, in the open everywhere,
    units almost everywhere) and every fixed `m, M ≥ 2`, a `q^{mM}` moving-denominator repair lifts to *some* rational twist
    `W` of the level-`m` coordinate cover — and of every finite ℚ-group torsor of geometric monodromy exponent dividing `m` —
    orthogonal to **all of `Br(W)[M]` upstairs** (including genuinely non-pullback transcendental classes such as `(x, y)`
    when `m` and `M` are both even). For the specified one-coordinate valuation jump `E` on the simultaneous coordinate cover
    and its indicated `X, U` images, passing is equivalent to `mM | E` (sharp). Full unbounded `Br` upstairs detects existence
    (`DISPROOF_DEEP.md` §3).
  * *Rules out:* any fixed-`(m, M)` bounded-exponent Brauer or étale-Brauer obstruction on `S_n°, X_n°, U_n°` as an
    explanation of `4545`, `8/131`, `8/241`, or odd non-square `R₈` zeros.
  * *Does NOT rule out:* unbounded-exponent classes (tautological existence) or obstructions on other deleted divisors.

## 4. What a proof would need — a five-minute screening checklist

Screen an idea against every line *before* investing in it. Each line names the barrier that killed earlier ideas of that
kind. **Scope (read this):** the barriers of §3 are theorems about *specified classes of arguments* (fixed menus, bounded
multiplicity, numerator-uniform steps, …) or Assessments about known methods; they are not necessary conditions for every
conceivable proof, and a proof need not take the form of a lower bound for (★). Treat a failed line as "this is the step
that must be new", not as a refutation — but then that step must be named and justified. Nothing proposed in this campaign
has passed all lines.

1. **It must fail at odd squares (T1/B5).** Name the step that is false at n = m². In practice the argument must use the
   quadratic character of p essentially (in every solution of 4/p with p ≡ 1 (4), every denominator prime to p has a prime
   factor ℓ with (ℓ/p) = −1; Lemma CT). Local/genus/spinor/Siegel–Weil steps are all true at m²; they cannot carry
   the argument. *(z58 precision.)* The older local/genus screens do not by themselves force a point. On the
   all-solution ES surface U_n, the BM set is nonempty for n ≥ 2 (BL). In contrast, on the displayed (★) surface and
   Type II threefold, for n ≥ 1, positive-integral BM nonemptiness detects exactly non-squareness (numerator 8:
   exclusion of □ ∪ 2□; `Z58_STRUCT.md` Thm A, `Z58_STRUCT2.md` Thm B). So BM itself does fail at squares on these
   models, but nonemptiness is not sufficient for a positive integral point (item 13). (Composite-n descent must be checked separately: a solution for m scales to one for m², so T1 does not bind arguments
   that produce mixed or scaled solutions.)
   *(z59.)* Two opposite calibrations. Half-integral weight: T1 is *stronger* than "no genus term" — for ternary-theta
   proxies it kills every Shimura component on squarefree 𝒞₁ except the Gauss-exceptional ones (`Z59_WALDS.md` Thm W1,
   §3 z59). Means: the fixed-Q leading residue-class coefficient of R is Jacobi-blind (`Z59_MSPLUS.md` Thm 1;
   R₈: same odd local factors, half the coefficient), so these leading means alone supply neither non-square
   discrimination nor pointwise positivity (Assessment); square-sensitive main terms (M_BM, §2.2), other density inputs
   or additional arithmetic steps are not excluded — name where the non-square input comes from. Kernel form of T1 in
   z59 coordinates: for the U_II T-system, every odd prime factor of Tm² + 1 lies in ker χ_{−T} (χ_{−T}(−1) = −1); for the
   ρ-system, with odd m, ρ ≡ 3 (4) and gcd(m, ρ) = 1, all prime factors of (m² + ρ)/4 lie in ker λ_ρ — non-coprime
   squares are excluded instead by `Z59_CONVO.md` Lemma 2.1 (e.g. m = ρ = 11: (121 + 11)/4 = 33 has λ₁₁(11) = 0); for
   (★), every admissible (d, k) has (−k/d) = −1 (`Z59_MSPF.md` Lemma 1.3).
   *(z60.)* **Signed T1.** A one-sided (minorant) proxy only gets g(m²) ≤ 0 from T1. For fixed-level theta-class proxies (finite
   real combinations of positive-lattice theta series plus cusp forms), in weight 3/2 with one or finitely many quadratic ψ
   and weight ≥ 5/2 with one ψ, signed T1 forces either eventual negativity at all 𝒞₁-primes, or the support-form structure,
   with only Gauss-exceptional components remaining on squarefree 𝒞₁ (`Z60_SIGNED.md` S1–S3, §3 z60). **(z117, PROVED rel. cited inputs, `notes/z117/CAT4.md` §§7, 13):** under signed T1, (a) fixed-level quadratic theta-class mixtures at one half-integral weight `k/2` (odd `k ≥ 5`) with `e = (E_ψ(1))_ψ ≠ 0` are eventually strictly negative on a further reduced progression inside `1 mod M` (`840 | M`) even with fixed cusp additions (the z60 `p ≡ 17 (24)` counterexample is off `𝔐` though in `𝒞₁(4)`; for `e = 0` the genus vanishes on the local unit-square class and pure half-integral cusp prime signs remain open) and (b) no fixed finite real-valued sum of genuine positive integral-weight holomorphic `Γ₁(N)` coefficient sequences is positive at **every** sufficiently large `p ≡ 1 (840)` (preserving `AUTOMORPH` B1's polynomial-weighted divisor sums); z133 `notes/z133/SIGNATURE.md` §§2–7 (PROVED rel. §0): at fixed half-integral weights ≥3/2 and levels even a finite choice of signed-T1 holomorphic signatures with nonzero Eisenstein vectors fails on common hard primes (§3). For a surviving cusp line, is the decoder prime-only, or how does it escape (4) on squarefree inputs? General polynomial-growth objects remain open. So for a signed proxy, name which of these
   classes it is in. Further T1 locations (z60, PROVED): for n ≡ 1 (4), the hits of the DYNAMICS orbit lie in the
   χ_n = −1 coset, which is empty iff n is a square (`Z60_DYNAMICS.md` Lemma 2); the RAYCLASS square-class field
   kills every level C with s | C for n = s·m² (`Z60_RAYCLASS.md` Cor 2.1); twisted T1 s ∤ uC, s ∤ BC (`Z60_MS105.md` Lemma 1);
   every witness of either López branch at p ≡ 1 (4) has a prime factor ℓ with (ℓ/p) = −1 (`Z60_LOPEZ.md`). Square-mimicking
   composites coprime to 105 (kernels ≤ 10⁵, pseudosquares, locally-square n) were *not* zeros above 29 210 401 in the tested inputs (§2 z60).
2. **It must fail for numerator 8 at 131 and 241** (i.e. it must not also prove 8/131, 8/241) (and 8/11, 8/17; numerator blindness (J)41, (J)86). If every step works
   for M/n with M ≡ 0 (4) uniformly and without a threshold, the argument proves false statements. Say where 4 enters
   (candidate: the χ-fibre S₄ of (J)32) or which threshold p₀(M) the argument needs.
   *(z57, `Z57_SYNTH.md` §2.1; cross-model reviewed.)* Concrete screen above 10¹⁰: the C-even half of (★) is exactly the
   c = 1 Type II line of 8/p (Lemma 2.1, PROVED; R = R_odd + R₈). CERTIFIED: R₈(p) = 0 at 1 270 primes p ≡ 1 (4) ≤ 10⁸ and
   at exactly 12 of the 21 668 737 primes p ≡ 1 (4) in [10¹⁰, 1.1·10¹⁰] ("exactly 12" rests on one audited exhaustive
   engine; all twelve zeros were re-verified by independent enumerators, also by the cross-review); four are in Mordell's
   classes (10 301 993 881, 10 529 331 121, 10 532 106 649, 10 868 474 401, each with R > 0), the largest zero is
   10 917 229 157. So "R₈(p) ≥ 1 for all primes p > 10¹⁰ in Mordell's classes" is false, and an argument for (MS) (§2.4)
   at threshold 10¹⁰ that remains valid on the C-even sub-line proves a false statement: it needs a step that fails for that
   sub-line, or a larger threshold for it. These zeros lie above the internal 10¹⁰ full-(★) census range and below
   Salez's 10¹⁷; they do not refute (MS). A zero of R₈ is a zero of one line of 8/p, not a failure of 8/p. Model
   (Assessment): ≈ 0.003 expected R₈ zeros above 10¹⁷ (crossover ≈ 10^{14.4}), so at the Salez threshold the screen reverts
   to the qualitative form above.
   *(z58, updated z75–z76 and z80.)* **Extended R₈ zero list.** `Z58_DISPROOF.md` found **20 840 951 041** (R = 24) and **23 296 553 281** (R = 36).
   (z75–z76, z80; `notes/z75/DISPROOF_PUSH2.md`, `notes/z76/DISPROOF_COMP.md`, `notes/z80/EXTREME.md` §§2,9) Twelve further CERTIFIED prime zeros across all classes give current in-𝔐 floor **6 955 940 568 721** (361 mod 840, R=42, all d odd; full 8/p passes; independent exhaustive shifted-factor and partition checks incl. Opus).
   Previous in-𝔐 floors include 1 590 284 203 561 (R=52), 1 511 088 831 001 and 1 218 367 081 201 (R=44), and 452 438 542 081 (R=30). No later prime zero on `1 mod 120120` below 10¹⁴ (single AP engine, replayed); no interval completeness over all classes.
   (MS⁺₁₀₅) CERTIFIED to **3·10¹¹** on all admissible nonsquares: z58 to 10¹⁰, two same-lab engines on (10¹⁰,3·10¹¹], cross-lab replay on (10¹¹,2·10¹¹] and a separately coded cross-lab verification on (2·10¹¹,3·10¹¹] (`notes/z75/DISPROOF_PUSH2.md`, `notes/z80/EXTREME.md` §§9,13). Separately in z75: Type A (`b = 1`) certified to **2·10¹¹** (no zero beyond 193, 2521, 66529); `U₇, U_II, N_II` certified on all
   odd non-squares to **2·10¹⁰** (and 105-multiples to 5·10¹⁰), with no new zeros. The original twelve-zero screen is
   `data/z58/screens/r8_zeros_1e10.txt`; the z58 zeros are in `Z58_DISPROOF.md` §4 and `data/z58/disproof/runA/` (files
   D1b, D1c, D2), independently verified in `data/z58/xreview/REVIEW_DISPROOF.md`.
   Distinguish two numerator-8 objects (`Z58_WILDCARD.md` Lemma 4.1, `Z58_STRUCT2.md`):
   * the c = 1 line R₈, which has the zeros above;
   * the full numerator-8 Type II family N^{(8)} (the d-even half of N_II). It has 22 odd prime zeros ≤ 10⁹ (last
     35 569) and 107 odd non-square composite zeros (last 1 239 315), but witnesses (c > 1) at the twelve screen R₈-zero primes in [10¹⁰, 1.1·10¹⁰]. CERTIFIED to
     10⁹.

   So an argument that also proves C-even positivity over a range containing a certified R₈ zero is refuted: it must
   distinguish that sub-line, or use a threshold excluding those zeros. The certified zeros now require P₈ ≥ 6 955 940 568 721
   (z80, `notes/z80/EXTREME.md` §2; previously 1 590 284 203 561 in z76, 1 511 088 831 001 in z75, 23 296 553 281 in z58) for a claim over p > P₈ in 𝔐; they do not refute
   eventual C-even positivity or an argument starting at 10¹⁷. For full numerator-8 Type II, the prime census requires
   P₈ ≥ 35 569 for p > P₈, but does not prove positivity beyond that cutoff.
   *(z59.)* Line-level numerator-8 data (CERTIFIED): the U_II-line at numerator 8, U_II⁽⁸⁾ = (c = 1) ∪ (a = 1) of 8/n, has 819 odd
   non-square zeros ≤ 10⁸, 61 of them prime (last 3 869 153), the last composite 93 398 595 (`Z59_CONV2.md` §0). The
   leading local mean of R₈ has the same odd local factors as R and exactly half the coefficient (`Z59_MSPLUS.md` Remark
   2.3, PROVED), so a step using only these leading means cannot separate them. Full d-even Type II has witnesses (all
   with c ≥ 2) at the 12 screen R₈-zero primes (`Z59_CONVO.md` §9). Among the 20 504 𝔐-primes ≤ 10⁷ with R > 0, C-even
   witnesses are absent at 186 (last 9 965 881), C-odd at 118 (last 9 744 001) and prime-d witnesses at 136 (last
   9 831 889); including the nine R-zeros: 195, 127, 145 (`Z59_MSPF.md` §4). So for a statement over p > P in 𝔐 this
   census requires P ≥ 9 744 001 (C-odd), P ≥ 9 831 889 (prime d), and P ≥ 9 965 881 for C-even (strengthened above to
   P₈ ≥ 6 955 940 568 721 in z80). None of these data refutes eventual positivity.
   *(z60.)* U⁽⁸⁾ ⊂ U₇ (`Z60_LOPEZ.md` Lemma 7(iv)): at f ≡ 7 (8) an argument for U₇ must use the targets r | f + 1 with
   v₂((f + 1)/8) < v₂(r) < 3, else it proves U⁽⁸⁾ (547 non-square zeros n ≡ 1 (4) ≤ 10⁸) — this binds the full CONJECTURE U₇ at its in-domain U⁽⁸⁾
   failures; the finite screen alone imposes no such requirement on (MS-U₇), which starts above 10¹⁷. For the López union at
   numerator 8 (S₈: 45 zero primes p ≡ 1 (4) ≤ 10⁸, last 3 869 153; 61 over all odd primes): at an S₈-zero prime included in
   a theorem's range, an S₄/P* witness must use g ≡ 3 (8) or a non-liftable U5 divisor (on B4 the shift divisor is odd)
   (`Z60_LOPEZT.md` §1, §3.4; p = 83449); an eventual claim may instead exclude these finite failures by its threshold. The
   R₈ control of `Z60_MS105.md` §2.6 covers the 106 admissible kernels s ≤ 1000 (6 086 436 506 inputs, not the expanded
   kernel-≤ 10⁵ domain); it leaves 281 inputs above 10¹⁰ with no C-even witness d ≤ 10⁸ (to 1.84·10¹⁹; not certified
   zeros), while R has no UNK above 10⁶ on this domain or its larger census. A transported C-even positivity claim is refuted
   only if its asserted range contains a certified R₈ zero. The examined orbit completion bounds (DYNAMICS) also fail for the
   C-even target; the per-C trace identity (TRACE) alone does not imply that an existential all-C argument transports to
   even C. Eventual C-even positivity remains open.
3. **It must not be numerator-uniform in its laws** — no k-uniform transport, square law or recombination law (all refuted
   on k/n models, (J)86, (J)88).
4. **It must break the tied modulus (B2, PARITY_AUDIT Remark 3.1).** Identify the modulus of the class condition. If it is
   fixed, find where the height dependence went (x ≡ y ≡ −1 mod 4C with C = (xy − 1)/4p); if it moves with the solution, say
   which theorem controls divisors of *one* integer in a moving class with error below a (log p)² main term. No such theorem
   is known. A fixed finite menu of slices fails infinitely often (CONDITIONAL on H, (I)8), as do fixed root sets and
   bounded windows (CONDITIONAL on Dickson, (J)106, (J)83).
   *(z60.)* Three new exact encodings put the tie in new clothes, not away: an ideal divisor of β_r = 1 + r√(−t₀n), in an
   order containing β_r, with norm ≡ −1 (mod 4C = t₀r²) for (★) at C = t₀s², r = 2s (`Z60_RAYCLASS.md` Lemma 1); the shell
   index c of the orbit: a shell hit requires 4 | c and d | cn + 1 with d ≡ −1 (mod c), d ≤ n − 1 and (cn + 1)/d ≤ n − 1
   (`Z60_DYNAMICS.md` Lemma 1′); positive split or repeated-root points (repeated roots only at even n) of the Hecke set
   ≡ −I (mod 4C) (`Z60_TRACE.md` Lemma 1). Fixed covers / witness menus fail
   again (`Z60_MS105T.md` Prop 3.1, `Z60_LOPEZT.md` Lemma 1.2; prior Z55_HCF); MS105T's missing input is a pointwise lower bound
   for divisors of n + k or 4Cn + 1 in progressions whose modulus grows with the shift (Assessment).
5. **p must stay fixed throughout (B6/T7).** List every averaged variable in every cited estimate. Averages over p, over the
   level/discriminant attached to p, over residues a, or over moduli q ≤ x^θ with n free do not by themselves reach one p;
   an averaged input is fine only if the step that recovers the prescribed p is identified.
6. **Scale (B3).** If it is "main term ≥ 2·error", compute the main term: power-size main terms with ≤ p^{o(1)}-to-one
   encodings are impossible for almost all p. The live regime is polylog main term with error below it at one integer.
   (R290 repair) Use the prime density 1/φ(m), not 1/m, when computing an expected count at a prime: for (★) this is
   3/(2π²) vs 1/8 times (log p)² (§2.2).
7. **One-sided only.** Any claimed two-sided asymptotic R(p) = M(p)(1 + o(1)), or |R − M| ≤ (log p)^{O(1)}, is false
   infinitely often (Linnik, `BM_CORRECTED_COUNT` Prop 3.1).
8. **Not congruence + factorisation shape (B1).** If the input is p mod M plus the factorisation shapes of fixed
   polynomials in p (even with size comparisons against p^θ), it fails at a square-mimicking point under H. You need a
   p-dependent growing family (E1) or non-quasi-polynomial primitives (E2) *and* control of their actual factorisations.
   If the proposed cover uses even a dense list of prescribed quadratic signs, where does it use **more** than the profile in B1? (z111, PROVED obstruction for the indicated local sets, `notes/z111/BLIND.md` §1.)
   For an induction, how does it escape the fixed tree with adversarial smaller-input witnesses (z126, `notes/z126/WILD3.md` §5) — a canonical choice outside z136 `notes/z136/HOLLOW.md` §§1–4 (see B1), stronger donor properties, unbounded search, another numerical input, or a reductio from failure at p? Finite branch tests alone do not supply new integers.
9. **Class, not parity.** If the forcing comes from reciprocity, Chebotarev, Rédei or higher residue symbols, it delivers
   only the quadratic layer of the divisor class (CLASS_FORCING Thm 2.1, TWO_POWER_LADDER Thms 3.1–3.2). ES needs the class:
   the BM-allowed half contains φ(4u)/2 residue classes mod 4u, and ES needs the single class −1 among them.
   *(z60.)* For prime n = p with p ∤ 4C, the indicator [N𝔞 ≡ −1 (mod 4C)] on all ideals coprime to the modulus and conductor
   can be class-determined in some order only if C ∈ {1, 2, 3, 6}, and even then not necessarily; the residue information is
   at most the real-character shadow GV_C, which holds at some level for every odd non-square, including all known zeros
   (`Z60_RAYCLASS.md` Props 3.1–3.2; e.g. at 64–90 levels C ≤ 300 at each (★)-zero prime). This does not exclude additional
   information on the particular divisor set of a fixed β. *(z81, PROVED, `notes/z81/S_U7_FORCE.md` §§4, 6:)* In arbitrary ordinary/narrow real or imaginary quadratic ring class composita of base rank `r`, the sharp abelian exponent ceiling is `2^r` (attained by cyclotomic subfields in real-only menus; for full `−1 mod 4C` detection the odd part of `C` must be a squarefree product of Fermat primes); Hilbert-only still gives `2` (`C | 6`), and one simultaneous inverting sign — including all mixed real/imaginary bases ramified at the same odd `p` (or imaginary-only menus) — still gives `4` (`C | 60`). The z60 mod-17 identification is now proved, and `p=341041` gives a `(★)`-internal `ℚ(ζ₅)` pair; these bounds concern information, not divisor occurrence. *(z117, PROVED rel. Linnik/BT/Mertens and cited `z111/STEER` §4 clean scales + `z84/BUDGET_MULTI` A [inherited inputs not re-audited], `notes/z117/CAT4.md` §9:)* for each fixed `J ≥ 1`, infinitely many primes `p ≡ 1 (840)` have first `J` forced offsets `q_i ≍_J log p` prime where `x_i = (p+q_i)/4` generates `G = (ℤ/q_i)^×` and attains `−1` in **every proper quotient** of `G` via `≥ H = exp(c log p/log log p)` actual divisors in a single log interval of width `1/H` (`Δ(x_i) ≥ H`; interval and divisors may depend on the quotient), yet even signed divisor ratios of `px_i` miss `−1` in `G` (fixed `J` forced windows only).
10. **No pooling of large primes across shifts** (privacy, SS8 Lemma 2.3): a collision across jp + 1 or p + 4d involves only
    primes ≤ the shift range, i.e. congruence data.
11. **No signed detour by reflection** ((J)52, (J)89 Lemma 4.1, Cor 4.2): signed Type I slices have the wrong Legendre
    symbol, so no |d|-preserving (or square-class-preserving) move reaches positive points; a class-changing transfer is a new
    B2 problem.
12. **No relaxation-then-transport without a transport theorem.** ES^□, ES^{(S)}, V_φ, capped ES^{(y,e)}, odd power rungs,
    and the CF-length relaxation (z86 `notes/z86/WILD.md` §§2–3) are theorems (or near-theorems) *because* they have fixed-modulus shots or
    density; the power ladder is flat ((J)108) and ES is a finite O(p²) search with moving moduli ((J)25). Say how
    certificates get back into the O(p²) box with cap 0. For the z84 `CAP_TO_ZERO` §1 two-exchange orbit (`c=1`, `p≡1 (4)`), test whether the minimum root is **1**, not whether the stopping coordinate is small. Its §§3–4 fixed-input rigidity and Dickson prefix tests do not exclude late or nonparametric supply (see §6).
13. **No BM/local-global shortcut.** There is no BM obstruction at any n ≥ 2, so BM supplies nothing to prove; "BM is the
    only obstruction on U_n" is literally ES(n) ((I)7). The BM main term is free pointwise ((J)103 Prop 2.2) — the problem
    is the class inside the coset.
    *(z58, `Z58_STRUCT.md` Thm A, `Z58_STRUCT2.md` Thm B; PROVED.)* The statement above concerns U_n. On the displayed
    (★) surface and full Type II threefold (positive real region, n ≥ 1), the positive-integral BM set is empty
    **iff n is a square** (numerator 8: n ∈ □ ∪ 2□). So BM re-derives T1 and nothing else. The listed known
    non-square zeros, on their respective models, are non-BM failures: the 14 (★) primes, the 285 composites, the R₈
    primes, and 4545 for Type II. A "BM-nonempty + primality ⟹ point" step is refuted at the listed parameters if it transfers verbatim to
    the fixed local classes of `Z58_STRUCT2.md` §5.2. This does not exclude additional hypotheses or eventual positivity
    above a larger threshold (§3, z58).
14. **Run it on the test primes.** (★) fails at 14 primes p ≡ 1 (4) ≤ 10¹⁰: 409, 577, 5569, 9601, 23929, 83449, 102001,
    329617, 712321, …, 8 813 281 (`BM_CORRECTED_COUNT.md` §3.2, `B1_LINE.md` §3.6); the b = 1 line fails at 193, 2521, 66529;
    at p = 3361 the only Type II solutions are 1/850 + 1/(3361·25) + 1/(3361·170) and 1/841 + 1/(3361·290) + 1/(3361·8410), all
    on non-split slices ((J)82; 3361 is conjecturally the only prime without a prime-modulus Type II certificate, PM-II,
    exhaustive to 10⁸); at p = 5101441 the a = 1 slice has a single solution. A mechanism claiming that one fixed line or
    grammar always succeeds must survive these (the board found an HJ grammar that traps at 193).
    *(z58, composite screen refined; CERTIFIED counts, EVIDENCE reading; `Z58_SUMMARY.md` §2.)*
    * Where the 285 (★) composite zeros ≤ 7 999 801 sit: 265 have a factor 3, 5 or 7, and 270 lie outside 𝔐.
    * Above 10⁸, every non-square composite zero ≤ 10¹⁰ is divisible by 3, 5 or 7 (`Z58_LOGIC.md`). The 486 non-square
      composite zeros n ≡ 1 (4) ≤ 10¹⁰ include 16 coprime to 1155, the last 17 401 609 (`Z58_TERNARY.md`).
    * In 𝔐, the composite zeros are 18 up to 10¹¹, the last 17 401 609 (`Z58_LADDER.md`, one engine).
    * Small factors are not the whole story: 897 961 = 443·2027 is a zero.

    So a primality-blind argument on 𝔐 needs threshold ≥ 17 401 609 (cf. (MS⁺), §2.4). An argument that also proves
    full Type II at composites must respect **4545** (`Z58_WILDCARD.md`; N_II(4545) = 0, the only odd non-square
    N_II-zero ≤ 10¹⁰), which is not explained by BM or local conditions. A threshold-free argument on the a = 1 line must
    survive 193, 2521, 66529, and one on c ≤ 2 must survive 102001 and 8 813 281 (`Z58_CONVF.md`, CERTIFIED to 10⁸).
    *(z59; CERTIFIED unless marked.)*
    * (MS⁺) on 𝔐: no non-square zero in (17 401 609, 10¹²] (`Z59_MSPLUS.md` §6, one engine). Thresholds for
      primality-free variants (z58 LOGIC census, ≤ 10¹⁰): all prime factors > y with y = 7 (i.e. gcd(n, 105) = 1, all
      classes) → 29 210 401; y = 47 → exact last zero 8 813 281 (19 zeros), and for every y ≥ 47 the cutoff 8 813 281 is
      certified sufficient (the actual last zero may be smaller); 11 ≤ y ≤ 43 → 17 401 609; 3 ≤ y < 7 → 7 479 950 569; no condition → 9 919 520 121 (3 | n).
    * Of the 285 composites: 214 in the groups 3 | n, 15 | n, 21 | n, 105 | n; 51 in 5 | n, 7 | n, 35 | n; 20 coprime to 105
      (15 in 𝔐, all squarefree). The composite zeros sit predominantly where the dead-moduli factor is lowest (EVIDENCE
      reading); dead moduli explain a correlation, not every zero.
    * The U_II-line ((★) ∪ a = 1) fails at only **105 and 4545** among odd non-squares ≤ 10¹⁰ (`Z59_CONV2.md`). An argument
      that proves U_II, or a = 1 rescue, at composites must respect 105 (full Type II holds there); a full Type II argument
      must respect 4545. A U_II theorem whose asserted domain includes the fourteen (★)-zero primes must rescue them via a = 1
      with 4 ∤ T (Prop 3.1); (MS-U), starting at 10¹⁷, need not include them.
    * 4545 also refutes "some prime factor escapes the quadratic kernel ⟹ solution" (`Z59_CONVO.md` §4).
    * Keep (★)- and 𝔊*-zeros apart: the 14 (★)-zero primes are among the 38 𝔊*-zeros; the other 24 have R > 0 (11 of
      the 20 in 𝔐). A 𝔊*-zero obstructs only the subfamily.
    *(z60; CERTIFIED unless marked.)*
    * A U₇ argument (§2 z60) whose domain includes composites must fail at the eight composites of Z₇ = {105, 1465, 3865, 4545,
      10305, 12145, 39361, 67425} (all ≡ 1 (8), divisible by 5 or 7); U₇ rescues all 14 (★)-zero primes only through A-line
      words with cd even; of the 285 (★)-composites exactly these 8 are U₇-zeros (cross-review count). U₇'s B- and A-target
      halves have respectively 14 and 12 zero primes p ≡ 1 (4), p ≤ 10⁸.
    * An all-prime positivity claim for the specific d = 1 family S₁ (positive iff II₁ hits) is refuted by its 160 zero primes p ≡ 1 (4), p ≤ 10⁷ (25 in 𝔐), 231 ≤ 10⁹ (26 in 𝔐), and **27 in 𝔐 ≤ 10¹¹**, largest **`11,119,687,681`** (z84 `notes/z84/GEOM_LATTICE.md` §§7,12; three-engine check for the 𝔐 census), although S₁ rescues all 14 (★)-zero primes; S₁ = 0 at the 𝔊*-zeros 37 and 1621 (`Z60_RAYCLASS.md`), and `II₁ ∪ I_q` has the single zero `3361` among all primes `p ≡ 1 (4) ≤ 10¹¹`. Eventual S₁ positivity on primes and other single-field methods remain open; any threshold on 𝔐 must satisfy `P ≥ 11,119,687,681`.
    * Bounded-witness-coordinate arguments: for every B infinitely many primes p ≡ 1 (4), gcd(p, 105) = 1 have every solution with
      uk, kC, uC > B (PROVED, `Z60_MS105T.md` Cor 3.4; one coordinate may stay small). The MS105T cover leaves 6275 of 164 736
      classes mod 1 441 440; all 2280 R-zeros in [1 441 440, 3·10⁷] of the
      MS105T zero list (squares included) lie in uncovered classes.
    * Spectral / orbit lower bounds must fail at the 14 global (★)-zero primes at every level 4C (or start above 8 813 281);
      they need not fail at the 24 𝔊*-zeros with R > 0 (e.g. 1621 has R = 4, R° = 2) (`Z60_TRACE.md` §5, `Z60_DYNAMICS.md` §0).
15. **Square classes mod 840 and near-squares.** The hardest primes are in the Mordell classes and at bounded p − m²; T1
    deforms there ((J)53, (J)55). Check the idea at p = m² + k with small k.
16. **Thin-family wins do not transfer.** Forced-budget windows (Sophie Germain, moving-gap cubic) prove 3·2^s + 1 etc.;
    at a general prime the side numbers are irreducible in ℚ[u, p] ((J)84), so an algebraic budget needs p = φ(u).
17. **Covering certificates must use large prime factors (B4; R290 repair).** If the plan is to cover the target coset −K_e
    from the prime factors of N_e(p), certificates built from the factors below e (plus one opaque cofactor) fail on a
    positive-density set of primes (`LONGSHOT_PIGEONHOLE.md` Thm 2.2); collisions/pigeonhole give only signed solutions. Say
    which theorem controls the residues of the large prime factors — that is the lottery (B2) again. *(z84, BARRIER-BROAD; PROVED, `notes/z84/BUDGET_MULTI.md` Thms C, E:)* On a positive lower relative density of primes `1 mod 840`, no forced window admits the universal `O((1+log k)^a)`-mark lift from a non-hitting seed if `η < 1/(1+a)`, even with all small axes and `η log₃ k + O(1)` arbitrarily selected large bases (log to base 3); in prime windows with `O(q^a)` marks the positive-density obstruction is `η + a < 1` for arbitrary letters and `η + 2a < 1` for distinct paid-quotient letters (density-one sufficiency among 𝔐-primes on/above each line in the stated ranges; rel. §3’s sieve inputs including Maynard I at the central slope, §6’s additive bounds for distinctness); particular residues and direct hits are not ruled out. *(z135 `notes/z135/MESHES.md` §§4–6, PROVED rel. §0.)* On selected soluble primes put `y=exp((log p)^κ)`, `0<κ<1/5`. Even all y-smooth tags `F|N` plus **one** unsplit cofactor cannot pay in MESHES (7) for any inverse shift Y or for X (`R<p`) with `R≤y F^B` (fixed B≥1) or y-smooth R. Also screen the **output**: no universal construction can require a single slot smooth through `exp((log p)^κ)` after stripping p, or only one distinct prime above that bound besides p in the whole triple, even for `0<κ<1/4` (z135 `notes/z135/EVERY.md` §§1–5, PROVED rel. §0; see §3 Prime realization).
18. **Logic / `IE₁` countermodels cannot be nonstandard external PIDs (z76–z77, `IE1_BREAK.md` §4, `IE1_NONPID.md` §4).** Any
    nonstandard model of `IE₁` (and, assuming ES in ℕ, any `IE₁⁻` ES countermodel) must have a nonstandard PA cut, hence
    nonzero dyadic kernel `J = ⋂ 2^n R` (with `J² = J` under Lagrange), excluding nonstandard external `IOpen` PIDs and
    rank-one orders; in any integrally closed signed `IOpen` proper end extension of a PA cut, simultaneous Pell windows for
    independent cut squareclasses are equivalent to `H(A*) = Γ⁰[G]` (`IE₁⁻` forces this for standard-prime systems, ruling
    out realizations inside upper algebras of finite rational unit rank modulo `Ē*`). *(z78, `notes/z78/IE1_UNITS.md`:)* that
    condition is necessary, not sufficient — ask of any proposed `IE₁⁻` countermodel: do relative norm-one heights fill every
    standard number-field order's weighted archimedean hyperplane, are there primitive points at polynomially spaced heights
    on each positive-rank standard short integral elliptic curve, and is every parameter-free bounded-existential window with
    true base and successor step already witnessed at the heights of the base stage? *(z79, `notes/z79/IE1_BASE.md` §§4, 7–8, 13:)*
    furthermore, every `IE₁⁻` model is Bézout with every nonzero prime ideal in a unique maximal ideal (Gelfand nonzero principal quotients),
    unital domain landings with `0 ≠ ker e ⊆ 2R ∩ 3R` and finite shared BCM axes are impossible, prime-primary extraction for `p | h` (`h > 0`) is isolation in `X_h`,
    and a nonstandard PA subring forces continuum-many minimal primes over some `hR` (`h ∈ B`). *(z80, `notes/z80/IE1_SPLIT.md` §§1,9–10,16–19; PROVED:)*
    Bézout + global `(Sep)` + `IW₂` + Lagrange + internal Dirichlet with least QNR 2 at `P` cannot be the whole proof (the §9 normal Model 2 has all of them and `¬ES(P)`). *(z81–z82, `notes/z81/FAREY_PROOF.md`, `notes/z82/FAREY_IE1.md`, `notes/z82/BCM_LDIV.md`; PROVED, `T_F` twice independently Opus-reviewed:)* Even supplying **all** supplied-unit Pell windows, passing consecutive-factorial tests at **every** non-initial PA subring, AND realizing **full Farey, `Th(n)` at every modulus, and proper Gauss reduction of every positive definite integral binary form** together with `IOpen + Bézout + global (Sep) + Lag + internal Dirichlet` does not suffice (`T_F ⊭ ES`, `FAREY_IE1` §§7–12; fails BCM by z81 §15, which is not an `IE₁⁻` refutation; full Farey/Thue/reduction no longer separate this relaxation from `IE₁⁻`). Distinct earlier `T*` reduces all forms of discriminant `−4D` at positive cut scalar `D=ds²` (`d` squarefree) iff `s∈C`, and at `D=kP` for positive cut scalar `k≤cP` for some `c∈C⁺` or with square-part root `s_k∈C` (`FAREY_IE1` §§3–4), while separate `T_g` has unary Boolean affine-divisibility minimization incl. fixed-level `(★)` (`BCM_LDIV` §1 fails least search at squarefree scalar `h`; the distinct §§6–7 squarefree-coded variant minimizes that test but fails at `h²`; z83: the smooth-product test fails even in `T_F`, `T_Π`, `T_mix`; full leastness after changing the product fibres is open). For BCM+least-successors, z78 fails plain divisor successors below every BCM bound at `P` (also in pointed elementary copies and convex subrings containing `P` if a bound exists); in an integer part, any proper end-initial `D⊂R` with an all-old multiple `H` and plain successors for `H²` forces coinitial residue-one unit scales and infinite rational unit rank modulo base scalars after localizing at `D∖{0},H` (`BCM_LDIV` §§2–3,8). *(z83–z84, `notes/z83/IE1_DECIDER.md`, `BCM_TS_LDIV.md`, `U_TRAP.md`, `notes/z84/IE1_ALGO.md`; OPUS2-audited:)* `T_F` is **not** an `IE₁⁻` model (fails `DL`), and **`T_Π`, `T_mix`, and the z84 norm-seed `TS`-at-`P` power cut all fail rank-four Euclidean LLL**, a `∀E₁` theorem of `U`/`IE₁⁻` (`IE1_ALGO` §§4,9): **screen any proposed `IE₁⁻` power-cut countermodel for scalar four-square rigidity** — in a signed z81 §2 Bézout power cut over PA scalars with integer division, one nonscalar element and scalar four-square rigidity already contradict LLL. A nonscalar `U`-model of this shape needs a four-square tuple outside `B⁴` at every cut scalar prime `ℓ>C`, `ℓ≡1 (4)`. Test variable metrics too (z101, PROVED rel. z84 §§4.1,9 and z83 `BCM_TS_LDIV` §7.1, `notes/z101/NONSCALAR.md` §7): at every such ℓ and every positive `r∈C` one needs a nonscalar tuple with `a²+b²+r(c²+d²)=jℓ`, `1≤j≤√(8r)`, `j∈C`. The old-model refutations are independent of the new seed’s §§2,8 interface audit. By Kaye's `∀E₁`-conservation, `IE₁⁻ ⊢ ES ⟺ IE₁ ⊢ ES ⟺ U ⊢ ES`: test a proposed countermodel **only** on `∀E₁` theorems of `IE₁` — Bézout/CRT, Farey/`Th(n)`/reduction, PW at supplied units, `DL`, fixed-rank Euclidean LLL, and whichever of global `Q₂,₃`, TS and the QR supplements `IE₁` proves (provability open). Separately, `IOpen+(Exp) ⊬ ES` (`LIT_SCOUT` §4, rel. Kovalyov `arXiv:2611.32205` Thm 3.1). Check `∀E₁` consequences, not just the failure of a displayed least-search axiom. A proof would yield a finite Herbrand menu successful under every valid witness choice (§6 and z83 digest). Guarded prime reduction in `IE₁⁻`: `BCM_LDIV` §4.
    *(z109, PROVED rel. the inputs in the two §3 entries, `notes/z109/MODEL.md` §§2–6 and `CLOCK.md` §§2–5)* Check fixed-rank unimodular forms and both nonsquare exclusions. *(z110, PROVED rel. §3, `notes/z110/{RISE,BRAUER,HOLZER,UNITS,ARTIN,QUAD,FIBRES,SECTION}.md`)* Test the whole `U` candidate against the fixed-rank and fixed-field principles, including ordinary ray tests. *(z111, PROVED rel. §3, `notes/z111/{PELL,AXIS,FIBRE,FREY,ORDER,PARITY,SIGN}.md`)* Even (Sep) + DL⁺ + Gram LLL over `IOpen` + Bézout do not suffice (`notes/z111/GHOST.md` §§1–17, model 3). Reject even a single rational mark on a nonstandard candidate or a regular horizontal prime collapsing a fixed Pell or abelian group; test finite étale descent off fixed ordinary primes and distinguish a short-vector genus exit from within-type approximation. Missing bounded genus data at a prime `1 (4)` suffices; impose the extra all-squares tower tests only for that stronger proposal. For an energy, distinguish success when a small divisor is supplied from success at **all** minima without supplying it; the latter can already be the prime-tail problem (§3).
19. **No fixed-`(m, M)` open-surface étale-Brauer obstruction (z77, `DISPROOF_KUMMER.md`).** On `S_n°, X_n°, U_n°`
    (`s ≠ 1` / `s ∉ {1, 2}`, outer-integral positive adeles), a `q^{mM}` repair lifts to some twist of every finite ℚ-group
    torsor of geometric monodromy exponent dividing `m` orthogonal to `Br(W)[M]` (`mM | E` sharp for the specified repair on
    the simultaneous coordinate cover).

**Anatomy (z80; PROVED implications for a hypothetical standard prime failure, `notes/z80/ES_JUGULAR.md` §11).** Such a p lies in 𝔐 (least QNR >7). For every integer `p/4<x≤3p/4`, `−1` is absent mod `4x−p` from the exponent box on primes dividing `px`, `|j_ℓ|≤v_ℓ(px)`; both ET divisor-ratio tests miss, although at some in-range Type II level for sufficiently large p the generated group contains `−1`. All sufficient slices, not necessarily all neutral words, are empty.
Lemma CT constrains witnesses, not empty sets; D/F concern selected soluble profiles, G almost all primes. In contrast the one-way descent at `p≡1 (8)` applies even without a word: a nonresidue x reaches the least nonresidue iff x is odd or `p+x` composite (§1); it supplies no reciprocal pair. The prime-only trap at 113,035,442,521 is soluble (§3). CERTIFIED finite test (§6): augmented 11-column matrix on 3,426 primes `p≡1 (840), p≤10⁷` has rank 11 over F₂ and F₃ (both ranks independently reproduced); no untested nonlinear sign/class-number law is ruled out.
PROVED (`notes/z80/JUGULAR_COVER.md` H–J): the classical single-block and minimum ternary square-block packets at `max(q,G)≤T` form a finite union of congruence classes. In each Mordell prime class their limiting miss density is `exp(−(log T)^{1+o(1)})`; at `T=exp(c₀√log N)` the prime miss count in `(N,2N]` is `O(N exp(−c₁√log N))`, not an optimality theorem.
PROVED (`notes/z80/BEYOND_34.md` §§13,16, rel. its audited supply bounds): for each fixed `A₀>0` and finite audited full-ES class family, one integer-CRT law gives mass `1/Q` to every class for all `Q≤N^{A₀}` and mass **at least** `exp(−C_{A₀}(log N)^{3/4})` to balanced avoiders. Its marginals and class descriptions alone cannot force a smaller void probability in all laws; this is not an interval or a count of ES counterexamples. Among integers ≤N the biased population has size `N^{1/2+o(1)}` for `|S|≥ηm`, fixed `0<η<1`, band `((log N)^A,2(log N)^A]`, fixed `A>2` in §13; biased failures have only the upper bound.

**Profile that passes all the screens** (Assessment, distilled from the above and both boards; not a theorem): a single-integer
statement at fixed p; uses the quadratic character of p (vanishes at squares); 4-specific or with an explicit threshold;
controls the *class* of a divisor of one integer in a modulus tied to the solution; one-sided, with error below a
(log p)² main term; not an average over any parameter attached to p. Board #2 (seats from three labs) was unanimous that
no single-prime lower-tail mechanism is known.

## 5. Best partial results and conditional results

*All internal; none externally refereed. "PROVED rel. X" assumes X; internal and unrefereed inputs are not external validation.*

**5.1 Unconditional, on average / almost all** (B6 applies to every item).
* E(N) ≪ N exp(−c(log N)^{3/4}) (INTERNALLY PROVED; `paper/es-threequarter-note`; *z58: the same bound was claimed earlier
  by Kandukoori–Ramesh–Kumar, §1 priority note, and must be cited*), shift-uniform in every interval of length H
  and in progressions n ≡ b (mod q) for q ≤ exp(c′(log(H/q))^{3/4}) or q with all prime factors large ((D)30; large smooth q
  open), uniform in the numerator m ((D)31); 3/4 sharp for the audited CRT architectures ((D)24, (D)27, (D)28).
  **Polynomial pullbacks (z80; PROVED rel. Paredes–Sasyk 1.3, TZ 1.4, Stark, Landau–Page and internal z79 TQ/AP2; `notes/z80/BEYOND_34.md` P/PP, §§1–4,14).** For fixed d≥1 and every nonconstant integral F of degree ≤d, ‖F‖∞≤exp(b_d(log H)^{1/4}), at most O_d(H exp(−c_d(log H)^{3/4})) arguments per H consecutive integers have F(j)>0 failing ES. Same exponent relatively among prime arguments if their population is ≥H/(log H)^C for fixed C>0, not relative to prime values; no effective onset. Both word tails off rational scalars times squares; z79's separate ramified-pencil and primorial-fibre clauses stand (`notes/z79/WILD_ES.md` §§5,7).
* **Local data in sorted ES triples (z129 RECORD, internal; `notes/z129/RELAY.md` §§2–7).** At almost all primes p, the least positive M coprime to p with a **missing locally liftable triple** of denominator residues mod M is `(log p)^{3/2+o(1)}`. At each prime ℓ dividing M require the specified residues to lift to nonzero ℓ-adic integers satisfying the reciprocal equation. Zero residues are allowed. The least missed height of admissible **exact valuations** away from p is `(log p)^{3+o(1)}`; the column maximum e must occur at least twice (exactly twice at 2), height the product of `ℓ^{max(1,e)}` over marked primes.
  Both scales hold for Type II alone and for all solutions. For fixed `0<α<3, 0<η<(3−α)/4`, in any H consecutive positive integers, off `O_{α,η}(H exp(−(log H)^{(3−α)/4−η}))` primes, Type II realizes **every** such request through `M≤(log H)^{α/2}` or height `≤(log H)^α` respectively, allowing different solutions per request. Absolute exceptions, not fixed-p strong approximation. PROVED rel. BV, BT, Mertens, divisor bounds; sharpness in prime probability also ET Thm 1.1, PNT and z128 SCARCITY §2. Ineffective. For all three z129 clauses: Opus audit scopes in each note's §0; final fixes not separately re-audited. Internal comparisons only; bounded literature screen, external priority undetermined.
  **Multiplicity (z129, `notes/z129/FILL.md` §§1–4).** Put `U=log H, V=log U, W=log V`. For fixed ε>0, A>0 and `M≤U^{3/2}/V^{2+ε}` every such residue triple has `≫_{ε,A} U³/(M² V³ W^C)` witnesses from a common family of Type II triples with no denominator shared, simultaneously off `O_{ε,A}(H/U^A)` primes per interval. Exact valuations through height `≤U³/V^{4+ε}` also covered. Conversely the least misses are `≪U^{3/2}V` and `≪U³V⁵` in prime probability on (H,2H]. PROVED rel. same supply and upper inputs, CRT moments and Hensel lifting, ineffective, Opus-reviewed.
  **Squarefree packing (z129 RECORD, `notes/z129/PACK.md` §§1–4).** At almost all primes p there are at least `(log p)^{3−o(1)}` Type II solutions with **all three denominators squarefree** and no prime shared **between** triples outside 2,p. For any fixed K all their other primes can be required to exceed `(log p)^K`. Even against **all** ES solutions, the minimum number of odd primes other than p meeting every triple is `(log p)^{3+o(1)}` in prime probability. PROVED rel. RELAY's analytic inputs incl. maximal BV, BT, Mertens, divisor bounds, CRT moments, PNT and ET Thm 1.1; the count alone is weaker than z79 LOWER_TAIL; ineffective, Opus-reviewed, no priority claim.
* **Actual additive windows (z80 `EXTREME.md` §§6–7,10; z81 `GAP_ES.md` §10; z82 `GAP11_JLL.md` §§1–8 & `BEYOND_34.md` §§2,6–8; independent second review of G/G′ and `GAP11_JLL` Thms 5–6).** PROVED: for fixed distinct positive `k_j≡3 (4)`, joint failure occurs at `O_K(X/log^{1+J/2}X)` primes `p≡1 (4)` in `(X,2X]`; `g=3` on relative density one in `1 mod 840`. **(z82, PROVED rel. unrefereed JLL v2 §§2–3,5–8 as specified, MV III reciprocal bound and z80 H, `GAP11_JLL` §§1–3.1):** for each fixed positive `k≡3 (4)` and each hard class `r mod 840`, the full-window failure count up to `X` is `∼c_{k,r}X/log^{3/2}X` (`c_{k,r}>0` explicit; for `k=3,7`, `c_{k,r}=A_k/192` with `A₃=2.2132…, A₇=2.2405…`; independently `≍_k X/log^{3/2}X` on 𝔐 rel. FHRSS preprint Thm 1.1(2), giving `g≥7` i.o.). **(z83, PROVED unconditionally, no JLL):** on `≍X/log²X` primes `p≡1 (840)` in `(X,2X]`, window `k=3` fails and `x₇` has at most four 7-inert prime factors with multiplicity, all `≥X^{211/3000}` (rel. BV, Pan; z83 `notes/z83/G11_OMEGA2.md` Thm E, superseding z82 `GAP11_JLL` Thm 5's `0.057`; cap four unchanged). **(z83, CONDITIONAL, `G11_OMEGA2` Thms F, G; `notes/z83/THIN_DISP.md` §8):** at most two such factors, all `≥X^{0.09}`, on `≍X/log²X` primes under the single signed mixed-root estimate `MR⁻(.578)` (implied by ordinary `D(θ)`, `θ>.578`; for the `.579` row alternatively the Type II mean square NZ-B), or all `≥X^{.154}` with primitive mass `≫X/log^{3/2}X`, hence `≫X/log³X` distinct primes, under G's signed primitive-weight lower estimate at `.18` (a W-type level strictly above `.18` suffices). **(z82, PROVED rel. BV, BT, Mertens, linear sieve, `BEYOND_34` G/G′; parallel `GAP11_JLL` §5 precursor):** for `L=log X, l=log L`, `#{p≤X : g(p)>K} ≪ X exp(−cW)` with `W=L^{min((2+α)/3,3/4)}` at `K=exp(L^α)` (`0<α<1` fixed; `3/4` at `exp(C L^{1/4})`), at `K=L^β`, `W=L^{1−β/(z log 3)}/l^{1/(2z)}`, `z=3e·3^{−1/β}`, for fixed `log 3/(1+log 3)<β<log 3` (`β=1`: `L^{1−1/(e log 3)}/l^{1/(2e)}`; z83 `notes/z83/BEYOND34_MOMENTS.md` I), and `W=L^{2/3}l^{1/6}`, `L^{2/3}l^{1/3}` for `β=log 3`, `β>log 3` (no prescribed-p bound). I improves only the intermediate log-log factor, not `β=1`; see §6 for the model comparison V. **(z127 RECORD, repository only)** At primes `p≡1 (4)`, `θ=1/(4√e)` (Euler's e), effectively `K_gen ≤ K_sub ≪_ε p^{θ+ε}`: the primes dividing `x=(p+k)/4` alone generate a subgroup of odd index at some such `k≡3 (4)`. PROVED rel. effective Burgess and Linnik, Mertens, BT, reciprocity and CRTWIND L4 (`notes/z127/LEAST.md` §§1–3). For sufficiently large p even **full unit generation** at some such k (PROVED, `notes/z127/BANK.md` §§1–6, additionally rel. PNT, primitive large sieve and Gallagher (G); ineffective here). No divisor-budget or `g(p)` bound. In terms of least nonresidue ℓ, PROVED effectively `K_gen ≪_ε ℓ^{1+(47/32)θ+ε}` (z128 RECORD, `notes/z128/REMAINDER.md` §§1–3 replaces z116 §19's 53/36; rel. effective Burgess and Linnik, Mertens, fixed-AP PNT, reciprocity, multiquadratic independence and CRTWIND L4/Dirichlet), `K_sub ≪_ε ℓ^{1+(3/2)θ+ε}` (z116 `notes/z116/REMDESC.md` §§20,21.5 rel. effective Burgess, fixed-AP PNT, PV, Weil, §20 also effective Linnik; sketch review; §19 compact launch and §21 packet trade separate). (PROVED rel. Lean-checked Dirichlet GRH: `K_sub ≪ log²p`, z82 `BEYOND_34` §9.4; not a bound on g). CONDITIONAL on ordinary prime AP level `D(0.9544)` (EH suffices, z83 `G11_OMEGA2` Thm C, no JLL) or thin-sequence `T₃⁻(0.455)` (Thm D, rel. z82 Thm 2 with unrefereed JLL inputs and z80 G): `≍ X/log²X` primes in `(X,2X]`, `p≡1 (840)`, have `g(p)=11`; unbounded finite g CONDITIONAL on Dickson. Separately (`notes/z81/SPECIFIC_CLASS.md` §§2,6–7; `notes/z82/BEYOND_34.md` §§3–4): for fixed `k` distinct primes `q_i≡3 (4)` in `[L,2L]`, the joint `−1` miss proportion on `X≤t<2X` is `L^{-k I_*+o_k(1)}` (`I_*=0.00415475…`, upper bound also relative to primes `4t+1`); the full band at `β=.635` has `O(X exp(−L^{.582}))` all-miss rows; CONDITIONAL on z81 `(M)` or z82 `(U)+(P)` (the latter includes a nonstandard phase hypothesis) gives `E(N) ≪ N exp(−c(log N)^{.751})`, on `(DR)` gives `N^{1−δ}`. CERTIFIED comparison: max g = 127 for 𝔐-primes ≤ 5·10¹², first at 3,153,419,441,929 (two censuses; first genus break at `k=27`, 4 budget misses).
* *(z50, `BREADTH_Z45.md` §15.)* ES₅ and U: E_ES₅(N) ≤ E_U(N) ≪ N exp(−c(log N)^{2/3}(log log N)^{−1/3}) over n ≡ 1 (4)
  (`EXSET_I3.md` §7.3), and #{p ≤ N : U(p) fails} ≪ N exp(−c(log N)^{2/3}) at primes (`EXSET_BEYOND_CRT.md` Thm 3.1;
  `EXSET_SIEVE_MASS.md` 3.5). INTERNALLY PROVED, Vaughan-type. **2/3 is sharp for the audited whole-avoider CRT
  architectures over U/ES₅ classes** (native, endpoint-pair, selector, coefficient-sum and CRT-admissible large-sieve
  evaluations, exactly-covered forcing families; not arbitrary prime-law majorants), and for native I3 classes, by the
  supply-law cap λ^{d/(d+1)} (up to log factors) with d = 2 (ES ratio classes: d = 3). Nothing beyond 3/4 (ES) or 2/3
  (U/ES₅/I3) is known, even conditionally on a standard hypothesis.
* Σ_{p≤N} f_I(p) ≪ N log²N (PROVED rel. Kuznetsov/Petersson, Weil, twisted Weil, Selberg 3/16, λ₁ > 1/4; (D)32b;
  *needs expert scrutiny*).
* **Sharp order for m/p** (z133, `notes/z133/UNIFORM.md` §§1–5, PROVED rel. §0). At primes in `(N/2,N]`, `L=log N`, the Type I sum is `≪NL²/m` for `4≤m≤L⁵`; representation density `≪L³/m` there and `≪m^−.35` for `m>L⁵`.
  HN v3’s internal (EFF) chain (incl. (B1)–(B5), TTL3) prices **errors**, not main terms, on the subset of levels `mdq²`. With Drappeau Prop. 4.7 and MN2–4 arithmetic this removes L′’s log-log loss; Opus-reviewed, unrefereed, inherited estimates not re-proved.
  With Thm U (rel. internal 3/4 theorem, BV, BT, Shiu, PNT; ineffective; §1 for earlier claims), density goes from ≤ε to ≥1−ε across constant multiples of `m^(1/3)` in L. No limiting profile or fixed-p lower bound.
  Independent of GLN. The (SEL_m) proof is separately CONDITIONAL on the pinned Selberg projection of `constantterm/gln` plus classical dictionary (`notes/z133/SEL.md` §§1–4; no local Lean replay or adoption).
* Moving windows (board #2 slate, (J)105; PROVED rel. Henriot's erratum, Siegel–Walfisz, Mertens): for 0 < α < 1/6, all but
  O(X/L^{4/3−2α−ε}) primes p ≡ 1 (8) in [X, 2X] have a Type II solution at *every* forced prime window q ≡ 3 (8) in
  [L^α, 2L^α] (L = log X). Witness-location information; says nothing about hard primes.
* Almost-all caps: **(z81–z82, `CAP_ZERO.md` Thm V, `SPECIFIC_CLASS.md` C1, `notes/z82/CAP_CONST.md` Thms H, C, L, U, UB, UP, J, `notes/z82/CAP_TO_ES.md` Thms D, E, K; independent second review of `CAP_CONST` H/U/UB/UP/Q/J; effectivity/priority unverified):** PROVED (rel. BV, BT, Shiu, Gallagher, Vaughan, internal unrefereed TQ/z79 transfer, `CAP_INTERPOLATION` §1 and KARY2/KARY3 comparison in `paper/sieve-limits-note.tex`): uniformly for integers `1≤E≤λ=log₂N` (`L=log N`), `#{2≤n≤N : e*(n)>E} ≪ N exp(−c L exp(−λ/(E+4))/log(2E+6))` (Thm U, sharp in the light single-band architecture UB and beating the ordinary prime-modulus large sieve UP in `log λ≤E=o(√λ)`); for every fixed integer `E≥1` this gives `≪_E N exp(−c_E L^{(E+3)/(E+4)})` exceptions (Thm H; `E=1` recovers z81's `4/5`, `E=2` gives `5/6`), which is **PROVED sharp** for polynomial-level whole-avoider single-`f` CRT majorants with selectors (Thm C, upgrading both the multiplier and KARY3-ceiling rows of `CAP_INTERPOLATION.md` §5; not a lower bound on actual failures). For root restricted to `1` or prime at `E=1`, V gives `≪ N exp(−c L^{3/4}(log L)^{1/4})`. For fixed integer `d₀≥1` in the separate **linked relaxation allowing odd exponents** (`den(z)=D_z` coprime to `2n`, `rad(D_z)|y`, `v_s(D_z)≤d₀` without parity restriction), the exact single-`f` CRT exponent is `(d₀+3)/(d₀+4)` (`5/6` for cubefree `d₀=2` vs `4/5` for square-root cap 1; `CAP_CONST` J & `CAP_TO_ES` K, unified; `CAP_TO_ES` E gives `4/5`, `(3/4,1/4)` for prime `r` at `d₀=1`, and `3/4` at a prescribed odd prime `s` for prime inputs; existing locally clearable carriers obey `D=O(n⁴)` for odd `n>1`, `D≤p⁴/44+O(p³)` for primes `1 (840)`, `CAP_TO_ES` D). At growing cap (`EXSET_LINNIK_CAPS.md` Thms 4.2, 4.5): `#{n ≤ X : e*(n) > ⌈(log log X)^{1+ε}⌉} ≪_ε X^{1−c_ε}` (primes and odd `n ≡ 1 (8)`; `CAP_CONST` Thm L proves `(log₂N)^{1+o(1)}` is sharp for the ordinary prime-modulus large-sieve expression), and `X^{1/A+o(1)}` at cap `(log X)^A/4` (`A > 1`); earlier `X^{2/A+o(1)}` and `(log X)^{⌈4/ε⌉}` at `p^ε` (`CAP_BOUNDED.md`). These concern cap relaxations only; cap 0 (ES) lacks the power-dense class supply that drives them.
* *(z53, superseded in z79/z80/z84: `notes/z84/NONCRT_POINTWISE.md` §§3–4,6–8, R1/R2 Opus + independent `REVIEW_NONCRT_POINTWISE_OPUS2.md`, superseding `notes/z80/R_BELOW_619.md` §§5.3–5.6's `238447111/317627388`.)*
  PROVED (z84, rel. internal unrefereed z80 §§3, 4–4.1 Haar lemma incl. Step 1, 5.1 BT strips, 5.2–5.3; Weil–Estermann, rational-function Weil, Mertens; Selberg upper sieve for the mean):
  `R(p) ≥ (C₂−ε)M₀(p)`, **`C₂ = 6/7 + log(15/14)/937500 ≈ 0.857143`** (each `d`-parity / `C`-parity `≥ (C₂/2−ε)M₀`; equivalently with `M_BM` by the separate almost-all comparison in `R_BELOW_619` §5) outside
  `O_ε(π(X)/log²X)` primes ≤X for fixed ε>0; dyadic limsup mean `R/M₀ ≤ 6/7 + 36 log(64/63) < 1.425` (Thm U). For fixed even v≥2 (`R_BELOW_619` §§4–5, rel. BV/BT, PNT/Mertens, z79 Haar/sieve) the f_I, f_II lower coefficients of log³p are b_v−ε and b_v+1/(14ζ(3)v³)−ε respectively, where b_v=log(3/2)/(3·21³ζ(3)v³), outside O_{v,ε}(π(X)/log^{3v/2}X) (superseding the z79 coefficients, which settled `Z53_PZ` §9.5 Conj. B).
  At individual cutoff 1/2 the central triangle `max(log a,log b,log d)/log p < 1/2` has normalized area 1/4; smooth-period Weil completion recovers `3/28` (`6/7`), marked-period differencing adds `log(15/14)/937500`, leaving normalized mass `<1/7`. At equal exponents all periods have exponent 2/3. Normal order in prime probability is CONDITIONAL on Bettin–Chandee–Radziwiłł Conj. 1 or the signed two-cell (H)(2/3) of `R_BELOW_619` §5.1, not ordinary level of distribution 2/3.
  At the limiting equilateral shape in chart O, Prop Q bounds the **recombined** two-cell nonzero-mode sum by `≪X^{7/6+o(1)}` for vanishing width/sieve losses (`≪_ε X^{7/6+ε}` for sufficiently small fixed losses). This is not a bound for the sum of absolute mode sizes or a saving on `X` (`NONCRT_POINTWISE` §7); the exceptional rate at `C₂−ε` is not upgraded. At smaller
  `c_A`, all three (`R ≫_A log²p`, `f_II ≫_A log³p`, Type I `f_I ≫_A log³p` rel. BV, BT; external Type I priority unverified)
  hold outside `O_A(π(X)/log^A X)` and relatively on shallow primorial fibres `p ≡ 1 (Q_σ)` (`0<σ<σ_A`, rel. `(G)` or
  rel. Lean-checked Dirichlet GRH; truncated bulk counts concentrate; also `exp(−c L^{3/4})` (`f_I, f_II`) and `exp(−c L^{2/3})` (`R`)
  primorial tails at smaller thresholds `L^{3/4}, L^{2/3}`, `0<σ<1/2` rel. Lean-checked Dirichlet GRH). Priority note: Akaka (Zenodo
  22754703, unrefereed, Lean claimed, `LITERATURE_2026.md` §2.4) earlier claims `R_II(p) ≥ c log³p` outside `O(N/log⁴N)` for
  strict Type II, not `R` or `f_I`. Historical `1/64` check (`scripts/z53_summary_rcheck.c`, `data/z53/summary/rcheck_1e7_1.6e8.txt`,
  EVIDENCE): in four dyadic windows `10⁷..1.6·10⁸`, primes `p ≡ 1 (4)` with `R(p) < log²p/64` number 16/302990, 10/581517,
  6/1117686, 7/2152350 (no `R = 0`). Average statement; says nothing about a prescribed `p` (B6).
* *(z55, `Z55_CROSSO.md`; cross-model reviewed.)* Theorem P (PROVED, unconditional, rel. Bombieri–Vinogradov,
  Brun–Titchmarsh, Mertens):
  * Hypotheses: exponents 0 < α₀ < α₁ < β < γ with θ := α₁ + γ < 1/2, e.g. the Thm-U-admissible window
    (0.075, 0.1, 0.29, 0.39).
  * Conclusion: a proportion ≥ 2μ(1 − 2θ)/(2(1 − 2θ) + 32μ) − o(1) of the primes p ≡ 1 (4) in every dyadic
    (x/2, x], x ≥ x₀, have R_𝔉(p) ≥ 2, where μ = ¼·log(α₁/α₀)·log(γ/β). The example window gives ≈ 0.00118.
  * Theorem A (CONDITIONAL on HV): for the same fixed exponent windows and every 0 < ε < 1, all but o(x/log x) primes
    p ≡ 1 (4) in (x/2, x] satisfy R_𝔉(p) ≥ (1 − ε)M̃_x(p) ≫ log²p. Dyadic summation gives R_𝔉(p) ≫ log²p for all but
    o(π(x)) primes p ≡ 1 (4), p ≤ x. HV says
    V₈(x) = o(log³x), where V₈ is an explicit prime-free pair sum, the Haar variance of the family. The reduction is
    PROVED by the dual large sieve.
  * Theorem A′ (CONDITIONAL on HW: W_z(x) = o(log³x/(log log x)⁴), where W_z is the nonnegative pair sum at
    z = (log x)²): almost all p ≡ 1 (4) have
    R_𝔉(p) ≫ log²p/(log log p)².
  * HV and HW are open. EVIDENCE for HV exists only in fixed non-exponent windows.
  * Not pointwise (B6). Compare the certified zeros in §7 item 3.
* *(z55, `Z55_TDO.md`, `Z55_TDF.md`; PROVED; cross-model reviewed; upper bound only.)*
  * TD in mean square: Σ_{N₀<n≤N₀+N}|T_n(h)|² ≤ C(N + 16U⁴)hU(1 + log 4U²) (TDO Thm M). TDF Thm LS gives the bound
    (N + 16U⁴)(2700h⁴U + 32U log 2U). The variables are integers: U ≥ 5, h ≥ 1, N₀ ≥ 0, N ≥ 1 for TDO; U ≥ 2, h ≥ 1,
    N ≥ 1 and any signed starting integer for TDF.
  * TDO Thm A: fix 0 < η < 1/8 and 0 < c₁ ≤ c₂. For X ≥ X₀(η, c₁, c₂), all but ≪_{η,c₁,c₂} X^{1−η/4} primes
    p ∈ (X, 2X] satisfy |T_{p,U}(h)| ≤ 2U^{1−η} for every integer U in their fourth-root range and every
    1 ≤ h ≤ U^η.
  * TDF Cor 2.4: for 0 < η < 1/7 and each fixed U, TD(η) with C₀ = 1 holds at all but ≪ U^{3+7η}log U of the primes
    in that U's fourth-root range. No exceptional set uniform in U is claimed there.
  * Primality is not used. There is no new consequence for the (★) block, whose almost-all bound already follows from
    a first moment (TDO Remark 4.3).
* *(z55, `Z55_TDCAL.md` Prop A, Cor A′; PROVED; cross-model reviewed; upper bound only.)* For integers X ≥ 0, Y ≥ 1,
  U ≥ 2; the exceptional-set conclusions assume fixed 0 < η < 1 and ε > 0.
  Σ_{X<n≤X+Y}N₂(n, U) ≤ Σ_{X+2U<M≤X+Y+4U}τ(M)².
  * For X ≍ U⁴, at most O_ε(U^{η+ε}) integers in any window of U consecutive integers have N₂(n, U) > U^{1−η}.
  * #{p ≤ X : N₂(p, U_p) > U_p^{1−η}} ≪ X^{(3+η)/4+ε}, with U_p = ⌊p^{1/4}⌋.
  * So R2's conclusion holds on average with no TD-type input. Averaged TD itself is not addressed.
* *(z56, improved z75.)* **Shift-uniform 2/3 lower tail on both C-parities of (★) and on U₇** (`notes/z75/ANALYTIC_PUSH2.md`,
  PROVED rel. Bombieri–Vinogradov, Brun–Titchmarsh, Mertens; Opus-reviewed): in every interval (M, M+H], all but
  O(H exp(−c(log H)^{2/3})) primes have ≥ δ(log H)^{2/3} ordered witnesses on R_odd and R₈ separately (and for U₇ outside
  U⁽⁸⁾ targets; unspecified c, ineffective onset; supersedes `Z56_FAMTRY.md` Thm A's exponent 1/2 for R(p) = 0 and
  `Z68_U7O.md` Thm A for U₇; average statement, B6). All-integer form holds with (log H)^{2/3}/(log log H)^{1/3}.
* *(z57, `Z57_BFO.md` Thm W; PROVED; cross-model reviewed CORRECT.)* #{p ≤ x prime, p ≡ 1 (4) : R_𝔊*(p) = 0}
  ≪_A x/(log x)^A for every A, for the Theorem V family 𝔊*; details and scope in §7 item 3. Average statement (B6).

**5.2 Unconditional, pointwise — for relaxations or thin families, not ES.**
* The BM main term: M_BM(p) ≥ (3/(16π²) − o(1))(log p)² (Burgess) for every large prime; five-slice analogue
  ≥ (45/(32π²) − o(1))L² ((J)100, (J)105). Main terms only.
  *(z56, `Z56_FAMDESIGN.md` Thm V; PROVED rel. Burgess and Heath-Brown's quadratic large sieve; cross-model reviewed
  CORRECT.)* The genus main term: M_gen(p) ≥ (5/(4π²) − o(1))log²p = (5/6 − o(1))M₀(p) for every large prime p ≡ 1 (4)
  (29/(30π²) ≈ 0.0979 with Burgess only, effective p₀), M₀ = (3/(2π²) + o(1))log²p the expected (★) count. Main term
  only; see §7 item 3.
  *(z57, `Z57_BFII.md`; internal hostile review + cross-model review ACCEPT-WITH-FIXES, Theorem G and Appendix A
  CORRECT; `Z57_SUMMARY.md` §4.)* **Full Type II: f_II(p) ≥ 1 for all large p NOT proved.** With
  N_II(n) := #{(a, b, c, d) ∈ ℕ⁴ : 4abcd = a + b + nc} (ET (2.15), no gcd condition):
  * Exact forms (PROVED): for a prime p, N_II(p) ≥ 1 ⟺ f_II(p) ≥ 1 (Lemma 1.0; for composite n the ET correspondence needs
    gcd(abd, n) = 1). Target-set form (Lemma 1.1(d)): N_II(n) = Σ_{f ≡ 3 (4)} #{(a, c) : ac | m_f, a·c⁻¹ ≡ −n (mod f)},
    m_f = (f + 1)/4; every two-parameter slice is one integer's divisor problem (n + 4a²d, cn + a, 4c²dn + 1).
  * **Theorem G (PROVED, Burgess + Pólya–Vinogradov only; effective, p₀ not computed).** The genus main term G(p) of the
    Type II sub-family with witness f = 4acd − 1 < p satisfies G(p) ≥ 10⁻¹⁰(log p)³ for every sufficiently large prime
    p ≡ 1 (4), already on the box of odd squarefree coprime a, c with p^{0.004} < a ≤ p^{0.006}, p^{0.080} < c ≤ p^{0.085},
    p^{0.90} < f ≤ p^{0.99}. Genus part only: nothing about N_II(p), no upper bound for G; the comparison with a c = 1
    genus mean ≍ log²p is heuristic. The order-≥3 remainder (B2) is untouched.
  * CERTIFIED: N_II(n) = 0 for odd n ≤ 10⁷ exactly at the odd squares and at n = 4545; every odd prime ≤ 10⁷ has
    N_II ≥ 1; every prime p ≡ 1 (4) below 10⁹ and in [10¹², 10¹² + 10⁸) has a Type II witness f ≤ 3263 (largest least
    witness at p = 605 531 161); the cross-review reran these with the inspected code, not a new independent engine.
    EVIDENCE (primes p ≡ 1 (4)): mean N_II ≈ 0.076 log³p; c ≥ 2 carries 86 % of solutions on [10⁶, 10⁷) and rescues all
    14 (★)-zero primes p ≡ 1 (4) ≤ 10⁷.
  * Assessment: c is not a free variable at fixed p in these representations; it buys a log p in the genus main term and,
    empirically, a constant factor in relative fluctuation — not a proved impossibility of other uses of c.
* The BM layer is pointwise free: for odd n, some t ≡ 0 (4), t ≤ 4ℓ(n), has M_t^lev(n) > 0 iff n is not a square ((J)103).
  *(z52.)* So is the genus layer: every non-square n ≡ 1 (4) has a level t = 4r at which no odd real character mod t
  obstructs (GT1, PROVED rel. Dirichlet; Linnik-size t; `Z52_BANKED.md` §1(b)). Only the class of the divisor remains.
* **Self-generated mute set / pointwise cap e*(n)** (`CAP_POINTWISE.md`, `CAP_DOWN.md`; **record improved z75**, Opus-reviewed
  `notes/z75/ANALYTIC_BREAK.md`): for every integer n > 1, R = rad(n), **e*(n) ≤ exp(C√(log R · log log(3R)))** unconditionally
  with an effective absolute C (PROVED rel. Gallagher, Linnik, Minkowski II; supersedes effective rad(n)^5, (p−5)/8 and
  ineffective n₀^{1/4+ε}), via planted carriers, disjoint-alphabet Gallagher and quotient-index correction; also explicit
  **4e*(p) + 3 ≤ √(4p/3)** at primes p ≡ 1 (8) (Gauss reduction/genus theory).
  **(z128 RECORD, repository comparison; `notes/z128/SMALL.md` §§2–6,8–9)** PROVED `log(1+e*(n)) ≪ log U · log₂U` for **all** n as `R=rad(n)→∞`, `U=log R`; for primes `p≡1 (8)` also at `U=log ℓ` as the least nonresidue ℓ grows, with `log(4x−p) ≪ U^51` there (not shown <p; a signed divisor ratio pays −1 at the new prime pivot but only the negative signs are guaranteed on the other components). Rel. Gallagher (G) with Landau–Page, Linnik, BV, linear sieve, Mertens, PNT incl. nonreal characters, reciprocity, Mordell, Dirichlet and z81 P (see §0). Rel. Lean-checked Dirichlet GRH (unrefereed; LLS), all n also at `U=log₂R`. Seven Opus audits; no effectivity or priority claim. Unrestricted root support, not bounded cap. **With root 1 or a prime power** retain `log(1+e) ≪ (log U)^C` at `U=log R`, or `U=log₂R` rel. Lean-checked Dirichlet GRH (unrefereed): z85 `notes/z85/CAP.md` A (`log s ≪ U` for the one root prime s), PROVED rel. Gallagher (G), Heath-Brown identity, primitive large sieve, rational-function Weil, PNT, z80 TZ/Stark and z81/z84 packets. Opus review and second audit of §§1–3. **Shift/support trades**, primes `p≡1 (8)`; PROVED, Opus-reviewed, no effective onset or priority claimed. Put `θ=1/(4√e)` (Euler's e), `k=4x−p`. For any sufficiently large prime Q with `(Q/p)=−1`, take `log(1+cap) ≪ (log log Q)^C`, `k,rad r ≤ Q^{O(1)}`, `rad r=Qb` or `Qbc` (b,c primes); k may exceed 2p (z120 `notes/z120/SYNTHETIC.md` P, rel. z85 Lemma S and inputs, Linnik, primitive large sieve, PNT, reciprocity; `data/z120/xreview/REVIEW_SYNTHETIC_OPUS.md`). Projecting away small conductors saves a power on the synchronized supply, not the final exponent cost (z85 §§1–3). For sufficiently large p, without GRH `0<k≤p^{θ+ε}` and `log(1+cap) ≪_ε (log log p)^C` simultaneously (z127 `notes/z127/LEAST.md` §§5–8, rel. Burgess, Mertens, BT, reciprocity, fixed-AP PNT, z85 S and §4, z120 P and z81 P). **(z128 `notes/z128/OVERFLOW.md` §§1–6,8)** At that short k scale, for each ε>0, at most N root primes all `≤(log p)^C` with `log(1+cap) ≤ (2θ+ε) log p/N + O((log log p)^C)` uniformly for `N≥N₀` (subpower cap when N grows, not asserted for fixed N); separately a power of a single prime nonresidue `q≤p^{θ(1+γ/8)}` at `k≤p^{(4−γ)θ}` with `log(1+cap) ≪ (log log p)^C` (absolute `C,N₀,γ>0`; rel. z85 D, §3 and §4 estimates, Burgess, Mertens, BT, reciprocity and z81 P; §8 via z85 S and large sieve). No cap-only gain. Relative to Lean-checked Dirichlet GRH (unrefereed) at hard primes `notes/z85/CAP.md` B already gives a polylogarithmic shift with `log(1+cap) ≪ (log₃p)^C` (bounded ℓ via z81 P).
  Separately (`CAP_TO_ZERO` §6), effectively for each fixed `A>0`, one can require both `m≪_A q(log q)^38` and `cap≪_A q/(log q)^A` (rel. Lean-checked Dirichlet GRH, LLS and PNT; alternative trade in §6). CONDITIONAL on **Chowla's least-prime conjecture alone** `log(1 + e) ≪_C (log U)^C` for **each** `C>2` at `U = log R`, and on **Chowla** (with Lean-checked Dirichlet GRH) at `U = log₂R` (stronger quantitative `p(a,q) ≪ q log^J(2q)` gives `O_J((log U log₂U)²)` at these scales, `CAP_CONST` Thm Q) — **all z80–z82 rates with prime-power root or root 1** (`CAP_ZERO` Thm I, inverse packet choosing the overflow prime first, no imposed height limit). CONDITIONAL on HC (also using Lean-checked Dirichlet GRH; `CAP_ZERO` §6): prime-root cap 1 at all large primes `p≡1 (8)` and `e*(n) = O(1)` for all `n` (HC nonstandard/unproved; `CAP_CONST` §§4,8 rewrite HC as `jv=p+k, b|p²−pk+k², b+j=2kd, s=2dv−1` with `j=1` empty and fixed-`p` cubic carrier height `≪p⁶`). PROVED for QB's synchronized squarefree subset products (`r−1|L`) at the `notes/z80/BEYOND_34.md` §11 group size: at most `2^{τ(L)}` classes, so full support forces `log L ≫ log U·log₂U` (and `CAP_CONST` Thms P, PM prove small- and medium-prime partial-order donor sparsity below the entropy root `K H₂(α)=1` at the CTS primorial budget); not a lower bound on e*. (z128, Assessment, `notes/z128/SMALL.md` §7) The new full-fibre construction attains this order for log synchronization cost, not a bound from below for the cap. For §15's prescribed large-slot menus with `L≤U^C` and z81 `CAP_ZERO` Thm T's support/height ceilings, even arbitrary cofactor factorizations and small deterministic slots cannot uniformly pay unbounded mean exponents on large support primes on thin profiles (a single positive carrier obeys H, and prescribing `s` in H can force cap `≫ log₂s`). Bounded cap unconditionally is open.
  Priority unverified. ES ⟺ e* = 0;
  at a fixed window, the δ_p = 0 branch of cap 0 is the B2 event (`CAP_DOWN.md`).
* Provable T1-bearing cousins: ES^{(S)} (|S| ≥ 4, unconditional), ES^□ (elementary), V_φ (rel. Lenstra and Lean-checked Dedekind ERH, z99 `notes/z99/LIT_UPDATE.md` §1; unconditional with a
  power-saving exceptional set), ES_(k) for every k and every n ≥ 2 ((J)108 Cor 2.5; the even-k construction itself works at odd non-squares and
  extends by scaling), M^□ for all M ≡ 0 (4) ((J)41) — see B-fin for why they don't
  transfer.
* Thin families: all **`(4^m − 1)·2^s + 1` for `1 ≤ m ≤ 30`** (`3`, `15`, `63` Lean 4 verified, `Proth3.lean`,
  `Proth15.lean`, `ProthCore.lean`; `255, 1023, 4095` computer-assisted in z77 `notes/z77/PROOF_S_WILD.md`; m = 7–10 in z78
  `notes/z78/PROTH_ALLM.md` §3; m = 11–12 in z79 `notes/z79/PROTH_ALLM.md` §4; m = 13–30 in z80 `notes/z80/PROTH_CORE.md` §§2, 9;
  PROVED (`PROTH_CORE.md` §§6,10): for every `m≥11, m≡11 mod τ` of §6, ES holds off `P₉|s`, `P₉=497,943,285,840`. On a selected infinite subset good words have relative density one even inside `P₉|s`. For each ε>0 one may select infinitely many such m for which the `gcd(2m+1,s−1)>1` test alone covers relative density >1−ε there. For `m>11` on the progression the zero class is not contained in the unshifted stripped cyclotomic domain.
  CERTIFIED ambient indices 1,2,6 (`3∤h, 3∥h, 9|h`) for odd `3≤h≤399` by prime-power/HNF checks (independent full logs on 70/75 odd h≤151); conjectural in general (`PROTH_CORE.md` §§1,4–5). PROVED good-word cores and progression-relative density one for `2≤m≤200`, `m=365,1094`, and odd `h≥5` with `3∤h` and equal nonzero `v₂(ord_p 2)` for primes `p|h` (`notes/z80/PROTH_CORE.md` §§1,8); also `h=4^i+1`, `2^{12t+6}+13`, z79 qualifying `v₃(h)=j≥1` classes (full for qualifying `3∥h`; restricted to `3^j|s` or `3∤s` for j>1) and
  odd-order `h = 7^{4t+2}` / 8-prime (`h ≡ −1 (5)`) classes, `notes/z78/PROTH_ALLM.md`, `notes/z79/PROTH_ALLM.md`, `z78/WILD_ES.md` §1), `7·4^s + 9`, `4^s + k` for `k ∈ {9, 33, 57, 81, 105, 129, 153, 177, 201, 225, 249, 273, 297}`
  (z75 `THIN_CYCLO.md`, computer-assisted), plus infinitely many non-ET-coverable `15·b^s + 1` (`b ≡ 2 mod L`) and
  fixed-base-2 `c_J·2^s + d_J` (`PROOF_S_WILD.md` §3).
  **(z85, PROVED, `notes/z85/CROSS.md` A–B)** For `N=(4^m−1)2^s+1`, `m=2+15t` works unless `s>0, 30|s, v₂(s)>v₂(t)` (`v₂(0)=∞`); in particular `m=2+15st` works for all `s,t≥0`. Conversely, at `s₀=4,6,8,9,10,12,14,16,18` every `m≥1` works at all `s≥s₀` with `lcm(2H,2^{v₂(m)+2}) | s−s₀` for H in B's table (computer-assisted). No all-s conclusion for infinitely many fixed m.
  **(z85, PROVED, `notes/z85/FACTORS.md` A–B)** ES on `m²−11`, `m≥4` (Lean `ESBelowEleven.belowEleven`); adjacent windows `m−3,m+1` in the Mordell-prime case. More generally `m²−a²−2` for `a≡3 (8), m>0, m≡2 (4), a²+1 | m`, a finite menu in m per fixed a.
* Function fields: one mute place makes the ES variant over F_q[T] a theorem at every P, unconditionally and effectively
  (Bilharz/Weil; (J)30) — even where ES_q itself has no finite covering. ES over F_q[T] is a theorem in several
  small-characteristic cases ((J)4).
* *(z56, `LEAN_Z56.md`; Lean 4 + mathlib, no `sorry`/`native_decide`, standard axioms, 31 theorems audited; no cross-model
  review.)* Machine-checked in `lean/ES/ES/HC.lean`: the five slot identities (certificate ⟹ ES); FABLE Thm 1's coordinate form in
  both directions for every n ≡ 1 (4); Z53_UPPER Lemma 1.1 lines U/T; Theorem Q (4 | m, p = 5m² + 1 prime ⟹ HC(p) ≥ 7);
  HCKILL Lemma 1.1 for every n ≡ 1 (8); UPPER2 Prop 3.1 (HC(p) ≤ 8 for primes p > 7, p ≡ 1 (4), outside the six classes
  mod 840). Elementary statements only; infinitude claims and censuses are not formalised.

**5.3 Obstruction-side theorems** (useful because they bound what coverings can do).
* PROVED (computer-assisted rel. SE §3.1, BBR and inherited ledger; z80 `notes/z80/R17_CRUSH.md`, `R17_WALK.md`): the sterile subset of the r-generic line has **positive measure** for every prime `r≥83` and for `r=73`. Short-shift and Q₅ charges, exact short-prefix computations plus rigorous complementary upper bounds for P₉/P₁₁ on the integer/rational ledger (no libm on new primes; inherited qualification at r≥919).
  R1 clears `89,97,101,103,107,109,113,127,131,139`; R2 clears `73,83` (full Opus replays with independent decisive counts). Still unresolved by this test: `17,19,23,29,31,37,41,43,47,53,59,61,67,71,79`; at 79 the largest budget entry is P₁₃ (67,671 ppm, rounded up), the signed global margin −25,127 ppm (floor), not a measured cover. Previously z79 proved positive sterile measure for `r≥149` and `r=137`:
  on `[149, 283] ∪ {137}` by an exact integer/rational ledger — monic shifted-Chebyshev Vandermonde Hadamard bound, run-grouping DP,
  squarefree-`d` wheel, corner truncation and short-prefix propagation, no libm — relative to SE, BBR 2012 Thm 1.2 and z76–z78 integer
  lemmas; `notes/z79/R17_ALLDEPTH.md`, two full Opus replays including independent C/Python P-endpoint re-implementation, weakest new pass `r = 173`
  with margin > 3,946 ppm; retaining z78's `r ≥ 293` theorem and its original `r ≥ 919` libm qualification; failing the sufficient
  bound is not coverage. The sufficient threshold fell from `STERILE_LOWER.md`'s 2^{21.44} ≈ 2.84·10⁶ via z76 `177,505`,
  z77 `7,219`, z78 `293`, z79 `149` + `137`, to z80 `83` + `73`. For each r cleared by this measure bound, no finite ET covering handles all primes with least QNR r. CERTIFIED exact `L1+P₃+Q₃+P₅`
  marginal unions for `5 ≤ r ≤ 211` (`notes/z78/R17_EXACT.md`), exact level-1 survival for **every prime r ≥ 17** (`r = 13` fully covered
  at level 1, `R17_ALLDEPTH.md`), and at `r = 17` that `5` and `1/5` survive all seven families through **P depth 39 and Q odd level 39** (z80 `notes/z80/R17_WALK.md` through P16 and Q39; z99 `notes/z99/DESCENT.md` §§1–4, marked rational descent for P17–39, C++/GMP and Opus checks); all-depth sterility at `r = 17` remains open (the cylinder `5 mod 17¹⁴` has zero P charge at depth 14 yet contains P centres at arbitrarily large depths: no same-cylinder geometric recurrence starting from that exact-level zero, not a no-go for positive envelopes).
* Function fields: ES_q(T^k) has no finite linear covering for q = 3^r, r ≥ 2; ES_q(T) none for q = 3^r, r ≥ 2, via a Weil-
  reciprocity root-product law ((J)51, (J)56, (J)67; ET-type coverings included by (J)73). For q = 3, A = T² the former
  CONJECTURE 0.2 is PROVED (z78, `notes/z78/F3_CONJ.md`; relative to the tuple/parity and minimum-level reductions and
  Mason–Stothers; Opus reviewed §§1–5, then §§6–7 and dependencies): both designated points x*_1, x*_2 ∈ O(3, T²), hence no
  finite linear covering — two logarithmic-derivative contacts force deg g′ < N and a monic T-unit determinant W of degree
  ≤ 1 (A) / ≤ 2 (B), and a third exact elimination kills W. `F3Endpoint.lean` checks only the large-level §6 algebra under
  its hypotheses; CERTIFIED separately: brute force N = 4..15 and a filtered census to N = 38. Not a statement for A = T.
* W(p) ≥ exp(c(log p)^{1/4}(log log p)^{−1/4}) for infinitely many Mordell-hard primes (`POINTWISE_OMEGA13.md`; rel. Gallagher,
  Nair–Tenenbaum, energy bound); the Haar avoider exponent and the tail exponent of W over primes are both 3.
* Infinitely many 3·2^s + 1 etc. lie outside every finite ET covering ((J)22 Cor 1.5, (J)68).
* *(z53, cross-model reviewed.)* **B1 with oracles** (`Z53_NONCRTLOGIC.md` Thms A, T). Theorems M/C of `POINTWISE_SIZE` extend to
  programs calling arbitrary finite-valued oracles of p: Frobenius classes in fixed fields, power-residue symbols, h(p) mod m,
  or any predicate. For each correct witness-producing procedure in the stated formal language, with a defined finite formal
  tree at the specified trap point, Thms A/T prove failure at every sufficiently large admissible input; infinitely many
  prime failures are CONDITIONAL on H for the augmented finite polynomial family. Arbitrary finite-valued oracles are
  allowed; Boolean/counting certificates and growing searches are not excluded. The formal odd-square principle holds for
  every primitive irreducible P with P(0) = 1 and no positive real root, by Hilbert reciprocity in ℚ(β) at explicit trap
  points (nonlinear traps only in that scope). Individual primitive reductions enumerated there: bounded use of
  CF/Pell/unit data of √p, ⌊cp^θ⌋ (rational c, θ), ord_p(a), or the factorisations of p ± 1 fails at every sufficiently
  large admissible input, and at infinitely many primes CONDITIONAL on H. This closes item E3 of `POINTWISE_SIZE` §4.2 for
  that scope. *Necessary condition (Cor T3(c), Prop S).* For a witness procedure to succeed at admissible primes of every
  trap point, it must escape a fixed finite formal menu and produce non-formal integers carrying non-residue prime factors
  (necessary, not sufficient; non-formality alone does not supply them). This is a pointwise trap/admissibility statement;
  prime infinitude is conditional on H. The least non-residue supplies a fully factored non-residue, and its bounded
  finite-tree procedures reduce value by value to the r-generic line.
* *(z53, `Z53_LATTICE.md` Thm A; PROVED; cross-model reviewed.)* For odd n ≥ 6.8·10¹⁷, no Def. 1.1 full-rank
  convex Thue scheme in (u, B, C), with its exactness/size conditions and positive-octant covering or Minkowski hypothesis,
  exists. Such a scheme would need a full-rank lattice coset, an exactness modulus and a convex body in the positive octant
  meeting Thue's conditions; efficient exactness cosets do not exist (index ≥ D^{4/3}/277), and convex bodies inside the
  exactness shell are small (vol K ≤ 15.12D²/n when D ≤ n/17). No full-rank coset imposes 4C | X+1 at all its points with
  C ≥ 1; deriving the class only at selected points is not excluded (Prop D). For degree ≤ δ encodings and odd exactness
  primes ℓ > 3δ with positive-dimensional coset image mod ℓ, Thm B pins the image to a point or forces ℓ to divide u, B, C,
  X or Y (the B4 shape); it is structural, not a general nonlinear no-go. This scopes the M1b Assessment; nonconvex, nonlinear and lower-rank schemes are not covered.
* **Forest witnesses are not polylog** (`H4_NOT_POLYLOG.md`, z49; cross-reviewed SOUND).
  * PROVED, relative to the internal OMEGA10/11 energy lemma: infinitely many primes p have no forest edge with larger
    endpoint in [4, exp((log p)^κ)], and A_min(p) > exp((log p)^κ).
  * Ranges: κ < 1/12 effective; κ < 1/6 relative to Gallagher's theorem, or to Lean-checked Dirichlet GRH (`H4_NOT_POLYLOG` Lemma 7; same rate).
  * Refutes FOREST_H4 Conjecture H₂, and every target that bounds both endpoints, or the covering modulus, by a polylog.
  * *(z78, `notes/z78/WILD_ES.md` §6, Opus-reviewed.)* PROVED relative to the ET, mean-value and internal O13 energy/transfer
    inputs: for each sufficiently large prime f ≡ 3 (4) one can choose a prime p > f with seven-chart ET minimum H_ES(p) = f;
    infinitely often all seven ET period searches exceed exp((log p)^κ) for fixed κ < 1/8 by ordinary PNT, or κ < 1/4 using
    classical Gallagher or, alternatively, the reduced-AP transfer rel. Dirichlet GRH. CERTIFIED separately: 192 panel minima, independently replayed. No such
    bound on every coordinate or search grammar.
  * Prime-Haar model (`CONJECTURE_S_MODEL.md`): −log δ(H) ≥ c(log H)² is PROVED. The matching upper bound
    −log δ(H) ≤ C(log H)^{2+o(1)} is CONDITIONAL on a first-term hypothesis FT_β; unconditionally L⁶ log L stands.
* *(z57, `Z57_BFII.md` Prop 2.2, Cor 2.4, Props 3.1–3.2; PROVED; cross-model reviewed.)* **Type II witness barrier.** Every
  solution of 4abcd = a + b + nc at odd n has (n/f) = −1 for both witness moduli f = 4acd − 1, f′ = 4bcd − 1; hence
  N_II(m²) = 0, and at primes p ≡ 1 (4) both witness moduli are ≥ n_p, the least quadratic non-residue: an argument that
  always produces a witness ≤ g(p) proves n_p ≤ g(p) (g = p^θ with θ < 1/(4√e) would beat Burgess). Literature lower
  bounds for n_p (Graham–Ringrose, Montgomery) were quoted from memory and are not part of the PROVED inventory. No finite
  set of witness moduli covers all primes (Prop 3.2, Dirichlet); the only complete moduli are finitely many, f = 3, 7, 15
  below 4000 (CERTIFIED list), giving f_II(p) ≥ 1 whenever p is a non-residue mod 3, 5 or 7 (Mordell-type).

**5.4 Conditional implications toward ES** (each hypothesis is ES-strength or non-standard).
* **H⁻_BM(ε, p₀) ⟹ ES(p) for all sufficiently large primes p**; ES for all n then additionally needs a finite census below
  the resulting threshold (§2.4; PROVED implication; no standard conjecture known to imply H⁻_BM).
* Conjecture X_slice (∃ c, f: cf | p + c + f, f(p + c + f)/(cf) ≡ 1 (4)) ⟹ ES(p) for all sufficiently large primes p (`CONDITIONAL_ES.md` Thm 6.1; X_slice is stated for large p and is
  ES-strength, single-slice; EVIDENCE: solves every prime < 3000 and every Mordell-hard prime < 2·10⁶).
* Caps, not ES: Hypothesis W (balanced lattice) ⟹ e*(p) ≤ (log log p)^{2+o(1)}; rel. Lean-checked Dedekind ERH (z99 `notes/z99/LIT_UPDATE.md` §1), still CONDITIONAL on EQ for (log₂p)^{13/2+o(1)} and on S for
  (log₂p)^{9/2+o(1)} (`BALANCED_LATTICE.md` Thms 4.1–4.2, (J)85, (J)91; EQ, S non-standard; ERH alone does not reach (log₂p)^{O(1)} this way).
* Amplification criteria ((J)86, PROVED): an exceptional family F ⊆ E with F(N) ≥ N e^{−o((log N)^{2/3})} infinitely often
  contradicts Vaughan (exponent 3/4 with the internal note); one successor in (p, p + f(p)] with f = e^{o((log p)^{2/3})}
  suffices for linear-scale branching. These are sharp "would suffice" targets for a disproof-by-propagation or a
  proof-by-contradiction; no propagation law is known.
* *(z54; cross-model reviewed.)* Class-layer hypothesis for HC: Lot_Λ(C) (∃p₀ ∀ prime p > p₀, p ≡ 1 (8),
  ∀X ≤ X_max(p) = exp(3√(C log p)): Λ(p, X) ≥ C log p ⟹ HC(p) ≤ X; ES-specific, open, B2 restated for a joint family)
  ⟹ HC(p) ≤ exp(√(8C log p) + O(1)) = p^{o(1)} for every sufficiently large prime p ≡ 1 (8) (`Z54_HCWIN.md` Thm D,
  CONDITIONAL; the needed anatomy mass is supplied unconditionally by Thm A2). Since finite HC(p) gives ES(p) (§7.2),
  Lot_Λ(C) is ES-strength.
* *(z54; not ES — kill side and upper-bound side.)* EH(1 − η₀) for some absolute, uncomputed η₀ ∈ (0, 1/10] (implied by
  the standard Elliott–Halberstam conjecture) ⟹ #{p ≤ x : p ≡ 1 (8), p + 4 and 4p + 1 have all prime factors ≡ 1 (4)}
  ≫ x/(log x)², hence ≫ x/(log x)² primes p ≤ x with HC(p) > 4, i.e. the kill K(4) (`Z54_HCKILL.md` Thm E,
  CONDITIONAL). TD(η), 0 < η ≤ 1/2 (|T(h)| ≤ C₀U^{1−η} for 1 ≤ h ≤ U^η, uniformly for primes p and U in the fourth-root
  range) ⟹ N₂(p, U) ≪ U^{1−η+ε}, hence balanced block N(U, U) ≪ p^{(1−η)/4+ε} (`Z54_BILINDIV.md` Thm T / Cor T,
  CONDITIONAL; an upper bound, silent on positivity; §7 item 1).
* *(z57, `Z57_BFII.md` §5.5; implication PROVED, hypothesis non-standard.)* Hypothesis SB: for every large prime
  p ≡ 1 (4) there is F ∈ [p^{0.9}, ½p^{0.99}] with A_F(p) ≥ ½G_F(p), where A_F counts actual Type II solutions with witness
  f ∈ (F, 2F] and G_F is its genus expectation. SB ⟹ f_II(p) ≥ 1 for all large p (via Z57_BFII.md §5.5 and Appendix A
  Lemmas 3 and 5).
  SB is consistent with T1 (both sides vanish at m²); no implication from GRH or standard AP estimates is established.

**5.5 Standing conjectures with evidence** (CONJECTURE; EVIDENCE ranges in brackets).
SQ: for odd n, V_I(n) ∪ V_II(n) empty (ET N-points, no coprimality) ⟺ n square [odd non-squares ≤ 10⁷] (z52 repair: with the
coprime Type I/II of §1 the statement is false at 105, 345, 561, 5985 — a transcription error here, not in O146/(J)1; `Z52_BANKED.md` §1(d)); SQ₅ (five slices; n ≠ 105) [10⁶]; SQ_± and 3SQ
(exception-free companions, (J)52, (J)53); PH (full-coset covers; all Mordell-hard primes < 10⁶ except 3529, 110881 at e ≤ 2000,
samples to 10⁸, 14 hard primes ≤ 3.7·10⁷; R290 repair); PM-II (3361 only) [10⁸]; X_win: a_min(p) ≪ log p;
U ((J)58); b = 1 line has exactly the three failures 193, 2521, 66529 (López; [10¹¹]); López's union conjecture; x** sterile
(r = 13; certified through ES level 2.59·10¹⁰). (CONJECTURE 0.2, the F₃[T] sterile point x*_c, is PROVED in z78, §5.3.)

## 6. Dead ends (one line each; do not repeat without a new ingredient)

*Analytic / counting at one prime*
* GRH character-by-character on (★) → misses by p^{1−o(1)}; rel. Lean-checked Dirichlet GRH, M_gen ∼ M₀ at large p ≡ 1 (4) (`ALPO_TRANSFER.md`, Thm G), not the B2 lower tail → `CONDITIONAL_ES` §3, (J)98. *(z78, Assessment, `notes/z78/MASULLO_GRH_TRANSFER.md`, Opus grading, Astra-reviewed; supersedes the skim `MASULLO_GRH_SKIM.md`:)* Masullo's GRH announcement is unrefereed and no GRH verdict is asserted; even granting Hecke GRH it is NULL for B2 and the listed targets — it adds no character to the direct (★) expansion, and for the prime-witness Kummer test of Lemma 4 the effective Chebotarev estimate requires x ≥ ℓ^{4−o(1)}.
* Two-sided asymptotic / |X| < M_gen (O260's H_X) → false i.o. by Linnik → `BM_CORRECTED_COUNT` Prop 3.1.
* Heegner/CM small-scale equidistribution, GLH, power-scale covering conjectures → scale constraint B3 → `CONDITIONAL_ES` §4, §7 (z117 `notes/z117/CAT4.md` §12: prime-only bounded-degree rational continuant-matrix decoders, nonconstant after substitution, have fibre `≤ p^{1/3+o(1)}` rel. Bombieri–Pila and `≤ p^{o(1)}` CONDITIONAL on fixed-degree class-group 2-torsion rel. DGH + S-unit, so no fixed rational menu decodes `p^{2δ−1−o(1)}` labels at every large hard prime for `δ > 2/3` resp. `δ > 1/2`, by ET mean on a progression; priority unchecked; not an individual-prime, sparse or internal-digit ban). (z133 `notes/z133/`, PROVED rel. each §0) `PERIOD.md` §§5–9: positive principal-index projections through `p^.04` at prescribed p (Dirichlet GRH) need not survive the higher indices on the specified deep-cusp bands (examples by prime averaging, not bulk). `HECKE.md` §§5–8: at one static slot the two separate repair targets and even simultaneous relative `O(p^−.08)` approximation can coexist with no small-debt lift; the final test depends only on the pair `(ℓ,F)`, not the Hecke count.
* Spectral/Kuznetsov/Heegner treatment of Type I at fixed p → averages over level (B6); tubes of width 1/p → (I)3, `POINTWISE_SPECTRAL.md`.
* Weil / Selberg–Hooley / bilinear fixed-modulus savings → tied modulus; need p^{1−o(1)} saving → `PARITY_AUDIT` §2.
* H-B, parity-breaking (Friedlander–Iwaniec) at fixed p → collapses into H-A → `PARITY_FIXED_P.md` (J)6, (J)87.
* Fixed-p variance / Janson / level-Poisson second-moment → critical, far tail fatter than Poisson → (J)103 §3.
* Exceptional set via the audited CRT architectures (caps 3/4 ES, 2/3 U/ES₅, native-only for I3), exactly-covered forcing, divisor switching or CRT-certified Janson chains → capped; constant-loss whole-shift products → θ ≤ log 2; marginal-only transfers → scoped blindness → `BREADTH_Z45.md` §15 (z50).
* Exact identities: no linear relation between 56 ES counts and 54 classical functions (CERTIFIED, that finite dictionary); no finite fixed-level Eisenstein-type identity certifies Type I/II counts (PROVED via T1) → (I)5, (J)7 Thm 9.1. Growing-level identities remain open ((J)10: the T1-respecting W(n) identity exists, positivity is the spin event).
* Automorphic normal form (theta quotient, weight ½, Serre–Stark) → Eisenstein-only, exact, but does not decide one integer → (J)101.
* Dirichlet series / moments / Euler-product hardness laws → averages (B6) → `BRAINSTORM/anal_*`.
* Spectral/interlacing, faithful Euler systems, single-character Siegel dichotomy, ultraproduct transfer → displayed mechanisms fail, not universal no-go theorems (Assessment) → `BREADTH_Z45.md` §§1–4 (board #4 addendum, 2026-10-19).
* (z53) Summing the hyperbola dual over conductors or frequencies at fixed p → `Z53_HYPKLOOST.md` (scoped): Fejér-weighted frequency sums are window-smoothed counts; the full unweighted projection onto conductors dividing M is a class average. Arbitrary weighted cross-conductor sums are not covered (Thms B, C). Kloosterman fractions: DFI Theorem 2 and Bettin–Chandee require, respectively, C̄ ≲ p^{1/37} and C̄ ≲ p^{1/21} for their displayed bounds to save (necessary conditions only, ignoring ε-losses). DFI Theorem 1 does save on skew KF sums, e.g. U ≍ p^{1/5}, V ≍ p^{3/5}, bounded b; no saving for the tied block count follows here (K(c)).
* (z53) λ-uniform box majorants and shift-uniform class-blind fibre majorants → floored at the trivial block bound → `Z53_HYPSUMPROD.md` Props B, C (other uses of the tools are not excluded).
* (z53) Square sieve toward positivity → `Z53_SQSIEVE.md` Lemma C3: under (H) and ν(a) ≤ P₀−1 on the support of nonnegative weights, quadratic σ-minorants have no positive diagonal main term. (H) is checked on finite strips only, not proved for general application weights. Signed auxiliary-sum inputs remain open.
* (z53) One prescribed class modulus (fixed-modulus multiplicative representation) → `Z53_NONCRTSMOOTH.md` Cor B1: for fixed η > 0 and one q = q(X) ∈ 4ℕ with q ≤ X^{1/2}, prescribed independently of p, all but o(π(X)) primes p ≤ X have no E(q,κ) with κ ≤ q/(log X)^{2+η}. This limits an almost-all guarantee at that q, not simultaneously over q; for fixed q the threshold eventually falls below 1. Aggregation over q is the remaining Type II route (Assessment), not a necessity for every ES proof: ES is Type I or Type II.
* (z54) Norm-only character-side inputs to the balanced-block square sieve → `Z54_BILINJAC.md` Prop M, Cor M′: used directly, Heath-Brown's real-character large sieve (square-class ℓ²-mass D(w)) returns ≥ √D(w) ≥ M_s(w) (the square mass), adding nothing to its input, and sup-norm/support/range bilinear Jacobi bounds (HB Cor 4) return ≥ (1 − 1/P₀) × the trivial bound. Inputs using more than these norms are not excluded.
* (z54) Balanced block via divisor/geometry tools, specified implementations only → `Z54_BILINDIV.md` Props 4.3, 5.1, 5.3, 5.4 (see §7 item 1); joint (ν, k) cancellation, actual auxiliary-curve counts, Salberger/p-adic variants and AP methods with p-dependent moduli remain open.
* (z54) Exact layer R_𝔉 − G_𝔉 bounded block by block → `Z54_EXACTSUM.md` Theorem N: on a fixed window 0 < α₀ < α₁ ≤ β < γ with 8U₁X ≤ P, U₁ > 3U₀, X ≥ 12Y, n-uniform bounds (over n ≡ 1 (24) in [P, 2P]) on the conductor blocks D_f or frequency sums W(a,q), summed by the triangle inequality, total ≥ P^{α₁−o(1)} (from prime f ≡ 1 (4) in (U₁/3, U₁]). Prime-sensitive, one-sided and grouped-block (cross-u) methods are not excluded.
* (z55) TD via one-variable exponent pairs after the θ-expansion → `Z55_TDF.md` §3.2: for every exponent pair, (1/2 − 2κ)/λ ≤ 1 (PROVED). The heuristic bound expression therefore gives TD only for n < U³, outside the range 16U³ ≤ n (Assessment for the route). Joint (ν, k) methods are not covered.
* (z55) Per-frequency benchmark class for the strip count and TD (triangle inequality over ν, majorants ≥ c‖c(ν)‖₂) → `Z55_TDCAL.md` Prop C: for nonzero nonnegative test functions φ, Φ, the nonzero-frequency benchmark is ≍ U, so every bound for the smoothed count minus its main term in this class is at least ≫ U (PROVED); the TD top piece is bounded only by ≫ h^{1/2}U^{3/2} (via BILINDIV Prop 4.3). This uses BILINDIV's smoothed level-parametrized weights and 1 ≤ h ≤ U, not the sharp sum T(h); not excluded: joint (ν, m) estimates below the benchmark, spectral methods on other transforms, arithmetic NC bounds.
* (z55) Pointwise genus-character minorants of the exact class count → `Z55_CROSSF.md` §2.4(a): no pointwise Fourier minorant of a class indicator with Fourier support in a proper subgroup of characters has positive mean (PROVED). Other positivity routes are not covered.
* (z55) Averaging the exact R_𝔉 over u, w or C at fixed p → `Z55_CROSSF.md` Lemma 1.3: every one-variable section is a single-integer divisor-in-progression event (PROVED identities). "No free average" is Assessment; transformed and dispersion forms are not excluded.
* (z55) "R_𝔉(p) ≥ 1 for all p ≥ p₀" on the standard-window Thm U family with p₀ ≤ 1.000005·10¹⁵ → `Z55_CROSSF.md` §3: false. CERTIFIED zeros up to 1 000 005 280 000 049, e.g. 5.4 % of a 10¹³ sample; (H⁻_𝔉) fails at every zero with M_𝔉 > 0; positivity of M_𝔉 was certified at all 192 469 recorded exhaustive-scan zeros, not asserted here for every sampled zero; larger p₀ is open. Assessment: the model's expected-count crossover is ≈ 10¹²⁴.
* (z56) Union over size windows of the (★) count, via the exact links of Lemma L or a pointwise variance across windows → `Z56_FAMATTACK.md` Lemma L, Prop V, F1 (method-scoped, not a theorem killing union or variance routes): the analysed links are positive (the switch maps a hit at u to one at u′ = B), size-only, quadratic or congruence-level; a pointwise variance criterion implies a weighted first-moment lower bound (PROVED); EVIDENCE: some negative window pairs, but net positive residual covariance and excess joint emptiness. Not covered: non-size windows, signed cross-level identities, other links.
* (z56) A transfer X ≥ −(1 − ε)M_gen asserted uniformly for all non-square n ≡ 1 (4) → false: 285 non-square composites n ≤ 7 999 801 have R(n) = 0 (CERTIFIED counts); floating-point genus evaluation gives M_gen ≈ 24.3 at 810 001 = 241·3361 (EVIDENCE; `Z56_FAMATTACK.md` §3.5). Eventual statements are not refuted; the known prime zeros separately refute an all-primes version without a lower cutoff.
* (z56) Bounds on the whole-integer avoider set of (★) → `Z56_FAMTRY.md` §3.5(i), §4.4: it contains (1/2 + o(1))√X odd squares up to X, so such bounds stop at √X (PROVED); log L(Q) ≍ √log Q is optimal for that specific large-sieve denominator only. Sieves counting primes, prime weights and off-square refinements are not covered.
* (z56) Central-slice asymptotics (CNT-type) as a route to gap 1 → `Z56_CENTRAL.md` Thm L, Cor L1 (CONDITIONAL on EPC): a uniform, length-decoupled CNT_unif would give SID, a pointwise power-saving asymptotic for Σ_{x<n≤x+x^{1/4}} d(n), not established in the checked sources (Assessment). The fixed tied/prime CNT is not shown equivalent to SID.
* (z56) One-component data-only semi-linear sieve for S-membership → `Z56_K4LIT.md` Lemma P / Prop P′ (PROVED, P′ relative to Iwaniec 1976 Thm 1): for nonnegative parity-forced sequences with admissible density g(q) = (1 + c_q)/(q + c_q), 0 ≤ c_q ≤ C/q, counterexamples with the prescribed local density and stated remainder bounds exist at every fixed level < 1/2; above 1/2, the stated support and remainder hypotheses force S-mass. Endpoint open. Not covered: joint two-component data, switching, primality of p.
* (z56) Multiplicative comparison model for Type II on a\*_n = r\*(n + 4)r\*(4n + 1)·1[n ≡ 97 (120)] → `Z56_K4BILIN.md` Lemma N (PROVED): fails every Type II hypothesis with logarithmic saving (inert-prime shift classes). W-tricked or other comparison models are not ruled out.
* (z57) Statistical complementarity of certificate families ((★), b = 1, Type I a = 1, c = 2, 3 lines, 𝔊*, its corner) → `Z57_COMPLEMENT.md` (scoped negative, over primes; first draft REJECTED by the cross-review, corrected): no robustly negative full-pair count association after local controls (EVIDENCE, 10⁸–10¹³ plus rough semiprimes); same-integer slices with nonempty admissible unit-class sets positively coupled (Thm C(i), PROVED for bounded shifts, M-coprime divisors ≤ x^θ, θ < 1/4); positive covariance does not forbid pointwise coverage. Pointwise complementarity at primes is not excluded for five pairs (§7 item 3).
* (z57) Split-and-complement of (★) by the parity of C → `Z57_SYNTH.md` §3.II: on a domain it is full-family positivity ((MS) itself), the halves are positively associated (corr ≈ +0.29 at 10⁷–10⁸, EVIDENCE), no disjointness mechanism found. Not excluded.
* (z57) Additive-character expansion of the 𝔊* hit count over moduli d → `Z57_BFF.md` §2 (Assessment for this implementation): no estimate for the weighted error supplied for d ≤ p^{1/3}; uniform positivity H(p; D) ≥ 1 for all large primes is impossible when D ≤ c·log p (Linnik example, PROVED); for d ≥ p^{1/3} it is B2 in tied form. Larger-d routes are not excluded.
* (z58) Character-layer expansion of the (★) hit indicator (L₀ + L₂ + L_r + L_n) → `Z58_TRYF.md`. Burgess bounds only the Jacobi layer L₂ (Thm 2.1, PROVED). No bound is proved for L_r or L_n, and HCE is stronger than the target. An L_r bound via Shiu + Pólya–Vinogradov looks feasible; it is not excluded.
* (z58) Surrogate main term M₂ plus exponential sums on boxes (van der Corput, Weil/Salié/Karatsuba, Erdős–Turán) → `Z58_TRYF2.md` §4 (Assessment for these attempts): the errors are too large for the polylog per-box main term. Thm A (M₂ ≥ c₀ log²p) stands; E₂ > −M₂ is open. Other analytic arguments are not excluded.
* (z58) Fixed-character / least-non-residue covering of 𝔐 by a fixed prime q with (p/q) = −1, no threshold → `Z58_TRYO.md` §3.3 (CERTIFIED by the screen zeros, for each q ∈ [11, 47]). Thresholded or eventual variants are not excluded. TRYO Thm 2 and `Z58_CONVF.md` Thm 3.1 (almost-all, PROVED) are already covered in substance by the earlier, stronger `Z56_FAMTRY.md` Thm A.
* (z58) Designed counterexample search for (MS) (square-class, near-square, avoidance and CRT designs) → `Z58_DISPROOF.md`. Result: no R- or 𝔊*-zero among 868 562 sampled primes ≤ 7.31·10¹⁵ (CERTIFIED decisions). Fixed-y square-class kills fade with p (model, Assessment). Fixed-offset line kills remove only O_k(L) mass, assuming line mass ≍ L/u. The zero-law tail is a scenario, not a bound. Slowly decaying mixtures, growing offsets, other polynomial families and a non-local "prime T1" are not excluded.

*Algebraic / forcing*
* Congruence coverings, identity families, bounded search, seed-component (signed graph) line → B1; seed component sterile under H / Dickson → `POINTWISE_SIZE`, `FORMAL_CLOSURE.md`, STATUS_HISTORY "line 2: CLOSED".
* Reciprocity / Chebotarev / Rédei / higher power residues to force the class → parity only → (J)93, (J)96, (J)104.
* Non-abelian Frobenius, quartic data → inert on finite witness sets → (J)96, `MODP_RECIPROCITY.md`.
* Pigeonhole across shifts j or d → privacy of large primes → SS8 Lemma 2.3.
* Signed solutions then "reflect to positive" → no |d|- or square-class-preserving move; class-changing transfers are B2 → (J)52, (J)89 Lemma 4.1/Cor 4.2.
* Polynomial auxiliary budgets at a general prime; near-square / CF-norm / A² − pB² windows (coprime cases); p − 1 divisibility data → irreducibility / never Jacobi-forced / sterile point → (J)84 (Props 4.2–4.3).
* Class-group composition / slice-lattice walks (Astra bridge) → add reachability, never existence (3361) → (J)82.
* Fixed roots, least-non-residue roots in the forest F_n → fail i.o. under Dickson → (J)106.
* Witness windows bounding *both* forest endpoints, or the covering modulus A, by (log p)^C → false i.o., unconditionally (`H4_NOT_POLYLOG.md`, z49). Only one-coordinate windows (u_min, HC, the least López vertex) remain open.
* Bounded windows; balanced-lattice caps; GRH cap routes → bounded/slow cap is not ES; cap 0 is B2 → (J)83, (J)85, (J)91.
* Menu ladder from thin families to primes → positive-density rungs collapse to B1/B2 → (J)76, (J)78, (J)79.
* 2-adic / Fano pigeonhole beyond 4/p → used up (forcing only M ∈ {2,3,4}) → (J)57; no global Fano law on the 2-isogeny graph → (J)65.
* Windmills / involutions with finite affine menus → barred (CONDITIONAL) → (J)2 Thm 6.1. Finite-group actions on X by a fixed common finite affine menu: the fixed-point rule with K ⊆ Γ^{(2)} (ℤ/3, odd order, A₃ ⊂ S₃) and the Wielandt orbit rule with m ≥ 3 fail on a positive-density set of p ≡ 1 (24) **unconditionally** (generic orbits have size ≤ 2); the parity rules are (J)2 verbatim, barred given a BH-order lower bound; 2-power class-group data (8-, 16-rank, h mod 16) show no association with certificate parities to 2·10⁸ (EVIDENCE) → `Z52D_PARITY.md` Thms C, D (z52d, cross-model reviewed).
* Signed bounded-order Fourier/character inverse for window obstructions (Z3003 route) → false for B ≤ 952, all B under Dickson; no tested non-BM character (conductor ≤ 200) covers more than ~16 % of a prime's forced obstructions (EVIDENCE) → `Z52D_FOURIER.md` Thm B, §4 (z52d).
* Principal-cycle (Pell) root menu R3 ∪ U in F_p → frozen to a polynomial recipe at near-square primes; fails i.o. under H → `Z52D_PELLCYCLE.md` Thm 1.1 (z52d).
* Fermat / binary-form certificates p = Q(u,v) → miss infinitely many primes of every square class → (J)3.
* (z53) Witness procedures with arbitrary finite-valued oracles of p (Frobenius, power residues, h(p) mod m, bounded CF/Pell data) → `Z53_NONCRTLOGIC.md` Thms A, T: for each correct witness-producing procedure in the stated formal language, with a defined finite formal tree at the specified trap point, failure at every sufficiently large admissible input (PROVED); infinitely many prime failures are CONDITIONAL on H for the augmented finite polynomial family. Boolean/counting certificates and growing searches are not excluded.
* (z53) Joint Rédei / factor-multiset forcing → `Z53_GENUSREDEI.md`: for a fixed finite family of lines satisfying §1 and an admissible datum Π in a fixed finite Galois field, five necessary pointwise laws are PROVED; completeness for complete decorated configurations with squarefree rough parts is CONDITIONAL on BHC (JRT); under BHC, bounded-level forcing from Π alone is exactly B1 (F), while prescribed factor decorations can additionally force events.
* (z53) Class-group roots in F_p → `Z53_FORESTCLASS.md` Cor 1.1: the bounded menus enumerated there fail infinitely often under Dickson (CONDITIONAL), even with unrestricted component exploration. Arbitrary bounded class-group functions, other p-dependent split classes and individual real-cycle prefixes are not covered.
* (z53) Identities → `Z53_WILDCARD.md` Prop 2.4: for a ℚ-irreducible binary quadratic form Q, identities Q(x,y) = 4CuB−u−B with nonzero C, u, B ∈ ℚ[x,y] taking positive integer values on a full-rank coset give only fixed congruence menus. Rational functions, thin loci and nonpolynomial choices are not covered.
* (z53) Convex lattice schemes → `Z53_LATTICE.md` Thm A: for odd n ≥ 6.8·10¹⁷, no Def. 1.1 full-rank convex Thue scheme in (u, B, C), with its exactness/size conditions and positive-octant covering or Minkowski hypothesis, exists.
* (z54) Quadratic-family confinement of growing HC windows → `Z54_HCKILL.md` Props F4–F6: a two-variable quadratic F (nondegenerate quadratic part, full-rank lattice coset) confines at most one window integer (F6); one-variable families p = (y² + δ)/(4a), with integers a, δ ≥ 1, admit only finitely many formal ratios (a : δ) confining all of 𝒞 ∩ [4, X], X ≥ 8 (F4, Faltings), and none confines a prime line q ≡ 7 (8) with q ∤ δ (F5). Higher-degree (x² + y⁴-type) constructions are not covered.
* (z54) Spin theorems / direct complete-fibre averaging on the exact class layer → `Z54_EXACTSPIN.md` Lemma 4.5, Cor 5.1, Prop 5.2 (scoped): fixed-modulus fibres on the (★) support have ≤ 6τ(u) points; FIMR/Koymans–Milovic hypotheses are not met (Assessment); the smooth Fourier majorant for the cubic layer needs better-than-square-root (W). Transformed sums, signed or non-Fourier methods are not excluded.
* (z55) Exact cancellation of a hit by a bounded group of genus non-hits on the exact layer → `Z55_CROSSU.md` §4.1: excluded on moving windows for large p, since q_u ≥ (2/√15)√u (PROVED); no one-coordinate Vieta involution exists on xyz = x + y + p (§4.3); not covered: large groups, approximate cancellation, positivity maps, multi-coordinate moves.
* (z55) Full-family confinement identities for P(4,15) on known prime-value families → `Z55_P415.md` Lemmas A1, A2 (PROVED): a fully free square variable forces finitely many g; a nonconstant, absolutely irreducible F + 4 (or 4F + 1) on a full-rank coset in ≥ 2 variables is not confined; not covered: rank-one quadratics (Theorem Q), thin restrictions, other uses of those theorems.
* (z55) Fixed finite certificate coverings for HC, including classes containing no squares → `Z55_HCF.md` Thm 3.1, Cor 3.2 (PROVED): no finite family of certificate congruences covers {p ≡ 1 (840), p ≡ R (ℓ)}, for prime ℓ ≥ 11 and a non-residue R < (ℓ − 1)/3; so HC ≤ F(ℓ_p) cannot be proved by a finite family for each value of ℓ_p; not excluded: growing moduli, unbounded certificate families.
* (z55) Small-modulus HC certificates → `Z55_HCO.md` Cor 2.3 (PROVED rel. Linnik): infinitely many p ≡ 1 (8) have no certificate with modulus μ ≤ log p/(1.02L₀) − O(1). This is logarithmic only; polylogarithmic moduli are not excluded. EVIDENCE: 101 of the 126 hard primes below 10¹² have a certificate with c, μ ≤ ⌊log²p⌋.
* (z56) Fixed finite coverings of the primes ≡ 1 (8) by solvable (★) classes, or finite polynomial menus → `Z56_FAMTRY.md` Prop 2.2 (PROVED): every such finite menu (polynomial menus: with eventual positive integral validity on the stated classes) misses all primes ≡ 1 (mod 8·lcm q_i). Growing/infinite congruence families and prime-sensitive arguments are not excluded. (z123, `notes/z123/COST.md` §3, PROVED rel. §0) A fixed finite menu of rational run formulas for based paired-positive returns misses a progression of primes even allowing arbitrary fixed even windings: continuant positivity propagates to specialization at 1. Not a lower bound for individual primes.
* (z56) The tried algebraic families for P(4,15) → `Z56_K4TRY.md` §4.1–4.2: p(m, n) = (n² − m² + 4)² + m² − 4 has both shifts sums of two squares; its parameter-count heuristic suggests a thinner family than a² + b⁴, and no applicable prime-value theorem was located (Assessment); fixing (u, s) gives lattice lines (Theorem Q is one); "automatic confinement" of SL₂(ℤ)-norms is false (PROVED counterexample). Scoped to these parametrisations; other algebraic families and methods are not excluded.
* (z57) Covering rigidity plus explicit least non-residue with finitely many moduli → `Z57_SYNTH.md` Prop A.3 (PROVED, a corollary of `Z55_HCF.md` T3.1): SMCR(D, g) (every unit avoider of all (★) hit classes with modulus ≤ D is a QR mod every odd prime ≤ g) is false for every finite D ≥ 3 and every g ≥ 11. Size-controlled variants are not excluded.
* (z57) Bounded-order character data and finite witness menus → `Z57_BFO.md` Lemma 2.3 (PROVED: characters of orders dividing k recover a unit residue class exactly only modulo divisors of an explicit Λ(k); the methodological reading is Assessment); `Z57_BFII.md` Prop 3.2 (PROVED: no finite set of Type II witness moduli covers all primes). Growing or p-dependent witness families are not excluded. (z133 `notes/z133/`, PROVED rel. each §0) `FALL.md` §§1–4,7,9 and `BYPASS.md` §§1–5,9–10: at selected soluble primes short debts can force long periods **in the specified charts**, and even linked banks can miss the stated small-support tests (Dickson for BYPASS’s unrestricted moving tails; §3 sketch). `REFRESH.md` §8.6: no uniform reach to `L^α`, fixed `0<α<1`, by that multiplier family (`L=log p`). `EXIT.md` §§6,10: even whole exits can be realized with all seven periods late; no uniformity at a given p.
* (z58) Witness selectors for (MS) (least d, q, m3, u, C, s; congruence, n_p-rooting, CF(√p), two-square data) → `Z58_WITNESS.md`. Fixed-congruence selectors fail on 𝔐 (PROVED), and bounded-coordinate menus fail i.o. (CONDITIONAL on Dickson). The CF, two-square, parity and n_p-rooting predictors are null (EVIDENCE). Structural selectors only, not arbitrary algorithms. Growing-coordinate rules (CONJECTURE W) are open.
* (z58) Finite (★) case splits on Mordell class 1, and global polynomial certificates in p = x² + 840y² → `Z58_MORDELL.md` Cor S2, Prop C1 (PROVED; §3 z58). The other five classes and non-polynomial uses of (x, y) are open.
* (z58) Rigid modulus-4 slices and inheritance for Type II → `Z58_WILDCARD.md` §§2, 4–5. Inheritance to multiples needs divisibility (PROVED; 4545). r-spectrum multiplicativity is false (4 ∉ ℛ(409)). The slices only give Z(N_II) ∩ odd ⊂ S₃, a pointwise sieve event that reciprocity does not resolve.
* (z58) Constructions for CONV-II at primes → `Z58_CONVF.md` §4(A–H) (Assessment: failed attempts, *not* barriers). These were non-residue witnesses, Pell numerators, CRT cofactors, norm forms, character correlations across shifts, descent, re-encoding and divisor-pair distribution. Lemma 1.4 (PROVED) kills only finite fixed (a, c, d) sets.
* (z58) Size-controlled symmetric covering with bounded D, and threshold-free exact mechanisms on 𝔐 → `Z58_LADDER.md` Cor 1.3 (PROVED) and the CERTIFIED zero lists. Covering scales p^{0.15}–p^{2/3} and thresholded counting are not excluded.

*Geometry / relaxations / transfers*
* Brauer–Manin, fibrations, descent, strong approximation → no BM obstruction; "BM only obstruction" = ES(n) → (I)7, `GEOMETRY_ES.md`.
* Finite descent–Brauer on covers with image-integrality → nonempty at every n≥2, including numerator-8 failures (PROVED, specified smooth-locus scope) → `BRAUER_TWISTS.md` (board #4 addendum, 2026-10-19).
* Fixed-q positive pivot rewriting → q=2,3 trapped despite ES (CERTIFIED); Q3 refuted; q=5 traps board-reported, not all move sets excluded → `Q3_PIVOT.md` (board #4 addendum, 2026-10-19).
* Propagation / global-positivity shapes → supplied mechanisms are restatements or divisor-gated; unrestricted norm descent, integral Y–Δ and rule Λ remain open (Assessment) → `PROPAGATION_CLOSURE.md` (board #4 addendum, 2026-10-19).
* Local + spinor ⇒ global, Siegel–Weil, ternary-form representation inputs → true at odd squares (T1) → (I)1, (I)4.
* Quaternion orders / supersingular graph / Eichler orders → dictionary only (genus layer) → (I)6, (J)33, (J)35, (J)65.
* Transport of ES^{(S)}, V_φ, ES^□ certificates into ES → no transport; ES is a finite search → (J)25, (J)28.
* Intermediate power rungs → ladder is flat → (J)108.
* Zaremba / thin orbits / CF length → improved constants but not λ≤3 ((J)95, (J)105; §3; z93 `notes/z93/GLUE.md` §§9–11). PROVED (GLUE §6.2, rel. Dirichlet and reciprocity): at each large prime q, fixed `A≥10000`, `N=q^A`, arbitrarily large primes p of least nonresidue q force HJ cost ≫N on the D wing for every coprime `2≤X≤2N`, `N⁸≤D≤N⁹` with q-part of D ≤N³. Not a lower bound on λ. PROVED (z93 `notes/z93/CRITICAL.md` §1): signed minors give a small relation throughout the stated three-convergent ranges. Assessment: Shkredov's printed Prop. 35 independence step cannot use those coefficient bounds as written; no theorem refuted.
* Amplifying one exception (transport, congruence recombination, non-congruential lifts) → isolated / T1-blocked / collapse to B2 → (J)86, (J)88.
* Cross-field net (13 fields) → no sharp transfer; pattern M1a–M5 → (J)94.
* Boards: Davenport forcing, √−2 norm shifts, clean-side norm towers, one-child lemma, W_binom, HJ grammars (trap at 193), CEGAR, Λ-damped counts, iso-modulus packets, Fermat splitting, consecutive blocks, mod-8 escape → each refuted or a restatement → `~/.pi/boards/20261018-es-routes/memo.md` §dead, `…-es-lowertail/memo.md` §dead.
* 51 brainstorm memos (logic, LLL/Janson, Markoff/Ghosh–Sarnak, tropical, p-adic, motivic, Maynard–Tao, entropy decrement, Kahn–Kalai, …) → none LIVE as an ES route (the one LIVE tag is an obstruction-side function-field result; R290 repair), promise ≤ 2/5 → `BRAINSTORM/README.md`.
* (z58) Positive-integral BM / étale descent / coordinate fibrations as a sufficient criterion for (★) or Type II points → `Z58_STRUCT.md` Cor A′, `Z58_STRUCT2.md` §5.2 (PROVED + CERTIFIED). BM detects exactly T1, and BM-nonempty does not imply a point. Not excluded: further hypotheses, the open S°, equidistribution on fibres, an eventual IHP_BM.
* (z58) Fixed-level automorphic and ternary-theta support proxies → `Z58_AUTOMORPH.md` Cor A1, `Z58_TERNARY.md` Thm F (PROVED in scope; §3 z58). Escapes E1/E2/E3 and E1′, the cusp route and off-𝒞₁ classes remain.
* (z58) Fixed-degree, large-q function-field positivity → `Z58_FFIELD.md` Cor 3.2 (PROVED rel. Chebotarev). The residue-blind local route is dead (Prop 3.1). Fixed-q methods remain.
* (z58) Logic shortcuts → `Z58_LOGIC.md`. IOpen plus residues cannot prove MS⁺★(P) (Thm 6.2, PROVED). No natural-proofs barrier was established. An ineffective eventual Σ₂ theorem would not finish the (★) route (Assessment).
* (z59) Single-eigensystem cusp/Waldspurger positivity for ternary-theta proxies on 𝔐, and termwise recipe lattices on the square class → `Z59_WALDS.md` Thm W1, Lemma W0, §6.1 (PROVED in scope; §3 z59). For p ∈ 𝒞₁(2N), a non-zero single-eigensystem restriction has g(p) ≠ 0 iff L(G_φ ⊗ χ_p, ½) ≠ 0 (z133 `notes/z133/SIGNATURE.md` §2, PROVED rel. §0, no extra anchor on squarefree units); only for valid g does this force R(p) > 0. The "every p" version is false at 13 explicit 𝒞₁-primes (six in 𝔐) for the tested conductor-84 twist; eventual failure only CONJECTURE (rational G_φ, residue-class CKRS refinement with a positive constant, not stated in CKRS). No prime-only sign or decoder. For a fixed nonunary cusp form nonzero on the squarefree progression, §§3–4 exclude small-multiplicity one-sided charges required on **all** squarefree `n≡1 mod M` in scope (PROVED rel. §0); prime-only decoders are not excluded.
* (z59) Local means / dead moduli as a proof device for (MS⁺) → `Z59_MSPLUS.md` Thm 1, Remark 2.3 (the fixed-Q leading coefficient is Jacobi-blind; R₈ has the same odd local factors and half the coefficient; Assessment that these leading means alone are no route; square-sensitive main terms and other density inputs are not excluded). Unconditional closure-based reductions between (MS) and (MS⁺) (products, divisors, q²-scaling) fail (CERTIFIED examples); witness-shape-conditioned reductions are not excluded.
* (z59) Inheritance / numerator ladder / ET dilation as a source of Type II solutions at primes → `Z59_CONV2.md` Prop 4.1 (PROVED: no descent into a prime within equation-scaling transports). Non-monomial or adaptive maps are not excluded.
* (z59) "Some prime factor of N_ρ = (p + ρ)/4 escapes the quadratic kernel ⟹ ρ works" → `Z59_CONVO.md` §4 (refuted by 4545 and at p = 8 803 369; CERTIFIED). Other bounded-order character arguments are not excluded.
* (z59) Tryhard routes for pointwise (★) / Type II (least non-residue, near-squares, Pell / norm forms, Vieta, prime witnesses, Zagier-type involutions, fixed small C, short-interval divisor sums) → `Z59_MSPF.md` §3, `Z59_CONVO.md` §7 (Assessment: failed attempts, *not* barriers). MSPF's (★) attempts stop at "some n + k has a divisor ≡ −1 (mod 4k)". CONVO's full Type II attempts stop at the ratio criterion: for some j ≥ 0, (p + 3)/4 + j has positive divisors a, b with ab dividing it and a + b ≡ 0 (mod 4j + 3). These are related tied-divisor problems, not the same positivity statement.
* (z60, updated z117) Fixed-level theta-class signed minorants (finite real combinations of positive-lattice theta series plus cusp forms) in weight 3/2 (one or finitely many quadratic ψ) and weight ≥ 5/2 (one ψ) as an escape from T1 → `Z60_SIGNED.md` S1–S3 (PROVED rel. cited inputs; §3 z60): either the proxy is eventually negative at all 𝒞₁-primes, or only Gauss-exceptional components survive on squarefree 𝒞₁. (z133 `notes/z133/SIGNATURE.md` §§5–7, PROVED rel. §0): the common negative-prime test in §3 above covers nonquadratic mixtures too; this does not classify general polynomial-growth objects. (z117 `notes/z117/CAT4.md` §§7, 13, PROVED rel. cited inputs:) under signed T1, fixed-level mixed-`ψ` weight `k/2` (odd `k ≥ 5`) proxies with `e = (E_ψ(1))_ψ ≠ 0` are eventually strictly negative on a further reduced progression inside `1 mod M` (`840 | M`) even with fixed cusp additions (`e = 0` kills genus on the local unit-square class; pure half-integral cusp remains open), and no fixed finite real-valued sum of genuine positive integral-weight holomorphic `Γ₁(N)` coefficient sequences is positive at every sufficiently large `p ≡ 1 (840)` (preserving `AUTOMORPH` B1's polynomial-weighted divisor sums); multi-eigensystem support proxies are not dead (S5: cancellation is avoidable; missing are non-degeneracy and a validity mechanism).
* (z60) A p-independent "branch A fails up to X ⟹ branch B fires by g(X)" law for U_II → `Z60_LOPEZ.md` Prop D (PROVED in the modulus coordinate, CONDITIONAL on Dickson in the shift / middle-letter coordinates). Adaptive links not excluded.
* (z60) Bounded congruence covers / fixed witness menus for (MS⁺₁₀₅)-type or López statements → `Z60_MS105T.md` §§3–4, `Z60_LOPEZT.md` Lemma 1.2 (PROVED; prior `Z55_HCF` Thm 3.1). Unconditional good × good closure and scaling ascent → refuted (2929 = 29·101; 12 538 801; `Z60_MS105.md` §5, CERTIFIED); conditional gluing / descent not excluded.
* (z60) Positive-density algebraic zero families along non-square univariate polynomials (as a disproof route for (MS⁺₁₀₅)) → `Z60_MS105.md` Thm 3 (PROVED: density 0). Density-zero and sporadic zero families remain possible.
* (z60) Ring-class / class-number / small-prime-splitting information in one field ℚ(√(−Cp)) → `Z60_RAYCLASS.md` Props 3.1–3.2, 5.1 (PROVED; for p ∤ 4C, on all ideals coprime to modulus and conductor, ring classes give only the visible layer GV_C, which every non-square has). Not all class-group methods; information on the divisor set of a fixed β and cross-field data are not excluded.
* (z60) Weil-completion (Fourier-ℓ¹) or modular-surface minorants for the single-orbit encoding → `Z60_DYNAMICS.md` Prop 3 / Cor 3, Prop 4′ (PROVED); rate-based margins CONDITIONAL-constrained (Prop 4). Target-specific cancellation not excluded.
* (z60) Worst-case Deligne certificates in the Γ(4C) trace identity → `Z60_TRACE.md` Cor 4.3 (necessary alignment condition, CONDITIONAL on Lemma 3; finite non-firing evidence at C = 2, 3). Not a theorem that spectral positivity is impossible.
* (z60) Tryhard re-derivations (López union via Type I/II parametrisations, coverings, explicit / prime / composite witnesses, counting; MS105 via character expansion, small shifts, quadratic fields, factoring n) → `Z60_LOPEZT.md` §3, `Z60_MS105T.md` §5 (Assessments: failed attempts, *not* barriers, beyond the fixed-menu lemmas).
* (z72–z74) Fixed-shift denominator windows and slot transfers → explicit certified misses: root-eligible shifts: 9565921 misses at 11 and 23 but hits at 47; 6206649121 misses at all three (`SIGNED_ROOT_TRANSFER.md`); one-slot repairs of a scaled donor (`Z74_ONE_SLOT.md`); divisor shifts 4D−1, D | (p−1)/4: 214729 (`DIVISOR_SHIFT_CERTIFICATE.md`), infinitely many under Dickson (`DIVISOR_SHIFT_DOUBLE_MISS.md`); CF-selected and factor-of-Q menus (`CF_SHIFT_SLOTS.md`, `SIGNED_FACTOR_TRANSFER.md`, e.g. 1711921); also `SIGNED_TWO_SHIFTS.md`. The positive successes are ET classes.
* (z74) Fixed finite polynomial formula menus. Not excluded: remainders (`PELL_REMAINDER_SELECTOR.md`), divisor choice and growing menus. With Pell data alone, every prime of a computable unit-square class misses (`PELL_ES_MENU_NOGO.md`; multiple integral witnesses: `PELL_ES_MULTI_MENU.md`). With Gaussian + integral Pell data, relative density one of the primes on a progression misses (`GAUSSIAN_PELL_MENU.md`). For rational menus with one integral witness, density-one prime misses are only CONDITIONAL on Hooley Conj. 1 (`PELL_RATIONAL_MENU_AUDIT.md`).
* (z73–z74, updated z75) Logic constructions and boundaries → iterating an *unmodified* Noetherian four-square Lagrange end extension fails because Lagrange forces the dyadic kernel J = ⋂ 2ⁿD to be idempotent (`J² = J`), so U⁻¹D cannot be Noetherian once BCM adds a common multiple (`notes/z75/BCM4_QR.md` §1; bypassed in `notes/z75/BCM4_PUSH2.md` via twisted dyadic-axis end extensions). On the TS circle `x²+y² = s`, the explicit nonconstant unramified 2-torsion Brauer class `(s, x)` blocks the constant-lifting hypothesis of the QR extension lemma (`BCM4_PUSH2.md` §5). Parameter-free Pell-window induction W₂ fails in the z74 PID, 5-square BCM and collection models (`IE1_ES.md`), and a full-QR PID with L(D) still fails least search for v² ≡ ct (mod P) (`IE1_PUSH2.md`). Earlier z73–z74 notes (hulls, Puiseux, signed Pell⁻ fibres) in `LOGIC_BCM_HULL_AND_ODD.md`, `LOGIC_COLLECTION.md`, `LOGIC_SIGNED_PELL_FIBER.md`.
* (z75) Scoped proof-paradigm barriers (`notes/z75/PROOF_WILD.md`, `PROOF_WILD2.md`) → single-pivot continuant folds form only a matching on length-3 words (rational overlaps still fail at 2521); signed divisor-cycle forcing fails at every r ≤ 2p for 193, 2521, 3361, 5569, 9601; signed two-endpoint switches from t+1 | p−1 miss 1,269,241; power-sparse core catalogues (e.g. a^m ± b^m with a > b ≥ 1, m ≥ 3; α ≤ 2/3) yield growing-core (S) certificates on relative density 0 of primes even with arbitrary multipliers and polynomial borrowing; flat Stepanov character-jet masks on XY = 1 for 1 ≤ m < p require exact linear degree D_m = ((p−1)/2)(2⌈m/2⌉ − 1).
* (z75) Three frozen generative class-map tests (`data/z70/xreview/REVIEW_GEN.md`) → closed non-universal (`notes/z75/CONJS_GEN.md` §2; mixed's 208 vs 152.75 fresh-window excess is explained by Prop 3's explicit c = 1 form certificate |β| = α − 1, α ≡ −1 mod 4d).
* (z75–z76) Bounded-exponent open descent & square Kummer covers (`DISPROOF_OBSTRUCT.md`, `DISPROOF_DEEP.md` §3, Opus-reviewed) → moving-denominator patch defeats all `Br(V)[m]` / exponent-`m` geometric covers on `S°, X°, U°` (`s ≠ 1` for `k=4`, `s ∉ {1,2}` for `k=8`); unrestricted BM upstairs inherits downstairs 2-power-conductor reconstruction.
* (z75–z76) Fixed-`c` Type II fibres `Y_{n,c}` (`DISPROOF_PUSH2.md`, `DISPROOF_DEEP.md` §§1–2, Opus-reviewed) → non-BM sterile at `c ≈ p^{2/3}` (`M(j)`), at all even `c ≥ 2` for `n = c² + 1` (Vieta descent), at some `c ≍ n^{1/3+ε}` for every large odd nonsquare, and at prescribed `⌊(log n)^A⌋` (`A > 3`) for density-1 primes (none implies a Type II zero).
* (z76) `alpo.ge/remark.pdf` transfer limits (`ALPO_TRANSFER.md`, Opus-reviewed) → path-quadric norm sharp at `t = 1` (odd `k ≥ 3`), `tr(A^{2j}) = 2N₂`, missing-frequency Gram lemma, and stable-range (`rank L_i ≥ s_i + 3`) common-square transport renders T1-respecting positive representation determinants sterile on `n ≡ 1 (8M)` (signed/coupled theta towers not closed).
* (z76) Unmodified z75 twisted BCM successor fails prime QR at 3 or 5 (`QR_TS_BCM.md` §5; repaired in §4).
* (z77) Two-prime square-sieve Cauchy model below 4/13 & short-witness primorial sharpness (`notes/z77/ANALYTIC_413.md`, Opus-reviewed) → hypothetical termwise `W^{1/2}` kernel majorant caps at `4/13` (Assessment: `n^{1/20}` deficit at `θ = 3/10`, not a general signed-mean barrier); on a primorial fibre in every long interval, even all short noncoprime endpoint pairs leave `O((log H)^{2/3}/(log log H)^{1/3})` short witnesses at z75 all-integer height (does not rule out loss-free zero bounds).
* (z77) Unchanged z76 BCM successor fails TS and `L(Div)`; ordinary-only rotations fail at a forced nonstandard circle class (`notes/z77/IE1_NONPID.md` §§2, 5, Opus-reviewed); polynomial-input fixed-`c` **non-BM** sterile fibres have density 0 (`KUMMER_FIBRES.md`).
* (z78) Signed prime-pair square-sieve Cauchy using only row-size, complete-Fourier and CRT information (`notes/z78/ANALYTIC_WILD.md` §§1, 6, Opus-reviewed) → shared mock rows give a lower-bound obstruction below 3/10 (not an upper bound, and not a barrier to attaining 3/10); absolute values on the genuine completed off-diagonal lose to the many stationary dual frequencies; the z75 cap deletion budget has an adaptive-window entropy floor and the fixed disjoint cap menus leave an explicit residue-class intersection (§§2–3, 15); MPZ-type smooth-moduli level cannot supply the depth needed for θ > 3/4 by direct full Bonferroni transfer in the fixed-band cubic-supply model (§10).
* (z78) Bounded menus of rational-function ES triples on `(4^m−1)2^s+1` cores (`notes/z78/PROTH_RIGIDITY.md`, Opus-reviewed) → for bounded positive `(P, L, K)` only finitely many m admit a menu of ≤ K rational-function triples covering the entire eventual core `s = PLj` (Siegel + Mordell–Schinzel + van der Waerden); the sparse analogue fails for `3 ∤ B`; the shifted-letter cutoff/modulus obstruction (`PROTH_ALLM.md` §8) is for the §8 hybrid certificate class along an explicit sequence of m. The core for arbitrary m is open.
* (z78) Obstructions beyond coordinate Brauer at the actual failures 8/131, 8/241, and solution transport (`notes/z78/WILD_ES.md` Thms C, C.2, J, Opus-reviewed) → at each of 8/131 and 8/241, for fixed `5 ∤ M` and ramification bound b, a positive outer-integral adele passes upstairs `Br[M]` on twists of covers satisfying the marked tame reduction condition at the specified 5-adic cusp (not all covers); on the four-line open, nonconstant finite-étale-preprocessed maps give only identity/swap on positive integral inputs at fixed n and no positive integral move to a larger prime; on the further deletion the modular result excludes balanced or expanding dominant correspondences for `k = 4, 8`, `p > n`, `p ≡ 1 (4)` (strict degree loss is not excluded).
* (z78) Integer port of the F₃[T] endpoint elimination at `r = 17`, `x = 5` (`notes/z78/R17_ENDPOINT.md` §§2–4, Opus-reviewed) → the identities port for P, but positivity leaves an integer carry `I ≥ 1` (not a forced leading coefficient) and Q has a moving denominator `e`; what survives: a P hit with `17^L ≥ 10⁶` needs `e ≤ 466(rN)^{1/4}`, ineffective Subspace finiteness of hit levels per fixed square class (of `de` for P, of `d` for Q). The small-`de` exclusion is superseded by a uniform ceiling for both boxes (z99, PROVED rel. explicit integer abc, `notes/z99/ENDPOINT.md` §1; §7 item 9). The exact-level P-centre language at 17 is non-regular (`notes/z78/R17_PUSH.md` §2).
* (z78) Logic (`notes/z78/IE1_UNITS.md` §§3, 8, 10–12, Opus-reviewed) → end extensions cannot repair an old bounded miss (only invalidate a successor premise at a new height); weak-arrow joint fillability fails even with normality + Lagrange; pointwise cofinality of witnesses is insufficient for a successor-closed window; `L(Div)` fails in the BCM+TS tower by the axis-divisor argument (not a general incompatibility).
* (z79) Optimized Selberg-square product-law sieve & signed-shift Plancherel coherence (`notes/z79/ANALYTIC_PUSH.md` §§1, 7, Opus-reviewed) → any multilinear Selberg square on an independent Bernoulli CRT fibre with same-band pivot log-size `≍ t`, `p_i ≤ p_* < 1` uniformly, log-product `O(λ)` and supply `≪ t^d` stops at `O(λ^{d/(d+1)})` (even granting exact cross terms, EH or smooth level); keeping all shift signs via discrete Plancherel leaves Fejér-coherent square-root differences `|a| ≪ HJ/W` (`6/19` pre-triangle wall still uncrossed); single-valuation planting ports to Gallagher polynomial height without removing `√(log log R)` (§3).
* (z79) Squarefree-primorial slice covariance & reflected-product gluing (`notes/z79/LOWER_TAIL.md` §8, `PROTH_ALLM.md` §§6–7, `WILD_ES.md` §5, `R17_ALLDEPTH.md`, Opus-reviewed) → squarefree `Q` fails nonpositive cross-`d` covariance at gap 9 (`φ(9)/φ(3)=3`; repaired on the finer `lcm(Q,1..⌊B⌋)` fibre for gaps whose odd parts divide the base, not mixtures); for odd prime `p ≠ 3` of odd `ord_p(2)`, no rational product of `1+2^a W^t` takes 1 at `W=1` and −1 at `ζ_p`, and for `p ≡ 7(8)` odd powers `p^r` fail the single-divisor sign test; `F(j) = 2j²` has zero `U₇` words; `ℤ₁₇` local congruences alone admit Q solutions at `x = 5` at every odd level.
* (z80, PROVED; `notes/z80/BEYOND_34.md` §§12–13,15–16; `notes/z80/JUGULAR_COVER.md` H–J) With all `r−1|L`, synchronized squarefree subset products yield at most `2^{τ(L)}` classes; full QB support forces `log L ≫ log U·log₂U`, not a lower bound on e*. The order for log synchronization cost is attained in z128 `notes/z128/SMALL.md` §§2,5–8 (Assessment on this method; bounds PROVED rel. §0). For §15's prescribed large-slot menus (`L≤U^C`, fixed D≥2), even adaptive choice among input-independent menus cannot satisfy `⌈5D+10⌉` slots simultaneously for almost all primes on the selected thin profiles on a subsequence; not a no-go for fewer contacts or small generators. Conditioning preserves the §13 comparison bound up to 1+o(1); the separate unconditioned §16 integer-CRT law has exact marginals at all `Q≤N^{A₀}` (fixed A₀>0) and balanced audited ES-class avoider mass **at least** `exp(−C_{A₀}(log N)^{3/4})`, not an interval count. The two bounded-height packet families form a finite congruence union: per Mordell prime class miss density `exp(−(log T)^{1+o(1)})`, finite-range **upper** estimate with exponent 1/2 (§4 anatomy).
* (z80, PROVED; `notes/z80/R_BELOW_619.md` §§1.3–1.4,5.1,5.3–5.6) At `n=4P¹⁹`, after signed D-pooling the **absolute** common-integer cost is `≍W/P` vs budget `W/P²`; after four-prime completion the near-zero primitive-frequency **absolute** cost is `≍W` over the plateau, not a lower bound on the signed sum. Switching two-letter charts still costs period exponent 2/3 at the equilateral point. The unconditional BC tiles cover only a patch of the central triangle (§5.5).
* (z80, `notes/z80/ES_JUGULAR.md` §§1,3,6,10; `notes/z80/EXTREME.md` §§1,8,12) PROVED: at a prime 1 mod 8 every odd nonresidue reaches the least nonresidue, not necessarily reciprocally; negative-prime-factor recursion can freeze at an isolated neutral word (CERTIFIED example 113,035,442,521; infinitude CONDITIONAL on Dickson). CERTIFIED: no nontrivial affine-linear relation mod 24 among the §6 columns after forced factors, not a general parity no-go. PROVED: modular word reductions alone test congruence, not entry equality; the all-even coordinate 2-power tower on the specified open detects signed solutions, all six mixed signs occur at 8/131 and 8/241; restricting smallest denominators to factors below the §1 smoothness threshold misses almost all primes. EVIDENCE: the unfitted fixed-window model underpredicts the observed gap records.
* (z80, PROVED; `notes/z80/IE1_SPLIT.md` §§10–14,16–17; `notes/z80/PROTH_CORE.md` §§6,10) The scalar-content pullback obstructs IE₁⁻ over a non-initial PA subring; separately IOpen+Bézout+BCM+L(Div) requires pure-divisor windows at each prime. In the true-arithmetic geometric towers there is a smaller failing prime below each positive nonscalar (no numerical least failure CONDITIONAL on ES in ℕ); external finite cofactor paths to the least QNR fail from the §14 seed at the second modulus, not a coded-path separation. Scalar-factor-conservative elementary-coefficient unions with a persistent positive nonscalar below a scalar fail the limit factorial test. For fixed m the gcd rule misses positive multiples of lcm(2m+1,P₉); for m>11 with m≡11 mod τ of §6 the residual class is not contained in the unshifted core.
* (z81, PROVED; `notes/z81/CAP_ZERO.md` §2) On Thm T's thin profiles and under its support/height ceilings, a fixed cap cannot uniformly pay unbounded mean exponents on large support primes, even with unrestricted cofactor factorizations and small deterministic slots.
* (z81, PROVED; `notes/z81/CAP_ZERO.md` §2) Prescribing carrier `s` in the single-target construction can force cap `≫ log₂s`.
* (z81, PROVED fixed-`x` example; `notes/z81/CAP_ZERO.md` §§3,7; **z82 `CAP_TO_ES.md` Thms A–C, I–J**) At `p=2521, x=633`, `r=3` admits no integral completion preserving `x` (extended to every fixed `x+3j` menu CONDITIONAL on Dickson); globally, the Markoff split/merge pivot group has minimum local denominator exponent `max(0,b−a)` for `s∤Mn` and share valuations `(−a,−a,b)` with `a≥0,b>0` (trapping unlinked §7 jumps and the §1 cubic packets; the `s=2` obstruction on `W` is separate, Thm I) and an Archimedean normal-form invariant, and the §2 mixed words preserve a seed pair's ratio being square outside `S` (all `s∈S` above `H=p(p+3)/6` at prime `p≡1 (4)`), excluding positive integral endpoints. (z113 `notes/z113/HSUPPLY.md`, BARRIER-SCOPED + METHOD-CX, Opus-reviewed) For prime `p≡1 (4)` the §10 criterion (steps 1–3) decides pivot payment of any positive rational triple for `4/p`: RAW §14 with `H>p/4` or its Type I mate (PROVED, elementary); an unweighted RAW launch has only the Type II exit. A paying doubled-launch reflection orbit is alone at its period at each such p and in its real field except at `O_ε(X^{3/4+ε})` such primes `p≤X` (PROVED rel. divisor bound; Baker–Wüstholz for slot heights). p-weighted launches with arbitrarily high H exist at every `p≡1 (4)`, also at 8/131 and 8/241 (rel. Dirichlet), but are not RAW's test. CERTIFIED (§§6,12–13, Python with independent Opus checks): at 66529 the component of 1 misses ES slots; at 57241 one slot/ray switch cannot pay from the §12 orbit but two can; at 101641 one orbit is isolated under such switches within §13’s dyadically integral, centred `d>0` union only. PROVED (§11): two unconstrained slot resplits reach any target trivially.
* (z81, PROVED; `notes/z81/SPECIFIC_CLASS.md` §4; **z82 `BEYOND_34.md` B, H, T, F, S**) With certificate budget `rad(lcm_q d_q) ≤ X^C`, the certifiable fraction for `−1` tends to zero in integer probability for `b_*<b<log 3`, `b_*=log 3/(1+log 3)`; for B's private-letter truncation in its range (`d>0,u+d<1`), `−log V_X=L^{d+o(1)}` on integers (`d≤2/3` at polynomial level; not a barrier for full windows); Henriot 2014 New Thm 5 already loses `exp(−k log k+O(k))` at `F=1`; continuous absolute-Fourier torus mean in `j` directions is bounded below by `(2 sin v/π)^j`, with base `.470516…`; prime-window Parseval defect can be `≪q^{-2/5}` while missing `−1`; the positive centered `v`th moment of `R(p)` is `≥L^{2^v−1−o_v(1)}` at fixed `v≥2` on `p≡1 (840)` via the classical `u=1` spike; a different fixed letter gives the same lower bound after any fixed coordinate floor (while balanced central-triangle trimming gives Lenstra bounded vertex degrees).
* (z81 `notes/z81/GAP_ES.md` §10; z82 `BEYOND_34.md` §9.4; z127 `notes/z127/LEAST.md` §§1–3 and `notes/z127/BANK.md` §§1–6, PROVED rel. inputs in §5 above, Opus reviews) At primes p≡1 (4), effectively `K_gen ≤ K_sub ≪_ε p^{1/(4√e)+ε}`, superseding z116’s p-powers; even full unit generation at some such window for sufficiently large p (no effective onset claimed). At 2521, k=11, 211 generates but the funded ratios miss −1 (z81 `notes/z81/CAP_ZERO.md` §3, `notes/z127/BANK.md` §6). (`K_sub ≪ log²p` PROVED rel. Lean-checked Dirichlet GRH by least-prime Chebotarev for the biquadratic field). Neither is a bound for g.
* (z81, PROVED; `notes/z81/GEOM_COMB.md` §2) For any `J,B` there exist `J` fixed, nonprescribed shifts simultaneously missing at infinitely many soluble primes `1 mod 840`, each with a QNR letter generating `−1` but requiring `|u+v|>B` in the theorem's notation; not a failed prefix.
* (z81, PROVED; `notes/z81/GEOM_COMB.md` §§7–8) For fixed `α>0`, `0<δ≤1`, gaps `k≥X^δ` with `P⁺(k)≤(log X)^α` occur on at most `X^{1−η+o(1)}` primes in `(X,2X]`; on primes `1 mod 4` there the largest smooth actual gap has `log K · log₃X/(log₂X)² → 2α` in probability.
* (z81, PROVED; `notes/z81/GEOM_COMB.md` §10) Target-specific Euclidean transference in Type II divisor groups has optimal linear order in dimension, not a universal dimension-free constant.
* (z81, PROVED; `notes/z81/GAP_ES.md` §12) For each fixed nonzero rational `h`, the resulting `k=3,7` slice polynomial is an absolutely irreducible quartic.
* (z81, PROVED; `notes/z81/B2_DUALITY.md` §2) One-negative seeds stay one-negative under proper chords/tangents with finite nonzero residual intersections on `S_p`; Law C's quaternion identity requires three distinct intersections.
* (z91, `notes/z91/HEIGHT.md` §§1–4) PROVED rel. PNT in fixed progressions: at relative density one among primes p in `(X,2X]`, `p≡1 (840)`, `(11/p)=−1`, one can have `⌊X^.04⌋` signed seeds e with neither divisor test at any odd `r`, `er²<p`. PROVED rel. Lean-checked integer abc (z99 `notes/z99/LIT_UPDATE.md` §1; unrefereed): even there both windows are simultaneously squarefree with the predicted local density up to `r≤p^.4` (no evaluated onset). Not all levels or the least seed.
* (z90, `notes/z90/BRIDGE.md` §§20–29) Enlarging the divisors inherited from congruent-number twists does not by itself select a pair. PROVED rel. Tian Thm 1.3/Lemma 5.1 (rank one, point existence), elliptic descent and reduction: on `3049·31` the row `K=770` has (1,154) but no marked triangle inherits a winning pair (7 lost globally despite local solubility); adjoining 29569 restores 154. CONDITIONAL on two-quadratic Schinzel H (§28): even a single twist admitting every candidate pair price leaves the matching test equivalent to ES(p).
* (z81, PROVED; `notes/z81/B2_DUALITY.md` §§3,7) At primes `p≡1 (4)`, the positive-rank plane section `x+y−z=p(p²+3)/4` has no positive integral point (`den z≡3 mod 4` at positive points of odd joint denominator); the rank-≥2 deformation passes inherited BM and has a positive point of prime joint denominator (not a capped square).
* (z81, PROVED; `notes/z81/B2_DUALITY.md` §4) For positive integral outer seed letters `≤H` and `p>3·10⁷H⁹`, integral positive words on the Lyness fibre are the seed or its immediate neighbours up to reversal.
* (z81, CERTIFIED; `notes/z81/B2_DUALITY.md` §9) At `183,783,601` the alternating walk freezes at both least-QNR starts even with composite divisors (not the z82 `WALKS_FIBRES` §1 one-way graph, which escapes here); infinitely many such primes CONDITIONAL on Dickson.
* (z81, PROVED; `notes/z81/FAREY_PROOF.md` §§14–15) No power cut about an infinite generator in a discretely ordered Bézout ring with integer division carries BCM; in Dirichlet-line power cuts, `Th(n)` iff `n∈C` for `n≥0`.
* (z81, PROVED; `notes/z81/S_U7_FORCE.md` §6) Real-only ring-class menus attain abelian exponent `2^r`, ruling out a uniform 4-bound for arbitrary menus; a common odd ramified prime still caps it at 4.
* (z82, PROVED; `notes/z82/CAP_CONST.md` C, L, UB, UP, J, P, PM, §§4,8) Polynomial-budget whole-avoider single-`f` CRT majorants for cap `E` (resp. linked non-square `v_s(den z)≤d₀`) cap sharply at `(E+3)/(E+4)` (resp. `(d₀+3)/(d₀+4)`); the ordinary prime-modulus large sieve gives no fixed power saving at `E≤(log₂N)^{1+o(1)}` and loses to composite `f=kℓ` in `log λ≤E=o(√λ)`; P/PM give a vanishing carrier fraction for a linear-in-`U` supply of partial-order donors at their specified small-/medium-prime and height budgets (PM: `K H₂(α)<1`); HC `j=1` is empty and fixed-`p` cubic carriers obey `s≪p⁶`.
* (z82, PROVED; `notes/z82/FAREY_IE1.md` §§6–12) Full Farey, `Th(n)` at every modulus, and proper Gauss reduction of all positive definite integral binary forms no longer separate `IOpen+Bézout+(Sep)+Lag+Dirichlet+full PW+factorial strings` from `IE₁⁻` (`T_F ⊭ ES`, fails BCM); CONDITIONAL on host ES at infinite `P`, a signed `IOpen+Bézout` PA-host subring with `Th(P)` and `¬ES(P)` must omit some `j≤⌊√P⌋` with `1/j` separated from its real closure.
* (z82, PROVED; `notes/z82/BCM_LDIV.md` §§1–3,6–8) One `T_g` schedule fails least search at squarefree `h`, another passes that test via squarefree scalar residue codes but fails at `h²` (formulas in z82 digest). In pointed elementary copies of the separate z78 BCM+QR+TS tower, even in convex subrings containing `P`, plain divisor successors fail below any BCM bound there at `P`. For proper end-initial `D` in an integer part `R`, an all-old multiple `H>0` and plain successors for `H²` force `v(g−1)` coinitial in positive values for normalized divisors, of infinite rational rank in `U*/F*`, `F=Frac D`, `U=(D∖{0})⁻¹R[1/H]`.
* (z82, PROVED/Assessment; `notes/z82/GAP11_JLL.md` §9) Averaged-`d` dispersion reaches positive level `θ+2ν<1/2` for Type I AP discrepancies on `k=3` failures, but Assessment: the worst-case termwise JLL frame expansion pays up to `2T log D` in extra log modulus, blocking unchanged invocation of JLL 6.3 for thin-sequence Type II.
* (z82, PROVED/CERTIFIED; `notes/z82/WALKS_FIBRES.md` §§1–11) Full composite-divisor `(S)` closure exceeds `(log p)^{A₀}` for each fixed `A₀` at large primes `1 (24)` (Furstenberg ×2,×3; z83 `notes/z83/ES_JUGULAR.md` Thm A: in fact it is all nonresidues there); any closed **miss** at `1 (840)` must exceed 14,476. CERTIFIED by exhaustive FIFO: the full forward closure `R=QNR` at all primes `1 (840)` through `10⁶` (not a test of equality for the auxiliary doubling-orbit subset `C`). PROVED `≫X/log^{3/2}X` shortest-depth-1 and `≫_q X/log²X` shortest-depth-2 primes `1 (840)`, the latter at each sufficiently large fixed prime least nonresidue `q≡1 (840)` (arbitrary finite delay CONDITIONAL on Dickson); at primes `p≡1 (4)` on `S_p`, neither `b=(p+1)/2` nor `pb` ever appears in a positive integral solution (making `W=(b,pb,p/2)` optimal on `x=b`), no z81 first plane with `k>p` contains a positive integral point, and symmetric integer-weight planes / integral-auxiliary chords through `Q` obey explicit height bounds on `k`.
* (z83, PROVED; `notes/z83/BEYOND34_MOMENTS.md` V, W, T, D, Q) V (rel. internal finite comparison): for each fixed `A₀>0`, finite numerator-four window family (both certificate types) and common period containing the tested moduli, some law on units `1 (4)` has exact uniform-fibre marginals at every `Q≤X^{A₀}` and whole-void mass `≥exp(−CW)` with §5's rates. Upper attainment for a choice of family; no prime lower bound. W: model floor `exp(−CL^{2/3})` for native square-excluding endpoint/pair charts on units `1 (24)` (incl. `(★)`, `U₇`, opposite-colour words). T: prime upper tail for the least good interior middle letter at `1 (24)`, exponent `min((1+α)/2,2/3)` at `K=exp(L^α)`, fixed `0<α<1`; sharp for good-sign fixed-`(t,x)` endpoint charts only. D: all three balanced-box periods exceed `p^{.58}`; on the interior patch `J` dyad-realized distinct pairs carry only `O(X^{−c})` Haar pair mass. This defeats unsigned cellwise comparison, not signed dispersion. Q: a dyad reweighting keeps the exact prime-bit table on the specified shifts but violates (M)/(DR); not a nonimplication from global prime-tuples hypotheses.
* (z83, PROVED; `notes/z83/CAP_POINTWISE.md` M, S, N) Cap sieves and menus: M's light, one-pivot partition (`f=kℓ≤ℓ^β`, polynomially bounded primes, charged level `O(log N)`, §1 cap ranges) gives whole-avoider majorants no better saving order than one band. Neutral words can miss with all support in S's prescribed `k`-prime `[Y,2Y]` menu (`max(k,E)≤c log log Y`), or at arbitrarily large hard primes of least nonresidue `q` with N's adaptive budget (at most `t` participating primes `≤q^{A₀}`, `(E+1)t≤c(A₀)log log q`). Neither bounds `e*` below.
* (z83, PROVED/Assessment; `notes/z83/THIN_DISP.md` W, I, §§5–9, `notes/z83/G11_OMEGA2.md` §§4,8,10) Two-shift roots `(−3,−7)`: fixed-residue beyond-BV theorems (BFI, Maynard II, Lichtman, Pascadi) do not apply to the CRT residue; Maynard III Thm 1.2 reaches `.50098` in the exhibited split rectangle (`840d₃d₇=q₁q₂q₃`, `840|q₁`, capacities `x^.38879,x^.041,x^.0712`, §6 weights), not on the full root list. W (rel. BV and S₂ (4.2) inferred from ABL §4's GRH-parameter branch, not a stated uniform lemma; no GRH used there): positive unspecified power level at the `−7` roots for `2^{ω(x₃)}B(x₃)`, not the indicator. I (rel. §4 inputs incl. rough moments from unrefereed JLL v2): the specified centered Type I sum is `o(X/log X)`; the one-sided rough Möbius bilinear bound (12) remains open. Zhang's literal tuple fails parity; Polymath8a fits the colours but not the established support (smoothness, dense divisibility, squarefree modulus). Flat class counts do not estimate the β-weighted square. Primitive-weight mass with at most two bad occurrences is `O(X(log log X)²/log^{3/2}X)`; the tested direct Pan charge on G11's A row exceeds its certified margin.
* (z83, PROVED; `notes/z83/IE1_DECIDER.md` §§3,12–15, `notes/z83/BCM_TS_LDIV.md` §§1–2,4,7–9, `notes/z83/U_TRAP.md` §§1,4–6) Logic architectures: see §3 for the coarse dyadic field obstruction. Whole-diagram odd-square specialization fails at `r²<P<(r+1)²`; the Pell loop lacks a quasipolynomial section or a semialgebraic one integral at every integer on a tail. On the smooth squarefree `h` there are square roots of `P` at each component in `C` but none modulo any subproduct `d>C` in the cut-bounded marking schedules (`T_Π`, `T_mix`); the quintic has no least hit. Distinct sparse-list tests exclude uniformly bounded relative degree, or solvable repair under the five-independent-input hypothesis (different polynomials). making every residue scalar collapses a power cut; Unit-preserving dilatations do not repair the z78 divisor gap, and the z82 residue/coinitial blueprint is realized by an `IOpen+BCM+TS` end tower that fails Bézout and successors; the pure-dyadic `T_pf` fails `DL` at `3^L`; z64's universal-ring-theory model fails a depth-one Pell-window theorem of `U`; a first-layer algebraic-floor hull omits ES at a host prime but lacks Bézout for `⌊√P⌋,⌊∛P⌋` (flat-menu compilation refuted); standard adversaries for every finite suite/menu characterize ES-countermodels of `U+Th_∀(ℕ,+,·,<)`, not bare nonprovability by this test.
* (z83, PROVED/CERTIFIED; `notes/z83/ES_JUGULAR.md` §§1–8) A: one-way closure from the least nonresidue saturates at all sufficiently large primes `1 (24)` and `1 (8)` with even `ordₚ(2)` (ineffective threshold); then `(S)` is exactly existence of `r,t≥2`, integer `m=(p+r+t)/(rt)≥2`, `(rt/p)=−1`. At large `17 (24)` nonsaturation is equivalent to a negative doubling orbit entirely above `2p/m₀`, `m₀` the first residue among 5,7,9. Coset scan CERTIFIED all `1 (24)` through `10⁹`; at `178481≡17 (24)` BFS misses 46 nonresidues, not ES. B: for primes `p>31`, `p≡1 (1680)`, three prime occurrences negative mod 31 in `(p+31)/4` force a window-31 Type II split (signed sum); 29 such marks `ℓ>31`, `ℓ≡3 (8)` force an odd-`C` word with outer letter 31 (unsigned product; 29 sharp with multiplicity for this test). C (rel. Dirichlet): each fixed-length program with finite open branches, defined rational arithmetic, signed division/remainder, normalized gcd/Bézout, compatible CRT, level-`Q` rational Farey/convergents, proper reduction with matrix of integral positive definite binary forms, and fixed-degree `DL` (register coefficients, `h>0`, root or escape) has a valid run with **all** outputs missing ES at every sufficiently large prime of some reduced progression inside `1 (840)`. Not arbitrary floors, four-square calls or variable-length lists. A square-root floor followed by one four-square query blocks square specialization of the full transcript, not every possible trap proof.
* (z84, `notes/z84/BUDGET_MULTI.md` Thms A,C,E,F, §§4–8) PROVED rel. the §1 sieve inputs: any fixed binary pattern occurs on the first `J` **forced** boxes, with a paid subgroup and full generation; unforced windows are not controlled. (z108 `notes/z108/SEEDS.md` §§2–5, PROVED rel. PNT/Mertens in fixed APs, BV and classical sieves) For fixed R,M and arbitrarily large selected first R prime nonresidues q, the offsets q and the first M windows containing each q can **all** miss, with `g=7`, at `≫ X/(log X)^{R(M+1)+3/2}` primes `1 mod 840` per large dyad. Not the stronger g-delay of z81 `GAP_ES` §2. (z84) CONDITIONAL on Dickson: a bounded first full hit need not bound the first sparse hit; for each sufficiently large prime `q` infinitely many `p≡1 (840)` of least nonresidue `q` have first even-`x` one-anchor hit finite but beyond `exp(c log q log log q)`. CERTIFIED: the distinct-negative-coset count test misses every strict Type II window (no `p` digit) of `3153419441929` (one full engine; 15 final candidates rechecked); not an actual-residue miss. (z103 `notes/z103/FOURIER.md` §§1–3,11; PROVED rel. Dirichlet) For every b≥1, actual hitting subboxes on 20b prime axes can pass joint odd-character Gram tests with isolated-row corrections on every block of ≤b axes. If *all proper* block tests pass on a hit, the hit must be a coprime complementary pair; counting distinct occupied classes by Sylow-2 fibre detects it. Strict improvements over all proper systems using only whole A and I windows thus require a II₁ hit (absent at 3361, CERTIFIED §11, Python and independent Opus replay). (z109 `notes/z109/WILD.md` §§1–6, PROVED rel. §0 inputs) For arbitrarily large prime B, `⌊B^.01⌋` initial nonresidues near `B^.96` can be independently switched on or off for the indicated small Type II classes; all off gives first good class minimum exactly B across all levels at selected soluble primes, not a record size for A alone.
* (z84, `notes/z84/CAP_TO_ZERO.md` §§2–4,7–8) PROVED: for fixed coprime `M,n>0`, rational functions giving positive root-linked packets at infinitely many integer parameters are constant (not a theorem for rational parameters). CONDITIONAL on Dickson: for fixed sufficiently small `ε>0` and each sufficiently large prime `q`, infinitely many hard `p≡1 (840)` of least nonresidue `q` miss all reduced numerators through `q^{4/3−ε}` at cap 1 (`q^{3/2−ε}` at cap 0); for almost all dyadic prime `q`, through `q^{2−ε}` even at slowly growing cap (§4). Unconditionally for fixed `D,E` and unbounded `q≡7 (16)`, infinitely many such `p` miss the static face through `exp(q^δ)` at cap `E` and all three faces at forced levels `m≤Dq` at cap `⌊q^γ⌋` (§8 sieve); not the whole prefix. (z86 `notes/z86/PAYMENT.md` A, PROVED rel. Mertens, BT, PNT) For each large prime q, integer `0≤E≤c√log₂ q`, `δ=exp(−A(E+1)²)` (A large, c small), infinitely many `p≡1 (840)` of least nonresidue q miss at cap E throughout `m≤Y=exp(q^δ)` (reduced residual numerator), on the static face and on both moving faces with one common signed digit above `4⌊Y⌋²`. Full-box version CONDITIONAL on Dickson. No size bound for p; not an obstruction to bounded cap without the cutoff.
* (z87 `notes/z87/SWITCH.md` §§2–4,7,10–12; PROVED rel. Siegel for curve claims) At fixed hard p, rational functions at integer parameters with linked bounded cap, `p∤x` and `x|y` force constant x,y. In §3's integral quintic packets, carrier degree ≤2 forces a fifth-power C and, at `C=1`, a trace conic; for either p-letter degree ≤4 is impossible. Vieta words as in §4 give no new odd carrier. No rational-map supply of infinitely many §10 core seeds from integral z86 `PAYMENT` C points. The §11 endpoint cannot beat cap two, and §12 excludes infinite chains with finitely many traces. Not a fixed-p lower bound on `e*`.
* (z84, `notes/z84/EGYPT_DESCENT.md` §§2–3,6–8) PROVED: the ordered four-term relaxation has odd cardinality for every `n`, its ES stratum even for odd `n`. CERTIFIED: none of 15 decorated F₂ menus gives a universal odd count; for each modulus `3,4,5,7,8`, none of 4096 sign characters is nonzero everywhere on either solution census (all, Type I or Type II). At 14 primes the **entire** 2-flip component of `(p,p,p,p)` has no mergeable node (first `1321`; in 𝔐 `14281,101641,104161,160441`; all 14 independently re-exhausted); (z116, PROVED computer-assisted, `notes/z116/HPARITY.md` §3, infinitude CONDITIONAL on Dickson) at primes `p=8m+1` this canonical 2-flip component attains its minimal 20 nodes iff `2m+1,4m+1,6m+1` are all prime, and is then barren. (z85, `notes/z85/DESCENT.md` §§2–4) CERTIFIED: pooling greedy and canonical seeds at `322030801` closes at 133 denominators, 78 four-term nodes, no three-term exit (signed-ratio engine, same-code Opus replay). CONDITIONAL on Schinzel H: at infinitely many soluble primes, even unbounded rounds of the fixed-width `C_K` pool with fixed guarded proposal menus and unrestricted two-term completions are trapped; only completed lists enlarge the pool, not failed guesses. Not all seeds or descent. (z86 `notes/z86/ESCAPE.md` §§2–5, PROVED rel. BV, semilinear and Selberg sieves, Mertens and z79 D₂) Even unbounded fans `4/p=1/x+(1+u)/y`, traversed either way from p and greedy seeds, trap on `≫_S R/log^{3/2} R` soluble primes `1 (840)` per dyad: even labels in fixed `S(T)≪T^α, α<1/8` through target level `p⁷`, chains above `p⁴`, unique p-multiple parent at `pN, N≤p⁴` (rules 1–3). (z87 `notes/z87/SIBLINGS.md` §1B; CERTIFIED, rank search, invariant and independent Opus replay) The different `ESCAPE` §7 ranked defect search fails at `152217035788476481` even allowing d=1 and all three face stops. ES holds there; allowing negative full payment escapes this trap (`SIBLINGS` §7), not a universal win. (z88 `notes/z88/OVERLAP.md` §5, CERTIFIED via lane + independent Opus replay) At `746711268909775849`, the rank-4 start `(a,b,u,d)=(19,75,4,89)` traps nonincreasing moves retaining one endpoint or d, even allowing transposition. A joint change succeeds. (z89 `notes/z89/PROOF.md` §9, CERTIFIED via lane + independent Astra replay) At `322030801`, among `p=mxy−x−y` words up to outer reversal including m=1, closure from outer-1 seeds under common outer or common middle letter reaches 8 of 69 words, none giving a five-slot hit; 45 good words elsewhere. Not the z86 fan graph.
* (z84, PROVED; `notes/z84/IE1_ALGO.md` §§3–4,9–11) With §10’s polynomial seed, normal stages with regular fraction fields, rational-side prime persistence and normalized cut pullback, monic root dilatations and single-prime scalar norm hypersurfaces cannot combine global `Q₂,₃` and `Th`; the vertical Brauer obstruction separately tests free vertical lines, not genuine conic repairs. The §4 valid-run trap for finite z83 rational-gate programs permits the true least QNR and fixed-dimensional LLL/SVP/CVP **outputs** (rel. BGW and the z83 trap; no traces or modular-root oracle). Rank-four countermodels: §3 and §4 item 18. (z101 `notes/z101/NONSCALAR.md` §7, PROVED rel. the specified pole valuations, Brauer kernels and z84 Gram-LLL) Adding only marked scalar Hamilton spheres still fails the `(−1,−3)` test; even all ordinary rational types (each stage finite) leave a nonstandard `r∈C` rigid in this inventory. A variable-type construction (§§14–19, CONDITIONAL on extended stage interfaces) serves Gram-LLL for right-stable quaternion lattices at scalar determinant coprime to `2αβ`, `α,β∈C⁺`, not arbitrary lattices. In contrast §§10–13 (PROVED rel. the chart inputs there) give a separate `IOpen+¬ES(P)` ring with every ordinary `r≥1` and nested line queries at `1+(6T)²`, but without Bézout. (z105 `notes/z105/CLOSURE.md` §§1–5,11,16–18; PROVED rel. z84 Gram-LLL, Brauer and fibre hypotheses there) With the indicated transverse input or Bézout/non-polynomial hypothesis, even all scalar-class twists of §16 miss a rank-eight test and a rank-sixteen unimodular one. The proposed lower-rank repairs and their inclusion in this inventory are CONDITIONAL on extended stage interfaces (§§6–10,12–15). No separation for `U` or `IE₁`.
* (z85, `notes/z85/FACTORS.md` C–D, §4) PROVED: no finite polynomial menu in m keeps the gap `o(m)` throughout `m≡10 (20)` at `n=m²−11`; unbounded first gaps there at prime values CONDITIONAL on Schinzel H. Literal `NEAR_SQUARE.md` Y10-S reverse inclusion false at `j=23` (rel. `MENU_STERILITY.md` Thm A); not a refutation of the twisted obstruction. (z86 `notes/z86/CARRY.md` §§1–3, PROVED) The `AB=p+2` comparison can require large reduced slope height H even with a cheap successful window: on `≫X/log^{3/2}X` inputs no moving I pair has `H≤p^{1/8−ε}` (rel. FHRSS 1.1(2), preprint); §3's prime pattern forces `p≤1000H²` in I and `p≤1000H³` in II excluding `(B,w,m)=(3,2,1)` (extra prime removes exception; infinitude CONDITIONAL on Dickson). Not window-size bounds.
* (z86, `notes/z86/WILD.md` §4) PROVED rel. ET 1.9, Dirichlet and z80 sterile-line inputs: for fixed prime `q≥83` or `q=73`, infinitely many soluble hard primes of least nonresidue q defeat any given finite polynomial list of negative HJ denominators of length ≤3. (z110 `notes/z110/FREE.md` §§1–6, PROVED rel. finite check and z79 prime transfer) For every fixed prime least nonresidue `q≥11` there are infinitely many soluble `p≡1 (840)` with finite least **positive rational** height of such a slope exceeding `exp((log p)^κ)`, fixed `0<κ<1/3`; §6’s simultaneous record-ratio splices from all polylog-height seeds need `Ω(log log p)` rounds. Not an exclusion of long walks or large seeds. CONDITIONAL on Dickson, also any finite list of single ES denominators `f(p)` with unrestricted completion **excluding** `f(P)=P D(P), D(0)=1/4` (corrected after Opus review). (z121, `notes/z121/REM.md` §3, PROVED rel. §0 inputs) For any fixed chain length one can fix the small bottom data (defect 5, excess 1, least nonresidue f), then for any H≥f exclude Type II payment with either terminal diagonal ≤H at infinitely many soluble primes. Odd Type II diagonal test only; `notes/z121/ESCAPE.md` §8 pays both types on this very family, II with large diagonals. (z88 `notes/z88/OVERLAP.md`, PROVED) At every sufficiently large hard p, each central label in OVERLAP §2's balanced box occurs in a signed matching word; no joint guarantee in one word (§§1–3, rel. Burgess, PNT, Mertens, Weil–Estermann and z86 continuation). In the different Type I rank construction at fixed u,L, a companion at the same right endpoint satisfying OVERLAP (13) exists iff `pu+L` has a divisor `H≡−1 mod 4uL` (López b=1 at L=1), independently of the cost label (OVERLAP §12, elementary; not all exits, notably p-divisible charge). At every **nonterminal** step of §10's chains any such H requires splitting V into factors `>p^.0009` (§13, chain supply rel. also to Bourgain–Garaev Thm 8).
* (z84, `notes/z84/SUMPROD_EXPAND.md` §§3–4A) PROVED: at a single `x`, half-cardinality, generation and `|R·R|=φ(k)−1` together need not hit (explicit Mordell-prime cells). CONDITIONAL on Dickson: the least PC and FC windows can both be finite and arbitrarily late (Prop D). (z92, `notes/z92/COVER.md` §2, CONDITIONAL on Dickson, rel. Dirichlet, `Z66_UCOVER` Thm T, ET 1.9): for arbitrarily long strips `3≤k≤T`, `k≡3 (4)`, both X and Y ratio boxes can miss −1 throughout, yet for every such k above a fixed cutoff both have size `≥k^{1−δ(k)}`, generate all units and project onto all units mod every `h|k`, `h≤k^{1−δ(k)}`, `δ(k)→0⁺`. PROVED (§3, rel. Mertens): this simultaneous box size requires `log T≪√log p`; no upper height bound on p. (z129, `notes/z129/WILD.md` §§1–5, PROVED rel. §0) For every sufficiently large prime ℓ and every prescribed T≥3ℓ, infinitely many soluble hard primes of least nonresidue ℓ avoid both oriented static prices through ℓ^{1/3−ε} at all negative levels ≤T (extending Z66 Thm T, not globally). Separately §4 forces many order-p levels of price 55 with restricted NF1 overlap, yet 19 pays. At 3049 no NF1 label r retains any prime of 278, the unique first-level minimizing cofactor (CERTIFIED, two Python engines, §5).
* (z84, `notes/z84/NONCRT_POINTWISE.md` §§2,5) Single-axis `1/τ(4Cp+1)` damping still spikes infinitely often (PROVED rel. PNT, Landau–Page, TZ). CERTIFIED 202-bit prime: 13,555 verified levels alone give `R_w≥18433/128>2M_w`, with `M_w<72` for the whole weighted panel; **not** a comparison with the unweighted BM main term.

* (z93, `notes/z93/DIRECT.md`) CERTIFIED (C++/Python and independent Opus replay, §§8–9): strict reciprocal chords through two one-odd `2/p` donors reach no all-even target at 5410441 or 1378441 even without type alignment; opposite critical traces at a shared level miss at 3361. PROVED (§10, rel. Burgess, fundamental lemma and Mertens): at large primes `p≡1 (8)`, matching all unit nonsquare classes of periods ≤⌊√p/8⌋ by earlier samples requires asymptotically balanced nonsquare masses of both signs, not a barrier to matching only ET classes. (z107 `notes/z107/POTENTIAL.md` §§2,6–12) CERTIFIED (z93 C++/Python plus independent Opus enumeration): at 59929 no one donor's lcm funds an ES triple. PROVED (§6, elementary; Dirichlet for infinitude): two donors can cancel an excess even outside their joint denominator bank. PROVED (rel. §9 sieve inputs): for each fixed bound on the odd parts away from p of individual assisting generators there are infinitely many hard primes where any exit by the §12 rule requires an already word-soluble level. Not an exclusion of general products with growing odd parts. (z108 `notes/z108/DONOR.md` §§2–7, PROVED rel. Linnik and PNT; CERTIFIED Python with independent Opus replay) Some planted pools require all `≫log p/log log p` donors for that anchor despite a huge shared odd excess; at 3361 the static odd-only test fails even with all 99 donors. Not a lower bound for arbitrary pools. (z109 `notes/z109/ANCHOR.md` §§1–5) PROVED rel. PNT and Linnik: infinitely many hard primes of least nonresidue `≫log p` admit a joint first-two-window jump at a moving Y anchor with power-sized level, legs and ratio, neither donor sufficient among those two. CERTIFIED at 12049 (Python and independent Opus lattice checks): no individual raw charge group recovers the exhibited output, though an individual lcm bank funds it.

* (z107 `notes/z107/LINES.md` §§4–9, PROVED rel. quaternion, ideal and §6 sieve inputs) Even pooling the §3 orders, nonparallel paid square-index turns miss `≍X/(log X)^{3/2}` hard primes in `(X,2X]`. Allowing arbitrary index recovers every Type II b=1 exit across seeds; no infinite-miss theorem for that union. The prime-source ceiling test with unrestricted root lifts recovers exactly Type II, not a way to force it.

* (z96, `notes/z96/CONV.md` §§2,4,6) CERTIFIED (Python and independent Opus replay): at 3529, one adversarial Type II tuple at every smaller odd nonsquare can avoid eight primes collectively meeting every ordinary target triple. Pooling the prime factors of the four letters plus p fails even with arbitrary reuse, not a barrier to well-chosen answers, new primes or a larger induction base. Shared-gap transport with one adversarial answer per eligible input fails separately at 2521; translating both denominators of `2/q` for `q<p` to obtain a Type I pair fails at 1801.

* (z98, `notes/z98/INDEX.md` §§9–11) CERTIFIED (Python and independent Opus replay): all 48 second marks after the last first mark at the least nonresidue miss the §8 exits at 2521. At 285121 both minimum-charge witnesses (E=5) fail repairs retaining either endpoint in the tested shells (Type II either slot, Type I squared slot only). Neither prime is an ES failure.

* (z99 `notes/z99/RECORDS.md` §§2–4) PROVED rel. z86 `WILD` §4 construction, ET 1.9, z80, Linnik and fixed-AP PNT: infinitely many soluble primes of least nonresidue 73 have arbitrarily many strict opposite-sign records with no payment through `c log p`, even allowing all dilations. CERTIFIED (Python and independent Opus C): at 2521 lifting restores payment but neither paid record has a two-negative ratio donor. At 12289 no paid record uses the signed rotation selection (§4, EVIDENCE, independent spot check). Neither separate search is refuted. PROVED (z102 `notes/z102/RECORD.md` §§10–13; z99 inputs plus Weil and upper linear sieve): even strict increases of `x/n` (a subsequence of records) can give `≫log p/log log p` successive unpaid `n=4` rows immediately before the first payment, with least nonresidue 73; a shorter-run variant excludes both reduced Type II endpoints being `≤c_ε F^{2−ε}`, F the first payment budget. For the almost-all and quantile results see `RECORD` §§18–21 (PROVED rel. §0 inputs). PROVED (z106 `notes/z106/PACKET.md` §§6–8, rel. Dirichlet GRH and §0 inputs): transferring two unpaid primes from balanced rows with ≤9 rough primes to a new unbalanced row can pay both, yet for each terminal K almost all constructed y lack any same-y determinant-one repair. The third full residue is not forced. (z108 `notes/z108/RECORD.md` §§1–8, PROVED rel. Burgess, explicit integer abc, PNT and Dirichlet) Small-charge unpaid fresh rows lose support on the specified reciprocal dual (whole terminal portion also rel. Lean-checked Dirichlet GRH, unrefereed). Under §7’s budget pooled payments need exact inverse-label balance; refactoring a repeated label pays on §8’s family, not automatically at a given prime. (z109 `notes/z109/PATH.md` §§2–10, PROVED rel. §3 inputs, multiplicative large sieve and Hoeffding) An unsigned cycle gives an exit at 51769. Long forced alternating cycles still admit no in-budget payment at `Y≍log p` on a constructed family; with extra funded labels, simultaneous jumps beyond Y are possible and require `≫log Y` distinct primes at the designated pivots among label-supported multipliers in (2).

* (z100 `notes/z100/MULTIPLE.md` §§1–3) CERTIFIED (Python/SymPy, independent Opus replay and elementary reduction): at 2521 and 3361 no two solutions at mp, neither scaled throughout by m, give an ES triple at p by reciprocal midpoint after scaling the fractions by m, for **any odd prime power m**. This does not exclude other multipliers or descent rules.

* (z102 `notes/z102/ROTATE.md` §§1–4,8–10) PROVED (rel. §0 inputs): on a short reflected mark `gcd(|L|,ρ,σ) ≪ ℓ^{1/2}p^{7/8}`; whole signed-coordinate square classes, even recombining both roots with small positive-character twists as in §4, miss on density one. CONDITIONAL (Schinzel H, Dirichlet, QR): for fixed K,n,J and slot counts, sufficiently large ℓ chosen afterwards, specified deficit-2 trials across all signed labels can defeat §8 bounded pooling. Not a barrier to payments using individual factors or other trials; see §13 for almost-all supply (PROVED rel. §0 inputs). (z108 `notes/z108/NORM.md` §§1–11) CONDITIONAL on Schinzel H, Dirichlet and QR: even fixing sufficiently large least nonresidue ℓ≡7 (12), all signed payments can require both arms arbitrarily large. PROVED rel. BV, PNT/Mertens in fixed APs and QR: on relative density one in each §11 progression a moving-prime payment at ℓ coexists with the four indicated Type II misses.

* (z104 `notes/z104/COMPLEMENT.md` §§13–15) PROVED (rel. Selberg 3/16, spherical spectral theory, reduction, Siegel–Walfisz and Brun–Titchmarsh): exact `QK²−pK−Qz²=1`, `p≤QK≤2p`, with odd squarefree `Q≤(log X)^γ` for fixed `0≤γ<2 log 2−1`, occurs at `o(X/log X)` primes in `(X,2X]`, even choosing Q adaptively. No such claim for unrestricted Q. Separate power-sparsity bounds hold for the §18 diagonal band with power-sized prepaid factor and §21 non-ratio central hits on square-slope lines with power-many raw points (PROVED, elementary counting). CERTIFIED (§6, two engines): the gap-four construction misses at 5569; gap eight pays there (§7, EVIDENCE).

* (z104 `notes/z104/SPLICE.md` §10) PROVED (rel. BV, linear/semilinear sieves and the z82 `GAP11_JLL` §4.1 Thm 3a inputs used there): at `≫X/log^{5/2} X` primes `p≡1 (2520)` in `(X,2X]`, every Type II payment at level `4r−1` needs `r>1` coprime to `(p+11)/12`. Not a Type II or ES obstruction on other levels.

* (z108 `notes/z108/POWER.md` §§1–2,7) CONDITIONAL on Gaps `I:gap` (family 385, unverified manuscript): for sufficiently large p, every 324 consecutive actual slots supply simple primes outside the specified paired data. PROVED rel. Dirichlet GRH, linear sieve and ET: a chosen late alignment can have more than `k^{1−ε}` distinct signed products and generate −1, yet miss it. Confinement alone is not scaled-frame failure. (z112 `notes/z112/GAIN2.md` §§4–6, CONDITIONAL on the unverified absolute spectral comparison and local volumes) The weighted matrix test can force an actual signed subproduct even using input representations outside the payable powers, but its fixed-margin version requires `log(px)≫log²(4x−p)` in the §1 window; no pointwise supply. (z112 `notes/z112/GAIN2.md` §§14–15, PROVED rel. divisor bound, Dirichlet and Linnik) The size, norm and direction-count tests on additive grids with the stated divisor packets require `4x−p=p^{o(1)}` asymptotically; the sparse variance test escapes this restriction on programmed examples. (z133 `notes/z133/LEVEL.md` §§5–6, PROVED rel. §0 incl. Dirichlet GRH; §6 additionally CONDITIONAL on KIT’s Hecke input and Dedekind ERH) At `a=.5−δ` on almost all selected levels the large inert letter blocks small debt when retained in the direct denominator; generation of the quadratic kernel and separate coverage of small quotients do not force either exact payment class. `notes/z133/TENSOR.md` §10 (METHOD-CX rel. §0) rejects an exact `O(Y/n)` exception budget for abstract disjoint banks with fixed P, not for the actual incidence law or variable tags. (z134 `notes/z134/`) `ANCHOR.md` §§3–6 (PROVED rel. §0 incl. Dirichlet GRH; extra tag claim CONDITIONAL on FUSE): even a whole connected component of the FUSE graph, of growing depth and full generation at every internal bank, can miss both targets modulo b using **all** divisors of each shift. Negligible mass, mostly leaves, ★ elsewhere. `FIBRE.md` §6 (PROVED rel. §0): each extra supply hypothesis of its join fails at almost all hard primes (thinness proof added after review, not re-audited); on planted inputs products of the displayed bank primes can miss both targets. (z135 `notes/z135/MINUS.md`, PROVED rel. §0 incl. Dirichlet GRH) At each sufficiently large p≡1 (8), polynomially many selected `R≍p` span all quadratic signs on both moving faces yet miss across all three inventories even with log-power extra copies. Not one character on X and Y, not all R.
* (z108 `notes/z108/ENERGY.md` §§1–10, PROVED rel. §0 inputs) One degree-five code succeeds at all ordinary minima on a relative-density-one prime test. Even the finite linked clocks admit bad minima in discretely ordered extensions, including the canonical `4A+1` choice at `b=2` (z109, PROVED rel. the z108 frame and gap proofs, `notes/z109/CLOCK.md` §1); no uniform adversary or IE₁ separation.
* (z108 `notes/z108/GEOM.md` §§1–4,8–11) At fixed prime `p≥5`, ES(p) is equivalent to §1 A with rate `2/3` (PROVED, elementary), and to the sector’s fixed-delay pair criterion (CONDITIONAL on rational truncated Vojta). (z112 `notes/z112/DRIFT.md` §§9–11, CONDITIONAL on the unverified EMW spectral and jet inputs) GEOM A at rate 0.48 also suffices without assuming Vojta, abc or fullness of the lag terms. No supply at that rate. (z108 `notes/z108/GEOM.md` §11) PROVED rel. Lean-checked Dedekind ERH (openai/math 384, unrefereed; upgrade z113 `notes/z113/LIT.md` §3 row 7) for the §11 Kummer fields, with Chebotarev, Brun–Titchmarsh and Mertens: any diverging pair-delay budget admits blocks even at 8/131 and 8/241. (z109 `notes/z109/RETURN.md` §§1–10, `INVERT.md` §§1–4, `PAIR.md` §§1–7) CONDITIONAL on rational truncated Vojta: bounded successive order ratios suffice instead of convergence to 1; even sparse contact triples at `1+M,1+2M,1+4M` suffice, retaining the phases, height and rate. With only the first phase and fixed delay, comparable normalized height multipliers suffice at any positive rate under subpower loss. PROVED (elementary): above rate 1/2, rational-target ratio rigidity needs no ceiling (§10). (z110 `notes/z110/CONTACT.md` §§6–11) PROVED rel. Dirichlet and the §6 three-prime pattern: every fixed prime `p≥5`, `h=4,8` admits simultaneous rows in both charts at `j=1+iM` for unbounded initial ranges of i, to a common fixed ratio from a dense set with error `≪p^{−j/b(M)}` for **any** `b(M)→∞`, even at numerator-8 failures. CONDITIONAL on rational truncated Vojta: a fixed positive exponent at the first 17 orders in either chart per order suffices under §10’s phase and multiplier conditions. PROVED (§11): equal ratios at `M±1` in opposite charts suffice with `v₂(M)→∞`, asymptotically equal multipliers and (18) when chart I is at `M+1`. The other orientation with equal multipliers beyond §11’s uniform cutoff already pays the ordinary mark on the original labels. PROVED (z110 `CONTACT.md` §12, rel. unit, Subspace and S-unit theorems): in an exact §11 sequence restricted to pairs not paying that mark on their own labels, `2^{v₂(M)}≪_{p,h}log k=o(M)`. (z111 `notes/z111/MIRROR.md` §§7–13, PROVED rel. CONTACT §11 and the Subspace Theorem) In the reflected orientation `μ=p` at `M+1`, for actual pairs with `2^{v₂(M)}→∞` and `k/l→1`, either a fixed algebraic curve source for `(A,B,k,l)` or bounded numbers of S-unit summands for both labels over one fixed field and S suffice without (18). For admissible tuples (not necessarily marked), bounded rational S-unit sums force bounded labels; allowing a fixed number field gives exactly bounded conic parameter H. On bounded-H admissible tuples with `X=log max(A,B)→∞`, even a single `D|ABkl` with `log D≥δ X`, fixed `δ>0`, cannot be a bounded sum of rationals each of off-S log cost `o(X)` (§19, PROVED rel. Subspace; does not exclude arbitrary cyclotomic indices). §§1–6 give finite local tests even at `8/241` (PROVED rel. Dirichlet and QR); §§14–17 improve projected data and separately allow prescribed valuations (complete-splitting tail rel. Lean-checked Dedekind ERH, 384; z113 `LIT.md` §3 row 8), still not full marks and shape. (z112 `notes/z112/HINGE2.md` §§4–6) PROVED rel. QR, Dirichlet, PNT, Bombieri–Vinogradov and the linear sieve: at every prime `p≡1 (8)` for `h=4,8` one can have both full marks with a common prime multiplier, matching prime supports and arbitrarily high minimum valuations and real closeness, but **different** labels. Separately at the §6 primes, including 241, exact equal sums and the first positive determinant are possible (CONDITIONAL on Dickson). (z112 `notes/z112/DRIFT.md` §12, CONDITIONAL on the unverified Beal dihedral and local rules) For comparable ratios converging together, the simultaneous conditions of §12.1 on overlap, sums and multiplicities force equality. Neither construction supplies those conditions together. (z112 `notes/z112/HINGE2.md` §§7–11, PROVED rel. §5 inputs for supply) Separately one can arrange (14) with just one negative projected valuation, with odd m chosen after k. The elementary deep-phase transfer of E requires **no** negative valuation and nondegeneracy; G requires additional overlap and dyadic conditions. (z112 `notes/z112/DRIFT.md` §§13–14, CONDITIONAL on rational truncated Vojta, rel. RETURN and CONTACT) In (19) with compact ratios, common k and `M→0` profinitely, fixed positive power contact in `p^M` both real and p-adic suffices without an imposed multiplier ceiling. No such supply. (z113 `notes/z113/COMMON.md` §§1–19, PROVED rel. prime/sieve inputs and the quantitative Subspace Theorem; C rows CONDITIONAL on Dickson, Thm 11 on rational truncated Vojta) At fixed `p≡1 (8)` there are `≤C_p^{|S|+1}` common triples with one sign side supported on a prime set S, and possible common multipliers through Z number `exp(O_p(√log Z))`. An infinite joint set of primes from selected HINGE2 B/B′/B″/E and COMMON Thm 5 rows admits no common pair under arbitrary powers, repartition, a new multiplier, either orientation or even delay. The HINGE2 two-exponent bridge of §6 Prop. 6 with prime k and both residual pairs nontrivial needs `k≤4p⁴+1` and fails at 241 and 5569 when `W≡1 mod hR₀ST₀Z` (in particular at deep phase; CERTIFIED, Python bounded search and independent Opus replay). Not an exclusion of every B or B′ choice. z112 and z113 items cross-lab reviewed (`data/z112/xreview/*_OPUS.md`, `data/z113/xreview/`).
* (z108 `notes/z108/ADD.md` §§1–5; `NUMERATOR.md` §§1–6,8–9, PROVED rel. their specified inputs) Eventual ES and eventual binary Goldbach separate both ways over ADD’s base B. There a finite list of eventual numerator assertions entails eventual ES iff one numerator is divisible by 4. Finite rational same-prime menus cannot turn arbitrary ES witnesses into Sierpiński witnesses or conversely. No separation of truths over ℕ.
* (z108 `notes/z108/COMPLEX.md` §§1–7, PROVED rel. the specified bases and inputs) ES supplies a factor-or-negative-sign search, making FacRootMul and FacRoot equivalent over `B₀`; even both plus nontrivial signs do not imply ES over B. The infinite-input models with **universal** ES depend on ES in ℕ. No bit-complexity class separation. See `STATUS.md` §1E for the §9 interval model. The extra axiom K of §2.1 holds in `U` (z109, PROVED, `notes/z109/MODEL.md` §6; §3 above), not a claim about the weaker ring base.
* (z113 board, `data/z113/board/memo.md`; Assessment with single-engine EVIDENCE, cross-examined by Fable, Astra and Gemini seats) None of 16 proposals survived as a forcing mechanism (one dormant). Diagnostics: price-3 sinks in the det-p ternary genus (2521, 3361, 102001, 712321) for bounded ℓ-neighbour descent; full rank mod p of Witt-layer carry arrays (p≤1201); Eisenstein (T₂,T₃) loop collisions at level p (e.g. 26881) for short-loop selectors; examples of root number −1 at the (★)-zeros 409, 577, 5569, at 8/131, 8/241 and at 625 (curve-specific: at 8/131 Frey C=1 gives +1, C=2 gives −1); the board’s rank ≥2 observation for positive integral hits on its plane pencil; the tested χ_p-twisted Dedekind-sum first moment ≡0; HINGE2 lists made arbitrary by private exponents. Use these as method-specific regression screens, not universal vetoes. (z114 follow-ups on the three gaps the board left open, each cross-lab reviewed, `data/z114/xreview/`; BARRIER-SCOPED, no forcing) **Theta winding** (`notes/z114/EISEN.md` §§5–9,13, PROVED rel. classical θ/η/λ identities and surface duality): at each prime `p≡1 (4)` the winding ν of `(θ₃(z)/θ₃(pz))²` on `Γ(2)∩Γ₀(p)` is onto ℤ with `(−1)^ν=χ_p`; Type II ⟺ ν=1 on the paired letter-positive cone. In the exact LP, real pullbacks from `(X₀(p),cusps)` nonnegative on the paths and normalized to `F(Ω)=m=(p−1)/2` give `F(α)≤m/2`, hence `I(α)≤m/2−1` after flux subtraction: no certificate there, not a veto on nonlinear, ℓ-adic or non-LP methods. At 4545 positivity at ν=1 in each fixed nilpotent quotient and actual positive ν=3 coexist without Type II. **Lattice descent** (`notes/z114/SELLING.md` §§6–9a, PROVED rel. §0 lattice inputs, BT, Siegel–Walfisz, PNT in APs and a two-engine finite mass check): for fixed `0<ε<1/2`, each `j=2,6` and all large P, ≥5% of primes in `(P,2P]`, `p≡1 (840), p≡j (11)` have a price-1 class but every chain from a negative det-p ternary lattice with a primitive plane of determinant 11 (including explicit price-3 starts) to any price ≤2 class needs index product `>p^{1/2−ε}`. Not a barrier to other starts, larger products or direct decoding. (z126 `notes/z126/WILD2.md` §§1–6, PROVED rel. §0) At ≫_ε P/log P soluble primes 1 mod 840 per large dyad, for a selected prime `q|9p+1`, `q≡11 (36)` admitting a plane with pair index three, every chain from any lattice with such a primitive determinant-q plane to any paying frame under the §1 decoder (including nonprimitive variants) costs index product `>p^(1/4−ε)` (forces at least logarithmically many bounded-index steps, not failure of logarithmic walks). This is not SELLING’s price or an exclusion on other starting planes. **Windmill parity** (`notes/z114/WINDMILL.md` §§9.1–9.3, PROVED, elementary): at primes `p≡1 (24)` for the complementary-divisor turns on `xk=p+4gb²`, K is free and the X row is odd exactly for prime-power x with `χ_p(x)=−1`. Alternating lifts starting with K never exit from a nonexit at `x≤√p`; from any S-fixed start a first exit is possible only immediately or at the first K turn. Coherent scaled-root transfers at fixed squarefree G prime to p form a forest; any exits in a tree meet its root K vertex. Mixed CRT signs are outside this obstruction (§9.4). Assessment (`data/z114/xreview/REVIEW_WINDMILL.md` §4 R4): the proposed `h⁺` hook gives no selection at `h⁺=1`. Assessment: the simultaneous mark (B2) remains missing in all three.
* (z115, live Opus reviews `data/z115/xreview/`; BARRIER-SCOPED / METHOD-CX, no forcing) **ℓ-adic probe** (`notes/z115/LADIC.md` §§2,8,12–13, PROVED rel. §0 inputs and ET): for primes `p,ℓ` with `ℓ≥5`, `ℓ | p−1`, the mod-ℓ cuspidal Heisenberg lift obstruction for `(L₀(d),−Ψ/12)` (nonzero log) is peripheral (Merel sum). At large primes `p≡1 (4)` the Möbius projector summed over both types at §12's parameters is ≥1/2 iff ES(p) (B3); in §13's expansion even `≤p^{3−η}` modes per cell give `o(1)` for fixed `η>0`. **Minimum winding** (`notes/z115/MINWIND.md` §§1,6–10, PROVED rel. z114 EISEN and §0 inputs): at primes `p≡1 (4)` based paired-positive ν=1 ⟺ full ET Type II; even attainment ⟺ Type II or K4; unbased ν=1 ⟺ `p+k=4Cxy, k|(x+y)²` in positive integers. For each such prime and fixed ε>0 some based paired-positive return has odd `ν≪_ε p^ε`; `≫p^(19/23)` prefix-free g-words at one common odd `ν₀≪_ε p^ε` for sufficiently large such primes (z123 RECORD, `notes/z123/FREEFORM.md` §§6–11, `REDUCE.md` §§7–9, `STRIP.md` §§1–5; PROVED rel. §0 inputs incl. z114–116 geometry, Bourgain–Gamburd and z120 UNWIND with pressure replay for multiplicity, ineffective and not uniform in ε; Opus reviews `data/z123/xreview/`; supersedes z120 UNWIND/FLOW and z116 WINDSEMI §19). For fixed H, all hyperbolic loops of absolute trace ≤H have zero winding on a positive-density set of primes `1 (840)` (§9). In any reduced progression inside `1 (4)`, each fixed finite list of unbased winding-one parameters `N≥N₀` is avoided on a positive-density set of primes (§10, absolute threshold, ineffective, reviewed by reading). EVIDENCE: K4 throughout the primes `p≡1 (4)` ≤10⁸ (one reviewer C sieve, `REVIEW_MINWIND.md` §3.1); composite 4545 has K4 and §6 packet uniqueness but no Type II. **CRT windmills** (`notes/z115/CRTWIND.md` §§7–8,12–13, primes `p≡1 (24)`, PROVED rel. Dirichlet, Gauss reduction and the ideal/form correspondence): `U={2xz=p+D², D odd, 0<D<min(x,z)}` has odd size `h(−4p)/2−1` and one swap-fixed point. A certificate-only second involution of §8's incidence type exists iff the odd-token component meets a mark. Any two distinct negative class pairs modulo inversion admit a bridge at some odd p-unit `n≤p^{1+o(1)}` by one unrestricted CRT flip on `G=1` with coherent reduction and axis exchange (auxiliary p-multiples allowed). CERTIFIED: §8's odd component is barren at 28921 and 51913 (`scripts/z115_crtwind_flow.py` and independent component checks, `REVIEW_CRTWIND.md` §§2–3); separately §12's one-step coset test misses 13148689 but §10's graph succeeds (EVIDENCE, `scripts/z115_crtwind_contacts.py`, §12 path). Assessment: full mixed-chamber reachability is not proved; a reachable mark is still needed (B2).
* (z116 `notes/z116/HPARITY.md` §§1–2,4–7, live Opus ACCEPT `data/z116/xreview/REVIEW_HPARITY.md`; BARRIER-SCOPED / METHOD-CX, no forcing) The `h⁺(p)` carrier reduces to a single genus / principal reduction path (`p≡1 (8)`: barren contacts at `241` small labels `≤p` §1, `73` rectangle component §2, `380881` run pair §4, `14401` principal path first fold §5.3); near-square real-cycle arm exclusion (§5, sharp subfamily CONDITIONAL on Schinzel H), Pell-contact conductor obstruction `f>p^{7/18−ε}` off a power-saving set and no odd-narrow-class-order two-slot agreement above 17 (§6, rel. Dirichlet/ideal theory); CERTIFIED six-prime nonmark single-state word exclusions omitting trivial diagonal relations (§7, lane engine replayed, partial independent checks; not universal).
* (z116 `notes/z116/VOJTAINV.md` §§1–23, live Opus ACCEPT `REVIEW_VOJTAINV.md`; BARRIER-SCOPED / METHOD-CX, no forcing) Xu `arXiv:2612.26206v1` Prop. 4.1 needs simultaneous slope concentration defeated by one `z111/BLIND` profile for fixed nonconstant rational-function centres (§1, rel. `BLIND`/Mertens/Bézout, not size-constrained prime). Unconditional fixed-curve test on phased primitive prime-power mixed rows and `7n_I+5n_II` pure-sector deformations at `p≡1 (4)` (§§2–3,6, Siegel/QR/`DEDEKIND_ES` §4); §6 radical corollary and §§4,7–14,18–20 moving-denominator / quadratic-rounding transfers rel. rational `(V)` (`TruncatedVojta`, [Sutherland](https://math.mit.edu/~drew/vojta/) Dec 15 15:13 UTC report all-pass on 383, unrefereed, statement-to-paper match unaudited; §§13–14 also Kawamata log addition). Negative for the flip (§§15–17,21–23): supplies are lifts/deformations of ordinary solutions, miss shift radical (`§15` supply unconditional, costs rel. `(V)`, relaxed `8/131,8/241` controls) or land in the unique off-exact co-moving square in low-radical subpower-k II (§§21–22, supply via fixed-AP PNT, also works at `8/131`, not `8/241`); §23.5 (rel. `(V)` + §12 surface inputs, structural Opus review): for comparable coprime low-radical `P=ab`, §23's small-height affine quotient, `log z=o(log P)` and bounded-degree subpower-height `F(f,W)=0` with `F(T,W)≢0` at actual W, `sf(|Δ|)≥P^{1−o(1)}`.
* (z116 `notes/z116/REMDESC.md` §§1–18,21–22, live Opus ACCEPT-WITH-SCOPE `REVIEW_REMDESC.md`; BARRIER-SCOPED / METHOD-CX, no forcing; see z81/z127 line above for `K_gen, K_sub` records) CERTIFIED: `8,413/179,468` `𝔐` primes `≤10⁸` admit no strict drop from any canonical minimizer via equal-cost steps (§§1–2, C++ replayed, independent Python `≤2·10⁶` + 16 spots). Infinitely many soluble primes give two-state sinks (§§11–12), growing-allowance traps up to cost `(log p)^{1/100}` (§13), Schinzel-H pooled-donor singletons for each fixed cost ceiling (§§14–16,18), and superpolylog linear/quadratic slope targets on a separate sequence (§§7–9, rel. §0 incl. unrefereed Lean-checked abc/weak BSD/elliptic RH, §7 sketch). Unconditionally (§22, rel. BV/BT/Mertens/divisor/Dirichlet, §22.5 also half-dimensional sieve, sketch review), for each large prime `ℓ` and `0≤E≤(log ℓ)^{1/100}`, infinitely many hard primes program one independent minimum over the 3 faces in `0..E+1` per forced `m=ℓs≡3 (4)` through `ℓ^{1+1/(20(E+6))}` simultaneously with `g(p)=7`; simultaneous capped trade `4x−p≪_ε ℓ^{1+3θ+ε}, cap≪_ε ℓ^{1+2θ+ε}` (§21, sketch review, not cap alone). (z128, `notes/z128/SCARCITY.md` §§1–4, PROVED rel. §0 incl. z80 EXTREME moment, quadratic ideals) Apart from a power-saving exceptional set at p≡1 (8), **none** of the Type II starts (9) (`k≤X^.16164`, `G≤X^.010`, `0≤e<u<k/2`, `ω(x)≥c log X/log log X`) shares any one of its three labels (k, m, W) with **any** mark of either type. Not a multi-step trap. With the odd primorial F through δ log X planted (fixed 0<δ<1/4), the minimum Type II cost e in (3) (`x≤Cp`, C≥1 fixed) at primes 1 mod 4 in (X,2X] is `F/2^{ω(F)}` up to log powers outside `O_A(X/log^A X)` inputs. (z128, PROVED rel. §0 of each note) `notes/z128/CROSSPAY.md` §§2–6: for rich x and k≤P^.16164 the §1 off-level Type I search pays on at most P^{1−c/2+o(1)} inputs per dyad, but has many successes in a sparse family. `notes/z128/CUBE.md` §6: with nonzero error, neither static wing admits **any** completion at its indicated denominator outside `P^{.830+o(1)}` inputs in `(P,2P]`. (z129, `notes/z129/PIVOTS.md` §§4–5, PROVED rel. §0) At fixed large p≡1 (8), among the §2 choices of B, almost all miss the §5 refit `U | C+4g v²` for both C=1,p at every allowed U with `g v≤U^.62` (GRH for the supply only); exceptional B and larger prices remain open. Also §4: for almost all input primes, almost all eligible auxiliary R block the last equality at that pivot for every B (slot count unconditional; GRH for eligible supply). (z129 `notes/z129/BIT.md` §4, PROVED rel. §0) At individually constructed arrivals b outside Ω, a prime negative complementary label 4bs−1 can forbid every Type II drop absorbing b at s>4ℓ²b³. Square coefficients alone can already be blocked for s=O(A) with A free, not a counterexample to BIT §§1–3 or the FRONTIER §7 target.
* (z131 `notes/z131/`, BARRIER-SCOPED / METHOD-CX; PROVED relative to each §0 unless noted) **Reusing an arrival.** `FREE.md` §§1–6: at almost all distinct odd COSINE landings c, a transfer of debt ≤c paying c cannot reuse more than `p^(.90+ε)` of the last direct level or `p^(.85+ε)` of `c²+4pg` as a common divisor; the low-height projective changes there fail too. `HARMONIC.md` §6, `THIRD.md` §§6–9: a small global correction menu need not cover the indicated arrivals, even allowing alternate labels in the stated entropy range; not a ban on dedicated planted populations. `ONE.md` §7: on a thin family `Y<p≤2Y` with all tested BIT signs positive, no Type II lift at `b|x` gets debt ≤`Y^.0001` but Type I reaches a classical `k|p+1` payment. `SMALL.md` §§4–6 classifies payments retaining `p(n+1)/4` at Type II debt two with squarefree G; changing the label is not excluded. `UNLOCK.md` §§2–4: at infinitely many primes **every** divisor `r≡3 (4)` of `p+16` gives direct minimum two and no payment retaining `p(r+1)/4` despite an independently planted SMALL payment. `COLLIDE.md` §3 (model only): prime-by-prime CRT marginals on the profinite integers can coexist with large different-correction collisions; not a counterexample to the integer estimate. (z132 `notes/z132/`, PROVED rel. each §0) `LAST.md` §§5–7 extends UNLOCK’s obstruction to bounded multiples on its constructed family. For the large 3 mod 4 splits of p+16 under (1), outside power exceptions, §§8–9 give components of three triples (minima 2,4,8) under rational denominator sharing through the specified debt bound (§§5–7 sieve supply and §10 nonvacuity at sketch level). `ISLAND.md` §§1–4 isolates quotient-five vertices under (2), even where `(log p)^{log 2−o(1)}` such triples link by whole-credit transfers on PUSH §§5.2–3’s already ES-paid populations. `EIGHTH.md` §5 and `HINGE.md` §1: off ≤`P^{73/75+o(1)}` primes per dyad, at `p≡1 (4)` any payment retaining the second denominator from **any unpaid Type II** start at a direct level `0<k<p` of shift price `hv≤P^.06` (quotient h, uncredited factor `v=x/(Gd)`) has `hk′≤v` and one of two forms; none at full credit. In the inverse-five residual case `FIVE.md` §§1–2 and EIGHTH §§1–4 require `y≫p^{1/8}` for this retention, sharp CONDITIONAL on Schinzel H. FIVE §5’s moving paid level uses engineered credit and prime supply CONDITIONAL on Schinzel H; neither a universal escape nor an obstruction to changing all slots. (z132, PROVED elementary) `notes/z132/RIVER.md` §6: its launch, two Fixed and terminal Free numerical rules alone cannot guarantee a new low beyond b against arbitrary profile replies. Not an arithmetic counterexample or a bound on pooled coefficients. (z133 `notes/z133/`, PROVED rel. each §0 unless noted) `RELEASE.md` §§2–3 makes the two-form test pointwise at `hv,y≤Z, 20Z¹¹<p`; §§7–9 exclude `pA` retention with `y|x′` on SCALE’s bank, not all exits. `FREESLOT.md` §§2,4, `RELABEL.md` §§1–3,6,8 and `CROSS.md` §§1–4 constrain cofactor overlap and slot release (Schinzel H for CROSS’s sharp families). `MATCH.md` §7 and `PAIR.md` §§6–7 exclude only specified bounded affine or positive interpolation routes; `DIFFERENCE.md` §§1–3 gives a power saving for its common-debt cancellation test (§4 population comparison CONDITIONAL on HUB), not all exits; `PIVOT.md` §§2–5 constrains reuse of the incoming root’s dividend on thinned STABLE progressions; `ROUTE.md` §§3,7 and `BACKBANK.md` §7 exclude particular smooth last steps at almost all primes. `SIGNED.md` §§6,8: the two-point loss can be real in a sign **model**, not a lower bound at p. `STAIR.md` §§1–4: for infinitely many `p≡1 (840)` with least nonresidue ≫log p, an almost consecutive path of ≫log p/log log p strict whole drops to one has **no internal shortcut** even changing minimizers. Only among selected levels; payment planted separately. (z134 `notes/z134/`, PROVED rel. each §0) `LOW.md` §§2–6 pins arbitrary unpaid **prefix** floors with whole links at soluble primes (selected direct levels beyond the prefix; Dickson to remove the moving-face support limits). `STITCH.md` §§2–3: at the same debt c in its HUB ranges, two distinct shifts `p+dᵢc²` (§3 sizes and coprimality) must lose a factor ≥`p^{.03−o(1)}` from the joint lcm of their uncredited factors in **any** paid denominator lcm. `OPPOSITE.md` §§1–4: at sufficiently large hard p for `p+V=mD`, V even subpower, `m≤p^(1/5−ε)`, payment at a D-multiple in `(p/4,3p/4]` iff a divisor of m is −1 mod 4V. Moving to `k=nD−1` can pay despite the joint sign veto on the shift at constructed hard primes (p chosen last, §4). `COMPANION.md` §§6–7 instead tests D anywhere in the denominator lcm for `m,V≤P^δ`, some absolute δ>0, off `O(P^.51)` primes `p≡1 (4)` per dyad. On a positive proportion of primes `1 mod 840` **no entire** `p+V` with even V in that range divides the denominator lcm of any solution. (z135 `notes/z135/PRUNE.md` §§1–5, PROVED rel. §0) For `V=4g t²`, g=1,2, `V,m≤P^δ` as there, retention at `log m≤L(t)` with L eventually nondecreasing holds at almost all dyadic primes 1 mod 840 for divergent `∑L(t)/t²`; convergence gives positive lower proportion of misses. Within `V≤P^.001, m≤P^.19`, even without retention, a positive lower proportion miss all drifts `0<|c|≤V^α`, fixed `α<1/4`; negative drift at `|c|≤3√V` works on a density-one set. (z135 `notes/z135/`, PROVED rel. each §0) `FERRY.md` §§1–7: on selected soluble p with least nonresidue ℓ of order `log p/log log p`, linked FALL/DASH samplers with §5’s opening (10) can miss at m and through `exp(exp(√(l log l)))`, `l=log ℓ`, on shifts retaining `m/h,H/h` or `z/h` under §§5–6’s loss limits. `TOLL.md` §§2–6 (rel. Dirichlet GRH; §5 sieve at sketch level): at constructed soluble p both X,Y paths through `2^n` unrestricted minima, `n≥(log p)^(1−ε)`, can lead to J=2 at every Jacobi-forced label through `T≥(log p)^(1−ε)` for fixed `0<ε<1/2`; dropping below J within that search needs two fresh negative primes on an untouched shift.
* (z132 `notes/z132/`, BARRIER-SCOPED) **Activated shifts.** CONDITIONAL on affine Dickson: `FORCE.md` §§1–3 has soluble traps at arbitrarily large prime least nonresidues ℓ with an active shift below ℓ but no direct lift at any shift price ≤Jℓ for fixed J; §4 separately, at infinitely many p per selected ℓ, forces large prime support on both sides of surviving square-class factorizations and excludes all full-credit Type I quotients through Jℓ (PROVED rel. §0 incl. BV; no blanket Type II exclusion). `OPEN.md` §§1–4 (CONDITIONAL on Dickson): at soluble primes (★ elsewhere) with only p+5 active through price five, all z127 WILD §4 two-deletion/reversal walks from the price-five starts can miss length ≤3 even allowing arbitrary reversals and arbitrarily many moves up to HJ length six. Not the 5p+1 case, higher ceilings or arbitrary starts. (z133 `notes/z133/`, PROVED rel. each §0 unless noted) `CONTRARY.md` §§5–7: simultaneous remote-shift obstructions on the specified profiles (Dickson for complete misses). `SKEW.md` §§5–9: even without requiring credit three, a Type II payment with `Q|x` at a direct level for the residual prime split `5p+1=6Qm`, `Q≥47`, needs `3m≥44Q+169`; CONDITIONAL on quantitative Schinzel H both inverse minima can equal three with Q,m absent from every slot of a Type II payment and all payment denominators ≤`p^(7/6−ε)` of either type, ★ elsewhere. Larger Type I slots not excluded by that result. (z134 `notes/z134/CLASP.md` §§1–4, PROVED rel. §0 for the overlap estimate) Outside `O(X^.998)` primes per dyad among p≡1 (4), for all primitive `hp+v` with `hv≤X^.001`, sharing a prime `>X^(5/12)` with any paid slot or a divisor `>X^.95` with the paid lcm forces a listed coincidence (NF1 at that shift for `h,v≡1 (4)`). At most `O_{h,v}(Y^1.996)` bad balanced prime pairs of §3 in `(Y,1.1Y]` (unconditional upper bound only). CONDITIONAL on quantitative bivariate Schinzel H: balanced two-variable traps also exclude the last Type I slot, not the fixed-gap case. (z135 `notes/z135/`, PROVED rel. each §0) `FRESH.md` §§1–5: on some soluble primes every slot of a specified near miss resists all positive rational rescalings through height `c p^.2`. `SPLIT.md` §§2–4 needs private factors for large two-piece products on overlapping budgets at almost all primes outside a folded case; arbitrary fixed extra budget obstruction CONDITIONAL on affine Dickson.
* (z116 `notes/z116/WINDSEMI.md` §§1–18,20, live Opus ACCEPT `REVIEW_WINDSEMI.md`; BARRIER-SCOPED / NULL for forcing; §19 `ν≪p^{1/11}` superseded, see `MINWIND` above) Positive alternating six-run nullwords in `A^{1/p},B^{1/p}` `⟺ ES(p)` (`p≡1 (4)`), width-1 one-turn shapes `N∈{6,8,10}` without 8/10 decoder (§§1–6); projective 6-ray extraction barred in a supplied gcd-1 submonoid on a progression `⊂ 1 (840)` (§§8–10); positive coupled-period `9/16` peak gap (§14) and `R≥1/2` exit at `p≡1 (8), H_p(y)=−1, j>0` (§18); §20 forced top negative Hardy layers' dual peaks can miss through `q^{2−ε}` for arbitrarily large `q` and infinitely many `p≡1 (8)`. Assessment: no B2 forcing. (z133, PROVED rel. each §0) `notes/z133/CRUX.md` §§1–7: the positive private-slot result and recursion already occur in WINDSEMI §§12–13. The fraction of unordered Type II triples sharing a p-multiple (zero on empty fibres) has mean ≍1/log P over primes in each hard class in `(P,2P]`. For the marked relaxed packets of `notes/z133/LOOP.md` §§1,7, the simple graph at `p≡1 (4)` has no cycle for signed error `d≤(5/8) min(n,m)` at endpoint labels n,m. With `|d|≤(5/8+η) min(n,m)` for fixed η>0 there are ≫_η p components with four-cycles but no solution in their inverse-label classes at every sufficiently large such p. (z134 `notes/z134/`, PROVED rel. each §0) `TURN.md` §§1–5 escapes a barren class at a proper divisor but at a positive lower relative density of primes `1 mod 840` no resonant marked opposite turn admits even one Pell descent, even allowing unbounded errors. `PLAIN.md` §§1–4: for large T, on ≤`T^(1/7)` prescribed carries d in `[T,2T]`, arbitrarily many negative-character inverse pairs `FF′=1+4pd` coexist with independently prescribed zero or `2^b` (b≥1) Type II counts; constructed soluble primes. (z135 `notes/z135/DELTA.md` §§1–6, PROVED rel. §0) Type II repair of nonzero error d changing the first slot and carry forces `p≪H⁵d²` for maximum shift H of the two p-slots after removing p, unless the input first slot already pays with one input p-slot; unit-error exponent 1/5 sharp CONDITIONAL on Bunyakovsky. (z135 `notes/z135/QUOTIENT.md` §1 and following construction, PROVED rel. §0) Its linked quotient-one fold drops every positive overrun in QUOTIENT’s exchange configuration (Q), but with in-range resets R<p the first J Jacobi-forced labels can carry isolated cheapest positive overruns at soluble primes (fixed J).
* (z121, METHOD-CX) **Hardy weights.** `notes/z120/RECIPROCITY.md` §13 refutes (19); `notes/z121/PACK.md` §§1–5 refutes its six-key packing test (32) infinitely often in each hard class, even with full credit for digits ≤K for any fixed K (PROVED rel. §0 inputs; Opus review `data/z121/xreview/REVIEW_PACK_OPUS.md`). The shift `4t(u+w)−1` supports losses scattered across all six keys, even outnumbering credits in maximum disjoint packings. The primes are soluble; adding the shift and its reversal as keys defeats this block. Separately, `notes/z121/HARDY.md` §§3–7 isolate selected reciprocal-cost pairs infinitely often at soluble p≡1 (840) against a first move retaining a level or ray within the stated slack (PROVED rel. §0 inputs, ineffective; `data/z121/xreview/REVIEW_HARDY_OPUS.md`); not all starts.
* (z120 `notes/z120/`, scoped Opus reviews `data/z120/xreview/`; BARRIER-SCOPED) **Return at cost one.** PROVED rel. cited inputs: `FLOW.md` §§9–11,17–18 separates restricted graph supply and access to specified segments from one turn. In `SPLICE.md` §13, at each fixed v≥1 there are ≍ᵥ√p log²p negative low-cost arms at large primes 1 mod 4, but at v=1 the required inverse overlap counts exactly ordered ★, with known zeros. `CUTS.md` §§11–13 and §0 erratum: for p≡1 (24), any ES denominator x has `(23/22)(|2x−p|+1)²≥p+1`, attained; retaining x within `O(p^{1−ξ})` of p/2 costs prime sparsity `N^{1−ξ+o(1)}` (sharp exponent for `0<ξ<1/6`). Not a barrier to arbitrary words. (z121 `notes/z121/`, PROVED rel. each §0) `BRIDGE.md` §§1,4: the short configuration (2) cannot reach winding one, and any fixed approach coefficient below 3/5 permits false positives. `SWITCH.md` §§4,6: on a minimum odd return of degree r>1, winding-one targets with net exit ≥1 reversing distinct occurrences of that return need a strict majority of its cuts when r exceeds the unrestricted minimum (otherwise impossible). At arbitrarily large p≡1 (840) with ★, a supplied degree-three path can lack a reusable turn; not asserted minimal. (z122 `notes/z122/`, PROVED rel. each §0) `ORDER.md` §§2–5 and `THREE.md` §§1–7: even high two-sided approach can leave tangencies or exceptional signed pairs isolated under the specified turn tests, not arbitrary switches. `LOAN.md` §§1–4: at a minimum odd return of degree >1 the cheaper-even marked graph has only even returns, and a single-stretch target must reverse every unmarked occurrence. The §4 two-loan example is not minimal and already has ★. `WILD2.md` §§1–4: at soluble primes, selected cycles of all lengths 3 through any fixed L and all relative sign patterns can miss on all three faces of their common product and eligible vertices; not a minimum-cycle result. `WILD.md` §§3–6 (CONDITIONAL on quantitative Hardy–Littlewood prime tuples): even all minimum-product mixed cycles can miss on all eligible vertices and all levels ≡3 (4) through the cycle’s product level, not a minimum-length assertion. `WILD.md` §9: the negative joint opposite-neighbor case already has the classical p+1 exit. (z123 `notes/z123/`, PROVED rel. each §0) `CORRIDOR.md` §§1–4: at most four cheaper donors determine all marks at a global minimum odd return of degree >1. `TRANSPORT.md` §§1–3 localizes exceptional one-turn completions; §§4–7 give actual mixed loans on families where the displayed splices need not shorten. `CROSSING.md` §§1–8: opposing A-edge loans descend under §8’s test, but arbitrary opposite loans need not synchronize, even at degree three (CERTIFIED 1801, script + Opus; not asserted minimal). (z124 `notes/z124/`, PROVED rel. each §0) `SPLIT.md` §§1–3: at primes p≡1 (8) the specified union of arms admits a nonempty return iff one layout has k dividing p+4; even a literal tilt can break that restriction. `OFFAXIS.md` §§1–5: at primes p≡1 (4) the signed c=1 linked-root channel has at most two reduced exchange orbits per trace, with one common h. Unordered Type I and II solutions inject jointly into trace labels N (§4, also `notes/z115/MINWIND.md` §7); one trace need not pay even after switching orbits (733, N=95922). At 753001, N=15603291, even OFFAXIS (7) misses on both orientations of both reduced packets (two moduli near 10¹¹); reduced test only (z125, CERTIFIED rel. OFFAXIS §§1,3; `notes/z125/CORNERS.md` §4, `scripts/z125_corners.py` and independent Opus S1). (z126 `notes/z126/`, PROVED rel. each §0) `TWINS.md` §§1–7: at each prime from the CORNERS generator two distinct Type I solutions pay off-trace. Yet outside `O(T^{1−10⁻⁶})` primes 1 mod 4 in `[T,2T]`, neither integral slot of **any** two-mark inverse packet, even unreduced, occurs in any ES triple (also for any inverse `N≤T^{1/100000}`; asymptotic only). `UNROLL.md` §§1–4 now excludes all unreduced inventories and §3 retention moves at that 753001 trace; extracting the old factor 11 pays (CERTIFIED, Python + Opus). `SEED.md` §§1–7: positive lower relative density in each hard class has at most one reduced packet per real quadratic field across both channels (ineffective); §§8–10 distinguish retained-coordinate transfers from field changes. `TRACE.md` §§2–3: on constructed soluble primes, exposures can be prescribed at odd indices `|i|≤T` for `3≤g≤T`, `g≡3 (4)`, on a singleton of minimum root 3; not a delay beyond O(log p) or control of larger labels. (z127, `notes/z127/PARABOLA.md` §§4–6, PROVED rel. §0, ineffective) Sparse soluble primes in each hard class have many Type I traces from one (3,1) fan, yet (2) misses for all slopes of denominator ≤exp((log p)^κ) with both smaller entries min(q,Q), min(A,B) ≤(log p)^{1/4}; κ as in §0, not unrestricted anchors.
* (z123 `notes/z123/`, Opus reviews `data/z123/xreview/`; BARRIER-SCOPED / METHOD-CX) **Midpoint, tilt and turn selection.** PROVED rel. each §0: `VERIFY.md` §§1–4: at a shortest approach to a fixed negative Fricke midpoint, a one-half loan surviving free reduction exists iff a distinct shortest word pair exists and Type II holds. At 37 both midpoints lack ties (CERTIFIED, Python + Opus). `TOUCH.md` §§1–5 and `CORRIDOR.md` §§5–6 exclude specified exact-touch shapes, not mixed touch in general. `REDUCE.md` §1 (2) forces long returns near a corner. `ORBIT.md` §5: unbounded redistribution can be necessary on a prescribed shortest approach. `TWIST.md` §§5–8: a signed odd period at tilt D=2 need not give an even multiplier (3361); even full congruence closure can miss integral access to a prescribed coarse center. `EXIT.md` §9 and `CURL.md` §§8–9 exclude respectively the four exterior labels of all least-letter odd returns in their Type II/private I tests and isolated saddles on degree-one based returns at almost all primes 1 mod 4. No obstruction to arbitrary turns. (z124 `notes/z124/`, PROVED rel. each §0) `PATCH.md` §§1–4: for each growing prime 1 mod 8 almost every negative midpoint has subpower symmetric cost but admits no symmetric two-run change of index ≤p^(1/28−δ), fixed 0<δ<1/28, even allowing dyadic mates. Not a statement about global minima. `DELETE.md` §§1–6: if II₁ fails, from a shortest symmetric three through a fixed negative nonportal midpoint, independent whole-triple replacements on each tape reaching two preserve symmetry and cannot repeat to one; no C=1 unbased incidence at 7681 (CERTIFIED by integer enumerations incl. Opus). `GRADE.md` §§1–5 at large primes 1 mod 8 prices polynomial losses on specified compact cells tending to an excluded rational limit, not between ordinary cells. `PERIOD.md` §§1–8 extends signed transfer to unlisted D≥11 but exact splices of the specified single silent legs cannot supply a nonzero period. (z125, `notes/z125/CORNERS.md` §§1–2, PROVED rel. EXIT §6, BRIDGE (1) and the word dictionary; `data/z125/xreview/REVIEW_CORNERS_OPUS.md`) Keeping both ends of a symmetric tape as the ends of one output tape forces symmetry at one turn (DELETE §5 test 3). Crossing ends from two symmetric donors at common odd cost instead: with Type II and a finite symmetric odd minimum r, the first match costs r or r+2; allowing r+2 is circular as a supply argument (padding). (z126 `notes/z126/`, PROVED rel. each §0) `MIN.md` §§1–4: each word admits simultaneous pointwise minima, but exchange across words needs matching residues; the composite 4545 has a unit three yet no formal one. `CONTROL.md` §2 eliminates that control at every winding by also requiring unit adjacent differences, but the composite 3537 passes at three with no unit one (both controls CERTIFIED, Python + Opus). `COST3.md` §§1–7: at arbitrarily large soluble primes even many nonpadded threes of all allocations at fixed small diagonals coexist with large exterior heights in **every** ET solution (1); the unrestricted odd minimum is one on these examples. `DIAMOND.md` §5: all least-letter odd pairs at 62253361 cost three although the unrestricted minimum is one; allowing flip differences recovers a target residue 74 (CERTIFIED C/Python + Opus checks); a different product at three exposes 31 paying both types (`BYPASS.md` §11). `STARS.md` §§3–5: the symmetric cost-≤3 closures tested at 231961 and 285121 can miss; `CORE.md` §§3–4: at 2521 all middle labels on middle-sum-minimizing threes miss, yet a refit pays elsewhere (CERTIFIED, Python + Opus). `SKEW.md` §§3,5: ambient skew generation is not tested-period detection (193 and 2521). (z127, `notes/z127/CHORD.md` §§1,3,6, CERTIFIED Python + Opus; bound PROVED rel. Weil and §0) At 5829961 the first unseeded χ-negative is later than batch two; the O(q^{3/4}) bound for p≡1 (8), q least nonresidue, gives no forced transfer. (z129, `notes/z129/FLAT.md` §§1–4, PROVED rel. §0, gate CERTIFIED by Python and independent Opus replays) At a Mordell prime high price (MIDDLE (6)) at exact three forces p to be a nonidentity square mod 37 and excludes every five-step approach to label 2, K4 and all pairs of opposite divisors of p+4v modulo 4v for p∤v. Even without high price, FLAT (2) fails at every such v with either corner dividing p+4v under the §4 hypotheses (p≡1 mod 3360, two prime corners 7 mod 12, ratio <8/5).
* (z120 `notes/z120/`, scoped Opus reviews `data/z120/xreview/`; BARRIER-SCOPED / METHOD-CX) **Returning from square multiples.** PROVED rel. cited inputs: `MIXGCD.md` §§8–12’s joint cut and `MULTIPLIER.md` §8’s adaptive splice need extra overlap. The `TOWER.md` §§14–15 join at q re-encodes existence at least denominator `(p+q)/4`. `LIULIFT.md` §§10–12 supplies G’s partial payment at every sufficiently large hard p, yet for q the least nonresidue its specified same-slot repairs miss at relative density one among primes 1 mod 8. Not an exclusion of other descents. (z121 `notes/z121/`, PROVED rel. each §0) `BANK.md` §§3,5: exact reciprocal exchanges can miss, with rigidity on the given Vieta orbit. `FREE.md` §§2–5: at soluble primes many markers at one level and companions through fixed charge c≥4 can all miss. `BUDGET.md` §4: sharing lifts across moduli can give false positives (rel. Dirichlet GRH); §3 CERTIFIED examples (inline + Opus); §3B CONDITIONAL on Dickson. `notes/z121/CROSS.md` §§1–4: growing neighborhoods of six labels in a supplied odd-Z determinant-two trial can miss on all three faces; minimality unused. (z126 `notes/z126/WILD.md` §§1–7, PROVED rel. §0) For each fixed R≥5, R≡1 (4), R≠221 and sufficiently large good Z of (2), any prescribed prefix T≥2Z can have least nonresidue Z, unique minimum D=2 there at q=2Z and no seven-chart period ≤T, yet an actual II2 payment above T. R=221 has a level-one identity. (z122 `notes/z122/`, PROVED rel. each §0) `PHASE.md` §§1–5,7: shared-component character obstructions can block both parent cuts; children not covered (rel. Dirichlet GRH). `LIFT.md` §§6–7 and `RESCUE.md` §§6–8: rank ≤2 suffices to round a failed lift yet rank three can fail in the prime-pivot test (sharpness rel. Dirichlet GRH); in a different balanced obstruction the complete list at a selected pivot can require unbounded rank. `MINIMUM.md` §§1–4: the three joint-height minimizers and growing neighborhoods of their paid levels can all miss. `WILD3.md` §§1–3: a large necessary excursion for reduced nonresonant bounded-odd-cost clearing, not impossibility. (z129 `notes/z129/BRIDGE.md` §§1–6, PROVED rel. §0 incl. RELAY) At fixed target p≤H^b, donor-table triples transferable by a small shared menu (§4, donor q in an H-interval inside [1,H^b]) of bounded-degree algebraic readings of `(G,d,j,k)` with a non-old output can be pruned without losing the local lifting theorem's exceptional rate. Not an exclusion of a specially chosen donor, arbitrary factorization or joint use of several donors. §6 METHOD-CX: the common-divisor transfer requires exactly a divisor of k in `Lev_p(G,d)` (p's own tied test); for `0<α<1−2η` pruning preserves the local supply with every such divisor confined to (4).
* (z121 `notes/z121/`, Opus reviews `data/z121/xreview/`; BARRIER-SCOPED) **Defect resets.** PROVED rel. each §0 unless noted: `REM.md` §7 traps selected defect-five starts at infinitely many ★-soluble p≡1 (840) against arbitrary iterations of its three rows and nonincreasing product-divisor resets, not fresh diagonals in general. `PIVOT.md` §§3–5: only O(p^.489) among ≫p^.48988 signed UNWIND launches per prescribed (t,v) in (2) can use (1); at 2521 none of 24 determinant-five starts (CERTIFIED, Python + Opus). `FOLD.md` §§3–5: among ≫p^.4899 first markers per allowed (t,v) at each large prime 1 mod 4, only O(p^.474) admit one turn through M; a translated contact need not pay at its trace or slot. `ESCAPE.md` §§2–7: at arbitrarily large ★-soluble p≡1 (840), its exit tests miss on many v=t=1 minima through q≤ℓ^(2−ε) (ℓ least nonresidue); no exclusion at all minimizers. (z122 `notes/z122/`, PROVED rel. each §0) `FREEDOM.md` §2 escapes the two REM plants via one uphill rebound, not arbitrary traps. `DUAL.md` §§1–8, `RESCUE.md` §§1–3 and `FLOOR.md` §§2–4 limit selected pivot, cut or low-cost exits, not higher-cost resets. `SHEETS.md` §2: separate least-lift traps (CERTIFIED, Python + Opus; infinitude CONDITIONAL on Schinzel H), not their union. **Scheduled exits and pooling** (z122, scoped Opus reviews `data/z122/xreview/`): at relative density one `FAN.md` §§1–2 excludes its two cuts even with the stated extra depth at any site of a full dyadic PIVOT schedule; `BACK.md` §§1–5 excludes small terminal defects for sufficiently long small-width chains under aggregate factor budget (3) outside ≪X/(log X)² integers in [X,2X]. See `EVEN.md` §§1–5 and `ROUND.md` §§5–6,9–11 for fork and shared-key restrictions. `RIGID.md` §§1–6: at almost every hard prime, one can choose p^(.4+o(1)) signed chains whose pooled diagonal primes, even to arbitrary powers, support no paying three-slot level. `FUSION.md` §§1–3 excludes separated products; §§8–9 confines specified transverse three-letter hits to O(X^.981) inputs in (X,2X]; §6 generation needs a supplied target. None rules out alternative schedules or fresh factors. `WILD2.md` §§7–11 (METHOD-CX): counting simultaneous drops of reduced numerators alone can be misleading even away from PIVOT; §7 below. (z126 `notes/z126/`, PROVED rel. each §0) Even sharing any denominator or level, `SYZYGY.md` §§3–10 isolates a cost-two pair through `p^c` in its one-nonunit row graph on many soluble primes. `MIX.md` §§2–10: even globally cheapest mixed edges can be isolated and unpaid (the specified edge graph only). `WILD4.md` §§1–5: the specified failed windows allow every ordered pattern of retention of their large prime across a negative cluster. Not arbitrary starting rows. (z127, `notes/z127/SIGNED.md` §4, PROVED rel. §0) On positive lower relative density in each hard class, on every direct (6) with n<p any completion at n costs >f^(1/6−δ) in factor change relative to N,T (fixed 0<δ<1/6), even with arbitrarily many such slots paying both types for each fixed requested count.
* (z117 `notes/z117/MACH386.md` §§0–11, live Opus ACCEPT `data/z117/xreview/REVIEW_MACH386.md`; Assessment for transfer, PROVED rel. §0 inputs for tests; METHOD-CX) Audit of selected internal engines in `openai/math` (`25d68c071b48`) families 386 (`S,R,B,C,FunctionFieldBSD,RADCOM`) and 383 (`V,T,A,Z,W,SharpHigherABC`) finds no ES/B2 transfer (§0 table; unverified TeX lemmas, static Lean paths and named Lean-checked comparator results [unrefereed] kept distinct): self-imposed `(3)` toric log-tangent denominators use only private primes and fail on the whole initial menu `J ≥ p/(C log^α p)` (`C>0, 0 ≤ α < 2 log 2 − 1`) at almost all primes (saving `η(0)≈0.086`, not a failure of `U_II` or isolated tests, §§1–3); minimum-height split quadratic orbits preserve products/congruences with whole-power contractions under one-pair ideal operations (§4); BSD trace model: one fixed law with `≥ 1/2` good mass at every large `q` would suffice, `q`-adaptive 100% need not, and `B:61707` small forms share false positives at `577, 4545` for one prime set at a time (`b>6`, large gain; varying-orbit multiplicity rel. Lean-checked Dirichlet GRH [unrefereed], §7); `T`/`A` order-2 label twins preserve cut ranks/entropies while toggling hits at `102001` (`t=116`) and `t=16` (joint-menu extension CONDITIONAL on Dickson, §8); Tate–Witt fixed-length, fixed positive column-fraction and relative-jet-order least-lift detectors (nonzero substituted det) barred by a degree-uniform Witt index moment + projection hypersurface (priority unchecked), with sharp `D/m ≍ √p` for coordinatewise independent two-digit lifts (some `m` and multiples, not arbitrary `m` or correlated lifts, §9).
* (z117 `notes/z117/CAT4.md` §§0–13, live Opus ACCEPT-WITH-SCOPE `data/z117/xreview/REVIEW_CAT4.md`; BARRIER-SCOPED / METHOD-CX / NULL on Category 4; see §4.1, §4.9, §6 B3/z60 above for §§7, 9, 12, 13) Clean-room Category-4 sweep across 20+ conjecture families and theorem comparisons finds no clean `Conjecture ⟹ ES` implication (§§6, 10–11, Assessment; §10 Vandiver/carry rank controls at `241, 3361, 5569` with `5569|B_938`, EVIDENCE). Scoped obstructions (PROVED rel. cited inputs): inverse-carry graph `(r, (rs−1)/p)` meets degree `D<p` plane curves on `≪ p^{5/6}D^{2/3}+Dp^{3/4}\log p` labels, barring sparse termwise degree `o(p^{1/4}/\log p)` polynomial localization on fixed cells (priority unchecked; not global cancellation, §§2–4); positive finite-weight Darmon approximation on finite local sets with prescribed primitive square packets (`x_p` unit, `χ_p(−x_p)=−1`, 3 moving poles, even order for global square product) holds even at `8/131, 8/241` and `II₁`-miss `3361` (§8).
* (z133 `notes/z133/`, BARRIER-SCOPED, PROVED rel. each §0) **Incompatible finite lifts.** `LIFT.md` §§3–5, `TWODIC.md` §§6–10: at each prescribed nilpotence class separately, weak tests with dyadic geometry can pass even for 8/131 and 8/241; the rational seed and ramification may change. `TRANSFER.md` §§8,10–11: each specified TWODIC single-edge displacement ultimately fails at a finite depth under (16), regardless of sensors. `THAW.md` §§1–7: for separate rank-two sections, even fixing nonrational dyadic points with exact sum, one Kummer axis per section and a finite-support limit of valuations prime by prime does not ensure convergence to a continuous global section (chosen Frobenius mismatch). These obstructions do not use GLN; they do not rule out a different coherent construction.

* (z135 `notes/z135/`, BARRIER-SCOPED / METHOD-CX, PROVED rel. each §0 unless noted) **Disjoint root supply (notation in §7).** `TANDEM.md` §1 CERTIFIED (Python and independent Opus engines): 2521 misses integral pairs with integral M on X without p and Y even with repetitions and 1, all prime-power R; 295201 misses on all three full budgets with integral M and integral roots >1, all prime-power R. Both have other exits. `STEEP.md` §§1–7 (rel. Dirichlet GRH): for each fixed b≥2 infinitely many soluble p≡1 (840) with least nonresidue ℓ between 10⁻⁵ and 2·10⁻⁵ times log P (P the dyadic scale) have no distinct integral pair at any integral M, simultaneously for X (even with p) and Y at all prime-power labels with `ℓ|N`, N equal to `(p+R)/4` or `(pR+1)/4` respectively. For `B(M)≤(log P)^b`, any pair there needs two distinct genuine fractions and `(log P)^1.03<R<(log P)^2.7`. `RADIAL.md` §§1–7: for distinct integral roots >1, integral M, X without p or Y separately, maximum prime R has quantile order `L³/w` and maximum R with global ± has order `L³`, `L=log P,w=log L`, among dyadic primes 1 mod 8. Repeats escape. `ALLOY.md` §§3–4 and `OFFSET.md` §§1–4: at almost all these primes and all R above a sufficiently high log power, a distinct disjoint rational ± pair requires the specified even one-leg branch on X or Y. `RANKS.md` §§3,5: even mixed pairs with arbitrary overlap are absent at such X, with at most one unordered completion per type. `LADDER.md` §§1–4 bounds R on Y for distinct funded ± pairs by `O(p^{13/9})` unless `rs=M` in ℚ; for all distinct such pairs `o(p²)`, ineffective (Siegel), versus possible `≍p²` for repeats. (z136 `notes/z136/`, PROVED rel. §0 unless noted.) `LOOSEN.md` §1 CERTIFIED (Python + independent Opus): 2521 misses two genuine fractions on full X,Y even with repeats, arbitrary R and M, global ±. `TWINE.md` §§1–5: on `≍X/log^{3/2} X` soluble hard primes no paying Y row has a prime `q^v∥N`, `v≥2`, with `ord_R(q)≤3v+1`; `3v+2` is attainable.
* (z135 `notes/z135/`, BARRIER-SCOPED / METHOD-CX, PROVED rel. each §0 unless noted) **Pooling budgets.** `COSTS.md` §§4–7: any fixed number of initial Jacobi-forced offsets can have independent X,Y hit/miss patterns yet at most one funded root per rational reserve on each, S misses even doubled. `COLLIDE.md` §§3–4 separates full coverage from its nontrivial equal-sign pair test in both directions (CERTIFIED, Python, review scope in §0). `BRACE.md` §§2–6, CONDITIONAL on Dirichlet GRH: almost every pair of its selected X rows can share a one-copy repair, likewise Y, yet all three budgets miss on the chosen labels. Not a joint obstruction over all labels. `ORBITAL.md` §§2–6 and `LOGJAM.md` §§1–7, CONDITIONAL on their fixed-list affine Hardy–Littlewood hypotheses: all three slot tests can fail through the first negative layer at depth `≍ℓ^{1/(1+ρ)}` (`ζ(ρ)=2`, ℓ the prescribed large least nonresidue) of the divisor graph rooted at 1, or throughout LOGJAM’s bounded-HJ-length pooling process even with feedback, respectively. `ARCADE.md` §§1–8: exact joint moments of restricted tests of fixed order at small primes and `√f<q<f` coexist with `H_ES=f>exp((log p)^κ)`, κ<1/4, using a **weighted** law. (z136 `notes/z136/`, PROVED rel. each §0.) `NECK.md` §§1–6: even half-use in rich balanced fibres (analytic steps sketched) can leave overdraw near `Ω(L)/8` while every Jacobi-forced shift through any fixed multiple of the least nonresidue misses. `ISOLATE.md` §§1–5: at constructed soluble primes saturated strongly connected **signed** block systems can miss on all three faces of one negative label. `TURNSTILE.md` §§1–5: subgroup starts on squarefull reserves need not give a single paying S or negative X,Y label even at soluble primes.

* (z136 `notes/z136/`, BARRIER-SCOPED / METHOD-CX, PROVED rel. each §0 unless noted) **Overlap.** `WEAVE.md`: integral minus paths paying and covering the terminal debt compress to a pair or repeat. Without coverage they can require arbitrarily many roots at `ω(R)=3`; rational paths can need unbounded length even at prime R. `CLIMB.md` §7 CERTIFIED (Python + independent Opus): 2521 has no Y payment by a minus pair with genuine product overrun. `LIFT.md` constructs hard primes where overlap on X using p pays but no disjoint pair except two units works on either specified label, even allowing both other faces. `COBRA.md`: BRACE's integral common words at distinct X,Y labels pay even without coprimality; an enlarged fractional word misses all six slots at `p=1074483481` (§1 CERTIFIED, Python, both Opus replays and A’s independent divisor test). `INTERLOCK.md` §1: a shared p-free `w²≡1` on coprime X,Y labels with `B(w)|N` on each and `w≠1` also pays, even with mixed signs. `BRANCH.md` §§1–4: outside the elementary `p+1` exit there are just two regrading tests for mixed donors; simultaneous failures on all such donors at selected soluble primes CONDITIONAL on affine Dickson.
* (z136 `notes/z136/`, BARRIER-SCOPED, PROVED rel. each §0 unless noted) **Retaining the starting factors.** `WRAP.md` §§1–5: outside power exceptions, every denominator w of every solution loses a power from RECUR's projected factor D in `gcd(D,4w−p)`, in §1's small-defect range. `SQUARE.md` §§1–4: at almost all primes even the three-comparable-primes template without the rich prefix fails for the stated static search. `LATTICE.md`: on constructed soluble inputs retaining ℓ in a static label forces many large factors even with the two ordinary residual numerators allowed small product. `ODD.md` §§2–7: at `≫X/log² X` primes one distinguished solution is not the output of any disjoint pair with both roots nonunit; every other solution needs a fresh prime in each denominator and at least two fresh primes overall. `PINION.md` §§3–7 has soluble inputs where no other rational triple with all reduced denominators `≤p^δ` retains even one slot or pair ratio of a selected half-integer triple within the stated power-height allowance.
* (z136 `notes/z136/`, BARRIER-SCOPED, PROVED rel. each §0 unless noted) **Doubled words and pivots.** `FOLD.md` §§1–5: at `p≡1 (8)` two distinct negative inverse pairs at square price ≤2 in one class force Type II; arbitrarily many isolated near pairs need not collide. `LAND.md` §2: at every large hard prime one static slot has two ordinary numerator-product minimizers but no independent third through `p^.29`. `CENTER.md` §§1–6: PORCH’s §1 high launches remain isolated even interleaving arbitrary share pivots with rational edits of height below the stated `x^{1/3−o(1)}` threshold. `AGGREGATE.md` §2 (rel. Gallagher): at selected hard primes (p chosen last) `≍log p/log log p` labels can share the same p-weighted word and miss on all three faces. `CUBE.md` §§1–4: exchanging the two projections closes in eight terms; for fixed δ>0, all large p and `C≥δp²`, at most two unordered states per C. `UNBIND.md` §§1–5: at almost all primes 1 mod 8, minimizing the Y discriminant parameter forces closer balance than any payment or arm of a disjoint pair, even after changing labels and faces. `JUNCTION.md` §§1–3: at every large prime 1 mod 4 some `m≍p^{159/160}` forces even the smaller overspend `≫p^{1/80}` on all doubled Y words (not m=4).
* (z136 `notes/z136/`, BARRIER-SCOPED, PROVED rel. each §0 unless noted) **Negative continued fractions.** At selected soluble primes, `GAUGE.md` §§1–8: all eligible negative labels of signed rational height `≤c log p` miss X,Y,S; least such height paying S without cutoff is exactly the ET minimum `f>exp((log p)^κ)`, κ<1/4. Separately `FRAME.md` §§1–5 (analytic adaptation §3 not fully audited) gives just eight labels below its determinant/height cutoff, all missing even with the indicated rescalings. `SPRING.md` §§1–5: a finite dictionary through length four and height `(log p)^c`, fixed c<5/3, at selected large fixed least nonresidues q, with no negative exit of length ≤3 inside it. Yet on the same primes one actual sign-preserving divisor rescaling from `2q` or `3q` exits. Unrestricted factor rescaling traps on separate primes in §6 additionally CONDITIONAL on affine Dickson; the longer-word extension separately assumes HU. `DIAGONAL.md` §§1–5 (MESHES adaptation at interface level) matches ET and HJ minima with different costs 3 and f for signed-triangle repair (multiplier times winding in absolute value).

## 7. Open sub-problems that are well-posed and plausibly tractable

Ordered roughly by (relevance to the lower tail) × (tractability), an Assessment. None is claimed to lead to ES.

* **Finish a defect descent at fixed p (z121, Assessment; `notes/z121/REM.md` §§1,4–7, `PIVOT.md` §7).** Write `q=4st−1, Q=4uv−1, w=qu−pt, r=4vw−q`. For positive integral s,t,u,v, r=1 pays directly. At each sufficiently large hard prime, `PIVOT` (7) gives Θ(log log p) consecutive strict drops changing q, with χₚ(q)=−1 at every site and last r≪p^.4 (PROVED rel. §7 incl. Dirichlet GRH as in z84 `LIT_SCOUT` §2; without GRH only final sign imposed and r≪p^(.5−.00005)). The length upper bound uses p>16w² and 0<r<4w throughout. (z122 `notes/z122/`, PROVED rel. each §0) With rebounds allowed, **small-diagonal payment is an existence problem, not a reachability problem**: `FREEDOM.md` §2 gives a signed product-divisor reset path from signed r<4q paying at some m≤√p/(48q) iff a signed Type II packet R=1 exists in that range. At sufficiently large hard p the same holds with endpoint bound √p/(144ℓ) if q≤√p/(144ℓ), via the least-nonresidue hub (ℓ the least nonresidue). The REM §§7–7.1 traps constrain specified rows and monotone resets; one uphill rebound escapes both using their planted witness. Can one force the packet, or a Type I exit outside the schedule (§6)? Separately, `WILD2.md` §§7–11: for opposite owners `4uv≡1 mod p`, χₚ(u)=−1, the reduced numerators after subtracting `1/(us)+1/(puv)` or `1/(vt)+1/(puv)` from `4/p` (s,t the ceilings of p/(4u), p/(4v)) can both fall by factors >exp((log p)^.1) at each of Θ(log log p/log log log p) paired steps of a designed chain at every sufficiently large hard p. The gcds are planted and both final costs diverge. Can one switch ownership while controlling the *remaining* numerator instead of the number of drops?
* **Sustain whole-debt decreases to payment (z134–135, Assessment).** At a hard prime p, `k≡3 mod 4`, `0<k<p`, set `x=(p+k)/4`, `G|x`, `k|T+4Gu²` for `T=1` or p, `d=(u,x/G)`, credit `Gd`, debt `u/d`. Debt one suffices. The strict target uses minimum debt over both types, all lifts and all credits **at each selected level**, not over levels. At a new level a displayed minimizer must credit the preceding debt in full and have smaller debt; earlier credit may be released. See `notes/z129/CHARGE.md` §§3–4 for the lock, `notes/z130/HEIR.md` §§1–4 for conditional inheritance. Below, zNN refers to `notes/zNN/`; see each §0 for exact assumptions and review scopes. Write `L=log p, w=log L, X=p^.05`. Dirichlet GRH and Hughes arXiv:2612.15815v1 **proof internals as adapted**, where used, are unrefereed here.
  * **Two distinct relaxations at each sufficiently large hard p** (z133, PROVED rel. §0 incl. Dirichlet GRH; neither uses Hughes or (Q)). `STABLE.md` §§1–4,8–9 gives Θ(log w) whole drops by factors `>exp(L^.93)` with adaptive choice of either type. Only the launch is an unrestricted minimum: later lifts have full credit x but use long roots. The final debt exceeds `p^(.99a)` at initial scale `p^a`. With a shorter path §§10–13 reach a minimum over just `G∈{x,x/Q}` (Q least nonresidue); separately `CUSP.md` §8 reaches one over `x/G≤X_R p^(10^−12)`, not the central coefficients. Conversely `HOP.md` §7 stays at unrestricted minima from ≍`p^.0377` to polylog debt but every step is **partial**: new credit divides the previous debt y and exceeds `y^.525`. §§4–6’s repeated splits and catch-up use different paths. **Joining at the same p:** `BACKBANK.md` §§14–17 adds one final whole step to a modified partial path (last partial exponent .5005, earlier .525). From `L^17000<Y<L^18000` (e.g. `Y=L^17719` by §14’s backward choice `M=L^10000`), go to scale `Y/(log Y)^10` CONDITIONAL on rescaled CUT incl. Hughes, or to one supplied KIT bank’s b CONDITIONAL on §17B incl. Dedekind ERH. The whole step uses an exhibited minimizer, not cumulative credit. Separately `RESTART.md` §§1–6 (PROVED rel. §0 incl. Dirichlet GRH) links ≫w whole drops through very large **nonminimal** cofactor debts to a restricted minimum and a fresh STABLE path at `p^.05`. The alternative with fixed earlier length can reach a polylog unrestricted minimum. Neither restarts from an arbitrary small incoming debt. Can one preserve both properties at successive new lows **for every sufficiently large hard p**? Compare `STAIR.md` §§1–4 (engineered primes only; §6 above).
  * **Two strict moves** at each sufficiently large hard p (PROVED rel. §0 incl. GRH and Hughes as adapted). z132 `HUB.md` §§1–5 gives `H→b→c`, `X<b<2X`, `H/b>4L^.47, b/c>L^.09/2` for ≥`X L^−.13` distinct b. z133 `ONETAG.md` §§8–9 permits `H,b,b²+4pg,c,c²+4pe` pairwise coprime at the same b count and ≥`X L^.10` distinct **pairs** `(c,e)` in row 2 (not distinct c). Keep z131 `TWO.md` §§1–3 for extra prescriptions and `DUAL.md` §5 for factors `>4L^.58, >L^.35/2` at ≥`X L^−.30` b. For a thinner population at `X′=p^.04`, z133 `BEND.md` §§1–4 (PROVED rel. §0 incl. internal PRIMITIVE/Hughes adaptations) gives **both ratios** `>exp(10^(−25)(w/log w)²)` with ≥`X′ exp(−O(w²))` distinct middle debts, even crediting the opening price. The exhibited last minimizer covers the middle debt; this is not required of all minimizers. On the original Ω of `notes/z129/BIT.md`, `notes/z130/TWIST.md` §§1–3 (PROVED rel. §0 incl. Dirichlet GRH) permits a prescribed next residue modulo `D≤L^.0001` on ≫`|Ω|/log L` arrivals **if** a bit at `s≤L^.0001` is favorable.
  * **Small scales.** At the polylogarithmic scale `Y=L^1000`, z132 `CUT.md` gives either two strict drops or a single drop from ≥`exp((log Y)^8/4)` to `(Y,2Y)`. To bridge the concentrated case, force **one** squarefree subset product on an earlier debt. In the modified dichotomy of `KIT.md` §§1–6, small quotients are covered separately on most pairs under the specified weights (post-review edits to §§1,5,6 not re-audited). At the longer scale §7 gets full generation on most weighted pairs in the banks case (CONDITIONAL also on Dedekind ERH), not a one-use hit. In z133 `TENSOR.md` §§7–9 and `DIRECT.md` §§6–7 (CONDITIONAL also on the indicated uniform Hecke input), in a modified banks branch at `Y=(L^1000)²`, variable tags allow an actual one-use −1 hit outside incidence mass `≤n^{−δ+o(1)}` **at multiplicity ≤n^(1−δ)**, fixed `0<δ<1`, n the bank size. Force mass there; the crude upper bound on multiplicity is far larger. `BUNDLE.md` §§1–6 supplies prime arrivals on a different law with no unrestricted middle lock. z134 `DILATION.md` §§4–5 (CONDITIONAL incl. supplied DIRECT §6 bank and TENSOR §9 inputs) randomizes power-sized tag products: full-group hits outside absolute incidence mass `≤n^{−δ+o(1)}` at **per-tag-product** multiplicity `≤n^(.998−δ)`, `0<δ<.998`. Still a link, not an exit.
  * **Coding and reuse** (z133). `SEED.md` §§1–5 (CONDITIONAL incl. Hughes adaptations) uses comparable prime bands for two whole drops down to scale `exp(exp(10²⁴(log w)³))`, still not polylog. Its §§7–10, CONDITIONAL on Dirichlet GRH and a sufficiently repeated sign-spanning shift (not known even to occur), get ≫log I strict whole moves by nesting divisors of that one shift (I supplied primes). In a different law `GRAFT.md` §§1–6 (CONDITIONAL incl. FUSE, BACKBANK’s Kummer estimates and §0 inputs) reuses one residue fibre: for any fixed N, ≥`L^N` strict whole moves with polylog debts given a good FUSE b with `w^100≤I_b≤K` (GRAFT §1), or `I_b>K` **and** sign span (S). The absolute exceptional mass can swallow the entire intermediate tier. Neither existence of that bank nor a payment is forced. See `FUSE.md` §§1–5, `SPLICE.md` §§2–3,7 and `SOLID.md` §§7–8 on the obstruction: an odd character can veto the required square class, and small first moment is not small incidence at extreme multiplicity. Force the sign on **one** actual shift, or discharge the diffuse arrivals. For the actual diagonal target see z134 `ANCHOR.md` §§1–2: given its tag hypothesis, a miss forces `N^{1−o(1)}` rather than `N^{1/2−o(1)}` times uniform off-diagonal collision probability at FUSE’s short-product length (PROVED rel. §0). Rule out §7’s simultaneous restrictions on a large-minimum-degree subgraph if the intermediate misses have positive mass (CONDITIONAL on FUSE inputs and ANCHOR §7’s **not fully audited** β-order extension of FUSE §§3–5).
  * **One small whole link** (z133, PROVED rel. §0 incl. Dirichlet GRH). `FALL.md` §§5,8 gives one at bounded complementary labels for each fixed least nonresidue ℓ, or labels ≤`ℓ^{5+o(1)}` as ℓ grows. `DASH.md` §§1–7 gets ≤`ℓ^{13/4+o(1)}` for growing ℓ with adaptive coefficient, not requiring ℓ in both labels. Not a second guaranteed link. The standard further split in FALL §5 pays iff `w|J` in its notation.
  * **Three strict moves** (CONDITIONAL on z131 `THREE.md` §§0–2). On another population `H>4b → b∈(X,2X) → c∈(X/4,X/2) → z∈(X L^−.005,2X L^−.005)`. The proposed estimates `INTERSECT.md` (1),(9) (corrected local law and shear) and `SIDESTEP.md` (4) (single large prime vs rough integers) were audited in parts, not end to end after fixes. Under that stack **and** its own sketched adaptations (§§2–3, §6 (9); full review owed), z132 `TAIL.md` gives ≥`X exp(−L^γ)` distinct z for fixed `γ>4 log 2−2` with a smaller first bank and a changed third move (add .008 to the threshold with THREE’s first two moves). For a fourth move **at the end**, obtain its profiled (1) with `θ+B<.5` (e.g. θ=.134 via the open signed moment (5) in `HUB.md` §6), **and** bound weighted collisions at z across different corrections by TAIL (10). HUB’s ordinary .13 does not give that supply; TAIL §§7–8’s power savings for low-height affine relations or a fixed shift with small slopes do not sum over all shifts. **Changed correction** (z133 `COLLISION.md`, CONDITIONAL, adaptations partly sketched). Pooling shifts after taking a prime out of the multiplier gives ≥`X L^−1.183` distinct c with a third move under §§4–5’s MANY/TAIL inputs. §§6–7 give four moves with ≥`X L^{−.49146−o(1)}` distinct c if **both** new signed moments (11) and the §0 stack hold; `SIGNED.md` §§1–4 substitutes open Laplace-mask bounds, not supplied by the two-point estimate. **Prepending** one move is different: `PUSH.md` §§1–3 and `SHOULDER.md` §§1–3 get four strict drops CONDITIONAL on THREE’s inputs if `m|5p+1, m≡11 mod 20, 1024X²≤m≤p^.156`, with the same terminal scale. No uniform m or new ES coverage: z127 `WILD.md` §§2–2.1 already pays the whole branch at p≡4 (5), and all but a relative-density-zero residual at p≡1 (5) (PUSH §4). No supply of m in that residual is inferred.
  * **Other sufficient tests for three** (z133, separate populations). `COLUMN.md` §§1–5 on selected BEND endpoints at `p^.04`: one compatible Type II correction at one **listed** multiplier suffices (compare BEND §5 (7)); parity and large-divisor obstructions remain (PROVED rel. §0). `SYNCH.md` §§1–3 prepends at a medium divisor of `ph+v` satisfying (1) (PROVED given (1), rel. §0 incl. BEND’s adaptations). No such input is forced. `PINCH.md` §§1–5 (PROVED rel. §0 incl. Dirichlet GRH): for `10¹² w log w≤λ≤L^.01`, 115 distinct eligible q at one good B in its prepared union Ω at `Y=exp λ` give three strict whole moves without Hughes (43 with Dedekind ERH). Otherwise ≫`|Ω|/log λ` distinct B have a first arrival. This counts **inside** a sparse union of progressions. The fixed-target loss in `GRAFT.md` §6 remains. At `10¹³ w log w≤λ≤w²`, z134 `FIBRE.md` §§1–5 can append **two further strict whole moves at unrestricted minima** on all but `o(1)` of its actual rough launch incidence, with no multiplicity cutoff: first target a variable negative square, then −1 modulo that new debt. CONDITIONAL on §0 incl. a sign-capable donor, a terminal bank and BACKBANK’s analytic inputs; neither supply is typical (§6). Obtain a replacement that can actually be forced at p.
  * **CM packets at fixed p** (z132–133, Assessment; `notes/z132/GLN.md` §3). Would stronger Ramanujan and Lindelöf inputs buy a specific extra congruence in z131 `SCALE.md` §§2–3 that forces an unrestricted minimum or payment? Price the level and test losses first: any fixed power saving already suffices for the current bank. z133 `COST.md` §§1–6, CONDITIONAL on (CM) and §0 inputs, screens the Type II minimum exactly and gives an unrestricted lower bound `>p^(1/8−ε)`; neither requires a GLN upgrade. The later divisor in SCALE §6 remains unspecified. SCALE's restricted minima are not HUB's; this does not supply (Q).
  * **Any fixed length** (z132, CONDITIONAL). Prove `SMOOTH.md` §1 (Q): for each prescribed p control roots of `c²+4pg` at primes `q=p^{.05+o(1)}` with simultaneous progressions in c and q. With the other inputs (including z131 INTERSECT (9), SIDESTEP (4)) this permits predetermined menus of `L^{o(1)}` correcting coefficients and bounded-factor drops; the last debt is still ≍X for fixed length. Alternatives: §8’s positive moment (MT; implication sketched) or `QUADRATIC.md` §§1–6’s two-sided empirical single-label (A) plus one-sided crowded-label (B) (spacing handoff at `76a629a19` and later edits not separately audited). **All these targets are open**: even one extra medium prime beyond the base in QUADRATIC §2 presents a large-discriminant problem. No iteration from arbitrary states or to one.
  * **Growing length at unrestricted minima** (z133, CONDITIONAL). `REFRESH.md` §§1–4 reaches `⌊.009 log w/log log w⌋` strict whole moves at terminal scale `p^{.05+o(1)}` under (Q) or modified (A),(B), still with the signed forward inputs. Alternatives for both inverse estimates: `CROWD.md` §§6–7 and `MOMENT.md` §§6–8, thin actual-root exceptions or the positive score tail (PT), with constructor-chosen roots where specified. `RECIP.md` §§4–6 trades for a signed dual test; none proved. `BARY.md` §§1–4 cancels a packet of root phases; the residual hypotheses are equivalent up to constants to the corresponding restricted tests. Separately `REFRESH.md` §§8.4–6 would give Θ(L) strict moves down to `L^{2+o(1)}` under corrected (E),(F′) at those scales and §0 inputs including Dirichlet GRH. Use log-q weights: the earlier unweighted flux test fails the model check. No implication from (Q), arbitrary-start guarantee or payment.
  * **Actual endpoint** (z132 `HINGE.md` §§2,5–6, PROVED rel. §0 incl. BV, no GRH). At almost all primes 1 mod 4 there are two drops by factors `>p^.002` in (credit, minimum debt) notation: `(1,2rc)→(rt,2r)→(rt,1)`, `2c|t`, retaining the second denominator on the last move. Built from an existing ★ payment. At each sufficiently large p≡1 (4), the **existence** of an unpaid Type II minimizer of shift price and debt ≤`p^.06` admitting a Type II payment at a direct level that keeps its **second slot**, nests credit and covers its debt is equivalent to the short ★ test (15): `p=4ABt−A−B, A<B, A+B≤p^.06`, with t even or `4|A`. Releasing the slot **can** escape short ★ even keeping credit and covering debt, at engineered soluble primes (z133 `RELABEL.md` §§4–8, PROVED rel. §0). At almost all primes in the six hard classes, `FREESLOT.md` §5 (PROVED rel. §0 incl. BV) gives ≥`L^(1−ε)` distinct paid intermediates of CUT **shape**; `ROUTE.md` §§4–6 gives launches, not a paid receiver at every p. `EXIT.md` §§8–10 (PROVED rel. §0 incl. Dirichlet GRH) can request any credit divisor ≤`L^21`, but needs exceptional small-prime weight at an actual level for its bank test. Force one payment without assuming a solution. Full sign span alone does not give the final divisor (`notes/z128/REVERSE.md` §6); uniform retention of z127 BANK’s rich level is REFUTED (`notes/z128/SCARCITY.md` §§1–2, PROVED rel. §0).
  * **A sufficient exit, not another length target** (z134 `VEER.md` §§1–4,6, PROVED elementary). At `p≡1 (8)`, `R≡3 (4)`, on the same shift `(p+R)/4` (R<p) or `(pR+1)/4`, `ω(R)` funded cuts of §2 on one root path satisfying (2)–(3) suffice for payment covering the terminal debt. Can one force even one funded dependence? The root divisors must fit the actual prime valuations, not just the residue classes. For an alternative with no such path, try `COMPANION.md` §§1,6 (PROVED elementary, primitive split of §6): for prime `p≡1 (4)` with `V=4t²<k<p`, `k≡3 (4)`, `k|p−V` and `4V(k−V)|(p+k)²`, a Type I solution retains the whole `p+V` in its lcm, even on examples missing both original targets mod 4t (§5, PROVED rel. §0). See §6 above before positing universal supply.
  * **Which root supply?** (z135, PROVED rel. each §0; open question is Assessment.) For primes `p≡1 (8)` take X,Y,S at `R≡3 (4)` with budgets `p(p+R)/4,(pR+1)/4,p(R+1)/4` respectively (`R<p` on X,S). Write N for `(p+R)/4` on X or `(pR+1)/4` on Y; for a reduced positive ratio let B be numerator times denominator. A disjoint VEER §6 paying dependence with incoming `b=1` and roots different from 1 compresses to `r,s≠1`, `B(M)B(r)B(s)` dividing the budget, `r²≡s²≡−M`, `r≡±s mod R` **globally** (`ALLOY.md` §§1–2). The converse already pays: use r/s for minus, rs/M for plus. In ALLOY’s primitive coordinates (3), a triple can come from repeated nontrivial roots iff `A(UVt)²` is not fourth-power-free. S-list payments require a repeat. Can one force the square expenditure or escape through overlap? `HELIX.md` §§1,3–5: the plus path test with funded reduced edge product compresses (one root may be 1); minus can pay from two unrestricted minima on Y when no disjoint pair works there except two units. No universal pair follows.
  * **Genuine fractions at linked labels** (z136 `notes/z136/LENS.md` §§1–7, PROVED rel. §0 incl. Dirichlet GRH and z135 STEEP; see §6). For `P<p≤2P`, `L=log P`, prescribe prime least nonresidue ℓ in `[10⁻⁵L,2·10⁻⁵L]`. Among primes 1 mod 840 with that ℓ, for a proportion `1−o(1)` each of X,Y has `L^(√5−2+o(1))` linked prime powers R (`ℓ|N`) with a disjoint pair for some `B(M)≤L^b`, fixed b≥2. Already prime R and `M=ℓ` achieve the lower exponent. Two genuine fractions work, **three** disjoint roots at one such reserve cannot. Separately, for every reduced progression of §1 Thm A (`840ℓ|W≤P^(1/2−η)`, ℓ negative, not necessarily least), relative exceptions to two-coordinate coverage on some linked prime R on each face are `≤exp(−L^β)` for fixed `0<β<1−4/(e log 5)`. Not an assertion for every member, or at bounded ℓ.
  * **Can one bring a funded Y root into paying range?** (z136 `notes/z136/`, PROVED rel. each §0, question open.) `PORCH.md` §§1–5 forces one rational root at each prime `p≡1 (4)`, even dual pairs `r,s=M/r` individually funded at hard p. The exhibited quotient still overdraws. Outside `rs=M` in ℚ, distinct individually funded rational roots sharing M with global ± require `R≪min(p³/B(M),p^{17/6})` (§§4–6). For `N=(pR+1)/4`, `r²≡−M`, `B(r)B(M)|N`, put `s=min(num r,den r)`. `CONE.md` §§1–6 gives `R≪min(p⁶s⁴,p⁷s³)` and `log(R/s²)≤4√(log p log s)+O(log p)`; fixed coefficients admit a minimum test, not a way of forcing the right coefficients. `BILATERAL.md` §§1–3: an **integral** root (1 allowed) exists iff `C|p³+4k` for some `C≡3 (4)` prime to p, `k|((p²+C)/4)³`; `R≪p⁶/ℓ²`, ℓ the least nonresidue. The sharp large examples cannot pay at that R. For `T=(p²+C)/4`, some corresponding word at C pays iff `C=pd+4z`, `d|T`, `z|(T/d)²` (`CUBE.md` §§1–3). Can the cubic divisor test, then full divisibility, be forced?
  * **Vary the reserve** (z135 `BRACE.md` §1, `COSTS.md` §§2–3, PROVED elementary). At coprime X,Y labels, one positive ratio ≡−1 at both, with B dividing both `4N²` (N the respective `(p+R)/4` or `(pR+1)/4`), already pays both slots by Vieta descent. On one budget, draw arrows `a→b` between disjoint blocks if `b≡−a²`. A cycle of n distinct positions pays unless n is even and `ord_R(−a)=2^n−1`. Can the blocks be chosen along with R at one prescribed prime? No such supply follows just from modular square roots.
  * **Independent one-place test** (z133 `TRANSFER.md` §9, CONDITIONAL on the pinned GLN type-(0,4) pro-2 law and §0 dictionary; no adoption). Supply three separate sections on the thrice-punctured line, each geometric at a ℚ₂-point at 2, with dyadic sum 4/p, finite Kummer support and the indicated signs and valuation alternatives. A solution also supplies them. The problem is coherent existence, not decoding; see §6 on truncated impostors.
* **Choose an asymmetric exit (z124, Assessment; `notes/z124/`, PROVED rel. each §0).** Winding one at O is full Type II; symmetric one is exactly II₁, a proper subfamily missing at 3361 (`notes/z122/THREE.md` §8; `notes/z84/GEOM_LATTICE.md` §§7,12). Keep global odd, symmetric odd and specified-center minima separate. At 7681 one prescribed symmetric minimum resists even arbitrary symmetry-preserving signed two-run changes; its last turn pays with a new partner, and different minima at the swapped and dyadic centers admit tilted folds (`PATCH.md` §4, EVIDENCE incl. Opus checks). At 3361 the 2→1 move after a symmetric deletion **refits** the partner (`DELETE.md` §5); the first deletion itself cannot be universal (`DELETE.md` §6). Assessment (z126, `notes/z126/CONTROL.md` §7): it remains open whether all the (12)-admissible interiors and `TILT.md` §5 (11) shrink misses can coexist at that middle-split minimum without a Type I exit. (z126, `notes/z126/`, PROVED rel. each §0) `CONTROL.md` §§3–7 and `SYNC.md` §§1–3,6 supply all starts and finishes in all `0<4us−p≤c√p` windows at **one** subpower odd winding, even on first O returns. The construction uses E padding. Even when both internal portals are forbidden one can select any ≤p^η marks from a common table of ⌊p^(1−ρ)⌋ projected f turns as the exact intersection at one odd winding `p^η≪ν≪p^ε` per end prescription (`0<η<ε<1/2`, `0<ρ<1/2`; constants including c depend on all three). This repeats a hub and does not target paying labels. At the true unrestricted odd minimum, can one exploit the simultaneous complementary bound `λ>√p/(ν+1)` at all cuts with d>1 (`CONTROL.md` §7 (12)) and residue matching across optimizers (`MIN.md` §§1–3) to force a cheaper odd return **or** a Type I solution? Mere activation of every factorization does not force opposite classes. (z127, `notes/z127/MIDDLE.md` §§3–5, PROVED rel. §0) At odd r≥3, √p≥100r, one centered λ≤√p/r on a middle-sum optimizer forces **every** exact-r return to be the same flat pair up to tape exchange. Assessment: in the wide case, can residue matching or a Type I transfer bypass the absence of narrow cuts? (z128, `notes/z128/CORNERS.md` §§1–3, PROVED rel. §0) At exact winding three on Mordell classes, MIDDLE (6) requires p≡1 mod 3360 and `4ab−1 ∤ bp+3` for all positive integers a,b. (z129, PROVED rel. §0, `notes/z129/FLAT.md` §§1–4) Here p is a nonidentity square mod 37; the two corner primes cannot themselves deliver FLAT (2) under §4's hypotheses supplied by high price (primes 7 mod 12, larger/smaller <8/5). Assessment: try the varying opening divisor of FLAT §4 instead or force a deep encounter of `notes/z128/ORBIT.md` §§3–4; neither is automatic.
* **Hardy exit at one prime (z120, `notes/z120/`; Opus reviews `data/z120/xreview/`).** At `p≡1 (24)` force a negative-character label with J>0 and score ≥57/121 (`RARETAIL.md` §§3–4,6–7, PROVED rel. cited inputs: sufficient, but only ≫_ε p^(−15/16−ε) forced unconditionally). `SHORTCORE.md` §12’s 5/14 needs a supplied positive three-syllable core. Alternative: control the long-cofactor contribution in `INVERSE.md` §14.3 (46); its nonnegative minorant counts restricted hits, not a positive lower bound. Both (19) and the six-key (32) fail in every hard class (z121, §6 Hardy weights); positivity with additional keys remains open.
* **Projected height (z120, `notes/z120/REGULATOR.md` §§12–14, Opus reviews `data/z120/xreview/`).** Force an independent direction at Theorem F’s cost on some fibre of the broad menu (23) at each large hard prime. Theorem G’s block alone covers at most `O(P^.995)` integers per dyad (PROVED, §13 and §0 erratum). Analytic test (28) CONDITIONAL on rank equality and strong BSD. Assessment: `notes/z120/EQUIVAR.md` §§9–13 imposes more, not an independent source of small directions.

1. **Cancellation on a height-dependent subset of the modular hyperbola.** Bound E(p) = R(p) − M(p) better than the
   elementary bound *by cancellation*, i.e. any non-trivial estimate for #{(x, y) : xy ≡ 1 (mod 4p), x ≡ y ≡ −1 (mod 4C),
   C = (xy − 1)/4p} in a range. *Why:* even a weak power saving would be the first class-aware single-integer input of this
   shape (`PARITY_AUDIT` §2–3).
   *(z52d update, `Z52D_HYPERBOLA.md`, cross-model reviewed.)* The elementary benchmark is p^{1/3+o(1)} (PROVED; ET's
   p^{2/5} is for full Type II), and the balanced block u, B ≍ p^{1/4} has N ≤ p^{1/4}. Its standard one-step
   implementations are closed (PROVED, each scoped to the stated implementation): one-step dualization at fixed conductor
   (≤ K·p^{o(1)} pairs per conductor ≥ q/K, the complete a-sum gives c_d(n)); the Erdős–Turán/Fejér route with max_h |S_h|
   (square-root input reproduces the trivial bound); Cauchy–Schwarz in the function variable (no off-diagonal). For smoothly
   weighted blocks the conductor ≤ m^{1−ε} part is a universal constant up to O(m^{−A}) at primes *and* rough odd squares
   (PROVED), so a remainder bound uniform over rough n cannot give positivity. EVIDENCE (10⁵ primes at 10¹²): block errors
   look swap-Poisson; the RESIDUE_HARDNESS factor lives in the boundary strips, not the interior. Still open: cancellation
   across conductors/frequencies, short-segment beyond-square-root bounds, the 2-cycle count of x ↦ (−p mod x), unbalanced
   blocks. It is no longer "the only lead not ruled out" — it is B2 at its self-dual scale with the standard tools closed.
   *(z53, five lanes, each cross-model reviewed; `Z53_SUMMARY.md` §1.)*
   * **Conditional upper side (z108).** CONDITIONAL on rational-point truncated Vojta as in Hu [Hexagon 2612.02171v1](https://hexagonmath.org/abs/2612.02171v1) Thm 2.1 and Hu’s unrefereed deduction (§§3–6; `notes/z108/HU.md`, `FIBRE.md`): `Σ_{M≥1} R_M(n) ≪_ε n^ε` from the all-numerators estimate, not a positive minimum. Under the same input even all locally clearable packets of `notes/z82/CAP_TO_ES.md` A at fixed n together cost `n^{o(1)}`, as do all `0<A<n` coprime to n with bounded HJ length of `n/A` (`notes/z108/REFINE.md` §§2–3). For restrictions on **every** solution at almost all primes see `STATUS.md` §1D (`notes/z108/STANDARD.md` §§6–11, PROVED rel. §6 inputs).
   * **Unconditional upper side (PROVED; improved z76, z78, z79).** Now, unconditionally for every n ≥ 2, **R(n) ≪_ε n^{6801/21497+ε}**
     (≈ 0.316370, rel. z78 §§7,13, Weil, twice-used stationary phase, divisor/2nd-derivative bounds and Trudgian–Yang *Math. Comp.* 2025 Lemma 1.1 + B-transform; Bourgain fallback `999/3157`, classical no-exponent-pair fallback **`25/79`**, intermediate `13/41`; two independent Opus reviews incl. `REVIEW_ANALYTIC_PUSH_6801_OPUS2.md`, superseding z78's `46/145`, `272/857`, `20/63`; `notes/z79/ANALYTIC_PUSH.md` §§2, 5–8 (z79): exact second conductor differencing, signed `ℓ`-pooling, second Poisson transform and `k(Q+k)` product multiplicity; uniform numerator PROVED (z80, `notes/z80/R_BELOW_619.md` §§2–2.1, rel. z79, divisor bounds, Dirichlet approximation, Erdős–Turán and exponent pairs): for integers `M≥1,n≥2`, `D=n/M²`, `θ∈{6801/21497,999/3157,25/79}`, `R_M(n) ≪_ε n^ε[1+min{n^θ M^{1−5θ}, D^{1/3}, n^{1/2}M^{−7/6}, max(D^{55/181},D^{1/2}M^{−1/4})}]`; CONDITIONAL on EPC, `≪_ε n^ε(1+D^{4/13})`. Fixed-4 `6801/21497` unchanged; no fourth-root `N₂` saving and no breach of `6/19`; external priority unverified; z78 `46/145` inputs in `notes/z78/ANALYTIC_WILD.md` §§7–8, 11–14, z76 `8/25` and `7955/24966` in `notes/z76/ANALYTIC_34.md`, `Z53_SQSIEVE.md` `12/37`, Bourgain `21/65`). Earlier: `Z53_SQSIEVE.md` (12/37; 4/13 conditional on EPC)
     and `Z53_HYPSUMPROD.md` Thm 1 (1/3 − 1/225). Near the cube, a (★) triple is a point (C, k) of a thin strip where
     (4Ck − n)² − 4k is a square, and Heath-Brown's square sieve detects the tie. The bound is uniform in n and valid at
     squares. The gain lives near the cube. Proposition B2 excludes a balanced-block power saving only for the §4
     k-Poisson implementation with Q = qq′ ≤ W, triangle inequalities over frequencies and residue classes, Abel
     summation, and C-sum majorants e_ℓ(W/Q) ≥ c√(W/Q) for |ℓ| ≥ 16W²/n. Other implementations remain unexcluded. The
     missing input is a bilinear (ℓ, C) cancellation, equivalently χ_Q-twisted
     divisor sums near √m of integers in an interval of length m^{1/4}. Lower-bound use (Lemma C3): under (H) and ν(a) ≤ P₀−1 on
     the support of nonnegative weights, quadratic σ-minorants have no positive diagonal main term. (H) is checked on
     finite strips only, not proved for general application weights. Signed auxiliary-sum inputs remain open.
   * **Floors for other tools (PROVED, scoped to the stated majorants; `Z53_HYPSUMPROD.md` Props B, C).**
     * λ-uniform hyperbola box majorants (Weil, Cilleruelo–Garaev, Bourgain–Garaev, Shkredov) are ≥ c·W.
     * Shift-uniform class-blind fibre majorants are ≥ (log 2 − o(1))·U. Here the majorant is valid for every shift
       n₀ ≤ X, with V → ∞ and X/V → ∞; this is not a pointwise lower bound for the actual fibre count.
     * Other uses of these tools are not excluded.
     * Lenstra/CHN/Shiu per-fibre bounds remove only n^{o(1)}.
   * **Cross-conductor sums (`Z53_HYPKLOOST.md`; narrowed).**
     * Fejér-weighted frequency sums are window-smoothed counts; the full unweighted projection onto conductors dividing
       M is a class average (Thms B, C). Arbitrary weighted cross-conductor sums are not covered.
     * Kloosterman fractions collapse by reciprocity to a sawtooth phase (K(c)). DFI Theorem 2 and Bettin–Chandee
       require, respectively, C̄ ≲ p^{1/37} and C̄ ≲ p^{1/21} for their displayed bounds to save (necessary conditions
       only, ignoring ε-losses). DFI Theorem 1 does save on skew KF sums, e.g. U ≍ p^{1/5}, V ≍ p^{3/5}, bounded b; no
       saving for the tied block count follows here.
     * Uncertainty lemmas (PROVED): common-polynomial frequency certificates with positive mean require degree
       H ≥ q_max/2 = 8UV; pairwise conductor certificates require primitive frequencies for each pair contributing
       positive mean. These are restrictions on the specified certificate classes, not all positivity arguments.
     * Survives: positivity from the top of the spectrum using primality; negative-mean certificates; joint or
       nonlinear methods.
   * **2-cycle target R2 (PROVED reduction; R2 CONDITIONAL on uniform MIX; `Z53_HYP2CYCLE.md` Thm R).**
     * A power-saving second-order equidistribution hypothesis MIX (in (p mod u, p mod f(u))) implies R2. No method for
       MIX is known.
     * The displayed HB14/HB15 black-box auxiliary-curve bounds times a uniform per-curve bound, on a full box or full
       grid, give no power saving (Prop D). Occupancy pruning, specific-curve arguments and other implementations
       remain open.
     * T1 kills the colour layer, not the 2-cycles. So R2 is an upper-bound methods test that has no standalone ES
       implication; indirect use in a larger argument is not excluded (Assessment).
   * **Fixed-modulus multiplicative representation (`Z53_NONCRTSMOOTH.md` Thm B, Cor B1; PROVED).** For fixed η > 0 and
     one q = q(X) ∈ 4ℕ with q ≤ X^{1/2}, prescribed independently of p, all but o(π(X)) primes p ≤ X have no E(q,κ) with
     κ ≤ q/(log X)^{2+η}. This limits an almost-all guarantee at that q, not simultaneously over q; for fixed q the
     threshold eventually falls below 1. Aggregation over q is the remaining Type II route (Assessment), not a necessity
     for every ES proof: ES is Type I or Type II.
   * **Genus exact layers (`Z53_GENUSX.md` Lemma 4.1).** Lemma 4.1 rewrites the exact subfamily counts R_𝔉 and G_𝔉 as
     sums over free w of functions of (p mod w, ⌊p/w⌋). The unresolved centred layers are T_w = G_𝔉 − M_𝔉 and
     T_uw = R_𝔉 − G_𝔉 − T_u; they also subtract density terms. Assessment: these are B2-shaped gaps connected to this
     item, not a proved B2 equivalence or universal convergence theorem. Both layers remain open; separate bounds
     suffice but are not individually necessary, since they could compensate.
   * **Assessment.** No lane supplied single-prime positivity; the scoped obstructions leave undeveloped survivors,
     including those retained by WILDCARD and LIT.
   *(z54, two lanes, each with internal hostile and cross-model review; upper-bound work only, silent on positivity;
   `Z54_SUMMARY.md` §1.)*
   * **Jacobi-symbol side (`Z54_BILINJAC.md`; narrowed).** N(U, V, W) counts (★) triples with u ∈ (U, 2U], B ∈ (V, 2V],
     C ∈ (W, 2W], U ≤ V; the balanced block has U ≍ V ≍ n^{1/4}, W ≍ n^{1/2}, trivial bound N ≤ n^{1/4+o(1)}.
     * Prop M / Cor M′ (PROVED; Cor M′ relative to the statements quoted in its LIT_CHECK, for their *direct* use as inputs
       to the square sieve's (Q, a) form, the only Jacobi-symbol bilinear form present): inputs seeing the weights only
       through the square-class ℓ²-mass D(w) (Heath-Brown's real-character large sieve, Cor 2) return ≥ √D(w) ≥ M_s(w),
       adding nothing to the bound on D(w) they need; inputs depending only on sup-norm, support and range (HB Cor 4, any
       sup-norm bilinear Jacobi bound for coefficients of modulus ≤ 1) return ≥ (1 − 1/P₀) × the trivial bound. Direct
       CFS does not apply (Assessment); PV/Burgess bound only the non-square part (PROVED identity remark, not a no-go for
       weighted or completed uses). Inputs using more than these norms are not excluded.
     * After Poisson the (ℓ, C) coefficients are Kloosterman sums, not Jacobi symbols (PROVED identity (F3)).
     * Thm R (PROVED): for W ≥ 2V and (log n)² ≤ P ≤ V, uniformly in odd n ≥ n₀(ε),
       N(U, V, W) ≪_ε n^ε[V/P + P²·max|T_Q(a, b)|], the max over Q = qq′ (q ≠ q′ primes in (P, 2P]) and
       (a, b) ≢ (0, 0) mod Q, T_Q the additively twisted strip sums. So TS(δ; V^{δ/3}) (|T_Q| ≤ V^{1−δ}, fixed δ ∈ (0, 1])
       gives N ≪ n^ε V^{1−δ/3}, and |T_Q| ≪ V^{1/2+ε} for Q ≤ 4V^{1/3} gives N ≪ n^{5/24+ε} (CONDITIONAL). TS is
       sufficient; it is necessary only for twist-blind S_Q-bounds (Prop R′). Joint use of the Kloosterman structure,
       weighted Fourier estimates and averages over the moduli are not covered.
     * Assessment: square-root TS is a twisted, dyadic analogue of Jutila's conjecture Δ(x+h) − Δ(x) ≪ x^ε√h at
       h = x^{1/4} (no implication either way is proved). The checked literature (search-limited) gives no power-saving
       pointwise bound even for the untwisted strip count. Exponent-pair majorants on the C-sums give V^{κ+2λ} ≥ V
       (PROVED as a computation of that bound expression only).
     * CERTIFIED: N_bal(n) := #{(★) triples with n^{1/4}/2 < u, B ≤ 2n^{1/4}} ≤ 20 for every odd n ≤ 10⁹ (maximum at
       n = 635 674 641; 14 over primes p ≡ 1 (24)). EVIDENCE: sampled S_Q and T₆₁ sums at 10¹⁰–10¹⁴, and
       nonzero-ℓ Poisson shells at 10¹⁰ and 10¹², are consistent with square-root cancellation. The ℓ = 0 shell is a
       main term; the additive experiments do not test the composite moduli of TS.
   * **Divisor/geometry side (`Z54_BILINDIV.md`; narrowed, one new sufficient condition).** p an odd prime, U ≥ 2 an integer,
     16U³ ≤ p; throughout this bullet assume c₁p^{1/4} ≤ U ≤ c₂p^{1/4}, with fixed 0 < c₁ ≤ c₂ and sufficiently large U;
     N₂(p, U) := #{{u, B} ⊂ (U, 2U], u ≠ B : uB | p + u + B} (2-cycles; the balanced (★) block is N(U, U) = 2N₄,
     N₄ ≤ N₂ the sub-count with 4 | (p + u + B)/(uB)); E1⁺ := lattice points (k, m) with p + 2U < km ≤ p + 4U,
     U² < m ≤ 4U², D := (km − p)² − 4m ≥ 1; T(h) := Σ_{E1⁺} e(h√D).
     * Theorem T (PROVED): for every ε > 0, A ≥ 2 and 0 < δ ≤ 1/2, with H = U^ε/δ,
       N₂ ≤ 4δ|E1⁺| + 8δΣ_{1≤h≤H}|T(h)| + C(ψ, ε, A)|E1⁺|U^{−εA}; and |E1⁺| ≪_ε U^{1+ε}.
     * Corollary T (CONDITIONAL on TD(η), 0 < η ≤ 1/2: |T(h)| ≤ C₀U^{1−η} for 1 ≤ h ≤ U^η, uniformly for primes p and U in
       the fourth-root range c₁p^{1/4} ≤ U ≤ c₂p^{1/4}): N₄ ≤ N₂ ≪ U^{1−η+ε}, hence N(U, U) ≪ p^{(1−η)/4+ε}. Pairs with
       B − u ≤ U^{1−η} number ≪ U^{1−η+ε} (Remark 4.1, PROVED), so TD is needed only where √D ≥ U^{1−η}.
     * TD is first order (one remainder phase per level); z53's MIX is second order; neither is shown to imply the other.
       EVIDENCE: max_h|T(h)|/√|E1⁺| ≤ 3.2 at 10¹²–10¹⁸ (h ≤ 20, extended runs to h ≤ 178), at primes, odd squares and
       near-squares.
     * Scoped closures, each for the specified implementation only:
       * Prop 4.3 (PROVED): for the smoothed top-range sub-sum T_φ (not T itself), implementations that expand in the
         remainder phase, use the triangle inequality over the frequency ν, and bound each k-sum with |ν| ≥ hU no better
         than square root (an assumption defining the class) give Σ_{|ν|≥hU} b_ν ≫ h^{1/2}U^{3/2} (fourth-root range,
         1 ≤ h ≤ U). The reverse order is the uncancelled count ≤ |E1| ≪ U^{1+ε}; its size ≍ U is EVIDENCE only.
       * Prop 5.1(a) (PROVED): the untied divisor-in-AP form has modulus q = p at the endpoint q ≍ x^{2/3}, where direct
         insertion of the classical asymptotic fails by p^ε; a fixed-Q relaxation (Q fixed independently of p) has
         CRT-model main term ≍ U² (Prop 5.1(b), Assessment).
       * Prop 5.3 (PROVED): each one-sided divisibility (anatomy) filter keeps ≫ U^{1−ε} values of u.
       * Prop 5.4 (PROVED relative to HB15 as restated): any black-box HB15 bound (auxiliary-surface count × per-curve
         bound ≥ 1), with any occupancy pruning, is ≥ 1/5 of Σ(min side + 1) on the same boxes, i.e. of "≤ 1 solution
         per u". Counting the actual auxiliary curves, Salberger's global method and p-adic variants are not covered.
       * Prop 5.5 (PROVED): for sufficiently small c = c(c₂) > 0 and sufficiently large U, E1 points with k in
         any window of length ⌊cU^{2/3}⌋ are collinear; a line of primitive direction
         (a, −b), a, b ≥ 1, carries ≤ 2√(2U/(ab)) + 2 of them. EVIDENCE: lines with ≥ 3 points carry 2.5–9.7 % of E1,
         with no detected enrichment of tie events.
     * Missing (Assessment): a joint (ν, k) cancellation (the additive analogue of the bilinear (ℓ, C) estimate), or
       TD/MIX themselves.
   * **Convergence note (Assessment).** Both gap-1 lanes end at a joint/bilinear cancellation (TS, TD or MIX) that no lane
     supplied; these are sufficient conditions, none shown necessary. The z54 exact-layer lanes (item 3) end at cross-u
     cancellation within a dyadic slice, among ≍ U distinct integers p + u with moving moduli 4u: B2 in tied form,
     connected to this item. As for z53, this is not a proved B2 equivalence; `Z54_EXACTSUM.md` Theorem N excludes only
     n-uniform block-by-block bounds.
   *(z55, three lanes, each with internal hostile and cross-model review; upper-bound work only, silent on positivity;
   `Z55_SUMMARY.md` §1.)*
   * **Tryhard TD (`Z55_TDO.md`, `Z55_TDF.md`): TD(η) NOT proved for any η > 0.**
     * Only averaged forms are proved (§5.1): TDO Thm M and TDF Thm LS (mean square over n); TDO Thm A (almost all
       primes, all U at once, η < 1/8); TDF Cor 2.4 (each fixed U, η < 1/7).
     * No primality is used. They give nothing new for N₂, where a first moment suffices.
   * **Pointwise constant factors (PROVED; not power savings; trivial bound U/2).**
     * TDF Prop 2.6: N₄ ≤ N₂ ≤ (log 2/2)U + O_{c₁,c₂}(U^{14/15}).
     * TDCAL Remark A‴ (PROVED rel. Titchmarsh Thm 5.13): N₂ ≤ (1 − log 2)U + O(U^{1−3/56+ε}) ≈ 0.307U.
   * **Weaker sufficient conditions (PROVED implications; both conditions open).**
     * TDF §3.3: TD(η) ⟹ DC_ε(U^{−η}) ⟹ N₂ ≪_ε U^{1−η+ε}. Here DC_ε(t₀) says
       #{k ∈ E1⁺ : w_k mod 1 ∈ I} ≪_ε U^{1+ε}|I| for all intervals with |I| ≥ t₀.
     * TD ⟹ DC without the U^ε is not claimed, since the zero mode |E1⁺| is known only to be ≪ U^{1+ε}. The 2-cycle
       levels are a subset of the square-discriminant levels, not all of them.
     * TDCAL Prop D: TD(η) ⟹ NC(η) ⟹ N₂ ≪ U^{1−η+ε}. Here NC(η) says 𝒜(U^{−η}) ≪_ε U^{1−η+ε}, with
       𝒜(δ) = #{k ∈ E1⁺ : ‖w_k‖ ≤ δ}. This one-sided near-integer count is what Thm T's Fourier route actually
       delivers.
     * A sharp-order τ-perturbed tie bound over |τ| ≤ 13U^{1−η} is a stronger sufficient condition for NC; no converse
       is established. The displayed elementary τ-window estimate U^{1+ε} + TU^{1/2+ε} does not reach it.
     * A Fejér pair-correlation bound is one sufficient ℓ² input (Assessment: second order, like MIX).
   * **Calibration (`Z55_TDCAL.md`; narrowed).**
     * Lemma S(a) (PROVED): |E1| is exactly the part of D(p + 2U, 2U) = Σ_{p+2U<M≤p+4U}τ(M) with divisor in
       (U², 4U²]. That is a central slice (divisors ≍ √x) of the short-interval divisor problem at length ≍ x^{1/4}.
     * Assessment (search-limited): no checked source gives a power-saving pointwise asymptotic for this slice.
       Li–Yang's Δ(x) ≪ x^{0.31448…+ε} reaches only lengths ≥ x^{0.31448…+ε}.
     * Lemma S(c) (PROVED): every strip point has m | p² − D. The contribution to T(h) from w ≤ U^{(1−η)/2} is
       O_ε(U^{1−η+ε}) for every integer h ≥ 1; this is not sharp TD(η) for the full sum.
     * Thm B (PROVED): fix the smooth test functions of TDCAL §6, 0 < σ ≤ 1, 0 < ε < 1 and A > 0; take sufficiently
       large U and integer 1 ≤ h ≤ U. Then the natural smooth expansions in θ_m = {−p/m} carry, up to O(U^{−A}),
       * for smoothed CNT and TS_{N₂}: only |ν| ≤ U^{1+ε};
       * for a smoothed TD piece at w ≍ W ∈ [U^σ, 4U]: only ν ∈ [hU³/(2W), 64hU³/W].
     * These bands are disjoint for these particular expansions but depend on the representation (Remark B2). No
       implication between TD and short-interval divisor statements is established either way.
     * Prop C (PROVED; one row Assessment): the benchmark class is "triangle inequality over ν with majorants
       ≥ c‖c(ν)‖₂". In it, for nonzero nonnegative test functions φ, Φ, the nonzero-frequency benchmark is ≍ U, so
       every bound for the smoothed count minus its main term in this class is at least ≫ U. The targets need further
       factors:
       * U^η for CNT(η);
       * U^{1/2} for the central-slice square root;
       * h^{1/2}U^{1/2+η} for the TD(η) top piece (via BILINDIV Prop 4.3). This uses BILINDIV's smoothed
         level-parametrized weights and 1 ≤ h ≤ U, not the sharp sum T(h);
       * the piece-W row is Assessment.
     * Prop E (PROVED identity): the direct completion of m | p + s exhibits no Kloosterman sum. No spectral-method
       exclusion is made.
   * **EVIDENCE.**
     * At 10¹⁰, T(h)/√|E1⁺| is compatible with the unit complex-Gaussian model (TDCAL §10): 96 000 generic (p, h),
       structured prime families, odd squares.
     * In four samples of 200 consecutive primes near 10⁸, 10¹⁰, 10¹² and 10¹⁴, with h = 1,…,8, the mean of
       |T(h)|²/U is 1.45–1.53 (TDO Table 5.1; EVIDENCE, not a pointwise bound).
   * **Assessment.**
     * Pointwise TD sits at a self-dual point (TDO §6, TDF §3.1).
     * In TDF §3.2's specific heuristic θ-expansion bound expression, a one-variable exponent-pair estimate would give
       TD only for n < U³; joint-variable methods are not excluded.
     * Missing: a joint (ν, m) estimate below the per-frequency benchmark, or an arithmetic proof of NC or DC_ε at
       one p.
   *(z56, `Z56_CENTRAL.md`; internal hostile reviews + cross-model review; calibration, upper-bound only; `Z56_SUMMARY.md`
   §4.)* How hard is the central slice? SID: D(x, y) = Main(x, y) + O(x^{(1−η)/4}) for some
   η > 0, uniformly for all large real x and y ∈ [x^{1/4}/K, Kx^{1/4}], with K ≥ 1 fixed. Throughout these reductions,
   0 < δ < 1/4.
   * Thm L (PROVED identity): D(x, y) − Main = E_band(δ) − 2F_L + O(1), with E_band the band m ∈ (x^{1/2−δ}, x^{1/2+δ}] and
     F_L = Σ_{m≤x^{1/2−δ}}[ψ((x+y)/m) − ψ(x/m)]. CONDITIONAL on EPC: F_L ≪ x^{1/4−δ/2+ε}; hence SID ⟺ a power saving for
     some central band, and CNT_unif ⟹ SID (likewise CNT_poly, constants polynomial in the band position).
   * CNT_unif / CNT_poly are stronger than TDCAL's CNT (all real x, length decoupled from position, uniform thresholds);
     CNT_unif contains CNT provided K > max(1, 2c₂, 1/(2c₁)); this is a sufficient condition, not a necessary threshold.
     The fixed tied/prime CNT is not shown equivalent to SID.
   * Cor L3 (PROVED; Trudgian–Yang pair (715/10238 + ε, 7955/10238 + ε), ε > 0 sufficiently small): this argument gives
     the equivalence unconditionally for 6387/28960 < δ < 1/4 (lower threshold ≈ 0.2205; finite pair search, no
     optimality claim).
   * Thm U (PROVED implication): power-saving short-interval asymptotics for τ_t(n) = Σ_{de=n}(d/e)^{it}, uniformly in
     |t| ≤ x^c, imply CNT_unif. Thm E (CONDITIONAL on EPC): the converse. So under EPC, CNT_unif ⟺ the x^{1/4}
     short-interval asymptotic for the small-twist family τ_t (t = 0: SID), existence of exponents only.
   * Prop P (PROVED rel. de la Bretèche–Tenenbaum 2025 Cor 1.2): |E1(p, U)| ≪ U(log log U)^{5/2} pointwise for primes p
     in the fourth-root range c₁p^{1/4} ≤ U ≤ c₂p^{1/4}, 16U³ ≤ p (was U^{1+ε}).
     Cor P2 (PROVED implication, localized Fejér): TD(η) ⟹ DC(2U^{−η}) with a (log log U)^{5/2} loss.
   * SID "not established" is Assessment (search-limited): the cited Ivić–Zhai bounds help only for lengths ≥ x^{1/3},
     Jutila's conjecture is open, and Δ = Ω(x^{1/4}) blocks the endpoint route. Remark H: the dual phase's Hessian has rank
     one (PROVED); non-applicability of 2D methods is Assessment.
   * EVIDENCE: identity residual ≤ 0.632 at 10¹⁰ (2 400 cases); slice errors at the √y scale, no slice distinguished.
   * Assessment: the count enters gap 1 only as a zero mode, for which Prop P suffices; CNT-type asymptotics are
     SID-hard (modulo EPC and uniformity) and should not be on the route to TD/NC.
2. **Growing roots in the forest F_p** (edge uv ⇔ uv | p + u + v). Fixed roots and the least-non-residue root fail i.o. under
   Dickson, and the component of 1 can be as small as 8 vertices i.o. (CONDITIONAL on Dickson, `LOWER_TAIL_ASTRA.md` Thms 3.1,
   5.1) — so Fable's spark "|comp(1)| ≫ (log p)² unconditionally" is false under Dickson and the growth claim behind it was
   retracted (`LOWER_TAIL_FABLE.md` §2, R286 repair D5). Open: can p-dependent growing root sets force a bichromatic edge
   (Astra's open questions)? *(z52d, `Z52D_PELLCYCLE.md`, cross-model reviewed:)* the principal-cycle root menu R3 ∪ U of √p
   and (1+√p)/2 (all P_k, Q_k, a_k, convergents ≤ p + 2, unit coordinates) cannot: under H there are infinitely many
   p = m² + 1 ≡ 1 (24) where every component meeting it is monochromatic, even with unrestricted forest exploration (Thm 1.1,
   CONDITIONAL on H); unconditionally, at every prime m² + 1 with 60 | m the cycle roots other than 1, 2, 4 are isolated
   (Prop 1.6). Arbitrary functions of cycle data, and cycle data used as other coordinates, are not covered. An almost-all size bound for comp(1) is a different, open question.
   *Why:* the forest is the cleanest combinatorial form of ES₅.
   *(z49 update.)*
   * Certificate ⟺ bichromatic is proved three times. The coordinate form is also proved: some coordinate of some word
     lies in 4ℤ ∪ (8ℤ − p) (`LOWERTAIL_ROUND2_FABLE.md` Thm 1).
   * The polylog form of the attachment gap is **false** i.o. (`H4_NOT_POLYLOG.md`). Any forest proof must reach
     witnesses whose larger endpoint exceeds exp((log p)^κ).
   * The open target is one-coordinate: HC(p) ≪ (log p)^A, with HC(p) ≤ 64 CERTIFIED to 10⁸ and Landau-type.
   * Inverse-problem and global-identity searches were negative (`FOREST_INVERSE.md`).
   *(z53 update, five lanes, cross-model reviewed.)*
   * **Fixed-family certification wall (`Z53_HCSHIFTS.md` Thm W; PROVED).**
     * For each fixed polynomial family satisfying W's prime-valued factorisation hypotheses throughout a fixed window X,
       p is constant modulo every odd prime ℓ ≤ ⌊X/4⌋+1. Every member except possibly the least satisfies
       log p > (1/4+o(1))X. This bounds the certified window, not actual HC(p); a sequence of families contributing
       their least members and other certification mechanisms are not excluded.
     * Under a non-standard uniform Bateman–Horn bound, the reach is HC > c log p/log log p i.o. (CONDITIONAL).
     * Smooth-part certificates (Prop W3, PROVED relative to Linnik): at infinitely many primes there is a window
       X ≥ (1/10.4−o(1))log p in which every certificate with coordinate x ∈ 𝒞, x ≤ X splits the (X+1)-rough part
       nontrivially. No exclusion at larger polylogarithmic coordinates follows.
   * **Model-based recalibration (Assessment).** HCSHIFTS's occupancy model (`Z53_HCSHIFTS.md` §3.2, fitted to data at
     10⁹–10¹³), with independent draws across primes for the infinitely-often conclusion, predicts HC > C log p
     infinitely often and eventual HC ≤ (log p)^A for A ≥ 2 log 2. HCHYP's distinct uniform-residue model
     (`Z53_HCHYP.md` Thm M) proves failure below 2 log 2 and eventual success above it; equality is undecided there. Its
     Cor M3 is a non-implication in the model's line-data space, not an arithmetic non-implication or refutation of
     Conjecture 3.4 (HC ≪ log p). Model-motivated target: HC(p) ≤ (log p)^A with A > 2 log 2 ≈ 1.386; equality is also
     consistent with HCSHIFTS's occupancy model, but undecided in HCHYP.
   * **No standard conjecture is shown to imply the target (`Z53_HCHYP.md`; narrowed).** HCHYP gives a hypothesis catalogue,
     not a non-implication theorem. The sufficient hypotheses identified here are ES-specific far-lower-tail assumptions
     (LT, H⁻_BM type); no exhaustive non-implication theorem is claimed.
   * **Exceptional set (`Z53_UPPER.md` T4.1–T4.3; PROVED rel. BV/Siegel–Walfisz).**
     * For fixed 0 < θ ≤ 1/2 and x ≥ x₀(θ), #{p ≤ x prime : p ≡ 1 (4), HC(p) > x^θ+1} ≤ 16x exp(−0.15√(θ log x)); x₀ is
       ineffective.
     * For fixed A > 0 and 0 < ε < 1, #{p ≤ x prime : p ≡ 1 (4), HC(p) > (log x)^A} ≪_{A,ε} x exp(−(1−ε)A(log log x)²),
       with ineffective constants.
     * Correct, but not an advance on existing exceptional-set rates (cross-model review).
     * For fixed 0 < θ < 1, pointwise HC(p) ≪ p^θ is open and would imply ES for sufficiently large primes. UPPER §5.4
       heuristically estimates ≍ log X·log p certificate pairs up to coordinate X, hence ≍ θ log²p at X = p^θ; this
       supplies no pointwise lower bound.
   * **Class-group roots (`Z53_FORESTCLASS.md`).**
     * The bounded menus enumerated in Cor 1.1 fail infinitely often under Dickson (CONDITIONAL), even with unrestricted
       component exploration. Arbitrary bounded class-group functions, other p-dependent split classes and individual
       real-cycle prefixes are not covered.
     * The full reduced-form minimum set of discriminant −4p cannot be enumerated by a fixed finite list of
       polynomial-valued roots (Prop 2, PROVED relative to Siegel). No corresponding cardinality/escape result is
       established for truncated SM, SMN or SP, positive discriminants, or polynomially indexed growing enumerations.
     * Lemma G (PROVED): for a ∈ SM, a ≥ 3, the target genus coset contains at least τ(p+a)/[G:G²] divisors. This
       removes the genus obstruction, not the exact-class obstruction; arbitrary SP roots are not covered.
     * EVIDENCE: the measured SM advantage is consistent with a genus explanation; genus-conditioned MH point estimates
       are 0.930–1.081, without an established confidence interval or detection threshold.
     * CERTIFIED for primes p ≡ 1 (8), p ≤ 10⁸: SP has no failures; SM fails only at 19441. SP/SM are the filters
       a ≤ ⌊√p⌋+1 with p/−p square mod a, respectively; failure means no root reaches a bichromatic component.
   *(z54, three lanes, each with internal hostile and cross-model review; `Z54_SUMMARY.md` §3.)*
   * **Kill side (`Z54_HCKILL.md`; strengthened conditionally, narrowed).** S := {n ≥ 1 : all prime factors ≡ 1 (4)};
     K(X): infinitely many primes p ≡ 1 (8) with HC(p) > X.
     * Lemma 1.1 (PROVED): for prime p, [p ≡ 1 (8) and HC(p) > 4] ⟺ [p ≡ 1 (8), p + 4 ∈ S, 4p + 1 ∈ S]. So
       K(4) = K(5) = K(6) = P(4,15), and every K(X), X ≥ 4, implies P(4,15). Lemma 1.2 (PROVED): among x ∈ 𝒞 exactly the
       lines x | 24 (4, 8, 12, 24) are pure subgroup conditions. Remark 1.3 (PROVED identity): P(4,15) is an S-refined
       det-15 analogue of Friedlander–Iwaniec's hyperbolic prime number theorem.
     * Theorem Q (PROVED): every prime p = 5m² + 1 with 4 | m has 12 | m and HC(p) ≥ 7; hence K(4) is CONDITIONAL on
       Bunyakovsky for the single polynomial 720k² + 1. CERTIFIED: all 5 719 such primes ≤ 10¹² have HC(p) ≥ 7.
     * Theorem E (CONDITIONAL on EH(1 − η₀), some absolute uncomputed η₀ ∈ (0, 1/10]; implied by standard EH):
       #{p ≤ x : p ≡ 1 (8), p + 4 ∈ S, 4p + 1 ∈ S} ≫ x/(log x)² (x ≥ x₀), the order of the unconditional upper bound (`LOWERTAIL_ROUND2_FABLE.md` Thm 3.2). An
       independent adaptation of the Friedlander–Iwaniec 2009 template, not a citation. With BV the same implementation
       proves only Prop A (PROVED rel. BV): for fixed 0 < ζ < 1/4, ≫_ζ x/(log x)² primes p ≡ 1 (8) with (p + 4)(4p + 1)
       free of prime factors ≡ 3 (4) below x^ζ. Assessment: in this implementation the gap is a level deficit (θ₀ vs 1/2)
       or a parity-type switched count; unconditional K(4) is open (no unconditional source located, coverage-limited).
     * Quadratic confinement (PROVED unless labelled): a two-variable quadratic F (nondegenerate quadratic part) confines at
       most one of the window integers λ_iF + μ_i on a full-rank lattice coset (Prop F6; quadratic F only). One-variable
       families p = (y² + δ)/(4a), with integers a, δ ≥ 1: line 4's formal square-class conditions form a rational conic (Prop F2; Theorem Q is one
       integral point); lines {4, 7} give the elliptic curve E₇ of conductor 735 and rank 1 (Prop F3; rank CERTIFIED by
       PARI bounds [1, 1]; none of 17 sampled ratios gives an integral family, EVIDENCE); lines {4, 7, 8} give genus-17
       curves, so only finitely many formal ratios (a : δ) confine all of 𝒞 ∩ [4, X], X ≥ 8 (Prop F4, Faltings). A family
       confining a prime line q ≡ 7 (8) has q | δ (Prop F5), so no fixed such family confines an unbounded window.
       Existence of any admissible family beyond X = 4 is undetermined.
     * K(7) (Assessment, scoped to the direct confinement-sieve implementation): four half-dimensional conditions give
       dimension 2 and s = 2 < β₂ ≈ 4.27, so no lower bound even at level 1. For fixed X ≥ 7 Dickson remains the recorded
       route.
     * CERTIFIED exact counts of primes p ≡ 1 (8) with HC(p) > 4 to 10¹¹ (65 618 311 at 10¹¹); EVIDENCE: their ratio to the
       half-dimensional prediction rises 0.81 → 0.966 from 10⁵ to 10¹¹ (the asymptotic is CONJECTURE).
   * **Upper side, three layers (`Z54_HCWIN.md`; narrowed, one conditional strengthening).** For p ≡ 1 (8):
     Λ(p, X) := Σ_{lines at x ∈ 𝒞, x ≤ X} min(1, τ(N)/φ(x)) (anatomy mass); Γ(p, X) the genus mass, Γ = 0 on every line at
     odd squares (Lemma 1.1(d), PROVED).
     * Theorem B (PROVED rel. Henriot's uniform Nair–Tenenbaum bound and BV): with X = (log T)^θ, κ = θ/log 2, the sum of
       Λ(p, X) over primes p ≡ 1 (8) in (T, 2T] is ≤ π*(T)(log T)^{g(κ)+o(1)} = o(π*(T) log T) for 1 < κ < 2 (upper bound
       only; g(κ) = κ log 2 − κ log κ + κ − 1), and ≥ c(θ)π*(T) log T log log T for κ > 2. So 2 log 2 separates two proved
       regimes of an average (B6); the boundary is undecided.
     * Theorem A (PROVED): Turán–Kubilius over the window variable sees only primes ≤ X^{1/2} (A1: for prime p, 8 < X < p and
       3 ≤ z ≤ X^{1/2},
       |ω_z(N_x) − μ_z| > t√(1 + log log z) for only O(|𝒳|/t²) x ≤ X); and Λ_E(p, X) ≥ (1/8)log²X − O(log X) for every odd
       p and 6 ≤ X < p (A2, outer layer; holds at squares). Pointwise Anat at polylogarithmic X: no known approach
       (Assessment).
     * Theorem C (PROVED in the HCHYP model 𝔐 only): for each fixed K ≥ 1 and each fixed
       deterministic function K(p) ≥ 1 with K(p) → ∞, the conjunction [for all large p
       some line is K-big, 2^k ≥ Kφ(x)] ∧ [for all large p every K-big line succeeds] has 𝔐-probability 0, at every
       window. That a model-compatible class hypothesis must be joint is Assessment. Prop M′ (𝔐 only):
       HC(p) ≤ (log p)^{2 log 2} eventually, 𝔐-a.s. (HCHYP's boundary case, in the model).
     * For C > 0 and X_max(p) ≤ exp((log p)^{3/4}), Lot_Λ(C): ∃p₀ ∀ prime p > p₀, p ≡ 1 (8), ∀X ≤ X_max(p): Λ(p, X) ≥ C log p ⟹ HC(p) ≤ X; Lot_Γ(C) the same with Γ.
       Prop L (𝔐 only): Lot_Γ(C) a.s. for C > 2, Lot_Λ(C) for C > 4. Theorem S (PROVED implication): Anat(A, C) ∧ Lot(C)
       (same mass, X_max ≥ (log p)^A) ⟹ HC(p) ≤ (log p)^A for all large p ≡ 1 (8); a sufficient route only, S_A does not
       imply Anat.
     * Theorem D (CONDITIONAL on Lot_Λ(C) with X_max(p) = exp(3√(C log p))): every sufficiently large prime p ≡ 1 (8) has
       HC(p) ≤ exp(√(8C log p) + O(1)) = p^{o(1)}. Lot is ES-specific, open and B2 restated for a joint family, not a
       mechanism (§5.4).
     * EVIDENCE: in the samples at 10⁹, 10¹¹, 10¹³ and 4·10¹⁵, pooled over x ∈ [64, 1024), observed success rates in
       genus-mass bins m ≥ ½ lie within about four percentage points of the bin-averaged laws 1 − e^{−m} (endpoint) or
       1 − e^{−m/2} (level); small-m rates fall short. This is not a calibrated conditional probability. In the
       consecutive-prime samples of 50 000 primes each from 10¹¹ and 10¹³ and 20 000 from 4·10¹⁵, every failure occurs at
       Γ = 0. The separate 10¹² scan has class failures, including 25 at X = 16. Finite data cannot test the eventual Lot.
   * **Unprimed attempt (`Z54_UPPER2.md`; target HC(p) ≤ (log p)³ not proved, not refuted).** Mostly an independent
     reproof of `Z53_UPPER.md` / `LOWERTAIL_ROUND2_FABLE.md` results, its sieve theorems weaker than Z53's (its §0.1).
     * Prop 3.1 (PROVED; Mordell's classes are classical): HC(p) ≤ 8 for every prime p ≡ 1 (8), p > 7, outside the six
       classes 1, 121, 169, 289, 361, 529 (mod 840), via six explicit words.
     * New: CERTIFIED HC(p) ≤ 64 and HC(p) ≤ (log p)³ for all primes 5 ≤ p ≤ 10⁹, p ≡ 1 (4) (max 64 at p = 21 841 only).
       EVIDENCE: HC(p) ≤ (log p)³ in five samples of 10⁵ consecutive primes p ≡ 1 (4) starting at 10¹⁰, 10¹², …, 10¹⁸.
     * Prop 6.3(a) (PROVED; already `Z53_UPPER.md` Cor 3.2) excludes covering by finitely many fixed-level tests only;
       growing-level congruence arguments and prime-sensitive sieves are not excluded.
   *(z55, three lanes, each with internal hostile and cross-model review; `Z55_SUMMARY.md` §3.)*
   * **Kill side (`Z55_P415.md`; narrowed, one unconditional strengthening, not P(4,15)).** 𝒬 := the primes ≡ 3 (4);
     Ω_𝒬 counts 𝒬-factors with multiplicity.
     * Theorem U (PROVED; not GENUSLVAL's Thm U):
       * Inputs: BV; Nath–Xie's vector-sieve Prop 3.10, with FI *Opera de Cribro* Thm 11.12 as quoted there; a
         κ-dimensional upper-bound sieve; Shiu.
       * Statement: there are absolute, unspecified δ ∈ (0, 1/100] and c > 0 with
         #{p ≤ x : p ≡ 1 (8), p + 4 ∈ S, 4p + 1 has no prime factor ≡ 3 (4) below x^δ} ≥ c·x/(log x)² for x ≥ x₀.
       * Hence Ω_𝒬(4p + 1) < 1/δ + 1 (and even) for these p. The same holds with the shifts exchanged.
       * K(4) = P(4,15) needs Ω_𝒬(4p + 1) = 0.
       * Unaudited Assessment: the unweighted model suggests δ ≈ 0.031; a separate Richert-weighted model, using
         δ = 0.008, suggests Ω_𝒬(4p + 1) ≤ 10. Neither is proved.
     * Level ledger (Assessment; model numerics; sufficient levels found, not barriers, not audited):
       * the product linear sieve with switching (HCKILL Thm E route) needs ≈ 0.996 under ordinary EH with BV
         switching, and ≈ 0.976 only with an additional GEH-type switched input;
       * the vector sieve with switching needs ≈ 1.22, which is above 1 and unusable;
       * known levels fall far short: BV 1/2; Lichtman 66/107, for fixed residues and well-factorable weights only;
       * suggested routes (not a necessity theorem): EH-strength level in CRT-varying classes, or Type II input for the
         det-15 shell.
     * Lemmas A1, A2 (PROVED):
       * A1: if p = cA² + g, with A over a full residue class, confines both shifts, then c(g + 4) and c(4g + 1) are
         squares, so g takes finitely many values.
       * A2 (Lang–Weil): on a full-rank coset in k ≥ 2 variables, a nonconstant F + 4 (resp. 4F + 1) that is absolutely
         irreducible is not confined.
       * So full-family identity constructions on the following cannot confine both shifts: a² + b⁴, a² + p⁴, x² + y²
         (y prime), x³ + 2y³, binary cubics, power-basis incomplete norm forms, nondegenerate quadratics.
       * Not covered: rank-one quadratics (Theorem Q), thin restrictions, other uses of these theorems.
     * Prop C (PROVED by citation, Lemke Oliver 2012 Thm 1): infinitely many P₂ values n = 720k² + 1 have n ≡ 1 (8),
       n + 4 ∈ S and 4n + 1 ∈ S. No ES content: the difficulty of K(4) is primality.
     * CERTIFIED (cross-model rerun exact): among the 22 280 854 primes p ≡ 1 (8), p ≤ 10¹⁰, with p + 4 ∈ S,
       Ω_𝒬(4p + 1) = 0, 2, 4, 6, 8, 10 for 7 962 940, 12 902 238, 1 378 173, 37 005, 496 and 2 of them.
   * **Tryhard HC (`Z55_HCO.md`, `Z55_HCF.md`): HC(p) ≤ (log p)^A for every large prime p ≡ 1 (4) NOT proved.** The
     target is ES-sufficient and coordinate-constrained; ES is not known to imply it.
     * CERTIFIED (HCO C3.1): HC(p) ≤ 64 for every prime p ≡ 1 (4), p < 10¹² (18 803 924 340 primes).
       * The value 64 occurs only at p = 21 841. The maximum on [10⁸, 10¹²) is 60, at p = 818 789 590 249.
       * Cross-review audit: fresh rerun below 10⁸, π(10¹²) check, independent verification (certificate and
         minimality) of all 126 records with HC ≥ 44. The full 10¹² run was not repeated.
       * HCF separately reran the z53 program to 2·10⁹.
     * HCO (PROVED):
       * Lemma 2.1: if (k/p) = −1, then p + 4k has an odd number (with multiplicity) of prime factors ℓ with
         (ℓ/p) = −1.
       * Prop 2.2: each certificate lies in a fixed-divisor or fixed-cofactor congruence family, with μ = min(d, ce) on
         U and μ = min(d, e) on T, e = N/d. For odd c, also impose p′ ≡ −c (mod 8); the full condition is then a class
         modulo lcm(μ, 8), not μ alone.
       * Cor 2.3 (given Linnik): infinitely many p ≡ 1 (8) have no certificate with μ ≤ log p/(1.02L₀) − O(1). This is
         logarithmic only; polylogarithmic moduli are not excluded.
     * EVIDENCE (HCO E4.1): for the 126 primes p < 10¹² with HC ≥ 44, the least modulus at c = HC(p) lies in
       [p^{0.138}, p^{0.636}].
       * Over the window c, μ ≤ ⌊log²p⌋, however, 101 of the 126 have a small-modulus certificate (cross-model
         review).
       * It is open whether a proof needs a polylog-modulus covering or control of mid-size divisors.
       * E4.3 (EVIDENCE): among primes p ≡ 1 (8), P(HC > 4) is 0.087 on [0, 10⁸) and 0.056 on [9.52·10¹¹, 10¹²). The
         cumulative maximum stays 64; the maximum above 10⁸ is 60, and the final window's maximum is 47.
     * HCF Theorem 3.1 (PROVED; elementary plus Dirichlet):
       * Inputs: a nonempty finite set S of primes ≥ 11, an integer 1 ≤ R < (min S − 1)/3, and arbitrary C ≥ 3, Y ≥ 2.
       * Conclusion: infinitely many primes p ≡ 1 (8) with p ≡ R (mod ℓ^{J_ℓ}) for ℓ ∈ S, and p ≡ 1 (mod ℓ′^{a(ℓ′)})
         for the other primes ℓ′ ≤ Y, have no certificate (c, d) with c ≤ C and d supported on S ∪ {primes ≤ Y}.
       * Cor 3.2: no finite family of certificate congruences covers {p ≡ 1 (840), p ≡ R (ℓ)}, for prime ℓ ≥ 11 and a
         non-residue R < (ℓ − 1)/3. Such a class contains no squares. Cor 3.3 is the profinite form.
       * Prop 3.4 (rel. Linnik): for every A ≥ 0, infinitely many p ≡ 1 (8) are non-residues mod every prime ℓ ≡ ±3 (8) in
         [11, κ′_A log p], and all their certificates with c ≤ κ_A(log p)^A have a prime factor > κ′_A log p.
       * Consequence: HC(p) ≤ F(ℓ_p), with ℓ_p the least non-residue prime, cannot be proved by a finite certificate
         family for each value of ℓ_p. Already ℓ_p = 11, p ≡ 2 (11) is uncoverable. So the GRH route cannot be
         completed by fixed coverings.
       * HC ≤ F(ℓ_p) itself is not refuted. Growing moduli and unbounded certificate families are not excluded.
       * For covering-type arguments, the odd-square test is necessary but not sufficient (Assessment).
     * HCF (PROVED):
       * L2.1: for prime p ≡ 1 (8), p > 15, and c ∈ {7, 15}, c is a word coordinate iff the odd part of p + c or
         cp + 1 has a prime factor q with (q/c) = −1.
       * P1.2: for c ∈ 𝒞_p, 3 ≤ c < p, and N = sq with q prime and q ∤ s: on U, success is equivalent to a divisor of s
         being −1 or −p modulo c; on T, it is equivalent to a divisor of s being −1 modulo c.
       * The large-CRT samples for T3.1 are EVIDENCE (BPSW probable primes).
   *(z56, four lanes on unconditional K(4) = P(4,15), each with internal hostile and cross-model review; `Z56_SUMMARY.md`
   §2.)* **K(4) NOT proved; narrowed.** Theorem U (z55) remains the unconditional state for the fixed pair (4, 1).
   * **Generic shifts (`Z56_K4TRY.md` Thm AA; PROVED, unconditional; rel. Barban–Davenport–Halberstam, the linear beta
     sieve, Ford's upper sieve).** For every ε ∈ (0, 1) there are η ∈ (0, 1/10], c > 0, x₀ such that for x ≥ x₀ and
     H = x^{1−η}, all but at most εH² admissible pairs (a, b) ∈ [1, H]² (a ≡ 0 (4), b ≡ 1 (4), 3 | ab(a − b)) have
     #{p ≤ x : p ≡ 1 (8), p + a ∈ S, 4p + b ∈ S} ≥ c·x/(log x)². It never selects a fixed pair; nothing about (4, 1).
   * **Dense sequence (`Z56_K4BILIN.md`).** a\*_n := r\*(n + 4)r\*(4n + 1)·1[n ≡ 97 (120)]; a\*_p > 0 ⟺ p is a P(4,15)
     prime in that class.
     * Lemma T\* (PROVED rel. FI 2009 Lemma 4.1 = Smith): level x^{1/6−ε} for moduli coprime to 30, density
       g\*(ℓ) = 1/(ℓ + 2χ₋₄(ℓ)).
     * Prop P (PROVED): ≫ x/(log x)⁹ integers n ≤ x, n ≡ 97 (120) with n + 4, 4n + 1 ∈ S, Ω(n) ≤ 12 and all prime
       factors > x^{1/13} (roughness holds for this constructed subset only). No ES content: n is not required to be
       prime.
     * Lemma N (PROVED, negative): see §6. The implication (TII_W) ⟹ P(4,15) (V′) is only proposed: it also needs two
       unproved model lemmas (model Type I, model prime mass) and a weighted Harman sieve.
     * Assessment (one architecture): the FI full-range budget is > 3/4 for primes in CRT-mixed classes; dispersion
       gives ≈ 0.617 for a single fixed residue (Lichtman; abstract-only tag), 1/2 + δ for mixed residues. Diagnostics to
       10¹⁰ cannot validate an all-coefficient Type II statement.
   * **Chen-type switching on 4p + 1 (`Z56_K4CHEN.md`).** Lemma D (PROVED, under its stated parameter
     hypotheses): an exact counting inequality with T₁, direct and switched terms, and repeated-𝒬-factor error
     E ≪ x^{1−ζ}. Prop K6: C(6) (≫ x/(log x)² primes p ≤ x, p ≡ 1 (8), p + 4 ∈ S, Ω_𝒬(4p + 1) ≤ 6) in the BV-level
     model, CONDITIONAL numerical witness on Hypothesis MT and the stated numerical inequality (MT: BV-type remainder
     control for the structured switched sets and local-factor/main-term evaluation ≤ 2.35 × model); the enclosure is
     evaluated in floating point, not interval-certified. Model (Assessment): 10 → 6 surviving pen 2.35, 4 only on
     a knife-edge; C(2) grid witnesses at level 0.68 (0.65 with switched sums at level θ); no C(0) witness through level 1
     (P415's ≈ 0.996 stands). **No unconditional explicit Ω_𝒬 bound follows.**
   * **Literature calibration (`Z56_K4LIT.md`; Assessment from provenance-tagged sources, bounded searches).** Neither
     P(4,15) nor its det-1 analogue was located as an unconditional theorem. FI 2009 Thm 4 (Σ Λ(n)r(n−2)r(n+2) ≍ x) has its
     lower bound under A(θ) for one fixed θ < 1 sufficiently close to 1 (upper bound unconditional); Sedunova 2026 still
     calls it conditional. Nath–Xie v3: Ω(p + 2) ≤ 9 (P415 cited v1's 11). No 2018–2026 result located supplies the input.
     * Lemma P + Prop P′ (PROVED; P′ rel. Iwaniec 1976 Thm 1): for one parity-forced semi-linear component with admissible
       density and the stated nonnegativity, support and remainder hypotheses, data at every fixed level < 1/2 cannot
       guarantee an element of S; at every fixed level > 1/2 they force
       S-mass ≫ X(log x)^{−1/2}. Endpoint open; nothing for joint data.
     * (★K) (BV for {r\*(4p+1)} in classes p ≡ −4 (mod d), semi-linear weights): an incomplete research specification,
       not a proved implication.
     * Assessment: every exact two-component sieve implementation audited needs EH-strength input (Theorem Q's
       Bunyakovsky route is a different hypothesis). Not a theorem that K(4) is hard.
   * **Hybrid route (`Z56_K4TRY.md` §2; Assessment, model only).** r\* on one shift, semi-linear sieve + switching on the
     other: model level 0.908 (pen 1) / 0.958 (pen 2.35). No conditional theorem (the hypothesis is only outlined; local
     densities and Lemma S unproved). The det-1 comparison is an analogy, not a reduction.
   * CERTIFIED (`Z56_K4TRY.md` §5, cross-review byte-identical): among the 2 769 023 primes p ≡ 1 (8), p ≤ 2·10⁸, 232 258
     have p + 4, 4p + 1 ∈ S. EVIDENCE: model switched masses agree in order only (relative deviations −1 % to −19.5 %).
3. **Beyond the BM layer.** Control the class of the level divisor inside the coset {χ_{−t} = −1} at a single n, beyond the
   BM character: the coset has φ(t)/2 classes, exactly one (−1) good, and still contains the other genus characters, which
   can obstruct (the (★)-failure n = 7 at t = 12; (J)103 §2 Reading). *Why:* it is the next layer after the one proved free.
   *(z52d, `Z52D_FOURIER.md`, cross-model reviewed.)* In window coordinates the BM character χ_{−e} carries an exact,
   explicit share of the Fourier obstruction mass and obstructs only unforced windows (PROVED); the other odd real obstructions
   are χ_p twisted by even genus characters of the window (Assessment) — i.e. exactly this item. A signed bounded-order
   character inverse lemma for obstructed windows is false for B ≤ 952 (PROVED + CERTIFIED; every B under Dickson), and no
   tested non-BM character (conductor ≤ 200, mass share c ≥ 0.15) covers more than about 16 % of a surveyed prime's forced
   obstructions (mean 10 %, mostly (·/3); EVIDENCE, 30 hard / 116 matched / 400 random primes). The "exceptional
   character / regime split" variant thus reduces to this item plus B2.
   *(z53, cross-model reviewed.)*
   * **Genus layer per slice (`Z53_GENUSLVAL.md` Prop C; PROVED).** For squarefree u ≡ 1 (4), u ≤ p^α with fixed
     α < 3/5, Prop C gives an L-value approximation to S_u with power-saving additive error. The nonprincipal sum runs over
     η ≠ 1 and has prefactor 1/(2φ(u)); the principal term retains L′ and H′ terms. EVIDENCE: maximum relative error
     0.1292 % in 18 tested slices with X_u ≥ 10⁵, including (★)-zero primes; net cross terms remove about 38 % in one
     displayed slice. Aggregate M_gen(p) = o(log²p) is excluded by Thm U (item 4).
   * **Density-level class control on a subfamily (`Z53_GENUSX.md` Thm X; PROVED, unconditional, effective).**
     * On the Thm U family with window conditions (C1), (C2*), (C4), all characters of order ≥ 3 mod 8u contribute only
       their genus value to the density main term (T_u = O(p^{−δ} log p)). The input is Burgess mod p, class by class.
     * With (C3) the exact-class density main term is ≥ (c − o(1)) log²p, with c up to ≈ 0.0019.
     * Not controlled: the two exact-divisor layers. Lemma 4.1 rewrites the exact subfamily counts R_𝔉 and G_𝔉 as sums
       over free w of functions of (p mod w, ⌊p/w⌋). The unresolved centred layers are T_w = G_𝔉 − M_𝔉 and
       T_uw = R_𝔉 − G_𝔉 − T_u; they also subtract density terms.
     * Assessment: these are B2-shaped gaps connected to §7.1, not a proved B2 equivalence or universal convergence
       theorem. Both layers remain open; separate bounds suffice but are not individually necessary, since they could
       compensate.
     * EVIDENCE in standard-window samples outside Theorem X's hypotheses, at scales 10⁹–10¹²: var(R_𝔉 − G_𝔉) is about
       88–93 % and var(G_𝔉 − M̂) about 9–10 % of var(R_𝔉 − M̂). Only the former is compared with swap-Poisson, with
       variance/(2·mean G_𝔉) ≈ 0.81–1.02. These proxy statistics do not validate Theorem X.
   *(z54, two lanes on the exact layer R_𝔉 − G_𝔉 = T_u + T_uw, each with internal hostile and cross-model review;
   `Z54_SUMMARY.md` §2. Setting of `Z53_GENUSX.md` §1: U_i = p^{α_i}, Y = p^β, X = p^γ, 8U₁X ≤ p, Y ≥ U₁.)*
   * **Exponential sums in p/w (`Z54_EXACTSUM.md`; narrowed).**
     * Identities (PROVED, Props 3.1, 3.2): R_𝔉/2 = Σ_{q odd squarefree}Σ_{a mod* q}W(a, q), with
       W(a, q) = Σ_{u∈𝒰, q|u}u⁻¹Σ_w e(a(⌈p/w⌉ + 2)/(2q)) over shell w with ⌈p/w⌉ ≡ 6 (8); and R_𝔉 − G_𝔉 = Σ_{f>1}D_f, D_f
       the part from primitive non-real characters mod f of the level divisor w″. Lemma 3.3 (PROVED): at odd squares
       R = G = M = M^cls = 0, so T_u = T_w = T_uw = 0; T1 does not constrain upper bounds for T_uw, and the
       square-sensitive input of this route is Thm U.
     * Theorem N (PROVED; scoped no-go): fixed window 0 < α₀ < α₁ ≤ β < γ with 8U₁X ≤ P, U₁ > 3U₀, X ≥ 12Y. For P ≥ P₀
       and every prime f ≡ 1 (4) in (U₁/3, U₁], some n ∈ [P, 2P], n ≡ 1 (24), has D_f(n) ≥ 1 and Σ_{a mod* f}W(a, f)(n) ≥ 1/2;
       block f sees only the integer n + f. Hence bounds on |D_f(n)| (resp. |W(a, q)(n)|) valid for all such n, summed by
       the triangle inequality, total ≥ (1/3 − o(1))U₁/log U₁ (resp. ≥ (1/6 − o(1))U₁/log U₁) = P^{α₁−o(1)}, against the
       target o(log²P). Not excluded: bounds using the primality of p, one-sided estimates, bounds combining blocks before
       absolute values (cross-u), other transformations; composite f and f ≤ U₁/3 are not covered by the construction.
     * Lemma 4.1, Cor 4.2 (PROVED relative to an exponent pair (κ, λ) with κ > 0): for a dyadic box u ∼ U, k ∼ K with
       2U ≤ p, K² ≤ p, H* ≥ 1 and K ≥ qJ₀, the number of (u, k) with f | u, k ≡ c (mod q), k | p + u (q ≥ 1, f | q, f odd,
       gcd(c, f) = 1) equals its density up to O(E + 1), E = (p^κK^{λ−κ})^{1/(1+κ)}, uniformly in q, f, c. This is the
       *plain* shell: transfer to the squarefree-w GX layers is Assessment, not carried out, and no certified bound for
       the GX layers is obtained.
     * Prop 4.3 (PROVED arithmetic): windows satisfying Thm U, Thm X (with GX's (C4) relaxed to the inequality (C4′) its
       proof uses) and Lemma 4.1's condition at the worst box exist with the classical pair A³B = (1/30, 13/15), e.g.
       (α₀, α₁, β, γ) = (0.200, 0.204, 0.7925, 0.7955); on that example Lemma 4.1, summed over c ≡ 6 (8) with
       gcd(c, d) = 1, certifies the plain-shell conductor-d blocks (f = d, q = 8d) for d ≤ p^θ, any fixed θ < 1/2800 (a sufficient range, not a barrier). All such windows have class-hit level C ≤ p^{(1−2κ−λ)/(4(λ−κ))}, ≤ p^{0.025} for every
       tabulated non-conjectural pair.
     * EVIDENCE (10⁹–10¹⁴, non-reconciled windows): in dyadic u-slices, blocks fed by one integer p + u carry
       ≈ 0.90–1.03 of var(R − G) (blocks fed by ≥ 16 integers ≤ 0.0035); for q ≥ 11 the W(a, q) have median rms at the
       random-phase benchmark. Cross-u decorrelation is a finite-sample heuristic.
     * Survives (Assessment): cross-u cancellation within a dyadic slice, i.e. B2 in tied form.
   * **Higher-order symbols (`Z54_EXACTSPIN.md`; narrowed).** Standing hypotheses of GENUSX §4 (Y ≥ U₁, 8U₁X ≤ p, p large);
     orders k ≥ 3.
     * Lemmas 3.1, 3.2 (PROVED): R_𝔉 − G_𝔉 = S₂ + S_o with S₂ = Σ_{4|k}Δ_k (characters of order divisible by 4) and
       S_o = Σ_{k≥3, 4∤k}Δ_k. Both vanish pointwise off the genus, hence at odd squares (gcd(u, m) = 1), via the empty
       genus; Δ_k with 4 | k also vanish there, Δ_k with 4 ∤ k need not (CERTIFIED nonzero Δ₃, Δ₅, Δ₆, Δ₇ on 600 squares).
     * Dictionary at prime u = ℓ for k | ℓ − 1 (PROVED; finite CERTIFIED checks on 3 817 cubic and 7 822 quartic shell points at 24
       primes): the order-k part is the Ramanujan sum c_k of (−w″/𝔩)_k = (−1/𝔩)_k(p/𝔩)_k(2w/𝔩)_k⁻¹, whose p-factor is the
       Frobenius of 𝔩 in ℚ(ζ_k, p^{1/k}) (Lemma 4.1). For k = 3, (x/π)₃ = Ξ_p(θ)Ξ_{2w₁}(θ)⁻¹(3/π)₃^{−v}, an anticyclotomic
       character of the angle θ = π/π̄ with a ramified factor at 3 (Lemma 4.2). For k = 4, (x/π)₄ = ε(π, w)(π/p)₄(π/w)₄⁻¹
       with (π/p)₄ = (ℓ/ρ)₄⁻¹(π/ρ)₂, and (π/q)₄ = (π/κ)₂(−p/κ)₄⁻¹ for split q = κκ̄ | w (Lemma 4.4). No bounded-degree
       identification of the full layer is established, and none is excluded.
     * Scoped limitations (PROVED statements, except the explicitly labelled Assessment): complete sums of the
       cubic symbol over a unit norm fibre (norm coprime to the modulus) vanish when the modulus
       m is prime to 3 and not a cube (quartic: m odd with some prime to an odd power) (Lemma 4.3), but on the (★) support every fixed-modulus fibre has
       ≤ 6τ(u) points and every fixed-argument fibre is one integer's divisor set (Lemma 4.5). Assessment (in the original
       coordinates): this excludes only the direct complete-fibre average. Characters of order dividing a fixed K do not reconstruct the class event outside a
       finite menu 𝒰_K of u (Lemma 3.3). The cubic prime-u layer (3 ∤ w″) is a twisted equidistribution problem for roots
       of N(α) ≡ −p (mod c) in shrinking discs (Prop 4.6, identity); the smooth Fourier majorant with triangle inequalities
       in m and c yields an o(C²r²) bound from (W) ≪ C^{2−δ}|m|^A when A ≥ 0 and δ > (1 − θ)(2 + A) ≥ 1, with
       r = C^{θ−1}, θ ≤ 1/2 and cube moduli excluded (Prop 5.2). Here C²r² is the expected smooth-count scale; no lower
       bound for that count or transfer to the prime/window-weighted layer is proved.
     * Assessment: FIMR / Koymans–Milovic do not apply as stated (no matching spin representation of the layer is
       supplied; the base fields ℚ(ζ₃), ℚ(i) have only an involution; shell weights do not match their summation sets;
       conductor-p and order uniformity are missing). B6 is not the obstruction.
     * EVIDENCE (10⁹–10¹⁴): no significant individual-sample bias at any listed order ≤ 24 (|mean z| ≤ 0.18); a pooled
       +0.03σ (3.0 se) offset of R − G is unexplained. Such tests detect residue-class bias only and cannot falsify an
       o(log²p) bound. S₂ and S_o each carry ≈ ½ of var(R − G).
     * Survives (Assessment): a fixed-p theory of symbols over a moving family of fields indexed by u ≤ p^{α₁}; signed or
       non-Fourier methods for the root problem (per fixed order); Type II structure in w ↦ r_w.
   *(z55, three lanes on problem CROSS and the exact layer, each with internal hostile and cross-model review;
   `Z55_SUMMARY.md` §2. Problem CROSS: for some window admissible for `Z53_GENUSLVAL.md` Thm U, show R_𝔉(p) ≥ 1, or
   ≥ c log²p, for every sufficiently large prime p ≡ 1 (4).)*
   * **CROSS NOT proved (`Z55_CROSSO.md`, `Z55_CROSSF.md`).**
   * **Certified recalibration (`Z55_CROSSF.md` §3; CERTIFIED counts).**
     * Window: the z53 engine's standard window, the boundary approached by strict Thm U windows:
       U₀ = round(p^{1/12} − ½), U₁ = ⌊p^{1/3}/2⌋, Y = ⌊p^{1/3}⌋, X = ⌊p^{2/3}/4⌋ (decreased until 8U₁X ≤ p).
     * Exhaustive ranges (two scanners agree on the 10⁸ range; the cross-review reran that range byte-identically,
       independently recounted 512 sampled primes at 10⁸ and 10¹⁰, and audited the remaining counts from saved data; it
       did not rerun the 10¹⁵ zeros): primes p ≡ 1 (4)
       with hits(p) = R_𝔉(p)/2 = 0:

       | range | zero primes | fraction |
       |---|---|---|
       | [10⁸, 1.02·10⁸] | 21 233 / 54 198 | 39.2 % |
       | [10⁹, 10⁹ + 10⁷] | 83 874 / 240 944 | 34.8 % |
       | [10¹⁰, 10¹⁰ + 10⁷] | 51 773 / 217 331 | 23.8 % |
       | [10¹¹, 10¹¹ + 10⁷] | 30 069 / 197 020 | 15.3 % |
       | first primes above 10¹² | 5 520 / 58 878 | 9.4 % |

     * Samples:

       | scale | zero primes | fraction |
       |---|---|---|
       | 10¹³ | 444 / 8 290 | 5.4 % |
       | 10¹⁴ | 79 / 2 238 | 3.5 % |
       | 10¹⁵ | 9 / 535 | 1.7 % |
       | 10¹⁶ | 0 / 108 | 0 % |

     * Largest certified zero: 1 000 005 280 000 049.
     * Consequences:
       * CROSS for this family fails at each such prime. Any threshold p₀ for "R_𝔉 ≥ 1 for p ≥ p₀" in this window
         therefore exceeds 1.000005·10¹⁵. The same holds for every subfamily contained in this window, since R_𝔉 is
         monotone in the family.
       * (H⁻_𝔉) of `Z53_GENUSX.md`, X_𝔉 ≥ −(1 − ε)M_𝔉, is false at every zero with M_𝔉 > 0. The cross-model review
         certified M_𝔉 > 0 at all 192 469 recorded exhaustive-scan zeros.
       * Eventual positivity with unspecified p₀ is not refuted.
     * EVIDENCE: the five exhaustive scans have approximately Poisson-shaped hit counts with resolved overdispersion,
       var/mean ≈ 1.03–1.07. The smaller samples at 10¹³–10¹⁶ have ratios ≈ 1.06, 1.02, 1.08, 0.83. Across the nine
       datasets mean/log²p ranges approximately from 0.00249 to 0.00335, non-monotonically. The model constant
       1/(3π⁴) ≈ 0.003422 is half of Thm U's lower-bound coefficient, not a proved mean.
     * Assessment (model only): model hits ~ Poisson(c log²p) with c = 1/(3π⁴).
       * It predicts ≈ 5.6·10³⁰ zero primes, concentrated near 10⁶³.
       * The expected tail count is 1 near p ≈ 10¹²⁴. This is an expected-count crossover for this standard-window
         model with its assumed c, not a certified last exception; no theorem forces a proof's p₀.
       * Assessment: this model has an expected-tail-count crossover near 10¹²⁴, not a proved lower bound on a proof's
         threshold or a last-exception prediction with a specified confidence. Exhaustive testing to that scale is
         infeasible; an effective proof's explicit constants could still be checked. Enlarging the family's mean or
         finding another positivity mechanism is a suggested route, not a necessity theorem.
   * **Exact forms (`Z55_CROSSF.md` Lemmas 1.1–1.3, `Z55_CROSSO.md` Lemma 1.1; PROVED).**
     * For (u, w) ∈ 𝔉(p), a hit is equivalent to the existence of an integer C ≥ 1 with p = 8uwC − u − 2w,
       equivalently 4Cp + 1 = (4uC − 1)(8wC − 1). All recovered variables retain the family's integrality, window,
       parity, squarefreeness and coprimality restrictions.
     * Both factors are non-residues mod p, so R(m²) = 0 at odd squares.
     * Each one-variable section (fixing u, w, C or d) is a single-integer divisor-in-progression event.
     * Assessment (non-bankable): the averages found reach only density level or the principal character.
   * **Positive proportion and almost all (`Z55_CROSSO.md`; see §5.1).**
     * Theorem P (PROVED, unconditional): on windows with α₁ + γ < 1/2, a positive proportion of the primes
       p ≡ 1 (4) have R_𝔉(p) ≥ 2.
     * Theorems A, A′: almost all, CONDITIONAL on HV resp. HW. Both are open; the case analysis for HW is only
       sketched.
   * **Cross-u cancellation (`Z55_CROSSU.md`; inconclusive on (CU), narrowed only by reformulations).**
     * Target (CU) (CONJECTURE, not proved): R_𝔉(p) − G_𝔉(p) = o(log²p) as p → ∞ through primes p ≡ 1 (24), on a window
       with M_𝔉 ≫ log²p.
     * CONDITIONAL: (CU), Z53_GENUSLVAL Theorem U and (X-w), on one common admissible window, give (★) for all
       sufficiently large primes in that progression.
     * Standing hypotheses for these reformulations: U₀ ≥ 1, Y ≥ U₁, 8U₁X ≤ p, and the stated family restrictions.
       Here 𝔖₃ is the shell restricted to d ≡ 3 (4).
     * Lemma A (PROVED; class index): on a shell point with level d put j := (u·(u⁻¹ mod d) − 1)/d ∈ [1, u).
       * Then j ≡ −d⁻¹ (mod u), and at primes j = ⌊u·(d⁻¹ mod p)/p⌋.
       * On 𝔖₃, an exact hit is equivalent to j = 1, and genus membership is equivalent to j ∈ □_u.
       * On 𝔖₃, (d/p) = −(j/u).
     * Lemma B (PROVED): on 𝔖₃, exact hits are precisely the shell points whose ceiling Euclidean expansion of (p, d)
       has length 3.
     * Lemma C (PROVED): for c > 0, N_c is twice the number of representations
       1/(cp) = 1/(2wtu) + 1/(2wtp) + 1/(ctup), with positive integral t and (u, w) ∈ 𝔖₃; summands with gcd(c, u) > 1
       are zero. Fibrewise, G|_u = q_u⁻¹ Σ_{c∈□_u} N_c|_u, where q_u = |□_u|. This is not an average over one fixed
       global set of c.
     * §4.1 (PROVED, scoped): q_u = |□_u| ≥ (2/√15)√u for odd squarefree u.
       * So on moving windows (U₀ → ∞) and for each fixed K, a hit cannot be cancelled exactly by K genus non-hits for
         large p.
       * Large groups, approximate cancellation and positivity maps are not excluded.
     * On the switchable domain where d is odd squarefree in (Y, X] and gcd(d, up) = 1, swapping w and d gives
       j′ ≡ 2p⁻¹j⁻¹ (mod u); for a switch within 𝔖₃, both d and w must be 3 (mod 4). It can reverse a hit's sign, but no cancellation follows.
     * EVIDENCE (10⁹–10¹⁴, 1 000 primes plus controls):
       * the hit class is not distinguished among 18 index classes;
       * for 300 primes at 10¹²–10¹³, firing-set pair differences have bootstrap intervals containing zero against a
         descriptive genus-weighted benchmark, not the exact conditional law; a weak excess of close-u pairs is not
         excluded;
       * these tests cannot support or falsify (CU).
     * Assessment: no cross-u mechanism was found. B2 in tied form survives.
   *(z56, three lanes on a big-main-term family and on full (★) positivity, each with internal hostile and cross-model
   review; `Z56_SUMMARY.md` §3.)* **(★) at every large prime NOT proved.** M₀(p) = (3/(2π²) + o(1))log²p is the expected
   (★) count.
   * **Big family (`Z56_FAMDESIGN.md`).** Solutions (o, e, C), o odd, e even, p = 4oeC − o − e;
     𝔊* := {(o, e) : max(o, e)⁴ > min(o, e)·p} (integer inequality, o = 1 allowed).
     * Theorem V (PROVED; Burgess + Heath-Brown's quadratic large sieve): for every η > 0 and every prime p ≡ 1 (4),
       p ≥ p₀(η, λ), the genus main term of the pairs of 𝔊* with min(o, e) > p^λ is ≥ ((3/π²)·area(G_λ) − η)log²p,
       where, in log coordinates, G_λ = {(a,b) ∈ (0,1)² : a+b < 1, max(a,b) > (1+min(a,b))/4, min(a,b) > λ}, with
       λ > 0 fixed before p → ∞.
       With Burgess only (λ = 1/15): 29/(30π²) ≈ 0.0979, effective p₀; with HB the constant → 5/(4π²) ≈ 0.1267 as λ → 0.
       Hence M_gen(p) ≥ (5/(4π²) − o(1))log²p = (5/6 − o(1))M₀(p), 18.5 × Thm U's constant. On compact rectangles inside
       the region it is an asymptotic. Cor V1: 64/(45π⁴) ≈ 0.0146 on Thm U's admissible trapezoid.
     * The excluded density-area sixth is the Burgess corner max(o, e) ≤ (min(o, e)·p)^{1/4} (C ≳ p^{1/3}), where the
       cross terms are not controlled by this argument (no impossibility or optimality theorem). Every solution with
       64C³ ≤ p lies in 𝔊* (PROVED).
     * CERTIFIED: R_𝔊*(p) = 0 at exactly 38 primes p ≡ 1 (4) ≤ 10¹⁰, the last 564 661 441 (R = 2, its unique solution in
       the corner); none at the 57 806 sampled primes above 10¹⁰ up to 10¹⁴. Burgess-only family: 317 zeros ≤ 10¹⁰, last
       6 122 428 657. The cross-review reproduced the stored unions and the four zeros above 10⁷ but did not rescan
       (10⁶, 10¹⁰].
     * EVIDENCE: mean R_𝔊*/log²p ≈ 0.134 → 0.126 (≤ 10⁷ → 10¹⁴), var(hits)/E[hits] 2.4 → 4.9, where
       hits = R_𝔊*/2. Assessment (crude two-parameter fit): expected-count crossover ~10^{8.3}, vs ~10¹¹⁸ for the standard Thm U window.
     * Main term only: the order-≥3 remainder (B2) is untouched. Assessment: 𝔊* and its complete-level part
       H3 = {64C³ ≤ p} are the recommended targets for problem CROSS.
   * **Joint attack (`Z56_FAMATTACK.md`).**
     * Prop T (PROVED, effective): tiled Thm U gives M_gen ≥ (64/(45π⁴) − ε)log²p (as Cor V1; superseded in size by
       Thm V). Prop T′ (PROVED): tiled GENUSX Thm X gives an exact-class density main term ≥ (28/(75π⁴) − ε)log²p ≈ 0.0038
       log²p with T_u = O(p^{−δ}log p) on every tile. Lower-bound coefficients, not ceilings.
     * Thm J (PROVED reduction): R(p) ≥ Σ_t M^cls_t + Σ_t E_t over a finite tiling, so eventual (★) follows from the tiled
       exact-layer bound (CU_𝒯): Σ_t (T_w + T_uw)_t ≥ −(1 − ε)Σ_t M^cls_t (CONJECTURE-strength; sufficient, not
       necessary; vacuous at odd squares).
     * Lemma L, Prop V (PROVED) and F1 (EVIDENCE): see §6. The registered F1 kill condition was not met.
     * CERTIFIED counts: among n ≡ 1 (4), 5 ≤ n ≤ 7 999 801, R(n) = 0 exactly at 13 primes, all 1 413 odd squares in that
       range, and 285 non-square composites. EVIDENCE (floating-point evaluations of exact finite sums): composite-zero
       M_gen reaches 24.3 at 810 001 = 241·3361; at the prime zero 8 813 281, M_gen ≈ 29.1.
     * Assessment: every joint inequality found reduces to (CU_𝒯), B2 in tied form.
   * **Tryhard (`Z56_FAMTRY.md`).** Theorem A (PROVED; §3.5, for X ≥ X₀ ineffective): #{p ≤ X : R(p) = 0} ≤ X·exp(−0.08√log X), B6. Lemma 1.4
     (PROVED): R(p) ≥ 1 iff some d ≡ 3 (4) has (−p mod d) nonzero and dividing (d + 1)/4. Prop 2.1 (PROVED): p ≡ 5 (8),
     2 (3), 5 or 6 (7) ⟹ R(p) ≥ 1. EVIDENCE: 422 primes p ≡ 1 (8) in [10⁷, 10⁸] have no prime-modulus hit — finite only;
     no theorem here forces composite or linear-size moduli eventually.
   *(z57, three lanes on R_𝔊* ≥ 1 and on complementarity, each with internal hostile and cross-model review;
   `Z57_SUMMARY.md` §§2, 3, 5.)* **R_𝔊*(p) ≥ 1 for every sufficiently large prime p ≡ 1 (4) NOT proved** (neither
   eventually nor effectively with p₀ ≤ 10¹⁰).
   * **Theorem W (`Z57_BFO.md` §3; PROVED rel. Montgomery's arithmetic large sieve, Dirichlet–Mertens in fixed
     progressions and an elementary Rankin-type bound; cross-model reviewed CORRECT).** For K ≥ 1 and
     κ_K := Σ_{C≤K} 1/φ(4C) (≥ ¼ log K): #{p ≤ x prime, p ≡ 1 (4) : R_𝔊*(p) = 0} ≪_K x/(log x)^{1+κ_K}, x ≥ 2; hence
     ≪_A x/(log x)^A for every A > 0. Only the complete levels C ≤ K are used: the bound holds for the primes with no hit
     at any level C ≤ K, a set containing every 𝔊*-zero p > 64K³. Assessment: weaker than Vaughan-type bounds for the
     whole ES equation; growing K gives at best exp(−c√log x) (heuristic). Average statement (B6).
   * BFO structure (PROVED): Lemma 2.2 — the class condition of a fibration is decided by quadratic characters only for
     modulus 4m | 24 (the eight integers p + 1, p + 2, p + 3, p + 6, 4p + 1, 8p + 1, 12p + 1, 24p + 1); Lemma 2.3 — see §6.
     Assessment: in the routes tried, reciprocity → characters mod p → Burgess reaches only the genus layer; no reduction
     of the target to GRH, EH or Hypothesis H was found.
   * **Defect form (`Z57_BFF.md` Theorem 1 = Lemmas 1.2–1.3; PROVED).** For integers d ≥ 3, d ≡ 3 (4), p ∤ d, let n_d, C_d be the least
     positive residues of −p and −(4p)⁻¹ mod d. Then 4n_dC_d ≡ 1 (mod d), and HIT(d) :⟺ 4n_d | d + 1 ⟺ 4C_d | d + 1 ⟺
     4n_dC_d = d + 1; HIT(d) gives the (★) solution (n_d, (p + n_d)/d, C_d). R_𝔊*(p) ≥ 1 ⟺ some integer d ≥ 3,
     d ≡ 3 (4), d ≤ ⌊p^{3/4}⌋ + 1, has HIT(d) and max(n_d, m)⁴ > min(n_d, m)·p, m = (p + n_d)/d; a hit with d⁴(d + 1) ≤ 4p³ (e.g.
     d ≤ p^{3/5}) is automatically in 𝔊* (sufficient, not necessary). **Lemma 1.4 (PROVED):** HIT(d) ⟹ (−n_d/d) = −1,
     (p/d) = −1, (d/p) = −1; hence no hit at odd squares (T1). For fixed 0 < ε < 3/4 and p^{1/4+ε} ≤ D ≤ p, Burgess gives
     D/8 + O_ε(D^{1−δ}) non-residues d ≡ 3 (4) below D, for some δ = δ(ε) > 0; neither this nor BGHS's positive density from p^{1/(4√e)+ε} (all d) says anything about HIT.
     Assessment: d ≤ p^{1/3} is where this lane's additive-character attack stops; "narrowed" = reformulation.
   * **Census (CERTIFIED).** BFF's independent decider (by d, integer-exact membership) re-certifies z56's range and finds
     no 𝔊*-zero in (10¹⁰, 10¹²]: R_𝔊*(p) = 0 at exactly 38 primes p ≡ 1 (4) ≤ 10¹², the last 564 661 441 (hence R(p) ≥ 1
     for every prime p ≡ 1 (4) in (10¹⁰, 10¹²], since R(p) ≥ R_𝔊*(p)). Provenance: the cross-review exhaustively reran [5, 10⁹] and parsed and spot-checked
     all 192 blocks, not the full 10¹² run; BFO's run of the z56 decider separately covers (10¹⁰, 2·10¹⁰] (cross-review
     reproduced prime counts and exceptional rows, not the full solution census). Side result: the Burgess-only family
     𝔊*_{1/15} has a new zero 11 406 999 713. EVIDENCE: the largest least-hit modulus is d = 787 439 ≈ p^{0.705} on (10⁸, 10⁹];
     per-block maxima stay below p^{0.64} on (10⁹, 10¹²]; the zeros lean towards pseudo-squares (least prime non-residue ≥ 11 at 20/38), but 8
     have it equal to 2. Model tails beyond 10¹² are extrapolations only.
   * **Complementarity (`Z57_COMPLEMENT.md`; corrected after a cross-model REJECT).** Menu: (★), b = 1 line, Type I a = 1
     slice (with boundary words), c = 2, 3 Type II lines, 𝔊*, its corner. Lemma W (PROVED): all are cells of the word sets
     W(p) = {tuv − u − v = p} or W(cp); on interior words of W(p) the (★), b = 1, Type I cells are exactly the
     Jacobi-(−1) words. Theorem C (PROVED via Bombieri–Vinogradov; fixed U ≥ 1, 0 < θ < 1/4,
     4·lcm(1..U) | M, gcd(a, M) = 1; averages over primes p ≤ x, p ≡ a (M); fixed nonempty sets of unit classes modulo
     q, q′ dividing M; divisors m ≤ x^θ coprime to M; fixed positive u ≤ U, b, c): (i) class counts on the same integer p + u, u ≤ U, have
     covariance ≥ κ(log x)³ − C(log x)²; (ii) on different integers p + u, cp + b (cu ≠ b), provided every prime of
     b·c·(cu − b) divides M, covariance −Θ((log x)²) (CRT exclusion, correlation ≍ −1/log x). Not about a single p (B6).
     Prop F (CERTIFIED, census n ≡ 1 (4), 5 ≤ n ≤ 4·10⁶): for every pair of {(★), b = 1, Type I a = 1, c2, c3} there are
     non-square composite joint zeros; at primes "R_A = 0 ⟹ R_B ≥ 1" is false for (★)⇒c2 (102001), (★)⇒c3 (577, …),
     b=1⇒c2 (193, 2521), b=1⇒c3 (193), and the reverses. Census (CERTIFIED counts): at primes Type I a = 1 never vanishes
     and no prime zero of the union of the three, or of all five, families occurs; at non-square composites the union
     (★) ∪ b=1 ∪ Type I vanishes only at 105 and the five-family union never (c2(105) = 1). EVIDENCE: all 21 certificate pairs
     have positive residual correlations after local controls except c2–c3 at 10¹³ (−0.004, within one nominal s.e.); rough semiprimes show the same joint law. Not
     excluded: pointwise complementarity at primes for (★)&b=1, (★)&Type I, b=1&Type I, Type I&c2, Type I&c3 (no joint
     prime zero ≤ 4·10⁶). Assessment: a union theorem over this menu would need a new exact relation between divisor
     classes of different integers (none known); not a necessity theorem.
4. **CLOSED (z53).** `Z53_GENUSLVAL.md` Thm U (PROVED, unconditional, effective; cross-model reviewed CORRECT): M_gen(p) ≥
   (2/(3π⁴) − o(1))(log p)² ≈ 0.0068 log²p at every sufficiently large prime p ≡ 1 (4). It uses Burgess for cube-free conductors on Thm 5.4's
   subfamily with sharp windows. The square-sensitive step is that ηχ_{−4up} is non-principal because p divides its
   conductor, and this is the step that fails at odd squares. Still open: the transfer X(p) ≥ −(1 − ε)M_gen(p), which is
   ES-(★) strength (see item 3), and the sharp constant (observed min 0.084, sample-specific). *(z56: the proved asymptotic
   lower-bound constant is now 5/(4π²) ≈ 0.1267, i.e. (5/6 − o(1))M₀, by `Z56_FAMDESIGN.md` Thm V; effectivity is established
   here for the Burgess-only constant 29/(30π²); effectivity of the HB constant was not audited. The sample minimum 0.084
   at p = 8089 lies below both asymptotic coefficients, which does not contradict an eventual lower bound.)* *Original item:* **A polylog lower bound
   for M_gen(p)** unconditionally ((J)98 gave a log-log lower bound, not a ceiling). *(z48 update: `LOWERTAIL_DEEP_ASTRA.md` Thm 5.4 gives M_gen(p) ≥ (2/π⁴ − o(1)) log²p from **any fixed Dirichlet zero-free strip**, in particular PROVED rel. Lean-checked Dirichlet GRH (strip θ=1/2; not a new record); at z48 an unconditional version and transfer were open; z53 closes the genus lower bound only.)* *Why:* M_gen is the finer
   T1-exact main term; with it the one-sided target could be stated relative to the genus series.
5. **BM-corrected Harris/FKG inequality over primes** ((J)103 §3; recorded there only as a
   CONJECTURE shape, T1-consistent). *Why:* the only variance loophole identified. *Caution:* it would imply a power-saving
   exceptional-set bound for (★), far beyond every method mapped in (D)9–(D)24 — so this item is hard, not tractable.
6. **Full-factor-multiset realisation** (`CLASS_FORCING.md` §6): can fixed Frobenius data of p restrict the classes of *all*
   prime factors of p + 4d jointly (Thm 5.2 excludes single factors)? *Why:* the precise residue of "reciprocity forces
   parity never class".
   *(z53, `Z53_GENUSREDEI.md`, cross-model reviewed.)* This is now **CONDITIONALLY closed (relative to BHC) for fixed
   finite families of levels**; only the pointwise laws and the partial-configuration result below are unconditional. Here BHC is a Bateman–Horn–Chebotarev hypothesis, not HC(p).
   * Objects: a fixed finite family of lines satisfying §1, an admissible Frobenius datum Π of p in a fixed finite
     Galois field, and the joint decorated configuration of the large prime factors (their classes, power symbols at p
     and the joint Rédei matrix).
   * PROVED: five necessary pointwise laws.
   * CONDITIONAL on BHC: completeness for complete decorated configurations with squarefree rough parts (JRT).
   * Unconditionally (U): finite partial configurations satisfying (L3), (L5) occur on a positive-lower-density set of
     primes; residual cofactors need not be prime or squarefree.
   * CONDITIONAL on BHC (F): bounded-level forcing from Π alone is exactly B1; prescribed factor decorations can
     additionally force events.
   * Open: growing level families (B2), p-dependent class-group data, repeated large factors.
7. **General-m Stickelberger identity** (`TWO_POWER_LADDER.md`; proved for m = 3, 4 only). *Why:* would close the
   higher-reciprocity route at every layer, or reveal an exceptional m.
8. **CLOSED (z75) — Thin families `15·2^s + 1`, `4^s + 297`, `4^s + 33`, `4^s + 273`:** ALL FOUR are now PROVED for every
   integer s ≥ 0 (Opus-reviewed `notes/z75/CONJS_GEN.md`, `THIN_CYCLO.md`). `15·2^s + 1` is resolved on the missing 60 | s
   classes by an elementary 10-line moving cyclotomic divisor (`A = x² − x + 1 ≡ −1 mod 14`, `x = 2^r`, stripping 3- and
   optionally 5-powers from s) and **formalised in Lean 4** (`lean/ES/ES/Proth15.lean`, `ESProth15.proth15`, standard axioms,
   no `sorry`/`native_decide`, Opus-compiled); the same proof gives a base-extension corollary for all `15·b^s + 1` with
   `b ≡ 2 mod L`. `4^s + {33, 273, 297}` are proved by finite replayable all-exponent certificates (periods 720,720 / 55,440 /
   5,040; `scripts/z75_thin_verify.py`). Earlier z52d/z53 narrowings (`Z52D_THINFAMILY.md`, `Z53_THIN15.md`) are retained
   only as historical context for fixed-root-degree menus.
9. **Uniform multiplicity on the r-generic line** (`SIBLING.md` Conj 4.2; EVIDENCE: r ≤ 61 through depth 4, r = 19 through 6,
   r = 17 through depth 8 (cell tree, not the endpoint test)) and **r = 17**. **Level-1 survival gap CLOSED (z77, `notes/z77/R17_F3.md`):** exact level-1 union is
   CERTIFIED for `17 ≤ r ≤ 181 391` and combined with z76's tail gives a surviving nonsquare cell at **every prime r ≥ 17**
   (fails for r ≤ 13; `r = 13` fully covered at level 1, `R17_ALLDEPTH.md`), while the sterile subset of the r-generic line has PROVED positive measure for every prime `r≥83` and for `r=73` (z80, rel. SE §3.1, BBR and inherited ledger, libm qualification for r≥919; `notes/z80/R17_CRUSH.md`, `R17_WALK.md`; z79 `149` + `137`;
   sufficient threshold, not a proof of Conj 4.2 above 83). *Why:* Conj 4.2 on the **15 remaining primes** (`17 ≤ r ≤ 79`, `r ≠ 73`; no level-1 proviso
   left) would give sterile r-generic points for every prime r ≥ 17 — a sharp threshold ((J)77). (z99) CERTIFIED: `5,1/5` avoid P through depth 39 and Q through odd level 39 at 17 (z80 through P16 and Q39, `notes/z80/R17_WALK.md`; P17–39 `notes/z99/DESCENT.md`, C++/GMP and Opus checks). PROVED there: per-depth P search in `exp(O(√L))` at these endpoints without abc, not all-depth avoidance. The
   exact-level P-centre language is non-regular (`z78/R17_PUSH.md` §2). At r = 17, x = 5, PROVED: a P hit
   with U = 17^L ≥ 10⁶ requires e ≤ 466√U = 466(rN)^{1/4}; ineffectively finitely many hit levels per fixed square
   class of de for P, of d for Q (Subspace Theorem, `notes/z78/R17_ENDPOINT.md` §§2–4). (z99) PROVED rel. Lean-checked explicit integer abc (`notes/z99/ENDPOINT.md` §§1–4): at every positive rational nonsquare endpoint `q/p`, `r∤pq`, a hit in either box has modulus `≤(10000rpqK)^600`, K as defined there. (z108 `notes/z108/NEWS.md` §2, PROVED rel. Alpöge–Anonymous–Claude `AbcInequalityRationals`, external kernel checks reported, unrefereed) Alternative `B^1000500`, B there, giving depth `<2^(2^24091)` for `5,1/5` at 17. The intervening depths are not checked. Also PROVED: integral Vieta Q-descent (`pq | V ⇒ dh ≤ (p+q)/2+√(pq)`, excluding Q hits at `5 | 4dcH−6` for `x = 5` and `7 | V` for `x = 7`; `notes/z79/R17_ALLDEPTH.md`).
10. **CLOSED (z78) — F₃[T], CONJECTURE 0.2** (the thirds corner x*_c is uncovered): PROVED rel. the tuple/parity and
    minimum-level reductions and Mason–Stothers, both orientations and both c, all levels (`notes/z78/F3_CONJ.md` §§1–7; Opus
    reviewed §§1–5, then §§6–7 and dependencies; `F3Endpoint.lean` checks only the large-level §6 algebra). The integer analogue is item 9: the same third elimination ports to P boxes at r = 17 but positivity
    leaves an integer carry instead of a forced leading coefficient (`notes/z78/R17_ENDPOINT.md`). Nothing new is claimed for
    A = T (at q = 3 the A = T slice test finds no uncovered unit, `FUNCTIONFIELD_ES2.md` §0.1).
11. **Question R / restricted Hypothesis TG** (`QUESTION_R.md`, (J)99): self-levelled SL₂ words and the theta multiplier.
    *Why:* the exact Rickards–Stange form of T1; open in its own right.
12. **Exceptional-set exponent θ > 3/4**: weak SPW (log(K/η) = O((log N)^{3/4})), the shift-uniform avoider count (W_𝔊),
    TC^alt_θ, residue dispersion (RD′) (STATUS_HISTORY "Exceptional-set exponent"). *Why:* the sharpest averaged statement; each
    is reduced to a precise open estimate.
    *(z50 update, `BREADTH_Z45.md` §15.)* The audited whole-avoider CRT architectures are capped at their supply exponent
    (3/4 ES, 2/3 U/ES₅; I3 native classes 2/3). Two concrete proposed non-CRT statements: (i) **RLD-U / FL∞**, an upper
    bound e^{C(s)}·(Mertens product) for the prime-modulus U sieve at z = N^{1/s}, off the squares — a fundamental lemma in
    dimension ≍ log z at level s ≪ dimension (EVIDENCE to 10¹⁰). With the Titchmarsh-type asymptotic Σ_{ℓ≤z} w(ℓ)/ℓ ~
    C_V log z, C_V > 1/2, and some 1 < s < 2C_V, it gives #{n ≤ N, n ≡ 1 (4): U fails} = #odd squares + o(√N)
    (`EXSET_ARITH_JANSON_OPUS.md` Cor 6.1, CONDITIONAL; C_V ≈ 0.74 empirical). (ii) **Linnik confinement** (one sufficient
    route): a common set of primes q ≤ (log X)^{2+δ}, quadratic residues modulo every exceptional prime, generating
    ≥ X^{1+c} integers below X²; this would give a power saving at primes (`EXSET_SIEVE_MASS.md` §4.2). Other routes
    stay formally open (signed interval information, alternative I3 presentations, bounded-shift forcing, prime-only
    positivity). Assessment: (i) and (ii) look as hard as the pointwise problem. Not available: universal arithmetic
    Janson with O(√N) error (false), marginal-only transfers (scoped blindness), constant-loss whole-shift product bounds
    (θ ≤ log 2).
    *(z51 update, `BREADTH_Z45.md` §16.)* Both statements were attacked by six lanes and a board; neither moved. New: a
    route beyond 3/4 CONDITIONAL on a new nonstandard hypothesis MF₁ — a fixed positive reciprocal-weighted QR bias of
    ES-exceptional primes on the primes in (C log p, 2C log p] — gives E_ES(X) ≪ X exp(−c log X/log log X)
    (`EXSET_CHAR_FORCING.md` Cor 5.4; MF₁ is implied by a stronger pointwise majority-reach statement observed at all 36
    sampled primes for C = 1/2); Heath-Brown lowers Linnik's requirement to (log X)^{1+δ}. Scoped barriers: sparse-plane
    sterility (no finite native ES₅/U word-class family certifies a sparse squarefree quadratic bias, `EXSET_LINNIK.md`
    Thm 2.5/Cor 2.6), an axiomatic prime-detection barrier on the 4ℤ line (`EXSET_DEPTH_BREAK.md` Thm 2.3), no
    implication from an audited named hypothesis to RLD-U (`EXSET_HIGHDIM_SIEVE.md`). Function fields: in the iterated
    large-q model, monodromy breaks depth (ρ_{n,p} ≤ exp(−0.0043n²), n ≥ 12; CFSG + Chebotarev), with no known integer
    transfer (`EXSET_FUNCTION_FIELD.md`). Evidence: the top band ℓ > √(2N) of the prime U family has zero probability close
    to exp(−mean) at fixed scale (N ≤ 10¹¹), suggesting but not proving TB_pow.
13. **Cap 0 / bounded cap pointwise** (R200 M1): a bounded cap for every prime under a standard hypothesis, or replacing
    Hypothesis W by a standard one ((J)85, (J)91). *Why:* the only pointwise positive mechanism; its last step is B2.
14. **ES ⇒ ES₅?** Is every ES prime a five-slice prime (λ(p) ≤ 3)? (56 % of solutions below 3000 lie outside the five-slice
    image; `LOWER_TAIL_FABLE.md`.) *Why:* decides whether the cleaner Legendre-form/forest picture loses anything.
    *(z52.)* The coprime-category analogue fails on composites: 3985 has coprime Type I solutions but every five-slot word
    has gcd(uv, 3985) = 5 (CERTIFIED). At primes the coprimality is automatic and the question is unchanged.
    **Shortening the relaxation (z93).** Can one prove the one-sided central lattice bound (29) at two depths `p^(1/2−δ)` for arbitrarily small fixed δ? `notes/z93/GLUE.md` §§13–17: PROVED rel. §0 inputs at asymmetric depths (32), second exponent `<1/16`; the distinct eight-shift estimate (46) would suffice for `λ(p)=o(log p log₂ p)`, not length three. PROVED (§16.1, elementary): termwise Fourier budgets below exponent `1/2−δ` cannot even suppress the mean truncated cost throughout that prefix. No barrier to cancellation between frequencies.
15. **A "prime T1"** for disproof ((J)97): a global invariant at one prime forcing all ≍ (log p)³ events into the wrong
    class — or a proof that none exists beyond squares. *Why:* the only conceivable disproof shape.
    *(z52 calibration, `ES_APPROACH_GENERATORS.md` G2–G4.)* In the pencil 4xyz − n(xy+yz+zx) = m² (m ≥ 1), the class (−q, −d)
    gives a positive-integral Brauer–Manin obstruction on a positive-density set of locally soluble n (PROVED). At
    k = 0 it ramifies on the exceptional conic for non-square n, so primes escape it. The siblings S_{n,−4} (for 2 ≤ n ≤ 10⁵
    fails only at 2, 9, 21, 165, 945, 1197) and ES over ℤ[i] with first-quadrant denominators (up to reflection, six
    Gaussian-prime failures, none for 10⁴ < N ≤ 10⁶) have failures only in low-count cells. This is consistent with
    lottery-type failures; no further invariant was found (Assessment). No prime T1 was found.
    *(z56, `Z56_PRIMET1.md`; EVIDENCE lane; internal hostile review + cross-model review; `Z56_SUMMARY.md` §5.)* A
    search with 16 initially registered invariant families and one added by amendment (local git provenance); the primary
    block was held out, but later analyses reuse data and include in-sample nuisance fits: h(−4p)
    and its 2-, 3-, 5-parts; h(p); regulator and Pell period; L(1, χ_p) beyond q ≤ 1000; least non-residue; ord_p 2, ord_p 3;
    Frobenius in x³ − x − 1 and x⁴ − x − 1; Gaussian/Eisenstein Hecke angles; the Sato–Tate angle of 11a1; p-adic depth;
    Legendre symbols beyond 1000; smoothness of p ± 1; generalised near-squares. Data: 6.7·10⁶ primes p ≡ 1 (24) in
    [10⁷, 10¹⁰] with exact R, 25 000 at 10¹²–10¹³, the hardest 0.01 % of (10⁹, 10¹⁰], the 14 zeros, HC at 10¹². Real-field
    class-number/L-value computations use GRH-conditional PARI output; the R counts are exact.
    * Most detected associations beyond the pre-registered local model track local data, the BM or genus-layer L-values
      (h(−4p): ≈ +4.7 % of E[R] per SD given exact BM, missing from the BM-only model), near-squares, or the u = 1 / B = 1
      tickets 2τ₃(p + 1). The remaining tested families show no significant *linear* association in A5/A6 after the
      stated local and L-value adjustments; a small nonlinear Hecke-angle signal is consistent with square-offset
      near-squares (augmented-null replication pending). S4b-r’s nuisance residual and tail threshold were fitted in-sample.
    * One unexplained candidate association (A9): large prime factors of p − 1, ≈ +0.6 % of E[R] per SD. Pre-specified
      two-feature confirmation on B₂₃: p_Holm = 0.01397 over 2 tests; post-hoc complete-null robustness 0.004058 over 2,
      0.03043 over 15 rerun families (not a second independent confirmation; the robust rerun excludes 337 B₂₃ rows previously used
      in S2); underpowered at 10¹²–10¹³ (p ≈ 0.87). No
      mechanism; confounding by local data at larger moduli unresolved. A small bulk association, not an observed kill.
    * Invariant-free test T2T (sensitivity analysis, not a bound): the disjoint ticket families 4Cp + 1 and p + u show no
      positive residual correlation given local data (ρ̂ = −0.005, nominal Fisher 99 % CI [−0.011, 0.001], conditional on
      fitted means and sampling assumptions); opposite-sign factors can
      mask coupling, so this excludes no common factor.
    * All Holm levels are blockwise; no study-wide alpha plan. Rare, nonlinear, density-zero or unsampled-range mechanisms
      (10¹⁰–10¹² mostly unsampled) are not excluded. Assessment: consistent with "local main term × lottery" in the
      sampled ranges; nothing about a fixed prime (B6).
16. *(Housekeeping item resolved, R290 repair:* the (★) constants (log p)²/8 and 3/(2π²)(log p)² are the all-integer and the
    prime densities of the same ordered count; see §2.2 and `reviews/frontier-review.md` task (2).)
17. **Conjecture I3** (z48/z49): every n > 2 433 600 is tuv − u − v with t, u, v ≥ 3. It is sign-free, prime-free and
    character-free; the class-free count is ≥ c log²n at every n (PROVED), and I3 is its single-class restriction.
    What is known (`I3_DEEP_ASTRA.md`, `I3_DEEP_FABLE.md`):
    * Haar survival with both endpoints ≤ H: c L²/(log L)² ≤ −log δ₃ ≤ C L⁶/log L.
    * The exceptional set is ≪ N exp(−c(log N)^{2/3}(log log N)^{−1/3}).
    * I3 holds on 2^k ± 1, 2^k ± 3, 7·2^k − 1, 5·2^k − 1 and 3·2^k + 1, by exponent coverings.
    * The zero at 1560² is explained by the local model (square depletion plus 2³·3·5·13 | m).
    *Why:* it is the minimal test problem for any single-integer tied-class method. No standard conjecture is known to
    imply it.
    *(z52.)* The certificate-restricted version I3_𝒞(p) ≥ 1 (a word with t, u, v ≥ 3 and a coordinate in 4ℤ ∪ (8ℤ − p))
    implies ES₅(p), hence ES(p) (PROVED). Its zeros at primes p ≡ 1 (4) ≤ 10⁹ are exactly 5, 13, 17, 2521, and the least
    certifying interior endpoint is u ≤ 39 throughout (CERTIFIED, `Z52_BANKED.md` §1(e), T1). It is ES-strength.
18. *(z58, `Z58_SUMMARY.md` §5; none of these is a lead.)* **Targets and named escapes from the (MS) probe.**
    * **CONV-II (hot target, statement level; CONJECTURE).** Every odd non-square n ≠ 4545 has N_II(n) ≥ 1 (§2.4).
      * Prime form: (MS-II) for p > 10¹⁷ in 𝔐.
      * It is equivalent to IHP_BM for the positive-integral Type II model at every odd n ≠ 4545 (`Z58_STRUCT2.md` §5.1).
      * *Why:* at the z58 checkpoint it was singled out as the only carried target whose statement passes F1–F4 (§4) in
        the tested ranges (statement-level, not a mechanism). z59 adds the smaller-family CONJECTURE U_II with explicit
        exceptions {105, 4545} (item 19).
      * PROVED witness constraint: for odd positive n, every positive Type II witness supplies f = 4acd − 1 with
        (n/f) = −1. Assessment / proposed strategy: seek a pointwise Type II construction using non-squareness and
        resolving the tied divisor-class event (B2). This is not a necessity theorem about how every proof of CONV-II,
        (MS-II) or ES must be organised; no such mechanism was found. Using c ≥ 2 is a strategy, not forced at 10¹⁷.
      * Sub-targets: the a = 1 line (López's "Type A"; prime zeros 193, 2521, 66529) and its union with c = 1, which has
        no prime zero ≤ 10⁸ (`Z58_CONVF.md`, CERTIFIED). Also CONV-II-15 (coprime ET form for gcd(n, 15) = 1) and eventual positivity of
        N^{(K)}. And a composite genus analysis that survives the conductor cancellation seen at 4545 = 505·3², u = 505.
    * **(MS⁺) (CONJECTURE).** R(n) ≥ 1 for non-square n > 17 401 609 in 𝔐 (§2.4).
      * A primality-blind proof would suffice, and the data (to 10¹¹, one engine) allow it.
      * Calibration (`Z58_LOGIC.md` Thm 3.1, rel. Buss): an S¹₂ proof of (MS) yields a polynomial-time
        hit-or-nontrivial-factor-pair algorithm on n > 10¹⁷ with n mod 840 ∈ 𝔐. It must find hits at those primes and
        split any composite R-zeros in that domain (not a general factoring algorithm).
    * **Remainders behind proved surrogates.**
      * E₂(p) > −M₂(p) pointwise (`Z58_TRYF2.md`). A mechanism coupling hits across C or u would count as a lead there.
      * A rigorous bound for the real layer L_r (`Z58_TRYF.md`; Shiu + Pólya–Vinogradov suggested). The non-real layer L_n
        is open.
    * **Named escapes from the z58 scoped no-gos (§3).**
      * AUTOMORPH: E1, half-integral weight (Prop C is CONDITIONAL on the unproved (H_E)); E2, coefficients outside 𝓗; E3,
        higher depth; effective signed minorants.
      * TERNARY: cusp nonvanishing on 𝔐, which for one eigenform is Goldfeld-type when the root number is +1. The
        Waldspurger screen (ψ = 1, Cor 2 with anchors) found no valid and effective single-eigensystem R-support proxy
        among 15 L-functions (EVIDENCE); it does not constrain Type II support. *(z59: superseded on 𝒞₁ by
        `Z59_WALDS.md` W1 + W4 — only Gauss-exceptional eigensystems survive; remaining escapes in item 19.)* Also E1′ (a thin-set Heegner
        hypercycle-incidence theorem) and off-𝒞₁ classes.
      * STRUCT/STRUCT2: the Brauer set of S°; fibre arithmetic (factorisation of kCn + 1, n + u); equidistribution on
        fibres.
      * MORDELL: the five non-unit Mordell classes (5-/7-adic coordinates).
      * WITNESS/LOGIC: CONJECTURE W (min(u, B, C) ≤ (log p)² for p > 8 813 281) and CONJECTURE FQ_u(A); growing polylog
        (u, B) menus.
      * FFIELD: fixed-q eventual MS_q (CONJECTURE, N₀(q) → ∞); a faithful C-parity / 𝔊* model.
      * LADDER: cap rungs k ≥ 2; covering scales p^{0.15}–p^{2/3}.
    * **Disproof side** (`Z58_DISPROOF.md`): a slowly decaying zero-law mixture, growing offsets, other polynomial families,
      or a non-local "prime T1" (cf. item 15).
19. *(z59, `Z59_SUMMARY.md` §5; none of these is a lead.)* **Sharper targets after the survivor probe.**
    * **CONJECTURE U_II / (MS-U)** (`Z59_CONV2.md`; §2.4 z59). Every odd non-square n ∉ {105, 4545} has U_II(n) ≥ 1, U_II = (c = 1) ∪
      (a = 1); equivalently some Tn + 1 has a divisor ≡ −1 (mod L_T), L_T = T (4 | T), 4T (else). CERTIFIED to 10¹⁰; at primes
      López's Conjecture 1. (MS) ⟹ (MS-U) ⟹ (MS-II). *Why:* in the certified range the screens do not need the full Type II
      family beyond U_II (only at n = 105), so a fixed-p argument for **one line** T ↦ E(Tp + 1, L_T) suffices for (MS-II); the
      a = 1 branch itself uses c ≥ 2. U_II asks for more than CONV-II; that it is harder to prove is not claimed. EVIDENCE: in the
      ≤ 10⁷ mask experiment all three non-zero T mod 4 classes are needed to recover the full-U_II zero set (T ≡ 0 is
      redundant for a = 1 rescue by Prop 3.1); finite evidence, not an eventual necessity theorem.
    * **(MS⁺) and its primality-free variants** (`Z59_MSPLUS.md`; CONJECTURE). (MS⁺) is CERTIFIED to 10¹² (one engine).
      (MS⁺₁₀₅): all classes with gcd(n, 105) = 1, threshold 29 210 401; (R⁺_y), y ≥ 47: all prime factors > y, threshold
      8 813 281; (R⁺_y) CERTIFIED to 10¹⁰, (MS⁺₁₀₅) to 3·10¹¹ (z80, `notes/z80/EXTREME.md` §§9,13). *Why:* clean screens, no Mordell input, negligible model tails (EVIDENCE, model
      only). Reusing an (MS) proof for fixed-y-rough non-squares requires every primality-dependent step to remain
      valid, and initially gives only the Mordell domain and threshold 10¹⁷; the all-class (R⁺_y) also needs removal of
      any Mordell-class dependence and coverage down to 8 813 281 (the census to 10¹⁰ does not cover a gap up to 10¹⁷); a
      proof needing y(n) → ∞ is not a proof of (R⁺₄₇). Versions allowing 3 | n keep zeros past 10¹⁰ (9 with 105 | n in [10¹⁰, 10¹¹]).
    * **Zero-law questions** (`Z59_MSPLUS.md` §3; EVIDENCE): derive the true second-order class mean (the proposed one was
      withdrawn); explain the ≈ 6× excess of 𝔐-prime zeros at 10⁶–10⁷ and the ≈ 1.4–1.5× under-prediction in later decades
      (the ≈ 1.5× fit concerns only the four large training groups; OOS g21 ≈ 3×, held-out g7 ≈ 17× off).
    * **Half-integral-weight escapes** (`Z59_WALDS.md` §7): (E-a) levels with several Gauss-exceptional φ and a validity
      identity proved from independent arithmetic or structural input, rather than assumed from the desired eventual
      positivity (none supplied; W5 is an equivalence, not an exclusion of independently proving an equivalent statement);
      (E-b)–(E-d) cosets, mixed characters and higher half-integral weights: seek residual cusp validity or a source outside the fixed holomorphic menu (`notes/z133/SIGNATURE.md` §§5–7, PROVED rel. §0; for cosets only when realized on that group, not a proof of (SWc));
      (E-e) off-𝒞₁ classes remain open; for a strategy relying on termwise recipe lattices, a fixed finite level menu
      misses primes ≡ 1 (mod 8∏ℓ), so reaching every hard prime by this mechanism needs growing/adaptive levels with some
      odd level prime ℓ, (p/ℓ) = −1 (hence ℓ ≥ n_p; B2 again). Not a necessity theorem for arbitrary signed
      multi-eigensystem proxies.
    * **ρ-residues** (`Z59_CONVO.md` §3–§4): control the residues mod ρ of the individual prime factors of (p + ρ)/4 beyond
      the quadratic colouring (ℓ/p). Witnessing ρ is ≤ 107 for p ≡ 1 (24) ≤ 10⁸ (CERTIFIED) but unbounded under Dickson.
20. *(z60, `Z60_SUMMARY.md` §5; none of these is a lead.)* **Sharper targets after the clean-statement attack.**
    * **CONJECTURE U₇ / (MS-U₇)** (`Z60_LOPEZ.md` §4.2; §2 z60). Every odd non-square n ∉ Z₇ = {105, 1465, 3865, 4545, 10305,
      12145, 39361, 67425} has some f ≡ 7 (mod 8) with (−n mod f) | f + 1. CERTIFIED to 10¹⁰ (all odd n) and on 𝔐 to 10¹² (one
      engine above 10⁶). *Why:* sign-free and branch-free (one congruence class of moduli, divisor targets of f + 1), T1
      automatic; on n ≡ 1 (4) it sits between (★) and U_II, so (MS) ⟹ (MS-U₇) ⟹ (MS-U) ⟹ (MS-II). It asks for more than U_II
      (8 zeros vs 2); that it is easier is not claimed. Constraints on the full CONJECTURE U₇ (not on (MS-U₇), which starts above
      10¹⁷): U⁽⁸⁾ ⊂ U₇ (at its in-domain U⁽⁸⁾ failures use the targets with v₂((f+1)/8) < v₂(r) < 3); the eight
      composite zeros; no p-independent branch link (Prop D); adaptive links / counting not excluded.
    * **(MS⁺₁₀₅) survives the near-square threat** (`Z60_MS105.md`, `Z60_MS105T.md`; CONJECTURE). Open: finiteness of zeros in
      any family, density-zero non-algebraic families, sporadic zeros. Missing input (Assessment): pointwise lower bounds for
      divisors of n + k or 4Cn + 1 in progressions whose modulus grows with the shift; a proof must use C odd somewhere (the
      certified in-𝔐 R₈ zeros near 10¹⁰ are coprime to 105 and above 29 210 401, hence in the domain). Depth-bounded strengthenings of non-squareness only fix where the witness search starts.
    * **Automorphic** (`Z60_SIGNED.md` §§5, 7): an independent validity mechanism for sums of Gauss-exceptional Shimura
      components (structural weighted certificate; termwise lattice / coset recipes excluded on 𝒞₁, cosets CONDITIONAL);
      pointwise non-degeneracy S(p) ∉ W (z133 `SIGNATURE.md` §2 on squarefree units, with Λ the full span of the
      exceptional lines **and W = 0**, this is (𝒟_N): for every prime p ∈ 𝒞₁ above the threshold there exists an exceptional
      G_φ, possibly depending on p, with L(½, G_φ ⊗ χ_p) ≠ 0; in general a linear condition on signed square roots of central
      values); whether a surviving half-integral cusp sum can be positive at all large 𝔐-primes, and a prime-only or sufficiently high-multiplicity decoder (`notes/z133/SIGNATURE.md` §§3–7) (z117 `notes/z117/CAT4.md` §7 closes `e = (E_ψ(1))_ψ ≠ 0` on a further reduced progression inside `1 mod M`, `840 | M`; §13 shows under signed T1 no fixed finite real-valued sum of genuine positive integral-weight holomorphic `Γ₁(N)` coefficient sequences is positive at every sufficiently large `p ≡ 1 (840)`); objects where (Dom)
      fails; surviving **cusp** components (incl. non-quadratic) open; in fixed holomorphic signed-T1 menus, members with nonzero Eisenstein vector fail together on common hard primes (z133 `SIGNATURE.md` §§5–7); varying / adaptive levels (open; the q ≥ n_p requirement is only for the termwise
      recipe-lattice / off-𝒞₁ strategy, not a necessity theorem for arbitrary signed or multi-eigensystem proxies). The "≥ 5 independent rational lines" CKRS summability
      argument is heuristic.
    * **Encodings from RAYCLASS / DYNAMICS / TRACE** (none supplies positivity): (E1) a non-CFT relation linking individual
      prime factors of 1 + r√(−t₀p) across levels C (shared primes q | C − C′), twist averaging via the Prop 5.2 box identity,
      cross-field characters as sieve input (z60 Prop 4.1's mod-17 identification now proved up to inversion and `χ_{−4}`, `notes/z81/S_U7_FORCE.md` §4); target-specific
      cancellation on the QNR half-orbit (n ≡ 1 (4)) and orbit holes;
      single-N trace bounds (odd k) sharper than Deligne with slack ≪ (ε∞/2)·ES at Mordell-hard primes. **Prove `Z60_TRACE.md`
      Lemma 3** (local f-sum / embedding identity; CERTIFIED on 21 044 cases) to make the Γ(4C) trace identity a theorem.
    * **López union, P* form** (`Z60_LOPEZT.md` §3.4): at an S₈-zero prime inside a theorem's range, S₄/P* witnesses
      must use g ≡ 3 (8) or a non-liftable U5 divisor (an eventual claim may exclude these finite failures by its threshold); least
      witness g* ≥ (1/5 − o(1)) log p infinitely often (PROVED), ≤ 10487 for p ≡ 1 (24) < 10⁸ (CERTIFIED).

**z61 (board `~/.pi/boards/20261107-es-newmech/memo.md` + three bounded follow-ups; internal, unrefereed).**
* A two-seat cross-lab board (Fable, Astra) asked for a genuinely new single-prime forcing mechanism. Both seats
  concluded independently that none of their 11 items justifies a campaign lane (Assessment). Killed items and exact
  kill certificates are in the memo.
* **Divisor-residue pigeonhole (`Z61_PIGEON.md`; PROVED + CERTIFIED; non-author audit of board finalist F1).** For
  M_ρ = (p+ρ)/4, ρ ≡ 3 (4), let S be the distinct unit-divisor residues of M_ρ mod ρ. If |S| > φ(ρ)/2 there is a Type II
  witness; at prime p the exact criterion is S ∩ (−S) ≠ ∅ (a repackaging of the prior ρ-ratio criterion). Burgess +
  Linnik (L = 5) give, for large primes p ≡ 1 (4), a prime level ρ_L ≡ −p (mod 4n_p), ρ_L ≤ p^{5/(4√e)+ε}, whose divisor
  set contains a quadratic non-residue; this does **not** force a collision. Census: 18 217/18 507 (98.43 %) of least
  witnesses at p ≡ 1 (24), p ≤ 2·10⁶ satisfy the pigeonhole condition, but 0/9 of the hard ones (least ρ ≥ 50); 17 primes
  have no pigeonhole level at all (e.g. 67369, 87481). Assessment: a criterion and census, not a forcing mechanism.
* **Valuation-transport ("factor-or-hit") for U₇ (`Z61_TRANSPORT.md`, Astra; `Z61_TRANSPORTO.md`, Opus; pre-registered
  kill tests).** Both explicit rules are DEAD by their pre-registered kills (conservation/termination or illegal endpoint
  failures at small primes; CERTIFIED). The underlying idea (board astra-1) is DORMANT: all its content sits in a
  locality clause ("non-hit column ⇒ explicit successor of smaller potential, or a proper factor"), which nobody could
  state (Z61_TRANSPORTO Prop 3, PROVED with stated scope). Reopen only with such a local step lemma.

**z62 (new proof paradigms at one prime; brief `z52bbriefs/z62_lanes.md`; all four memos ACCEPT-WITH-FIXES in Astra
cross-review, fixes applied, not re-reviewed; internal, unrefereed).**
* **Structure vs randomness (`Z62_INVERSE.md`, Opus; `Z62_INVERSEF.md`, Fable).** INVERSEF PROVES an exact
  "arrangement" form of R(p) = 0 (for p ≡ 1 (4): every prime factor q of 4Cp + 1 has (q/p) = χ_C(q) for an odd character
  χ_C mod 4C, and R(p) = 0 iff for every C no sub-multiset of prime factors multiplies to −1 mod 4C; consequences p ≡ 1 (8),
  4p + 1 composed of primes ≡ 1 (4)). This is a sharp restatement, not a forcing step. The second step ("structure ⟹
  another explicit solution") fails: identity-class coverage reproduces Mordell's 𝔐 at modulus 840 and leaves growing
  uncovered sub-classes under refinement (CERTIFIED to the stated moduli). INVERSE's pre-registered kill fired: in the
  tested slice summaries (u, C ≤ 256, n ≤ 10⁸) the (★)-zero primes show no failure structure beyond selection
  (EVIDENCE, low power). Assessment: no inverse theorem is in sight; zeros look like random failures, not structured ones.
* **Parity / index / Zagier-type arguments (`Z62_PARITY.md`, Opus; `Z62_PARITYF.md`, Fable).** PROVED (Lemma P0):
  any involution/handshake/Morse/Stokes/Lefschetz-type existence argument is equivalent to a weight on certificates with
  a computable non-zero total; uniform non-vanishing on (★)-support is refuted by the 14 zeros. ES solution sets carry
  free involutions, so any parity proof needs a larger set; the natural universal sets have non-uniform parity. No
  Zagier-type proof found; the scoped candidates are narrowed. Not a proof that parity arguments are impossible.

**z63 (precedent hunt + board item astra-2; both ACCEPT-WITH-FIXES in Astra cross-review, fixes applied; internal).**
* **Precedent hunt (`Z63_PRECEDENT.md`; literature, sources verified).** Literal precedents for pointwise existence at
  polylog/bounded expected count without an identity exist in a few classes: sieve lower bounds for escape events
  (Iwaniec's Jacobsthal bound), size/valuation squeezes (AKS Lemma 4.3), and RH-strength sums at one fixed modulus made
  unconditional by Weil in 𝔽_q[t] (Shoup, Shparlinski, Bhowmick–Lê). None transfers to B2: each fails a named screen
  (fixed sifting classes / T1-blind local data; input-blind squeezes fail at squares; the function-field analogue
  of (MS) has no q-independent threshold). **Gap (Assessment, search-limited):** no reviewed result proves a pointwise
  *hit* of a target whose per-trial density decays like a power, with a modulus that moves with the trial, at polylog
  expected count, while the statement is false on an explicit infinite set (odd squares). Such a theorem for ES would
  be of a kind not found in the reviewed literature.
* **Euclidean-path index (`Z63_EUCLID.md`; board astra-2).** PROVED: Euclidean/HJ paths of n are loops in the level-n
  presentation complex of Γ₀(n), with index χ_n(γ_A) = (A/n), and χ_n ≠ 0 iff n is a non-square (T1 built in); Hecke
  eigenrelation; a fake-cocycle criterion. CERTIFIED: generic length-3 loops are F₂-independent modulo the known part at
  all 267 primes p ≡ 1 (24) ≤ 2·10⁴ (no structured relations; consistent with a random model). Target: CONJECTURE (S)
  (HJ_DEEP): every non-square n ≡ 1 (4) with L₃(n) ≠ ∅ has a length-3 word A with (A/n) = −1; no known counterexample
  < 10⁹; (S)(p) ⟹ ES(p). Missing lemma: a p-uniform relation in H₁(Γ₀(p); F₂) linking generic length-3 loops to classes
  of computable χ. Narrowed, no lead.

**z64 (conjecture (S), equivalent statements in other fields, unprovability; reviews first by a separate Opus instance
(OpenAI quota exhausted), then retro cross-model reviews by Astra; all ACCEPT-WITH-FIXES, fixes applied; internal).**
* **Unprovability (`Z64_UNPROV.md`; strengthened, logic; Astra retro review ACCEPT-WITH-FIXES, fixes applied).** PROVED (relative to Berarducci–Otero, JSL 61 (1996), and
  Elsholtz–Tao Prop 1.6): for every primitive residue class r mod q that is a unit square mod q, *normal open induction*
  (even with gcds, irreducible divisors, and all true universal ring sentences about ℤ) does not prove "ES holds at every
  prime ≡ r (mod q)". With Mordell's identities this decides open-induction provability class by class mod 840: IOpen
  proves ES on every class outside 𝔐, and on no class in 𝔐 (also IOpen ⊬ (MS)). The model's counterexamples are
  non-standard primes whose profinite residue is a square-mimicking unit (T1 imported into the model). Reading: any proof of
  ES at primes of a unit-square class must use *some* principle false in these models (not a specified one; candidates
  e.g. Bezout-level divisor arithmetic, counting, reciprocity for non-standard moduli). PA/ZFC independence of ES (a Π⁰₁
  sentence) is not a realistic target: it would contain a proof of ES and Con(T); one-sided T ⊬ ES only of Con(T)
  (Assessment).
* **Conjecture (S) (`Z64_SDEEP.md`, Opus; `Z64_SDEEPF.md`, Fable; Astra retro reviews of both ACCEPT-WITH-FIXES, fixes
  applied).** No proof. SDEEP: adversarial census of 19 179
  inputs up to 9·10¹³ (many composites, near-squares, n ≡ 1 mod lcm(1..23)) — 0 failures (CERTIFIED); non-abelian
  parity laws tested and dead by pre-registered kills. SDEEPF (rediscovering DEDEKIND_ES Thm 4.5 in a compact form:
  (A/n) = −1 ⟺ 8 | (n+t)(n+u+v)): explicit words prove (S) for n ≡ 5 (8), n ≡ 2 (3), n ≡ 3 (9); a Mordell-type
  covering proves (S) for all non-square n ≡ 1 (4) outside 28 classes mod 840 (the 24 classes containing odd squares,
  which no finite covering can remove, plus four with n ≡ 6 (7) — *(z75, `notes/z75/CONJS_GEN.md` Thm 2, Opus-reviewed:
  the last four classes are now closed by `((n+15)/56, 8, 7)`, leaving exactly the 24 odd-square classes)*); exceptional set ≪_B x(log x)^{−B} (given a standard
  sieve bound; source and conditions checked in the Astra retro review). (S) remains the cleanest open target: sign-only, no known exception.
* **Equivalent statements in other fields (`Z64_EQUIV.md`; Astra retro review ACCEPT-WITH-FIXES, fixes applied).** Ten proved equivalences across fields (numerical
  semigroups, stacky curves, Riemann surfaces/orbifold automorphisms, singularities, pretzel links/Seifert manifolds, lens
  spaces and definite fillings, Lorenzini's critical groups, SL₂/Farey), each screened; their native existence tools do
  not apply at a single prime. One new precedent class missed by Z63: prime-degree Hurwitz realisability (Edmonds–Kulkarni–
  Stong 1984; claimed by Song–Wen–Zhang arXiv:2609.20572, unrefereed) — a prime/composite shape analogous to that of
  ES's restricted predicates (ES itself has no square obstruction), proved by
  construction in characteristic p and lifting; does not transfer (Lemma H, CONDITIONAL on that claim).

**z65 (char-p construction + lifting; logical strength; internal, unrefereed).**
* **Lifting (`Z65_LIFT.md`; Opus-reviewed ACCEPT; Astra retro review ACCEPT-WITH-FIXES; fixes applied).** PROVED (Thm G): for a prime
  p ≥ 5, p ≡ 1 (4), an "ES curve" at p (Z64_EQUIV Lemma A: a group action with |G|(p − 4) = p(2g − 2)) has potentially good
  reduction at p only if p ≡ 2 (mod 3), with Mordell's signature; so every ES curve at every p ≡ 1 (12) — all of 𝔐 —
  has bad reduction at p, and "build in characteristic p and lift" (Oort-type) yields exactly Mordell's p ≡ 2 (3)
  identity. The bad-reduction branch (Song–Wen–Zhang's actual engine for prime-degree Hurwitz) is order-transparent
  (Prop O, from Raynaud–Wewers): lifting a supplied char-p datum only realises the signature it carries (type I) — a
  preservation theorem, not a no-go for constructing new data. Verdict: good-reduction lifting DEAD at p ≡ 1 (12);
  fixed-datum bad-reduction lifting adds nothing; datum construction unresolved (e.g. H★ = a Hurwitz-type realisation
  problem with data fixed by p that fails at squares).
* **Logical strength (`Z65_LOGIC2.md`; Opus internal hostile review; Astra retro review ACCEPT-WITH-FIXES, fixes applied).** Extends
  Z64_UNPROV: normal open induction + gcd + irreducible divisors + all true universal ring sentences + T1 itself + "every
  prime ≡ 1 (4) is a sum of two squares" still does not prove ES (or (★)) at primes of any unit-square class (Thms P, T).
  Exact dichotomy (Thm D): for some standard numeral N₀, NOI proves ES at the primes n ≥ N₀ of a class ⟺ the same
  for IOpen ⟺ the class's unit profiles are covered by finitely many Elsholtz–Tao Prop 1.9 family classes (coverage,
  not equality) ⟺ its profinite closure misses the set U of uncovered unit profiles (prime tail only, not the whole
  class). CONJECTURE (EVIDENCE from a covering tree to 3·10¹³): U also contains non-squares, e.g. {n ≡ 1 (840),
  (n/11) = −1}. The present model construction cannot satisfy Bezout, prime-Bezout or reciprocity at square-mimicking
  primes; a natural true principle that kills every arc counter-model is the non-residue certificate NR. *(z74: NR excludes every arc countermodel but does not exclude all descent countermodels. Universal NR holds in the joint PID countermodel, where every NR modulus at the marked P is nonstandard (`LOGIC_JOINT_NR_TS.md`); in a separate Bézout model it holds with standard prime moduli (`LOGIC_UNIVERSAL_NR_AUDIT.md`).)* IE₁, IΔ₀,
  IΔ₀ + exp remain OPEN.

**z66 (uncovered set U, the next logical rung, Hurwitz-type lemma H★; all four ACCEPT-WITH-FIXES in Astra cross-review,
fixes applied; internal, unrefereed).**
* **U ⊋ squares (`Z66_UCOVER.md`; strengthened).** PROVED (Thm T, relative to Elsholtz–Tao §3 counting): for every large
  prime ℓ, the non-square ℓ-profiles covered by some ET family class have Haar measure ≤ ℓ^{−2/5+o(1)}, so almost all
  non-square profiles lie in U. By Z65_LOGIC2 Thm D: for large ℓ all but O(ℓ^{3/5+o(1)}) of the non-square classes
  {n ≡ 1 (840), n ≡ g (mod ℓ)} are not finite unions of family classes and NOI does not prove ES at their large primes
  ("Mordell–Schinzel beyond squares"; ℓ₀ effective, not computed). (S)-version PROVED (computer-assisted, interval
  arithmetic): e.g. {n ≡ 1 (840), n ≡ 2 or 6 (mod 11)} is not finitely coverable by (S) good words. CERTIFIED small-ℓ
  data; the class {n ≡ 1 (840), (n/11) = −1} meeting U remains a CONJECTURE.
* **Next logical rung (`Z66_IE1.md`; narrowed).** The odd-square landing (arc) method behind Z64_UNPROV/Z65_LOGIC2 is
  characterised exactly and is dead from IOpen + Lagrange upward (IΔ₀ + Count₂(Δ₀), IΔ₀ + Ω₁, IΔ₀ + exp); IE₁ has no
  global landing; PROVED IOpenLin + Bezout ⊬ (MS). Provability of ES in IE₁ / IΔ₀ / IΔ₀ + exp remains OPEN.
* **Hurwitz-type lemma H★ (`Z66_HSTAR.md`, `Z66_HSTARF.md`; narrowed).** H★ made precise (realisation schemes);
  centraliser obstruction, polynomial-extraction lemma, transparency results, exhaustive small-degree census — no
  engine found. HSTARF: a realisation problem (abelian triangle covers pulled back along the p-th power map) equivalent
  to the full Type II family, with the square obstruction built in; no proof of solvability at large primes.

**z67 (making Z66_UCOVER explicit; the K11 class; both ACCEPT-WITH-FIXES in Astra cross-review, fixes applied;
internal, unrefereed).**
* **Explicit ℓ₀ and (S) for all ℓ ≥ 11 (`Z67_ELL0.md`; strengthened + narrowed).** PROVED (computer-assisted, global
  mass certificate, outward-rounded): for **every prime ℓ ≥ 11** the (S) good-word caught mass is < 1/2 (all 9566
  primes 101 < ℓ < 10⁵ pass, worst 0.4932 at ℓ = 379), so some non-residue ℓ-profile is in U_S; ℓ = 3, 5, 7 fail
  (UCOVER Thm S(c)). PROVED (Thm T-expl, relative to Elsholtz–Tao §3 with Lemma 2.8 re-derived; computer-assisted
  interval arithmetic): for every prime ℓ ≥ e^{2950} (< 10^{1282}) the ET-caught non-residue mass is ≤ 0.0408, i.e.
  ≥ 91.8 % of non-residue ℓ-profiles lie in U. PROVED (Lemma D): the I-1 (A) events need only k₂ = 1. PROVED (Prop R):
  the a′ = 1 I-1 events at level k are in bijection with the (★)/(MS) solutions counted by R(ℓ^{2k−1}). OPEN: the ET
  version (T-all) for 17 ≤ ℓ < e^{2950}; binding term I-1 at level k ≈ 29; R-bounds at odd powers, *together with*
  bounds for the a′ > 1 analogues, would be one sufficient route; the counting bounds tested do not close it
  (divisor-free box counting ≈ n^{2/3}, Assessment). EVIDENCE: below 10⁵ only ℓ = 3, 5, 7, 11, 13 have every
  non-residue caught at level 1; all 72 primes 17 ≤ ℓ < 400 keep survivors through level 2, the 10 primes
  59 ≤ ℓ ≤ 101 through level 3 (finite-depth survival only, not membership in U).
* **The class K = {n ≡ 1 (840), (n/11) = −1} (`Z67_K11.md`; narrowed, K̄ ∩ U ≠ ∅ still OPEN).** PROVED: (R) K̄ ∩ U ≠ ∅
  ⟺ for every P the P-smooth family classes miss part of the P-box of K̄ (finite covering of K's unit profiles ⟺ one
  P fails); (N) U is Haar-null in Ẑ^× (II-2 classes −1 mod primes f ≡ 3 (4) + Borel–Cantelli; no conflict with
  UCOVER/ELL0, whose masses live on null slices); (M, M′) event equations with explicit finite search bounds for all
  seven ET families on profiles that are 1 off a finite prime set, including the mixed I-2, I-3, II-3 cases. The raw
  free-slice class-measure series diverges (defeats only the unconditioned union bound). CERTIFIED: all 21 tested nonempty
  rational K-slices "π_p = q for p ≥ 11" with q a non-residue {2,3,5,7}-unit are covered (q = 2: one I-3 class 6481 mod
  8360); at T = {2,…,13} q = 4, 9, 2, 3, −1 covered, q = 1 survives the tested level; free 13-smooth shadow:
  1 316 612 / 1 556 755 200 residues mod 3.1·10¹² uncovered by classes with modulus dividing Q (not a proof that
  X₁₃ ≠ ∅). KILLED (Astra cross-review): the candidate π° = (2 at 11, 2 at 13, 1 elsewhere) is caught by the II-3
  class −20447 mod 12670944 = 2⁵·3·11·13²·71 (also by an I-2 class), beyond all first-version search bounds.
  CONJECTURE (EVIDENCE only): only "1 elsewhere" rational slices can carry points of K̄ ∩ U.

**z68 (aimed at the open targets: (S) via p-adaptive words, U₇ tryhard twins, board finalist fable-3; all Astra
cross-reviewed (SIGN ACCEPT, others ACCEPT-WITH-FIXES; delta reviews for the second rounds), fixes applied; internal,
unrefereed). No new mechanism; no HOT LEAD.**
* **(S) via long words (`Z68_SIGN.md`; narrowed).** PROVED: cut identity n = bXY − XY′ − X′Y for every HJ word and a
  sign-corrected contraction to length 3 (χ_n(A₃) = χ_n(A)·χ_n(X′Y′) when gcd(XX′YY′, n) = 1, automatic at primes);
  its domain is exactly the refinements of length-3 words, and no word with letters ≤ M′ and length > M′/2 + 2 is in it
  (so Zaremba/ZQ_M-type bounded-digit words cannot be contracted directly). PROVED (computer-assisted, relative to
  UCOVER Thm S(a)): no finite-family congruence selector from length 4 or 5 to length 3 at any prime 11 ≤ ℓ ≤ 101.
  Prop 8: through the contraction, (S)(p) reduces only to a positively weighted re-indexing of itself. Sign-labelled move graph (forward +
  inverse rescalings): PROVED χ(end) = χ(start)·∏χ(kᵢ); all pre-registered descent rules miss the 99 % threshold at
  primes p ≡ 1 (8) ≤ 10⁵ (best 89.8 %; none at 21841). EVIDENCE: χ-fractions of L₃ and L₄ correlate (ρ = +0.65, cause
  open). Not excluded: unbounded output menus, terminating sideways/climbing descents, weighted first-hitting operators.
* **U₇ tryhard (`Z68_U7O.md`, `Z68_U7F.md`; narrowed).** PROVED (standard Brun sieve, low novelty, weaker saving than
  Vaughan's for ES): #{p ≤ N : ¬U₇(p)} ≪_A N(log N)^{−A}; it is F2-blind (the same proof gives U⁽⁸⁾, false at 45 primes),
  so it does not lead to all primes. PROVED: polynomial word families collapse to congruence families (word form of
  Z58_MORDELL Prop C1); norm chain of a counterexample (p+1, p+2, p+4 forced to be norms from ℚ(i), ℚ(√−2)).
  EVIDENCE: every prime p ≡ 1 (8) ≤ 4·10⁹ has a U₇ word with least letter ≤ 26 (max at 3 613 009); CONDITIONAL on
  Dickson (Prop K / Cor K′): no cascade with bounded letters (fixed C) closes, so that closure is a finite-range
  artefact. CERTIFIED to 10⁹ (independently recounted): no prime U₇-zero; 231 primes have no prime witness f (e.g.
  2521, whose only witness is f = 87 = 3·29); every prime has a witness with ω(f) ≤ 2; each of the four 2-adic pair
  types is the only one at some prime. CONJECTURES (primes only): B (ω(f) ≤ 2 witness; false for composites, 196065),
  C (six-cofactor clause `c ∈ {1,3,5,7,9,25}` remains open; **(z81, `notes/z81/S_U7_FORCE.md` §1, CERTIFIED):** the three-cofactor clause `c ∈ {1,3,5}` fails at **five** primes through `111·10⁹` — `3361, 21841, 76441, 2,238,327,841, 4,367,159,449` — refuting the three-exception clause, while B, U₇ and six-cofactor C are CERTIFIED to `111·10⁹` on primes `p ≡ 1 (8)`). Every attempted rule was a bounded-letter family,
  a whole-class rule on representation data (dies at squares), or needed pointwise control of residues of large prime
  factors of p + r — the B2 atom. Rules using divisors of nonlinear expressions (a² + b² coordinates, Pell data) are not
  excluded.
* **Two-prime covering, board fable-3 checkpoint (`Z68_PC2.md`; gate delivered, outcome negative).** PROVED: every ET
  family class catching a profile 1 off a finite S reduces to one equation Q(α, β): 4XYZW = αX + βY + Z in two shapes
  (CERTIFIED against literal brute force; recovers −1215 mod 21736 and −20447 mod 12670944). PROVED (Lemma Q, uniform):
  Q(α, β) ≤ (αβ)^{2/5+o(1)}, so events of S-level N carry mass ≤ N^{−1/5+o(1)}; exact two-prime law s = s₁s₂ − Γ with
  0 ≤ Γ ≤ 4(ℓ₁ℓ₂)^{−1/5+o(1)} for the pure menus: **no fixed-factor gain over independence** (the board's 0.16–0.44 ratios
  are small-prime effects); U contains profiles with ≥ y^{1/5−o(1)} non-residue components among primes ≤ y. PROVED
  rel. Lean-checked Dirichlet GRH (z84 `LIT_SCOUT` §2): the quadratic zeta input in the z68 bridge factors over ℚ.
  The stronger z76 bridge (`notes/z76/ALPO_TRANSFER.md` §6) uses unconditional profile transfer up to F(y) ≤ p^{2−δ}:
  for fixed 0<η<1/2, **PC(F,η) and log F(y) ≤ c_η√y eventually** together imply ES at every sufficiently large prime.
  **PC(F,η) REFUTED for all F,η** (z111, `notes/z111/BLIND.md` §1, PROVED rel. ET and Mertens): one uncovered profile can be a nonresidue at every sufficiently large prime. Even restricting to prime-induced profiles fails for each fixed y large and finite F(y), by CRT and Dirichlet with p unrestricted. The implications are vacuous; the height-locked question `y=(log p)^A`, A>1, is untouched.

**z69 (hard-prime mining, nonlinear U₇ rules, Fable 5.2 ideation informed + independent, twist follow-up; all Astra
cross-reviewed (IDEAB REJECT-as-written → fixed; others ACCEPT-WITH-FIXES), fixes applied; internal, unrefereed). No
mechanism; no HOT LEAD.**
* **Hard-prime mining (`Z69_MINE.md`; null, narrowed).** CERTIFIED: U₇ witness count W(p) ≥ 1 for all primes p ≡ 1 (8)
  ≤ 10⁸, minimum W(2521) = 1 (only witness f = 87), mean ≈ 0.179 log²p. PROVED (elementary): a witness never divides
  the Gaussian/norm-form coordinates, any CF norm Q_i of √p, or the Pell T, U, T ± 1. EVIDENCE (sampler-specific
  non-rejection): no relation between p's Gaussian / norm-form / Pell / CF / class-number / n_p data and its witnesses
  beyond the local event; round 2 (pre-registered, held-out H half + disjoint band at 5·10⁹): the Q-set letter excess
  is a decoy size-drift artefact (exact decoys: nothing); witness-blind generators fail K4 (best union 68.5 % of the
  band; 2/3 of its letters lie in the Prop-K bounded-shift menu); the surviving z-relation is the n_p profile. Open:
  small letters vs the Q-set, Pell residues mod candidate letters, class-group structure, adaptive generators.
* **Nonlinear-data U₇ rules (`Z69_NL7.md`; narrowed).** CONDITIONAL on Schinzel H: on positive definite quadratic curves
  p = P(t) with (LC) (Gaussian, Pell, CF, ℚ(√p)-norm data polynomial on p = t² + 1; ℚ(√−2) data on t² + 2d₀²) every
  finite polynomial divisor rule (letter: Thm NL; witness f: Thm NL-W) fails infinitely often; joint ℚ(i), ℚ(√−2),
  ℚ(√2) letter rules fail on the norm quartic t⁴ + 2t² − 4t + 2 (Thm NL-J). PROVED: Lemma 4 (fixed-letter collapse via
  transfer to odd squares). Prop SG (U₇ for n = 16s⁴ + 1, s ≡ ±18 (126)) is an ET Type II instance inside U⁽⁸⁾ — no novelty.
* **Ideation, Fable 5.2 (`Z69_IDEAA.md`, `Z69_IDEAB.md`; null).** Informed (21 ideas): each tested idea collapsed to B2 or
  to repo content; by-products: α-class search-cost census to 10¹⁰ (max K = 5777; one engine, recomputed to 10⁸),
  Type I/II-α failures positively dependent at depths 21–3152 (no same-cap inversion rescue), Lemma T (CM reciprocity
  forces only the trivial hit). Independent (24 unprimed ideas, Phase 1 ≈ 57 min, below brief): after cross-review 4
  narrow NEW-TWISTs (I9, I17, I23, I24), ~11 TRIED-OPEN, rest TRIED-DEAD in scope — not "saturation"; Type I zeros
  {105, 2961, 3705} extended to 8·10⁶; finite certificates that any ET cover of K₂, K₆ (n ≡ 1 (840), n ≡ 2, 6 (11)) needs
  modulus > 10⁴.
* **Twist follow-up (`Z69_TWIST.md`; narrowed).** PROVED: Lemma V (the slice e = p + 2: for odd M, M⁴ has no divisor
  ≡ −M² (mod 2M + 1)); Lemma T10 (d-substitution with p | 4a²d + 1 sterile); fixed-gap Vieta-descent sterility theorems
  for Type I; in every (★) solution at p ≡ 1 (4) t = ab is even, so the I24 cross-d transport has coverage 0. Refuted in
  the specified models: #11 slice, I10 substitution, I23 lift (p = 13). I17: good-form class sets G(p) ⊂ Cl(−4dp) have
  translation structure beyond a norm-matched null (Z up to +5.8), mostly explained by two PROVED symmetries (divisor-
  lattice translation; complement swap when 4ad | p − 1) that only move existing good classes (hold also where G = ∅);
  residual excess (d = 3, Z = +3.6) unexplained. I12, I9: bounded nulls; I6 untested.

**z70 (z69 leftovers; both ACCEPT-WITH-FIXES in Astra cross-review, fixes applied; internal, unrefereed). No mechanism;
no HOT LEAD.**
* **I17 residual + class groups (`Z70_CLASS.md`; narrowed descriptively, not closed).** PROVED (prime case): good classes
  G_d(n) = T_d + X_d(n) with X_d the classes of "e-ideals" (𝔄·𝔡·𝔈 = (2ad + √−dn)); the composite-n dictionary needs extra
  hypotheses (cross-review counterexample). The I17 residual beyond the two z69 symmetries is real (d = 1; d = 3 at larger n)
  but, on the tested windows, no positive excess remains once all divisor-lattice relations (Lemmas Φ, DL′) and ideal
  identities are kept (negative departures unresolved; nulls are model contrasts). Class orders of U₇ / (★) witness ideals:
  no signal against same-genus decoys beyond a genus effect. Open (cross-review list): genus/ambiguous seeding of G (a
  *generative* map), Rédei 4-rank structure, small-split-prime composition orbits from principal seeds, fixed-n solution-graph moves.
* **Ideation leftovers (`Z70_LOOSE.md`; null).** PROVED: explicit S-transformation for the d = 1, 3 fibre series Φ_d
  (Theorem F; d = 3 multiprecision only via the cross-review's 35-digit grid); the level sum G = Σ R(n)qⁿ has leading
  singular coefficients 1[c odd]μ(c)/c² at a₀/c (Lemma K), hence no finite-index law with cocycles o(y⁻¹log²(1/y)) at
  rationals (Theorem LS): G is not modular nor the holomorphic part of a harmonic Maass form with cuspidal shadow; mock
  status of the d-fibres undecided. I5: tested fixed-p involution candidates fail on T₇₃/T₄₀₉; Lemma P5 (odd parity of T_p
  lives in the divisor words of p + 1). IDEAA #10: four nonlinear d-selection rules dead (exact counterexamples, e.g.
  p = 102 001, 409). Pell-letter residues and I9: no signal against exact / matched controls (bounded nulls).
* **Generative class maps (`Z70_GEN.md`; narrowed — final lane of the z68–z70 arc).** Question: a rule computable from p
  alone (principal / ambiguous / genus classes, small split primes) that outputs a good class of G_d(p) at every prime.
  PROVED scoped exclusions: GW (seeds in the kernel of the genus character χ_p are blind at every n — the T1 wall in
  class-group form), AMB (ambiguous seeds), REP (the representation fibre a_c); PROVED constraints (not exclusions): ORD,
  WORD. EVIDENCE: tested seed families hit G only at the rate fixed by their minimal norms. *(z75, `notes/z75/CONJS_GEN.md`
  §2, Opus-reviewed: all three frozen `data/z70/xreview/REVIEW_GEN.md` candidates — mixed non-residue words, odd-part anchor
  halving, and representation-neighbour seeds — were executed and closed as non-universal; mixed's 208 vs 152.75 fresh-window
  excess is explained by Prop 3's explicit c = 1 form certificate `|β| = α − 1, α ≡ −1 mod 4d`.)*

**z72 update (Astra deep-agent team, internal; Opus cross-review ACCEPT-WITH-FIXES, `data/z74/xreview/REVIEW_Z72PHASE_OPUS.md`).** `Z72_PAIR_PHASE.md` proves a sharp two-factor sufficient condition at a prime shift. At `p=1201` *no* prime shift admits support ≤2; the composite shift 39 does. With shifts not restricted to primes the support-≤2 Type II property holds on a relative-density-one set of primes `1 mod 4` (elementary: shifts 3 and 2r+1) and in an exact sieve to 500,000,000 (two independent engines, the second `scripts/z74_xrev_z72phase_bypsieve.py`); **no all-prime implication**. `PHASE43_DENOMINATORS.md` gives identical phase costs and opposite fixed-denominator outcomes at two Mordell-hard primes. `EXTREMAL_ES.md` determines the closest nonexact three-term approximation for primes `1 mod 24` and shows monotone denominator-preserving repair fails at 73. `data/z72/mixproof.md` constructs progressions where a frozen class-group menu succeeds at `d=1`, and others where every word misses a nonempty `d=2` fibre. None proves ES.

**z73 update (Astra deep-agent team; internal proofs and independent hostile checks, not refereed; Opus cross-reviews ACCEPT or ACCEPT-WITH-FIXES, `data/z74/xreview/`: `REVIEW_Z73BASE_OPUS.md`, `REVIEW_PIDEXT_OPUS.md`, `REVIEW_COLLECT_OPUS.md`, `REVIEW_NRMODELS_OPUS.md`, `REVIEW_Z72PHASE_OPUS.md`).** ES in ordinary arithmetic is still open. The formerly open **weak-theory** combination IOpen + Bézout does **not** prove ES: `Z73_OPEN_BEZOUT.md` and `LOGIC_BEZOUT.md` construct a nonstandard countermodel. Stronger, per fixed class: for each primitive unit-square residue class there is an **external principal ideal domain** satisfying open induction with a counterexample prime in that class (`Z73_PID_SQUARE.md`, `LOGIC_ROW_APPROXIMATION.md`, `LOGIC_PID_AUDIT.md`); Smith's existing PID construction alone does not give ES failure. `LOGIC_PID_INTERVAL_AUDIT.md` and `LOGIC_PID_DIRICHLET_AUDIT.md` check the simultaneous strengthening: one such PID has ES-failing primes in every interval (a,a+b) with a≥1 and b nonstandard in each prescribed standard unit-square class, while satisfying Bertrand and Dirichlet's progression statement even for internal, nonstandard moduli (the new Dirichlet primes need not fail ES); NR fails at the marked primes (`LOGIC_PID_DIRICHLET_AUDIT.md`). In polynomial/row towers over ℚ[P] with coprime row stages and the pullback condition (*) on R ∩ ℚ[P] (`Z73_ES_ROW_DESCENT.md` §§1–2), positive ES triples descend to ℚ[P], so ES(P) holds iff the unit profile of P lies in an ET Prop 1.9 family class. Every unit profile is realizable with Bézout and internal Dirichlet, so Z65 Thm D's prime-tail dichotomy is the same for IOpen and IOpen + Bézout + Dirichlet (`Z73_ES_ROW_DESCENT.md`). The marked-section route of `LOGIC_MARKED_SECTIONS.md` needs the exact-zero condition (E), which cannot be dropped. One separate model has IOpen + Bézout + PD + TS + full collection, with cofinal ES-failing primes 1+h² (`LOGIC_BEZOUT_NORM_COLLECTION.md`); short prime intervals and greatest prime divisors, in landing (non-PID) Bézout models, are treated in `Z73_SHORT_INTERVAL.md` and `LOGIC_GREATEST_PRIME.md`. Do not treat all axiom lists as a single model or claim independence from IE₁, PA or ZFC. For standard integer work, `Z73_COMPOSITE_PHASE.md` and `Z73_PROBE_FORCING.md` give composite-shift forcing criteria and their obstructions (Opus ACCEPT-WITH-FIXES, `REVIEW_Z72PHASE_OPUS.md`). `data/z72/counter_tail/ROUND3.md` certifies that two natural four-term start points both get trapped at 101641, while a third reaches an actual solution.

**Post-z73 result (internal proof; not externally refereed; Opus cross-review ACCEPT-WITH-FIXES, `data/z74/xreview/REVIEW_JOINT_NR_TS_OPUS.md`; its ordinary-prime NR Variant is an unassembled conditional sketch, `REVIEW_NRMODELS_OPUS.md`).** `LOGIC_JOINT_NR_TS.md` and `LOGIC_FOUR_SQUARES.md` give **one** open-induction external PID in which internal Dirichlet, universal prime two-squares, universal NR (a square-root divisibility certificate, not full quadratic reciprocity), and Lagrange's four-squares theorem all hold, but a nonstandard prime `P≡1 mod 840` fails ES. The ES argument now uses positive reciprocal **descent**, not specialization of all witnesses at an odd square; hence the previous arc obstruction does not apply. Independent checks: `LOGIC_JOINT_PID_TREE_AUDIT.md`, `LOGIC_CIRCLE_AUDIT.md`, `LOGIC_LAGRANGE_PID.md`. `LOGIC_PRESCRIBED_FIELD_AT_P.md` prescribes the residue field **at this P**; this is not a claim about all internal prime pairs. As built, the joint model fails QR_std(3) at P (`LOGIC_PID_TAG_AUDIT.md`). `LOGIC_QR_AT_P.md` gives two square classes with every rational a square. The two modifications are alternatives (`REVIEW_PIDEXT_OPUS.md`). A distinct non-Bézout construction gives IOpen + Lag + Pell⁺ for every positive non-square (`LOGIC_POSITIVE_PELL_AUDIT.md`). Another adds Pell⁻ and two squares at every positive irreducible ≡ 1 (4) (`LOGIC_NEGATIVE_PELL_TS_TEST.md`). Do not combine either with the PID. In the PID itself, `P` can be given a least negative-Pell solution with both coordinates infinite (`LOGIC_NEGATIVE_PELL_ROOT_AUDIT.md`, `LOGIC_PELL_UNIT_GROUP.md`; Opus-reviewed, `REVIEW_PELLMODELS_OPUS.md`). For standard primes `SIGNED_TWO_SHIFTS.md` gives an unconditional failure of both denominator tests for every root-eligible shift at 193, an exact least-shift-11 criterion in the `1 mod 840` class, and replayable finite checks. ES for the standard integers and its status in PA or ZFC are unchanged.

**z74 checkpoint** (Opus cross-reviews of the z74 notes, ACCEPT or ACCEPT-WITH-FIXES: `data/z74/xreview/REVIEW_*_OPUS.md`)**:** `Z74_CHECKPOINT.md` distinguishes positive ordinary-prime transfers, exact failures of proposed denominator searches, and weak-arithmetic results. In particular, even a fixed finite list of polynomial triples allowed both Gaussian coordinates and an arbitrary fixed number of integral negative-Pell witnesses misses relative density one of the primes on a suitable fixed progression (`GAUSSIAN_PELL_MENU.md`). This is an obstruction to those formulas, not to ES. For Pell data alone (one rational or any fixed number of integral witnesses, coefficients in ℚ(P)), **every** prime of a computable unit-square class inside 1 mod 840 misses (`PELL_ES_MENU_NOGO.md`, `PELL_ES_MULTI_MENU.md`). For fixed rational-function menus with one integral witness, relative-density-one prime misses are only CONDITIONAL on Hooley's Conjecture 1 (`PELL_RATIONAL_MENU_AUDIT.md`). For a fixed number of integral witnesses, misses at prime powers `p^{2a+1}` are unconditional, for `p ≡ 1 mod M` and `a` sufficiently large depending on `p` (`PELL_RAMIFIED_MENU_AUDIT.md`). One variable-modulus remainder already escapes: normalized Pell coordinates hit every residue mod `n^k` (`PELL_REMAINDER_SELECTOR.md`); divisor selection is also outside these hypotheses (Opus-reviewed, `REVIEW_PELLNOGO_OPUS.md`; shift/transfer notes `REVIEW_SHIFTS_OPUS.md`; end extensions `REVIEW_ENDEXT_OPUS.md`).

**z75 update (6-lane GPT-6.2 Astra burst orchestrated by Claude Fable; Opus cross-reviews ACCEPT or ACCEPT-WITH-FIXES for Lanes 1, 2, 4 (excl. §6 full ES counts), 5, 6, fixes applied; ES in ℕ remains open).**
* **Logic (`notes/z75/BCM4_QR.md`, `BCM4_PUSH2.md`, `IE1_ES.md`, `IE1_PUSH2.md`):** PROVED `IOpen + Bézout + BCM + Lagrange (four squares) ⊬ ES` at a nonstandard prime `P ≡ 1 (840)` using twisted dyadic-axis end extensions (`x_j = c_j x_{j+1}²`, non-Noetherian upper Bézout ring with value group `ℤ[1/2]`, respecting the proved dyadic-kernel idempotence obstruction `J² = J`). Separately, PROVED one countable external IOpen PID satisfying `internal Dirichlet + Lagrange + full internal prime quadratic reciprocity (both supplements, both odd primes universally quantified) + L(D)` with `¬ES(P)`, via a global Brauer 2-torsion residue identity on `𝔸¹` and `Q₄ = s` (`≃ SL₂` over the algebraic closure; the circle class `(s,x)` obstructs adding universal TS directly to the constant-lifting lemma). PROVED unary polynomial-divisibility minimization `L(D)` holds in every external IOpen PID, whereas parameter-free Pell-window induction `W₂` fails in the z74 PID, 5-square BCM and collection models; a separate rank-one normal `IOpen + Lag` model repairs full variable-radicand supplied-unit Pell windows with negative Pell at `P` and `¬ES(P)`. A separate modified full-QR + `Lag` + `L(D)` PID (without internal Dirichlet asserted) fails least search for `v² ≡ ct (mod P)`. `IE₁`, `IE₁⁻`, `IΔ₀` remain open.
* **Thin families, Conjecture (S) and class maps (`notes/z75/CONJS_GEN.md`, `THIN_CYCLO.md`, `lean/ES/ES/Proth15.lean`):** PROVED `ES(15·2^s + 1)` for all `s ≥ 0` via a 10-line moving cyclotomic divisor (`u = 14`, `A = x² − x + 1`), **Lean 4 verified** (`ESProth15.proth15`, standard axioms, Opus-compiled), with base-extension corollary `15·b^s + 1` (`b ≡ 2 mod L`). PROVED `ES(4^s + k)` for all `s ≥ 0` and `k ∈ {33, 273, 297}` via finite replayable certificates (not Lean). PROVED `(S)` outside the exact 24 odd-square classes mod 840 (`((n+15)/56, 8, 7)`). Closed all three frozen `REVIEW_GEN.md` generative class-map tests as non-universal.
* **Analytic records (`notes/z75/ANALYTIC_BREAK.md`, `ANALYTIC_PUSH2.md`):** PROVED unconditional effective `e*(n) ≤ exp(C√(log R · log log(3R)))` (`R = rad(n)`), explicit `4e*(p)+3 ≤ √(4p/3)` at `p ≡ 1 (8)`, and rel. Lean-checked Dirichlet GRH `exp(O(√(log₂R · log₃R)))`. PROVED shift-uniform `O(H exp(−c(log H)^{2/3}))` prime lower tail on both C-parities of `(★)` separately (`≥ δ(log H)^{2/3}` witnesses) and on `U₇` (all-integer form loses `(log log H)^{1/3}`).
* **Obstructions, barriers and censuses (`notes/z75/DISPROOF_OBSTRUCT.md`, `DISPROOF_PUSH2.md`, `PROOF_WILD.md`, `PROOF_WILD2.md`):** PROVED exact `Pic, Br, π₁^{geom}` and the bounded-vs-unbounded exponent dichotomy on `S°, X°, U°` (squarefree kernel `s ≠ 1` for `k = 4`, `s ∉ {1, 2}` for `k = 8`), plus sharp strip cutoffs giving infinitely many non-BM sterile Type II fibres `Y_{p,c}` at `c ≈ p^{2/3}`. CERTIFIED 10 new `R₈`-zero primes raising the in-𝔐 floor to `1,511,088,831,001` (`R = 44`), `(MS⁺₁₀₅)` to `10¹¹` (two engines on `(10¹⁰, 10¹¹]`), Type A to `2·10¹¹` (two engines on `(10¹¹, 2·10¹¹]`), and `U₇/U_II/N_II` to `2·10¹⁰` (`105 | n` to `5·10¹⁰`). Separately (not part of the Opus review; single exhaustive engine at record scale, completeness calibrated on 77 smaller primes): unordered full Type I+II ES counts `750, 736, 1030` on three `R₈` zeros (`DISPROOF_OBSTRUCT.md` §6). Scoped proof-paradigm barriers (unreviewed by Opus): single-pivot fold matching, thin-core `a^m ± b^m` (`m ≥ 3`) density-0 theorem, Stepanov flat-mask exact linear degree cost (`1 ≤ m < p`).

**z76 update (6-lane GPT-6.2 Astra burst orchestrated by Claude Fable; all 6 lanes Opus cross-reviewed ACCEPT or ACCEPT-WITH-FIXES, fixes applied; ES in ℕ remains open).**
* **Logic (`notes/z76/QR_TS_BCM.md`, `IE1_BREAK.md`):** PROVED one countable external IOpen PID satisfying `internal Dirichlet + Lagrange + full internal prime QR (both supplements, two nonzero squareclasses) + universal TS + L(D)` with `¬ES(P)` at `P ≡ 1 (840)`, and separately one Bézout model of `IOpen + BCM + Lagrange + full internal prime QR + ¬ES(P)`. PROVED **BARRIER-BROAD** (§3): no nonstandard external IOpen PID satisfies `IE₁`, and any nonstandard external PID with `IE₁⁻ + ¬ES(P)` implies ES false in ℕ. Also PROVED: a full-QR + Dirichlet + Lag + L(D) PID where `P` alone lacks a least QNR; filtered least Pell-coordinate search with arbitrary fixed-modulus polynomial congruences in the rank-one model; a geometric twisted-root Pell coordinate PID over ℚ.
* **Analytic, coverings, transfer audit (`notes/z76/ANALYTIC_34.md`, `PROOF_LIFT.md`, `ALPO_TRANSFER.md`):** PROVED pointwise `R(n) ≪_ε n^{8/25+ε}` and `n^{7955/24966+ε}` (rel. Trudgian–Yang). PROVED sterile Mordell points on the `r`-generic line exist for every prime `r ≥ 177,505` (16× drop), and dense `x² + Dy²` prime cores yield growing negative length-3 `(S)` witnesses at relative density 1 of primes in any reduced progression inside `1 mod 4`. PROVED rel. Lean-checked Dirichlet GRH: `M_gen(p) ∼ M₀(p)` at primes `p ≡ 1 (4)`; the unconditional `F(y) ≤ p^{2−δ}` transfer survives but the `PC(F,η)` hypothesis of the eventual-ES bridge is REFUTED (z111, `notes/z111/BLIND.md` §1); plus `alpo.ge/remark.pdf` transfer barriers (§6).
* **Fibres, covers and records (`notes/z76/DISPROOF_DEEP.md`, `DISPROOF_COMP.md`):** PROVED Vieta parameter descent gives non-BM sterile fixed-`c` Type II fibres `Y_{n,c}` at every even `c ≥ 2` with `n = c² + 1` (and for each fixed positive odd `r`, all but `O_r(log 2X)` even `c ≤ X` with `gcd(c, r) = 1` at `n = c² + r`), plus some `c ≍ n^{1/3+ε}` for every large odd nonsquare and prescribed `c(n) = ⌊(log n)^A⌋` (`A > 3`) for density-1 primes. PROVED unrestricted BM upstairs on square Kummer covers inherits downstairs coordinate reconstruction. CERTIFIED new in-𝔐 `R₈` prime floor **`1,590,284,203,561`** (`R = 52`, full `8/p` passes, 4 checkers incl. cross-lab); EVIDENCE from exact `p mod 1,058,400` controls shows a cheap-witness square-shift deficit (`367/699` vs `128/699` panel counts; medians `32` vs `51`; CRT model-expected hit counts `0.615` vs `2.018`, not zero probabilities).

**z77 update (5-lane GPT-6.2 Astra burst orchestrated by Claude Fable; all 5 lanes Opus cross-reviewed ACCEPT or ACCEPT-WITH-FIXES, fixes applied; ES in ℕ remains open).**
* **Coverings & thin families (`notes/z77/R17_F3.md`, `F3_TARGET.md`, `PROOF_S_WILD.md`):** PROVED sterile Mordell points on the `r`-generic line exist for every prime **`r ≥ 7,219`** (393× total drop from `2.84·10⁶`, rel. SE/ZL/z76 inputs; Opus replayed the new tables across all 15,202 primes, not inherited SE/ZL high rows), and CERTIFIED exact level-1 nonsquare survival for `17 ≤ r ≤ 181,391` (with z76's tail closing the level-1 survival gap for all primes `r ≥ 17`). PROVED `ES((4^m−1)2^s + 1)` for `m = 4, 5, 6` (`k = 255, 1023, 4095`, all `s ≥ 0`) via moving cyclotomic products, and for **infinitely many fixed-base-2 pairs `c_J·2^s + d_J`** with distinct odd `c_J` and no finite ET/divisor cover; also PROVED shift-uniform `O(H exp(−c√(log H log log H)))` lower tail for **primes** with `ω(f) ≤ 2` U₇ witnesses (sketch-level review) and checked 7,771 hard primes for Conj. B/C (no new exceptions). For `𝔽₃[T]` Conj. 0.2, PROVED orientation-A search cases require `deg M ≥ ⌈(N+1)/2⌉` for all `N ≥ 4`.
* **Broad barrier & fibres (`notes/z77/DISPROOF_KUMMER.md`, `KUMMER_FIBRES.md`):** PROVED **BARRIER-BROAD** (§3): on `S_n°, X_n°, U_n°` (`s ≠ 1` for `k = 4`, `s ∉ {1,2}` for `k = 8`, outer-integral positive adeles), for every fixed `(m, M)` a `q^{mM}` repair lifts to some rational twist of every finite ℚ-group torsor of geometric monodromy exponent dividing `m` orthogonal to `Br(W)[M]` (including `(x,y)` when `m, M` are both even); `mM | E` is sharp for the specified one-coordinate repair on the simultaneous coordinate cover. PROVED bounded-`c` polynomial **non-BM** sterile fibres have density 0; CERTIFIED all 23,325,118 square-offset primes `p = m² + c` (`m ≤ 10⁸`, `c ∈ {1,4,16,36,64,100}`, above the z76 floor) have `R₈, R, A` witnesses and all 1,881,841 forced-composite entries have `R, U₇` witnesses.
* **Logic & analytic barriers (`notes/z77/IE1_NONPID.md`, `ANALYTIC_413.md`):** PROVED `C ⊊ D ⊊ R` BCM+Lag+QR ES countermodel over a nonstandard true-arithmetic cut `C⁺ ≡ ℕ` with global cut-coefficient linear minimization (`D` has TS and `L(Div)`; `R` fails both and lacks Pell windows). Separately, PROVED for any integrally closed signed `IOpen` proper end extension of a PA cut that simultaneous Pell windows for independent cut squareclasses are equivalent to `H(A*) = Γ⁰[G]` (`IE₁⁻` forces this for standard-prime systems, ruling out finite-unit-rank upper realizations), and proved ordinary-only rotations fail at a forced nonstandard circle class (`IE1_NONPID.md` §5). PROVED primorial-fibre sharpness forcing the `(log log H)^{1/3}` loss for many short witnesses at z75 all-integer height even with all noncoprime endpoint pairs, and gave an Assessment of a `n^{1/20}` deficit at `θ = 3/10` for the hypothetical termwise `W^{1/2}` kernel majorant in one two-prime square-sieve Cauchy model.

**z78 update (6-lane GPT-6.2 Astra burst orchestrated by Claude, multi-round; all merged work has Opus reviews — R17 has two Opus replays (919, then 293); 20/63, 272/857 and 46/145 have two independent Opus reviews each; ES in ℕ remains open).**
* **Function fields & coverings (`notes/z78/F3_CONJ.md`, `R17_PUSH.md`, `R17_EXACT.md`, `R17_ENDPOINT.md`):** PROVED the F₃[T] Conjecture 0.2 (for `q = 3`, `A = T²` both designated points are uncovered, so no finite linear covering; relative to the tuple/parity and minimum-level reductions and Mason–Stothers; `F3Endpoint.lean` checks only the large-level §6 algebra under its hypotheses; brute force `N = 4..15` and filtered census to `N = 38` CERTIFIED separately). PROVED, computer-assisted: for every prime **`r ≥ 293`** the r-generic line contains sterile points (for `r ≥ 919` relative to SE/ZL/z77 including inherited libm rows and BBR 2012 Thm 1.2; on `[293, 919)` the integer/rational ledger, including tail envelopes, uses BBR 2012 Thm 1.2, the reduction, z76/z77 lemmas and round-1 integer packed bounds and layer/P₇ tables, but no libm-dependent row. It starts from exact depth-3 unions and uses exact P₇ counts where available. The round-2 margin is smallest at 293 and exceeds 2,427 ppm there; every prime 17..283 fails this sufficient bound, which is not coverage). Slack tables for 5 and 1/5 at `r = 17`: exact P slacks 1, 1, 1, 2, 3, 4, 4, 5 through depth 8 and only brackets at depths 9–11; no all-depth slack law is established (`R17_PUSH.md` §§8–11). CERTIFIED exact `L1+P₃+Q₃+P₅` marginal unions for every prime `5 ≤ r ≤ 211` (`R17_EXACT.md`, internal hostile review; Opus independently matched all four columns for `17 ≤ r ≤ 211`), and that 5 and its inverse survive all seven families through depth 11 at `r = 17` (not all-depth sterility); PROVED the exact-level P-centre language at 17 is non-regular. At `r = 17`, `x = 5` (`R17_ENDPOINT.md` §§2–4), PROVED: a P hit with `U = 17^L ≥ 10⁶` requires `e ≤ 466√U = 466(rN)^{1/4}`; ineffectively finitely many hit levels per fixed square class of `de` for P, of `d` for Q (Subspace Theorem). The old abc-conditional small-`de` result is superseded by §7 item 9 (z99, PROVED rel. explicit integer abc, `notes/z99/ENDPOINT.md`).
* **Thin families (`notes/z78/PROTH_ALLM.md`, `PROTH_RIGIDITY.md`, `WILD_ES.md` §1):** PROVED (computer-assisted) `ES((4^m−1)2^s+1)` for all `s ≥ 0` and `m = 7, 8, 9, 10` (so `1 ≤ m ≤ 10`); good-word core progressions and density one on each fixed exponent progression for `2 ≤ m ≤ 131`, `m = 365`, and `h = 2m−1 = 4^i+1` (`i ≥ 1`, two independent lanes) or `2^{12t+6}+13` (`t ≥ 0`); for `h = 7^i`, `i ≥ 1`, an explicit nonempty progression of positive y gives good words and ES at `(2^{h+1}−1)y³+1 ≡ 1 mod 840`. Lean: `proth_four_pow_core` (ES on positive multiples of a period depending on i) and `proth63` (ES for every natural s); neither density nor noncovering is formalised. The core for arbitrary m and all exponents for `m > 10` are open.
* **Analytic (`notes/z78/ANALYTIC_WILD.md`):** PROVED unconditionally for every `n ≥ 2`: `R(n) ≪_ε n^{46/145+ε}` (≈ 0.317241; two independent Opus reviews, superseding intermediate 20/63 and 272/857, also twice-reviewed); inputs Weil, uniform stationary phase, the additive large sieve, `r₂ ≤ 4τ`, Erdős–Turán and the fourth- resp. third-derivative tests; uniform `R_M` bound in §§13–14; external priority unverified. PROVED rel. Lean-checked Dirichlet GRH: `log(1+e*(n)) ≤ (2√2+o(1))√(log₂R·log₃R)` as `R = rad(n) → ∞` (method constant, not a matching lower bound). No exceptional-set exponent moved.
* **Logic (`notes/z78/IE1_UNITS.md`):** PROVED one `IOpen + Bézout + BCM + Lagrange + full prime QR (both supplements, exactly two nonzero squareclasses modulo each odd prime) + universal TS` model with `¬ES(P)` (not an external PID; fails `L(Div)`). Three separate normal `IOpen + Lag + PW` models fail ES: the multiquadratic-height model misses `C₃`; the all-standard-balanced-norm model misses `Ell(y²=x³−2)`; the third fills those norms and that elliptic window but misses `Ell(y²=x³−36x)`. None satisfies `IE₁⁻`. Separately, over any countable PA base another normal `IOpen + Lag` end extension has a fresh ES-failing prime and the specified pointed height windows at all new inputs; it misses the `√2` window. `IE₁⁻` versus ES remains open in both directions (BARRIER-BROAD entry in §3).
* **Disproof side & literature (`notes/z78/WILD_ES.md` §§2–7, `MASULLO_GRH_TRANSFER.md`):** PROVED relative to the ET, mean-value and internal O13 energy/transfer inputs: for each sufficiently large prime `f ≡ 3 mod 4` some `p > f` has seven-chart ET minimum `H_ES(p) = f`, and infinitely often all seven period searches exceed `exp((log p)^κ)` (`κ < 1/8` by ordinary PNT, `κ < 1/4` using classical Gallagher or, alternatively, the reduced-AP transfer rel. Dirichlet GRH); 192 panel minima CERTIFIED; no such bound on every coordinate or search grammar. Scoped blindness and transport results as in §6. Assessment: Masullo's unrefereed GRH announcement is NULL for B2 (no GRH verdict asserted).

**z79 update (7-lane GPT-6.2 Astra burst orchestrated by Claude, 2–3 rounds each; all merged work has Opus cross-reviews — 21 reviews in `data/z79/xreview/`, incl. second independent Opus ACCEPT of `6801/21497` and independent C/Python P-endpoint re-implementation for `R17`; ES in ℕ remains open).**
* **Pointwise upper bound (`notes/z79/ANALYTIC_PUSH.md`):** PROVED unconditionally for every `n ≥ 2`: `R(n) ≪_ε n^{6801/21497+ε}` (≈ 0.316370, rel. z78 §§7,13, Weil, twice-used stationary phase, divisor/2nd-derivative bounds and published Trudgian–Yang *Math. Comp.* 2025 Lemma 1.1 + B-transform; Bourgain fallback `999/3157`, classical no-exponent-pair fallback `25/79`, intermediate `13/41`; two independent Opus reviews) via exact second conductor differencing, signed `ℓ`-pooling, second Poisson transform and `k(Q+k)` product multiplicity; uniform numerator (`M≥1`, `θ∈{6801/21497, 999/3157, 25/79}`): `R_M(n) ≪_ε n^ε[1 + min{n^θ M^{1−5θ}, (n/M²)^{1/3}}]` (CONDITIONAL on EPC: `n^ε[1+(n/M²)^{4/13}]`). Also PROVED: same-band Selberg-square product-law `d/(d+1)` floor (§1) and exact discrete-Plancherel square-root coherence around `6/19` (§7).
* **Almost-all Type I/II/(★) lower tails & primorial fibres (`notes/z79/LOWER_TAIL.md`):** PROVED rel. BV (all primes, fixed `ε > 0`): `R(p) ≥ (9/(32π²)−ε)log²p` (third disjoint small-`4ab` chart + equal-sum spike cut) and `f_II(p) ≥ (1/(896ζ(3))−ε)log³p` (settling `Z53_PZ` §9.5 Conj. B) outside `O_ε(π(X)/logˢX)` (`s=2,3`). At smaller `c_A`, for every fixed `A > 0`, `R ≫_A log²p`, `f_II ≫_A log³p`, and Type I `f_I ≫_A log³p` (rel. BV, BT; external Type I priority unverified) hold outside `O_A(π(X)/log^A X)` primes and relatively on shallow primorial fibres `p ≡ 1 (Q_σ)` (`0<σ<σ_A`, rel. `(G)` or rel. Lean-checked Dirichlet GRH; truncated bulk counts concentrate); also `exp(−c L^{3/4})` (`f_I, f_II`) and `exp(−c L^{2/3})` (`R`, both C-parities) primorial-fibre tails at smaller thresholds `L^{3/4}, L^{2/3}` (`0 < σ < 1/2` rel. Lean-checked Dirichlet GRH). Refuted squarefree-`Q` negative covariance at gap 9 (`φ(9)/φ(3)=3`); repaired on the finer `lcm(Q,1..⌊B⌋)` fibre for gaps whose odd parts divide the base.
* **Polynomial 3/4 pullbacks & HJ height (`notes/z79/WILD_ES.md`):** PROVED: `3/4` ES exceptional-set bound transfers to parameter intervals of positive values (`a>0`, coeff. `≤exp(b(log H)^{1/4})`) of nondegenerate quadratics (incl. simultaneous `j²+d`), **every integral cubic** (odd-permutation fixed point + quadratic ideal norm pruning), and fixed-degree binomials (nonzero shift if even), plus genuine word tails on squarefree `sj²` (`2j²` has zero `U₇` words, rescued by a `(★)` row; unrestricted parameters lose `(log log H)^{-1/3}`) and eligible primorial fibres. **HJ3** (self-contained energy proof): for each fixed `κ < 1/3`, infinitely many `p ≡ 1 (840)` have finite least good HJ denominator `A_min(p) > exp((log p)^κ)` (subsequence without `(G)` rel. Montgomery/Landau–Page; every admissible large prime `f` rel. `(G)`).
* **Coverings (`notes/z79/R17_ALLDEPTH.md`):** PROVED (computer-assisted, exact integer/rational Chebyshev-Vandermonde + run-DP ledger, no libm on new primes; inherited z78 libm dependencies retained for `r ≥ 919`): sterile Mordell points exist for every prime **`r ≥ 149` and `r = 137`** (28 of 55 gap primes cleared; 27 primes `17 ≤ r ≤ 139`, `r ≠ 137` remain; `r = 13` fully covered at level 1). CERTIFIED: at `r = 17`, `5` and `1/5` survive all seven families through **depth 14** (4-index P search of short-index bound `O((17^L)^{2/5})` + inherited Q ≤ 15). PROVED: integral Vieta Q-descent (`pq | V ⇒ dh ≤ (p+q)/2+√(pq)`, excluding Q hits at `5 | 4dcH−6` for `x=5`, `7 | V` for `x=7`) and `ℤ₁₇` local-congruence insufficiency.
* **Thin families & moving depth (`notes/z79/PROTH_ALLM.md`, `ES_ENGINE.md`):** PROVED all-exponent `ES((4^m−1)2^s+1)` for **`m = 11, 12`** (`1 ≤ m ≤ 12`); reflected cubic norm `ord([3]) | 2·3^{j−1}` giving qualifying infinite cores at every `v₃(h) = j ≥ 1` (full progression-relative density for qualifying `3 ∥ h`; `3^j|s` or `3∤s` for `j>1`), `6 | [units:R]` for `9 | h`, exact `h = 3^j` layerwise sign subgroup (`+1` at 7, `ord | 6·3^{j−6}` modulo `U_j` for `j≥6` rel. z78 anchor), odd-order `h = 7^{4t+2}`/8-prime (`h≡−1(5)`) cores, odd-`ord_p(2)` (`p≠3`) gluing obstruction, and infinite `m` with ES outside 28 classes mod 3,825,360 + density-1 good words inside each; `24(a³+b³)−23` on positive `(1,0) mod 35, (5,17) mod 23` (`N^{2/3+o(1)}` `U₇` values), Baier–Zhao `q² | p+u` primes, growing-parameter power family, and linear-sieve mandatory depth `d(X) → ∞` among positive divisors `A ≤ X^γ, A ≡ −1 (u)` at one selected moving shift per block on `≥ X/(log X)^{2+o(1)}` primes.
* **Logic (`notes/z79/IE1_BASE.md`):** PROVED: over any countable PA base, a fresh ES-failing prime `P ≡ 1 (d)` in normal `IOpen + Lag` coexists simultaneously with cofinal-PA Pell (nonsquares in the cofinal PA subring), all standard balanced norm & positive-rank elliptic windows (all isogeny classes), and z78 height windows; separate seeds `P = 1+UV` (face rigidity: 2–3 `(Sep)` at `P−1`) and `P = 1+T!X` (strict PA square specialization: `R/P` & `R/X` fields, `(P−1,T!)` principal, all prime-primary least tests at `P−1`, lock at `P−1−T!`). Positive `IE₁⁻` & BARRIER-BROAD (§3): parameter-free Farey/Bézout, `(Sep)` (unique maximal above every nonzero prime, Gelfand nonzero principal quotients, unital domain-landing & finite-BCM-axis exclusion), proper reduction of positive-definite integral binary forms, conditional Hurwitz 4-square descent, stable range 1 for `R/hR` (`h>1`), and continuum-many minimal primes over some `hR` (`h∈B`) under a nonstandard PA subring.

**z80 update (2026-11-21/22, seven-lane multi-round Astra burst; 31 Opus lane reviews, separate Astra export review: `WAVES.md` z80 R). ES in ℕ remains open.**
* **Cap & pullbacks** (`notes/z80/BEYOND_34.md` §§1–4,10–16): PROVED, ineffective, QR (14) `log(1+e*)≤exp(o(log U·log₃U/log₂U))` at `U=log R`, `R=rad(n)→∞` (rel. Maynard, multiplicative large sieve, Linnik, TZ/Stark, Dickman/Mertens/PNT, z75 packet inputs). QB twice Opus-reviewed; QR in R2. Relative to Lean-checked Dirichlet GRH the same at `U=log₂R`, still ineffective; CONDITIONAL on §12 Montgomery, `log(1+e*)≪_ε(log₃R)^{2+ε}`. Effective z75 bounds stand, including `4e*(p)+3≤√(4p/3)` for primes `p≡1 (8)`. PROVED P/PP (rel. Paredes–Sasyk 1.3, TZ 1.4, Stark, Landau–Page, internal z79 TQ/AP2): 3/4 on positive values for nonconstant integral F of degree ≤d (d fixed) in the coefficient box of FRONTIER §5.1, relatively among prime arguments if `P_I≥H/(log H)^C`, fixed C>0. PROVED scoped planting and exact-marginal barriers: see §§4,6 above; the balanced avoider mass is a lower bound in a CRT law.
* **Counts** (`notes/z80/R_BELOW_619.md` §§2–2.1,4–5.6): PROVED (z79 Haar moments, upper sieve, BC Thm 1, BV/BT): for fixed ε>0, `R≥(C−ε)M₀`, `C=238447111/317627388`, each d-parity `≥(C/2−ε)M₀`, outside `O_ε(π(X)/log²X)` primes (historical unrestricted lower bound; superseded by z84 F, §5, **not** a change to the z83 fixed-tile limit). For fixed even v≥2 the log³p lower coefficients for f_I, f_II are `b_v−ε, b_v+1/(14ζ(3)v³)−ε`, `b_v=log(3/2)/(3·21³ζ(3)v³)`, outside `O_{v,ε}(π(X)/log^{3v/2}X)`. Normal order in prime probability CONDITIONAL on BCR Conj. 1 or signed two-cell (H)(2/3), not ordinary AP level. PROVED for integers `M≥1,n≥2`, `D=n/M²`, `θ∈{6801/21497,999/3157,25/79}`: `R_M(n)≪_ε n^ε[1+min{n^θ M^{1−5θ}, D^{1/3}, n^{1/2}M^{−7/6}, max(D^{55/181},D^{1/2}M^{−1/4})}]` (inputs in §3 above); CONDITIONAL on EPC `≪_ε n^ε(1+D^{4/13})`. No new fixed-4 exponent or breach of `6/19`.
* **Logic** (`notes/z80/IE1_SPLIT.md` §§1–6,9–19): PROVED `IE₁⁻ ⊢ T=IOpen+Bézout+global (Sep)+IW₂`, but `T ⊬ ES`. Model 1 lacks Lag; Model 2 has Lag, internal Dirichlet and primary isolation. With true-arithmetic coefficients it is countable and normal with ¬ES(P), P≡1 (d) for each positive d in a nonstandard PA cut, least QNR 2 at P, Pell windows for cofinal-PA nonsquares, all standard balanced norm and positive-rank elliptic windows and proper reduction at discriminant −4. Full Farey, variable reduction, uniform prime short vectors, supplied-unit PW, BCM, L(Div) and IE₁⁻ fail. PROVED: factorial-string screen over each non-initial PA subring (BARRIER-BROAD §§1,16); pair-dependent linear-error gap in the two geometric towers (BARRIER-SCOPED §17). In IE₁⁻, if ES fails, some prime fails (§18); no numerical leastness or IE₁⁻ independence inferred.
* **Coverings** (`notes/z80/R17_CRUSH.md`, `R17_WALK.md`): PROVED (computer-assisted rel. SE §3.1, BBR, inherited ledger) positive sterile measure on the r-generic line for every prime `r≥83` and for `r=73`; 12 newly cleared, 15 unresolved (`17≤r≤79`, r≠73). Exact short-prefix computations plus complementary P₉/P₁₁ upper bounds, no libm on new primes; inherited qualification at r≥919. CERTIFIED 5 and 1/5 at 17 avoid P through depth 39 and Q through odd level 39 (z80 independent four-index P through 16 and rational-walk Q searches; z99 P extension via marked descent, C++/GMP and Opus checks, `notes/z99/DESCENT.md`). PROVED effective `d≤exp(O(√log F))` for Q hits in both orientations, not termination or a level bound. Deep P centres in `5 mod 17¹⁴` preclude a tail recurrence from that exact-level zero; all-depth sterility at 17 open.
* **Thin families** (`notes/z80/PROTH_CORE.md` §§1–10): PROVED ES((4^m−1)2^s+1) for all `1≤m≤30, s≥0` (computer-assisted; no primality assumption). For `m≥11, m≡11 mod τ` of §6, ES off `P₉|s`, `P₉=497,943,285,840`. Good words have relative density one inside that class on a selected infinite subset; for each ε>0 infinitely many such m have coverage >1−ε there by `gcd(2m+1,s−1)>1`, not density one by the gcd rule. For m>11 on the progression, noncontainment in the unshifted core (§10). PROVED prime-to-p splitting at odd `h=p^j` (§1), circular-subgroup equality on primitive 5-power layers (§4); Lean checks the 5-power core only and separately §3's quadratic transfer for positive `k≡15 (16), t≡7 (8), z=t(k−1)−1`. Core/density ranges and CERTIFIED ambient 1/2/6 indices for odd `3≤h≤399`: §5.2 above, not a general index law. PROVED rel. Chebotarev (§7): fixed word shape on relative density one of parameters in each fixed progression with F(x)≡1 (8), for nonconstant integral F with positive leading coefficient and an odd-degree irreducible factor of F+14, including `F(x)=840x+1`.
* **Solution complexity and censuses** (`notes/z80/ES_JUGULAR.md` D/F/G, `EXTREME.md`, `JUGULAR_COVER.md` H–J): PROVED (G, §9 rel. `EXTREME.md` §1 at `62fefacf8`): for each fixed A>0, off `O_A(X/log^A X)` primes in `(X,2X]` every sorted solution's smallest denominator x has `v_ℓ(x)=1` for some `ℓ>X^{c_A log₃X/log₂X}`. Separately (D/F, §§5,8), for fixed `0<β<1/15` and every sufficiently large fixed prime q, a positive-density set of `p≡1 (840)` with least QNR q and an actual (★) word has odd-valuation factors in uv of every interior good word, in each Type II modulus, and in the canonical Type I product ab, above `exp(c q^{1/4}), exp(q^{1/15}), exp(q^β)` respectively. These factors need not carry the nonresidue sign. PROVED window estimates (joint upper for distinct fixed positive 3 mod 4 shifts; matching single-window order on 𝔐 rel. FHRSS preprint Thm 1.1(2)): see §5.1. PROVED packet bounds and one-way descent at primes 1 mod 8; CERTIFIED finite parity/rank tests: §4 anatomy. CERTIFIED R₈ prime zero 6,955,940,568,721, (MS⁺₁₀₅) to 3·10¹¹ and max g=127 on 𝔐-primes to 5·10¹² (engines and check ranges: §§4,5.1 above; `EXTREME.md` §§2,7,9,13). EVIDENCE: the unfitted model underpredicts the measured tail (`EXTREME.md` §12).

**z81 update (2026-11-22, 7 GPT-6.2 Astra ES-assault lanes + Claude Opus lit scout, 2 rounds each; 26 cross-lab reviews in `data/z81/xreview/`, incl. independent second Opus review `REVIEW_CAP_RECORDS_OPUS2.md` of `CAP_ZERO` I, V & `SPECIFIC_CLASS` C1, and Astra review of `LIT.md`. ES in ℕ remains open.)**
* **Capped relaxation & cap-1 exceptional set (`notes/z81/CAP_ZERO.md` §§1–7, `notes/z81/SPECIFIC_CLASS.md` §8):** PROVED (Thm I, ineffective, twice Opus-reviewed): all three z80 QR pointwise valuation bounds (unconditional; smaller U rel. Lean-checked Dirichlet GRH; polylog log-cap CONDITIONAL on z80 §12's uniform Montgomery hypothesis) hold with **prime-power root or root 1** (`log s = O(U)`) via an inverse packet choosing the overflow prime first (`m | s^h + 1`, `Φ₆(s)` lift). PROVED (ineffective, rel. BV, BT, Shiu, Vaughan and internal unrefereed transfer; Thm V & Thm C1, two packet/supply derivations sharing z79/TQ transfer; twice Opus-reviewed, upgrading its §5 multiplier Assessment (`CAP_INTERPOLATION`) on all integers, no optimality or integral ES improvement — KARY3 single-`f` ceiling subsequently proved in z82 `CAP_CONST` C): `#{2≤n≤N : e*(n)>1} ≪ N exp(−c(log N)^{4/5})`, and `≪ N exp(−c(log N)^{3/4}(log₂N)^{1/4})` for root `1` or prime (V). CONDITIONAL on HC (rel. Lean-checked Dirichlet GRH, `CAP_ZERO` §6): prime-root cap 1 at large hard primes and `e*(n) = O(1)`. Scoped planting/neighbor-`x` obstructions (`T`, `r=3` at `2521`, Dickson `N`).
* **Additive gap `g(p)` (`notes/z81/GAP_ES.md` §§1–12):** PROVED (§8, rel. BV, SW, CRT transfer): for `L = log X`, `δ₀ = 1 − 1/(e log 3) ≈ 0.6651`, `#{p ≤ X : g(p) > L} ≪ X exp(−c L^{δ₀}/(log L)^{3/2})` (superseded by z82 G′ below). PROVED (§10, effective; superseded via z116 `REMDESC` §§19–20,21.5 by z127 `notes/z127/LEAST.md` §§1–3): `K_gen(p) ≪ p^{0.187}`, `K_sub(p) ≪ p^{0.198}`. PROVED (§3): at primes `p≡1 (4)`, `p>7` missing `k=3`, `k=7` misses iff all prime factors of `(p+7)/4` are squares mod 7. CONDITIONAL on prime AP level `0.9908` (EH suffices, §11; superseded by z82 Thm 6 below): `≍ X/log²X` primes in `(X,2X]`, `p≡1 (840)`, have `g(p)=11`; `g=19` infinitely often CONDITIONAL on Bunyakovsky for the §4 quadratic. CERTIFIED at `3,153,419,441,929` (`g=127`): first genus break `k=27`, 4 pure budget misses. EVIDENCE: zero-fit composite-control bulk `10.05` vs `10` observed at `g≥47` (deep tail and finite-`ω` control still off).
* **Divisor-ratio diagonal (`notes/z81/SPECIFIC_CLASS.md` §§1–7):** PROVED (Thms W, J, rel. Henriot, Shiu, SW, Mertens, Sathe–Selberg): for fixed `k` distinct primes `q_i≡3 (4)` in `[L,2L]`, `L=log X`, joint `−1` miss proportion on `X≤t<2X` is `(log X)^{-k I_*+o_k(1)}` (`I_* = 0.00415475…`, upper bound also relative to primes `4t+1`); the full band at `β=.635` has `O(X exp(−L^{.582}))` all-miss rows; CONDITIONAL on ES-free `(M)` gives `E(N) ≪ N exp(−c(log N)^{.751})`, on `(DR)` gives `N^{1−δ}`. PROVED (Thm P): sharp radical-lcm phase boundary `b_* = log 3/(1+log 3)`.
* **Logic (`notes/z81/FAREY_PROOF.md` §§1–16):** PROVED (4 Opus reviews): countable normal `T*` combines `IOpen + Bézout + global (Sep) + Lag + internal Dirichlet + full supplied-unit PW + z80 factorial strings over every non-initial PA subring + disc −4 reduction + root-conditional two squares + z79 §3 norm/elliptic windows` with `¬ES(P)`, `P≡1 (d)` for every positive `d` in a nonstandard PA cut (no cofinal PA ring; for `n≥0`, `Th(n)` iff `n ∈ C`; full Farey, variable reduction, TS, BCM, `L(Div)`, `IE₁⁻` fail); separate `T_g` has unary Boolean affine-divisibility least search incl. fixed-level `(★)`; z82 refutes full `L(Div)` for particular schedules, not every variant (`BCM_LDIV` below). PROVED (§15): no power cut about an infinite generator in a discretely ordered Bézout ring with division carries BCM. Positive `IE₁⁻`: parameter-free positive→negative Pell descent at primes `1 mod 4` (§1) and `√−5` form criterion (§16).
* **U₇, `(S)` and cross-field CFT (`notes/z81/S_U7_FORCE.md` §§1–9):** CERTIFIED REFUTATION (§1): three-exception clause of z68 U₇ Conjecture C fails at **`2,238,327,841`** and **`4,367,159,449`** (independent Opus enumeration); B, U₇ and six-cofactor C CERTIFIED to **`111·10⁹`** on primes `p ≡ 1 (8)`. PROVED (**BARRIER-BROAD**, §§4, 6): sharp abelian exponent `2^r` for mixed real/imaginary quadratic ring class composita of base rank `r` (attained via real-only menus, CERTIFIED octic at `ℚ(√2,√3,√5), ℓ=264529`; for full `−1 mod 4C` detection the odd part of `C` must be squarefree Fermat-prime product), `4` (`C | 60`) with a simultaneous reflection / common odd ramified `p`, `2` (`C | 6`) Hilbert-only; proves z60's mod-17 quartic identification beyond sample. Information only, not divisor occurrence. PROVED: depth-0 reciprocal BFS hit at the least nonresidue `q` on relative density 1 of `p ≡ 1 (840)`. CERTIFIED: composite walks hit within 4 steps on all 3,426 primes `1 mod 840` up to `10⁷`, escape `113,035,442,521` in 2 steps, and hit all 5 extreme controls. PROVED: for positive `x≡0 (4)`, `70x²−38x+1` has `(S)` with `Ω(f) ≤ 2`; this thin family meets all 24 odd-square classes mod 840.
* **Duality, smooth gaps & literature (`notes/z81/B2_DUALITY.md`, `notes/z81/GEOM_COMB.md`, `notes/z81/LIT.md`):** PROVED (`B2_DUALITY`): Law C on proper lines with three finite rational intersections off the axes (`d(P₁)d(P₂)d(P₃)=1`; for distinct intersections `α(P₁)+α(P₂)+α(P₃)=α(V)`) & nodal contact parity; sterile rank-≥1 plane `x+y−z=p(p²+3)/4` vs rank-≥2 deformed planes passing inherited BM with 1-prime denominator; Lyness rigidity `p > 3·10⁷ H⁹`; CERTIFIED double-start composite trap (`183,783,601`). PROVED (`GEOM_COMB`): largest `(log X)^α`-smooth actual ES gap has `log K · log₃X/(log₂X)² → 2α` in probability on primes `p≡1 (4)` in `(X,2X]` for fixed `α>0`; polynomial-size smooth gap power saving; simultaneous multi-window QNR budget failures; infinitely many `p ≡ 1 (840)` with a `p^{.39}`-smooth window succeeding at 4 and failing at 8 via the extra factor `2`; optimal linear dimension order for target-specific Euclidean transference. Literature (`LIT.md`, 2026-11-10…19 arXiv + targeted 2024–2026): Assessment: no new pointwise mechanism found in completed searches; dated Trybushnyi `arXiv:2611.14167` priority correction (§1); Gao et al. `2611.24775` Davenport trap; Jiang–Lau–Lü `2611.12467` porting obligations `(H1)–(H7)`.

**z82 update (2026-11-22, 7 GPT-6.2 Astra multi-round lanes; 18 hostile Claude Opus reviews in `data/z82/xreview/`, incl. independent second reviews `REVIEW_FAREY_IE1_TF_OPUS2.md` of `T_F` and `REVIEW_ANALYTIC_RECORDS_Z82_OPUS2.md` of `CAP_CONST`, `BEYOND_34`, `GAP11_JLL`. ES in ℕ remains open.)**
* **Logic — `T_F` full Farey / all-discriminant reduction (`notes/z82/FAREY_IE1.md` §§1–12; twice independently Opus-reviewed):** PROVED: countable power cut **`T_F`** combines `IOpen + Bézout + global (Sep) + Lag + internal Dirichlet + full supplied-unit PW + z80 factorial strings over every non-initial PA subring` with **full Farey, `Th(n)` at every modulus, and proper Gauss reduction of every positive definite integral binary form**, still with `¬ES(P)` (nonstandard prime `P≡1 (840)` with the PA flag; via §5.1/§7 queue dichotomy, purity/`π₁^{ét}(TS³)=1` horizontal descent and scalarization of binary obstructions; fails BCM by z81 §15; z83: `T_F` is not an `IE₁⁻` model, see the z83 update). Over `IOpen+Bézout` all four universal approximation/reduction rungs are equivalent (§2); in distinct earlier `T*`/`T_g`, the scalar determinant iff and two sufficient `kP` ranges are in §§3–4,12 (screen 18); PA-host missing-digit consequence CONDITIONAL on host ES at `P` (§6).
* **Logic — `T_g` quadratic divisibility & BCM unit-rank barrier (`notes/z82/BCM_LDIV.md` §§1–9; 3 Opus reviews):** PROVED: §1's `T_g` schedule fails least search for `(A²+u)²|h+(A²+u)Y`; a different PA-host variant (§§6–7) codes residues on every squarefree cut scalar modulus and minimizes `t²|h+tY` for positive squarefree scalar `h`, but can fail at `(A⁴+u)²|h²+(A⁴+u)Y`. For the separate z78 tower and the localized-unit necessary condition see §6 above; `BCM_LDIV` §4 gives guarded prime reduction in `IE₁⁻`, not a numerically least failure.
* **Capped relaxation — uniform growing-`E` curve, Chowla rate & linked cubefree separation (`notes/z82/CAP_CONST.md` §§1–9, `notes/z82/CAP_TO_ES.md` §§1–10):** PROVED (rel. the notes' §0 inputs): U gives the all-integer uniform saving in §5 above; C matches the fixed-cap single-`f` exponent, UB the light single-band tradeoff. J and K are the same linked exponent, not two records. Q qualifies the pointwise log-cap rate under Chowla (smaller scale additionally relative to Lean-checked Dirichlet GRH). For existing locally clearable carriers, D gives `D≤p⁴/44+O(p³)` at primes `1 (840)` and squarefree `D≫p⁴` on a positive lower proportion; prime-carrier sharpness CONDITIONAL on Schinzel H. A gives the pivot-group invariant in §6 above; a separate rectangle transposition can lower carriers again.
* **Additive gaps & JLL fixed-shift port (`notes/z82/GAP11_JLL.md` §§1–10, `notes/z82/BEYOND_34.md` §§1–10):** PROVED rel. unrefereed JLL inputs, MV III and z80 H: the single-window failure asymptotic in §5 above, not a joint asymptotic. Separately, BV+Pan give the four-factor bound without JLL. The exact `g=11` supply is CONDITIONAL on the ordinary or thin-sequence hypotheses distinguished there. G/G′ give one prime-tail upper-bound record (parallel §5 of `GAP11_JLL` is a precursor); B/H/T/F and the balanced trim are scoped method tests, not lower bounds on prime gaps.
* **Composite-divisor `(S)` BFS & transverse rank-≥2 fibres (`notes/z82/WALKS_FIBRES.md` §§1–11; 2 Opus reviews):** PROVED: full-closure growth and shortest-depth supplies as in §6 above (depth 1 rel. FHRSS Lemma 3.6; depth 2 rel. BV and sieves). CERTIFIED finite scopes: see `WAVES.md` z82, not a universal escape. PROVED: D's transverse plane gives `Q→W` with denominator `k→2` and rank ≥2 for all but finitely many rational slopes. At primes `1 (4)` the floor 2 on `x=b` is sharp. J's ratio-preserving plane takes `W` to a positive integral split if `p+1` has a `3 (4)` divisor; rank ≥2 on an explicit subprogression, not necessary for the split.

**z83 update (2026-11-23, 8 GPT-6.2 Astra multi-round lanes; 25 hostile Claude Opus review reports in `data/z83/xreview/`, incl. independent second audits `REVIEW_IE1_DECIDER_PI_OPUS2.md` of the Π separation and `REVIEW_IE1_DECIDER_TPI_CONS_OPUS2.md` of `T_Π` and the conservation step. ES in ℕ remains open.)**
* **Logic — `T_F` is not an `IE₁⁻` model; `T_Π`, `T_mix` (`notes/z83/IE1_DECIDER.md` §§1–9, `notes/z83/BCM_TS_LDIV.md` §§3,6–11):** PROVED: `IE₁⁻ ⊢ DL` by a parameter-free bounded-existential induction per fixed degree (pack `h,a,b,coeff(G)`, using earlier decoder/division/gcd theorems; state `de=h`, `d≥j`, `F(x)≡a (d)`, gcd step with a compressed Bézout row as escape); `T_F` fails it at `H=2^L` (§3 above). New edge for `T_Π`: adjoin a free `x` upstairs with `x` and `(x+bG(x)−a)/h` declared integral, taking all everywhere-integral elements; valuations are pulled back through the unique integral local algebraic branch (henselization, Gauss valuations, ACVF quantifier elimination for the uniform profile and digit invariants), the solution is `x−h⌊x/h⌋`, and `¬ES(P)` persists by the z81 negative-degree/strict odd-square descent (descend the denominators before specializing at the seed, not the marked edge). `T_mix` interleaves this with single-prime residue-field requests (`k_q=B/qB ≺ T_mix/qT_mix` properly at each cut scalar prime `q>C`) and PA order hosts for Boolean affine least search. Fixed-arity reserve-linear least search is instance-level for fixed matrices over `C`; the pure-language Pell guard reaches only `O(L)` and requires `Y≥0` (`BCM_TS_LDIV` §11). Both fail TS at `P`, BCM and the smooth-product quintic least test. In `T_Π` (`IE1_DECIDER` §14), `(R/hR,I)` is henselian for `h>1`, `I⊆Jac(R/hR)`: a supplied solution of a fixed square system mod `I` with unit Jacobian lifts. *(z84 update: `T_Π` and `T_mix` both fail rank-four Euclidean LLL, hence neither models `U` or `IE₁⁻`.)*
* **Logic — one provability question and its Herbrand form (`IE1_DECIDER` §§10–15, `notes/z83/U_TRAP.md` §§1–6, `notes/z83/ES_JUGULAR.md` §§6–8):** PROVED (known: Kaye 1990 via Jeřábek 2020 §5, original unseen; direct free-cut proof of this formulation, §10): `U`, `IE₁⁻`, `IE₁` have the same `∀E₁` consequences. (z105 `notes/z105/CLOSURE.md` §§19–25, PROVED rel. compactness and this comparison; precedents `data/z105/xreview/PRIORITY.md`) In the signed presentation over discretely ordered rings one unnested theorem-rule application with premises provable over the discretely ordered ring base suffices per bounded open search provable in `U`. Equivalently, for ES, seek one fixed-dimensional, input-polynomial box and energy of state degree ≤5 whose **every** coordinate-unit local minimum returns a triple by the §25 readings over **every** such ring. The reverse target is a bad minimum per code, not necessarily in a common ring. Trapping regions forcing two narrow readings can refute individual codes (§§26–28, PROVED rel. z83 `U_TRAP` §5 and the stated semialgebraic inputs); one predictable denominator alone does not force the other two. PROVED (Herbrand): `IE₁ ⊢ ES` iff finitely many `U`-axioms and a finite menu of term triples over their Skolem symbols hit ES at every `n≥2` in every model of the finite Skolemized suite (coherent whole-tuple choices); for a fixed suite and menu “the adversary wins at `n`” is `E₁` in `n`. Standard missing traces for every finite suite and menu are equivalent to an ES-countermodel of `U+Th_∀(ℕ,+,·,<)`, a stronger demand (a dummy goal separates the two notions in general). Fragments: the `∀E₁` package `IOpen`+normalized gcd/CRT+rational Farey+proper reduction+`DL` does not prove ES (model `T_Π`; this fragment lies in `U`). The larger graph-existence package there, including algebraic floors and Lagrange with no extra induction, lies in `U+Lag`; only `Lag` is not known here in `U`. Separately a host-prime subring of a true-arithmetic model omits ES while closed under nested linear witness queries, Bézout, Farey and digit lifts but lacks `⌊√P⌋`; `IOpen` proves parameter-free successor induction for unary finite-cover predicates (Hilbert irreducibility, `IE1_DECIDER` §13). Specialization lemma (`ES_JUGULAR` D): a unital specialization to integers at an odd square `P=m²>1` preserving the ES identity and, for each denominator, `d=Pw` or `ud+vP=1` (at least one of each) cannot have three positive denominator images. Open tests: the true `∀E₁` sentence `Q₂,₃` (every prime has a square root of 2, 3 or 6) fails in `T_Π`; whether `IE₁` proves it, TS or the supplements is unknown. CONJECTURE `NT(U)` (§15): every finite suite and menu has a standard missing trace; it would give `IE₁ ⊬ ES` and is not established by H.
* **Capped relaxation (`notes/z83/CAP_POINTWISE.md`):** CERTIFIED (82,832 witnesses covering 1,960,153,020 CRT cells; two same-lane engines; Opus regenerated table/witness stream and checked exact triples on 8,962 sampled probable primes and all 19,878 hard primes in `(2·10⁶,1.2·10⁷]`): cap bounds for all 71 primes `11≤q≤379` as least nonresidue, maximum 10, bound 1 at `q∈{11,13,17,19}`; with Mordell, the integral check below `2·10⁶` and Sorenson's unreplayed `L_{379,2}>10²⁵` this gives `e*(p)≤10` for all primes `p≤10²⁵`. PROVED (CRT/PNT): the uncovered profile, not cap failure, has relative density `2^{−71}` in the hard classes. PROVED (T, rel. effective Burgess, Lenstra–Pomerance, BT/PNT, Linnik and z81 P; improved trade z116 `REMDESC` §21): at each hard prime one window with `4x−p` and cap `≪_ε n_p^{1+4α+ε}`, `α=1/(4√e)`. Barriers M, S, N in §6. No bounded cap obtained under a standard conjecture.
* **Additive windows (`notes/z83/G11_OMEGA2.md`, `notes/z83/THIN_DISP.md`):** records and conditional levels in FRONTIER §5; split-modulus, weighted and indicator results in §6.
* **Gap tails and word charts (`notes/z83/BEYOND34_MOMENTS.md`):** I in FRONTIER §5; V, W, T, D, Q in §6. PROVED (note §7, M): count/exception trade-off at subpower witness scales; §11 (rel. z80 tiles): restricted ordered `(★)` count `R_𝒰(p)/M₀(p) → 238447111/317627388` in prime probability on the z80 corner/BC tile union. No `θ>3/4` obtained.
* **`(S)` walk, traps and function fields (`notes/z83/ES_JUGULAR.md`):** A–C in FRONTIER §6, D in the logic digest above; word dictionary (note §5): interior words `r,t≥2`, `rt | p+r+t`, `m=(p+r+t)/(rt)≥2`, sign `(rt/p)`, negative iff 4 divides one of `m, r, t, mr−1, mt−1`; genus-type lines at `m | 24`. PROVED (E, monic function-field model): classification of all-prime residue fibres for monic `A` of degree `k>0`, fixed `n>2k`, large `q` of characteristic ≥5 (exact list and bounds: STATUS §1D); the all-primes large-`q` statement itself is false there (`O_n(q^{n−k})` successes).

**z84 update (2026-12-05, 9 lanes: 5 GPT-6.2 Astra `deep`, 3 Claude Fable 5.2 `best`, 1 Claude Opus `smart` literature scout; 18 substantive cross-lab review reports in `data/z84/xreview/`, incl. independent second audits `REVIEW_IE1_ALGO_OPUS2.md` and `REVIEW_NONCRT_POINTWISE_OPUS2.md`. ES in ℕ remains open.)**
* **Logic — `T_Π` and `T_mix` are not `IE₁⁻`/`U` models; norm-seed `TS` model; `IOpen+(Exp) ⊬ ES` (`notes/z84/IE1_ALGO.md` §§1–11, `notes/z84/LIT_SCOUT.md` §4; R1 Opus + independent `OPUS2`):** PROVED (§§4,9): the `∀E₁` assertion is existence of an LLL-reduced basis in fixed dimensions (also for supplied positive integral Gram metrics); exact SVP/CVP are separate specification gates (§4.1). `T_Π` and `T_mix` fail rank-four Euclidean LLL independently of §8 (inputs in §3 above); the new norm-seed cut also fails, relative to the §§2,8 interface audit, not a replay of z82 §10’s orientation proof. PROVED (§1, same interface): the **positive** `T_Π` package, including full Farey/Thue/reduction, DL and the z81 PA flag, coexists with `¬ES(P)` and any fixed finite Galois number field embedded in `T/PT`. A separate choice gives TS, both positive supplements, all three `Q₂,₃` roots and any prescribed standard **prime** least QNR `ℓ≥5` at `P` (not arbitrary simultaneous field/QNR prescription; cofinally many other primes still fail the global tests). The separate §5 ring realizes global `Q₂,₃`, TS, supplements, all `Th(n)`, rational Farey, reduction and DL with `¬ES(P)`, without algebraic floors; for the restricted repair obstruction see §6 above. §11’s specific Hahn end extension gains BCM but loses Lag, `(Sep)`, Bézout, reduced Farey, internal Dirichlet `2 (5)`, supplied-unit PW and base-2 Fermat/Euler; the `IOpen+(Exp)` corollary is below.
* **Almost-all `R/M₀` record & spike-damped three-fibre minorant (`notes/z84/NONCRT_POINTWISE.md` §§1–9; R1/R2 Opus + independent `OPUS2`):** PROVED (Thms W, F, U; rel. internal unrefereed z80 §§3,4–4.1,5.1–5.3, Weil–Estermann, rational-function Weil, Mertens, Selberg upper sieve): for fixed `ε>0`, `R(p)≥(C₂−ε)M₀(p)` and each middle-letter parity contributes `≥(C₂/2−ε)M₀(p)`, outside `O_ε(π(X)/log²X)` primes `p≤X`; `C₂=6/7+log(15/14)/937500`. U bounds the limsup dyadic prime mean of `R/M₀` by `6/7+36 log(64/63)<1.425`. Prop Q bounds only the recombined chart-O equilateral two-cell error (§5 above); the Pascadi/KSWX comparisons are not inputs to F. PROVED (§§1,4,9; Burgess/Mertens for T₂, W/Shiu/BT for T′): with total weight ≤1 per fibre on all three axes and `𝒞={p^.43≤C≤√p}`, the **shadow** `M₃(𝒞;p)` is `≫_ε(log p)^{2√2−2−ε}` at every sufficiently large `p∈𝔐`. The **actual** `R₃` on those levels is `≫_ε L^{2−2log 2−ε}` for each `C` parity outside `O_ε(π(X)/L^{c(ε)})` primes of `(X,2X]`, `L=log X`; no such pointwise word bound.
* **Capped relaxation & conic root exchange (`notes/z84/CAP_TO_ZERO.md` §§1–9; 2 Opus reviews):** PROVED (§6): the ineffective `U=log q` log-cap record uses an unrestricted root and no GRH; the separate effective trade controls both `m` and cap (inputs and bounds in §5 above). PROVED (§1, `c=1`, `M=4`, prime `p≡1 (4)`): the two conic exchanges reach ES iff the minimum root is **1**; `p/4<x≤9p/16` only locates a stopping coordinate. CERTIFIED at `26881`: squarefree composite → prime `3695474639` → 1; the **prime** seed resists all signed-integral proper secant words and, separately, the z82 pivot group. PROVED (§7): rational cancellation chords and permutations classify positive rational points by `[xyz/h]`; adding a share pivot makes one rational orbit, not an integral supply. Rigidity and the conditional versus unconditional prefixes: §6 above.
* **Literature catch-up (`notes/z84/LIT_SCOUT.md`, 2026-11-20…12-04; Astra cross-reviewed):** Assessment: Sutherland reports statement/kernel checks of all five Alpöge–Claude theorems (Nov 27; unrefereed; Lean FRO/Mathlib Nov 21 verified RH only; no local build). This covers all Dirichlet characters and Dedekind zeta for abelian fields over ℚ by factorization, not by itself general Dedekind/Hecke, Kummer or nonabelian Chebotarev inputs. For the separate Dec 12 checks of Dedekind ERH, integer abc and complex Schanuel see z99 `notes/z99/LIT_UPDATE.md` §1 (Assessment; no general Artin holomorphy). §2 of `LIT_SCOUT` lists vetted Dirichlet-only clauses: the `(PC)` bridge is vacuous (`PC(F,η)` REFUTED z111, `notes/z111/BLIND.md` §1); neither B2 nor ineffectivity disappears by relabelling. PROVED rel. Kovalyov `2611.32205` Thm 3.1, `Z64_UNPROV` and z83’s PA⁻ ES witness bound: `IOpen+(Exp) ⊬ ES` (unary base-2 Exp). Gao et al. `2611.24775` v5: **some rank** fails at each non-prime-power `n>1`, while each fixed `r≥3` has the predicted Davenport constant for sufficiently large `n`. No new direct ES mechanism.
* **Words (`notes/z84/WORD_SIGN.md` §§1–6):** PROVED: Kneser packs distinct small factors under the size **and** order/repair hypotheses, not from their count alone. At 11 there are three outer word-miss cores per hard nonresidue fibre; middle word misses include the all-square case as well as four cores. PROVED (z91, `notes/z91/HEIGHT.md` §10): for hard primes p≡2 or 6 (11), requiring the respective full budgets `p(p+11)/4` and `(11p+1)/4` to miss opposite divisors leaves only `{p mod 11}` in the outer list for `(p+11)/12`, and only the all-square case or `{2,6}` in the middle list for `(11p+1)/12` (prime residues with multiplicity, omitting 1). Under §2’s guards eight non-1 occurrences force an outer-23 **or** outer-11 word (length-seven outer-23 extremizers occur). In each Mordell class the §5 two-window menu gives PC and a non-(★) word at the same window outside `O(X·2⁻ᴷ)` dyadic prime misses (`K` candidates); the sharp void asymptotic uses Dirichlet GRH. CERTIFIED join, relative to the `II₁` lists: `II₁` or a word with a negative outer prime ≤599 suffices for primes `1 mod 4` through `10⁹` and 𝔐 through `10¹¹`; 599 is sharp there. No new whole-class coverage.
* **Budgets (`notes/z84/BUDGET_MULTI.md` §§1–8):** PROVED A–E in their stated scopes (sieve and additive-combinatorial inputs in §0): forced-box programming, exact arbitrary-letter budgets, and the arbitrary/distinct-quotient threshold lines (§4 item 17). Five marks at 91 rescue a relative-density-one subset of the full 31-box failures in the specified progression (FHRSS v1, upper sieve), not every failure. An even-`x` one-anchor hit is short outside a stretched-exponential exceptional set (BV/sieve); the contrasting prefix F is CONDITIONAL on Dickson. CERTIFIED: all 128,671,219 𝔐-primes through `10¹¹` hit this even-`x` test with `k≤703` (one census engine; Opus R1 replayed `segment100G` through `10¹¹`, not an independent full engine).
* **Geometry (`notes/z84/GEOM_LATTICE.md` §§2–7,12–14):** PROVED form dictionary for `p≥5`, Type II continued-fraction criterion and marked theta-curve interpretation (see §0 for the `p≡1 (4)` clauses). Thm 8 (BV and Montgomery’s large sieve): `≪ N exp(−c√log N)` positive integers `n≤N` have `S₁(n)=0`; mean laws in §§6,13 are EVIDENCE. CERTIFIED: 27 `II₁` zeros in 𝔐 through `10¹¹`; the union with `I_q` has the sole zero `3361` among **all** primes `1 mod 4` through `10¹¹` (Prop 7, two class lists and witness checks; engine scopes in §2 above).
* **Sumsets (`notes/z84/SUMPROD_EXPAND.md` §§1–5):** PROVED: `PC ⇒ FC ⇒ hit` at a cell. For fixed distinct `k_i≡3 (4)`, the number of primes `p≡1 (4)` up to `X` missing PC in all `J` windows is `≪_{k_i} X/(log X)^{1+J/2}` (M, upper sieve). CERTIFIED: some FC cell for every odd prime through `10¹¹` and every 𝔐-prime through `10¹²`; PC fails only at `87481,944329,1915201,5410441`. Three-engine PC checks through `10⁸` (odd primes) / `1.9·10⁹` (𝔐), FC through `10⁸` (odd primes); one full C engine at the extended ranges, with independent record/slice checks (§5). `PC⁺` (all primes above `5410441`) and `FC⁺` (all odd primes) remain CONJECTURES.
* **Egyptian descent (`notes/z84/EGYPT_DESCENT.md` §§2–3,6–8):** The finite parity/sign nulls concern two solution censuses (3,018 primes `1 mod 4` through `59,981` and 2,822 𝔐-primes through `1,199,689`; one C enumerator, independent triples through 997). Separately, one BFS on 4,783 primes `1 mod 4` through `10⁵`, 511 𝔐-primes through `2·10⁵` and 18 hard controls finds the 14 barren canonical components in §6 above (CERTIFIED; all 14 independently exhausted; starred distances only upper bounds). Split-and-flip chains at `2521,3361` are search certificates, not a transport theorem.

## 8. Pointers into the repository

* **Start:** `STATUS.md` (curated current results), `WAVES.md` (wave log z44+, newest first), `STATUS_HISTORY.md` (wave headlines through 2026-10-19), `DISCOVERIES.md` (ledger with labels; (J)57–(J)108
  for Waves Z–AC), `CAMPAIGN_SUMMARY.md` (human-readable overview), `PROJECT.md` (original plan).
* **§2 lower tail:** `SINGLE_P_COUNT.md` (pair form, genus split), `BM_CORRECTED_COUNT.md` (M_BM, H⁻_BM, Linnik, numerics),
  `METAPLECTIC_ES.md` (Theorem K), `SYNTHESIS_SPARKS9.md` (level coordinates, BM layer free), `BOARD2_SLATE.md` (five-slice
  constant 45/(8π²), ABH, moving windows), `LOWER_TAIL_ASTRA.md` (forest), `LOWER_TAIL_FABLE.md` (two-target form), board
  memos `~/.pi/boards/20261018-es-lowertail/memo.md` and `…/20261018-es-routes/memo.md` (note: the lower-tail memo's
  five-slice constants are superseded by BOARD2_SLATE; R290 repair: these memos are outside the repository and may be
  unavailable to an external reader — BOARD2_SLATE and STATUS_HISTORY record their outcomes).
* **§3 barriers:** `POINTWISE_SIZE.md` (B1), `reviews/redteam-automorphic.md` §4 and `reviews/redteam-automorphic-2.md` §2–3
  (T1–T8, B2, hatches H-A…H-G), `CONDITIONAL_ES.md` (B3, X_slice), `LONGSHOT_PIGEONHOLE.md` / `LONGSHOT_FIBRED.md` (B4),
  `PARITY_AUDIT.md` (tied modulus), `CLASS_FORCING.md`, `TWO_POWER_LADDER.md`, `SYNTHESIS_SPARKS8.md` (privacy, b = 1 line),
  `JOINT_BUDGET.md`, `SYNTHESIS_SPARKS4.md` (positivity), `SYNTHESIS_SPARKS3.md` (numerator blindness), `AMPLIFY_EXCEPTION.md`,
  `NONCONG_LIFTS.md`, `DISPROOF_AVENUES.md`, `POWER_LADDER_ES.md`, `B2_ACROSS_FIELDS.md`, `ZAREMBA_TRANSFER.md`,
  `FIXED_MODULUS_SHOTS.md`, `UNIT_ORBIT_ES.md`.
* **Sibling bridge:** `ASTRA_BRIDGE.md` (the lattice L_ρ(g): Astra sources (m, 1), Claude shots (2k, Y), ES = intersection;
  PROVED), `LATTICE_MEETING.md`, `HARD_PAIR.md`, `ASTRA_BRIEF_DIRECTION2.md`. The sibling `../erdos-straus-astra` is read-only.
* **Literature:** `LITERATURE_2026.md` (survey to 2026-09-28, claimed proofs and their gaps), `LITERATURE_AUTOMORPHIC.md`,
  `sources/`.
* **Papers** (`paper/README.md`; all internal): `es-threequarter-note` (INTERNALLY PROVED), `vaughan-loglog-note`,
  `es-typei-heegner-note` (Σ f_I ≪ N log²N), `es-mn-short-note`, `sieve-limits-note`, `es-subexp-note`, `es-omega-note`,
  `es-window-note`, `es-coverings-note`, `es-automorphic-barrier-note`, `pointwise-obstruction`, `energy-dnf-note`.
* **Reproducibility:** `verify.py` (lettered blocks re-run reviewers' from-scratch checks), `scripts/` (e.g. `z38_*` for
  BM_CORRECTED_COUNT, `z39_kronecker.py` for Theorem K), `logs/`. Run with `PYTHONPATH=scripts uv run python …`.
* **Wave z58** (`Z58_SUMMARY.md`): `Z58_{WITNESS,FFIELD,AUTOMORPH,MORDELL,LADDER,WILDCARD,STRUCT,STRUCT2,LOGIC,DISPROOF,
  LIT,TRYO,TRYF,TRYF2,TERNARY,CONVF}.md`; cross-model reviews `data/z58/xreview/`; falsifier screens `data/z58/screens/`.
* **Wave z59** (`Z59_SUMMARY.md`): `Z59_{CONV2,CONVO,WALDS,MSPLUS,MSPF}.md`; cross-model reviews `data/z59/xreview/`; data
  `data/z59/<lane>/`; papers changes `data/z59/papers/CHANGES.md`.
* **Wave z60** (`Z60_SUMMARY.md`): `Z60_{LOPEZ,LOPEZT,MS105,MS105T,SIGNED,RAYCLASS,DYNAMICS,TRACE}.md`; cross-model reviews
  `data/z60/xreview/`; data `data/z60/<lane>/`; scripts `scripts/z60_<lane>_*`.
* **Reviews:** `reviews/` (hostile reviews per result), `reviews/agent-reports/` (task reports O1–O279), novelty audits
  `reviews/novelty-audit-2026-10*.md`.

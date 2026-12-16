# REVIEW_BLIND — z111 cross-lab hostile review of the BLIND lane (reviewer RBLIND, Claude Opus; author lane GPT "Astra" + director revision)

Result: Theorem A of `notes/z111/BLIND.md` (adaptive near-full branching inside U beyond a good square prefix) is correct as stated; it refutes the profile hypothesis PC(F,η) of `Z68_PC2.md` §1 for every F,η. **Not ES.**
Verdicts: `31f243ccbd4d602aabe1e1205df9f5bf7da25f15` (initial solver pin) — mathematics ACCEPT, scope REVISE (superseded). **`36f75635c11ec5f2074292146217e1d72e41628b` (final, director revision) — ACCEPT**, with three non-blocking wording notes (§4).
Coverage: line-by-line hand check of §§1–3 of the note (all claims, both pins); independent replay of the catalogue/square exclusion and a finite-level greedy sanity test with my own generator (not the author's code; the author has no proof code); master-file diff `0421c518d..36f75635c` read in full. No Lean. External priority of the method not searched (no network).

## 1. What was reviewed
* Live public files `BLIND.live`, `.leads`, `.ready`, `.done` from 00:44 to 01:29 UTC; my running critiques R1–R3 are in `campaign-z111/BLIND.review`.
* Pins: `git show 31f243ccb:notes/z111/BLIND.md` (01:13, solver) and `git diff 31f243ccb 36f75635c` (01:29, director revision of scope/references plus errata and master corrections). The solver stopped after a provider interruption at 01:26; no other author pin exists.
* Scope: `git diff 0421c518db074e47580d6bcfcd2d5f2c0c8d274a 36f75635c` touches `notes/z111/BLIND.md` (new), `STATUS.md`, `FRONTIER.md`, `WAVES.md`, `OPERATIONS.md`, and errata in `Z68_PC2.md`, `notes/z76/ALPO_TRANSFER.md`, `notes/z78/MASULLO_GRH_SKIM.md`, `notes/z78/MASULLO_GRH_TRANSFER.md`, `notes/z84/LIT_SCOUT.md`. `git diff --check` clean.

## 2. Mathematical audit of Theorem A (both pins; the proof text is unchanged between them)
Checked step by step, no gap found:
1. **Atom catalogue.** The seven rows (I1 `4ad`, f|4a²d+1; I2 `4acf`; I3 `4cdf` split into unit square roots; I4/II1 `4ab`, e|a+b; II2 `4acd−1`; II3 `4ade`) are exactly `notes/z78/WILD_ES.md` §6 = ET Prop 1.9 = the menu defining U in `Z66_UCOVER.md` §1 and PC in `Z68_PC2.md` §1. Per-modulus multiplicity bounds (τ₃, τ₃·2^ω, Σ_{ab=h}τ(a+b), Σ_{ad=h}τ(4a²d+1), II2 at 4h−1) are correct. The high-moment input Σ_{m≤T}N_m^j/m ≪ (log T)^{O_j(1)} is the PROVED, Opus-reviewed `WILD_ES` §6.2 lemma; the note's Landreau-type sketch matches it (the director revision now cites it).
2. **(1)** Σ_{P⁺(m)≤Y} N_m² D(m)τ(m)²/φ(m) ≤ Y^{o(1)}: the smooth-moment extension (exact range log m ≤ log³Y, then Rankin with σ=1/log Y and Cauchy–Schwarz against the 2j-moment) is right; the D-moment Euler product is exp(O((log Y)^{rβ})) with rβ<1, and Hölder closes it.
3. **Potential (2).** At the moment q is next, every ℓ|[u,v] is revealed, live atoms are mutually compatible, so the q-part is exactly D_q²w² and the bound Φ≤1 gives w≤1/D_q. Revealing q multiplies each q|d term's factor D_q/φ(q^j) by 1[match]/(D_q/φ(q^j)), so the conditional mean of the q-dependent budget is J/D_q; Markov gives an exceptional set ≤1/D_q; other terms unchanged; the q-part leaves. Hence allowed measure ≥1−2/D_q and Φ stays ≤1 along the tree. Each atom is decided at its P⁺, so every infinite path lies in U.
4. **Initial cost.** Square draws at ℓ≤B hit a prescribed residue mod ℓ^j with probability ≤2/φ(ℓ^j) (odd), ≤4/φ(2^j) at 2, both ≤D_ℓ/φ(ℓ^j) since D≥8. Both Euler factors in the v-sum (ℓ∤u: 1+D_ℓℓ/(ℓ−1)²; ℓ^k‖u: D_ℓ/φ(ℓ^k)·(k+1+1/(ℓ−1))) were rederived; ∏_{ℓ<q} = q^{o(1)}; the b-sum is q/(q−1)²; dyadic summation gives E Φ_B ≤ B^{−1+o(1)}, so Markov gives the stated proportion of good prefixes.
5. **Consequences.** (1) π with squares ≤B and nonsquares at every later prime lies in U, so it lies in no ET class of any period and has ≥(½−η)π(y) NR coordinates for large y: PC(F,η) false for every F (it resolves `Z68_PC2` §6 O2 and supersedes Cor K's y^{1/5−o(1)}). (2) Coset data: k-th power cosets have measure 1/gcd(k,q−1) ≥ 1/k > 2/(log 3q)^β; only sign/coset data of p are matched, never its residues (the director revision fixed the "finite precision" remark I flagged). (3) For each fixed y and finite F(y), CRT+Dirichlet give a prime p>max(y,F(y)) agreeing with π modulo every period ≤F(y) and at level one through y, so prime-induced profiles also fail PC at each fixed y; nothing is said when y is tied to p.

**Why this is not ES:** U is a set of profinite profiles. Theorem A never produces an integer; every actual prime is pinned to measure-zero data (its exact residues), which the tree cannot prescribe. Consequence 3's p has uncontrolled size. The height-locked question (y a function of p, as in the `ALPO_TRANSFER` §6 bridge with F(y)≤p^{2−δ}) is open. What remains for ES is unchanged: B2.

## 3. Independent computation (RBLIND, not same-engine; finite-level only)
Own Python generator of the seven `WILD_ES` §6 rows (reduced unit classes, I3 roots via `sympy.sqrt_mod`), modulus ≤M:
* Square exclusion: **0 of 41,585** atoms (M=3,000) and **0 of 245,915** atoms (M=12,000) contain a unit square (2-adic: residue 1 mod 4/8 test; odd: Euler criterion). This matches ET Prop 1.6 and confirms the catalogue.
* Greedy, no lookahead (weaker than the potential): random square units for q≤B (1 mod 8 at 2), then a random nonsquare at each prime q≤M avoiding all live atoms ending at q. M=12,000: B=101 and 151 complete for 8/8 seeds; B=31 and 61 get stuck in 5 of 8 runs (at q=47, 71). The minimum free fraction among nonsquares just above B is about 0.2–0.47. This is consistent with "B sufficiently large" and is not a test of the asymptotic constants.
* Earlier leads, verified independently: (i) the reciprocal/profinite-profile algebra (C=4mls−1 divides n+4ml², ns+l and 4ms²n+1; min(h,ml,ls,ms)≪n^{2/5}; even e excluded by (−m/C)=−1) is correct. It is already in the repo as DISCOVERIES (J)26 = `DEPTH_ASPECT.md` Thm 3.1, `STERILE_EXPLICIT.md` §§2–3 and `Z68_PC2.md` Thms A/E/Cor K, and the author retired it. (ii) The Euclidean pairing hit (p+4b=aq, a,q≡3 (4), b=1 or h(b)|(q+1)/4 ⇒ 4/p=1/X+1/y+1/z with d'=b): exact `Fraction` replay at all 109,565 instances over primes p≡1 (4) below 2·10⁵, 0 failures. Correct, but it is an elementary Type-II menu and is not pinned.
Scripts: `campaign-z111/RBLIND-scratch/{lead2.py,cnt.c,cnt2.c,greedy.py}` (outside the repo; e.g. `uv run --offline --no-project --with sympy python -B greedy.py 12000 31,61,101,151 4`). These are sanity checks, not proof inputs.

## 4. Master-file edits (36f75635c) and remaining issues
Checked: STATUS §4 new refutation row (it distinguishes z84 PC); FRONTIER §3 B1 bullet, §4 item 8 sentence, and §7 z68/z76/z84 rows; WAVES z68/z76; OPERATIONS z76; five errata in the `> **Erratum (z111):**` format. All quotes of the old "PC unproved / CONDITIONAL on PC" found by `git grep 'PC(F\|(PC)'` in the masters are updated. None of these edits claims ES or alters the bridge implication itself.
Non-blocking notes:
* (W1) The errata and FRONTIER say a version with "y=(log p)^A, A>1, is untouched". Nothing here touches **any** height-locked version, A≤1 included. Suggest "any version with y tied to p (e.g. y=(log p)^A)".
* (W2) FRONTIER §3 states the bound as ">2/(log(3q))^β", and the note uses D_q=max(8,(log 3q)^β). The FRONTIER form is implied (2/(log 3q)^β ≥ 2/D_q), so it is correct but weaker. Fine.
* (W3) Triage BARRIER-BROAD is defensible because the result extends B1/Haar majorant barriers to infinitely many adaptive dense sign/coset prescriptions against the whole menu. It remains a statement about profiles; BARRIER-SCOPED would also be reasonable. I do not object to the director's choice.
* The threshold in B is ineffective (o(1) constants), and the note says so. Method credit goes to Hough / Balister–Bollobás–Morris–Sahasrabudhe–Tiba distortion; external priority of this application is unchecked.
No outstanding errors. Upgrading the FRONTIER §3/§4 barrier entries in the same commit as the correction is acceptable once both cross-lab reviews ACCEPT. This review is one of them; I did not read the BLIND2 review.

## 5. Leads inventory (public `.leads`/`.live`, final state)
| lead | status | judgement |
|---|---|---|
| 00:44–01:02 reciprocal profile P≡1 off q (+e=0 correction, sparse-S extension) | retired by author | verified; known ((J)26, SE, Z68_PC2 E/K); superseded by Theorem A; nothing lost |
| 00:44/00:55 active-factor descent, Euclidean pairing b=1 or h(b)\|(q+1)/4 | unfinished, unpinned | lemma correct (replayed); no descent across b; F1 respected at b=1 |
| 00:55 k=1 subfamily, binary forms, folding (9601 counterexample, pinned in §0), 2/p+2/p compression | retired | consistent with known (★) zeros; nothing lost |
| 01:09 largest-prime filtration | **pinned as Theorem A** | ACCEPT |
| 01:26 (`.live` only) least index D with pD=tuv−u−v, χ_p(uv)=−1, Farey determinant; "smallest active factor of pD+1 fails at 2521" | unfinished, **not in .leads, detail of the 2521 failure lost** | D=1 is `DEDEKIND_ES.md` Thm 4.5/Cor 4.6 (five slices, λ(p)≤3); D<least QNR via v=1 is elementary. For D>1 the certificate is for pD, not p, which is a B2 re-encoding. Non-reviewed suggestion only, no result |

Reviewer-originated mathematics: none beyond the checks above.

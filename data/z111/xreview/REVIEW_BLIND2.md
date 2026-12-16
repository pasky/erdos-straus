# REVIEW_BLIND2 — second independent hostile cross-lab review of z111 BLIND (Astra-authored; reviewer: Claude)

**ES remains OPEN. Nothing reviewed here proves or disproves ES or any case of it.**

* Reviewed pin: `31f243ccbd4d602aabe1e1205df9f5bf7da25f15:notes/z111/BLIND.md` §§0–3 (the only file changed since
  `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`; 104 lines). Announced in `D/BLIND.ready` 01:13:29 UTC.
* **Final author SHA reviewed: `36f75635c11ec5f2074292146217e1d72e41628b` — ACCEPT (see §6).** R2 was corrected in rev 3 (§3, §5).
* Reviewer: BLIND2, single audit, 01:14–01:27 UTC 2026-12-16. I did not read `D/BLIND.review`, `REVIEW_BLIND.md`, or any
  other review; no private sessions or scratch of others.
* **Verdict: ACCEPT (mathematics of Theorem A and of Consequence 1), with four REVISE-level scope/label items R1–R4
  that are owed before any master-file promotion.** No error found in the proof. Label supported:
  **PROVED rel. ET Prop 1.9 (class catalogue), ET Prop 1.6 + polynomial solvability (square exclusion), Mertens/Euler
  products** — not GRH, not Dirichlet (Dirichlet is used only for the interpretation in Consequences 2–3).

## 1. What is claimed, with quantifiers, and what I confirm

**Theorem A.** Fix 0<β<1. For all B ≥ B₀(β) (ineffective; no numerical onset) and all square-unit prefixes through B
outside a set of relative Haar measure ≤ B^(−1+o(1)): at each successive prime q>B, given any earlier allowed choices,
the allowed q-adic units have measure ≥ 1−2/(log 3q)^β, and every resulting path is in U (no ET Prop 1.9 class of any
modulus). **Confirmed.**

**Consequence 1 (the refutation).** `Z68_PC2.md` §1 line 77: PC(F,η) ⇔ ∃y₀ ∀y≥y₀ ∀π∈Ẑ^× [#{odd ℓ≤y: π_ℓ NR} ≥
(½−η)π(y) ⇒ π in an ET class of modulus ≤F(y)]. Negation needs, for every y₀, one y≥y₀ and one π. Theorem A with a
nonsquare chosen at every q>B (allowed: nonsquares have measure ½ > 2/D_q ≤ ¼) gives a single π∈U with NR count
π(y)−π(B) ≥ (½−η)π(y) for all large y, and π lies in no class at all. So **PC(F,η) is false for every F:[2,∞)→[1,∞)
(indeed with F≡∞) and every η∈(0,½)**. Quantifiers checked against the source definition: correct. This settles
Z68_PC2 §6 O2 (affirmatively: the adaptive construction exists) and supersedes Cor K (y^{1/5−o(1)}) and Thm B(v).

## 2. Independent verification performed

**(a) Catalogue, from the primary source.** I extracted ET Prop 1.9 from `sources/elsholtz-tao-1107.1010.pdf`
(pdftotext, p. 8): I: `−f mod 4ad, f|4a²d+1`; `−f mod 4ac ∩ −c/a mod f, (4ac,f)=1`; `−f mod 4cd ∩ n²≡−4c²d mod f,
(4cd,f)=1`; `−1/e mod 4ab, e|a+b, (e,4ab)=1`; II: `−e mod 4ab, e|a+b, (e,4ab)=1`; `−4a²d mod f, 4ad|f+1`;
`−4a²d−e mod 4ade, (4ad,e)=1`. This equals the z78 `WILD_ES.md` §6 table and the `Z68_PC2.md` §2.1 table (II-2:
f=4acd−1 exactly, hence finite multiplicity τ₃((f+1)/4) per modulus — this is essential; with "f | 4acd−1" the
argument and the square exclusion would both fail). Moduli are 4h (six rows) or 4h−1 (II-2) only. `Z66_UCOVER.md` §1
defines U by exactly these classes; the note's U is the right object.

**(b) Independent enumeration (my own script, not the author's engine).** `D/RBLIND2-scratch/cat7.py 1200`: all seven
rows, all ordered factorizations, actual periods m≤1200, coprimality NOT imposed (non-coprime parameter choices
brute-forced): 34,182 unit atoms (12,388 distinct), 11,720 non-unit discarded, **0 atoms that are a square in
(ℤ/m)^×**, **0 violations** of the per-row multiplicity bounds of §2 (I-1 Σ_{ad=h}τ(4a²d+1); I-4, II-1 Σ_{ab=h}τ(a+b);
I-2, II-3 τ₃(h); I-3 τ₃(h)2^ω(h); II-2 τ₃(h), m=4h−1), and non-coprime I-2/I-3 parameters contribute no unit atom.
Square exclusion in general: ET Prop 1.6 + every n≥1 in a class is solved (`Z68_PC2` Lemma V); a unit-square residue
r≡s² mod m contains an odd integer square (replace s by s+m when m is odd). Agrees with `EXPONENT_COVERING.md` Thm 1.2.

**(c) §2, re-derived on paper.** High moment Σ_{m≤T}N_m^j/m ≪_j (log 3T)^{O_j(1)}: τ₃-type rows by Euler products;
divisor-sum rows via (Σz)^j ≤ τ(h)^{j−1}Σz^j, τ(ab)≤τ(a)τ(b), Cauchy–Schwarz, and dyadic boxes. For τ(a+b) a
trivial majorization by Σ_{n≤4X}τ(n)^{2j} already suffices. For τ(4a²d+1): in the larger variable the polynomial is
4a²x+1 (≤1 root mod each prime power, none at ℓ|2a) or 4dx²+1 (≤2 roots at odd ℓ∤d, none at ℓ|2d), value ≪X³; the
block lemma τ(P(x))^k ≪_k Σ_{b|P(x), b≤X} τ(b)^{O_k(1)} is correct (≤3 prime factors >X; greedy blocks of X-smooth
part, consecutive blocks have product >X, so O(1) blocks; τ submultiplicative); count per b is ≤2^ω(b)(X/b+1). OK.
This matches the statement used in z78 `WILD_ES.md` §6.2 ("some finite high moment"), which BLIND re-proves in weaker
form (no τ(m)^j factor) and does not otherwise depend on (z78 Theorem G itself is not an input).
Smooth extension: range log m ≤ log³Y direct; blocks t<log m≤2t by Cauchy–Schwarz with the 2j-moment and Rankin with
δ=1/log Y (q^δ≤e, product ≪(log Y)^{O(1)}); exp(−t/(2 log Y)) ≤ exp(−t^{2/3}/2) beats t^{O(1)}. OK.
(1): Hölder with r>1, rβ<1; Σ_{q≤Y}D_q^r/q ≪ (log Y)^{rβ}+log log Y, so the Euler product is Y^{o(1)}. N_m is a
nonnegative integer so rounding its exponent up is legitimate. OK.

**(d) §3, re-derived on paper.** Local factors of Σ_v D([u,v])/φ([u,v]): ℓ^e∥u gives (e+1+1/(ℓ−1))·D_ℓ/φ(ℓ^e)
(I recomputed Σ_{j>e}1/φ(ℓ^j)=ℓ^{1−e}/(ℓ−1)²), ℓ∤u gives 1+D_ℓ ℓ/(ℓ−1)²; ∏(e+2)≤τ(u)². Per fixed m=q^a u the cost is
≤ q^{−1+o(1)} N_m² D(m)τ(m)²/φ(m) (one D_q absorbed), so the tail over q>B is ≤ B^{−1+o(1)} by (1). Random square
prefix: a Haar square unit hits a fixed residue mod ℓ^j with probability ≤2/φ (odd ℓ), ≤4/φ (ℓ=2), and D_ℓ≥8, so the
expected post-prefix potential ≤ tail; atoms with P⁺(m)≤B are false by (b). Step at q: all primes <q are revealed, so
the q-part of the potential is exactly D_q²w² (all ordered pairs, incl. diagonal), whence w≤1/D_q; a term with
q^j∥d has conditional expectation (1/φ(q^j))·(φ(q^j)/D_q)=1/D_q of itself, terms with q∤d are untouched; Markov
removes ≤1/D_q; potential is nonincreasing and stays ≤1; every atom of modulus with P⁺=q is either already dead on
its old part or excluded at q. Each atom dies at a finite step; U is closed. **No gap found.** Allowed measure
≥1−2/D_q ≥ 1−2/(log 3q)^β and ≥¾, so signs (measure ½) and k-th-power cosets with k<(log 3q)^β/2 (then q∤k, index
gcd(k,q−1)≤k) can be prescribed. Consequences 2 and 3 are stated with correct quantifiers.

**(e) Controls replayed.** `scripts/z76_alpo_transfer.py` under the stated limits runs; 8/131, 8/241 have no sorted
solutions; 9601 prime, 4·13·185=9601+19, (−52)⁻¹≡4 mod 19, pow(13,4800,9601)=9600, pow(601,4800,9601)=1. These are
scope controls only, as the note says.

**(f) Toy falsifiers at small scale (reviewer-originated, DATA only, not proof inputs; truncated catalogues).**
* `D/RBLIND2-scratch/toy2.py 1200 B P X` (integers n≡1 mod 8, QR at odd primes ≤B, fixed sign at every prime in
  (B,P], tested against all atoms of period ≤1200): B=7, P=43, n<2·10⁸: NR tail 754 candidates, **0 uncovered**;
  QR tail 2353 candidates, 1974 uncovered = exactly the number of squares s² with (s, 43#)=1 (so every non-square
  candidate is caught). B=23, P=53, n<4·10⁸: NR tail 386 candidates, **0 uncovered**; QR tail 2796, 2674 uncovered.
  So at B=7 and B=23 an all-NR tail is fully caught already by periods ≤1200. This does not contradict Theorem A
  (B≥B₀ ineffective, good prefix required) but shows that "sufficiently large B" is essential, that the onset is far
  beyond any range where integers can be inspected, and that the theorem says nothing about small B.
* `D/RBLIND2-scratch/wq.py 60 q…` (the mechanism of §3 at one prime: all atoms of period q·u, u≤240, random
  all-square prefix s² below q, 40 samples): truncated w_q (with multiplicity) has mean 2.09, 1.12, 0.79, 0.144,
  0.126, 0.068, 0.036, 0.021 at q=103, 251, 503, 1009, 2003, 4001, 8009, 16001, i.e. q·w ≈ 150–400, roughly flat:
  the largest-prime gain q^{−1+o(1)} is visible, with a large constant (truncated w_q first drops below 1/8 near
  q≈2000; the untruncated sum is larger). In all 320 samples every live excluded residue is a nonresidue at q
  (assert), as square exclusion demands. Truncation means this is a lower bound on w_q and only a direction check.

## 3. Required revisions (R) and remarks before promotion

* **R1 (AGENTS §3/§5, label propagation).** Triage REFUTATION with "STATUS delta: none" is incomplete: the note must
  list the master/historic quotes that need a label change if accepted. My inventory (`git grep 'PC(F\|(PC)'`):
  - `FRONTIER.md` §7 lines 2698–2701: "**PC(F,η) and log F(y) ≤ c_η√y** … imply ES", "PC is unproved", "not a no-go
    for dense many-prime (PC)" → PC(F,η) (profinite form) is **REFUTED for all F,η**; the two bridges are true but
    vacuous; the parenthesis "not a no-go" must go. Also line 2775 ("still CONDITIONAL on unproved `PC(F,η)`") and
    line 2833 ("the `(PC)` bridge still requires **both** `PC(F,η)` … and …").
  - `WAVES.md` z68 lines 412–413 "(PC) with log F(y) ≤ y^{1/2−ε} gives eventual ES" and z76 line 341 "still
    CONDITIONAL on unproved `PC(F,η)`" → mark hypothesis false (z111).
  - `OPERATIONS.md` line 95 "`PC(F,η)` AND eventual `log F(y)≤c_η√y` … imply eventual ES" → same.
  - `STATUS.md`: no quote of PC found (lines 68, 224 cite ALPO_TRANSFER Thm G/§7 only); whether a §4 line is owed is
    the director's call under the "would a reader be misled" test — I think one short §4 line is warranted because
    FRONTIER advertised the bridge as a live conditional route.
  - Errata (old notes, marked errata only): `Z68_PC2.md` (headline, §1 PC, Thm B(iii)–(v), §5, §6 O2),
    `notes/z76/ALPO_TRANSFER.md` §6 (+ §0 Scope "strengthened conditional (PC) implication"),
    `notes/z78/MASULLO_GRH_SKIM.md` lines 49, 60 ("PC(F,η) remains unproved and required"), `notes/z84/LIT_SCOUT.md`
    where it restates the bridge. `Z66_UCOVER.md` Theorem T is strengthened, not contradicted.
* **R2 (scope of what is refuted; CORRECTED 01:27 UTC — my first version of this item was wrong).** I originally
  wrote that the restriction of PC to prime-induced profiles is not refuted. **That is false.** For a fixed y and any
  finite bound F(y), the test "NR count at ℓ≤y ≥ (½−η)π(y) and in no class of modulus ≤F(y)" depends only on π modulo
  M = lcm(8·∏_{ℓ≤y}ℓ, all m≤F(y)), i.e. it is clopen. Theorem A's all-NR path π satisfies it for every large y; π mod M
  is a unit; by CRT + Dirichlet there are primes p ≡ π (mod M) with p > max(y, F(y)). Such p has the same signs at
  all odd ℓ≤y (p≠ℓ) and, since p∤m, its induced profile (π_q=p for q≠p) is in a class r mod m, m≤F(y), iff p≡r (mod m),
  which fails. So **PC(F,η) fails also on prime-induced profiles whenever p is free at fixed y**, for every finite F
  and every η∈(0,½) — exactly the note's Consequence 3 ("given a path and finitely many classes, infinitely many
  primes avoid them"), which I under-read. Checked by me on paper; relative to Theorem A and Dirichlet.
  What is **not** refuted is only the **height-locked** condition, where y is tied to p, e.g. y=(log p)^A with A>1 and
  moduli ≤F(y)<p (resp. ≤p^{2−δ} in ALPO §6): there M≈e^{y} is far larger than p and Dirichlet/CRT cannot place p.
  This is the MF-type form that the proofs of `Z68_PC2` Thm B(ii)–(iii) and ALPO §6 actually consume. Nothing here
  asserts that any prime avoids **all** periods (that would be an ES counterexample; none is claimed or implied).
  Requested note edit: §0 Scope should state both halves — (a) PC(F,η) is false profinitely **and** for primes at
  fixed y with any finite F; (b) the height-locked y=y(p) statement is untouched and remains open, ES/MF-strength.
* **R3 (Result line precision).** "Every pattern of quadratic signs beyond a fixed initial interval" should read:
  for every B≥B₀(β), with a suitable (almost every) **all-square** prefix through B. B₀ is ineffective; add that the
  result does not address small B (e.g. the `Z66_UCOVER` K-question, B=7; cf. §2(f)).
* **R4 (BARRIER-BROAD scope, if the director uses it).** Exact barrier: no statement of the form "local conditions of
  Haar measure >2/(log 3q)^β at each q>B (even adaptive, even the exact Legendre signs/k-th power cosets of a real
  prime) force membership in an ET class" can hold on Ẑ^×. It does not constrain arguments that use the residues of
  one integer at all moduli simultaneously (Consequence 3). Technique attribution to Hough/BBMST is appropriately
  hedged; no novelty claim to check.
* Minor: §2 "≪X⁴" is ≪X³ (harmless); "at most two roots mod each prime power" should say "of the relevant
  polynomial 4a²x+1 / 4dx²+1" (true there, false for general quadratics); the bound exp(O((log 3Y)^{rβ}loglog)) is
  a harmless overestimate.

## 4. Coverage and limitations

* Independent: paper re-derivation of every inequality in §§2–3; primary-source read of ET Prop 1.6/1.9; own
  enumeration to period 1200 (catalogue shape, multiplicity bounds, square exclusion); definition/quantifier check
  against `Z68_PC2.md` §1, §4, §6 and `ALPO_TRANSFER.md` §6; master-quote inventory.
* Same-engine: only the scope controls in §2(e).
* Limitations: one reviewer, one short pass (~13 minutes); the moment bounds are asymptotic with unspecified constants and were
  checked by argument, not numerically; no Lean; I did not re-prove ET Prop 1.6 or the completeness of Prop 1.9
  (taken as the definition of U); the "≥1−B^{−1+o(1)}" proportion and the role of β were checked only as stated.
  This is a statement about the profinite set U and, via Dirichlet, about primes avoiding any **finite** set of
  classes; it is **not about ES** and exhibits no integer or prime outside all classes.
* Outstanding: R1–R4. Not blocking the mathematics; blocking unqualified promotion.

## 5. Explicit verdict on the pin (rev 3, 01:27 UTC)

**Pin `31f243ccbd4d602aabe1e1205df9f5bf7da25f15` (`notes/z111/BLIND.md` §§0–3): ACCEPT.** Theorem A and Consequences
1–3 stand as audited in §§1–2; label PROVED rel. ET Prop 1.9, square exclusion, Mertens (Dirichlet for Consequences
2–3 and for the prime form in R2). The R2 correction above changes **my** scope remark, not the audit of the pin: the
note's own Consequence 3 was right and my first R2 understated the refutation. Refuted: PC(F,η) for all F, η, in the
profinite form and in the prime form with p free at fixed y. Not refuted, still open: height-locked forms
(y=(log p)^A, A>1). Not claimed: any prime or integer outside all ET classes; anything about ES. R1, R3, R4 and the
§0 Scope wording of R2 remain owed before master-file promotion.

## 6. Final scope review of the director revision (rev 4, 01:31 UTC)

**FINAL author SHA `36f75635c11ec5f2074292146217e1d72e41628b`** (branch `campaign/z111-blind`; one commit on top of the
audited `31f243ccbd4d602aabe1e1205df9f5bf7da25f15`). **Verdict: ACCEPT**, no outstanding items from this review.

Checked: full `git diff 31f243cc 36f75635c` (10 files, +35/−20; `git diff --check` clean). I read no other review.

* **Mathematics unchanged.** `notes/z111/BLIND.md` §§2–3 differ only by `≪X⁴ → ≪X³` and an added ET Prop 1.6
  pointer. Theorem A's display now reads `1 − 2/D_q, D_q = max(8,(log 3q)^β)`, which is exactly what §3 proves
  (w ≤ 1/D_q plus Markov 1/D_q) and implies the earlier form. My audit of §§1–3 in §§1–2 above carries over verbatim.
* **R1 (master/errata inventory): done.** Every quote in my inventory is relabelled: `FRONTIER.md` §7 (z68 entry, now
  "PC(F,η) REFUTED for all F,η … implications are vacuous"; the "not a no-go for dense many-prime (PC)" Assessment is
  gone), the z76 and z84 entries; `WAVES.md` z76 line 341 and z68 lines 412–413; `OPERATIONS.md` line 95; new
  one-line `STATUS.md` §4 entry (STATUS is 243 lines ≤ 250). Marked `> **Erratum (z111):**` blocks added to
  `Z68_PC2.md`, `notes/z76/ALPO_TRANSFER.md`, `notes/z78/MASULLO_GRH_SKIM.md`, `notes/z78/MASULLO_GRH_TRANSFER.md`,
  `notes/z84/LIT_SCOUT.md` (errata only, as AGENTS §2 allows). `git grep` at the final SHA finds no remaining
  "unproved PC" / "PC is unproved" / "requires both PC" wording in README, STATUS, WAVES, FRONTIER, paper/README,
  OPERATIONS. §0 STATUS delta is no longer "none".
* **R2 (scope, as corrected in §3 above): done.** §0 Scope, Consequence 3, the FRONTIER z68 entry and all errata state
  both halves: PC(F,η) fails on profiles and, at fixed y with finite F(y), on prime-induced profiles with p
  unrestricted (CRT + Dirichlet, p > max(y,F(y)), size of p uncontrolled); the height-locked test y=(log p)^A, A>1, is
  untouched. The new Consequence 3 argument (match the path to level one at odd ℓ≤y and modulo every period ≤F(y)) is
  correct and is the one I re-derived. Nothing asserts a prime outside all periods.
* **R3 (Result line): done.** "For each sufficiently large B a suitable all-square prefix through B …"; Scope says no
  bound on the threshold and "no conclusion at B=7"; Consequence 2 now says that through B only the signs of p are
  matched (the misleading "any fixed finite precision" sentence is removed).
* **R4 (barrier scope): done.** New "Barrier scope" paragraph in §1, FRONTIER §3 entry (under B1) and §4 checklist
  item 8 sentence, all with the exact hypothesis (adaptive local sets of measure >2/D_q resp. >2/(log 3q)^β past a
  large all-square prefix; all seven families, every period) and the exclusion "no assertion for the residues of one
  size-constrained prime". The added pointer `Z55_HCF.md` C3.3 exists and is an apt smaller-menu precedent.
* **Labels.** PROVED rel. ET class description + square exclusion, Mertens, z78 §6.2 moment (re-proved), Dirichlet for
  the finite prime realizations; no GRH. "Not ES, no failing integer" is stated in §0, STATUS §4 and every erratum.
* Non-blocking observations: no z111 `WAVES.md` entry yet (belongs to the wave export, not to a §5 correction); the
  FRONTIER z68 entry no longer carries the "1/2<c<1 would give X^{c+o(1)}" remark (moot, since the hypothesis is false).

Coverage and limitations are as in §4; this final pass was a diff/scope review only (no new computation).

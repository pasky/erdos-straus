# REVIEW_RELAY_OPUSE — independent hostile Opus review of z129 RELAY §4 at `f684a1d91`

Reviewer: Claude Opus (Pi side agent z129-rrelaye), another lab than the author (Astra). Object: `git show f684a1d91:notes/z129/RELAY.md`.
The diff `a25cbebb2..f684a1d91` touches only that note (+51/−2). It adds the §0 Result/Label/Triage/STATUS delta for §4 and §4 itself. No scripts or data were added.

**Verdict: ACCEPT-WITH-FIXES** for §4 (supply and sharpness). No CLAIMED proof of ES. I found no major flaw and no counterexample.
**Triage: RECORD candidate (§1D), not HEADLINE.** The §0 "HEADLINE candidate" should be downgraded (F2).

## 1. What I checked and how

### 1.1 Admissibility (necessity, valuations at 2, zero marks)
* Hand check. Multiply 4/p=Σ1/x_i by l^e and reduce mod l. At odd l with e>0, one unit cannot vanish, so the maximum occurs ≥2 times; (0,0,0) is unconstrained. At l=2 the number of maximal slots must be even, so exactly 2 for e>0. For e=0 three odd terms sum to an odd number against an even left side, so (0,0,0) and (e,e,e) are excluded at 2. The note's condition is exactly this. ✔
* Replay: all ES solutions (divisor method `(ky−px)(kz−px)=(px)²`, identity asserted) for all 428 primes 5≤p≤3000. Every solution satisfies admissibility at every prime l≤64, l≠p. No violation. ✔

### 1.2 The identity and exact columns (5)–(6)
* `C m=pj+d`, `m=4Gdj−1` ⟺ `1/(GdC)+1/(pGdj)+1/(pGCj)=4/p` (expand: `pj+C+d=4GdCj`). `4x=p+k` with `k=(p+4Gd²)/m` was checked by hand. The ordering x<y<z is strict (`C<pj`, `d<C` for `p>Z^100`), so columns are unambiguous. The triple is Type II for every odd p. ✔
* With `G=Ag`, `d=Da`, g and a prime to 6P, and (6): `v_l(x,y,z)=(α+δ+β, α+δ+ι, α+β+ι)` with `α=v_l(A)`, `δ=v_l(D)`, `β=v_l(B)`, `ι=v_l(J)`. The encoding (min→A, excess→D/B/J for slots 12/13/23) is a bijection onto admissible columns, including (e,e,e) at odd l and (0,0,0) at odd l. `ADBJ=∏l^{e_l}`≤height and `P`≤height. ✔
* `m=sr` is automatically a unit at every l∈S (s prime to 6P, r>Z prime). That is why `b₀j−1` must be a unit, and the forbidden-class bookkeeping is right.

### 1.3 Local counts (every case done by hand)
* l|J: `j=l^e·unit` gives l−1 classes mod l^{e+1}. The fraction is `1/l^e` (l∤b₀) or `(1−1/l)/l^e` (l|b₀). `pj+d≡d` is a unit since l∤Da. ✔
* l|B: `j≡−d/p` mod l^e, not mod l^{e+1}. `b₀j−1≡−(p+4Gd²)/p`, so the g-restriction is exactly what is needed. It is automatic at l|2A. ✔
* The other cases give `1−1/l` (l|D), `1−2/l` (l|A only: 1/3 at 3, and impossible at 2 but inadmissible there), and `1−3/l` (column (0,0,0), l≥5). At 3 with column (0,0,0) the classes 0, −d/p and 1/b₀ would exhaust Z/3. The imposed `p+4Gd²≡0 (3)` makes `−d/p≡1/b₀`, leaving exactly the class `j≡−1/b₀` (one of the two available). ✔ At 2, l∤BJ forces 2|D and odd j works. ✔
* The g-restrictions omit or fix one unit class at odd l|P. They are compatible with the class mod s by CRT (s prime to P). The loss is `≫∏(1−1/(l−1))/2 ≫ (log L)^{−O(1)}`. ✔
* Size budget: `P,BJ≤Y=U^α`, `BJP≤Y²≤L^6` iff α≤3, `q=4AgDaBJP≤Z^{.05}<Z^{.11}`. The BV level and the multiplicity claim "g a = q/(4ADBJP) determined" hold when q is taken as the product, not the lcm (fine, since classes lift). ✔
* Disjointness at fixed r: `4Gd²<r` is recovered; dividing by `4AD²` gives `g a²`, whose squarefree part is g; then s≡−r^{−1} mod 4Gd with s<4Gd, and then j. ✔

### 1.4 Mean, moment, transfer (inherited §§2–3; spot checks only)
* Scale: Σ_s 1/s · Σ_a 1/a · Σ_{g≡c(s)} 1/g ≈ L³, times `log2/φ(4AgDa)` and the lift fraction `1/(BJ)`, gives `L³/(ADBJ)` up to logs. This matches (4) with D→ADBJ. ✔
* Bernstein moment: `b≍U^{(3−α)/4}` up to logs, and `J_mom=U^{(3−α)/4−η}`, so `J/b, J²/b²→0`. Markov gives `e^{−3J}`. The union is over `U^{O(1)}` prescriptions. Transfer: `Z^{O(J)}=exp(O(U^{1−η}))=H^{o(1)}`. The centred summands `T_i(p)(1[p≡c_i (r_i)]−1/r_i)` have period `≤Z^{O(1)}` (the small-test period in §4 divides `sBJP`, times `rad B`). ✔
* Λ_max must hold at all digit configurations; the note imposes p a unit mod P. Λ≥b is needed only at primes. ✔
* The squarefree count (error `O(√V τ(N))` against main `V/s·φ(N)/N`), the BV plus BT Cauchy step and the four-s moment were read and found plausible. I did **not** re-derive every constant of the `ΣT(q)²/φ(q)≪L^{O(1)}` step.
* Consistency check: at α→0 the exceptional exponent →3/4, equal to the internally proved E(N) record, not beyond it. This is consistent with the Scope disclaimer.

### 1.5 Hunting a forced coincidence or a congruence obstruction (the main falsifier attempt)
A global reciprocity obstruction to some admissible prescription on a residue class of p would refute the supply. Such an obstruction cannot coexist with the CRT/integer transfer: Jacobi reciprocity also holds at composite inputs, so the model count would see it. I still tested numerically:
* At p≤3000 (Type II, all solutions) several height-6 prescriptions were missed by **every** prime of one class mod 24. For example (2:(1,1,0), 3:(1,1,1)) missed all 53 primes ≡7 (24), and (2:(1,0,1), 3:(1,1,0)) missed all 56 primes ≡5 (24).
* I resolved these with the §4 family itself, searching `Gdj≤6000` at 800 primes in (10⁵, 1.093·10⁵]. **Every** admissible prescription of height ≤24 was hit in **every** class mod 24, mod 5 and mod 7. Two height-24 never-hits ((2:(3,3,0),3:(1,1,1)) in class 13 and (2:(3,3,1),3:(1,1,1)) in class 23) were found by a targeted search (`gaj≤3000`, 15 primes each), one hit each. Earlier small-p zeros such as 2437≡13 (24) with (615, 73110, 599502) are finite-size effects.
* Coverage: heights ≤64 at p≤3000 (exhaustive); constructive search only at ~10⁵ (incomplete by design). No asymptotic test of `(log p)^3`; at p≤3000 the observed F is 2–6, which is uninformative.

### 1.6 Upper bound (sharpness) via Elsholtz–Tao (audited)
* ET Thm 1.1 (as quoted in the repo, e.g. `EXCEPTIONAL_MN3.md:41`) gives the mean `f(p)≪V³ log V` over primes. By Markov, `f≤V^{3+ε/4}` outside `o(π(X))`. ✔
* SCARCITY §2 (Opus-reviewed) gives `τ(x)≤V^{B′}` for every denominator `x≤Cp`, `p∤x`, outside `O(X/V^A)` primes. The least x is `≤3p/4`, so `ω(x)=O(log V)`. ✔
* Incidences: `≤V^{3+ε/4}·O(log V)` against `≫V^{3+ε/2}/log V` primes in the window. So some l never divides any least x, the column (1,1,0) at l (height l) is missed, and `F≤2V^{3+ε/2}≤V^{3+ε}`. `F₂≤F` holds since the Type II-missed set is larger. ✔
* Alternative: ARTIN (16) (`R|x` on `≪XL^{2+o(1)}/R` primes) plus Markov gives the same bound. The note says so correctly.
* Cross-consistency: §4's lower bound with columns (b,b,0) at the first n primes reproduces the **lower** half of ARTIN Thm P, `D_b/H₀→3/b`, with exact spare valuations. ARTIN's `P_b=(log p)^{3/(b−1)}` is a max-statistic and does not conflict with F. ✔

## 2. Required fixes (by location)
* **F1 (§0 Label (§4)).** "PROVED rel. §§2–3's analytic inputs" leans on sections whose own Review line is "none". Name the external inputs: BV (maximal endpoint), BT, Mertens, the divisor bound, the elementary squarefree count, Bernstein/Markov, and **ineffective** (via BV). Record that §§2–3 had spot checks only in this review (§1.4).
* **F2 (§0 Triage, STATUS delta).** This is an almost-all distributional theorem about solutions, not a new theorem about ES: **RECORD candidate**, not HEADLINE. Prefer **merging** it into the existing §1D "Repeated factors (z120 ARTIN §7)" item rather than adding a row, since §4 recovers ARTIN's D_b lower bound. The delta must say "in probability over primes in (X,2X], ineffective, Type II, sorted slots, exact columns at a finite S∌p", and "cross-review owed" until a second review.
* **F3 (§4 notation).** J is both the arithmetic factor and §3's moment parameter (acknowledged but avoidable). B is both the slot-13 factor and the absolute log exponent in (4). e is both `e_l` (column maximum) and the B/J excess exponent in the local bullets. Rename the excess exponent (e.g. `ε_l=e_l−min`) and the log exponent.
* **F4 (§4 Theorem).** State that the exception bound already includes the union over all `U^{O(1)}` prescriptions of height ≤U^α and the discarded `p≤Z^100`. State that α<3 and η are fixed.
* **F5 (§4 supply, "Exactly the prescribed columns result").** Add the one-line valuation formula `v_l=(α+δ+β, α+δ+ι, α+β+ι)` and note that strict x<y<z makes sorted columns unambiguous. Note that m=sr is automatically a unit on S, which drives the `b₀j−1` constraint.
* **F6 (§4 local bullets).** In the (0,0,0)-at-3 case, state that the surviving class is unique (the fraction is 1/2 of the available classes). At "l|A only" with 1−2/l, make explicit that l=2 is excluded by admissibility.
* **F7 (Review line).** Cite this file.

## 3. Not checked
I did not re-derive in full the constants of the T(q) Cauchy argument and the four-s moment in §2. I did not check §1's CHARGE minimality, the §3 adaptive continuation or the F1–F4 screen table beyond reading. ET Thm 1.1 was taken as quoted in the repo, not re-read from the source. The side remark about `paper/es-mn-short-note.tex` (4A/p) was not checked. No priority search was made.

Replay: scratch `/tmp/tmp.eAjAHNhHlM` (`cols.py` exhaustive p≤3000, H≤64; `ex2.py`–`ex4.py` constructive searches near 10⁵). Each run was under 1 GB and under 40 s, one process, using `uv run --offline --no-project`.

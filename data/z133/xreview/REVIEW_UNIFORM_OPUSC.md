# Hostile cross-lab review C: `notes/z133/UNIFORM.md` §§3–6 at def434d3b

Reviewer: Opus (Claude), side agent z133-runiformc. Author lane: Astra (GPT). Object: `git show def434d3b:notes/z133/UNIFORM.md`.
The diff `21e9cf5a8..def434d3b` touches only this note: it adds §§3–6 and makes three cosmetic edits in §1 (`λ=λ₁/q`, `C_*`,
the definition of `ℰ_d`), none of which changes an estimate. It adds **no scripts or data**, so nothing could be replayed. §§0–2
were reviewed at 21e9cf5a8 by `REVIEW_UNIFORM_OPUS.md` and `REVIEW_UNIFORM_OPUSB.md` (both ACCEPT-WITH-FIXES, committed in
parallel with def434d3b). As instructed, I take HN (EFF) (`paper/es-typei-heegner-note.tex` App. A, Thm A:eff) as a scoped
black box.

**Verdict: ACCEPT-WITH-FIXES.** No FATAL or MAJOR flaw. The arithmetic assembly (§4), the large-c bound (5), the m-thresholds,
the `p|m` correction and the density/transition corollary (§5) are correct as stated, relative to the inputs named. The fixes
concern label/footing wording, one stale §0 field, one inherited ineffectivity gloss, and errata to propagate at export. No
CLAIMED proof of ES; nothing here bears on an individual prime (F1–F4 screens correctly stated).

**Triage: RECORD (candidate confirmed).** With reviews A and B this gives cross-lab coverage of §§0–6. It upgrades STATUS §1A
"Matching lower side CONDITIONAL on (SEL_m)" to PROVED relative to the same internal, unrefereed HN (EFF)/(B1)–(B5)/TTL3 chain
as the m=4 row (STATUS l.45), plus MN4 §§1–3, MN3 Prop 2.3/Thm L′, MN2 Prop 3.2/Lemma 3.5, ET Thm 7.1, Drappeau Prop 4.7,
BT, PV, Weil and Shiu. "Sharp order" additionally needs Thm U, which is ineffective. No published record is improved (the
statement does not appear in PW v2 or the Math Notes statements as quoted; I did not search further), so one cross-lab review
meets the AGENTS §3 gate. HN's "needs expert scrutiny" caveat is inherited.

## 1. Line-by-line checks

### 1.1 §3: the spectral interface (re-derived; this largely re-verifies MN4 §§2.1–2.5, PROVED there, R117)
* **Functionals.** For `[f,2ta,te]`, `cB/2−U = cta−f = macd−f = p`. For `[e,2ta,tf]`, `cB/2−V/t = cta−f = p`. ✓
* **Cusp widths.** For a cusp `a/r` of `Γ₀(M)`, `w=M/(M,r²)` and `r²w=lcm(r²,M)` is divisible by `M`, hence by `q²`, so `q|rw`
  (q squarefree). The stabiliser generator `[[1−arw, a²w],[−r²w, 1+arw]]` has both diagonals `≡1 (q)`. It therefore lies in
  `G_{M,q}` and has `χ=1`: every cusp is singular for every even χ. ✓ The index `h_q=φ(q)/2` (q odd, >1) is correct.
* **Content and class numbers.** `(f,ta)=1` makes the content 1 or 2. Content 2 forces f even, hence `ta²` odd, hence t, a
  odd and `disc/4=−t≡1 (4)`, i.e. `t≡3 (4)`. Since `t≥4`, `t≥7`: there is no disc −3 unit issue. ✓ The one-orbit-per-class
  argument is the one in MN4 §2.5. ✓
* **Local density.** `ν=(ℓ−1)/(ℓ(ℓ+χ))`, and `|SL₂(𝔽_ℓ)|ν=(ℓ−1)²(ℓ+1)/(ℓ+χ)`, which equals `(ℓ−1)²` or `ℓ²−1`, both
  `≤ℓ²`. ✓ The density lies in `[1/ℓ−2/ℓ², 1/ℓ]` (§4 item 4). ✓
* **Drappeau.** I checked the source PDF (`sources/o116/drappeau-1504.05549.pdf`, Prop. 4.7 (4.23)–(4.25)). Its majorant is
  `O_ε(T²+q₀^{1/2}μ(a)N^{1+ε})‖a‖²` for both signs, and the full continuous integral is included. With `μ(∞)=1/M` this is the
  bound the note quotes. ✓
* **Reflection.** The note says `u(z)↦u(−z̄)` preserves χ, which is correct. HN:1061–62's parenthetical
  "(or reflection and replacement of χ by χ̄)" is the slip; HN:1872 is right. The slip is harmless, because Drappeau covers both
  signs. TTL:243 states the same slip.
* **`q^{−1/2}λ^{−ε}≪F'^ε`.** `λ^{−ε}=(qF'/A)^ε` and `A≥1`, so this holds for `ε≤1/2`. ✓
* **(SEL_m) alternative, recomputed.**
  * The first ordinary term gives `q√m(D/A)^{1/2}(1+λ)^{1/2}≤q√m N^{−δ/4}`.
  * The second gives `q^{3/4}N^{ε₁/2}F'^{1/2}/A≪m^{1/4}q^{3/4}N^{ε₁/2−δ/4}A^{−1/4}`, which is negligible since `A≥N^{.3}`.
  * The range extends to `q≤N^{1/16}`: `q√T≤N^{1/16}·m^{1/4}N^{1/4}≤N`. With `Q=N^{δ/16}` the relative remainder is `N^{−δ/8}`,
    which is MN4's κ=1/4 bookkeeping. ✓

### 1.2 §4: reduction and assembly
* **Type I reduction**, re-derived by hand:
  * `yz(mx₁−1)=px₁(y+z)` with `p∤yz` gives `p∤x₁`.
  * Each reduced coordinate divides the product of the other two, which gives `(ab,ac,bc)`.
  * `mdabc=c+p(a+b)`, `c|a+b`, `bf=pa+c`, `c·ef=c(ma²d+1)`, `mabd=pe+1` and `f≤p+2≤2p`. ✓
* **Large c, bound (5).** Re-derived. BT in c needs `(f,mad)=1` (`f|ma²d+1`) and `mad≤3N^{1−η}`, so the denominator is `≥ηL`.
  Then `1/φ(mad)≤g(a)g(d)/(φ(m)ad)` and one class per f give `N/(Lφ(m))·(5)`.
  * The expansion `g(a)=Σ_{r|a}μ²(r)/φ(r)` is correct.
  * The exponent-30 conditions hold: `KU²≤KV²≤V^{30}` when `V≥U` and `V≥K^{1/28}`, and `KV≤U^{29}` otherwise.
  * MN3 Prop 2.3 carries `φ(K)/K≤h` in both cases.
  * Exceptional V: `O(log K+log L)` per U, each costing `hL(1+log 2K)`. After the weights this totals `hL²(log m+log L)²≪hL³`,
    using `log m≤5log L`.
  * Tiny boxes: `u,v≪K^{1/28}`, `τ≪K^{1/20}`, and harmonic summation gives `≪K^{1/10}`. The weighted sum is
    `m^{1/10}Σr^{.2}s^{.1}/(rsφ(r)φ(s))≪L^{1/2}`. ✓
  * Hence (5) holds, and the large-c range costs `≪NL²/m`. ✓
* **What (4) adds over MN4 Thm 4.1.** MN4's term `Nm^{−.35}/L` exceeds `NL²/m` exactly when `m>L^{3/.65}≈L^{4.62}`. Dropping it
  is a genuine (slight) strengthening on `L^{4.62}<m≤L⁵`, but it was already available from MN4 §3.4's own intermediate
  `Nm^{.014}/(Lφ(m))`, as the note says. The term `L log²m≪L(log L)²` was always absorbed. So this is bookkeeping, not new
  mathematics. Fine.
* **Items 1–6** were checked against MN4 §§3.1–3.5 and §4:
  * The exponent constraints give `α≥1/3−O(η)≥0.30`.
  * Item 3: `2^{ω(m)}/F'`, `F'log D/D≤L^{−19}`, `L^{14}D^{−1/4}≤L^{−11}`, the PV tail and `m^{1/6}log/√D` are all `o(h)`, because
    `h≫1/log log L` on `D,F'≥L^{100}`.
  * Item 4: `g(2mcd)≤2g(m)g(c)g(d)`, `Σ_{c≍C}g(c)≪C`, and `h·g(m)=1` give `(N/m)L` per layer.
  * Item 5: `Q²√m A/D=√m N^{−δ/2}` and `QN^{−1/2+3η₁}≤N^{−5/12+4η₁}`.
  * (b5) with `k'>k/2`: `Σ_{k}Σ_{k'>k/2}1/k'≪L` per c-block.
  * Item 6: `δ≤1/3` gives `D≥(N^{2/3−η}/m)^{1/2}≥N^{1/4}`, and `Σ_{j,k≤L}1/max(j,k)≪L`.
  * The §2 strip `δ<w`: `(N/m)L·log L·(wL+1)≪A₀(N/m)L²`, with j=0 by the trivial c-count `hADL·g(m)`.
  * The fixed-d Selberg weights depend on d (sieving `ℓ∤2mcd`). This is harmless because (1) bounds `Σ_d|E_d(q)|` with
    absolute values and `|λ_q^{(d)}|≤1`.
  * The cusp margins are re-checked: (b2) `A/E<c≤2^{k/2}`, (b5) `A/F≍N^{β−1}≤e·e^{k/2}`, (b3) `F'≤√(ma²d+1)`. ✓

### 1.3 §5: m thresholds, `p|m`, density and transition
* **`m≤L⁵`.** `ρ≤[NL²/m+(N/L)(L³+m^{.02})/m]/(N/L)≪L³/m`, since `m^{.02}≤L^{.1}`. MN2 Prop 3.2 needs only `log m≤L/10` (checked
  at MN2:236); it uses `(e,m)|p`, i.e. `p∤m`. That is automatic here, since `p>N/2>m`. For `N<N₀`, m is bounded and the bound
  is trivial, with an absolute but astronomically large constant (`N₀≈exp exp(512A₀)` from the (EFF) step).
* **`L⁵<m`, `log m≤L/10`.** Thm L′ applies (`L≤m^{1/5}≤√m`); `m^{−2/5}log m` and `m^{−3/5}log³m` are both `≪m^{−.35}`. Here
  `p∤m` is again automatic. ✓
* **`log m>L/10` and the `p|m` correction.** I confirm the gap and the repair.
  * The density paper:1329 ("every solution is of Type I or Type II") and Lemma hugem (dp:1520) omit `p∤m`. The example `m=3p`,
    `(1,1,1)`, is valid. PW v2 p. 3 (line "Note that if n is prime, n∤m and m≥4…") has the hypothesis; I checked the PDF.
  * Representable `p|m` require `m/p∈{1,2,3}`; there are at most **two** such primes, not three (harmless).
  * Type II bound `mab≤2N`: from `mabd=p+e`, `e≤a+b≤2ab≤mab/2`. ✓
  * Hence `≪e^{O(L/log L)}(N/m)L²` and `ρ≤e^{O(L/log L)}/m≪m^{−.35}`. ✓ No stated bound changes.
  * `p=2`, `m=4`: (1,2,2) is Type II, so FRONTIER:55–56 is unaffected. ✓
* **Transition, lower half.** `L≤c m^{1/3}` gives `ρ≤Cc³` on `m≤L⁵` and `ρ≤Cm^{−.35}` otherwise. ✓
* **Transition, upper half** (inherited gloss). Thm U (dp:1265) holds only for `N≥N₀(s)`, which is ineffective. The uniform
  "for all `m≥m_ε`, `N≥16`" statement is true only after choosing `m_ε≥(log N₀(s_ε)/A_ε)³`, which makes `m_ε` ineffective. The
  density paper Cor. sharp (b) ("valid for all m≥4") and MN4 Thm 5.2 have the same gloss. UNIFORM's sentence "orders the
  Bonferroni depth by ε before taking N large" alludes to this but does not state it.

### 1.4 History cross-check
* Density paper Remark rem:seluncond (dp:1857–1879) and Problem (dp:2051–2058) pose exactly this question as **open**: "an
  m-uniform transfer of the (EFF) case would give Cor. sharp(a) conditionally on (EFF) instead of (SEL_m)". HN Remark E:mn4
  (HN:2128–2139) says "has not been checked". UNIFORM answers that question.
* Since HN v3, (EFF) is Thm A:eff, "proved relative to (B1)–(B5) and TTL3" (HN:2340). The STATUS l.45 footing therefore
  applies verbatim.
* `git grep mdq` finds no earlier internal claim of this transfer; AGENT_REPORT_O122:28 only notes what would be needed.
  STATUS §1A's second bullet is the row to replace.

## 2. Numeric replays
I used scratch directory `mktemp -d` (`/tmp/tmp.7cnY1lo4DM`), `uv run --offline --no-project`, `ulimit -v 1e6` and `timeout 90`;
each run took under a minute in one process.
* **Reduction brute force.** For `4≤m≤24` and primes `p≤43` I enumerated every solution of `m/p=1/x+1/y+1/z`, finding
  464 Type I, 164 Type II and 30 solutions with `p|m`.
  * Every `p∤m` solution is Type I or Type II.
  * Every Type I solution maps to `(a,c,d,f)` with `f|ma²d+1`, `0<f≤2p` and `mdabc=c+p(a+b)`; there were 0 failures.
  * Every Type II solution has the form `(dab,pdac,pdbc)` with `(a,b)=1`, `c|a+b` and `p+e=mabd`; there were 0 failures.
  * For `m<200`, at most 2 primes `p|m` are representable.
* **(5) gain, EVIDENCE only and inconclusive.** At `X=60`, `Σ_{a,d≤X}g(a)g(d)τ(ma²d+1)/(ad)/log³X` was 3.8 (m=4), 3.4 (30),
  3.5 (210), 3.7 (2310) and 7.3 (m=1009 prime). The raw sum tracks h only partially. At this size the lower-order
  `Σ_{p|m}log p/p` terms of `W_m` dominate, so this neither confirms nor refutes (5). The proof was checked by hand (§1.2),
  including the check that MN3 Lemma 2.1(b) holds at `X≥ω(m)+2`.

## 3. Required fixes, by location
1. **§0 Review.** "none (new transfer)" is stale. Cite `data/z133/xreview/REVIEW_UNIFORM_OPUS.md`, `…_OPUSB.md` (§§0–2 at
   21e9cf5a8) and this file (§§3–6 at def434d3b).
2. **§0 STATUS delta** (repeats review A's R6). Replace "Matching order PROVED" with "Matching **lower side** PROVED rel. the
   internal HN (EFF)/(B1)–(B5)/TTL3 chain of the m=4 row, Drappeau Prop 4.7, MN4 §§1–3, MN3, MN2 Prop 3.2 (unrefereed; expert
   scrutiny needed); with Thm U (ineffective) this gives the sharp order `log N≍m^{1/3}`. Separate route via (SEL_m)."
3. **§5, transition upper bullet.** State that `m_ε` must also satisfy `A_ε m_ε^{1/3}≥log N₀(s_ε)`, so `m_ε` is
   ineffective. The same one-line clarification should go to density paper Cor. sharp(b)/its proof and to MN4 Thm 5.2 at
   export.
4. **§5, coprimality correction.** Change "at most three primes" to "at most two" (optional). At export, apply it as errata in
   the same commit:
   * density paper l.1329 (add `p∤m`) and Lemma hugem (dp:1520; add the ≤2 primes `p|m`);
   * `> Erratum (z133)` lines in `EXCEPTIONAL_MN2.md` Lemma 3.5 and `EXCEPTIONAL_MN4.md` Thm 5.1(i).
   
   These are proof gaps, not refutations: no bound changes, and no STATUS §4 entry is needed.
5. **§4, "slightly simplifies MN4 Thm 4.1".** Say precisely that it drops `Nm^{−.35}/L`, which is not absorbed by `NL²/m` for
   `L^{4.62}<m≤L⁵`, using MN4 §3.4's existing intermediate bound.
6. **§3, status of the bullets.** Say that bullets 1–2 re-verify MN4 §§2.1–2.5 (PROVED there, R117) rather than prove new
   statements. Propose the HN:1061–62 χ̄ parenthetical as a paper erratum (cosmetic).
7. **Effectivity.** Add one clause: (4) and (6) are effective but with an astronomically large absolute `N₀` (`log log N₀≍A₀`).
   The transition's upper half is ineffective.
8. **Export consistency targets** (review A's list):
   * STATUS l.64;
   * FRONTIER l.1175;
   * HN Remark E:mn4 (HN:2128–2139);
   * MN4 §0/§5/§6 ("Unconditionally the lower side remains MN3 Thm L′");
   * density paper intro, rem:seluncond (dp:1857–1879) and Problem (dp:2051–2058). The Problem's item (i) becomes answered
     rel. (EFF).

## 4. Falsifiers and plausible failure points (stressed, none triggered)
* **Non-polynomial m-loss** in a main term. None: `h·g(m)=1` is exact, and every `o(h)` claim holds with
  `h≫1/log log L`.
* **Hidden `L≤√m`** (MN3 2.5's hypothesis). Not used in (5), and MN2 Prop 3.2 does not require it.
* **Small `md` with torsion or disc −3.** Handled by orbifold weights and `t≥7` for content 2.
* **c=1 (j=0) and `c>N^η`.** Both are handled, with no `L·log L` leak.
* **`p|m`.** Repaired. It can matter only when `log m>L/10`.
* **A failure of HN E:var or (EFF).** This would break STATUS l.45 and this note together; it is out of scope.

## 5. Coverage
**Checked:**
* UNIFORM §§3–6 in full, and §§1–2 only where §§3–5 rely on them;
* MN4 §§1–6;
* MN3 Prop 2.3 and 2.5 and Thm L′;
* MN2 Prop 3.2, Prop 3.4 and Lemma 3.5;
* density paper dp:1170–1340, dp:1520–1530, dp:1715–1800, dp:1855–1880 and dp:2045–2060;
* HN:1055–1066, HN:1760–1876, HN:2118–2140 and HN:2325–2400 (statements);
* PW v2 pp. 2–3 and Thm 3.1 (PDF);
* Drappeau Prop 4.7 (PDF).

**Not checked:**
* HN App. A proofs and the TTL3 files;
* HN §§4–5 and §9 proofs beyond their statements;
* MN4 §§3.1–3.3 proofs (taken as R117-reviewed);
* ET Thm 7.1 and MN3 Lemma 2.1 beyond a sanity check;
* the Theorem U proof;
* the Math Notes 1729 pin and z125 NEWS (§6 comparisons, Assessment);
* any external literature search;
* Lean.

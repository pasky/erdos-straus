# REVIEW — z122 RIGID (`5f744709b:notes/z122/RIGID.md`), hostile cross-lab review (Opus)

Reviewer: Claude Opus (author lab: Astra/GPT). Object: `git show 5f744709b:notes/z122/RIGID.md`. The diff
`b417d43b5..5f744709b` touches only that note: there are no scripts or data to replay. I made no change to the note.

**Verdict: ACCEPT-WITH-FIXES.** No claim of ES, eventual ES or ES for a family is made, and none follows. I found no
fatal flaw. There is one genuine proof defect (F1): a displayed inequality in §5 is false for every admissible Linnik
constant, but the conclusion is rescued by a size bound the note already proves. There are two scope fixes that matter
(F2 for §7, F3 for the pool). The rest is minor.

**Triage: agree BARRIER-SCOPED. STATUS delta: none (agree).** I recommend merging rather than adding lines:
* §§1–5 go into the existing REM/PIVOT reset line in FRONTIER §6. The root cause is the same: chosen starts with CRT
  freedom against a paying prime support that is polylog-sized for almost all p.
* §7 goes into the BLIND/profile line, conditional on Hu.
* §6 is NULL/observation and goes in WAVES only.

The STATUS test fails: a number theorist reading only STATUS would not be misled without this.

## 1. What I checked, line by line

### §1 Quantifiers, theorem, deduction
* **Definitions.** `r=4vw−q=qQ−4vtp` and `w'=4w−q/v=r/v` hold. The PIVOT identity `q'u'=pt'+w'` with `q'=δQ`,
  `u'=q/(vδ)`, `t'=4t` holds (sympy, App. A).
* **Leastness.** "v least" is equivalent to `r<4w`. Equality is impossible because `w` is odd and `r≡1 mod 4`. This holds.
* **Slots (2).** Type II gives `abd=(p+e)/4` (first slot) and `pacd=p(f+1)/4` with `f=4acd−1` (middle slot). The Type I
  inverse shift `pabd=p(pe+1)/4` is the third slot. All match.
* **`|Π_p|≤(log p)^10`.** The ET mean `f(p)≍log³p`, up to `log log`, plus Markov gives `≤(log p)^6` solutions off a
  density-zero set. Sorting gives `x≤3p/4`, `y≤2px`, `z≤pxy`, so all levels are `≤4p⁴`. That allows at most 3 levels per
  denominator and `O(log p)` prime factors per level. Constant factors from the ordered/unordered convention are harmless.
* **"Thus … exactly the paying levels supported on A".** This is correct as a tautology: every prime factor of a paying
  level lies in `Π_p` by definition, and `m≡3 (4)` forces an odd prime factor, so `A=∅` kills everything.
* **Paying level f with `p≡−1 mod f`, `f≡3 (4)`.** The residual `f/(p(f+1)/4)` is split by the divisors 1 and p, with
  `k=(p+1)/f`. This holds. The density-one supply via a finite set F of such f, with `∏(1−1/(f−1))→0`, holds.
* **Fixed-period remark.** `p≡1 mod lcm(840,1..B')` together with ET square exclusion gives positive relative density, so
  the density-one theorem applies to almost all of the progression. This holds, though the wording is garbled (F7).

### §2 Auxiliary primes
* **Bounds.** `P=e^{θ(M)}≤H^{1/log D}` and `L=4^{N+2}≤H`. `ΣE_i≪C·H^{.01}`, so `H^{O(E_N)}=p^{o(1)}`. These hold.
* **Linnik ranges.** b,h use modulus `P·2^k≤2H^{41}`, so primes are `≤H^{42C}`. v uses modulus `≤4H^{E_i+1}`, so primes
  are `≤H^{2CE_i}`. The lower bound `v>H^{E_i}` holds because the residue mod `2^k` already exceeds `H^{E_i}`. Distinct
  residues give distinct primes. The pools of size `H^20` (b,h) and `≍H^{E_i}` (v) dominate `|Π|+N`. The v ranges are
  disjoint because `D>2C`. The b and h pools are disjoint mod 8. These hold.
* **h sign supply.**
  * Since `h,h'≡1 mod 4`, reciprocity gives `(hh'/p)=(p/hh')`, which is nonprincipal mod `hh'` (a product of two distinct
    primes).
  * Siegel–Walfisz at modulus `≤H^{84C}`, then Chebyshev, gives `|Σχ_p(h)|≤|pool|/2` off an `o(1)` set. Hence at least
    `|pool|/4` signs are negative. Hard primes have positive density, which costs only a constant. The pool depends only
    on X, not on p or Π, so "Π chosen after seeing p" is legitimate.
  * The GRH variant has main term `H^{60}/(2φ(L))` against error `H^{32}`. This holds.
  * Consequence worth stating (F8): §§2–5 give **all-sign** PIVOT-type chains **unconditionally at almost every** hard p.
    PIVOT §7 has this only relative to GRH pointwise, or with the final sign only.

### §3 Congruences and strip
* **δ choice.** `δ_i=b_i^a` with `a<t_{i+1}`. The order of 5 mod `4t_{i+1}=2^{2i+6}` is `2^{2i+4}=t_{i+1}`. We get
  `δ_i≤H^{672C·4^i}≤H^{E_i/10}`, and the mod-L computation is invariant under the later sign repair, since `λ≡1 mod L`.
* **Affine structure.**
  * `q_i` is affine in x for even i and in y for odd i, and `Q_i=q_{i+1}/δ_i` is in the other variable.
  * The slopes are products of 4's, `v_j` and `δ_j` with `j<i`. They are units at `v_i`, `b_i`, `h_{i+1}` and at all of Π.
  * Integrality holds by induction and CRT on coprime moduli. `h_{i+1}|u_{i+1}` holds.
* **Mod-P invariant (replayed exactly, 8 steps).** With `x≡−1/2`, `y≡1/8`, `v_i≡(−1/4)^i`, `δ≡1` we get `u_iv_i≡1/8`,
  so **every** `q_i,Q_i≡−1/2 mod P`. This holds. It handles all primes `3≤ℓ≤M` with no union bound.
* **Strip.** `w_N=4^N[(x−γ)y−4p−αx−β]` has coefficients `p^{o(1)}`. So `F(x)≈4p/x`, `|F'|≍1`, `|F''|≍p^{−1/2}`,
  `w_N≍p^{.4}>0`, and `Z=√pΔ/(a_xa_y)=p^{.4+o(1)}/e`. These hold.

### §4 Sieve
* **(4).** I re-derived it: van der Corput second-derivative bound per frequency `k`, with `λ_k=k p^{−.5}e²d_x²/d_y`, then
  Erdős–Turán through `T=p^{.13}`. This gives `p^{−.13}+p^{−.185}ed_x/√d_y+p^{−.25}√d_y`. Multiplying by
  `p^{.5}/(ed_x)` indices gives the absolute errors in (5). This holds.
* **Single-prime costs.** For `(d_x,d_y)=(s,1)` or `(1,s)` with `s≤p^{.2}`, the absolute error is `≤p^{.37+o(1)}` (the
  middle term gives `p^{.315}` or `p^{.315}/√s`). This holds.
* **Coprimality.** CRT with the base progressions needs the sieve primes coprime to `a_xa_y`. They are, since `a_x,a_y`
  involve only 2, primes `≤M`, auxiliary primes outside Π, and the mark.
* **Bonferroni.**
  * Odd depth gives a lower bound. With `#d≤p^{.01}` and `(2N)^R=exp(O(l² log l))=p^{o(1)}`, the error is
    `p^{.37+.01+o(1)}`.
  * `λ=Σg(s)≤2N(l+O(1))≤4l²`.
  * The tail is `≤(eλ/R)^R≤10^{−4R}=o(e^{−8l²})`, and `∏(1−g)≥e^{−2λ}` since `g≤2N/s<1/2`.
  * So at least `Ze^{−8l²}/2` pairs survive. This holds.
* **Large-s removal.** For `Y<s≤p^{.2}`, `Z/Y=Z·exp(−H/(2·10^7l²))`, which is `o(Ze^{−8l²}/(N(log p)^{10}))`. For
  `s>p^{.2}`, the cost is `O(1+√p/s)≤p^{.3}` per form and prime. Total `o(Ze^{−8l²})`. This holds.
* **Pointwise at p.** The sieve uses no averaging in p, so the GRH variant really is pointwise.

### §5 Sizes, signs, sites — **defect F1**
* **Sizes.** The size bounds `√pH^{±E_i/4}` hold, with step cost `≤H^{(2C+2)E_i}≪H^{(D−1)E_i/4}`.
  `w_i=(q_i/v_i+w_{i+1})/4>0` and `w_i∼q_i/(4v_i)` hold.
* **F1. The displayed separation does not prove the defect bound.** The note shows `q_i/v_i≥√pH^{−(2C+1)E_i}` and
  `w_{i+1}≤√pH^{−(2C+10)E_i}`, then asserts `λ_iv_iw_{i+1}<4w_i` "by the displayed separation and `h_i≤H^{42C}`". With
  `v_i≤H^{2CE_i}` this would need

      42C − 10E_i < −(2C+1)E_i,   i.e.  (9−2C)E_i > 42C,

  which is **false for every C≥5**. Every C supplied unconditionally by the known Linnik constant (Xylouris, L=5) is ≥5.
  The constant `10` was carried over from PIVOT §7, where `v_i≤2H^{E_i}` and `h≤2H^{10}` made it sufficient. RIGID
  widened v to `H^{2CE_i}` without updating it.
* **F1 is rescued by sizes the note already has.**
  * For `i+1<N`: `q_{i+1}≤√pH^{E_{i+1}/4}` and `v_{i+1}>H^{E_{i+1}}`, and `w_{i+2}` is smaller still. So
    `w_{i+1}≤√pH^{−E_{i+1}/2}=√pH^{−DE_i/2}`, and then
    `λ_iv_iw_{i+1}≤√pH^{42C+2CE_i−DE_i/2}<√pH^{−(2C+1)E_i}<4w_i`, since `D=10^6(C+2)^4`.
  * For `i=N−1`: `w_N≍p^{.4}` and `H^{O(E_{N−1})}=p^{o(1)}`, so the slack is `p^{.1−o(1)}`.

  The theorem therefore stands, but the displayed separation must be replaced.
* **Sign repair (sympy).** `Q_i`, `w_i` and `r_i/v_i` are invariant, and (1) holds with `δ_i→λ_{i+1}δ_i`, using
  `h_{i+1}|q_i`.
* **Remaining site checks.** Strict decrease follows from `v_i>4`. `p>16·(4w_i)²` holds since `w_0≲√p/H^{E_0}`.
  Distinct starts hold: `Δ<1` gives at most one y per x, and the intervals `[√p,2√p]` and `h_0[√p,2√p]` are disjoint.
  `S∩Π=A` holds: the blank collection is `−1/2 mod P` and sieved above M; the marked collections are nonempty
  (`p^{.39−o(1)}` each); the factors `h_i` are outside Π. `p∉S` holds since all forms are `<p`.

### §6 Square-root seam and rarity
* **Identities.** `ef=p+4a²d` (sympy) and `e≤p`. The uniqueness of large primes for `ε<1/6` holds. At the exact cutoff,
  e and f are prime, since otherwise `ef>3p≥2p+e`. `|e−f|<(ef−p)/√p` holds: with `e=√p+α`, `f=√p+β` and `α,β>0`, we
  have `ef−p>√p(α+β)>√p|α−β|`.
* **Example (replayed).** 141649 is prime and ≡529 (840). `e=431`, `f=443` and `4bcd−1=1279` are all prime and `>√p`.
  `ef−p=4a²d=49284` and `|e−f|=12<130.9`. The Type II sum equals 4/p exactly. `m=23` pays: `3p+1=23·18476`, and
  `1/(6p)+1/(6pk)+1/(2k)=4/p` with `k=18476` (exact fractions).
* **Rarity proof.** I re-derived it: Brun–Titchmarsh twice for `cd≤H^4` with `log y≍H`; the trivial count for
  `cd>H^4`; and `Σ1/(φ(4cd)c²d)<∞`. This holds.
* **Rarity, independent numerics (EVIDENCE, my script, App. B).** The number of primes in `(X,2X]` with such a tuple is:

  | X | hits | ratio to `X/log²X` |
  |---|---|---|
  | 10^6 | 1588 | ≈0.30 |
  | 10^7 | 9523 | ≈0.25 |
  | 10^8 | 66986 | ≈0.23 |
  | 10^9 | 478006 | ≈0.21 |

  This is consistent with `O(X/log²X)`.

### §7 Conditional profile lemma (rel. Hu, BLIND)
* **Row formulas.** All seven reconstructions are checked symbolically (I1, I2 including its alternative e, I3 including
  its e formula, I4, II1, II2, II3). Each satisfies `ce=a+b` and the row's `4abd` relation, and gives exact 4/p
  denominators.
* **Integrality off D.** Checked by hand for I1, I2, I3 and II2; the denominator powers divide a bounded power of D.
  Positivity of the reconstructed rationals holds even for periods `m>p`.
* **Map to triples.** Each indexed class goes to a triple at `4/(pD^C)`. The triple fixes `a:b:c`, then
  `λ²d=d₀`. `denom(λ)|D^C` by primitivity. The fibres are divisor-many, times `2^{ω(m)}` in I3. With Hu at
  `n=pD^C≤p^{1+KC}` this gives `p^{o(1)}` uniformly in D. This holds.
* **Process.**
  * BLIND Thm A gives allowed sets of measure `≥1−2/D_q≥3/4`, so measure ≥1/4 after the sign constraint. Good square
    prefixes have proportion `≥1−B^{−1+o(1)}`, which gives the factor 2.
  * The per-step density bound is `1_{p}+4/φ`.
  * The unitary-split expansion over U, `U₁`, `U₂` gives `E[1w_q²]≤p^{o(1)}/q²`, so `P(stop)≤p^{o(1)}/Y=o(1)`.
  * The edit expectation is `p^{o(1)}`, using "each class determines its last prime". Markov finishes.
  * This holds as a deduction from BLIND §§1–3 and Hu as cited.
* **F2 (scope, important).** The `≤p^η` exceptional coordinates are not a sparse random set. They **contain generically
  every prime ≤ p^{η/2}**: all primes ≤B carry Haar squares, not p, and all primes in `(B,Y]` follow the BLIND path. So
  the profile agrees with p modulo **no** fixed modulus beyond chance. In the profinite topology it is far from p.
  * What is excluded is any argument that uses p's quadratic signs everywhere and p's exact coordinates only at primes
    above `p^{η/2}`.
  * Typical ES arguments use p's exact residues modulo small moduli, and these are untouched. BLIND §1 already said this.
  * The §0 phrase "all but subpower-many prime coordinates exact" invites the opposite reading.
  * Also, "subpower-many": the lemma is for each fixed η (`≤p^η`). `p^{o(1)}` needs an explicit diagonalisation
    `η(p)→0`, which the note does not state.

## 2. Required fixes (by location)
* **F1 (§5, proof).** Replace "the next error is `≤√pH^{−(2C+10)E_i}`" by `w_{i+1}≤√pH^{−E_{i+1}/2}` for `i+1<N`, and
  handle `i=N−1` via `w_N≍p^{.4}`. Then write out the inequality `λ_iv_iw_{i+1}≤√pH^{42C+2CE_i−DE_i/2}<4w_i`. The
  current display fails for C≥5.
* **F2 (§0 Scope paragraph, §7 statement).**
  * State that the ≤p^η edited coordinates include all primes ≤B (squares) and generically all primes ≤p^{η/2}, so there
    is no agreement with p at any small modulus.
  * State that the obstruction concerns arguments using signs plus large-prime coordinates only.
  * Replace "subpower-many" by "fewer than p^η, for each fixed η>0", or add the diagonalisation.
* **F3 (§0 Result/Scope, §1).** Say explicitly that the pool S is the prime support of the diagonals `q_i,Q_i` (hence
  also of `u_i`, `v_i`, `δ_i`). Primes of `s_i=(q_i+1)/(4t_i)`, of the defects `w_i,r_i`, and of the final `w_N≍p^{.4}`
  are **not** sieved. Levels built from them, and payments other than the three slots (2) at `m≡3 (4)`, are not covered.

## 3. Minor fixes
* **F4 (§0).** "p^{.4−o(1)} signed chains" versus the theorem's "p^{.4+o(1)}": write the two-sided `p^{.4+o(1)}`.
* **F5 (§0 Label/Scope).**
  * Note that Siegel–Walfisz makes "almost every" ineffective.
  * Note that the threshold is astronomical: N≥1 needs `log log p ≥ 100 log D`, roughly ≥2000 for C=5. No finite
    instance of §§2–5 can be certified, and PIVOT §7's CERTIFIED example does not instantiate this construction.
* **F6 (notation).** Several symbols are reused:
  * λ: the Mertens sum (§4), the sign multipliers (§5) and the scalar (§7);
  * D: the growth constant (§2) and the deleted part (§7);
  * C: the Linnik constant and the exponent of `D^C`;
  * Y: in §4 and in §7;
  * `E_i` exponents and classes E;
  * e: the mark (§3) and the Type II shift (§6).

  At least rename λ and Y inside §§4–5.
* **F7 (§1, last paragraph).** Rephrase as "p≡1 mod lcm(840, 1,…,B′) and p≡−1 mod one prime f≡3 (4), f>B′", and say
  the theorem then applies to almost all of this progression.
* **F8 (§0).** Record the scoped by-product: all-sign chains unconditionally at almost every hard p (via averaging),
  versus PIVOT's pointwise GRH. This is WAVES-level.
* **F9 (§6).** The opening "seam" paragraph is heuristic motivation. Label its identities PROVED (elementary) and its
  framing Assessment. Optionally cite the numerics above as EVIDENCE.

## 4. Coverage and what was not checked
**Replayed independently** (uv, `ulimit -v 2000000`, one process each, under 1 GB):
* sympy identities: the PIVOT relations, sign-repair invariance, the mod-P invariant, `ef=p+4a²d`, and all seven §7
  reconstructions;
* the §6 example, exact;
* the §6 rarity census to 2·10^9 (EVIDENCE).

**Checked by hand:** every analytic bound of §§2–5 and the §7 second-moment and deletion bookkeeping, as above.

**Taken as cited, not checked:**
* REM §4 / UNWIND §9 activation, and the PIVOT claim that the fixed-product floor holds at odd w;
* BLIND Thm A internals (the potential and measure `1−2/D_q`);
* Hu / OAI26 (conditional and unrefereed);
* the exact normalisation of ET Thm 1.1 (only the order `log³` matters);
* the ET unit-square exclusion for the seven rows;
* the GRH prime-sum estimate and the Lean GRH status (z84);
* the van der Corput constants;
* priority.

There are no scripts or data in the commit to replay.

## Appendix A — identity replay (sympy)
Checked symbolically:
* mod-P: with `x=−1/2`, `y=1/8`, `v_i=(−1/4)^i`, `δ=1`, all `q_i,Q_i` (i<8) equal `−1/2`;
* `w`, `Q`, `r/v` are unchanged under `(q,u,v)→(λq,u/λ,λv)`;
* `r=qQ−4vtp`, `4w−q/v=r/v`, `q'u'−4pt−w'=0`;
* Type II: `ef−p−4a²d=0`;
* rows I1–I3 (with the alternative e formulas), I4, II1–II3: each satisfies its two ET relations and has exact
  reciprocal sum `4/p`.

All residuals are 0.

## Appendix B — rarity census
For `X=10^k`, `k=6..9`: enumerate `(a,c,d)` with `f=4acd−1` prime and `f≤3√(2X)`, and e within
`(f+1)²/(4c²d√X)+2` of f. Set `p=ef−4a²d∈(X,2X]` and `b=ce−a≥a`. Require e, p prime and e, f >√p. Count the distinct p.
Results are in the table in §1, subsection "§6 Square-root seam and rarity".

## Supplement S1 — recheck of `899722b1e` (supersedes `5f744709b`)

Object: `git diff 5f744709b..899722b1e -- notes/z122/RIGID.md`. This is the only file changed, 19 lines added and 15
removed. I checked the fixes only and did no further research. Everything in §§1–4 above stands for unchanged text.

**Supplemental verdict on `899722b1e`: ACCEPT.** F1–F5 and F7–F9 are resolved. F6 is partly resolved, which is
acceptable. Triage stays BARRIER-SCOPED with STATUS delta none, and the merge recommendations above are unchanged.

| fix | status at `899722b1e` |
|---|---|
| **F1** (§5 inequality) | **Resolved, proof now valid.** See the check below the table. |
| F2 (§0, §7 scope) | Resolved. §0 now reads "at most `p^η` coordinates changed for any fixed `0<η<1`", and says all primes through `p^{η/2}` are resampled. §7 says there is no agreement modulo any given small modulus. It states that the obstruction is to forcing that tolerates these exceptions. |
| F3 (pool) | Resolved. §1 says S contains the supports of the `v_i,δ_i` and of `u_i` for `i≥1`, but not necessarily of `u_0`, `s_i`, `w_i`, `r_i` or `w_N`; only the slots (2) are covered. Excluding `u_0` is correct (`u_0=y` is not a quotient of a diagonal), and it refines my "hence also `u_i`". Scope repeats the point. |
| F4 | Resolved (`p^{.4+o(1)}`). |
| F5 | Resolved in Scope: ineffective Siegel–Walfisz, the `log log X≥100 log D` threshold, and no finite instance claimed. |
| F6 | Partly. In §4 the Mertens λ became Λ and Y became Y₀, which removes the clashes inside §§4–5. The D, C, E and e reuse remains across sections. That is acceptable, since each use is local. |
| F7 | Resolved (`p≡1 mod lcm(840,1,…,B′)`, `p≡−1 mod f`, and "almost all" in the progression). |
| F8 | Resolved in Scope: almost-all all-sign chains without GRH. |
| F9 | Resolved (§6 motivation is labelled Assessment, the identities PROVED, elementary). |

**F1 check.** I rechecked the new display line by line:
* For `i<N`, `q_i≤√pH^{E_i/4}` and `v_i>H^{E_i}` give `q_i/v_i≤√pH^{−3E_i/4}`.
* Backwards induction gives `w_j≤√pH^{−E_j/2}`. The base `j=N` holds because `w_N≍p^{.4}` and `H^{E_N}=p^{o(1)}`. The
  step is `w_j≤(√pH^{−3E_j/4}+√pH^{−DE_j/2})/4≤√pH^{−E_j/2}`.
* With unscaled `v_i≤H^{2CE_i}` and `λ_i≤H^{42C}`, this gives
  `λ_iv_iw_{i+1}≤√pH^{42C+2CE_i−DE_i/2}`.
* This is `<√pH^{−(2C+1)E_i}` because `DE_i/2>(4C+1)E_i+42C`. That holds since `D=10^6(C+2)^4` and `E_i≥10^5C`.
* Then `≤q_i/v_i<4w_i`.
* The case `i=N−1` is covered by the same induction. The added remark about extra room from `w_N≍p^{.4}` is correct.

The site conditions now follow as asserted.

The new Review line in §0 cites this report at `d14773e86` correctly. No new claims were introduced. I found no new
issues.

# Hostile cross-lab review: z131 COUNT at `e3bf33684` (Opus, reviewer B)

Object: `git show e3bf33684:notes/z131/COUNT.md` (the only file in `a0563abc2..e3bf33684`; no scripts or data are in the
range). Dependencies read at their pins: `76f61b8d4:notes/z131/DENSE.md` (§§0–3) and `56f6ae5e3:notes/z131/FLIP.md`
(§§2.2, 3.1 incl. the "Uniform variant", plus the diff `c34429bf1..56f6ae5e3`). I also looked at the post-pin DENSE commit
`c86bc08d7` (adds only §4; §§1–3 are unchanged).

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form and labelling only. I found no mathematical gap in COUNT's own
deductions, and every numerical inequality I replayed holds, though some margins are tight (≈10⁻⁵). Triage **NULL
(partial descent input)** is agreed, with STATUS delta none. No CLAIMED proof, no major flaw.

## 1. What COUNT claims (restated)

With `a=.60`, `η≤5·10⁻⁶`, `h=S/N≤10⁻⁵`, and normalization by `X/B` for `X<b<2X, B|b`:
* (1) for any E with `μ(E)≤L^{−.233}`, `ν(E)≪L^{−.0980}`, uniformly in `B≤L`;
* (2) is the profile-wise version `ν(E)≪L^{−1}+L^{.00003−max{D(v),.421β+.579D(v)}}`;
* (3) gives `ν(A)≥L^{−.09351}` for DENSE arrivals. After any deletion of ν-mass `O(L^{−.09355})`, some profile v with
  `.599<v<1.49` and `D(v)≤.09355` keeps `μ≥L^{−.2222+1.375D(v)}`. Hence there are `≥X/(B L^{.2222})` distinct arrivals.

## 2. Line-by-line check of the deductions

| step | check | result |
|---|---|---|
| §2 disjointness of b- and F-hits | `r|b`, `r|b²+4p` ⇒ `r|4p`; `r≥L²⁰>B` | ✓ |
| §2 tail `ω_M(F)+ω_M(b)>100w` | union mass is `≈2Sw≤3w`; `(3w)^{d}/d!` at `d=100w` is `≈L^{−350}`; CS with `E W²≤L^{6S+o(1)}` | ✓ (stated `O(L^{−1})` is generous) |
| §2 CRT error budget | lists of `O(w)` primes `≤exp(L^S)` ⇒ moduli and list counts `p^{o(1)}`, against `X/B≥p^{.05}/L` | ✓ |
| (4) Poisson-type profile bound | b-mass `Sw−log w−log 20+o(1)`; F-mass per block `hw+o(w)` (GRH, as DENSE §3/FLIP §2.2). The no-hit factor `e^{−2Sw}` is split as `e^{−Sw}` per side. Stirling gives `L^{−D_S(v)−h∑D(t_i)}` | ✓ |
| Bonferroni truncation | `(4w)^j/j!` at `j≈10⁴w` is `≈e^{−6.8·10⁴ w}`, negligible against `e^{−2Sw}` | ✓ |
| (5) via FLIP variant | `ε=2·10⁻⁵` needs `h_i≤ε/2=10⁻⁵`, which COUNT has (with equality allowed). `α=.6∈[.5,1]`, `η≤.01`, `B≤L`, `A₀=100` all fixed. It is valid off mass `O(L^{−100})` of all b, so the W-cost is `≤(L^{−100}L^{6})^{1/2}` by CS | ✓ (see §3) |
| `t_i≥a−1/(hw)` when `W>0` | needs `⌊ahw⌋` distinct M-primes per block | ✓ |
| `Δ≤.579 I(t)+o(1)` | From (6) and `D≥0`, every prefix is ≤ the full sum. For `t_i<a` we have `D(z_i)=D(a)≤D(t_i)` since D decreases on `(0,1)`. The rounding `H_p→H_a` is covered by the variant's "unrounded entropy at `max(t_i,α)`" | ✓ |
| (7) | first entry gives `D_S+.421I≥D_S`; the convex combination `.421·β+.579·(D_S+I)−.579I` | ✓ |
| `D_S(v)≥D(v)−η` | `D_S=D−η−v log(1−η)` | ✓ |
| loss `.00003` | `ε+η=.000025`, leaving `.000005` for `o(1)` | ✓ |
| (1) | `.421·.233=.098093`; minus `ε` gives `.098073>.0980` (no η loss since `D_S≥0` is used) | ✓ |
| `ν(A)` lower bound | DENSE (1) first inequality: `η+S·D(.6)≤.0935092<.09351` | ✓ (margin 4·10⁻⁷, absorbed by p→∞ at fixed η,N) |
| pigeonhole ⇒ `D(v)≤.09355` | `.09351+.00003+o(1)` | ✓ |
| range of v | roots of `D=.09355` are `.599911` and `1.462722` | ✓ (`1.49` is loose but true) |
| (3) contradiction | `.421·.2222−.00003+.000125D=.0935162+…>.0935092` | ✓ (margin ≈7·10⁻⁶) |
| example `v≤.61` | `−.2222+1.375·D(.61)=−.10054≥−.101`, monotone in D | ✓ |
| β-dependence | in (3), `β=.2222−1.375D(v)>0` depends on p through v. (7) is linear in β with p-independent `o(1)`, so this is legitimate | ✓ |

**Key inequality (6), `H_a(z)−1≤.579 D(z)` on `z≥.6`.** The difference f has `f''=.421/z−1/(z−a)<0` everywhere on `z>a`,
so f is strictly concave. Replayed with 60-digit `decimal`:
* `f'(1.91434)=+5.14·10⁻⁵` and `f'(1.91454)=−5.68·10⁻⁵`;
* `f'(1.91444)=−2.73·10⁻⁶` (stated `<4·10⁻⁶`) and `f(1.91444)=−2.662·10⁻⁶` (stated `<−2·10⁻⁶`);
* the tangent error is `≤4·10⁻¹⁰`.

The optimal constant is `c*=sup(H_a−1)/D=0.5789919`, attained at `z≈1.914445`. So `.579` is valid with a margin of only
`8.1·10⁻⁶`. On `[.6,1)` the left side is `≤−.327`. ✓

Replay: `/tmp/countrev.QWEfjU/chk.py` (Python `decimal`, prec 60, <1 s, ulimit 1 GB). It computes all of the constants
above: `D(.6)=.0935046257`, `D(.599)=.0940163`, `D(1.49)=.1041764`, `D(.61)=.0884792`.

## 3. Uniformity at the pins (the specific question)

* **FLIP §3.1 variant at `56f6ae5e3`.** I checked the moment argument (6) structurally:
  * ordered q-tuples within log-distance ℓ;
  * block-wise row projection `∏R_i^{d_i+1}` with `R_i=binom(m_i,⌊αh_iw⌋)≤L^{h_iH(t_i)+o(1)}`;
  * pivots confined to `O_q(1)` log-intervals by inverting an integral nonsingular minor, at cost
    `O(L^{−∑_{j<i}h_j})` each;
  * nonpivot mass `≤e^{2Sw}`;
  * Abel summation, `∑d_i(e_i−h_i)≤qΔ` with prefix maxima.

  The argument gives `W≤L^{Δ+ε}` off `O(L^{−A₀})`, uniformly in `B≤L`, for fixed (ε, A₀, η, N, partition), with
  `qε/4>300+C+A₀`. Only upper-bound CRT divisibilities of distinct primes are used, so dropping FLIP's square and
  shared-prime deletions is legitimate for F alone. COUNT's parameters are inside the variant's hypotheses. **Supplied.**
* **DENSE §§1–3 at `76f61b8d4`.** COUNT uses only the first inequality of DENSE (1), with the same M, blocks, W and arrival
  definition, at fixed `η∈(0,.01]` and N. That inequality is stated uniformly for `B≤L^{.15}` and for all fixed `η≤.01`,
  `N≥1`. I re-derived the exponent `−1+S·a(1−log a)=−η−S·D(a)` from DENSE (3) and the block sums. I also checked that the
  discrepancy `L^{−.17}` beats the arc length `≥1/(64B)` exactly because `B≤L^{.15}`. **Supplied.** Note that `hw≥1`
  forces astronomically large p (`w≳1.7·10⁵` at `h=10⁻⁵`). This is consistent with "No effective onset" but worth stating
  once.

## 4. Critique and challenges

1. **Inherited review state.** DENSE and FLIP both carry `Review: none` at their pins. COUNT's PROVED-relative label
   leans on two unreviewed notes, and on CHARGE §3, BIT §2 and the GRH machinery through DENSE. This review did **not**
   audit DENSE's old-lock interface (BIT §2), its minima/CHARGE lock, or FLIP §§1, 2.1 and 4–5.
2. **Branch topology.** `76f61b8d4` and `56f6ae5e3` are not ancestors of `e3bf33684`; they sit on sibling lane branches
   (`side-agent/z131-dense`, the FLIP lane). In COUNT's own tree the links `[DENSE](DENSE.md)` and `[FLIP](FLIP.md)` are
   dead until merge. The hash pins make the dependency unambiguous, but the export must merge all three.
3. **Tight constants.** The note does not state how thin the margins are:
   * `c*=.5789919` against the `.579` used;
   * the margin in (3) is `≈7·10⁻⁶`;
   * DENSE's exponent is `.0935092` against `.09351`.

   All margins are honest, but the thinness should be recorded so that later edits (e.g. a larger η or ε, or a changed a)
   do not silently break the note.
4. **Title overstatement.** "removing the local-divisor weight from actual arrivals" overstates the result. The weight is
   only partly removed: the unweighted exponent is `.2222`, against `.0935` weighted. §0/Scope does say "No unweighted
   exponent `.10`", so this is a title issue only.
5. **Statement (2) scope.** "On one profile v" should say explicitly that `E⊆{ω_M(b)=vw}`, that β may depend on p, and
   that the `L^{−1}` term carries the §2 tail.
6. **Citation completeness.** The FLIP variant also invokes FLIP §2.2's unordered-choice and counting rule. Cite
   "FLIP §§2.2, 3.1".
7. **Falsifiers.** F1–F4 are adequate: there are fixed-p auxiliary counts only and no congruence-family prediction. At an
   odd unit square, the split t used through DENSE are only those with `(−p/t)=1`, so nothing is predicted at the screened
   p.
8. **Substance and value.** The method is the natural one: profile-split the b's, bound W by the entropy prefix maximum,
   and trade it against profile rarity through the convex constant `.579`. (1) is what downstream "charge a bad set
   before choosing v" needs. It is NULL-grade: it neither closes a second drop nor bounds minima over levels.

## 5. Required fixes (by location)

* **§0 Label:** add "(DENSE and FLIP: Review none at these pins)". Cite FLIP §§2.2, 3.1.
* **§0 / §1:** note the sibling-branch pins (links resolve after merge).
* **§1 (2):** state `E⊆` profile v, the p-dependent β, and the tail term.
* **§3 after (6):** record `c*=0.578992` (margin `8·10⁻⁶`) and the final margin `≈7·10⁻⁶`.
* **Title (optional):** "partially removing …". The range `v<1.49` could be sharpened to `<1.463` (optional).

## 6. Coverage

* **Checked:** every inequality in COUNT §§1–3 (numerically, at 60 digits); the logic of (2)–(3) and (7); FLIP §3.1
  variant structure and hypotheses; DENSE (1) exponent bookkeeping and the `B≤L^{.15}` discrepancy interface.
* **Not checked:** DENSE §2 old locks / BIT §2 / minima via CHARGE §3; the GRH prime-character inputs; FLIP §§1, 2.1, 4–5;
  formal Bonferroni constants beyond order of magnitude. There is no Lean formalisation.

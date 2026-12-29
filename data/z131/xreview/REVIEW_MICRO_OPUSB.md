# Hostile cross-lab review B of z131 MICRO at `cace352f9` (Opus)

Reviewer: Claude Opus (side agent z131-rmicrob), independent of the Astra author.
Object: `git show cace352f9:notes/z131/MICRO.md`. The diff `a0563abc2..cace352f9` contains no lane scripts or data, only notes COVER, MICRO and TWO. Inputs were read at their pins: CHARGE §3 at `a0563abc2`, FLIP §3 and §3.1 at `56f6ae5e3`, DUAL §§2–3 at `43e4c4382`, CORREL §§0,1,5,6 at `48288297a`, COVER §§1–3 at `d0f247406`, and TWO at `1f084f40f`. I compared these with the reviewed versions now on main (CORREL `5b03c1cca`, COVER `34d59edc1`, DUAL `dc66d2426`, FLIP `a1ebe043f`).

**Verdict: ACCEPT-WITH-FIXES.** In the range `exp(L^.95)≤X≤p^.05` the two-drop theorem is sound relative to its inputs. Every margin and every exceptional-set cost replays, and I found no substantive gap. Below `exp(L^.95)` the theorem is correctly scoped as CONDITIONAL on (M). The required fixes concern pins, labels, one implicit union bound and a COVER rescaling that is only sketched. None of them changes a number. No CLAIMED proof of ES; nothing to alert.

Triage: I agree with NULL for STATUS (pointwise partial descent at selected levels; all three debts are still `X^{1+o(1)}`). Optional: record (M) as a named open sub-problem in FRONTIER §7 next to TWO's second-move line.

## 1. What I checked line by line

### 1.1 The three levels and the locks (§1, the end of §2, the end of §4)

I re-derived every identity by hand.
* **Row 0.** `p+4H²≡0 mod t` holds for the chosen orientation. `p≡1 mod 8` in all six classes and `t≡3 mod 8` give `k₀≡3 mod 4`, and `0<k₀<p`. The identity `t x₀=p(t+1)/4+H²` gives `gcd(H,x₀)|gcd(H,(t+1)/4)`, which is 1 because of the excluded classes `m≡−1 mod r`.
  * The exclusion is automatic at `r|P` (there `m≡0 mod r`).
  * `g∤(t+1)/4` follows from `t≡1 mod g` (`t+1≡2`). This is essential, since `m≡−1 mod g` is imposed.
  * Result: (credit, debt) = (1,H).
* **Row 1.**
  * `4H≡1 mod m` gives `4g(p+4H²b²/g)≡F mod m` and `p+4H²b²/g≡p+(H/g)b² mod m`, and hence `x₁=HV` with `mV=p+(H/g)b²`.
  * `gcd(b,V)|p` gives 1.
  * Then `d₁=(H/g)gcd(b,V)=H/g`, credit `g·H/g=H` and debt b.
  * `g|H` is equivalent to `m≡−1 mod 4g`.
* **Row 2.** The same algebra holds with `4bs≡1 mod n`, `(e,n)=1` (`n≡−1 mod b`) and `gcd(c,V₂)|p`. Result: (bs,c).
* **CHARGE §3 lock.**
  * I verified the hypotheses for all three rows (`p=kt−4R`, `R=GU²`, G squarefree with `G|x`, `W>1`):
    * row 0 has `R=H²`, `x₀/k₀≈t/4≤L¹⁶`, and both sides of (2) are `≪L³²X⁸`;
    * rows 1–2 have `R≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}` and `W≤p^{.05}`, so the larger side of (2) is `≤p^{.7+o(1)}<k`.
  * These are unrestricted minima over both types, all G, u and credits. They are minima at each level, not over levels.

**Toy replay.** I ran a toy with `p≈10⁹` (six classes), `g=3`, split `t≡19 mod 24`, and `16b<m≤64b` an actual divisor of `b²+12p` with `m≡11 mod 12`. In every chain s satisfied `(n/p)=−1`, and e and c were found by search.
* There were 14 full three-level chains. Every integrality, `k≡3 mod 4`, credit and debt identity held.
* An **exact brute force of the unrestricted minimum debt** found that the minimum equalled the exhibited (H, b, c) in 14 of 14 cases (all G|x, d|x/G and both types, h up to the claimed debt).
* This is well below the lock regime, so it is evidence for the algebra only, not for the asymptotics.

### 1.2 Choice of g and the set M′ (§2)

* **Bessel bound.** Fixed-modulus Mertens makes the Gram matrix of the vectors `(g/r)` on a block `I+o(1)`. Correlations with `(−p/r)` above `δ/4` therefore occur for `≤16δ⁻²(1+o(1))` values of g per block.
* **Uniqueness of (g,s).** For `r>(max g)l²` and `r<p`, the congruence `r|1+64pgs²` forces `gs²≡g′s′²` with both sides `<r`. Both are therefore equal, and the squarefree part makes (g,s) unique. Deleted mass `>δhw/8` thus occurs for `≤8/δ` values of g per block.
* **Block sums.** Total deviation `≤δhw/2+o(w)`, which is inside `(1±δ)hw`.
* The fixed list must have size `≫Nδ⁻²≈10²⁶` (about `2·10²⁷` with constants). This is harmless but astronomically ineffective, and is covered by "No effective onset".
* The condition on M′ is exactly what makes n-hits and F-hits disjoint: `r|n, r|F ⇒ r|1+64pgs²`.

### 1.3 Incidence supply (2)

* **t-pool.**
  * The density `1/(8φ(g))·log 2` follows from GRH at conductor p with `t≥L⁸`. The error `√t L²` is `≤L⁶` against `L⁸`.
  * The cutoff on `∑_{r|t+1} 1/(r−1)` costs a bounded amount on average.
  * Per-t q-mass `≍_g 1/t`: the moduli `4g, t` and `rad((t+1)/4)` are pairwise coprime.
  * The splitting condition `(−pg/q)=1` becomes `(q/p)=±1` once the class of q modulo 4g is fixed. It is therefore an independent half by the twist ramified at p, as stated.
  * Pairs (t,t′) cost `O(1/tt′)`, so the second moment is bounded. Paley–Zygmund then gives a positive fraction of q.
* **Fourier step.**
  * The CRT factorization of the normalized root sum is `∏_{r|m}cos(2πi z_r((m/r))⁻¹/r)`.
  * For uniform units, `E cos²=½(1−1/(r−1))` (Ramanujan sum), so `E|coef|≤2^{−J/2}`.
  * Transfer to split primes q is valid since `P=X^{o(1)}`, `Q=X^{1−o(1)}` and the GRH error per class is `√Q log²(pPQ)`. This also holds at `X=L¹⁰⁰⁰`, where `√Q≥L⁴⁹⁹`.
  * Erdős–Turán with `K=l` then gives `o(1)` mean discrepancy.
* **Exponent.** `−1+τa(1−log a+log(1−δ))=−0.0699920 > −0.07001` (margin `1.8·10⁻⁵`), using the elementary-symmetric lower bound per block.
* **Second bound.** `I_b≤Q_bW(b)` holds: for fixed q, all P lie in one dyadic `(32X/q,64X/q]`, and `Pq|F` forces P to split.

### 1.4 The large range and (M)

* **Q_b.** Each q has `q≥X^{1−o(1)}` because `log P≤aτw l^τ=o(l)`. Together with `F≤Cp` this gives `Q_b≤(1+o(1))L/l`. For `l≥L^.95`, `L/l≤l^{1/.95−1}=l^{.0526316}`, below `l^.053` eventually. So (M) follows from (2).
* **ν(A).** `ν(A)≥l^{−.07002−.053}=l^{−.12302}` is correct.
* **Below exp(L^.95).** The note's §5 is an honest description of why (M) is not proved at smaller X. Adding a second large factor of size `X^c` exceeds the CRT length. I agree it is a genuine gap, not an oversight.

### 1.5 Upper bounds (3)–(6)

* **(3).**
  * The b-hit and F-hit lists are disjoint, and the no-hit factor is `exp(−(2−δ)τw)`.
  * `D_τ(v)≥D(v)−η` holds, since `D−D_τ=η+v log(1−η)`, which is `≥−η` for `v≥0`.
  * The perturbation is `≤δ(τ+100)w`, matching 101δ.
* **Second moment.** `X⁻¹∑W²≤∏(1+6/r)=l^{6τ}`. Cauchy–Schwarz turns any μ-exception `≤l^{−10}` into ν-cost `≤l^{−2}`.
* **(4).**
  * The FLIP §3.1 F-only variant (`α=.65∈[.5,1]`, `h=10⁻⁶≤ε/2`, `η≤.01`) needs only the CRT upper bound `∏2/r` and Chebyshev on short log-intervals. It therefore survives replacing F by `b²+4pg`, M by M′ and L by l.
  * I numerically verified `H(z)−1≤.693D(z)` for `z≥.65`: Δ is strictly concave, the derivative changes sign between 1.859 and 1.861, the maximum is `−3.0015·10⁻⁴` at `z*=1.85984`, and the claimed `Δ(1.86)<−.00029` and `|Δ′(1.86)|<.00011` both hold.
* **(5)** follows from (3) and (4) by the `.307/.693` geometric mean.
* **(6).**
  * Reciprocity gives `(r/n)=1` for each column (`n≡3 mod 4`, `n≡−1 mod r`). The extra annihilator gives a nonsquare `f≤√n` with all columns positive (`n/t` nonsquare unless t is the squarefree part).
  * The b-list gains `2^{−vw}` and the n-list convolution gives `(2τw)^{m₀}/m₀!`. The Euler product outside M up to `√(8Xl)` is `l^{η+o(1)}`.
  * GRH for `(·/f)` with `f≤√X` from `l²⁰` costs `o(1)`.
  * Slack: `3η+101δ+.00003=3.3·10⁻⁵<5·10⁻⁵`.
  * Target sign: `(−p/n)=−(n/p)`.

### 1.6 Sign supply, rank and cover margins (§4)

All replayed with mpmath (30 digits):
* **CORREL exceptions.**
  * `f(.75)=.1272796` and `f′(.75)=.000446`, so the tangent bound `>.12715` holds on `[.5,1.6]`. The grid minimum is .1272795.
  * With ρ capped at .9 the value is `.18993`. The rounding cost is `4.41·10⁻⁵`.
  * The full deletion exponent `.307(ρλ−.006−D(ρ))+.693D(v)−.00004`, with the actual floored ρ, has minimum `.12536>.124`.
* **Rank.** `min_v D(v)+(v−ρ)λ=1−2^{−.45}−.2λ=.129328>.129`, so the rank exception costs `l^{−.12918}`.
* **Good-s count.** `σ−D(ρ)≥.15171` (at `ρ=.4749`; `.15185` at .475). Hence `≥l^{.14}` good s, and `σ≤.6179≤.63`.
* **v-range.** Discarding `v∉[.5,1.6]` costs `D(1.6)=.15201` and `D(.5)=.15343` against .14.
* **Final count.** `.307·.41−.00004=.12583>.125>.12302`.
* **Interval.** `Dnl^{−γ}≤8Xl^{−.0045}<Yl^{−.001}`.
* **Exceptional-set ledger (ν).**

  | deletion | ν-cost exponent |
  |---|---|
  | `v∉[.5,1.6]` | `l^{−.152}` |
  | (4) failure, `ω>100w` | `l^{−2}` |
  | CORREL, all ρ | `l^{−.12536}` |
  | rank | `l^{−.1292}` |
  | `r²|n` | `l^{−6}` |
  | COVER | `l^{−2}` |

  The largest cost, `l^{−.12536}`, is below the supply `l^{−.12302}`. The exponent margin is `.0023`: asymptotic only, numerically vacuous.

**Interfaces.**
* **CORREL.** The bands `exp(l^{.05}/2·16^i)` lie in M, and exactly one prime per band is required. So `ω_M(n)=⌊ρw⌋` **exactly**. I first suspected u could drift from ρ through extra hits in the marked bands, but it cannot.
  * `μ=l^{−D_τ(ρ)}` with `D_τ(ρ)≤D(ρ)` for `ρ≤.9`.
  * `S≤l` fits `A=1`, and `μ≥l^{−1}`.
  * CORREL §6 holds for `X≥(log p)^100`.
* **COVER at scale l.**
  * `C=19` at `l²⁰` exceeds `2ρλ+γ+2≤3.9`.
  * The grid error is `l^{1.26−20}`.
  * All CRT moduli `gF²` are `X^{o(1)}`.
  * The `1/(gF)` sum is `≪l²`.
  * The multipliers `D⁻¹`, `D≤l^{.001}`, and `s≤l^{.63}` fit `K=2`.

## 2. Required fixes (by location)

1. **§1 "Inputs" (pins).** Every pin predates its review: CORREL `48288297a`, FLIP `56f6ae5e3`, DUAL `43e4c4382`, COVER `d0f247406`, DENSE `76f61b8d4`, COUNT `e3bf33684`. Repin to the reviewed versions: CORREL `5b03c1cca`, FLIP `a1ebe043f`, DUAL `dc66d2426`, COVER `34d59edc1`, DENSE `265005188`, COUNT `1aff9c7d1`. Then state that the sections used are unchanged in substance. I checked the CORREL, COVER and DUAL diffs: clarifications only, no change in the statements used.
2. **§0 Label.** Match CORREL's reviewed wording: "in conventional terms CONDITIONAL on Dirichlet GRH and the correctness of Hughes arXiv:2612.15815v1 **including its proof internals** (§§4–8), as adapted in CORREL §§2,6". GRH is also used directly here: at conductor p for the t-pool and the q-equidistribution, and for `(·/f)` in (6). Say so. Add Chebyshev's prime upper bound, Markov and Paley–Zygmund (second moment over t) to the list of tools.
3. **§4, the first paragraph.** Reviewed CORREL §1 requires F, S and `ε_s` to be fixed **before** varying b. Since ρ (and hence S and the profile F) depends on b through v, state explicitly: apply CORREL separately for each of the `≤10⁴` grid values of ρ, take the union of their exceptional sets, and charge `E_ρ∩{profile v}` via (5) with `β(ρ)`. This is implicit in "only finitely many choices of ρ" but should be written out.
4. **§4 COVER paragraph.** Reviewed CORREL §6 states that COVER §2 is proved only at `X=p^.05` and that use at smaller X needs a separate check with `L=log X`. Expand the one-sentence transfer into the explicit substitution list of §1.6 above (C, grid error, `p^{o(1)}→X^{o(1)}`, M endpoint `exp(l^τ)≤X^{1/w²}` eventually, `1/(gF)≪l²`, K and multipliers). That paragraph then serves as the required check.
5. **§3 (4).** State explicitly that FLIP §3.1's F-only variant is applied with F replaced by `b²+4pg`, M by M′ and L by l. Its proof uses only upper bounds (∏2/r, CRT and the prime upper bound), and these survive all three substitutions. The note currently says this only partially.
6. **§1/§2 notation (form).** Symbols are heavily overloaded:
   * t is the split prime, the profile vector `t_i` and DUAL's divisor;
   * H is the level-0 debt and the entropy H(z);
   * D is the class modulus and the function D(z);
   * K counts the CORREL bands and is also the COVER exponent `K=2`;
   * A is the arrival set, a modulus and CORREL's A;
   * M is the prime range.

   Add a short notation table, or rename the class modulus D₀ (as DUAL §5 does) and the COVER K.
7. **§1 Inputs (form).** DENSE and COUNT are listed as inputs, but §2 re-proves the supply and (3) only follows "as in COUNT §2". Say which statements are imported and which are re-derived.

## 3. Debate points and challenges (no fix required)

* **"Two drops at any debt scale" is about b's size, not progress.** Every debt is `X^{1+o(1)}`. The first drop factor is `>4` and the second `≍l^{.0025}`-ish (c is `Y=Xl^{−.0025}` up to the prescribed interval). Nothing compounds. The §0 scope says this; summaries must not say "descent to small scales".
* **Is (M) plausible?** Large `Q_b` needs F to have `>l^{.053}` prime factors of size `X^{1−o(1)}`. That is possible only when `L≥l^{1.053}`, which is exactly the excluded range. At `X=L¹⁰⁰⁰` a heavy-tailed incidence concentration cannot be excluded by anything in the note. I see no cheap route: a second-moment count over q-pairs has modulus `X^{2−o(1)}` against length X. So (M) is a genuine open input, not a formality.
* **Margins.** The supply margin is `1.8·10⁻⁵` and the deletion margin `.0023` in log-power. Both are fine asymptotically and meaningless numerically. The onset is ineffective: `j≥1` needs `w≥1.5·10⁶`, and the g-list needs `≈2·10²⁷` primes with `t≡1 mod g` below `L⁸`.
* **The screens (F1–F4)** are correct. F1 bites at the `t≡3 mod 8` split prime, where `(−N/t)=−1` for an odd square N.

## 4. Coverage, and what was not checked

* **Checked.** All of MICRO §§0–5 line by line at sketch-plus level. All the numerical inequalities listed in §1.6, replayed with mpmath. The toy algebra and brute-force minima in §1.1 (14 chains). The CHARGE §3 lock proof re-read; the FLIP §3.1, DUAL §§2–3, COVER §§1–3 and CORREL §§1,5,6 statements and their interfaces with MICRO; the post-pin review diffs of CORREL, COVER and DUAL.
* **Not checked.**
  * Hughes Thm 24 and Lemmas 31/35, or CORREL §2's adaptation and §6's GRH replacement, beyond reading the statements.
  * The FLIP pivot-moment proof in detail. I accepted it as reviewed (FLIP D) and checked only the substitution.
  * COVER §1's probabilistic growth proof (reviewed by COVER A and B).
  * GRH itself and z84's Lean scope.
  * Any asymptotic simulation, any priority check, or DENSE and COUNT beyond the re-proved supply.

Scratch: `/tmp/tmp.QrstvQYA2d` (`toy.py`) and an mpmath constant script in a separate `mktemp -d` directory. Both ran under 90 s with `ulimit -v 2000000`.

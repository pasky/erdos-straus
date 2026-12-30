# Hostile cross-lab review — z134 ANCHOR (`notes/z134/ANCHOR.md` at `17dcb27a2`)

Reviewer: Claude Opus (side agent z134-ranchorb), independent of the author (Astra). Read from
`git show 17dcb27a2:notes/z134/ANCHOR.md`; `git diff 2585d112f..17dcb27a2` touches only that note (no scripts/data).
Imports read where load-bearing: FUSE §§1–5 (z133), CUT §2 (z132) launch/discrepancy/E-test, FRONTIER §2.1 (★).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof or disproof of ES; no major flaw. One genuine local proof gap
(§4 (7), wrong derivation, true conclusion, repair below), plus scope/label fixes. Triage METHOD-CX agreed;
STATUS delta none agreed.

## 1. Coverage

Checked by hand, line by line:
* §1 payment from a single `m|F`, `m≡−1` or `−p mod b` (k proper, `k≡3 mod 4`, x, V, j integrality, identity).
* §1 tag hypothesis vs FUSE §5: FUSE indeed bounds the absolute Fourier sum over **all** nonprincipal characters
  of order `≤K` (count `≤exp(.0007J)` by FUSE (7)), so the "exponent ≤K quotient" strengthening of FUSE's
  "size ≤K" inversion is legitimate; the ψ/Γ₀ handling matches FUSE §5 and (4).
* §2 in full: lexicographic-first deletion property, discrete Loomis–Whitney, `δ_i≤1−|S_i|/|S|`, `∑δ_i≤log|S|`,
  `E_ν(1−Re χ(x)^j)≤jδ`, the averaged-power tail bound and (3); the Chernoff split (threshold `l³`, `≤8X` characters);
  energy `1−O(1/l)` on H; coset density `>1/2` ⇒ sumset contains a whole coset of `H^⊥`; U/Γ₀ reservation correction;
  tag correction on `Γ/(Γ∩H^⊥)`; odd-q parity in the bank case; lcm chain `O(l)`; combination lemma (≤1 bad class
  mod each prime r, lower linear sieve at level `l⁸`, sifting `l²`, s=4); final constant `O(l^13)+O(J)≤l^15`;
  (2) via Parseval, distinctness of `χ^j|Γ` for `j≤N/(20hl^15)<K`, diagonal `1/binom(N,h)≤1/(XN²)`.
* §3 freezing: endpoints `X=m+1/3`, `32X/P`, `64X/P` at distance `≥1/(3P)` from integers (numerators `≡2,1 mod 3`);
  crossing counts `X^{o(1)}`; E-test of CUT §2 is p-independent (depends on X,T only), so "largest X" is fine; g=1 is
  forced by (5) (with g=2, `(−2p/r)=(2/r)=−1`); no exceptional ψ once C is the whole class; ★ from `11|p+1` with
  `(u,B,C)=(1,(p+1)/11,3)`: `4·1·B·3−1−B=11B−1=p` ✓. Admissibility (6) exception counts, including Rankin
  `∏(1−r^{−.5})^{−1}=exp(O(a^15))=X^{o(1)}` and the `ω≤l^.25` divisor count `X^{o(1)}`.
* §4: neighbour set under `p≡−b²/4 mod q`; two-q observation (`Q²>4X`); CRT cosine product omitting the q-coordinate
  (parent-dependent phase), unit-digit second moment `<1/2`, GRH in classes mod 8P, ET + Markov to `exp(−.012J)`,
  which is strictly below CUT's threshold `exp(−10⁷Z log Z)=exp(−.01J)`; degree `≍2^J/R`; ambient nature of FUSE
  §§3–5 deletions (they depend only on c, P and the fixed tag roots) and the averaged transfer `O(l(K^{−5}+e^{−.0002J}))+O(R/2^J)`.
  Avoidance costs `O(P)` per old vertex. Vertex cap: `log #V≤(d+1)((J+1)log2+log 2K)≈.0000693 l<.0002 l=log L^.2`.
* §5: box sizes/lengths, `|C_j(B)|≤|Γ|^.8(4j)^r=X^{.8+o(1)}`; the per-(u,T,ε,j) count of q whose box can incur
  (`≤4` lifts, `O(j²m_i^.8)` coordinates per factor, `q<M`); mean cost `X^{−.2+o(1)}L`; u=1 is automatically
  excluded since its term has weight 1 > `X^{−.1}`; Haar/GRH box and fibre counts (Fourier ℓ¹ norms `X^{o(1)}` and ≤1);
  fibre `≤2/3` on an interval of length `≥2`; existence of a low-cost box retaining `≥.99`; `8X·.8^{N−2}→0` at `N=n`;
  ratios generate Γ ⇔ no nonprincipal χ constant on `{−q_i}`.
* §6: A-part of `F(b)` is exactly `T q₀^ε ∏_S q` (lifts mod `r^{⌈10l⌉}`, mod `q²`, `t₀∤F(b)` via `b²−16H²`);
  launch supply for `t₀` (sieve to `l⁴`, large r cost `O(L⁹/l³)≪L⁹/(lw)`) and equivalence of `(H,(t₀+1)/4)=1` with
  CUT's "exclude `m≡−1 mod r`" at `m=Pq`; (9); closure sieve and component closure (q-side: all of `𝒩(q)` taken;
  b-side: every non-𝒬 prime in the dyad forbidden); Bonferroni truncation at `≈L^.4` (`σ_{k+1}≤(O(L^.2))^{k+1}/(k+1)!≪ρ`,
  term count `exp(O(L^.4 l))=Y^{o(1)}`); integer upper count (10) with `lcm(A,B)≤Y^.6`; complementary-divisor
  reduction to `m≤2√Y`; the two cost computations `L X^{−.04}` and `L²X^{−.19+o(1)}`, times `L^.2` vertices.
* §7: (12), the `|A|>3J/4` trivial case vs `4^J R^{−2}K^{−99}`, the u-uniqueness/`O(1/R)` digit probability,
  `y|u` (y∤R since `W>2a^40`; b a unit at `Pq`), the P_* discrepancy majorant, final ratio
  `(log P)(K^{−1}+RK^{99}e^{−.03J})→0`; pruning (sampling `K^20/D₀`, conflict cost `U₀K^{−59}`, truncation,
  iterated deletion) and the forced cycles (`V≤E(1/(c_δ n)+K^{−19})<E`).

Replays (one process, `ulimit -v 2000000`, `timeout ≤120`, scratch `mktemp -d` = `/tmp/tmp.xkrd8YpFCh`, sympy via uv):
* §1 payment: 244 hits `m|F`, `m≡−1` or `−p mod b`, g=1, random `p≡1 mod 4` in `[10⁶,10⁷]`, `b=4t≤2000`: all
  satisfy `k≡−p mod b`, `1<k<p`, `k≡3 mod 4`, `gt|x`, `k|V+t`, and `4/p=1/x+1/(pgtj)+1/(pgVj)` exactly (Fractions).
* §2 toys: 300 random lists in `ℤ/m` (`m≤400`, `s≤9`): `∏|S_i|≥|S|^{s−1}` and `δ_i≤1−|S_i|/|S|` always; max
  `∑δ_i/log|S|=0.721`. 141 coset-density instances: sumset always contains the whole coset (0 failures).
  Combination lemma: 3,000 random pairs in `ℤ/n`, n `{2,3,5}`-smooth: never more than one bad class mod any prime.
  Interval fibre bound: exhaustive `m<60`: max fraction exactly `2/3`.
* §4 (7): see F1 below — 1,013/1,013 random instances refute the stated implication; my corrected one holds 1,013/1,013.

**Not checked:** FUSE §§3–5 internals (Kummer/Hecke KIT §7.2, (6)–(8)) beyond their stated outputs; the §7
"Large coordinates" extension of FUSE's test to α free (read for plausibility only: FUSE (7) already counts all
`|Γ_α|` choices and the low-conductor test is conductor-based, so I see no gap, but did not re-derive §4's two cases);
GRAFT §3 ("inversion below n"); CUT's launch/lock constants beyond the threshold comparison; GRH/ERH; any onset
(the asymptotics need astronomically large p, e.g. `n>l^15` needs `w>15⁵`, `d≥1` needs `l≥10^13 a log a`); no
large-scale or priority check.

## 2. Findings and required fixes

**F1 (proof gap, §4 condition 2 / (7); required).** "A violation gives `q|b²(Tu)²−1`" is false. Counterexample:
`q=7, b=3, c=10≡b (mod 7)`, `Tu=7`: `c|qTu+1=50` but `7∤9·49−1=440`; random large instances
(`q≈1.5·10⁴`, `b≈1.5·10⁵`, `c=±b+hq`) refute it every time. The conclusion (cost `X^{.05+o(1)}=o(Q/l)`) is still true.
Replacement: write `c=σb+hq`. If `h≠0`, from `qTu≡−1` and `hq≡−σb (mod c)` get `c | σbTu−h`, a nonzero integer
(`|h|≤P<X`) with log `X^{o(1)}`. Since condition 1 already makes every member admissible (`ω(c)≤l^.25`), it has
`X^{o(1)}` such divisors c in range, each fixing `q=(c−σb)/h`; summing over `T,u,h,σ` costs `X^{.05+o(1)}P`. If `h=0`
(c the parent), `b|qTu+1` puts q in one class mod b and `q<b`, so at most one q per `(T,u)`. Note the divisor count
**must** use `ω≤l^.25`: `d(σbTu−h)` itself can be `X^{a^{30}/w}`. State also that (7) at `c=b` is needed only for the
seed/first layer and is otherwise subsumed by §5.

**F2 (scope, §0 and Theorem B; required).** Say explicitly that the overwhelming majority of the component's b-vertices
are degree-one leaves (ratio leaves : internal `≈(N−1)·2^J/R` per layer), so the component lies **outside** the FUSE tier
`n≤I_b≤K` at almost all its b-vertices, and at all of them when `N=2K`. Theorem B therefore refutes local forcing
only for principles that allow tier vertices whose neighbouring q's have out-of-tier b's; a principle requiring
minimum b-degree `≥n` on a closed component is untouched (it needs cycles — exactly §7). §8 says "boundary leaves are
real" but §0's "branching on both sides to growing depth" invites the stronger misreading. Also state why `N=2K`
is included (to cover the `I_b>K` tier) — currently unexplained.

**F3 (label, §0; required).** "per selected q in §3" → §4 (condition 1; Theorem B is stated in §3 but proved in §4).
Complete the input list for the examples: Erdős–Turán, Bonferroni truncation (lower and integer upper), Rankin,
Markov; for Theorem A add the multiplicative Chernoff bound. Theorem C also uses FUSE (5) and Theorem A's variant;
say "§7 CONDITIONAL on the unreviewed §7 extension of FUSE §§3–5" until a FUSE-side reviewer checks it.

**F4 (clarity, recommended).**
* §3: the target `o(Q/l)` for exceptions in Ω only makes sense via §4's two-q observation; add a forward pointer.
* §2: note that the near-character set is defined on the **non-reserved** list and the reserved slots enter only
  through the `O(J+1)` term (correct as written, but easy to misread as the full list).
* §2 bank case: say explicitly that all tag slots are reserved there (each tag occurs once in `P·∏bank`), so the
  coset representative uses q's only; this is what makes the odd-q parity automatic.
* Theorem A/B consistency (worth one sentence): at an internal b of Theorem B with the tag hypothesis, Theorem A
  forces a χ of order `>K` near 1 on almost all bank q's; heuristically the box construction makes such a χ easy to
  find (a low-frequency coordinate character `e(kx_i/m_i)` varies by `O(k m_i^{−.2})` over the box, and a pigeonhole
  choice of k fixes the offset when `m_i` is large; the J tags and the few cofactor primes cost `≤l^15` anyway), so
  the two theorems look mutually consistent — and (1) is far from contradictory on its own. Reviewer heuristic only.

## 3. Debate / challenges to the author

* **Is Theorem A's gain material?** It upgrades FUSE's excess from `N^{1/2−o(1)}` to `N^{1−o(1)}` by testing
  `‖χ(r)‖` (absolute) with all prime occurrences of `D′`. Correct, but the box examples of §5 have collision rate
  `≈|Γ|^{−.8}`, i.e. excess `|Γ|^{.2}≫N`; so no upper bound of the needed type `N^.99/|Γ|` can come from local
  arithmetic, which is precisely Theorem B. The note says this; the WAVES line should too (NULL-for-ES, METHOD-CX).
* **Does Theorem B vary p illegitimately?** No for its stated purpose: it refutes a *universal* local forcing
  principle. It says nothing at a prescribed p or at positive mass, as §§0,3,8 state. Mass `≤X^{−.999+o(1)}` ✓.
* **Theorem C's "forced picture"** is an implication from an unproved positive-mass hypothesis; its only new content
  over FUSE is the pairwise-coprime large-prime structure at each q and the existence of cycles. It is not a barrier
  and not progress on the tier mass; triage stays METHOD-CX.
* **Falsifiers.** F1–F4 screens in §8 are appropriate; examples are ★-soluble, so no ES counterexample is suggested.
  No numerical falsifier is possible at these scales.

## 4. Triage

METHOD-CX (FRONTIER §6 one line, merged with the FUSE/TENSOR concentrated-branch line: "closed actual components
with full q-neighbourhoods and generation can miss both targets mod b; local forcing fails, positive mass needed").
Theorem A: a strengthened necessary condition, NULL for STATUS. STATUS delta: none.

# Opus hostile review (final supplement R2c): z102 RECORD §§18–21

Assigned range **5cd31548e..5b5fd874a** (single commit 5b5fd874a, `notes/z102/RECORD.md` only: §0, small edits in §§16–17,
new §§18–21). Earlier Opus reviews: `REVIEW_RECORD_OPUS.md`, `_R1B_`, `_R1C_`, `_R2_`, `_R2B_`. Reviewer: Claude Opus (cross-lab).

**Verdict.** I found no mathematical error. The following are correct as stated:
* the §18 deterministic bridge;
* the BV almost-all theorem (§§18–20), uniform in K, N and Q within the stated ranges;
* the conditioned matching majorant and its CRT transfer (§19–20);
* the LLL non-pointwise remark;
* the Selberg-weighted prime version and both quantile bounds (§21).

**No new record gate.** The ES-level consequence ("almost every hard prime in any N consecutive integers / progression has a
Type I solution", exceptions `N exp(−c√log N)`) is weaker than STATUS §1A. That row gives
`E(N)≪N exp(−c(log N)^{3/4})`, including short-interval and AP variants (`paper/es-mn-short-note`). The note itself disclaims
any improvement of the exponent. What is new is method-specific: the solutions are *paid fresh maxima* of the record path, and
the normalized excess has scale 1/log p in prime probability. Triage **METHOD-CX** with STATUS delta none is appropriate. A
FRONTIER line ("record path pays for almost all p; best early paid excess ≍1/log p in probability; pointwise forcing still
open, §20 LLL obstruction") could be added at export. No required fixes.

## 1. §18 bridge — PASS
* (B) forces (x,y)=1. With `d=(p(x+y)+1)/(4xy)`: n=1, `4dxy≡1 (p)`, so p∤d, and e=x+y gives opposite signs via z99 §1.
* The first crossing of inverse slope x at a budget y′≤y yields a fresh row with `x′/n′≥x>y/1.3≥y′/1.3`. Since `x′<y′≤y`,
  n′=1 and x′≥x, so `y′/x′≤y/x` and [x′,y′]⊂[x,y].
* y′/x′<2 places the row outside the §17 band, as stated.

**Cells and the upper end.** U=1+i/(2K)<1.5 and y<(U+0.3/K)L<1.5L, so the cells within a scale are disjoint, and scales L and
2L are disjoint. Apply the bridge with L replaced by UL: `y/x≤1+0.3/(KU)≤1.3`. Hits in different cells therefore give distinct
fresh maxima. The top cell stays below 1.5L, and `1.5H^{1.01}≤exp(Kσ)`.

**Uniform supply.**
* Ranges: `q≥L/A≥H^.98`, `H^.95≤r≤1.5H^.97<H^.98`, disjoint.
* The classes `q≡(−θ⁻¹−B)/A (4B)` (using Br≡B mod 4B from r≡1 (4)) and `r≡−(θB)⁻¹ (A)` are reduced. The remaining labels
  `p≡−y⁻¹ (q)`, `p≡−x⁻¹ (r)` follow from (B) mod q and mod r. ✓
* The weights are uniform in θ, because the main term li/φ(modulus) does not depend on the class and BV is taken with the
  maximum over classes.
* Error: each count is ≪L/(AB) by spacing, so one count error enters with multiplier O(1/L). Summing over B at fixed A, then
  over A, gives O((log H)^{−9}). Since `log H=δKσ≥10K`, this is o(K^{−2}) **uniformly in K**. The moduli 4B≤4H^.05 sit on
  windows ≥H^.97, far inside BV range.
* Main terms: `Σ1/φ≪log` and the coprime harmonic mass ≫log²H (union bound <1) give per-cell weight ≍K^{−2}, hence μ≍log H/K.

## 2. §19 matching majorant — PASS
* Sparsity at a vertex:
  - at q: `y` lies in one class mod q, so O(H^.03) values of y, each determining (B,r) uniquely; O(H^.02) choices of A;
    conditional probability ≤H^{−.95}; total ≤H^{−.9}.
  - at r: O(H^.06)·O(H^.05) edges, probability ≤H^{−.98}.
* Two labelled endpoints determine at most one edge (B<q, A<r, cells disjoint).
* Pointwise inequality: if C=0, this is even Bonferroni over a matching. If C≥1, `P≥2Σ_{k even}M_k≥0`.
* `E M_k` deviates from μ^k/k! by at most `μη μ^{k−2}/(k−2)!`, and `E C≤μη`. Conditioned on a touching pair, the three
  prescribed vertices contribute a factor ≤2³(1+η)³ and the rest ≤e^μ.
* With μ≤.05 log H/K and m=2⌈log H/K⌉ the Taylor tail is ≤(e/40)^{m+1}, and `μηe^μ≤H^{−.6}`. Hence
  `E P≪exp(−c₁ log H/K)` uniformly in θ. ✓
* Q-discards:
  - smooth step: primes ≤H^{c/δ}≤H^.3 never reach the vertex ranges;
  - bounded step: Q≤exp(exp(cKσ)) has ≤H^.3 prime factors ≥H^.95, at deleted weight O(H^{−.4}). ✓

## 3. §20 transfer, LLL — PASS
* Synthetic small residues coincide with the actual ones at every hard p>2H^{1.01}. On a full period, CRT makes the large
  residues independent and uniform (all vertices are coprime to Q), conditioned on the small residues.
* After averaging the thinnings, each expanded term is periodic with period ≤H^{3(m+2)}. There are ≤H^{3(m+2)} terms
  (edges ↔ (x,y), ≤H³ of them).
* Total discrepancy is `exp(O(δ²log N))`, which is negligible against `N exp(−c₁δσ)≥N^{1−o(1)}`. Small primes cost
  ≤`N^{1.01δ/σ₀}`.
* Random-half step: for a hit set of size h<γσ≪JK, the probability that all hit cells are deleted is ≥3^{−h}. So
  `#{<γσ hits}≤3^{γσ}·N e^{−c₁δσ}`. ✓
* LLL: the events on vertex-disjoint edges are mutually independent. With x_e=2P(E_e), every neighbourhood product is
  ≥1−O(η)>1/2, so the avoidance probability is ≥exp(−O(log H/K)). This is a correct non-pointwise obstruction, given the
  unit-residue model.

## 4. §21 sieve weights and quantiles — PASS
* ℒ is divisor-closed, so the standard Selberg algebra applies.
  - `λ₁=1`. Indeed `|λ_d|≤1` (standard; the note's `≤d` is weaker but sufficient).
  - The gcd/Möbius computation gives `E S=1/G₀`. S=1 at primes >D.
  - G₀≫log N after removing the band (Mertens factor log(1.02/.95)≈0.07).
  - The band [H^.95,H^{1.02}] contains all large vertices (q≤1.5H), so conditional independence holds.
  - The discrepancy factor D⁶=N^.18 is negligible.
* **Upper quantile:** K=⌊log N/s²⌋ gives σ≥s and exp(Kσ)≤N^{1/s}≤N^α. Failure probability is O(e^{−cs}) among ≍N/log N hard
  primes (PNT), and R≤0.3/K≈0.3s²/log N. ✓
* **Lower quantile:** an excess ≤τ<1 forces n=1 and x<y≤(1+τ)x, i.e. one reduced class mod 4xy≤4N^{2α}.
  - Brun–Titchmarsh holds uniformly (α<1/2).
  - The inner sum is `≪τ+log(2x)/x`, using `1/φ(y)=(1/y)Σμ²(d)/φ(d)` and multiples of d.
  - The total is `≪τ log N+τ log(2/τ)`; with τ=b/log N it is ≪b. ✓
  - "All admissible pairs" version: excess <1 gives n=1 and y<2x, and the bridge produces a paid fresh maximum with no larger
    excess. ✓

## 5. Bounded checks (all <90 s; own code)
* **§18 bridge on real primes:** the first 60 Mordell primes above 10⁶, my sweep to y=6000. All 32 pairs satisfying (B) with
  x<y≤1.3x have a paid fresh maximum with n=1 and [x′,y′]⊂[x,y], `y′/x′≤y/x`.
* **Selberg weights** with a removed prime band (D=300, band 17–37; 133 moduli): λ₁=1, max|λ|=1, and `E S=1/G₀` exactly.
* **§19 pointwise majorant:** 3000 random bipartite success multisets, m∈{0,2,4,6}: `P≥1[no success]` always.
* **Illustration only** (not a test of an asymptotic statement): for 300 hard primes above N, α=0.4, the R·log N quantiles
  (5/25/50/75/95%) are 0.70/3.45/11.8/30.6/131 at N=10⁷ and 0.71/3.79/8.78/24.2/82.1 at N=10⁹.

## 6. Prior updates
All R2b optional items were applied: §0 lists §§15,17 as PROVED (elementary) and 29761 as CERTIFIED; the Burgess condition is
stated; the §17 hypothesis is weakened.

## 7. Optional
* (i) In §18 or §0, cite STATUS §1A / `paper/es-mn-short-note` and say explicitly that the ES-level corollary is weaker.
* (ii) §18: note that the bridge is applied with L replaced by UL in each cell.
* (iii) §21: the bound `(N/log N)e^{−cσ}` is meaningful relative to the prime count only for intervals near N (as used in the
  quantile theorem); say so.
* (iv) Cosmetic: `|λ_d|≤1`.

Not checked: literature priority for the method-specific quantile statement (internal only); BV/BT/Burgess constants; whether
`paper/es-mn-short-note`'s progression uniformity covers steps as large as exp(exp(cKσ)).

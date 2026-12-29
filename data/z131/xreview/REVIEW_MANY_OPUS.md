# Hostile review of z131 MANY at `24920c116` (Opus)

Reviewer: Claude Opus (Pi side agent `z131-rmany`), working independently and from the other lab than the Astra author.
Object: `git show 24920c116:notes/z131/MANY.md`. The commit touches only that note, with no scripts or data. I also read the cited inputs:
WIDE (`643c46606`, branch `side-agent/z131-wide`), INTERSECT (`23d29bcd8`, branch `side-agent/z131-intersect`), COVER §§1–3 and CHARGE §3 at
`24920c116`.

**Verdict: ACCEPT-WITH-FIXES** as a **CONDITIONAL** result (on (H), plus GRH and the listed inputs). No CLAIMED proof of ES, no major flaw.
Triage NULL (partial transfer input) is right. STATUS delta: none.

## 1. What is claimed (restated)

Let p≡1 (4) be a large prime, w=log log p and d=⌊.002w/log w⌋. Let D be the product of d primes in (w³,2w³], b uniform in a
progression mod B≤L^.01 with D|b, and s∈(z/2,z] with z=2^{w−d/3}≈(log p)^{log 2}. Let Φ be a Boolean test on the 𝓜*-primes of b
and F=b²+4pg₀, with model probability π. Then, outside mass π2^{−2d/3+o(d)}+O(L^{−20}), at least 2^{2d/3−o(d)} distinct s have, for
some g|D:
- all primes of n_s=4bs−1 split for −pg;
- an exact prime profile up to Z₀;
- roots c²≡−4pg mod n_s that are 2^{−w+d/6}-dense.

Consequently there is c∈(X/4,X/2), i.e. c<b/2, with a CHARGE-locked Type II lift of credit bs and unrestricted minimum debt c at that
level.

## 2. Line-by-line checks (all by hand unless marked [replay])

**Parameters (§1).**
- log D≤d(3log w+log 2)≈.006w, so D≤L^.007 ✓.
- The bands lie at exp(exp(w^.7+O(w^.3))). They are inside (L^C, exp(L^{1−η})) and all lie in block 1, where they cost O(K)=O(w^.3)
  of mass ✓.
- With η=w^{−.02}, exp(L^{1−η})=exp(L/e^{w^.98}). This is **exactly** INTERSECT's upper endpoint, so η is forced by (H), and that is
  the source of the −(1−log2)w^.98 term ✓.
- 𝓜*⊂(z,Z₀] ✓. Nj=(1−η)w−O(N)=w−w^.98−O(w^.1)=w−o(d), because w^.98=o(w/log w) ✓.

**Reciprocity and lift (§§1, 4, 5).**
- g|D|b gives n_s≡−1 mod every q|g, so (q/n_s)=1 ✓. Then 1=(−pg/n_s)=−(n_s/p) ✓.
- Lift algebra: 4A≡1 mod n_s, integrality, k≡3 (4), x=AV, (V,c)=1 and (U,x/g)=A/g ✓.
- CHARGE §3 (2) with R=gU²≤p^{.2+o(1)}, W=c≤p^.05 and x/k≤p^{.05+o(1)}: both left sides are ≤p^{.7+o(1)}<k ✓. W>1 holds since
  c>X/4 ✓.
- n_sλ≤8X2^{−d/6}<X/4, so the arc (X/4n_s, X/2n_s) has length ≥λ ✓.
- [replay] 300 random instances: p≡1 (4) prime in [10⁷,10⁸], D=3·5·7·11, g|D with all primes of n split for −pg. In every case the
  root, k, x, V, gcd and credit/debt identities held and (n/p)=−1 (0 failures).

**(H) against INTERSECT §1 (1) at `23d29bcd8`.**
- The parameters match: ν=u−s with |ν|≤z<L; the class modulus 4suB≤L^{1.42}≤L^{10}; g|D≤L^{10}; g₀≤L; x≍Xsu∈[p^.049,p^.051];
  M,N′≥x^{1/(2w²)}; the same K, w₁ and bands.
- Mark classes C=−u (r|b) and C=4suβ−u (r|F). Then C(C+ν)≡0 exactly at r|1+64pg₀s² or r|1+64pg₀u². This matches INTERSECT's
  exclusion and MANY's "declare no hits" patch, which costs O(L^{1−C})·L^{10}=O(L^{11−C}) after the truncations ✓.
- INTERSECT's closing **Limit** forbids letting α, β, γ depend on the observed marks. MANY's α, β, γ depend on m, k, h′ only. Their
  𝓜* tests sit at the classes mk≡0 and mk≡−ν, which are disjoint from the marks ✓.
- The extra twist (g/k) is constant on the fixed class of k mod 4suB (because D|B). (H) for general g therefore reduces to g=1, as
  the note says ✓.

**Off-diagonal (3).**
- R−1=∑_kλ(k)C_g(n/k) on squarefree large parts ✓. With absolute values the bound is 2^a−1≤2^{1+a}, and
  a∑_j binom(a,j)/(1+j)≤2^{1+a} on squares ✓. [replay] Checked exactly on 2000 random sign vectors and for a≤39.
- (4): the smallest ⌊a/20⌋ large primes have product ≤n^{1/20}<X^.06. The divisor sum is w^{O_q(1)}, and
  O(2^{20q}log w)=O(w^{.555}log w)=o(d) at q=.04log w ✓.
- Truncation: Hölder with exponents (12/11,12) and q=12 gives L^{−50+o(1)}≤L^{−45} ✓.
- Separation: u|m and the class of m are forced. The Q-pair bookkeeping makes m≥X^.18 whenever the weight is nonzero, which is what
  (H)'s length condition needs. The band factorisation of n_u is unique because γ kills band primes in h′/s. The total loss is
  ≤L^{16}, against L^{−200} ✓. The note's "L^{12}" understates my count (L^{10} for the coefficients plus about L^{5.8}) but is
  harmless.
- g≠g′ across s≠u costs nothing analytically, since only the β twist is used ✓.

**Unsigned moments (5)–(6).**
- Block calculation: −w from the no-hit product, plus (1−η)w(1−log2) or (1−η)w(1−2log2) from Stirling at j≈hw. This gives exactly
  −wlog2−(1−log2)w^.98 and −2wlog2−(1−2log2)w^.98 ✓.
- The error is O(K+log w) per block, so O(w^.3+w^.1log w) in total ✓. GRH is genuinely needed even for the small-modulus character
  (gg′/·) at r≈L^C, where Siegel–Walfisz does not reach. GRH is assumed ✓.
- Independent-copy comparison: the classes 0, ±β, (4s)^{−1} and (4u)^{−1} are pairwise disjoint mod r except at the O(L)
  exceptional primes. The total variation is O(L^{1−C}) absolute, and z²4^dL^{1−C}≪L^{−80} for C≥1000 ✓.
- The off-diagonal relative error O(1/z) comes from the no-hit primes below L^C ✓.
- Diagonal: 4^dm_{gg′}/m=2^{d−w+O(w^.98)}→0, and ∑m_gm_{g′}=m²≪m ✓.
- Chebyshev: π log²z(1/(zm)+1/z)=π2^{−2d/3+o(d)} ✓.

**CRT transfer.**
- The inversion truncation (1+3^t)·binom(H′,t), grouped by prime, is ≤(1+3^t)∑15^i binom(V,i) ✓. [replay] The truncated-Möbius
  bound was verified exhaustively for 3000 random Boolean functions on ≤8 positions.
- Moduli and term counts: Z₀^t, exp(tL^{1−η}) and the squared cutoffs are all X^{o(1)}. The four Q-primes give modulus X^{.76},
  against length X/B ✓.
- The tail needs √w>1215·24e, i.e. w≳6·10^9 ✓ (asymptotic).

**Diagonal (7)–(8).** e lies above Z₀ and is disjoint from Φ and W′. There is one class mod e, with length ≥X^{.94}/B. The bound
π m_g e^{o(d)} is relative and the errors are absolute ✓. The g≠g′ same-s terms use m_{gg′} ✓. Off-diagonal: z²4^dL^{−40}≈L^{−38.6} ✓.

**Distinct s (§4).**
- Discarding b with two successful g at one s costs π2^{5d/3−w+o(d)} ✓.
- Discarding a_s>3d/q costs π2^{−7d/3+o(d)}, after which max T≤2^{o(d)} ✓.
- 𝓜* squares cost zL^{−C} ✓.
- Sieve: the fundamental-lemma step is deterministic per b. McDiarmid gives exp(−cz^δ/log²z), and the period e^{O(z)}=p^{o(1)} ✓.

**Spacing lemma (§5).**
- log(4/λ)/log(2−ξ)≤w−d/6+1.45ξw+O(1)=w−.152d+O(1)≤w−d/8 ✓. The middle phase needs 4w^.2 steps and the final phase O(log w) ✓.
- Failures: m′−needed≥d/8−w^.98−O(w^.2)≥d/20 eventually ✓.
- Step bounds: δ/ξ≈5·10⁴w^{−.1}log w, 1/k=w^{−.1} and 2√δ=2w^{−.05}, all ≤w^{−.04} eventually ✓.
- Final union: binom(m′,l)w^{−.04l}=exp(−Ω(d log w)) once .04 log w>log(e·m′/l)≈log(e·10⁴log w) ✓.
- The near-period bound is uniform in growing δ, k (subadditivity and Kneser/Cauchy–Davenport), and the grid errors are
  O(4^{m′}/r)=O(L^{1.39−C}) ✓.
- The final-phase Markov step v→v^{3/2} correctly avoids a union over 2^w arcs. The empty-arc ⇒ ≥3λ/4 uncovered argument holds ✓.
- [replay sanity] Subset sums of m=14 and 18 random nonzero prime-grid shifts (primes ~10⁶–10⁷, 150 trials each) behave like random
  points: the gaps ≥2^{−m+σ} vanish once σ≈log₂m+2 bits, e.g. P≈.01–.03 at σ=4. No conflict with the lemma, since the slack d/6 is
  ≫log₂w.
- Orientation shifts: the second digit makes (n_s/r) mod r uniform nonzero, independent of Φ and of the lists, which are
  first-digit or exponent tests ✓.
- The augmented positions (r, value) are mutually exclusive, do not increase the number of hits, and need X^{o(1)} terms ✓.
- Summing over z2^d pairs: π2^{2d/3+o(d)−Ω(d log w)} ✓.

## 3. Debate and stress points (no flaw found, but scope matters)

1. **Onset.** [replay] I evaluated the explicit inequalities behind every o(d), each "eventually" and the spacing slack, with
   mpmath. They all hold only for **log w≳800**, i.e. p>exp(exp(e^{800})). The tightest constraints are zm≥1 (needs (2/3)d log2 >
   (1−log2)w^.98, from log w≈620) and the spacing slack (w^.98<3d/40, from log w≈800). This is not an error ("Ineffective" is stated),
   but the d-scale theorem is purely asymptotic. Its margin is w^{.02} against log w, so any further loss of size w^{.98+ε} or
   ≫d·(small constant) would break it.
2. **Strength.** The relative saving is 2^{−2d/3}=exp(−Θ(log₂p/log₃p)), and the absolute remainder is O(L^{−20}). It cannot be charged
   to sets of density below about L^{−20}2^{2d/3}. For example, WIDE §4's distinct second outputs have density
   exp(−10⁶w(log w)²)≪L^{−20}, and D|b must already have been planted. Calling it a "partial transfer, not a third drop" is correct.
3. **(H) is the whole analytic content.** Its source INTERSECT is "PROVED relative to Hughes proof internals" with Review: none. It sits
   on an unmerged branch outside MANY's ancestry. MANY's CONDITIONAL label is therefore the right one; it must not be upgraded until
   INTERSECT is cross-reviewed.
4. **No hidden independence.** The theorem does not give independence of the chosen (s,g,c) from Φ or from the incoming roots, and
   it says so. The errors are uniform but not adaptive.

## 4. Required fixes (by location)

1. **§0 Label and §2 (H) heading:** pin INTERSECT as `notes/z131/INTERSECT.md` §1 (1) at `23d29bcd8` (branch
   `side-agent/z131-intersect`, Review: none). State the specialisation: ν=u−s, d=4suB, g|D, 𝓛=𝓜*, C=10⁹, with η=w^{−.02} forced by
   𝓛's upper endpoint. Note that INTERSECT and WIDE (`643c46606`) are not in MANY's ancestry, so integration must land them or point
   to the commits.
2. **§0 Label:** list WIDE §§3, 8.2–8.3 (`643c46606`, unreviewed) as method sources, since the inversion, majorant transfer and sieve
   are cited "as in WIDE §8.3". Alternatively, assert that the restated versions are self-contained.
3. **§0 Result/Scope:** quantify d≍.002log₂p/log₃p, the saving exp(−Θ(log₂p/log₃p)), D|b, s≍(log p)^{log2} and c∈(X/4,X/2) (so
   c<b/2). Say that the result is useful only for π≫L^{−20}2^{2d/3}, and that the onset is astronomically large (log₃p≳800 for the
   displayed o(d) bookkeeping).
4. **§4 sieve:** "(all exceed B)" needs z^δ>B, i.e. δ>.0145, which conflicts with "δ sufficiently small". Fix δ∈(.015,1/4)
   (linear-sieve positivity at level z^{1/2}), or treat the primes dividing B as fixed digits.
5. **§3, (6) proof:** write the diagonal costs as O(π m_g) and O(π(m_{gg′}+m_gm_{g′})) plus absolute errors, so that the π-relative
   form is explicit.
6. **§2 cost count:** correct "O(L^{12})" to an honest count (≤L^{16} including the coefficient normalisation). This is cosmetic.
7. **Review line:** record this review.

## 5. Coverage and what was not checked

- **Checked:** every displayed estimate and parameter inequality in §§1–5; (H) against INTERSECT §1's statement and Limit; the CHARGE
  §3 (2) hypotheses; COVER §1's near-period and overlap bounds at growing δ, k.
- **Not checked:** INTERSECT §§2–5 and WIDE §§2, 7 (the Hughes operator internals, which carry (H)); CORREL §§2–3 (GRH prime and Perron
  estimates); the Hughes paper; WIDE §8.3's original text beyond what MANY restates; priority. No Lean.
- **Replays:** `chk.py` (lift and reciprocity on 300 instances, the C_g identity and bounds, the inversion bound), `thr.py` (onset
  thresholds, mpmath) and `sp.py` (spacing sanity). All ran in one scratch directory, `/tmp/manyrev.Iixthr`, under uv, ulimit and
  timeout, each in under 90 s and under 3 GB of virtual memory. The scripts are not committed; they are reproducible from this
  description.

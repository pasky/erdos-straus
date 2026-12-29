# Hostile cross-lab review of z131 DENSE at `76f61b8d4` (Opus)

Reviewer: Claude Opus (side agent z131-rdense). Object: `git show 76f61b8d4:notes/z131/DENSE.md`. `git diff
a0563abc2..76f61b8d4` is one commit and touches only this 103-line note: no scripts, no data. Inputs read at `a0563abc2`:
CHARGE §3 (the unrestricted lock) and §4 (the template for the first drop), BIT §§1–2 (the pooled old locks and the
root-interval argument), and SIGN §§1–2 (notation and the GRH prime-character estimate).

**Verdict: ACCEPT-WITH-FIXES.** I found no CLAIMED proof of ES, no major flaw and no circularity. Theorem (1) holds as
stated for sufficiently large p, with no effective onset. I checked every exponent, including all powers of L, and the
uniformity in P, in B and in the dyad of q. The required fixes are clarifications. The most important one (R1) pins down
what the L-power in (1) is measured against, because that fixes the quantitative target of the companion bad-set lemma.
I agree with triage **NULL** (partial descent input) and STATUS delta none.

## 1. What is proved (my restatement)

Fix a large hard prime p. Put L=log p, w=log L, X=p^.05, a=.6, a fixed η∈(0,.01] and a fixed block count N. A
*profiled* P is squarefree, with exactly j=⌊ahw⌋ prime factors in each of N blocks of log log r/w ∈ [0,1−η] and all of
them in [L²⁰, exp(L^{1−η})]. So J=Nj∼a(1−η)w and log P=o(L). The weight W(b) is the largest number of profiled
divisors of F(b)=b²+4p in a single dyad.

A b∈(X,2X) is an *arrival* if some m=Pq=4H−1∈(32X,64X] (P profiled, q prime) divides F(b) and some prime
t∈(L⁸,L¹⁶] gives the CHARGE §4 two-level first drop, with exact unrestricted minima (1,H)→(H,b). The theorem says
that for every B≤L^.15,

  ∑_{arrival b, B|b} W(b) ≥ (X/B)·L^{−1+(1−η)a(1−log a)+o(1)}.

Proof shape. For each split profiled P, run BIT §2 at a single dyad of q: there are ≫Q/L good q, and for each of them
≫2^J/B values of b. This gives the tuples (P,q,b). Each b has O(1) choices of q, and for fixed (b,q) at most W(b)
choices of P. Then sum 2^J/P over P by blocks, using Stirling.

## 2. Line-by-line checks (by hand, with numeric confirmation in §4)

**§1, definitions and exponents.**
* D(.6)=.4+.6 ln .6=.093505 ✓.
* −η−(1−η)D(a)=−1+(1−η)a(1−log a) ✓ (algebra; identical numerically).
* At η=.005 the exponent is −.09804>−.10 ✓. At η=.01 it is −.10257, so the final "≤L^.10" really needs η≤.005, as the
  note says ✓.
* Blocks: r≥L²⁰ gives log log r/w ≥ (log 20+log w)/w>0. r≤exp(L^{1−η}) gives log log r/w ≤ 1−η ✓.
* "Not split in W" is correct. An odd r≥L²⁰ dividing b²+4p cannot divide b (otherwise r|4p), so −p is a square mod r ✓.

**§1, the arrival levels.** I rederived each item independently.
* k₀=(p+4H²)/t ≡ p·t⁻¹ ≡ −p ≡ 3 (mod 4), using p≡1 (mod 4) in all six Mordell classes and t≡3 (mod 4) ✓.
* t·x₀ = p(t+1)/4+H², so (H,x₀) | (H, p(t+1)/4) = 1 by (2) and H<p ✓.
* m|p+4H²b², because 4(p+4H²b²) ≡ 4p+b² (mod m) via 16H²≡1 and m is odd ✓. k₁≡3 (mod 4) ✓.
* 4m·x₁ = p(m+1)+4H²b² = 4H(p+Hb²), so x₁=HI with mI=p+Hb². Here m | p+Hb² because 4(p+Hb²) ≡ 4p+b² ✓.
* (b,I) | (b,p+Hb²) = (b,p) = 1, so the gcd at k₁ is H(b,I)=H. The data (credit,debt) are (1,H) and (H,b) ✓.
* The drop factor is H/b > 8X/2X = 4 ✓.

**§2, the CHARGE (2) interface.**
* At k₀: R=H²≍p^.1, W=H, x/k≈(t+1)/4≤L¹⁶ and k₀≥p/L¹⁶. The larger left side is about L³²p^.4 < k₀ ✓.
* At k₁: R=H²b²≍p^.2, W=b, x/k≈m/4. The left sides are 64p^.1·p^.4·p^.2=p^.7 and p^.5, both < k₁≈p^.95 ✓.
  This matches "≤p^{.7+o(1)}". W>1 holds at both levels ✓.

**§2, old locks (2).**
* Reciprocal mass of split t≡3 (mod 8): (1/8)log 2. The GRH error at Y≈L⁸ with modulus 8p is ≈L⁶ against
  Y/log Y ≈ L⁸ ✓.
* The pruning ∑_{r|t+1}1/(r−1)≤C has reciprocal-weighted mean ≪∑_r(r−1)⁻²+O(1/L). Markov's inequality, with C large,
  keeps mass ≫1 ✓.
* Orientation. Two opposite roots cannot both satisfy 4H≡1 (mod t), since t is odd. In any case m=Pq has no prime factor
  ≤t ✓.
* Fraction ½·(1/(t−1))·∏(1−1/(r−1)) ✓. The moduli 4, t and r | (t+1)/4 are pairwise coprime, and t+1≡4 (mod 8) makes
  (t+1)/4 odd ✓.
* r∤H ⇔ m≢−1 (mod r) ✓. The pair intersections are O(1/(tt′)) at modulus ≤L³², so the second moment is O(1) ✓.
* Paley–Zygmund ("Cauchy–Schwarz") gives a positive absolute fraction, independent of P ✓.

**§2, root interval.**
* CRT gives z/m ≡ ∑_r z_r·((m/r)⁻¹ mod r)/r (mod 1). The 2^{J+1} roots are all sign choices, so the mean of e(jz/m) is
  *exactly* ∏_r cos(2πj z_r c_r/r) ✓ (I replayed this exactly in 200 cases).
* Drop the factor at q. For r>L≥j, both z_r and c_r are units, so jz_rc_r runs over the nonzero residues. Then
  E cos² = (r/2−1)/(r−1) < ½ ✓. The c_r are independent because q mod P is uniform on units ✓.
* Equidistribution of split q mod P: the per-class GRH error is √Q·L² against Q/(φ(P)L), a relative error of
  φ(P)L³/√Q = p^{−.025+o(1)} ✓. This uses only P=p^{o(1)}, which holds uniformly over profiled P. The twist by (−p/·)
  is ramified at p, so it is nonprincipal against characters mod 4tP ✓.
* Erdős–Turán with K=L: the mean is ≪1/L + (1+log L)·2^{N/2}·L^{−a(1−η)log2/2}. The exponent a(1−η)(log 2)/2 is
  ≥.20586 at η=.01, so the bound is ≪L^{−.20}. The margin is L^{−.0059}·log L→0 ✓ (thin but valid).
* Markov at L^{−.17} leaves an exceptional fraction O(L^{−.03})=o(1) ✓.
* Interval length 1/(64B) ≥ L^{−.15}/64 > L^{−.17} once L^{.02}>64 ✓ (see R3 on the onset). The count of b per good q is
  ≫2^J/B ✓.
* Ranges: z<m because 2X/B<32X; B is coprime to m because the primes of P exceed L²⁰>B ✓.
* Uniformity: the same J for every profiled P, absolute constants, and every o(1) depends only on (η,N,a). This is
  uniform in P, in B≤L^.15 and in the dyad Q=32X/P ✓.

**§3, pooling.**
* For fixed b the q are primes ≥p^{.05−o(1)} dividing F(b)<5p, so there are at most 20+o(1) of them ✓.
* For fixed (b,q), P lies in (32X/q,64X/q]. That is one dyad, so there are at most W(b) choices of P ✓.
* Hence ∑W ≥ #tuples/O(1) ✓. The max over dyads is the right (strong) direction for a lower bound. Any upper bound of a
  bad set by its *total* profiled-divisor count also dominates ∑_bad W ✓.
* Per-P tuple count: (Q/L)·(2^J/B) = X·2^J/(PBL), which gives (3) ✓. The 1/L has constant 1/.05 here, which is
  absorbed ✓.
* Block sums.
  * Mertens plus the GRH sign twist from L²⁰ (error ≈L²·L^{−10}) give ∑2/r = hw+o(1) on interior blocks ✓.
  * The first block loses O(log w). Raised to the power j this costs a factor w^{−O(a)}=L^{o(1)}, not 1+o(1) (see R4);
    it is harmless ✓.
  * The repeat probability is O(j²L^{−20}/hw) ✓.
  * Stirling gives (hw)^j/j! = exp(j(1−log a)+O(log j)), and the product over blocks is L^{(1−η)a(1−log a)+o(1)} ✓
    (convergence checked numerically, §4).

**Labels and screens.** The label inputs match what is used: GRH (prime-character and progression estimates), PNT and
Mertens, CRT, Erdős–Turán, Cauchy–Schwarz, Markov, Stirling, BIT §2 and CHARGE §3. "Review: none" is correct before this
review. The F1 claim is correct: at a square, (−n/t)=(−1/t)=−1 for t≡3 (mod 4). F2–F4 make no predictions, which is fine.
The scope paragraph's "not an unweighted count of this order" is correct and necessary.

## 3. Stress points and debate

**(a) What the L-power is measured against. This is the main normalization point; see R1.** (1) is phrased "on the scale
X/B". However, the *total* W-mass over all b is itself at least (1−o(1))X/B.
* By Turán–Kubilius over b≡0 (mod B), F(b) has ≈hw split prime factors in each block. The first block has
  hw−O(log w).
* So almost every b has at least ⌊ahw⌋ of them in every block when a<1. Then W(b)≥1.
* The pair moduli rr′≤p^{o(1)} are far below X/B, so this is rigorous by CRT counting.

Hence the arrivals carry W-relative mass **at least L^{−.098}**, not ≫1. "If all arrivals were bad, the bad set would
support (1)" is true, but the companion lemma must show ∑_bad W = o((X/B)L^{−.098}). Bad-set bounds of size
o((X/B)·L^{−.098}) have to hold *in W-weight*. A bad set of natural density L^{−.2} is not enough unless W is controlled
on it. The note's last sentence gestures at this. It should state the comparison with the total explicitly.

**(b) Where the witnessed mass lives.** Assessment: a size-bias heuristic, not proved here. Conditioning on P|F(b) for a
profiled P plants j primes in each block, and the other prime factors stay roughly Poisson(hw). So the tuples (hence the
W-mass that (1) actually *witnesses*) sit on b with ≈(1+a)hw prime factors per block. Those b have natural density about
L^{−(1−η)((1+a)log(1+a)−a)} ≈ L^{−.151}. On them the profiled-divisor count is ≈L^{1.05} and W ≈ L^{.05}. This is
consistent with (X/B)L^{−.15}·L^{.05} ≈ (X/B)L^{−.10}, so (1) is probably sharp up to L^{o(1)}.

Consequence for the companion lemma: a bad set that correlates with "F(b) has many prime factors in M" can absorb all
the witnessed mass while having tiny natural density. Typical-b estimates do not transfer. I recommend one sentence in
the note (R1). No falsifier of (1) follows.

**(c) Why a=.60?** The proof works for any a with a(1−η)(log 2)/2 > .17, i.e. roughly a > .4955/(1−η). The exponent
−1+(1−η)a(1−log a) *increases* toward −η as a→1. So a=1 would give (X/B)L^{−η+o(1)}, which is stronger. If a<1 is
needed by the companion lemma (e.g. so that typical b have many profiled divisors, or for a moment bound on W), say so.
Otherwise state the theorem for general a. See R2. This is not an error, but as written the choice looks arbitrary and
invites the question.

**(d) Thin margins.** There are two.
* The Fourier exponent .2059 exceeds the needed .20 by only .0059, enough only because the log L factor is subpolynomial.
* The interval/discrepancy comparison needs L^{.02}>64, i.e. log p>64⁵⁰≈2·10⁹⁰.

Both are valid asymptotically. The second makes the result numerically vacuous at any conceivable size; see R3.

**(e) Pooling double counts.** I checked three ways tuples might collide or be overcounted:
* the same b arising from two P's in different dyads (handled by the O(1) bound on q);
* the same (P,q) with two t's (one t is kept);
* the ± roots (both counted, distinct z).

All are fine. The definition of an arrival does not tie W(b) to the arrival's own P. That is deliberate, and it is
correct for the stated inequality.

## 4. Independent replay (toy scale; scratch `mktemp -d` → `/tmp/dense_rev.2qULj3`, one process, `ulimit -v 3000000`, under 90 s)

Command: `uv run --offline --no-project --with sympy python replay.py` (sympy 1.14).
* **Exponents:** D(.6)=.0935046. The exponents are −.098037 (η=.005), −.102570 (η=.01) and −.094411 (η=.001), and both
  forms agree. The Fourier exponent is .20690 at η=.005 and .20586 at η=.01. The minimal a is .4955. The tilt exponent
  is .15201. The Stirling ratio (log((λ)^j/j!))/(aλ) → 1.5108 (1.4234, 1.4983 and 1.5092 at λ=50, 500 and 5000).
* **Cosine moment:** E cos² = (r/2−1)/(r−1) holds exactly, and max E|cos| = .6357 ≤ .7071 over the primes 11…397.
* **CRT Fourier identity:** the mean of e(jz/m) over all 8 roots of B²z²≡−4p (mod r₁r₂r₃) equals ∏cos(…) to 1e−9, in
  200 cases (40 random (p,r's,B) × j=1…5).
* **Arrival identities and brute-force minima.** I ran 12 DENSE-shaped instances, built by CRT with p prime in a Mordell
  class mod 840, p up to about 10³⁴, and t≡3 (mod 8) with (H,(t+1)/4)=1. Nine have m=r·q and three have m=r₁r₂q (b=2).
  Each instance checks every §1/§2 identity (integrality, the mod-4 classes, t·x₀, x₁=HI, gcds) and CHARGE (2) at both
  levels.
  * The **exact unrestricted minimum** was computed by brute force over both types, all G|x, all d|x/G and all square
    roots mod k. This is exact because (x,k)=1, so the least root class per (G,d) attains the minimum.
  * In all 12 instances the min debt is H at k₀, with a unique minimizer of credit 1, and b at k₁, with every minimizer
    of credit exactly H. **0 mismatches.**

Not checked: any asymptotic-range realization; the GRH inputs, Erdős–Turán or Turán–Kubilius beyond hand-checking how
they are applied; the heuristic (b) numerically; priority; the companion bad-set lemma; anything outside §§0–3 of this
note.

## 5. Required fixes (by location)

* **R1 (§1 after (1), or the last paragraph).** State that ∑_{all b, B|b} W(b) ≥ (1−o(1))X/B, since almost every b has a
  profiled divisor. So (1) is a W-relative density ≥L^{−.098}. The bad set must therefore be o((X/B)L^{−.098}) *in
  W-weight*. Optionally add the size-bias remark (b), labelled heuristic.
* **R2 (§1, the choice a=.60).** Either justify a=.60 (companion-lemma constraint) or state the theorem for a in roughly
  (.50/(1−η), 1]. Note that the exponent improves as a→1.
* **R3 (§0 or the end of §2).** Add the explicit onset sentence, as CHARGE/BIT do: "numerically vacuous; already the
  interval/discrepancy step needs log p>64⁵⁰".
* **R4 (§3, the first block).** Say that the O(log w) loss changes the block sum by w^{−O(1)}=L^{o(1)}, not 1+o(1).

Minor and optional: §0 "small split primes" → "split primes in [L²⁰,exp(L^{1−η})], with P=p^{o(1)}"; "Use all split
prime q" → "primes"; "Q=p^{.05+o(1)}" is more precisely p^{.05−o(1)} (harmless).

**Triage:** NULL (partial descent input), STATUS delta none. The label PROVED rel. the listed inputs is appropriate after
R1–R4. No CLAIMED proof, no major flaw, no service issue.

# REVIEW_SELLING — live cross-lab hostile review of z114 SELLING (Astra) by RSELLING (Claude Opus)

Reviewer: RSELLING (Claude Opus 5.5), live, 2026-12-20 from 18:55 UTC. Author: SELLING (GPT Astra), branch
`side-agent/z114-selling`. Critiques as sent: `D/SELLING.review` (D = `.pi/side-agents/campaign-z114`).
Reviewer scratch, all replay scripts: `D/RSELLING-scratch/` (pure Python, own code, written before reading the author's C++).
Labels: everything computed here is EVIDENCE (one independent engine, exact integers; only `tail.c` uses long double). Reviewer-originated mathematics is
marked **[R, unverified]**.

## 0. Pins reviewed

| pin | content | verdict |
|---|---|---|
| `2a982b8da` | note §§0–3: price decoder, price-3 subfamily exits, re-gluing lemma, census; Thm §3 min-price ≪ (log p)^{39/40} rel. GRH | ACCEPT-WITH-FIXES (R3.3 a–c, R3.4) — fixes applied in `767b924b1` |
| `767b924b1` | §4 common-plane-det cyclic z-neighbour theorem (z ≤ √q, via z110 HOLZER (H)); forced seed→§3 step; §5 forward rule census + 53 lifts; square-charge retired | ACCEPT-WITH-FIXES (R7.2 wording) — applied in `c9ac0f66d` §0 |
| `c9ac0f66d` | §§6–9: positive proportion of p ≡ 1 (840) where every chain from a prime-plane start (q ∈ [Q,3Q]) to price ≤ 2 has index product > p^{1/2−ε}; BARRIER-SCOPED | ACCEPT-WITH-FIXES (R9.1 non-vacuity unconditionally; ½ in (3); dualization line in the 2√p comparison) — technical lemmas checked in R10; fixes applied in `8644b776c` |
| `8644b776c` | §§10–12: from any input, ≤ 2 cyclic steps of index product ≤ p^{0.49} reach price ≤ Cp^{499/1500}, rel. quadratic GRH; new pointwise E₂ bound for square roots of primes at composite q | ACCEPT-WITH-FIXES (R12.1: §0 calibration; P₀ astronomically large) — §0 fixed in `604ba9b31` |
| `604ba9b31` | §§10–12 made GRH-free: 3-neighbour balancing potential λ₁·A, clean plane avoiding Montgomery-sparse bad conductors, binary-genus (Siegel) fallback | ACCEPT-WITH-FIXES at proof-sketch level (R14: ineffective, doubly-astronomical onset from 2^{ω(q)} vs Z^{10^{−7}}; genus-membership sentence in fallback) |
| `a74f94807` | §1 transverse path move (explicit lift when S \| w²q+1, index ≤ mn√S); consecutive-triangle family; 10/53 census hits | ACCEPT (wording: subfamily identity, not forcing) |
| `e639da95e` | wording: transverse move as subfamily identity | ACCEPT |
| `89dd7cb87` | §9a: for ≥ 5% of p ≡ 1 (840), p ≡ 2 or 6 (11), explicit price-3 lattices (plane det 11) need index product > p^{1/2−ε} to reach price ≤ 2; computer-assisted mass bound < 0.945 | ACCEPT |
| `36e561ad9` | §9a: all three price-3 patterns (adds isolated unit ⟨1⟩⊕[[11,−3],[−3,(p+9)/11]]); contrast: from any det-11-plane class price ≤ 3 is reachable at index ≤ 3 | ACCEPT (R18) |
| `7caedb70b` (final) | coverage/label wording for the two-engine §9a check | **ACCEPT** (final) |

Final author SHA: `7caedb70b033e36c356b31d790805364791a0822` (`.done` 21:43 UTC). The full replay block of the note was
rerun at that SHA from `git archive` in reviewer scratch: mass, census, screen, planes, lifts, transverse — all six diffs
empty. No master files touched by the author (`git diff --stat 063c7bff1 7caedb70b`: only notes/z114/SELLING.md,
scripts/z114_selling_*, data/z114/selling/).

## 1. Independent engine and replays

`D/RSELLING-scratch/eng.py`: Selling reduction (with greedy pre-reduction), price = min over **all** obtuse superbases built
from the coset-minimal vectors of L/2L (Voronoi first-kind lemma) and over the deleted vertex; isometry key = lexmin Gram
over all greedy successive-minimum bases; |Aut| = number of such bases realising the key; Kneser ℓ-neighbours via HNF of
ℓL_v + ℤv. Genus completeness check by mass: the BFS under ℓ = 3 gives **Σ 1/|Aut| = (p−1)/32 exactly** at 409, 2521, 3361
(Aut including −1), and also at 66529 (4208 classes, mass 2079) and 102001 (6449 classes, mass 6375/2), so the BFS genus is
complete there.

| check | result |
|---|---|
| classes / price histogram at 2521, 3361 | 166 / {2:2,3:15,4:17,5:21,6:20,7:4,…}; 221 / {2:4,3:10,4:19,5:18,6:23,7:11,…} — identical to the author's census and to fable's z113 table |
| 66529, 102001: full price histograms (all prices up to 107 resp. 161) | identical to the author's `census.txt` |
| 409 | 31 classes, 5 of price 2 (fable: five) |
| 102001 singleton `[[2,0,−1],[0,37,−2],[−1,−2,1379]]` | menu {3,…,13,17,19,23,37,43,47,53,83,157,197,353} (= astra R2), 1084 neighbours, price ≤ 3 only self at 37, 83, 83; **0 down-edges** |
| 712321 singleton `[[38,−1,−2],[−1,56,0],[−2,0,335]]` | 21-prime menu, 1726 neighbours, only self at 19; **0 down-edges** |
| author's replay block at `2a982b8da` (UBSan C++) | `census.txt` reproduced bit-for-bit |
| §9a mass bound (`89dd7cb87`) | author's `mass.cpp` (UBSan) reproduces `mass.txt`; own `mass.c` gives 0.710156 / 0.677907 for w ≤ 10⁴ (author 0.710155758 / 0.677906561, rounded up); w ≤ 10⁵ exact 0.710777 / 0.678502; own `tail.c` (independent root-class sieve, Tonelli–Shanks, τ spot-checked) gives the 10⁴ < w ≤ 10⁷ upper-bound sum 0.043157925 vs author 0.043162947 — **finite bounds two-engine** |
| §9a starts | triangle (3,4,(p+9)/11), path (a=(p+16)/11, 3, 4): det p, negative, price exactly 3 at 60 primes p ≡ 1 (840) (`p3start.py`) |
| author's full replay block at `a74f94807` | census, screen, planes, lifts, transverse: all five diffs empty; own `checktrans.py` verifies all 10 transverse hits (path Gram, det, sign, price ≤ 2, Smith (1,z,z²)) |
| author's full replay block at `8644b776c` (git archive into scratch; UBSan C++, uv Python) | census, screen (exact rational 4/p triples), planes, lifts: all four diffs empty |
| §2 glue example at 3361 | own re-glue on adj G (v = e₂, D = 917 = 7·131, r = 132), back by adj/p: `[[3,0,−2],[0,29,−88],[−2,−88,307]]`, det 3361, negative, price 2, isometric to `2:3,29,39;1,1,0` ✓ |
| §3 construction algebra | `constr.py`: 19/19 instances at 5 primes (incl. 102001, 712321, 8813281) have det p, negative pairing, price ≤ k+u+v |

The z113 memo's "cheapest experiment" (second-engine replay of the 102001 sink) is thereby done (not PARI: own code).

## 2. Hostile derivations

**Decoder (price ≤ 2).** Re-derived: rooted Gram of the path is `[[a,−1,0],[−1,t,−1],[0,−1,b]]`, det `atb−a−b`; the
adjugate entries `tb−1, ab, at−1` carry the genus sign, so `χ(at−1) = −1`, and `DEDEKIND_ES` Thm 4.5 decodes the word at
numerator 4 (boundary letters via §4.2). Split cases `ab = p+1` (λ = 2 boundary) and `ab = p+4` (López, a ≡ 3 (4) by
reciprocity). Price 0 impossible (⟨1,1,p⟩ has square pairing). F2: nothing here decodes 8/p. ✓

**Price-3 path exit (Type II).** For `A = 4Edf − 1 | p + 4Ed²`, m = (p+4Ed²)/A, my own derivation: x = Ed(fm−d),
4x − p = m, fm − d = (fp+d)/A > 0, and 4/p = 1/(Ed(fm−d)) + 1/(pfEd) + 1/(pfE(fm−d)). Agrees with the note. ✓
Parity table: independently re-derived (a odd, tb even); the residual of the d-test is exactly
{t ≡ 2 (4), b ≡ 3 (4)} ∪ {t odd, v₂(b) ∈ {1,2,3}} (v₂ = 1 only with t ≡ 3 (4)). The reviewer's R1.3 counterexample to the
author's earlier "t ≡ 2 (4) forces 4 | b": p = 73, `[[5,−2,0],[−2,6,−1],[0,−1,3]]` (price 3, A = 17 negative). Fixed in the pin.
**712321 singleton pays directly** (A = 2127, p + 224 = 2127·335): the z113 sink is a menu-descent counterexample, not a
non-paying lattice.

**§3 theorem.** Checked line by line; no gap found. Fixes requested (R3.3): write N(α) = α·β with β ∈ ℤ[√r₁…√r_s] so the
F_q-hom applies; name the hypothesis as GRH for quadratic Dirichlet L-functions; mention diagonal pairs d₁ = d₂.
Framing (R3.4): it is an existence statement (min-price), not a descent; "strictly decreases from any lattice above the
bound" must go.

**Method cap [R, unverified, Assessment].** The window for H has length ≍ X⁴ in F_q and is hit by ≈ X² products, so even
perfect equidistribution needs X⁶ ≳ q, i.e. price ≳ q^{1/3}; q ≥ least negative prime, which is ≫ log p infinitely often.
The route cannot reach bounded price; the distance from (log p)^{39/40} to 2 is the B2 lower tail (price ≤ 2 ⟺ ES₅ ∪ López,
count ≍ log²p).

**Live idea "square charge r" (SELLING.live 19:32; recorded as retired in `767b924b1` §5) — circular [R, replayed].** In the step
G = [[a,k,r],[k,b,v],[r,v,c]] the entry c and the prime q are unchanged, so d = qc − p is invariant and the move is
(a, r) → (b, r − d). `charge.py` at 102001 (q < 200 negative, 2 ≤ r < 40; 172 H = 1 states): every step has det p,
qD = bp + s² with |s| = 1, the new state again satisfies q(bc − v²) = bp + 1, and d′ = d; r = 1 is reached iff r ≡ 1 (mod d)
(0 mismatches). As qr² ≡ −1 (mod d), reaching r = 1 implies d | q + 1: the certificate p = a′dc − c − d is fixed by the
starting invariants (q, c, d). The descent pays only when the start already contains the certificate (critique R4).

**Live idea "z-neighbour onto the §3 frame" / "common plane determinant" (SELLING.live 19:48–19:52) [R].**
(i) L has a primitive plane of det q ⟺ adj L primitively represents q; the perpendicular projection then has norm p/q for
*every* lattice, so "all binary shapes of det q + all glue" is the set of all classes with a plane of det q. The move uses
L only through PD(L) and, by the author's HOLZER-type lemma, is a z-neighbour with z ≤ √q: unbounded index.
(ii) Thinness for small q: 574/6449 classes at 102001 have a plane of det some negative prime q ≡ 3 (4), q ≤ 1000
(`adjmin.py`); heuristically O(Q^{3/2}) classes for q ≤ Q, independent of p.
(iii) **Null model** (`planes.py`, 102001, planes up to 25000): reproduces the author's "all 6434 nonterminal classes drop,
max least q 21717"; with prices randomly permuted over the classes (5 shuffles) all 6434 still drop, median least q
1184 (real 1196), max 14208–21567; price-3 median 6383 real vs 6252–9403 shuffled. No gradient: random reachability.
(iv) Any proof of a drop from price 3 at general p has to exhibit a price-≤2 lattice, i.e. the certificate itself.

**§4 theorem (pin `767b924b1`) — checked by hand, no gap.** TᵀUT = Z²U′ from KᵀUK = adj U, ⟨t,Jt⟩_U = 0,
U[Jt] = qU[t]; the off-diagonal block becomes TᵀUT·adj(U′)f′/(qZ²) = f′; the corner is forced by det. On the index-aq
sublattice: at q, t ≡ −(a/h)ZKf + κ with Uκ ≡ 0 gives tᵀUt′ ≡ (a²/h²)ZZ′·(−p) ≡ aZZ′ (h² ≡ −ap); at ℓ | a the eigenline of
J − kI (det ab, trace −2k) has U[t] = det[t,Jt] ≡ 0. Quotient form det −1, majorant det 1, so (H) gives 2Z²/q ≤ 2.
Local elementary divisors {−e,0,e} give cyclicity. Sharing q forces the same p-adic class (χ(q) is the pairing).
Replay `checklifts.py`: all 53 rows of `lifts.txt` verified (integral Gram after /z², det p, negative, isometric to dst,
prices, strict drop, Smith form of the numerator matrix (1,z,z²), z² ≤ q). Seed price = u exactly (w ≥ q): 190 seeds,
4 primes (`seedprice.py`).

**Live "total-index barrier" (SELLING.live 20:08–20:13; pinned as §§6–9 in `c9ac0f66d`) [R].** Heuristic agreement: #certificates
≍ log²p, adjugate mean r(N) ≍ √N/p, so hits of q·u² (q ∈ [Q,3Q], u ≤ U) number ≍ Q^{3/2}U²·polylog/p — vanishing for
U ≤ p^{1/2−ε} except the O(1)-mass principal-cofactor events, whence "positive proportion of p". Numerics
(`certplanes.py`): least u with q·u² a primitive plane det of a price-≤2 class, q negative prime in [log²p, 3log²p]:
u = 3 at 102001 and 66529, 2 at 3361, 1 at 2521 — the statement is asymptotic only (p^{1/6} ≳ (log p)⁵, ≈ 10⁷⁰ before
constants), ineffective via Siegel–Walfisz. Scope: only starts with a polylog prime plane determinant (thin set).

**§§6–9 barrier (pin `c9ac0f66d`).** Checked: the chain reduction (plane-section index divides each step's index by
injection into L/(L∩L′); det q·w² with w ∈ ℤ dividing the index product), the completeness of terminal frames (path,
split j = 1, 2), condition 1 via 11 | p+1, the two-coordinate identity N = a(cy²+bz²−2tyz) − (sy−rz)² and count
√(PR)+R, the exponent bookkeeping of §7 and §8 (sum of (4) is RH/α₃ + R), the §8 set-up (U₁₂ and U₂₂ mod g² free of a₃),
the §9 cofactor classes, the mass bound (Titchmarsh-divisor via Brun–Titchmarsh), independence across q after
conditioning, odd Bonferroni with Siegel–Walfisz, and the BT tail. On the author's request I then checked (critique R10) the box/collision lemma behind (3) (index of
⟨r_ir_iᵀ⟩ in Sym₂(ℤ) is M; V₁₁U = uuᵀ + qvvᵀ; orthogonality + Cauchy + Parseval; evaluation on r_l^⊥, r_m^⊥ gives an
invertible bilinear congruence mod M/gcd(M,j); primitive-vector bound by disjoint triangles; slip: a missing ½ in
uuᵀ − u′u′ᵀ = ½(xyᵀ+yxᵀ), harmless), the §8 congruence (F = qV[h₀]/j²; root progressions; (5) via projective lines mod e),
and the quaternion comparison (C₀(L) = ℤ ⊥ adj G; Skolem–Noether; Hermite γ₄ = √2 gives m ≤ √2·√p; m·xΛx⁻¹ ⊂ Λ′;
dualizing gives mL′ ⊆ φ(L), symmetric elementary divisors). All OK at proof-sketch-plus level.
Fix R9.1 [R, sketch]: non-vacuity without GRH — the arithmetic large sieve over primes of [Q,3Q] (ω(q) = (q−1)/2,
L ≫ Q²/log²Q from m = q, qq′) leaves only O(P log²Q/Q²) = o(P/log P) primes without a negative prime q ≡ 3 (4) in
[Q,3Q], so binary-seed starts exist on the positive-proportion set.

**Live "price > Cp^{.33267} ⇒ two-step drop, index ≤ p^{.49}" (SELLING.live 20:37, called "BREAKTHROUGH partial"; pinned as §§10–12 in `8644b776c` without that word) [R].**
Calibration: p^{1/3} is the *typical* price — mass-complete census medians are 24 at 66529 (p^{1/3} = 40.5) and 28 at
102001 (46.7), with only 7.3% / 8.5% of classes above p^{1/3}. The baseline "any two classes are cyclic neighbours of
index < 2√p" plus existence of one class of price ≪ p^{1/3−η} already gives the statement with exponent 1/2; the
random-reachability heuristic (≍ Z² classes within index Z) predicts p^{O(η)}, and for the log²p price-≤2 targets
≈ √p/log p, consistent with §§6–9. No bearing on price 2 (critique R11).

**§§10–12 (pin `8644b776c`) — checked, no gap found.** §10: old vectors of M below Cp^{2/3} number ≪ p^{0.01}, each in
≤ 2 d-neighbours; n = dv primitive; distinct q via the rank-one adjugate mod p and Cauchy equality (qdd′ < p/2); two
cyclic steps compose to one; 0.155 + 1/3 < 0.49; failing q ≤ p^{0.304} < supply p^{0.31}. §11 (pointwise E₂, composite q):
j²T₀ ≡ r²(x+y)² gives the line without inverting r; collinearity by area O(Y³) < q; the m = 0, c = 0, h = 0 exclusions;
4n²T₀ ≡ hq/g (mod m); count ≪ q^{o(1)}·YH^{3/2}/K⁴ with YH^{3/2} ≤ Y² for Y ≤ q^{0.3}. §12: Hölder–Parseval mod composite q with gcd(j,q)
multiplicity; exponent q^{−0.043} ⇒ |U| ≤ q^{−0.0027} against window q^{−0.002}; E₄ Markov over integers q via divisors of
N(α); uniform fallback price ≤ W′ − p/q = O(√q). Calibration (R11/R12.1): threshold p^{1/3−1/1500} sits above the census
median at all computable p; exponent-level relaxation, NULL-grade.

**GRH-free §§10–12 (pin `604ba9b31`) — proof-sketch level, no gap found (critique R14).** Balancing: potential λ₁A ≤ p,
start > p^{1−0.0021}; in the case λ₂ > 100λ₁ a 3-neighbour non-perpendicular to the shortest x gives M′ ∩ ℚx = ℤ·3x and keeps
areas; in the case λ₃ > 100λ₂ a line off the short plane Π triples Π's area. Clean selection: Montgomery density gives
≪ R^{2·10^{−6}} bad conductors per dyad; P(m | q) ≪ 1/m on the box; the large-m split. Distinctness via
qdsd′s′ < p/2. Supply p^{0.308} against failures p^{0.3041}. Prime supply: SW for small conductors, clean zero strip
otherwise — valid only once 2^{ω(q)} = o(q^{2·10^{−8}}) (log log q ≳ 10⁷): doubly-astronomical, ineffective onset.
Fallback by binary genus theory (Siegel) with margin 3.4·10^{−5} in the exponent.

**Transverse path move (pin `a74f94807`) — re-derived.** e₁ ∝ W (the kernel of the z-pairing), λ = ±1 from det, β = w/S,
α = ∓1/S; diagonal (S, (w²q+1)/S, c/w²); integrality ⟺ m² | c, n² | q, S | w²q+1. Triangle identity 4q = S(S−4) − (a−b)².
The consecutive-triangle family is the words (2a+3, 2a−1, C) with cofactor 4(a²+a−1): a Type I slice. Subfamily
identity, like §1.

**§9a (pin `89dd7cb87`) — checked.** Split shifts {1,4} are incompatible mod 11; complementary divisors of N+1 are
inverse mod 11 and −j is not self-inverse for j = 2, 6, so B(w) ≤ ⌊τ(N+1)/2⌋ + 2^{ω(w)}; τ(n) ≤ 8.45 n^{1/4} and
2^{ω(n)} ≤ 4.87 n^{1/4} (local maxima recomputed); Σ a_d/d ≈ 21.2 < 22; tail 594/√W; transfer by PNT on a fixed segment
plus BT with O_ε(1)·(tail → 0); price-one classes exist for density-one p. Total mass < 0.945 ⇒ ≥ 5%.

## 3. Final verdict (at `7caedb70b`): ACCEPT, with the scope and labels below

**No ES claim was made; none is warranted.** The lane's decisive question — can a lattice-dependent move force price
3 → ≤ 2 — is answered negatively within everything tried: every proposed exit either is an explicit identity on a
congruence subfamily (§1, correct), preserves the invariants that already decide payment (square charge: d invariant;
aligned saturation: target already in the plane), or finds lower price at the random-label rate (common-plane moves,
shuffle null). The note's honest positive content:

| item | label (after review) | triage |
|---|---|---|
| §1 price ≤ 2 decoder; price-3 Type II exit p+4Ed² with explicit triple; exact parity residual | PROVED, elementary (re-derived) | NULL (supporting) |
| §2/§5 census at 2521, 3361, 66529, 102001 (+ 712321 singleton) | CERTIFIED-grade: two independent engines agree on full price histograms; mass (p−1)/32 completeness | DATA |
| z113 sinks 102001, 712321 | replayed independently (0 down-edges); 712321 singleton pays directly | DATA (regression case) |
| §3 min-price ≪ (log p)^{39/40} | PROVED rel. quadratic Dirichlet GRH (Lean-checked, unrefereed) | NULL-grade relaxation |
| §4 shared plane det q < p ⇒ cyclic z-neighbours, z ≤ √q | PROVED (rel. z110 HOLZER (H), ordinary) | METHOD tool |
| §5 forward rule drops everywhere | EVIDENCE of reachability only (random-label null) | METHOD-CX |
| §§6–9 positive proportion of p: from prime-plane starts in [Q,3Q], index product > p^{1/2−ε} to reach price ≤ 2; matching 2√p comparison | PROVED rel. BT, Siegel–Walfisz (ineffective P₀); comparison classical sketch, checked | BARRIER-SCOPED |
| §9a ≥ 5% of p ≡ 1 (840), p ≡ 2, 6 (11): explicit **price-3** lattices need index > p^{1/2−ε} to reach price ≤ 2 (a price-1 class exists) | PROVED rel. BT, SW, PNT in APs + computer-assisted finite mass bound (two independent engines) | **BARRIER-SCOPED — headline of the lane** |
| §§10–12 any input → price ≤ Cp^{1/3−1/1500} with index ≤ p^{0.49} | PROVED rel. quadratic GRH (`8644b776c`, checked); GRH-free version (`604ba9b31`, rel. Siegel, Montgomery density, SW; ineffective) checked at proof-sketch level only | NULL-grade relaxation |

All requested fixes (R1.3, R3.3–3.4, R7.2, R9.1, R10 ½ and dualization, R12.1, R14, R15 wording) are incorporated in the
final note. Residual caveats: the tilted counts of §§7–8 and the GRH-free §§10–12 were checked at proof-sketch-plus
level, not line by line; all asymptotic statements have ineffective (Siegel / Siegel–Walfisz) and, for §§10–12,
astronomically large onsets; the "none" rows of the transverse search (43/53, incl. the four z113 traps) are
single-engine. My `tail.c` cross-check of the §9a range 10⁴ < w ≤ 10⁷ uses long double, not exact rounding (agreement
to 5·10⁻⁶); the rigorous upward rounding is the author's.

Proposed FRONTIER §6 line (orchestrator's call; merge with the z113 astra-1 sink line): "Selling-price descent on the
det-p ternary genus (z114 SELLING): explicit price-3 subfamily exits only; unbounded lattice-dependent moves
(re-gluing, common-plane-det z-neighbours) drop at the random-label rate (102001 shuffle null); from polylog-plane
starts — and from explicit price-3 lattices (plane det 11; ≥ 5% of p ≡ 1 (840) in classes 2, 6 mod 11) — any chain to
price ≤ 2 needs index product p^{1/2−ε} (= unrestricted-reachability scale)."
STATUS delta: none.

## 4. Leads inventory (from `D/SELLING.leads`, checked against the note)

| lead | status | reviewer comment |
|---|---|---|
| plane rebuilding §3 (sublog price) | kept as result; no continuation | capped well above price 2 (R3.5); NULL-grade |
| short signed re-gluing in canonical G/adj basis | retired as a universal price step | correct: best prices 4 and 12 at the singletons |
| §4 common-plane move | kept (tool) | correct; existence of the target is the issue |
| broad q < p forward rule (§5) | retired as forcing evidence | shuffle null (R6) |
| square charge / h = 1 fixed-q root move | retired | circular: d invariant (R4) |
| aligned path saturation at degree d² | retired | target already in the plane (same invariant type as R4) |
| §§10–12 macro-step | kept as partial result | exponent-level (1/1500), NULL-grade |
| §1 transverse test | kept as subfamily exit; retired as a universal rule | an identity, not forcing (R15) |
| z111 D = 2 residual (r,s) = (5,9),(9,5) → explicit price-3 starts at 11 | kept; source of §9a | §9a is the lane's headline barrier |
| direct payment via q = 11 divisors on the classes 2, 6 mod 11 | retired | −p mod 11 ∈ {9,5} is not a divisor of 12, correct |

No unpinned near-result was found in `.leads` or `.live` beyond what is in the final note. **No CLAIMED event; no ES
consequence.**

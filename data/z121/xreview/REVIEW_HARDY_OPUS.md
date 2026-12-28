# Hostile cross-lab review: `notes/z121/HARDY.md`

Reviewer: Claude Opus (side agent z121-rhardy), 2026-12-28 UTC. Author: Astra lane, pinned at commit `96335b317`
(branch `side-agent/z121-hardy`, 2026-12-28 02:38 +0100). The diff `11bdbc0f9..96335b317` touches only
`notes/z121/HARDY.md` (new, 202 lines) and has no scripts or data. I read it with `git show` and did not merge or switch.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the two results:

* the §2 pointwise signed-move lemma (PROVED, elementary, relative to RARETAIL §6.2);
* the §§3–7 isolation theorem (PROVED relative to the listed analytic inputs; asymptotic and ineffective).

The required fixes concern wording, scope and the triage line (R1–R3). There are also two harmless sign typos (R4).
STATUS delta "none" is correct. This is a method counterexample to one-step descent that keeps a level or a ray, at
soluble primes (every constructed prime pays II on `1:3`, since `11 | 3p+1`). It says nothing about ES itself.

## 1. What is claimed

* **§2 (positive).** Take `B | pc+a` with only `B≡−p mod 4a`. Put `Z=(p+B)/(4a)` and `t=c mod B`. If `(t/B)=1`, then Z is
  a negative label with `h(Z)≤t`. Hence `B | gcd(pc+a, c−t₀)` with `t₀≤3` pays through the cheap `h≤3` exit. The example at
  2689 drops from a pair whose five cuts all miss to a peak `R=1`.
* **§§3–7 (barrier).** For each fixed b there are infinitely many primes `p≡1 (840)` with a planted negative pair `{Y,X}`
  that has the following properties. Its cost is `h(Y)=4`. Its scores are `R_X→1/4` and `R_Y<0`. All five direct cuts miss
  (K/A/F at `M,E,D`, and both rays). Every other pair that shares a level (in any role) or an ordered ray has
  `min(h,h*)>(log p)^b` and `max|R|<(log p)^−b`.

## 2. Independent replays (CERTIFIED for the listed finite items; Python, exact integer and Fraction arithmetic; my own code, separate from the author's)

All runs used `uv run --offline --no-project`, `ulimit -v ≤2e6` and one process, and each took less than 2 minutes.

1. **The Dedekind identities (6) of §4, for both `L=m(z)` and `L=e(z)`.** I checked them exactly at 720 random labels on 12
   primes `≡1 (24)` in `[1000,4000)`. J was computed by the defining floor sum and compared with
   `J=1/2−4s(p,4z)+2s(p,2z)`. The Dedekind sums were computed by reciprocity, which I checked against the direct definition
   on 200 random pairs. In the same run I also checked:
   * RARETAIL (6) for H against the W §5 definition (`symbols()`);
   * the §4 identity `4hh*−1=(4hv*−m)e`.
2. **§2 example at p=2689.** The author's inline miss check passes. Every quoted value is correct:
   * the levels, both rays and `J=5,4`, with `H=−1` and `χ=−1` at both labels;
   * the scores `6265/41209=895/5887` and `81552/1073296=5097/67081`, which the note quotes unreduced;
   * the factorization `209p+4=3³·5·23·181`;
   * the new pair `181,26` with `(m,e,h)=(207,7,2)` and `R_181=1`;
   * the triple `4/2689=1/9412+1/724+1/12654434`.

   For completeness I listed all half-test hits on ray `4:209`: `{15,207,543,20815}`, which give `Z=169,181,202,1469`. Only
   207 gives a new negative label, and `χ=−(t/B)` holds in every case. On ray `1:109` the hits are `{1451,146551}`, and the
   only negative label among them is the original one.
3. **The exact algebra of the §3 plant.** I used relaxed instances (W=3,5,7,11,13, imposing only `E≡19 (32)` and Y prime)
   and three instances satisfying every congruence of §3 (W=3851, 10781, 15401; `E≡1 mod M³W` with `E/M³≈10⁸`; p up to
   `4·10³³`). On all of them the following hold, with brute-force J and H on the small instances and the reciprocity formula
   on the large ones:
   * `4XY=pE+1`, `MX=4p+U`, `D=4WX−p=(5X+U)/4` and `DY=Cp+W`;
   * `(v,m,e,h)=(U,M,E,4)` at Y and `(W,D,E,C)` at X, with rays `U:4` and `W:C`;
   * `H=−1`, `j=V+W`, `k=U−1` and `R_Y<0`;
   * `R_X=0.24992, 0.24999, 0.249995`.

   The core word `(V,−1,1,1,W)` multiplies to `[−M,8;2Y,−E]` under the convention of `scripts/z120_raretail.py` `core()`.
   The residue triples `(U,X,D)` mod 3,5,7,11 are exactly `(2,1,1),(3,2,2),(2,5,5),(5,1,8)`, and they are odd at 2. Also
   `5∤C`, `16C≡6 mod W` and `11|3p+1`.
4. **(7) numerically.** I compared `s(A/B mod p,p)` with `p/(12AB)` for `A,B≤300` and `p∈{10⁹+7, 998244353, 2⁶¹−1}`. The
   largest error divided by `(A+B)log p` was 0.0023.
5. **§6, D outer, at the two full-congruence instances.** I confirmed `v(WX)=1`, `m(WX)=D` and `Wz*=Y+np`. The test
   showed that h equals `(Dz*−1)/p` (see R4). As expected, the instances are far too small for the asymptotic sizes to
   separate. Their scores are about `10⁻⁸`.
6. **Falsifier check on the small relaxed instances.** I enumerated every neighbour that shares M, E or D, from full
   divisor lists. As expected at that size, cheap neighbours exist (`min h` from 2 to 17). This confirms only that the
   theorem is asymptotic; it is not a counterexample. No neighbour family that is forced algebraically, of the kind §§4–6
   would have missed, showed up.

## 3. Line-by-line checks by hand

* **§1 (1).** `me=4hz+1` and `mz*=hp+v` follow directly. Since `g | z*`, we get `m | pc+a`.
* **§2 lemma.**
  * `B≡3 (4)` and `(B,ac)=1`.
  * `4Zt≡pc/a≡−1 (B)`.
  * Jacobi reciprocity with `p≡−B mod 4Z` gives `χ(Z)=(Z/B)=−(t/B)`; in the even case `B≡7 (8)`.
  * `E=(4Zt+1)/B∈[1,4Z)` satisfies `pE≡−1 (4Z)`, so `E=e(Z)`, `m(Z)≡B mod 4Z` and `h(Z)=t−E⌊B/4Z⌋≤t`.
  * The `h=2,3` exits follow from `(h/m)=1`, as in RARETAIL §6.2.
  * The I identity `4Dαβγ=p(α+β)+γ` holds.
* **§3.**
  * The Linnik progression for Y is reduced (Y is a unit mod 2, 3, 5, 7, 11, M and W, and `3|M`, `11|M`).
  * The p classes are compatible.
  * The sieve in dimension 3 at polylogarithmic level is standard. I accepted it as stated and did not redo the
    fundamental lemma.
  * Only ℓ=2,3 could have all classes removed, and the forced residues handle those.
* **§4.**
  * The exceptional classes depend only on z mod L.
  * Markov on `∑_a|s(a,L)|≪L log²L` gives `O(L^.9 log²L)` classes.
  * Small `h*` forces `h | L+i` with `i=(4hh*−1)/e<4h*`.
  * Every label with level L has `z>L/4`, whether L is outer or central. This holds for all such labels, not only on the
    remaining classes.
  * The score bounds follow by substitution; I rederived `|R_{z*}|` for `L=m`.
  * Divisor counting: primitivity holds (`Y>M²,E`, Y prime). Every budget is coprime to L. The harmonic sum plus the
    complement count gives `T L^−.09 log P+P^{1/2+o(1)}`, which is negligible because `L≥M=(log P)^{B₀}`.
* **§5.**
  * K's p-slot test is `4r²t≡−1`, A's relation is `4rst≡1`, and the cases split by where the largest slot sits.
  * In forced entries, a small known slot equals 1 or Y, and `16Y≡−1 (L)` makes every residue test fail (`L∤15,3,65`).
  * Ray `U:4`: the complement argument `J≡−4` or `4M mod U` with `J=O(Y)` holds, and `16U∤p+M`.
  * Ray `W:C`: `Y≡−C≡−3/8 (W)`; the four exceptional B's and the single-residue factor count are correct.
  * "A ray neighbour has the same outer level": this holds because `m≡−p mod 4v` implies the half test.
* **§6.**
  * D outer: v ∈ {1, W} by roughness, so `z=WX`. In (7) the leading terms cancel for `4Y/W`, `2Y/W`. The `h*` argument via
    `W≠ln` is correct up to the sign typo.
  * D central: small h makes `C(v+mh)−Wh` a positive polylogarithmic multiple of D, which is impossible.
  * A large score forces `|J|≥p^{1/2−o(1)}`, which forces a short relation (8). Dyadic boxes cost `O(1+p/R)`, so the total
    is `p^{.495}log²p`.
  * The divisibility `lp+b | a(Cb²−Wbl+Yl²)` holds, and the form is positive definite. Summing over pairs gives
    `∑_{|ab|≤N}min(a,b)≈N^{3/2}=P^{.765}`.
* **§7.**
  * F: the three cases `Ca=Wc`, `Ca≥D` and `Wc≥D` are exhaustive and each is impossible.
  * K: `D | r+s` or `D | Wr−Cs`, and the polylogarithmic residual divisibilities fail.
  * A: both ranges of q work. The identity `Cq(a−b)²=(Cqc²−Y)D²+WD−C` holds, its discriminant is odd and hence nonzero,
    and the Pell/ideal count is `P^{o(1)}`.
  * All losses are `o(T/(log P log³Y))`.
* **Coverage of "neighbour".** The original level list is `{M,E,D}`. Each is handled as `m(z)` or `e(z)`; the role `d(z)` is
  the reversed orientation. Both rays are handled, and so is the forward half-ray move.

## 4. Required fixes (by location)

* **R1. §0 Triage.** "BARRIER-SCOPED; positive transfer §2" is not a single triage class from AGENTS §3. Use
  **METHOD-CX** (or BARRIER-SCOPED) for §§3–7, as one FRONTIER §6 line. Record §2 as a PROVED elementary pointwise lemma,
  at most a phrase in the same line.
* **R2. §1 Theorem item 1, "a genuine pair on the simultaneous positive tail".** This overstates. Here `j=V+W∼Y/M` is
  polylogarithmic and `k=U−1∼p/(4Y)`. That is the reciprocal regime of RARETAIL §6 (`m=o(v)`, `m²=o(Y)`), not the
  RARETAIL §3 polynomial simultaneous tail. Rephrase: "both J positive, in the RARETAIL §6 reciprocal regime."
* **R3. §1 after (3) and §0 Scope.** "Even allowing any number of steps … cannot guarantee leaving" should say what is
  proved: **no first step** to a pair that shares a level or ray and stays within the slack. Also state that the primes are
  astronomically large and the theorem is ineffective. Here `P=exp(M^{1/B₀})` with `B₀>1000`, and Siegel–Walfisz is
  ineffective. No instance is computable, and the finite checks verify only the exact algebra.
* **R4. §6 D outer (typos, harmless).** `h=(Dz*+1)/p` should be `h=(Dz*−1)/p` (from (1) with v=1; my replay confirms
  this). Consequently `D(p−lz*)=l−ip` should be `−(ip+l)`. Only `|p−lz*|≪MH₀` is used, so the conclusion stands.
* **R5. §0 Review line.** Point to this file. Record that the §2 inline check and the §3 algebra have now been replayed
  independently.

**Optional.**
* §3: "middle three give `[5,8;−2,−3]`" depends on the convention. With RARETAIL `core()` the product is `[−3,2;−8,5]`, and
  the full core `[−M,8;2Y,−E]` agrees.
* §4: "On the remaining classes `z>L/4`" holds for every label with level L. Say so.
* AGENTS §2 asks for scripts in `scripts/`. The inline 2689 snippet is acceptable but could be moved there.

## 5. Not independently checked

* The fundamental-lemma lower bound (4), including the Siegel–Walfisz error summation. I accepted it as standard.
* Rigour of the boundary terms in the cotangent large-sum → (8) step, and the analogous step behind (7). Both rest on
  RARETAIL §3.2, which was previously audited; I checked (7) only numerically.
* The Pell/ideal counting constant in §7 A.
* Priority (the note makes no priority claim).
* The new tests in (2) that are not used negatively. Their soundness as ES payments is irrelevant to the barrier. The
  §2 payment uses only the reviewed RARETAIL §6.2 exit.
* No Lean.

## 6. Exact accepted scope

* **§2:** a PROVED elementary drop and payment criterion, pointwise.
* **§§3–7:** PROVED relative to Linnik, Siegel–Walfisz, Mertens, the fundamental lemma in dimension 3, the divisor bound,
  quadratic ideal factorization, classical Dedekind reciprocity and the cotangent formula, plus RARETAIL (6), (19) and
  (26), RECIPROCITY §2 and SHORTCORE §11.

The §§3–7 result is a METHOD-CX for descent with one retained level or ray, on one supplied pair, at soluble primes
`≡1 (840)`, `≡7 (11)`. It does not obstruct other starts, larger moves or other payments. It has no consequence for ES.

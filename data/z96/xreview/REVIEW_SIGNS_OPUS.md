# Cross-lab hostile review (Opus) — z96 SIGNS (R1a)

**Assigned commits:** `744f67795` (note `notes/z96/SIGNS.md` and `scripts/z96_signs.py`, §§0–4), extended to
`1917d4412` (new §4 on multiplicity, old §4 renumbered §5, and two script assertions). Everything below was checked at `1917d4412`.
At `744f67795` the text of §§1–3 is identical apart from the §0 Result line.
**Author lab:** Astra (GPT). **Reviewer:** Claude Opus.
**Dependencies:** `SIGNED_REFACTOR.md` §2. This supplies the valuation lemma and the signed character ("colour") theorem (2a), attributed there to
Bright–Loughran 2020 / Yamamoto. It also uses `notes/z80/EXTREME.md` §8 for the control counts.

## Verdict

| Result | Verdict |
|---|---|
| §1 conorm form, determinant, positivity, sign exclusion of one-negative triples | **Correct.** |
| §2 Type I/II parametrisations, g=e, D=4p^{r−1}e n², Type I exclusion, t=mU², \|det T\|=mUV, χ(m)=−1 ⇒ m≥q | **Correct** (PROVED rel. SIGNED_REFACTOR §2). |
| §3 l-formula, kernel-lattice reduction, Gauss reduction is exact | **Correct.** |
| §3 EVIDENCE at p=3361 (15/488/420; only (2,5); minimum index 316608; min UV 210, min m 39) | **Independently replayed, exact match.** |
| §4 (1917d) kernel index = K, form of determinant H, Hermite cutoff, asymptotic (3), coarse bound D_P ≤ 4p⁵, the j-family, the p=13 example | **Correct.** Index and cutoff were also checked numerically; W was checked by brute force at p=73. |
| §5 controls (counts at 8/131, 8/241, 4/131, 4/241) | **Match** my independent enumeration and EXTREME §8. |

**No errors found. Required fixes: none.**
Triage NULL and STATUS delta "none" are appropriate. The note makes no existence claim, and none of it is an ES proof or disproof.
Scoped recording as a FRONTIER §6 METHOD/BARRIER-SCOPED line is warranted, e.g. "signed→positive binary-lattice similarity: Type II only, index price m≥q, and the count does not control distinct P's". It should not go into STATUS.

## What I checked by hand

* **§1.** F_T has matrix [[a+b,a],[a,a+c]], so det = ab+bc+ca = 4g|abc|/p = 4|T₁T₂T₃|/(pg²).
  * In the two-negative case, −T/g has one small negative conorm (|x|<|y|,|z|), so the diagonal is positive and det>0.
  * In the one-negative case det<0, so it cannot be similar to a positive-definite form.
  * The content is gcd(a,b,c)=1.
  * The converse g=pD/(4abc) is the identity 1/(ga)+1/(gb)+1/(gc)=D/(gabc).
* **§2 Type I.** I rederived M·bh(4Z′−σ)=pZ′(h+σb). This gives bh|Z′, then e|M, and d(4ebh−σ)=p(h+σb). gcd(d,bh)=1 follows from that relation, so gcd(T)=e.
  * Mod p, 4ebh≡σ, and χ(−1)=1, so χ(e)=χ(bh).
  * By (2a), χ(e)=+1 at S and −1 at P. So the squareclasses differ, and Type I cannot match.
* **§2 Type II.** Rederived f(4ebd−p)=σ(b+d), so gcd(T)=e and D=4pe(bdf)².
* **§2 multiplier.** t is integral by content(F_P)=1. t′=det²/t is integral by the adjugate identity adj(T)ᵀF_P adj(T)=t′F_S and content(F_S)=1. From t=|det|U/V and t′=|det|V/U with (U,V)=1 we get UV | det. Hence t=mU² and |det T|=mUV.
* **§2 χ(m)=−1.** Mod p, with the p-free conorm first, F≡a(u+v)² has rank 1, where a=bd at P and −bd at S.
  * U,V are p-free, since e, b, d, f are p-free by the valuation lemma.
  * Comparing rank-one forms under an invertible T gives χ(t)=χ(m)=χ(b_Sd_S)χ(b_Pd_P)=−1.
  * The claim "q unbounded over hard p" is fine: CRT plus Dirichlet, and the Mordell-hard classes mod 840 are squares, so the conditions are compatible.
* **§3.** The pairing and area follow from Fᵀ J F = det(F) J, which gives hᵀF J F h=0 and cross(h, JFh)=F[h]. The remaining length follows from the determinant identity using D_S/D_P=U²/V².
  * Conversely every integral T arises from some h in the congruence kernel, so the minimum over h is the minimum index.
  * Script: the Bézout basis change has determinant 1, and the kernel of a single row mod K is correctly multiplied by K/gcd(K,g). The Gauss loop terminates reduced.
  * Floor division in `v=…//K` is unchecked, but the following assertions would catch a non-integral l.
* **§4 index = K.** I verified prime-by-prime that the Smith-form identity holds:
  ∏K/gcd(K,dᵢ) = K²/gcd(K², K·d₁, d₁d₂).
  * det M = U²AC (Fᵀ J F = det(F) J again, and w²D_S=U²D_P).
  * The G=1 argument is right in both cases. If q|U, then q divides every conorm (w is a unit there). If q∤U, then q|A and q|C, so B is a unit, the trace gives q=2, and then D_P≡3 mod 4 contradicts 4|D_P.
* **§4 lattice-point count.** The restricted form m has determinant D_S·K²/(U²A)² = H.
  * Count per orientation: πL/(UV√H)+O(√L).
  * UV√H = √lcm(D_S,D_P), since gcd = H·gcd(U²,V²) = H.
  * The Hermite cutoff is 3m²≤4H.
* **§4 coarse bound.** X=ebd<p. The relation f(4X−p)=b+d with 4X−p≥1 gives f≤b+d≤bd+1≤p. Then e(bdf)² = X·bd·f² < p⁴.
* **§4 uniqueness and j-family.** A retained T determines one primitive G, hence one ordered P. The j-family identity 4j(d+1)=(p−1)(d+1) holds.

## Independent replays (my own code; not committed — the brief restricts commits to this report)

I wrote my own code under `/tmp/xsigns/`, with `ulimit -v 3000000`, `timeout 90`, and `uv run --offline --no-project --with sympy --with numpy`.

1. **Enumeration** uses a different selection rule from the author's script: the smallest |denominator| over x∈[−3p/k,3p/k], a reduced residual, and sympy `divisors`. Each triple was checked exactly with `Fraction`.
   * Counts at 8/131, 8/241, 4/131, 4/241: 0/11/11, 0/60/56, 32/48/16, 8/117/98.
   * Counts at 4/p for p = 73, 193, 409, 577, 1009, 2521, 3361, 5569, 9601: identical to the script, including 15/488/420 at 3361.
2. **Theory spot-checks** on every triple at those nine primes found zero violations. Checked:
   * valuation (r∈{1,2}, v_p=1);
   * colour (2a);
   * Type I χ(e)=∓1;
   * D·p·g²=4|T₁T₂T₃|;
   * D/(4p^{r−1}g) is a perfect square.
3. **Compatibility** was decided directly from "D_S/D_P is a rational square", without labels. The resulting (r, ker e) sets equal the script's `common` sets at every prime. At 3361 there are 10 pairs, all against the single P=(850,84025,571370), with r=2 and kernel 5.
4. **Minimum index by brute enumeration.** This shares no lattice-basis code with the author. I enumerate every h with F_S[h] ≤ bound, solve for l by Cramer's rule, and check Tᵀ F_S T = tF_P exactly.
   * Up to 316608 at 3361 the only hit is `S=(−2688800,−16805,800)` with U=16, V=17, m=1164 and columns ±((0,97),(3264,−3264)).
   * With an exact per-pair search, all 10 per-pair minima equal the script's values (316608, 1663200, 1809990, …, 47059740). Min UV is 210 and min m is 39, as claimed.
   * Every observed per-pair m has χ(m)=−1, at every prime. At 3361 the least nonresidue is q=11, and 39≥11.
5. **§4 kernel index.** The index was computed independently via sympy Smith normal form for all orderings of S and P, both orientations, at p∈{13, 73, 193, 409, 577, 1009, 2521, 3361}.
   * 15,772 checks, all equal to K.
   * 3m²≤4H for every pair; the maximum ratio is 0.873, at 577.
   * At p=13 the only positive Type II has e=2 and there are no compatible pairs, as the note says.
   * The j-family members are genuine two-negative solutions for every e|j.
6. **§4 brute W.** At p=73 I took S=(−2628,−2628,18) and L=2520, and enumerated **all** integer T whose columns lie in the a-priori ellipse.
   * The retained count is W=144.
   * The parametrised count (kernel lattice, both orientations, 6 ordered P) is also 144. The asymptotic main term is 131.0.
   * Every retained T mapped to a known compatible ordered P.

The author's script reran in 5 s with the stated limits at both commits; the outputs match the note.

## Optional (non-blocking) suggestions

* §5 F4: "Actual transfers at 409,577,5569,9601" is ambiguous. Compatible pairs exist at every tested p≡1 (4), including 73, 193, 1009, 2521 and 3361. Say which list (hard primes?) is meant.
* §2: state explicitly that p∤U,V because e, b, d, f are p-free by the valuation lemma. The χ(m) step uses it silently.
* §3: the script's `v=…//K` could assert exact divisibility. Today the subsequent assertions catch any error anyway.
* Priority: Selling/conorm dictionaries already exist in the repo, for ternary lattices and genus questions (`BRAINSTORM/bsA_selling_sandpile.md`, `BRAINSTORM/s4_selling_voronoi_wall.md`). A one-line cross-reference would help. They do not anticipate the signed→positive similarity count.

## Not checked

* The proof of (2a) itself, beyond the computational spot-checks above. It is cited, and attributed in SIGNED_REFACTOR to published work.
* The literature novelty of (3).
* Exact per-pair minima and the kernel-index check at 5569 and 9601. My exact run stopped at the 90 s cap after 3361; only the counts and compatibility were checked there.
* The brute W check at any prime other than 73. The p=193 brute run exceeded 90 s and was abandoned.
* The O(√L) constant in (3).
* The forward-looking §5 remarks ("slicing along w").

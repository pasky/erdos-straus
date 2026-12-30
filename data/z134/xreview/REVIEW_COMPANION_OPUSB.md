# REVIEW_COMPANION_OPUSB — hostile cross-lab review (Opus) of z134 COMPANION §§6–7

Target: `notes/z134/COMPANION.md` at `ed93d6340` (delta `cfe8ded5f..ed93d6340`: the §0 "Extension" paragraph and the new §§6–7; the commit adds no scripts or data).
Author lab: Astra (GPT). Reviewer: Claude Opus, independent, hostile.
Scope of this review: a **delta audit** of §§6–7 and the §0 Extension paragraph. §§2–4 are being audited separately. They are consumed here at their interfaces, with the spot checks listed in §4.

## 0. Verdict

**ACCEPT-WITH-FIXES.** I found no substantive flaw in §6 (the exact detection theorem (9)) or in §7 (the finite-set limiting law, with emptiness and nonemptiness both of positive probability), given §§2–4. Every deduction I re-derived holds. The required fixes are about scope, labels and effectivity (§5 below). None of them changes a claim.

Nothing here is a proof or disproof of ES, and the note does not claim one. **No CLAIMED alert.**

Proposed triage: §6 is METHOD-CX/DATA-level, an exact criterion. §7 is **BARRIER-SCOPED**: requiring that one *entire* small even shift `p+V`, `V≤P^δ`, be retained in the lcm cannot be a universal strategy, because it fails on a positive proportion of primes. This should become one FRONTIER §6 line, merged with the CROSS/OPPOSITE cofactor-retention line. STATUS delta: none (agree).

## 1. §6 sufficiency ("no exceptions"): verified by hand, every line

* **Local test, `d=4FV−1 | m`.** Take Type II with `a=V`, `b=(p+V)/d`, `h=1`, `k=a+b`.
  * `4Fab−p=(d+1)b−p=V+b=k`, which is exactly the Type II identity `1/(pFa)+1/(pFb)=k/(px)`.
  * `(b,V)|(p,V)=1`.
  * `D=(p+V)/m` divides `b=(p+V)/d` because `d|m`, and `b|x`. ✓
  * `F=(d+1)/(4V)≥1` is automatic. ✓
* **Local test, `4V|p+d`, `d|m`.** Take Type I with `k=d`, `a=1`, `b=V`, `x=FV=(p+d)/4`, `h=(p+V)/d`.
  * `kh=p+V=pa+b` ✓, and `D|h` ✓.
* **`m=1`.** The local test is void because `v₂(4V)≥3`, while `v₂(2)=v₂(1+p)=1`. ✓
* **Companion test.** The note requires `4|V`, so `E=V(k−V)/4∈ℤ`.
  * Since `16|(p+k)²` and `4V(k−V)|(p+k)²`, we get `E|x²`.
  * Primitive representation: `b=E/(E,x)`. Prime by prime the exponents are b `(e−f)₊`, F `e−2(e−f)₊≥0` (using `e≤2f`) and a `(f−e)₊`, so `(a,b)=1`. ✓
  * `4Fb²=V(k−V)≡−V²` mod k, so `k|p²+4Fb²`.
  * `4Fb` is a unit mod k: a prime `r|(k,Fb)` divides V, hence `r|p²`, which is impossible since `r≤k<p`. So `h=(pa+b)/k` is integral. ✓
  * Pairwise coprimality of a, b, h and `p∤bh` follow from `b<p` (since `b²≤E<p²`), so `lcm=pxh`. ✓
  * Retention: `k(V(a+h)−b)=mD(Va+b)`, checked symbolically (`s=mb identity: 0`). Multiplying `Va+b` by the unit `4Fb` gives `≡V(p−V)` mod k, so `k|m(Va+b)` ⇔ `k|m(p−V)`, and `D|V(a+h)−b` ⇔ `D|(k−V)h` ⇔ `D|xh`. ✓
  * The use of a possibly non-squarefree F is **necessary**: with squarefree F one can have `(a,b)>1` (e.g. `E=r³`, `r²|x`), which loses the lcm budget, as §1 already warns. The note's fix of the role of (a,b) is correct.

## 2. §6 necessity (outside `O(P^.51)` primes): checked

### Type II
I re-derived the §2 argument for general even V:
* `C=4Fa≤4m(V+1)`;
* `mD=Chk−u−Ca`;
* `D|CVh−u−Ca`;
* the three cases (k and h both large; k small; h small), ending in `a=Vh`, `h=1`, `p+V=(4FV−1)b` and `D|b`.

The bounds in each case are explicitly polynomial in m and V. Uniformity at a fixed small δ even holds *effectively* here: take a cut at `k,h≶p^{1/4}`.

### Type I, `k≤p^.6`
* `s=0` ⇒ `b=V`, `a=1`, `k|m`, `4V|p+k`, which is the second local test with `d=k`. ✓
* `s=mb` ⇒ `4Fb²=Vu` with u odd, so `4|V`. Then `k|p²−V²` (multiply `pa+b` by `4Fb`), and `k|m(p−V)` via `4Fb(Va+b)=V(p−V+2k)` and `(k,4FbV)=1`. This is (1). ✓
  * I checked that `(k,V)=1` and `(k,Fb)=1` hold for general even V. They come from `k|1+4Fa²`, `(k,b)|p` and `k|p²−V²`, not from `V=4t²`.
* **A-branch.** I re-derived `p+V=u(k−A−V)/V` directly from (7):
  * `b=VA/d` and `a=u/d` give `4Fab=A(k−A)a/b=(k−A)u/V`.
  * Then `a>0` forces `u>0`, hence `k<V+A+√(V(p+V))`.
  * So `(V,A,k)` already determine p; m is not needed. The count is `P^{.5+5.5δ+o(1)}≤P^{.5+7δ}`. ✓
  * The note correctly does **not** use the §3 claims `A|p+V` and `4V|p+A` here: those give an original hit, not a retained local test.
* **Compactness.** The step that makes the "subpower" proofs uniform at some fixed δ is valid. Failures at `δ=1/i` with `P_i→∞` are bounded by a single subpower function, and §§2–3 are sequence proofs with convergent log-exponents. Two caveats:
  * **δ and P₀ are ineffective as written.** "Absolute" is correct, but this should say "ineffective".
  * As a result the theorem has no computable onset.

### Type I, `k>p^.6`
* I re-derived the conic (8) from `rD=b(V(4Fa²+1)/k−1)`.
* `r≥1`: from `k|4Fa²+1` the factor `(4Fa²+1)/k` is a positive integer, so `V·(…)−1≥1`. `r=0` is impossible since k is odd.
* `C≤8Mp/k≪P^{.4+2δ}`.
* `Fb²≤C²`, because `r≥1`.
* `C/M≥4−(C+4C²)/P` by AM–GM, so `C≥4M` as long as `M·P^{−.2+4δ}<1`. ✓
* **Indefinite identity.** Symbolically, `(Δk+2MH)²−Δ(2Mp−Ek)²−4M²(H²+4ΔFb²) = −4CM(C−4M)·(conic)`, so the identity holds on (8). ✓
* `Δ=C(C−4M)>0`. The right side is nonzero, so `(X,Y)` determine `(k,p)`.
* The ideal and unit count (from §4) is applied at `N≤poly(P)`, giving `P^{o(1)}` per tuple. The tuple count is `∑_{C≤P^{.4+2δ}}d₃(C)·P^{2δ}`. ✓
* At `C=4M`: `(p−k)²=Hk/M−4Fb²`, with `H/M=4V+4Fb²/V≪P^{4δ}` and `P^{2δ+o(1)}` tuples. That gives `P^{.5+4δ+o(1)}`. ✓

**Total:** `P^{.5+7δ}+P^{.4+4δ+o(1)}+P^{.5+4δ+o(1)}≪P^{.51}` for `δ<.001`. ✓

## 3. §7 limiting law: checked

* **(10) ⇔ companion at `m=1`.**
  * For actual primes, `(V,n)=1` because a common prime would divide `k|p−V`, hence p.
  * In the CRT model, the unit condition at k forces it.
  * Given `(V,n)=1`: `4Vn|(p+k)²` ⇔ `2C(V)C(n)|p+k`. At odd r this reads `v_r(p+k)≥⌈e/2⌉`. At 2 it reads `v₂≥1+⌈e/2⌉`. ✓
  * The moduli k and `2C(V)C(n)` are coprime. ✓
* **Dyadic bound.**
  * `C(du²)=du` holds exactly for squarefree d, so `∑_{a≤2K}1/C(a)≪log²K`.
  * Summing over `(V,n)` independently gives `K^{−1}log⁴K·K^{o(1)}`.
  * I first worried that the per-k inner sum is only `≈K^{−1/2}` (e.g. at `V=4`, `n=□`). This washes out: such k are sparse, and the double sum is the right object. ✓
  * BT modulus `≤1680(2K)³`, valid for `2K≤P^.2`. ✓
* **`k>P^.19`.**
  * The derivation is right: `k|4gfa²+1`, then `k|u²−4g²t²a²≠0` (`u=2gta` would give `p+k=fu²<k`), and `gta≪P^{.905}`.
  * The split at `tu≶P^.04`:
    * `gfa<2P^{.96}`, then the divisors of `4gfa²+1`, then `P^{o(1)}` representations `gt²+fu²=k`. This uses norm-`gk` elements of `ℤ[√−gf]⊂O_K`, with at most 6 units.
    * Or `(g,t,a,u)` in `P^{.945+o(1)}` ways, then the divisors of the nonzero `u²−4g²t²a²`, with `f=(k−gt²)/u²`.
  * Both lists determine p, so the total is `P^{.96+o(1)}`. ✓
* **TV convergence by truncation.** Valid. For fixed T only finitely many residue events matter, and `V<k≤T≤P^δ` eventually holds. The (9) exceptions are `o(P/log P)`. ✓
* **Nonemptiness.** I replayed the §5 illustration (`τ=23`):
  * `p=2975076315407303521≡1` (mod 840);
  * `(V,n)=(33856,22831)`, coprime, with `k=56687≡3` (mod 4);
  * `p≡V` (mod k), `2C(V)C(n)|p+k`, (2) holds exactly, and `(p+V)|lcm`.

  So the frozen CRT class is a nonempty reduced class, and its probability is positive. ✓
* **Emptiness.** Condition on the event `Q_T`: p is a QR modulo every prime ≤ T. It has positive probability.
  * For `k≤T` and r an odd prime dividing F, reciprocity gives `(−k/r)=(r/k)`, since k ≡ 3 mod 4. If `2|F` then `k≡7` (mod 8). So `(F/k)=1`.
  * But `k|p²+4Fb²` with b and p prime to k gives `(−F/k)=1`, i.e. `(F/k)=−1`. Contradiction. ✓
  * For `k>T`, conditioning on `Q_T` multiplies a pair's probability by at most `2^{ω(q)}=k^{o(1)}`: only primes of the modulus are correlated with `Q_T`, the rest are CRT-independent. So the tail stays `≪T^{−1+o(1)}`. ✓
* The `V≡2` (mod 4) shifts never belong to the `m=1` set (outside the exceptions), which is consistent with the "over all even shifts" claim.

## 4. Independent replays (all in `mktemp -d`, uv, `ulimit -v ≤2 GB`, single process, each ≤45 s)

1. **sympy:**
   * the indefinite identity is `−4CM(C−4M)` times the conic;
   * the `C=4M` reduction;
   * the `s=mb` retention identity, with `F=V(k−V)/(4b²)` substituted.

   All give remainder 0.
2. **§5 finite illustration:** (2) as exact fractions, p mod 840, (10), (1) at `m=1`, and `lcm≡0` mod `p+V`. All pass. Primality of p was not re-certified.
3. **Brute force of (9) on all ES solutions.** Solutions were enumerated via `(Ny−M)(Nz−M)=M²` over all x in `(p/4,3p/4]`, for primes `p≡1` (mod 4), `100<p<2500`, even `V≤48` and odd `m≤21` with `m|p+V`. That is 8,908 cases:
   * **sufficiency: 580 test-positive cases (368 local only, 164 companion only, 48 both), 0 failures**;
   * necessity: 1,180 retained cases with no test.

   A second run covered `3500<p<10⁴`, `V≤16`, `m≤5` (369 primes): 0 sufficiency failures, and 29 primes with necessity misses.
   * I classified the misses by the witnessing solution: mostly Type I with `k>p^.6` (the conic regime, expected to be exceptional), one A-branch, and a residue of small-k Type I cases plus one Type II case.
   * These are **finite-size artifacts**, not counterexamples. Example: `p=7253`, `V=10`, `m=1`, `x=1836`, `k=91≈p^.507`, `F=68`, `a=27`, `b=1`, `h=2152`, with `|W|=94≫√k`. The §3 step `W=o(√k)` and the `z=0` step need p astronomically large relative to m and V.
   * For example, `δ<.001` with `V≥2` already needs `P≥2^{1000}`. So (9) has no numerically probeable regime.

## 5. Required fixes (by location)

1. **§0 Extension and §6 statement.** Say that δ and the onset `P₀` are **ineffective** (obtained by compactness from the subpower proofs). Alternatively, give explicit exponents: Type II is easy to make explicit, as noted in §2 above. Note that `V≤P^δ` is therefore a tiny unspecified power.
2. **§0 Scope.** Add the §§6–7 scope. It covers:
   * only cofactors `D=(p+V)/m` with `m,V≤P^δ`;
   * nothing about larger V or m, or other retained divisors;
   * the §7 probability is over primes `p≡1` (mod 840) in a dyad;
   * "positive probability of no such V" concerns only `V≤P^δ`, and is not an ES statement.
3. **§0 Extension Label.** The list is incomplete. §7 also uses:
   * the divisor bound, and the representation count in imaginary quadratic fields;
   * quadratic reciprocity for Jacobi symbols, and CRT;
   * §5's *congruence class* for nonemptiness (only its elementary part, not Siegel–Walfisz). Cite "§5 congruences" explicitly; "rel. §§1–4" omits it.
4. **§0 Triage.** Add BARRIER-SCOPED for §7 (see §0 above). The current METHOD-CX describes §§1–5 only.
5. **§6, after (9).** Add one sentence that (9) is asymptotic only. At feasible sizes, retained cofactors outside both tests are common: 1,180 of 8,908 cases at `p<2500` in this review's replay, e.g. `p=7253, V=10, m=1, k=91`. This prevents misuse of (9) as a finite-range test.
6. **§6 A-branch, minor.** Note that `(V,A,k)` already determine p (m is not needed), and that `u>0` is forced by `a=u/d>0`. The bound `k≤V+A+√(V(p+V))` silently uses this.
7. **§7 "Both outcomes", minor.** State that the `2^{ω}` factor comes from CRT-independence of `Q_T` from residues at primes not dividing the modulus. Also state the 2-adic case `2|F ⇒ k≡7 (8)` uses `p≡1` (mod 8).
8. **§0 Review line.** Update it after the reviews are filed.

## 6. Coverage: what was and was not checked

**Checked:**
* §§6–7 line by line;
* the §0 Extension paragraph and the closing sentence. That sentence is correctly scoped ("small" shift), but is better phrased "`V≤P^δ`".
* From §§2–4, re-derived at the interface for general even V: the Type II case split, the `s=0` and `s=mb` cases, the A-branch formula, `r>0`, the conic (8), the indefinite identity, and the `C≥4M` step.

**Not checked:**
* the completeness of the parametrization (3) (§2, LEVEL);
* the §3 sub-arguments excluding `b>Va` and forcing `Ms=jb`;
* the §4 unit/ideal count beyond its statement;
* §5's Siegel–Walfisz density;
* the deterministic primality of the illustration's p;
* priority or literature;
* the Vaughan citation.

No numerical check of any asymptotic cutoff is possible (see §4.3).

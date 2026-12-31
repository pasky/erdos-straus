# Hostile cross-lab review: `notes/z136/ODD.md` at `60ef0cd57` (Opus)

Reviewer: Opus side agent z136-rodd. The author is Astra (other lab). The review is internal only and not a referee report.
Reviewed: note blob `0d0fa6855`, script `scripts/z136_odd.py` blob `e65d136e3`. These are the only files in
`fe0055107..60ef0cd57`, and there is no data directory.

**Verdict: ACCEPT-WITH-FIXES.**
* Triage BARRIER-SCOPED is confirmed (METHOD-CX would fit equally well).
* STATUS delta: none. §§3–7 do **not** merit a STATUS clause; see §5 below.
* No claimed proof of ES. No major flaw found.

## 1. What was replayed (exact coverage)

All replays ran under `uv run --offline --no-project`, `ulimit -v ≤3e6`, one process, in scratch dir
`/tmp/z136odd.JNBb` (not committed).

1. **Author script** `z136_odd.py`: runs green in 0.25 s. Output: `supported views [S 535 (2,823363), X 1647 (2,159757),
   Y 55 (13,97)]` and `smooth slots 10368, after size filter 14, hits [(6,1,2)]`. This matches §2 and §6.
2. **Independent §2 enumeration** (`indep.py`, sha256 `d83b7729…`). It uses a different algorithm from the author's: it
   loops over S₀-supported ratios rather than over R.
   * X/S: all 1,381 coprime splits `a<b` of S₀-supported `B=ab ≤ p²/2` (p at most once). Every `R≡3 (4)`, `R<p`, `R|a+b`
     was tested for `B|Z`.
   * Y: all coprime `{2,13,67,97}`-smooth `a<p/2`, `a<b<p²`. Here `4ab|pR+1` forces `R ≡ −p⁻¹ (mod 4ab)`, and `R|a+b<4ab`
     forces R to be that residue, so no R loop is needed.
   * I re-derived the bounds `U<p/2` and `V<p²` by hand: from `kV=pU+t`, `k≥1` and `t≤(U+V)/3`.
   * The result is exactly the three-row table. ✓
3. **Brute-force pair test** at the three (face, R).
   * Every `(r,s,M)` with `B(r)B(s)B(M)|Z` was enumerated: all exponent triples per prime with ℓ¹-norm ≤ `ν_q(Z)`. These
     are 343 cases on S (Z=1646726), 8,575 on X (Z=42814876 = 2²·13·67·p) and 2,401 on Y (Z=168974).
   * The conditions `r,s≠1`, `r²≡s²≡−M` and `r≡±s (R)` were tested. **Zero pairs** were found on any of the three.
   * This confirms the §2 letter argument by exhaustion, without using it, including the non-squarefree Z on X at the
     prime 2.
   * The residue lists mod 55 (`1,2,6,12,23,24,28,39,46`) and mod 1647 (`1,2,67,134,295,590,824,857,971`) are confirmed.
   * The subproduct residues 13, 38 and 760, 13, 824, 1645, 380, 830 were checked by hand. ✓
4. **Further §2 checks.**
   * The triple identity `4AUV=pL+1`, the identity `4/p=Σ1/d`, and support exactly S₀ hold. `12289≡529 (840)` and
     `12289≡1 (8)`.
   * The "one new spent prime" examples on Y at R=15 are correct. Z=46084=4·41·281. `r=s=1/2, M=281` works (cost 1124,
     `w=1/1124≡−1`). So does `r=1/2, s=562, M=1/41` with the minus sign (cost equals Z). ✓
5. **Independent §6 smooth slots.**
   * My implementation re-counts 10,368 values, 14 after (7), and the single hit (6,1,2).
   * It uses the correct 23-adic condition `(m,529)|W+11t`. The author's script uses `(m,23)`, which is weaker but
     conservative, so its result remains valid.
   * Without the (7) size filter, all 538 C=2^i3^j ≤ 2^40 were tested with every tuple. Again the only hit is (6,1,2),
     so the (7) filter loses nothing in that range.
   * I re-proved (7) by hand.
6. **Hand checks of §3 and §6 arithmetic.**
   * T satisfies the Type II identity iff `69Q=2p+1`. `L≡3 (4)`. The static label is `4·3·1·2−1=23`.
   * `A(UVt)²=2²3³Q²` is fourth-power-free and V=3Q is odd. ALLOY §6 then applies once `L>28·3⁴·2²=9072`; I re-read
     ALLOY §6 (5).
   * The rescue Type I triple at `r|p+1`, `r≡3 (4)` checks out: `4AUV=pL+1`, and V≡2 (4) gives L≡3 (4) and the Y
     exception.
   * The local class H gives `p≡1 (840)`, `v₃=v₂₃=1` in 2p+1, and no other prime ≤N.
   * Constants: `g≤13225·3C^{2/3}`, `(m/g)^{−.9}≤13225C^{−.3}`, and the geometric sums ≈431 (<600) and ≈175 (<200). The
     total ≈0.023 < .03. ✓
   * The linear-sieve parameter is `s=(1−ε)/(1/2−ε)>2`, so f(s)>0 (→0 as ε→0, hence ≫_ε). ✓
7. **Sanity census (EVIDENCE only).** `census.py`, sha256 `360120de…`, about 64 s, slightly above the 45 s target.
   * A (2)-coordinate enumerator of all ES triples was validated against brute force at p = 73, 97, 193, 409, 433, 1201.
   * It was run at the 8 smallest p≡1 (840), p≡11 (23) with 2p+1=69Q, Q squarefree, coprime to 6 and with all primes >50:
     55441, 132721, 248641, 750961, 770281, 944161, 982801, 1465801.
   * At every one, T is present and **no other triple shares a denominator with T**.
   * Every other slot with F(C)=1 is a Type II p-slot with 3-smooth C, i.e. exactly the (6) shape, which the H-classes of
     §6 are designed to kill. This was checked exhaustively at the first four primes (1, 3, 6 and 1 such slots).
   * One-fresh-prime solutions do occur at these small p, of the §7 row shapes (e.g. I `U=2,t=1`, row 3; II `U=1,t=2`).
     This is consistent with §7, where they are a density-zero sieve set and not pointwise impossible.
   * None of this tests the asymptotic theorem, because the local conditions of §6 cannot hold at small p. It does show
     that the case analysis's predicted residual shapes are the ones that actually appear.

**Not checked:**
* the ALLOY/VEER framework itself (I relied on its earlier reviews), apart from re-reading the ALLOY §§1–3,6
  statements;
* the analytic transfer of §6 at full rigour: the uniformity in K of the lower linear sieve, the exact BV/Selberg level
  bookkeeping and the J-uniform onset;
* the §7 sieve-row remainder and Euler-factor details beyond their logic and non-degeneracy;
* the Z57_COMPLEMENT census (I checked only that its §4.6 statement "R_I1 never vanishes" at p≡1 (4) ≤4·10⁶ supports
  §1's prior guard) and CONDITIONAL_ES §8;
* priority.

## 2. Line-by-line audit of the main deductions

* **§1.** The I1 → Type I `U=1` map is correct: `4AUV=(ij−1)(jk−1)=pj+1`. Combined with ALLOY §3, every I1 word at
  p≡1 (8) yields a distinct pair. The prior-guard statement is correct as scoped.
* **§2.** Correct. The table is complete (item 2), and the no-pair conclusion holds by exhaustion (item 3). The
  cancellation and parity reasoning ("cancellation costs two slack copies") is right: at each prime the cost is at least
  `|l|` and has the same parity, and every slack exponent is ≤1.
* **§4.**
  * The counting convention is sound. Rankin's trick over `O(log X/log log X)` primes gives `X^{o(1)}`, and
    `X^{1−δ+h}=X^{1−ε/2}`.
  * p-free II/I with a missing q: recovering k from `U+V`, or from `4AW²+1`, is correct. I verified
    `kL=4AW²+1` for both W.
  * I p-slot: `p | 4C₀−(69Q₀)^b`, which is odd and nonzero. ✓
  * II p-slot: I verified `mW′=pt+W` and the E-progression count. The sum over D gives `X^{1−ε/2+o(1)}`. ✓
* **§5.** All pointwise steps were checked:
  * the identity `4kC=p(p+k)+4At²` and its mod-Q² expansion;
  * `C≤2AV²/L` and `8AUV=69Q+2L−1`;
  * `2k=αq+1` and `k|α^j+(−1)^jD`;
  * the three vanishing cases of the m-polynomial (parity, negativity, and the linear identity `W′=t/2`);
  * the final `(8A−1)(V/Q)=69`, which forces 8A−1=23 and hence T. ✓
* **§6.** The reduction to (6) is correct:
  * p-free C>p/4;
  * the I p-slot has `C≥(3p+1)/4`;
  * a II p-slot containing some q|Q has `C>X^δ>p^ε`, because δ>ε for ε<1/6.
  * (7) and the local probability bound are correct.
  * The rescue argument is correct by a union bound, so no independence is needed.
* **§7.** The case split is complete:
  * II with D=1 or D>1;
  * I with U=2t (D=1 or D>1), or U≠2t with a q in V; otherwise V=s r^e with D>1, D=1 and e>0, or D=1 and e=0.
  * Verified steps:
    * `k>D/2`;
    * that no q|D lies in A (this uses `w/q<X^{γ−δ}`);
    * `D|t−2U ⇒ t=2U`;
    * `V=cD` with c∈{1,3};
    * `kV=69Q` for U=2;
    * the non-vanishing of `V−2t`, `V+U` and `(L−2)t`;
    * `r|kU−t` with `|kU−t|≪w³<X^{.03}<r`;
    * the rows' form identities: row 2 `p=4aVr−(V+1)/2`, row 3 `16ar=k(V+2)−1`, row 4 `p=(4aUVr−1)/L`;
    * the pairwise non-proportionality in every row.
  * T itself is excluded from row 2 because r|A would force A=3.

## 3. Required fixes (by location)

1. **§0 Result, first sentence and "Infinitely often…".** Name the family and the relativity explicitly. Suggested
   text: "For ≫_ε X/log²X primes p∈(X,2X] with 2p+1=69Q (Q squarefree, all primes >X^{1/4−ε/2}), every ES triple other
   than T=(9Q,6p,18pQ) has a prime outside {2,3,p}∪primes(Q) in each denominator …". "Fresh" is undefined in §0.
2. **§1 "hard prime".** This is undefined. State the class meant (p≡1 (8)? the Z57 hard classes?) and note that the
   census quoted is for all p≡1 (4) ≤4·10⁶, via "R_I1 never vanishes".
3. **§1 Screens F1–F4.** These are too telegraphic to audit. For example, "the level and the factor 2 in §6 use four"
   needs a full sentence each saying which statement could be falsified by what.
4. **§5 first bullet, "impossible for large Q since k≥3".** The operative reason is parity: `1−2k+16At²` is odd,
   bounded and nonzero, so it cannot vanish mod Q. Replace the justification.
5. **§7, "impossible since … k|p".** Add "and k≡3 (4), 1<k<p". k=1 is excluded only by k≡−p (4).
6. **§4 II p-slot, "with (Dt,m)=1".** 69 need not be a unit mod m (3|m or 23|m). Say that E lies in at most 69 classes
   mod m/(m,69), with the same bound.
7. **§6 / script.** State that the script tests `(m,23)|W+11t`, which is weaker than the true `(m,529)` condition and
   therefore conservative.
8. **Label line.** Change "independent check pending" to point at this review. Mention that the constants are
   ineffective (BV via Siegel–Walfisz).
9. **Form generally.** The note relies on undefined ALLOY jargon ("receiving budget", "money spent", "reserve",
   "directed letters", "label", "face"). Add a two-line glossary or exact ALLOY section pointers at first use.

None of these fixes changes a conclusion.

## 4. Challenges considered and dismissed

* *Could the §2 table miss Y ratios with R≥p, or non-squarefree effects on X?* No. The Y enumeration has no R cap and
  the R value is forced (item 2). On X, the prime 2 occurs twice in Z, and exhaustive enumeration over all exponent
  triples still finds nothing (item 3).
* *Does (7) wrongly discard smooth slots?* No. It holds by proof, and the unfiltered run through 2^40 agrees.
* *Is T maybe a pair output after all?* ALLOY §6 needs L>9072, which holds for p≳2.1·10⁵. T is not a repeat and has
  V odd, so it is not an output. This is consistent.
* *Is the theorem vacuous, for example because the family is empty or has no rescue?* No. The local construction gives
  positive relative density, and the census exhibits 8 family primes below 1.5·10⁶ (without the H conditions).
* *Overclaim risk.* §7 "Limit" and §0 Scope correctly say that the infinite obstruction concerns denominators/budgets
  and not spending, and that no ES falsifier and no `ES⇒pair` follows. There is no ES claim anywhere.

## 5. Does §§3–7 merit a STATUS clause?

**No.** The result is a correct, reasonably clean theorem (PROVED rel. BV and sieve) about the **structure of ES
solutions** for a thin family: one explicit solution's denominators are disjoint from those of every other solution, in
a strong fresh-radical sense. Its only campaign consequence is negative and scoped. Moves that keep a supplied
solution's denominators or prime support, plus at most one new prime, cannot reach a VEER/ALLOY pair output from T.
This is a method barrier (BARRIER-SCOPED / METHOD-CX). A number theorist reading only STATUS would neither be misled
nor miss anything about ES without it.

Recommended handling:
* one FRONTIER §6 line, merged with the ALLOY §6 short-label line if one exists, scoped as "rescaling/redistributing a
  given solution's primes fails: finite certificate at 12289 (§2); ≫X/log²X primes with T isolated (§§3–7)";
* the WAVES line.

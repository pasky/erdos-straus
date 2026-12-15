# REVIEW_DONOR_OPUS — hostile cross-lab review, pass 1

Reviewer: Claude Opus. This is an internal review, not an external referee. Target: commit `5b7c1cf67`, files `notes/z108/DONOR.md`, `scripts/z108_donor.py` and `data/z108/donor/output.txt`. Read via `git archive` into a temporary directory. Context read: z107 `POTENTIAL.md` §§0–7 and 13 (definitions of generator, price and (M), and the §4 marked outputs).

## Verdict

**ACCEPT with one MUST (scope/evidence) fix.** Every PROVED claim checks line by line. The single-engine example now has an independent replay. I found no proof gap. The one problem is presentation: §3 frames failure of the §1 rule as a Dickson-conditional adversary. In fact, at natural hard primes the rule almost always fails, and its only natural successes are the classical single row. Triage METHOD-CX and `STATUS delta: none` are both appropriate.

| claim | verdict |
|---|---|
| §1 donors R₀, R_b (one odd entry, sum `2/p`, charges `p/V`, `VL/B`, signs +1/−1 mod h) | PROVED, checked |
| §1 alternating criterion ⇒ ES(p) via (2) (telescoping, interval ⇒ \|ν_l\| ≤ ν_l(S), `AD\|pC`) | PROVED, checked |
| §2 group generators per row; necessity of all r+1 rows; value `(pt/B)^{±1}` | PROVED, checked (elimination order is V, V−1, b, q, m, p; each private prime avoids every generator that is still live) |
| §2 separation: (3) not a §4 marked output; H missing from the joint bank; no proper subpool at any slot | PROVED, checked |
| §3 example (p with 168 digits, 8 rows) | CERTIFIED; **now independently replayed** (below) |
| §3 adversary `q, q−2, 2q−1` | PROVED (elementary); CONDITIONAL on Dickson for infinitude; 15121 confirmed |
| §4 growth theorem rel. Linnik and PNT | PROVED, checked (details below) |

## Checks performed

**§1.** `p=2mV−k` and `p+V=k(V−1)` hold. V is even because `(p+1)/2` is odd. In R_b, `abR=U`, and `bpRL` is odd iff `2∥V` (then R and L are odd). `VL/B=2bRL` is an integer, and reduced it is still ≡ −1 (mod h). In the product, the exponent of V is `−1+(r+1)/2−(r−1)/2=0`, the q's telescope, and the sign is `(−1)^r=−1`. On each prime power, the nested intervals give alternating sums in {−1,0,1}, so `|ν_l(A/D)| ≤ ν_l(S)+ν_l(B)=ν_l(C)`. Also `gcd(h,pC)=1` because `h<p`, so (2) is exact.

**§2.** The row menu (pairwise ratios and `2·slot/p`) generates exactly `⟨2mV/p, p/V, V−1⟩` for row 0 and `⟨2mV/p, a/bᵢ, pLᵢ/a⟩` for row i; I verified each of the six generators. The private prime of `bᵢ` divides V, but this does no harm: V has already cancelled to `(2m)^j` when b is eliminated. A monomial that omits row 0 has exponent 0 on `p/V`, so j=0, hence s=0 and the value is 1. A monomial that omits row i has `fᵢ=0`, which forces every f to 0. T is prime to pBt. The reduced legs (B,T) are both >1, and the scales td ≠ d, which rules out both Type II shapes. Type I has only one p-slot.

**§4.** I checked each step:
* the CRT compatibility for k (`F>2h>C`, `h∤C`);
* `m ≡ 1 mod 4`, with F dividing m;
* `bᵢ ≡ B(3t−B)/(t+B)` (mod h), nonzero because `h>3t+B`;
* `bᵢ` is prime to C prime by prime;
* the progression for p is reduced at 2m, V₀J, the extra primes of C, W, h and H;
* `p ≡ 1 mod 8M`, which bounds the least QNR;
* `2∥V`, `B | V/2` and `bᵢ | V/(2B)`;
* `H ∤` every donor entry (`V ≡ (kt−B)/(2mt)`, `V−1 ≡ (t−B)/(2mt)` mod H);
* the union bound: with `⌈2R⌉` progression members and `P ≤ 2R`, each residue has probability at most `3/⌈2R⌉ ≤ 2/R`. The boundary collision case `2 ≢ w` holds since `0<2kt−(k−1)B<P`;
* `r ≍ log p/log log p`, in both directions;
* the common factor `lcm(b)·V/V₀ ≥ V/(2BM)`.

## Replay

* The author script reproduces `output.txt` byte for byte (0.3 s).
* **Independent check:** `data/z108/xreview/REVIEW_DONOR_OPUS_xcheck.py`, my own code, Python stdlib only. It reads only the printed parameters and rebuilds all 8 rows. It checks:
  * primality of p by Miller–Rabin and its own Proth certificate (2-adic exponent 285, base 11);
  * every §1 and §2 hypothesis, factoring each b explicitly. b₃ and b₆ share the prime 13, but each has another private prime; this is consistent with the note's "residues, not primes" remark;
  * that J, W and H avoid what they must avoid, and that `hT=pt+B`.

  For necessity it builds a gcd-free coprime base (21 elements) of all row entries plus 2, 3, 5 and p, and does exact rational linear algebra over **all 48 raw generators** (6 per row). Results:
  * `pt/B` is reachable, but is **not rationally reachable** when any one of the 8 rows is dropped;
  * the subgroup of values supported on the primes of pC has rational image equal to the line through `ν(p,5,3)=(1,1,−1)`.

  This confirms the §2 conclusion on the instance without using the §2 proof.
* **Adversary, and a scan of the §1 rule:** `data/z108/xreview/REVIEW_DONOR_OPUS_scan.py` implements the full rule (all odd m, all h | p−V with h≡3 mod 4, all odd B, all odd b). It confirms that q=7561, 7559 and 15121 are prime, with p≡1 (mod 840), and that there are **no edges** at 15121.

## MUST fix

**M1 (scope; the §0 Label/Scope and §3 wording).** An exhaustive scan of the §1 rule over **all 511 hard primes below 2·10⁵** (p in the six square classes mod 840) found:
* **491 have no §1 edge at all.**
* 20 have edges (one to three each).
* The constant-e odd-closed-walk test succeeds at 8 of them. Every success is a single row with `L=b=B=1`, i.e. `h | p+1`, the classical one-row identity. No natural instance with r≥3, or even r>1, appears.

So "CONDITIONAL on Dickson: infinitely many misses" is correct but misleading by omission: misses are the norm. Every long chain is planted by §4. Proposed addition to §0 and the end of §3:

> EVIDENCE (Opus review scan, `data/z108/xreview/REVIEW_DONOR_OPUS_scan.py`): below 2·10⁵, 491/511 hard primes have no §1 edge; the 8 successes are all r=1 with L=1 (h | p+1). The §1 rule has essentially no natural supply; §§2,4 concern planted pools only.

## SHOULD / optional

* **S1.** The intro says "every edge can need a *different large* odd factor". This is not shown. The per-edge private factors (the b and q primes) are polynomial in log p, and the only large overspend is the *common* factor. Delete the sentence or qualify it.
* **S2.** In §2, "The residual contribution (2m)^j requires row 0 if j≠0" is muddled. Suggested replacement: "the exponent j on `p/V` — a row-0-only generator — equals s≠0".
* **S3.** In the §1 odd-walk remark, path edges traversed twice receive the **same** sign (r is odd), so they appear squared rather than cancelling. State that the list may repeat rows, i.e. generator powers, and that the labels are positive integers.
* **S4.** Update the §0 Label to say the example now has an independent replay (this review), and fill in `Review:`.
* **S5.** Triage: as METHOD-CX this refutes only the idea that "a bounded number of donors from a given pool always suffices for a joint payment". At most it merits one FRONTIER §6 line, merged with the z107 §§6–13 donor-product line. No STATUS change.

## Not covered

* I did not check the FRONTIER §4 screens beyond the note's F1–F4 table, which I find adequate.
* The scan implements the general interval criterion only through the constant-e graph. With at most 3 edges, all of the L=1 or b=1 type, this cannot change the conclusion.
* No external priority search; the construction is internal method machinery.

---

## Addendum R2 (2026-12-15): final `863c11716` DONOR.md

Scope: the whole diff `5b7c1cf67..863c11716` (`notes/z108/DONOR.md`, `scripts/z108_donor_screen.py`, `data/z108/donor/screen.txt`).

**Overall verdict: ACCEPT.** All first-pass corrections are applied correctly. All new claims check out. The only open items are minor wording and reference fixes (N1–N4 below).

### Pass-1 corrections: all VERIFIED
* **M1.** §0 Scope and the new §3 "Natural supply" paragraph carry the EVIDENCE: 491/511 hard primes have no edge, and the 8 hits all have L=b=B=1.
  * The added reduction is correct. With a single label at each `(m,h,B)` (asserted by the script, and consistent with my scan), every odd list has alternating product `∏Lᵢ^{σᵢ}=L`. The q-telescoping and the interval condition give `|ν_l(L)| ≤ ν_l(S)`, hence `L | S`, so a list of length one already works. The script tests `L | S` directly.
  * The screen's distribution `(0 groups: 491; 1 group, no hit: 12; hits: 8)` matches my independent scan.
* **S1.** Replaced by "distinct private primes of size polynomial in log p". Correct.
* **S2.** "(2m)^j, with j zero if row 0 is absent". Correct, since `p/V` is generated by row 0 only.
* **S3.** "allowing repeated rows (generator powers)" and "positive integer labels" are both added.
* **S4.** Label and Review lines are updated, and §3 cites my xcheck.

### New claims

| claim | verdict |
|---|---|
| §5 starter normalization: ratio `p/(cV)` ⇒ `c\|m`, `k\|2m+c`, which reduces to `k\|2m+1` | PROVED, checked. `gcd(k,V)=gcd(k,m)=1` because each divides p and is below p; `gcd(c,cV+p)=1`. |
| §5 cheap-seed recovery at 15121, h=71 | Checked numerically. Both rows are one-odd; `p+1≡−1` and `pU≡1` mod 71; the quotient `2/p` pays, giving output `(272178, 28986957, 3834)` with sum `4/p`. |
| §5 3361 static odd-price miss, and that all payments are cheap: `(99,5/p),(679,34/p),(1159,1/(10p))` | CERTIFIED, **now independently replayed** (below). The support logic was checked by hand: with `A,D\|K` the value is `d/K` with `d\|K²`, and `gcd(h,K)=1` gives `h\|d+K`. The no-p case is excluded by `A+D≤C+1<h`. |
| §6 scale theorem: `k≤Z₀`, `h≤H`, `m,b≤T` off an exceptional set of size `O(X e^{−cL^{.1}})` | PROVED rel. Mertens/Rankin and the elementary mean-divisor lemma; checked step by step (below). |
| §7 large edge must share a large prime | PROVED, checked. |

**§6 details I verified.**
* `k \| b−B` (via `k\|2m+1`) gives the k-switch.
* E and F follow from the two signs.
* F is nonzero in every case. For α=2, τ=−1, s=−1, vanishing forces `k=bR(B−b)`, which is even; contradiction.
* All three eliminated multiples are correct (`VF−(1−τ)BE`, `δE`, `εE`, with ε a unit because h is prime to V). Their oddness and nonvanishing hold.
* Since `|F| ≪ b+mB`, h > H forces one of m, b, B to be `≫√H`.

**Reverse seed.**
* `VF−BE=2bV²+(1−τ)BV+sB` is odd.
* For the R-variable, the resultant `2mN²−ND−sD²` is ≡ 2 mod 4.
* For the b-variable, `mBR·F−E = V(2m²B²R+1) − τmB²R + s`, the resultant is odd, and `gcd(h,D) \| 1+2mτs`.
* In the last case `F/B=2mBbR+J`. The degenerate case `J(J+1)=2m` is excluded by `B \| j+J ≪ H^{.35}` against `B ≫ H^{.75}`, using `h≡−1 mod B` and `h≥B`.

**Mean-divisor lemma.** The root bound `d·l^{j−⌈j/d⌉}` holds: the Lagrange denominators have valuation at most `d(⌈j/d⌉−1) ≤ j−1`. The content and grouping steps are standard.

**§7 details I verified.**
* `N_b<p` in all four cases, with V≥6 when α=2 and b≠B.
* `l>Y>H≥B,C,k`.
* The smooth count follows by Rankin with `σ=1−1/log Y`.
* In the m≥b case, `l\|b−b'`.
* In the b>m case:
  * the discards for `P²\|V` and for `l\|m` are valid;
  * `l≠P`, since otherwise `P\|m`;
  * `l∤u`;
  * P is fixed modulo l by multiples that do not depend on P.
* The savings `e^{−c'L^{.3}}` and `1/Y` beat the cost factor `Z₀H=e^{11L^{.1}}`, so the bound is dominated by `1/Z₀`.
* The planted §4 examples have all parameters `(log p)^{O(1)}`, so they lie inside the small box, consistent with the Decision paragraph.

### Replay
* `scripts/z108_donor_screen.py` reproduces `screen.txt` byte for byte (0.4 s).
* **Independent check:** `data/z108/xreview/REVIEW_DONOR_OPUS_R2_screen.py`. It enumerates all `a\|N²` with SymPy rather than the author's divisor-pair trick, factors with SymPy, and recomputes the bands, the cheap classification, K and the candidate values. Results:
  * 99 one-odd rows at 3361;
  * 920 noncheap bands with **0** candidate bands;
  * 949 bands in total, with exactly the three stated candidates and the same cheap generators;
  * the 679 entry is the quotient of the cheap generators `1/680` (+) and `1/67220` (−).

### Minor fixes (none blocks acceptance)
* **N1.** §6 cites "`REFINE.md` §2 (conditional on Hu)" with no path. That file exists only on the lane commit `2fdf63b92` (`notes/z108/REFINE.md`). Give the path and commit, or drop the sentence.
* **N2.** In §5, "the sign is `k\|p+cV`" is the integrality (split) condition, not a sign. The title "every starter" means every starter of the form `p/(cV)`, plus all generators in the 3361 screen; say so.
* **N3.** Notation clashes in §§6–7: `L=log X` against the labels L_b, `T=exp(L^{.5})` against `T=(A+D)/h`, H against the §4 prime H, and Z₀ against the anchor Z. Renaming them, e.g. to `𝓛, T₀, H₀`, would avoid misreading.
* **N4.** The §0 R2 line can now read "CERTIFIED … (Python; independently replayed by Opus with SymPy enumeration)", and Review can list §§5–7 as covered by this addendum.

Not covered: no external literature check for the mean-divisor lemma. It is a standard elementary result, and the sketch given suffices.

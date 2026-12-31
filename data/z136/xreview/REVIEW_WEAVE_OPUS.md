# Hostile cross-lab review — z136 WEAVE (Opus, Claude lab)

Target: `notes/z136/WEAVE.md` at `069f34234` (sha256 prefix `dde2dc7ab9d5e04c`), §§0–5. Diff `fe0055107..069f34234`
touches only this note (no scripts or data in the range). Later commits disregarded as instructed.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about clarity and wording. I found no mathematical error. No CLAIMED ES
proof; the note does not claim one. Triage METHOD-CX / BARRIER-SCOPED and STATUS delta none are both appropriate.
FRONTIER §6 candidate: one line, merged with the VEER/HELIX funded-cut line.

## 1. Coverage

Checked by hand, line by line:
* **§1.** Both triples sum to 4/p, including the X triple with p (`pU/V`). The budgets are pN on X and N on Y. The
  credit is `AU=N/V`. The (2) residues are `r/s≡−1` and `rs/M≡−1`. The edge-product exponents lie in {0,±1} with sum
  0, and the ratios are involutions.
* **§2, all three branches.**
  * `UV∤D`: a prime of exponent ≥2 exists, the repeat-q reserve `q²/w` is valid, and `B(M′)B(q)=UV/q|N`.
  * `h<r`: `h|gcd(M,r)` (from `rV|MD` and `V|gcd(rV,D)`). `B(M/h²)|M` via `|m−2y|≤m`. Also `r′V|D`, and
    `B(s′)|D` by coprime numerator and denominator.
  * `h=r`: `r²/M` pays, and the inequality `y+|2y−m|≤m+d` holds.

  The hypothesis interface with VEER §2 (`M|N`, `r_i|D`, `e r_n V|N ⇒ rV|N`) is correct.
* **§3.**
  * Tag combinatorics: switch exponents are ±1 on odd |A| and include ±2 on even |A|. `u_S^{|S|}=l_S^{60}` holds on
    both rows.
  * Algebra: `r_i≡−Tε_i`, `∏ε_i=−1`, `P≡−1`, `F_*` is a positive rational, and `M≢−1`.
  * Credit: on integral hits, V contains all even-index g. The rational V has only `g_n` among the g, and no switch
    contains n.
  * `S₀` gives n/4 runs. The three-index switch-count parity argument holds.
  * Rational size ordering: odd-i edges depend only on even-k consecutive-pair tags and even-i edges only on odd-k ones.
    `r_n>1` since `δ_{n−1}=+1` and all tags at n have τ=1.
* **§4.**
  * The CRT classes are reduced. N_X and N_Y are odd. Primitivity of C holds at L, at the other row's F (`f∤R²−1`) and
    at R. The steps H are integral (4 divides L/…). `Y/H=X₀/K`.
  * The square-sieve fractions are fine: Σ_{l>7}1/φ(l²)≈0.03.
  * Cofactor deletion: largest group ≥Y^{1/5}>H. The small-groups equality argument holds (exponent bound R^{.2} even
    better than R^{.32}). There are ≤4^{ω} roots of degree ≤4. The `+1` term is absorbed since the largest group is >H.
    The final `o(X₀/(K log X₀))` follows from R^{−.01}=(log X₀)^{−10}.
* **§5.**
  * Residue rationals: the 2-, 3-, c₀- and l_S-exponent equations follow. The fourth-class parity follows from the
    first. |e|=2 is excluded.
  * The payment classification is right: e=0, no equal signs across parity (pair tag), zero-padding four-set, and the
    odd-class parity.
  * The root classification at e=0 and e=−1 is right. The families of size ≥2 are exactly J=M^{±1}. The plus and
    ratio-product exclusions hold.
  * S face: also confirmed via `da+e′b=kR≥R` against both terms being O(√R).
  * Integral lifts: the X and Y formulas for k, `0<k<p`, `R|1+dy²` on Y, gcd d′=d, and debt y. The TOLL §4
    interface needs `(y,Gv)=1` (M prime ≠ y-primes, y-primes >R), y odd squarefree, `ν_l(d)=1`, `(R,dy)=1`, and the
    `p^{o(1)}` sizes. All hold.

Replays (scratch `/tmp/weave_rev.uWbH`, uv, ulimit ≤3 GB, each under 1 min, one process):
* **(a) Exponent-level §5 classification, n=8**, hit and miss, three different odd-size class partitions. This is a
  full enumeration of e∈[−2,2], d∈[−2,2]^8 with f determined, under the 3/l_S equations and the sign parities. Result:
  the class-4 parity is always implied. The payments are exactly {P,P⁻¹} on a hit and none on a miss. The families with
  ≥2 roots are exactly J=M and J=1/M, each of size n=8.
* **(b) Rational-version ordering** with greedy "sufficiently large" log sizes, n=8,12,16, hit and miss: strictly
  decreasing, `r_n>1`, and `g_n>∏g_i`.
* **(c) Modular identities** for n=8 at R=1000003·1000033·1000037: `r_i²≡−M`, `r_i≡−Tε_i`, `P≡−1`, `M≢−1`.

**Not checked:**
* no re-proof of TOLL §4 (taken from its reviewed interface, REVIEW_TOLL_OPUS) or HELIX;
* no fresh audit of VEER §6 beyond the face/budget definitions;
* no exhaustive replay for n≥12 (the hand proof is n-uniform);
* no check of the explicit SW/Linnik error bookkeeping beyond hand level;
* no actual prime instance of the full construction (infeasible: p≈exp(R^{.001}));
* no priority check (none is claimed).

## 2. Challenges examined (all survive)

1. **Could another orientation credit the last debt on X?** The X triple is symmetric in U,V. But `r_n` contains both
   `g_1` (in U) and `g_2` (in V), so neither N/V nor N/U covers `r_n`. The claim holds, but the note states only the
   N/V orientation (fix F2).
2. **Do roots from singleton families, p-letter words or words on C escape the classification?** No. The deletion
   covers every digit-in-[−2,2] word on Z, including p. Constancy on C plus the 2- and c₀-exponents force h=0 and a
   p-digit of 0.
3. **Does the S-face line "a is O(√R) as well, impossible" have a gap?** Literally, O(√R)·O(√R) does not contradict
   ab≍R/h. The real contradiction is `kR=da+e′b` with both terms O(√R). The conclusion is right but the sentence
   needs fixing (F4).
4. **Is the §2 repeat branch vacuous?** It is valid, but it shows that the (2) target with repeats is met by **any**
   payment with a squared prime. The genuine compression is the `UV|D` branch, and the h=r branch changes the payment.
   This is not wrong, because §0 says "possibly a repeat", but it should be stated (F3).
5. **Consistency with VEER.** No funded cut exists (`r_1r_2∤D`). `W_n∤D` because of the q_{S₀} runs. So VEER §2's
   "s funded cuts suffice" and §6 list exclusion are not contradicted. The rational version sits outside §2
   (non-integral roots). The construction is consistent with all earlier theorems.
6. **Three-root tables.** Each switch has ≥1 free membership bit among {1,2,3,4} at any three indices, so the counts are
   equal for odd and even A. All other tags and the g's are index-determined. M lies outside the path roots.

## 3. Required fixes (wording only)

* **F1 (§0, F1 screen).** "excluding the reserve" reads as an exemption. Say instead: all budget primes have Jacobi
  sign +1, while (1) forces `(M/R)=−1` for the reserve M; hence no instance exists at an odd square.
* **F2 (§1 and §3 integral bullet).** State that on X both orientations (credits N/V and N/U) fail to cover `r_n`,
  since `g_1|U`, `g_2|V` and `g_1g_2|r_n`.
* **F3 (§2).**
  * Spell out "(2) works on N" as: there are a reserve M′ with `B(M′)|N` (in fact `|M` or `UV/q²`) and roots r′,s′
    satisfying (1) on N whose (2) value pays.
  * Note that the repeat branch applies to any payment with a squared prime, and that the h=r branch changes the
    payment.
  * "In particular this works for squarefree N" should say "under (3)". There `UV|D` and `(r,V)=1` are automatic, so
    h=1.
* **F4 (§5, S face).** Replace "forces a to be O_n(√R) as well, impossible" with the explicit contradiction
  `R≤kR=da+e′b=O_n(√R)`.
* **F5 (§3 opening).** "Unbounded squarefree R with ω(R)=3" should name the shape actually used: R≡3 (8), R≡1 at the
  odd primes of L, and three primes >L.
* **F6 (§4, form).** Rename the scale Y (for example Y₁) rather than relying on the disclaimer.
* **F7 (§0 Review).** Update to cite this review.

**Label.** PROVED (elementary §§1–2; relative to CRT, Bertrand, Linnik, Siegel–Walfisz (ineffective) and the elementary
TOLL §4 lock for §§3–5) is justified. "No effectivity" is correctly stated.

**Scope.** Correctly limited: constructed primes, one label, one face, one reserve per path; a method barrier, not ES.

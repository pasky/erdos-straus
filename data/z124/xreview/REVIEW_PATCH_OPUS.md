# Review: z124 PATCH at `6cd2458b2` (Opus, cross-lab hostile)

Reviewed: `notes/z124/PATCH.md` and `scripts/z124_patch.py` as of `6cd2458b2`. `git diff 903e8d724..6cd2458b2` touches only these two files; no data directory. Imported engines `scripts/z123_seam.py` and `scripts/z123_verify.py` are unchanged in that range.

Focus: §§0–3 line by line. §§4–5 read for consistency, with selected hand checks and replays. Another reviewer covers §§4–5 in full.

**Verdict: ACCEPT-WITH-FIXES.** No proof of ES is claimed and none is implied. I found no mathematical error in §§1–3, and the bound (1) holds as stated. The fixes needed are about quantifier wording, the p≡1 (8) hypothesis, one undefined term, and §0's framing of the 7681 example (R1–R4). Triage BARRIER-SCOPED / METHOD-CX is correct, and STATUS delta `none` is correct.

## 1. What I checked, and how

### §1–§2: from two runs to one row (hand-checked)
* **Split identity.** `Qᵀ M₀ Q = D₀ F` holds. So `M₀` is symmetric iff `D₀F` is, and `M₀` is a HALF (1) split with `rev Y′=Q`. Its reduction is therefore the midpoint by HALF §1, for any split, feasible or not.
* **`M₀′ = (W S^(−Δj) W⁻¹)ᵀ M₀ R^Δi`.** Derived it by hand. `R^Δi` fixes `v=e_R` and `G=W S^(−Δj) W⁻¹` fixes `u=W e_S`. Here `A` fixes `(0,1)ᵀ` and `B` fixes `(1,0)ᵀ`.
* **The shear entries.** In the basis `T=[u,v]` I recomputed all four entries of `(GT)ᵀM₀(R^Δi T)`. The top-left is `a±2mΔi z`, the top-right stays `z`, and the bottom-right is `c±2mΔj z`. Symmetry is then exactly the condition on the bottom-left, and the determinant gives `ac=a′c′=m²p+z²`, which is (2).
  * A single-run change forces `Δi·c=0`, so it is impossible.
  * The diagonals are odd because `M₀≡I (mod 2)`.
  * Remark, not an error: when `R=S` (one letter in both changed runs, so W has odd length), `m` is even and `z` is **odd**. The §3 argument never uses the parity of z, so this is fine. The "parity" tie remark in §4 concerns only m=1.
* **The index is a continuant.** Checked against the stated recursion on 300 random alternating W, including W empty (m=1) and W a single run (m=2w). Exact agreement (`/tmp` replay, below).
* **The lemma `gcd(x,y,2mz) | m`.** Re-derived every case:
  * `t=0`: then `ℓ|z`, so `ℓ²|m²p`. Impossible.
  * `ℓ=p`: `ord_p z² = 2t+1`. Impossible.
  * `ℓ≠p`, `t>0`: in the basis `(u,w)`, `b` is a unit and `ord_ℓ c = t`.
  * The step to `2z | s−ηr₀` needs the coprimality of `2mz/g′` and `g/g′`, where `g′=gcd(g,2mz)`. That holds prime by prime, and gives the slightly stronger `2z·(m/g′) | s−ηr₀`.
  * Numerically I checked the stronger statement `gcd(a,c,2mz) | m` on 8,449 random index-m sublattices of random level-two-conjugated determinant-p forms (p ∈ {193, 1009, 2017, 3361, 7681, 21841}). No exception.
* **`k≥1`.** After sorting `|a|≤|a′|` and making `z>0`, `k≤0` would force `a′=a`, so `Δi=0`. Correct.
* **The m=1 specialisations.** HALF (3) is the same-sign row and HALF (5) the opposite-sign row (`a′+U=2zkx`). Checked.

### §3: counting (hand-checked, with numerical spot checks)
* **The reflection `z→2kDR−z` preserves both classes.** Re-derived `DRs′=N+z′²` with `s′=2kz′+ηR`, and the two elementary basis moves. When `z′<0`, η=+1 is forced, and swapping `R,s′` exchanges the two forms. The procedure terminates because z strictly decreases in absolute value while `z>kDR`.
* **The bounds at (4).**
  * For η=+1, `N ≥ 2DkRz−z² ≥ DkRz`.
  * For η=−1, `k=D=1` gives `N=−(z−R)²≤0`, so `k²D≥3`. Convexity on `[1/k,kD]` then gives `N/(DkRz)≥2/3`.
  * Spot-checked on about 198,000 random admissible tuples: no violation of `DkRz≤2N` or `z²≤2N`.
* **The four data each determine N^{o(1)} completions.**
  * `z`: from `N+z²=DRs`.
  * `D,R`: from `z(2DkR−z)=N−ηDR²`, which is nonzero.
  * `k,R`: from `s | 4k²N+R²`.
  * `D,k`: from `B²−D(k²D+η)R²=−N`. The radicand is a nonsquare (it lies strictly between `(kD±1)²` and `(kD)²`, which for η=−1 uses `D(2k−1)>1`). The element is ≥1 since `B≥0` at (4) and polynomially bounded since `kDR≤2N`. There are `O(log N)` unit choices because a totally positive norm-one unit >1 has trace ≥3.
* **Exponent bookkeeping.** `min(z,DR,kR,Dk)^5 ≤ (DkRz)² ≤ 4N²` gives `O(N^{2/5})` (z is counted twice, hence 2/5 and not 1/2). Then `Σ_{m≤L} σ₁(m)(m²p)^{2/5+ε} ≪ p^{2/5+ε}L^{14/5+ε}`. Correct.
* **Overlattices and centers.** There are σ₁(m) overlattices. Each lattice gives boundedly many centers, by the FREEFORM §12 argument (orthogonal mod 2 means identity or swap) plus orientation, sign and the improper reflection used in the reflection step. Correct, as an upper bound.
* **Extra marks.**
  * `L_M=1` is an m=1 deletion to the identity: `A^u B^0 A^(−u)=I`.
  * EXIT §5: `a²≤p` uses `|z|<U≤K`; then `(b+1)V=p+a²+V≤3p`, `a²|p+V`, and the divisor bounds give `O(p^{1/3+ε})`.
  * The mate on sorted magnitudes is an involution (checked algebraically, with `U′K′=p+z′²`, reduced when `|z|<U`). Closure therefore costs at most a factor of about 8.
* **Corollary exponents.** `14/5·1/28=1/10`, so the marked count is `≤p^{1/2−14δ/5+O(ε)} = o(h(−4p))` by Siegel (ineffective, as stated). The second clause, `3≤L_M≤p^ε` for all but o(1) centers, is FREEFORM §12, which rests on Duke. It carries over to mates because the mate is a bounded-to-one map of negative centers into negative centers (see R2). `L_M≥3` follows because `L_M=1` centers are marked and the marked set is closed under mates.

**An independent numerical test of the §3 reduction at m=1.** For p ∈ {193, 3361, 7681} I enumerated **all** raw rows directly from (2): every signed pair of factorizations of `p+z²` with both signed diagonals congruent mod 2z. I did this for **every even z < 3p**, not only the reduced range, and reduced both forms. The resulting sets of sorted triples equal `row_support(p)` exactly, of sizes 2, 8 and 10. This checks the claim that enumerating only (4) with `z≤√(2p)` loses nothing. Of the negative sorted triples, (55,48,103) at 3361 and the 7681 pair (67,52,155), (59,44,163) are indeed outside the m=1 support. Two more at 7681, (107,68,115) and (83,72,155), are also outside; the note does not use them.

### §4: replays and independent cross-checks
* The script replays at the pin: `PATCH: OK`, 505 folds, unique shortest half. It ran in about 3 s under `ulimit -v 950000`.
* **II₁ fails at 193, 3361 and 7681.** I checked this independently of `ii_control`, directly from `pF₁₂=F₂₁` for `A^uB^vA^w`, i.e. `v(4uw−p)=u+w`, with a complete search. No solutions. So `r_sym=3` holds at each.
* **No one- or two-run signed change on F=(488,2,2,1,3,4,4).** The script's bilinear method is complete: entries are affine in each exponent, and `(Ax+C)(Ay+B)=BC`. I also ran a brute force over all 21 pairs with `|Δ|≤120`, using my own matrix code: no symmetric change.
* **The turn labels of `rev F` are the reversed labels of F.** Checked directly, and `private_i` fails on `rev F` as well. This confirms the script's "either tape" shortcut.
* **Spot checks by hand.**
  * The 193 cut `[−7,10;50,−99]` sends `−1,0,1,∞` into `(−1,0)`.
  * The 7681 swapped cut sends `±1` to `+0.0047` and `−0.0076`, which straddle 0.
  * The §5 examples: (7681,4,480,37,74,1) gives `591·26=15366` and `74·26=4·481`; (3361,1,840,290,29,1) and (193,2,24,2,4,2) satisfy (6).

### §5 (proof read and checked for consistency)
I hand-checked the derivation of (6) and its converse:
* multiplying by t and cancelling l is legitimate because `gcd(4ut−1,ut)=1`;
* `n≥utj` gives the √H/u box;
* `j↔t` symmetry gives the second box;
* the converse coprimality uses `4u(n+j)=p+q` with `q<p`.

The union over `u|g` equals `Div(gm)∪Div(gW)`, and the pigeonhole remark is valid because all residues involved are units mod `4m−1`. I did not compare §5 against EISEN (7) beyond the conditions as quoted.

## 2. Challenges and debate

1. **"Any" versus "some" (a quantifier).** §0 says centers that "admit **any** two-run … change", and §1 says centers that "admit such a change … on **any** symmetric return with midpoint M". The proof, and the corollary's use of it, need **some** symmetric return (an existential). "On any" can be read as "on every", which would make the theorem nearly empty. → R1.
2. **What the index cap actually excludes.** `m≤p^{1/28−δ}` forces every run of W to have length below `p^{1/28}/2`, since m is at least twice each W digit. At a minimum of cost `≤p^ε`, run lengths are typically polynomial in p. So in practice the corollary is a statement about adjacent changes and bridges over very short runs. It does not touch the generic nonadjacent two-run change. The phrase "intervening continuant ≤L" is accurate, but the Scope line should say this plainly so that "uniform sparse count" is not read as excluding two-run surgery broadly. → R5, recommended.
3. **7681 is representative-specific.** The center (155,52,67) resists every listed move. But its diagonal swap (67,52,155) is a distinct center, also of cost 3 and so also a global symmetric minimum. It has an open cut whose literal tilt 31 pays II, and its reverse-tape exterior turn pays II as well. §4 discloses this and Scope says "does not rule out choosing another center". §0's headline, "resists even … redistributed ORBIT", and the §4 title "really stop" leave out that the twin cell fails immediately. A method that may choose which minimizing center to work from is not refuted by 7681. → R3.
4. **Mates need p≡1 (8).** §0 restricts to p≡1 (8), but §1 never restates it, and the corollary says "each growing **such** prime" with no antecedent in §1. The count (1) itself holds at any prime. Only the mate closure and the claim "mates are negative centers with `L_M` defined" use SEAM §2's normalization, which holds only at p≡1 (8). I verified: if `U,K≡3 (4)`, then `(U+K)/2−|z|≡3 (4)` exactly when p≡1 (8). At p≡5 (8) the mate would be a positive cell. → R2.
5. **"Hadamard mates"** in §0 is undefined anywhere in the repository. The body says "dyadic mates (SEAM §2)". → R2.
6. **"None has r=3".** That is true, but the substantive fact is r=1, shown by the exhibited II witnesses. Saying so is sharper and easier to falsify. → R4.
7. **The labels hold up.** (1) is PROVED relative to HALF §1 (midpoint identification), the FREEFORM §12 bounded-multiplicity argument, divisor bounds and prime-ideal factorization. The density statement additionally rests on FREEFORM §12 including Duke, and on Siegel, and the note says so. The §4 EVIDENCE label is right: uniqueness comes from the single VERIFY engine. My replays add independent coverage only for the II₁ misses, the row supports and the signed changes.
8. **Falsifier screens.** F1 holds: −p must be a square mod an odd `U≡3 (4)`, which fails at odd squares coprime to U. F3 and F4 hold. I did not check F2's multiplier remarks (193 multiplier 5, 7681 even multiplier).

## 3. Required fixes
* **R1 (§0 Result, §1 Theorem): fix the existential quantifier.** Replace "admit any two-run symmetric change" with "admit at least one …", and "on any symmetric return with midpoint M" with "on some symmetric return with midpoint M".
* **R2 (§0, §1): fix the hypothesis and the undefined term.**
  * Replace "free Hadamard mates" with "free dyadic mates (SEAM §2)".
  * In §1, state that (1) holds at any prime, but that the mate closure and the corollary assume p≡1 (8), because SEAM §2 (5) normalization keeps mates negative.
  * Replace "each growing such prime" with "each growing prime p≡1 (8)".
* **R3 (§0 Result, §4 title): qualify the 7681 example.** Add one clause to §0, e.g. "…its diagonal-swap twin (67,52,155), also of cost three, pays II at once by a literal ORBIT tilt." Retitle §4 or qualify it ("at one prescribed minimizing center").
* **R4 (§4 first paragraph).** Replace "None has r=3" with "each has r=1": II witnesses at 193 (`(25,1,10),(2,5,5)`), 3361 (SEAM §4), and 7681 (`(4,37,26),(481,2,74)` and `(31,9,1922),(62,279,1)`).

## 4. Recommended (not blocking)
* **R5 (Scope).** Add: "Since m ≥ 2·(each run of W), the cap `m≤p^{1/28−δ}` effectively restricts to adjacent changes or bridges over runs shorter than `p^{1/28}`; nonadjacent changes across a long run are not addressed."
* **R6 (§2 divisibility, case t=0).** Write "then ℓ|z, so ℓ²|ac−z²=m²p", rather than leaving `ℓ|z` implicit.
* **R7 (§2).** Note that z is odd when R=S, and that §3 does not use the parity of z. This prevents a reader from importing the m=1 parity argument (§4) into the general count.

## 5. Coverage pin, and what I did not check
* **Checked:** the §§1–3 algebra and every inequality by hand; the lemma and the continuant numerically; the m=1 class reduction against raw rows for all z<3p at three primes; the corollary exponents; the mate normalization at p≡1 (8); the §4 script replay; independent II₁ searches; brute-force signed changes up to |Δ|≤120; turn labels on `rev F`; the §5 proof and the example arithmetic.
* **Not checked:**
  * an audit of the VERIFY §4 graph engine (replayed only), so "unique shortest half" rests on that single engine;
  * whether the script's squared-gcd fold test is exactly ORBIT §1, including the `gcd()=0` convention for empty run sets, which is conservative here;
  * the SWITCH §2 private-I test semantics;
  * the 3361 SEAM §4 II witness (not replayed);
  * the F2 multiplier claims;
  * FREEFORM §12, Duke, Siegel and the EISEN (7) characterization, all taken as cited;
  * a numerical test of the §3 class reduction for m>1, where only the lemma and the inequalities were tested;
  * no Lean.
* **Replay scripts** (scratch, not committed): `/tmp/rv/chk.py` and `/tmp/rv/chk4.py`. Each ran in a single process under `ulimit -v 950000`; the chk.py raw-row sweep took about 2 minutes and chk4.py under 60 s.

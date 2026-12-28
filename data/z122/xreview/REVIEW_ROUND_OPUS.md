# REVIEW_ROUND_OPUS — independent hostile review of z122 `notes/z122/ROUND.md`

Reviewer: Claude Opus (cross-lab, the author is the Astra lane). Review only. The work, the master files and other agents were not touched.

**Commits reviewed.** The base review is of `7815b8e15` (§§0–5 plus the Assessment). The **Supplement S** covers the delta `7815b8e15..e1413de71`: the §0 rewrite, the new §6, the new §7 / Theorem C, and the Assessment moved to §8. The final verdict applies to **`e1413de71`**. Both lane commits change only `notes/z122/ROUND.md`. There are no lane scripts or data, so there was no author engine to replay.

## Verdict on `e1413de71`: **ACCEPT-WITH-FIXES**

I found no mathematical error in any main deduction I checked: Theorem A rows 1–3, the §3/§4 decoders and key bounds, Theorem B, the §6 transfer and pool count, and Theorem C with its removal step. One proof paragraph (the van der Corput step in §2) invokes the wrong tool in its first sentence. The inductive argument that follows it is correct, so this is a wording fix. The main form problem is the §0 headline. The "recoverable from ≥ p^{θ} distinct last errors" statements are true, but the decoders never use W beyond reading a planted key, so the counts carry no information about whether solutions exist. The note partly concedes this. §0 should say so outright.

There is no CLAIMED proof of ES and no major flaw, and nothing in the note asserts ES. **Triage agreed:** BARRIER-SCOPED for §§5–6 (one FRONTIER §6 line, merged with the PIVOT/REM reset line), METHOD-CX for §7, NULL/WAVES-only for Theorem A and §§3–4. STATUS delta: none (agreed).

## 1. What was checked (line by line)

### 1.1 Theorem A (§§1–2)
* **Schedule modifications.** The `b_i` are taken up to `H^{1.2}`. The check `δ_i ≤ H^{1.2·4^{i+2}} ≤ H^{E_i/5}` reduces to `19.2·4^i ≤ 20·20^i` (replayed numerically for i<40). Avoiding the O(H) prime factors of MB is harmless for `b_i`, `v_i` and `h_i` (count `≫H^{9.88}`). ✓
* **Independence of the new congruences.** For even i, `q_i` is affine in `q_0`, and `u_J = q_{J−1}/(v_{J−1}δ_{J−1})` is affine in `u_0`. The slopes are products of schedule primes and powers of 4, hence units mod MB. Together with the PIVOT moduli, CRT gives the steps `D_1 = MB p^{o(1)}` and `D_2 = B p^{o(1)}`. ✓
* **Residues and scaling.** `q_J≡1, u_J≡pT+R (B)` gives `W≡R (B)`. Scaling by `λ_J` preserves the product `q_J u_J`, so it preserves W and every `M_i | q_i`. ✓
* **Slope bound** `A ≫ H^{.8E_{J−1}}`. The denominator exponent `(1.2·20/399)E_{J−1} ≈ 0.060 E_{J−1}` checks out, and `A ≫ 40T` follows, so the step `4Tm` fits in the image of `[1.4√p,1.6√p]`. ✓
* **Shear (rows 2/3).** `F≡−1 (4T)` and `q_J≡−1 (4T)` give `4T | F−q_J`, with `ℓ₀ ≤ A p^θ/(4T)`. After scaling, `λ_J F` is divisible by m. ✓
  * Hostile remark: this step is close to trivial. For any odd m, some `ℓ < m` already gives `m | q_*+4Tℓ`. The rows only make `ℓ ≤ p^{θ+o(1)}` smaller than m. The note's own scope ("auxiliary integer") is accurate.
* **Rounding.** I recomputed `F₀^{(k)}`: `F₀ = α + (pt₀+αγ+β)/(x−γ)`, so `|F₀^{(k)}| ≍_k p/x^{k+1}` with constant sign. This confirms (4). The exponents `1/2−k(1/2−α₀)` and `1/2−k(1/2−θ)` are correct, and the row values are right:
  * row 1, `k>1/ε`: first exponent `<−1/2`, second `=1/2`;
  * row 2, k=2: `−1/2` and `2ε`;
  * row 3, k=4: `−1/6` and `1/10`.
* **Erdős–Turán with frequencies to `p^{2κ}`.** Discrepancy `≪p^{−2κ}+p^{−c}log p`, against a window of size `p^{−o(1)}/B ≥ p^{−κ−o(1)}`. ✓
* **Distinctness.** From W one gets `q_J u_J = pT+W`. The divisor bound and the injective affine maps then give `p^{o(1)}` seeds per W. ✓
* **Chain checks.** `2Z = 2√p H^{−40E_{J−1}} ≤ √p H^{−10E_{J−1}}`, the backward recursion keeps every `w_i>0`, odd and `∼q_i/(4v_i)`, and `p>16max(w,r)²` holds at J. ✓

**Issue (fix F2).** The sentence "The fixed-order van der Corput derivative test then gives normalized sums ≪p^{−c}" is false as stated if it means the standard k-th derivative test (Titchmarsh Thm 5.13 / Graham–Kolesnik Thm 2.8) at a *fixed* `k>1/ε` across all of row 1.
* Normalized, the second term of that test is `N^{−2/K}λ^{−1/(2K−2)}` with `K=2^{k−1}`. Writing `λ=T_0N^{−k}`, it is nontrivial only if `T_0 ≳ N^{k−4+4/K}`.
* Row 1 with M=1 has `T_0 = λN^k = p^{1/2} = N`. So for any `k≥5` the cited test gives only the trivial bound.
* The **second** half of the paragraph ("the qualitative form … follows by differencing down to second derivatives", with `R=min(N,p^{−η/3}/λ)`) is a correct and sufficient proof. I checked the margins:
  * the shifts with `r ≥ p^{−η/4}R` keep `rλ ≤ p^{−η/3}`;
  * they also keep `rλ(N/2)^{k−1} ≥ p^{5η/12}` (for k≥2);
  * the final second-derivative test gives `λ₂^{1/2}+(λ₂N²)^{−1/2}`, which is power-small.
* So the result stands. Either drop "Equivalently" and make the iterated-differencing argument the proof, or choose k adaptively, `1/(1−2α₀) < k < 1/(1−2α₀)+3`, so that the standard test applies. Row 3 (k=4) is fine with the standard test as stated: the normalized bound is `≪ p^{−1/84} + p^{−1/210}`.

### 1.2 §3: the static exit and all Type II
* **Shear identity.** `F′u_J = pT+W′` (5). ✓
* **Static exit (6).** `4Tz≡W′ (m) ⇔ 4z≡−p (m)`. The split `z=sw` exists by valuations, `4vw−m=1`, and `m | pt+w` follows from `4s(pt+w) ≡ p(m+1)−p ≡ 0` with `(4s,m)=1`. This matches REM §1 (1) at `R=1`. ✓
* **ET Type II.**
  * `ef = p+4Da² ≤ 2p+e` (symbolic replay);
  * `min(e,f) ≤ 2√p` (exhaustive replay, §2 below);
  * `e≡3 (4)` and f is odd, so both keys can be planted as odd numbers;
  * the X_e exit at e and the static exit at f with `z=Da²`, `s=Da`, `w=a` both recover the solution. ✓
* **"Why this can miss".** Correct and important: at fixed m the static test does not depend on the chain at all.

### 1.3 §4: keys
* **Type II two-letter splits.** `p+4Da²=ef`, `pc+a=bf` and `4Dc²p+1=f(4Dbc−1)` hold symbolically. The key bound `≤p^{2/5}` uses `f≤2p^{3/5}+1` and `min(Da,ac,Dc) ≤ (Dac)^{2/3}`. ✓
* **Type I.**
  * `Dac ≤ 3p/4` is the smallest denominator and `f=4Dac−p>0`;
  * `ef=4Da²+1`, `f | ap+c`, `f | p²+4Dc²` (symbolic);
  * the two smallest letters are `≤p^{1/3}` and `≤√p`;
  * row 3 gives `p^{2/5−1/3}=p^{1/15}`. ✓

**Form/substance (fix F1).** Every §4 decoder is a divisor test on an integer built from p and the key alone: `p+4Da²`, `(p+e)/4`, `4Da²+1`, …. W enters only to name `q_*` (and `F′`) through `pT+W=q_*u_J`, from which the planted key is read.
* So "recoverable from ≥p^{1/10} distinct W" means exactly this: Theorem A plants an arbitrary odd number `≤p^{1/2−ε}` on that many chains, and every Type II solution has a key `≤p^{2/5}`.
* The count of W is the same whether or not a solution exists. Its only content is that planting works. The note says this at the end of §4 ("not a mass argument"), but §0 and §3 ("supplies … distinct errors leading to that solution") read as a robustness statement.

**Priority (fix F3).** The key bound `≤p^{2/5}` and its decoders are the Elsholtz–Tao proof of `f_II(p) ≪ p^{2/5+o(1)}`. The Type I letter bounds are the input of their `f_I ≪ p^{3/5+o(1)}` argument. The note half-concedes this for the two-coordinate decoders ("the two-coordinate counting observation of PIVOT §4", `Z57_BFII`) but should cite ET for the bounds. Theorem C's removal step uses the same bound.

### 1.4 §5: Theorem B (fully checked; the strongest new claim at `7815b8e15`)
* **Remainder identities.** `U≡−Kp (m)` holds at both labels (`Q(q/v)=4tp+w′`, symbolic). `C_m=abD`, `z=a²D` is the correct reduction.
* **Identities (7).** Checked symbolically.
* **Sign of k.** `k≥0` from `U<m`, and `k≠0` by parity.
* **Case n<0.** `K+4bDn≥1` (it cannot be ≤0, else `U≤K` or the right side is negative), so `4bD<K` and `U ≥ m/(4b²D) > m/K² > m/Y`. ✓
* **Case n=0.** This forces `b=K` and `U=a`. At Q this is impossible because `C_Q=uv` is odd while `K=4t`. At q, `v=C_q/w` divides `C_q`, which is coprime to q, so `v=1`, contradicting `v>1`. ✓
* **Case n>0.** `n<b/Y` and `Ka>b`. The count `O(MK/Y)` tuples × `O(X/M)` inputs, summed over `O(H³)` boxes and dyadic K, gives `O(XH⁴/Y)`. ✓
* **Type II part.** (8) is correct, and the nonzero difference follows by parity.
  * The block-packing inequality `τ(n) ≤ 4Σ_{d|n,d≤n^{1/3}}τ(d)^5` is correct (six greedy blocks would contain three disjoint adjacent pairs each exceeding `n^{1/3}`).
  * `τ(d)^5 ≤ τ_{32}(d)` holds.
  * `d ≤ X^{.374} < M/Y`.
  * The total `O(XH^{36}/Y)` is right.
* **Application to the chains.** For every `i<J`:
  * `w_i/q_i ≤ 1/(4H^{100}) < 1/Y`;
  * `w_{i+1}/Q_i ≤ H^{−10.75E_i}`;
  * u, v odd, `v | q` after scaling;
  * `t_i ≤ H`. ✓
* **Scope.** The exceptional set is `O(X/H^{20})` *integers*, which is a proportion `≪(log X)^{−19}` of hard primes; stating that would help (recommended). The test is **Type II only** at `X_m` (divisors of `X_m`, not of `pX_m`) and applies only at preterminal sites. The note says both ("not absence of Type I at X or Y"). ✓

## 2. Independent replay (Opus engine, written from scratch)
Script `/tmp/z122_round_replay.py` (sha256 `3444d34c…4a34`), kept outside the repo per the brief. It needs sympy:

    ulimit -v 2000000; timeout 1700 uv run --offline --no-project --with sympy python -B z122_round_replay.py 6000

It ran in 33 s, under 200 MB, in one process, and ended with `ALL OK`:
* **(a) Symbolic identities:**
  * Type II: `ef=p+4Da²`, `pc+a=bf`, `4Dc²p+1=f(4Dbc−1)`;
  * Type I: `ef=4Da²+1`, the c- and `4Dc²`-multiples;
  * the (7) pair;
  * `Q(q/v)=4tp+w′`.
* **(b) Every ES solution of 4/p for all 383 primes `p≡1 (4)` below 6000:** 6051 Type II and 13274 Type I triples (direct divisor enumeration over x). Recovery of the ET letters checks:
  * Type II: `min(e,f)≤2√p` (e-branch 5131, f-branch 920), the static test at f, a key `≤p^{2/5}` in every case, and that **every** key decoder (e and the three pairs) outputs the original solution;
  * Type I: `Dac` is the minimum and `≤3p/4`, `ef=4Da²+1`, the two smallest letters are `≤p^{1/3}` and `≤√p`, and each of the three pair decoders outputs the original solution.
* **(c) Theorem B lemma, exhaustive.** All `m≡3 (4)` below 6000, `K∈{1,…,32}`, every `z|C_m²` with U odd and `U>K`: 44031 cases (n<0: 1736, n=0: 7787, n>0: 34508). Every branch conclusion holds: `k≥1`; for n<0, `4bD<K` and `U>m/K²`; for n=0, `b=K` and `U=a`; for n>0, `U≥4aDn` and `Ka>b`. **Not checked: the at-q contradiction using v>1** (it was verified by hand).
* **(d) Inequalities.** The τ block inequality holds for all n ≤ 3·10⁵ (equality occurs, e.g. at n = product of two primes above `n^{1/3}`). `(e+1)^5 ≤ C(e+31,31)` holds for e<200.
* **(e) Theorem C congruence algebra.** 400 random instances with p≡1 (840) near 10⁶, d<200, l∈{1,2}, `h_J≡1 (4T)`, CRT q per (11), both λ: `4z≡−p (d)`, and every `m_i ≡ 3 (4)`, `d | m_i` and `z | C_{m_i}`. A first draft that took `h_J≢1 (4)` failed as expected, which confirms that the requirement `h_J≡1 (L)` from PIVOT is used.
* **(f) Exponent bookkeeping:** row 3's `−1/6` and `1/10`, the `0.0602` denominator exponent, and §6's margin `(log 4)/4−1/10 = 0.2466 > 1/10`.

**Not replayable.** The asymptotic constructions themselves (Theorem A, §6, Theorem C at their real parameters) cannot be run: `H^{E_i}` ≪ `p^{o(1)}` needs astronomically large p, and the note claims no finite instance.

## 3. Supplement S: delta `7815b8e15..e1413de71`

### S1. §0 edits
The Result now says "No payment is forced", which is an improvement. The §0 Label adds the conditional input for §7's last paragraph and labels §6 "also PNT (Chebyshev)", which is correct (`Σ1/v` over a prime band). Theorem A's sign wording is now "χ_p(q_i)=−1 at each site", also correct. F1 still applies to the unchanged "recoverable" sentences.

### S2. §6: transfer (9) and application
* **Transfer (9).** Checked.
  * Per `(N,m,z)`, the condition fixes W mod m, so `W≤Rm` gives O(R) values, and `p=(N−W)/T`.
  * `τ(C_m²) ≤ τ(m+1)²`.
  * `F(N)² ≤ τ(N)Σ_{m|N}τ(m+1)^4` by Cauchy.
  * `Σ_{mn≤Y₀}τ(m)τ(n)τ(m+1)^4 ≪ Y₀ log^{O(1)}`, using Cauchy and the standard moments `Στ²`, `Στ⁸`.
  * A second Cauchy gives (9).
* **Pool size.**
  * The backward-by-twos lift `q_{i+2}=4V_{i+1}(q_i/V_i)−δ_{i+1}` is correct. `4V_{i+1}` is a unit at the even modulus by the even/odd coprimality, so there is one progression on q₀ and one on u₀.
  * `N ≤ 4^j q₀u₀`, because `q_{i+1}u_{i+1} = 4q_iu_i−q_i/v_i`.
  * δ lies in one odd class mod `4t_{i+1}`, determined by the prefix once the residues mod `4t_j` are fixed.
  * `Σ1/V ≪ 1/(E_i log H) + 1/(4t_{i+1}) ≪ 4^{−i}`.
  * So `|S| ≤ XH^{O(1)}exp(−(log4)j(j−1)/2+O(j))`.
  * Since `j≍log H`, the term `j²` beats `H^{O(1)}`, giving `O(X exp(−j²/10))`. ✓
* **Coverage of the original chains.** PIVOT/Theorem A chains before scaling satisfy all of the hypotheses: `δ_i≤H^{E_i/5}`, `v_i` in the band, all schedule primes distinct, `q₀,u₀ ≤ 8√X`, `t₀=4`.
* **Consistency with §§3–4.** There is no conflict. Row 1 plants keys only up to `p^{1/2−ε}`, so `W/m ≥ p^{ε−o(1)} ≫ e^{J²/10}`. The note's own caveat ("says nothing against the unbounded quotient") is right.
* **Recommended.** Say that `X e^{−j²/10} = X exp(−c(log log X)²)` is `o(π(X))`, so this is a density-one statement about primes and not merely about integers.

### S3. §7: Theorem C
* **Construction.**
  * A, B and d are pairwise coprime;
  * `K=(1+4dAB)²` is a square ≡1 mod 4AB and coprime to dAB;
  * the CRT conditions (11) are compatible with `q≡−1 (4T)` and with PIVOT (which puts no divisibility on `q_J`);
  * the two-way choice `z=A` / `z=B` covers both values of `λ_J`, which is a neat device;
  * the `m_i` are ≡3 (4), negative (since K is a square), divisible by d, and z divides every `C_{m_i}`;
  * `P ≪ d^9 ≤ p^{.09}`;
  * `m_1 ≥ p^{.44−o(1)}`;
  * the polylog-d variant gives `l ≍ log p/log log p`.
* **Removal step.** The removal count is `≤ p^{.4+o(1)}` labels: each Type II solution names a bounded number of labels through `X_m` or `pC_m`, and `f_II ≤ p^{.4+o(1)}` (§4, i.e. ET). Even multiplied by `l+1`, this is beaten by the `p^{.405−o(1)}` distinct `q_*` (at most two values of q per `q_*`). The margin `p^{.005}` is genuine. ✓
* **Conditional paragraph.** Under truncated Vojta plus Hu, `f ≤ p^{o(1)}` and there are at most 9 labels per triple, so the three ESCAPE pivots (both types) miss on the chosen labels. It is labelled CONDITIONAL with the HU/VOJTAINV caveats. Unconditionally, ET's `p^{3/5}` would exceed the supply, so the conditional input is really needed. ✓
* **Fix F4 (wording).** Relation (10) holds **by construction** (z *is* the representative of `−p/4` mod d), and d may be as small as 3, where (10) is nearly empty. "Up to a common **power-size** factor" is therefore wrong in general. Write instead: "modulo the common factor d (any odd d ≤ p^{.01})". Also state plainly that the content is a METHOD-CX: a mod-d lift on a shared budget divisor across many labels does not imply payment. This is exactly the negative answer to the §8 "shared lattice" idea, and the two should cross-reference.

## 4. Required fixes (by location)
* **F1. §0 Result and §3 ("Consequently … distinct errors leading to that solution").** State that the decoders depend on the chain only through the planted key(s). The decoder output is a function of `(p, key)`, and the W-counts are Theorem A's planting counts, independent of whether a solution exists. Keep "No payment is forced".
* **F2. §2, "Rounding" paragraph.** Replace "The fixed-order van der Corput derivative test then gives … Equivalently, …" by the iterated-differencing argument as the proof, or choose k adaptively in row 1 (§1.1 above). As written, the cited fixed-k test is trivial for row 1 at small M once k≥5.
* **F3. §4 (and §7 "Removing all full hits").** Attribute the `≤p^{2/5}` key / `f_II ≪ p^{2/5+o(1)}` mechanism and the Type I letter bounds to Elsholtz–Tao. No novelty is claimed for them.
* **F4. §7, Theorem C statement.** Replace "power-size factor" by "the factor d"; say that (10) holds by construction and that the result is METHOD-CX against §8.
* **F5. Screening paragraph.** "B3 is bypassed for the number of sources" is misleading. B3's hypothesis (fibres `≤p^{o(1)}`) simply fails because the W→solution map is power-to-one, and that redundancy is an artefact of planting with no existence content. Rephrase.
* **F6. §0 Review line.** Point to this file. For the export, the WAVES line should read: "Theorem A planting NULL; §5 Thm B and §6 density-one Type II-static/X_m obstructions BARRIER-SCOPED; §7 METHOD-CX".

Recommended (not blocking):
* Rename the clashing symbols: `A, B` (slope / W-modulus / letters / §7 residues), `K` (dyadic / §7 square), `H`, `Y` (`Y_m` / `H^{60}` / `Y₀`), `T`, `P`.
* State the prime-density form of the exceptional sets in §§5–6.

## 5. Exact coverage and what was not checked
**Read in full:**
* `notes/z122/ROUND.md` at `7815b8e15` and `e1413de71` (diff `b417d43b5..7815b8e15` and `7815b8e15..e1413de71`; no other lane files);
* `notes/z121/PIVOT.md` (all; §7 closely);
* `notes/z121/REM.md` §§0–1;
* `notes/z121/ESCAPE.md` §2;
* FRONTIER B2/B3 and checklist item 6;
* `notes/z108/HU.md` §0 and `notes/z116/VOJTAINV.md` §4 (statement only).

**Taken as cited, not re-verified:**
* PIVOT §7 itself (previously Opus-reviewed);
* REM §4 activation and UNWIND §§9, 12;
* the GRH count for `h_i` and the Dirichlet-GRH status of LIT_SCOUT;
* Hu's deduction and truncated Vojta;
* the ET classification of all solutions into the two parametrisations (my replay *uses* it for p<6000 and found it consistent on every solution).

**Not checked:**
* any finite instance of Theorems A or C at real parameters (impossible; none claimed);
* the GRH-free variant;
* whether the Erdős–Turán constants survive uniformly in ε (only qualitatively, via the margins);
* priority beyond ET.

No CLAIMED proof of ES. No major flaw. No service issues.

# Opus hostile review R1c: z102 ROTATE supplement (afb7f8bfa..bd0d1cd19)

Assigned range: `afb7f8bfa..bd0d1cd19` (one commit, bd0d1cd19). It contains §0 edits, the W1/P1–P3 fixes in §§8–9, the
new §§11–13, and the new script `scripts/z102_rotate_extrema.py`. Earlier reviews: `REVIEW_ROTATE_OPUS.md` (§§1–6) and
`REVIEW_ROTATE_R1B_OPUS.md` (§§7–10).

**Verdict: ACCEPT, no required fixes.**
* W1 is resolved, and so are P1–P3.
* §11 (EVIDENCE controls plus the elementary "pays through 3" lemma), §12 (the pointwise certificate (9) and the
  three-row reduction) and §13 (the almost-all supply proposition and its consequences) are correct as stated. I
  checked every input by hand.
* All finite controls reproduce with an independent engine.
* Labels and scopes are accurate. "STATUS delta: none" is right.
* The new positive results are almost-all statements about one specific one-copy mechanism. They give no ES improvement
  and no pointwise statement, and they are stated that way.

## 1. W1 and the earlier fixes
* The §8 theorem now fixes K, n, J and the slot counts first, then takes ℓ above both §10.1 bounds. It says explicitly
  that tests through `4ℓ` and the first offset of each label's progression are not covered. §0 Scope repeats this. ✓
* P1 (trials "in the sense of (1) without `v|W²`"), P2 (scaled `(R,e)` pairs are not reduced) and P3 ("all sufficiently
  large specializations") are applied. ✓

## 2. §11 true extrema (lemma checked by hand; table EVIDENCE)
* **Nonemptiness.** At `q=ℓ`, the least positive `s≡−p (4ℓ)` and `d=(ks−1)/(4ℓ)` give `1≤d<s<4ℓ`. Here `ks=1` is
  impossible because `s≡3 (4)`. `W≥s` holds once `ℓ<√p/4` (Burgess suffices). ✓
* **`(d/s)=1` in both arms.** `(q/s)=(s/q)(−1/q)=(−p/q)(−1/q)=(p/q)=−1`, and in both arms `qd≡−1·□ (mod s)`. ✓
* **Through 3.** Take `d=Hb` with `H|W²`, `χ(H)=1`, `(H,b)=1`. Then `(H/s)=(H/p)` (as in §3), so `(b/s)=1`.
  * b=2: `(2/s)=1` with `s≡3 (4)` gives `s≡7 (8)`, so `8|p+s=4qW` and `2|W`.
  * b=3: `(3/s)=−(s/3)=1` gives `s≡2 (3)`, so `3|p+s`, and `3|W` since `q≥11`.
  * So `d|W²`. ✓
* **Table and claims, replayed by my own code.** It uses a modular inverse for the r arm and `−pW mod s` for the v arm,
  over all q in Q and all W, with ties.

  | p | ℓ | minimum and ties | first direct offset |
  |---|---|---|---|
  | 9601 | 13 | 4: `(13,185,19,r)` unpaid | 19 |
  | 92401 | 17 | 4: `(17,1361,147,v)` unpaid | 11 |
  | 3072001 | 29 | 7: `(29,26483,27,v)` unpaid; label 29 has no paid row (R1a engine) | 15 |
  | 718966609 | 43 | 13: `(137,1311983,75,r)` and `(137,1311998,8295,v)`, both unpaid | 31 |
  | 41018041 | 47 | 4: four v-arm minimizers at q=59, three paid, one (`W=313351`) not | — |
  | 238681 | 19 | 4: `(19,3141,35,v)` unpaid | 19 |

  The last row is not in the table but is run by the author script. All minima have `χ=+1`. ✓
* The full `e=2`, `v≤W` list at 41018041 over all Q is exactly `(24,71,154458,2848031)` and `(31258,59,234435,14308619)`.
  This uses the whole progression. ✓

## 3. §12 pointwise certificate (9) and the three rows
* **Row N.** For `r|P²+4qj²` with `r∤2qj`, `(−q/r)=1`, so every factor lies in `ker χ_{−4q}`. Using the Kronecker
  symbol at −1, `χ_{−4q}(−p)=χ_{−4q}(−1)(−q/p)=−(q/p)=+1`. ✓
* A divisor `≡−p (mod 4qj)` has its complement in the same class, because `N≡p² (mod 4qj)`. So take `s≤√N<p+1`. `s=p`
  is impossible, and so is `s=1` (it would need `p≡3 (4)`). Then `4qW=p+s` with `j|W`, and (1) holds with `v=j²`. ✓
  This is exactly I.d of `notes/z84/GEOM_LATTICE.md` Thm 1. Rows A and B are exactly II.b and II.d of that theorem with
  `e=q` and `b=f=j`, and II.b and II.d carry no size condition. ✓
* **(9).** The random-subproduct Fourier coefficient is `∏(1+ψ(r))/2`, with squared modulus `∏(1+Reψ(r))/2=Z(ψ)`.
  Zero mass at the target gives `|∑_{ψ≠1}\bar ψ(t)\hat μ(ψ)|=1`, and Cauchy–Schwarz gives (9). The Parseval form
  `(|G|−1)∑n_a²<4^h` of the strict reverse is correct, and it gives a divisor in **every** class of G. Random check: 3000
  random lists in `(ℤ/4qc)^×`, and no case had the strict inequality with a class missed.
* **The 11-example.**
  * `598920=2³·3·5·7·23·31` and `470401≡1 (840)`.
  * `ker χ_{−44}={1,3,5,9,15,23,25,27,31,37}`.
  * The subproduct counts of `{3,5,23,31}` mod 44 are as stated, with `∑n²=28` and `9·28<256`. ✓
  * At the first five primes of the progression with `χ_p(11)=−1` (5261761, 5860681, 7058521, 8855281, 11250961):
    * ℓ is 11;
    * `3,5,23,31 | p²+44`;
    * payers exist, e.g. `s=23` at 5261761.

## 4. §13 almost-all supply: every input checked
* **Band and moduli.** The moduli satisfy `m≤4L^{α+β}=4(log y)^{(α+β)/ε}` with `y=exp(L^ε)`, so Siegel–Walfisz applies
  uniformly over all classes and all nontrivial ψ (ineffective, as usual). For the kernel row, extend ψ to `\tildeψ`.
  Then `∑_{r∈ker}ψ(r)/r=½∑(\tildeψ+\tildeψχ)(r)/r`, and both characters are nontrivial, so the mean deletion is again
  `½∑1/r`. Over the band, `∑1/r=log log z−εlog L+o(1)=(1−α−ε+o(1))log L`, giving (10). ✓
* **Disjoint roots.** The selected polynomials `P²+4qj²`, `P+4qj²` and `4qj²P+1` (one row per distinct j) are pairwise
  coprime. I checked all six pair types; their resultants are nonzero and `L^{O(1)}`, below `exp(L^ε)`. The two N roots
  are distinct because `r∤4qj²`. For nonprime P, a band prime dividing both `P` and `P²+4qj²` would divide `4qj²`, which
  is impossible. So the kernel membership claim holds for all integers. ✓
* **Indicator bound.** A failing row has `(|G|−1)∑_{ψ≠1}Z≥1`. The product over b rows, expanded, has weight
  `≤(4L^{α+β})^{2b}`. Failure patterns number `C(k,b)3^b≤2^k3^{k/2+1}≤4^k` for large k. Enlarging from primes to all
  integers is valid because the terms are nonnegative. ✓
* **Bonferroni and CRT.** For `x_r∈[0,1]` and even D, the truncation upper bound for `∏(1−x_r)` is a deterministic
  inequality, so no independence is assumed. The CRT error is `O((2b)^h)` per h-tuple, since there are ≤2b root classes
  per prime. The total `(D+1)(2bz)^D` has `z^D≈X^{1/10}` and `(2b)^D=X^{o(1)}`. The main-term tail
  `(∑a)^{D+1}/(D+1)!≤(e∑a/(D+1))^{D+1}`, with `∑a/(D+1)≲1/200`, is far below `exp(−100k log L)`. ✓
* **Exponent bookkeeping.** Per row the cost is `2(α+β)log L` and the gain `(1−α−ε)log L/2`. The net is negative iff
  `5α+4β+ε<1`, as assumed. The `L^β` choices of q and the `4^k` patterns are absorbed. ✓
* **Consequences.**
  * `α=β<1/9` gives `9α<1`.
  * ℓ≤L^β fails only when p is a QR modulo every odd prime up to `L^β`. CRT over a modulus `e^{(1+o(1))L^β}=X^{o(1)}`
    and PNT give `X·2^{−π(L^β)}`. ✓
  * First value, D fixed, `b=|D|`: one N row per `d∈D`. The target is in the kernel iff `χ(d)=+1`, since
    `χ_{−4qd}(−p)=−(qd/p)=χ(d)`. A hit gives `4qd|p+s`, hence `d|W`. The extra zero-residue deletion (p prime, `p>z`)
    is disjoint from the other roots and adds `(1−γ)log L`, so the sum is `(1+b/2)(1−γ)log L`. The CRT error becomes
    `(2b+1)^h`.
  * Total loss `(2b+1)γ+(1+b/2)γ=(2.5b+2)δ/(10(b+1))<δ/4`. This gives `X/L^{1+b/2−δ}`, namely `3/2−δ` for `D={1}` and
    `5/2−δ` for `D={1,2,3}`, where `χ(2)=χ(3)=1` holds automatically since `p≡1 (24)`. ✓
* **Heuristic sanity.** Failure for a single row is roughly "all band factors in an index-2 coset structure", with
  `E[2^{−ω}]≈L^{−1/2}`. Times the prime density `1/L`, this matches the exponent `3/2`.

**Empirical scale (context, not a test of an asymptotic claim).** I drew 150 random hard primes per decade and fully
factored `p²+4ℓ`. The fraction where `v=1` does **not** pay at ℓ was:

| range | failure fraction |
|---|---|
| [1e5,2e5] | 0.53 |
| [1e7,2e7] | 0.40 |
| [1e9,2e9] | 0.40 |
| [1e11,2e11] | 0.40 |
| [1e13,2e13] | 0.39 |

This decays slowly, consistent with an `L^{−1/2}`-type rate. There is no contradiction, but it gives no practical
coverage.

## 5. Optional
* **O1.** The §0 Result line now mentions only §§11–13. Keep a short clause for the §§1–4 overlap bound, the
  density-one whole-coordinate exclusion and the §8 CONDITIONAL barrier, so that the export does not drop reviewed
  results.
* **O2.** Add one sentence to §13 noting that at accessible sizes roughly 40% of hard primes still fail `v=1` at ℓ (§4
  above). The almost-all statement has no practical coverage.
* **O3.** §12: name one explicit prime of the example progression (e.g. 5261761, with payer `s=23`).
* **O4.** §13: write the failure-pattern count as `C(k,b)3^b≤4^k` for large k.

## 6. Not checked
* External priority of the §13 mechanism. It is close in spirit to the classical polynomial-family sieves (Vaughan,
  Elsholtz–Tao); no literature search was done. The internal subset-Fourier precursor `notes/z81/CAP_ZERO.md` §1 is
  credited.
* The Siegel–Walfisz and Bonferroni statements themselves (standard).
* No numerical test of the §13 proposition at its own parameters, which is infeasible.

**Promotion:**
* §§11–13 can go in as scoped positives and a METHOD-CX line, labelled PROVED (rel. SW, PNT, QR, GEOM_LATTICE Thm 1) with
  EVIDENCE controls. The "almost all, not pointwise; no ES exceptional-set improvement" scope must be kept.
* No STATUS change.
* This review covers the cross-review that §0 says is owed for §11 onward.

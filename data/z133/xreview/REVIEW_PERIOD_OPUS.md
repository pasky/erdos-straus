# Hostile cross-lab review — z133 PERIOD (`notes/z133/PERIOD.md` at a22b91b54)

Reviewer: Claude Opus (side agent z133-rperiod). Author: Astra. Scope: `git diff 64dabdfcc..a22b91b54`. The diff contains
only `notes/z133/PERIOD.md` (86 lines). There are no scripts or data to replay, so all checks below are hand derivations
plus my own scratch replays (`mktemp -d`, uv, `ulimit -v 2000000`, one process, each run under 60 s).

**Verdict: ACCEPT-WITH-FIXES.** Every PROVED statement in §§1–3 checks out line by line, and nothing in the note
overclaims about ES. The required fixes concern priority and citations (formula (2) is the Duke–Friedlander–Iwaniec
δ-identity), one missing quantitative relevance statement, and wording. **Triage:** agree with BARRIER-SCOPED / NULL for
ES, with STATUS delta none. Merge the barrier into the existing z53 FRONTIER §6 line rather than adding a new one. No
CLAIMED proof, and no major flaw.

## 1. Line-by-line check (hand)

**§1, transfer.**
* `r(Q)` is an integer. `B=2db′` gives `2cB=4cd·b′`, and `A+1≡0 (4cd)`. ✔
* `d|C`, since `AC=B²+dn≡0 (d)` and `gcd(A,d)=1`. ✔
* At `r=0`: `A=4cda−1` and `B=2da`. From `AC−B²=dn` we get `Ae=n+4da²`, which gives `4da(ce−a)=n+e`. So `b>0`, and
  `4/n−4/(n+e)=4e/(n(n+e))=(a+b)/(ncd·ab)`. ✔
* This is the Elsholtz–Tao Type II form: `4abcd=a+b+nc` with `(x,y,z)=(dab, ncda, ncdb)`. ✔
* Converse and primitivity (`2cB=A+1`). ✔
* `A | 4c²dn+1`: from `(4cda−1)b=a+nc`, multiplying by 4cd gives `A·4cdb=(A+1)+4c²dn`. ✔
* "k≤n … hence x<n" is correct, but it holds for every n≠2, so "at a prime" is superfluous.
* Normalization by `g=gcd(a,c)` with `d→dg²`. ✔

**§1, F1.**
* `χ_{−4d}` is a character mod 4d with `χ(−1)=−1`, so `(−d/A)=−1`. ✔
* The valuation argument at odd squares is correct. It uses that ℓ is odd, that ℓ∤d, that −d is a nonresidue mod ℓ, and
  primitivity, which gives `v_ℓ(A)` even. Hence `(−d/A)=+1`, a contradiction. ✔
* `(p/A)=−1` when `p∤A`: from `B²≡−dp (A)` with `gcd(dp,A)=1`. ✔

**§1, coordinates.**
* `u=(A−2cB)/(2c√D)` gives `r=−(√D/2d)u−1/(4cd)=−Yu/2−1/(4cd)`. ✔
* Area element: `dx dy/y²=du dt`. ✔
* The target `r=0` sits at `u=−1/(c√(4dn))`, which matches the shell position `1/(c√|D|)` of
  POINTWISE_TYPEII_SPECTRAL. The integers r are spaced `2/Y` apart in u, so the needed resolution is 1/Y. That is cd times
  coarser than the old width `1/(c√|D|)`, which is the claimed trade. ✔

**§2, identity (2).**
* After scaling (T=√H and s=r/H, so `|s|T/q=(|r|/q)/T`), this is the DFI identity `δ(r)=Σ_{q|r}[w(q)−w(|r|/q)]`.
* At r=0 only the first term survives (`w(0)=0`), and `Σ_{q≤2T}w(q/T)=Z`. ✔
* For r≠0, the map `q↦|r|/q` sends divisors in (T,2T) to divisors below `|r|/T<H/T=T≤2T`, using the Φ-support `|r|<H`.
  So the cancellation is exact. ✔
* For q≤T only the second term is present (`w(q/T)=0`). That gives support `|s|∈(q/T,2q/T)` and derivatives `(T/q)^j`.
  For q>T, `V_q=1`. Also `qV_q≤2T`, and `L_qV_q≤8cdT`. ✔
* Z>0: the interval `[5T/4,7T/4]` has length ≥2 at T≥4. ✔

**§2, unfolding (3).**
* Γ(L) with L=4cdq preserves `A mod 4cdq` and `B mod 4cdq`, since `γᵀQγ−Q∈L·M₂(ℤ)`. That is enough for
  `A≡−1 (4cd)`, `B≡0 (2d)` and `r mod q`. ✔
* Elements of Γ(L) have trace ≡2 (L). Elliptic traces 0 and ±1 are impossible for L≥4, so there are no stabilizers. ✔
* For fixed D, the root determines `(A,B,C)`. ✔
* The seed is compactly supported in (t,u), so the sums are locally finite. ✔
* Hence (3) holds exactly. It is a pointwise identity in Q, so it holds for any W≥0, including sharp band indicators.

**§3, Lemma.**
* The one-sided inequality: `F(r)cos≥F(r)` for r≠0. ✔
* `ξ=1/(2M)` has circle distance ≥1/(2M) from every `a/q` with q≤M. The case `a=0` gives exactly 1/(2M). For `a≥1`,
  `|2Ma−q|≥M`. ✔
* k-fold summation by parts gives `|1−e(β)|^{−k}≪M^k`, with `|Δ^k g|≤H^{−k}‖F^{(k)}‖`, over O(H) terms. The total is
  `≪H^{1+B}(MV/H)^k`. Contradiction for `k>(1+2B)/ε`. ✔
* `max q_jV_j ≥ max(M,V)`. ✔
* The DFI expansion attains `M=⌊2T⌋`, `V=T` and `max qV≤2T`, so the bound is sharp up to constants. ✔
* The class is natural. Every q-periodic weight expands in additive characters mod q at polynomial cost, so Dirichlet
  characters and other residue patterns at the same modulus are included.

**§4, F4 facts** (replayed, see §2 below): 409 has no c=1 solution, 2521 none with a=1, and 3361 none with d=1. ✔

## 2. Independent replays (scratch `/tmp/z133rev.*`, not committed)

1. **(2) in floating point.**
   * Setup: w and Φ are `exp(−1/((x−lo)(hi−x)))` bumps. All integers `|r|≤2H` for H ∈ {16, 100, 401, 1000, 2500}.
   * Max deviation from δ: 2.5e−16.
2. **Matrix ↔ Type II transfer.**
   * Setup: n ∈ {5, 13, …, 101, 409}, c,d ≤ 4, `A<3000`, `|B|≤1200d`, giving 123 268 primitive matrices.
   * Checks: `d|C`, r integral, `(−d/A)=−1` and `(n/A)=−1` (when `n∤A`) on all of them.
   * The 72 `r=0` hits all satisfy `4abcd=a+b+nc`, the exact Fraction identity and `A|4c²dn+1`.
   * Zero violations. My first run showed "violations" caused by a bug in my own script (`n%A` instead of `A%n`). After
     the fix there were none.
3. **F1.**
   * Setup: n=m² for m ∈ {3, 5, 7, 9, 11, 15, 21}, c ≤ 3, d ∈ {1, 2, 3, 5, 6}, `A<4000`, `|B|≤600d`.
   * Result: zero admissible primitive matrices.
4. **(3) exactly, plus the relevance bookkeeping.**
   * Setup: H=Y. The primes are p ∈ {100049, 1000033, 4000037} and the pairs are (c,d) ∈ {(1,1), (1,2), (2,1)}. I used a
     wide height band with sharp W.
   * In every case `(1/Z)Σ_qℒ_q(f_q)` equals the hit count to 1e−6 (e.g. 11, 0, 1, 0, 5, 0, 2, 1, 4).
   * The absolute mass `(1/Z)Σ_q|ℒ_q(f_q)|` is 135, 18, 77, 46, 140, 29, 282, 74, 118, against N≈2841…14093 matrices with
     `|r|<H`.
   * So `abs/Z≈κN/T` with κ≈0.85–0.9, while the target (the hits) is ≈N/(2H). The decomposed sum must therefore cancel by
     a factor ≍T≍(p/d)^{1/4} relative to its trivial bound in each (c,d,band).

**Not checked:**
* The literature priority of the §3 lemma (no search done).
* Any spectral expansion of `P_qf_q`, the size of `𝒞_q`, or the level and Sobolev losses.
* The claims about F2 (8/131, 8/241), which the note explicitly does not make.
* `Γ(L_q)`-orbit finiteness (standard; hand-accepted).

## 3. Critique and required fixes

**R1 (priority, §2 and §0). Required.**
* Formula (2) is exactly the Duke–Friedlander–Iwaniec δ-symbol identity (DFI, *Invent. Math.* 112 (1993); Heath-Brown,
  *J. reine angew. Math.* 481 (1996); Iwaniec–Kowalski §20.5), rescaled by T=√H. The note says only "a form of the
  divisor-switching delta method".
* Cite it. State that the new content is (i) the transfer to marked CM sets on Γ(4cdq) and (ii) the one-sided
  optimality lemma.

**R2 (priority and consistency, §3). Required.**
* The lemma is an uncertainty principle for minorants of a point mass. It has the same root cause as `Z53_HYPKLOOST.md`
  Thm B(b) (degree < q_max/2 ⇒ mean ≤ 0) and Thm C(b), and FRONTIER §6 (z53 line) already records those.
* Cross-reference them and say what is new: the hybrid modulus × archimedean-smoothness form, at fixed p, on the per-matrix
  residual r.
* Mark the novelty as unchecked. Folklore statements that the δ-method needs moduli ≍√N exist.

**R3 (honest relevance, §4 or new §5). Required.**
* The note's Label promises an "Assessment for the spectral implications", but the note contains none. Add a 3–4 line
  Assessment:
  * Per (c,d,band) the target is O(N/H) (heuristically O(1/(cd)) per band).
  * The trivially bounded decomposed sum is ≍N/T.
  * So a cancellation factor ≍T≍(p/d)^{1/4} across the √H levels is needed (replay 4).
  * The trade lowers the archimedean frequency from Y to ≤√Y and raises the level from 4cd to ≤8cd√Y. It does not lower
    the required total saving below what a fixed-D Weyl-sum bound would have to supply. Under GLH, fixed-D savings are
    ≍D^{1/4} (POINTWISE_TYPEII_SPECTRAL §4.2), before the level and Sobolev losses at level ≍√Y.
* State plainly that no known or conditional estimate is shown to reach this.

**R4 (wording, §0 Result and §2). Required (minor).**
* "smooth CM packet periods" suggests toric periods with a Waldspurger formula.
* 𝒞_q is a congruence-marked CM set on Γ(4cdq). Turning `ℒ_q` into L-values would need a decomposition by ray-class
  characters of conductor ≍L_q, which is not done.
* Say "sums of `P_qf_q` over marked CM sets". The §2 caveat exists but should be in §0.

**R5 (§3 scope). Recommended.**
* Add the H-invariant form. With `Ω_j=YV_j/H` the u-frequency, the lemma gives `max_j q_jΩ_j ≥ Y^{1/2−ε}` and
  `(max q)(max Ω)≥Y^{1−ε}` for every H≤Y. So the barrier is not an artefact of the choice H=Y.
* Replace "one-sided amplification" in the heading by "one-sided minorants". No amplifier appears.

**R6 (§4 F3). Recommended.**
* Make the falsifier explicit. At n=4545 (odd non-square, N_II=0, CERTIFIED per FRONTIER CONV-II) the RHS of (3) vanishes
  for every c, d and band.
* The only p-specific input in §1 beyond the congruences is `(p/A)=−1` for `p∤A`. Any positivity argument must use
  primality beyond what the note records.

**R7 (§1). Minor.**
* "At a prime it is direct" → "For n≠2".
* Gloss "payment (debt one)" or drop it, since it is internal jargon.

## 4. Labels, scope, triage

* **Labels.**
  * PROVED (elementary) is correct for (1), F1, (2), (3) and the Lemma.
  * "Assessment" is correct for the spectral implications, but the note currently contains no assessment text (R3).
* **Scope** is stated accurately: one p, no p-average, scalar universal tests only, no ES positivity. B6 is respected,
  since the levels q are auxiliary and not attached to p.
* **Triage.**
  * BARRIER-SCOPED (for the scalar barrier) and NULL for ES. STATUS delta: none. Agreed.
  * FRONTIER: merge into the existing z53 §6 line ("Summing … over conductors or frequencies at fixed p"), adding the
    hybrid level × frequency form. Do not add a separate line.
  * WAVES: one NULL line.

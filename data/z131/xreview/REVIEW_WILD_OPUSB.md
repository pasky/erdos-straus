# Hostile cross-lab review B of `notes/z131/WILD.md` at 41333c8d9

Reviewer: Claude Opus (side agent z131-rwildb), independent of the Astra author. Pin: `41333c8d9`. The diff
`a0563abc2..41333c8d9` touches only `notes/z131/WILD.md` (125 lines). There are no lane scripts or data to replay.

**Verdict: ACCEPT-WITH-FIXES.** Triage: **RECORD (repository arbitrary-q coefficient only).** I found no
substantive gap. The pooled bilinear estimate (1), its application (7)–(8), the supply in §3 and the join in §4 check
out line by line. The coefficient is `6(1+2b)/π²` with `b↓5/2`, which gives `36/π²`. That is below `165/(4π²)=41.25/π²`
(GLUE (21)) and below `39.954/π²` (z128, in both of its ranges). It also removes the Katz–Deligne,
Pólya–Vinogradov and GRH inputs from the arbitrary-q clause. The required fixes are about labels, scope and the
STATUS delta. Nothing here is a CLAIMED proof of ES; the note itself says so.

## 1. What was checked and how

### §1, the pooled estimate (1) and the correlation bound (2): checked line by line
* **CRT factorization** `K_X(Az,j)=K_R(AM̄²z,j)K_M(AR̄²z,j)`, with j left untouched: I re-derived it by hand and replayed
  it numerically at `X=7·143`, 40 random cases, maximum error `6e-15`.
* **First Cauchy factor ≤X^{o(1)}RZ.** At a prime R, `|K_R(z,a)|²≤4` unless `R|z` and `R|a`; in that case it is `≤R`.
  Summing over a and z gives `≪RZ`. ✓ The bound needs `|α_z|≤X^{o(1)}`, and in the application `α_z=Σ_{hl=z}F̂(h/H)`
  satisfies this by the divisor bound.
* **(2).** At a prime `r|M`, summing over x forces `s=t+v`. The complete correlation becomes
  `Σ_t e_r(j/t−j′/(t+v))`. If `r∤j−j′`, at least one residue j or −j′ at the poles 0 and −v is a nonzero simple
  pole. For `v=0` the sum is a Ramanujan sum with value `−1`. So Weil gives `O(√r)`, and the trivial bound r is
  used otherwise. Interval completion costs a factor `(Z/M+log M)`. Numerical replay at `r=31,53,101` (900 random
  `(j,j′,v,c)` with `r∤j−j′`): the maximum of `|corr|/√r` was 1.997. ✓ No coprimality of z or j is used.
* **Off-diagonal bookkeeping.** `j−j′=Rn` and `(Rn,M)=(n,M)` by squarefreeness. `Σ_n(n,M)^{1/2}≪τ(M)J/R` because
  `R≤J`. The product of the two factors, after taking square roots, reproduces
  `ZJ[(R/J)^{1/2}+M^{-1/4}+M^{1/4}Z^{-1/2}]` exactly. ✓
* **Adversarial numerical sanity check** (alternating maximization over unimodular α,β; small sizes only, so not
  asymptotic):

  | R | M | Z | J | worst \|S\| found | trivial | shape of (1) |
  |---|---|---|---|---|---|---|
  | 11 | 221 | 80 | 40 | 1875 | 6293 | 3888 |
  | 7 | 429 | 120 | 30 | 1658 | 5298 | 4026 |

  The "shape of (1)" column is the right side of (1) without the `X^{o(1)}` factor. A third size ran out of the
  memory cap and was not rerun.

### §2, the short list at one modulus
* **Poisson step (7).** Re-derived: the k-Poisson gives `(K/X)F̂(h/H)`; the Y-Poisson over units, followed by the
  substitution `t→1/t`, gives `S(hgl,j;X)=√X·K_X(ghl,j)`. The normalization `KU/X^{3/2}` ✓. The zero mode is
  `ρ/X` times the two masses times the number of l. ✓
* **Cells.** The main terms sum to `ρU/(Td²)·log(P/k₀)(1+O(η))`. The floor errors are `O(ρU/(Td²))`, as claimed.
  The minorant gives a lower bound, so (6) is two-sided, as inclusion-exclusion requires. ✓
* **Truncations.** For `F̂`, the transition width `η²K` gives decay beyond `|h|≫η^{-2}H`. The tail beyond `Hq^τ`
  times the trivial `√X` bound is `≪XH q^{-Aτ}`, negligible for `A≫1/τ`. For `Ĝ`, the decay starts beyond
  `|j|≫X/(ηU)≍q/η`, below `J=2q^{1+τ}`. ✓
* **Axes.** For `h=0`, the sum is `≪X^{o(1)}UJ/X`. For `j=0`, the Ramanujan bound and `(hl,X)≤(h,X)(l,X)` give
  `≪X^{o(1)}UHq^τ/X`. Both have a large power to spare. ✓
* **(8).** Re-derived from (1) with `Z=H²q^τ`: the factor `KH=X` turns `KU·Z/X^{3/2}` into `UHq^τ/√X`. The third
  term is independent of H, so the number of cells, `O(log X/η)`, is harmless.
* **Exponents**, replayed for the worst case `H=q^{1+τ}`:

  | δ | term 1 (claim `−δ/2+3τ`) | term 2 (claim `≤−.49`) | term 3 (claim `−δ/4+2τ`) |
  |---|---|---|---|
  | .01 | `−.0047` | `−.507` | `−.0023` |
  | .001 | `−.00047` | `−.5007` | `−.00023` |

  All three are negative. ✓ My own derivation gives `−δ/4+1.75τ` for term 3, which is within the stated bound.
* **Consistency with GLUE's own budget analysis.** GLUE §11 ends with "Why this saving does not propagate…". Its
  formula `s>(3−4α)/(2(1−α))`, at `α=b/(1+b)=5/7`, requires a saving of `J^{1/4}=q^{1/4}` in the large-k step.
  Estimate (1) supplies exactly `q^{1/4−δ/4}` relative to the trivial bound. GLUE explicitly left this possibility
  open ("does not rule out more cancellation in the bilinear sum"). The new idea is to pool `z=hl` *before*
  cancelling in j, which §11.2 did not do. I find this coherent rather than suspicious.
* **Balance.** In the general exponent bookkeeping (`X=q^{1+b}`, `R=q^r`, `J≈H≈q`), term 1 needs `b>r+2` and term 3
  needs `b+r>3`. The optimum is `r=1/2`, `b>5/2`, so the "fifth root" remark holds: `R=U^{1/5}`. ✓
* **Small k.** This reuses GLUE (16) with `k₀=Uq^{-τ}`. The separation in (3) gives `J≪√(UX/q^{1+ξ})=Uq^{-ξ/2}`
  (`X=qu`). The sum of `J_k` and the axis terms save a power. Index X for each k, and eX for the Möbius
  sublattices, are surjectivity facts that hold because g is a unit. ✓ I did not re-audit GLUE's triangulation
  argument (two prior reviews).
* **Finish.** `Σ_{T≤W}(1+log T)/T≪(log₂X)²`. The final-T exceptional set has size `ρU log X/T₀=o(ρU)`. Markov and the
  even-index bound (DEDEKIND_ES §2 correction) are as in GLUE. Fixing B and then η, with an absolute constant in the
  `O(η log X)`, is the correct order of quantifiers. ✓

### §3, the supply (focus: GLUE §9.1/10 sieve and support)
* **ABH branch.** If `p≤2qU²=2q^{1+2b}`, ABH at p gives `(6/π²+o(1))log p log₂p≤(6(1+2b)/π²+o(1))W(q)`. ✓
  (For bounded p the claim is trivial.)
* **Mixed-prefix branch.** The coefficient is `12b/π²<6(1+2b)/π²`, and `p>2J²` suffices (GLUE §10). ✓
* **Cauchy argument for (19).** `U/s≥q^{1.2}`, and `log(U/s)≥(1.2/2.5)log U≫log U`. ✓
* **Slope uniqueness.** With `|c|,|l|≤q^{1.01}`, the cross determinant is at most `2q^{2.02}`, below
  `qz≥q^{2.12−τ}`. ✓
* **No q in a coordinate.** If q divided a coordinate, `q²|cl`. ✓
* **Sign of t.** `(t/q)=(p/q)=(q/p)=−1` uses p≡1 (4). ✓
* **Detection.** If `s∤m`, then `(t/s)=(p/s)=(s/p)=χ(s)=1`, a contradiction; so `D|m`, while `|m|≤q^{.505}<D`. ✓
  Numerical replay: 14,060 random cases of `a≡pc mod s` (p≡1 (4), with p, s<400) checking `(ac/s)=(s/p)`; 0 failures.
* **Sieve.** Unchanged from GLUE §10: level `q^{.08}` on `[q^{1.2},q^{1.3}]` with remainder `O(|t|)` per d, total
  `q^{1.09}`. The character n↦(t/n) is nonprincipal by the test at q. D is now required to be squarefree, and the
  collision probability is `≪q^{-.01}` per pair of draws. ✓
* **Sizes.** `zD≤q^{1.14+τ}·q^{1.3}≤q^{2.45}`, so the w interval is `≥q^{.05+δ}`. The coprimality sieve on w
  removes at most `O(1)+o(W′)`; squarefree density is positive; multiplicity is bounded. The total is `≫_δU`.
  The R window has Mertens mass about `4τ=δ/25`, which is fixed for each δ. ✓
* **X squarefree.** It is, with `(R,M)=1`, as (1) needs. ✓
* **Sign of X.** `χ(X)=χ(q)χ(u)=−χ(u)`, so deleting the o(U) negative u leaves negative X. ✓

### §4, the join
* The second label `−p/(qu) mod Y` has multiplicity at most `1+1/(2c)`. Here `q∤Y` because `(Y,X)=1`. ✓
* ABH removes only `o(U²)` pairs. ✓
* Inversion preserves HJ length. ✓
* `p>2qU²≥2XY` gives a middle digit `≥2`. ✓
* `χ(A)=χ(Y)/χ(X)=−1`. ✓
* Length: `(3.5+δ)+(2.5+δ)=1+2b`. ✓
* Coefficient: `6·6=36` against `6(1+2·47/16)=41.25`. ✓

### Uniformity, the small-q regime, and the p≡1 (4) restriction
* **Uniformity.** The proof runs by contradiction along any sequence `(p_n,q_n)` with `q_n→∞`. Large p is handled by
  a construction independent of p (the separation and the sieve depend on p only through `|t|≤q^{1.01}`); small p
  is handled by ABH. ✓
* **Small or bounded q.** For small or bounded q the statement is only asymptotic in q. Bounded q stays with the
  z86 `≪` bound. This is stated correctly but is worth an explicit scope sentence (fix 3).
* **Where p≡1 (4) is used.**
  1. In `(t/q)=(q/p)`.
  2. In `(p/s)=(s/p)`.
  3. Through GLUE/Z68 for the sign of A. That use does not need χ(−1).

  The restriction is necessary as written. ✓

## 2. Required fixes, by location
1. **§0 Label.** Name the actual file-level dependencies rather than "inputs below":
   * GLUE §9.1 small-k lattice count and the digit→triple injection;
   * GLUE §§9.3,10, the mixed-prefix transfer and the (19) Cauchy argument;
   * GLUE §10 (20), the sieve;
   * z86 WILD §2 for ABH and the transfer;
   * Z68_SIGN Lemma 1;
   * DEDEKIND_ES §2 correction.

   Also state that the local Kloosterman bound used is Weil's bound at prime moduli (Weil–Estermann) and that the
   Ramanujan-sum bound is used. Say explicitly that Katz–Deligne, Pólya–Vinogradov, Burgess and GRH are **not** used:
   this is a real gain over GLUE §11 and z128(b) and should be visible.
2. **§0 STATUS delta.** Replace "unconditionally" with "without GRH, PROVED rel. …". The delta must state that it
   supersedes **both** the z93 `165/(4π²)` clause and the z128 `39.954/π²` RECORD clause in STATUS §1B, and the same
   two clauses in FRONTIER (line 614 at the pin). Otherwise STATUS would keep two rows for one quantity, against the
   AGENTS §3 "replace" rule. Proposed text: "Uniformly as q→∞, `λ(p)≤(36/π²+o(1)) log q log₂ q` without GRH
   (`notes/z131/WILD.md` §§1–4, PROVED rel. ABH, Barkan–Hickerson, Weil at prime moduli, Mertens, reciprocity, the
   lower linear sieve and GLUE §§9.1,9.3,10); supersedes z93 (21) and z128 in both ranges. Coefficient only."
3. **§0 Scope.** Add the crossovers, as z128 did.
   * At `q=p^{θ+o(1)}`, the unconditional GLUE (11) wins for `θ>21/(8√e·36)≈.044226`.
   * At `q=(log p)^{θ+o(1)}`, the GRH bound GLUE (12) wins for `θ>21/36≈.5833`.
   * Bounded q: only the z86 `≪` bound applies.
4. **Notation** (editorial).
   * In §2, τ means both `δ/100` and the divisor function. Rename one of them.
   * In §3, "slope a/c" reuses a (the label) and c (the lattice coordinate). In §4, c is also the small constant.
   * In (7), say "F̂,Ĝ" and fix a sign convention, as GLUE §11.2 does.
   * Below (7), note `|F̂|,|Ĝ|≤` the masses `≤1`, so `|α_z|≤τ(|z|)`.
5. **§1.** State the Weil constant, or "3^{ω(M)} absorbed in X^{o(1)}", and the completion factor `Z/M+log M`.
   Cosmetic.
6. **Review line.** Update it with this file. A second independent cross-lab review is recommended though not strictly
   required (AGENTS requires two only for improving a *published* record). The superseded z93 and z128 results each
   had several, and (1) is a new analytic input.

## 3. Not checked
* The GLUE small-k triangulation, the sieve internals (20), and the ABH/Barkan–Hickerson metrical statements; I relied
  on their prior reviews.
* The DEDEKIND_ES even-index correction.
* No asymptotic numerical verification of (4) or (6). The small-size bilinear test above is a sanity check, not
  evidence of the asymptotics.
* No external priority search. Estimate (1) is a standard type of bilinear Kloosterman bound with factorable moduli,
  and no external claim is made.
* Screens F1–F4 were read but not replayed. The "Screen and route" paragraph was read for consistency only.

## 4. Falsifiers
* A failure of (2) at some prime with `r∤j−j′`: none in the replay.
* A failure of the CRT twist: none.
* An exponent in (8) that is nonnegative for small δ: all three are negative, with margins `≍δ`.
* A supply step that needs `zD>U^{1−c}`: there is margin `q^{.05+δ}`.

None triggered.

Scratch: `/tmp/wildopusb.yrKEoj/{chk.py,adv.py}` (uv, `ulimit -v` 2–3 GB, timeout 300 s, under a minute each).

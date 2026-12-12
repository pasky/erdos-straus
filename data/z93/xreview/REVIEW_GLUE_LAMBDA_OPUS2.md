# REVIEW_GLUE_LAMBDA_OPUS2: second independent hostile audit of the λ(p) RECORD, `notes/z93/GLUE.md` §§9–10

**Assigned commit:** `eaa7f089661367b5d41293e9d41e743459772f00`. I read it only via `git show eaa7f0896:notes/z93/GLUE.md`.
Its single change is to `notes/z93/GLUE.md`, which gains §9 and the §0 lines for §9.
**Reviewer:** Claude Opus. **Bookkeeping correction:** the author is GPT-6.3 Astra (deep mode), as es-director verified
in the z93-glue tmux pane. This report is therefore a **cross-lab** review. It is independent of the other Opus §9
review; the two share a lab with each other but not with the author. Per the brief I
did **not** read any z93 review of §9, including the first λ review. I did read the z86 review
`REVIEW_WILD_LAMBDA_OPUS2.md`, but only for its dependency list.
**Dependencies read at that commit:** `notes/z86/WILD.md` §§0, 2, 2.1, 2.2, 3.2; `ZAREMBA_TRANSFER.md` §2 (the HJ↔CF
formula and the ABH attribution: Thms 1 and 6, Barkan–Hickerson (5)); `notes/z84/LIT_SCOUT.md` §2 (the status of Dirichlet
GRH); the λ lines of `STATUS.md`, `FRONTIER.md` and `WAVES.md`.

## Verdict

* **§9, (11):** `λ(p) ≤ (21/(8π²√e)+o(1)) log p log₂ p` at all large primes. **SOUND.** This is PROVED relative to ABH
  (Thms 1 and 6 plus Barkan–Hickerson), Weil–Estermann for composite moduli, Burgess and Mertens. The internal inputs are
  `Z68_SIGN.md` Lemma 1 and the `WILD` §2 transfer, both already audited in z86.
* **§9, (12):** `λ(p) ≤ (21/π²+o(1)) log₂ p log₃ p`. **SOUND** relative to ABH, Weil–Estermann, PNT and Dirichlet GRH for
  the single primitive character (·/p). That GRH is "Lean-checked, unrefereed" under the repository convention
  (`LIT_SCOUT` §2), and the deduction itself is not formalized.
* **§10 (screens):** acceptable as a logical screen. There is one optional addition for §9 (O4).
* I found **no FATAL, MAJOR or required mathematical fix.** The only required items are bookkeeping ones (R1, R2).
* **Promotion.** Replacing the z86 λ constants in STATUS §1B with exactly 7/8 of each (3/(π²√e) → 21/(8π²√e) and
  24/π² → 21/π²) is **warranted** under the hypotheses above. The scope is a repository comparison on the λ relaxation:
  no external priority claim, no effectivity claim, not λ≤3 and no ES content. The z86 arbitrary-q clause (p≡1 (4),
  `≪ log(2q) log₂(3q)`) stays unchanged, since §9 does not touch it. This is a cross-lab review (corrected
  authorship above). Together with the other independent Opus review it can close the AGENTS §3 gate for a RECORD, if
  that review also passes.
* **No candidate ES proof or disproof**, so no ALERT.

## 1. §9.1: the sharp first moment on the short list

**Injection.** Write `a/X=[0;c₁,c₂,…]`. Each even-index digit `c_{2j}` follows the odd convergent `n/k=p_{2j−1}/q_{2j−1}`,
which lies strictly above `a/X` because a further digit exists. From `|a/X−n/k| < 1/(c k²)` we get
`1 ≤ l=Xn−ak ≤ X/(Tk)`. Since `a ≡ −Y/p`, `X | ak+l` is equivalent to `kY ≡ pl (X)`. The odd-convergent denominators
satisfy `q₁<q₃<⋯`, so for fixed Y the map is injective. Only one sign of l occurs, and there is no repeated-denominator
issue: the repeated `q₀=q₁` case in `WILD` §3.2 involves an even convergent, which is not used here. ✓

**Clipped Möbius.** I checked that the identity is *exact* without assuming `(d,X)=1`:
* If `d|k` and `d|n`, then `X(n/d)=a(k/d)+l/d`, so the divided pair satisfies the same congruence modulo X.
* Conversely, `X | ak′+l′` gives `n=d(ak′+l′)/X`.
* The condition `k<X` is automatic (k=X would force X|l with l=1).

Hence `#relaxed = Σ_{d|P} μ(d) H_d(T)` exactly. The relaxed set contains the image of the injection, so
`#digits ≥ T ≤ Σ μ(d)H_d(T)`. *Replay R-c* confirms this at the integer level. ✓

**Small k ≤ N^{3/4}.**
* The map `(Y,l) ↦ kY−pl mod X` is onto (p is a unit), so the index is X. Adding `Y≡0 (e)` gives index eX, because Y is
  free in the original lattice.
* The rectangle error is `O(1+1/λ₁)` in unit-square coordinates. The lines along the shortest vector have spacing
  `≥(√3/2)λ₂ ≥ (√3/2)λ₁`, and the per-line rounding plus the bounded-variation error give this. Passing to a sublattice
  only increases λ₁. So the error is `O(τ(X)(1+J_k))`. ✓
* Axis lines:
  * the l-axis needs `X|l`, which exceeds `L_k`;
  * the Y-axis gives `J ≤ U(k,X)/X`, and `Σ_{k≤N^{3/4}}(k,X) ≤ N^{3/4}τ(X)`, which gives `UN^{−1/4+o(1)}`. ✓
* Non-axis lines, after mapping `(Y,l) ↦ (kY,l)` into Λ:
  * Every relevant line has at least `J_k ≥ N^{ξ/3}` positive multiples inside the common dyadic box
    `|c|≤2KU, |l|≤X/(KTd²)`.
  * Lines with `[J,2J)` multiples have primitive vectors in `B/J`. If those vectors span, the hull triangulation bounds
    them by `2·area/X+2 = O(U/J²+1)`; otherwise there is one line. That gives `≪U/J+J` points.
  * (13) gives `J² N^{1/3} < J²|c₀l₀| ≤ 2UX/(Td²)`, so `J ≪ N^{α/2+1/3}`, which is below U because α>2/3.
  * Each point is reused by at most `τ(|c|)=N^{o(1)}` values of k, and `|c| ≤ 2N^{3/4+α}` is polynomial in N. This holds
    in the polylog-p case too, so no hidden size condition on p enters here.
  * Total: `O(UN^{−γ})`. ✓

**Large k > N^{3/4}.**
* Here `l ≤ N^{1/4}`. The k-interval has length `<X` and `U<X`.
* Completing both intervals over units gives the Kloosterman sum `S(h, jpl; X)`. Its zero mode is
  `φ(X)|I|U/X² = ρU|I|/X`. ✓
* At `h=0` or `j=0` one has Ramanujan sums, which are bounded by the gcd. That is dominated by Estermann's
  `τ(X)√X (m,n,X)^{1/2}`.
* I checked the inequality `(jl,h,X) ≤ (l,X)(j,h,X)` prime by prime. ✓
* The coefficient sum `Σ_{d|X}√d Σ_{d|j,h, not both 0} 1/((1+|j|)(1+|h|)) ≪ τ(X)log²X`. ✓
* `Σ_{l≤L*}(l,X)^{1/2} ≤ L*τ(X)`, so the total is `N^{3/4+o(1)}`. The remark "not N^{7/8}" is correct and matters:
  bounding `(l,X)^{1/2}` by `l^{1/2}` alone would fail at α near 3/4.

**Assembly.**
* Small plus large k gives `ρU/(Td²)(log X + O(1+log T+log d))`, and `Σ_{d|P}μ(d)/d² = ∏_{ℓ≤B}(1−ℓ⁻²) ↓ 6/π²`. ✓
* At `T₀=⌈log N log₂N⌉ ≤ (log N)²`, digits >T₀ occur on `O(ρU/log₂N)=o(ρU)` of the Y.
* `Σ_{T≤T₀}` gives `(∏+o(1))ρU log N log₂N`. The secondary terms are `ρU(log T₀)²` and `T₀UN^{−γ}`, and both are
  `o(ρU log N log₂N)` because `ρ ≥ N^{−o(1)}`.
* Markov with `r ≤ 1+Σ_even` then gives a fraction `≥ c(ε)>0`, uniform over `X∈[c₀N,N]`. ✓
* The reversal `r(X/a)=r(X/a⁻¹)` holds (Replay R-a).

## 2. §9.2: joining on the same pairs

* Restricting to `ρ≫1` loses at most a small fraction of the X, by `Σ X/φ(X) ≪ N`. ✓
* After the per-X good set (fraction c(ε)), removing the o(U) negative Y and the `Y ≤ c₁U` leaves `≫_ε NU` pairs.
* Y-wing via ABH at `Y∈[c₁U,U]`:
  * the map `X ↦ −p/X mod Y` has multiplicity `≤1+N/Y`;
  * the exceptional pairs number `≪ Σ_Y (φ(Y)/t)(N/(c₁U)) ≪ NU/(c₁t)`, which can be made smaller than the surviving
    pairs by a fixed large t;
  * `O(t log Y) = O(log N)`.

  ✓ This is a simultaneous count on one pair set, so no independence is assumed.
* Glue: b is integral by CRT on `(X,Y)=1`, and `b ≥ p/N^{1+α} > N`. `XA ≡ +Y (p)` gives `χ(A)=χ(X)χ(Y)=−1` with no
  `χ(−1)` factor, so the step is valid at `p≡3 (4)` (Replay R-b). ✓
* Length: `6/π²+ε` for the X-wing, `6α/π²+o(1)` for the Y-wing, plus 1 for b, giving (17). ✓

## 3. §9.3: sign supply, the limsup, and the two regimes of N

**Limsup argument.** Fix α and θ (or ν) and suppose (17) fails by η on a sequence.
* A mixed prefix `J ≤ U` with fixed proportions would let `WILD` §2 give `(12/π²)log J log₂J ≤ (12α/π²+o(1))·log N log₂N`.
  Since α<1 this is less than `6(1+α)/π²`, a contradiction. (`J³<p` holds trivially.)
* Negatives in positive proportion but positives `o(1)` is also excluded. By `1*χ ≥ 0` the positive harmonic mass is
  `≥(½+o(1))log J`, which forces positive proportion `≥δ` somewhere in `[J^{1/4},J]`. Since the proportions are
  complementary for `n<p` and move by `O(1/n)`, the intermediate-value step yields a mixed prefix.
* Hence `sup_{J₀≤J≤U}A(J)/J → 0` along the sequence. I checked the sequential/uniform equivalence: negating it gives a
  diagonal `J(p)→∞`. ✓

**Unconditional case, N = p^θ.**
* `H(≤√N)=o(1)` follows from the second moment of w. The positive m range up to `U/ℓ ≥ N^{α−1/2}`, giving a first moment
  `≥(1−1/(2α)−o(1))H log U`, and Cauchy against negative mass `o(log U)` finishes it. ✓
* Burgess at `p^β` (β>1/4), together with "each negative n has a negative prime divisor" and Mertens, gives a negative
  reciprocal mass on `(√N,N^{1−κ}]` of at least `½−log(β/((1−κ)θ))−o(1) ≫ 1`, provided `β/((1−κ)θ)<√e`.
* `X=mℓ` with m positive in `(N/(2ℓ),N/ℓ]`: the prefix property applies at `J=N/ℓ ∈ [N^κ,√N] ⊂ [J₀,U]`. Since `ℓ>√N`,
  the X are distinct, giving `≫N`. ✓
* (13): at most `O(N^{1/3}log N)` pairs (c,l). Each `pl−c` is nonzero (as `|c|<p`) and `≤N^{O(1)}`, so it has `N^{o(1)}`
  divisors. ✓

**GRH case, N = (log p)^{2+ν}.**
* The smooth explicit formula for the primitive (·/p) gives `O(√z log(pz))`. This is `o(z/log z)` for
  `z ≥ N^{1−b} = (log p)^{(2+ν)(1−b)}`, `(2+ν)(1−b)>2`. Primes of the opposite sign to `χ(m)` number `≫N/(m log N)`, and
  summing over `m ≤ N^b` gives `≫_b N` distinct X. ✓
* Prime factors `>N^{1−b}/2` of `pl−c` number `O(log p/log N)`. With `m ≤ N^b` free and `log p = N^{1/(2+ν)}`, the
  failures number `≤N^{1/3+b+1/2+o(1)} = o(N)`. ✓
* Nothing in §9.1 needs p to be polynomial in N (all divisor bounds are applied to `|c| ≤ N^{O(1)}`). The prefix argument
  is unchanged.

**Constants.**
* `log N log₂N ∼ θ log p log₂p` and `6·(7/4)·θ/π² → 21/(8π²√e) ≈ 0.1613`, against `3/(π²√e) ≈ 0.1844`.
* `(2+ν)log₂p log₃p` gives `21/π²` against `24/π²`.
* The parameter constraints are compatible: `1/(4√e) ≈ 0.152 < θ < 1/3`; `α > 3/4` is needed both for `N^{3/4+o(1)}=o(U)`
  and for `J_max<U`; `1−κ > ½`. The diagonal limit in α, θ and ν is legitimate because each bound is a limsup at fixed
  parameters. ✓

**Internal priority.** I ran `git grep` at `eaa7f0896` for `λ(p) ≤` and for `π²√e`/`log₂ p log₃ p` over all `*.md`. The best
repository λ bounds are the z86 ones (STATUS l.81, FRONTIER l.612, WAVES l.66); there is no intermediate improvement. External
priority was not checked, and the note makes no external priority claim.

## 4. Required and optional items

**Required, bookkeeping only (no mathematics changes):**
* **R1.** The §0 Review line ("§9 none, cross-review owed") has to be updated with this and the other §9 reviews. This report is a
  cross-lab review (author GPT-6.3 Astra), independent of the other Opus §9 review.
* **R2.** The STATUS replacement must keep "(unrefereed; deduction not formalized)" and "Lean-checked Dirichlet GRH" for
  (12), as STATUS l.81 has them. It must name ABH, Weil–Estermann, Burgess and Mertens for (11), and leave the
  arbitrary-q clause as is. The proposed STATUS delta already satisfies this except for the phrase "deduction not
  formalized".

**Optional:**
* **O1.** In §0, list the internal dependencies (`WILD` §2 transfer, `Z68_SIGN` Lemma 1) next to the published ones.
* **O2.** In §9.3, write "`≥½−log(β/((1−κ)θ))−o(1)`" and note that if `p^β ≤ N^{1−κ}` the tail sum is empty, so the
  bound is even better.
* **O3.** In §9.1, state explicitly that the inclusion–exclusion is exact without `(d,X)=1`, as checked above. The text's
  "after division by d … same congruence" is correct but terse.
* **O4.** §10 has no T1 line for §9. Suggested: "§9 is false at m² only through the sign supply (Jacobi symbol trivial
  on units; no Burgess/GRH negative X), the counting §9.1 being sign-free."
* **O5.** In §9.2, state that the implied constants in "≫N such X" are fixed along the sequence. This is implicit.

## 5. Independent replays (≤90 s each; scripts were in /tmp and are summarised here)

* **R-a.** For 12212 random coprime `(a,X)` with `X ≤ 10⁶`: `r(X/a) ≤ 1+Σ_{i even}c_i(a/X)` held with 0 violations, and
  the slack was always in {0,1}. For 5000 cases, `HJ(X/a)` reversed equals `HJ(X/a⁻¹)`, with 0 violations.
* **R-b.** For 1789 random glues (`N ≤ 200`, `p > N³` prime, `(X,Y)=1`) I built
  `reverse(HJ(X/X′)), b, HJ(Y/Y′)`. In every case the continuant was p, `HJ(p/A)` reproduced the word,
  `XA≡Y (p)` and `χ(A)=χ(X)χ(Y)`, with 0 failures. Both residues of p mod 4 occurred.
* **R-c.** Clipped Möbius, with `P=2·3·5`, `X ∈ [200,900] ∪ 30·[10,30]`, `U=X^{.85}` and `T ∈ {1,2,4}`, over 90 cases:
  the direct relaxed count (`gcd(k,n)` free of 2, 3, 5) equals `Σ μ(d)H_d(T)` exactly. In another 100 cases the
  even-digit count `≤ Σ μ(d)H_d(T)` always held.
* **R-d, sanity check only and not evidence for the asymptotics.** `X=2000011`, `U=X^{.8}`, mean over the short list of
  `#{even digits ≥T}` for `T=1,2,4,8,16`, and the truncated sum at 40:

  | sample | T=1 | T=2 | T=4 | T=8 | T=16 | truncated sum at 40 |
  |---|---|---|---|---|---|---|
  | full units (sample) | 6.098 | 3.688 | 1.940 | 0.979 | 0.480 | 31.08 |
  | generic p ≈ 10¹⁵ | 6.096 | 3.689 | 1.937 | 0.974 | 0.475 | 30.93 |
  | p ≡ 1 (X), violates (13) | 5.452 | 3.727 | 2.415 | 1.701 | 1.336 | 54.02 |
  | p ≡ 2/3 (X), violates (13) | 5.781 | 3.920 | 2.355 | 1.434 | 0.815 | 41.82 |

  The generic p matches the full average. The rows that violate (13) are inflated, which confirms that (13) is
  necessary. The short list is not automatically equidistributed.

## 6. Not checked

* The ABH theorems in the original paper: I relied on the repository quotation and the z86 audit of it.
* The Burgess, Estermann, PNT and explicit-formula statements, beyond standard forms.
* The GRH Lean artefacts.
* External literature priority.
* §§1–8 of GLUE, and the §10 table entries F1–F4 beyond logical consistency.
* The `WILD` §2 transfer and `Z68_SIGN` Lemma 1, beyond re-reading them and the R-b replay. Both were audited in z86.

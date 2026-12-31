# Hostile review of z135 EVERY (`f82b9d467:notes/z135/EVERY.md`)

Reviewer: Opus (Anthropic lab), independent of the Astra author. Inputs read: EVERY at `f82b9d467`, MESHES at `64ecc5467`,
the z78 WILD_ES §6 atom table (I1, I4, II1, II2 definitions) and SCARCITY §§0–1 (the shape of the per-x count `w(x)`). The diff
`f5a0ead89..f82b9d467` touches only `notes/z135/EVERY.md` for this lane. It adds no scripts and no data, so there is nothing
of the author's to replay.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are wording and gating fixes. I found no mathematical gap in §§1–5. The label stays
"PROVED rel. MESHES §§1–3 + listed inputs". Promotion to STATUS is **gated on MESHES's own cross-review**: MESHES says
"Review: none" at `64ecc5467`, and EVERY changes MESHES's pin choice and its step-5 probe list.

## 1. What I checked, line by line

**Parametrization, table (3)** (by hand, plus a numerical replay, §3 below).
* **Completeness.** Every solution is Type I or Type II. No denominator carries `p²`, since the p-adic valuations would not
  match. Type II: the p-free slot is `x<p/2` (because `2/p ≥` the p-part), `D=gcd`, `e=4x−p`, `(e,x)=1`, `a+b=ce`, `(c,ab)=1`
  gives `c|D`, `x=abd`.
* **`p∤c` in II.** `a+b≤ab+1≤x+1<p`. Correct.
* **Type I.** `p|4x−1` because `p∤Dab`. Then the same cancellation applies, and `p∤x` follows from `4x−1=pe`.
* **Identities.** `bk=pa+c`, `ek=4da²+1` and `4acd=(p+1/e)(a+b)/b ≤ 2p+2/e` all hold. In II, `(4acd−1)e=p+4a²d` holds.
* **II2 atom.** This is exactly z78's II2 atom (`f=4acd−1`, `p≡−4a²d`). It is a unit atom, and `p∤m` because `p∤4a²d`.
* **Bound `m≤8abd`.** It uses `c≤a+b≤2b`. Correct.

**§2, shifted exclusion (1).**
* **Below F.** `m<F≤f` with `m<T` means the atom is already a MESHES small condition, because `P⁺(m)≤m<f`. Correct.
* **Rankin estimate (2).** Correct: `Σ_{n>F, P⁺(n)≤y}1/n ≪ log y · exp(−log F/log y)`.
* **Multiplicity.** At most `τ₃((m+1)/4) ≤ τ(m+1)²`. The two divisor moments are separated by Cauchy. Correct.
* **Pin averaging.** This is the one genuinely new device relative to MESHES. Draw f and g uniformly from their dyad
  candidates, which number `≫F/log F` and `≫e^{L^d}/L^d`. Then `E[f·1_{f|m}] ≤ ω(m)·2F/#cand ≪ L^C`, and the same holds for g
  and for the product, by independence.
* **Why the averaging is legitimate.** (i) The MESHES (3) envelope bound does not depend on the D, P and ET lists, and the
  pinned multiplier is deterministic once the pins are fixed. So `E_pins E_path[...] ≤ Σ_m E_pins[r(m)]·(3)`. (ii) MESHES A
  holds for every admissible pin pair, so selecting one pair costs nothing. (iii) The selected pair does not depend on the
  sign prescription, because the majorant does not.
* **Correction to the note.** The pin averaging is genuinely needed: a single pin factor `f=e^{L^{a₀}}` would swamp the gain
  `e^{−L^{a₀−κ}}`. MESHES §5's device does not transfer, since it needs a smooth divisor of `m/r`, and here the smoothness sits
  on `m+1`.
* **Probes that are also small conditions** (`m≤T`, `P⁺(m)<f`). Harmless. On full avoidance, `1_C=0`, and the cost is still
  `≤1.01δ x_C`. The note says so.
* **Large range `M<m≤100X`.** `ρ−κ>s₁` holds: `ρ>4c₀` gives `ρ−κ>3c₀` because `c₀>κ`, and `ρ>3d₀` gives `ρ−κ>2d₀` because
  `d₀>κ`. Correct.
* **Margins.** `s₁<1−κ` is always achievable for `κ<1/4`, `λ<1/3`, since `3κ<1−κ` and `2λ<2/3<3/4`.

**§3, slots.**
* **Denominator exclusion.** At most `≪X L^C e^{−ξL^{1−κ}}` values of x. SCARCITY's `w(x)` second moment and Cauchy then
  bound the bad primes. The range `x≤10X ≤ 10p` is within SCARCITY's `x≤Cp`. Correct.
* **Type II.**
  * abd: immediate.
  * bcd: via `bd≥√(abd)>Z` with `bd|abd`. The note's wording is elliptic but correct: the smooth divisor lies in the p-free
    slot abd.
  * acd: via (1).
* **Type I.**
  * acd: immediate.
  * abd: via the I1 period `4ad<8X`. This is exactly z78's I1 atom (`p≡−k mod 4ad`, `k|4a²d+1`), and a unit atom.
  * bcd smooth gives `cd≤Z`, then `a>p/(4Z)`, then a q as in (5).
* **Small k.**
  * `kq|kb=4cda²−ka+c` (product, not lcm).
  * `(cd,k)=1` because `p=4acd−k` is prime and `cd<p`.
  * Root count: at `l|k` the discriminant `≡−16dc²` is a unit, so the roots lift by Hensel. At `l=2` the linear coefficient
    is odd. The remaining primes give `√gcd(q,Δ)`.
  * `kq≤A` needs `2ξ<.01`, which holds.
  * Gain: `exp(−ξL^{1−κ}+O(√L))`. This is a saving because `κ<1/2`.

**§4, balanced count (the substantive new step).** Checked by hand.
* **The matrix.** `det[[e,2ad],[2ad,dk]] = d(ek−4a²d) = d`, and the matrix is positive. It is a Gauss-reduced Q conjugated by
  an SL₂ matrix γ.
* **Reduction bounds.** For reduced Q, `αβ≤4d/3` and `Q≥(αx²+βy²)/2`, so the boxes hold, and `U₂V₁≍√(EK)=A√d`.
* **Box sizes.** `E<dA X^{.01}≍X^{1.01}/c` and `K<p`, so all four box sizes are `≤X^{.51}`.
* **Number of Q.** `≪√d τ^C L^C`. Correct.
* **Unit e.** e is a unit mod `dq`, because `(e,d)=1` from `ek=4da²+1`, and `(e,b)=1` from `a+b=ce` and `(a,b)=1`.
* **What (7) encodes.** Modulo d, (7) says `d|B(u,v)`. This is a real constraint on γ, even though it is automatic for the
  target matrix. Modulo q it gives `q|2b`. Given u mod m, the determinant leaves `v₀+λu`, and `Q(u)` being a unit fixes λ.
  Hence `≤m²` classes out of `≍m³`. **The `1/d` from the congruence cancels the `√d·√d` from the Q-count and from U₂V₁.**
  I verified the `≤m²` count by exhaustive enumeration (§3).
* **Small `|r|`.** `X^{.86}L` total. Correct, including `r=0`.
* **Large `|r|`.** `st≡rl₀−1 (mod nm)`, with at most n points mod H. The zero mode gives `U₂V₁/(nm²)`, and the sum over the
  class of r gives `L/m`.
* **Kloosterman bound.**
  * `gcd(B,H)|m`, because `B≡−1 mod n`.
  * The g-split gives g times `S(·,·;H/g)`.
  * At primes of n, `gcd(i+an,j′,p^{v_p(H)}) ≤ gcd(i,j,n)·p^{v_p(m)}`.
  * The note's `m³` is generous but correct.
* **Interval coefficients.** `≪1/|i|`, even when the interval exceeds H. The nonzero modes give
  `X^{o(1)}m^{3.5}(U₁^{1.5}+X^{.51}U₁^{.5}) ≤ X^{.766}`.
* **Totals.** The error per tuple is `m²·#Q·X^{.90} ≤ X^{.9007}`. Even multiplied by the `X^{4ξ}L²` tuples, this is `≪X^{.93}`
  and negligible. The main term `A L^C τ(d)^C/q`, summed over the parameters, gives `X L^C e^{−ξL^{1−κ}}`. Correct.

**§5, two primes.**
* **Common prime.** A unique `r>y` divides all three slots, so `r|d`.
* **Square exclusion.** Discarding x with a square divisor `≥X^{.5}` costs `O(X^{.75})` values of x and a power saving after
  Cauchy.
* **Exponent one.** For `ν≥2`, `r^{⌊ν/2⌋}≥r^{ν/3}≫(X/Z)^{1/3}>X^{.25}`, so `ν=1`. Hence `r∤ab` (II) and `r∤ac` (I).
* **Type II.** `ab≤Z`, so the II1 period `4ab` is y-smooth and `≤4Z`. MESHES excludes it through `100X`, via its probes and
  the large stage, not via T. Unit: e is odd and `e|a+b`, which is prime to ab.
* **Type I, `r|b`.** `r|ak−c` and `k≪Z²` force `ak=c`, then `a=1`, `c|p`, a contradiction. Correct.
* **Type I, `r∤b`.** b is smooth. The I4 exclusion forces `4ab>100X`, so `k≪Z²`. The progression count has
  `gcd(4ca²,kq)|4` (using `(ac,b)=(ac,k)=1`), and `X/(ac)≫kq`. Correct.

## 2. Plausible failure points stressed, and the outcome

1. **Pins divide the new probes.** Addressed by averaging over the pins (§1 above). The averaging is correct and needs no
   shared path.
2. **II2 versus smooth periods.** MESHES A cannot see `4acd−1` when only `4acd` is smooth. EVERY's (1) is the right fix, and
   the Comparison paragraph's claim is accurate.
3. **Large Type I slot bcd (`≍p²`).** It is not covered by the denominator exclusion when `bcd>10X`. §§3–4 handle it. When
   `bcd≤10X` the exclusion alone suffices; the note does not say so, which is harmless.
4. **Mod-d triviality of (7).** Not a gap: the condition constrains γ (see §1).
5. **§5 "smallest slot".** This is a **wording error**. In II the smallest reduced slot may be acd. In I with `e=1` it may be
   abd. Both of these are stripped p-multiples, to which the denominator exclusion does not apply. The proof in fact uses the
   p-free slot `≤p`: abd in II, acd in I. It is correct with that reading (fix F1).
6. **Labels and scope.** §0's `exp((log p)^κ)` is implied by the theorem's `y=exp((log 2X)^κ)`. The scope correctly states
   that the inputs are constructed, that the pins are chosen rather than prescribed, and that there is no supply or exception
   estimate. The screens are fine.

## 3. Replays (one process each, under `ulimit -v 1000000`, `timeout 45`, scratch from `mktemp -d`)

* **Parametrization.** I brute-forced 4490 ES solutions over all primes `5≤p<700`: 1275 Type II and 3215 Type I. For each I
  checked:
  * the decomposition and table (3);
  * pairwise coprimality, and `p∤a,b,c,d`;
  * II: `x<p/2`, `(4acd−1)e=p+4a²d`, `m≤8abd`, and the II1 divisibility;
  * I: (4), the bound on acd, the I1 and I4 divisibilities, `(k,cd)=1` and `kb=4cda²−ka+c`;
  * the matrix: `det=d`, a Gauss reduction with an explicit γ such that `γᵀQγ` reproduces the matrix, the box inequalities,
    (7) mod `db`, and `(e,db)=1`.

  All pass. (`k≡3 mod 4` holds only for `p≡1 mod 4`, as is implicit in the note.)
* **The `≤m²` class claim.** I enumerated all of `SL₂(ℤ/m)` for 4 reduced forms Q (`d=3,5`), with `q∈{1,2,3,4,7}` and
  `c∈{1,2,5}`. The count is always `≤m²`, with a maximum ratio of 0.8.

## 4. Not checked
* MESHES internals: the safe path, the projection bound (3), the weighted LLL and square minorants, the clean-scale transfer,
  and step 5's acceptance of extra probes (taken from MESHES's own text).
* The z79, z111 and z133 inputs.
* The SCARCITY/EXTREME second moment (cited).
* The Weil–Estermann constant (standard).
* Any literature or priority search.
* No numerical test is possible of the asymptotic exclusions themselves.

## 5. Required fixes
* **F1 (§5, "On the smallest slot x").** Replace it with "on the p-free slot `x≤p` (abd in II, acd in I)". Add that `ν_r(x)=1`
  gives `r∤ab` (resp. `r∤ac`).
* **F2 (§0 Label/Review).** State that MESHES at `64ecc5467` is itself unreviewed. State also that EVERY modifies MESHES's
  construction: it chooses the pins by averaging and adds probes at step 5. STATUS promotion is owed after a MESHES
  cross-review that covers those interfaces. Record this review.
* **F3 (§4, "By (5), e is a unit…").** Say explicitly that q divides b by (5). Say that (7) is equivalent to `d|2ad` and `q|2b`,
  and that the mod-d part is what makes `m²` rather than `q²·d³`.
* **F4 (§3, small k).** Note that `kq≤A` uses `2ξ<.01`. Note in Type I that `bcd≤10X` is already covered by the denominator
  exclusion.
* **F5 (§2).** Add one sentence on why averaging over the pins is needed: a single pin factor would exceed the Rankin gain.

## 6. Triage
**RECORD (internal), cross-review satisfied by this review for EVERY's own steps**, still subject to the MESHES gate in F2.

**STATUS delta.** The proposed one-sentence addition to the joint period/height row is acceptable within the cap. Keep
"selected p, constructed inputs, pins chosen".

**Recommendation.** Add a FRONTIER §4 screen line, a BARRIER-BROAD aspect: a universal construction whose output has a
y-smooth reduced slot, or exactly one prime above y, for `y=exp((log p)^κ)`, `κ<1/4`, fails at infinitely many primes
(EVERY §§1–5).

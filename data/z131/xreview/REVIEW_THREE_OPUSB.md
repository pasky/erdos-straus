# REVIEW_THREE_OPUSB — independent hostile review of `notes/z131/THREE.md` @ `4691c6d4f`

Reviewer: Claude Opus (cross-lab reviewer of Astra-authored work), z131 side agent `z131-rthreeb`. Internal review only, not refereed.

**Verdict: ACCEPT-WITH-FIXES.** This applies to THREE as a CONDITIONAL interface/assembly note. I checked the new application
(9) → (FR) → (H) → (B) → REACH (4) line by line against the pinned texts and found no mismatch of parameters, lengths,
roughness, profile sets, laws or exponents. I found no circular dependency. Nothing here is a CLAIMED proof of ES: there is
no payment at debt one, the final debt is `p^{.05+o(1)}`, and the scope says so. The required fixes concern labels, pins and
wording, not mathematics. The real risk is upstream. All six z131 notes this chain rests on (MESH, MANY, INTERSECT, REGISTER,
REACH, SIDESTEP) have `Review: none` at their pins. I find no review of them in any ref visible here, and I did **not** audit
their internal proofs (see §5).

Triage: agree **NULL for STATUS**. Suggested WAVES `+` line: "THREE: three strict whole-debt decreases through four
unrestricted minima at each large hard prime, CONDITIONAL on the unreviewed MESH/MANY/INTERSECT(1),(9)/REGISTER/SIDESTEP/REACH
stack, Dirichlet GRH and Hughes internals". Make no FRONTIER §7 change until the upstream stack has its own cross-lab reviews.

Sources read via `git show`: THREE `4691c6d4f`; MESH `dd56f954c`; MANY `889501821`; INTERSECT `22980de09` (all of it,
including the §6 star lemma and its corollary, and §§7–10); REGISTER `bb6b9af85`; REACH `8db1013c0`; SIDESTEP `c8f7eced4`;
WIDE `eab23f878` and `643c46606` (§§2,7 diffed); COVER and CHARGE §3 @ `4691c6d4f`. The `a0563abc2..4691c6d4f` range adds
no scripts or data for THREE; only the note changed (48 lines).

## 1. The new chain, checked link by link

### 1.1 INTERSECT (9) ⇒ SIDESTEP (FR) (the corollary of INTERSECT §6)
* **Lengths.** INTERSECT §6 has `exp(L/exp(3w^.98)) ≤ M ≤ exp(L/exp(.5w^.98))`, `x∈[p^.049,p^.051]` and `0<|ν|≤L`. These are
  identical to SIDESTEP §5. In SIDESTEP §7 one has `m=uP` with `exp(L/exp(2w^.98)) ≤ m ≤ L·exp(O(wL/exp(w^.98)))` (the
  upper-subinterval prime gives the lower bound). So every dyad `(M,2M]` meeting the support has `M≥m/2≥A`, and the upper
  end fits. With `ν=u−s`, `s,u∈(S/2,S]`, `S=L^.68`, we get `|ν|<L`. And `x≍X su = p^{.05}L^{O(1)}`. ✓
* **Marked primes.** 𝓛 is `[L^{10⁹}, exp(L/exp(w^.98))]` outside the bands. SIDESTEP's `M_g` has `C=10⁹` and
  `L^{1−η}=L/exp(w^.98)` at `η=w^{−.02}`, with the bands removed. ✓
* **Marks.** At r the mark classes are `t≡−u` (c≡0) and `t≡4su c_±−u` (`c_±²≡−4pg`): at most three. I checked by hand
  that they avoid 0 and `−ν`. `−u≢0` and `−u≢s−u` hold since `s,u<r`. `4suc−u≡0` iff `c≡1/(4s)` iff `r|1+64pgs²`.
  `4suc−u≡s−u` iff `c≡1/(4u)` iff `r|1+64pgu²`. Both are excluded for `s,u≤L`. ✓
* **Shared hits.** In (9), `t+ν=ah` and `t′+ν=bh`, and `r∈𝓛` does not divide ab (band primes). So `r|t+ν ⟺ r|h ⟺ r|t′+ν`:
  W really is common to both copies. In SIDESTEP, `t+ν=s·n_u`, and `r∤s` because `s≤L`. So W is the 𝓛-support of `n_u`. ✓
* **Coefficient class.** (FR) uses `F=α_m(C)ξ_a(C,W)·conj(α_{m′}(C′)ξ_b(C′,W))`. This depends only on
  `(m,m′,a,b,C,C′,W)`, which is exactly the dependence (9) allows. γ(h′) has been removed by Cauchy, and β, β′=conj β are
  1-bounded. Both SIDESTEP β's are supported on Z-rough k with `log Z=.05L/w²>(log x)^.95` eventually. ✓
* **Mean law.** Expanding the square, `Q_Y^mean` is exactly the raw-pair sum with the edge constant
  `𝔼_W[𝔼_{C|W}(αξ)·conj 𝔼_{C′|W}(αξ)]`, i.e. the synthetic law with C, C′ conditionally independent given a common W. I
  redid the per-prime total variation between this law and the independent law F₀ of (9):
  * P(W) is equal under both laws;
  * given a W-hit, the independent law has C or C′ hits with probability ≤6/r, giving a contribution `O(1/r²)`;
  * given no W-hit, the mark probabilities are `1/(r−1)` versus `1/r`, again `O(1/r²)`.

  The total is `O(∑_{r≥L^{10⁹}} r^{−2})=O(L^{−10⁹})` per edge. The absolute raw mass `xY L^{O(1)}` absorbs it against the
  `xY L^{−1000}` target. ✓ (The statements in THREE §2 bullet 2 and in the corollary are correct.)
* **Unmasked mean.** By Jensen, `Q_Y^mean ≤ 𝔼_{W,C} Q_Y(α(C),ξ(C,W))`. For fixed (C,W), α is an ordinary m-coefficient and
  `ξ_a` is a fixed function of a, so SIDESTEP (4) applies. ✓
* **Upper zeros.** In this application the ⌊w⌋ medium primes of `m/u` are 𝓛-primes dividing the upper coordinate, so the
  case of INTERSECT §8 actually occurs on every edge. I checked that at `r|m` the real data are consistent with the
  deletion rule. There `t≡0`, so `c≡1/(4s)`: no c- or F-mark is hit (exclusion of `1+64pgs²`), and W is empty (`ν≢0`).
  Only `t′`-marks can occur, and those edges are deleted at cost `O(L·L^{−10⁸})`. ✓

### 1.2 (FR) ⇒ (H) (SIDESTEP §7, single convention)
* **Factorization.** `mk=u n_s` and `mk+ν=s n_u=ah′`. On unit k-classes mod 4su, the condition `mk≡−u (4su)` gives
  integral c and `u|m`. `s|h′` is then automatic. Uniqueness holds because k is Z-rough while every prime of P lies in
  `(S,Z]`. The band primes satisfy `exp(e^{w^.7})>S=e^{.68w}`, and the medium primes satisfy `≤exp(L/e^{w^.98})<Z`. ✓
* **What each coefficient reads.** The sign tests `λ_e(r)` at r | m/u (medium and band primes) need e. e is the subset
  product of the first `min(vw,⌊.9w⌋)` M-primes of c, which C records by prime and class (`t≡−u`). So they lie in α_m(C).
  The u-side tests at `r|a` and at `r∈W` lie in ξ_a(C,W). The cell Φ (F_g block counts and v) is a function of C, hence
  in α. Everything that needs h′ (the u-side counts, exponent one, upper subinterval, the rough/prime cofactor, χ(h′/s),
  I_u) lies in γ(h′). γ is not needed to see W. ✓
* **Twist split.** `χ(n_s)=χ(m/u)χ(k)` and `χ(n_u)=χ(a)χ(h′/s)`. So the four cross terms use exactly the two §5 β's
  (`P₁−Λ_Z` and `χP₁`, both 1-bounded after `/L`). Perron height `x⁴` is within `|τ|≤x⁵`, and the unit class mod
  `4su≤L^{10}` is fine. ✓
* **Bookkeeping.**
  * Cauchy: `(x/Y)^{1/2}·(xY L^{−1000})^{1/2}=xL^{−500}`.
  * Losses: `L^{30}`, `R²≤L^{2·.9ℓ}<L^{1.25}`, and `x/|V|≪L^{1.36}`.
  * Each pair is then `≪L^{−100}`. Summed over `S²=L^{1.36}` pairs this sits inside the `O(L^{−10})` slack of (H), even
    where `π` is tiny (`𝒟(100)≈361`). ✓

### 1.3 (H) ⇒ (B) (SIDESTEP §§1–3) ⇒ REACH (4)
* **Implication.** A_s+E_s>0 forces k prime and `χ(n_s)=−1`. Then `(−p/n_s)=−χ(n_s)=1`, since `n_s≡3 (4)` and `p≡1 (4)`.
  Also `(e/n_s)=1` by reciprocity for odd `e|c`: `n_s≡−1 mod r` for `r|e`. Every factor of P splits, so k splits. ✓
  Replay: random Jacobi checks, 1763 cases.
* **Exponent.** `𝒟(v)+vℓ≥1/2`, with the minimum exactly at `v=1/2`. `.9ℓ=.6238>.5`. The saving beyond I is
  `.5−(ℓ−.68)−.07=.41685>.405`. The additive `O(XL^{−7})` is below `XL^{−I−.405}` for `I≤1.8`. ✓
* **Profile sets.**
  * The SIDESTEP cell is exactly REACH (B)'s: growing partition `N=⌈w^.1⌉` on `[0,1−η]`, `I≤1.80`, `∑hwt_i≤100w`,
    `.2≤v≤100`.
  * `M_g` omits the K bands (`O(w^.3)` reciprocal mass) and the `O(L²)` factors of `1+64pgs²` (`o(1)` mass). Both are
    within REACH's `w^.4` deletion allowance and fixed before c varies.
  * MESH's M and MANY's 𝓜* use the same range and partition at `g₀=1`. ✓
* **Counts.**
  * Launch: `(X/D)L^{−𝒟(2)−o(1)}=XL^{−.390294…}`. The loss is `XL^{−.399}`: a `.405` profile saving, Δ≤I, a sum over the
    `2^d=L^{o(1)}` divisors g|D, and `I−Δ≥(I−1)/2>.40` for I>1.8.
  * Distinct c: `.390294+1.40=1.7903<1.80`, using Δ≤(I+1)/2. The inequalities `tℓ−1≤𝒟(t)` and `2(tℓ−1)≤𝒟(t)+1`
    (equality at 2 and 4) were replayed.
  * COVER: `.995ℓ=.68968>.686`. The z-window: `N′L^{−.686}≤2XL^{−.006}<XL^{−.005}`, and `N′≥XL^{.68}/2>2XL^{−.005}`. ✓
* **Lift algebra.** I replayed the lift `R=4F−1`, `u=(F/a)y`, `k=(p+4au²)/R` on 300 random small cases with `p` in the six
  classes mod 840: integrality, `k≡3 (4)`, `a|x`, `k|p+4au²`, `gcd(u,x/a)=F/a` (credit F, debt y). All passed. I checked
  the CHARGE (2) inputs `Gu²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `y≤p^{.05+o(1)}` by hand. ✓

### 1.4 The first two moves (MESH + MANY ⇒ REACH (A))
* **MESH.** MESH §1 explicitly allows `g₀=1` with B a product of `⌊.002w/log w⌋` primes in `(w²,2w²]` and B|b
  (`B≤L^.01`). This is the same D as REACH/THREE, and it lies inside MANY's `[w²,2w³]`, `D≤L^.007`.
* **MANY's (H) in range.** MANY (H) fits INTERSECT (1):
  * `4suB, g≤L^{10}`;
  * `M,N′≥x^{1/(2w²)}` (m≥X^.18/2, k≥Z₀/2);
  * twist `(−pg/k)`;
  * multiplicative ξ;
  * three marks avoiding `0,−ν` via the `1+64ps²` exclusions;
  * 𝓜* range with `C≥10⁹`.
* **Deletion budget.** MANY's failure weight `2^{−2d/3+o(d)}+O(L^{−2+o(1)})` is within MESH (4)'s `exp(−c d_*)` budget,
  with the same d. MANY's `z=2^{w−d/3}≤L`, so `s≤L` as REACH (5) needs. ✓

### 1.5 Circularity
None found:
* INTERSECT §§6–10 use only INTERSECT §§2,4, Hughes raw machinery (Lemmas 27, 31, 35, (8.4)–(8.11)) and WIDE §2.2.
  SIDESTEP is cited only to *state* (FR).
* SIDESTEP §5 (4) uses INTERSECT §2 (unmasked), REGISTER §2 and WIDE §§2,7. It does not use INTERSECT §6.
* REACH (5) uses MESH §§3–4 and COSINE §4, not SIDESTEP.

## 2. Required fixes (by location)

1. **§0 Label: close the dependency list.** "in particular … and the indicated input stack" is open-ended. List with pins
   and sections:
   * MESH §§1–5 `dd56f954c`;
   * MANY §§1–6 `889501821`;
   * INTERSECT §1 (1) and §§6–10 (9) `22980de09`;
   * **REGISTER §2 `bb6b9af85`** (missing from THREE altogether; SIDESTEP (4) uses it for arbitrary ξ);
   * SIDESTEP §§1–3, 5–7 `c8f7eced4`;
   * REACH §§1–3 `8db1013c0` (including (5) via MESH §§3–4 and COSINE §4 (7));
   * COVER §§1–2;
   * CHARGE §3;
   * SIEVE §2.1, CORREL §§2–3, WIDE §§2,7 and COUNT §2.

   Also state plainly that **none of MESH, MANY, INTERSECT, REGISTER, REACH, SIDESTEP has an independent review** at
   these pins. (Remark: ξ_a(C,W) is in fact multiplicative in a, up to an a-independent factor: `∏_{r|a}1[λ_f(r)=1]·χ(a)`.
   So the REGISTER §2 dependency may be avoidable, but as written it is used.)
2. **§2 bullet 1: explain the INTERSECT re-pin.** MANY §0 and REACH §0 pin INTERSECT `23d29bcd8`, which predates the §3
   local-count correction made at `92b2e8b0c`. THREE silently uses `22980de09`. Say why. I verified by diff that the §1
   statement (1) is unchanged across `23d29bcd8..22980de09`. Ask that the MANY/REACH §0 pins be updated at integration.
3. **§2: record pin drift.** SIDESTEP and INTERSECT cite WIDE `643c46606`. The reviewed WIDE `eab23f878` changed the §2.3
   arc width to `O(T/(|ν|Y))`, which is harmless at `|ν|≤L` (a fixed log power). SIDESTEP cites REACH `454061169`;
   §§1–3 are identical at `8db1013c0`, which only adds §4 (verified). Note both facts.
4. **Links.** At `4691c6d4f` the relative links to MESH/MANY/INTERSECT/REACH/SIDESTEP `.md` point to files absent from that
   tree. Integrate the notes, or mark the links as pinned off-branch.
5. **§2 last bullet: wording.** Change "summing … over `2^d=L^{o(1)}` corrections" to "over the `2^d` divisors `g|D`".
   SIDESTEP's terminal corrections e number `2^{min(vw,⌊.9w⌋)}` (up to `L^{.62}`), which is not `L^{o(1)}`. Flag the
   d/R collisions as well: THREE's d versus SIDESTEP §1's d, and SIDESTEP's `R=2^d` versus INTERSECT's
   `R=⌈exp(w^.86)⌉`.
6. **§2 bullet 2: uniformity.** Add one sentence saying (9) is used uniformly in ν, the (s,u,g)-dependent marks, F, β and Y.
   INTERSECT asserts this ("error absolute in the mask"). SIDESTEP §7 sums `L^{O(1)}` such instances.
7. **§0 Result.** Name "the two marked determinant estimates" explicitly as INTERSECT (1) and (9). At integration, the
   SIDESTEP §0 ("(FR) … CONDITIONAL", "We do not infer (FR)") and REACH §0 ("CONDITIONAL on (B)") labels should point to
   the INTERSECT §6 corollary and THREE. Upgrades go through export after review.

## 3. Debate and challenges (not blocking)
* **Is (9) too strong to be true?** For fixed (m,m′,a,b) the pairs (k,k′) lie on a 1-dimensional progression. With
  β=β′=prime weights, (9) would then say something twin-prime-like about the residues of that progression, which is
  hopeless pointwise. It is plausible only on average over the raw pairs, through the operator norm. That is exactly how
  §§7–9 argue: they use fixed-coordinate filtered degrees and a one-coordinate Doob/Schur bound, with no β-cancellation
  needed once the mean is centred. This structure matches INTERSECT (2)'s "no weighted major arcs". The whole third move
  rests on (9) holding for **arbitrary** 1-bounded rough β. A falsification attempt should therefore aim at §§7–8 (shear
  invariance of the goodness and enlarged-degree tests, and the ratio filter bound at exceptional classes).
* **Upper zeros are generic here.** In MANY's application they are rare. In SIDESTEP's, `r|m` happens at about w primes
  on every edge. §8 handles this through deletions plus the `O(L·L^{−10⁹})` TV aggregate. I checked consistency with the
  real data (§1.1 above) but not the §7 degree bound used to charge the deletions.
* **Why the anchor-free Single convention.** SIDESTEP §4 explained that it was blocked because INTERSECT §5 fails at short
  m (`B log max𝓛 ≫ log M`). §10 sidesteps this by equidistributing over the shear `l∈[1,x^.2]` instead of over m, and
  `B log max𝓛=10⁸w e^{w^.86}L e^{−w^.98}=o(log x)`. I checked this arithmetic, and it is the crux of the new length range.
* **Margins.** The margins are thin but honest: `.399` versus `.3903`, `1.7903` versus `1.80`, `.6897` versus `.686`.
  Everything is asymptotic with an astronomically large onset. THREE says "numerically vacuous", which is correct.

## 4. Screens, label and scope
F1–F4 are present and correct in spirit. The fixed-p, near-square and no-tied-divisor caveats are stated. The scope
(selected levels, exhibited minimizer, no minimum over levels, no debt one, no ES) matches REACH (4) exactly. The
CONDITIONAL label is appropriate once fix 1 closes the list.

## 5. Coverage
**Checked by hand:**
* every interface item in §1 above;
* all numeric constants (replayed in a uv script, <1 s);
* the Type II lift identity (300 random cases) and the reciprocity sign (1763 cases);
* the TV computation behind the corollary;
* the diffs INTERSECT `23d29bcd8..22980de09`, REACH `454061169..8db1013c0`, and WIDE §§2,7 `643c46606..eab23f878`;
* mark avoidance, the factorization uniqueness ranges, and the length/roughness/height compatibilities.

Scratch dir: `/tmp/three_chk.vDfx`, scripts `chk.py` and `rec.py`, run under `ulimit -v 1e6` and `timeout 80`.

**Not checked (relied on as stated):**
* the internal proofs of INTERSECT §§2–5 and §§7–10 (star degree moments, Lemma 35 at length M, shear invariance,
  §10 boundary count);
* SIDESTEP §5 (4) at short M (minor-arc length changes, the prime-minus-rough major arcs);
* SIDESTEP §§2–3 moment transfers;
* REGISTER §2;
* REACH (5)–(7) and its MESH §4 adaptation;
* MESH §§2–5, MANY §§2–6, COVER and CHARGE (beyond the input inequalities), COSINE (7);
* Hughes's paper itself, GRH inputs and priority.

No asymptotic simulation was run.

# REVIEW — z132 STAR at `a667c1ed1` (independent hostile review, Opus, "B")

Reviewed: `git show a667c1ed1:notes/z132/STAR.md` (135 lines). `git diff 471e59584..a667c1ed1` touches only this note:
there are no scripts or data to replay. Inputs read at `471e59584`: z131 THREE (all), SIDESTEP (all), REACH (all),
INTERSECT §§0,4,6–10. INTERSECT has not changed since its cited pin `1b266c1ea`. SIDESTEP has changed since `c8f7eced4`,
but only by renaming (H)→(SM), adding review lines and adding Assessment paragraphs; §§5–7 have the same content.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the deltas STAR makes to the z131 stack. There is no
CLAIMED proof of ES. Labels and scope are honest. Triage **NULL** for STATUS agreed; STATUS delta none agreed. The
required fixes are about form, quantifiers and labels. One of them (F1) is a quantifier statement that is currently
misleading in the *weak* direction.

## 1. What STAR claims and what it actually adds

At this pin, SIDESTEP §7 already gives `|𝔼 1_Φ E_s E_u| ≪ L^−100` for each pair. So SIDESTEP's `.07` allowance in (SM)
was unused slack. STAR spends that slack on a selector:
* the kept set at label s must contain a fraction `≥L^−.035` of the pilot-compatible indices;
* Chebyshev then loses `L^{2·.035}=L^{.07}`;
* the (B) margin `.41685…−.405` stays exactly as in SIDESTEP/THREE (replayed: `.5−(ℓ−.68)−.07=.416853`).

The two new ingredients are:
* (a) the extension of INTERSECT (9) to `A₀≈4L^.68` marks on `M₀` and `A₁` marks on `M₁`, with separate degree budgets
  (§2);
* (b) the pointwise selector comparison (2) and the moment bookkeeping (3)–(5) (§4).

Everything else is a re-run of SIDESTEP/REACH/THREE.

## 2. Line-by-line findings

### 2.1 Pilot information legality (§§1,3)

**OK.** I checked every piece of data the selector reads against where the proof encodes it.

* **Other labels j at pilot primes.** `r|n_j=4cj−1 ⟺ c≡(4j)^{-1} ⟺ t=4suc−u≡su/j−u (mod r)`.
  * The class is ≠0 (else j=s) and ≠−ν (else j=u), because `r>S≥j`.
  * Classes are mutually distinct for distinct j.
  * They are disjoint from the c and F classes, by the exclusion of the factors of `1+64pgj²` (j≤L, and `S=L^.68≤L`).
  * Count `≤|𝒮|+3<A₀`. ✓
* **Pilot list of s.** It is `{r∈M₀ : r|t}`, i.e. the class 0, which (9) forbids as a mark. STAR correctly reads it
  through `m″=uP`: k is Z-rough on both β supports, and `u≤S<L^{10⁹}`. ✓
* **Pilot list of u.** It is `W∩M₀`, because `t+ν=s n_u` and `r∤s`. ✓
* **Placement of the selector decisions.** Both decisions `1[σ∈K_s]`, `1[τ∈K_u]` are functions of `(m″,C,W)`. Placing
  them in `α_{m″}(C,W)` is legitimate:
  * (9) allows arbitrary `F_{m,m′,a,b}(C,C′,W)`;
  * at fixed synthetic `(C,W)`, α is an ordinary bounded coefficient of `m″`, so Jensen + SIDESTEP (4) goes through
    unchanged;
  * γ stays blind to the records.

  The warning that the records must not go into γ is correct (cf. SIDESTEP §4, third bullet).
* **What the selector does not see.** It never sees:
  * late (`M₁`) label primes;
  * band primes;
  * primes ≤S;
  * giant cofactors;
  * exponents;
  * b.

  This matches §1's list. So in the model, the remaining late/band digits of label s are independent of the kept set.
  That is the heart of (2).
* **Why `exp(L^.28)`.** The pilot ceiling is forced by two cost bounds being o(L):
  * `B₀ L^.28 = L^{.96+o(1)}` (§2 expansion);
  * `L^.70·L^.28 = L^.98` (§4 unsigned transfer).

  The pilot arrays fix c modulo a number `X^{o(1)}`, so the information is legal for equidistribution. ✓

### 2.2 The (9) extension (§2)

**OK at the rigour level of INTERSECT §§6–10, which I did not re-prove.** I went through every place in §§6–10 where the
mark count enters:

| step | original | with A marks | status |
|---|---|---|---|
| §7 vertex deletions / filter family | independent of marks (any nontrivial affine congruence; family size `exp(o(R))`) | unchanged | ✓ |
| §8 upper zeros | ≤3 ratio filters per prime factor | `O(L·A)` filters × `L^−10⁸` | ✓ |
| §8 hit probability | `7/r` | `(2A+1)/r` | ✓ |
| §8 fixed-digit hit degree | `7L^−10⁸` | `(2A+1)L^−10⁸` (union of filters) | ✓ |
| §8 mean comparison | `O(1/r²)` + ≤3 ratio classes | `O(A²/r²)` + ≤A² ratio classes `b/a≡(C_j+ν)/(C_i+ν)`, at most A coincident pairs per edge in one class, hence `O(A/r)` | ✓ |
| §8 row sums | — | `≲A³L^{−10⁸}w + L A² L^{−10⁹}` | ✓ |
| (11) first factor | `14/r` | `O(A/r)`, giving `L w A` | ✓ |
| (11) sector inequality | B | `B₀+B₁ ≤ L^.69` | ✓ |
| compressed norm | — | `((LwA₀+(B₀+B₁)δ)(B₀+B₁)δ)^{1/2} ≈ L^{−5·10⁷}` | ✓ |
| (8)-analog | — | per-path probability sum `2R_*(2A_i+1)·∑_{M_i}1/r ≤ 12R_*wA_i`; log coefficient per `R_*wA_i` is `10⁹ log(9/1000)+48000 ≈ −4.71·10⁹` (replayed), so `≤L^{−10⁷R_*}` | ✓ |
| conditional-on-W law | — | variation `O(A/r²)` | ✓ |

**Two-group truncation.**
* The error `Z₀+Z₁+Z₀Z₁` follows from `T₀T₁f−f=(T₀−1)T₁f+(T₁−1)f`, with `|T₁f|≤1+Z₁` and `Z₁` invariant under group-0
  erasures. ✓
* I replayed it on 600 random toy functions (3 configurations, up to 8 primes, up to 3 classes): the bound held, with
  worst ratio `0.39`.
* `(1−Π)` kills the two-degree polynomial for the product projection. ✓

**§10 shear transfer.**
* Log cost: `B₀L^.28+B₁L/exp(w^.98)=o(L)` (also with `A₁=exp(w^.9)`, which gives `L·exp(w^.86+w^.9−w^.98)`).
* Per-class error is `O(x^−.2)` whatever the size of the modulus, so term count `x^{o(1)}` suffices. ✓
* "No new large modulus in Lemma 35" is correct. The §7 star transfer is mark-free.

### 2.3 Unsigned law and (2) (§4)

**OK.**

**Group 1 (pilot primes).**
* Hit mass `≈(S/2+3)·.28w=O(wL^.68)`, cut `T=⌈L^.70⌉`.
* `(3e·O(wL^.68)/T)^T` decays super-polynomially. ✓
* Terms and moduli: `exp(O(L^.98))=X^{o(1)}`. ✓

**Group 2.**
* Cut `w^{3/2}`, log cost `w^{3/2}·.05L/w²=o(L)`. ✓

**Separating labels.**
* Total-variation cost `O(S²/r²)` at pilot primes, summed `≤S²L^{−10⁹}`. ✓
* No-hit ratio `1+O(1/S)` above S. ✓

**(2), the Stirling exponents.**
* Exact count `tw` on mass `tw` at split density 1/2 gives `L^{−tℓ}`. I replayed this for t = .28, .72 and 1.
* The exact pilot/late split costs only `w^{−O(1)}`.
* The late remainder `L^{−.72ℓ+o(1)}` is uniform in e: each single twist retains p.

Two side checks:
* Conditioning on c's late list removes mass `≤100w/L^{10⁹}`.
* The upper-subinterval miss probability is `exp(−w^.98)`, a failure probability and not a loss.

So `D_s ≥ (|K_s|/|Comp_s|)L^{−o(1)}D_s^* ≥ L^{−.035−o(1)}D_s^*` pointwise. ✓

**(3).**
* Diagonal: `A_s≤A_s^*` and `a≤L^{−.1ℓ}≤1`, giving `π a(1+a)` per s.
* Off-diagonal: |Cov| `≤O(1/S)D_s^*D_u^*`.
* Signed off-diagonal: `S²·L^{−100}`.
* `|E_s|≪w²A_s^*`, from `log k/c_Z≍w²`.

All ✓. The main-term chain (4) → starred (3) → (2) → selected (3) → Chebyshev gives `π L^{.07+o(1)}/(Sa)`. I
replayed `Sa≥L^{.68−.8ℓ}=L^{.1255}`. ✓

**Implication and lock.**
* `(e/n_s)=1`, `(−p/n_s)=(−1)·χ(n_s)=1`, so k splits. I replayed this on 9,975 random instances with p in the hard
  classes.
* The lift `G=e`, `U=(cs/e)z`, `k_*=(p+4eU²)/n_s` gives `k_*≡3 (4)`, `e|x`, debt z and credit cs. I replayed 600 toy
  lifts. ✓

### 2.4 §5 obstruction

**OK as stated.** I replayed T=1..39:
* distinct nonzero F₂-linear forms are pairwise independent;
* `P(x=0)=2^{−⌈log₂(T+1)⌉}≥1/(2(T+1))`.

The construction is elementary and PROVED. Its relevance is Assessment. The disclaimer ("not a model enforcing one fixed
character…") is appropriate.

## 3. Challenges and required fixes (by location)

* **F1 (Scope; §1 last paragraph). Quantifier.** "One selector specified before sampling, not simultaneous against every
  selector" and "Nothing asserts the conclusion for a retrospectively chosen family of rules" are misleading.
  * Every estimate used is uniform over admissible rules: (9), the subset inversion, and (2) pointwise. Rules may depend
    on p,g.
  * So the proof gives one onset `p₀` with ∀p≥p₀ ∀ admissible rule ∃ lifts with a kept e.
  * What is *not* given is:
    * one lift whose e is kept by all rules at once;
    * any rule reading data outside §1's list (late or band label primes, primes ≤S, exponents, b, cofactors, c itself).

  State this. Alternatively, if non-uniform onset is intended, say where uniformity fails (I found nowhere).
* **F2 (§1 "Keep any subset…").** Say that K_s is a subset of the compatible indices, or that incompatible indices are
  irrelevant because `M_{se}=0`. Also require the fraction property on **every** input array, including
  synthetic/independent-model arrays. (2) is evaluated in the model, so "e.g. keep all compatible indices" should not
  read as optional.
* **F3 (§1 conclusion vs §§3–4). Letter clash.** u is used for:
  * the second multiplier (`(bu,c)`, `u≤L`);
  * the second label in 𝒮 (§§3–4);
  * and U is the lift root.

  Rename the multiplier, e.g. back to THREE's s, with j for the label.
* **F4 (§2 "slowly growing number of extra labels … full medium range").** `A₁=exp(w^.90)` on `M₁` is unused: §3 adds
  no marks on `M₁`. Mark it as unused generality, or drop it. It is not reviewed by any application.
* **F5 (§0 Label).** Give per-section labels:
  * §2: CONDITIONAL, as a re-run of INTERSECT §§6–10 internals, not an invocation;
  * §§3–4: CONDITIONAL on §2 and the SIDESTEP §§5,7 inputs;
  * §5: construction PROVED (elementary), interpretation Assessment.
* **F6 (§4 off-diagonal).** Say explicitly that the impossible simultaneous hit at one prime contributes `O(m²/L^{10⁹})`
  relative to the covariance, beside the `O(1/S)` no-hit ratio.
* **F7 (§0 Review).** Update when reviews land. Note that the SIDESTEP text at `471e59584` postdates its reviewed pin
  `c8f7eced4`. The change is a rename only and §§5–7 are unchanged in content, but THREE cites `c8f7eced4`.

### Challenge, not a fix

The selector gains nothing on `M₁`: per label it keeps `≥L^{−.035}` of the indices compatible at about `.28w` pilot
primes. So it cannot force a common e across many labels. Coordinating e across ≥3 labels would need either a third
signed label or tail bounds beyond second moments, which §5 shows the moment model cannot give. The note says this
honestly (Scope: "two signed offsets, not three"; "does not imply most pilot-compatible e work").

## 4. Coverage

**Checked by hand:**
* STAR §§0–5 line by line;
* every mark-count dependence in INTERSECT §§6–10;
* the SIDESTEP §§1–3,7 interfaces;
* the REACH §3 lock.

**Replayed** (uv, `ulimit -v 2e6`, one process, under 90 s, scratch `mktemp -d`):
* reciprocity implication (9,975 instances);
* lift arithmetic (600 toy lifts);
* two-group truncation bound (600 toy functions);
* §5 pairwise-independence construction (T≤39);
* exponent arithmetic: `.41685`, `.1255`, `.6238`, the (8)-analog coefficient and the Stirling exponents.

**Not checked:**
* the proofs of INTERSECT §§6–10 themselves;
* SIDESTEP (4) arcs;
* Hughes internals, GRH and the Lean check;
* MANY/MESH (A), COVER and REACH (5);
* anything at actual asymptotic scale (numerically vacuous);
* THREE's composition beyond the changed (B) margin.

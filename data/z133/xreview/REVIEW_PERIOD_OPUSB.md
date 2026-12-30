# Hostile cross-lab review B — z133 PERIOD §§4–8 (`notes/z133/PERIOD.md` at 7e13fd711)

Reviewer: Claude Opus (side agent z133-rperiodb). Author: Astra. Scope: `git diff a22b91b54..7e13fd711`. The diff
touches only `notes/z133/PERIOD.md`: +168/−3, i.e. the new §0 and the new §§5–8. §§1–3 are unchanged since
`REVIEW_PERIOD_OPUS.md`. The commit has **no scripts or data**, so every PROVED claim is a hand proof. I checked them by
hand and by three small local replays of my own (`mktemp -d`, uv, `ulimit -v 2000000`, one process, each run under 2 s;
§2 below).

**Verdict: ACCEPT-WITH-FIXES.**
* Theorem P, formula (6), the Corollary (7) and Theorem Z check out line by line. That covers the arithmetic, the
  power-cost bookkeeping and the exponent ranges.
* I found no mathematical error and no overclaim about ES.
* The fixes are about interpretation, scope and form:
  * the window is cusp-degenerate, so the falsifier's reach must be stated;
  * the asymptotic range of Theorem Z is astronomically large;
  * four required fixes from the first review are still unapplied;
  * notation clashes.
* **No CLAIMED proof. No major flaw.** Triage: agree with BARRIER-SCOPED / NULL for ES, STATUS delta none.

## 1. Line-by-line check (hand)

### §5 setup (d=1, H=√p, T=p^{1/4}, R=p/(ET))
* At z_Q: y=√p/A and e^{−t}=A/√p. So `W=V(EA/p)`, which gives A∈(p/E,2p/E). ✔
* a=(A+1)/(4c) lies in (T/8,T/2), B=2a≍T, e=C=(p+B²)/A∈(E/2,E) at a hit, and b=ce−a≍p^{3/4}. ✔
* x=ab=(p+e)/4 and the 4/p identity: re-derived. ✔
* `e≡3 (4)` is forced by `A≡3 (4)`, B even and p≡1 (4). ✔
* Weights are at most sup V, so there is no amplification per hit. ✔

### §5.1 projection and unfolding
* 𝒜 is Γ(2)-stable. I checked this directly: α²≡1 (8), and 2αγB≡0 and γ²C≡0 (4) for γ even. ✔
* Averaging P_q f_q over Γ(2M)/Γ(lcm(4cq,2M)) replaces the mark (5) by its orbit probability. This is a bijection on 𝒜,
  with no equidistribution input. ✔
* The archimedean seed is evaluated at the transformed matrix. r_c(z_Q) equals B/2−(A+1)/(4c) as a real number for
  every Q∈𝒜. ✔
* The 2-adic accounting is right: 4|2cB−A−1 holds automatically on 𝒜, so the total probability is ∏D_ℓ/(cq). ✔
* Over F_ℓ there are ℓ²+ℓχ_ℓ determinant-p forms, and the SL₂ orbit has size |SL₂|/|SO|=ℓ(ℓ+χ). So the action is
  transitive. ✔ Uniformity of lifts was replayed numerically (§2a).
* At 2:
  * ν=0: A is uniform in 3 mod 4 and B uniform even. ✔
  * ν≥1: A is fixed mod 2^{ν+2} and B mod 2^{ν+1}, and is otherwise uniform. α²A fills the class because
    (1+2^{ν+1}s)²≡1+2^{ν+2}s mod 2^{ν+3}. ✔
  * D₂=2^h·1[…] with h=min(ν,i+j). ✔

### §5.2 local factors
All hand-derived.
* i≥1, ν=0: D_ℓ=1/(1+χ/ℓ). ✔
* i=0, j≥1: count the solutions of A·C′≡N mod ℓ^j with C′=4c²C−A−2. This gives
  (k+1)(1−r) for v(N)=k<j and j(1−r)+1 for ℓ^j|N. ✔
* d_{ℓ,0}=1−χ/(ℓ(ℓ+χ)). ✔
* d_{ℓ,j≥1}: the numerator telescopes to 1+r²+χr. So d_{ℓ,j≥1}=b_{ℓ,0}=1+1/(ℓ(ℓ+χ)) for every j≥1. ✔
* ν≥1, j≥ν: the c-average is ℓ^k·1[ℓ^k|A+1] with k=min(ν,v_ℓ(B)). I checked the generic case and the exceptional
  ℓ|A case (B is a unit there, so k=0 and the mean is 1). Averaging over B gives b_{ℓ,ν}. ✔
* At 2, e(A+1)/4=x+(B/2)², which gives b_{2,ν}. ✔

### (6)
* The λ are local first differences in j. Away from M the only nonzero one is d_{ℓ,1}−d_{ℓ,0}=(1+χ)/(ℓ(ℓ+χ))=O(ℓ^{−2}).
* At ℓ|M the differences stop at ν. So Σ|λ(m)|m^{1−η}≪M^{1−η+o(1)}, which is even better than the stated M^{1+η}.
* Σλ=∏d_{ℓ,∞}=𝔅. ✔

### §6, completing the periods
* **Support.** V forces |B|≤7√p. On that range (A+1)/(4c)≤T/2, so |s|<1 forces |B|≤2H+T≤3H. ✔
* **Second branch.** The other root branch B≈2ce would need A≈4c²e≫p/E, so V kills it. The note says "at its endpoints
  |s|>1"; the real reason the branch is excluded is V. Harmless.
* **Range of e.** E/3≤e≤20E (the true range is (E/2,10E)). ✔
* **Poisson in B.** The seed has B-derivatives O(T^{−j}): V_q≤T, ds/dB≈1/(2H), and d(AE/p)/dB=O(1/H).
* **Periodicity.** The coefficient depends only on B mod 2eM. For odd ℓ|e it needs ν+v_ℓ(e) digits; at 2 it needs
  B mod 2^{ν+1}. ✔
* **Poisson error.** Since 2eM/T≤40p^{−σ}, the error is O_N(p^{−N}). ✔
* **c-sum.** Total variation on each class mod K=[M,q] costs O(K/R), and the nonnegative coefficients keep this
  O(p^ε K/R). Summing over g with |g(m)|≪m^{−1+η} adds a factor p^{o(1)}. The tail m>2R is negligible. ✔
* **Accumulated cost.** (H/Z)·Σ_{q≤2T}q^{−1}·Mq/R≍T·2T·ME/T³=2ME/T. ✔
* **Jacobian.** dB=2H ds/(1−B/(ce)). ✔
* **Constants.** The prefactor chain is (1/Z)(1/cq)(ρ/2e)·2H·(T F(q/T))/q·…. It collapses to
  (H/(ZT))·I_w=1·(1+O(T^{−N})), and Σ_c U(c/R)/c→I_U. ✔
* **The function F.**
  * F(0)=−2G(0)I_w after the substitution s=xt.
  * ∫F=0 by t=|s|/x.
  * F is supported in [0,2], because Φ is supported in |s|<1.
  * Euler–Maclaurin gives Σ_{j≥1}F(jh)=−F(0)/2+O(h), and the m>2T terms are O(1)=O(min(1,m/T)). ✔
* **Remaining errors.** O(T^{−1+η}M^{1+η})≤p^εM/T, and G(0)=V(E/e)+O(1/H). ✔
* The positive coefficient is indeed an endpoint term after exact cancellation (∫F=0). That is a correct and nice remark.

### §7, joint taper
* P_M P_N=P_gcd: both subgroups are normal in SL₂(ℤ), and Γ(2M)Γ(2N)=Γ(2gcd) by CRT on each local chain. So the P_m^*
  are mutually orthogonal projections. ✔
* Main coefficient of 𝒟_m^*: 𝔅(1,e)α(m) with α(ℓ^j)=(b_j−b_{j−1})/b_0. ✔
* Σ_m H_{⌊J/m⌋}α(m)=Σ_{n≤J}Σ_{m|n}(m/n)α(m). ✔
* The recurrence γ_j=α_j+rγ_{j−1}. Checked:
  * b_0γ_j=1[ℓ^j|x]−u(1−r)r^{j−1}, by induction from j=1;
  * for ℓ|e, γ_j=r^{j−1}(r−u/b_0)>0;
  * at 2, γ(2^j)=1[2^j|x]. ✔
* γ(p^j)=p^{−j}≠0, but p^j>J, as the note says. ✔
* The positive/negative split: for fixed n₊, |Σ_{n₋≠1}γ(n₋)|≤∏(1+u_ℓ)−1≤e^{1/2}−1. This bound already absorbs the sign
  products (two negative factors give a positive one), so c₀=2−√e≈0.351 is valid. ✔ (§2c gives a numerical check.)
* Error term: Σ_{m≤J}2^{ω(m)}mE p^ε/T≪p^{2ε}EJ²/T. ✔

### §8, Theorem Z
* **Exponents.**
  * ME≤p^{.24}λ^{1/4} and EJ²≤p^{.24}λ^{1/4}, both ≤Tp^{−σ} for any σ<0.01.
  * The main terms are ≥(log log λ)/log(2M) or (log log λ)/log(2J), so they dominate the power-small errors.
  * The exceptional set does not depend on M or J, so no union bound is needed. ✔
* **Missing divisor.** This is the Erdős multiplication-table argument with uniformity in e.
  * Mean of ω_0(p+e): λ+O(1), using BV at moduli 4ℓ.
  * Variance O(λ): the off-diagonal terms vanish by CRT, with BV at 4ℓℓ′≤4X^{1/20}.
  * Repeated primes O(1), by BT at ℓ²≤X^{1/20}.
  * For m≍Y₀: Turán–Kubilius gives O(Y₀/λ) bad m. Then BT for 4m≤X^{3/4+o(1)}, Cauchy and Σ(m/φ(m))²≪Y₀ give
    X/(√λ log X) primes per e.
  * Over ≤5λ^{1/4} values of e this totals O(λ^{−1/4}) relative. Outside it, ω_0(ab)≥1.4λ>1.2λ, a contradiction. ✔
* **Projected mass.**
  * Primes ℓ≡3 (4) in [11,λ^{1/4}/3] are each covered by a window. The V-interval ratio is 1.6/1.1>4/3, and 1.6ℓ≤λ^{1/4}.
  * Σ(1+χ_ℓ)/ℓ≥(½+o(1))log log λ off an o(1) set. Bounded mean square, with SW at ℓℓ′≤λ^{1/2}; within a Mordell class
    use 840ℓℓ′, with ℓ≥11 coprime to 840.
  * 𝔅(M,e)≥φ(M)/M. ✔
* **𝒟^Σ=0** is exact, since (3) is an identity and the windows contain no hit. ✔
* **Label.** The label "relative to BV, BT, SW, Mertens, PNT; ineffective" is accurate. Turán–Kubilius is also used, but
  it is elementary.

## 2. Independent replays

These are scratch replays only. Nothing is committed beyond this file.

**(a) Orbit uniformity of §5.1.** I enumerated the full group {g∈SL₂(ℤ/L): g≡I mod ℓ^ν} (and mod 2^{ν+1} at 2) and its
orbit of gᵀQg.
* Cases: (ℓ,L,ν)=(3,27,0),(3,27,1),(3,27,2),(5,25,0),(5,25,1), and at 2: L=32 with ν=0,1,2. Several Q, with p=13.
* In every case the orbit equals the claimed set: det p, agreeing with Q mod ℓ^{min(ν,K)}; at 2, A mod 2^{ν+2} and
  B mod 2^{ν+1}. Every point has the same multiplicity.
* Not covered: nonunit-A starting matrices at ℓ=3 and 5. p=13 makes these impossible (χ₃=χ₅=−1).

**(b) Local factors.** I computed exact rational complete means over the ℓ-adic c (i=v(c) up to 2–3, with the tail
stabilised) and over the uniform B, using the uniform lifting law.
* At ℓ=3: p∈{13,17}, so χ=−1 and χ=+1. Shifts e∈{7,11,23} and {7,19,3,10}, covering v₃(p+e)=0,1,2 and the ℓ|e case.
  Pairs (ν,j)∈{(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)}.
* At 2: p∈{13,17,29}, e∈{3,7,11,19,27}, ν∈{0,1,2}, j∈{ν,ν+1}.
* Every value matches d_{ℓ,0}, b_{ℓ,0} and b_{ℓ,ν} **exactly**. Examples at p=17: 11/12 and 13/12; at p=13, ν=2, e=23:
  7/3.
* The (ν=1, j=0) means are not given by a formula in the note. They come out bounded (1 or 4/3), as claimed.

**(c) Corollary (7).** I computed Σ_{n≤J}γ(n) with the note's prime-power γ for 4 primes p≈10⁹, 11 shifts e, and
J∈{10,10²,10³,2·10⁴}. The minimum is 0.805, above c₀=0.351.

**Not checked:**
* no end-to-end numerical evaluation of 𝒟_M at any p (infeasible within the budget: c∼10⁶, B∼10⁴ already at p∼10⁸);
* the j<ν local bounds of §5.2, beyond (b)'s (1,0) case;
* §§1–3, already covered by REVIEW_PERIOD_OPUS;
* the literature priority of Theorem Z's uniform-in-shift form.

## 3. Critique and required fixes

**X1 (interpretation of §§5–8; required). The window is cusp-degenerate.**
* For Q∈𝒜 with C=e, the point w=−1/z_Q=(B+i√p)/e lies at height √p/e≥p^{1/2}/(20E). With E≤λ^{1/4} this is far above
  every level 2M≤2p^{.24}.
* The B-sum runs over equally spaced points of a closed horocycle. Poisson in B mod 2eM keeps exactly the zero mode
  along that horocycle.
* So Theorem P is in substance a **constant-term / singular-series computation**. "Includes all archimedean modes on
  that subspace" is true, but the non-constant modes contribute nothing at this height.
* Consequently Theorem Z is the Erdős–Ford multiplication-table phenomenon: a positive local-density prediction with an
  empty divisor window. It is not evidence about cancellation of cuspidal or Hecke spectral mass.
* Required changes:
  * §5, and the §8 "Reading": state this geometry.
  * §0 Scope: say the falsifier is for small-k windows (e≤λ^{1/4}, a≍p^{1/4}) whose CM points sit in a cusp. It does not
    test positivity transfer for bulk windows (e≍√p, points in the compact part), where a real spectral approach would
    have to operate.
* The present "Reading" ("complement includes lower modes as well as higher modes") is not wrong, but it invites a
  spectral reading the computation does not support.

**X2 (§8 effective range; required, short).**
* The prime set in "available projected mass" is empty unless λ^{1/4}/3≥11, i.e. log log X≥33⁴≈1.2·10⁶. Even then
  log log λ is about 2.6.
* Add one sentence: purely asymptotic, X≥exp exp(10⁶) before the second bullet has content, no finite check possible.
* The note already says "ineffective". Also say that no numerical sanity check of Theorem Z is possible.

**X3 (carry-over from REVIEW_PERIOD_OPUS; required).** 7e13fd711 left §§1–3 unchanged and applied none of the first
review's required fixes:
* R1: cite Duke–Friedlander–Iwaniec / Heath-Brown for (2);
* R2: cross-reference the z53 root cause for the §3 lemma;
* R4: §0 wording "smooth CM periods" → "sums of P_q f_q over marked CM sets";
* R7: "At a prime it is direct" → "for n≠2".

R3 (an assessment of spectral implications) is now partly met by §§5–8, but the §0 Label still promises an "Assessment
for the spectral implications" without a labelled paragraph. Add one; X1's content is the natural core.

**X4 (§8 citation; recommended).**
* Theorem Z's missing-divisor half is the classical Erdős (1960) / Tenenbaum argument for a fixed-ratio divisor range,
  made uniform in the shift. Say so next to the Ford citation.
* Also say that the novelty, if any, is only the uniformity in e≤λ^{1/4}. Priority is unchecked.

**X5 (form; minor).**
* §6: x denotes both the variable of F and x=(p+e)/4 from §5.
* r is overloaded: r(Q), r_ℓ=1/ℓ, and r in §7.
* State a∈(T/8,T/2) explicitly in §8 ("absolute range constants").
* §6: the second branch is excluded by V, not by |s|>1.
* (6) actually holds with M^{1−η+o(1)}.
* Name Turán–Kubilius in the §8 label list, or as "elementary".

**X6 (provenance; minor).**
* The commit has no replay scripts. All the local formulas in §5.2 are finite computations, so a ~60-line local checker
  like §2(b) would make them CERTIFIED as well as hand-PROVED. Add one under `scripts/` with its data, or cite this
  review's replay.
* Update `Review:` in §0 after the reviews.

## 4. Labels, scope, triage

* **Labels.**
  * PROVED (elementary, including Poisson) is correct for Theorem P, (6) and the Corollary.
  * PROVED rel. BV, BT, SW, Mertens and PNT is correct for Theorem Z.
  * The §0 Label is accurate once the Assessment paragraph exists (X3).
* **Scope.** Accurate on p fixed vs p-averaged, and on "not absence of d=1 solutions at other scales". It needs the X1
  sentence on the cusp-degenerate window.
* **Falsifiers.** F1–F4 in §4 are unchanged. Theorem Z itself is a valid falsifier of "positive finite-level projection
  ⇒ hit", but only in the scope of X1.
* **Triage.** BARRIER-SCOPED / NULL for ES, STATUS delta none. Agreed.
  * FRONTIER §6: merge into the same root cause as PARITY_AUDIT A4 (Ford; an average over p is intrinsic) and the
    existing z53 line. Do not add a new BARRIER-BROAD entry.
  * WAVES: one NULL line.

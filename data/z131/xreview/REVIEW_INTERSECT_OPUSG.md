# Hostile cross-lab review G of INTERSECT §§6–10 at `d08044a7f` (Opus, of Astra work)

Target: `git show d08044a7f:notes/z131/INTERSECT.md` (sha256 `254e17a9…1a72`). The diff `92b2e8b0c..d08044a7f` only adds lines: §§6–10, +89, nothing removed. It touches no scripts and no data. Interface checked against SIDESTEP `c8f7eced4` §§1, 5–7 (FR). Primary source: Hughes v1 `h.txt`, pp. 23–36 (§4 kernel (4.1)–(4.3); (6.1); Lemma 27; Lemma 31; (8.2)–(8.12)) and Lemma 35 (p. 39). WIDE `a772426e7` was not re-audited; only the §2 parameter bookkeeping it cites was used. I also glanced at the follow-up `22980de09` (§0 Result, the §6 corollary, the §7 filter definition) to see which fixes have already landed.

**Verdict: ACCEPT-WITH-FIXES.** I found no substantive gap in §§6–10 at the depth checked. The fixes concern form, interface and precision. Triage: as an input, the note is still not itself an ES result. But the consequence chain must be flagged: (9) ⇒ (FR) ⇒ (H) (SIDESTEP §7) ⇒ (B) ⇒, together with REACH (A), the **three strict decreases** of REACH (4). That chain is a partial-descent statement at fixed large hard p. It is **not** ES, not "ES for large p", and not CLAIMED. It still needs ≥2 independent hostile reviews from both labs before any master-file upgrade (AGENTS §3). I did not review REACH (A).

## 1. What was checked, line by line

**Geometry and algebra (hand checks, all OK).**
* With `P=(Dbm,k′)`, `Q=(Dam′,k)`: `det(P,Q)/D=bmk−am′k′=ν(a−b)`. `t=P₁Q₂/(Db)=mk`, `t′=m′k′`, and `b(t+ν)=a(t′+ν)=abh`.
* Neighbour `P=gE(h,j)ᵀ` at source root `g=(u c; v d)`. Then `P₁=uh−νcj` and `P₂=vh−νdj`, with `j=D(a−b)`. Ratio `τ=h−ν(c/u)j∈[1/16,16]`, `Db=∏G′−j`, `b/a=1−j/∏G′`. This is (10) and the ratio version.
* Vertical shear `S_l=(1 0; l 1)` fixes first coordinates, determinants, primitivity and list divisibility. It also fixes `c` (the completion `c≡−v⁻¹ mod u` is unchanged when `v↦v+lu`), hence `r_P` and both good tests.
* Slopes of `t,t′` in l are `P₁Q₁/(Db)` and `P₁Q₁/(Da)`, i.e. `Dam m′` and `Dbm m′`, which are integers.
* Every observation test at fixed `l_r` is affine in `(h,j)` at the source. For example `t≡C ⇔ (uh−νcj)(v+lu) ≡ C(∏G′−j)`, and `t′≡C ⇔ u(vh−νdj+l(uh−νcj)) ≡ C∏G′`. Each is nontrivial or constant-false, and none depends on the omission. This confirms §8.
* Upper zeros: `r|P₁` or `r|Q₁` kills both slopes. `r|Q₁` gives `t′≡0`, and then `t` hits C iff `b(C+ν)≡aν`. W is impossible there, so after the deletion the observation is the zero outcome for every shear. This also shows that `Z_{str}=0` at upper zeros, which §9 uses without saying so.
* Filter reduction (§7). On the box `|h|,|j|≪Ld₀Y`, with r > C·(Ld₀Y)², any three solutions are collinear because the integer determinant is smaller than r. The replacement prime is automatically above the bands, since `log d₀≫J·w_i ≫ w_K`. The count is `exp(O(log Ld₀Y))=exp(o(R))`.
* Raw edge weights are symmetric (`ψ₁=1` on `[−4,4]` and `|t|≤3Y`), so the forward and reverse degree statements coincide.

**§7 star moments and transfer.**
* Unfiltered moment with fresh primes: `∑_omission (J+1)^{−K}·∑_b ∏ν_i(b_i)·16 = O(1)`. This is the direct fresh-probability sum, **not literally** the g-weighted Schur sum (7.2); see fix 3.
* Filtered moment: lattice points of the (6.1) box on one nontrivial congruence mod r number `≪Y/r+Y^{.9}`, with weight `m(b)≪2^K/Y`. This gives `2^K(r^{−1}+Y^{−.1})`.
* Repeated or previously specified arriving primes fall in the nonempty-I branch of Lemma 27. It needs only source goodness ((4.3) at the source) and `|E′|≤nK`. I checked the mechanism but not every constant.
* Markov uses `n=e^{w^.9}≫R=e^{w^.86}`. The Lemma 35 error `S²min(A,B)^{−1/100}` has `min≥M≥exp(L/e^{3w^.98})`, while `log S, log #terms = exp(O(w^.9))=o(log M)`. The transfer error is divided by the same `L^{n}` or `L^{10⁸n}` Markov threshold, so it stays negligible for the filtered degree too.

**§8 local law (replayed numerically, see §3).**
* Under a uniform shear residue, t is uniform and t′ is affine in t with slope b/a.
* The total-variation distance from F₀'s fully independent law is `O(1/r²)` outside the coincidence classes `b(C₁+ν)≡a(C₂+ν)`, and `O(1/r)` on them.
* At most `7/r` of the observation mass is nonzero.
* The aggregate row sums are `≪L^{1−10⁹}·L+18wL^{−10⁸}` per state. This matches the claim, which is stated loosely as `L^{−10⁷}`.

**§9 centered operator: the key new argument, checked in full.**
* Centering per edge gives `𝔼_l H_e=0` exactly.
* The coordinate telescoping is sound:
  * `D_r=F(z)−F(z′)` (the mean cancels), so `|D_r|≤2Z_{str}` holds as stated.
  * Swapping `l_r↔y_r` preserves the joint law and negates `D_r`.
  * The product rule plus Cauchy pairs each vector with the correct Schur direction: input degree for v, output (reverse) degree for u.
* In (11), `𝔼_r v_t` is independent of `(l_r,y_r)`. That justifies the factor `𝔼Z≤14/r`.
* The sector inequality `∑_r‖v−𝔼_r v‖²≤B‖v‖²` holds on degree ≤B. The fixed-residue filtered degree bound is pointwise in `(l_r,y_r)`.
* Result: `‖ΠAΠ‖≪(Lw·BL^{−10⁸})^{1/2}=L^{−(10⁸−1)/2+o(1)}`.
* Sanity check: `‖ΠA(δ_s⊗1)‖² ≤ max a·L ≪ e^{−w^{1.1}}`, consistent with this bound.
* High-degree part: exact independence across r under the shear model, nonzero probability `≤7j/r`, majorant mean `4(9/1000)^B𝔼4000^N ≤ L^{−10⁷R}`. The telescoping uses `‖A‖≤2L`. All of this is OK.

**§10 back to l=0.**
* Shear invariance of the box graph is exact. All deletion criteria are shear-invariant (degree tests over all second coordinates, good tests via c/u, upper-zero deletions).
* The trace at 0 equals the box trace evaluated at H∘S_l, up to paths within `16x^{.2}d₀YM` of the P₂-boundary. These have relative count `x^{−.8+o(1)}`, and the absolute closed-path mass is `(2L)^{2R}=x^{o(1)}`.
* CRT per path: the modulus and term count are `exp(O(B L/e^{w^.98}))=x^{o(1)}`. That is below `x^{.2}` asymptotically (w^.98−w^.86→∞; no effective onset).
* The Hölder step (8.10)–(8.11) works with two different endpoints, since `(#_j)^{1/2R}≪1`.

**Interface (FR), SIDESTEP `c8f7eced4` §6: assumptions verified.**
* Lengths:
  * `x≍Xsu∈[p^.049,p^.051]`.
  * `m=uP` lies in `[exp(L/e^{2w^.98}), L·exp(O(wL/e^{w^.98}))]`, inside `[exp(L/e^{3w^.98}), exp(L/e^{.5w^.98})]`. The band primes in P are allowed (Hughes (8.3)).
* β is 1-bounded, and its support is rough above `exp((log x)^.95)` (`log Z=.05L/w²`).
* `𝓜_g⊂𝓛`, since `exp(L^{1−η})=exp(L/e^{w^.98})` and `L^C=L^{10⁹}`.
* The marks `c=0, c²+4pg=0` give at most 3 classes avoiding `t∈{0,−ν}`. The reason: `t=0 ⇔ c≡1/(4s)` and `t=−ν ⇔ c≡1/(4u)`, and the excluded `1+64pgs²`, `1+64pgu²` cover `s,u≤L^.68≤L`. Also `−u≠0,−ν` and `r∤4pg`.
* W is the same on both copies, since `r|ah ⇔ r|h ⇔ r|bh`.
* `F=α_m(C)ξ_a(C,W)·conj(α_{m′}(C′)ξ_b(C′,W))` has the dependence (9) allows. The data e, Φ, the λ-tests and W are all read off C, m, a and W. The u-side h-data go into γ, which Cauchy removes.
* `Q^mean` expands to the conditional-on-W law. Its total-variation distance from F₀ is `O(1/r²)` per prime. That is negligible against the absolute raw mass `≪xY L^{O(1)}`.
* **Hence (9) ⇒ (FR).** This is not stated in `d08044a7f`; `22980de09` adds it.

## 2. Required fixes (by location)

1. **§0 (form, label propagation).**
   * The Result, Scope ("not by itself a third strict drop") and Triage NULL do not mention §§6–10 or their consequence. Add (9) as a separate result with its own parameter range. State explicitly that, with SIDESTEP §7, it discharges (FR), so SIDESTEP's "CONDITIONAL on (FR)" becomes PROVED relative to the INTERSECT and Hughes internals, with REACH (A) still required.
   * Per AGENTS §5, upgrades go through the next export after review, so no master-file edit now. The orchestrator must, however, treat the chain as a candidate STATUS item that needs two-lab review.
   * `22980de09` partly fixes the Result line. The Scope and Triage lines still need it.
2. **§6, after (9).**
   * Replace the pointer to the superseded SIDESTEP `4a6e06976` with `c8f7eced4` §6.
   * Give the explicit derivation of (FR): the coefficient factorization, shared W, the comparison between the conditional-on-W synthetic law and F₀, and marks placed only at primes of `𝓜_g`. At `𝓛∖𝓜_g`, for example at divisors of `1+64pgs²`, the marks could hit `0` or `−ν`.
   * Done in `22980de09`, apart from stating the `𝓛∖𝓜_g` mark restriction explicitly.
3. **§7.**
   * Restrict filters to primes outside the bands in the definition itself, not halfway through the proof. Done in `22980de09`.
   * Replace "gives the forward sum (7.2) with empty I" with the direct computation `∑_{omission}(J+1)^{−K}∑_b m(b)·16=O(1)`. (7.2) is the g-weighted Schur sum in the line-basis lift, a different quantity.
   * Say that repeated neighbours belong to the nonempty-I branch.
4. **§8.**
   * State that `Z_{str}=0` at upper-zero primes after the deletion; §9 uses this.
   * Give the shear-versus-F₀ row sum as `≪L^{2−10⁹}+O(wL^{−10⁸})` rather than a loose `L^{−10⁷}`.
5. **§10.**
   * Say that states at sheared positions outside W are compared through the abstract graph. Edges, weights and deletions are defined for all primitive positions with the given first coordinate.
   * Correct the relative boundary count to `x^{−.8+o(1)}`. The stated `x^{−.6}` is valid but loose.
6. **Labels.** Keep "no effective onset". Every inequality in §§7–10 is asymptotic in w, for example `w^.98−w^.86 > log(10⁸w)` and `w−3w^.98 ≫ w^.9`.

## 3. Replays (`mktemp -d`, `uv`, `ulimit -v 2GB`, <90 s, one process)

* **Local law under shear**, 300 random edges at each of r = 101, 211, 401, with random ν, a, b, three valid marks and unit slopes:
  * the exact identity of both slopes holds;
  * the nonzero-observation mass is ≤7/r in every case;
  * the TV distance from the independent law is ≤ 30/r² when there is no coincidence, and ≤ 6/r when there is one.
* **Subset-inversion truncation** with 3 outcomes per prime and a random bounded f (n,T = 6,2; 7,3; 8,4):
  * the error stays within the stated `(1+3^T)binom(H,T)` bound;
  * it is in fact ≤ 0.57·(1+2^T binom(H,T)).

## 4. Not checked

* Hughes's constants inside Lemma 27 with nK specified primes, and the exact boundary and derivative bookkeeping of Lemma 35 for the n-neighbour star (checked only in order of magnitude).
* WIDE §2 parameter claims, imported as given.
* §§1–5, unchanged and reviewed earlier.
* REACH (A), and SIDESTEP §§1–3 and 5, beyond the interface.
* Whether (H) is enough for REACH (4).
* No Lean formalization.

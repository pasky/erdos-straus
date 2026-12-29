# Review F of INTERSECT §§6–10 at `d08044a7f` (hostile, cross-lab: Opus on Astra)

Reviewer: Claude Opus (side agent `z131-rintersectf`). Object: `git show d08044a7f:notes/z131/INTERSECT.md`, §§6–10 (the
“Star lemma” (9)). The diff `92b2e8b0c..d08044a7f` only adds lines (89 insertions, nothing deleted), so §§0–5 are
byte-identical to the corrected `92b2e8b0c` and are out of scope here. I read the primary source, Hughes v1
(`/home/pasky/projects/math/erdos-straus-claude/.pi/side-agents/campaign-z131/h.txt`), pp. 23–36 (§§4–8) and Lemma 35
(p. 39). For the interface I also read SIDESTEP `c8f7eced4` §§1, 4–7 and REACH `e19625138` §0 and §1 (the `M_g` range).
I only skimmed WIDE `a772426e7` §0; it does not touch §§6–10.

## Verdict: **ACCEPT-WITH-FIXES**

I found no mathematical gap in §§6–10 at the depth checked below. The new idea is sound and, as far as I can see,
correct. It freezes the upper row and averages over vertical shears `P₂↦P₂+lP₁`. That turns every mask observation
into a function of independent residues `l_r`. Arithmetic star moments of the raw graph then give pointwise degree
bounds, and those bounds feed REACH §4's one‑coordinate argument. Integer shears `l≤x^.2` remove the extra primes from
Lemma 35 entirely. That is exactly the obstruction SIDESTEP §4 raised (`O(B log max 𝓜)` against `log m`). The
required fixes concern form, labels and the interface. Nothing found requires a change to the proof.

**No CLAIMED proof of ES. No major flaw.** The chain does matter for the campaign, though (see §3 below). (9) appears to
imply SIDESTEP's (FR) by a two‑line total‑variation step. That would discharge SIDESTEP's only condition, and so
REACH's (B), giving the third strict decrease relative to the existing stack. That is a partial-descent statement at
fixed p, not ES.

## 1. Line-by-line audit of the main deductions

**§6 statement.**
* The M range `exp(L/e^{3w^.98})≤M≤exp(L/e^{.5w^.98})` correctly overrides §1's `M≥x^{1/(2w²)}`.
* F may depend on `(m,m′,a,b)` and on the records. That is legitimate, because §§7–10 use only absolute kernel bounds and
  never the multiplicative structure of ξ that Hughes p. 31 needs. So ξ can indeed be absorbed into F.
* β and β′ need only roughness beyond `exp((log x)^.95)`. This is used for primitivity in the style of Hughes p. 32:
  `|t|≪LY≤L·exp(e^{w^.75})=o(Z)`. ✓
* My sanity test: an F that selects a single `m=m₀`, with `β(k)=ḡ(m₀k)`, defeats centering by about `xY/M²`. This is
  harmless exactly because M is huge, and at `M=1` (9) is false. So the lower bound on M is essential. It enters only
  through Lemma 35 in §7, as it should.

**§7 star moments.**
* (10): `P=gE(h,j)ᵗ` gives `P₁=u(h−νjc/u)` and `det(P,Q)=νj`, so `j=D(a−b)` and `Db=∏G′−j`. ✓
* The degree at a source depends only on `(u,c,G′)`. Primitivity of `g(h,−νj)` is independent of v, and list
  conditions read only the first row (Lemma 31(iv)). So the degree is shear‑invariant, as claimed.
* Filter reduction: for r above `C(Ld₀Y)²`, the three‑point determinant argument puts all solutions on one rational
  line. A primitive equation reduced at one prime `r*` gives a superset, so upper bounds survive. The family of filters
  is universal (independent of the source), of size `exp(o(R))`, so the union bound is valid. ✓
* Model moment, fresh case: `∏1/(r+1)` together with the kernel gives (7.2) with `I=∅`.
* Filtered case: (6.1) at the good source and a nontrivial congruence in `(h,a−b)` for `r∤D` give
  `≪2^K(1/r+Y^{−.1})`. I re‑derived the box count `(2A′+1)(2B′/r+1)`.
* Specified case: this is Lemma 27 with `E′` the previously specified primes. Its structure is right: `p*∉G′`, so
  `j≡Da≢0 (p*)`, and (4.3) applies at the source.
  `(J+1)^{−K}=L^{−w^{.1}}` and `(nK)^K f^{−1/4}` are both below `L^{−10⁹}`, so the per‑step filtered bound
  `L^{−10⁹+o(1)}` holds. Its n‑th power beats the claimed `L^{−5·10⁸n}`. ✓
* Markov: `n=e^{w^.9}≫R=e^{w^.86}`, and the Markov factor `L^{10⁸n}` is inside `o(log M)`. ✓
* Transfer by Lemma 35 (error `AB S² min(A,B)^{−1/100}`, with `min=d₀YM≥M`):
  * `log S=O((J+n)K e^{w^.75})`;
  * the count, coefficient and Markov logs are all `exp(O(w^.9))`;
  * all of these are `o(log M)`, since `log M≥exp(w−3w^.98)`.
  * The cube bookkeeping `M^{−1/100+3/1000}` interior and `M^{−1/1000}` boundary checks out. ✓
* The ratio version (`b/a≡κ ⇔ j≡(1−κ)Da`) is a correct and necessary refinement: a class of b alone is not a
  congruence in j, because a varies with the omission.
* Deletion cost: `2^K Y·L^{−10⁵R}` is negligible since `log Y≤e^{w^.75}`. ✓

**§8 shears.**
* Slopes `P₁Q₁/(Db)` and `P₁Q₁/(Da)` are correct.
* Upper zeros: for `r|Q₁`, `t′≡0` and t is shear‑invariant mod r. The deletion is therefore deterministic and
  shear‑invariant, and the surviving edges have zero observation at r. W is impossible there.
* The fixed‑`l_r` congruences for t, t′ and W are nontrivial when `r∤u`, and independent of the omission. For t′,
  nontriviality is forced by `det g=1` after the shear. I checked this exhaustively over `F_r²` (see §4).
* TV against F₀: `O(1/r²)` off coincidences, and `O(1/r)` on at most 9 ratio classes. `r|a−b` is the class `b/a≡1`,
  already included. The upper‑zero contribution `L·L^{−10⁹}` is correct.

**§9 one coordinate.**
* The centering is exact under the product shear law, so `E_y H(y)=0`.
* The hybrid telescoping difference satisfies `|D_r|≤2Z` (because `|F|≤1`), and it is antisymmetric under swapping
  `l_r↔y_r`.
* Efron–Stein gives `∑_r‖v−E_r v‖²≤B‖v‖²`, and the Cauchy step gives
  `‖ΠAΠ‖≪(Lw·B L^{−10⁸})^{1/2}`. I replayed the core inequality exactly (see §4).
* High‑degree escape: (8) with `7j/r` gives `E4000^N≤exp(5.6·10⁴Rw)`, against `(9/1000)^B=exp(−4.7·10⁸Rw)`. ✓
* Telescoping error: `R(2L)^{2R}L^{−5·10⁶R}`. ✓

**§10 back to l=0.**
* Shear `S_l` conjugates the graph on W at `λ=l` to the graph on `S_lW` at `λ=0`. Every edge datum is covariant, and
  the shear expectations are translation‑invariant.
* The boundary strip has relative size `x^{.2}d₀YM²/x≤x^{−.6}`. ✓
* Per‑path comparison: `|avg_l Π−EΠ|≤|avg f_B−Ef_B|+avg M_B+EM_B`. CRT applies termwise, with at most
  `|𝓛|^B=exp(B L e^{−w^.98})=x^{o(1)}` terms and modulus `x^{o(1)}`. ✓
* Hölder (8.11) with `ν≤L` costs one extra `O(L)` interval overlap, and `#_j^{1/2R}=e^{o(1)}` since
  `log(d₀Y)+KJw=o(R)`. This gives `L^{−4000+O(1)}≤L^{−3400}`. ✓
* (8.11) uses only f's trace, so different endpoint vectors are fine.

## 2. Required fixes (by location)

1. **§0 (must).** Result, Label, Scope, Review and Triage still describe only §1. Add the Star lemma (9):
   * its exact range (M range, `0<|ν|≤L`, x range, β and β′ rough only, F an arbitrary bounded edge function of
     `(m,m′,a,b,C,C′,W)`, centering against the fully independent F₀, raw pairs only);
   * its inputs: Hughes (4.2), (4.3), (6.1), Lemmas 27, 31 and 35, p. 30, (8.3)–(8.12), raw part only;
   * its separate label line;
   * its scope: no unmasked mean, no h‑dependence except through W, no M below `exp(L/e^{3w^.98})`.

   Change "Review: none" to point at this file.
2. **§9 (must, provenance).** The argument is REACH §4's one‑active‑coordinate Schur lemma (REACH `8db1013c0`,
   reviewed in REVIEW_REACH_OPUSC). Cite it instead of presenting it as new, and state that its hypotheses (pointwise
   fixed‑coordinate row and column bound, degree ≤B, exact centering) are what §§7–8 supply.
3. **§6 interface (must).** The pointer "§1 of SIDESTEP `4a6e06976`" is stale: (FR) lives in SIDESTEP `c8f7eced4` §6,
   committed before `d08044a7f`, and SIDESTEP there says "We do not infer (FR) from INTERSECT §1". Either state the
   corollary *(9) ⇒ (FR)* explicitly, or say plainly that it is left to SIDESTEP. The corollary needs:
   * (i) the synthetic law (W, then C given W) versus F₀ differs by TV `O(1/r²)` per prime, hence `O(L^{−10⁹})`;
   * (ii) W is shared because `r∤ab`;
   * (iii) the marks avoid `0,−ν` via the exclusions of both `1+64pgs²` and `1+64pgu²`;
   * (iv) `𝓜⊂𝓛`, from REACH: `M_g⊂[L^C,exp(L^{1−η})]`, `L^{1−η}=L e^{−w^.98}`, `C=10⁹`;
   * (v) SIDESTEP §7's m range `[exp(L/e^{2w^.98}), L·exp(O(wL/e^{w^.98}))]` lies inside (9)'s range;
   * (vi) `Z=X^{1/w²}>exp((log x)^.95)`.

   I checked (i)–(vi), and they hold. Also rephrase "not … (H) on its own": with SIDESTEP §§5,7 the chain does give (H).
4. **§7 (should).** State explicitly that the degree is a function of `(u,c,G′)` only (this is the reason it is
   shear‑invariant), and that the filter family is source‑independent (needed for the union bound). Also state that
   `1/16≤h−ν(c/u)j≤16` is a relaxation of `P₁∈[d₀YM,16d₀YM]`.
5. **Notation (minor).**
   * j is the determinant coordinate in §§7–8, the path length in §9, and WIDE's j in §2.
   * h is the local coordinate here and the Cauchy variable in (9).
   * B is the degree cutoff here and Hughes's register bound elsewhere.

   Rename at least the path length.
6. **Onset (minor).** The asymptotics need, for example, `w^{.02}>3`, from `log M≫n log(d₀Y)` and `M≥2`. That means
   `w≳10^{25}`. This is consistent with "No effective onset", but it is worth one clause.

## 3. Triage and STATUS

* For INTERSECT itself: **NULL for STATUS**, unchanged (a method input).
* However, once fix 3 is made, SIDESTEP's (FR) and therefore (H) become PROVED relative to the stack (Hughes
  internals, GRH, WIDE, CORREL and SIDESTEP §5). That would turn REACH's third strict whole‑debt decrease from
  CONDITIONAL on (B) into PROVED‑relative.
* That upgrade needs its own hostile review of SIDESTEP §§5–7 at `c8f7eced4` and of the REACH handoff. It is **not** an
  ES result.
* The screens F1–F4 are unaffected: (9) ignores the twist at p.

## 4. Independent replays

All replays ran as one process each, under `uv`, `ulimit -v ≤4 GB` and `timeout ≤120 s`, in a `mktemp -d` scratch
directory. All passed.

* **Local shear law** (r = 101, 103, 211; 40 random configurations each, with ν, three marks avoiding `0,−ν`, and a,b).
  * The nonzero‑observation probability is `≤7/r`.
  * TV against independent F₀: `≤29.9/r²` off coincidences, `≤5.9/r` on them.
  * There are at most 7 ratio classes, which is within the claimed 9.
* **§8 congruence nontriviality.** Exhaustive over `(h,j)∈F_r²`, for r = 11, 13, six random sources `g∈SL₂`, every
  `l_r`, and every test (three marks plus W), for both t and t′. No test is identically true: no test has more than r
  solutions.
* **§9 core inequality, exact** on `Z/3×Z/5×Z/7`, with 4 states, random sparse hit sets, random bounded F on records,
  centered H, and random u, v. The check is `|⟨u,Av⟩|≤√(X_vY_u)+√(Y_vX_u)`. The maximum ratio over 30 instances was
  0.024.
* **Truncated subset inversion** (6)/(8): 300 random cases with N ≤ 8. The error was at most 0.47 of
  `(1+3^T)binom(N,T)`, and `|g_J|≤2^{|J|}`.

## 5. Coverage

| | |
|---|---|
| **Checked** | §§6–10 line by line, including the exponent bookkeeping for every displayed inequality. The citations of Hughes against the primary text: (4.2), (4.3), (5.2)–(5.6), (6.1), Lemma 27, Lemma 31, Lemma 35, pp. 30–36. The SIDESTEP (FR) interface. |
| **Not checked** | §§1–5 (unchanged). The correctness of Hughes's own lemmas, which are taken as given. WIDE §§2, 7 and CORREL, which feed §2. SIDESTEP §5 (unmasked very‑short comparison) and §7 (the deduction of (H)). The REACH handoff. GRH inputs. No Lean. The numerics are toy‑scale sanity checks of the local and algebraic steps, not of asymptotic claims. |

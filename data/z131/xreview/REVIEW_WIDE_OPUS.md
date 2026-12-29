# Hostile cross-lab review: z131 WIDE at `2e93b544e` (Opus)

Reviewer: Opus, side agent z131-rwide. Author: Astra (z131-wide). Object: `git show 2e93b544e:notes/z131/WIDE.md`.
The diff `a0563abc2..2e93b544e` adds no WIDE scripts or data, so there was nothing else to replay. Primary source:
Hughes arXiv:2612.15815v1, local `h.pdf` (SHA-256 `a30be129…5bda`, matching the note) and `h.txt`, §§4–8, pp. 23–37.
Baseline: CORREL at `48288297a` (the pin WIDE cites) and its audited fix `5b03c1cca`.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error and no gap I could not close. The K-uniform rerun of Hughes
Thm 24 (§2.1) is the new burden, and it checks against the proofs of Lemmas 25–27 and (8.5). The required fixes concern
label, provenance, quantifiers and presentation. **No CLAIMED proof of ES or of large-prime ES is made.** Triage NULL
(partial sign input) is correct, with STATUS delta none.

## 1. What is new relative to CORREL, and what the new burden is

CORREL used Hughes **Thm 24 as a statement** at a fixed, large K, with polylogarithmic shift, modulus and saving. WIDE
needs a saving of `U^{-100}`, `U=exp(w^{5/4})`, `w=log log p`. That is superpolylogarithmic, so no fixed K works: the dirty
term `R(J+1)^{-K}` saves only `l^{.3-.05K}`. WIDE therefore takes `K=⌊√w⌋` and replaces `L^{A₀}` by `T=U^{1000}`. Thm 24 is
stated with "Fix … K" and its proof uses `≪_K` throughout, so WIDE has to **re-run the proofs of Lemmas 26, 27, (5.4) and
Lemma 32's (8.5)–(8.12) with explicit K-dependence**. The note says this ("Neither Hughes Thm 24 nor Thm 28 as stated
has the uniformity we need"), but its §0 label does not say so. That is required fix R1.

## 2. Line-by-line check of §2.1 (model moment, K growing) against Hughes pp. 23–28

The parameters are `l≍L`, `J=⌊l^.05⌋`, `R=⌈l^.3⌉`, `B_*=KR`, `c=2`, spacing 16, `w₁∈[l^.05/4,l^.05]`, `f=e^{w₁}`, `T=U^{1000}`.

**Hypotheses of Thm 24, checked although WIDE does not state them.**
* `R≤L^C` holds with `C=.3`.
* `R(J+1)^{-K}=l^{.3-.05√w}≤1`.
* `f≥L^{4CK+1}=exp(O(w^{3/2}))` holds because `log f≥l^.05/4`.
* The bands satisfy `w_{i+1}>cw_i`, and `cw_K≤l^{.05+o(1)}` because `16^K=e^{2.77√w}=l^{o(1)}`.
* Spacing 16 is **exactly** Hughes's (U5), `w_{i+1}≥8cw_i` at `c=2`. It is the boundary case, which is allowed. The number
  of DZ satisfies `Σ_{i<i*}2w_i≤(2/15)w_{i*}<w_{i*}/6`, as replayed.

**Inventory of every K-dependent constant in Lemmas 25–27 and Thm 24's proof** (I read each proof):

| source in Hughes | dependence | WIDE accounts? |
|---|---|---|
| Lemma 25 `‖u‖≤1`, line-basis isometry (5.5)–(5.6), ordered-list isometry `U` | exact | yes |
| (5.4): number of `(S,I)` | `4^K` | yes |
| Lemma 26 multipliers `√(Ym(a))`, using `Ym(a)≤∏V_i^{-1}≤2^K` since `V_i=log2+o(1)` | `2^K` | yes |
| Lemma 26 `T−T^enl` (one of K bands forced, mass `Δ≤2/f`) | `K` | yes, `O(K(1+T³)/f)` |
| Lemma 26 lattice (6.1), Minkowski, "boundedly many intervals", (4.2) ≤16 | absolute | yes |
| Lemma 27 `∏_{i∈I}V_i^{-1}` | `≤2^K` | yes |
| Lemma 27 raw I≠∅: `B` choices of `p*`, `B^K` exceptional choices, omission mass `(J+1)^{-K}` | explicit | yes |
| Lemma 27 comparison: congruence count `Y(f^{-1}+Y^{-.1})`, `B^K` | explicit | yes |
| (8.5) first test `2(J+1)^KY^{-1/2}`; second test `2^K` sets I | explicit | yes, `2^Kf^{-1/3}` |

I found **no other** `≪_K`. In particular (4.2) and (4.3) and the box and determinant counts are absolute. Lemma 26's
Fourier truncation needs only the *normalized* trivial bound O(1): its Schur row sums are ≤ `#R ≍ Y`, divided by Y.
WIDE's "integrated tail `O(T^{-2})` against the normalized trivial matrix bound" is therefore correct. Hughes's "trivial
matrix bound O(Y)" is the unnormalized bound, and with T in place of `L^{A₀}` a careless reading would leave `T^{-N}Y`,
which is not small. WIDE avoids this. The Dirichlet step also holds: if `d≤T`, then
`|θ−c/d|≤T/(dY)+T/(2Y)<2T/Y`, so `θ∈𝔐₁`.

**Numbers.**
* Clean part: `‖A_{∅,∅}‖≪e^{O(K)}(T^{-1}log Y+Y^{-.1}log Y)+e^{O(K)}KT³/f=U^{-1000+o(1)}`, because
  `log Y≤l^.07=e^{.07w}=U^{o(1)}`.
* Dirty part: `ε^{1/2}≤exp(−(.025+o(1))w^{3/2})`, since `K log(J+1)∼.05w^{3/2}` and
  `K log B_*≈.3w^{3/2}=o(log f)`. After `4^K·2^{K/2}` it is still `o(U^{-A})` for every fixed A.
* The comparison norm is at most `T³2^{K/2}B^{K/2}(f^{-1/2}+Y^{-.05})`, which is negligible.
* So `M_R≤U^{-2000R+o(R)}`, and WIDE's `U^{-1900R}` holds. ✔

## 3. Check of §2.2 (transfer) against Hughes pp. 30–36

* **(8.1).** I checked the following:
  * Shared-prime pairs cost `Y²/f`.
  * The divisor bound uses `(d,ℓ)|ν⇒(d,ℓ)=1` because band primes exceed `f>U≥|ν|`.
  * The comparison has `O(1+|ν|)` values of `ℓ′` per `k′`.
  * `|𝔐_ν|=|𝔐₁|≪T³/Y`.
  * At `t=0`, `τ(aℓ)τ(bℓ)≤4^Kτ(ℓ)²`.

  All of this is `xY·U^{O(1)}/f`. ✔
* **Primitivity.** `|t|≤4UY≤e^{l^{.07}+o(1)}=o(Z)`. ✔
* **(8.4)** is exact: `C_*²Σ_G1/∏G≤1` holds independently of K, and the `+1` in the multiple count is dominated because
  `∏G≍d₀Y≤d₀YM`. ✔
* **(8.5).** I checked the following:
  * `#DZ≤(J+1)^Ke^{2w_{i*}/15}≤e^{w_{i*}/6}`, because `K log(J+1)=O(w^{3/2})≤w_{i*}/30`.
  * The measure argument, then Markov, gives `200f^{-5/12}` per I and `2^K` sets I.

  WIDE's `2^Kf^{-1/3}` holds. ✔
* **(U3)-type counts.** The path primes number `K(J+1+2R)`, each with `log≤l^{.05+o(1)}`. So `log S≤l^{.37+o(1)}`, and
  the log absolute path mass is at most `l^{.42+o(1)}`. Both are `o(l)`. The boundary values number `e^{o(l)}`: the
  first test has `(J+1)^KY^{.2}` multipliers, and the second has `2^K` subsets and at most `e^{O(l^{.07})}` choices of
  `T_f` and pairs. ✔
* **(8.6) error against the main term.** `x^{-1/4000}=e^{-l/4000}≪U^{-1900R}=e^{-1900l^{.3}w^{5/4}}`. ✔
* **(8.11).** `(#_j)^{1/(2R)}=exp(O((K(J+1)log l+l^{.13})/l^{.3}))=O(1)`. There are `O(U)` interacting intervals.
  The Hölder chain gives `d₀YxU^{1/2−950}`. ✔
* **(8.12) and the draws.** These cost `2^KT³f^{-1/3}` and `K(J+1)²/f`. ✔
* **Cauchy loss.** `Q_Y−Q_maj≪xYU^{-940}` gives `T_Y≪xU^{-470+o(1)}`, which is ample for (2). ✔

## 4. Check of §2.3 (major arcs)

* `𝔐_ν` has at most `U T²` arcs with `q≤UT<f<Z`, so a, b, k and s are units mod q. Since `q<p`, the character `χψ` has
  p-part χ and is nonprincipal. ✔
* GRH saving for the first-band prime, at fixed product d: `(Y/d)^{-1/4}l^{O(1)}(1+T)` with `Y/d≥f/4`.
  - The factor `∏V_i^{-1}·∏_{i>1}V_i=V₁^{-1}` is absorbed. ✔
* Kernel: the support is `|ζ|≪U` and the derivatives are `≪(TU²)^j` (conservative; `(1+T)U` per order suffices).
* Dyadic tails with fixed j save `U^{-j}` outside `|t|≤xTU³, |s|≤TU³`, and these frequencies are `≤x²`. The inner range
  uses `sup|B_λ|²≪f^{-1/2}U^{O(1)}`. Arcs, characters (`q⁶`), the λ length and `τ(q)²` cost `U^{O(1)}`. ✔
* Small inaccuracy, harmless but to be fixed (F4 below): the arc width for `𝔐_ν` is `O(T/(|ν|Y))`, with
  `|λ|≪T/|ν|`. The note's `O(T/Y)` is an upper bound only. CORREL `5b03c1cca` corrected the same point.

## 5. Check of §3 (application and moments)

* **Identities, replayed on 20,000 random cases:** `mk+(u−s)=s n_u`, `mk≡u(4sv−1) mod 4suB` and the converse. ✔
* **Splitting k mod `4suB≤4U³<k`.** This forces `u|m` and needs no unit hypothesis on `4sv−1`. ✔
* **Tests.** The tested primes (P₀, bands, Q) all exceed `U^{50}>4BU`, are pairwise disjoint as ranges, and are distinct
  from k. So the tests on `n_s` live on `m/u`, and those on `n_u` live on `h/s`, with `s|h` forced. ✔
* **Sizes.** `N′≥X^{.18}≥x^{1/6}` because `log(su)=O(w^{5/4})`. Also `k>Z=e^{l^{.95}}`. ✔
* **Model expectation.** I verified exactly that the probability of exactly one prime of a band at exponent one is
  `∏(1−1/q)·Σ1/q`. So `m₀=μ·e^{−O(K)}`, with `W≤5` in fact. ✔
* **Subset inversion.** I checked `binom(H,j)≤binom(H,r)binom(r,j)` exhaustively for `H<40`. The truncation bound
  `(1+3^r)binom(H,r)` held in all random Boolean tests (n≤8). ✔ The term count is `X^{r/w²+.38}=X^{.38+o(1)}`. ✔
* **Chebyshev.** The exceptional count is `≪|ℬ|(1/(mm₀)+U^{-20}/m₀²)`, and `mU^{-20}≪m₀` because `m≤U` and `μ≥1/U`.
  Hence (1) holds with loss `e^{O(K)}`. ✔

## 6. Stress points and challenges

1. **Uniformity in K: the main risk.** The table in §2 is the full inventory as far as I can read the proofs. A
   reader must still trust that Hughes's displayed proofs are complete (unrefereed) and that no `≪_K` is hidden in
   Lemma 35. Lemma 35 is K-free as used, because it counts residue classes modulo S, `log S=o(l)`. **Not independently
   proved by me:** Lemma 35 itself, the geometric claims inside Lemma 26 beyond the displayed steps, or the GRH Perron
   step (inherited from CORREL and audited there).
2. **Uniformity in f.** `w₁` ranges over `[l^.05/4,l^.05]`, and every use needs only `log f≥l^.05/4`. ✔
3. **Uniformity in A (Hughes's `A₀`).** It is replaced by T throughout. The places where `L^{A₀}` appears are (4.1),
   Lemma 26, Lemma 27's comparison term, (8.1), (8.7), (8.12) and the major-arc count and width. All were checked above
   with T. ✔
4. **Onset.** This is asymptotic only, and astronomically so.
   * The dirty part beats `U^{-1100}` only once `.025w^{3/2}>1100w^{5/4}`, that is `w≳4·10^{18}` (replayed).
   * The subset truncation needs `w` of order `10^5`.

   "No effective onset" is stated, but the label should say explicitly that "sufficiently large" here means far beyond
   any computation. The exponents 1000, 1100 and 50 are arbitrary choices.
5. **Is 5/4 sharp?** No, and this is a challenge, not a defect. The constraints are:
   * `K log(J+1)≫log U`;
   * `K log B_*=o(log f)`;
   * `16^K=l^{o(1)}`;
   * a loss `e^{O(K)}`.

   They seem to allow `K=w^{1−δ}` and `log U=o(w^{2−δ})`, with a diagonal loss `L^{o(1)}`. I have not verified this, and
   it is optional.
6. **Quantifiers.** As in CORREL before `5b03c1cca`, the theorem does not say that B, v, 𝒮, the signs `ε_s` and F are
   fixed before b (they may depend on p; the exceptional set depends on all of them). This is required (R2).
7. **The sentence "lose a superlogarithmic factor in passage to a subset"** is ambiguous. The intended meaning (F=1) is
   that any subset of ℬ of size ≥ `|ℬ|e^{C√w}/m`, which can be as small as `|ℬ|U^{-1+o(1)}` when `m≍U`, keeps both signs
   at most of its elements. This must be said precisely (R3).
8. **Falsifiers and screens.** F1–F4 are present and adequate. F3 uses the old CORREL wording; `5b03c1cca` sharpened it
   with the Jacobi-symbol example modulo `5r²`. Adopt that wording (F3 fix).
9. **Scope.** WIDE is for `X∈[p^{.049},p^{.051}]` only. The band-prime GRH saving needs `log x≍log p`, so nothing here
   extends CORREL §6 (polylogarithmic X). The scope line should say so (F5).

## 7. Required fixes (by location)

* **R1 (§0 Label).** Cite CORREL at the audited pin `5b03c1cca`, not `48288297a`, and inherit its label wording:
  * "in conventional terms conditional on Dirichlet GRH and on correctness of the cited Hughes machinery, including
    proof internals; Hughes's Lean deposit is not invoked";
  * name the **additional** burden: the proofs of Lemmas 25–27, (4.2), (4.3), (5.2)–(5.6) and (6.1), and (8.5)–(8.12),
    re-run with growing K and with `T=U^{1000}` in place of `L^{A₀}`. CORREL used Thm 24 only as a statement.
* **R2 (§1).** Add the quantifier order: B, v, 𝒮, `ε_s` and F are fixed (possibly depending on p) before b, the
  exceptional set depends on them, and there is no simultaneous assertion over b-dependent choices. "Sufficiently large
  p", ineffective.
* **R3 (§1).** Replace the "superlogarithmic factor" sentence with the precise subset statement of §6.7.
* **R4 (§2.1).** Display the K-uniform replacement of (4.5) as a lemma, with its hypotheses checked: `R≤l^{.3}`,
  `R(J+1)^{-K}≤1`, `f≥L^{4CK+1}`, spacing `=8c` per (U5). Conclusion:
  `M_R^{1/(2R)}≪e^{O(K)}(T^{-1}log Y+Y^{-.1}log Y+KT³/f)+4^Ke^{O(K)}(ε^{1/2}+B_*^{K/2}T³(f^{-1/2}+Y^{-.05}))`, absolute
  constants. Also state the K-constant inventory of §2 above. At present this is spread over three bullets and is hard
  to audit.

## 8. Recommended fixes (non-blocking)

* **F3 screen.** Adopt the `5b03c1cca` wording.
* **F4 (§2.3).** Use arc width `O(T/(|ν|Y))` with `|λ|≪T/|ν|`, and say that a, b, k and s are units mod q because
  `q≤UT<f`.
* **F5 (Scope).** Add "only `X≍p^{.05}`; no CORREL §6 small-X analogue."
* **F6.** Optionally, note that `5/4` is a convenient choice (§6.5).
* **F7 (§2.1).** Write "normalized trivial bound O(1)" explicitly, to pre-empt the `T^{-N}Y` misreading.

## 9. Coverage

**Checked by hand against `h.txt`:**
* the statement of Thm 24 and its proof;
* Lemmas 25, 26 and 27 and the sector and lift steps (5.1)–(5.6);
* the good-state tests (4.3) and (8.5);
* Lemma 31 as used;
* Lemma 32, (8.6)–(8.12);
* the major arcs (8.13)–(8.15).

**Checked in WIDE:** all of §§1–3. **Read in CORREL:** §§2–4 at both pins, with their diff.

**Replayed** (one process, `ulimit -v 950000`, `timeout 90`, fresh `mktemp -d`, under 1 s):
* the §3 identities and congruence;
* the spacing ratio 2/15;
* the binomial inequality and the subset-inversion truncation bound;
* the band exactly-once identity;
* the onset thresholds.

**Not checked:**
* Lemma 35, Lemma 34 and Lemmas 29–30, which WIDE does not use; WIDE replaces them with GRH;
* the GRH Perron and Borel–Carathéodory step, inherited from the CORREL audits;
* any Lean formalization;
* any downstream use in TWO or DENSE, or any combination into a descent;
* the optional improvement in §6.5.

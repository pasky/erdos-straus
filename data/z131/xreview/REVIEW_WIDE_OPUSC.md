# REVIEW_WIDE_OPUSC — independent hostile Opus review of z131 WIDE at `2e93b544e`

Reviewer: Claude Opus (cross-lab reviewer of Astra work), side agent z131-rwidec. Object: `git show 2e93b544e:notes/z131/WIDE.md`
(the only lane file in `a0563abc2..2e93b544e` that belongs to WIDE; the lane added no scripts or data). Primary source:
Hughes arXiv:2612.15815v1, local `h.txt`/`h.pdf` (PDF SHA-256 `a30be129…5bda`, checked to match the hash in the note).
Baseline: CORREL at the reviewed pin `5b03c1cca` (identical to `main`), and its pre-audit version `48288297a`, which WIDE cites.

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL (partial sign input)** is endorsed. STATUS delta none is endorsed. I found no
CLAIMED proof of ES and no fatal flaw. Every growing-K and growing-ν dependence I traced through Hughes §§4–8 is either
absolute, `exp(O(K))`, `exp(O(w^{3/2}))` against `f=exp(l^{.05}/2)`, or a fixed power of U, as the note says. The fixes
below are about the provenance pin, the label wording, quantifier order and an onset that is so large that it should be
stated.

## 1. What was checked (coverage)

Line-by-line against `h.txt` pp. 23–37 (§4 model, §5 registers, Lemma 25, (5.2)–(5.6), Lemma 26, Lemma 27 with its
proof, the proof of Thm 24, (U1)–(U5), Cauchy step, (8.1)–(8.4), Lemma 31, the good-state calculation (8.5), Lemma 32
(8.6)–(8.9), (8.10)–(8.12), the major-arc set-up (8.13)–(8.14)). I listed every `≪_K`/`≪_{K0}` in §§4–8 (`grep` of
`h.txt`, lines 1420–2380) and checked that WIDE addresses each one. Also WIDE §3 against CORREL §§3–4 at `5b03c1cca`.

Not checked: the proofs of Hughes Lemma 35 and Lemma 31 (used as stated, S-dependence only); the base correctness of
Thm 24 at fixed K; CORREL §2.2's GRH/Borel–Carathéodory derivation (taken from the seven CORREL audits); the Lean GRH
status (z84); any numerical simulation of the analytic estimate (not meaningful at this onset). No Lean claim is made by
WIDE, and I make none.

## 2. Growing K: the internal dependencies of Hughes Thm 24 (WIDE §2.1)

Parameters: `l≍L`, `w=log L`, `K=⌊√w⌋`, `J=⌊l^.05⌋`, `R=⌈l^.3⌉`, `f=e^{w₁}`, `w₁≈l^{.05}/2`, spacing 16, `T=U^{1000}`,
`U=e^{w^{5/4}}`. Then `16^K=e^{2.77√w}=l^{o(1)}`, so `2w_K=l^{.05+o(1)}≤l^ϑ` (ϑ=.2) and (U5) `w_{i+1}≥8c·w_i=16w_i`
holds with equality (c=2). κ=.05<κ₀=min(ϑ,(1−2ϑ)/3)=.2. All confirmed.

| Hughes step | K-dependence in source | WIDE's treatment | my check |
|---|---|---|---|
| Lemma 25, `‖u‖≤1` | exact | used | exact; uses only (U4) |
| (5.3)–(5.4) sector cut `B=KR`, `4^K` terms (S,I) | `≪_K` hidden in sum | `4^K` explicit | correct; `4^K=U^{o(1)}` |
| (5.5)–(5.6) line-basis lift | exact | exact | exact |
| Lemma 26: ordered-list isometry | exact | exact | `(J!)^K/((J+1)!)^K=(J+1)^{-K}`, exact |
| Lemma 26: `Y m(a)≪_K 1` | `≪_K` | `≤2^K` | `Ym(a)≤Y/(a∏V_i)≤2^K` as `a≥Y`, `V_i≥1/2` ✓ |
| Lemma 26: Fourier/Dirichlet step | `L^{ϑ−A₀}` | `T^{-1}log 2Y+Y^{-.1}log 2Y` | d>T forced (else θ∈𝔐₁); `d≤⌈Y/T⌉` gives `d log 2d/Y≤log(2Y)/T` ✓; (6.1) constants absolute ✓ |
| Lemma 26: `a_i=b_i` removal | `≪_K(1+L^{3A₀})Δ` | `O(K(1+T³)/f)` | weighted Schur: `Σ_b m(b)` with one forced prime `≤2/f`, K choices ✓ |
| Lemma 27 raw, I=∅ | `≪_K 1` | absolute | 16 positions by (4.2), weights ≤1 ✓ |
| Lemma 27 raw, I≠∅ | `≪_K ε` | `2^K(B(J+1)^{-K}+B^K f^{-1/4})` | `∏_{i∈I}V_i^{-1}≤2^K`; (4.3) threshold `100e^{-w}` vs `32e^{-w}` absolute; DZ unique since primes of D⊂G′, of Z⊂E′ disjoint ✓ |
| Lemma 27 comparison | `≪_K B^K L^{3A₀}(…)` | `2^K B^K T³(f^{-1}+Y^{-.1})` | ✓; `log B^K≈.3w^{3/2}=o(log f)` |
| Thm 24 hypothesis `f≥L^{4CK+1}`, `ε≤K+1` | needed for fixed-K bookkeeping | bypassed by direct estimate | ε is tiny here; fine |
| (U2) `log Y`, `log d₀` | `≪_{K0}` | `≤l^.07`, `≤l^.13` | `log d₀≤2KJw_K=l^{.10+o(1)}` ✓ |
| (U3) path primes, path mass | `≪_{K0}` | `o(l)` | `K(J+1+2R)` primes of size `≤e^{l^{.05+o(1)}}`: `log S≤l^{.35+o(1)}`; mass `≤l^{.42+o(1)}`, `C_*²` log `l^{.05+o(1)}` ✓ |
| (8.5) first test | `(J+1)^{K0}Y^{-1/2}` | `e^{O(w^{3/2})}=f^{o(1)}` | ✓ |
| (8.5) second test, `#DZ≤e^{w_{i*}/6}` | uses `K0 log(J+1)≤w_{i*}/30` | `K log(J+1)=o(log f)` | geometric sum of `2w_i/w_{i*}` is exactly 2/15 (replayed) ✓; Markov and `2^K` sets I give `2^K f^{-5/12}` ✓ |
| (8.6) cube/boundary count | `e^{o(L)}` | `e^{o(l)}` | number of `T_f` `≤e^{O(w_K)}`, multipliers `≤e^{l^{.1+o(1)}}`, `(2R+1)2^K` states ✓; Lemma 35 with full root-box scaling, consistent with the `5b03c1cca` fix ✓ |
| (8.11) `(#j)^{1/(2R)}≪1` | `L^{O(K0 J)}` | `(O(l))^{K(J+1)}` | needs `KJw/R→0`: `√w·l^{.05}w/l^{.3}→0` ✓ |
| (8.12) `1−w(a,b)` | `≪_{K0}(J+1)²/f` | `O(K(J+1)²/f)` | ✓ |
| t=0 terms, `τ(a)τ(b)` | `4^{K0}` | `4^K` | ✓ |

The only non-trivial competition is in the dirty parts. With `B_*=KR`,
`ε^{1/2}≈exp(−½K log(J+1)+O(w))=exp(−.025w^{3/2}(1+o(1)))`, and this must beat `U^{-950}=exp(−950w^{5/4})` after a
`8^K`-type loss. This holds as `w^{1/4}→∞`, as WIDE says. **But the onset is `w^{1/4}≳3.8·10⁴`, i.e. `log log p≳10^{19}`**
(replayed, §5). That is not an error, since the note claims no effective onset. It does mean that no finite instance can
use the theorem. The note should say so (fix F4).

The clean part is `U^{-1000+o(1)}`, so the sum in (5.4) is `≤U^{-950}` for large p, and `M_R≤U^{-1900R}`, summed over
starting lists with `Σ‖u_G‖²≤1` ✓. In (8.6) the error `x^{-1/4000}` beats `U^{-1900R}` because `R log U=l^{.3}w^{5/4}=o(l)` ✓.
In (8.11) the loss from `O(U)` interacting slope intervals gives `U^{1/2−950}` (WIDE writes `U^{1−950}`, harmless) ✓.

**Conclusion on applicability.** WIDE correctly says that neither Thm 24 nor Thm 28 applies as stated (both fix K). Its
adaptation re-runs proof internals. I found no step where fixed K is used other than as a constant. The adaptation is
therefore sound at the level of detail of CORREL. It is still a new burden on Hughes's proof, beyond what the seven CORREL
audits certified, which were all at fixed K and polylogarithmic ν and arc height.

## 3. Growing ν and the arc height T (WIDE §§2.2–2.3)

* `|ν|≤U<f`: band primes are coprime to ν (Lemma 31, divisor bound `(d,ℓ)|ν⇒(d,ℓ)=1`) ✓. `|t|≤4UY=o(Z)` gives
  primitivity ✓. `C_pos=O(1+|ν|)` adds `R log U=o(l)` to the path mass ✓.
* Arcs of 𝔐_ν: denominators `≤|ν|T≤U^{1001}<f<Z<p`, count `≤|ν|T²`, width `≍T/(|ν|Y)`, disjoint since `Y≥f^K≫(UT)²` ✓.
  `χψ` keeps conductor divisible by p ✓.
* `B_λ` with all but the first prime fixed: `r∈P₁∩[Y/d,4Y/d]` forces `Y/d≥f/4`. The GRH 3/4-line bound gives relative
  saving `f^{-1/4}l^{O(1)}(1+UT)`. Summing `1/d` gives `∏_{i≥2}V_i`, cancelled by the normalisation up to `V₁^{-1}≤2` ✓.
  The saving is `exp(−l^{.05}/16)`, which beats every fixed power of U ✓.
* Archimedean kernel: `u=xe^z(e^{ζ/x}−1)`, support `|ζ|≪|ν|`. Then `∂_zΦ(u)=uΦ′(u)≪|ν|(|λ|+|ν|^{-1})≪T`, `∂_ζ≪T`.
  WIDE's `(TU²)^{j+k}` is a safe overestimate. The prefactor U (area) and fixed-j tails give `U^{-A}` outside
  `|t|≤xTU³,|s|≤TU³`; inside, the frequencies are `≤x²`, where the GRH bound holds ✓. With (8.14) the interior costs
  `U^{O(1)}f^{-1/2}` ✓.

## 4. Application (WIDE §3)

* Identity `u n_s+(u−s)=s n_u` and the class `mk≡u(4sv−1) mod 4suB`, including the converse (`u|mk` and
  `b=(mk/u+1)/(4s)≡v mod B`), replayed on 20 000 random toy cases ✓. No unit condition on `4sv−1` is needed ✓.
* α: the tests of `n_s` live on `m/u`, since u has no primes `>U^{50}` and k∈Q lies outside P₀ and the bands ✓.
  γ: `s|h` is automatic (band primes `>U≥s`); `n_u=a·(h/s)` with h/s band-free ⇔ exactly one band prime each, exponent
  one, with a unique a ✓. β: prime k>Z ✓. `N′≈X^{.18}≥x^{1/6}≈X^{.167}` ✓. `w₁=(log X)^{.05}/2` lies in
  `[l^{.05}/4,l^{.05}]` ✓.
* Losses: classes `≤4U³`, `x/|ℬ|≤U³`, Perron and dyads `l^{O(1)}`, all well inside `U^{-100}→U^{-20}` ✓.
* Band success probability `(Σ1/q)∏(1−1/q)` for "exactly one prime, exponent one": exact identity, replayed with
  rationals ✓. So `m₀=μ exp(−O(K))` ✓.
* Subset-inversion truncation at `r=⌈w^{3/2}⌉`: reciprocal mass over both labels `≤2w+2K<3w` ✓.
  `(1+3^r)(3w)^r/r!=exp(−w^{3/2}(½log w−O(1)))=o(U^{-20})`, numerically from about `w≈10⁵` (replayed) ✓.
  Moduli `X^{.38+r/w²}=X^{.38+o(1)}`, number of terms `X^{o(1)}` ✓.
* Second moment: the off-diagonal `m²U^{-20}≪m m₀` needs `mU^{-20}≪μe^{-O(K)}`. This holds since `m≤U` and `μ≥1/U` ✓.
  Chebyshev gives (1). The sign counts are `≥m m₀/24` after `W≤6` ✓. `n_s<8XU<p`, so χ≠0 ✓.

## 5. Replays (scratch `mktemp -d`, uv, `ulimit -v 1e6`, `timeout 60`, <1 s)

1. The identity and congruence, plus the converse, on 2·10⁴ random (B,v,s,u,b): pass.
2. `Σ_{k≥1}2·16^{-k}=2/15`: pass.
3. Onset of the dirty-part dominance `.025w^{3/2}−K log 8−.3w>950w^{5/4}`: first true at `w≈10^{19}`.
4. Truncation `(1+3^r)(3w)^r/r!<U^{-20}`: true from `w≈10⁵`.
5. Band "exactly one, exponent one" probability equals `(Σ1/q)∏(1−1/q)`, exactly over 20 primes: pass.

## 6. Burdens beyond the reviewed CORREL `5b03c1cca`

1. **Growing K=⌊√w⌋** throughout Thm 24, Lemmas 25–27 and Lemma 32. This is new and needs its own review; §2 above is
   one such review.
2. **Shift `|ν|≤U`**, super-polylogarithmic (CORREL: `l^C`).
3. **Arc height `T=U^{1000}`** (CORREL: `l^{A₀}`), with clean saving `T^{-1}`.
4. **An arbitrary residue class `v mod B`** with `B≤U` (CORREL: `B|b`, `B≤L^A`).
5. **`|𝒮|≤U` and `μ≥1/U`**, with subset truncation at `r=w^{3/2}` (CORREL: `C_A w`) and `P₀` starting at `U^{50}`.
6. **The trade-off `5/4<3/2`** between `log U` and `K log J`, with the astronomically large onset of §2.

All six are handled correctly, in my reading.

## 7. Required fixes (by location)

* **F1 (§0 Label, provenance).** WIDE cites CORREL "§§2–4 `48288297a`", which is the pre-audit version. It must cite the
  reviewed `5b03c1cca`, and the WIDE text agrees with that version (for example the full root-box scaling of Lemma 35 and
  the arcs of width `≍T/(|ν|Y)`). Moreover, `notes/z131/CORREL.md` **does not exist in the tree of `2e93b544e`**: none of
  `7cd06b59e`, `032665d07`, `48288297a`, `5b03c1cca` is an ancestor. So the link `[CORREL](CORREL.md)` is dangling on the
  lane branch. It resolves only on `main`. Merge WIDE onto a base that contains CORREL at `5b03c1cca`.
* **F2 (§0 Label, conditionality).** Add CORREL's sentence: "In conventional terms conditional on Dirichlet GRH and
  correctness of the cited Hughes machinery." State explicitly that Hughes's Thm 24 and Lemma 32 are used **only through
  their proofs**, re-run at growing K (§2.1), which no CORREL audit covered. "PROVED relative to Hughes §§4–9" without
  this reads as if stated theorems were invoked.
* **F3 (§1, quantifiers).** Import CORREL §1's order: fix X, B, v, 𝒮, the signs ε_s and F (possibly depending on p)
  before varying b. The exceptional set depends on all of them, and there is no simultaneous statement over b-dependent
  choices.
* **F4 (§0 or §2.1, onset).** State that the dirty-part comparison `exp(−.025w^{3/2})` vs `U^{-950}` needs
  `w=log log p≳10^{19}`, so the theorem is purely asymptotic. Even more than CORREL, no finite or numerical use is possible.
* **F5 (§0 Result, notation).** Define `log₂p=log log p`, since `log₂` reads as the binary logarithm.
* **F6 (§1, last paragraph).** Replace "lose a superlogarithmic factor in passage to a subset" with the quantitative
  statement: for F=1 the exceptional set is `≪|ℬ|e^{O(K)}/m`. So a subset of relative density δ keeps almost all of its
  elements once `m≥e^{CK}/(δ·o(1))`, with δ as small as `U^{-1+o(1)}`, which is below every power of `1/log p`.
* **Minor (optional).** Notation clashes: T (Hughes's K₀-subset and interval length in (8.14)); F (the Boolean function,
  the Schur sum and the transform); 𝒜 vs Hughes's `A_T`. "`U^{1−950}`" in §2.2 can be `U^{1/2−950}`. W≤5 actually
  (6 primes `>X^{.18}` exceed `8XU`); "≤6" is fine.

None of F1–F6 changes the mathematics.

## 8. Debate and challenges considered and dismissed

* *"Thm 24's `≪_K` constants could grow super-exponentially in K."* Every `≪_K` in §§4–8 was located (§2 table). The worst
  is `B^K=e^{.3w^{3/2}}`, and it only multiplies `f^{-1/4}` or `Y^{-.05}` terms.
* *"`R(J+1)^{-K}≤1` fails?"* No: `(J+1)^{-K}=e^{-.05w^{3/2}}`.
* *"The second goodness test needs `K log(J+1)≤w_{i*}/30`, which is false for growing K."* No: `w^{3/2}` vs `l^{.05}`.
* *"With K→∞, `m₀` and the exceptional factor `e^{O(K)}` are no longer constants."* That is true, and the note says so in
  (1).
* *"The GRH saving needs `log x≍log p`."* That is why X is in `[p^{.049},p^{.051}]`. WIDE does not extend CORREL §6.
* *"Disjointness of the arcs with q up to `U^{1001}`."* `Y≥f^K`, so yes.
* *"Lemma 26 Dirichlet step with T in place of `L^{A₀}`."* `θ∉𝔐₁` with `|v|≤T/2` forces `d>T` as in the source.

Commit of this file: see the git log of `data/z131/xreview/REVIEW_WIDE_OPUSC.md` in worktree z131-rwidec.

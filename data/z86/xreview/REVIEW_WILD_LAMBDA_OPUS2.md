# REVIEW_WILD_LAMBDA_OPUS2 — independent second hostile Opus audit of the λ record, `notes/z86/WILD.md` §§2–3

**Assigned commit:** `8eb547dec` (read only via `git show 8eb547dec:…`). §§0, 2–3 of `notes/z86/WILD.md` are byte-identical
to the R1 commit `0be072590`; R2 changed only the header (Scope line and review guide) and added §§6–8. **Not reviewed here:**
§§1, 4–8, `scripts/z86_wild*.py`. I did not read the other WILD reviewer's report or any other z86 review.

**Verdict.** §2.1 (unconditional, `3/(π²√e)`): **SOUND**. §2.2 (`24/π²` under Dirichlet GRH): **SOUND**. §3
(`λ(p) ≪ log(2q) log₂(3q)` at `p≡1 (4)`): **SOUND**. I found no FATAL or MAJOR defect and nothing that needs fixing
before promotion. The minor and optional items are m1–m6 below. As a repository comparison on a relaxation, scoped promotion
to STATUS §1B (RECORD) is **warranted**: this review counts toward the gate, but the gate is closed only if the other review
also passes. I could not refute the result, and nothing here bears on ES itself or on λ ≤ 3.

## 1. Dependencies checked

* `ZAREMBA_TRANSFER.md` §2: the HJ formula `r(p/A) ≤ 1+Σ_{i odd}a_i(p/A)`, the λ definition, and the ABH attribution
  `λ(p) ≤ (6/π²) log p log₂ p + O(log p)`. `reviews/board-two-slate-review.md` §(1) gives a verbatim quote of ABH
  arXiv:2210.14095v2: Thm 1 and Thm 6 hold for **every N ≥ 3** with `0<t≤(log N)^C`, exceptional proportion `≪_C 1/t`, and
  identity (5) `D = −S_alt/12 + O(1)`. So the use at composite denominators D in WILD §§2–3 is covered, uniformly in D.
* `Z68_SIGN.md` Lemma 1 (i), (ii), (iv): `n = bXY − XY′ − X′Y` and `XA ≡ Y (mod n)`, **without a χ(−1) factor**. Hence
  `χ(A)=χ(XY)` at every prime, including `p≡3 (4)`. This matters because §2 is claimed at all large primes. I re-derived it
  from the matrix product and replayed it (R1 below).
* `notes/z84/LIT_SCOUT.md` §2: the status of Dirichlet GRH (Lean-checked, unrefereed). The §2.2 label ("Dirichlet GRH
  only in §2.2") is consistent with it. Only GRH for `L(s,(·/p))` is used.
* Repository priority: `git grep` at `8eb547dec` for λ bounds in every `*.md`, `notes/`, `data/` and `paper/`. Before
  WILD, the best **unconditional** pointwise bound was the ABH corollary `(6/π²)` (BOARD2_SLATE §(1), DISCOVERIES (J)105,
  HARDNESS_MAP l.336, FRONTIER l.611). Below it are Theorem A (constant 10, Chang/Larcher) and the trivial `λ(p) ≤ n_p`
  (`BRAINSTORM/bsA_farey_lnr_pigeonhole.md` Lemma 1). The only **conditional** bound is Theorem B, `λ ≤ 1.04 M log p`
  under the ad hoc hypothesis ZQ_M. Under GRH, `λ ≤ n_p ≪ log² p` is worse than log p log₂ p. I found no earlier
  `log₂p·log₃p`-type bound, no bound in terms of a single nonresidue q, and no statement in the repository contradicting
  one. The `≫ log p·log₃p` i.o. lower bounds in the repository (OAI_DUMP_IMPACT A4, POINTWISE_SIZE, Graham–Ringrose)
  concern least nonresidues and Type I parameters, not λ, so they do not conflict. FRONTIER l.611 and ZAREMBA §2 say that
  6/π² is the typical constant and that "the λ bound is not sharpened by passing to the minimum, by this method". That
  claim is scoped to the single-denominator method, so WILD does not contradict it, but see m5. **External literature
  priority was not checked** (no survey, per the brief). The note correctly makes no priority claim.

## 2. §2 transfer: line-by-line

* **Glue algebra.** `X′ ≡ −p/Y (X)` and `Y′ ≡ −p/X (Y)` make `p+X′Y+XY′ ≡ 0` modulo X and modulo Y. CRT then gives
  integral b, and `b > p/(XY) ≥ p/N² > N ≥ max(X,Y) ≥` every wing letter, because `N³<p`. That makes b the unique
  largest letter, so (X,Y) can be recovered and the words are distinct. Distinctness is needed only for the counts used
  in §3, not for the λ bound. `X′` is a nonzero unit because `X<p`. All letters are ≥2, so the glued word **is** HJ(p/A)
  and `r(p/A) = r(X/X′)+1+r(Y/Y′)` exactly.
* **Pair supply.** Fix B. The integers `Z≤N` prime to `B!` number `≍N/log B`. Take the more frequent sign among them and
  pair it with the at least δN integers of the opposite sign. Pairs with a common prime have that prime `>B`, so they cost
  at most `N²/B`, which is `o_δ(N²/log B)` for large B. Pairs with a coordinate `≤c_δN` or equal to 1 cost
  `O(c_δN²)`. This gives `≫_δ N²` coprime pairs of opposite sign. ✓
* **Exceptional sets.** For fixed X, `Y↦X′` is constant exactly on classes modulo X, so it has multiplicity at most
  `N/X+1 ≤ 2/c_δ` on `[1,N]`. ABH exceptions number `O(φ(X)/t)`, so `O(N/t)` values of Y are lost per X and `O(N²/t)`
  in total. The right side is symmetric. With t fixed (depending on δ) and `t ≤ log D` for large D, ABH applies uniformly
  over all `D∈[c_δN,N]`. ✓
* **Length per wing.** `r(D/a) ≤ 1+Σ_{j even}c_j(a/D) = 1+(S+S_alt)/2 ≤ (6/π²)log D log₂D + O(t log D)`. Two wings
  give `(12/π²) log N log₂ N + O_δ(log N)`. ✓ (The HJ inequality at composite D was replayed in R2.)

## 3. §2.1 sign supply and the √e constant

* **Second moment.** On a hypothetical subsequence where the negative harmonic mass is `o(log L)`:
  * `Σ_{χ(n)=−1} w(n)/n ≥ Σ_{ℓ∈S}ℓ⁻¹ Σ_{m≤L^κ,χ(m)=1}m⁻¹ ≥ (κ−o(1))H log L`, since each n is represented at most w(n) times;
  * `Σ w²/n ≤ (1+log L)(H+H²)`.

  Cauchy–Schwarz then gives `κ²H² ≤ o(1)(H+H²)`, so `H=o(1)`. ✓
* **Vinogradov step.** Every negative integer has a negative prime factor. So the density of negatives up to `p^β` is at
  most `H + log(β/((1−κ)θ)) + o(1)` (Mertens, no floor error). This is `< 1/2 − c` once `β/((1−κ)θ) < √e`, which is
  possible with `β>1/4` exactly when `θ > 1/(4√e)`. Burgess gives density `1/2+o(1)` at `p^β`, `1/4<β<1`, for prime moduli
  and every r. Contradiction ✓. The constants κ and β depend only on θ.
* **Positive mass.** `Σ_{n≤L}χ(n)/n ≥ −1` because `1*χ ≥ 0` and the fractional parts cost at most L. So the positive
  mass is `≥ (½−o(1)) log L`. ✓
* **Mixed prefix.** If the proportion of one sign were `<δ` on all of `[L^η,L]`, partial summation would give that sign a
  mass of at most `(η+δ)log L + O(1)`. Intermediate values (steps of size `O(1/N)`) then give one N carrying both signs at
  proportion `≥ δ/2`. ✓
* **Final constant.** `(12/π²)·θ·log p log₂ p` with `θ↓1/(4√e)` gives `3/(π²√e) ≈ 0.184`, against `6/π² ≈ 0.608`. The
  ratio is `1/(2√e)`. `θ<1/3` ensures `N³<p`. ✓

## 4. §2.2 (Dirichlet GRH)

The setup is `N=(log p)^{2+ε}` and `x=N/m ≥ (log p)^{2+ε/2}`. A smooth explicit formula for the primitive quadratic
character modulo p gives `O(√x log(px))`, which is `o(x)`, so each sign has `≫x/log x` primes in `[x/2,x]`. Since the
prime `ℓ>√N` is unique in `mℓ`, the integers `mℓ` are distinct and give `≫_ε N` of **each** sign below N. This uses
`Σ_{m≤(log p)^{ε/2}}1/m ≍ ε log₂p` against `log N ≍ log₂p`. The transfer then gives
`(12/π²)(2+ε)log₂p·log₃p(1+o(1)) + O_ε(log₂p)`, hence `24/π²` after `ε→0`. ✓ This improves on the order of every earlier
repository bound under any hypothesis, including ZQ_M's `≪ log p`.

## 5. §3 (the bound in terms of one negative prime q, p≡1 (4))

* **Case split.**
  * Bounded q: `λ ≤ r(p/q) ≤ q`. HJ denominators strictly decrease. If `q>p`, then p is bounded too.
  * `p ≤ q^{310}`: the ABH bound at p is `≪ log q log₂q`.
  * Otherwise the "stronger form" applies.

  ✓
* **(3.1) follows from failure.** Suppose some `N∈[U^η,U]` were δ-mixed, with `U=q^{100}`. Then `N³<p` and the transfer
  gives `≫_δ U^{2η} ≥ q^{c_n}` words of length `≤ C₁(δ)log q log₂q` with `X,Y≤q^{101}`. That contradicts failure along a
  sequence with `C_n→∞` and `c_n→0`. Hence, as in §2.1, the negative harmonic mass up to U is `o(log U)`. The prime line
  of (3.1) follows from the same Cauchy argument with `κ=7/10`: a negative-prime set up to `U^{.3}=q^{30}`, with first
  moment from positive m up to `U^{.7}`. ✓ Burgess is not used in §3. "Any nonresidue q" is legitimate.
* **Fact 1 (lower linear sieve).**
  * `(t/q)=−1` makes `(t/·)` a nonprincipal character on odd n, periodic modulo `4|t|`, with density `ρ=φ(4|t|)/(8|t|)`.
  * Level `q^8` and limit `q²` give `s=4`, and `f(4)=e^γ log3/2 > 0`.
  * The remainder `O(q^{9.5})` is negligible against `V ≥ q^{20}`.
  * All primes dividing 2t are `≤ q^{3/2} < q²`, so `ρ∏(1−1/ℓ) ≥ ½∏_{ℓ≤q²}(1−1/ℓ) ≫ 1/log q` uniformly in t.
  * There are `≍log q` dyadic ranges, so the total mass is `≫1`, uniformly in t.

  ✓
* **Fact 2.** The negative z in Z have a negative prime factor in `(q²,q^{21}] ⊂ [1,q^{30}]`, so their mass is at most
  `o(1)·∏_{q²<ℓ≤q^{21}}(1−1/ℓ)⁻¹ = o(1)`. ✓
* **Two rough numbers kill all short vectors.**
  * Short pairs modulo `qz₁` have `|c|,|l| ≤ q^{3/2}`, so their cross-determinants are `≤2q³ < q^{21}` and vanish: there
    is one slope a/b.
  * Since `q²>q^{3/2}`, q divides neither coordinate. Then `a≡pb (q)` gives `(ab/q)=(p/q)=(q/p)=−1`, using `p≡1 (4)`.
  * If a short pair existed modulo `X ⊇ qz₁z₂`, every prime of z₂ would exceed the coordinates, so `(ab/z₂)=(p/z₂)`.
    Jacobi reciprocity (`p≡1 (4)`, z₂ odd and positive) makes this `(z₂/p)=χ(z₂)=+1`, contradicting `(t/z₂)=−1`.
  * The property passes to every multiple of `qz₁z₂`, because a violation modulo X is a violation modulo `qz₁`.

  ✓ (replayed in R5 and R6)
* **Count of separated u.** The count is `Σ_{z₁}Σ_{z₂}U/(z₁z₂ log B) ≫ U/log B`. The multiplicity is bounded: u has at
  most 50 prime factors `>q²`, and both z₁ and z₂ are built from them. `q∤u`, and u is prime to `B!`. ✓
* **§3.2, the digit-to-lattice map.**
  * Reversal gives `r(X/X′)=r(X/a)` with `a=X′⁻¹=−Y/p` (replayed in R3).
  * A digit `c_i≥T` gives `k=q_{i−1}`, `l=±ρ_{i−1}`, `ak≡l (X)` and `|l|≤X/(kT)`, with distinct k for `T≥2` (replayed in R4).
  * Negating l gives (3.3). ✓
* **§3.2, large K (`K≥U^{4/5}`).**
  * Estermann gives `S(m,n;X) ≤ τ(X)√(X·gcd(m,n,X))`.
  * `gcd(jl,h,X) ≤ gcd(l,X)·gcd(j,h,X)`; I checked this prime by prime.
  * Divisor-weighted coefficient sums give `X^{1/2+o(1)}|l|^{1/2}`.
  * The main terms total `2U/T`; the errors total `X^{1/2+o(1)}L^{3/2} ≤ U^{.82+o(1)}`.

  ✓
* **§3.2, small K.**
  * The box has area `8KUL = 8VX`, and `Λ_k` has determinant kX (c runs over all of ℤ in Λ).
  * Spanning case: triangulation gives `≤16V/k+2` points. The `+2` summed over k is `O(K) = o(V)` (m1).
  * Collinear case: the line passes through the origin, since 0 lies in the box. If it carries `>V/k` points, the
    primitive Λ-vector has `≥V/(3k) ≫ U^{.19}` positive multiples.
  * Lines are classified **once in Λ** by dyadic J; the box does not depend on k. Spanning-or-single-line gives
    `≪ V/J + J` points per class.
  * Separation of the primitive non-axis vector gives `J² ≤ 2KUL/q^{3/2} ≤ 2U²q^{−1/2}`.
  * Divisor multiplicity is applied only after the points are counted. The total is `U^{o(1)}(VU^{−.19}+U^{1−1/400}) = o(V)`.
  * The axis lines are excluded by `c>0` and `l≠0`.

  ✓ The exceptional lines are charged exactly once, as the note's review guide asks.
* **Markov step.** The count of digits `≥T` is `≪U log U/T` for `T ≤ R log U ≤ (log U)²`. Discarding Y with a digit
  `>R log U` loses `U/R`. The harmonic sum is `log(R log U) ≍ log₂U`. Markov then gives `r ≪ R log U log₂U` off
  `O(U/R)` values of Y. ✓
* **§3.3, the join.**
  * u and Y both come from the more frequent sign class among separated numbers in `(U/2,U]`, so
    `χ(XY)=χ(q)σ²=−1`. `q∤Y` holds because Y is itself separated.
  * Pairs with a common prime cost `U²/B`.
  * Left-block exceptions cost `O(U²/R)`, and `R ≫ log²B` makes this small.
  * Right block: ABH applies at the denominator Y. `u↦−p/(qu) (Y)` is injective on an interval of length `U/2<Y`.
  * Gluing needs `p/(XY) ≥ q^{109} > X`.
  * The result is `≫_B U² ≥ q^c` words of length `O(log q log₂q)`, which contradicts failure.

  ✓

## 6. Independent replay (my own script, not the lane's; exact integers)

The script was `/tmp/wl_replay.py`, run with `uv run --offline --no-project python -B` and a 2 GB ulimit. Its essentials
are reproducible from this description. All tests passed:

| test | what | coverage |
|---|---|---|
| R1 | glue: b integral, `K(word)=p`, `hj(p,A)=word`, `XA≡Y (p)`, `χ(A)=χ(XY)`, b uniquely largest | 600 random 60-bit primes, **300 with p≡1 and 300 with p≡3 (4)**, `X,Y<2^19` |
| R2 | `r(D/a) ≤ 1+Σ_{even}c_j(a/D) ≤ 1+Σc_j` at composite D (slack ≤1) | 20 000 random `D<10⁶` |
| R3 | `reverse(HJ(X/X′)) = HJ(X/X′⁻¹)` | 5 000 |
| R4 | digit→(k,l) map: `ak≡±ρ`, `c_i k ρ ≤ X`, distinct k for `c_i≥2` | 5 000, `X<10⁷` |
| R5 | `p≡1 (4)`, `a≡pb (z)` ⇒ `(ab/z)=(z/p)`, signed representatives included | 2 448 |
| R6 | short pairs `|cl|≤Q` modulo `M>2Q²` are collinear | 200 (weak; few points per case) |

These checks cover the algebra and signs only. The analytic statements are asymptotic upper bounds and cannot be refuted
numerically at accessible p, where λ(p) ≤ 3 anyway. I did not attempt numerical refutation of them.

## 7. Minor / optional items (no required fixes)

* **m1 (minor, wording).** §3.2 spanning case: write `≪ V/k + 1`. The `+1` summed over `k<2K≤2U^{.8}` is `o(V)`. The same
  applies to "`O(V/J²)`", which should read `O(V/J²+1)`; the `+J` term already absorbs this.
* **m2 (optional).** The §3 constants c, C and the q-threshold come from contradiction along sequences. All inputs are
  effective, so the result is effectivizable, but the note should say "constants absolute, not computed; effectivity not
  asserted". The same goes for η and δ in §2.1.
* **m3 (optional, label).** §2.2 also uses PNT and the smooth explicit formula. §3 uses quadratic (Jacobi) reciprocity and
  the §2 transfer, including ABH twice. These are standard, but the §0 label could list "PNT" for §2.2.
* **m4 (optional).** State explicitly in §2 that Z68_SIGN Lemma 1(ii) gives `XA≡+Y`. There is no `χ(−1)` factor, which is
  why §2 holds at `p≡3 (4)` too. A reader checking "all-prime range" otherwise has to re-derive it.
* **m5 (consistency at export).** If the record is promoted, the stale "6/π² is the λ bound" phrasings should point to the
  new bound with their scopes: FRONTIER l.611 ("Known-in-substance: λ(p) ≤ (6/π²)…") and HARDNESS_MAP l.336.
  ZAREMBA_TRANSFER §2's "not sharpened by passing to the minimum, by this method" remains true as scoped, but deserves a
  pointer.
* **m6 (scope wording for STATUS).** The proposed delta is accurate. It should keep "repository comparison; external
  priority unchecked" and "rel. Dirichlet GRH (Lean-checked, unrefereed)" for the 24/π² clause, and say that the q-bound
  is for p≡1 (4) only.

## 8. Not checked

* The primary sources for Burgess, Estermann, the linear sieve (Iwaniec/Jurkat–Richert, f(4)) and the GRH explicit formula:
  I used their standard statements. ABH was checked only through the repository's verbatim quotation.
* External literature priority, e.g. whether the two-block gluing with the √e constant, or `λ ≪ log n_p log₂ n_p`, is
  already known.
* WILD §§1, 4–8 and the lane scripts.
* No Lean formalisation.

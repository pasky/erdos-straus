# Hostile cross-lab review: z133 FUSE at `4b83e9792` (Opus 5.5)

Object: `git show 4b83e9792:notes/z133/FUSE.md` (163 lines). It is the only lane file in `git diff 64dabdfcc..4b83e9792`
under the note, scripts and data; there are **no FUSE scripts or data**. Inputs read at their pins: CUT §§0–4
(`64dabdfcc:notes/z132/CUT.md`), KIT §0, §1, §7 (`64dabdfcc:notes/z132/KIT.md`), BACKBANK §5 (`642ebe5f0`), TENSOR §9
(`f0cc18dc8`). All pins cited in FUSE §0 (`daa9aac62`, `642ebe5f0`, `f0cc18dc8`, `c8ed66df6`, `d1047aec6`, `64dabdfcc`)
resolve to commits.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deductions. The fixes are about wording and
clarity: one ambiguous dichotomy sentence and one implicit group decomposition. **Triage NULL agreed. STATUS delta none
agreed.** This is not a CLAIMED proof. ES is not asserted anywhere, and the scope is stated honestly.

## 1. Tied collision criterion and the full modulus 4b (checked by hand and replayed)

* `4gF=b²+4pg` with `F=p+4gt²`, `t=b/4g`. All tags `r|P` and all `q∈A` divide F, and they are distinct primes, so every
  m in (1) divides F. ✓
* `m≡−1 mod 8`: J tags `r≡3 mod 8` with `|E|` even give a product ≡1, and `q≡7` with `|S|` odd gives −1. ✓
* Case `m≡−1 mod 4b`, `k=F/m`: then `k≡−F≡−p−bt mod 4b`, so `k≡−p mod b`. Also `k≡−1−4gt² mod 8`, so `k≡3 mod 4`
  (the hard classes are all ≡1 mod 8). Size: `m≥q>Q`, so `k<p`. ✓
* Case `m≡−p mod 4b`, `k=m`: this needs `log m=O(Kl)=o(L)`, which holds since `K=L^{o(1)}`. ✓
* Lift: `x=(p+k)/4=gtV` and `k | F+k = 4gt(V+t)`. Since `(F,4gt)=1` (p is prime and `gt<p`), j is integral. The
  identity is `1/x+1/(pgtj)+1/(pgVj)=4/p`. Credit is `Gd=gt=b/4` and debt is 1, as stated. ✓
* **Replay** (`uv`, `ulimit -v 2e6`, scratch `mktemp -d`, about 60 s): random primes `p≡1 mod 8` in `[10⁴,10⁶]` with
  `t<40` and `g∈{1,2}`. All 3,636 divisor hits `m≡−1` or `−p mod 4b` gave integral ES triples, checked exactly with
  `Fraction`.
* **Strength of 4b.** The same replay confirms that `m≡−1 mod b` alone already pays: 6,452 instances, all valid. The
  reason is that `m≡−1 mod 8` is automatic and already forces `k≡3 mod 4`. The same holds for `−p mod b`. Testing on
  `M=4b` is therefore a strictly stronger sub-test, which the note itself says ("stronger than needed"). It loses at most
  a factor 4 in |Γ| relative to `lcm(b,8)`. This is harmless, because the logic runs only in the direction "hit mod 4b ⇒
  payment" and "ES failure ⇒ miss mod 4b". It does not match MICRO §5's mod-b criterion exactly, so the note should not
  be read as a test of that criterion (fix F3).

## 2. Tags and selection (§2)

* g is chosen so that at least half of the class `3 mod 8` is split: `(2/r)=−1` swaps the two choices. ✓
* Gram step: a second class with mean modulus `>.73` would need `2(.73c)²>c(1−c)`. This holds iff `c>.484`, so `c≥1/2`
  suffices. Replayed numerically. ✓
* The conjugate comparison forces `ψ²` to factor through 8. ✓
* Mod-8 twists change `χ(r)` by one common real sign on `r≡3 mod 8`, so `|Re mean|` agrees across representatives. ✓
* Hoeffding per character: `2exp(−.0288J)`, against at most `exp(.012J)` primitive characters of conductor
  `≤exp(.006J)`. ✓
* GRH at length `a³⁰` with log-conductor `O(J)`: the error `a^{15}J²` is far below `a³⁰`. ✓
* **Why ψ is genuinely needed.** C is cut out by the Legendre symbol `(·/p)` on primes `≤2a³⁰`, a length tiny compared
  with p. GRH gives no decorrelation of `(·/p)` from small-conductor characters at that length. A small-conductor
  quadratic ψ could therefore mimic `(·/p)` on C. The exceptional-class mechanism is correct and necessary, but the
  note does not explain why it can arise (optional fix F5).
* Launch with (4). I checked the independence logic only, not the CUT internals:
  * every odd local component of ψ is a nontrivial quadratic;
  * at λ with `t₀≢−1 mod λ` no other launch condition involves q mod λ;
  * splitting is a character mod `4pg` with `λ∤4pg`;
  * so `ψ(−q)=1` halves the main term;
  * discrepancy deletion is o(1) of all split q and is subtracted afterwards. ✓
  * Minor point: if λ divides P, then ψ cannot occur on Γ because `(M,P)=1`, and (4) is idle (F6).
* (5), the last estimate. I re-derived the normalisation:
  * pairs with `d|z` number at most `#split q·2^{J+1}(1/(32Rd)+E disc)`;
  * dividing by `ΣI_b≫2^J X/(RPl)` gives `≪1/d+R·exp(−.01J)`;
  * the Erdős–Turán cutoff `exp(2·10⁷ a log a)=exp(−.02J)⁻¹` and the cosine mean `2^{−J/2+o(J)}` give mean discrepancy
    `≪exp(−.01J)`;
  * `log R≤.00045J`: replay gives `log R/J≈.000405` at `a=10³…10¹²`. ✓

## 3. Character counting (§3)

* The z₀ deletion via (5) and Mertens is correct, including powers in `(W,W²]` (the √W split gives o(1)) and Markov
  with `log W=o(J)`. ✓
* Squarefree v and the `P⁸`-smooth deletion (Rankin with `σ=1−1/log y`) fit `M₀K^{−5}`, asymptotically only. ✓
* (6), Euler product: the y≤W factors and the `y>W` baseline give `O(w)` in the log (the product is `≈l=e^w`).
  Brun–Titchmarsh on dyads with `d≤W^{.01}`, then the divisor sum `w^{o(1)}`. ✓
* The Y-singling and the `K^σ` cost are correct; `e≤2X/(RP⁸)` keeps the class count `O(M₀/e)`. ✓
* **`.0001Jσ∼5000 log K` is asymptotic only.** The replay gives a ratio of about 2,047, 2,559 and 3,178 at
  `a=10³, 10⁶, 10¹²`. Only a ratio above `~6` is needed, so this is harmless and cosmetic (F4).
* (7), counting characters of Γ of order ≤K. This is correct, but it relies on an unstated decomposition
  `Γ=Γ_α×(ℤ/v)^×`: v is odd and coprime to 8, so the whole v unit group lies in Γ. Without it a reader would bound
  characters of Γ by characters of `(ℤ/M)^×` of order dividing **2s** (the index-4 quotient has exponent 2), which
  needs `C_{2s}` with `2s≤2K`. Either way the bound survives. State the decomposition before (7) (F2).

## 4. Twisted tag test (8)

* This is an adaptation of BACKBANK §5.2, and I compared it line by line.
* Kummer: B has valuation `±1` at an `r∤s`, unramified in `ℚ(ζ_s)`, so the symbol has exact order s. ✓
* Degree-one primes enumerate the order-s local characters. ✓
* The complex-conjugation argument excludes cancellation against `ψ∘Norm` for `s>2`. ✓
* For `s=2` with classes: split y into its classes mod 4, apply reciprocity, and use the sign flip of one root
  (`r≡3 mod 4`), so the main terms cancel over the whole root list. ✓
* For the constant term, FUSE counts all integers in the classes times `K²` characters. This avoids BACKBANK's
  `φ((A,a))` issue legitimately, as an upper bound. ✓
* Very large active prime: per residual character the bound is `2^J(2^{−J+o(J)}K²U/P+√U K⁷l^C)`. Summed over
  `e≤2X/(RU)`, the first term gives `M₀2^{−J+o(J)}K²` and the second gives `M₀K⁷l^C P/√U≤M₀P^{−3+o(1)}`. ✓
* Smaller active primes:
  * there are `m≤1+5·10⁴ log a/log log a` primes, which is `O(log a)`, ✓;
  * dropped tags number `o(J)`, ✓;
  * factorisation over `y_i` after enlargement, ✓;
  * `K⁷l^C≤U_i^{.08}` gives `H^{−.42}`, and with `H≥exp(.0049J)` this is at most `exp(−.002J)`, ✓;
  * total cost `exp(.0007J+o(J))`. ✓
* `Y` carries the class condition and `eD≤2X/(RP⁸)`. ✓

## 5. From a miss to collisions (§5)

* Subset Fourier identities: the even average `∏(1+x)/2+∏(1−x)/2`, the odd average with "−", the bound
  `|·|²≤2(F₊+F₋)`, and the bound on the odd coefficient by `Σ_η exp(−Σ(1−ηRe)/4)`. **Replayed** on 200 random unit
  vectors with `n≤9` by exhaustive subsets. ✓
* Markov and Cauchy on (7)/(8): `sqrt(e^{.0007J}·e^{−.001J})=o(1)`. ✓
* Low-conductor part: `F_±≤e^{−.015J}` from `|Re mean|≤.97`. ✓
* ψ: real case nonnegative, imaginary case at most `2·2^{−J/2}`. Also `ψ(−q)=1` by (4). ✓
* Restriction to Γ makes the extension irrelevant for ψ. ✓
* First bullet: Fourier inversion on `Γ/H` with S fixed. ✓
* (2): `exp(−Σ/4)≥1/(20X)` gives `Σ≤4l+O(1)≤5l`. ✓
* (3): telescoping `|∏x^j−η^{jh}|≤jΣ|x−η|`, Cauchy with `|x−η|²=2(1−ηRe x)`, and `j≤√N/(10h√l)` give a deviation of
  at most `0.32`. ✓
* The `χ^j` are distinct and nontrivial since `j<N≤K<ord χ`. ✓
* Parseval, with the diagonal at most `1/(XN²)` via `(N/h)^h` and `h≤l²`. ✓
* `h=(1+o(1))l/log N` and `l^{1.5}=N^{o(1)}` (since `log N≥w^{1.2}`). ✓
* A toy Parseval identity in `ℤ/997` was replayed. This was only a sanity check of the identity, not of the lower bound.
* The §6 remark is correct: two distinct q in B force `b²≡−4pg mod q₁q₂≫2X`, which allows at most 4 values of b. ✓

## 6. Scope, labels and falsifiers

* The Label lists the right inputs. Hughes enters only the optional diffuse branch, which is correctly isolated. Rankin
  and Erdős–Turán (via CUT) are implicit; this is acceptable.
* Scope vs KIT/TENSOR:
  * KIT §7 and TENSOR §9 test an **earlier receiver B′** or vary the modulus after the bank is fixed;
  * FUSE tests the bank's own `4b` with one common P, which is the honest "diagonal" distinction;
  * "No transfer from independent earlier receivers" is accurate.
* F1: at an odd square n, `(−gn/q)=−1` for every `q≡7 mod 8` and both g, so there are no q and the construction is empty.
  ✓ F2–F4 are stated as non-assertions. ✓
* **Substantive caveat, already in the note:**
  * the tier `n≤I_b≤K` is heuristically very rare (CUT's Poisson assessment);
  * nothing bounds the tail `I_b>K`;
  * the h-subset count `≈XN²` barely exceeds `|Γ|≈X`;
  * so the N^.49 slack is meaningful only heuristically;
  * no structural reason for automatic concentration was found, but none was tested at scale.
* The result is a one-sided sufficient condition on a possibly empty tier. NULL is the right class.

## 7. Required fixes

* **F1 (Theorem, last paragraph, "Under failure of ES…").** "all but o(1) of μ is at `I_b>K` or the tier with (2)–(3)"
  reads as a disjunction of two "all but o(1)" statements. Rewrite it as: "all but o(1) of μ lies in the **union** of
  `{I_b>K}` and the good tier with (2)–(3) for every A".
* **F2 (§3, before (7)).** State `Γ=Γ_α×(ℤ/v)^×` with `Γ_α=ker[(ℤ/4Rz₀)^×→(ℤ/8)^×]`. The count of characters of order
  dividing s is then `|Γ_α|·C_s(v)`. The last sentence of §4's preamble uses this, but §3 needs it first.
* **F3 (§1, after (1)).** Say explicitly that `m≡−1` (resp. `−p`) mod **b** already pays, because `k≡3 mod 4` follows
  from `m≡−1 mod 8`. The tested modulus 4b is a sub-test of MICRO §5's mod-b criterion, not that criterion.

Optional:
* **F4.** Change "`∼5000 log K`" to "`≥1000 log K` for large p", since the ratio is about 2,000–3,200 at
  `a≤10¹²`.
* **F5.** Add one sentence in §2 saying why an exceptional ψ can exist: C is cut out by `(·/p)` at length `≪p`.
* **F6.** Note in §2 Launch that (4) is idle when an odd prime of f divides P.

## 8. Coverage and what was not checked

Checked:
* all of §§0–6 line by line at parameter level, by hand;
* the payment identity, by exact replay (3,636 instances mod 4b and 6,452 mod b);
* the subset Fourier identities and inequalities, by exhaustive replay;
* the Gram, Hoeffding, σ, `log R` and m arithmetic, numerically;
* the Parseval identity, on a toy;
* the BACKBANK §5.2 and CUT §2 interfaces, at text level.

Not checked:
* the CUT §2 discrepancy and cosine internals at the modified multiplier `Rd`, and the launch positive-proportion
  constants, beyond the independence logic;
* the source, numbering and degree dependence of the KIT §7.2 explicit-formula input;
* the GRH/ERH inputs and external Lean reports;
* the Hughes-dependent diffuse branch;
* the effective onset (the note is numerically vacuous);
* priority;
* any large-scale test of whether collisions are structurally forced.

Replay script: kept outside the repository in scratch `/tmp/tmp.NGQ3C0zyEF/chk.py`.

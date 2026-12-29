# REVIEW_COLLIDE_OPUSB — hostile cross-lab review of z131 COLLIDE at `3bea408ac`

Reviewer: Claude Opus (Pi side agent z131-rcollideb). Author: Astra (GPT). This is an internal review, not a referee report. I
read no other COLLIDE review.
Object: `git show 3bea408ac:notes/z131/COLLIDE.md`, 89 lines and the only file in that commit. Within `a0563abc2..3bea408ac`
the note has no scripts or data of its own; the other files in that diff belong to other lanes.
Inputs read at their pins:
* WIDE §§1–3,7 at `643c46606`, plus the head of the `a772426e7` diff;
* COSINE §§1–5 at `daab2c924`;
* HARMONIC §§1–6 at `e42962d7c`;
* CORREL §§1–6 at `48288297a`;
* Hughes `h.txt`, ll. 1783–1800, 2130–2160 and 2449–2475 (Lemma 35). The PDF SHA-256 `a30be129…5bda` matches the pin.

**Verdict: ACCEPT-WITH-FIXES.** I found no gap that breaks the chain:
sign lemma (1) → COSINE §3 supply → HARMONIC §6 discard → HARMONIC §3 thinning → distinct `(c,g)` with a private prime
`q>√X L^100`.

There is one genuine slip, in §1.3: for test exponents `t>τ`, the test used is not a majorant of T. It is repairable in one
line, and the margin stays positive (`5·10⁻⁸`, replayed). The other fixes concern labels and form. **No CLAIMED proof of ES. No
major flaw.** No alert was sent.

**Triage:** NULL (partial descent), as proposed. **STATUS delta:** none. Agreed.

## 1. What the note claims, in one paragraph

At the COSINE §§2–3 profile, the CORREL/WIDE sign step can be strengthened. Outside `o(XL^{−β})` b, at least
`2J L^{−D−.00005}` multipliers s in the dyad have all of the following: the negative bit; `ω_M(n_s)=⌊ρw⌋`; and a prime
`q>Q=√X L^100` dividing `n_s` (necessarily unique and simple).

Feeding this into the existing COSINE/HARMONIC supply, after a HARMONIC §6 discard that forces `g>exp(L^.515)`, gives
`≥X L^{κ−.0003}` distinct `(c,g)`. Each comes with a three-lift chain, and its label is `n=Pq` with `P≤8√X L^−99`. At a common
c, labels with different g have distinct q (HARMONIC §4).

The device is a **log-weighted** large-prime mark `W=H·Σ_{r>R} log r/log X`, with `R=X^{.5−3/w²}`. The weight is expanded in
opposite directions in the two moments:
* in the signed moment, one prime `k>R` is extracted and fed to WIDE §7;
* in the unsigned moment, it is bounded below by `H(.99−Σ_{exp(L^τ)<r≤R} log r/log X)`. That bound uses only primes `≤R`,
  which keeps the CRT modulus `(X^{.8/w²}R)²=X^{1−4.4/w²}<X`.

A three-range deletion then removes the thin gap `(R,Q]`.

## 2. The Hughes application (WIDE §7) — checked, holds

I checked each hypothesis of WIDE §7 at `643c46606` against the use in §1.1.

| WIDE §7 hypothesis | COLLIDE §1.1 use | status |
|---|---|---|
| `M,N′≥x^{1/(2w²)}`, with `x≍Xsu` | `m/u` contains a B-prime, since `H>0` forces `ω_B≥1`; so `M≥uX^{.65/w²}`. Also `N′=k>R=X^{.5−3/w²}`. Here `log x/(2w²)=(.5+o(1))log X/w²<.65 log X/w²` | ✓ |
| Hughes Lemma 35 (the only length-sensitive step; l. 2156 uses `min(d₀YM,N′)`) | `min(d₀YM,N′)≥X^{.65/w²}`. The `S⁴x^{−1/(200w²)}` budget is inherited from WIDE §7 | ✓ (not re-derived) |
| β on primes in an interval and one class mod `d≤U⁴`, equal to `λ(k)k^{−σ+iτ}` | Classes mod `4su≤4L^{2σ}≤U⁴`. `χ(k)=(p/k)=λ(k)χ₋₄(k)` because `p≡1 mod 8` in all six classes, and `χ₋₄` is constant on classes mod 4su. The Perron factor `k^{−1/log x+iτ}` is allowed. The log weight `log k/log X` is handled by partial summation over interval-restricted β, with total variation `O(1)` | ✓ (identity replayed) |
| `k>Z=exp(l^.95)` | `R` is far above Z | ✓ |
| `ξ(a)=∏ξ(r)` with `|ξ|≤1` | `ξ=χ` on band primes | ✓ |
| `1≤|ν|≤U`, with `ν=u−s` | `mk+(u−s)=s n_u` (replayed, 0/2000 failures) | ✓ |
| α, γ 1-bounded | `α=T·ω_B·χ(m/u)·class`, `γ=χ(h′/s)·(h′/s tests)·Σ_{r>R}`; each `≪w²`, so normalising costs `w⁴` | ✓ |

Details of the use:
* **Exactness of the factorisation.** The s-side tests T and `ω_B` involve only primes `≤X^{.8/w²}<R<k`, so they are tests of
  `m/u` alone, even when `k²|n_s`. On the u side, "no band prime in `h′/s`" together with "M-count `⌊ρw⌋−K`" reproduces T
  exactly. A second prime `>R` in `n_s` simply sits in `m/u` and is extracted in its own term of the weight sum.
* **Size of the off-diagonal.** The total losses are L-powers times `U^{−100}=L^{−100w^{1/4}}`: classes, dyads, Perron mass,
  `w⁴` and `x/X≤L^{2σ}`. So `≪XL^{−20}` in (2) holds with room.
* **Major-arc saving.** It comes from the large prime, where λ is twisted by characters mod `4su·q<p` and stays nonprincipal
  at p. At an odd square p, λ restricted to units is `χ₋₄`, the saving correctly disappears, and (2) does not claim
  otherwise.

**Not checked.** I did not check the internals of WIDE §2 or §7, or Hughes §§4–9 for growing K. I relied on them as pinned.
Four earlier WIDE §§7–9 reviews (F, G, H, I) accept §7. H explicitly checked §7 only at the parameter level, so §7 has
**not** been line-checked against Hughes by every reviewer. COLLIDE uses §7 at almost exactly its minimal length (`.65`
against `.5` in units of `log X/w²`). Any weakness in §7's shortened-length claim therefore propagates here at full strength.

## 3. Weights and the moment and variance bookkeeping — checked, holds

**Model means.**
* `a=E T=L^{−D_τ(ρ)+o(1)}`. The no-hit factor is `L^{−τ}`, the count factor is `(τw)^m/m!`, and K bands cost
  `exp(O(√w))=L^{o(1)}`.
* `h=E H∼a·log(.8/.65)`, with `log(.8/.65)=.2076`. This uses independence: B lies above `exp(L^τ)`, which needs
  `.0325L/w²>L^τ`. That holds eventually but only at an astronomical onset.
* `E H²≪a`, and `W≪w²` pointwise.

**Signed sum.** We have `E(Σ_sχW)²≪J a w⁴+J²L^{−20}`. Chebyshev at `.1Jh` gives an exceptional fraction
`≪w⁴/(Ja)+L^{−20}/a²`. Since `Ja=L^{κ+β+o(1)}` and `D≤.216` (at `ρ=.42`), this is `o(L^{−β})`.

In the note, "the diagonal is `O(X a w⁴)`" is per s; the total is `J X a w⁴`. Say so (fix F5).

**Unsigned lower bound.**
* *Pointwise inequality.* `W≥H(.99−Σ_mid)` holds off two exceptional events:
  * smooth part `>X^{.01}`. The divisor expansion with `a=L^{−τ}` and Markov give `exp(−5·10⁻⁴L^{10⁻⁷})`. That beats every
    L-power, again only at an astronomical onset;
  * a squared prime above `exp(L^τ)`.

  Off those events the inequality is exact, since `log n_s≥log X`.
* *Model mean.* `.99h−(.5+o(1))h−O(a/w²)=(.49+o(1))h`. The note says the B-overlap "changes the product mean by `O(1/w²)`".
  This should read `O(a/w²)`, i.e. relative `O(1/w²)` (fix F5).
* *CRT rounding.* `X^{−4.4/w²}·exp(O(w^{3/2}L^τ))` is negligible.
* *Chebyshev.* Var `≪Ja+J²L^{−10}` at `.09Jh` gives an exceptional fraction `o(L^{−β})`.
* *Sign split.* The two sums give `(.4−.1)/2=.15Jh` per sign. ✓

**Transfer to independent copies.** All primes used exceed `4su`, and the classes of the two shifts are disjoint at every
prime. The per-prime TV is `O(r^{−2})`, and Hölder handles the polynomial-in-w moments. CORREL §4's subset inversion at
`r=⌈w^{3/2}⌉` has truncation majorant `(3e/√w)^{w^{3/2}}`, which beats every L-power. ✓

**Gap deletion (§1.3).**
* *First range* `(R,√X e^{−L^{d₀}}]`.
  * The mass is `≈6/w²`.
  * The CRT modulus is `X e^{−2L^{d₀}}`, with `d₀>τ`, which beats `exp(O(w^{3/2}L^τ))`.
  * Discarding `ω_B>w` uses `H1_{ω_B>w}≤Tω_B²/w` (four B-primes, modulus `X^{3.2/w²}`).
  * The residual gap weight is `≤w·O(Ja/w^{3/2})=o(Jh)`. ✓
* *Mesh range.* Discussed in §4 below.
* *Last range* `(√X e^{−L^{.01}},Q]`. The mass is `≈40L^{−.99}`, so the bad b number `≤XJL^{−.99}`. This fits because
  `σ+β−.99≤.532+.278−.99=−.18`. ✓
* *Conversion to a count.* Weight at least `.14Jh` divided by the pointwise `O(w²)` gives `≫Ja/w²≥2JL^{−D−.00005}`
  eventually. ✓

## 4. The slip: §1.3, the mesh range for `t>τ`

**What the note does.** For prime ranges `(√X e^{−L^e},√X e^{−L^d}]` it replaces T by the weaker test
`ω_{[L²⁰,exp(L^t)]}(n_s)≤⌊ρw⌋`, with `t<d`. It then needs `1−e+I_t−D>0` with `I_t=D_t(ρ)`, and it minimises at
`z=d₀=(1+τ)/2>τ`, where it uses `I_{d₀}=D_{d₀}(ρ)`.

**Why that fails.** T fixes only the count on `M=[L²⁰,exp(L^τ)]`. For `t>τ` it places no limit on primes in
`(exp(L^τ),exp(L^t)]`, so `T≤test` **fails** and the bound does not dominate the quantity it must control.

**Repair.** For `d>τ`, test with `t=τ` (still `t<d`, as the CRT step needs), so `I=D`. The margin is then `1−e≥1−d₀>0`.

**Replay.** I computed `min_{ρ∈[.42,.77], z∈[.01,d₀]}`:
* with the cap: `1−d₀=5.0·10⁻⁸`;
* as written: `6.15·10⁻⁸`, which matches the note's `1−τ+ρlog(τ/d₀)`, but it is invalid for `z>τ`.

Both are positive. The conclusion survives, but the text must change (fix F1). The mesh must be finer than about `10⁻⁸`. That
is harmless because it is fixed, but it is worth one clause.

## 5. HARMONIC supply precision — checked, holds

**Discard of small corrections.** HARMONIC §6 with `Γ=[1,exp(L^.515)]` counts a **superset** of the COLLIDE pairs: it needs
no sign, rank or q condition, and compatibility of `−4pg` mod n implies its unit-square condition at the M-primes. Its bound
`≪XL^{κ−.003}` sits against the supply `XL^{κ−.0002}`. I replayed the saving: `2t−√(2t(t+u))−2A₀−.00057=.00348>.0034`.

**Supply count.** Multiplying the sign-lemma output by the retained b gives `XL^{−β}·(J/2)L^{−D−.00005}≥XL^{κ−.0002}` pairs.
**Subtractions from the supply:**
* the §6 discard;
* the `ω>2w` loss. Beyond the `⌊ρw⌋≤.77w` M-primes it needs `≥⌊w⌋` primes outside M, whose mass is `(10⁻⁷+o(1))w`. The tail
  `(e·10⁻⁷)^w=L^{−15.1}`, even charged L per integer, stays well inside `O(XL^{−2})`;
* the HARMONIC (5) loss `O(XL^{−20})`, which improves because now `g>exp(L^.515)≥H₀`.

**Result.** With `L^{o(1)}` pairs per `(c,g)`, at least `XL^{κ−.0003}` distinct `(c,g)` remain. ✓

**Factorisation.** `P=n/q<8XL^σ/(√X L^{100})≤8√X L^{−99}` because σ<1. Uniqueness of q holds because `q²>n`.

**Distinct q at a common c.** `gcd(n₁,n₂)|g₁−g₂≠0`, and `|g₁−g₂|<G_*<q`. ✓

**Inherited budgets.** `β≤A/(1−r)=.27733`, `D_τ(.42)=.2156`, `σ≤.5317<.534`.

## 6. Labels, scope and form: required fixes

* **F1 (§1.3, mesh paragraph).** Replace "for some fixed `t<d` close to d" by "with `t=min(τ,t′)`, `t′<d` close to d". The
  minimisation then has value `1−z>0` on `z∈(τ,d₀]`. Delete or correct "minimized at `z=d₀`, where it is
  `1−τ+ρlog(τ/d₀)`". State that the mesh is finer than `1−d₀`.
* **F2 (§0 Label).**
  * Say that COSINE §5 and HARMONIC §4 are used **only** for κ, the dyad supply and the gcd fact, not for their conditional
    third-drop statements.
  * Name COVER, DUAL and CHARGE §3 explicitly; they are reached through COSINE §3.
  * Name WIDE §7's shortened-length Lemma 35 step as the load-bearing Hughes adaptation, used here near its minimum
    (`.65` against `.5`).
  * Carry over CORREL pin `5b03c1cca`, which the earlier WIDE reviews also flagged.
  * Cite the WIDE §7 reviews (F–I).
* **F3 (§0 Result).** State the count `≥XL^{κ−.0003}` and the exceptional set `o(XL^{−β})` of the sign lemma.
* **F4 (§0 / onset).** "No effective onset" is correct. Add that several steps need `L^{10⁻⁷}≫w²`, which is astronomical:
  * `B⊂(exp(L^τ),R]`;
  * `R<√X e^{−L^{d₀}}`;
  * the Markov saving `exp(−5·10⁻⁴L^{10⁻⁷})`.
* **F5 (§1.1 and §1.2, wording).**
  * The diagonal is `O(X a w⁴)` **per s**.
  * The B-overlap changes the mean by `O(a/w²)`, not `O(1/w²)`.
  * In §1.3, give the residual first-range weight explicitly: `≤w·O(Ja/w^{3/2})=o(Jh)`.
* **F6 (notation collisions).**

  | symbol | meanings in the note |
  |---|---|
  | a | `E T`, and the band product in §1.1 |
  | H | the weight `H(n)`, and the debt H in §2 |
  | T | the test `T(n)`, and the type `T=1/p` |
  | t | the test exponent, and COSINE/HARMONIC's `t=.599` |
  | h | `E H` |
  | `h′` | the cofactor |
  | Q | the threshold, and HARMONIC's large part Q |
  | M | the prime range, and the Hughes length |

  Rename them.
* **F7 (F1 screen).** Add: at an odd square p, λ restricted to units is `χ₋₄`, constant on classes mod `4su`, so (2) and the
  sign lemma correctly fail there.
* **F8 (Review row).** Point to this file.

## 7. Falsifiers and heuristics

* **F1 (odd squares):** consistent, as above.
* **F2 (numerator eight):** no claim.
* **F3 (composites):** the proof uses primality only through nonprincipality.
* **F4 (restricted):** no claim.
* **Heuristic sanity.** By Dickman, about `log 2` of integers near `XL^σ` have a prime `>√n`. Asking for one above
  `√X L^{100}` should therefore cost only a constant factor at the profile, which matches the claimed `L^{o(1)}` loss.
* **Scope.** The Scope row is correct and honest: no different-g collision bound, no third drop, no ES. The heading
  "beyond the square-root CRT threshold" describes the size of q; it is not a CRT saving at a common c, which the note itself
  disclaims.

## 8. Coverage and replays

**Checked line by line by hand:**
* COLLIDE §0, §1 (sign lemma, §§1.1–1.3) and §2;
* WIDE §1, §3 and §7 statements;
* COSINE §§2–3 and §5 (sufficiency), for the supply constants;
* HARMONIC §§3, 4 and 6, for the discard, thinning and gcd;
* CORREL §§3–5, for the inversion and transfer devices;
* Hughes Lemma 35 and its l. 2156 application, for the length dependence.

**Not checked:**
* WIDE §2/§7 internals and Hughes §§4–9 uniformity;
* the COSINE (2)–(6) CRT counts and the (3)–(5) numerics, beyond `A/(1−r)`;
* the HARMONIC §2 three-residue proof;
* COVER, DUAL, DENSE and CHARGE.

**Replays** (scratch `mktemp -d` at `/tmp/tmp.pcOaZVLWFc`, uv + sympy, `ulimit -v 2e6`, one process, under 5 s):

| replay | result |
|---|---|
| bilinear identity `u n_s+(u−s)=s n_u` | 0 failures in 2000 random cases |
| `(k/p)=(−p/k)(−1/k)` | 0 failures, 300 primes `p≡1 mod 8` × 20 k |
| `A/(1−r)` | `.27733` |
| `D_τ(.42)`, `D_τ(.77)` | `.2156`, `.0287` |
| σ max; `σ+β` | `.5317`; `.8097` |
| `log(.8/.65)` | `.2076` |
| modulus exponent | `1−4.4/w²` |
| mesh margin, capped / as written | `5.0·10⁻⁸` / `6.15·10⁻⁸` |
| `ω>2w` tail exponent | `−15.1` |
| HARMONIC §6 saving | `.00348` |

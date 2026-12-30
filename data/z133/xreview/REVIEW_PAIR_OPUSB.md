# REVIEW_PAIR_OPUSB — independent hostile cross-lab review of z133 PAIR §§4–5 at `a54e7cd00`

Reviewer: Claude Opus (Pi side agent z133-rpairb), reviewing Astra-authored work. Target: `notes/z133/PAIR.md` at
`a54e7cd00`, i.e. the diff `6f78c5f8f..a54e7cd00` (that commit touches only the note: no scripts or data were added).
Scope as requested: §0 changes, the new §4 paragraph (ratio dichotomy), and §5 (arbitrary cofactor digits on HUB
arrivals, counts, power-threshold affine separation). §§1–3 were **not** reviewed.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, no major flaw. Triage NULL agreed; STATUS delta none agreed.
All required fixes concern wording and scope. None changes a proved statement.

## 1. Coverage

* **Line by line:** the new §4 paragraph; all of §5 (statement (5), digit arithmetic (6), supply/loss bookkeeping,
  rank/e-count, spacing with (6), thinning, pair consequence, affine separation); §0 Result/Label/Scope lines.
* **Interfaces checked against the sources at `a54e7cd00`:** HUB §1 (progression class, `BZ≤L^.472`, deletion
  allowance) and §5 (Boolean test, deletions, rank bound, e-count, COVER/HARMONIC use); CORREL §1 (arbitrary
  polylog multiplier set S, exceptional fraction `O(|U|/(Mμ))`); COVER §§1–2 (switch formula (2), hypotheses
  `C>2ρℓ+γ+2`, `γ<ρℓ`, CRT cost `X/(gF)`); HARMONIC §§2–3 (triple bound (3), its dependence on the c-interval,
  (4) and (5)); TAIL §7 (sparse-pairs lemma hypotheses (11)–(12), `H=X^{10^−11}`, `β=10^−9`).
* **Not checked:** the upstream proofs themselves (HUB §§1–5, CORREL/Hughes internals, COSINE's rank bound, COVER §1's
  growth proof, HARMONIC, TAIL §7.1–7.3, CHARGE §3, GRH inputs) — only their statements and hypotheses at the
  interfaces; §§1–3 of PAIR; priority; any asymptotic-scale or effective test (the result is ineffective and
  numerically vacuous at any testable p).
* **Replays** (scratch `mktemp -d`, uv, `ulimit -v 2000000`, one process, 5 s):
  * constants: `D_τ(ρ)=.1367125`, `D(ρ)=.1367126`, `D_τ(.53)=.133514`, `ρℓ=.363902`, `min_z(D_τ(z)+zℓ)=τ/2`;
    supply exponent `−.131+.352−.137=.084`; spacing exponent `.353+.008−.363=−.002`; CORREL exception exponent
    `.352−D_τ(ρ)−(1−τ)=.215287`; rank-loss exponent `−τ/2−D_τ(ρ)+ρℓ+(1−τ)+.137=−.13581`; colour count exponent
    `.16+.001−.04=.121`. All as stated.
  * ratio dichotomy, brute force: 40 primes `p≡1 mod 4` below 2·10⁵, all `B<400`, all factorizations `B=ed`
    (not only squarefree e), `c<120`, `n|p+dc²`; 115,180 same-c pairs. Always `m|d₁−d₂` and `m|e₁−e₂`; zero
    violations of `m≤t₁t₂` when both differ. Small-height pairs (`t₁t₂<m`): 2,469 with `d₁=d₂`, 2,464 with
    `e₁=e₂`, 0 with both differing.
  * digit lift (6), toy: 237 random cases (`p∈(10⁵,10⁶)`, `R∈{3,…,45}`, `rad A|R`, `A≤30`, `b≡1 mod R`,
    `4s≡1 mod R`, random `e|b`, random `a`). Every root mod n lifts to exactly one root mod nA; at every lifted
    `c≠0`: `V≡a mod A`, `(V,c)=1`, `k=V+dc²≡3 mod 4`, `4x=p+k` with `x=BV`, `nk=p+4ed²c²`, and with `G=e,u=dc`,
    `(u,x/G)=d`, debt c. (A first run had a bug in my toy, `A` with primes outside R; after the fix all 237 passed.)

## 2. §4 new paragraph: ratio dichotomy — correct

Setting: at common c, `n_iV_i=p+d_ic²`, `4e_id_i=n_i+1`, `m=(n₁,n₂)`, `n_i=mt_i`.

* `m|d₁−d₂`: subtract, `(m,c)=1` since a common prime would divide p and `n_i<p`. ✓ `m|e₁−e₂`: from
  `4e₁d₁≡1≡4e₂d₂` and `d₁≡d₂` a unit mod m. ✓ The cross congruence `4e_id_j≡1 mod m` holds for all i,j. ✓
* If both differences are nonzero: `max d,max e≥m+1`; `min d·min e` is one of the four products `e_id_j`, hence
  `4·min d·min e≡1 mod m` and `>1`, so `≥(m+1)/4`. Then `m³/4<B₁B₂=(n₁+1)(n₂+1)/16≤n₁n₂/4=m²t₁t₂/4`, using
  `(n₁+1)(n₂+1)≤4n₁n₂`. So `m<t₁t₂`. ✓ (The inequality is even strict.)
* Consistency with (4): `t₁=1,t₂=r,m=n_t`, `d` equal, `e_{rt}≡e_t mod n_t` follows from (4). ✓
* The lemma uses only `(m,p)=1`, so F3 is irrelevant; it is elementary as labelled.

**Fix D1 (wording).** "a label ratio of sufficiently small height" should state the threshold: if `t₁t₂<m`
(equivalently `t₁²t₂<n₁`; e.g. `max t_i³<min n_i` suffices) then `d₁=d₂` or `e₁=e₂`, and both equal means the
same arrival. "each at least m" can be "each exceeds m".

## 3. §5: arbitrary cofactor digits on HUB arrivals

### 3.1 Statement (5) and the arithmetic — correct

* The two drops `(1,H)→(H,b)→(bs,c)` are strict: `c<2Y=2XL^{−.001}<X<b`. ✓
* The Type II lift `G=e, u=dc`: `nk=p+4ed²c²`, `k=V+dc²`, `x=BV`, gcd `d·(c,V)=d`, credit `ed=bs`, debt c. ✓
  CHARGE §3 sizes: `ed²c²≤B²c²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `k≥p^{.95−o(1)}`. ✓ (Hand-checked, toy-replayed.)
* `a=(K+p)/(4B) mod A` gives `k≡K`: `k=4BV−p`, and `4B=n+1` is a unit at every prime of A since those primes
  divide n. ✓ The "alternatives, not simultaneous" caveat is right.
* (6): at `r|A`, `r|R|n`, `r∤p` (`r≤L^.001`), `r∤d` (`4ed≡1 mod r`), `r∤c` (else `r|p`). So `f(c)=p+dc²−na` has a
  simple root mod r. Since `na≡0 mod r^{v_r(n)}`, each root mod n lifts uniquely mod `nA` by Hensel even when
  `v_r(A)>v_r(n)`. Conversely `nV≡na mod nA ⇔ V≡a mod A`. ✓

### 3.2 Supply and losses — correct; the whole-interval trick is the key point

* HUB §1 with `B=R`, `v=1`, `Z=L^.47`: `RZ≤L^.471≤L^.472`; survivors `≥X/(RL^.13)≥XL^{−.131}` after deleting any
  set of μ-mass `O(L^{−.13})`, i.e. `O(XL^{−.13}/R)` points. Any deletion of `O(XL^{−.133})` points is admissible
  because `R≤L^.001<L^.003`. ✓
* `b≡1 mod R`, `4s≡1 mod R` ⇒ `R|n`. `J_s≈L^σ/(2R)≥L^{.352}/2`. ✓
* **Every deletion is an absolute count of b on the whole interval, of an event defined pointwise in (b,s).** It
  is therefore an upper bound for the bad progression b with no conditioning on `b≡1 mod R`, and the forced R
  primes do not need separate treatment. I stress-tested this at the most suspicious place, the total-ω deletion:
  progression labels always contain the primes of R, but `ω(R)≤(1+o(1))·.001w/log w=o(w)`, which fits the
  `.526w` margin. Consistency is automatic anyway, since an absolute bound cannot be beaten on a subset. Exceptions:
  CORREL `O(XL^{−.2152})` (S may be any polylog set fixed before b; ✓); rank `O(XL^{−.1358})`; square `L^{−18}`;
  ω `L^{−2}`; `ω_{M′}(b)≤.53w` `L^{−.1335}`; spacing `L^{−30}`. All are `o(XL^{−.131})`. ✓
* The rank/e-count is as in HUB: the image and the target lie in the valuation-parity hyperplane by
  `(q/n)=1` for `q|b` (`n≡−1 mod q`, `n≡3 mod 4`) and `(−p/n)=1` from the negative bit. `n≡3 mod 4` makes the
  hyperplane proper even when R has square factors. `2^{ω_{M′}(b)−ω(n)+1}≥2^{.004w}`. ✓
* Count: `XL^{−.131}·J_sL^{−.137}≫XL^{.084}` retained `(b,s)` (with `R²` absorbed: `.086−.002`). ✓

### 3.3 Spacing with (6) — correct

* In the CRT for modulus nA the switch at a list prime r (exponent one, `r≥L²⁰>A`) moves `c/(nA)` by
  `[2z_r·(n/r)^{−1}·A^{−1}]_r/r`. Multiplying COVER (2)'s uniform nonzero digit by the fixed unit `A^{−1}` is a
  bijection, so the independence and the failure probability are unchanged. COVER §2 as stated would not suffice
  because `(A,n)>1`, so re-running the proof is necessary, and the note does it. ✓
* The A-lift digits and a enter only through the translation, and covering of every arc is translation-invariant.
  Hence one deletion works uniformly in a, even when a depends on `(b,s,e,H)`. ✓
* `nAL^{−γ}≤8XL^{−.002}<Y=XL^{−.001}`, `(Y,2Y)⊂(0,nA)`. COVER §1 needs `C=20>2ρℓ+γ+2≈3.09` and `γ=.363<ρℓ=.3639`. ✓
  The `γ` margin is `.0009` and the σ+A margin `.002`, both fixed positive.

### 3.4 Thinning and counts — correct

* HARMONIC (3) uses only `Y/D+1≤2Y/D` with `D≤X^.3<Y`. A shorter c-interval (`θ=.001` instead of `.0002`) only
  helps. `n≤8XL`, `c²+4pe≤X²²`, and one unit class mod e because `n≡−1 mod e`. ✓ The sum over `e≥exp(w^{3/2})`
  of `XL^{12}e^{−4/3}` is negligible. ✓ The thinning bound is uniform in how c was chosen, so the a-dependent
  choice is harmless. ✓ Result `≥XL^{.083}` distinct `(c,e)`. ✓
* Pair consequence: pigeonhole over `≤Y` values of c gives `≥L^{.081}(1−o(1))`, and the literal bound uses the
  `.083` slack as stated. `RA|nV=p+dc²` ⇒ `RA|d_i−d_j`. ✓ Note that this is just `d_i≡−pc^{−2} mod RA`, so the
  "extra factor" is the prescribed digit restated, not new structure. The colouring statement is plain Cauchy:
  `N²/(YL^{.04})≥XL^{.121}`, with the diagonal a `L^{−.041}` fraction. ✓ It is generic and holds for any
  population of that size.

### 3.5 Affine separation ("power threshold") — correct

Hypotheses of TAIL §7 (11) check: `n∈[2XL^σ,8XL^σ]⊂[X/L,8XL]`, `z=c≤2X`, e squarefree,
`e≤exp(100wL^τ)=X^{o(1)}` since `wL^{1−10^{−7}}=o(L)`, `n|c²+4pe`. In (12) take `A=B=1,c₀=0`, `a=a₀`, `b=b₀`,
`|h|≤H=X^{10^{−11}}`, which is exactly TAIL's κ. The excluded `h=0, e=f, z=z′` case is precisely "same e". Loss
`O(X^{1−β/2})·2·L` b, with `β/2=5·10^{−10}`. This is power-small against `XL^{−.131}` and applied after the choice
of c, so it only removes. ✓ Survivors keep `≥XL^{.083}(1−o(1))` pairs. Combined with D1, every surviving same-c,
different-e label pair has reduced ratio height `>X^{10^{−11}}`. The dichotomy then still allows `d₁=d₂` with
large gcd; neither section claims otherwise.

## 4. Required fixes

* **F1 (§0 Result, line 5).** "prescribe **any** remaining digit of V at small primes of the complementary label"
  overstates the scope. Replace it with the actual scope: V mod A for any `A≤L^.008` with `rad A|R`, where the odd
  `R≤L^.001` is prescribed to divide every label. Primes off the label are not covered, since there the condition
  is a new quadratic condition on c. Also say that the "collisions" are pigeonhole consequences: `≥L^{.081}` e at
  one c, and `≫XL^{.121}` same-colour ordered pairs.
* **F2 (§4 new paragraph, last sentence).** Make the threshold explicit as in D1.
* **F3 (screen table, lines 19–24).** The rows address §§1–3 only. Add §5: at odd squares neither the HUB launch
  prime nor the CORREL negative bit `(n/p)=−1` exists, and the rank argument needs the bit. F2: the labels
  `4H−1`, `4bs−1` are used literally.
* **F4 (§5, rank deletion).** It cites "HUB §5 (COSINE §3 without F-list)", while HUB §5 cites "COSINE §5's
  unweighted form of its (6)". Align the citation.
* **F5 (§0 Review line).** It still says "none". Record this review and keep "cross-review owed" until the
  second one.
* **Optional.** State the whole-interval absolute-count principle of §3.2 once, explicitly. Note that
  `ω(R)=o(w)` covers the forced primes. Say that the `RA|d_i−d_j` factor is the prescribed digit restated.

## 5. Triage and labels

Labels as written are appropriate: §5 PROVED rel. the listed inputs, §4's paragraph elementary. Triage **NULL**,
STATUS delta **none**. This is a pointwise digit prescription on an existing two-drop population: no third move,
no payment, no ES consequence. It does not pass any FRONTIER screen in a way that changes the barrier map. No
priority claim is needed.

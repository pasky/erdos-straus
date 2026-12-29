# Hostile cross-lab review B: `notes/z131/COVER.md` at `d0f247406`

Reviewer: Claude Opus (Pi side agent z131-rcoverb). The author is Astra (GPT). The reviewed object is `git show
d0f247406:notes/z131/COVER.md`. `git diff a0563abc2..d0f247406` touches only this 70-line note: there are no scripts or
data. The cited dependency `notes/z129/CHARGE.md` is identical at `a0563abc2` and `d0f247406`.

## Verdict: **ACCEPT-WITH-FIXES** (form and scope only; no mathematical flaw found)

* §1 (random translations cover the circle with arbitrary polylog failure probability): **correct**.
* §2 (transfer to the roots of `c²≡−4pg mod n`): **correct**. This includes the adaptive choice of g and arbitrary
  unknown roots at the other primes.
* §3 (exact unrestricted lock via CHARGE §3): **correct**. I re-derived CHARGE §3 line by line here because §3 depends
  on it.
* Label PROVED (elementary, relative to CHARGE §3, which is itself elementary and was cross-reviewed) is appropriate.
* Triage NULL is agreed: this is a tool lemma for a pointwise partial transfer, with no ES or STATUS consequence.
* No CLAIMED proof, and no major flaw.

## 1. §1 checked line by line

**Near-period bound.**
* d is subadditive: `|(E+y+z)∖E| ≤ |(E+y+z)∖(E+z)| + |(E+z)∖E|`.
* d is symmetric, because translates have equal measure.
* The mean of d is `∫∫1_E(x−y)(1−1_E(x)) = u(1−u)`.
* If `S={d<ε}` has `|S|>1/k`, then `kS` is the whole circle. The prime-grid Cauchy–Davenport sketch is valid: grid
  points in the contracted subintervals number more than `(r−1)/k+1`, so `k|A|−k+1>r`, and the contraction margins
  exceed the mesh. This gives `d<kε<δ(1−δ)≤u(1−u)` everywhere, which contradicts the value of the mean. ✓
* The sentence "cannot cover … by subadditivity" omits the mean comparison. It is implicit; spelling it out is optional.
* Piecewise linearity: `|E∩(E+y)|=Σ_{i,j}|I_i∩(I_j+y)|`, so there are `O(Q²)` pieces. The sublevel set is therefore a
  union of `O(1+Q²)` intervals, and grid frequency equals measure up to `O((1+Q²)/r)`. ✓ Primality of r is not needed
  for this step; it is needed only in the auxiliary sumset proof.

**Growth.**
* `E_i = I + {subset sums of U_1..U_i}`, so `Q≤2^i≤2^m`. `Q²/r ≤ L^{2ρlog2−C}→0`. ✓
* Phase 1 (`u<δ`): the overlap mean over the nonzero grid is `≤u(u+(Q+1)/(r−1))`. Markov at `ξu` gives the stated
  failure bound, which is `≤(δ+o(1))/ξ` uniformly over pasts. ✓
* Phase 2 (`δ≤u≤1−δ`): success means `d(U)≥ε`, and the failure probability is `≤1/k+o(1)`. ✓
* Order of constants: ξ is fixed first (it is forced by `γ<ρlog2`), then δ, k and ε, then L. ✓
* Counting: phases 1–2 need `≤γw/log(2−ξ)+O(1+1/ε)` successes, by monotonicity of measure. Among
  `m−⌊κw⌋ ≥ (ρ−κ)w−1` steps, missing the threshold forces `≥2κw−O(1) ≥ κw` failures. Sequential conditioning, with the
  uniform-in-past bound θ and "declared success" after the threshold, gives `≤C(m,·)θ^{κw} ≤ 2^mθ^{⌊κw⌋}`. ✓
* Phase 3: the final set contains `E*+U'_j` for each later shift. For a fixed test point the miss probability per shift
  is `≤δ+O(Q/r)≤2δ`, and the shifts are independent. A union over `O(L^γ)` points with mesh `L^{−γ}/4` gives the
  open-arc conclusion. I checked the placement of the test point inside the arc. ✓
* The power `L^{ρlog2+κlogθ} + L^{γ+κlog(2δ)}` can be made `≤L^{−A}`. ✓

Sanity check against the obvious lower-bound events (many `U_i` simultaneously near a low-height rational): all such
events have probability `L^{−ω(1)}` or are absorbed by the `(ρ−γ/log2)w` slack. Nothing contradicts "every A". In
`C>2ρlog2+γ+2`, the `+γ+2` is unused but harmless.

## 2. §2 checked line by line, with the stress points requested

**CRT orientation formula (2).**
* With the idempotent `e_r=(n/r)·[(n/r)^{-1}]_r`, `jc/n ≡ Σ_q j c_q[(n/q^a)^{-1}]_{q^a}/q^a mod 1`.
* Flipping `z_r→−z_r` at `r‖n` subtracts exactly `U_r`.
* So the root set with off-F orientations fixed is `x₀ − {subset sums of U_r}`: up to translation **and reflection**.
  The note says only "up to translation". This is harmless, because covering is reflection-invariant, but it should be
  corrected.
* Replayed exactly on 422 cases (below).

**Distribution of U_r.**
* For `r∈M`, `r>L^{20}>4`; also `r|n` forces `r∤s`, so `4s` is a unit mod `r²`. The quotient `n/r mod r` is
  therefore an independent uniform nonzero residue per r. It is independent of `b≡0 mod g`, since `(g,F)=1`
  automatically because `g|b` and `F|n`.
* `2jz_r` is a unit mod r, so `U_r` is uniform on the nonzero fractions with denominator r.
* `z_r` depends only on `(p,g,r)`, never on b. ✓ The extension to `j≡D^{-1} mod n` is also fine: `j mod r = D^{-1} mod
  r` is fixed. ✓

**Adaptive g (the requested stress).** This is legitimate.
* The union is over g with `g|b`, so each g costs `X/g`. `Σ_g 1/g·Σ_F 1/F ≤ ∏_M(1+1/r)² ≪ L²` is absorbed by the
  arbitrary D.
* The `ω_M(b)≤C_A w` truncation is needed only so that #g, g and `gF²` are all `p^{o(1)}` (rounding and `gF²<X`). It
  is not needed for the 1/g sum.
* The Mertens tail check: `X(w+O(1))^u/u! = X·L^{C_A(1−log C_A)+o(1)}`. ✓
* All of this works at both endpoints of M (`exp(L^{1−η})`, `exp(L/w²)`). ✓

**Unknown or adversarial other roots.** These are also legitimate, and the proof gives more than the theorem states. The
union runs over **all** F (all m-sets of M-primes exactly dividing n), and coverage holds pointwise for each fixed
off-F orientation, including orientations at other M-primes and at higher prime powers. The proof therefore yields:
*for every such F and every prescribed orientation at all prime powers of n off F, the 2^m roots so obtained cover.* It
is worth stating this explicitly (optional fix O1).

**Exceptional count.**
* The bad classes number `≤L^{−D}·∏(r−1)`, with `X/(gF²)+O(1)` b-values each.
* The rounding total is `#pairs·F = p^{o(1)}`.
* The union over `s,j,D≤L^K` costs `L^{3K}`.

Total `X L^{2+3K−D}+p^{o(1)}`. ✓

**What is not claimed, and must not be read in.** The hypothesis "≥⌊ρw⌋ M-primes exactly divide n" is a hypothesis,
not part of the exceptional set.
* Its typical range is `ρ<1−η`, since `Σ_{r∈M}1/r=(1−η)w−log(20w)`; it is about `w` at the `exp(L/w²)` endpoint.
* Its failure rate for ρ in that range is only a **fixed** power `L^{−Q}` (Erdős–Kac/Sathe–Selberg type), not an
  arbitrary log saving.
* Hence the §0 phrase "for almost all auxiliary labels" holds with `O(XL^{−A})` exceptions **for the implication**,
  while the unconditional spacing holds only outside a fixed-power-saving set. The note never claims otherwise, but §0
  should say so (fix F1).

## 3. §3 checked line by line (replayed in toys)

**Identities.**
* `4bs≡1 (n)` gives `4gu² = 4(bs)²c²/g ≡ c²/(4g)`, so `p+4gu²≡p−p=0`. ✓
* `p≡1 (4)` and `n≡3 (4)` give `k≡3 (4)`.
* `0<k<p` holds since `4gu²≤4(bsc)²=p^{.2+o(1)}`. ✓
* `p+k=4bs(p+dc²)/n` uses `gd²=bs·d`, so `x=bsV` with `nV=p+dc²` integral, because `(n,4bs)=1`. ✓
* `(V,c)|p` and `1<c<b<p` give `(V,c)=1`. ✓
* `(u,x/g)=(dc,dV)=d`, so the credit is `gd=bs` and the debt is c. ✓

**CHARGE §3 (re-derived).** I took `t=n, R=gu², U=u, D=d, W=c`.
* `W>1` gives `U∤x/g`.
* `(x,k)|p` gives `(x,k)=1`.
* (3) holds in both types, and so does the nonvanishing in I.
* Case `v≥k/2`: `d'≤x/v≤2x/k`, so `4Gu'²≤16x²W²/k²`, which forces `Gu'²=R`, `G=gb²` and `bd'|D`.
* Case `d'≥k/(8RW²)`: `Gv²≤x²/d'²` forces `Gv²=Rh²`, then `U|x/g`, which is a contradiction.
* Every step checks. ✓
* Size inputs: `x/k≤n/4+1/4=p^{.05+o(1)}`, `R≤p^{.2+o(1)}`, `W<b≤p^{.05}`, `k≥p/n`. The left sides of (2) are
  `≤p^{.7+o(1)}` and `p^{.5+o(1)}`. ✓

**Interval fitting.** `nL^{−γ}<4bL^{α−γ}<b−1` for large L, since `α<γ`. ✓

**Prescribing `c≡v mod D`.**
* Write `c=v+Dy`. Then c is a root iff `y∈D^{-1}(R−v) mod n`, which is the image of R under `ρ↦jρ+v'` with
  `j=D^{-1}` and `v'=−D^{-1}v`.
* `c∈I` iff y lies in an interval of length `nL^{−γ}`. ✓
* The theorem's j-list in §2 does **not** contain these j as stated, because `D^{-1} mod n` is not `≤L^K`. §3 patches
  this afterwards (fix F2).
* The condition "within (1,b)" silently restricts to `D<b/(nL^{−γ})≈L^{γ}/(4s)`, not `D≤L^K` (fix F3).

## 4. Independent replay (toy; hand-checks prioritized)

Script (91 lines, pure Python): `uv run --offline --no-project python toy2.py` in `mktemp -d`, under `ulimit -v 2000000`
and `timeout 300`, one process, a few seconds of runtime. sha256 `2574b287…5875a`; not committed per instructions.
* **(A)** CRT flip formula (2) with random multipliers `j<50`: **422/422** exact. For random odd `n∈[10⁴,10⁶)` and unit
  squares a, the partner root differs only at r, and `[jc]/n−[jc']/n ≡ U_r/r mod 1`.
* **(B)** The §3 construction with random primes `p∈[10¹¹,10¹³]`, `p≡1 (24)`, `b<40`, `s≤3`, g a random squarefree
  divisor of b, and `c∈(1,b)` a root.
  * All identities hold: integrality, `k≡3 (4)`, `x=bsV`, `(V,c)=1`, `(u,x/g)=d`.
  * When CHARGE (2) held (80 cases from 104 primes), a brute force over **all** `G|x`, `d'|x/G`, `h≤c` and `T∈{1,p}`
    confirmed:
    * the minimum debt is exactly c;
    * every minimizer is Type II with `Gu'²=R`;
    * the exhibited `(G,u)=(g,dc)` is among the minimizers.
  * **80/80**.

Not replayed: §1 by simulation (not required), and anything in the asymptotic ranges (`L^{20}` primes, `ρw` medium
primes). Toys only test the finite identities and the lock.

## 5. Required fixes (by location)

* **F1 (§0 Result/Scope).** The sentence uses "label" for both b ("auxiliary labels") and n ("divide the label"). Rewrite
  it as: "for all but `O_{A,K}(XL^{−A})` of `b∈(X,2X)`, for every `s≤L^K` and every squarefree M-supported `g|b` with
  `−4pg` a unit square mod `n=4bs−1`: **if** `≥⌊ρw⌋` M-primes exactly divide n, the roots have no gap `≥nL^{−γ}`". Add
  to Scope: the hypothesis on n is typical only for `ρ<1−η` (≈1 at the `exp(L/w²)` endpoint), and with only a
  fixed-power exceptional saving. The `L^{−A}` savings concern the implication.
* **F2 (§2 Theorem).** State the multiplier set as `j≤L^K` together with `j≡D^{-1} mod n`, `D≤L^K` (more generally: any
  `L^{O(1)}`-size family of j whose residues mod each r are fixed). Do not retrofit this in §3. In the paragraph before
  (2), write "up to translation and reflection".
* **F3 (§3).**
  * State all hypotheses explicitly: b off the exceptional set, g squarefree M-supported dividing b, n with
    `≥⌊ρw⌋` exactly-dividing M-primes, and `−4pg` a unit square.
  * For the D-prescription, record the effective range `D≲L^{γ}/(4s)`; larger D are vacuous.
  * Drop or justify "for simplicity K≥1+α", which is not used.
  * Note that only "p prime, p≡1 (4)" is used, not the full Mordell classes.
* **F4 (name collision).** `notes/z92/COVER.md` already exists and is cited in FRONTIER §6 (z92 line). Any
  WAVES or FRONTIER pointer must use the path `notes/z131/COVER.md`, not the bare name. Alternatively, rename.
* **F5 (§0 screen F1).** "The favorable product bit itself fails at an odd unit square" is cryptic. Say concretely:
  primality of p enters only through `(x,k)=1` in CHARGE §3 and `(V,c)=1`. At an odd square N the sign condition
  reduces to `−g` being a square mod n, and nothing here asserts debt 1 or ES failure, so there is no prediction at
  squares.
* **F6 (§0 Label/Review).** Write "no GRH anywhere" (the note has only §§1–3). Update Review to cite this file.

**Optional.**
* O1: state the stronger "every F, every off-F orientation" form noted in §2 above.
* O2: in §1, spell out the mean comparison and drop the unused `+γ+2`.
* O3: priority was not audited. §1 and §2 are close in spirit to known density results for divisors (Erdős–Hall,
  Maier–Tenenbaum; log-divisors are subset sums of `log q` in the same way) and to Hooley-type equidistribution of
  quadratic roots. Make no novelty claim without a literature check.

## 6. Triage and STATUS

Agree with **NULL** and STATUS delta none. At most one WAVES line, citing `notes/z131/COVER.md` by path. Nothing in the
note implies ES, debt 1, or a minimum over levels. The note is explicit that the sign supply (the existence of a
compatible g) is not provided, and that is the open step.

## 7. Coverage

**Checked:**
* §0–§3 line by line.
* CHARGE §3 re-derived line by line (it is relied upon).
* Exponent bookkeeping for (2) and for C=19.
* The rounding and union-bound counts at both M endpoints.
* The adaptive-g and adversarial-orientation questions.
* Toys (A) 422 and (B) 80.

**Not checked:**
* Simulation of §1.
* Explicit constants (`C_A`, the dependence of θ on A).
* Effective onset.
* Priority or literature.
* Downstream uses of COVER in other z131 notes (none at this commit).

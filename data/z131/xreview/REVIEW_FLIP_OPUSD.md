# REVIEW_FLIP_OPUSD — hostile Opus review of z131 FLIP at `5adf09fca`

Reviewer: Opus (Claude), cross-lab, reviewing Astra-authored work. This is an independent hostile review. Its scope is
`notes/z131/FLIP.md` at `5adf09fca`, with the diff `c34429bf1..5adf09fca`. That diff consists of the F-only Δ variant
(`56f6ae5e3`) and the new §6 with the §0 additions (`5adf09fca`). I also read the inputs COVER §1 at `d0f247406` and
DENSE §§1–3 at `76f61b8d4`. I spot-checked §§1–5, which were introduced at `c34429bf1`.

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL** for STATUS (pointwise partial descent) is right, and **STATUS delta: none**
is right.

* This is **not** a CLAIMED proof or disproof of ES, nor of ES for large primes.
* I found no mathematical error in the new material:
  * the F-only uniform Δ variant;
  * §6's two rows, the CRT shift formula, the arc transfer and the union bound;
  * the "enough letters" deletion;
  * COVER §1 as applied.
* The required fixes are about wording and scope in §0. The worst of them:
  * "prescribe an exact final debt" overstates what is shown;
  * "10⁻⁶ log₂p" is ambiguous in §0;
  * §0 never says that the row-2 debt is the debt of an exhibited lift, not of the minimum at k.

## 1. Coverage (what I checked, and how)

**Hand-checked line by line:**
* §0 (both Result lines, Label, Scope, screens).
* §3.1 Uniform variant, all of it (§2 below).
* §6, all of it: the theorem, the table, "Enough letters", "Arc transfer" and the multiplicity paragraph (§3 below).
* COVER §1 in full: the near-period bound, the circle Cauchy–Davenport derivation, and the three phases of the growth
  proof.

**Spot-checked (older material from `c34429bf1`):**
* §1: the lift algebra (G=ga², d₀, gcd, credit and debt), positivity of c, and B≤L^.15.
* §4: the reciprocity flip `(r/k)=(−k/r)=(p/r)=χ(r)` for k≡3 mod 4 and p≡1 mod 4, and the f=min(d,k/d) reduction.
* §4.2: the half-sign split, the 3S no-hit exponent, the dyad charge S+η, and the identity `D₁=D₂+aℓ−1` that gives R in
  (9).
* §5: the geometric-mean exponent (10) and its constants.
* F1: at an odd square n, every column has `(r/k)=1`. Hence `(−Tg/k)=−(T/k)=−1`, so no admissible g exists and §6 is
  vacuous. The F1 screen line is consistent.

**Independent replay.** Scratch `mktemp -d` (`/tmp/tmp.Vyllo91Y0M`), uv, `ulimit -v 2000000`, `timeout 90`, one process
each.
* **Constants** (mpmath, 30 digits):

  |quantity|value|
  |---|---|
  |`2(1−2^−.3)+1−2^.3`|.14435 (>.1443 ✓)|
  |`2(1−2^−.6)+1−2^.3−.3`|.14935 (>.1493 ✓)|
  |`max_{t≥.6}[H(t)−.7D₁(t)]`, grid to 20.6|.965141 at t≈1.7911 (<.966 ✓)|
  |derivative of the same at 1.79 / 1.8|+.00071 / −.0060 ✓|
  |`D₁(.6)`|.0935046|
  |DENSE exponent at η=.005 / .001|−.09804 / −.09441 (≥−.10 ✓)|
  |`.6 log 2`|.415888|
  |COVER `C` needed, `2ρℓ+γ+2` at ρ=.6|3.248 (C=19 ✓)|

  I also checked §5's margin. After the losses `.002+.3(η+ε₀+.003)` at η=.001 it is `≈.1410>.13` ✓.
* **§6 exact-integer toy** (sympy):
  * Setup: random primes `p∈(10¹⁷,10¹⁸)` in the six Mordell classes, `X=round(p^.05)`, `b∈(X,2X)`, `V=⌈p/4b⌉`, `k=4bV−p`,
    `x=bV`. I required k to have at least two distinct prime factors. g is the first squarefree product of primes >3 of x
    with `−Tg` a square at every prime of k, for **both** T=1 and T=p.
  * At **301** such (p,b,T) instances I checked **2,408** lifts, with all roots enumerated by CRT. For both table rows I
    checked:
    * `k|T+4Gu²`;
    * `g₂|V`;
    * `Gd = b g₂(c,V/g₂)` and debt `c/(c,V/g₂)` (row 1);
    * `Gd=x` and debt exactly c (row 2);
    * that c determines g mod k (row 2).
  * Also `k≡3 mod 4`, `0<k<4b` and `(k,x)=1`. All passed.
  * **458** CRT switching checks at primes r‖k, with random `D∈{1,2,3,5,7,11}` coprime to k and random v. Flipping the
    root only at r changes `[D⁻¹(c−v)]_k/k` by exactly `−U_r` mod 1, with `U_r=[2D⁻¹z_r(k/r)⁻¹]_r/r` as in §6. 0
    failures.
  * The toy does not use M-primes, profiles, DENSE arrivals, rank or B>1. It tests the algebra only.
* **COVER §1 illustration:** 20 trials each at m=12, 16, 18 of uniform nonzero fractions with prime denominators
  ~10⁹. The maximal gap of the 2^m subset sums was 7–17 times 2^{−m}. This is consistent with near-entropy covering. It
  illustrates the claim and proves nothing.

**Not checked:**
* the GRH inputs, the "external Lean check" wording that the label inherits, and §2.1's van der Corput chain (exponent
  bookkeeping only skimmed);
* §2.2's Bonferroni rule and §3.2's crude moment beyond a read-through;
* §§4.1–4.2's GRH equidistribution claims;
* DENSE itself: I rely on `REVIEW_DENSE_OPUSB.md` (`10d970796`, ACCEPT-WITH-FIXES) and a re-read of its §1 Theorem;
* the downstream use by COUNT, and DENSE's later revision `c86bc08d7`;
* priority or literature.

## 2. F-only uniform Δ variant (`56f6ae5e3`): checked against its proof

The claim: for fixed α∈[.5,1], fixed ε and A₀, any fixed partition of [0,S] with widths `h_i≤ε/2`, and B≤L, we have
`W≤L^{Δ_F+ε}` off normalized mass `O(L^{−A₀})` of all b.

* **No preliminary deletions.** The R^q moment counts ordered q-tuples of profiled subsets of the *distinct* M-primes of
  F. For a set of distinct primes, the CRT upper bound `∏2/r` for `lcm|b²+4p` needs no squarefreeness ✓. Here
  (B,r)=1 since `r≥L²⁰>B` ✓.
* **Large ω.** `ω_M(F)>Cw` costs `≤(2w)^n/n!` at `n=⌊Cw⌋`, which is `L^{−C log(C/2e)+o(1)}` ✓.
  `∑e_i≤∑h_i t_i ℓ≤Cℓ` because binary entropy is ≤ log 2 ✓. Thus 200→200+C is generous ✓.
* **Matrix count.**
  * A block's columns lie in `span{1,(0,V_i)}`, of dimension `≤d_i+1`, so `d_i+1` coordinate rows determine the block ✓.
  * `R_i=binom(m_i,⌊αh_iw⌋)≤L^{h_iH_p(t_i)}` exactly, by `binom(m,k)≤m^m/(k^k(m−k)^{m−k})` ✓.
  * The number of space configurations is `O_{q,N}(1)` ✓.
* **Pivot saving with variable widths.** The exact charge is
  `∑_i(d_i−d_{i+1})∑_{j<i}h_j = ∑_j h_j d_{j+1}` (I re-derived this). It differs from `∑d_ih_i` by
  `∑h_j(d_j−d_{j+1})≤q·max h` ✓. With `∑d_i(e_i−h_i)≤qΔ_F` (summation by parts, d nonincreasing, `d₁≤q`), (6) follows
  with `q·max h_i` in place of qh ✓.
* **Markov.** `L^{202+C+q(Δ+h_max)−q(Δ+ε)}≤L^{202+C−qε/2}` ✓.
  * For the unrounded version, the rounding `⌊αh_iw⌋/(h_iw)→α` changes `H` by o(1), uniformly on the bounded profile
    range, by joint uniform continuity. `H` is increasing in t, so `t∈[α_p,α)` is dominated by `H(α)+o(1)` ✓.
  * Threshold 3ε/4 with `qε/4>300+C+A₀` ✓.
  * There are `(Cw)^N=L^{o(1)}` profiles ✓.

Verdict on this part: **correct**. Cosmetic remarks:
1. The restriction α∈[.5,1] (and η≤.01) is not used by the proof; any fixed α∈(0,1] works. Either say why the range is
   stated or drop it.
2. The heading names COUNT. FLIP is not the place to certify that use, and this review does not.

## 3. §6 near-entropy spacing (`5adf09fca`): checked

**Table algebra.**
* `(k,x)=(4x−p,x)=(p,x)=1` ✓.
* g is squarefree, so `g₂=g/(b,g)` is coprime to b and `g₂|V` ✓.
* Row 1:
  * `T+4g(b/g₁)²c²≡0` iff `c²≡−Tg₁²/(4gb²)` ✓;
  * `d=(b/g₁)(c,V/g₂)` ✓;
  * `Gu²≤p^{o(1)}b⁴≤p^{.2+o(1)}` for c<b ✓.
* Row 2:
  * `16x²≡p²` gives `c²≡−4Tg/p²` ✓;
  * `d=x/g` exactly, credit x and debt c ✓.
* Both root congruences are solvable iff `−Tg` is a unit square mod k ✓. All of this was replayed in exact integers
  (§1).

**Strict drop.** D=1 and the window `(bL^{−γ}, bL^{−γ}+kL^{−γ})⊂(0,b)` give debt `≤c<5bL^{−γ}` ✓, since `k<4b`. For
B=D, `k≡−p mod D` makes `(D,k)=1` automatic ✓.

**Enough letters.**
* Failure means `ω_M(k)<⌊ρw⌋` once the deleted squares are removed, i.e. `∑hj_i<ρ`.
* By Jensen and the monotonicity of D₁ on [0,1], this gives `∑hD₁(j_i)≥SD₁(ρ/S)` ✓. This needs `ρ/S<.6`, which holds
  for small η, as stated.
* The W-weighted bound `L^{−E₀+Δ_F+ζ}` with `Δ_F≤.7∑hD₁(t_i)` (§5, numerically confirmed) leaves `≥SD₁(ρ/S)−ζ`. That is
  a positive power below DENSE's `L^{−η−SD₁(.6)}` ✓.
* `k≥X^.9`: the small-k mass is `≤X^{.9+o(1)}`, negligible ✓.

**Arc transfer and union bound** (attacked specifically).
* Given b mod r² (b is a unit, since r|k forces r∤b), the map `V↦4bV−p` is a bijection mod r². So `k/r mod r` is
  uniform on nonzero residues under r‖k. This holds independently across r|Q, and independently of the conditions
  `g₁|b`, `g₂|V` by CRT, since the products are disjoint ✓.
* `z_r` depends only on (b mod r, g₁, g, T). It is a unit, since r∤gp and `r∤D` because `D≤L^K` and `(D,k)=1`. So the
  `U_r` are iid uniform nonzero ✓.
* COVER §1 applies with `r>L^{20}`. It requires `C>2ρℓ+γ+2≈3.25`; C=19 is used ✓.
* **Necessity.** Fix any orientation off Q. The Q-orientation family is a translate of the subset sums of the U_r. A
  global miss for (g,D,v) therefore forces COVER's local failure ✓. Because the union bound runs over all disjoint
  `(g₁,g₂,Q)` at weight `1/(g₁g₂Q)`, `∏(1+3/r)≤L^{3S+o(1)}`, the choice of g may depend on everything ✓.
* All moduli `g₁g₂Q²` are `exp(O(wL^S))=p^{o(1)}<p^{2σ}`, as §2.1 requires ✓.
* Lifting from the arc to the integer window: `c=v+Dt` with t in an interval of length `kL^{−γ}`, lifted periodically.
  This is correct ✓.
* W-weight: an exceptional count `≤(X/B)L^{−A}` has W-mass `≤(X/B)L^{(6−A)/2+o(1)}` by the second moment `L^{6+o(1)}`.
  This is negligible against `L^{−.10}` once A>7 (fine, since A is arbitrary) ✓.

**COVER §1** (input, `Review: none` in COVER itself). I found it correct at the level written:
* The near-period lemma: subadditivity of d, together with the k-fold sumset of `{d<ε}` covering the circle via iterated
  Cauchy–Davenport on a fine prime grid, contradicts mean `u(1−u)≥δ(1−δ)>kε` ✓.
* The grid error is `O(Q²/r)` with `Q≤2^m` ✓.
* In phase 1, `E[overlap]≤u(u+O(Q/r))` and Markov ✓.
* In phase 2, increments ≥ε occur except with probability `1/k+o(1)` ✓.
* The phase-1/2 failure count is `≥2κw−O(1)`, giving `2^mθ^{κw}` ✓.
* In phase 3, there are `O(L^γ)` grid points, each missed with probability `(2δ)^{κw}` ✓.
* The final arc reading uses mesh `L^{−γ}/4` ✓.

**Multiplicity paragraph.**
* Distinct prescriptions of `⌊10⁻⁶w⌋` columns give distinct g. Here `log g≤100wL^S=o(L)`, so `g<k` once `k≥X^.9`.
* In row 2, for a fixed T, c determines g mod k. Distinct g therefore give distinct c in the same window ✓.
* The count `2^{⌊10⁻⁶w⌋}=L^{≈7·10⁻⁷}` is tiny but correctly stated.

## 4. Critique (substance and framing)

1. **"Prescribe an exact final debt" overstates (§0 Result (§6), and "prescribed debts" in the last paragraph).**
   * What is shown: the exhibited row-2 lift has debt **exactly** c, with no gcd loss. Some such c lies in every window of
     length `DkL^{−γ}≥p^{.04}` in every class mod D.
   * No individual value is prescribed, and nothing is said below the window scale, in particular not at c=1.
   * "admissible interval" is undefined in §0.
2. **Exhibited lift, not minimum (§0 Result (§6)).**
   * The first Result line says the last lifts are not asserted to minimize. The §6 Result line omits this, and "exact
     final debt" invites the reading "exact minimum".
   * Row 2 has `Gu²` up to `≈p²c²`. CHARGE cannot lock it, and the body says "no lock at k". §0 must say it too.
3. **Content of row 2 (Assessment).**
   * Row-2 debt c at k is equivalent to `k|p²c²+4Tg`. So §6's row 2 is root spacing for the original ES-shaped
     congruence at a selected small level, with the whole denominator credited.
   * That is legitimate and makes the next debt known exactly. But the "much larger lift" is not a cost the framework
     ever charges. It only means that no lock or compact reading is available.
   * Say so in one line, so that a reader does not take "high price" as a resource constraint that was overcome.
4. **The threshold γ<.60 log 2 comes from DENSE's a=.60, not from the problem.**
   * "Enough letters" needs ρ<.60 only because the failure set must lose against DENSE's arrival weight
     `L^{−SD₁(.60)}`. Typical k have `ω_M(k)≈Sw`, so the natural spacing threshold is ρ log 2 with ρ→1.
   * The .60 is also hard-wired into §5's `H−.7D₁<.966`.
   * A remark would prevent the reader from treating .60 log 2 as intrinsic (compare the DENSE review B note C1 that W
     depends on a). Optional.
5. **§0 "10⁻⁶ log₂p" (first Result line, pre-existing from `c34429bf1`).** The body uses `10⁻⁶w`, `w=log log p`, and
   log₂ can be read as base 2. Then "`10⁻⁶ log₂p` columns" would be a false claim, since there are only ≤100w columns.
   Write `10⁻⁶ log log p`.
6. **Label (§0).** COVER at `d0f247406` has `Review: none`. The FLIP label should say the input is unreviewed apart from
   this review's check of §1. DENSE at `76f61b8d4` has one Opus review (B, ACCEPT-WITH-FIXES), and the label could cite
   it.
7. **Theorem strength (§6).** "X^{1−o(1)} distinct arrivals" discards the information that the surviving set still
   carries W-mass `≥(1−o(1))(X/B)L^{−η−SD₁(.6)}` at the good arrivals. Stating the weighted form costs one clause and is
   what a third step would use. Optional.
8. **Scope.** The Scope line does not mention §6. Add: "§6 lifts are exhibited and not minimized; the windows are
   `≥p^{.04}` and say nothing about debt 1; no lock at k".

## 5. Required fixes (by location)

1. **§0 Result (§6):** replace "prescribe an exact final debt in any admissible interval and progression" with: "an
   exhibited lift (credit x, not locked, not asserted minimal) has debt exactly c. Such c exist in every window of
   length `DkL^{−γ}` and every class mod D, `(D,k)=1`, `D≤L^K`, simultaneously for all admissible g, at `X^{1−o(1)}`
   arrivals". Also reword "prescribed debts" in §6's last paragraph accordingly.
2. **§0 first Result:** `10⁻⁶ log₂p` → `10⁻⁶ log log p`.
3. **§0 Label:** note that COVER §1 is unreviewed except for this check, and cite the DENSE review B.
4. **§0 Scope:** add the §6 limits (item 8 above).
5. **§6, after the table:** add one line on what the large price means (item 3).
6. **§6 "Arc transfer":** make "this suffices by the W second moment" explicit: take `A>7`.
7. **Review line:** cite this review after the fixes are applied.

Optional: item 4 (the .60 artefact) and item 7 (the weighted statement); in §3.1, the α-range remark.

None of the fixes changes a theorem, the triage or STATUS. Triage: **NULL**; STATUS delta none. The WAVES line could
read: "FLIP §6: small-level debt `≪b/L^γ`, γ<.6 log 2, and an exact-debt high-price row; F-only Δ variant; NULL;
Opus D ACCEPT-WITH-FIXES."

## 6. Replay scripts (as run)

Exactly as run: `num.py` (constants), `toy.py` (exact-integer table, gcd and CRT-switch checks; seed 131) and
`cover.py` (subset-sum gaps; seed 5), all in `/tmp/tmp.Vyllo91Y0M`. Each ran in well under 90 s and under 2 GB. Their
outputs are reproduced in §1. The core check of `toy.py`:

```python
# row 2
a2=(-4*T*g*pow(p*p,-1,k))%k
for c in roots_mod(a2,k,fk):
    G=g; u=(x//g)*c
    assert (T+4*G*u*u)%k==0
    d=math.gcd(u,x//G); assert G*d==x and u//d==c
# CRT switch at r||k: flipping c mod r only
delta=((Di*(c2-v))%k-(Di*(c-v))%k)%k
Ur=(2*pow(D,-1,r)*cr*pow((k//r)%r,-1,r))%r
assert (delta*r+Ur*k)%(k*r)==0
```

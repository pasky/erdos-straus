# REVIEW — z136 DIAGONAL (second hostile cross-lab review, Opus)

Target: `notes/z136/DIAGONAL.md` at `b94a66656` (lane diff `fe0055107..b94a66656` touches only that note; no scripts or data).
Reviewer: Claude Opus (independent of the Astra author). Internal hostile review only; not a referee report.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §§1–3, §3.1, §4.2 or §5. The fixes are about labels and
form: the interface label should name the MESHES modifications, a few deductions are worded too tersely, and the scope
should state the cost convention in §0. **Triage BARRIER-SCOPED confirmed** (one FRONTIER §6 line, merged with the
signed-refactor/sign-repair line). STATUS delta "none" confirmed. No CLAIMED proof of ES; nothing here bears on ES at a
prescribed prime (the note says so correctly).

## 1. What I checked, and how

### 1.1 §1 (reduction to (2)) — line by line, correct
* Valuation facts. "None" is impossible by clearing denominators. "All" is impossible because `4 = Σ p/Xᵢ` with every
  `|p/Xᵢ| ≤ 1`. If some `v_p(Xᵢ) ≥ 2`, the two terms with maximal valuation must cancel, so the third `X` is positive
  with `0<|4X−p|<1`. The same argument applied to the lifted solution gives `p∤K`. ✓
* `rᵢ ∈ {1,p}` and both values occur; all `dᵢ` are p-free. ✓
* `dᵢ′=dᵢ/(m,dᵢ)` with `μᵢ=m/(m,dᵢ)`: the standard fact `(m/g,d/g)=1` makes `μᵢrᵢ/dᵢ′` reduced. Lifting mod 4ℤ keeps
  the reduced denominator. ✓
* Pairwise coprime labels: suppose a prime `ℓ≠p` divides `b_i` and `b_j`. Then `v_ℓ(d_k′)=v_ℓ(L)` is the unique
  maximum, so the lift sum `Σ R/d′ = 4K` has negative ℓ-valuation unless `ℓ | R_k ∈ {1,p}`. That is a contradiction. ✓
  (The note's "a prime in two divides the third" is a compressed form of this.)
* `Σnᵢbᵢ=4MGB`, `ΣRᵢbᵢ=4KGB`, `nᵢ≡Rᵢ mod 4Gb_jb_k`, and `eᵢ≡1 (4)`, because p≡1 (4) and `4 | modulus`. Mixed signs
  give m≥3. ✓
* Converse. I checked that `Xᵢ=(M/eᵢ)(p/rᵢ)dᵢ′` reproduces `μᵢ=|eᵢ|`: this needs `(eᵢ,dᵢ′)=1`, which follows from the
  congruence because `Rᵢ` is a unit at `dᵢ′`. ✓
* ET bound. The same-output pair `u,v` and the singleton `w` give `w | u+v` and `4KGuv = p+l` (II1) or `pl+1` (I4). I
  checked this against the z78 §6 table rows II1 and I4 (`p≡−e mod 4ab` and `pe≡−1 mod 4ab`, `e | a+b`). ✓

### 1.2 §2 Proposition — case analysis complete, all bounds re-derived
I enumerated (rigid, switched, literal) = (R,S,L) with R+S+L = 3. The cases are R≥2; R=1 with S≥1; R=1 with L=2; S=3;
S=2 with L=1; S=1 with L=2 (§3); and L=3, which is excluded because it has no mixed signs. Coverage is complete.
* Rigid gives `4Gb_jb_k ≤ m+1`. This uses that `p` is coprime to the modulus when `rᵢ=p`. ✓
* A switched pair with different outputs gives `b_k | eᵢeⱼ−1`. The value is nonzero: `eᵢeⱼ=1` with both ≡1 (4) forces
  both to be 1, hence `p≡1 mod 4B`, which §1 excludes. ✓
* One rigid slot with exactly one switched slot and different outputs. The source coefficients agree, and the nonzero
  sum `eⱼbⱼ+e_kb_k` gives `bᵢ ≤ 2m(m+1)`. **Wording:** the note justifies `nᵢ ≠ 4MGb_jb_k` by "|eᵢ| divides m and rᵢ
  is odd". The working reason is parity: the left side `eᵢrᵢ` is odd and the right side is divisible by 4. Say so.
  (The same remark applies where the argument is reused in "one literal, two switched".)
* Two literals and one rigid slot: `h≡−1 mod 4xy`, `h | r₁x+r₂y` (using `h|M`), and equal coefficients are impossible
  since `x+y<h`. This gives II2 with `x⁻¹=4yd`. I matched it to the z78 row II2 with `a=y, c=x`. ✓
* One literal, two switched. Both patterns, `z≤m²+1`, `y | tx+z`, the x=1 case, and the non-exceptional
  `y≤z+2m` are ✓. Exceptional `l=−t`: `v=1`, then `4mGxz=p−1`, and the identity
  `Kl/m=(1+z/y)(j+(l+1)/(p−1))` is ✓ for both j. The left side is in `(1/m)ℤ` and strictly above j, so
  `z/y·(j+ε) ≥ 1/m−ε > 1/(2m)`. This gives `y<(2m+1)z` or `y<2m(l+ε)z`, which is ✓ and within `4mz` and `4mlz`. The
  final bound is `4yz ≤ 16m²(m²+1)² ≤ 64m⁶`. ✓ Here `p>10m²` is genuinely needed: it gives `ε<1/(2m)`.
* Constants. The largest constant over all non-(3) branches is `96m⁶` (from the −ph case), so `1000m⁶` holds with room
  to spare. ✓

### 1.3 §3 — re-derived
* From −h to p. `M>0`. `A | p+h`, `(A,R)=(A,h)=1`, and the I2 class (z78 row I2 with `a=x, c=y, f=h`; the coprimality
  `(4ac,f)=1` holds). I re-derived both identities `Ad=(hl−1)y` and `Rd=hKx−my` (✓). They give `y<hK/(4mG)`,
  `d<hK/(4mGy)`, `x≤my+hd`, and `A ≤ mK²/4+mK ≤ 2mK²`. Then `K≤2m(p+h)/A` gives `A³≤8m³(p+h)²`. ✓
* From −ph to 1, `M>0`: `j=h` is forced (both lie in `(0,x)` and are congruent mod 4x), and `h | 1` is a
  contradiction. ✓
* `M<0`: I checked `p=nA+t`, `Dt=4nGx²+1`, `A | ht+1`, `D≤(4mGx²+h)/(A−1)≤2mx/y` (needs `4Gx²≥1+2x`; ✓),
  `d≤m/G`, `D | nh²+4Gd²`, `D≤5m²`, `x≤2m²`. **Terse steps:** `y≤2mx` comes from `D≥1` in `D≤2mx/y`. The bound
  `z≤6m³` needs `Dy≤2mx`; the crude `D≤5m²` would only give `O(m⁵)`. Spell out both. ✓
* (4) converse. I checked by hand that `X=(mGyz, mpGxz, −(m/h)pGxy)` sums to `4/p` and lifts to
  `Y=(Gyz, pGxz, Gxy)` with `K=m+(p+h)/A`. Labels are pairwise coprime given `(x,y)=1` and `p∤y`. ✓

### 1.4 §3.1 — correct
* The `M<0` −ph case has `p≤48m⁷+1`, using `G≤m`. The rigid II2 case has period `h<f`. Every other short-period case
  has ≥2 non-literal slots, so if f divides a label, some other slot is non-literal. Rigid would give `4f≤m+1`.
  Switched gives `eᵢ ≡ −2/3` or `−3/2 (f)`. The four representatives are ≡ 3, 0, 2, 3 (mod 4): checked by hand with
  `f=24k−1`, and by machine (below). ✓
* G is not a label, so `f | G` is harmless. ✓

### 1.5 §4 — interfaces checked against MESHES text, not re-derived
* (5) is MESHES (2) with λ=κ. The exponent bookkeeping is consistent: `max(4c,3d) ≥ a+s₁`, so ρ in §4.1 also gives
  MESHES's `ρ−a>s₁`. q exists with `d<e<s₁` (since `s₁≥2d`), and `q>g²>` every D,P period. ✓
* **Enlarged small ET list.** MESHES §2 step 1 says explicitly "we truncated ET by a subset, with z78 §6.2's bounds
  through T", and step 3 says "the only f-multiples are in D,P". Adding every f-free period ≤ T is therefore still a
  subset of full ET through T. It has no f-multiples, `g,q > T`, `log`-periods are ≤ L^c, and the atom count has log
  `O(L^c)`. S and W keep the bounds `L^{3c+o(1)}` and `L^{4c+o(1)}`. Plausible and consistent; I did not re-derive
  BYPASS (10)–(13).
* **25-digit.** Conditioning the initial law on a 1/5-mass event multiplies the bad-start probability by at most 5. ✓
  It is a constant factor in the projection bounds at 5. Consistent with p≡1 (840). The note asserts this as an
  interface statement about BYPASS §8/BLIND; I did not re-derive it.
* **q-pin.** `x=(p+3)/4, c₀=(p+q)/3` gives a solution (✓ by hand and on toy q). Its ET parameters are
  `a=1, b=c₀, c=q, d=k=(p+3)/(4q)`, with auxiliary 3. Its periods are:
  * `12q` (row I2), which is > T;
  * `4k=(p+3)/q` (row I1, and only a test if `3 | 4k+1`);
  * periods > p in the other rows and orientations.

  So the pin does not violate the enlarged small list. Any Y-smooth large period is handled by MESHES's absolute
  smooth-tail deletion (6). **The note should say this
  explicitly.** A pin that is itself an ET solution must be shown not to fall into the excluded small list.
* **Extra probes and (7)/(8).** These are consistent with MESHES (3) and step 5, which already allow "additional
  probes of total expected pinned envelope o(1)", as MESHES §4 does.
  * One class per (m, h, split), via `(x,R)=(x,h)=1`. ✓
  * `r | A(mA+h)` gives ≤ 8 residues, since every pin is > m. ✓
  * In the dyad sum, `log n ≍ log V`, so `τ(n)^{O(1)}` is `V^{o(1)}` uniformly. ✓
  * `r≤t^{1+o(1)}` with `t≪VW`, and `log W=o(log V)` because `log V ≳ L^d ≫ L^a`. ✓
  * The sum over dyads `V≥f/2` is `f^{−1+o(1)}`, which is o(1). ✓
* **Tail A>M₀^{1/3}.** The count is `≪W²L²(X M₀^{−1/3}+WX^{2/3})`, which is negligible since `ρ>s₁`. ✓
* **Exactness of D=f.** The cost-f repair `x=3, y=2, G=1, m=h=f` uses `24 | p+f` and `25f | 3p+2` (from the f-pin
  and `3·16+2=50`). ✓ Together with `D>f−1` this gives D=f.
* **§5.** In `(3j−1)(4(3j−1)²+1)` there is no root mod 3 and one root mod 2, and y is forced odd. ✓ The
  fundamental-lemma step is routine. ✓
  * `(A,R)=gcd(4y²,3)=1`. ✓
  * The new pins are on primes > q, disjoint from every minorant cell (small lists and original probes ≤ g, fibre
    ≤ g plus q). So multiplying by their indicator scales both moments by `1/φ(N′)` with `log N′=O(L^e)`. ✓
  * The transfer modulus stays `o(log U)`. ✓
  * The large population excludes this very class: `A=4y² ≤ M₀^{1/3}` since `e<ρ`. Consistent. ✓
* **Common prefix.** Both populations use the same safe path and fibre. MESHES step 5 fixes first digits through
  `(log 2X)^{s}` for the sign prescription, so residues through `(log 2X)^{3κ}` are common. ✓ ("May use the same
  residue" is correctly weak.)

### 1.6 Machine replays (scratch `mktemp -d`, single process, <1 GB, each run <3 s)
* **Exhaustive (2)-enumerator (C).** It covers every pairwise-coprime label triple, G, m, signed divisor vector
  `eᵢ≡1 (4)` with **mixed** signs (a first version that wrongly admitted all-negative vectors was caught by the
  exact verifier and fixed), source and output patterns, and M sign. It solves for p, then checks primality,
  `p>10m²`, the congruences and integral K>0. Each instance is classified into the §2/§3 case, and the case-specific
  assertions are checked:
  * the II1/I4 identity;
  * the II2 class;
  * the (3) conditions with `A≤2mK²`;
  * `M>0` impossible in −ph;
  * `p≤48m⁷+1`, `x≤2m²`, `y≤4m³`, `z≤6m³`;
  * `4uv≤1000m⁶`.

  Ranges and results:

  | range | instances | violations |
  |---|---|---|
  | m≤35, G≤4, labels≤40 | 3,084 | 0 |
  | m≤23, G≤300, labels≤14 | 678 | 0 |
  | relaxed `p>m` (all seven cases populated) | 6,852 | 0 |

  8,014 printed instances were exactly reconstructed in Python (Fractions). Each satisfied:
  * `Σ1/Xᵢ=4/p` with mixed signs;
  * (1) mod 4ℤ;
  * `ΣK⁻¹Yᵢ⁻¹=4/p`;
  * `μᵢ=|eᵢ|`.
* **Observation (not a flaw).** For `p>10m²`, only the rigid-II2 and (3) branches occurred in the search ranges. The
  other cases appear only for `p≲30m`. The proof's bounds are therefore very loose there, and those cases may be
  vacuous for `p≫m^C`. If that is provable it would shorten §2 and §3.1; optional.
* **§3.1 representative lemma.** All 2,239 primes `f≡23 (24)` below 2·10⁵, with the closed forms `(f−2)/3, (f−3)/2`:
  none of the four representatives is ≡1 (4).
* **Examples** (sympy). 68041 and 274202041 are prime, ≡1 (840) and ≡16 (25). The note's z and K are confirmed
  (355, 2859; 78998, 237202), and the full signed source, lift and ES identity were verified exactly.
* **Branch-(3) enumerator.** All `h | m, h≡3 (4)`, `4 | A | p+h`, `A=4Gxy` splits, through m≤30. It found exactly one
  repair at each example: cost 23 at 68041 and cost 3 at 274202041. This does not determine D(68041) (non-(3) cases
  not enumerated), and the note correctly claims no minimality there.

### 1.7 Not checked
* MESHES's own correctness. It has two internal Opus reviews, and its review B excluded "fibre details, energy
  constants, transfer".
* BYPASS §§6–8, BLIND §§2–3, the z79 clean-scale transfer with the added moduli, z78 §6.2 moments: interfaces only.
* No asymptotic-scale numerics. No priority search. No complete D(p) computation at any prime.

## 2. Required fixes (by location)
1. **§0 Label.** Change "PROVED relative to MESHES §§1–3" to "PROVED relative to MESHES §§1–3 **as modified in
   §4.1**". List the four modifications as interface claims not covered by the MESHES reviews:
   * the enlarged f-free small ET list (via MESHES §2 steps 1, 3);
   * the 25-digit conditioning of the BYPASS §8 initial law;
   * the q-pin;
   * the extra probes and the y-pins.
2. **§0 Scope.** Move the cost convention there: cost = |multiplier × winding|. At present it appears only in §1.
   The barrier says nothing about |M| alone for sources of winding |j|>1: a source with `|Mj|≥f` but |M|=3 is not
   excluded. State that the quantity is chosen this way, and that a multiplier-only variant is not covered.
3. **§2, two places ("one rigid…one switch" and "one literal, two switched").** Replace "as |eᵢ| divides m and rᵢ is
   odd" by the parity argument: odd = multiple of 4.
4. **§3, −ph, M<0.** State that `y≤2mx` uses `D≥1`, and that `z≤6m³` uses `Dy≤2mx`.
5. **§4.1 q-pin.** Add one sentence on the pin solution's own ET periods: `12q>T` (I2), the possible I1 period
   `(p+3)/q` is covered by the MESHES (6) tail, and the other rows have periods > p. This shows the pin is compatible with the enlarged small list.
6. **"Gap at a prescribed prime".** "The small-cost obstruction" is ambiguous. Write "the exclusion of costs ≤ f−1 in
   §4.2".
7. **§0 Review line.** Update it with this review and the first review.

Optional: a one-line table mapping each §2 case to its explicit period bound (max 96m⁶); and the empirical note that
non-(II2, (3)) cases appear only at `p≲30m` in the search ranges.

## 3. Triage and STATUS
BARRIER-SCOPED. Merge it into one FRONTIER §6 line with the signed-refactor/sign-repair dead ends (SIGNED_REFACTOR,
z92 ADVERSE, z96 SIGNS). Suggested root cause: "a common multiplier on a signed triangle either lands in a short ET
class or in the I2 double progression (3), so its cost is independent of H_ES, J and the first shift (3 vs f at
matching data)". No STATUS change. The test "would a number theorist reading only STATUS be misled without it" fails.

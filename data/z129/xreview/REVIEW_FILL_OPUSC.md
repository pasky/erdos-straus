# REVIEW_FILL_OPUSC — hostile cross-lab review of z129 FILL at `6086cd697`

Reviewer: Claude Opus 5.5 (side agent `z129-rfillc`). Author: Astra (other lab). The object reviewed is
`git show 6086cd697:notes/z129/FILL.md`, read against `git show 397dfcfb6:notes/z129/RELAY.md` §§2–7. I also consulted
RELAY reviews A–K, the revised RELAY at `d08f9eaf3` and z128 SCARCITY §2. The diff `1de590e94..6086cd697` touches only
`notes/z129/FILL.md` among lane files: there are no scripts or data to replay.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. The three new ingredients survive a line-by-line hand
check:
1. the exact local count M²∏_{odd l|M}(1+1/l²), which I also replayed;
2. joint denominator-disjointness across all requests at one scale;
3. the refined weights, that is, the W-power losses in (2), the cost `R≤2M²/d₀·M/φ(M)`, and the moment/Markov range
   arithmetic.

The fixes concern pinning and review state, two implicit steps that should be written out, constants in one corollary
sentence, and quantifying "close to the threshold". **No CLAIMED proof of ES. No major flaw.** Everything is almost-all
(polylog exceptions per window). Nothing is pointwise.

**Triage: RECORD (minor), merged into RELAY's §1D row as one clause.** It should not get a separate row. Mark it
"cross-review owed" until a second review.

## 1. Coverage

| item | method | outcome |
|---|---|---|
| §4 exact count of locally liftable triples mod `l^u` | by hand (full recurrence below) and brute force of l-adic truncations | correct |
| §3 disjointness: x, y, z slots and cross-slot | by hand, line by line; one numeric instance | correct; cross-slot step implicit (fix 2) |
| §3 identity `4z/p²=(j/d)(1+k/p)` and `0<(j/d)(k/p)≤1/(Gd²)` | by hand (algebra below) | correct |
| §3 cost `R≤2M²/d₀·M/φ(M)` from RELAY §7 columns | by hand, per column type | correct |
| §3 range arithmetic: first ranges (`I=⌈V⌉`), δ ranges, transfer `Z^{O(I)}/H`, small-p discard | by hand | correct |
| §2 lower weight: a-restriction `a/φ(a)≤W³`, s₀ coprimality, g squarefree progression, Mertens split at `log U` | by hand | correct |
| §2 upper weight: `1/φ(4Gd)≪W^{O(1)}/(ADφ(a)φ(g))`, `g/φ(g)` mean in a unit class | by hand | correct |
| §4 sharpness: ET average, Markov, pigeonhole; SCARCITY §2 for ω(x) | by hand; ET Thm 1.1 statement only via repo (`PARITY_AUDIT.md` E2) | correct |
| F1 screen `(−p/m)=1` | by hand (Jacobi, `m≡−1 mod 4G`, any positive G) | correct |
| RELAY §§2–3 BV/BT/moment engine, §§4–7 local tables | **not re-audited**; relied on RELAY reviews A–K (all ACCEPT-WITH-FIXES, no math error) | inherited |

**Not checked:**
* any independent derivation of RELAY's maximal-endpoint BV error sum or four-s moment;
* the Elsholtz–Tao PDF itself;
* SCARCITY's EXTREME moment;
* priority;
* any numerics at asymptotic ranges (none is possible).

## 2. The exact local count (§4) — hand proof and replay

Fix `l^u∥M`, `l≠p`, `w=4/p`. Let `F=wxyz−xy−xz−yz`.

* **Mod l.**
  * The solutions with exactly one unit are `(x,0,0)` and its permutations, `3(l−1)` in all.
  * There is no solution with exactly two units, since F≡−xy.
  * All-unit solutions correspond to `X+Y+Z=w` with X, Y, Z ≠ 0. There are `(l−1)²−(l−2)` of them if w is a unit and
    `(l−1)²−(l−1)` if `w≡0`.
  * All of these points are nonsingular. At `(x,0,0)`, `∂F/∂y=−x`. At an all-unit point, `∂F/∂x=yz/x≠0`.
  * Hence the number of non-origin points is `l²` for unit w and `l²−1` for nonunit w.
* **Lifting.** Hensel gives `l^{2(u−1)}` residues mod `l^u` over each non-origin point. All of them are liftable with
  **nonzero** coordinates:
  * For the all-unit points this is automatic.
  * At `(x,0,0)`, pick any nonzero `y` in the class and solve `z=xy/(wxy−x−y)`. The denominator is a unit, so z is
    nonzero and has the forced residue.
* **Origin.** The map `(x,y,z)↦(x/l,y/l,z/l)` is a bijection onto the liftable residues mod `l^{u−1}` for the
  coefficient `lw`.
* **Recurrence.** This gives `C(u,w)=N₁(w)l^{2u−2}+C(u−1,lw)`, with `C(0,·)=1`.
  * The base case `C(0,·)=1` needs a nonzero l-adic solution for every coefficient. Take `x=y=l^k` with `k≥2`. Then
    `v(wl^k−2)=v(2)≤1≤k`, so `z∈ℤ_l∖0`.
  * Induction gives `l^{2u}` for nonunit w and `l^{2u}+l^{2u−2}` for unit w.
  * At `l=2`, `v(4/p)=2`, so w is a nonunit.
  * CRT gives `M²∏_{odd l|M}(1+1/l²)`. ✓

**Replay** (scratch `mktemp -d`, single process, `ulimit -v 2e6`, each run under 85 s). I enumerated `x,y` over truncated
l-adic integers (`l^i·t`), set `z=pxy/(4xy−p(x+y))` when it is l-integral, and collected residues mod `l^u`. This yields a
**lower** bound converging to the true set. The cleared-equation enumeration gives an upper bound.

| l^u | p∈{11,13} | predicted |
|---|---|---|
| 2, 4, 8 | 4, 16, 64 | 4, 16, 64 ✓ |
| 3, 9 | 10, 90 | 10, 90 ✓ |
| 5, 25 | 26, 650 | 26, 650 ✓ |
| 7 | 50 | 50 ✓ |
| 27, 49 | 808, 2446 (truncation still rising) | 810, 2450 (never exceeded) |

`(0,3,3)` mod 9 is not reached and `(0,0,0)` is, as RELAY §7 says. This is the only place where FILL uses the count, and
there only `#≥M²` is needed. The exactness is a correct bonus.

## 3. Joint disjointness (§3) — hand check

All the triples share one `Z` (the same `L=cU/I`). Every table has the form (5): `G=Ag` with `g≥Z^{.011}`, `d=Da` with
`a∈[Z^{.01},Z^{.019}]` and `D≤U^{O(1)}`, and `m=sr=4Gdj−1` with `s≤Z^{.002+o(1)}` and `Z<r≤Z²`.

* **Slot ranges.**
  * `x=(p+k)/4<p`, because `k=(p+4Gd²)/m<p`.
  * `p≤y=p(m+1)/4<pZ³`.
  * `z=pGCj≥pC≥p²/(4Gd)>pZ³`, because `p>Z^{100}`.

  So the slots of different triples lie in disjoint ranges. **FILL never says this**, but its "not a single denominator
  is shared" needs it for the cross-slot case (fix 2).
* **Same x.** Equal x gives equal k, and `m=⌈p/k⌉` because `0<4Gd²<k` (`k≥p/Z^{2.01}`). So m is equal too. ✓
* **Same y.** Equal y gives equal m, and `k=⌈p/m⌉` because `4Gd²<m`. This holds since `j=(m+1)/(4Gd)≥Z^{.96}>d`. ✓
* **Same z.**
  * The identity: `4z/p²=4GCj/p` and `C=(p+k)/(4Gd)`, so `4z/p² = j(p+k)/(dp)`. ✓
  * The error `e=jk/(dp)=j(p+4Gd²)/(dp(4Gdj−1))`. The bound `e≤1/(Gd²)` is equivalent to `p+4G²d³j≤3Gdjp`, which holds
    since `4Gd²=o(p)`. ✓ (In fact `e≈1/(4Gd²)`.)
  * Spacing: if `j₁/d₁≠j₂/d₂`, they differ by at least `1/(d₁d₂)`. But `|e₁−e₂|<max e_i`, and
    `e_i d₁d₂≤d_{3−i}/(G_i d_i)≤Z^{.009−.011+o(1)}<1`.
  * So `j/d` agrees, then k agrees, and the whole triple agrees. ✓
* **Within one request.** Distinct hits have distinct prime r, and therefore distinct `m=sr`, because `s<Z<r`.
  Together with RELAY's at-most-one-index-per-r, hit counts are counts of distinct triples. ✓
* **Necessity of the narrowing.** With RELAY's original ranges (`a,G∈[Z^{.01},Z^{.02}]`) the ratio
  `max d/(min d·min G)` can reach `Z^{o(1)}`, and the spacing argument fails. So the new ranges are needed and correctly
  chosen. The narrowing costs only constants in L³.

Numeric instance: `G=d=j=1`, `p=5` gives `m=3`, `k=3`, `(2,5,10)`. Then `4z/p²=1.6=(1)(1+3/5)` ✓.

## 4. Weights and ranges (§§2–3)

* **Sources of loss replaced by W-powers.**
  * Polynomial-size data (`ADBJTP≤U^{10}`): `n/φ(n)≪loglog n≪W`.
  * Products `∏(1+O(1/l))` over the primes of an integer `≤U^{O(1)}`: the primes up to `V` contribute `W^{O(1)}`. There
    are `O(V/W)` primes above V, contributing `O(1)`. ✓
  * The a-restriction: coprimality to `6P` keeps harmonic mass `≫L/W`. Removing `a/φ(a)>W³` costs at most
    `W^{−3}Σ1/φ(a)≪L/W³`. ✓
  * The density `φ(a)/a≥W^{−3}` enters only the g-sieve. The lower r-weight uses `1/φ(4Gd)≥1/(4Gd)`. ✓
  * The squarefree progression error `√Yτ(a)` against the main term `Y/(s₀U^{O(1)})` has ratio `≤Z^{.002−.0055+o(1)}`.
    ✓
  * The upper `g/φ(g)` mean: the divisor terms `v≤Z^{.002}` are coprime to Q because the class is a unit class, and the
    tail is `τ(g)Z^{−.002}`. ✓
* **Cost.** At a non-all-zero column the cost is `l^{e+t+t′}(1−1/l)^{−1}=l^{2u−γ}/(1−1/l)`, with `d₀`'s local part
  `l^γ`. An all-zero odd column costs `l^u=l^{2u}/l^u`. At 2 the all-zero cost is `2^{u+1}`, which is the factor 2. ✓
* **First ranges.** `M²≤U³/V^{4+2ε}` gives `b≍U³d₀/(M²V³W^C)≥V^{1+2ε}W^{−C′}`.
  * Then `IB′/b²≪V^{−2ε}W^{O(1)}`, which is stronger than the stated `V^{−ε}`.
  * The ratio to the power I is `exp(−εV log V(1+o(1)))=U^{−(ε−o(1))W}`, which is `O_N(U^{−N})`. ✓
  * For valuations, `D_*≤U³/V^{4+ε}` gives exactly the stated `V^{−ε}`.
* **Transfer.** `Z^{O(I)}=exp(O(cU))=H^{O(c)}`. ✓ The discard of `p≤Z^{100}=H^{O(c/V)}` is ✓.
* **δ-ranges.** With I fixed, `L≍U`, the ratio is `U^{−δ}W^{O(1)}` and `I>(A₀+C_union)/δ`. ✓
* **Sharpness.**
  * Residues: the ET prime sum on `(X,2X]` is `≪XU²V`, so the average is `U³V`. Markov at ratio V gives `U³V²` off
    `o(π)`. Pigeonhole over `≥M²` triples then gives a miss for `M≫U^{3/2}V`. ✓
  * Valuations: SCARCITY §2 gives `τ(x)≤U^{B′}` off `O(X/U^A)`, so `ω(x)=O(V)` for the least `x≤3p/4`.
    * There are `≫U³V⁴` primes in `(U³V⁵,2U³V⁵]`, against `O(U³V³)` incidences.
    * So some column `(1,1,0)` is missed, at height `≤2U³V⁵`. ✓

Optional remark: the `V³` loss comes from `I=⌈V⌉`. Taking `I≍(A₀+O(1))V/(εW)` already suffices for `U^{−A₀}`. This would
trade `V³` for `(V/W)³`, a cosmetic gain at the W level. It is not required.

## 5. Required fixes (by location)

1. **§0 Label/Review — repin.** FILL cites RELAY at `397dfcfb6`, which is the pre-review text. Since then RELAY has been
   revised at `d6e13cdad`, `30d58b9d2` and `d08f9eaf3`, and reviewed by A–K, all ACCEPT-WITH-FIXES.
   * Repin to the reviewed version and cite those reviews.
   * Note that FILL inherits RELAY's **p-independent index list** fix: index `(κ,(i_l),w-tuple,a,g,s₀,r)`, with p mod T
     selecting κ (H fix 3, F/G in §5). FILL's §3 phrase "the cost R is fixed for the request" relies on it.
   * Equation tags (5), (8)–(12) are unchanged at `d08f9eaf3`.
   * Add SCARCITY's dependence on the z80 EXTREME moment to the sharpness inputs, as RELAY does.
   * Update `Review:` with this file.
2. **§3, disjointness paragraph.** Add the one-line cross-slot step `x<p≤y<pZ³<z`. The note states these ranges but does
   not draw the conclusion that every integer is a denominator of **at most one** family triple. The "forbidden
   denominators" corollary in §1 depends on exactly this.
3. **§1, "fewer than the bound in (1) forbidden denominators".** Write "fewer than `c_{ε,A₀}·U³d₀/(M²V³W^C)`", the
   implied constant of (1). As written it reads as the ≫-expression itself.
4. **§0 Result/STATUS delta — scope of log p.**
   * §1 is stated in `U=log H` per window of H consecutive integers.
   * The §0 phrasing in `log p` holds in prime probability on dyads (`H=X`). Say so, and say that the exceptions are
     `O(H/log^{A}H)` per window, not RELAY's stretched-exponential bound.
   * The first sentence ("the local supply in RELAY §§4–7 can be taken from one family") should add "off polylog
     exceptions".
5. **§0/§4 — quantify "close".**
   * Residues: least miss between `U^{3/2}/V^{2+ε}` (supply) and `≪U^{3/2}V` (density one), a gap `V^{3+ε}`.
   * Valuations: between `U³/V^{4+ε}` and `≤2U³V⁵`, a gap `V^{9+ε}`. §4 never states this valuation number.
   * Least multiplicity: between `U³/(M²V³W^C)` (all triples, `d₀≥1`) and `U³V²/M²` (density one).
6. **§1 bullet 2 wording.** Replace "the height multiplies the marked primes to `max(1,e)`" with "height
   `D_*=∏_{l∈S}l^{max(1,e_l)}`".
7. **§1 δ-paragraph.** Replace "not the exception exponent of RELAY" with "with `O(H/U^{A₀})` exceptions, weaker than
   RELAY's stretched-exponential bound at the same range".
8. **§2 (minor).** Justify "data ≤ `U^{10}`" in one line:
   * `ADBJ≤2M²≤U³` and `T,P≤M` for residues;
   * `ADBJ≤D_*≤U³` for valuations;
   * `L≥U/V²`, so these are `L^{O(1)}=Z^{o(1)}`.

## 6. Triage and STATUS

* **RECORD (minor), merge.** FILL sharpens RELAY's `(log p)^{3/2+o(1)}` and `(log p)^{3+o(1)}` thresholds:
  * to within `loglog`-power windows;
  * with multiplicity `≍log³p/M²` up to iterated logs;
  * with a denominator-disjoint witness family.

  A number theorist reading only STATUS loses little without this. At most one clause belongs in RELAY's §1D row (fix 4
  wording), marked "cross-review owed".
* The exact local count is a correct, self-contained lemma. It belongs in the note, not in STATUS.
* **Falsifier screens.** F1 is verified: `(−p/m)=(G/m)=1` for `m≡−1 mod 4G`, so the construction is impossible at a unit
  square. F2–F4 are adequate.

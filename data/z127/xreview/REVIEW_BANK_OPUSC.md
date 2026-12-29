# REVIEW_BANK_OPUSC — independent hostile cross-lab review of z127 `notes/z127/BANK.md` (at `99ac3e9ce`)

Reviewer: Claude Opus (Anthropic), reviewing Astra (OpenAI) work. Source read via `git show 99ac3e9ce:notes/z127/BANK.md`.
The diff `446540a69..99ac3e9ce` adds only the note and three earlier review files: **BANK has no scripts or data**.
Dependencies read: LEAST at `745dbcf8b` (§2, plus §§5–8 for comparison), `H4_NOT_POLYLOG.md` Lemma 7b (G0)–(G1) and its
provenance paragraph, z84 `CAP_TO_ZERO` §6 (diameter argument), z120 `SYNTHETIC` §0, and STATUS l.28, 92 and 129.

**Verdict: ACCEPT-WITH-FIXES.** I found no gap that affects the theorem. One real but trivially repairable omission
(fix 1) and some label, pointer and export-wording repairs are needed.
**Triage: RECORD (minor).** At most a one-clause qualifier on the K_sub row (§1D, l.129), plus a WAVES line. Not a headline.
No CLAIMED proof of ES. No major flaw. No service issue.

## 1. What is claimed

At every sufficiently large prime `p≡1 (4)` there is a window `k≤p^{θ+ε}`, `θ=1/(4√e)`, with `k≡3 (4)`. Here k is 3, or a
product of two or three distinct primes whose square groups have pairwise coprime orders. At this window **every** unit mod k is
`W∏_{v∈V}v^{2j_v}`. W is a squarefree divisor of x with the parity of x on V. V is a set of ≤4n primes in `[Y,2Y]`,
`Y=(log p)^100`, dividing x, and `j_v≤exp(O(D))`, `D=√(log p·log log p)`.

The class −1 gives a linked packet whose root primes are all ≤`2(log p)^100`, with `log rad r≤(400+o(1))D` and cap `exp(O(D))`.

The note says plainly that this cap is much worse than LEAST §5 (`log cap≪(log log p)^C`). It also says that SYNTHETIC P has
≤3 root primes, but they may be large. This review confirms both comparisons.

## 2. Line-by-line check (by hand unless stated)

**§1 packet algebra.** I checked each step.
* `1/x+(1+w)/y=1/x+k/(px)=4/p`. ✓
* `gcd(x,k)=1` because `k<p`. Primes of w divide x, so `v_l(y)=v_l(x)` (l∤pk, l∤1+w). ✓
* For `l|W∖V`, `v_l(z)=v_l(x)−1≥0`.
* On V, the parity rule makes `v_l(w)−v_l(x)` even, so `den z=r²` with `rad r⊆V`. Hence `(r,2p)=1` and `rad r|y`. ✓
* `4n·log(2Y)=(400+o(1))L log L/D=(400+o(1))D`. ✓ This is 200D in the §4 branch, where V is one bank.
* Replayed numerically (§4 below).

**§2 bank lemma.**
* *Collision count.* The products `∏v_i^{2d_i}`, `d∈[0,R)^n`, are distinct integers.
  * Their differences have `log≤2Rn·log 2Y=O(RD)`, hence `O(R)` prime factors above `P≥e^D`.
  * `N=R^n≥P`, so `Σ_tC_t=O(PN+RN²)=O(RN²)`.
  * By Markov there are `O(P/L^30)` exceptions. Cauchy gives image ≥`P/(RL^30)`, hence index ≤`2RL^30≤e^{2D}` (since `R≤2e^D`). ✓
  * This re-derives the LEAST §7 count. BANK therefore does **not** depend on LEAST §§5–8, which no one has reviewed (see fix 2).
* *Large sieve.* For ordered j-fold products of length ≤`(2Y)^j≤P²`, `Σa_m²≤j!M^j`. The count of bad characters is
  `≤5P²(jY^{.2}/M)^j`.
  * `log j≤log L=log Y/100`, so the base is ≤`Y^{−.78}`.
  * `j log Y≥(2−o(1))log P`, because the rounding loss `100 log L` is `o(D)`.
  * So the count is ≤`P^{.46+o(1)}`. ✓ Characters mod t are primitive, and pool primes are units (`2Y<e^D≤P`). ✓
* *Random killing.* Failure means containment in an index-l subgroup with `l|index`.
  * The indicator expansion gives probability ≤`1/l+Y^{−.1}≤.51` per draw.
  * There are `O(D)` primes l, so failure has probability `O(D·.51^n)` with `n≍√(L/log L)≫log L`.
  * Markov over `O(L)` dyads and 4 banks gives `o(1)`. Repeats have probability `O(n²/M)`. ✓
* *Diameter.* Radius-one balls every three steps on a shortest path are disjoint, so the diameter is ≤`3|G²|/|S|+3≤6RL^30`.
  The radius is then `R·6RL^30`, and translation gives exponents in `[0,2ρ]`. ✓
* All of this is for a fixed list. Later choices (q, h, t_i) only use the fixed exceptional-set bound, so no conditioning issue
  arises.

**§3 primes in progressions, (G).**
* With `U_G=e^{C₀D}≥m` and `x∈{X,2X}`, `log x/log U_G=C/C₀`:
  * (G0)'s bracket is `exp(−C/(κ_GC₀))+O((C/C₀)²/U_G)`.
  * In (G1), `u=(1−β)log x<C/(κ_GC₀)` multiplies `exp(−C/C₀)+…`, so the product `→0` as `C/C₀→∞`.
  * The condition `U_G^{6c}≤x` needs `C≥6cC₀`. ✓
* The exceptional term in a class with `ψ(a)=−1` is `+((2X)^β−X^β)/β>0`. ✓
* The induced→primitive correction is `O(log m)` per class, against `X/φ(m)≥e^{(C−C₀)D}`. ✓
* Avoiding `ψ(a)=+1` classes is simpler than H4 (23)'s two-sided treatment, and valid.
* Exceptional conductor `→∞`: each fixed real character has a fixed `β<1`, while `1−β<1/(κ_G log U_G)→0`. ✓
* The deficient-class count `O(X/L^25)/(cX/(φ(m)log X))=O(φ(m)L^{−24})` uses `log X≤L`. ✓
* *B estimates.*
  * BT at s (or ms, with `ms≤X^{.6}`) gives `Σ1/(s−1)²≪1/(T log T)`.
  * Primes `s>√P` are bounded via the size of `t−1`.
  * The large-s error `O((log q/log X)(√X+1))` is negligible. ✓
  * The constant in (2) is absolute (≥3/4 of the main term), so "B below a small absolute constant" is consistent.
* **No BV is used anywhere.** BT is only used at moduli ≤ `X^{.6}` (or `F≤Q^{1/2}`, `4∏b` polylog), always in valid ranges.

**§4 large ℓ (`ℓ>X³`, `X=e^{AD}`).**
* *Burgess/Mertens mass.* I agree that LEAST §2 needs no `p^κ` floor: every negative integer ≤Z without a prime factor >y has a
  negative prime factor, which is automatically ≥ℓ. κ was only used later, for BT.
* *List choice.* The lists are disjoint, so `f|UF₁` and `f|UF₂` force `f|U` (the 2-part of m is 4; a conductor with 8 never
  divides m). ✓
* `f|U` with `f→∞` has an odd prime `s≥5`, and both Legendre signs occur among the residues ≠1 mod s. ✓
* *Losses.* Each is `o(1)`:
  * §2 exceptions: `O(L^{−24})`.
  * `q≡1 (v)`: `O((n/Y)log L)`.
  * B(q): `O(1/log log L)`, slowly, but `o(1)`.
  * Deficiency: ≤`O(φ(m)L^{−24})` q-classes mod F (a bijection with h-classes, the U-part being fixed), with BT mod F at
    `q≥X³>F²` (needs `A>134`). This gives `O(UL^{−24}log L)`. ✓
* *Window.* `k=qh≡−q²≡3 (4)`. `4F|p+k`, so `F|x`.
* *Coprime square orders.* `gcd(q−1,h−1)=2`:
  * small s: h avoids 1;
  * `s|F`: q avoids 1;
  * other s: B-exclusion;
  * one of q, h is 1 mod 4. ✓
* *Signs.*
  * x has signs `(−,+)` by QR and `h<ℓ`.
  * b, from the second bank, is a nonsquare at q because q is non-exceptional.
  * `(b/k)=(−k/b)=(p/b)=+1`, so b has signs `(−,−)`. ✓
  * All list letters have total sign +1 (they are `<ℓ`).
  * In §6, the four W choices (`x₀`, `x₀b^{±1}`, `x₀∩list`, `(x₀∩list)b^{±1}`) hit all four sign classes and respect V-parity
    (b lies outside V). ✓
* *Squares.* The first bank generates the squares at both q and h (h is good by §3). With coprime orders, the subgroup is the
  whole product (Goursat). ✓
* *Exponent bound.* The image of the symmetric cube projects onto `(𝔽_q^×)²`, so it has relative size ≥`2/(h−1)`. The diameter
  is `O(h)=e^{O(D)}`. ✓

**§5 small ℓ (`ℓ≤X³`).**
* `p≡5 (8)`: k=3 and `2|x`. ✓
* `p≡1 (8)`, the parity of j is the key device. Checked:
  * Assume `f|m`.
  * Then `ψ(k)=ψ(−p)`, and prescribing `ψ(t_i)=−1` for all i needs `(−1)^j=ψ(−p)`, i.e. j=3 iff `ψ(−p)=−1`.
  * The mod-4 patterns (3,3,3) and (3,1) both give `k≡3≡−p (4)`.
  * The odd part of f is squarefree, so d = its largest prime `→∞`. d is ≠3, 5, 7, 11, 13 and can carry both signs while
    avoiding 1. ✓
* *Sign columns.*
  * The ℓ column has product `(ℓ/k)=(p/ℓ)=−1`.
  * An auxiliary column `a∈{7,11,13}` has product `(p/a)`, known in advance.
  * Each negative aux column is multiplied by ℓ, and the first j−1 bits are prescribed.
  * The result is a basis of the even hyperplane, and together with ℓ a basis of `𝔽₂^j`. ✓
  * Edge cases checked:
    * `ℓ=3`: bits forced by "avoid 1", but known.
    * `ℓ=d`: aux primes are `<ℓ`, so their column products are +1.
    * `d|U`, `ℓ>T`: then ℓ∤f.
* *Nondeficiency.* At a given class:
  * the per-position probability is `O(φ(U)/φ(m))`, with `∏(s−1)/(s−2)=1+o(1)`;
  * conditioning handles the last position;
  * the union over ≤3 positions of `O(φ(U)L^{−24})` is `o(1)`. ✓
* *Moduli.* `m≤L²X³e^{400D}≤e^{C₀′D}` with `C₀′=3A+600`. ✓
* *Exponents.* `|G²|≤(2X′)³`, so reducing exponents gives `e^{O(D)}`. ✓

**Limit paragraph.** It is correctly scoped to polynomial k. In the §5 branch k is subpolynomial, `e^{O(D)}`, so the divisor-count
obstruction does not apply there, and the paragraph does not claim it does.

**Screens.**
* F1: replayed. At an odd square N, every prime of x has `(r/k)=(N/r)=1`; 2 forces `k≡7 (8)`. The Jacobi character obstructs
  generation. ✓
* F2–F4: correctly disclaimed.
* The proof fails at squares, as it should: §4 has no negatives and §5 has no ℓ.

## 3. Required fixes (by location)

1. **§2 / §5: exclude ℓ from both lists in the small-ℓ branch too.** At present only §4 says "Use §2 excluding ℓ". In §5,
   `ℓ≤X³` may lie in `[Y,2Y]`. If ℓ were a list letter, its parity in W would be fixed, so the ℓ column of the sign basis would
   be lost. The modulus `lcm(U,ℓ)F` would also double-count ℓ. The fix is a sentence: ℓ is known before the lists are drawn,
   and §2 already allows one excluded prime.
2. **§0 Label.**
   * Name the inputs exactly: effective Burgess, Mertens, Montgomery–Vaughan BT, Chebyshev/PNT, the primitive multiplicative
     large sieve, QR, and (G) as **H4_NOT_POLYLOG Lemma 7b (G0)–(G1)**, not "around (20)".
   * State that the §2 collision count is re-proved here, so BANK does **not** rely on the unreviewed LEAST §§5–8.
   * Say that BANK uses LEAST §2's argument without its `p^κ` floor.
3. **§0 STATUS delta.**
   * The qualifier must sit **outside** LEAST's "effectively, at every p" clause and must say: for sufficiently large p, rel.
     (G), no effectivity, H = G (index 1) at some window, k a product of 2–3 primes.
   * l.129 is already far over the 6-line spirit, so keep the qualifier to ≤1 line. Mention the polylog-support packet only as
     "worse cap than LEAST §5", or in WAVES only.
4. **§1.**
   * Say explicitly that the number of root primes can be ≍`√(log p/log log p)`, against ≤3 in SYNTHETIC P, so the support
     trade is size versus count.
   * Note that the bound is 200D in the §4 branch.
5. **§3 (clarity).**
   * Replace "`(1−β)log X=O(C/C₀)`" by the actual bound `<C/(κ_GC₀)` times `exp(−C/C₀)`.
   * Say that the exceptional character in §5 is the one at level `e^{C₀′D}`, a different level from §4's.
6. **§5 (readability, optional).** The sign-column paragraph is very hard to parse. Spell out j=2 and j=3 explicitly, for
   example in a 2-row table of which bits are prescribed and which are forced.

## 4. Independent replay (scratch `mktemp -d`, `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`, `timeout 90`, one process)

| check | range | result |
|---|---|---|
| `(a/k)=(p/a)` for odd primes `a|x`, coprime `k≡3 (4)` | primes `p≡1 (4)` in `[10⁴,6·10⁴)`, `k<400` | 485,326 checks, 0 failures |
| ℓ column `(ℓ/k)=−1` when `ℓ|x` | `p≡1 (8)` in `[10⁴,10⁵)`, `k<2000` | 257,030 checks, 0 failures |
| F1: all primes of x Jacobi-positive at k for odd squares | `N=m²`, `m<300`, `k<1500` | 104,465 checks, 0 failures |
| packet: k=`t₁t₂` (3,1 mod 4, coprime half-orders), V = primes of x in `(200,10⁴)`, search `w≡−1` with the W-parity rule; verify identity, `den z=r²`, `rad r⊆V`, `(r,2p)=1`, `rad r|y` | 400 random `p≡1 (8)` in `[10⁶,2·10⁶)` | 400 packets, 0 failures (1,345 windows tried) |

**Not checked:**
* the (G) source itself (I relied on H4's provenance, which notes that effectivity is an Assessment), Burgess, and the MV III
  draft;
* explicit onsets ("sufficiently large" is unquantified, as stated);
* any numerical analogue of §2 at a realistic scale (infeasible);
* the exceptional-character branch (not testable numerically);
* external priority;
* LEAST §§5–8 (not needed by BANK).

## 5. Debate points (not fixes)

* **Value.** The new content is index 1 instead of LEAST's odd index, plus root support ≤`2(log p)^100`. Both cost a cap of
  `e^{O(√(L log L))}`, against LEAST's `e^{(log L)^C}`. The note itself shows that full coverage is not a route to cap zero.
  A strong number theorist reading only STATUS would miss little without this. Hence "RECORD (minor)", and an optional clause.
* **Why (G) is needed.** `m=e^{O(D)}` with `log X≍log m` is the Linnik range. Page–Landau PNT would need `log X≫D²=L log L>L`,
  i.e. `X>p`, so the (G) dependence is genuine. Effectivity therefore inherits H4's Assessment.
* The one-sided treatment of the exceptional character (using only `ψ(a)=−1` classes, choosing the parity of j) is sound and
  neat.

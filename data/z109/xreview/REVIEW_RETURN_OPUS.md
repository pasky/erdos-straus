# REVIEW_RETURN_OPUS — independent hostile review of `notes/z109/RETURN.md`

Reviewer: Claude Opus (cross-lab reviewer for GPT-authored work), z109. Exact commit reviewed:
`02301bb80ee2f2903fa65ac78d968a1200fbe20e`. The range `main(022a2180d)..02301bb80` is that single commit, which adds
only `notes/z109/RETURN.md` (165 lines, no scripts and no data). The note was read with `git show`. Nothing was checked
out or merged. Dependencies were read on main: `notes/z108/GEOM.md` §§1–4 and 8–10 (Opus-accepted in z108), plus
AGENTS/REVIEW brief.

## Verdict by named claim

| claim | verdict |
|---|---|
| **Factor theorem** (§1 (2), bounded D, `AB∣gcd(N₁,N₂²)`, resonance (3), resonant coprimality) | **ACCEPT, CONDITIONAL on (V)=GEOM (4)** as labelled. I re-derived every step of §§2–5 below and found no gap. The SHOULD items are presentation only. |
| odd-power consequence (`q∣s`, `k₂` a qth power; no late change if s avoids each fixed odd prime) | **ACCEPT.** This is Capelli's theorem specialized to `X^D+K`, K odd positive. The note's own proof sketch is correct; cite Capelli. Replayed on a grid. |
| **Return theorem** (GEOM §8 with `limsup j_{n+1}/j_n<∞` ⇔ E(h,p); changes force `s/j→∞`; no bounded-gap chain at 8/131, 8/241) | **ACCEPT, CONDITIONAL on (V)**. It is a direct corollary of the factor theorem plus the GEOM §§2,8 one-pole/specialization steps, which were already reviewed. |
| §6 examples (one phase only: h=4, p≡3 mod 4; Dirichlet example with p≡1 mod 840, `k₂=3^45`) | **ACCEPT** (elementary). Replayed literally and modularly (below). |
| §7 screens F1–F4 | **ACCEPT.** The scope is honest, and no restricted-family claim is presented as ES. |
| Label/scope/triage | CONDITIONAL on (V) is correct. "No existence at a prescribed prime" is correct. Triage BARRIER-SCOPED is acceptable. METHOD-CX/equivalence-strengthening would also fit, with STATUS delta none. |

There are **no MUST fixes**, and no ES or all-large-p claim is made or implied.

## Proof audit (focus areas requested)

**Irrational limit / independence (§3).** Coefficients are rationals of height o(H). The exponents `i+λl` are distinct
for irrational λ, and `s/j→λ` makes the unique top term dominate by `exp(cH)`. A nonzero small coefficient has absolute
value `≥exp(−o(H))`. The rational one-axis case is the same. Independence over `K(M)` (used in §4) is legitimate: the
coefficients lie in `K[M]`, vanish only on a proper closed set, and their values are small because the values of K and
of M are rational and of height o(H). **Correct.**

**Normalization in the rational slope case.** With `x=p^{⌊j/a⌋}` and `j≡1 mod a`, `c₁=k₁p` and
`c₂=k₂p^{s−b⌊j/a⌋}` are small, possibly nonintegral. The marks evaluate to the actual integers `N_i`, so (5) and the
O(1) count are unaffected, by the same reduction/properness argument as GEOM §9. In §5 `K₂=c₂x^b=k₂p^s` exactly. The
non-resonance computation checks out: `K₁^b−(−1)^{b−a}K₂^a≡0 mod gcd`; the expression vanishes iff `bj=as`, a and b
are both odd and `k₁^b=k₂^a`; then `a∣j` together with the phase forces `a=1`, which gives (3). Off resonance the
quotient has log size at most `|bj−as|log p+o(H)`. For irrational λ, Dirichlet choices of (a,b) give o(H). The
irreducibility of the first mark uses `ord_p K₁=j≡1 mod D₁` with `D₁=ad` fixed. **Correct.** It is also consistent
that `U₁∣U₂` holds iff `K₁^b=±K₂^a`, i.e. exactly at resonance.

**Claim (R algebraic) and the Ω/E inequality.** I checked `div Ω+D₀≥E` horizontally. A wedge of log forms has at most
a simple pole. At an R zero or pole off D₀ the mark substitution gives `dN∧dlog R` regular. At `(x=∞,R=1)`,
`ord Ω≥ord(R−1)−1` and the D₀ coefficient is 1, giving `≥μ_E`. Then `h_E≫H` from the real contact. **Correct**; the
argument is the same as the accepted GEOM §9 one.

**Jacobian support of M (§4).** Both cases were re-derived:
* **On D₀ with J-order 0.** Ω has an exact simple pole, so `dlog x,dlog y` form a basis of the relative log 1-forms
  and the dual fields lie in `T(−log Γ)`. Then g and M are regular.
* **Off D₀ with J-order 0.** dx and dy form a basis. If both marks vanished, x and y would be algebraic constants on
  Γ, which puts the wedge in `πΩ²`; so they cannot both vanish. The vanishing mark has `dN=k dx∉πΩ`, so it is a
  uniformizer. The singular part `n·k₁x/N₁` is killed by `δ_y` because `δ_y` is a K-derivation with `δ_y x=0`. For
  the second mark, g is already regular.

  Hence `ht(M)=o(H)`, `M∈K`, and `δ_y Tr g=[L:K(x,y)]M`. Trace commutes with the derivation (separability). The
  `y⁰` Laurent coefficient then gives `M=0`. **Correct.**

**Kummer projections, norm, support on covers.** The steps check out:
* g is algebraic over K(x) (otherwise the zero derivation extends to L but `δ_y y≠0`), and l is algebraic over K(y).
* The one-axis rule gives `x=αT^d` and `y=βS^e`, and `δ_x S=0` because `δ_x l=M=0`.
* `R^m/n` is a constant, and the constant field is K.
* A mixed irreducible factor of n would give a pole of `(T/d)∂_T n/n` that does not come from T.

The support argument was re-derived through all three cases:
1. y has a zero/pole: x is algebraic on Γ, so Ω is regular and `J≥1`.
2. y is a unit on D₀: `J≥1`.
3. Off D₀ with a basis: S is nonconstant on Γ, so `n_S(S)` has order 0 there, and `R^m` would have nonzero order off
   D₀ without a vanishing mark, which the strict transform forbids.

Height comparison: `h(Δ)≤c·h_J+o(H)=o(H)` versus `deg·h(T)+o(H)` with `h(T)=H/d+o(H)`. This needs no assumption that
the cover is unramified. **Correct.**

**Height/Stein specialization.** K is finite over the parameter field, so its values are rational and small by root
heights off a proper closed set. Vertical corrections cost `o(H)` in both directions, via an effective pullback from B.
The sections-1-and-f bound holds off the base locus, and the sequence leaves every proper closed set. The (V) exceptional
set depends on ε, which is handled by density for each ε. **Correct.**

**§5 extraction.** Everything below was re-derived and is **correct**:
* The factors normalized at 0 over K, then specialized, are integral (Gauss on the reversal). Their values at 1 divide
  `N_i` and are p-units.
* The monomial exponents vanish: in one axis by `ord_p T`, and in two axes since `a/d+bλ/e=0` would force λ rational.
* `ht(v^mN₁^c)≤2ht(γ)+O(log gcd)`. Then `v≍1` gives `c=0`, and the restart has `z₀=AB` small.
* Balanced factors: roots lie on the radius `K₂^{−1/D}` and none is positive real, so `F(1)=K₂^{deg/D}(1+O(K₂^{−1/D}))`.
  The signed degree is 0, and `γ=1` by spacing.
* The gcd of factor values divides the resultant, whose square divides `disc=±D^D K₂^{D−1}` (verified). Values are
  prime to K₂, so the gcd is bounded.
* For exponent `|e|≥2`, `n≤min(n,|ord v|)+O(min(n,n′))`. The first term is o(H) via `gcd(N₁,N₂)`, or `O(1)` via the
  resultant for `F≠U₁` at resonance. The shared-`U₁` case bounds the numerator (resp. denominator) of v, so v is
  bounded.
* Hence (2) holds, and `AB∣N₁` and `AB∣A′B′F(1)G(1)∣N₂²`. The bounded-D contradiction argument is valid.

## Independent replay

`data/z109/xreview/rev_return_replay.py`: sympy, independent code. Run with
`ulimit -v 3000000; timeout 900 uv run --offline --no-project --with sympy python data/z109/xreview/rev_return_replay.py`
(~12 s). Output: **ALL CHECKS OK**.

* **Cyclotomic identity.** `f=Φ₁₈` and `g=Φ₆Φ₁₀`; `(1+Z)fg∣1+Z^45`; `f−g=2Z⁵+…`.
* **Example 1.** Rows (1) hold literally at both orders for `p=7,11,19`, j∈{1,3,5} and r∈{1,3,5}, i.e. `s=45r`, after
  gcd reduction. The (2) shape holds (`F,G∣1+p^sX^45`, constant term 1), and the defect lies in `(p^{−r},3p^{−r})`.
* **Example 2.** The construction gives `B=3999046239780753812213` (prime, ≡−1 mod 3) and
  `p=9615256782372657148022472150020483991544068001`. The congruences hold, including the mod-4 compatibility. The
  following were checked modularly for `(j,r)=(1,1)` and for two pairs with `j,r≡1 mod 2(B−1)`:
  * `4B∣1+3p^j` and `4B∣1+Z`;
  * `3^45∣f(Z)+Bg(Z)`;
  * the entries and their sum are p-units;
  * `8∤1+3p^j`.

  Both rows were also checked literally at `j=r=1`, including reduction.
* **Odd-power test.** It agrees with sympy factorization on all 3120 cases with `D<25` and odd `K<260`.
* **Discriminant.** `disc(1+KX^D)=±D^D K^{D−1}` for `D≤8`.
* **Small-size probe (evidence only, not decisive).** h=4, p=7,11, j≤9, k≤6, δ=½. There are 12 changed close pairs, and
  10 of them violate `AB∣gcd(N₁,N₂²)`. This is expected, since the claim is asymptotic, the o(1) margins are huge at
  these sizes, and the theorem is ineffective. It is neither a counterexample nor support. The (V)-dependent eventual
  assertions are **not** checked numerically by anyone.

## SHOULD fixes (author follow-up; not blocking)

1. **State the second-row hypotheses explicitly** in the factor theorem: the §1 sector and height
   `max u≤P_s^{1+o(1)}` at order s, `t₁,t₂≥η` there, and `log k₂=o(s)`. Currently they are only implied by
   "similarly".
2. **Dangling reference.** `notes/z109/PAIR.md` is not on main and not in this range; it exists only on an unmerged
   z109 branch (`63c57536d`, `899619655`). Either cite it by commit as "unreviewed, not used" or drop the comparison
   until PAIR is integrated. The proof does not use it (checked).
3. **Equation-number collision.** RETURN's own (4) is the one-axis rule, while "(V)=GEOM §3 (4)". Rename the local
   display (e.g. (K)) to avoid misreading "(4) at p" in §5.
4. **Cite Capelli** for the odd-power test (priority). Keep the sketch or replace it by the citation. Its `ℚ(i)`
   tower step is terse but correct.
5. In §4, add one sentence noting that x and y are algebraic constants on Γ when both marks vanish, so `dx,dy∈πΩ+O dπ`.
   This is the reason the "two marks cannot vanish together" step holds; the note only asserts it.
6. The §0 Review field should point to this file after integration. No upgrade beyond CONDITIONAL on (V). (V) remains
   an explicit hypothesis, and no Lean-to-(V) audit exists (as in GEOM §3).

## Coverage and non-covered dependencies

* **Covered:** the whole of RETURN §§0–7 at `02301bb80`, every proof step re-derived, the §6 arithmetic replayed, and
  the odd-power and discriminant facts replayed.
* **Not covered:** (V) itself (hypothesis); the GEOM §§2,8 inputs beyond spot rereading (Opus-accepted in z108);
  PAIR.md; and any effective version of the bounded D.

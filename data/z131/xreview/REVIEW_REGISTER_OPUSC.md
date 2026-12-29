# REVIEW — z131 REGISTER §5 at `9954448e2` (hostile cross-lab, Opus)

Reviewer: Claude Opus (Pi side agent z131-rregisterc). Author lane: Astra. Object: `git show 9954448e2:notes/z131/REGISTER.md`,
diff `bb6b9af85..9954448e2`. That diff only adds §5 ("anchor in h, by freezing the short row", 63 lines). No scripts or data were added.
Dependencies were read at their pins: INTERSECT `23d29bcd8` (all), WIDE `a772426e7` §2, SIDESTEP `4a6e06976` §4, and Hughes `h.txt` pp. 27–39
((7.1)–(7.2), Lemma 27, (8.1)–(8.12), Lemma 31, Lemma 35).

**Verdict: ACCEPT-WITH-FIXES** (form). I found no mathematical error in §5. The required fixes concern the §0 block, which does not describe §5.
**Triage:** NULL (partial transfer input) stands, and STATUS delta is none. This is no CLAIMED proof and no major flaw.

## 1. What §5 claims (restated)

Take arbitrary 1-bounded α and Z-rough β, with a **short** m-range `log M ∈ [H₀/2,4H₀]`, where `H₀=L e^{−w^.94}`. Take an arbitrary 1-bounded F
of a, of the small-prime observations of §1 (plus the mark `r|m`) and of the set `W(h)` of primes `q∈(e^{H₀},e^{2H₀}]` dividing h. Then
the Cauchy square satisfies `Q_Y(F)=𝔼_W Q_Y(F_W)+O(xYL^{−1000})`, with W independent Bernoulli(1/q). This is a **comparison of squares**.
It does not bound the reference square. The note says so in §5 and again at the end of the §5 preamble. That scope is honest.

## 2. Line-by-line checks of the substance

**§5.2, freezing the first row.** With `g=(u c; v d)`, adding `n(u,c)` to the second row keeps det 1. It also keeps `c mod u`, since c is
determined by `c≡−v^{−1} (mod u)`, so it keeps `r=c/u`. By Lemma 31(ii),(iv), `(gEz)₁=uτ(z)` is unchanged and `(gEz)₂` changes by
`n(gEz)₁`. The list conditions `ℓ_p(g)` and goodness at `−νr` depend only on the first row. The position conditions are linear in n, so
the admissible n form an interval. Coprimality of `(u,v₀+nu)` is automatic. Counts: there are `O(A²)` first rows and `O(N′/A)` values of
n each, which gives the normalization `AN′` ✓.

**h-divisibility and (4).** h on a raw edge is `(P₁Q₂+Dbν)/(Dab)`, and `q∤Dab`. From `det(P,Q)=Dν(a−b)` (Hughes p. 31: `t=ν(a−b)`) one
gets `P₁Q₂+Dbν=P₂Q₁+Daν`. So `q|U_z` or `q|U_{z′}` excludes a hit ✓. The sign `λ_z−λ_{z′}=Dν(b−a)/(U_zU_{z′})` ✓. The root
`(aλ_{z′}−bλ_z)/(b−a)` ✓ is symmetric under reversal `(z,a)↔(z′,b)` ✓. `0<|b−a|<4Y<q` ✓. Here `a≠b` because `(a,b)=1` and these are
K-band products.

**Distinct roots (rational-root argument).** `λ_{e₁}=v₀/u`. Also `u²(λ_z−λ_{e₁})=−νz₂/τ(z)=1/(y−z₁/(νz₂))`, with residue exactly 1 ✓.
The coefficients are `a/(b−a)` at the a-letter end and `−b/(b−a)`; they sum to −1 ✓. Their ratio gives `−κ_z/κ_{z′}=b/a`, which fixes
the coprime pair and its assignment to the ends ✓. Then `det(z,z′)=D(b−a)` fixes D. The lists are the prime sets of Db and Da ✓. Poles
fix primitive z up to sign, and `τ>0` at the actual y fixes the sign ✓. `z=z′` would force `det=0`, which is impossible ✓. When the
functions differ, the cleared numerator is a nonzero integer polynomial of degree ≤3, with coefficients of log size
`O(log(LRd₀Y))=o(H₀)`. `y=c/u` is reduced because `ud−vc=1`. So `u` divides the top nonzero coefficient, which contradicts
`u≥d₀YM≥e^{H₀/2}` ✓. Correct as written.

**Exclusivity and TV.** At nonexceptional q the hits are mutually exclusive, so the variation from independent Bernoulli(1/q) on `E≤2R`
edges is `O(E²/q²)` ✓. The coincidence primes per pair are `O(L)`. This is loose: `n_e−n_{e′}=(g_e(y)−g_{e′}(y))/u²` is independent
of `v₀`, so its height is `O(H₀)` and the count is `O(1)`. The note's bound is still valid. Primes dividing some `U_z` number `O(1)` per
position. Total `O(R³L e^{−H₀})` ✓.

**§5.3, CRT in n.** Small primes `r|U_z` are exactly those where the m-mark can fire, and that mark is n-independent. Setting them aside
by their full digit costs log `O(RH₀)` ✓. Elsewhere t and t′ are linear in n with slope `U_zU_{z′}/(Db)≢0`, so a path hit has
probability `O(R/r)` ✓. For q the bound is `O(R/q)` ✓. Mertens gives `∑_𝓛1/r≤(1+o(1))w` and `∑_𝒬1/q=O(1)`. Then `𝔼 binom(N,B′)≤(∑p)^{B′}/B′!`,
and `(1+3^{B′})(CRw)^{B′}/B′!≤(3eCw/R²)^{R³}≤e^{−R³}` ✓. Every retained prime is `≤e^{2H₀}` ✓: 𝓛 tops out at
`e^{Le^{−w^.98}}<e^{H₀/2}`, so 𝓛 lies entirely below 𝒬 and below M. This is true but not stated; see fix 3. The log of the number of
subsets, classes and coefficients is `O((B′+R)H₀)=O(L e^{3w^.86−w^.94})=o(L)` ✓. The rounding is `A²e^{o(L)}`. Against `AN′` that is
`e^{−Ω(L)}`, since `log A=o(L)` and `log N′≥.049L−4H₀` ✓. The majorant is a sum of products of hit indicators, so it transfers by
the same CRT ✓.

**Small-observation transfer.** Lemma 35 is applied with the modulus enlarged by up to `B′` small primes. Its log is
`O(R³Le^{−w^.98})=o(H₀)`, which needs `w^.98−w^.94>3w^.86` ✓. With cube side `e^{−H₀/2000}` the interior error is
`S²e^{−H₀/200+3H₀/2000}`. The boundary cubes contribute `e^{−H₀/2000+o(H₀)}`. Both are `≪e^{−H₀/3000}` ✓. The m-mark has model
probability `1/(r+1)`, by Lemma 31(iv) ✓.

**§5.1, model bound.** On edge e the block with e inactive at both ends is `P_e M_{C_e} P_e=M_{𝔼_{W_e}C_e}=0`, because the small data
form separate tensor factors ✓. In the clean sector (Hughes (7.2) with `S=I=∅`), one fixed neighbour has weight `≪2^K/Y` (harmonic
`ν_i(b_i)/V_i`, omission average). A required-active edge fixes the neighbour, and there are at most R of them ✓. So the norm is
`≪(R2^K/Y)^{1/2}`. Its R-th power `≪e^{−R e^{w^.7}(1−o(1))}≪L^{−8000R}` ✓. The dirty sectors keep INTERSECT's absolute bounds, since
`|C_e|≤1` ✓. The path-cost exponent `RK(J+1)(e^{w^.75}+log(J+1))+R log(LRd₀Y)=e^{w^.86+w^.8+O(w^.75)}=o(R²)` ✓ is WIDE §2.2's formula
at INTERSECT's parameters. All transfer errors, times `e^{o(R²)}`, stay `≪L^{−8000R}` ✓.

**Sanity stress of (3).** Is (3) plausible uniformly in arbitrary α and β? Concentrating α on one `m₀`, with
`β=1_{m₀k+ν 𝒬-free}`, makes `W(h)=∅` always. But then `Q_Y≍xY/m₀²≤xYe^{−H₀}`, which is below the error term. Class-restricting α and β
modulo a few q costs `q^{−3}` in mass. Any single-q correlation is trivially `O(xYL^{O(1)}/q)`. So (3) is non-trivial only for joint
patterns of W. I found no counterexample, and this is consistent with the mechanism.

## 3. Replay

`mktemp -d`, uv, `ulimit -v 2e6`, under 1 s. Over 99 random genuine raw edges (`det(z,z′)=D(b−a)`, primitive, `U>0`), with `u~10⁶–10⁷`
and ν∈{±1,±2,±3,5}, the script checked exact equality of four things:
* `det(P,Q)=Dν(a−b)`;
* `U(V′+n_eU′)+Dbν=0` at the rational `n_e` of (4);
* the identity `u²(n_e+λ_{e₁})=(af(z′)−bf(z))/(b−a)`;
* the reduction of `n_e` mod three primes q against the direct root.

All four held with no failures. I also hand-checked the §3 local law `(r−1)²/[r(r²−1)]` and `(r−1)(2r−1)/[r(r²−1)]`, by counting pairs
with fixed nonzero det. That law is outside this diff.

## 4. Required fixes

1. **§0 (Result/Label/Scope).** §0 describes only §1. Add §5's statement (3): a comparison of squares, not a bound. State its distinct
   hypotheses: arbitrary α; Z-rough β; `log M∈[H₀/2,4H₀]`, which is **outside** §1's `M≥x^{1/(2w²)}`; the extra `r|m` mark and `W(h)`.
   Give its dependencies: Hughes internals (Lemmas 25–27, 31, 35, (7.2), (8.1)–(8.12)), INTERSECT §§2, 4.1 and 5, and WIDE §2.2. Note that
   §5 uses **no major arcs and no GRH**.
2. **§0 Scope sentence.** "the residue of h does not generally supply residues of individual factors of h" should be reconciled with §5.
   §5 supplies divisibility (not residues) of h by individual large q, and only in the comparison (3).
3. **§5.3 "each retained prime is at most `exp(2H₀)`"** relies on `max 𝓛<e^{H₀}`. State it, and state that 𝓛 lies below M, which is
   also needed for the `r|m` mark.
4. **§5.1, the dropped M floor.** Add one line: the INTERSECT §2 clean and dirty Schur bounds, the goodness measures and (8.10)–(8.12)
   do not depend on M. Only Lemma 35 and the cube side do, and those are handled.

Optional:
* §5.2's `O(L)` can be sharpened to `O(1)`, since the cross difference is independent of `v₀`.
* Notation clashes: `d₀′` vs the scale `d₀`, and the root-matrix `c` vs the `c` of the §1 example.
* An onset remark: the inequalities need roughly `w^.08>3`, i.e. `w≳10⁶` ("no effective onset" already covers this).

## 5. Coverage and what was not checked

* **Checked:** every step of §5.1–5.3 at the level above; the parameter arithmetic; the numerical replay of the (4) algebra.
* **Trusted at their pins, not re-derived:** INTERSECT §§4.1 and 5, WIDE §2.2, and Hughes Lemmas 25–27 and 35. In particular I did not
  re-derive that the line-basis lift and the register isometry accommodate edge-indexed tensor factors. I accept that by analogy with
  INTERSECT §4.
* **Not reviewed:** REGISTER §§1–4, from earlier commits. I checked only the §3 local law. Also not reviewed: the SIDESTEP application
  and whether the reference square is small. That last question is open, by the note's own statement.

# REVIEW_THROAT_OPUSD — hostile cross-lab review of `notes/z136/THROAT.md` §§6–8 (at 25c551dd9)

Reviewer: Opus 5.5 (Claude lab), reviewing Astra work. Scope: §§6–8 only (Theorem B, all-supported, no-cap extension) plus the §0
"Stronger result" paragraph and the STATUS-delta text that quotes them. BP (Barreto–Price, Hexagon 2612.02325v1) is used as stated in
`campaign-z136/bp/bar.txt` lines 42–67, 94–146, 316–335 (Cor. 1.4, Lemma 2.3, definition (1.2)). I did **not** audit BP or (V). This is
an internal conditional audit of the *application*.

**Verdict: ACCEPT-WITH-FIXES** (all fixes are form/scope; no mathematical gap found).
**Triage: RECORD** (conditional upper side, repository comparison only), to be **merged** into the existing STATUS §1B row
"All numerators — CONDITIONAL on rational-point truncated Vojta and Hu's …", not a new row. Upper bound only; no bearing on existence/ES.
No CLAIMED proof of ES. No major flaw.

## 1. Line-by-line audit

### §6 Theorem B setup and the p|m case
* Reduced residual `R/Z = m/p − 1/X`: checked the three faces of the §7 table by hand (gcds: `(mX−p,pX)=1` for `p∤X`; `(mT−1,pT)=1` for
  `p∤mT−1`; `((mT−1)/p,T)=1` otherwise, even if `p²|mT−1`). `X` with `p²|X` falls in face S with `p|T`. Table complete for `p∤m`. ✓
* `R≡3 (4)` on all faces from `4|m`, `p≡1 (4)`. ✓ Hence `R≥3`, so `w≡−1 mod R` is a genuine condition; `w` is an R-unit because
  `(R,Z)=1` and `rad B(w)|Z`. ✓
* `p|m`: `R=m′X−1`, `Z=X`, `4|m′`. Odd `l|X`: `(l/R)=(R/l)(−1/l)=(−1/l)²=1`; `2|X` ⇒ `R≡7 (8)` ⇒ `(2/R)=1`. So the Jacobi symbol of any
  X-supported w at R is +1, while `(−1/R)=−1`. (5) empty. ✓ Brute check (§3 below) found 0 packets.

### §6 "All linked packets" and the fixed-cap remark
* `w=Y/W=(RY−Z)/Z`, `w+1=RY/Z≡0 (R)`. A prime of `RY−Z` not dividing Z cannot divide Y, hence survives in the denominator of
  `W=ZY/(RY−Z)`, contradicting `rad D|Y`. So `rad B(w)|Z`, `B(w)≤RYZ` polynomial. Packet recovered by (1): `Z(1+1/w)/R=ZY/(RY−Z)`. ✓
  No exponent condition on D and no p-condition on X, Y is used. ✓
* Fixed cap: if `l^a∥Z` and `b=v_l(RY−Z)>a` then `v_l(Y)=a`, `v_l(W)=2a−b`, so a denominator cap `v_l(D)≤2E` gives `b≤2a+2E`,
  `|v_l(w)|≤(1+2E)a`, `B(w)|Z^{1+2E}`. ✓ But "a fixed cap E on a square denominator" is undefined in the note (fix F3).

### §7 sign tests (6)
Hand-checked every reciprocity step:
* X: odd `l|X`: `(l/R)=(−R/l)=(p/l)=χ(l)`; `2|X`: `R≡−p (8)` ⇒ `(2/R)=χ(2)`; p-letter `(p/R)=(R/p)=χ(mX)`. Hence
  `(w/R)=χ((mX)^e p^{−e}w)=−1`. ✓
* S: `l|T`: `R≡−1 (l)` ⇒ +1; `2|T` ⇒ `R≡7 (8)`; p-letter `χ(R)`; so `e` odd and `χ(R)=−1`; `p|T` would force `χ(R)=χ(−1)=1`. ✓
* Y: `pR≡−1 (l)` ⇒ `(l/R)=(p/l)`; `R≡−p (8)` at 2; `e=0` since `p∤T`. ✓
Numerically confirmed on 1783 points (§3).

### §7 the surface V_d and its threshold
* `F=((x−1)B−1)L−x^{2d}` is linear in L with coprime coefficients ⇒ geometrically integral. Only affine singular point: `(0,−1,0)`.
* `ω=dlog(x−1)∧dlog J=dx∧dB/J` (checked `dJ=B dA+A dB`). Boundary divisors: dlog∧dlog has ≤ simple pole. ✓ Affine divisors with J a
  unit: `dx∧dB` regular. ✓ Affine divisors with `ord J>0` (incl. those over `(0,−1,0)`): `JL=x^{2d}` ⇒ `ord x>0`, and
  `ω=x/(x−1)·dlog x∧dlog J` is regular. ✓ `ω≠0`. So `K_R+B_∞` is effective, threshold 0. ✓ Dilation `Q·(x,B,L)` is linear, fixes the
  hyperplane at infinity, keeps degree `max(3,2d)`. ✓

### §7 polynomial-curve exclusion (main pitfall area)
* Nonconstancy chain: x const ⇒ `JL` const nonzero ⇒ all const; J const ⇒ `J=−1` at a root of `x−1`, contradicting `J(t₀)=x^d w>0`;
  zeros of J have `x=0`, `A=B=−1`; B const ⇒ `B=−1` contradicting `B(t₀)>0`. ✓
* **Local disks.** Gauss norm `‖J‖_{D(c,ρ)}` is strictly increasing in ρ (the centre is a root), so the radius `ρ_c` with norm 1 is
  unique; nested distinct disks would give two radii ⇒ initial disks disjoint or equal. Cover: for `|J(t)|≤1` take a closest root c,
  `ρ=|t−c|`; then `|t−α|=max(ρ,|c−α|)` for every root α (non-arch. + closeness), so `‖J‖_{D(c,ρ)}=|J(t)|≤1`, `ρ≤ρ_c` (strict if
  `<1`). ✓ On an initial disk `‖A‖,‖B‖≥1` (centre values −1) and `‖A‖‖B‖=‖1+J‖≤1`, so both are 1 and strictly inside both reduce to −1.
  Claim (a) ✓.
* **Tree / harmonicity.** Initial disks are leaves (a disk `D(c₁,ρ)`, `ρ>ρ_{c₁}`, cannot equal another initial disk). Every root of A
  and J lies in a leaf. φ is linear between branch points, the vertex balance `s_out=Σ s_in` holds because every root in `D(c,ρ*)` lies
  in exactly one incoming branch, the top ray has slope 0, leaves have φ=0. Max/min principle on the finite tree with one Neumann end
  ⇒ φ≡0 and all slopes 0; slope just above leaf `D_i` is `n_A(D_i)/a−n_J(D_i)/j`. ✓ Outside the union every point of `D_i` is equidistant
  from t, giving `log|A(t)|/a=log|J(t)|/j`, with leading coefficients matched by φ at large radius. Claim (b, first part) ✓.
* **Resultant sign.** `Res(A,J)=lc(A)^j(−1)^a`, `Res(J,A)=lc(J)^a(−1)^j`, `Res(A,J)=(−1)^{aj}Res(J,A)`; with `j=ha`,
  `(lc J/lc A^h)^a=±1` and `lc J/lc A^h∈ℚ` ⇒ `=±1`. Matched pairs give factors `(t−β)/(t−α)≡1`. ✓ Rational coefficients come from
  Lemma 2.3 (BP lines 316–335: the point at infinity is K-rational, `f∈K[t]`), and are essential: over ℚ̄ the ratio could be a root of
  unity and χ would be meaningless.
* **Face applications.** X: `v_p(A)=−1` forces `|J|>1` (else A integral), `h=d−e∈ℤ_{>0}` (any `e≥d` is already contradictory);
  `x/A=mX/(mX−p)≡1`, so `J/A^h≡x^e w≡±1` ⇒ χ=+1 (p≡1 (4)), contradicting (6). ✓ S: the swap `(x,B,L)↦(x,B′,J)`,
  `B′=LB−(1+x+…+x^{2d−1})`, is a polynomial involution of V_d (identity replayed symbolically); `1/w` is again a (5) point; with `e>0`,
  `|J|<1` ⇒ `mT≡0 (p)`, contradiction. ✓ Y: `|J|=1`, `A≡0` ⇒ B integral ⇒ `J≡−1` ⇒ `w≡−1 (p)` ⇒ χ(w)=+1, contradiction. ✓
* Observation (not an error): the argument never uses smoothness of the point on the curve or rationality of t — any `t∈ℂ_p` with
  `f(t)=` the point works, and `f` is surjective onto Y. So the exclusion holds for every point of every ℚ-polynomial curve, stronger
  than needed. The sentence "A smooth rational point thus has a rational parameter. This distinction matters below." is therefore
  misleading (fix F2).

### §8 removing the cutoff
* `l∈S∖{p}` ⇒ `l|Z`, `|v_l(w)|≥d+1` ⇒ `∏_{S∖p} l ≤ B(w)^{1/(d+1)} ≤ H^{1/d}`; S∖{p} determined by its squarefree product ⇒ ≤ `H^{1/d}`
  choices. ✓
* S-integrality: for `l∉S`, `l≠p`, `v_l(x)≥v_l(Z)` on all faces (x has only a p-denominator), hence `v_l(J),v_l(L)≥d v_l(Z)−|v_l(w)|≥0`;
  if `l|x−1` then `l|R`, w is an l-unit, `x≡1 (l^{v_l(R)})` ⇒ `J+1≡w+1≡0`. ✓ (The l-unit property of w is used implicitly; fix F4.)
* Heights `H^{O_d(1)}`; Q is S-supported; Rankin with `#S≪log H` (product of S ≤ `pH^{1/d}≤H²`) gives `H^{o(1)}` choices of Q. ✓
* BP Cor. 1.4 with `b=0`, `s=3`, degree `max(3,2d)`: all Y over ℚ (points, non-polynomial curves, polynomial curves excluded above,
  the surface V_d) meeting A have threshold 0. Constants depend on `d,ε` only, not on coefficients ⇒ uniform in p, S, Q. ✓
* Recovery `w=J/x^d`, `mX=px`, divisor bound for the split. Total `H^{1/d+o(1)+ε/3}≪H^ε` with `d>3/ε`. ✓

### §8 "Why local restrictions matter"
SWITCH §7 example replayed symbolically: `ab=D⁴+48`, `1/x+1/y+1/z=1`, `24⁴(xy)²z=(D+6)⁴(D⁴+48)³`. ✓ It correctly shows the (6)-type
local input, not S-integrality alone, is what kills polynomial curves.

## 2. Stress points considered and dismissed
1. *Curves over number fields / non-geometrically-integral Y:* BP only asks for geometrically integral Y over ℚ; handled.
2. *Divisors over the affine singularity `(0,−1,0)` in the threshold computation:* handled by the second form of ω.
3. *Could a (5) point have `e≥d` on face X, making h nonpositive?* Then `|J|≤1` contradicts `|A|=p`; covered.
4. *S face orientation changing the curve:* the swap is a polynomial automorphism, so the image is still a ℚ-polynomial curve.
5. *Uniformity across all `m` (unbounded numerators):* only `mX≤H` enters; BP is coefficient-uniform; divisor bound on `mX`.
6. *Sanity vs. known facts:* subpower count is consistent with Hu-conditional all-numerator counts in STATUS §1B; no lower bound
   claimed; (5) points do exist (all ES solutions give them), and 1783 found points all satisfy (6).

## 3. Independent replay (scratch `mktemp -d`, uv + sympy, `ulimit -v 2000000`, one process, <1 min)
* Linked-packet enumeration: primes `5≤p<120`, `p≡1 (4)`; `m∈{4,8,12,20}`; `X<3p`, `mX>p`; Y in a 400-wide window above `Z/R`; keep
  `rad(RY−Z)|Z`. **1783 points** (faces X 1650 / S 121 / Y 12): `w+1≡0 (R)`, Jacobi `(w/R)=−1`, and the face test (6) hold for **all**.
* `p|m`: `p∈{5,13,17}`, `m/p∈{4,8}`, `X<200`, 300-wide Y window: **0** packets.
* Symbolic: SWITCH §7 identities; involution identity `(x−1)B′=1+L` on V_d (d=3).
* Not replayed: anything about BP/(V); asymptotic counts (not meaningfully testable); §§1–5; §0 exit formulas beyond (1) as used in
  the packet reconstruction. The lane commit contains no scripts or data for §§6–8, so there was nothing else to replay.

## 4. Required fixes (by location)
* **F1 (§0 STATUS delta, scope).** Write the exact quantifiers: primes `p≡1 (4)`; all `4|m` (`p|m` vacuous); integers X with
  `p<mX≤p^A`; rational `w>0`, `w≡−1 mod R`, `rad B(w)|Z`, `B(w)≤p^A`; count `≪_{A,ε}p^ε`; "linked packets" = `X,Y∈ℤ_{>0}`,
  `W∈ℚ_{>0}`, `rad den(W)|Y`, with `m,X,Y≤p^A` (fixed cap: `m,X≤p^A` suffice). Add "upper bound only; no existence". Merge into the
  existing §1B "All numerators — CONDITIONAL" row within its 6-line cap instead of "prioritize"-ing a new row. Label: CONDITIONAL on
  (V) over ℚ with empty boundary **and** BP Cor. 1.4 (unrefereed).
* **F2 (§6 "Input BP", last sentences; §7 heading of the curve paragraph).** Smoothness of the point/rationality of t is not used;
  what is used is `f∈ℚ[t]` from Lemma 2.3. Either delete "This distinction matters below" or state that the exclusion holds at every
  point of the curve.
* **F3 (§6, fixed-cap sentence).** Define "fixed cap E on a square denominator" (e.g. `v_l(D)≤2E` for all l) and say Y then needs no
  bound (it is determined by w).
* **F4 (§8, S-integrality of B).** Add "w is an l-unit since `(R,Z)=1` and `rad B(w)|Z`".
* **F5 (form, §§7–8).** Rename the coordinate B in (7) (e.g. G) to remove the clash with `B(u/v)=uv` used in the same theorem.
* **F6 (§0 Review line).** Record this review: `data/z136/xreview/REVIEW_THROAT_OPUSD.md` (internal, §§6–8 only).

## 5. Coverage pin
Audited: §0 "Stronger result" paragraph and STATUS-delta text for §§6–8; §6 in full; §7 in full; §8 in full. Not audited: §§1–5,
the §0 "Actual exit"/(1) derivation except as re-derived for packets, BP's proofs, (V)/OAI26, Hu, the Lean statement match, and
priority.

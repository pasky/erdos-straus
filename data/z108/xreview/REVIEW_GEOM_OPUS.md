# REVIEW_GEOM_OPUS — cross-lab hostile review of `notes/z108/GEOM.md` (Claude Opus; author lane GEOM is GPT)

Coverage: R1 = commit 9b28fb200 (§§0–7, `scripts/z108_geom.py`); R2 = final e53404b08 (diff 9b28fb200..e53404b08: §0 rewrite, §§8–11).
Method: line-by-line proof checking by hand, plus an independent integer replay
`data/z108/xreview/REVIEW_GEOM_OPUS_replay.py` (written from scratch, not derived from the author's script).
I did **not** audit the family-383 Lean statement against (4), and I did not re-derive the GRH/Hooley estimates beyond the
structural checks listed in §R2.4. No ES claim. No CLAIMED alert needed: every statement is an equivalence or rigidity result at a fixed p.

## Verdicts by claim

| claim | verdict |
|---|---|
| §2 elementary lift/descent (Type I/II structure, (2),(3), p∤ab, D\|a², Vieta lemma p∤k) | **ACCEPT, PROVED** (hand-checked; replay below) |
| §1 Thm, E ⇒ A, E ⇒ B | **ACCEPT, PROVED** (elementary) |
| §1 Thm, A ⇒ E and B ⇒ E for rational targets, δ>1/2 | **ACCEPT, PROVED** (elementary spacing) |
| §§3–4 A ⇒ E, B ⇒ E for every δ>0 (irrational/algebraic and moving targets), eventual rigidity | **ACCEPT, CONDITIONAL on (4)**; no gap found |
| §5 phase mismatch at 8/131, 8/241; ℓ-construction | ACCEPT (checked the algebra and the CRT/reciprocity conditions) |
| §6 abc ⇒ no near two-pole rows for δ>1/3 | ACCEPT, conditional on abc; family-385 bullets are Assessment, not checked against the manuscripts |
| §8 Pair theorem (fixed delay; nonlacunary chain) | **ACCEPT, CONDITIONAL on (4)** (forward directions elementary) |
| §9 repulsion, relative dimension 2 (log-form inequality (11)) | **ACCEPT** |
| §10 repulsion, relative dimension 1 (binomials, (13)) | **ACCEPT** |
| §11 sharpness (dense G_δ Liouville set, blocks with any diverging delay budget) | **ACCEPT, CONDITIONAL on GRH for the Kummer fields** (+ Chebotarev, Brun–Titchmarsh, Mertens) |
| §0 triage METHOD-CX, "equivalent targets not proposed for STATUS" | **AGREE** (R1 TARGET was wrong; corrected in R2) |

## R1 first pass (9b28fb200)

**R1.1 Elementary part — correct.** Checked by hand: every solution of h/p has exactly one or two denominators divisible by p,
each exactly once; Type II p∤ab via `f(hX−p)=r+s`, `f<p`; `p∤D` because `D=aX/b`; `D|a²`, `p∤M`. Type I: `(k,e)=1` from
`heab−1=pk` gives `k|a+b`. The Vieta descent for p∤k is valid: `km=heb²+1`, `m(head−p)=p²+D`, `pm|p²+m²+D`, `C≡−2 (mod M)`,
minimal pair gives `0<C−2≤4(he+1)/(he−1)²<4` while `4|C−2` because 4|M. Reverse specialization uses only
`ord_M(p)|j−1` and `ord_{ha}(p),ord_{hb}(p)<hL`, `lcm(ha,hb)=hab`; correct. Spacing argument for δ>1/2 correct
(`a',b'≤P^{1/2+o(1)}` from `a'b'|z≤P^{1+o(1)}`).

**R1.2 Replay (independent).** Complete enumeration of `h/p=1/x+1/y+1/z` for all 60 primes 5≤p<300 via `(ky−px)(kz−px)=(px)²`:
h=4: 1559 solutions (1109 Type I, 450 Type II), no misses; h=8: 631 solutions (477/154), misses exactly {11,17,131,241}
(matches FRONTIER §4 item 2). **Every** solution (not just the first, as in the author's script) satisfies the §2 structure,
and p∤k holds in all Type I solutions. Lifts (2),(3) are checked at **actual** prime powers `P=p^{1+ord}`, `p^{1+2ord}` (only when
the period is ≤40, for runtime) for identity, sector valuations, exact valuation j of the pole-share sum, `max u=O(P)`, distance `Θ(1/P)`.
**Control (nontriviality of the Vieta lemma):** for h=5 the conclusion is false, e.g. `5/7=1/2+1/5+1/70`
(z=10, `5z−1=7²`), also p=47. So the hypothesis 4|h really is used. No failures for h=6,7,9,10,12 among the first 40 primes.
Command: `ulimit -v 2000000; timeout 600 uv run --offline --no-project python data/z108/xreview/REVIEW_GEOM_OPUS_replay.py 300` (0.4 s).

**R1.3 Vojta part (§§3–4) — no gap found.** Checked: K_X+D∼0 on Bl₃ℙ² (D_i=H−E_i), the affine surface `Σu_iu_j=hu₁u₂u₃`; the truncated
count charges p once, which is exactly what makes (4) bite (an untruncated N would charge jlog p=H₀ and give nothing);
`K'+D'=E` for the reduced inverse image after blowing up a smooth point of D₃ (`π*D₃=D̃₃+E`); the moving version
`K'+D'=E+pr₂*K_{ℙ¹}` and SNC at the vertices (local charts checked); `λ_{E,∞}=−log dist(x,centre)+O(1)≥δH₀`. In §4: (5) by RR on the
generic fibre; both sections in the image by the height-of-a-nonzero-rational argument at ∞ and at p; ℙ¹ with exactly two
rational punctures; `l=d` from p, `r≤d` from the real place plus the **height ceiling**; irreducibility of `1+CT^d` from
`v_p(C)≡−1 (mod d)` (uses `d|j−1`); `AB|1+CT^d` with deg A=deg B forces A,B constant. Correct.

**R1.4 Dependencies and controls (should be stated; minor).**
* (4) is Vojta's *general abc* (truncated, rational points) conjecture; it implies abc. Family 383 Thm A is a publisher claim; the local
  `D/news/mitvojta` page shows 8 kernel passes and a comparator FAIL on an auxiliary proof term. CONDITIONAL is the correct label;
  nobody here checked that the Lean challenge statement specializes to (4) as used (rational points, big H, reduced SNC, `N^{(1)}`).
* In the **fixed-target** case (B) and in the fixed-delay relative-dimension-1 case, the curve step is classical **Siegel**
  (S-integral points on an affine curve with 2g−2+r>0), not (4). (4) is genuinely needed only for the surface/threefold exceptional
  sets and the relative (moving-target, nonlacunary) curves. Worth one sentence.
* The height ceiling `max u_i≤P^{1+o(1)}` is load-bearing (`r≤d`); the exact-sector condition (p∤k) is load-bearing (irreducibility
  uses the exact pole order); `j→1` mod d is load-bearing; §5 shows the phase is necessary.

**R1.5 Is it a genuinely new natural principle? No.** A at δ=2/3 is *elementarily* equivalent to E(h,p): it just says that the classical
Type I/II parametric families (cf. Elsholtz–Tao) have members at `p^j` with small parameters at the right phase, i.e. a re-encoding,
refining `GEOMETRY_ES.md` §4.2 (S-integral points `p^{−k}U_{p^k}`). The Vojta content is **rigidity** (non-existence of non-lift
approximants), the same direction as the existing abc/Vojta "excluding deep hits" uses (`notes/z99/LIT_UPDATE.md` §1); no recognized
conjecture supplies the existence half, as the note itself says. Hence R1's TARGET triage was wrong. (R2 fixed this.)

## R2 addendum (Dec 15, final e53404b08)

**R2.1 Pair theorem, forward directions — correct.** Fixed delay: the same lift at j and j+m, m a period. Nonlacunary:
`j_n=1+M_n⌊n²/M_n⌋∈(n²−n+1,n²+1]` is strictly increasing, `j_{n+1}/j_n→1`, `M_n|j_n−1` with `M_n` factorial ⇒ profinite convergence. ✓

**R2.2 Reverse directions, one-pole reductions — correct.** One-pole first rows: by η the integer reciprocal among t₁,t₂ is bounded,
hence fixed on a subsequence; if the pole were third, t₃ would be fixed although `v_p(t₃)=j` → contradiction; then §2 specializes with
M=ha−1 fixed. One-pole second row only: its third share is `O(P_s^{−1})`, so the first row approaches a **fixed rational** edge point at
rate `P_j^{−δ}` with j→1 ⇒ B (conditional on (4) for δ≤1/2). ✓

**R2.3 Repulsion (§§9–10) — correct conditional on (4).** Checked:
* (9) `|ord_ℓ r|≤ord_ℓN₁+ord_ℓN₂` from `AB|N₁`, `A'B'|N₂`, coprimality; `ord_p r=0`.
* `c₁=k₁`, `c₂=k₂p^{s−j}` distinct (p∤c₁, p|c₂); heights o(H₀) **exactly because** `s−j=o(j)` (nonlacunary) or m fixed.
* x transcendental over the parameter field (root height bound) ⇒ relative dimension 1 or 2.
* Integrality: if `ord_ℓ r>0` then `ord_ℓ r≤ord_ℓ z` puts the lift in the chart `z=r·z'` of `Bl_{(0,0)}`, which misses the strict transform of `r=0`; same at ∞; x is an ℓ-unit for ℓ≠p. So `N^{(1)}(D)=O(1)`. ✓
* (10) via generators `1/x, r−1` at the real place. ✓
* (11), checked case by case on a horizontal prime divisor Γ (over the generic point of B₀, where `K_W=π*K_{B₀}+K_{W/B₀}`):
  (i) x zero/pole: Γ⊂D, wedge of dlogs has at most a simple pole; (ii) x=∞, r≡1 on Γ: `dlog r=d(r−1)/r` gives order ≥e−1, plus 1 from D,
  ≥`min(ord 1/x, ord(r−1))`=mult F; (iii) r zero/pole off D: the lift lies in E over (0,0)/(0,∞), so z=0, some `1+c_ix=0`, and
  `dlog x≡((1+c_ix)/(c_ix))dlog(1+c_ix)` modulo base forms (dc_i∧ω_B=0) cancels the pole; (iv) else regular. Vertical deficit cleared by
  a base divisor of height o(H₀). Contradiction with (4)+(10). ✓
* Relative dimension 1: (5) ⇒ ℙ¹ with exactly the zero and pole of x, `x=αT^d`; r supported on {0,∞}∪{N₁=0}∪{N₂=0} by the strict-transform
  condition. `ord_p(c₁αT_i^d)=j≡1 (mod d)` ⇒ N₁ irreducible over ℚ (and N₂ in the nonlacunary case); hence `r=γT^aN₁^bN₂^c` with bounded
  exponents (unique factorization over ℚ after specialization, even if N_i factor over the function field). `a=0` from `ord_p T_i→∞`,
  `ord_p γ=o(j)`. (13): with `G=gcd(N₁,N₂)|c₂−c₁` and `min(n₁,n₂)≤ord_ℓG`, the case split gives
  `Σ_ℓ|ord_ℓ(v/N₁^b)|log ℓ≤2h(γ)+O(log G)=o(H₀)`; since `v≍1`, `log N₁∼H₀`, b=0, symmetrically c=0, then `h(r)=o(H₀)` and power-closeness ⇒ r=1. ✓
* Fixed delay with possibly reducible N₂: Q has fixed coefficients, `ord_ℓT_i` fixed for ℓ≠p, so `|ord_ℓQ(T_i)|≤Cn₂+O_ℓ(1)` on finitely many
  exceptional ℓ; G bounded ⇒ `h(v)=O(1)` ⇒ finitely many first ratios; Northcott + rerun on a subsequence with `h(v)→∞` closes the
  "eventually finite" quantifier. Constant ratio with k bounded and j→1 ⇒ §2/(3) at p. ✓
* Here too the fixed-delay relative-dimension-1 case is a single curve W, so (5) is Siegel; (4) is needed for the surface step and for the nonlacunary family.

**R2.4 Sharpness (§11) — correct modulo the stated GRH input.** Checked: k odd with `kp≡−1 (mod h)`; `ℓ_i≡−1 (mod 4k)` ⇒ `k|A+B` and
`(−k/ℓ_i)=−(k/ℓ_i)=−1` (Jacobi reciprocity with `(ℓ−1)/2` odd), so the required exponent of the primitive root p is **odd**; `(p/ℓ_i)=−1`
via `r₀` (2 works for p=5 and p=7); `p∤A+B` since `r₀(r₀+1)≢0`; CRT compatibility (all conditions agree mod 2, the `s_i=(ℓ_i−1)/2` are odd,
pairwise coprime and coprime to M because `ℓ≢1 (mod q)` for all odd q≤T); `hAB|kP_j+1` needs j odd (`p²≡1 (mod 8)`), which is included.
Row (3): e, d p-units, exact sector, `u₃=(kP+1)/h=O(P)`. Baire: open dense per (p,h,n,R), radius `1/P_{2J}` covers the whole block, `P_J>(A+B)^n`
⇒ Liouville. Prime supply: excluding `ℓ≡1 (mod q)` for q≤T, Kummer degree `q(q−1)`, `K_q∩ℚ(ζ_D)=ℚ` for q>T, Hooley-type tail under GRH,
pair-coincidence counts `O(1/q²)` / `O((log Y)²/q²)` with total `O(1/T)+o(1)≪(log T)^{−3}`. Standard; I did not re-derive the discriminant bound.
**Consistency checks pass:** the target ξ is transcendental (so B, which needs an algebraic target, is not contradicted); rows inside a block
have the **same** ratio A:B (so r=1, consistent with repulsion); a chain moving between blocks must change ratio, so under (4) the inter-block
gaps are necessarily lacunary, exactly as the note says; the construction never meets the A-net (it would force `ℓ_i|kp+1`).

## MUST / SHOULD fixes (none blocking)

1. SHOULD (precision): state in §3/§8 that (4) = Vojta's general abc conjecture for rational points (implies abc); the family-383 Lean
   claim is **not** adopted, and its statement match was not audited.
2. SHOULD (dependency hygiene): say that the curve steps for a fixed target (B) and for fixed delay at relative dimension 1 are Siegel's
   theorem; (4) is used for the surface/threefold exceptional sets, the moving-target net A and the nonlacunary family.
3. SHOULD (credit/positioning): note that the δ>1/2 equivalence is a reformulation of the classical Type I/II parametric families at
   `P≡p` modulo their moduli (Elsholtz–Tao type), refining `GEOMETRY_ES.md` §4.2; the new content is (i) the Vieta lemma p∤k (needs 4|h;
   false for h=5, e.g. 5/7) and (ii) the conditional rigidity/repulsion and the §11 delay dichotomy.
4. OPTIONAL: the author script checks only the first solution per prime; the replay here covers every solution for p<300.

**Bottom line.** R1 and R2 are mathematically sound as written, at the labels CONDITIONAL on (4) (rigidity/reverse directions) and on GRH
for the Kummer fields (§11). Nothing here is progress toward ES itself: the sufficient side (A, B, fixed-delay pairs or nonlacunary chains) is
an existence statement that is no easier than ES(p), and §11 shows the natural weakening (diverging delay budget) fails at the actual 8/p
failures. Triage **METHOD-CX**, no STATUS row, FRONTIER §6 one-liner: "recurrence/approximation reformulations at p^j: any diverging delay
budget is already supplied (GRH) at 8/131, 8/241; fixed delay or nonlacunary recurrence is ⇔ ES(p) under Vojta; no existence mechanism."

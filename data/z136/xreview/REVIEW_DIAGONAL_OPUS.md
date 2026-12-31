# Hostile cross-lab review: z136 DIAGONAL (Opus, on `b94a66656`)

Reviewer: Claude Opus (side agent z136-rdiagonal). Object: `notes/z136/DIAGONAL.md` at `b94a66656` (Astra-authored). The
diff `fe0055107..b94a66656` adds only this note (212 lines). There are no scripts or data to audit.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3 or in the elementary identities of §§4–5. Every
deduction I checked line by line holds, including the sign, degenerate and exceptional cases. The fixes below are wording,
notation and label scope. **No CLAIMED proof of ES. No major flaw.** Triage BARRIER-SCOPED is acceptable; see T.

## 1. Coverage (what was and was not checked)

Checked by hand, line by line:
* **§1.** The circle normalisation by winding j. The p-valuation lemma, including the cases "none / all three / v_p ≥ 2" for
  *signed* solutions. Reduction to (2): μ_i, e_i, d_i′ (coprimality of m/(m,d) and d/(m,d)), pairwise coprime labels,
  `e_i ≡ 1 (4)`, `|e_i| | m`, and no `m<3`. The converse (2)⇒(1), which needs no coprimality. The ET bound: the II1 and I4
  translation into the z78 §6 table, and the impossibility of `p ≡ 1 mod 4uv`.
* **§2.** The literal/rigid/switched case tree is exhaustive: LLL is excluded by the signs, and the cases ≥2G, 1G+≥1S, SSS,
  GLL, LSS and LLS are each treated. I checked every bound: rigid `4Gb_jb_k ≤ m+1`; `b_k | e_ie_j−1` and its nonvanishing;
  the agreeing-source case `b_i ≤ 2m(m+1)`; the SSS case; GLL and the II2 translation `h=4xyd−1, p≡−4y²d (h)`; and LSS.
  In LSS I checked the pattern forcing, `z ≤ m²+1`, `y | l+t`, `x=1` and `x≥2`, and the exceptional `l=−t`: `v=1`,
  `4mGxz=p−1`, the identity `Kl/m=(1+z/y)(j+(l+1)/(p−1))` for both j, and `y ≤ (2mj+1)z ≤ 4mjz`. All final periods are
  `≤1000m⁶`. The sufficiency of (4) holds: sums, congruences, signs, p-freeness, `p∤z`.
* **§3.** In "−h→p": M>0, `s=(p+h)/A`, `(A,R)=1`, the I2 translation with period 4xyh, `Ad=(hl−1)y`, `Rd=hKx−my`, `d≥1`,
  `y ≤ hK/(4mG)`, `x ≤ my+hd`, `A ≤ 2mK²` (via `h²K²/(4mG)+h²K/m ≤ mK²/4+mK`) and `A ≪ mp^{2/3}`. In "−ph→1": for M>0
  the contradiction `j=h`. For M<0: `D ≡ −h (4Gx)`, the elimination `p=nA+t`, `Dt=4nGx²+1`, `A|ht+1`, `D ≤ 2mx/y`,
  `d ≤ m/G`, `D | nh²+4Gd²` (squaring `4Gxd ≡ h mod D`), `D ≤ 5m²`, `x ≤ 2m²`, `y ≤ 4m³`, and `z ≤ 6m³` (this uses
  `Dy ≤ 2mx`, not `D ≤ 5m²`). The period `4yz ≤ 96m⁶`.
* **§3.1.** The ≥2 nonliteral slots in every short case. A rigid slot forces `4f ≤ m+1`. The four representatives with
  `|e|<f` and their residues mod 4 (3,0,2,3) for f≡−1 (24). The −ph, M<0 size exclusion `p ≤ 48m⁷+1`.
* **§4.** The identities and interface bookkeeping in §§4.1–4.2:
  * (5) is consistent with MESHES (2), and d<e<s₁ is possible.
  * The enlarged f-free ET list touches no pin. MESHES step 3 "only f-multiples are in D,P" survives.
  * 16 mod 25 is compatible with 840 and is a square unit; relative mass 1/5.
  * The q-pin solution `x,c₀x,pc₀x/q` holds, with denominator `(p+3)/4`.
  * In (7)–(8): the class count (one class per choice, since `(x,R)=(x,h)=1`), the ≤8 residues mod r, and `V ≫ t/W`.
    Also `r ≤ V^{1+o(1)}` from `a<d<e`, and the dyadic sum is `o(1)`.
  * The large-A deletion is `≪ W²L²(X/M₀^{1/3}+WX^{2/3})`, which is negligible because `ρ>s₁`.
  * The cost-f repair `m=h=f, x=3, y=2, G=1` works: `A=24`, `R=25f`, and the 24-, f- and 25-digits all hold.
* **§5.** The (9) specialisation, `(A,R)=1` (which needs `3∤y`), the explicit source and lifts, `K`, and `D(p)=3`. The
  sieve: no root mod 3, one root mod 2, ≤3 roots elsewhere, no fixed prime divisor (5 has 3 roots out of 5), dimension ≤3,
  and the error at level `q^{C/2}`. The y-pins are reduced classes on primes `>q`, disjoint from all cell primes.

Replayed (scratch `/tmp/diagrev.E4NcmL`, one process, `ulimit -v ≤ 3 GB`, each <10 s; code in the Appendix):
* **R1, exhaustive generator from (2).** Ordered pairwise-coprime labels ≤80, `G ≤ 6`, `m ∈ {3,6,7,9,11,12,15,21}` with
  both signs of M, all e-vectors with `|e_i| | m`, `e_i ≡ 1 (4)` and mixed signs, all r- and R-patterns, and p prime
  `≡1 (4)`. Each hit is converted by the converse into a genuine (X, M, Y). An independent analyser then re-derives
  r, d, μ, e, d′, L, b, G and K from (X, M, Y) alone. It asserts the following:
  * 4/p = ΣX⁻¹ and (1);
  * every item of (2);
  * the ET chart (II1/I4) at the same-output pair, and `p ≢ 1 mod 4uv`;
  * the case-specific bounds of §§2–3, including II2 at h (GLL), all of (3) and `A ≤ 2mK²` (LLS with r₃=1), and the
    M<0 bounds `D ≤ 5m²`, `x ≤ 2m²`, `y ≤ 4m³`, `z ≤ 6m³`, `p ≤ 48m⁷+1`, `4yz ≤ 96m⁶` (LLS with r₃=p);
  * `4uv ≤ 1000m⁶` in all other cases.

  Results:
  * With `p > 10m²`: 4,494 repairs (3,624 LLS, all in branch (3); 870 GLL, all II2-ok), 0 failures.
  * With labels ≤20 and `G ≤ 600`: 516 repairs, again only LLS and GLL, 0 failures.
  * With the `p>10m²` filter dropped, to exercise the other branches: 5,790 repairs, 0 failures. Every case occurs: GGG,
    GGL, GGS, GLS, GSS, SSS, LSS (24 of them in the exceptional `l=−t` subcase), and LLS with r₃=p, M<0 (96).
* **R2, independent direct search not using (2).** Signed solutions with `|X₁|,|X₂| ≤ 5000` (X₃ unbounded) at
  p ∈ {101, 229, 1201, 2089, 4561, 9001}: 372 triples. Repairs were tested straight from (1). None exist for M ∈ {±1,±2}.
  For `3 ≤ |M| ≤ 31` there are 17 repairs; the 3 with p>10m² pass the analyser (2 LLS-br3, 1 GLL). This is a small check.
* **R3, examples and constructions.**
  * p=68041 and p=274202041 are prime and ≡1 (840), 16 (25). The values of z and K match the note, and both pass the
    analyser as LLS-br3.
  * The §3.1 residues hold for the first 40 primes f≡−1 (24).
  * The cost-f construction works at actual primes `p≡1 (840)`, `16 (25)`, `−2/3 (f)`: f=23, 47, 71, 167 (p = 68041,
    63841, 68041, 93241).
  * The §5 cost-3 construction works at y=17, 23, 29, via the CRT prime. y=5 and y=11 are CRT-incompatible because
    5 | y(4y²+1), which the "no prime factor through q" condition correctly excludes.

**Not checked:**
* The MESHES §§2–3 internals. These are the fibre and safe path, BYPASS (10)–(13) for the *enlarged* f-free list, the
  local lemma, the square minorant and majorants, the clean-scale transfer, and (6). They were checked only at the
  interface: the claimed properties are the ones MESHES states and uses.
* The BYPASS §8 / BLIND §§2–3 conditioning argument for the fixed 25-digit (plausible, sketched in the note).
* That multiplying the minorant by the y-pin indicator preserves every MESHES §3 hypothesis. I checked disjointness of
  primes and the log moduli only.
* No asymptotic-scale numerics, no priority check, and no computation of D(p) at any prime (it is a minimum over
  infinitely many sources).

## 2. Substance: challenges raised and how they resolved

1. *Is (2) faithful to (1)? The reduced numerator of Mp/X might not be μr.* It is faithful: `m/(m,d)` and `d/(m,d)` are
   coprime prime by prime. The lift has the same reduced denominator, because adding an integer does not change it. R1
   re-derives this from (X,M,Y) on every instance.
2. *Signed p-valuation lemma.* "All three contain p" fails by `|Σ1/a_i| ≤ 3 < 4`, also with signs. Valuation ≥2 forces
   two equal valuations; the remaining term gives `0<|4X−p|<1`. This is correct. The wording "by size" should name the
   bound (fix 7).
3. *Case completeness of §2/§3.* The tree is exhaustive (LLL is impossible by the signs; GLL, LLS and LSS are the
   ≤1-nonliteral-or-two-switch cases; everything else has ≥1 G or 3 S). R1 hit every leaf with 0 failures.
4. *The exceptional `l=−t` step is the most delicate one.* It needs K integral (winding), `l ≤ m`, and `p>10m²` for
   `(l+1)/(p−1)<1/(2m)`. The derived bound is in fact `y ≤ (2mj+1)z`, stronger than stated. R1 found 24 such instances,
   all consistent.
5. *Does §3.1 also cover the period-4yz case of "−ph→1, M<0"?* It does not need to: that case is killed by size,
   `p ≤ 48m⁷+1`. The GLL period h is f-free because `h ≤ m < f`. Correct.
6. *In §4.2, could a cost-m repair with m<f evade both the T-list and the probes?* By the Proposition and §3.1 every such
   repair falls into one of three classes:
   * an f-free period `≤1000f⁶<T` (excluded by the enlarged list);
   * branch (3) with `A<f` (the period 4xyh is f-smooth and `<p`, so it is excluded by P_ET=f; it is also inside the
     enlarged T-list);
   * branch (3) with `f≤A≤M₀^{1/3}` (probes), or with `A>M₀^{1/3}` (absolute deletion).

   That is exhaustive.
7. *Matched minima in the small-cost population.* The cost-3 repair is itself an I2 hit of period `12y`, with
   `P⁺ > q > f`. So `H_ES = P_ET = f` is not contradicted, and the y-pins live on primes `>q`, disjoint from every
   small-list and probe prime. The q-pin hit has `P⁺ = q`. Consistent.
8. *The 25-digit.* It is forced: with the f-pin, `y/x ≡ 2/3 (f)` makes (x,y)=(3,2), A=24, R=25f the natural minimal
   choice. 16 mod 25 is a square unit, so no square-class ET atom becomes deterministic. Acceptable as sketched.
9. *Significance (challenge).* The Proposition shows that a cost-m diagonal repair **is** an ET-menu hit:
   * II1/I4/II2 at a period ≤1000m⁶; or
   * I2 at 4xyh together with one extra residue test mod R (branch (3)); or
   * impossible, or bounded by size (−ph→1).

   So the operation is subsumed by the z78 seven-chart menu. Its cost is not controlled by the small digits or by the
   two search minima, which is the content of the Theorem, and this is expected once the reduction is seen. R1/R2
   suggest something stronger at `p > 10m²`: every repair found lies in GLL or LLS, never in the other branches. I did not
   prove this; it only matters for presentation. The note should state the subsumption explicitly (fix 5), because it is
   the root cause for triage.

## 3. Required fixes (by location)

1. **§2, "One literal, two switched", x≥2:** "`y|l+t` by `(y,z)=1`" should read "by `(x,y)=1`". The step is
   `z≡lx mod y`, so `y | x(t+l)`.
2. **§2, the agreeing-source case and the LSS nonvanishing:** the stated reason "impossible as `|eᵢ|` divides m and `rᵢ`
   is odd" should be "impossible since `nᵢ=eᵢrᵢ` is odd (`eᵢ≡1 mod 4`, `rᵢ∈{1,p}`)". Divisibility by m plays no role.
3. **Notation (§§1–4):** rename the overloaded symbols.
   * d is used for d_i, for II2's d, for `sx−mz` and for `(D+h)/(4Gx)`.
   * n is used for n_i, for `m/h` and for the probe modulus.
   * t is used for a signed e and for `p−nA`.
   * R is used for R_i and for `mA+h`.
   * L is used for the lcm and for log X.
   * f is used for the endpoint prime and for the z78 I2/II2 parameter.

   At minimum add a sentence where each is reused.
4. **§0 Label:** say that §4 **re-runs MESHES A's construction with modifications** argued at interface level, not
   re-derived. The modifications are the enlarged f-free ET list through T, the fixed 25-digit via BYPASS §8 and BLIND
   §§2–3, the q-pin, the §4.2 probes, and the §5 y-pin indicator multiplied into the minorant. Also note that MESHES itself
   is internal-only, with its review fixes not separately audited.
5. **§2 (or §0 Scope), state the corollary explicitly:** "every cost-m repair at `p>10m²` yields a z78 §6 chart hit
   (II1/I4/II2 with period `≤1000m⁶`, or I2 with period `4xyh ≤ Am` plus the residue test mod `R=mA+h`)". This is the
   root cause of the barrier and makes clear that no new search power is claimed.
6. **§0 Result and §4:** "same small prime digits" should say exactly what is common, namely the same residue mod every
   prime `≤(log 2X)^{3κ}`. In fact the whole fixed fibre Q is common, because the same path and digits are used.
7. **§1:** "None and all are impossible by clearing and size" should name the bound: the signed sum of three reciprocals
   of nonzero integers has absolute value ≤3<4.
8. *(Optional)* **§4.2:** remark that the `A<f` case also lies in the enlarged T-list (`4xyh ≤ fW < T`, f-free). The
   exclusion then does not need P_ET.
9. *(Optional)* **§2:** the exceptional-case bound can be stated as `y ≤ (2mj+1)z`. Also, the hypothesis `(x,y)=1` in the
   sufficiency of (4) is not needed.

## 4. Triage and master-file advice

* **T: BARRIER-SCOPED** (or METHOD-CX) is acceptable. NULL would also be defensible given 2.9.
* **STATUS delta: none.** Agreed: a number theorist reading only STATUS would miss nothing.
* **FRONTIER §6:** one line, **merged** with the existing signed/circle-repair dead ends (z92 ADVERSE §§1,6,
  SIGNED_REFACTOR §§1–2, z96 SIGNS §§7–8). Root cause: "common-multiplier sign repair re-encodes ET charts, (3) = I2 plus
  one extra test; cost is not controlled by digits or search minima (z136 DIAGONAL)".
* Label after the fixes: PROVED rel. MESHES A's construction (interface-level modifications) + ET table + fundamental
  lemma. §§1–3 are elementary (PROVED rel. the ET dictionary), and this review confirms them.
* Falsifier screens F1–F4 are adequate. The F2 remark (mod 4, not mod 8) is correct for (9).

## Appendix: replay code (scratch, not committed elsewhere)

`gen.c` (R1 generator; `./gen BL GMAX`, with variants changing the p-filter and the m-list). It loops over m and the sign
of M; ordered pairwise-coprime `(x,y,z) ≤ BL`; `G ≤ GMAX`; e-vectors of signed divisors of m that are `≡1 (4)` with mixed
signs; and r-bitmasks 1..6. For each it solves `p·Sp = 4MGB − S1`, filters `p` prime `≡1 (4)` and `>10m²`, and prints
every R-bitmask satisfying `n_i ≡ R_i (mod 4G b_j b_k)`.

`ana.py` (R1/R2/R3 analyser), core logic. It builds X and Y by the converse, `X_i=(M/e_i)(p/r_i)L/b_i` and
`Y_i=(p/R_i)L/b_i`. Then, **from (X,M,Y) only**, it:
* asserts `Σ1/X=4/p`, mixed signs, and `Mp/X_i − p/Y_i ∈ 4ℤ`;
* recomputes `r_i,d_i,μ_i,e_i,d_i′,R_i,L,b_i,G,K` and asserts every item of (2);
* finds the same-output pair, asserts II1/I4, `w|u+v` and `p≢1 (4uv)`;
* classifies the slots L/G/S and asserts the case bounds listed in §1 R1 above (GLL: II2 at h; LLS r₃=1: (3), I2,
  `A≤2mK²`, `K=m+(p+h)/A`; LLS r₃=p: M<0, the D,x,y,z,p bounds; else `4uv≤1000m⁶` plus the rigid, SSS and LSS label
  bounds, including the `l=−t` bound).

`direct.py` (R2): a numpy enumeration of signed `4/p` triples, with repairs tested straight from (1) by checking
`n ≡ R mod 4d′`, `R∈{1,p}`. `ex.py` (R3): the examples, the §3.1 residues, the cost-f and cost-3 constructions (sympy
primality).

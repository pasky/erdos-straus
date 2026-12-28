# REVIEW_FUSION_OPUSC — hostile cross-model review of FUSION round two (§§8–9)

Reviewer: Claude Opus (Pi side agent z122-rfusionc), reviewing Astra (GPT) work.
Object: `notes/z122/FUSION.md` at `23036d57e` (branch `side-agent/z122-fusion`).
Scope: the second-round diff `ba4a99d0c..23036d57e`, which adds the §0 "Round two" line, the updated Label/Scope/Review/Triage
lines, the extended F1–F4 screen rows, §8 (including §8.1 and the extraction (10)) and §9 (including §§9.1–9.2 and "Remaining
direction"). §§1–7 are taken as stated in the earlier report `REVIEW_FUSION_OPUS.md`. I checked them only where §§8–9 interface
with them (the §4.2 alphabet, (4), the §1 variants and the bracket conventions).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §8 or §9. Every algebraic identity checks out symbolically,
and I re-derived every size estimate and counting step by hand. The headline exponent `X^.981` is correct: it comes out as
`.98019` and `.98012`. The required fixes concern labels, scope wording, a dangling link, notation collisions and one sentence
that is slightly wrong but repaired in place. There is no CLAIMED proof and no major flaw.
Triage: **BARRIER-SCOPED**, as proposed: one FRONTIER §6 line, merged with the FUSION §§1–3 line. STATUS delta: none (agree).

## 1. What was checked, and how

### 1.1 Symbolic replay (sympy, exact; `uv run --offline --no-project --with sympy`, `ulimit -v 4000000`, under 1 s)
I used the bracket `[a,t;v,b]` ↔ `[[a,t],[P v,b]]` with `P=4p`, which reproduces PIVOT's product and determinant `ab−Ptv`. I
imposed `det W=1` by `b=(1+PTV)/a` and set `μC := B adj(W) A`. All of the following came out **identically zero**:

* the cross slots `x, y, z, m` as displayed in §8.1;
* (11), both identities;
* `c v_A=q_A y+μ v_C`, `d t_A=Q_A x+μ t_C`, `v_B f=μ v_C−Q_B m`, `t_B g=μ t_C−q_B z`;
* (12), both equations;
* the alignment identities `v_A Q_C−Q_A v_C=(r_A/μ)y` and `q_B v_C−v_B q_C=(r_B/μ)m`;
* the §9 ratio identity `t_A q_C−q_A t_C=(r_A/μ)x`. The third ratio identity is trivial and was checked by hand;
* (18);
* `det(μC)=r_A r_B`;
* the anti-automorphism property of `φ:[a,T;V,b]↦[b,T;V,a]`, `φ(XY)=φ(Y)φ(X)`.

### 1.2 Toy replay of the converse of (10) (exact integers, sizes **not** in (6))
At `p=29` there are 21 instances with A a positive row atom, `4v_A|q_A+1`, `r_A|t_A`, B a `v=1` row atom and
`C=B diag(1,r_A)` a row atom. In every one, `A C⁻¹ B` is an integral positive terminal with `4V|a+1`. Example:
`A=(39,5,1,15)`, `B=(19,1,1,7)`, `C=(19,5,1,35)`, `W=(39,1,1,3)`. This only shows that the mechanism is non-vacuous. The
asymptotic size claims cannot be tested numerically, since `H=p^.00001`.

### 1.3 By-hand line checks (no computation)

**Primitivity and μ.** The proof that μ is integral, `μ|r_A,r_B` and `μ²r_C=r_A r_B` is sound. Primitivity of `B adj(W)`
holds because multiplying by W returns B, which is primitive, and bracket multiplication is integer-bilinear in bracket entries.

**Equivalence with (8).** "Every product projectively equal to W in the indicated order" is equivalent to (8), as claimed.
Any three-letter word XYZ is covered because the adjugate of a letter is a §1 variant, so one may take `C=Y⁻¹`.

**Zero forces its mate.** I checked all four cases in (6). For example, `x=0` gives `q_A y t_C=RHS=O(p^.48992)`, while
`q_A≥p^.49` in either orientation.

**The diagonal matrix D.** The construction of D is correct: `x=y=0` gives `D=adj(W adj B)`, and `B=DW` follows from
`adj adj=id`. `μ|t_Bv_B` follows prime by prime from `(D₁₁,D₂₂)=1`, which gives `|μ|≤H²`.

**(13).** `m=V·(odd)−v_A` holds because q_A is odd in either orientation. Then `V≤|m|+H`, and the division yields
`|m|,|y|≤3MH²` and `V≤4MH²`.

**Alignment.** The alignment step (all small diagonals on the same side) holds for every transverse product, not only those with
small μ, since `(r_A/μ)|y|≤3r_AH²`.

**Terminal branch.** The bound `T≤|x|+H` uses `x=T·(odd)+t_B`. Then `|x|,|z|≤3MH²` and
`max(|x|,|y|)H≤p^(.0199+.00003)=o(p^.02)`. The third term is at most `p^(.4899+.0199+.00004)=p^.50984`.

**One-tie branch.** `a≪Vq_A` and `b≪VQ_B` hold because `|m|,|y|≪p^.01` is far below `q_A`. `T≪Vq_AQ_B/p≪VH²` uses
`q_AQ_B≪pH²` from the alignment. Then `|x|,|z|≪M²H⁵`, and the third term is at most `p^.50977`. The note's inequality
`.49−.0001+.0198+7·.00001<.51` is right.

**(10).** I checked all of it: the second alternative is impossible by row primitivity, `D₁₁` is odd and at most 2, and
`D₂₂=r_A`. The converse `r_A|Q_A` uses `(q_A,t_A)=1`. The extra tie comes from `4t_A|q_A+1`.

**Manufacturing.** The §4.2 scale pair at `λ=r_A` is legitimate. One point the note leaves implicit: §4.2 requires
`λ≡1 mod 4`, and this holds automatically because every positive row atom has `r≡q Q≡1 mod 4` (fix F3). The factor
`λ r_B≍q p^−ρ` is up to 16 times larger than allowed, so the stated "reduce rounding excesses by a fixed factor" is needed and
sufficient.

**§9 μ range for r ≥ p^.48.** `X^.23≤M≤X^.26` is correct: `M²≥p^.96/(10Hp^.49)` and `M²≤100H²p^.5`. The right sides of
(12) are `o(X^.49)`, so any zero forces (9) and hence `M≤H²`, a contradiction. Transversality is therefore automatic, as claimed.

**φ-reduction.** φ composed with (8) gives `μφ(C)=φ(A) adj(φW) φ(B)`, so A and B exchange roles. φ of a letter is the diagonal
swap, which stays in (14). (7) is preserved, and for (15) n and h are interchanged.

**(16) for (15).** Write `x=(q_B−4St_B)T+t_B(4h+1)`. In the case `n≥2H` we have `T≥2H(4h+1)`. In the case `n<2H`, multiplying
by `4n+1` and using `(4n+1)(4h+1)=4T+1` gives an odd multiple of T plus `t_B`. Both are correct, and the analogous case split
works for z with h.

**(17).** `|x|≪X^−.02H³|y|`, `|m|≪X^−.02H³|z|`, `T≪X^.47H⁷`, `V≪X^.47H⁶`, `a≪X^.49V` and `b≪X^.51H²V` are all
correct. As a cross-check, `T≥1` forces `M≫X^.02/H⁶`, which is consistent with the §8 thresholds.

**Ratio test.** Each left-hand term is at least `X^.49/H` and each right side is at most `X^.47H⁶`. This gives relative error
`X^−.02H⁷`, absorbed by `δ=X^−.02H⁸`. λ is positive automatically because the slots of each letter share a sign.

**§9.1 off-ray.** I re-derived the l-count `O(δH³i)` (see fix F5 for the wording). For terminals `a≡−1 mod 4L` with
`L=lcm(T,V)=eil`. The bounds `j≪X^.49/i` and `k≪X^.51H²/i` are independent of e, and `p=4iljk−(j+k)/e`, so e costs
`τ(j+k)`. For (15), `e|(n,h)` follows from the compatibility of `a≡−1 (4V)` with `a≡−(4h+1) (4T)` modulo 4e, and likewise
for b. The sum `Σ_{n,h}Σ_{e|(n,h)}1/i≪log³X` is correct.

**§9.2 exact ray.** Each step checks:

* Step 1 gives `O(HR/V)`.
* Step 2's congruence for μ is correct once x is reduced modulo T. The congruence is solvable only for some z, which is
  harmless.
* Step 3 also checks: `(m,V)|v_A`, the gcd is at most `4H²(m,z)`, and (18) solves for b because `t_A m≠0`.
* `Σ_{|z|~S}(m,z)≪Sτ(m)`.
* Product per `(T,V)`: `(HR/V)·(NH²/S)·(X^.49H/N)·(X^.49H²/R)·S·X^o(1) = X^(.98+o(1))H⁶/V`. M does cancel. Summing over
  e (`Σ1/(el)≪log X`), the dyads and `O(H⁶)` slot choices gives `X^(.98+o(1))H¹²`.

**Exponent.** The off-ray total is `X·H¹¹·δ=X^(1−.02+19·.00001)=X^.98019`, and the exact ray gives `X^.98012`. Both are below
`X^.981`, and `X^o(1)` is absorbed. **The X^.981 claim is correct.**

**Off-ray vs exact ray.** The split is genuine and necessary. On the ray, i and l are fixed while e is free, so the off-ray
`(i,l,j,k)` count would give about X. The content-charging argument of §9.2 is what saves it, and it uses only (13), (16),
(17) and (18), not the ratio test.

**Earlier generating alphabet.** The §4.2 starts lie in (14) with `r≥p^.48`:

* scale starts have `t=λ≤p^η=H`, with `η=.00001` exactly matching H's exponent, and `r≍qp^−ρ/λ≥p^.4799`;
* the second scale start has `λr≍qp^−ρ`;
* the `M_i` have `r≍qp^−ρ`;
* `B=[q,2N;1,2Q+1]` has `t=8` and `r'=2r+q≤6p^.49`.

Bullet 2 of §9 therefore applies to the raw alphabet. There is no contradiction with the §6 theorem: §6 uses `O_C(1)` letters,
far more than three. §9 rules out exactly three raw letters, and the note says so ("no exclusion for longer products").

**THREE inclusion.** At `3c0957305`, THREE (2) gives `t=4nh+n+h`, `q≡−(4h+1)` and `Q≡−(4n+1) mod 4t`, and §1 gives
`q=4vw−1`. So `W=[q,t;v,Q]` satisfies (7) and (15), as claimed.

**"Remaining direction".** I checked `(U(j)L(k))⁻¹=[1,−j;−k,1+4pjk]`. A lone `U(j)` gives `μv_C=0`, hence `my=−v_Av_B` and
`V≤2H²`, as stated.

### 1.4 Not checked
* §§1–7: not re-proved. In particular I did not re-check the supply (GRH and discrepancy) inputs that the §8 manufacturing
  sentence relies on.
* PIVOT, REM and UNWIND themselves: not checked.
* THREE: only its (1)–(2) and §1 definitions, for the (15) inclusion.
* The density of hard primes in APs: taken as standard PNT.
* No large-scale numerics, which would be meaningless at `H=p^.00001`.

## 2. Critique and challenges

**C1. The coverage seam between §8 and §9 is not stated.**
* Within (6), §8 and §9 together do give a clean dichotomy: every three-letter product equal to a terminal or a (15) target is
  either the diagonal cancellation (9), or transverse, and transverse hits occur at `O(X^.981)` inputs.
* In the larger (14), a *partial* cancellation is analysed nowhere. That is a product with some letter of defect below
  `p^.48`, some above `p^.4899`, and exactly one zero among `(x,y)` or `(m,z)`. With such defects the zero-forces-mate argument
  fails, because the right sides of (12) can reach `X^.49H³`.
* Bullet 1 excludes these products by definition (transverse), so nothing false is stated. But §0's phrase "all transverse
  projective three-letter payments" invites the reader to drop "transverse". This is fix F2.

**C2. "Payments" in §0 means only terminals or (15) targets.** It does not cover general one-sided (7) contacts, and §9 does not
count those (only §8 treats them, for `|μ|≤p^.0099`). This is fix F2.

**C3. Label scope.**
* §0 labels §§7–9 "PROVED (elementary identities and divisor bounds)". That is right for the theorems.
* The §8 sentence "B and C really can be manufactured at this p by the §4.2 scale pair" is instead PROVED only relative to the
  §4.2 inputs (UNWIND §12 discrepancy, signs from GRH).
* Likewise bullet 2's "This includes the raw alphabet" is unconditional as an inclusion, but the *existence* of that alphabet at
  every hard p is conditional.

This is fix F1.

**C4. Significance (debate).**
* §9 is a genuine and non-trivial sparseness result: content-charging on the exact ray is a real argument, not a restatement.
* It is nonetheless orthogonal to the §6 obstruction. §6 already shows that the gap is *which* `O(1)`-length word to take, not
  whether short words in a fixed tiny length exist. "Three raw letters fail for almost all p" therefore does not narrow the
  bounded-generation route; it only rules out the shortest candidate bridge.
* Triage BARRIER-SCOPED / NULL-for-ES is right. It should not be promoted as BARRIER-BROAD, because the barrier is word-length
  specific and the note itself points to two-shear middles escaping it.

**C5. Falsifiers.**
* The F1–F4 rows added for §§8–9 are accurate. The §9 bound needs no sign, and the count over integers is an upper bound only,
  so it cannot conflict with composite zeros (F3) or with restricted-family zeros (F4).
* Nothing in §§8–9 implies a solution anywhere, so the odd-square and 8/131 screens are vacuous for these sections, as stated.

**C6. Two-letter and one-letter words** are outside §§8–9. (8) needs three letters. The note never claims otherwise, but
"three raw starts ... do not suffice" should say "exactly three". Shorter words fall under the §4 binary and one-letter
exclusions for good starts, which do not cover arbitrary letters of (14).

## 3. Required fixes (by location)

* **F1 (§0 Label).** Restrict "§§1,7–9 PROVED (elementary …)" to the theorems, and add: "the manufacturing remark after (10) and
  the existence of the §4.2 alphabet in §9 bullet 2 are relative to the §§4–6 inputs".
* **F2 (§0 Round two, §9 bullet 1).** Replace "all transverse projective three-letter payments" with "all transverse projective
  three-letter products equal to a positive terminal or a (15) target". Add one scope sentence:
  * "Within (6), combined with §8, every such product is (9) or transverse."
  * "In (14) outside (6), partial (single-zero) cancellations with some defect `<p^.48` are not analysed."
* **F3 (§8, extraction paragraph).** Note that `λ=r_A≡1 mod 4` holds automatically, as required by §4.2, since `r≡qQ≡1 mod 4`
  for positive row atoms.
* **F4 (THREE link).** `[THREE](THREE.md)` is dangling at `23036d57e`: `notes/z122/THREE.md` exists only on
  `side-agent/z122-three` (`3c0957305`) and is not an ancestor. Either merge THREE first or make the reference explicit as a
  commit pin until then.
* **F5 (§9.1, first sentence).** "a distinct integer l in it is at distance at least 1/H³ from i/λ" is wrong as written. The
  correct statement is `|i−λl|≥1/H³`, i.e. distance at least `1/(H³λ)` from `i/λ`. The following "Equivalently …" sentence
  states it correctly, so delete or reword the first.
* **F6 (notation, §§8–9).** Disambiguate the reused symbols:
  * `H=p^.00001` clashes with §2–3's `H=log p`. This one is required: both appear in the same note, and the proof of §2 cites
    `H^600` margins.
  * Less critical: §9.2's dyad `S` against (15)'s `a=4ST−…` and THREE's S; `L=eil` against `L_i` and `L(x)`; and the reuse of
    `δ` and `λ` from §§2–4.
* **F7 (§0 Review line).** Replace "§§8–9: none" with this report and its verdict once the fixes are applied.
* **F8 (§9 bullet 2, wording).** Write "three raw starts (words of length exactly three)".

Optional: in §9 state the two final exponents, `.98019` (off-ray) and `.98012` (exact ray), so that the `.981` margin is visible.

## 4. Appendix: replay script (identities)
```python
import sympy as sp
P=sp.Symbol('P'); M=lambda a,t,v,b: sp.Matrix([[a,t],[P*v,b]])
br=lambda X:(X[0,0],X[0,1],sp.cancel(X[1,0]/P),X[1,1])
qA,tA,vA,QA,qB,tB,vB,QB,a,T,V,mu=sp.symbols('qA tA vA QA qB tB vB QB a T V mu')
b=(1+P*T*V)/a; A=M(qA,tA,vA,QA); B=M(qB,tB,vB,QB); W=M(a,T,V,b)
rA,rB=A.det(),B.det(); qC,tC,vC,QC=[sp.simplify(e)/mu for e in br(B*W.adjugate()*A)]
c,x,y,d=br(W*B.adjugate()); f,z,m,g=br(W.adjugate()*A)
# each of the following simplifies to 0:
#  m*y-(mu*vC*V-vA*vB), z*x-(mu*tC*T-tA*tB),
#  QA*x*vC+qA*y*tC+(rA/mu)*x*y-((rB/mu)*tA*vA-mu*tC*vC),
#  QB*m*tC+qB*z*vC-(rB/mu)*m*z-(mu*tC*vC-(rA/mu)*tB*vB),
#  vA*QC-QA*vC-(rA/mu)*y, qB*vC-vB*qC-(rB/mu)*m, tA*qC-qA*tC-(rA/mu)*x,
#  rA*T*V-(tA*vA+m*z-a*vA*z-b*tA*m)
```

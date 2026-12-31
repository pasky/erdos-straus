# Hostile cross-lab review (Opus) of z136 THROAT at a3a0aa944

Object: `git show a3a0aa944:notes/z136/THROAT.md` (166 lines). The commit range fe0055107..a3a0aa944 contains no scripts or data
for THROAT, only the note; the other two files are z135 reviews.
Compared against: `notes/z108/FIBRE.md` (audit of Hu §§1–7), `notes/z108/REFINE.md` §2, `notes/z112/RAW.md` §14,
`notes/z113/HSUPPLY.md` §§1,8, `notes/z84/CAP_TO_ZERO.md` §§1,3, `notes/z128/OVERFLOW.md` §1, STATUS §1B (all-numerators row).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in §§1–5. The fixes are about presentation and scope.
**Triage:** RECORD (CONDITIONAL, upper side, repository comparison only) is acceptable. The increment is real but modest, and it
belongs inside the existing §1B conditional upper-side row, not in a new row. No CLAIMED proof; ES remains open.

## 1. Is there an actual increment over Hu / REFINE?

* Hu Thm 2.2 (FIBRE §1) counts *S-integral* points of `U_k`. REFINE §2 extends this to packets with `D|gcd(x,y)`, at unrestricted
  height, by a rank-one array that reduces to Hu.
* THROAT counts rational triples that need not be S-integral: either all pair products are S-integral (M), or `x,y,xyz` are (L).
  I tried to reduce M to Hu's `U_k`. With `a=yz` and `s=a+b+c=xyz`, the identity becomes `1=s/(bc)+s/(ac)+s/(ab)`, and its terms
  are not S-integral reciprocals. I found no such reduction (nor did I find one for L).
* A direct use of Hu on the unweighted orbit problem goes through `(4x−p)/x²=1/y+1/z` (HSUPPLY (3)) summed over `x≤2p/3`. That
  gives only `p^{1+ε}`. THROAT's `p^{o(1)}` for *all* orbits, paid or not, is therefore new relative to the repository.
* The note scopes the cap-one comparison correctly: it allows a smaller denominator than REFINE (`r|Y`, r squarefree, instead of
  `r²|gcd`), but it needs polynomial height, which REFINE does not.
* The §4 sharpness family is REFINE §2's family, and the note cites it.

## 2. Line-by-line checks (by hand, plus symbolic replay where noted)

**§0 table and exit (1).** I replayed all three faces symbolically: `4/p−1/X=R/Z` holds on X, S and Y. Also
`1/Y+1/W=R/Z` and `Y/W=w` hold for (1). The word `U/(pV)` and the single-root word `r²/M` give `B(w)|Z²`; checked by hand.

**§1 Theorem and applications.**
* **Item 1.** `m≤3n^{A+1}`, and scaling preserves S-integrality.
  * The multiplicity bound is correct: the S-coprime part m′ satisfies `m′²|num(n²xy)`.
  * The Rankin bound for S-smooth `m≤3n^{A+1}` is correct, and its Euler product is `exp(O((log n)^{1−σ}))`.
* **Item 2.** `m′|num(nx)` is correct.
* **Item 3.** Write `G=(u+v)/R`, `Y=ZG/v`, `W=ZG/u`.
  * `v|Z²` implies `v/gcd(v,Z)|Z`, so the reduced denominators divide Z.
  * From `Z|nX` I get `den(XY)|n`, so M holds and `m|nX`.
  * Implicit assumption: `gcd(v,R)=1`, needed for `w≡−1 (R)` to mean `R|u+v`.
* **Cap one.** At `l|r`, `v_l(1/X)=v_l(1/Y)<0` holds because `l∤n` and `v_l(1/W)=2>0`. Hence `r|X`, and squarefreeness gives
  `r²|XY`. I replayed the identity `(RY−Z)(RZ₁−r²Z)=r²Z²` symbolically. The X-only height bound follows.

**§2 surfaces.** All of the following replayed symbolically:
* the maps (2) land on the surfaces;
* both flips preserve the equations, with root products `(a+b)²` and `y(y+P)`;
* the conic centres are `2a/(a−4)` and `P/(P−4)`, with values `a³/(a−4)` and `P²/(P−4)`;
* the discriminants are `a(a−4)` and `P(P−4)`;
* the special loci factor into lines and parabolas: M at `a=4`; L at `x=0` (`y(y+P)`), `x=1`, `P=4`.

Positivity checked by hand:
* M: `abc=(a+b+c)²>4bc`, so `a>4`.
* L: `P≥4xy/F>4`. After a flip, `x′(y−1)>y` gives `x′>1`.

Polynomial-curve lemma checked by hand:
* M descent: if `k>j`, then `k=i+j`, `i≥1`, and the mate has degree `≤j−i<k`. If `k=j`, then `i=0`.
* L descent: `j≥i+k`, and the mate has degree `≤i+max(i,k)−j<j`.
* The constant-coordinate cases are all fine.

Word bound: reparametrize by the A¹-isomorphism (projective degree equals the maximum coordinate degree, with no base point).
Each flip lowers the degree sum by at least 1, so at most 3D flips are needed. Correct in odd characteristic.

**§3 rigidity test.**
* The degeneration argument is sound:
  * the polar coefficient vector gives a nonzero function, so some Taylor coefficient with `k>0` has negative order;
  * λ is attained (orders are bounded below by −N, so `−ord/k≤N/k`);
  * only finitely many terms survive;
  * reduction modulo u is a ring homomorphism on the integral Puiseux-coefficient series, so the equations survive.
* The main novelty versus Hu Lemma 3.1 is to use the **generic point of C over K̄ as the marked point**. This is necessary and
  correct: countably many special curves could cover all 𝔽̄_q-points, so a closed marked point would not do.
* The relative Frobenius over 𝔽_q, base-changed, is K̄-linear, multiplies degrees by `q^a`, and preserves non-speciality because
  the loci are defined over the prime field.
* The Mori bound, the `deg J_a` conditions and the upgrade from `⊇J_a` to `=J_a` (constant degree, `f_a(z)∉D`) are as in
  FIBRE §3.

**§3 geometric lemma, general-member step.** I checked the step the note compresses most ("a finite list of proper conditions …
by positivity"). For each row:
* if its image `pr_i(W)` is a surface, a general C passes through a general point, so it avoids each fixed special curve;
* if `pr_i(W)` is a curve, it contains a positive row, which is in no special locus, so `pr_i(W)` lies in none, and its
  nonconstant image on C equals `pr_i(W)`;
* constant rows equal positive values and do not vary.

D₀ is fixed numerically before the member is chosen, so the step is not circular. I also checked consistency on the j=1 case:
* the M-cubic `(a+b+c)²w=abc` has a single affine singularity at 0, locally `u²+ab(a+b)`, which is D₄ and canonical;
* L has an A_n point at 0 and, at infinity, a node at `[0:0:1:0]` on the boundary, whose exceptional curve lies in the P-poles;
* so `K+D` is effectively ≡0 and pseudo-effective. No contradiction.

A ruled-surface sanity check also passes: A¹-fibres through generic rows would be polynomial curves through nonspecial points.

**§4.**
* It transcribes Hu §§4–6 (FIBRE §3) faithfully. The only change is that components are restricted to those meeting the small
  diagonal *and* having a positive rational point. The reduction argument shows every cluster tuple lands on such a component,
  so this restriction is harmless.
* The quantifier order matches Hu's, and so does the height chain behind (3) with `6αC(l+r)<1`.
* The cluster exponent `β−3θ>0` follows from `θ<β/6`.
* The truncated count has no factor r: at good primes outside S all coordinates are integral.
* **Sharpness family.** Replayed symbolically. Correct, but only as a **fixed-p, H→∞** statement: at `H=p` the slot heights are
  `≍p⁴`, so `A>δ` would not suffice. The text says "fixed-p", but it should say that H→∞ explicitly (fix F5).

**§5.**
* Condition (4) yields M at primes outside `T∪{p}`, by the same valuation check as item 3. On X and S, `p∤R` makes R/Z reduced.
* The `D p^ε` bound and the tail claim follow (`p^{η−ε/2}=o(p^η)`).
* Unweighted orbits: HSUPPLY (1) gives a vertex with `p/4<x≤2p/3`, and launches are p-units. `uv|x²` gives polynomial height,
  and `gcd(v,4x−p)=1`.
* c=1 chart: CAP_TO_ZERO §1 gives window `p/4<x≤9p/16` with `r|x,y`. Then `r²|XY` with no squarefreeness needed, so L applies.
  I checked the displayed factor identity.
* "Why these bounds do not pay": I checked `w′≡w (R)` via `4X≡p`, and the valuation costs for (4) and (1).

**Empirical sanity check (DATA only).** On L with S=∅, I counted integer `2≤x≤y≤T` with `(xy−x−y)|(x+y)²`. Here F divides x⁴, so
the count reduces to enumerating the divisors of x⁴. Results: 22, 34, 45, 57 for T = 10², 10³, 10⁴, 10⁵ — logarithmic growth,
consistent with the claim. Script in a mktemp scratch directory, 2 GB vmem cap, under 45 s; not committed.

## 3. Required fixes (by location)

* **F1, §0 Result and STATUS delta.**
  * Put "CONDITIONAL on (V)" and "fixed polynomial height" into the Result sentence itself.
  * Define "label bound": `R≤p^A` on all faces (R<p on X and S, as in the table) and `h(w)≤p^A`.
  * In the delta, add "proof adapts Hu's unrefereed §§3–6, internal review only; ineffective".
  * Compress it into the existing §1B all-numerators row (respecting the 6-line cap); do not add a new row.
* **F2, §3 general-member paragraph.** Write out the surface/curve/constant case split for row images given above, and the
  one-line reason the marked point must be generic (𝔽̄_q-points could all be special).
* **F3, notation, §§1–4.** Rename the clashes:
  * M: hypothesis, pole multiple `MD`, Bertrand exponent `2^M`, numerator in `r²≡−M`;
  * L: hypothesis vs. line bundle L;
  * r: root vs. fibre-power order;
  * Z: denominator vs. exceptional set;
  * D: divisor vs. the product bound in §5.
  The hypotheses M and L and the fibre-power r matter most.
* **F4, §1 item 3.** State `gcd(v,R)=1` (part of the meaning of `w≡−1 mod R`).
* **F5, §4 Sharpness.** Say explicitly "p fixed, H→∞". At `H=p` one needs `A>4`.
* **F6, §0 Review field.** Set it to this file.

## 4. Coverage and what I did not check

* **Checked:** all of §§0–5 line by line, with symbolic replay of every displayed identity; the polynomial-curve lemma and the
  rigidity test by hand; consistency of the j=1 singularities; the cited RAW, HSUPPLY, CAP_TO_ZERO, REFINE and OVERFLOW
  statements against their sources.
* **Not checked:** Hu's paper itself (I relied on FIBRE's audit); BDPP and Mori's Hom bound beyond the standard statements;
  the faithfulness of (V) to Lean or to Vojta; external priority (for example Vojta-conditional counts on Markoff-type
  surfaces); any numerical doubled-word census at primes.

Falsifier screens: the note's F1–F4 table is adequate. An upper bound is vacuous at the zeros, and the note makes no existence
claim.

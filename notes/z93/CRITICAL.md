## §0
Result: At the prime critical cut one can force an unpaid power-sized digit with prescribed character, but the three-convergent independence step at the printed repulsion scales has an explicit small relation. Label: PROVED elementary (§1 minors, §4 split and converse); PROVED rel. `GLUE.md` (1) (§§2–3); Assessment (applicability to Shk/Zh).
Scope: A construction of a free digit of size ≍N^(.1−ρ) with other cost O_M(log p+N^ρ); not a length bound or record, nor ES. §1 identifies a C-vector quantifier step in the printed proof of Shk Prop.35 that cannot be instantiated as written; it does not show any stated lemma, proposition or theorem of Shk/Zh false.
Review: §§1–5 cross-model `data/z93/xreview/REVIEW_CRITICAL_OPUS.md` at 36d838f62 (W1–W2 incorporated).
Triage: METHOD-CX (specific triple strategy)
STATUS delta: none

# Inside the critical cut

## 1. Local geometry before counting

Sources read directly: `sources/z53_lit/shkredov-2603.14116.pdf` (Shk), in particular (24), Assumption 22, §§4–5 including Lemmas 29–33 and Prop.35; `sources/z53_lit/zhang-2605.02518.pdf` (Zh) §4; `notes/z93/GLUE.md` §§1–2 and `data/z93/xreview/REVIEW_GLUE_OPUS.md` §§1–2. I use **only** the prime counting result of GLUE, not the preprints' conclusions. Here q of Shk is our prime p; take fixed 0<ε<1/18, N=p^(2ε), t=√(p/N), H=N^(9/20), S=tH=√p N^(−1/20), L=p/S²=N^(1/10). The finer chunk is N^(1/100). All scales tolerate rounding.

**Determinant test.** Take three fractions a/p, b/p, c/p within integer diameter J≍L (thus fixed δ and fixed critical threshold in (120) with the separation used in (121)–(122)). Let r/x, s/y, u/z be respective ordinary convergents, where

    S ≤ x ≤ √p N^(2/7+1/1000),      S ≤ y,z ≤ √p.

These include the ranges used at (121)–(128), (129) and the end of Prop.35 of Shk. Put X₁=2Jx, X₂=√p, X₃=2Jz and Cᵢ=2√(12 X₁X₂X₃/t)/Xᵢ exactly as in the application of (116), pp.29–30 (M̃ is overloaded on p.29: the auxiliary threshold times y there is √p). Then there is a **nonzero** integer relation

    αx+βy+γz=0,     |α|/C₁, |β|/C₂, |γ|/C₃ ≪ N^(−.006).

Indeed take the signed minors of the two rows (r,s,u), (x,y,z). In absolute value the first is ≤ yz(J/p+1/y²+1/z²) ≪ Jyz/p; cyclically likewise. If all vanish the three reduced fractions coincide and (1,−1,0) works. Write (x,y,z)=√p (N^a₀,N^b₀,N^c₀). The three coefficient bounds have exponents

    .1+b₀+c₀, .1+a₀+c₀, .1+a₀+b₀,

while the C's have exponents

    .25+(c₀−a₀)/2, .35+(a₀+c₀)/2, .25+(a₀−c₀)/2.

Even the smaller margin is ≥.15−(2/7+.001)/2>.006. This calculation also applies if C is enlarged. No assumption on the digits or signs, density, or on all other a in I was used. In particular it cannot be repaired by averaging the existence of an independent triple in these ranges. The relation kills the **numerators too**, so gives the zero branch of (114), not a nonzero small residue.

A parameter issue in trying to apply Lemma 32 this way is that (99)–(102) use **one fixed** coefficient vector before finding x. In the proof, (107)–(110) use C₃ for both the early and late x. In contrast (116) in Prop.35 gives C₃ proportional to √x at given J,z; (129) and the calculation following it use the small-x branch for (102). Even if both branches were available, one cannot use two different C₃'s in a single fixed-vector invocation without rechecking the inequalities. For example y,z≍√p, x₀≍√p N^.05, x*≍√p N^(2/7) would require C₃ at the late x of order N^(.25+1/7); already C₃ p/(x* max(y,z)) in (102) is of order N^(.25−1/7) ≫ L. At the early x this test is very different. Also the y₀ to y change at p.29 needs independence for the actual y used. The minors above address the final required independence directly, not the truth of a differently quantified Lemma 32, Prop.35's disjunction, or the preprints' theorems. Zh (4.1) does not specify the coefficient sizes; its x′ upper endpoint t N^(3/4)=√p N^(1/4) is inside our range. To use the Shk repulsion sizes there would face the same calculation.

## 2. Spending the gap on one side

Use [0;c₁,…] with the last digit ≥2. For a convergent r/v, positive av−pr means **next digit odd** (free in HJ), negative means even. If b is the positive inverse of a mod p, and av−pr=±w with vw<p/2, then bw≡±v mod p with the **same** sign. When v,w<p/2 both are convergent denominators by the 1/(2v²) criterion and its mate (primitivity follows from gcd(v,w)=1); both next digits are p/(vw)+O(1). This avoids any sign convention for CF reversal. In ordinary indexing, a q_{s−1}≡(−1)^(s−1) mod p for s digits; e.g. 2/5=[0;2,2] has inverse 3, not 2. Thus plain reversal is +inverse for odd s, −inverse for even s, opposite the parity labels in Shk (134)–(135) under this convention. The absolute-value argument does not depend on these labels. Legendre χ(b)=χ(a); GLUE uses the projective −1/a paired against −B (not B), hence counts the desired inverse with either prescribed sign.

**Excursion lemma.** For fixed ρ<1/10 sufficiently close to 1/10 (depending on ε), sufficiently small fixed d>0, either character and either parity, there is a fixed M=M(ε,ρ,d) such that at every large p there are ≫p N^(−.1+ρ−2d) distinct a with:

* a/p and b/p have all digits bounded by M through the first crossing of S;
* the next digit after a specified v≍_M S of a/p has the prescribed parity and size ≍N^(.1−ρ);
* excluding this digit, the sum of **all** other digits is O_M(log p + N^ρ).

Indeed use all bounded cylinders stopping at the first v≥S, appending one 1 if needed for parity. They are disjoint, v≪_M S; as in GLUE §2 they have total length ≥N^(−d) on [0,1] for any fixed d>0 with M sufficiently large. Choosing the next digit between D=N^(.1−ρ) and 2D retains a contiguous interval of relative length ≍1/D in each (complete quotient parametrization or sum the adjacent cylinder lengths). After rescaling by p this has length ≍_M N^ρ, so rounding is harmless. On the b side use the unextended S-stop union of size ≫p N^(−d). The needed near-full inverse-box bound of GLUE (1) applies provided

    ε(.1−ρ+2d) < c(ερ),

where c(s)>0 is the exponent of (1). In this range the asserted count is ≫p N^(−.1+ρ−2d) by (1). For a nonempty unconditional range take ρ>.05, use c(.05ε) in place of c(ερ), then choose .1−ρ and d sufficiently small. No assertion for arbitrarily small ρ without this inequality.

For the remaining cost, write w=|av|_p. Then w≍_M S N^ρ. In the Euclidean algorithm after this digit the remainders start at w and decrease, with the next remainder w′<w. For all subsequent digits whose incoming smaller remainder is ≥S the product is ≤w/S by telescoping the ratios; their sum is O(1+w/S+log p) (ignore 1's, and the sum of integers ≥2 is at most their product when there are at least two). For smaller remainders the inverse S-stop gives the product lower bound S-independent, namely x|ax|_p≥p/(M+2) when 0<|ax|_p<S, by the best approximation theorem applied to b/p. Thus those digits are ≤M+2. Fibonacci growth bounds their number. With the odd choice the large digit costs nothing; this is not competitive with `notes/z86/WILD.md` §2 for the full cost.

## 3. Testing the universal alternative on the same intervals

There is a second use of the construction. In the fixed-M bounded S-stop model of GLUE §2, in all but o(1) of the N^.01-chunks there are points of **each** character whose inverses pass through t but fail the M* test through S, and whose own large digit has both adjacent denominators inside [√(pN)/H,√(pN)]. Here M*≥M is any fixed integer, M sufficiently large depending on ε. One can choose the large digit paid or unpaid. These are **different** points from the inverse-S-good points obtained in the same chunks by GLUE §2. Thus merely having a dense list of bad chunks even after restricting to inverse-S-good points gives no control of the universal quantifier in the proposed exclusion.

Proof: use on the inverse b side the §2 construction stopped instead at V=√p N^(−1/4) and take D=N^τ, τ>0 sufficiently small, say τ<.01. All other prefix digits through V are bounded. The intervals have lengths ≍_M N^(.5−τ) and total size ≫p N^(−d−τ); the bad digit crosses neither t nor S since t≪V≪DV≪S (with power margins). Its mate on the a side has preceding denominator ≍_M √p N^(.25−τ) and following denominator ≍_M √p N^.25 by §2. Both are in the stated interval. For any one of the four parity/sign specifications take the union of input chunks missing it. If even a fixed positive fraction fail, this union has size ≫p N^(−d); apply GLUE (1) with s=.01ε and choose τ,d with ε(2d+τ)<c(.01ε), obtaining a contradiction. Integer endpoints cost a negligible proportion. Take all four specifications by finite union. This also applies after grouping full chunks into intervals of comparable fixed multiples of L, discarding remainders if necessary. The exponent and M choices are existential, not asserted at Shk's numerical constants.

Shk Prop.35 (p.29) concerns some a in I∩Z_M(t)⁻¹, not just a in I∩(Z_M(t)∩Z_{M*}(tH))⁻¹, compare p.35 and §5.4. The construction puts the former alternative in direct reach, not by using a boundary ambiguity in (24): both adjacent denominators are interior by powers. It does not show that the full hypothesis used in the proof of Prop.35 ever holds on such intervals. Nor does it decide a version exploiting a universal lack of good points. Zh pp.11–12 is an outline; inversion preserves sign and the product test but does not keep three nearby points nearby. No external error conclusion about the theorems is needed here.

## 4. Can the dependence itself pay?

For convergents from opposite sides, let ax−pr=U>0, cy−ps=−V<0, Δ=a−c>0, m=ry−sx>0. The very minor underlying §1 gives

    pm=Δxy−Uy−Vx.

Thus **4mUV | Δ** suffices for ordinary ES. Indeed set A=Uy, B=Vx, d=Δ/(4mUV), X=dAB; then k=4X−p=(A+B)/m and the remaining two denominators are mpX/A and mpX/B. This allows m>1 and does not require the HJ of a/p or c/p to be short. Conversely every Type II payment AB|X, k|A+B with 1<A,B<p/2 can be recovered with U=V=1, x=B, y=A, Δ=4m X/(AB), m=(A+B)/k: choose a≡1/x and c≡−1/y mod p with that difference (mod p the difference agrees); adding a common multiple of p is harmless for these rational lifts. The fractions are convergents by the 1/(2x²) test and its analogue. This converse does not place the lifts in a prescribed cylinder.

In the refined inverse-S-good box this direct spending rule is **impossible** at critical scales. Take S≤x,y≤√p N^(2/7+.001), and both inverses bounded through S. If U or V is <S, then respectively xU or yV is ≥p/(M+2) by inverse control; otherwise the corresponding product is ≥S²=p/L. Thus xyUV≥p²/L². But the rule would imply p=4dxyUV−(Uy+Vx)/m, where (Uy+Vx)/(mxyUV)≤1/x+1/y=o(1). Since L²=o(p) this is impossible. In particular removing a single even-digit charge, even at both points and with a variable minor, does not pay by this direct split. A pivot needs a genuinely different source of common factors or a mechanism outside this region.

## 5. Screens and replay

`FRONTIER.md` §§2–4: p remains fixed (B6); count only auxiliary points, not power-many ES triples (B3); no coverage of a product coset (B4), fixed menu (B1), or signed reflection. B2 in §4 is divisibility by the **same** mUV as that of the selected pair. No contraction from long to three letters assumed (`Z68_SIGN.md` §§2–3); for length three one would still need the exact paid budget of `DEDEKIND_ES.md` Cor.4.6 at p≡1 mod 8.

|`data/z58/screens`|Logical test|
|---|---|
|F1 odd squares (T1/B5)|The prime-field nontrivial Jacobi twist fails. The sufficient split in §4 would give a Type II pattern, not a way to force one on squares.|
|F2 11,17,131,241 and `r8_zeros_1e10`|The construction of free digits is numerator-blind. Spending would require 8mUV, not 4mUV, for 8; neither is forced.|
|F3 `composite_zeros_le8e6`, 4545|Prime field only; no composite existence statement.|
|F4 `star_prime_zeros`, `gstar_zeros`, 3361|No fixed line predicted. Even variable m with the simple split misses the prescribed geometry.|

No numerical tests required. Source replay: `pdftotext -layout -f 24 -l 32 sources/z53_lit/shkredov-2603.14116.pdf -` (also pp.16,33–37); `pdftotext -layout -f 11 -l 12 sources/z53_lit/zhang-2605.02518.pdf -`. The determinant test and constructions are analytic, not empirical.

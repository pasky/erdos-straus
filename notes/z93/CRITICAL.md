## §0
Result: At the prime critical cut one can force an unpaid power-sized digit with prescribed character, but the three-convergent independence step at the printed repulsion scales has an explicit small relation; §§6–7 give necessary factorial-block conditions for a signed carry minimum and partial exits; §§8–10 limit simple complementary descent and transfer some of the first unmatched charge directly to length three; §§11–12 change both factors and pay at infinitely many primes where both whole-factor transfers are impossible. Label: PROVED elementary (§1 minors, §4 split and converse, §§6–10 algebra, standard five-slice input `DEDEKIND_ES.md`); CERTIFIED (§10 example, exact integer checks by two engines); PROVED rel. `GLUE.md` (1) (§§2–3); Assessment (applicability to Shk/Zh); PROVED (§11 algebra, §12 rel. Dirichlet and Siegel–Walfisz, ineffective); CERTIFIED (96769 and 9047761, exact integer checks and independent Opus replay).
Scope: A construction of a free digit of size ≍N^(.1−ρ) with other cost O_M(log p+N^ρ); not a length bound or record. ES only for the indicated subfamilies, not for all charge-two inputs. §13: PROVED elementary identities and B2 criterion; Assessment: the prescribed-prime difference step is still open; in particular §12 chooses p after the difference and does not prove K≤1 or K≤2 universally. §1 identifies a C-vector quantifier step in the printed proof of Shk Prop.35 that cannot be instantiated as written; it does not show any stated lemma, proposition or theorem of Shk/Zh false.
Review: §§1–5 cross-model `data/z93/xreview/REVIEW_CRITICAL_OPUS.md` at 36d838f62 (W1–W2 incorporated); §§6–7 cross-model `data/z93/xreview/REVIEW_CRITICAL_R1B_OPUS.md` at 25312ec5a (W3, O1–4 incorporated); §§8–10 cross-model `data/z93/xreview/REVIEW_CRITICAL_R1C_OPUS.md` at e0d6f1e88 (R1 corrected and O1–4 incorporated); §§11–12 and §8 correction cross-model `data/z93/xreview/REVIEW_CRITICAL_R2_OPUS.md` at 74c586aa4 (scope clarifications incorporated); §13 cross-model `data/z93/xreview/REVIEW_CRITICAL_R2B_OPUS.md` at 7791d1bc1 (accepted).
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

No numerical tests required for §§1–5. Source replay: `pdftotext -layout -f 24 -l 32 sources/z53_lit/shkredov-2603.14116.pdf -` (also pp.16,33–37); `pdftotext -layout -f 11 -l 12 sources/z53_lit/zhang-2605.02518.pdf -`. The determinant test and constructions are analytic, not empirical.

## 6. R1b. Factorial carry descent (checkpoint)

Independent direct attempt, fixed prime p≡1 (8). χ denotes its Legendre symbol, q its least nonresidue. Screens: `SYNTHESIS_SPARKS8.md` §2 (privacy), `Z53_HCSHIFTS.md` §§2–3, `PRIMITIVE_INTERSECTION.md` §3.5, `notes/z84/BUDGET_MULTI.md` §§3–4, `notes/z90/JOINT.md` §6 (two modes on ip+j), `notes/z92/COVER.md` §§1–2. In particular neither finding a large factor in a product nor filling all smaller quotient groups is sufficient. The following retains the index of the carry.

For **every** positive χ-negative F (including composites) and d|F+1 let k(F,d) be the least positive residue of −pd mod F. Let K be the global minimum. K≤q−1 from (q,1). A witness is

    F=dH−1,    pd+k=FM,   M≡−k mod d,    p+Hk=VF,    V=(M+k)/d.

Here H,M,V are positive. As χ(k)=+ for k≤K, χ(M)=− at the minimum. K=1 gives p=dHV−H−V with χ(HV)=−1 by reduction mod p, a five-slice hit (if H or V=1, the other divides p+1 and is negative, also an exit). d=1 with H,V>1 gives p+1=(H−1)(V−1); here F=H−1 is already negative. This is the length-three test with its boundaries, not an easier positivity theorem.

For T<q, all negative primes ℓ exceed T. For d|ℓ+1 the factorial ratio

    C_d(T)=∏_{i=1}^T (pd+i)/i

has positive ℓ-valuation iff k(ℓ,d)≤T, by Legendre's formula or the product. This exact carry statement need not hold for *composite* F in place of ℓ by testing only F|C_d(T). The coupled descent is that **every negative divisor M of p+V at every V<p** gives

    K ≤ [−M]_V     if [−M]_V < q,

where brackets denote the positive residue. In fact take k=[−M]_V, H=(p+V)/M, d=(M+k)/V and F=dH−1=(p+kH)/V. Then χ(F)=χ(kH/V)=χ(M)=−1 and k(F,d)≤k by pd+k=FM. In particular if K>T, the d=1 product has no negative prime factor and for every K≤V<p all negative divisors of p+V must avoid the entire last interval of K−1 classes mod V. The latter condition applies far outside the original factorial range. It is not a pooling of primes of different shifts. What is missing is still a force for the stipulated carry.

A different exit is available before K=1: at any such row with 4k|H put e=H/(4k), so p+4e k²=VF with F=4ekd−1. Then p+V=HM, so X=keM has 4X−p=V and k+M=dV. Consequently the remaining two denominators are pdX/k and pdX/M (Type II, cf. `notes/z79/LOWER_TAIL.md` §1).

## 7. R1b. Propagation along the actual factorial block

**Small-shift theorem.** If the minimum K of §6 is >1, put P=p+K. A row is called marked if p+V has at least one χ-negative prime factor. Then:

1. No V<K is marked. No even V<2K is marked, either. If 3|V, V<3K and the row is marked, then **every** prime of p+V is 1 mod 3.
2. For 0≤s≤R, V=K+s<q, R²<K, set Z=⌊K/R⌋ (R≥1). At every marked row, the full Z-smooth part S of P+s satisfies

       S ≤ s,       [p]_V = S u v,       1≤u,v≤s/S,

   with the equality over integers. More precisely, for *every* splitting P+s=S A B into two negative factors A,B after removing S, u=[A]_V, v=[B]_V. Such a split always exists on a marked row. In particular P itself is unmarked when K<q (as always). The condition includes the private cofactor through the forced remainder [p]_V, not just a count of primes on the block.
3. For each j≤R let s_j be the first index ≥0 with j|P+s_j. If K+R<q then all rows s_j are unmarked. More generally, over each run of marked indices [l,r]⊆[1,R] with K+r<q, the Z-smooth part of `(P+r)!/(P+l−1)!` divides the product of `[p]_{K+s}` there and is at most `r!/(l−1)!`. In particular if such a run starts at 1 then **P is divisible by lcm(1,…,r)**: for each j≤r the only possible first multiple is at 0. This forces r≪log P. This uses all the indices; a total number of small factors alone would miss the first-multiple constraint.

*Proof.* The first claim about 1<V<K follows from §6. At V=1 a negative divisor F of p+1 would already have k(F,1)=1. For a negative divisor F of p+V write g=gcd(V,F+1). With d=(F+1)/g one has −pd≡V/g mod F. Therefore K≤V/g. If V even, p+V is odd and g≥2. If 3|V, V<3K, every negative divisor must be 1 mod 3. Multiplying a negative prime by any positive prime of the row then forces that positive prime to be 1 mod 3 as well. If necessary take V<p in these uses: for p≡1 (8), q≤√p+1 by the elementary division of p by q (or use K≤q−1 and −1 a square: writing p=aq+b with b<q and q>√p gives a,b of positive character, contradiction). Thus 3K<p for p≥17.

For s≤R and any negative divisor M, §6 forces `[M]_V≤s` since `[−M]_V=V−[M]_V` and V>1, gcd(V,M)=1. This alone rules out s=0. All primes ≤Z are positive since Z≤K<q. Starting at A, multiply in the primes of S one at a time, retaining a negative divisor of the actual row. Its positive residue is always ≤s, and **cannot wrap** since sZ≤K<V. Thus S[A]_V≤s; likewise S[B]_V≤s. Existence uses χ(P+s)=χ(V)=+1 and the even positive multiplicity of negative occurrences on a marked row. Now S u v≤s²/S<V so no wrap in the complementary multiplication either. Each j≤R is Z-smooth and s_j<j, proving the last assertions by multiplication over rows. The lcm bound follows since every entry of binomial row r divides this lcm (each prime-power floor difference is 0 or 1), and the largest entry is ≥2^r/(r+1).

**Constructive reading (nonvacuous even if K=1).** Replace K in items 2–3 by *any trial lower bound* T with 2≤T≤q−1, R²<T. A violation produces an explicit negative F with charge <T: take a negative divisor M with `[M]_V>s` from the row (one exists by the no-wrap proof), then apply §6 with k=V−[M]_V and d=(M+k)/V. For a first-multiple violation at s_j, one need only start with a negative prime of that row and successively multiply by the prime factors of j, stopping at the first such residue. In particular at V=T the single marked row already gives a strict decrease. This does not iterate automatically because the resulting charge does not necessarily index a marked row. Example by substitution: at p=229849, q=23 (`notes/z86/WILD.md` §1), T=20, j=2, s=1, V=21, the negative prime 127 divides p+V=229870 (χ(127)=−1 by Euler's criterion). Its residue is only 1, but 254 gives residue 2, producing H=905, k=19, d=13, F=11764 with 13p+19=254F. In fact j≤R and a starting residue ≤s give j·s≤R²<T, so this single small-multiplier step with s≥1 cannot reach residue V−1 or k=1; continued descent is essential.

**Exit at charge 1 and in several charge-2 branches; one odd-d branch open.** For k=2, d even would give k(F,d/2)=1, and for d odd the factors F,M of pd+2 are odd. If F≡7 mod 8 then 8|H and §6 pays. If F≡3 mod 4, reciprocity gives χ(F)=(−2d/F)=(−2/F) since F≡−1 mod d; hence only the 7 mod 8 case occurs. For F≡1 mod 4 we have H=2h with h odd, and χ(F)=(2/F)(−1/d)=(−1/h), so h≡3 mod 4 is necessary. For d=1 the complementary factor M is also eligible; as p+2≡3 mod 8 and both negative factors must be 5 or 7 mod 8, one pays. For other odd d the complement M≡−2 mod d need not be eligible. The first unmatched branch already includes d=3, F≡17 mod 24, M≡13 mod 24. This is a residue possibility, not a claimed failure at K=2.

**Gap and screens.** The factorial conclusion is one-sided: a long run of *marked* rows would cost a large lcm, but an unmarked row does not itself pay. Negative sign supply somewhere below q (`COVER` §1) does not give such a run about K. Conversely K=1 is itself an exact solution route; no uniform bound of one is proved. F1: no negative F at squares with Jacobi on units. F2: the boundary word uses the five-slice theorem for 4 only and the direct payment requires 4k|H, not 8k|H. F3–4: no claims on composites or a fixed ES line. The proof does not pool private factors; neither the signed prefix nor a smooth threshold forces a split by B4. No census; the example can be replayed by integer multiplication and `pow(127,114924,229849)==229848`.

## 8. R1c. Switching without throwing away the complementary factor

Fix a §6 witness with 1<k<q, d≥2. The usual exit if V=1 is immediate here: M=d−k is a negative divisor of p+1. Otherwise minimize the new charge over **all** divisors of M+1 at the negative complement M. There is an exact quadratic limit for any strict decrease:

    k(M,d′)<k, d′|M+1  ⇒  V≤(k−1)².

Indeed assume V≥k (else the bound holds), so M=dV−k≥V; equality would imply V=k and V|p, impossible. Write b=(M+1)/d′, k′=k(M,d′). Since p≡−V mod M, b k′≡V mod M. Put b k′=V+jM with j≥0. Since b≤M+1 and k′<k≤V we have j<k′. Now b divides V−j, so t=(V−j)/b is a positive integer. Reducing dV−k+1 modulo b shows that w=(k−1−jd)/b is integral. Thus

    d′=dt−w,    k′=t+j d′=t(1+jd)−jw.

> **Correction (R1c Opus R1):** The earlier display omitted jd(t−1) in expanding this expression in terms of k. For example at p=12721, F=979, d=2, k=12, M=26, V=19, d′=3, we get b=9, j=1, t=2, w=1 and k′=5, not 3.

The strict decrease forces w≥1: if w≤0 then k′≥1+jd≥k by the definition of w. Hence b≤k−1−jd, and V≤b k′≤(k−1)². Conversely the j=0 branch is attainable whenever V/gcd(V,k−1)<k: take b=gcd(V,k−1), which divides M+1, giving k′≤V/b. This argument retains the complementary **integer**, not just the residue or the character. It does not exclude using a proper factor or changing M.

**At the first unmatched charge** k=2, d≥3 odd, H=2h with h≡3 mod 4, F=2dh−1, V>1, we have V≡1 mod 4, M=dV−2. Neither M nor F itself can be reused as a negative modulus to get charge one. For F a charge-one divisor would imply `(F+1)/d′ ≡ −p ≡ 4h mod F`; the only possibility is 4h since 1<4h<F, but 4h∤F+1. This differs from the odd height-two result of `notes/z86/WILD.md` §1 (an even multiplier clears there). In fact the complementary factor gives exactly the negative length-four word

    p/M = [[2h,d,(V+1)/2,2]].

Its successive residues are V,2,1. `Z68_SIGN.md` Thm 3 would contract at d for an even d, but cannot contract there here; the other interior contraction requires 2h|(V+1)/2, impossible by parity. The finite-family selector restriction of its Thm 6 must also be kept in mind. Neither the bare complementary charge switch nor a demand for one of these two contractions can close this branch.

## 9. Two transfers out of the unmatched branch

Use both actual products

    p+4h=FV,    pd+2=FM.

* A divisor t|V with t≡1+2h mod4h gives a length-three exit: Ft≡−1 mod4h, so `p=4h ((Ft+1)/(4h))(V/t)−4h−V/t`. No separate sign test is needed: χ(t)=(−h/t)=+1 by reciprocity since t≡3 mod4 and t≡1 mod h. This is the outer-letter 4|4h slot (the boundary V/t=1 is impossible since it would imply 4|p+1).
* A divisor t|M with t≡1 mod d, t≡−F mod8, gives a Type II exit: Ft≡−1 mod8d, so replace F,M by Ft,M/t and use §6 with H′=(Ft+1)/d divisible by 8. This same exit works with any divisor of pd+2 congruent to −1 mod8d, including one not divisible by F.

For d=3 the second test allowing arbitrary divisors is exactly the 23 mod 24 test. Since 3p+2≡5 mod24 for p≡1 mod8, the complementary 19 test is equivalent. This recovers `notes/z88/EXTRACT.md` §14 at U=3 (there stated at p≡1 mod24; not its wider K2 search). It succeeds here whenever 3p+2 has a prime 3 mod4: the factors F,M have classes 17,13 mod24. A prime 3 mod4 is in {7,11,19,23}; if in {7,11} multiply it by the *other* factor of {F,M} to reach 19 or 23. Thus failure forces every prime of 3p+2 to be 1 mod4.

There is a simultaneous analogous test on V for **h=3**, p≡1 mod24, at any odd d in this branch. F≡5 mod12, p+12≡1 mod12, V≡5 mod12. A prime 3 mod4 in either F or V is 7 or 11 mod12; multiplying 7 by the other factor gives 11. Thus such a prime always supplies a star-union exit via a divisor ≡−1 mod12 of p+12. In the most rigid corner h=d=3 this requires simultaneous primitive Gaussian norms V, M=3V−2. This is the progression p≡5 mod17 at hard primes: V=(p+12)/17, F=17 and χ(17)=−1. The endpoint 5 at 17 in `notes/z79/R17_ALLDEPTH.md` survives through depth 14, not an all-depth result. Thus a forced congruence exit on this entire progression would require more than the tested profile levels.

## 10. Release the other two letters

The failure of bare reuse in §8 does not require giving up either F or M as a **factor**. Here is a positive lifting test, exhaustive for charge-one transitions retaining the indicated whole factor. Keep the unmatched hypotheses of §8. Let j,l be arbitrary nonnegative integers. Use the rows

    retained R    D                       X         t=(DX−1)/R                  test
      F       (d+(2j+1)F)/2           2H+lF       1+(2j+1)H+lD              t | V+l
      M       (d+(2j+1)M)/2            V+lM       (1+(2j+1)V)/2+lD          t | H+l.

In each case add χ(t)=+1. For the first row write Y=(V+l)/t, for the second Y=(H+l)/t. Direct substitution gives p+X=RtY, hence p=DXY−X−Y. This is charge one for the modulus Rt and pays by §6. Conversely if a charge-one modulus is Rt, write p+X=RtY, DX=Rt+1 as in §6. Modulo R these force X=−p and D=−1/p. For R=F we have 1<2H<F, for R=M we have 1<V<M and d<M. The representatives of X are therefore as above, and in both cases 2D≡d mod R with odd d<R forces exactly the displayed sequence. The χ condition is necessary. For F necessarily V≥H+1; for M necessarily H≥(1+V)/2. These follow from t≤V+l or t≤H+l respectively; at least one of the sizes always allows the attempt.

On the F row one can instead fix j and take divisors z of the **new** integer

    L_j=(M+(2j+1)p)/2,     Dp+1=F L_j.

Any z≡−1 mod D with χ(z)=−1 suffices: z and F L_j/z are the two −1 mod D factors with negative sign. This is also necessary at this j for the F row, since z=DY−1. For the M row interchange F,M in this paragraph. No claim that varying j gives independent trials: these are full shifts in an arithmetic progression.

**Interior example, including both failed Gaussian tests.** At h=d=3, j=0 the new F row is D=10, L=10V−7. A divisor z≡29 or 39 mod40 suffices: `(z/p)=(−10/z)=−1` by 10p+1=17L and reciprocity. At p=6180049≡169 mod840, V=363533 and M=1090597 are both prime 1 mod4. Neither §9 test works, even allowing arbitrary divisors of the two products: 17,V,M are all 1 mod4. Nevertheless

    L=3635323=5989·607,    z=5989=53·113≡29 mod40,
    F t=10319,    X=1032,    Y=599,    D=10.

So the actual negative word is `[[1032,10,599]]`; its 4|X gives an ES solution. This requires l=60, not a rescaling on the original V or M. Exact integer check with independent replay in `data/z93/xreview/REVIEW_CRITICAL_R1C_OPUS.md` §5, no population claim; for replay check the products above and trial-divide the three asserted primes up to their square roots.

**Outstanding.** Even on the 5 mod17 branch I cannot force one of these two released products to contain a paid divisor. §8 limits strict descent with the whole negative complement fixed; it is not an obstruction to new factors or all transitions. The screens of §§5–7 apply: the new lift retains χ exactly, pays via the 4-specific slots, asserts nothing for 8, composites or (★), and does not infer a bound from conditional finite-family blockers. The tie in this last attempt is the actual common j of D and L_j.

## 11. R2a. Change both factors

I tested the §10 suggestion before trying to force j. At p=96769 (F=17,d=3,V=5693,M=17077) the only unsigned successful division in either row is on F at j=1,l=5,t=154. It has χ(t)=−1, the **wrong** sign for multiplying the negative F. More decisively, the region V=H+r below misses **all** the divisions, regardless of sign. Thus I dropped the whole-factor requirement.

**A moving exit inside the empty region.** Use the unmatched k=2 setting: d≥3 odd, H=2h with h≡3 mod4, p=(dH−1)V−2H prime ≡1 mod8 and V>1. Take

    V=H+r,       1<r<H−1.

Both rows of §10 are empty. In fact F gives t≥1+H+lD, where D≥(3H+2)/2, so t≤V+l forces l=0. Then j≥1 is too large and t=1+H cannot divide V. On M similarly D≥(3V+1)/2, leaving only j=l=0, where t=(V+1)/2 is strictly between H/2 and H. This uses all parameters, not a cut-off.

Instead at the **difference** use

    p+r=H(M−1),     X=(p+r)/4=h(M−1)/2.

If r|h+1, put a=(h+1)/r; there is an actual ES triple X, apX/h, apX. In fact h=ar−1, so p=(ar−1)·2(M−1)−r is a three-letter word with a divisible by 4 (r is odd). Thus this is a K=1 transition requiring neither old label. Equivalently take a≥4 divisible by 4 and r>1 odd, h=ar−1, V=2h+r; the integral triple works even without primality or the mod-8 condition. This is a subfamily, not a claim that r|h+1 is forced. No prime-values conjecture is used.

## 12. The new exit can be necessary among these tests on a moving prime family

**Theorem (rel. Dirichlet, Siegel–Walfisz).** For every fixed B≥1 there are infinitely many primes p≡1 mod 840B with unmatched-form negative charge-two data (not claiming minimality), and all three letters in the §11 charge-one output arbitrarily large, such that neither whole factor can be retained as in §10, and even the following two unrestricted divisor tests miss:

    f|p+4h, f≡−1 mod4h;        f|dp+2, f≡−1 mod8d.

The new witness does not require either whole negative factor of the charge-two input. This is a separation **with actual ES solutions**, not just an empty projection. The prime construction is for a subfamily only; it is not a lower bound for ES at a given prime outside it.

*Choice of parameters.* Let J=840B, fix a large multiple a of J and choose r≡7 mod8, r≡3 modulo the odd part of J, with V=(2a+1)r−2 prime, arbitrarily large. This is Dirichlet on a reduced class: V is odd, 1 at the odd primes of J, and prime to 2a+1. Use §11's h,H and V. We have gcd(H,V)=gcd(2ar−2,r)=1. As d varies let

    p=dHV−S,   S=2H+V,          p≡1 mod J.

This prescribes a single reduced progression mod lcm(HV,J): gcd(S,HV)=1 and gcd(HV,J)=2 since H≡6 mod8 and H≡−2 at odd primes of J. Also V≡5 mod8, so d≡3 mod4. Thus F=dH−1≡1 mod4 and the sign is genuinely negative: χ(F)=(−1/h)=−1 as in §7. Here H≥6 and 1<r<H−1. For x=exp(H^(1/4)), Siegel–Walfisz on [x,2x] gives ≫_J x/(HV log x) primes on this progression since its modulus is O_J(H²). Each supplies one d≍D=x/(HV). In particular d grows faster than any power of H.

*Second test.* Any qualifying divisor has form Ad−1 with 8|A, and the complement is Cd−2 by reduction modulo d (positive C). Then

    (AC−HV)d=2A+C−S.

Since (Ad−1)(Cd−2)=dp+2, AC≪HV, so the right side is smaller than d in modulus. Hence AC=HV and 2A+C=S. This forces A=H or V/2, impossible since H≡6 mod8 and V odd.

*First test.* A qualifying divisor of FV has form t u, t=1 or V and u|F, by primality of V, even if V|F. As F≡−1 mod H and gcd(t,H)=1, either u≤√F and u≡−1/t mod H, or w=F/u≤√F and w≡t mod H. In both cases the small factor is ≫_a H:

* For u, at t=1 this is immediate; at t=V use u≡−a mod h since aV≡ar≡1 mod h (this weaker progression has spacing h=H/2).
* For w the t=V class starts at r, and for t=1 one must exclude w=1. The latter would make f=F, which is not −1 mod 4h because d is odd.

For each possible small factor b≤O(√(DH)), b|dH−1 puts d in one residue class modulo b (or none). Summing D/b+1 up to constants in each of the four progressions with spacing ≥H/2 costs

    O_a(D log x/H + √(DH)/H + 1) = o_a(D/log x).

This is negligible against the prime supply. Hence all tests really can miss simultaneously while the new split pays. We may choose a arbitrarily large first, then r and d; this proves the quantifiers. ∎

**Screen.** For F1 the actual input uses a negative symbol, impossible at odd squares; §11's elementary triple for other integers does not assert primality. For F2 the gap is 4X−p, not 8X−p. F3–4: no claim on the composite panel or a fixed ES line. The final congruence p≡1 mod J excludes any preassigned finite collection of ET progressions by their square obstruction if J contains their moduli. It does not exclude progressions chosen after the parameters. The auxiliary prime count is only for the separation result. The direct payment at fixed p still requires a shared row with r|h+1; no proof that every charge-two input can be put in this position.

**Examples (CERTIFIED, exact integer checks; independent replay in `data/z93/xreview/REVIEW_CRITICAL_R2_OPUS.md` §§2,4).** At p=9047761≡121 mod840 take d=3, a=12, r=71, h=851, V=1773, M=5317. Both tested divisor classes are absent and both rows of §10 empty, but X=2261958 works. This standalone §11 example is outside the §12 construction: V=3²·197 is composite and a=12 is not a multiple of 840. Replay for this and §11 (at 96769, M-row t≥2847+lD>6+l; F-row bounds follow from t≤V+l):

```sh
(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B - <<'PY'
from math import isqrt
for n in (96769,5693,17077,9047761):assert all(n%k for k in range(2,isqrt(n)+1))
V,H,d,p=5693,6,3,96769
hits=[]
for j in range((V-H-1)//(2*H)+1):
 c=1+(2*j+1)*H; D=10+17*j
 for l in range(1+(V-c)//(D-1)):
  t=c+D*l
  if (V+l)%t==0:hits.append((j,l,t,pow(t,(p-1)//2,p)))
print(hits)
p=9047761;h=851;M=5317;r=71; a=12; X=h*(M-1)//2
assert 4*X-p==r and a*r==h+1
for n,k in [(p+4*h,4*h),(3*p+2,24)]:assert all(n%i or (i%k!=k-1 and n//i%k!=k-1) for i in range(1,isqrt(n)+1))
print(p%840,X)
PY
)
```

## 13. R2b. What is still needed at the prescribed prime (Assessment)

I could not force the difference. To specify the gap, on the outstanding charge-two branch of §8 I allowed **every odd integer** j in place of the subtraction by one H in §11. The identities at that same p are

    r=V−jH,      n=(M−j)/2,      p+r=H(M−j)=4hn.

For the §11 payment r must be positive and divide h+1. Since h+1<H, there is only one possible r, the positive residue of V (equivalently −p) modulo H. The quotient is therefore fixed before testing this divisibility and its parity. A uniform proof using that payment would have to select the charge-two data themselves accordingly, not just choose j. In §12 we imposed h=ar−1 **before** finding primes; its prime-counting argument gives no such selection at fixed p.

Allowing arbitrary payments instead, j runs through exactly the first-denominator candidates X=hn with 4X>p. For p∤X the missing input (B2) is an actual pair of positive integers A,B with AB|pX and r|A+B, where r=4X−p. Indeed the remaining denominators can then be taken as (pX/A)·((A+B)/r) and (pX/B)·((A+B)/r); conversely reduce their ratio and use gcd(r,pX)=1. This includes both placements of the p factor. I have no uniform argument giving a pair in at least one such row at each prescribed input, or requiring an arbitrary ES solution to have such an X. The known negative factors of p+V and pd+2 are not by themselves a payment in the new row. The open case includes obtaining an unconditional exit for all hard primes p≡5 mod17 (§9). Even a solution of the entire charge-two case would still require an input forcing K≤2 or handling higher charges for the general problem.

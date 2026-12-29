# REVIEW_SCARCITY_OPUSD — hostile cross-lab review of z128 SCARCITY §3 (Opus)

Target: `notes/z128/SCARCITY.md` at `616bc4304` (Astra), diff `9d04ddbe1..616bc4304`. The diff touches only this note:
the §0 "Result (§3 …)" line and the new §3 (§§3.1–3.3). There are no scripts or data in the diff.
Reviewer: Claude Opus, independent, hostile. Single pass. No changes to the work.

**Verdict: ACCEPT-WITH-FIXES** for §3, at careful line-by-line proof level. All the fixes are about form and scope. I found
no mathematical gap. No CLAIMED ES proof is involved: this is an almost-all theorem about the costs of a relaxation.
**Triage (proposed):** BARRIER-SCOPED. Merge it into the same FRONTIER §6 line as §2's rich-level no-go, since the root
cause is the same (reverse counting at levels with a planted alphabet). No STATUS §1 row. This agrees with the note's own
"not a STATUS record".

## 1. Coverage

* I checked by hand every deduction of §3.1, §3.2 and §3.3 and the theorem statement (3)–(4), with all quantifiers.
* I checked the cross-references REMDESC §1 (state definition) and BANK §8 (size constraints, root congruence).
* I did not re-review §§1–2. They are outside the diff. I checked only that §3 uses nothing from them: §3.1's small-u
  count re-proves what it needs directly from the divisor bound, so the claimed independence holds.
* Not checked: the explicit constants c, c′ and c_δ, or any numerical onset ("eventually"). The theorem asserts neither.
* Toy replay: `data/z128/xreview/` contains no script. The scratch script ran in `mktemp -d` (/tmp/tmp.ZTA5pMCI01, pure
  Python, <80 s, ulimit 1 GB). Setup: F=3·5·7·11·13 (n=5), J=⌈log 13⌉=3, 60 random primes p≡1 (4) in [10¹⁵,2·10¹⁵].
  * A full-sign-rank k on the list was found at 58/60 inputs.
  * At all 58, the number of (G,u) pairs satisfying (7) was ≥2^{n−2}.
  * Every pair gave a valid state (3) with j≥1, v>k/2>u, 0≤e<u and x/G=uv+ke whenever 4Gk²<x.
  * No pair of distinct pairs violated (8).
  * 20 000 random (G,H) with F|GH all had (F/gcd(F,G))|H, including non-squarefree G.

  The condition ω(k)≤n/20 is meaningless at n=5 and was not enforced. This toy run is illustrative only and does not test
  the asymptotics.

## 2. Line-by-line findings

### Statement (3)–(4)
* The states match REMDESC §1 Type II: 4G(uv+te)=p+t, so x=(p+k)/4 and t=k≡3 (4) is automatic at p≡1 (4). ✓
* F|x ⇔ k≡−p mod 4F. Then (k,F)=1, because gcd(k,x)=gcd(p,x)=1. ✓
* **Redundancy (form).** `p∤x` is automatic: x=ap with F|x and p∤F forces F|a, so x≥Fp>Cp once F>C. Say so, rather
  than calling it an extra requirement.
* Quantifiers: "for every A, some B" holds with any B>A+3 in §3.1 and any B>A+2 in §3.3. The note's B>A+4 is safe. The
  exceptional set is O_{A,C,δ}(X/L^A). That is a vanishing fraction of the ≍X/L primes in the class once A>1. ✓
* "Empty minimum = ∞" is harmless: the upper bound shows the minimum is nonempty off the exceptional set. ✓

### §3.1 (lower bound)
* **Small u (u<F^.6).** The count is O(X/F) values of x, times X^{o(1)} values of G, times F^.6 values of u, times
  τ(x/G+u²) values of k. k|x/G+u² follows from v≡−u (k). Each k fixes p. The total is X·F^{−.4+o(1)}, and no bound on e
  is needed. ✓
* **D|H.** This needs only squarefree F: D is the product of the primes of F not dividing G, and F|GH. The claim
  "without requiring squarefreeness" of G is therefore correct (toy-confirmed). ✓
* **H≥ujk/2.** This follows from u<v, so jk−u>jk/2. The bound h≤4CX/(gujk) follows from x≤2CX. ✓
* **E≥D.** Per u, e lies in one class mod D (k is a unit mod D), giving ≤2E/D values. ✓
* **E<D.**
  * The congruence e≡k⁻¹u²−ju is right.
  * The complete quadratic sum has |S|²≤D·#{h: D|2ah}=D·gcd(l,D), because D is odd and a=lk⁻¹.
  * The interval completion costs (1+U/D)·O(log 2D), and the e-sum is ≪1/‖l/D‖.
  * Σ_{l≤D/2}√gcd(l,D)/l ≤ Σ_{d|D} d^{−1/2}·log D ≤ τ(D) log D. ✓
  * Comparison with UE/D:
    * If U≥D, we need √D·F^{o(1)}=o(E). ✓
    * If U<D, we need D^{1.5+o(1)}=o(UE)≥F^{1.6−o(1)}. ✓ This is where the threshold .6 is used; the margin is F^{.1}.
* **Assembly.** Per (g,j,k,U) the count is UE/D·4CX/(gUjk)=4CXE/(Fjk). Summing Σ1/(jk)≪L², O(L) dyads and 2^n
  choices of g gives X·L^{3−B}. ✓
* The ranges are right: j,k≪_C X and u≤√(2CX). "No rounding term since h≥1" (⌊Z⌋≤Z) is correct.

### §3.2 (sign rank)
* **The list.** k₀∈[F,5F) is unique. Every k_i≡−p (4F) is odd, ≡3 (4) and coprime to F. k_i≤5FJ when J≥2. ✓
* **ω-discard.** The number of k≤5FJ with ω(k)>n/20 is ≪FJ log(FJ)·2^{−n/20}. Each such k lies in one class mod 4F,
  which carries O(X/F) inputs. 2^{−n/20}=exp(−cL/log L) beats every log power. ✓
* **Rank failure ⇔ bad d.** Rank fails exactly when some nonzero functional on F₂^S kills all the rows. That is a
  squarefree d>1 with d|k and Jacobi (r/d)=1 for every r|F. Since (d,F)=1, we get d>Y. ✓
* **(6).** Take r≤z=(log T)/4≤Y. Given d mod 4, Jacobi reciprocity for positive odd coprime d,r fixes (d/r). That leaves
  ≤(r−1)/2 of the r classes, so the density is ≤2^{−π(z)}.
  * The number of CRT classes is ≤Q·2^{−π(z)}≤T^{.4} (Chebyshev suffices here). The "+1 per class" error is therefore
    negligible.
  * π(z)≍log T/log log T. ✓
* **R by dyadic summation.** Σ_{m≥log₂Y} exp(−c m/log m) ≪ log m₀·exp(−c m₀/log m₀) with m₀≍log Y. The log m₀ factor
  is absorbed by reducing c′, as the note says. ✓
* **Large-d tail.** For W=exp((log Y)²), the tail Σ_{bad d>W}1/d=exp(−Ω((log Y)²/log log Y)) is smaller than every
  Y^{−A}. Charging 5FJ·tail values of k at X/F inputs each is fine. ✓
* **Tuple step.**
  * A common prime q of d_i and d_j divides 4F(i−j). Since q>Y>J>|i−j| and (q,4F)=1, this is impossible. ✓
  * ∏d_i≤W^J=exp(O((log Y)³))<F.
  * k₀ lies in one CRT class, giving ≪F/∏d_i values of k₀ and hence X/∏d_i inputs. The sum over tuples is
    ≤X·R^J=X·exp(−Ω((log Y)²/log log Y)). The implied constant K enters as K^J=exp(O(log Y)), which is harmless. ✓
* Every condition depends only on p mod 4F, so "first good i deterministically" is well defined. ✓

### §3.3 (lifts and second moment)
* **m coprime to k.** At prime inputs (m,k)=1, since q|(m,k) would give q|p with p>k. ✓
* **(7).**
  * Reserved basis primes give a bijection from subsets to sign targets. The targets need −Fm to be a unit mod k, which
    holds.
  * Complement pairing gives ≥2^{n−s−1} non-reserved subsets with product ≤√F.
  * The adjustment costs ≤Y^s≤exp(n log Y/20)=F^{.05+o(1)}. This uses π(Y)log Y~θ(Y), i.e. PNT. So G≤F^{.55+o(1)}.
  * Hensel at odd prime powers gives 2^s roots, and the ± pairing puts 2^{s−1} of them in (0,k/2). The total is
    ≥2^{n−2}. ✓ (toy: ≥2^{n−2} at all 58 inputs)
* **d_i>F^.05 classes.** For each G and d|F/G with d>F^.05 there are ≤k/d values of u, and each fixes one m≡−Gu²/F
  mod k. The union over 4^n pairs (G,d) has k·F^{−.05+o(1)} classes. ✓
* **(8).**
  * Distinct pairs have distinct u, because equal u forces G_i≡G_j mod k with G<k.
  * The divided difference is nonzero: G_i a²=G_j b² with both squarefree forces (G,u) equal.
  * The difference is ≡0 mod k, so |diff|≥k, while |diff|≤F^.6k²/(4g′²). Hence g′≤√(kF^.6)/2. ✓
* **The cost e_i.**
  * The numerator is integral because Gu²≡−Fm₀ (k).
  * e_i is the residue mod u_i of uj+e=(x/G+u²)/k.
  * j_i≥1 needs x/G≥u(k−u). That holds since X^{1−.6δ}≫k², and 2.6δ<1 is implied by δ<1/4.
  * v=jk−u>k/2>u. ✓
* **Selected t.**
  * t↦c_i+(F/G_i)t mod u_i has image one class mod d_i.
  * Since gcd(a/d,u/d)=1, the slope is a unit mod r_i.
  * e≤E′ therefore selects s_i=E′/d_i+O(1) values that are consecutive in the reduced coordinate. They pull back to an
    arithmetic progression of t mod r_i with unit difference. ✓
  * Since E′<u_i, we get s_i<r_i and s_i≥E′/d_i−1≥F^{.95−o(1)}.
* **Joint density.**
  * Fix a∈A_i mod r_i. The b∈A_j with b≡a (g) number ≤s_j/g+1, because the difference is a unit mod g.
  * The density is ≤P_iP_j(1+g/s_j). The interval error relative to the period lcm≤k² is O(k²/N). ✓
  * g≤gcd(u_i,u_j)≤F^{.8+o(1)}, so g/s_j≤F^{−.15+o(1)}.
  * k²/N≍k³F/X≤F^{4+o(1)}/X. **This is the only use of δ<1/4.**
* **Variance and Chebyshev.** Var≤EZ+O(F^{−.15}+k²/N)(EZ)². EZ≥2^{n−2}·2E′/k≫FL^B/k≫L^{B−2}, using
  k≤F(4J+1)≪F log L. So P(Z=0)≪L^{2−B}+X^{−c_δ}. ✓
* **Assembly.**
  * The excluded m classes cost ≤4F·(X/F)F^{−.05+o(1)}.
  * The failure fractions are over integers t, so they bound the prime counts. ✓
  * x≤(p+FL²)/4<p≤Cp. ✓
  * The upper-bound constraints listed in §3 (F≤k≤FL², G|F, G≤F^.6, 0≤e<u<k/2) all hold. ✓

### Sharpest-claim stress tests
* "Lower bound charges all k, all lifts, all G": verified. Only F|x and x≤Cp are used.
* "Elementary apart from PNT": PNT is used for F=X^{δ+o(1)}, for Y^s≤F^{.05+o(1)} and for τ(F)=F^{o(1)}. The other
  inputs are Jacobi reciprocity, the Gauss-sum bound by squaring, and divisor-function means. The labels are consistent,
  apart from the small wording difference noted in F3.
* Heuristic consistency: the expected number of successes is ≍FL^{±B}/k, so (4) is the natural first-moment scale. The
  two halves match. ✓

## 3. Required fixes (all form or scope)
* **F1 (§0, "Result (§3 …)").** "even allowing all p-free levels with x≤Cp for the lower bound" reads as if F|x were
  dropped. Without F|x the claim is false: at F=1, k=3, x=(p+3)/4≡2 mod 3, the cost is 0. Replace it with: "the lower
  bound allows every k (every level x≤Cp with F|x), all lifts and arbitrary G|x". Note that p∤x is then automatic.
* **F2 (§0 Triage/STATUS delta).** Both lines cover only §§1–2. Add a §3 triage, proposed BARRIER-SCOPED merged with the
  §2 FRONTIER §6 line, with "STATUS delta: none" for §3. Also update the Review line for §3 to point to this review.
* **F3 (§3 theorem header).** "(PROVED, elementary apart from PNT for the scale of F)" should match §0. Name the Jacobi
  reciprocity and the Gauss-sum bound, and note that PNT also enters through Y^s≤F^{.05+o(1)} and through τ(F)=F^{o(1)}.
* **F4 (§3, "With δ small enough … BANK size constraints").** Add that this is a statement about **sizes only**:
  * The §3 F is not BANK §8's F. It does not exclude ℓ, its cutoff is set on the dyad in terms of X, and it is taken at
    p≡1 (4) rather than 1 (8).
  * The sizes need δ<θ+ε and .6δ≤ε.
* **F5 (§3 statement, optional).** Replace "require p∤x" by "(p∤x is automatic since F|x, x≤Cp)".

### Optional clarity suggestions (not required)
* §3.1: state where the threshold .6 is used (D^{1.5}<UE), and that B>A+3 already suffices.
* §3.2: "Legendre signs use componentwise multiplication" is garbled. Say instead "sign vectors in the multiplicative
  group {±1}^{ω(k)}".
* §3.3: write s_i≥E′/d_i−1 explicitly, and note that s_i<r_i follows from E′<u_i.
* The lower bound holds for any odd squarefree F=X^{δ+o(1)} with τ(F)=F^{o(1)}, for example F/ℓ. If the authors want
  robustness under BANK's ℓ-exclusion, a one-line remark would suffice. The note currently disclaims other alphabets,
  which is acceptable.

## 4. Falsifier and scope check
* §3 is an almost-all statement over p in the dyad. It is not pointwise and says nothing at a hypothetical least failure.
  The note says this explicitly. ✓
* It says nothing at F=1 (stated) and nothing about non-planted or changing levels. ✓
* No transfer from average to every p is made. ✓
* No ES claim, and no record. The labels are correct after the fixes above.

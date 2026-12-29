# REVIEW_SCARCITY_OPUSE — independent hostile cross-lab review of z128 SCARCITY

Reviewer: Claude Opus (Pi side agent z128-rscarcitye). Author: Astra.
Object: `notes/z128/SCARCITY.md` at `616bc4304` (whole note), plus `git diff 9d04ddbe1..616bc4304`. That diff touches only
the note, adding §0's second Result line and §3; there are no scripts or data. I also glanced at the master-file edits of
`9d04ddbe1` (STATUS §4, FRONTIER §7 "Move off a rich level", WAVES z127 `→`) to check that they are consistent.

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form and wording. I found no mathematical gap in §3, and none in the
§§1–2 deductions I checked. No CLAIMED proof or disproof of ES. ES stays open, as the note itself says.

## 1. Coverage

| part | depth | outcome |
|---|---|---|
| §1 reverse incidence | every line: identity, coprimality, reduction of the ratio, both cases, w(x) | correct |
| §1 second moment | compared w(x) with z80 EXTREME (1) (same function after renaming); the moment proof itself not re-derived (cited, three earlier Opus reviews) | citation valid |
| §2 Theorem | Mertens/Stirling count for ω≥h; Cauchy step with B′>B+1+2A | correct |
| §2 "What this refutes" | 2^{ω(x)} ≥ #G; u∣x/G ⇒ ES triple (y=jpGv, z=jpGu); hard-class density | correct |
| §2 example | CRT compatibility; 337 primes p≤10⁷ checked exactly | correct |
| §2 planted alphabet | neighbourhood count and union over τ(F)=X^{o(1)} divisors; matched against BANK §8's F | correct |
| §3 statement (3)–(4) | against REMDESC §1 state definition (t≡3 mod 4 automatic; p∤x automatic in the upper construction since x<p) | correct; one §0 overstatement (F1) |
| §3.1 lower bound | every line, including the case without squarefreeness, the Gauss sum and both U-regimes | correct |
| §3.2 rank selection | every line | correct; one harmless miscount (F3) |
| §3.3 lifts, (7), (8), variance and floor | every line, including CRT pair counting, ties/coincidences and discarded classes | correct; one wording issue (F4) |

**Not checked:** the EXTREME §1 moment proof itself; BANK §8's own proof; numerical onsets and effective constants
(none are claimed); external priority or novelty (none is claimed for reverse incidence); and whether §3 transfers to
BANK's actual alphabet F∖{ℓ}, which the note explicitly does not assert.

## 2. §3 line by line

### 2.1 Set-up
F is the odd primorial through Y=δL, n=π(Y)−1, so log F=θ(Y)∼Y (PNT) and 2^n=F^{O(1/log Y)}=F^{o(1)}. Hence
E,E′=F^{1−o(1)} and τ(D)≤2^n=F^{o(1)} for every D∣F. A state (3) has x/G+u²=k(uj+e) with j=(u+v)/k. So the state
condition is k∣x/G+u², and the minimal e for a given (G,u) is the remainder of (x/G+u²)/k modulo u, provided the quotient
j≥1 and jk>2u. I checked this reading against REMDESC §1: the state equation 4G(uv+te)=p+t in Type II.

### 2.2 §3.1 lower bound: verified
* **u<F^{.6}.** There are O(X/F) values x≡0 (F) with x≤2CX, X^{o(1)} divisors G, F^{.6} values of u and X^{o(1)} values of
  k∣x/G+u². Each k fixes p=4x−k. Total X^{1−.4δ+o(1)}, with no constraint on e. ✓
* **D∣H without squarefreeness.** The note asserts this; I supply the one-line reason it leaves implicit. Suppose a prime
  r divides both D=F/g and h=G/g. Then r∣F and r∣G, so r∣g, contradicting r∣F/g (F is squarefree). Hence (h,D)=1, and
  F∣gh·H gives D∣H. ✓ The claim to cover "all G, without requiring squarefreeness" is therefore valid.
* **(5).** Since v>u, jk>2u and H=u(jk−u)+ke≥ujk/2, so h≤4CX/(gujk). (k,F)=1 because F∣x and (p,F)=1. ✓
* **(u,e) count.** e≡k⁻¹u²−ju (mod D). The complete sum satisfies |S|²=D·#{h: D∣2ah}=D·gcd(l,D) for odd D, and
  gcd(lk⁻¹,D)=gcd(l,D). Completing the interval costs log(2D), the e-sum is ≪D/‖l‖, and the divisor sum is
  Σ√gcd(l,D)/l≤τ(D)log D. All verified.
  * If U≤D, the error is F^{1/2+o(1)} against UE/D≥F^{.6−o(1)}.
  * If U>D, the ratio is ≤√D·F^{o(1)}/E=F^{−1/2+o(1)}.

  So the bound is ≪UE/D uniformly, and the threshold F^{.6} is exactly what the first regime needs. ✓
* **Summation.** The map (g,j,k,u,e,h) ↦ state ↦ p is injective. Σ_{j,k≪X}1/(jk)≪L², there are O(L) dyadic ranges of U,
  and 2^n choices of g. The total is XE2^nL³/F=XL^{3−B}. ✓

The factor 2^n from g is what sets the scale F/2^n, and it matches the upper bound. This is a genuine first moment over
all states. No randomness is used, as the note says.

### 2.3 §3.2 rank selection: verified
* There is a unique k₀∈[F,5F) with k₀≡−p (4F), and (k_i,F)=1 since F∣x and (p,F)=1.
* **Rank defect ⇔ bad d.** A rank defect is equivalent to a nonempty T⊆primes(k) with ∏_{t∈T}(r/t)=1 for all r∣F, i.e. a
  Jacobi symbol (r/d)=1 for squarefree d∣k. The primes of d exceed Y because (k,F)=1. ✓
* **(6).** Jacobi reciprocity fixes (d/r) once d mod 4 is fixed, which leaves ≤(r−1)/2 classes mod r. The modulus is
  ≤T^{.4} for large T, and (log T)/4≤Y holds because log(5FJ)≈δL. ✓
* **R.** The dyadic sum gives R≪exp(−c′log Y/loglog Y); the loglog Y prefactor is absorbed into c′. ✓
* **Tail.** The tail beyond exp((log Y)²) is ≪Y^{−A} for every A. ✓
* **Pairwise coprimality.** A common prime t>Y of d_i and d_j divides 4F(i−j), but (t,4F)=1 and |i−j|<J<Y. ✓
* **Products and the union.** ∏d_i≤exp(J(log Y)²)=exp(O((log L)³))<F. k₀ lies in one class modulo the product, and the
  union costs X·R^J≤X·exp(−c′(log Y)²/log log Y)≪X/L^A. ✓
* **Large-ω discard.** The count is ≪XJ²L·2^{−n/20}. ✓
* **Fix F3.** A given integer k can equal k_i for up to J indices i (k₀=k−4Fi). So "O(X/F) inputs per possible k" should
  be O(JX/F). This is harmless, since J=O(log L).

### 2.4 §3.3: verified in detail (the focus requested)
* **(7) count.** The reserved basis exists because the vectors span 𝔽₂^s and s≤n/20<n.
  * Complementary pairing gives ≥2^{n−s−1} subsets S with ∏S≤√F. The unique correction R′ forces (G/t)=(−Fm/t) at every
    t∣k.
  * There are two Hensel roots per odd prime power, hence 2^s roots, and exactly one of each pair ±u lies in (0,k/2)
    (k is odd). The total is 2^{n−s−1}·2^{s−1}=2^{n−2}. ✓
  * Y^s≤Y^{n/20}=F^{1/20+o(1)} needs PNT (π(Y)log Y∼θ(Y)), which the label cites. ✓
* **Discarded classes.** For each (G,d) and each multiple u of d, m≡−Gu²F⁻¹ (k) is a single class. ≤3^n pairs (G,d)
  contribute ≤k/d classes each. The cost (X/F)F^{−.05+o(1)} per k, over ≤4F values of k, is X F^{−.05+o(1)}. The "+1"
  boundary terms total F^{1.95+o(1)}=o(X) for δ<1/4. ✓
* **(8).** w=gcd(u_i,u_j) is a unit modulo k. G_i(u_i/w)²−G_j(u_j/w)² is ≡0 (k), and it is nonzero: equal squarefree
  parts force G_i=G_j and then u_i=u_j. Its absolute value is ≤F^{.6}k²/(4w²), so w²≤F^{.6}k/4.
  * **Coincidences.** Distinct pairs cannot share u. Equal u would force G_i≡G_j mod k with G<F^{.6}<k, so G_i=G_j.
    Coincident u are excluded, ties among states are irrelevant (only Z≥1 matters), and the integer identity
    G_iu_i²=G_ju_j² is impossible. ✓
* **e_i formula.** With x=F(m₀+kt), (x/G+u²)/k=((F/G)m₀+u²)/k+(F/G)t, and j≥1 holds because Gk²≤F^{2.6+o(1)}=o(X). ✓
  * The slope (F/G) mod u has gcd d_i with u_i.
  * The map Z/r_i → (c+d_iZ)/u_iZ is an affine bijection.
  * There are s_i=E′/d_i+O(1) admissible outputs, since u_i>E′ means there is no wraparound. ✓
* **Fix F4 (wording only).** The selected t-classes mod r_i are not consecutive residues of t. They are the arithmetic
  progression {τ₀+b⁻¹w : 0≤w<s_i} whose difference b⁻¹ is a unit mod r_i. The lemma "each class mod g∣r_j occurs ≤s_j/g+1
  times" is true precisely because that difference is a unit mod g: it reduces to a fixed class of w among s_i
  consecutive integers. I checked the lemma on 3,000 random (r,b,s,a,g) with no violation. The note's phrase "by the
  consecutive-residue description" is correct only if read as "consecutive in w". State that explicitly.
* **Joint probability and floor.**
  * Compatible residue pairs number ≤s_i(s_j/g+1), each one class mod lcm=r_ir_j/g. This gives the stated
    P_iP_j(1+g/s_j)(1+O(r_ir_j/N)). ✓
  * g≤F^{.8+o(1)} and s_j≥F^{.95−o(1)}, so g/s_j≤F^{−.15+o(1)}.
  * r_ir_j/N≪k³F/X≤F^{4+o(1)}/X.
  * So c_δ≈min(.15δ,1−4δ)>0; this is the only use of δ<1/4. ✓
* **Variance and conclusion.**
  * Var Z≤EZ+O(X^{−c_δ})(EZ)², and EZ≥2^{n−1}E′/k(1−o(1))≫L^B/J. Chebyshev gives O(L^{2−B}+X^{−c_δ}). ✓
  * The counts are over all integers t, so they bound prime counts absolutely, as the note says. Non-coprime classes
    m mod k contain no primes p>k. ✓
* **Hidden-cost probe.** I found no unaccounted loss.
  * The selection depends only on p mod 4F.
  * The pairs depend only on m₀, so they are fixed as t varies.
  * N≥X^{1−2δ−o(1)}.
  * x<p makes p∤x automatic.
  * k≤5FJ≤FL².

### 2.5 Toy checks (illustration only; they do not test the asymptotics)
Scratch directory `mktemp -d` (/tmp/tmp.4NAxhf2yhz), sympy via `uv`, `ulimit -v 2000000`, under 90 s each.
* **§2 example.** At 337 primes p≤10⁷, p≡1 (840), p≡41 (44): 11∣x₃ and 4/p=1/x₃+1/(4px₃)+11/(4px₃) exactly.
* **§3.3 identities.** F=15015, 108 (k,m) classes with full rank and ω(k)≤2:
  * zero mismatches between the e_i formula and the directly computed state (j≥1, u<v, k∣u+v, x/G=uv+ke);
  * max gcd(u_i,u_j)/√(kF^{.6})=0.17≤1, consistent with (8).
* **Asymptotic cap.** At this toy size the pair count with the cap G≤F^{.6} was as low as 0.75·2^{n−2}, because
  Y^s≤F^{.05} fails at F=15015. With the proof's intermediate cap √F·Y^s, the count is ≥1.59·2^{n−s−1}. For the odd
  primorial through 29, the number of good G is exactly 2^{n−s}, as full rank predicts. So the 0.6 cap is genuinely
  asymptotic. Since no onset is claimed, this is consistent with the note.

## 3. §§1–2 (independent of §3)
* **§1.** (k,px)=1 uses p∤x and (4,p)=1. Both factors are positive, since they cannot both be negative. The reduced
  ratio of A=(ky−px) to px has numerator and denominator dividing px, because A∣(px)² gives exponents in [−β,β].
  * With p in neither term, a,b are coprime divisors of x, so ab∣x and k∣a+b.
  * With p in one term, 4a²bc+b≡0 and (b,k)=1 give k∣4a²c+1.
  * k determines p. ✓
* **Moment.** w(x) equals EXTREME (1) after renaming (acd↔abc), so the cited moment applies to arbitrary slots once §1's
  inequality holds. It does.
* **§2 Theorem.** The count is 2CX(log log X+O(1))^h/h!=X^{1−c+o(1)}, and Cauchy with B′>B+1+2A works.
* **Refutation.** It is logically sound: a universal statement is refuted on all but X^{1−c+o(1)} primes. That holds in
  each hard class by PNT in fixed APs, and on soluble inputs by the 11∣x₃ family (a positive-density subclass of
  1 mod 840, also ≡1 mod 8 as BANK needs).
* **Planted alphabet.** BANK §8's F (primes up to (δ/(2H₀))log p, minus ℓ) has gcd(x,F)=F=p^{δ′+o(1)}, so the
  planted-alphabet paragraph covers every level divisible by BANK's actual alphabet, not just the rich ones. This is a
  slightly stronger reading than §0 gives; it is optional to say so.

## 4. Required fixes
* **F1 (§0, §3 Result line).** "even allowing all p-free levels with x≤Cp for the lower bound" overstates the result.
  §3.1 needs F∣x (it is what gives D∣H), and it does not use p∤x. Replace with: "the lower bound allows every level
  x≤Cp with F∣x, every k, lift and G (not necessarily squarefree)". The Boundary paragraph already says the right thing,
  so §0 currently contradicts §3's own scope.
* **F2 (§0 Triage / STATUS delta / Review).** Give §3 its own class. I recommend BARRIER-SCOPED: one FRONTIER §6 line,
  or a clause in the FRONTIER §7 "Move off a rich level" item. Typical planted-primorial launches cost F/2^{ω(F)} up to
  log powers, so far from a mark. State "STATUS delta: none" for §3. Record that the §§1–2 master edits were already
  applied in `9d04ddbe1` before review; the refutation exception of AGENTS §2 permits this, but say so.
* **F3 (§3.2, large-ω and tail discards).** Charge O(JX/F) inputs per k, not O(X/F). This is harmless.
* **F4 (§3.3, "consecutive residues").** Say that the selected t-classes form an AP with unit difference mod r_i, and that
  the s_j/g+1 bound follows because that difference is a unit mod g.

**Optional:**
* State the δ-range for the BANK-size remark: δ<1/(4√e)+ε for k, and 0.6δ<ε for G≤p^ε. §3's k is composite, unlike
  BANK's.
* Note that §3.1 uses only that F is odd and squarefree, coprime to p and divides x, with ω(F)=o(log F). It would
  therefore cover BANK's F∖{ℓ} at an extra L cost, but leaving this unasserted is fine.
* Align the §3 heading label ("elementary apart from PNT") with §0's list (divisor bound, Gauss sums, reciprocity).

## 5. Triage
* **§§1–2:** REFUTATION of the FRONTIER §7 question, scoped to retaining the richness. It is correctly placed in STATUS
  §4 and FRONTIER §7, as already applied, and those master texts match the note. The mathematics is elementary, and
  there is no novelty claim.
* **§3:** BARRIER-SCOPED (or DATA/WAVES only), PROVED at careful line-by-line level by this review. It is an almost-all
  result, not a STATUS §1 row, and it is consistent with the random-model scale F/2^n.
* No master-file downgrade is needed.

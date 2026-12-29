# Hostile review of `notes/z126/WILD.md` at 6436b8f1d, §§6–9 (Opus, reviewer B)

Reviewer: Claude Opus. Author: Astra. The review is cross-lab. Scope: §§6–9 and their use in §0/§1: all quantifiers, the
prefix-minimum result, the global zero exclusion, the conditional Hardy–Littlewood application (§8), and claims about the
withdrawn z86 assertion. §§1–5 (the digit lemma, the level-one resultant and the higher contacts) are reviewed separately.
I treat the digit lemma as an input: π lies in no ET class at any period. Read from `git show 6436b8f1d:notes/z126/WILD.md`.
The commit diff c284767f2..6436b8f1d contains only this note, with no scripts or data.

**Verdict: ACCEPT-WITH-FIXES** for §§6–9. This is conditional on the separate §§1–5 review, since §§7–8 use the sterility of π at
all periods. I found no mathematical error and no CLAIMED ES proof or disproof. All fixes are about wording, labels or scope.

**Triage:** I agree with BARRIER-SCOPED / METHOD-CX and with `STATUS delta: none`. The FRONTIER §6 handling should be a merge, not a new line:
* Extend the z121 `CROSS.md` clause, which ends "minimality unused". This note now supplies the minimality, at prefix level.
* Annotate the z86 single-denominator clause: in this family, the `D(0)=1/4` exception is removed CONDITIONAL on quantitative HL (see fix 4).

## 1. Line-by-line checks (hand)

**§6, which labels are negative.** p≡1 (8) and p≡1 mod every prime power except Z, so (l/p)=+1 for every l≠Z. Also
(Z/p)=(−R/Z)=−1. Here (R/Z)=(Z/R) holds by Jacobi reciprocity (R≡1 (4)), and (Z/R)=(−4⁻¹/R)=(−1/R)=1, also for
composite R. So the negative q are exactly the q=Z^k h with k odd and (h,Z)=1. Because r≡R (Z) with 1<R<Z, D=0 is impossible.
* Derivation of (11): (ha−1)(hb−1)−1=h(hab−a−b), ha≡R+1, hb≡1+1/R, and a≡Rb (Z) because h is invertible. ✓

**§6, the k≥3 removal.** Bound on the product: 1/(ha)+1/(hb)<1 with integer letters ≥2 forces the sum to be ≤5/6, because (2,2) gives D=0. So hab≤6DZ^k<6Z^{k+1}/R, and the least pairwise product is ≤L. ✓

The three cases:
* ha≤L: O(1+L/Z) products in the class R+1 (Z). D is fixed modulo ha−1 by DZ^k≡−a, and Z∤r. Then b is determined.
* hb≤L: the same, symmetrically.
* ab≤L: O((L/Z+√L)log L) pairs. D is fixed modulo ab, and Z∤ab since ha, hb≢0 (Z). Then h is determined.

Each tuple fixes g mod Z^k through r. The conditional cost Z^{1−k} gives the exponent (2−k)/3+O(ε·k) for the dominant
L/Z term. That is −1/3 at k=3, and the sum over odd k is geometric for small fixed ε. ✓ Irrationality comes from positive measure. ✓

**§6, k=1, the two lists.** With r=R+iZ and Rs=1+jZ, j≡4 (R) because Z≡−1/4 (R). I recomputed RDh=i+Rj+ijZ.
* For i=0: j=Dh and h|R+1 (list 1).
* For i≥1: h|i−j, and h>ij≥|i−j| because RD<Z. So i=j, and r+1=R(s+1) and D=i(s+1)/h (list 2). I checked this algebra in sympy.
* The converse holds: in list 1, (h,R)=1 follows from h|R+1.

Minimality:
* D=1 needs h=4|R+1, which is impossible because R+1≡2 (4).
* D=2 forces h=2.
* D=3: 3h=4+mR with m≤2 and h|4−m. This gives only R=5, h=3.
* h=1 gives D=4.
* In list 2, D≥i≥4.
* v=(p+R)/(2Z) is odd because p+R≡2 (4).

All ✓. This is also consistent with MIRROR §18: at a minimum D≥2, (D,v)=1.

**§7, realisation.**
* The class modulo f·lcm(1..T) is reduced, and its primes are >T.
* The size bound log p≪T comes from Linnik with ψ(T)~T.
* II2: a=2, c=3, d=(f+1)/24 is odd because f≡23 (48), and 24d−1=f. We have 16d≡2/3 (f), so e is integral when 3p≡−2. Then b=3e−2, 4abd=24de−16d=p+e, and the triple identity holds.
* The z78 §6 row II2 condition p≡−4a²d mod f matches. In z78 the period m is the class modulus, so p≡π mod lcm(1..T) does exclude every period ≤T, given that π is sterile. ✓

**§7, the D=0 ⇔ "no prime ≡3 (4) divides x=(p+1)/2" equivalence.**
* D=0 ⇔ r=1 ⇔ q|p+1.
* At p≡1 (4), (l/p)=(−1/l) for odd l|p+1.
* A negative q|p+1 must have a negative odd prime factor.
* x≡1 (4), and x is coprime to M: at Z, 1−R≢0; at f, p+1≡1/3. ✓

**§7, the sieve.** The density is 1/(l−1) and V(z)≍_M(log z)^{−1/2}.
* The coefficient 2√(e^γ/(πs))·asinh√(s−1) is Iwaniec's semilinear f(s) on 1≤s≤3. With s=(1−ε)/(1−2ε), it is ≍√ε. ✓
* BV covers the moduli Md≤MY^{1/2−ε/2}. ✓
* The parity tail has exactly two large 3-mod-4 factors, counted with multiplicity (r=t is included). We get m≤Y^{2ε} supported on primes ≡1 (4), a dimension-2 upper sieve for (t, 2mrt−1), Σ1/r=O(ε) and Σ_m=O(√(ε log Y)). The tail is O(ε^{3/2}Y/(log Y)^{3/2}) with an absolute constant, against a main term c_M√ε·Y/(log Y)^{3/2}. So choosing ε≪c_M is legitimate. ✓

**§8, the conditional result.**
* *No polynomial triple.* This is the sterile-point argument of `paper/es-coverings-note.tex` around Cited Thm ET19: integrality is periodic, the sequence converges profinitely so the progression passes through π, then ET19 and Dirichlet finish. The grid argument for rational functions is correct. ✓
* *Tuple setup.* The valuations at l≤3T+Z+10 (l≠f) are fixed and finite: for l≠Z, π_l+k=1+k≠0; at Z, g is irrational. At f, |3k−2| and |3−2k|<T<f. The c_k are eventually stable. Admissibility holds because the forms number m≈T/2 and every outside prime is >3T. Nonproportionality fails only at k=1 for p+k against pk+1, and the note dedups that case. ✓
* (p+1)/2, (p+4)/5 and (4p+1)/5 are prime and ≡1 (4) for T≥16. ✓
* *Faces.* (12) is the standard reduced parametrisation; I rederived it. The three remainders have A=k with gcd(k,B)=1. Divisors of B come from {d|c_k/4}×{1,p}×{1,P_k}, so they form finite polynomial lists. ✓
* *Reduction.* Both reduced forms are correct. In the exceptional case, gcd((4D−1)/p, D)=1 even when P²|4D−1, so no further gap. When A is constant, each remainder case lands on one of the three faces, with k≡3 (4) forced. ✓
* *deg A≥2.* I verified 4x−p=(4B−pA)/A+(4B/A)(v/u) symbolically, and the bounds v/u≤4B/A² and B≪pA give 4x−p=O(1). ✓
* *Ordinary affine A.* The case split (p∤uv; p|u or p|v; equality αw=Cd with coprime d,w) is complete. ✓
* *Exceptional affine A.* I verified (13), αt(u−v)²=lA²+CA−α and the norm identity symbolically.
  - j≤√P: τ² choices for (t,v), and then h and p are determined.
  - j>√P: v≫√P and th≪√P.
  - l=0: C=0 is impossible, and otherwise A is fixed by u−v=O(√P).
  - M=0: l<0, so both squares vanish.
  
  The total is P^{1/2+o(1)} per fixed A. The roots j of the RHS are fixed values, so they are face-1 hits, excluded on the final sequence. ✓
* *Diagonalisation.* Q(P) is countable. At stage T the tuple and progression are fixed, so the HL lower bound X/(log X)^m beats the union of the first T exceptional sets. This needs the **quantitative** form, which the note states. ✓

**§9.**
* "Global minimum ∈ {1,2}" on the §7(a) primes ✓: D=0 is excluded globally, and D=2 occurs at 2Z.
* Fixed-letter claim. I proved the identity D(p+v)=(D−1)(v−r)+r(vs−1). So "vs−1 | p+v" holds **only at D=1**. That is the setting of §9's cost-one question, but the text does not say so.
* Fixed r or s: q|p+r or q|ps+1, and q>T because the prefix has D≥2. So q=d·(stripped prime). The other letters are then polynomial. The decoder (DEDEKIND_ES Thm 4.5, with slots chosen by residues mod 4) gives a polynomial triple, which contradicts the §8 sterile-point argument. ✓

## 2. Independent replays (scratch `mktemp -d`, uv, `ulimit -v 2000000`, all runs under 90 s, one process)

* **A. Trial enumeration at the level of π.** This tests §6 for k=1. I enumerated every negative q≤3·10⁶, computing r,s by CRT from π (−1 mod h, −g mod Z^k), with 3 random Z-adic g each, for (R,Z)=(9,227), (5,191), (13,211), (21,383), (17,191).
  - The set of k=1 trials with 0<D<Z/R equals the union of lists 1 and 2 in every case.
  - The minimum is unique: D=2 at q=2Z, then q=Z with D=4.
  - For R=5 there is also D=3 at q=3Z.
  - There is no D=0.
  
  Since Z³>3·10⁶ for these Z, **k≥3 was not exercised here.**
* **B. Actual primes.** For (R,Z,T)=(9,47,100), (5,31,68), (21,47,100), (13,107,220) I took the least prime in §7's class, with p of 30–96 digits. In each case:
  - p≡1 (840) and the least nonresidue is Z.
  - The negative trials q≤T have the unique minimum D=2 at 2Z, with v odd.
  - An exhaustive seven-row z78 search finds **no hit at period ≤T**.
  - The II2 triple at f is exact, and H_ES∈(T,f].
  
  Since T<Z², only the first digit −R matters here. These are small-Z instances, not a test of the asymptotic digit lemma.
* **C. k=3, bounded experiment.** For 300 random g mod Z³ and h≤H, I found low-D k=3 trials at rates 1/300 (5,31), 0/300 (5,71) and 2/300 (9,83). Every hit satisfied (11) and a≡Rb. This confirms that the k≥3 removal is a genuine generic condition on g, which §6 handles by measure, and not an automatic one. The experiment is incomplete in h.
* **D. Symbolic checks (sympy).** I checked:
  - the 4x−p formula;
  - (13);
  - αt(u−v)²=lA²+CA−α;
  - the norm identity;
  - the list-2 identities;
  - the D(p+v) identity above.

*Bug disclosure.* My first run B used a Miller–Rabin routine that misclassified 41 as composite. That dropped 41 from lcm(1..T) and produced a spurious D=1 at q=41. I fixed the routine and reran; the results above are from the fixed run. Run A did not depend on that routine.

**Not checked:** §§1–5 (the digit lemma, the R=221 exception and the power-saving exceptional set); asymptotic k≥3 coverage; the BV/sieve constants beyond the hand check; ET Prop 1.9 itself; DEDEKIND Thm 4.5 itself; no Lean.

## 3. Required fixes (all minor)

1. **§9, fixed-letter paragraph:** say that the divisibility vs−1 | p+v uses D=1, citing the identity D(p+v)=(D−1)(v−r)+r(vs−1). Label the paragraph **CONDITIONAL** (prime tuples). Note that qualitative Dickson suffices there, because only the stripped-form primality and sterility are used. Cite DEDEKIND_ES Thm 4.5 for the decoder.
2. **§1, list 2:** state (h,Z)=1. List 1 only implies it.
3. **§1, after the bullets:** state the R=5 exception explicitly: D=3 occurs at q=3Z when 3Z≤T. Replay A shows it.
4. **§8, first paragraph:** add one sentence. The z86 correction (`REVIEW_WILD_SUPPLEMENT_OPUS.md` §3.2) **stands for z86's construction**. This note removes the `D(0)=1/4` exception only in this family. Constant A needs the extra forms pk+1, which qualitative Dickson suffices for. Affine A needs the quantitative HL abundance. Higher-degree A needs neither.
5. **§0 Label:** list the §8 inputs explicitly: quantitative HL, Elsholtz–Tao Prop. 1.9 (Cited Thm ET19), Dirichlet and the §3 norm bound. Add DEDEKIND_ES Thm 4.5 for §9.
6. **§7:** "Every ET period through T was excluded by π" should cite the fact that z78 §6's period m is the modulus of the class, together with the digit lemma's "at any period".
7. *(Optional)* **§6:** state ε<1/4 or similar for the geometric sum over k.

None of these changes the result, the scope or the triage.

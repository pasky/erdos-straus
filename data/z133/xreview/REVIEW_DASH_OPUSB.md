# Hostile review B of z133 DASH at `83864fa26` (focus §§5–7)

Reviewer: Claude Opus (independent, other lab than the Astra author). Object: `git show 83864fa26:notes/z133/DASH.md`.
The diff `b09c49574..83864fa26` touches only that note (scope tweak in §0, new Extension paragraph, new §§5–7). No
scripts or data were added by the lane. Compared against FALL at `8e5b3c8a8`/`a7d4abc1f` (§§5–7).

**Verdict: ACCEPT-WITH-FIXES** (minor; no conclusion changes). No CLAIMED proof; nothing about ES; no major flaw.
**Triage:** I agree with NULL for STATUS. There are no master-file quotes of FALL or DASH at HEAD or at `83864fa26`, so
no consistency duty is triggered. At export, a FRONTIER §6 or WAVES line may record that the GRH linked-label exponent of
FALL §5 (max label ℓ^{5+o(1)}) is now ℓ^{4+o(1)} with fixed g and ℓ^{13/4+o(1)} with adaptive g.

## 1. What was checked, line by line

### §5 setup and the sign gap
* **Size.** X=M^{3/4}R^{10} gives Q∈(X²,4X²] and m=ℓPQ=ℓM^{3/2}R^{20+o(1)}. Since M≤ℓ^{3/2}R^{O(1)} we get m≤ℓ^{13/4+o(1)}.
  The debts are H≈m/4 and b≈m/E². So ℓ≤(log p)^{4/13−ε} gives o(log p). ✓
* **Every prime ≤2X other than ℓ has χ=+1.**
  * Shared case: 2X≤2ℓ^{9/8}R^{11+o(1)}<Y₀=ℓ^{3/2}R. ✓
  * Independent case: q is least, M=qr≤2Rq, and 2X<q⇔q^{1/4}≫R^{10.75}, which holds since q>ℓ and R=ℓ^{o(1)}. ✓

  This is the key new idea, and it is correct. It is also consistent with FALL §7. There, every p has no negative prime
  through ℓ^{2−ε} except ℓ, so it falls in DASH's shared case, where both DASH labels exceed ℓ². The opening label n=qr
  of the independent case is not in FALL §7's population.
* **"§3 with auxiliary g=1".** g enters §§2–3 only through coprimality and size. With g|B chosen later, the bank
  primes avoid 2GDM, so (g,G)=(g,a)=(g,M)=1 and (a,H)=1⇔(m+1,a)=1. The congruence at ℓ (64pG≡−1, 4H≡1) does not
  involve g. ✓
* **Bank B and the primes of P.** Both are selected by the GRH character projector. The error terms are as stated:
  l⁷ against l¹⁰, and √x·l^{.4} against x·2^{−s−1} with x=exp(l^{.2}). The bound B=exp(O(l^{.1}log l))=E^{o(1)} holds. Every
  prime of P is ≡1 (4), lies below ℓ and has (h/r)=1, so (−pg/r)=1 for every g|B. ✓
* **The class (8).** One unit class γ mod C=64BDM: the factors ℓ and P are units, and 64BD and M are coprime. ✓

### Counting (9) and the supply
* **The (9) shape.** UVφ(c)/c²+O((√c+(U+V)/c)c^{o(1)}) is standard: Estermann |S(a,b;c)|≤τ(c)c^{1/2}(a,b,c)^{1/2}, plus a
  complete-period split for long ranges. The sketch in the note is adequate. **Replayed numerically** (see §3): the error
  was ≤0.12·√c at 4 moduli (prime-heavy, squarefull and with 999983 as a factor), on progressions with unit steps and
  lengths up to 1.5c.
* **Sieve.** The densities are 2/r−1/r², and 3/r−2/r² at r|a. a is odd, so no local density is total. They are
  multiplicative, of dimension 3. Remainder at d≤L=exp(l^{.99}): d² class pairs × √C·C^{o(1)} gives L³√C=√M·R^{o(1)},
  using L=R^{o(1)} because l^{.99}=o(l/√log l). The main term is X²φ(C)/C²·∏ ≫ √M·R^{20−o(1)}/l⁴. The fundamental-lemma
  ratio log L/log Z=l^{.01}→∞. ✓
* **Residual conditions.** The primes r|a above Z and r=ℓ cost O(X²/(Cr)+1) integers each, times exp(O(l^{.02})) pairs
  per Q. Negligible. ✓

### §6 deletion and the rank argument
* **Reciprocity.** h≡3 (4) and m≡−1 (4h) give (h/m)=1. So v(m)=1, v(P)=1 and v(Q)=e. ✓ (replayed: 0 failures in
  26 toy instances)
* **Small divisors, Z<f≤M^{.4}.** Harmonic sum per dyad O(2^{−s}). Loss O(l·2^{−s}X²/C), plus M^{.4} rounding. ✓
* **Large divisors, f≥M^{.4}/2.** (9) at c=64DM with steps B. The cardinalities are F/B and X²/(FB)≤M^{1.1}R^{20}.
  The error is √M·R^{o(1)} plus M^{0.1}R^{20+o(1)}, both below the supply, because M^{0.4}≥ℓ^{0.4}≫R^{20}. The main term
  is O(2^{−s}X²/C). ✓
* **Multiplicity.** The factor exp(O(l^{.02})) is beaten by 2^{−s}=2^{−l^{.1}}. ✓
* **Squarefreeness.** Take Q′, the product of the primes to an odd power. Then v(Q′)=e lies in the forbidden set, so
  Q′=Q. ✓
* **Single relation.** A relation ∏_{U}v(r)·e^a j^b=1 can take three forms:
  * U=∅ is trivial by the independence of e and j;
  * U proper is forbidden;
  * U=all forces (a,b)=(1,0).

  The targets satisfy (−p/ℓQ)=(−p/m)·(−p/P)⁻¹=1, because (−p/m)=(−1/m)χ(m)=(−1)(−1). ✓ (replayed: 0 failures)
* **Rank and choice of g.** The rank is ≤2+ω(Q)=O(l^{.02})<s, so the solution coset has ≥2 elements. |S| is odd, so
  g≡3 (4), g≠1, (g,D)=1 and g=E^{o(1)}.
* **Consistency with §1.** ψ_g(ℓ)=(−1/ℓ)(g/ℓ)=(−1/ℓ)(−p/ℓ)=(p/ℓ)=(ℓ/p)=−1, as §1 needs. ✓

### §7 roots with adaptive g
* **Point bound for Q mod P.** It is ≪l⁴exp(O(l^{.02}))/P via CRT (P is coprime to C, X²/C≫P), multiplicity and the
  post-deletion supply. ✓
* **The cosine product.** It depends on Q only through the residues (m/r)^{−1} mod r, r|P. These are independent and
  uniform under the uniform law on Q mod P. t_r depends only on (p,g,r). ✓
* **Primes of P dividing i.** At most O(l^{.3}) of them. ✓
* **Markov and union bound.** Over E^{20} frequencies, 2 shapes and 2^s values of g, with the l⁴e^{O(l^{.02})} density
  loss: exp(120√l+o(√l)) against 2^{−J₀/2}=exp(−346√l). ✓

  The bound holds for **every** g|B, so choosing g afterwards (a function of the pair) is legitimate.
* **Interval.** The interval length H/(E²·32gDm)≥E^{−4} needs g=E^{o(1)}. ✓
* **Hensel deletion.** Uses ℓm/P>m⇔P<ℓ. ✓
* **Count of b.** 2^{J₀}E^{−4}=E^{689}≥E^{600}. ✓
* **Shapes.** Standard b=16gD(1+2z′) gives w odd. Signed b=2g(1+2z′). ✓

### Transfer with composite squarefree g (§1 reused)
The levels k₁ and x₁=HV₁ only use g|H, g|b, (b,V₁)=1 (from the primality of p and b<p) and the squarefreeness of g
(CHARGE §3). Nothing needs g prime. The further standard lift reduces 16g→g with root 4Dw, so it is unchanged.
"χ(integer)=+1 since g<ℓ" should read "all primes of g are below ℓ", which is true here. **Replayed exactly** (§3): 25
toy instances with composite g|B chosen adaptively. In each, the rational identity 4/p=1/x+1/(pFhc)+(u/h)²/(TFVc)
holds, and the credit/debt pair is exactly (H,b).

## 2. Required fixes (by location)
1. **§3 independent case and (4).** "M≤Y₀R^{o(1)}" is false there. With q≤Y₀ and r∈(R,2R], we only have M=qr≤2Y₀R
   =2ℓ^{3/2}R².
   * Correct (4) to `M≤Y₀R^{1+o(1)}`.
   * Correct §5's "M≤ℓ^{3/2}R^{1+o(1)}" to `R^{2+o(1)}`.
   * Correct §4's main term "≥ℓ^{−3/2}R^{−1−o(1)}" to `≥ℓ^{−3/2}R^{−2−o(1)}`.

   Nothing else changes: the error is ℓ^{−3/2}R^{−5+o(1)}, n≤ℓ^{5/2}, m≤ℓ^{13/4+o(1)}, and the shared case keeps
   M=ℓ^{3/2}R^{o(1)}<Y₀, which is what its sign argument needs.
2. **§0.** State explicitly that this narrows FALL §5's open linked window "2 to 5" (FALL §0 Scope §§5–7) to 2 to 4, and
   to 13/4 with adaptive g, for the larger label. Add that FALL §7's lower bound (both labels ≤ℓ^{2−ε}) lies entirely in
   DASH's shared case and is not contradicted. Also reword "if only the second label must contain ℓ" as "with only the
   second label required to contain ℓ". As written, it reads like a hypothesis.
3. **§6, first paragraph.** "8·2^{−s}φ(B) classes modulo B" should read "modulo 4B". Alternatively, since {1,j,e,je} is
   closed under j: "4·2^{−s}φ(B) classes modulo B". This is cosmetic.
4. **§5 Label (Extension paragraph).**
   * Name the GRH character selections used for the bank (mod 4ℓ) and for P (mod 4B); "the above inputs" covers them
     only implicitly.
   * Give a citation for Estermann's composite-modulus Kloosterman bound used in (9).
5. **§1, "since g<ℓ".** For the §5 reuse, write "since every prime of g is below ℓ".
6. **Review line.** Point it to this file.
7. **Optional.** "φ(C)/C≫1/l" can be sharpened to 1/log l. The stated version is merely weaker; no change is needed.

## 3. Replays (scratch `mktemp -d`, uv, `ulimit -v 2000000`, `timeout 45`, one process each)
* **`t9.py`: (9) numerics.** Moduli 255255, 2042040, 2999949 and 7³·11²·13. 6 random trials each, with random unit
  steps <200, lengths c^{.6}–1.5c and unit β. Worst |N−main|/√c was 0.058, 0.065, 0.118 and 0.049.
* **`toy.py`: signs, adaptive g and transfer.** 26 random primes p≡{1,121,169,289,361,529} (840), p~10^{12–13}, ℓ≥11.
  B consists of 7 primes h≡3 (4) in [20,400] with both signs (h/ℓ). Q is squarefree, with m=ℓQ≡−1 (64B) and every
  prime of Q having χ=+1.
  * v(m)=1 failures: 0. Target-product (−p/m)≠1 failures: 0.
  * An odd-weight g|B with (−pg/r)=1 at every r|m existed in 25 of 26 cases. The 26th is consistent with an unsieved
    forbidden subproduct, which DASH deletes.
  * The exact Fraction identity held, with credit=H and debt=b, in 25 of 25 cases.
  * The size conditions k<p and p^{o(1)} are **not** exercised at toy scale; they are analytic.

## 4. Not checked
* §§1–4 beyond spot checks. I verified the §2 congruence M≡α (4G) and the bound M≥8G^{3/2}. I did not re-derive
  CHARGE §3, the Ankeny/GRH constants or the Erdős–Turán constants.
* The exact form of the fundamental lemma used (I accept the standard κ-dimensional version), and (9) beyond the
  numerics and the standard Estermann route.
* Any instance at true scale: that is infeasible, since ℓ must be large and R=ℓ^{o(1)}.
* The external Lean GRH status (taken as stated in z84).

## 5. Residual-problem assessment
The §7 closing paragraph is honest. The extension shortens the second label and makes g adaptive. It does not touch the
tied divisor test w|J, nor the class modulo b of the forced second negative prime. Any future claim of payment must
attack exactly that, not label size. The 13/4 exponent is the natural limit of this route. It is 1+(3/2)·(3/2): the
Weil square-root barrier, X²≫C^{3/2}, applied to an opening norm of size ℓ^{3/2}. I see no hidden gain or loss.

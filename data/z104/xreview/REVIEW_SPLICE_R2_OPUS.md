# Hostile cross-lab review (Opus), supplement R2a: z104 SPLICE

**Assigned range:** `62c03b1a5..2801d3c8e`, one commit, `2801d3c8e`. It adds §§9–10 to `notes/z104/SPLICE.md` and `scripts/z104_splice_carry.py`, and edits §0, §5 and §§6–7.
**Earlier reviews:**
* `REVIEW_SPLICE_OPUS.md`, with its erratum;
* `REVIEW_SPLICE_R1B_OPUS.md` (`9edc7de46`).

**Dependencies of §10.** All of the following were imported, not re-derived.
* Analytic inputs:
  * BV with a fixed modulus;
  * the Rosser–Iwaniec linear sieve and the Iwaniec semilinear sieve (f, F at the stated s);
  * the vector-sieve presieve of Nath–Xie §3.3, through z82 `GAP11_JLL` §4.1 Thm 3a, which was reviewed and accepted by Opus in R1–R3 and OPUS2;
  * Mertens in fixed classes;
  * the Selberg–Delange weak limit for the split-only harmonic measure (z81 §11).
* §6 now cites Elsholtz–Tao Prop. 1.7 explicitly. I did not check the source.

## Verdict summary

| item | verdict |
|---|---|
| Prior fixes from R1/R1b | **Applied correctly.** The R1 alignment erratum is cited, the ET statement is added in §6, and the cyclic quotient is stated in §7. My optional §8 "p ≳ 10²²" remark was not adopted, which is acceptable. |
| §9 decoder: h \| w² ⇔ Type II at level e | **Correct** (both directions). The h∤w, w∤h remark and the squarefree-h remark are correct. |
| §9 carry identity h=(k−1)w+K and the k=2 "double" | **Correct.** h \| K² is necessary, and sufficient when (h,k−1)=1. |
| §9 examples: 1724209, 5569, 1201, 132409 and the dyadic release | **All verified.** Type II levels were checked by an independent exhaustive Y-loop. |
| §9 "unshifted refactor never pays" | **Correct.** The size argument skips a valuation step; a one-line parity proof is available (see §2 below). |
| §10 large-divisor restriction (11) and the j=0 resonance | **Correct.** |
| §10 changed vector sieve (linear second direction), switched upper bound, constants | **Correct relative to the imports.** I re-derived the normalization independently and recomputed every constant (§4 below). |
| §10 theorem: hypotheses and quantifiers | **Correct and properly scoped.** |
| Label, triage BARRIER-SCOPED, STATUS delta none | **Endorsed.** One FRONTIER §6 line is appropriate (wording at the end). No STATUS change. |

I found no errors requiring a fix. No CLAIMED item arises.

## 1. Prior fixes

* The §0 Review line now cites both earlier reviews, and §5 notes my corrected (8,39) alignment.
* §6 now has the ET statement: f(p)=f_I+f_II ≪ p^{3/5+o(1)} at prime p, which is what the deletion needs.
* §7 now says that rank ≥2 at every prime makes the quotient cyclic of order Δ.
* The text of §§1–8 is otherwise unchanged apart from §0. I diffed it.

## 2. §9: carry identities and examples

**Decoder.** Write h=gh′ and w=gw′ with (h′,w′)=1.
* h | w² ⇔ h′ | g. So d=g/h′ is integral, dA²=h, dAC=w, and dAB=ew−h=Z.
* Then e | A+B gives the Type II triple (Z, pdAC, pdBC).
* d | Z/A holds because Z/A=dB, and e | p+4dA² holds because p+4dA²=e(4dAC−1).
* Conversely, (h,w)=(dA², dAC) decodes back to A, because gcd(A,C)=gcd(A,A+B)=1.
* Because (A,C)=1, "h | w ⇔ A=1" and "w | h ⇔ C=1" hold. A squarefree h dividing w² divides w. ✓

**Carry.** Substituting n=ks and P=4mks−m−ks−H gives h=H−(k−1)m+(k−1)s−et. Since k−1+kq=e, this is (k−1)w+K. Then (k−1)²w²≡K² (mod h), which gives the necessity/sufficiency statement. ✓

**1724209.**
* Seed: (a,b,c,d)=(9,123,7,14), m=63, n=1722, H=1107, p+4H=251·6887. Prime, ≡529 (mod 840). ✓
* My Y-loop finds **no** Type II solution at the levels 251, 6887 and 391.
* The z89 non-Type-II budget tests at those levels were replayed only by the author's script, which passes.
* Double: t=3, h=396, K=−462, 396 | 462² (quotient 539), w=858, g=66, giving (6,6533,13,11).
* Level 503 has exactly one Type II triple, (431178, 1479371322, 1610788807771). This matches the note and differs from z89's 2999 exit (431802,…) and its 179 Y-exit (z89 `OBSTRUCT` tables).

**Universal seed.**
* m=1, H=2, n=(p+11)/12 odd. ✓
* At 5569: r=15, s=31, t=7, h=9 | 33², w=24, giving (3,469,8,1) and the unique level-59 triple (1407,133656,20894888). ✓
* At 1201 there are no Type II triples at levels 3 and 403. ✓
* At 132409: (5,7,17,14) gives p+140=339·391. **None** of the 24 levels 4r−1 with r | 8330 has a Type II triple (independent Y-loop). ✓
* Dyadic release: r=8, e=31, w=1078, h=308 | 1078², giving (2,215,7,77). The triple (33110, 142736902, 15344216965) is one of the four level-31 triples I find. ✓ The note honestly says r=8 shares the prime 2 with 8330.

**Unshifted refactor.** The note's size argument is correct. The step "h | s² ⇒ h | (3−r)²" is left implicit; it follows by comparing ℓ-adic valuations in h=(r−1)s+(3−r). There is a simpler complete proof: r and s are odd, so h=(r−1)(s−1)+2≡2 (mod 4) can never divide the odd squares s² or r². (Optional fix.) As a replay, for all 9496 (p, r | N, orientation) cases with hard p<3·10⁵, h≡2 (mod 4) and h∤w². The carry identity h=2r−3t, w=3(t+1) also held on the same range.

**Exhaustiveness.** The script's "opposite divisor" test is exactly Type II at the given level. Divisors d≡−d′ (mod e) give coprime a=d/g and b=d′/g, with ab | lcm(d,d′) | Z, and (g,e)=1 because (Z,e)=1. The converse is trivial. ✓ The author script runs in 0.2 s and passes every assertion.

## 3. §10: large-divisor restriction

* We have P=3N−3. Reducing Z=dAB with B=C(4r−1)−A modulo G=gcd(r,N+j) gives G | dA(A+C)−3(j+1). ✓
* A≤B gives B≥Ce/2≥rC, so dAC≤Z/r≤X/R.
* Away from (11), G divides a nonzero integer of size ≤ X^{O(1)}, giving X^{o(1)} choices.
* For each G the multiples r≤X/(dAC) number at most X/(G dAC), and (d,A,C,r) determines p.
* Σ_{dAC≤X} 1/(dAC)=O(L³) gives O((2J+1)X^{1+o(1)}/R). ✓
* For j=0, dA(A+C)=3 forces d=A=1 and C=2, so p=28r−11≡3 (mod 7), which contradicts p≡1 (mod 7). ✓
* The "at a hit" identity 3(N+j)=r(4dAC−1) is also correct.
* The theorem uses only j=0, R=X^{.001}. The exceptional set X^{.999+o(1)} is o(X/L^{5/2}). ✓

## 4. §10: changed vector sieve, switched cost and constants

**Set-up.**
* x₃=(p+3)/4≡1 (mod 630) ⇔ p≡1 (mod 2520), with φ(2520)=576 and φ(630)=144. ✓
* N=(x₃+2)/3≡1 (mod 210), so N is coprime to 2·3·5·7.
* For ℓ>7 the x₃-root is p≡−3 and the N-root is p≡−11. These are distinct (ℓ∤8). The N-root at 11 is p≡0, impossible. So f=[ℓ≠11] and the joint density is 1−(i+f)/(ℓ−1).
* If all prime factors of x₃ are ≡1 (mod 3) (and 3∤x₃), then every divisor of x₃ is ≡1 (mod 3). So no Type II triple at r=1, e=3. ✓
* The inert tail has zero or two factors, by parity (x₃≡1 mod 3) and a>1/3. ✓

**Lower bound.**
* Levels: z₁^s z₂⁴=X^{as+4b}=X^{.499}, with s=(.499−.004)/.445=1.11236∈(1,2). ✓
* The vector main term f₁F₂−F₁(F₂−f₂) ≥ f₁−F₁(F₂−f₂) uses F_lin(4)≥1, which is the same monotonicity argument as z82's L/U argument. ✓
* The semilinear f and F are valid for 1≤s≤3. The linear f(4) and F(4) formulas are the correct ranges (2≤s≤4 and 3≤s≤5).
* Computed with mpmath:
  * D=1.50590, f_half(s)=.47007, F_half(s)=1.42782;
  * f_lin(4)=.97835 (>.97 ✓);
  * F_lin(4)=1.02164 exactly, and the note's bound 1.05891<1.061 ✓.
  * Lower factor: **.408** with the exact values, **.343** with the note's stated bounds. Both exceed .30. ✓

**Switched upper bound.**
* I re-derived the normalization independently. Per (m,r₁) the bound is

  Y/(144 log Y) · e^γ F_lin(4) V′ w(mr₁) / ((δ/2) log Y · bL),

  with log Y=(1−t−v)L, the split measure C_m√L d√v/Γ(3/2), and the inert measure dt/(2t). This gives

  (C_mV′/V)·√a·e^γ·F_lin(4)·J₂/(δ·Γ(3/2)) in units U.
* **C_mV′/V=e^{−γ/2}.** I checked this independently from local factors. At an inert ℓ the ratio is 1. At a split ℓ, (1+w/(ℓ−1))(1−(1+f)/(ℓ−1)) = 1−f/(ℓ−1), so the ratio is again 1. The Mertens part gives e^{−γ/2}.
* Since e^{γ/2}/Γ(3/2)=D, the coefficient is D√a F_lin(4)/δ, as stated. ✓
* Levels: Y^δ X^{4b} ≤ Y^{.499+o(1)} because Y≫X^a. ✓
* The roots at ℓ | mr₁ are absent (−3 and 2/3 are units mod ℓ). The 4mr₁r₂−3 root and the N-root coincide only at 11. ✓
* Constants:
  * J₂(.445)=**.100343** by direct quadrature, consistent with z82's certified bound <.101405;
  * δ=.490011;
  * upper cost **.210** with exact F_lin(4), **.2206** with the note's bounds. Both are below .24. ✓
  * The margin is ≥.12 with the stated bounds (≈.20 exact). That is much more comfortable than z82 Thm 3a's.
* As a control I recomputed z82 Thm 3a's own margin: (lower−switched)/A=.00839 > 1/250. ✓ This matches the claim there.

**Hypotheses and quantifiers.**
* The statement is: for all large X, ≫X/L^{5/2} primes p≡1 (2520) in (X,2X] such that every Type II triple has r>1 and gcd(r,N)=1.
* r=1 is excluded by x₃ being split-only.
* 1<gcd(r,N)<X^{.001} is impossible by the roughness of N.
* gcd ≥ X^{.001} forces (11) at j=0, which is impossible, outside an o(U) exceptional set.
* The scope statements ("not Dickson", "no claim on Type I or other Type II exits", "primes not assumed to be failures") are accurate.
* Minor wording point: §0 says "≫X/log^{5/2}X hard primes" without "in (X,2X], p≡1 (2520)". That is optional to add.

**Illustration only (not evidence for the asymptotic).** I took the 201 primes p≡1 (2520) below 1.5·10⁶; 123 of them have x₃ split-only.
* At none of these 123 does r=1 pay. ✓
* At 29 of them some Type II triple has gcd(r,N)>1. In every such case the least prime factor of N is ≤107. Primes with large least prime factor of N showed none.

## 5. Assessment

* §9 is a correct exact decoder (classical, as acknowledged) together with a correct carry identity and genuine examples. It gives no forcing mechanism, and the note says so.
* §10 is a correctly proved, scoped barrier relative to z82's reviewed machinery. On ≫X/L^{5/2} hard primes, no Type II payment can keep even one prime of the universal seed product N=(p+11)/12. It does not exclude rescue from other seeds or from other levels.
* Triage **BARRIER-SCOPED** is right. Suggested FRONTIER §6 line: "SPLICE universal-seed product preservation (z104 `SPLICE` §10, PROVED rel. BV, linear and semilinear sieves, z82 Thm 3a vector presieve): on ≫X/log^{5/2}X primes p≡1 (2520), every Type II level 4r−1 has r>1 and gcd(r,(p+11)/12)=1; §9 carries pay only on specific seeds (1724209, 5569, 132409 dyadic)."
* No STATUS change.

**Optional fixes:**
* the parity proof for the unshifted refactor;
* the §0 quantifier wording;
* name Nath–Xie §3.3 explicitly in the §10 theorem header, as z82 does.

## 6. Not checked

* The cited analytic theorems themselves (BV uniformity in the switched sum with modulus 630d, the Nath–Xie presieve details, the existence of the Selberg–Delange C_m). I relied on z82's reviews.
* The ET Prop. 1.7 source.
* The z95 `INTERIOR` §1 priority for the decoder.
* The z89 non-Type-II budget tests (pr, (pe+1)/4) at the 1724209 and 132409 levels: only the author's script checks these.
* The star-zero status of 5569 and 1724209.

**Replays.** All bounded (ulimit -v ≤1 GB, each ≤1.1 s). The reviewer code, kept in /tmp, consisted of:
* an exhaustive Type II Y-loop per level with exact Fraction checks;
* the unshifted-refactor and carry-identity scan over hard p<3·10⁵;
* an mpmath recomputation of every §10 constant, and of z82 Thm 3a's constants as a control;
* the 2520-class illustration up to 1.5·10⁶.

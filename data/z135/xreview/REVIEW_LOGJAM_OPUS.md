# Hostile cross-lab review: z135 LOGJAM (at 74588319a)

Reviewer: Claude Opus (side agent z135-rlogjam). Author: Astra. I read `git show 74588319a:notes/z135/LOGJAM.md` in full,
`git diff f5a0ead89..74588319a` (it touches only the note; no scripts or data), the 3097e3eb8→74588319a delta
(test-factor feedback, §7, §8), and `notes/z132/OPEN.md` §§1–3 for the shapes it inherits.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form and clarity. I found no mathematical gap. Nothing here is a proof
or a disproof of ES: the constructed primes are ES-soluble by design (★ is planted), so this is a method barrier.

## 1. What was checked by hand, line by line

* **(1) the X/S/Y tests.** For X, S and Y, `4/p − 4/(p+k)`, `4/p − 4/(p(k+1))` and `4/p − 4/(p(pk+1))` equal `k/N` with the
  stated N. Divisibility by 4 holds because p≡1 and k≡3 mod 4. A two-term split with coprime `u,v`, `uv|N`, `k|u+v`
  gives exactly the listed cases, since `p²∤N`. In S, `x+y≤(k+1)/4+1<k` forces the p-letter. ✓
* **Price and sign set-up (§4).** At the profile, Z,W≡211 mod 840, so p≡1 mod 840 and Z,W≡11 mod 20. Then χ(Z)=χ(W)=−1 by
  QR (−5 mod Z, Z≡3 mod 4, Z≡1 mod 5). For b≠5a, the shift `ap+b` is (a content supported on S)×(a prime with
  χ=χ(b)/χ(content)=+1). So the only active shifts through price T are p+5 and its multiples, and their negative divisors
  are sZ, sW with s|6a. Their lengths are ≤6s≤36T/5≤L. The ★ plant `p=4u₀V₀C★−u₀−V₀` is verified, with price u₀>T and l∈N
  coprime to every listed value, so l never enters the pool. ✓
* **§2 finiteness and the HJ ceiling.** (3) is checked: `5fA+eρD = 5f(i/U+t/C)+eρ(k/V+z/C)+6(Z+ρW)/C`, with `Z+ρW=1+ρ` at
  both local pairs and the factor 3 clearing ρ∈{3,1/3}. The rational is therefore integral and a sum of ≤4L+1 positive
  bounded-numerator unit-type fractions. The Kellogg–Curtiss-type induction bounds C, which gives finiteness. Length ≥4 is
  checked: at C=1, P=[5] would need `e≡−1 mod 5`, impossible for e|6. In (4), `t≡−fZ` and `k+5z≡−gW mod C₀` give
  `3[...]/C∈(1/n)ℤ`, with a constant independent of N. `(C,f)=1` and `s/(s,6N)=C/(C,N)=n` (for 6|N) are checked. ✓
* **§3.** The covering lemma (δ=2^{−L}, Lipschitz step, offset grids allowed) is correct. So is the summable-exclusion
  framework: fixed-m (HL) laws, a fixed-dimension upper-bound sieve for m≤√X, and trivial counting beyond with
  log^{O(1)}X tests. ✓
* **§5 coverage of label shapes.** The alphabet below p is: S (positive); sZ and sW; S times W-sized products (exponents
  unbounded); s(λZ+c) with s≪W; a bounded multiple of (λZ+c)(μW+c′); and mixed αp+βR+c with bounded s. Other products
  exceed p (Z²; Z times a mixed prime; Z·W²; residual shift primes; p+k; pk+1 at k=tW). pure sZW is positive. I found no
  missing shape. The sZ deletion is correctly placed in the W-choice and sW in the Z-choice, with n≥s^η forced by (4)
  for s>s₀. The order S→s₀→N→W→H→Z has no circularity. ✓
* **Feedback closure (the new part).** Every new feedback form lands in the alphabet:
  * split `k+1=R(6R′+j)/5` gives an R′-only affine prime;
  * a nonsplit mixed k+1 gives the shape αp+βR+c with c>0;
  * k+p and pure-W pk+1 exceed p;
  * pure-Z and mixed pk+1 go to the quadratic list (§7).

  Primes of N outside S cannot appear, because contents are matched; l and W are handled separately. ✓
* **§6 payments.**
  * Pure levels: the y=5x case and the λ/c case are reduced to fixed rationals mod R. For the y=5x case, `(x,k)=1`,
    t|6, then t≡1 mod 4 gives t=1, and 20∤R+1 and 20∤R+p since both are ≡12 mod 20. For the λ/c case, c=5λ would need
    the integer factor 5/(4c²).
  * Mixed levels: the polynomial-divisibility reduction is valid. The only split S case is α=1/5 with exactly the two
    monomial options, both refuted. In option 2 the step "j|6y" holds because gcd(j,F)=gcd(j,6R′)|6.
  * Affine-level Y count: I rederived e, `(θhe−x)p=xe+h−γhe`, the nonvanishing via the nonsquare discriminant,
    x≫√P, `θd(x−y)²=Ek²+γk−θ` and the Pell form. The discriminant is negative for tZ and for R=Z, and is not a square for
    R=W at large W. The count O(P^{1/2+ε}) is correct. ✓
* **§7 short-ratio lemma.** The digit product lies in [d, 2^L d]. d and r are linear in the largest digit with u>0. The
  relation `−ur≡wv−uz mod d` is correct, and so is the case ℓ|u (then ℓ|v, and the homogeneous form vanishes mod ℓ). The
  sign `wv−uz<0` follows from strict monotonicity. With no negative rational root the dividend is nonzero, and Rankin
  gives M^{o(1)} values of d. The application is correct: the H-conditioning makes quadratic-list primes outside S′
  exceed H. Since H > p/l for every Z-affine prime l, they cannot co-occur. (5) follows from p≡−r mod d. The loss
  O(H^{−1/(2L)}) beats the (log H)^{O(1)} conditioning cost, with no uniformity of (HL) in H. ✓
* **Corollary (Dickson, exponent cap E, no Y).** All grid tests are finitely many and the CRT class is fixed, so the
  refined tuple is admissible. ✓
* **§8 (unconditional).**
  * Supply: the sieve has dimension ≤D at level P^{1/4} and sifting range P^δ, with BV via Cauchy. The signs of Q_j and
    small primes, and ★ with u₀=1, are fine.
  * Short words: (5) holds with the menu polynomials, and the loss is P^{1−δ/L+o(1)}.
  * X and S: I rederived all six congruence reductions: `F(−4hx²)`, `4hx²+1`, `F^hom(−y,x)`, the resultant (nonzero
    unless there is a root ±2√(−hy²)), `F(−4hy²)` and `F^hom(−1,4hx²)`. Each dividend is nonzero by the
    negative-root hypothesis. The +1 terms are absorbed (y≥r/2, interval ≥z), and the loss is P^{1−δ/4+o(1)}. ✓

## 2. Independent replay (scratch `mktemp -d`, uv+sympy, `ulimit -v 1e6`, each run under 45 s)

* **§2 pure-word formula** for d=sW and d=sZ: A, t, M, z, D, k, R against the actual HJ(p/d), for random primes Z,W with
  p=6ZW−5 prime, s≤39 and W>5C. **3198 cases, 0 mismatches**, and length ≤6s in every case.
* **Initial lengths** (h=1,2,3,6) are 6,4,4,6 for both hZ and hW, matching OPEN §1.
* **§7 monotonicity:** r/d strictly decreases in every digit. 20000 random words, 0 failures.
* **§6 pure levels:** brute-force X/S over all divisor pairs at k=tR (t≤12, k≡3 mod 4) with p+k, k+1 = (cofactor ≤1000)×prime.
  * With W≥10⁴: **204 tests, 0 hits**.
  * With W=211 and uncontrolled small cofactors, there were 2 hits (e.g. Z=888091, x=302, y=33,
    −5x+y=−7·211). These are artifacts of "R large relative to fixed contents" failing. They do not contradict the
    asymptotic argument, but see fix 5.

**Not checked:** the external dependencies DEDEKIND_ES Cor. 4.6 (length ≤3 pays), z127 WILD §2 (prices ≤4 pay), VEER §6
(credit-one completeness), and Z68_SIGN Lemma 1(ii). These frame what a "payment" is; the "misses" conclusions do not use
them. Also not checked: item 2's (g,R)=O(1) in every sub-shape (I spot-checked the first shape and the c′=0 product), and
the exact exponent E_L. There was no numeric replay of the mixed-level or split-S identities beyond the hand check, and
no test of (HL)-level frequencies (impossible).

## 3. Challenges and scope

* **Claim strength is correctly scoped:** fixed (T,B,L) and then p; "no fixed bound suffices"; no uniformity. The note
  says nothing about ceilings growing with p (for example L≍log p), and the report should keep that explicit.
* **Monotonicity in L** for smaller ceilings is valid, because admissions, feedback and tests are all monotone.
* **What the barrier does not touch:**
  * multi-label joint tests;
  * levels k not of the form qu/v with u,v≤B;
  * feedback from numbers other than prefixes and the three dividends;
  * leastness of the failure.

  The note says all of this (§1 "No extra hypothesis…", "What failed", §8 "Scope and gap").
* **§8's hypothesis "no negative rational root" is essential and honest.** It excludes exactly ap+b, which is why §8
  does not supersede the conditional theorem.

## 4. Required fixes (form and clarity; none changes a conclusion)

1. **§0 Result, last sentence.** Replace "The examples have ★ elsewhere" with an explicit statement: the constructed
   primes are ES-soluble through a planted ★ at the price-u₀>T shift p+u₀, so this is a method barrier, not evidence
   against ES.
2. **§0 Label.** "The corollary after §7" should read "the Corollary in §7". Review should be updated to cite this file
   (cross-review: one Opus; a second review is owed before any upgrade of §8's PROVED tag beyond internal).
3. **§8 Theorem.** State the dependence of the constants. δ and C=D+1 depend only on D. The implied constant, "large P",
   and "sufficiently large Q_j" depend on the menu, B, L and the Q_j (and the ★ prime f).
4. **§6, split S, option 2.** Add the one-line justification for j|6y: 5j|yF and gcd(j,F)=gcd(j,6R′)|6.
5. **§§4–6.** Add one sentence fixing a threshold: "W≥W₀ and Z≥Z₀(W), where W₀ depends on the dictionary, its rescalings
   and the fixed contents". All the "fixed rational ≠0 mod R" steps need R to exceed the content bounds (cf. the small-W
   replay hits).
6. **§5, sW case.** Spell out the chain: from n<s^η get s≤(6N)^{1/(1−η)}; W≫_N 1 makes the §2 formula valid; then (4)
   with an N-free constant gives s≤c_L², which is ≤s₀. The current sentence is correct but compressed.

## 5. Triage

I agree with **BARRIER-SCOPED**. The main theorem extends OPEN (z132) from ceiling 6 to an arbitrary fixed ceiling, with
unbounded pooling and the X/S/Y feedback, under fixed-list (HL). It should merge into the existing OPEN line in FRONTIER §6,
not get a new line. Its Dickson corollary (X and S, capped exponents) upgrades OPEN's own hypothesis range.

§8 is a separate **BARRIER-SCOPED / METHOD-CX** line: initial pools from polynomial menus without a negative root,
including the shifts p−Q_j, unconditional relative to BV. **STATUS delta: none** (agreed).

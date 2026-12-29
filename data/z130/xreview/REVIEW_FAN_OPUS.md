# Hostile cross-lab review of z130 FAN at `10c22c875` (Opus)

Reviewer: Claude Opus (side agent z130-rfan). Object: `git show 10c22c875:notes/z130/FAN.md` (the commit adds only this
65-line note; no scripts or data). Inputs read: HEIR at `bdaa9c043` (§§1–4), CHARGE §3 at `10c22c875`, SIGN §2
(prime-character estimate), and both HEIR reviews (`becd221ff`, `966b1faca`) together with the HEIR diff to `d876f4ba8`.

**Verdict: ACCEPT-WITH-FIXES.** I found no CLAIMED proof of ES, no major flaw and no circularity. Every deduction I could
check by hand holds, including all exponent budgets, for sufficiently large p and with no effective onset. The fixes are
about form, scope and labels. I agree with triage **NULL**, STATUS delta none.

## 1. What is proved (my restatement)

Fix a large hard p, X=p^.05, J=⌊L^.8⌋. Take any integer A≤X^.1 and any s with s=1 or s≤exp(.001J). Then there are
X^{.5−o(1)} values b∈(X,2X). For each such b:

* the level k₀=(p+4A²b²)/t has an unrestricted minimum with exhibited (credit,debt)=(A,b);
* the level k₁=(p+4Gu²)/(4bs−1) has an unrestricted minimum (bs,c), with c in HEIR's stage-2 class and
  c≍X e^{−.001J}, and there are ≥e^{.5J} such c for each b.

Both minima are certified by the CHARGE §3 lock. The link between the two levels is numerical only: the integer b is the
debt at k₀ and divides the credit at k₁. **New relative to HEIR:** the first HEIR test (1) is *forced* to pass. b is
planted so that n=4bs−1=Pq with q prime and (−p/q)=(−p/P). The price is a *rise* A→b, with b≫A by a power.

## 2. Line-by-line checks (by hand)

**§2, the prime t.** t≡4A−1 (mod 8A) gives t≡3 (mod 4), t≡−1 (mod A), (t,A)=1, and ℓ=(t+1)/4A odd ✓.
* Since p≡1 (mod 4), (−p/t)=−(t/p). The condition is therefore a twist ramified at p, independent of the class mod 8A,
  hence nonprincipal ✓.
* Main term ≫X^.22/φ(8A)≥X^.12/8, against the GRH error X^.11L² ✓. This is exactly where A≤X^.1 is used, with margin
  X^.01.
* Roots b≡±β (mod t) with β≢0 exist. 4βs≡1 and −4βs≡1 cannot both hold, so one root avoids 4bs≡1 ✓.
* Primes of ℓ: some unit b avoiding 4bs≡1 always exists, including at 3 (and at 3∣s) ✓.

**§2, the incoming level.** p+4A²b²≡1 (mod 4) and t≡3 give k₀≡3 (mod 4) and 0<k₀<p ✓.
* Recomputed: t·x₀=p(t+1)/4+A²b²=A(pℓ+Ab²) ✓. So A∣x₀ and t∣y:=pℓ+Ab² (over t), using (t,A)=1.
* A prime r∣(b,y) divides pℓ, so r=p (impossible, b<p) or r∣ℓ (excluded by the class) ✓. Hence (Ab,x₀)=A and the lift
  G=1, u=Ab has (credit,debt)=(A,b) ✓.
* CHARGE §3 with g=1, R=A²b², U=Ab, D=A, W=b>1: x₀/k₀≈t/4≤p^{.011}, R≤4p^{.11}, k₀≥p^{.989−o(1)}.
  * Left side 1 ≈ p^{.122}; left side 2 ≈ 64(x/k)²R²W⁴≤p^{.442+o(1)}; both <k₀ ✓.
  * The note's generic bound p^{.7} is a valid but loose upper bound ✓.
  * U∤x₀ because D<U ✓.

**§2, the bank and the class.**
* Banks avoid the primes of A·s·t·ℓ. In each bank interval this removes O(L/w) primes out of ≍L^{30}/w, so HEIR §2's
  character means move by o(1). Property 1 survives with base (.51), property 2 with (.72) (√(1/2+o(1))<.72) ✓.
* All moduli in N=D₁³M₂P²t·rad(ℓ) are pairwise coprime ✓.
* log(D₁³M₂P²)=O(Jw⁴), which is p^{o(1)}. t·rad(ℓ)≤2X^.22·X^.22/(4A)+…, so N≤X^{.44+o(1)} ✓.
* The prescription 4bs≡1+P (mod P²) is solvable, since the P-primes avoid s and are odd ✓.

**§2, the prime q.** As b runs over its class mod N, q=(4bs−1)/P runs over an AP of step 4sN/P (an integer, P²∣N).
* The class is a unit at each prime of the modulus:
  * at 2: q≡−P⁻¹ (mod 4), and mod 8 if 2∣s;
  * at s: ≡−1/P;
  * at D₁M₂: since b≡0;
  * at P: ≡1;
  * at t and ℓ: by the avoidance ✓.
* p does not divide the modulus. On the class, (−1/q) is fixed, so (−p/q)=ε reduces to (q/p)=ε′, a ramified twist ✓.
* The main term is X/N·(Q/φ(Q))≥X^{.56−o(1)}, against the error √(sX/P)·log²≤X^{.5+o(1)} ✓. This gives ≥X^{.56−o(1)}
  values of b, distinct for distinct q. The stated X^{.5−o(1)} is conservative ✓.
* q≡1 (mod P) ⇒ q∤P, so n=Pq is squarefree. q≠t and q∤ℓ ✓.

**§3, the forced test (1).**
* Property 1 applies to every f∣P, f>1: P is coprime to D₁, and log P≈30Jw<.01Jw³ once w>55 (p>exp(e^{55}); fine,
  since no onset is claimed). It supplies r∣D₁∣b with (r/f)=−1 ✓.
* Reciprocity, rechecked: for odd r∣bs, (r/n)=(n/r)(−1)^{(r−1)/2}=(−1/r)(−1)^{(r−1)/2}=1. For r=2∣bs, n≡−1 (mod 8) ✓.
* Every divisor f of n either divides P, or has n/f∣P. Hence (r/f)=(r/n/f), and the annihilators are exactly {1,n} ✓.
* (−p/n)=(−p/P)(−p/q)=1 ✓.
* Equivalence with the existence of g: F₂-duality between the columns (Legendre vectors of the primes r∣bs) and the
  annihilators ✓. This matches HEIR review B §3.

**§3, the exit.**
* HEIR §3 needs D₁³M₂∣b, v_l(n)=1 at every l∣P, and (M₂r,n)=1. All hold ✓.
* Target length: X e^{−.001J}/(M₂n)≥e^{−.001J}/(8sM₂)≥e^{−.002J−o(J)}≥e^{−.003J}, using s≤e^{.001J} and
  log M₂=O(J₂w⁴)=O(Jw^{−2})=o(J) ✓.
  * This beats the Erdős–Turán discrepancy e^{−.02J} ✓.
  * 2^{J+1}e^{−.003J}≥e^{.5J} ✓.
  * Losses from r∣c: Σ1/r=o(1) relative, plus N₁e^{−.02J} ✓.
* The range condition mn≥4Xs>2X₂ ✓.
* Lock at k₁ (recomputed):
  * nx=F(p+dc²), so x=FV and (c,V)∣p ⇒ 1;
  * squarefree reduction U=adc, D=(adc,a²dV)=ad, W=c ✓;
  * R=Fdc²≤F²c²≤16X⁴s²e^{−.002J}≤16p^{.2} ✓. This is precisely where s≤e^{.001J} is used;
  * x/k≈n/4≤p^{.05+o(1)}, k≥p^{.95−o(1)}, left sides ≤p^{.7+o(1)} ✓.
* Both k are direct: k≡3 (mod 4), 0<k<p ✓.

**§1, the side claims.**
* c/b∈(e^{−.001J}/2, 2e^{−.001J}). Hence Ac/b≤2Ae^{−.001J}, which is o(1) for A≤e^{.0005J} and ≍1 at
  A=e^{.001J} ✓.
* "Both b and c exceed A by a power" ✓, since c≥X^{1−o(1)} and A≤X^{.1}.
* The remark about decreasing arrivals (t≥4A−1>4b forces b to be a short root mod t, with no long progression to
  sample q in) is correct as a heuristic.

**Circularity of the two primes.** The order is: (A,s) → t (depends only on p,A) → banks (avoid A,s,t,ℓ) → class
v mod N → prime q (depends on the class and on P only) → g, a, c (depend on n). There is no feedback loop. In
particular t is fixed before the banks, and the banks are fixed before q. The only inter-dependence is the bank
avoidance, which is cost-free (above) ✓.

**Inherited hypotheses.**
* FAN uses HEIR §2 (banks) and §3 (mixing and lock) only. It does not use HEIR §4/BIT (the launch).
* Both HEIR reviews ACCEPT-WITH-FIXES §§2–3 at `bdaa9c043`. The required HEIR correction (the launch count, §1 first
  bullet/§4) does not touch anything FAN uses. The HEIR diff to `d876f4ba8` changes §§2–3 only in wording (Jacobi
  notation for u_l, the explicit duality).
* CHARGE §3 is elementary and was reviewed (A–E).

## 3. Required fixes (form/labels; none affects a deduction)

1. **§0 Label.**
   * Cite HEIR §§2–3 (and §1 definitions only), **not** "§§1–3 including their inputs". The latter wrongly imports the
     BIT §2 launch and HEIR §1's first bullet, whose count was corrected after review.
   * Pin HEIR at `d876f4ba8`, or note that §§2–3 are unchanged in substance from `bdaa9c043`.
   * Record HEIR's two Opus ACCEPT-WITH-FIXES reviews.
   * "external Lean check reported" refers to the GRH-conditional input stack, not to GRH itself. Reword as in HEIR
     ("deductions not formalized").
2. **§1 Theorem, second bullet.** The condition "A≤exp(.001J)" is not used anywhere for general s. It matters only for
   the application s=A. Either drop it, or state the bullet as "s≤exp(.001J) (in particular s=A when A≤exp(.001J))".
3. **§1, the quantity Ac/b.** Define it and say why it matters. It means new debt × old credit ÷ old debt, i.e. whether
   the debt drop factor b/c exceeds the incoming credit. As written, "still Ac/b need not be small" is unexplained.
4. **§0 Result/Scope.**
   * Replace "absorbed" with a precise phrase: "a level whose unrestricted minimum has exhibited credit A".
   * Add explicitly that k₀ and k₁ share only the integer b (debt at k₀, divisor of the credit at k₁). There is no move
     in a state graph and no minimum over levels, as in the CHARGE §5 disclaimer.
   * Say that the incoming state is constructed jointly with the exit: b is planted, not an arbitrary given state of
     credit A.
5. **§2.**
   * State that ℓ odd is not needed for the argument (the gcd uses (b,ℓ)=1), or say where it is needed.
   * Note that the stated b count X^{.5−o(1)} is a weakening of the actual X^{.56−o(1)}.
   * Name P=P_{1,1} as "a stage-1 bank product" even for s≠1 (notation).
6. **§3.** Write the onset needed for property 1 to cover f∣P explicitly: 30Jw<.01Jw³, i.e. w>55. This keeps the
   "no effective onset" claim honest.
7. **Review line.** Update it from "none" once this and the second review land.

## 4. Coverage and what was not checked

* **Checked by hand:** every congruence, gcd and reciprocity step in §§2–3; every exponent budget listed above; the
  inputs HEIR §§2–3 at the level of reading the argument and its two reviews; the CHARGE §3 lock conditions at both
  levels.
* **Not checked:**
  * independent re-derivation of the GRH prime-character bound, the Erdős–Turán constants, or HEIR §2's
    probabilistic bank existence beyond the o(1) robustness under the extra deletions;
  * any priority or literature audit.
* **Toy replay attempted, but no data.** My toy script (`mktemp -d` scratch, sympy, ulimit 2 GB) could not produce any
  instance. With four bank primes >40 for D₁, every b in the class has D₁∣b, so D₁>4000. That exceeded the search bound
  b<4000, so no candidate was possible. The first run hit its 600 s timeout and the second run, reduced to fewer
  instances and smaller p, hit its 85 s timeout. Per the director, I did not retry. The director reports that their own
  toy checks passed; I did not replicate them.
* Asymptotic ranges cannot be toy-tested in any case.

## 5. Triage

NULL for STATUS (pointwise partial transfer: one rise then one forced strict drop at fixed p). STATUS delta none. At
most a WAVES line. No FRONTIER barrier.

# Second independent hostile review: `notes/z99/ENDPOINT.md` @ de6086363

Reviewer: Claude Opus (second independent reviewer). I did not read other reviews of this note. Read: AGENTS.md, OPERATIONS.md
(labels/resources), STATUS.md §2 item 5, FRONTIER.md (lines on `R17_ENDPOINT`, §6/§7 at 1501, 2307, 2758), `STERILE_EXPLICIT.md` §3.1–3.2,
`notes/z77/R17_F3.md` §§2,5, `notes/z78/R17_ENDPOINT.md` §§1–5, the OpenAI challenge file at the cited commit (fetched raw) and
Sutherland's verification page (fetched). No large enumeration; one small exact-integer control script (appendix).

## Verdict

**ACCEPT the mathematics** of the Theorem (2) for both P and Q, relative to inequality (1). I re-derived every identity, sign,
positivity claim, divisibility and exponent step by hand; all hold, several with slack. No counterexample was found, and small exact
controls confirm all identities and strict signs (3915 P and 3372 Q oriented hits, incl. D<0 and q>U). The cited Lean statement
and constants match (1) exactly. Requested fixes concern only labels, triage and propagation (§5). None blocks the result.

## 1. Box hypotheses and the input

* **Box reduction.** In P, U=r^L, B=U/r, N=UB=r^(2L−1), 4abd=N+e, a+b=ce. The hit condition U | pa+qb is centre −a/b ≡ q/p modulo the full P
  modulus W=r^((K+1)/2). This agrees with `R17_F3` §2, SE §3.1 and `R17_ENDPOINT` §1 ((p,q)=(t,s) for x=s/t). The Q conditions 4abd=eF+1 and
  F | pa+qb agree with SE §3.2's Q data. Unit hypotheses r∤abcde: in Q, r∤abde is automatic. r|c (or, in P, r|d or r|e, which force each
  other via 4abd=N+e) gives a+b≡0, i.e. the square centre 1. The hypothesis therefore loses nothing for a unit nonsquare x. The
  note uses none of the "odd k" or "level ≥ …" restrictions (a superset, so this is safe).
* **Which boxes the note uses.** It uses only a≤b, which gives e≤2b, c≤2b and f≤f\*, together with p≠q (D≠0, essential in the third Q contact),
  r∤pq and positivity of p,q. It does not need gcd(p,q)=1.
* **Input (1) and the Lean dependency.** I fetched `lean/ComparatorChallenges/EffectiveABC.lean` at 0a7d702ba75d. The statement
  `explicit_abc_bound (δ:ℝ) (hδ:0<δ) (a b c:ℕ) (ha:0<a) (hb:0<b) (hadd:a+b=c) (hcop:Nat.Coprime a b) : (c:ℝ) ≤ (cutoff δ:ℝ) * (radical (a*b*c):ℝ)^(1+δ)`
  is exactly (1) with K=`cutoff δ`. The definitions are η=δ/(1+2δ), wittLength=2^⌈64000/η⌉₊, digitCount=2^(W^50),
  heightThreshold=2^(digitCount^3) and cutoff=3^heightThreshold, matching the note's W, D₀, K. `radical` is the product of the distinct primes.
  Sutherland's page (updated 2026-12-12 21:39 UTC) reports that EffectiveABC passes every check: both comparators, con-leche compare
  ("6 theorems justified", which is all six statements in the file, explicit_abc_bound included), leanchecker and lean4lean kernel replay,
  and axioms {propext, Classical.choice, Quot.sound}. The two failures are both on MinimalFourTermException. Sutherland's own caveat is that
  whether the challenge statements match the *papers* is not settled. That caveat does not matter here, because the note uses the Lean
  statement itself, not the paper. The remaining trust base is the kernel check of 117k lines of solution modules for EffectiveABC. The
  result is unrefereed but formally checked.
* **Convention (3).** Put C=V₀h/G. From C≤K R^(1+δ), C = C^(1/(1+δ))·C^(δ/(1+δ)) ≤ K^(1/(1+δ)) R · V^(10δ) since C≤V^10. Then
  R ≤ rad(XY)·r·h, and h cancels. Correct. It needs X,Y>0, which holds in every application (t≠0 makes mt² and t² positive).
  (The naive route R^δ≤V^(10δ) would be false, because R can reach V^30. The note uses the correct route.)
* **Final exponent.** If V≤T^500 with T=base·V^(10δ), then V^(0.95)≤base^500, so V≤base^526.4≤base^600. ✓.

## 2. P (§2): line-by-line

* The identities MH=qB+J and eS=pB+J hold. U | pMc+D follows from e(pMc+D)=U(J+pB) and gcd(e,U)=1. S>0 because pMc+D≥3p+q.
* (4) holds: rUJS = r pMaS + rq(J+pB) and rqpB=uU. In the M≤T⁴ case each sub-bound holds (e≤2pB+1≤2TU, J≤T³, e≥U/(2q) from qe≥U−pT⁸, S≤2pq/r+o(1)).
  The right-hand side is then <U while the left-hand side is a positive multiple of U. ✓
* (5): B(rSJ+Dq)=M(paS+qH) (checked symbolically) and gcd(M,B)=1, so Z is integral and Z>0. The identity eZ=rHJ−Dpa reduces to bJ−eH=paB. ✓
* (6): e≤T³a needs 2(p+q)q/M<½. M≤TU follows from H≥1. ma²≥U/T² follows from U≤pma²+qe and qe≤qT³a<ma²·q/T. ✓
* The contact mt²+4ue=N(rmH²−4u) ✓. t≡2pa≢0 (mod r) ✓. For the gcd, G | gcd(X,4u)·gcd(X,e), and gcd(t²,e) | gcd(t,e)² | (p+q)² because t≡(p+q)a
  (mod e) and gcd(a,e)=1. ✓ (3) then gives a ≤ 32u²(p+q)³r·K U^(10δ)·e ≤ T⁸e. ✓ Z≤T¹¹ ✓. (8) ✓.
* (9): Ia=JZ+q²H and UI=pMZ+rqmH²−Du, both verified by full expansion. I≥1 ✓. I≤pT¹²+rqT⁵+1≤T¹⁶ ✓.
* The dichotomy holds: a≤T¹² max(H,J) from Ia, and min(H,J)≤T¹⁵ from HJ≤T³a. If H≤T¹⁵, then e≤D²+rmT³⁰, so a≤T⁴⁰m and a²≤T⁴⁰M≤T⁴¹U. The J case also
  yields a²≤T⁴¹U.
* Δ: UΔ=r(paJ+qeH) ✓. Δ≤T⁵⁰ holds in general: paJ/U ≤ p²Ta²/U+… ≤ T⁴⁴, and qeH/U ≤ 2q(p+q)T³/(rm) since e≤T³a and H≤2(p+q)U/(rma).
* (10): both identities hold. The coefficients are forced positive because the right-hand sides are >0. H,J≤T⁶⁸, a≤T⁸⁰ and U≤T¹⁵⁴<T⁵⁰⁰ follow. ✓

## 3. Q (§3): line-by-line

* ef=ma²+1, bf=Fa+c, ff\*=F²+mc² ✓. 0<f≤F+2 and mac≤3F ✓ (F≥3).
* All three divisibilities hold. So does pf+qf\*=F(mcH−p−q), and t is an r-unit because r∤4umc². Totals: f\*≤10F², so every total is ≤F^10. ✓
* First contact: gcd(pma²,q)≤q. F≤T⁴ma and c≤3T⁴ ✓.
* Second contact: gcd(f,mc)=gcd(F,mc)=1, so G≤pq. F≤T⁹mf. From ma≤mac≤3F we get a≤3T⁹f. Then e≤T¹⁶F, b≤T²¹F and H≤T²³ ✓.
* Third contact: t≡(q−p)F (mod mc) because f≡f\*≡−F (mod mc). So gcd(t,mc) | D and G≤4uD². The note's 4u|D|⁴ is looser but still valid. D≠0 is genuinely
  needed. |t|≤(p+q)f\*≤10(p+q)F²/f uses f≤f\*, i.e. a≤b. This gives f≤T¹⁴m and a²≤T³¹F ✓.
* L: F·L=paf+qc, so L>0 and L is integral. The hint "use ef=ma²+1" in the note is irrelevant here; the needed identity is bf=Fa+c. pa/F<½ holds and L≤T³⁴. Next, (mac−f)L=paf+qc gives a | qc+Lf,
  and fH=qa+L gives a | qcH+L². Hence a≤T⁷⁰. f≤qa+L≤T⁷¹; the note's T⁹⁴ is loose but valid.
* R≤T¹³ needs f≤T⁹⁴ (so pf²/F<1) and mc²≤3F·c. The note's order of derivation is correct. m(acR−qc²)=fR+pf²>0, so m≤T¹⁹¹ and F<mac≤T²⁶⁶ ✓.

## 4. Counterexample and stress search

* In exact integers (appendix), over all P data with a,c,d<40 at r∈{3,5,7,11,13,17}, L≤3, and Q data with a,c,d<60, k≤4, I used every p≤7
  and three lifts of q≡−pa/b (mod U or F). These give arbitrary signs of D and q≫U. On every case I checked every displayed identity, the positivity of S, Z, I, Δ, L and of both
  coefficients in (10), (8), t≢0 (mod r), gcd(t,e) | p+q, gcd(t,mc) | D, gcd(f,mc)=1, a | qcH+L², and m(acR−qc²)=fR+pf².
  No failure. This is a sanity check of the algebra. It is not evidence for the asymptotic bound, which is vacuous at these sizes.
* The early hit quoted in §4 is real: (2,9,1,2,11) at r=13 gives 144=13·11+1 and −2/9≡7≡1/2 (mod 13). It is consistent with (2).

## 5. Issues (none fatal)

1. **Label wording.** Under AGENTS §3, "PROVED rel." is meant for named *published* theorems. Write instead: "PROVED relative to (1);
   (1) with K=`cutoff δ` is the Lean-kernel-checked `OAI…Effective.explicit_abc_bound` (openai/math 0a7d702, Sutherland checks
   2026-12-12), unrefereed." The text is substantively close to this already. Keep "relative to (1)" visible in STATUS.
2. **Triage.** This updates STATUS §2 item 5, a covering *target*, rather than giving a theorem about ES or about a §1 relaxation. Use
   TARGET (replace the row), not HEADLINE. The scope text in §0 and §4 is careful and correct: there is no decision of 5 or 1/5, no sterility, and no
   consequence for ES.
3. **§0 scope.** "at every positive rational endpoint" should be restricted to x≠1 and r∤(numerator·denominator) (D≠0 is used). The theorem
   statement already has this.
4. **Cosmetic.** G≤4uD² suffices in Q's third contact. f≤T⁷¹ is available. The L-hint should cite bf=Fa+c. "Both P and Q … at a
   positive rational endpoint" should add "oriented, at the full box modulus", which §4 already says.
5. **Consistency duty at export (important).** STATUS §2.5 (line 194) and FRONTIER lines ≈1501, 2307 and 2758 state "CONDITIONAL on abc: for
   θ<1/4 no sufficiently deep P hit with de≤N^θ" (`R17_ENDPOINT`). That statement is now superseded by the uniform ceiling and should be
   rewritten, not stacked. More broadly, a Lean-checked ordinary and explicit abc means that *every* "CONDITIONAL on abc" item in the masters
   (e.g. FRONTIER ≈1519, z91 `HEIGHT.md` squarefree windows) should be re-examined. For each, check whether the abc form it uses is implied by
   `ClassicalABC`/`EffectiveABC`, and upgrade it through the normal review gate. I flag this for the orchestrator. It is outside this note's scope.
6. **Lean.** This step is not required, but it is feasible: the deduction (§§1–3) is elementary integer algebra plus inequalities. It could be
   formalised against the OAI statement, which would make the whole chain kernel-checked. Recommended, not owed.

## Appendix: control script (run with `ulimit -v 2000000; timeout 300`; output `P tests 3915 Q tests 3372`)

Enumerate P data: f=4acd−1 | Nc+a, b=(Nc+a)/f≥a, c | a+b, e=(a+b)/c, 4abd=N+e, all r-units. Enumerate Q data: f=4acd−F>0 |
Fa+c, b=(Fa+c)/f, etc. For p≤7, p≢0 (mod r), take q∈{q₀, q₀+V, q₀+2V} with q₀≡−pa/b (mod V), excluding q=p and r|q, and assert each identity and sign
listed in §4. (Script kept in /tmp/rev/chk.py during the review and not committed, per the single-file output instruction. It is easily
re-created from this description.)

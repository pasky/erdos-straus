# Hostile cross-model review of z128 CUBE (Opus, Claude lab) — commit 82116a9dc

Reviewed object: `git show 82116a9dc:notes/z128/CUBE.md` (146 lines; author Astra). The diff
`752b47eba..82116a9dc` touches only this note: no scripts and no data. The later commit
`a3ec0c91f` ("rule out preserving the high cut via SCARCITY …") is **not** reviewed here.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–5. The main construction is
correct as far as I checked it line by line (coverage below). The fixes concern scope wording that
overstates the quantitative content, one dangling dependency, the unlabelled and incomplete §6
counting claim, and notation. **Nothing here is a CLAIMED proof of ES or of a cap-one/linked
relaxation.** Triage NULL is acceptable. I propose adding BARRIER-SCOPED for §6 (see F3).

## 1. What the note actually proves (restated by the reviewer)

Fix a prime p≡1 (24) that is large enough. Put n≍εL/(400 log L) with L=log p, and
Y=exp(10⁻⁷n)=p^{2.5·10⁻¹⁰ε/log log p·(1+o(1))}. Then there is a squarefree k≤p^{1/(4√e)+ε}
with ≥n prime factors and (p/k)=−1, and there are two small squarefree coefficients G_m, G_s.
(a) At x=(p+k)/4 at least exp(.6n) roots u of 4G_m u²≡−p (k) satisfy D_m|u and D_m|x/G_m. Here
D_m≤Y is a power of 3, and the cofactor r=u/D_m is squarefree and Z-rough.
(b) For every J≤Y with (J,k)=1, at least exp(.6n) roots on each side of U/J=(k+1)/(4G_sJ) have
|U−Ju|≤U/Y². Here r and the price |1−4G_s e| are squarefree and rough, which yields the REMDESC §1
Type II state (3) at t=T≈p/k, and the cut identity (4) at X₊=G_s uv.
The exact remaining tests are r|U/D (equivalently e=0), or u|x/G, or h=1. None of them is
addressed. That is exactly the B2 last-divisor wall, so **NULL** is the right class.

## 2. Line-by-line checks (prioritised §§1–3)

**§1 algebra: all verified by hand and by exact replay (§4 below).** I checked:
* (1) and T≡3 (4);
* (u,T)=1, because q|u and q|T force q|p;
* k(T+1)=4(x+Gu²), 4G|T+1, x/G=kW−u² with W=(T+1)/(4G), and that e=W mod u coincides with the
  BANK §8 floor e=(x/G−uv)/k;
* that D|x/G and D|u imply D|e;
* U integral with D|U from z≡−1 mod 4D_sF_s, including the case 2|G_s (8|4D_sF_s because 2|F_s);
* X/G=UT−u²=uv+Te, 0≤e≤2u/Y and J=⌊U/u⌋;
* the REMDESC §1 Type II equations 4G(uv+te)=p+t at t=T (including T≡3 mod 4), with secondary
  label L_u=k;
* the different denominator X₊=X−GTe, 4X₊−p=hT, h=4GJu−k, and (h,J)=1 from (J,k)=1;
* that e≥0 and r|U/D is equivalent to e=0.

**§2 sign alphabets: correct.**
* The two sides need incompatible congruences on a shared letter (k≡−1 versus k≡−p mod G). This
  is the real reason the alphabets are disjoint, and the design is sound.
* v_s(z)=0: (2/z)=1 at z≡7 (8), and for odd static b, (b/z)=(−1/b)(−1)^{(b−1)/2}=1.
* v_m(z)=0: (G/z)=(−p/G)(−1)^{(G−1)/2}=(G/p), which is killed by the restriction (G/p)=1.
* Joint surjectivity onto both duals: take a≡1 (4), then choose a mod 8 and each Legendre digit
  by CRT.
* w_s≠0 via (2/s)=−1 at s≡5 (8). w_m≠0 via (3/s)=−1, and 3 is admissible because (3/p)=1 at p≡1
  (12).
* Circuit rule: {w, v(t₁),…,v(t_{j−1})} are independent exactly when the projected vectors are.
  The last condition follows from (G/k)=1 and (−p/k)=(−1/k)(p/k)=(+1). Replay: 612 independent
  configurations, all solvable, 0 failures (toy alphabets {2,5,11}/{3,7,13}).

**§3 producing the circuit: correct.** This is the most delicate part, and I checked every
sub-case.
* Linnik primes t_a cannot lie in S because π(s_j)=0.
* Alternative case: α, π(a), π(b) are independent (from τ-independence and α≠0), so π(c)≠0 and
  π(ab)≠0, and both lists are circuits.
* The two p-signs differ exactly by f(ab)f(a)f(b). The choice depends on h only through h mod M
  and (p/h), and both are fixed by pigeonhole before t_c is chosen. The count is
  ≥p^{4δ}/(L^{1+o(1)}·2φ(M))≥H/Y⁴.
* Character case: (z′a,b) and (z′b,a) are independent pairs exactly when b avoids
  {0, τ(z′), τ(a), τ(z′a)}, so χ is well defined and multiplicative, and χ=f on 𝒟.
* z/(SP)∈𝒟 because τ(z)=τ(S)=0, and (p/k)=(p/S)χ(z/S)σ(P) reproduces (8).
* The four sign/size sub-cases each give (7):
  - dyad mass ≫1/L on ≤L dyads;
  - a fixed q≤p^δ or q∈[p^δ,2p^δ];
  - h∈[p^{4δ},2p^{4δ}] with τ(h)∉{0,τ(q)};
  - m≤p^{1.11δ+o(1)}≤H^{.4} and k≤p^{θ+ε}.
* Distinctness of the completing primes: in the single-prime case the completing prime has the
  same π as h, but h is large, so they are distinct. In the two-prime case τ(t_c)=τ(q)+τ(h)
  differs from both.
* The dichotomy is necessary, and the note should say so (see F7). Choosing a prime h in a class
  mod M with a prescribed (p/h) is a joint condition modulo pM at h=p^{O(δ)}, far outside known
  equidistribution.

**§4: correct.**
* χ is ±1-valued and trivial on squares, so it factors through 8F_sF_m (see F5 on the wording).
* The Burgess translate argument applies to intervals of length V/Q≥p^{1/4+ξ/2}, and the error
  2^{π(B)}π(V) is negligible against Vφ(M)/M≍V/log B.
* The window 1<log V/log y<√e is valid for ξ<√e·ε/2.
* Mass outside 𝒟: there are ≤4 static and ≤8 moving raw patterns. The dyadic BT sum has a
  convergent tail for R=(log Q)/10<B. Above that it is O(2^{−π(B)/2}log L)=o(1), because
  π(B)≫(log log L)²/log log log L≫log log L.

**§5: correct.**
* Fourier coefficient: verified exactly; the maximum deviation over 30 random toy configurations
  was 1e−12.
* E_{y∈F_s^*}cos²(2πy/s)=1/2−1/(2(s−1)) (verified), and independence comes from l mod s by CRT.
* The key unconditional step: the mean over ℋ is ≤(H/S+1)φ(S)/|ℋ|·(uniform mean)≤2Y⁴·exp(−.33n).
  This needs S≤H, which holds since S≤p^{.11δ}<p^δ≤H (F9).
* Markov and the union over j, b and both sides cost 4Y⁴exp(−.19n)=o(1).
* Arc reduction: u∈I with u≡a (Db) holds exactly when (u−a)(Db)⁻¹ mod k lies in an arc of
  length |I|/(Dbk), and injectivity uses |I|<k. Checked.
* Local densities: ρ(2)=1 on both sides, and ρ(w)≤2. Both fractions are ≥Y^{−4−o(1)}n^{−2}≥Y^{−5}.
* Large squares: w|r cannot divide m, since u is a unit mod k, so CRT applies. There are
  O_ε(1) primes l per r or h, and h²+4GpJ²≡0 (k) checks. Summed over J≤Y the loss is
  Y·2^n(H/Z+H^{.7})=o(H2^nY^{−9}), and the Markov step gives every J simultaneously at most l.

**§6: identities correct, the counting claim needs fixes.**
* 4/p=1/A+1/(pC)+Gu²/(pAC) holds with C=GU (static) and C=(T+1)/4 (moving).
* The reduced denominator of the third argument is (unfunded)² (exact replay for (u,G)=1). For
  rough primes, q|A⇔q|C. Unlinkedness then follows from the CAP_TO_ES §1 Corollary ("x,y units at
  s ⇒ no word lowers the debt"), and the cited statement does say that.
* The harmonic-mass count is right (Mertens plus a factorial tail, giving P^{−c+o(1)}; the "+1"
  terms are ≤P^{.17+o(1)}), but see F3.

**Classical and internal comparison.** JOINT §18 (R3a, GRH) is characterised accurately: the same
cos-product cube, Erdős–Turán and an s=100 sieve, with mixing by GRH over random m-prime
coefficients. CUBE's genuine methodological novelty is that it replaces this by **one varying
prime l over a fixed S, with the trivial class-count bound**. That makes the mixing
unconditional. BANK §8 (one lift per G at a 1–2-prime k) and LEAST §2 (Burgess–Vinogradov mass,
now twisted by χ and restricted to 𝒟) are also used accurately. I made no external literature or
priority search, and the note makes no external claim.

## 3. Required fixes (by location)

* **F1 (§0 Result, and the first sentence of §1).** "Exponentially small relative floor error"
  and "actual partial root payment" overstate the content unless quantified.
  - State Y=p^{Θ(ε/log log p)}, so e/U≤Y^{−2} is **sub-polynomial in p**; it is exponential only
    in n.
  - The paid part D≤Y is a vanishing fraction of the root: log D/log u≤(5·10⁻⁹+o(1))/log log p.
    Say that D is a CRT-planted smooth divisor of size p^{o(1)}, and that essentially all of u (the
    rough r) is unfunded.
* **F2 (Prior paragraph, and §6 "SCARCITY §2").** `SCARCITY.md` does not exist in the tree at
  82116a9dc; it lives on a sibling z128 branch (e.g. 35f2d156f). Pin the commit and section
  versions cited, or state the merge dependency. SCARCITY §§1–2 changed between 9d04ddbe1 and
  35f2d156f.
* **F3 (§6 "Why not force zero").**
  - Give the count its own label: PROVED rel. Mertens, Stirling and the divisor bound, scoped to
    labels with ω(k)≥c log P/log log P.
  - Extend it explicitly to the **moving test u|x/G**, which is the FRONTIER live target from
    BANK §8. There (k,4Gu)=1 forces one p class modulo 4Gku, so the same bound
    P^{1−c+o(1)}·log P holds. As written, the warning covers only (2) and h=1.
  - Propose this as one FRONTIER §6 line (BARRIER-SCOPED), merged with SCARCITY's factorial-tail
    line: many-prime labels cannot be a universal recipe for the final divisor.
* **F4 (§0 Label).** Add the divisor bound and Stirling (§6). State that every input is effective
  (Burgess, Linnik, BT, fixed-modulus PNT, fundamental lemma), so "sufficiently large" is effective
  but unquantified. Optionally note that only p≡1 (12) is used; restricting to 1 (24) loses
  nothing, since p≢1 (24) is classical.
* **F5 (§4, first sentence).** "Odd higher-unit kernels have odd order" is false for the 2-part,
  where ker((ℤ/2^a)^*→(ℤ/8)^*) has order 2^{a−3}. The conclusion is right because the squares in
  (ℤ/2^a)^* are exactly the classes ≡1 (8). Reword.
* **F6 (notation, throughout).** The note overloads several letters:
  - h: the price in (4), the variable prime in (7) and §3 (flagged in place), and h=4GJu−k in §5
    (which equals the price);
  - l: the primes of k in (6), and the variable prime in §5;
  - b: a letter, a Linnik class, the discrepancy divisor and the sieve modulus;
  - A: the unit group, and the denominator in §6;
  - B: the alphabet bound, and "BT".

  Rename the variable prime once (not ℓ, which is the least nonresidue in the repo), and the sieve
  modulus.
* **F7 (§3, recommended).** Add one sentence on why the dichotomy is needed (no equidistribution
  of (p/h) jointly with h mod M at this scale). Spell out the §5 arc reduction in one line.

Not required: Triage NULL can stand for §§1–5 (it ends at B2). An **Assessment** line, not a
claim, is worth adding: the one-varying-prime mixing may remove Dirichlet GRH from JOINT §18 and
§21's root-cube discrepancy step. That is unverified here and needs its own lane.

## 4. Replay and coverage

Scratch `/tmp/tmp.TQWQR4Rcpz` (mktemp -d), `ulimit -v 2000000`, `uv run --offline --no-project
--with sympy`, about 20 s total, one process. There are two scripts:
* `cube_check.py`, sha256 39476b0e…ec432. It used 25 primes p≡1 (24) in (10⁶,10⁶+2·10⁴), the toy
  alphabets {2,5,11}/{3,7,13}, D_s=4, D_m=3 and M=4D_sD_mF_sF_m. It asserted:
  - v_i(z)=0 for every G in both spaces;
  - 535 random k≡z (M) with (p/k)=−1 (2–4 primes);
  - circuit solvability (612/612);
  - for every root 0<u<k/2 and J≤3: T≡3 (4), (u,T)=1, the moving and BANK floor identities, D|e,
    (3), (4), the §5 identities h=4GJu−k and k|h²+4GpJ², and the §6 Egyptian identity with
    denominator = (unfunded)²;
  - 1810 states in total, 0 failures.
* `fourier.py`, sha256 18f052a9…6b7. It checked the exact cube Fourier coefficient against the
  ∏|cos| formula: 30 configurations, maximum error 9.8e−13. It also checked E cos² at s=17, 19,
  23, 101.

Toy scales check algebra and sign logic only. They have no bearing on the asymptotic constants.

**Not checked:**
* the constants in the dimension-two fundamental lemma at s=100 (the standard statement is taken
  as given);
* Burgess on translates, and the Linnik exponent (cited, not re-derived);
* any numeric onset;
* REMDESC and BANK beyond §1 and §8;
* JOINT beyond §§18–22;
* CAP_TO_ES beyond §1;
* later CUBE commits.

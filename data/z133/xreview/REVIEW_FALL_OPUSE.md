# Hostile cross-lab review: z133 FALL §§8–9 (commit 8e5b3c8a8)

Reviewer: Claude Opus (side agent z133-rfalle), reviewing Astra work. The object is `git show 8e5b3c8a8:notes/z133/FALL.md`.
The diff `a1acb1396..8e5b3c8a8` touches only that note: the new §0 Result/Label for §§8–9, the triage line, and the new §8
(bounded least nonresidue) and §9 (actual linked banks need not pay). It has no scripts or data. §§1–7 were read only as
context for what §§8–9 import (the §6 opening, the §5 receivers and the k₂ step, and the §1 dictionary). They were not
re-reviewed.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form and scope; no mathematical flaw was found. No CLAIMED proof. No
ES conclusion is drawn, and none is implied. Triage stays BARRIER-SCOPED (§9) / NULL for STATUS (§8). STATUS delta:
none, which I agree with.

## 1. §8 theorem (fixed ℓ, unconditional, ineffective): checked line by line

Setting: hard means the six Mordell classes mod 840. All of these are squares mod 840 and ≡1 mod 8, so χ(2)=χ(3)=χ(5)=χ(7)=+1
and ℓ≥11 automatically. The hypothesis "ℓ≥11" is therefore vacuous-safe.

* **Compactness.** If the theorem fails, there are hard p_i→∞ failing at label bound i. Diagonal extraction gives a
  profinite unit limit P, and χ(r)=(P/r)=(r/p_i) eventually, by reciprocity (p≡1 mod 4). All later objects are finitely
  many fixed integers. The conclusion transfers to late p_i, which contradicts failure at bound i ≥ C₀. Sound. Note that
  χ is an **arbitrary** ±1 function on primes (not a character), and the proof correctly never uses any structure of χ.
* **Refinement property.** Either every refinement of 1 mod 448D has infinitely many + primes, or some refinement has
  only finitely many. In the latter case, every further refinement has infinitely many primes (Dirichlet), and all but
  finitely many of them are −. Sound.
* **A′ = A·3^i5^j.** ⟨3,5⟩ = (ℤ/2^k)^× for 2^k≥8 ✓. 3^{φ(64D)}=3^{2^{5+s}} ≡ 2 or 4 mod 7, which has order 3, so the three
  values mod 7 are distinct and at most one is −1 ✓. χ(A′)=χ(A)=+1 ✓. 7∤A′ since 7|B and A's primes avoid B ✓.
* **G.** The proof uses, implicitly, that for G≡3 (4) and odd N>0 coprime to G one has ψ_G(N)=(−G/N)=(N/G). With this:
  64PG≡−1 (ℓ) ⇒ ψ_G(ℓ)=χ(ℓ)=−1 ✓, and 64PG≡−(ℓA′+1)² (7) ⇒ ψ_G(7)=χ(7)=+1 ✓.
* **n = ℓ·7^e·u₁u₂.** n≡3 (4) by e ✓. The target class −1/(ℓ7^e) mod G has Legendre symbol −ψ_G(ℓ)ψ_G(7)^e=+1, so two
  σ-classes multiply to it ✓. −PG is a unit square at ℓ, at 7 and at the u_i (signs (−1)(−1), (+1)(+1) and σσ) ✓. The
  root condition at 7 matches m≡ℓA′ (7), which holds because P₀,Q≡v≡1 (7) ✓. The root at ℓ is H≡1/4 ✓. 4H₀−1 can be
  made a unit (±root) ✓.
* **Opening.** p+k₀ = 4GdV₀ with nV₀ = p+dH². The credit is G·(dH,dV₀) = Gd and the debt is H ✓. CHARGE §3 (2) applies
  with R = G(dH)², g→G prime, D→d, W=H>1. The sizes are bounded, so it holds for large p ✓.
* **g and m.** −Pg is a square at 3, 5, the primes of A, ℓ, P₀ and Q ✓. m≡−1 mod 64D via ℓA′ ✓. Mod g, the needed Q-class
  has symbol (−1/g)(ℓ/g)(A′/g)(P₀/g) = (−1)(−1)(1)(1) = +1 because #P₀ is even ✓. Q's prescription mod M₀P₀ is free ✓.
  (n,m)=ℓ ✓. The CHARGE lock at the receiver: g|H, so g|x₁, the credit is g·(H/g)(b,V₁) = H and the debt is b ✓.
* **Roots and discrepancy.** The ℓ²-non-root lift exists (ℓ−1 choices), so v_ℓ=1 ✓. (B₂, m/ℓ)=1 ✓. The Fourier factor at
  r|P₀ is |cos(2π·i·t_r·(B₂(m/ℓ)/r)^{−1}/r)|. Its argument depends only on Q mod r. Under uniform Q mod P₀ these
  arguments are independent and uniform units, and the mean of cos² is (r−2)/(2(r−1)) < 1/2. Jensen then gives the mean
  ≤ 2^{−ω(P₀)/2} ≤ E^{−346}. Markov at E^{−100} and a union over 2E^{20} cases leave a good prescription ✓. Dropping the
  other factors is legitimate because they are ≤1 ✓. The window length is 1/(4E²B₁ℓ) ≥ E^{−4}, using E² ≫ ℓgD ✓. The
  count is 2^{ω(m/ℓ)}E^{−4}/2 ≫ K ✓, the drop factor is >E²/2 > K ✓, and the shapes w odd / z odd hold by the
  progressions ✓.
* **Negative prime >ℓ.** If A≠1, the primes of A divide m and hence the receiving integer. If A=1, then χ(g)=+1 because g
  lies above all negative primes, so the sign is + and ℓ∥N forces another negative prime, which must exceed ℓ ✓.
* **Combination with §5** ("labels ≪_{ε,D,K} ℓ^{5+ε} at every large hard p"). §5 for ℓ≥ℓ₀(ε,D,K) gives D≤E, E^{600}≥K
  and b-window ⊂ (K,H/K). Under GRH, Ankeny/Bach forces p≥exp(c√ℓ), so p^{o(1)} sizes hold. Finitely many ℓ<ℓ₀ are left
  to §8 ✓. This combined statement is **rel. GRH**; it is not unconditional.

## 2. §9: checked

* STEER §1 (cross-model reviewed) does prescribe + on b<q<ℓ and − at ℓ, with digits through the absolute b square. This
  gives least nonresidue exactly ℓ, **but only for ℓ > STEER's absolute b**, which is ineffective, and H_ES(p)=f >
  exp((log p)^κ) for κ<1/4. Such p are soluble, since H_ES is attained.
* **Standard bullet.** N ≡ p (b), so r≡−1 (b) gives k=N/r ≡ 3 (4), 0<k<p, b|p+k ⇒ gz|x, and a debt-one II lift with
  period r (II2) ✓. The case r≡−p gives II3 with period br ✓. The complementation r↔r·N/m is correct ✓. w|J ⇔ b|m+1, so
  §5's payment is included ✓.
* **Signed bullet.** c≡−a (k) ⇒ k | p+4xa/c, and c≡−pa ⇒ k | 1+4xa/c, both with credit exactly a ✓. With the cofactor
  x/m: after reduction G = mγ²/(a₀c₀) ≤ m², and the small entry is ≤ m. Placing u on the small side (II3) or using I1/I3
  gives periods O(m³k) ✓. The coprimalities (k,x)=1 needed for the dictionary hold because a common prime would divide p ✓.
* The conclusion is correct, but nearly immediate: any test that reduces to a **bounded** ET period is excluded at STEER
  primes. The content is the dictionary in the two bullets. It is BARRIER-SCOPED, adds no new barrier class, and should
  merge with the existing STEER/seven-period line if exported.

## 3. Replays (EVIDENCE controls only; these are not certification)

Scratch was `mktemp -d` (/tmp/fallrev.*), using uv with offline pure Python, `ulimit -v 1e6` and timeout 45 s, each run
<12 s.

1. **§8 construction at a concrete prime.** The prime was a random 700-digit p≡1 (840). I ran two cases:
   * ℓ=11, D=2 (e=0 branch);
   * ℓ=13, D=4 (e=1 branch, with 7∈n).

   Both used σ=+1, nontrivial A (A=19·31, respectively 19·23), and 4 primes in P₀. Following §8 literally, the run built
   A′, G, u₁, u₂, n, H₀, g, P₀, Q and m. Every check passed: m≡−1 mod 64gD, 16gD|H, n|H²+4pG, (n,m)=ℓ, k₀ integral, k₀≡3
   (4) and <p, credit Gd and debt H, and the CHARGE (2) inequality at k₀.

   Over all 929/930 (ℓ=11) and 1901/1875 (ℓ=13) root classes b of each shape with v_ℓ=1, the following all held: k₁
   integral and direct, credit exactly H, debt exactly b, the k₂ identities x₂=16gD·V with credit 16gD(w,J), w odd / z
   odd, and v_ℓ=1. CHARGE (2) at the receivers *failed* in all cases, but only on size. These b range up to ≈B₁m, and p is
   only 10^700 against m≈10^65. That is expected: the lock is asymptotic in p and only window b≈H/E² is claimed.
2. **§9 dictionary.** I took 60 primes p≡1 (840) near 10^6, g∈{3,7,11,19}, and all small z. There were 788 II and 727 I
   signed hits (c≡−a, c≡−pa) and 49+49 standard hits (r≡−1, r≡−p mod b). All gave genuine debt-one lifts with the stated
   k. There were 0 failures.

**Not checked numerically:**
* the window count via Erdős–Turán, which needs ≥1000 log E primes in P₀ (hand-checked only);
* the σ=−1 and A=1 branches, which occur only for profinite limits and never for a single actual p (hand-checked);
* CHARGE (2) at the receivers in the window;
* STEER itself (taken as reviewed);
* §§1–7 beyond their imports.

## 4. Required fixes (all of form or scope)

1. **§0 Result (§§8–9), sentence 1.** Add "at every sufficiently large hard p with that ℓ (onset ineffective, depending on
   ℓ,D,K)" and write "D a power of two" instead of "dyadic D". Sentence 2: add "at infinitely many soluble p≡1 (840) with
   a fixed least nonresidue ℓ above STEER's absolute threshold". Name the tests: divisors of m (or r·N/m) in the standard
   shape; coprime pairs ac|m, optionally with x/m, in the signed shape.
2. **§8, "In particular combining with §5…".** State explicitly that this all-ℓ statement is rel. GRH (and Ankeny) via
   §5, and that only the fixed-ℓ theorem is unconditional. Replace "The sublogarithmic consequence of §5 therefore need
   not exclude bounded least nonresidue" with plain wording, e.g. "so the §5 consequence extends to bounded ℓ".
3. **§8 notation.** P (the profinite limit) clashes with P in §6 (the product of the r's) and with p. B (the refinement
   modulus) clashes with b and B elsewhere. Rename them, e.g. 𝔓 and B_ref. Define "hard" (the six Mordell classes mod
   840) once.
4. **§8 proof, clarity.**
   * State the identity ψ_G(N)=(N/G) for G≡3 (4); it is used silently twice.
   * State that a non-root lift at ℓ² exists.
   * State that the Q-mod-r arguments are independent uniform units, which is the actual content of "under uniform units
     mod P the local inverses are independent".
5. **§9, first sentence.** Replace "sufficiently large constant prime ℓ" with "any fixed prime ℓ above STEER §1's
   absolute b (ineffective; small ℓ such as 11 not covered)". Note in the triage or in the text that §9 is a direct
   corollary of the STEER seven-period bound plus the two dictionary bullets. On export, merge it into the existing
   STEER FRONTIER §6 line rather than adding a new one.

## 5. Triage and scope

* §8 is a pointwise partial link with no payment: NULL for STATUS, at most a WAVES line.
* §9 is BARRIER-SCOPED and should merge with the STEER line.
* §0 Labels: the §8 label "without GRH" is correct for the fixed-ℓ theorem only. The §9 label rel. STEER §§1–4 is correct.
* I do not find any statement that could be read as ES for a family, beyond the scoped link and barrier claims.

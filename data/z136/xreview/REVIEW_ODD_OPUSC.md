# Hostile cross-lab review of z136 ODD (Opus, reviewer C)

Object: `notes/z136/ODD.md` and `scripts/z136_odd.py` at `60ef0cd57` (diff `fe0055107..60ef0cd57`: these two files only;
no data). Author lane: Astra. Reviewer: Claude Opus (other lab). Read via `git show`; scratch in `mktemp -d`.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§2–7. All the fixes concern form and scope.
Triage BARRIER-SCOPED is correct. STATUS delta none is correct. At most one FRONTIER §6 line. **No ES claim; ES open.**

## 1. What is actually claimed (scope check)

* §2 (finite, p=12289): take the I-triple `(134,13,97,2,55)` with support S0={2,13,67,97,p}. No pair (1) on any face or
  label has an output ratio w with B(w) supported on S0. This is a statement about one starting alphabet at one prime.
  Pairs exist at p (R=15 on Y, using the new prime 281).
* §§3–7 (infinite): for ≫_ε X/log²X primes p∈(X,2X] in an explicitly sifted family (2p+1=69Q, Q is X^δ-rough and
  squarefree, there are local conditions modulo a huge H, and a rescue prime divides p+1), we have the following:
  * the II-triple T=(3,1,3Q,2) is not a pair output;
  * every **other** ES triple has the fresh-radical bound (3) in every slot ("fresh" means outside 6Q, after stripping p);
  * every other ES triple has ≥2 distinct fresh primes overall.
  * The consequence "T has no neighbour under moves that keep one denominator or import ≤1 prime" is correct, and
    trivially so: no first move exists at all.
* Relevance: this kills only the *rescaling premise*, i.e. "from any supplied solution, reach a pair by reusing its
  primes plus ≤1 new prime". It does not bear on whether pairs exist (they do, through the rescue). The note says this
  itself (§0 Scope, §7 Limit). I agree with the scope as written.

## 2. Line-by-line checks (hand)

**§1.**
* (2): I checked the T identities. 4·3·3Q=p+L with L=(3Q+1)/2, using 2p+1=69Q, and L≡3 (8).
* The I1 map p=(ij−1)k−i ↦ (U,V,L,t,A)=(1,jk−1,j,k,(ij−1)/4) holds: 4AUV=pL+1.
* The Z57 §4.6 census reports I1 = 0 zeros at the 141,502 primes ≡1 (4) up to 4,000,001. That supports the "prior guard".
  I did not re-run the census or recheck that the I1 slice equals U=1.

**§2.**
* Each table row is a valid w≡−1 mod R with Z/B(w) as stated. The X row and the Y row are the X-I and Y-I presentations
  of the seed. The S row is the S-II presentation of the different triple (1,2,1539,67).
* The bounds U<p/2 and V<p² on Y follow from k=4AUt−p, kL=4AU²+1 and kV=pU+t. I rederived all three.
* The sign/letter argument (ALLOY §5 with squarefree slack 134) is correct. The residue sets match: Y gives {13,38},
  with −u² ∈ {41,51}. X gives {13,760,1645,824,830,380}, with −u² ∈ {497,536,1193,1235,1478,1643}. Neither meets the
  divisor-ratio sets.
* S is excluded because its budget 134p is squarefree (ALLOY §1).
* The R=15 examples check out: 1124·41=46084; r²≡−M≡4 mod 15; residues 8,8 and 8,7.

**§3–4.**
* ALLOY §6 applies to T. The label is 23, L>9072 for large p, 108Q² is fourth-power-free, and V=3Q is odd.
* The counting convention (4) holds. Q₀≪X^{1−δ}. The Rankin step gives X^{o(1)} supported C₀, because ω=O(log X/log log X).
  The exponent arithmetic 1−δ+h=1−ε/2 is right.
* p-free, q missing: the dividends U+V and 4AW²+1 are fixed by the splitting. I checked kL=4AW²+1 for both W.
* I p-slot: p | 4C₀−(69Q₀)^b. This is odd, hence nonzero.
* II p-slot: I checked (5): (4AWt−1)W′=pt+W. The E-congruence and the sum over D and the dyads give X^{1−ε/2+o(1)}.
  *Small gap:* (69,m) can be 3 or 23, which is not covered by "(Dt,m)=1". It only changes a constant ≤69.

**§5.** All checked:
* The Q²|C exclusions (4kC=p(p+k)+4At² and the mod-Q² identity). The congruence is right, and so is k≡3 (4)⇒k≥3.
  Parity, 16At²≠2k−1, would be shorter.
* 2k=αq+1 with α odd.
* The I divisor k | α^j+(−1)^jD for j=0,1,2.
* The II-free case k | αu−v, with vanishing ⇒ t=2u ⇒ u=1.
* The three II p-slot vanishing cases: the parity case, the negative case, and the linear case ⇒ W′=t/2.
* The final step: (8A−1)V=69Q, Q|V, and 8A−1=23 is the only divisor of 69 that is ≡7 (8). This gives exactly T.

**§6.**
* The local conditions give p≡1 (840), v₃=v₂₃=1 and no small primes in Q.
* (7): d | W+t and d | 4At²+1 give d³≤20AW²t²≤20C².
* g≤13225·3C^{2/3}. The per-C bound (m/g)^{−.9}≲3953 C^{−.3}≤13225 C^{−.3}.
* The tail: the geometric sums are 431.0 and 175.2, and the total is 0.0145<.03.
* The rescue: L≡7 (8), V≠2, Σ1/(r−2) diverges.
* The transfer: the dimension-one linear sieve with s=(1/2−ε/2)/(1/4−ε/2)>2 and BV at fixed K.
* The class counting cancels the K-Euler factors. The tail uses the Selberg dimension-2 bound at level X^{.4}.
* Using (m,23) rather than (m,529) in the certificate is only conservative.

**§7.**
* The case tree is exhaustive:
  * II: D=1, or D>1 with U=1,t=2,V=cD.
  * I, U=2t: D>1 gives a divisor power saving; D=1 gives row 3.
  * I, U≠2t:
    * a Q-prime in V gives q | U−2t and a polynomial in r;
    * D>1 with e=0 or e>0;
    * D=1 with e>0 is impossible (r | kU−t, which is small);
    * D=1 with e=0 gives row 4.
* I checked each inequality: k>D/2, U,t≤4w, t≡2U mod D, |kU−t|≪w³<r (since 3γ<h).
* The four sieve rows have pairwise non-proportional integral forms. For row 4, L≥3 rules out proportionality. Their
  H-sums converge.

## 3. Independent replays (fresh code, not the author's)

All runs were under `ulimit -v ≤2 GB`, one process, each <10 s.
1. **§2 table, by a different enumeration.**
   * Method: take all S0-smooth coprime a<b with ab≤p²/2, and then all R | a+b. On X/S, R≡3 (4) and R<p.
   * Y bounds are derived independently: a≤p/2+1, b≤2pa+p.
   * Result: exactly the three rows.
2. **Brute force over all (r,s,M) on the three rows.**
   * Method: every signed exponent distribution with B(r)B(s)B(M) | Z, r,s≠1, both sign relations.
   * Result: **0 pairs** on Y55, X1647 and S535.
   * Note that each row's budget Z is *entirely* S0-supported: {2,13,67,97}, {2²,13,67,p}, {2,67,p}.
3. **Author script.** It reproduces 3 rows and smooth slots 10368 → 14 → hits [(6,1,2)].
4. **Size-filter check.** An unfiltered smooth-slot search for C≤2^60 (no (7) filter) gives only (6,1,2). This confirms
   that the filter is only an optimisation, in that range.
5. **Finite-p stress test (falsifier hunt).** I made a full enumeration of all ES triples at p=770281 (Q=83·269, 174
   triples) and at p=982801 (Q=61·467, 148 triples). Both are ≡1 (840), have 2p+1=69Q, and have Q rough above p^{.24}.
   They satisfy only the *coarse* family conditions.
   * Other triples with an F=1 slot occur, e.g. II p-slot C=12 and C=144. These are exactly the 3-smooth slots that
     §6's local conditions remove (for example 47 | W+t fails for C=12).
   * Triples with ≤1 fresh prime occur in rows 2 and 3 of §7, e.g. (716,1,269,2) and (97001,2,269,1) at 770281. There is
     also one with F=23<p^{1/4} at 982801.
   * So nothing contradicts the theorem, but the theorem cannot be checked numerically:
     * its local modulus H involves ℓ^N for all ℓ≤N>4·2^180;
     * the §7 saving is only (log log X)^B/log X.
6. **Sharpness (Assessment, my construction).**
   * Take q₁ | Q with q₁≡5 (8) and A=(3q₁+1)/8. Then (A,1,23Q/q₁,2) is a II triple: (8A−1)V=69Q.
   * Its fresh primes are {23} ∪ primes(A). At p=770281 this is (101,1,23·269,2) with fresh sets {101,23},{101},{101,23}.
   * In the family q₁ can lie just above X^δ. So it is plausible that both the exponent 1/4 in (3) and the count "two" in
     §7 are essentially optimal for this family. Assessment, not proved.

## 4. Required fixes (by location)

1. **§0 Label.** Add the transitive inputs: VEER §6 (the payment→triple step used via ALLOY (2)) and OFFSET §1 (the
   Y exception used via ALLOY §3 and in the §6 rescue). Update "Review:" to cite this file. Change "independent check
   pending" to point to §3 replays 1–4 here.
2. **§0 Result / §3.** Define "fresh" in §0 (prime ∤6Q of the stripped slot, i.e. outside T's support apart from p).
   State that the onset is ineffective and astronomically large: the family needs p≡1 mod ℓ^N for all ℓ≤N>4·2^180,
   and rescue primes r>N. Say that no member can be exhibited. "Infinitely often" is accurate but should carry this.
3. **§2.** "even if the reserve and roots use arbitrary other primes" is vacuous here, because all three surviving
   budgets are S0-supported (replay 2). Say so, or rephrase the claim as a statement about w only.
4. **§4 II p-slot.** Replace "(Dt,m)=1" by "(Dt,m)=1; (69,m)≤69 costs a constant".
5. **§3 bullet 1.** Forward-reference §6 for the "distinct disjoint pair elsewhere" (the rescue r | p+1 is a family
   condition, not a consequence). Also list 23∤Q among the family properties used in §7.
6. **Notation (form).** The note overloads symbols:
   * D: denominator in §3, (Q,C) in §4/§7, and a multiple-of-4 integer in §5;
   * H: the modulus in §6 and the interval length in (8);
   * Y: a face and a dyad scale;
   * r: the rescue prime and the fresh prime;
   * k: several meanings.

   Rename at least D in §5 and H in (8).
7. Optional: in the first §5 bullet, use the parity argument (16At²≠2k−1). Optionally add the sharpness example of
   replay 6, labelled Assessment.

## 5. Not checked

* The sieve-theory inputs in full detail: uniformity of the linear-sieve constant in K, the Selberg dimension-2/3
  levels and remainders, and the BV application. I checked their structure and parameters, not their constants.
* ALLOY §§1–3,6, VEER §6 and OFFSET §1 themselves. These are taken as reviewed elsewhere.
* The Z57 census and the identification of the I1 slice with U=1.
* The comparison with EVERY, and priority.
* Smooth slots in 2^60<C≤2^180 without the (7) filter. Only the filtered run was replayed.

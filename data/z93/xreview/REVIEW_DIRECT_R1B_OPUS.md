# REVIEW_DIRECT_R1B_OPUS — hostile cross-lab review of z93 DIRECT R1b

Reviewer: Claude Opus (cross-lab). Assigned range: **exactly `9ca5ec6a5..36dbb6ee1`** (one commit `36dbb6ee1`):
`notes/z93/DIRECT.md` (§0 edits, R1a fixes, new §§4–5) and `scripts/z93_direct_winding.py`, read with `git show`/`git diff`.
Comparison sources: `notes/z92/ADVERSE.md` §§1, 3, 6–7, and my R1a report `data/z93/xreview/REVIEW_DIRECT_OPUS.md`.
I did no outside literature search and reviewed no uncommitted work.

**Verdict: ACCEPT as scoped (METHOD-CX / BARRIER-SCOPED; STATUS delta none).** I found no mathematical error in §§4–5.
There are two required fixes, both about attribution and labels (§5 below). Nothing here is ES, eventual ES or a
candidate proof or disproof, so there is no CLAIMED item.

## 1. R1a fixes (prior review), all verified as applied

* The §0 label now separates PROVED, CERTIFIED and CONDITIONAL, and the Review line cites the R1a report. ✔
* χ_p(ab)=−χ_p(k) now says it uses §1 at t=1. ✔
* The bound DE≤21 is explicit (6s²DET²≤kh≤122sT²). ✔
* The admissibility sentence is rewritten correctly. M now carries v_ℓ(M)>v_ℓ(120)+max v_ℓ(Pa+b) for every ℓ|M. That
  gives integrality and q≡1 mod 120. At ℓ∤M (so ℓ>29) the slopes are units, so there are ≤29 roots. ✔
* The replay coverage sentence is accurate: P with both anchors, plus (2) for the 424 primes, but not a second full
  enumeration.
* Optional and not done: the script still prints rather than asserts the first-return values. This is not required.

## 2. §4 "winding" marks

**Definition and payment.** Take r=p and integers d_i|H with Σ=4Hw.
* For d₁+d₂+pd₃, dividing by pH gives 4w/p = 1/(pH/d₁)+1/(pH/d₂)+1/(H/d₃). This is Type II, with two p-denominators.
* For pd₁+pd₂+d₃ the same division gives Type I.
* Scaling by w then gives 4/p. ✔
* The patterns D+D+D and pD+pD+pD can never vanish: their sum is at most 3H<4H after dividing out the unit p. So the
  mark is exactly 0∈V+V+V for V={d,pd mod 4H}.
* r↦1/r invariance: multiply the relation by r⁻¹. ✔
* A mark at p^j pays only 4/p^j. ✔

**Necessity (ES at p ⇒ some H marks p).** Let x be the smallest denominator, so x≤3p/4 and p∤x. The residual
(4x−p)/(px) has p-valuation exactly −1, and 4x−p≡3 mod 4 so it is ≥3.
* If v_p(y)=e≥2 and v_p(z)≠e, the sum would have valuation −max<−1. So both valuations equal e.
* Then 1/y+1/z≤2/p²<3/(px), because x<3p/2. Contradiction. ✔
* All three denominators divisible by p would give 4=Σ1/n_i, which is impossible. ✔
* The stripped lcm H marks p with w=1. ✔

Replay: for p∈{17,41,73,89,97,113} I enumerated every solution by brute force (49 solutions). Every one had all
p-valuations ≤1, and the induced H marks p in every case.

**Priority/analogy (required attribution).** The mark is the same object as `ADVERSE.md` §3's condition
`0∈V+V+V` on the grid L=H, with V={d,pd mod 4L}. The equivalence "ES at p ⟺ some H marks p" is ADVERSE §1 (positive
solution ⟺ zero-sum of three A-steps; converse m=1), together with the valuation-one statement used there and in
§6 (via `SIGNED_REFACTOR.md` §2). DIRECT re-derives these correctly but does not cite them. What is new in DIRECT is
the **power orbit**: asking which r=p^j in ⟨p⟩ mod 4H are marked, which ADVERSE never considers. In ADVERSE's
terms, it is the same grid with the step set A twisted to A_j={1/d,p^j/d}.

**Finite examples** (author script replayed in 0.2 s; independent replay with a different engine, using a set of pair
sums with a membership test rather than the author's triple loop):
* H=44, p=17: ord_176(17)=10. The odd unmarked exponents are exactly {1,9}; 3, 5 and 7 are marked.
* H=1456, p=18553 (prime, ≡1 mod 8): ord_5824=24. The odd unmarked exponents are exactly {1,23}; the other ten odd
  classes are marked.

Both claims are confirmed. Since the enumeration is complete at fixed H and replayed by two engines, the examples can be
labelled **CERTIFIED**. The note's "EVIDENCE (finite tests)" undersells them. The interpretation ("additive generation of
1 by marked exponents does not force a mark at 1") is correct as a counterexample to that proposed forcing.

## 3. §5 Theorem (quantitative supply on exponent progressions)

**Euler signs and certificate.**
* q≡3 mod 4 and (p/q)=−1 give, for odd j with t_q|j, p^j≡(−1)^{j/t_q}=−1 mod q. Here t_q=(q−1)/2 is odd.
* Mod 8: 1+2q+p^j≡1+6+1≡0. So 1+2q+p^j≡0 mod 8q=4H_q, with 1, 2q and 1 dividing H_q=2q: a Type II pattern D+D+rD.
* Lifting to H=lcm by the factor H/H_q is fine.
* q≠p and q>p+1 hold, so the certificate fails at j=1 as stated.

Replayed: 1014 (p,q,j) checks over 8 primes p, q<400, j up to 12t. The F2 remark checks out (1+6+17=24≢0 mod 16).

**Common modulus.** All q share one H=2∏q, with log H≤θ(z¹²)≪(log M)^24. It is prime to p. ✔ "One H for every odd class
a mod M" is the correct quantifier order: the q's are chosen independently of a, and only (t_q,M)=1 is needed.

**Sieve and BV.**
* *Setup.* The sifted sequence is the primes q∈(X,2X] in a fixed class c mod 4p, with c≡3 mod 4 and c a nonresidue mod p
  (so c≢1 mod p and p∤q−1). The sifting primes are the odd ℓ≤z, ℓ≠p, each with density g(ℓ)=1/(ℓ−1). This has dimension
  κ=1 and V(z)≍1/log z by Mertens. ✔
* *Level.* D=z³≤X^{1/3} because X≥z⁹. The moduli 4pd≤4pz³ are inside the Bombieri–Vinogradov range. The remainder
  O_p(X/log⁵X) beats the main term ≍X/(log X·log z), since log z≤log X. ✔
* *Sieve parameter.* s=log D/log z=3. The lower linear sieve has f(3)=2e^γ log 2/3≈0.82>0. ✔
* *Coprimality to M.* M has ≤log M/log z prime factors above z. Each kills ≤2X/z+1 primes q, so the total
  O(log M·(1+X/z)) is o(X/(log X log z)): the ratio is ≍(log log M)²/log M. ✔
* *Summing.* Each of the ≍log z dyads in [z⁹,z¹²] contributes ≫1/(log X log z)≍1/log²z, so Σ1/t_q≫_p 1/log z≍1/log log M. ✔

**Density and second moment.**
* *Mean.* Z(j)=#{q: t_q|j} on j≡a mod M, with (lcm of the t's, M)=1. By CRT the mean is Σ1/t_q, and the pair
  frequencies are 1/lcm(t,u). ✔
* *Divisor sum.* Σ_u gcd(t,u)/u ≤ Σ_{d|t} Σ_v 1/v, where v≤z¹² ranges over integers free of primes ≤z. The inner sum is
  ≤∏_{z<ℓ≤z¹²}(1−1/ℓ)⁻¹≍12 by Mertens. Also t<z¹² has ≤11 prime factors, so τ(t)≤2¹¹. Hence EZ²≪EZ. ✔
* *Cauchy.* P(Z≥1)≥(EZ)²/EZ²≫EZ≫1/log log M. ✔

**Precision notes (optional).**
* BV relies on Siegel–Walfisz, so the threshold "sufficiently large M (depending on p)" is ineffective. Say so.
* The certificate is the R1a §1 Euler example (k=q, i=t_q, A=B=1) frozen at the fixed modulus H_q=2q. One prime q
  already gives relative density 1/t_q in each class coprime to t_q. The theorem's added content is only the common
  polylog-height H with uniform density ≫1/log log M across all odd classes. Say so to avoid overselling. ES for p^j is
  unconditional for large j anyway (R1a §1).

## 4. §5 "Gap and screens": the large-prime lemma

**Claim.** For K prime to p, adjoining primes ℓ>3pK (any multiplicity) to K does not change whether p is marked.

**Proof check.** The adjoined primes do not divide K. Write the marked relation divided by H as three positive terms
1/n or p/n with n|H, summing to 4w∈ℤ.
* A term with n∤K has a prime ℓ>3pK in n, so it is <1/(3K).
* The terms with n|K lie in (1/K)ℤ. So the n∤K terms sum to an element of (1/K)ℤ∩[0,1/K), which must be 0. Positivity
  then makes them absent.
* The surviving relation lives at K. The converse is scaling. ✔

**Application.** K=2 is unmarked: p≡1 mod 8 and the sums lie in 3..6, never ≡0 mod 8. The theorem's H=2∏q has all
q≥z⁹>6p. So that H never marks p. ✔

Replay: 1248 random tests (7 primes, K≤60, primes ℓ>3pK as ℓ, ℓ² and ℓℓ′) showed **0** changes in markedness. All three K=2
tests are unmarked.

**Relation to ADVERSE §§6–7.** This is the same root cause as ADVERSE's conductor localization. There, "an L containing a
crossing contains it on a subgrid dividing L within" C≤(p+1)(p+3)²/(48q). DIRECT's lemma is not implied by ADVERSE §7:
primes in (3pK, p³/(48q)) are not excluded there. It is sharper for a given K and elementary. The two should be
recorded together as one FRONTIER §6 root cause: *ambient/auxiliary height never supplies a crossing; only the
conductor of an actual solution matters.* Merge them rather than adding a new line.

**Scope statements.** These are accurate:
* "no non-circular return here even with every mixed divisor";
* "witnesses escape every fixed height";
* "new supply would have to involve small primes of the actual base denominator" (this last is an Assessment).

The F1–F4 and B1–6 screens are honest: no average over p, and odd j with (p/q)=−1 is essential.

## 5. Required and optional changes

**Required:**
1. **Attribution.** In §4, cite `notes/z92/ADVERSE.md` §1/§3 for the mark ⟺ 0∈V+V+V ⟺ ES-at-p equivalence and
   the valuation-one lemma (`SIGNED_REFACTOR.md` §2). In §5, cite ADVERSE §§6–7 next to the large-prime lemma as the same
   root cause. Present the power-orbit twist as the new ingredient.
2. **§0 labels.** Give §4's finite examples as CERTIFIED (complete at fixed H; replayed by an independent engine here),
   not EVIDENCE. Add explicit labels:
   * "PROVED (elementary): ES at p ⟺ some H marks p; large-prime lemma";
   * the theorem as "PROVED rel. BV (ineffective threshold), linear sieve, Mertens".
   
   Update Review to cite this file for §§4–5.

**Optional:**
* State that the §5 certificate is the R1a Euler example at fixed modulus, and that a single q already gives density 1/t_q.
* Update the §0 Result sentence, which still describes only R1a.

**Triage.** Keep METHOD-CX, with no STATUS delta. At most one merged FRONTIER §6 line (with ADVERSE) for the large-prime
lemma. The theorem itself is a NULL-type supply that, as the note shows, provably cannot reach j=1.

## 6. Not checked

* I did not derive f(3) from first principles; I used the standard Jurkat–Richert formula f(s)=2e^γ log(s−1)/s on [2,4].
* I did not recompute BV constants.
* I made no attempt at a better supply.
* Beyond the two given examples and the brute tests above, I ran no finite winding searches.
* I did not check external priority. The repo grep for an earlier large-prime lemma found nothing.

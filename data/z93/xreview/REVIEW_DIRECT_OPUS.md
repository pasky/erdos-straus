# REVIEW_DIRECT_OPUS — hostile cross-lab review of z93 DIRECT R1a

Reviewer: Claude Opus (cross-lab for an Astra-authored note). Assigned range: **exactly `5ac2b3180..9ca5ec6a5`** (single commit
`9ca5ec6a5`): `notes/z93/DIRECT.md` and `scripts/z93_direct_power.py`, read with `git show`. No uncommitted work reviewed.
Dependencies consulted: `AMPLIFY_EXCEPTION.md` §3.2, `PROPAGATION_CLOSURE.md` §3 (Lemma D), `notes/z84/EGYPT_DESCENT.md`
§2.3 (Lemma 2), `BRAINSTORM/z26_fermat_cyclotomic.md` (priority/consistency only). No outside literature.

**Verdict: ACCEPT as scoped (METHOD-CX; STATUS delta none). No mathematical error found.** Required changes are only labels
and wording (§4). Nothing here is ES or a candidate proof or disproof of ES. There is no CLAIMED item.

## 1. What I checked, line by line

**Split (1) and its normalisation.** With N=p^t X_t and k=4X_t−p^t, gcd(k,N)=1 because p∤k and gcd(k,X_t)=gcd(p^t,X_t)=1.
The forward and converse directions of the standard split k/N=1/Y+1/Z ⟺ coprime C,D, CD|N, k|C+D are correct. So is the
displayed pair Y=(N/C)(C+D)/k, Z=(N/D)(C+D)/k. If p is placed in D instead of C, the relabelling A↔B covers it. Restricting
to k prime to p is part of the setup, so solutions with p|k are out of scope. That is correctly worded.

**Parity/sign (§1).** For an odd prime q|X_t we have p^t≡−k mod q, so (−k/q)=(p/q)^t. If X_t is even, then
k≡7 mod 8 and (−k/2)=1=(2/p) when p≡1 mod 8. Since −k≡1 mod 4, Kronecker reciprocity gives (m/k)=(−k/m) for every
m|X_t, including even m. For even t, all divisors are residues mod k, and the congruence p^iA≡−B gives (p/k)^i=−1, so
(p/k)=−1 and i is odd. ✔ Brute replay: every split (1) at t=2 for p∈{17,41,73,89,97} (all k≤2p²), giving 235 splits,
had i=1 and (p/k)=−1. Consistent with Lemma D of PROPAGATION_CLOSURE (its t=2 specialisation).

**Type I/II reading at t=1.** For i=1 exactly one denominator is divisible by p (Type I). For i=0 two are (Type II). ✔

**Order test.** Since 4AB|p+k and gcd(p,4AB)=1, we get 4AB|p^t+k ⟺ p^{t−1}≡1 mod 4AB. The condition k|pA+B does not
depend on t. So an even return exists iff the order is odd, and the first return is ord+1. ✔ Brute check: for every Type I
anchor at p∈{17,41,73,89,97,113,137} and every t≤12, 4ab|p^t+k ⟺ t≡1 mod ord_{4ab}(p).

**Euler-criterion remark (§1).** k=q≡3 mod 4 with (p/q)=−1, i=(q−1)/2 and A=B=1 works for all t≥i. ✔ (replayed for
6 primes × 7 values of q × 6 values of t). This shows that solubility at infinitely many powers carries no information.

**Two-anchor parity lemma (§2).** I re-derived the identity 4abcd=p(a+c)+b. It is symmetric in a↔c, so the y-anchor data
is (k′=4y−p, c, b). (b,c)=1 and p∤abc. The derivation of χ_p(ab)=−χ_p(k) silently uses the §1 identity at t=1:
(m/k)=(m/p) for m|x, and (p/k)=(k/p). Together with χ_p(k)=χ_p(abd) (since k≡4abd mod p) this gives χ_p(d)=−1. Then
4acd≡1 mod p gives χ_p(ac)=−1. An odd order mod 4ab makes p a square mod each odd q|a, so χ_p(a)=1; likewise
χ_p(c)=1 at the other anchor. Contradiction. ✔ This agrees with EGYPT_DESCENT Lemma 2's (d/p)=−1 orientation. The
author's script asserts the parity at every solution for all 424 primes, and my independent replay at P does too.

**Criterion (2) and the bound.** Order 1 means 4ab|p−1, and then k≡−1 mod 4ab. Conversely, (2) gives back (1) with i=1.
The complementary factor h satisfies h≡−(a+b) mod 4ab with 0<a+b<4ab, so h≥4ab−a−b and k≥4ab−1. ✔

**First-return definition.** "Common data" at t=1 and at even t forces i=1, by the parity lemma. So the first return is
1+min{odd anchor orders} over all Type I anchors, and it is ∞ if no anchor has odd order. ✔

## 2. Proposition (Dickson): the step-by-step audit

* *Case T|ab.* If T|b then a|s≤30, so pa+b=O(T) while kh≥(4abD−1)(4abE−a−b)≫T²: impossible for large T. If a=uT, then
  kh≥6s²DE·T² for T>30 and pa+b≤122sT². So DE≤21, which makes the claimed "absolutely bounded" explicit. The coefficient of T
  is u−4sE−4sbD in kh against u in pa+b. I recomputed it: kh=αβT²−(αb+β)T+b with α=4sD and β=4sE−u. The two sides are
  distinct polynomials of degree ≤2, so only finitely many T satisfy any of them. ✔
* *Case ab|30.* This gives 27 ordered coprime pairs (Σ_{n|30}2^{ω(n)}=27), hence 29 forms with T and p. ✔ The bad primes are
  excluded: Pa+b≡a+b≢0 mod 3517 and Pa+b≡b≢0 mod P. ✔
* *Integrality and initial value.* Since M contains every prime of Pa+b to a higher power, L_{ab}(n)=1+(120aM/(Pa+b))n
  is integral and equals 1 at n=0. ✔
* *New prime ≡1 mod 4ab.* This needs 120 | 120aM/(Pa+b), i.e. v_ℓ(M)≥v_ℓ(Pa+b) at ℓ=2,3,5. That is implied by "high
  enough powers", and since 4ab|120 it gives k=e·q≡e mod 4ab. ✔
* *Admissibility.* The forms are units mod ℓ|M at n=0. For ℓ∤M we have ℓ≥31, and each coefficient is either a unit or
  ≡0 (then the form ≡1), so there are ≤29 roots, which is fewer than ℓ. ✔ The note's phrase "primitive by its value 1" is
  not the operative reason; the reason is that the coefficients are supported on primes of M. See the wording fix below.
* *Conclusion.* Each divisor of (Pa+b)q is e or eq. Either would give (2) at P, which the certificate excludes. The
  (23,1,9) anchor persists because p≡P mod 120M ⊇ 36·23, so ord_36(p)=ord_36(13)=3. P≡361 mod 840, which is a Mordell
  class, and 840|M. ✔

**Numerical replay of the construction** (`/tmp` scratch, under 1 s). I built M explicitly (292 digits) and checked the
following:
* all 29 forms coprime to M;
* every L_{ab} integral with coefficient ≡0 mod 120;
* no local obstruction at any prime <20000;
* the (23,1,9) anchor has order 3 on the progression.

I did not search for an actual Dickson prime tuple; with 29 forms of size ~10^292 that is infeasible.

## 3. Independent finite replay of the certificate at P=422041

* **Author's script, replayed** (20.5 s, ulimit 500 MB). Output: `record 17 2` (only), `tested 424`; at P, 59 solutions,
  first return 4, row (105516,1,9,18350,11724,3,1830); 34 nontrivial order-one pairs checked. Matches the note.
* **My own engine** (sympy plus a sieve; a different enumeration method):
  * Type I solutions via (ky−N)(kz−N)=N² with N=px. All of p² goes into kz−N, so ky−N runs over the divisors of x², for
    x∈(p/4,2p/3].
  * Anchors are recovered from the reduced ratios y/z and x/z, and orders come from `sympy.n_order`.
  * Results: **59** unordered Type I solutions; **no order-1 anchor**; nine order-3 anchors, including (23,1,9), and
    (23,18,1) on the other side.
  * The direct power scan gives a first even t=4 for (23,1,9).
  * Criterion (2) with **no size cutoff** (all coprime ab|(P−1)/4, all divisors of Pa+b) has **0 hits**.
  * Criterion (2) also holds at all **424** primes p≡1 mod 8 in [17,15000). This is an independent method for the "t=2
    everywhere below 15000" EVIDENCE.

  The P certificate is therefore covered by three methods, two of them independent of the author's code.
* **Priority/consistency.** The order-parity theme for *Type II* moduli exists in `BRAINSTORM/z26_fermat_cyclotomic.md`
  (ord_{4ab}(p) always even there). Its Prop 4.3 ("no Type I/II class modulus 4ab divides p−1") uses the classical
  class modulus, not DIRECT's anchor modulus 4AB with AB|x. There is no conflict: p=17, k=3, a=b=1 gives
  4/17=1/5+1/30+1/510 with 4|p−1, and the 424-prime replay asserts the identity at every hit. I found no earlier "first
  return" result of this kind in the repository.

## 4. Required and optional changes

**Required (labels and wording only):**
1. §0 Label. The P example and the no-order-1 statement are **CERTIFIED** (finite exact check), not PROVED. Suggested
   label: "PROVED (sign lemma, order test, anchor-parity lemma); CERTIFIED (P=422041: no order-1 anchor, order-3 anchor;
   424-prime t=2 census); CONDITIONAL on Dickson (infinitude)". Update `Review:` to cite this file. "One engine" is now
   superseded by the independent replay in §3.
2. The admissibility sentence ("each reduced form is primitive by its value 1") should state the actual reason. For
   ℓ∤M, ℓ>29, and the coefficient 120aM/(Pa+b) is a unit mod ℓ, or the form ≡1. So there are ≤29 roots, fewer than ℓ.
   Also say explicitly that v_ℓ(M)>v_ℓ(Pa+b) for ℓ|M, which gives integrality and q≡1 mod 120.

**Optional:**
* State in §2 that χ_p(ab)=−χ_p(k) uses the §1 identity at t=1.
* Give the explicit bound DE≤21.
* Make the script `assert` the printed values (first return 4 at P, 59 solutions, record never above 2, 424 tested) rather
  than only printing them.

**Scope/triage.** METHOD-CX/NULL with no STATUS delta is right. It disproves "first return is always 2" (Dickson-
conditional infinitude, unconditional single example), and it does not bear on ES. The note's own B1–6 and F1–F4
disclaimers are accurate. No FRONTIER §3 entry is warranted; at most a one-line FRONTIER §6 item or the WAVES line.

## 5. Not checked
* I did not run Dickson numerics beyond local admissibility up to 20000.
* I did not test returns beyond the first, or other P, or the "next pressure test" idea.
* I did not independently re-enumerate p<15000 Type I solutions; only criterion (2) was replayed there.
* I did not check the F2 numerator-8 remark beyond the arithmetic at p=241: 4∥252, 11|242, ord_4=1.
* I did not check external priority.

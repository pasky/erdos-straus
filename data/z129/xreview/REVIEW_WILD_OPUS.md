# Hostile review: z129 WILD (`notes/z129/WILD.md` at f60bb55fe)

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Diff 99168bf2a..f60bb55fe touches only the note (67 lines, no scripts or data).

**Verdict: ACCEPT-WITH-FIXES.** The theorem is correct as stated. I checked every identity, bound and reduction by hand, and the numerical replays below agree. The required fixes are about positioning and scope wording, not about the mathematics. Triage BARRIER-SCOPED is right, and STATUS delta none is right. No proof or disproof of ES is claimed, and none follows.

## 1. What is claimed

Fix a prime p in the Mordell classes. The trials are the triples (m,a,c) with m≡3 (4), χ(m)=−1, C=(m+1)/4 and ac|C. A trial has two prices, the least h≥1 with pc+ha≡0 (m) and the least h≥1 with hpc+a≡0 (m). The claim is the following.

For 0<ε<1/3, every prime ℓ≥ℓ₀(ε) and every T≥3ℓ, there are infinitely many primes p≡1 (840) with least nonresidue ℓ such that every trial with m≤T has both prices >H=⌊ℓ^{1/3−ε}⌋. These primes can also be chosen to have a ★ solution at a level r>T.

## 2. Line-by-line check

**§1.**
* The h=1 equivalence with Type II holds. With C=acd and b=(pc+a)/m we get 4abcd=b(m+1)=pc+a+b, which gives 4/p=1/(abd)+1/(pacd)+1/(pbcd).
* The sign holds: (t/m)=1 for every t|C. For an odd prime q|C, (q/m)=(−1/q)²=1 by reciprocity, because m≡−1 (q) and m≡3 (4). If 2|C then m≡7 (8). Hence (p/m)=(−1/m)=−1, and (m/p)=(p/m) because p≡1 (4).
* "a/c ranges over Z/C, Z|C²" is correct by valuations: v(a)=max(z−t,0) and v(c)=max(t−z,0).
* The two prices are reciprocal mod m, since h₁h₂≡1.
* The negative level ℓ or 3ℓ exists because χ(3)=+1 when p≡1 (12). The trivial bound is minimum price ≤m−1<3ℓ.

**§2, identities.** All five identities (Jc=Na+e, J′a=Nhc+e, JJ′=N²h+4de², fJ=4a²d+h, fJ′=4hc²d+1) follow from 4acd=Nf+1 and ef=a+hc. I verified them symbolically by hand and also on every enumerated tuple in §3 below. J and J′ are positive because of the last two identities.

**§2, size bounds.**
* If a≤hc, then 3acde≤e(4acd−1)=N(a+hc)≤2Nhc, so ade≤2Nh/3. Then c≤Na+e.
* If a>hc, then cde≤2N/3 and a≤Nhc+e.
* The replay checks these bounds as a completeness claim. Brute force over f≤F₀ found exactly the bounded enumeration restricted to f≤F₀, for N∈{103, 211, 1009, 7³, 11³, 11⁵}.

**§2, product (case a≤hc).** If a²d≥h, then fJ=4a²d+h≤5a²d. So f·(HJ)·(Hde)²·(ae)≤5H³(ade)³≤5H⁶N³=5B⁵, with five factors. The case costs hold:
* **HJ≪B:** fix h and J, then use the τ₃ splits of Nh+J; c follows. Total H·(B/H)·N^{o(1)}.
* **Hde≪B:** there are ≪(B/H)log B pairs (d,e). Each h together with a split JJ′ of N²h+4de² gives a and then c.
* **f≪B:** first take the τ₃ splits of Nf+1. Since (c,f)=1, h lies in a single class mod f. This gives Σ(1+H/f)=B+H log B.
* **ae≪B:** a split J of Na+e fixes c. The condition Nh≡−J (mod 4ae) leaves at most 1+H(4ae,N)/(4ae) values of h. Moreover Σ_{n≤B}(n,N)/n≤τ(N)(1+log B) holds for odd N.
* **a²d<h:** there are O(H²) triples (a,d,h). A divisor f of 4a²d+h determines c=(Nf+1)/(4ad) and then e. Here H²≤B needs H≤N^{3/4}, which holds.

**§2, product (case a>hc).** f·J′·(de)²·(ce)≤5h(cde)³≤5hN³. The four reconstructions hold. Summing (hN³)^{1/5} over h≤H gives B. So (3) holds: count ≪ N^{3/5+o(1)}H^{6/5}, uniformly in N=ℓ^k and in H≤N^{1/3}. The comparison with ET §3 is correct: at h=1 this is ET's Type I sextuple product with n=N, as in Z66 §2.2(F). It gives exponent 3/5, not the Type II exponent 2/5.

**§3, profile reduction.**
* With p≡1 at all prime powers ≤max(T,840) away from ℓ, every m≤T has (m/p)=(−1)^{v_ℓ(m)}. So negative levels are m=ℓ^k f with k odd and ℓ∤f, and p≡1 (f).
* Test 2 gives a+hc≡0 (f) and g≡−a/(hc) (N). Test 1, with a and c swapped, gives g≡−hc/a, the inverse class. So each tuple excludes at most two classes mod N.
* The excluded nonsquare fraction is ≤Σ_{k odd}4·#(ℓ^k)/φ(ℓ^k)≪_δ H^{6/5}ℓ^{−2/5+δ}=ℓ^{−6ε/5+δ}→0. This is uniform in T because (3) counts all f.
* ★ at the fresh r holds: a=c=h=1 at m=r works since p≡−1 (r), and χ(r)=(−1/r)=−1. In FRONTIER §2.1 terms, p=4·1·B·C−B−1 with B=(p+1)/r and C=(r+1)/4.
* Dirichlet and CRT finish the proof. p≡1 (840) is included in the prime-power prescription.

## 3. Independent replay (Python, uv; scratch `mktemp -d`, `ulimit -v 2000000`, each run <85 s, one process)

The full-f enumeration uses the note's bounds, and the identities were asserted on every tuple.

| N | H | tuples (all f) | max f | brute f≤F₀ equals enumeration | bound N^{.6}H^{1.2} |
|---|---|---|---|---|---|
| 103 | 4 | 177 | 10817 | yes (F₀=300) | 85 |
| 211 | 5 | 384 | 278789 | yes (200) | 171 |
| 1009 | 10 | 621 | 12731063 | yes (60) | 1005 |
| 7³ | 2 | 115 | 59169 | yes (2000) | 76 |
| 11³ | 3 | 443 | 1330669 | yes (400) | 280 |
| 11⁵ | 2 | 669 | 1.3·10¹⁰ | yes (30) | 3058 |

The counts sit within the N^{o(1)} slack of (3).

**End-to-end reduction check (T<ℓ², virtual profile).** No actual prime p is needed. p mod m is set by CRT, with p≡1 off ℓ and p≡g (ℓ). For each m≤T I computed χ(m) by Jacobi and both prices over all (a,c) directly. The directly bad nonsquare g were exactly the classes predicted from the tuples with f≤T/ℓ:
* ℓ=103, H=4, T=3000: 25/51 bad, sets equal.
* ℓ=211, H=5, T=5000: 39/105 bad, sets equal.
* ℓ=1009, H=10, T=30000: 10/504 bad, sets equal.

The assertion "negative ⇒ m=ℓf, ℓ∤f" never fired. Using all f (T=∞, k=1 only), the bad classes number 39/51, 89/105 and 158/504.

**Not checked:**
* k≥3 end to end, i.e. the profile at ℓ³ (only the k≥3 counts were checked);
* any actual large prime p;
* an explicit ℓ₀(ε);
* ET's own text beyond the product lines 896–912 of the local audit copy.

## 4. Critique (substance)

1. **The comparison with prior work is understated (required).** At H=1 the theorem is exactly the (F)/II-2 part of Z66_UCOVER Thm T. That part uses the same profile e_{ℓ,g}, the same equation 4acd−1=Nf′ with f′|a+c, the same class −a/c, and the same ℓ^{−2/5+o(1)} measure over all levels. WILD cites Z66 only for "the profile". The genuinely new content is the uniform twist h≤ℓ^{1/3−ε} with the weighted product. Naive per-h summation of the ET/Z66 bound gives N^{3/5}H^{8/5}, hence only ℓ^{1/4−ε}. So the gain is the exponent improvement from 1/4 to 1/3, plus both orientations, which Z66's −a/c and −c/a symmetry already nearly contains. State this in §0 or §1.
2. **The exponent is a counting artifact, not a threshold (required wording).** The trivial upper bound is <3ℓ. The theorem leaves the whole window [ℓ^{1/3−ε}, 3ℓ) open, and the note never says that 1/3 is not sharp. Heuristically the all-f tuple count is ~H·N^{o(1)}, which would suggest exclusion up to about ℓ^{1−o(1)}. The replay agrees in direction: at ℓ=1009 and H=10, 69% of nonsquare classes survive all f. A reader of §0 ("prices above ℓ^{1/3−ε}") might take 1/3 as structural. Say "not claimed sharp; the gap up to 3ℓ is open".
3. **The scope of "trials" is narrower than the prose suggests.** Only χ(m)=−1 levels count. That restriction is forced at h=1, but it is a definitional choice for h≥2, where the sign condition is (p/m)=−(h/m). Positive levels are outside the theorem. Say so in one clause.
4. **The barrier's reach is modest.** "Comparing both directions and all subproducts near the first negative level" is refuted only for multipliers ≤ℓ^{1/3−ε} on ℓ-bounded prefixes. The final sentence correctly leaves "genuinely large labels" open. This sits with the established one-prime-profile root cause (Z66 Thm T, z84 §8 and z86 PAYMENT static face). By FRONTIER §6 rules it is a merge into an existing line, not a new barrier class.

## 5. Required fixes (by location)

* **§0 Result and §1 Theorem.** Write ℓ≥ℓ₀(ε), effective but not computed. Spell out "both prices" as: for every trial (m,a,c), neither congruence in (1) has a solution with h≤H. Add "not claimed sharp; trivially the minimum is <3ℓ".
* **§1, after "one-prime profile".** Add the H=1 = Z66_UCOVER Thm T (F) identification, and the 1/4 versus 1/3 statement for naive summation (critique 1).
* **§1 definition.** State that only negative levels are trials, including for h≥2 (critique 3).
* **§2.**
  * "(B+H)N^{o(1)}" absorbs log B factors. State H≤N^{3/4} for the H²-term.
  * Write ade≤2Nh/3.
  * Optional: note that the case product is ≪h, so one may sum (hN³)^{1/5}.
* **§3.**
  * Sum over odd k with ℓ^k≤T.
  * Say "precision ℓ^K, ℓ^K≤T<ℓ^{K+1}".
  * Name the constant (two classes per tuple, nonsquares are half of the units).
* **§0 screens and §1 prose.**
  * Define or point to "signed static levels", "oriented prices" and the F3 "launch".
  * Rewrite the unclear sentence "At a fixed p … no estimate on average over p used to assert a drop" as "the theorem is pointwise in p; no averaging over p is used".
* **§0 Review line.** Cite this file.
* **Triage.** BARRIER-SCOPED. At export, merge it into the existing FRONTIER §6 line that already cites Z66_UCOVER Thm T (z92 COVER, around line 1556) as "(z129 WILD) twisted prices ≤ℓ^{1/3−ε} on all negative levels ≤T, any T". There is no new line and no STATUS change. The WAVES line should note this review.

## Appendix: replay core (paraphrased)

* `tuples(N,H)` enumerates both cases using the note's bounds and asserts the five identities on each tuple.
* `brute(N,H,F0)` runs over f≤F0 with 4|Nf+1, all ac|C and all h≤H with f|a+hc.
* `direct_bad(ℓ,H,T)` uses the virtual profile, a Jacobi sign check and both modular prices over all (a,c).
* The tuple-predicted classes are {−a/(hc), −hc/a} mod ℓ, restricted to nonsquares.

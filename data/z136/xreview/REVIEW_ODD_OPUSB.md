# Hostile cross-lab review: z136 ODD (`notes/z136/ODD.md`, `scripts/z136_odd.py` at `60ef0cd57`)

Reviewer: Opus (Claude), independent of the Astra author. The review covers `git diff fe0055107..60ef0cd57`, i.e. the lane
note and script only. I made no changes to the work.

**Verdict: ACCEPT-WITH-FIXES.** I found no major flaw and no CLAIMED proof of ES. ES stays open. §2 (finite, p=12289)
is CERTIFIED by independent replay. I checked §§3–7 (the infinite isolation theorem) line by line and found it
correct. It needs only the small expository fixes listed below, plus one scope caveat that is required.
**Triage BARRIER-SCOPED is appropriate** (a no-go for "rescaling a supplied solution"). It warrants one FRONTIER §6 line,
merged with the ALLOY/VEER pair-output family. STATUS delta: none (agreed).

## 1. Replays (all in `mktemp -d` scratch, `ulimit -v 1e6`, one process, each run <25 s)

| check | result |
|---|---|
| author script `z136_odd.py` | runs in 0.3 s. Rows `S 535 (2,67p)`, `X 1647 (2,13p)`, `Y 55 (13,97)`; smooth slots 10368 → 14 → hit `(6,1,2)` only. |
| **independent** §2 row enumeration (own code: all S₀∪{p}-supported coprime a<b, every divisor R≡3 (4) of a+b, X/S budget tests at R<p; Y with a<p/2, b<p²) | same three rows exactly |
| **exhaustive pair search** on the three row budgets (every distribution of each prime power among num/den of r,s,M, test r²≡s²≡−M, r≡±s) | **zero pairs of any kind** at X/1647, Y/55, S/535. This is stronger than the hand sign argument and confirms it. |
| §2 hand residues | Y: subproducts {13,38}, −u² ∈ {51,41}; X: {13,760,824,1645,830,380}, −u² ∈ {1478,497,1235,1643,1193,536}. Divisor-ratio sets as stated. No overlap. All as in the note. |
| §2 one-new-prime examples, R=15, Z=46084=2²·41·281 | `r=s=1/2,M=281`: cost 1124 \| Z, r²≡−M≡4, w≡14≡−1 ✓. `r=1/2,s=562,M=1/41`: cost = Z, r≡−s ✓ |
| §6 finite part **without** the (7) size filter: every 3-smooth C≤2^180, every coprime 3-smooth (W,t) with Wt\|C, conditions d\|W+t, (m,25)\|W+6t, (m,23)\|W+11t | 71,665,756 tuples, only `(6,1,2)`. So the filter (7) is not even needed for the finite step. |
| §6 tail constant | Σ(2i+1)2^(−.1i)=431.0, Σ(2j+1)3^(−.1j)=175.2, total 0.0145 < .03 ✓ (the note's bounds <600, <200 are fine) |
| T not a pair output at p=248641 (Q=7207 prime, L=10811>9072 so ALLOY §6 hypothesis holds) | exhaustive pairs on X-II budget p·9Q at R=L and S-II budget 6p at R=23: zero pairs. X-I and S-II with W=V are out of range. Consistent with ALLOY §6. |
| family sanity (7 members p≡1 (840), 2p+1=69Q, Q prime, 1.3·10⁵–1.8·10⁶; all ES triples enumerated via (2) and checked by exact fractions) | T present each time. Every violation of (3) is an **II p-slot with 3-smooth C** (21 slots: C=3,8,12,24,48,144,192,…), i.e. exactly class (6). Every other triple with a single fresh prime is either such a (6)-violator or **I with U=2,t=1, Q\|V, A=ar** (row 3 of §7). No triple falls outside the case analysis. |

## 2. Line-by-line audit of the main deductions

**§1.** Checked the I1 parametrisation: `U=1,V=jk−1,L=j,t=k,A=(ij−1)/4` gives `4AUV=pL+1` from `p=(ij−1)k−i`, and
p≡1 (4) forces i≡j≡3. Not checked: that Z57's "I1 incl. boundary words" slice is exactly this set, so the 4·10⁶ prior
guard is relayed, not re-verified. It is not used in the theorem.

**§2.** Checked the bounds U<p/2 and V<p² on Y: k=4AUt−p, kL=4AU²+1, kV=pU+t, 0<k<p ⇔ 4AU(V−U)>2. Any Y output
w=U/V really is a Type I triple with L=R, and t is coprime to U and V. The parity argument is correct: for plus, cost at
q ≡ ν_q(w) (mod 2), so with squarefree slack nothing cancels. For minus, B(M) divides the slack. S is ruled out by ALLOY §1
(repeat needs a square). The table is confirmed by the replay.

**§3.** Checked T: 4/p = 1/(9Q)+1/(6p)+1/(18pQ) ⇔ 2p+1=69Q. U+V=2L, coprimality and L≡3 (8) all hold. Static label 23.
A(UVt)²=2²3³Q² is 4th-power-free, and V=3Q is odd, so ALLOY §6 excludes T as an output once L>9072. Isolation corollaries:
any shared whole denominator gives C∈{9Q,6,18Q} with F=1, contradicting (3). One new prime contradicts bullet 3. The
receiving denominator is a denominator of a non-T triple, so it carries a fresh prime. All correct.

**§4.** C≪X³ ✓. In convention (4), Q₀≪X^(1−δ), b=O(1/δ), and Rankin with O(log X/log log X) primes gives X^(o(1)) ✓.
Then X^(1−δ)·X^h = X^(1−ε/2) ✓.
- p-free: k=L divides U+V (II), and k divides 4AW²+1 for both arms in I. I re-derived the W=V identity. ✓
- I p-slot: 4C₀≡(69Q₀)^b mod p. The right side is odd, so nonzero. This needs no missing prime. ✓
- II p-slot: mW′=pt+W re-derived. The E-congruence and the sum over D and dyads are correct. *Minor:* (69,m) can be 3 or 23,
  which costs only a factor ≤69.

**§5.**
- Q²|C (I p-free): 4kC=p(p+k)+4At² ✓. k=O(1) ✓. q∤At via 2k−1 ✓. The final congruence mod Q already fails because
  1−2k+16At² is odd and O(1). The note's stated reason, "since k≥3", is beside the point; k≥3 is true (k≡3 mod 4) but
  is not what makes it impossible.
- II p-slot bound C≤2AV²/L ✓.
- b=1 identities, all re-derived: 2k=αq+1; k divides α^j±D (odd, nonzero). The II arm case k|αu−v reduces to t=2u, u=1.
  The polynomial at q=1/(4C₀) correctly handles degree ≤2 after multiplying by (4C₀)². Parity kills q∈A, and the sign
  kills q|t. In the case W=qW₀ the polynomial is t(4C₀q−1), so W′=1, t=2.
- (8A−1)V=69Q, Q|V, 8A−1∈{3,23}∩(7 mod 8) gives A=3, V=3Q, i.e. T. ✓

**§6.**
- Only II p-slots with 3-smooth C need the "1" term ✓.
- Local data: p≡1 (840), v₃=v₂₃=1, no other ℓ≤N in 2p+1 ✓.
- (7): d|W+t and d|4At²+1 (or with W and t swapped), so d³≤20C² ✓.
- g≤13225·3C^(2/3) ✓. (m/g)^(−.9)≤13225C^(−.3) ✓.
- The rescue triple satisfies 4AUV=pL+1, A integral, and L≡7 (8) ✓.
- Transfer: s=log D/log z>2, so the linear-sieve f(s)>0 ✓. The ∏(1−1/(ℓ−1)) cancellation is correct.
- Upper sieve for J<C≤X^.1, and the O(X^.9 log⁴X) tail ✓. I checked these at the level of structure and exponents,
  not every implied constant.

**§7.**
- r|A ✓. r>p^h ✓.
- Discards cost O(X^(1−γ+o(1))) ✓. x=rDw, 2k≡1 (D).
- II: the D>1 chain gives U=1, t=2, V=cD, c∈{1,3}, since 23 would be a second fresh prime ✓.
- I, U=2t: kV=69Q. D>1 is a power saving ✓.
- I, U≠2t: q|V gives q|U−2t ✓. For e=0 the three dividends are nonzero, as argued ✓. For e>0 there are ≤e classes
  mod q ✓.
- D=1, e>0: |kU−t|≪w³<r, so kU=t ✓. **Gap (minor):** the note then says "k|p" is impossible but omits why k=1 is
  excluded. With k=1, U=t=1 gives L=4A+1≢3 (4), equivalently 4A=p+1, which contradicts p≡1 (4).
- Sieve rows 1–4:
  - Rows 1–3: forms, slopes and determinants re-derived. They are 4w; −4a; 2 (k variable) or 2k² (V variable). All nonzero.
  - Row 4: (s,c) vs (2s,2c+1) gives det s ✓.
  - Sums Σ_w w^(−1+η), Σ1/a, Σ1/D=O(1/δ), Σ1/n over divisors of 69Q, Στ(U+V)/(UV) all converge ✓.
- **Superfluous:** in I, q|V, the sentence "once Q is known, p(U+V)=t(4AUV−1) is a nonzero polynomial in r" is
  unnecessary, because Q already fixes p. It is harmless.

I found no case missing from the §§4–7 partition. The family data in §1 above respects it.

## 3. Required fixes (by location)

1. **§0 Review / Label:** replace "Review: none" and "independent check pending" with a pointer to this review. Coverage:
   §2 rows and pairs replayed independently, and §6 finite part replayed directly through 2^180 without (7).
2. **§0 Scope (required caveat):** say that the infinite family is **existential with an astronomically large onset**. The
   modulus H ⊇ ∏_{ℓ≤N} ℓ^N with N>4·2^180, and no instance of the §3 theorem is exhibited. At accessible scales it is
   empirically invisible:
   - all 7 sampled family members (Q prime, p≤1.8·10⁶) violate bullet 2 through small 3-smooth II p-slots;
   - most have a one-fresh-prime triple of row-3 type;
   - the bullet-3 exceptional set saves only (log log X)^B/log X.

   Nothing is false, but a reader of "infinitely often" should not picture checkable primes.
3. **§5 first bullet:** give the true reason. 1−2k+16At² is odd and O(1), so it cannot be ≡0 mod Q. "since k≥3" is not
   the operative fact.
4. **§7, I with D=1, e>0:** add the exclusion of k=1 (L=4A+1≢3 mod 4). k=p is excluded since k≪w²<p.
5. **§4 II p-slot:** "(Dt,m)=1" should also note that (69,m)∈{1,3,23}. The count O(1+X/(DY)) survives with an absolute
   factor.
6. **§7 (I, q|V):** drop or relabel the polynomial-in-r sentence; Q already determines p.
7. **Notation (form):**
   - r is used for the root, the §6 rescue prime and the §7 fresh prime.
   - D is used for a denominator, for (Q,C), and for the coefficient in §5.
   - H is used for the CRT modulus and for the interval length in (8).
   - B is used for B(w), for the bound in (4) and for the exponent in (8).
   - Y is used for the face and for the dyadic scale.

   At least rename D in §5 and H in (8).
8. *Optional:*
   - §2 could state the stronger replayed fact: no pair of any kind exists on the three budgets.
   - §6 could note that the finite part holds without (7).
   - §3 could note that p≡1 (4) admits no repeated denominators, so "unordered triple" is unambiguous.

## 4. Labels, scope, falsifiers

- The label PROVED (computer-assisted, relative to ALLOY §§1–3,6, BV, linear/Selberg sieves, Mertens, Dirichlet, divisor
  bounds) is acceptable after fixes 1–2.
- §2 is CERTIFIED (Python, independent replay above).
- The scope is honest: the obstruction is on denominators and receiving budgets, not on money spent. The note correctly
  says there is no unrestricted falsifier and no implication ES ⇒ pair.
- F1–F4 screens are adequate (prime p, p≡1 (8), no odd-square or composite claims).
- No overclaim about ES.

## 5. Not checked

- ALLOY §§1–3,6 themselves (relied on; reviewed separately).
- Z57 §4.6 census and the I1-slice identification.
- CONDITIONAL_ES §8.
- Formal details of BV/linear-sieve uniformity in K and of the profinite-measure bookkeeping.
- Explicit implied constants in (8) and in the §6 upper sieve; the Rankin uniformity was checked only qualitatively.
- No priority search.

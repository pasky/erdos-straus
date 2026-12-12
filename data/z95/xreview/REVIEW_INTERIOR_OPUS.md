# Cross-lab hostile review (Opus) of z95 INTERIOR — commit ef13e84f2

Reviewed: `ef13e84f2:notes/z95/INTERIOR.md` and `ef13e84f2:scripts/z95_interior.py` (Astra-authored), parent
`cfe5c9790`. Dependencies read: `notes/z93/CRITICAL.md` §§7–11, `notes/z84/BUDGET_MULTI.md` §2 (Thm B) and §3 (Thm C),
FRONTIER §3 B2/B4, and `BRAINSTORM/z52_deep_thin_pointwise_astra.md` §2.3 for repository priority.
Reviewer: Claude (Opus), independent of the author's lab. No ES proof or disproof is claimed or implied, so there is no ALERT.

## Verdict summary

| item | verdict | label I support |
|---|---|---|
| §1 Type II rule (D≡−1 mod 4b) | correct; it is the **exact** classical Type II criterion at odd parameter h (see F1) | PROVED (classical; ET §2 Props 2.6–2.7, (2.18)–(2.19)) |
| §2 one-sided forcing lemma, threshold 2(1−1/m) | correct; all side choices and both signs checked | PROVED rel. EGZ |
| §2 3-power weights, a=1 case, abstract sharpness | correct | PROVED (elementary) |
| §4 two-sided 3-power theorem, 10/3−4/m and seven-letter cutoff | correct; every case of the case analysis was rechecked; 6-letter sharpness replayed | PROVED (elementary); sharpness CERTIFIED (abstract) |
| §4 "Remaining supply" identities | correct as identities; correctly says nothing is forced | PROVED (algebra) |
| §5 movable-anchor theorem, threshold 3(1−1/m) | correct; the minimality cases, the parity step and the weighted Davenport bound all hold | PROVED rel. EGZ |
| §5 m=3 equality-miss example | correct in the abstract model | CERTIFIED (abstract) |
| Example p=19,154,594,449 | all claims replayed independently and exactly | CERTIFIED (two engines: Astra's script plus this replay) |
| §0 Triage NULL, STATUS delta none | agree | — |

**There are no required mathematical fixes.** Below are some wording and scope fixes, all optional apart from F1, which I recommend.
The results are scoped sufficient criteria at one prescribed prime. They supply nothing, and the note says so. There is no
STATUS promotion. A WAVES line is warranted. No FRONTIER barrier entry is needed.

## 1. §1 — the Type II rule

The note leaves several conditions implicit. I checked each one.
* Q≡3 mod 4 requires N=p+4h≡1 mod 4, i.e. **p≡1 mod 4**. "Hard prime" implies this, but §1 never states it (F2 below).
* b|X uses b|h, which holds because ⌈v/2⌉≤v. Then X=Q(D+1)/4−h with 4b|D+1 gives b|X, hence h|b²|X².
* X≡−h mod Q, so Y is integral. gcd(Q,h)|gcd(p,h)=1 and h|X(X+h), so Z=pX(X+h)/(hQ) is integral.
* 1/Y+1/Z=Q(X+h)/(pX(X+h))=Q/(pX), and 1/X+Q/(pX)=4X/(pX)=4/p. ✓
* D=N (Q=1) is excluded automatically, because N≡1 mod 4 would force D≡1.

**F1 (recommended wording fix; does not change the results).** The rule is also *necessary*. Take any Type II solution
4/p=1/X+1/(pY′)+1/(pZ′) with p∤X. Put Q=4X−p and u=QY′−X>0. Then (QY′−X)(QZ′−X)=X², so u|X² and Q|X+u. It follows that
Q|p+4u, D=(p+4u)/Q satisfies D+1=4(X+u)/Q, and b(u)|X gives 4b(u)|D+1 (p∤u since u|X²). So for odd h, "a divisor of p+4h
≡−1 mod 4b" is *exactly* "a Type II solution with parameter h". This is the classical parametrisation, and the note
correctly disclaims novelty.

> **Correction (R1a, attribution and scope).** The R0 text of this report cited "Elsholtz–Tao Prop 1.6" and "ET Prop 1.6-type".
> That was wrong: ET Prop 1.6 is the odd-square vanishing f_I(n)=f_II(n)=0 (B5/T1). The correct source is ET §2
> (`sources/lit2026/audit-elsholtz-tao-1107.1010.txt`, lines 661–741):
> * the variety Σ_n^II, with (2.13) 4abd=n+e, (2.14) ce=a+b, (2.18) 4acd=f+1 and (2.19) ef=n+4a²d;
> * Prop 2.6 (every Type II solution of a natural number n is π_n^II(a,b,c,d,e,f)=(abd, acdn, bcdn) for natural numbers
>   with abd coprime to n);
> * Prop 2.7's fourth equivalent form, n=(4acd−1)e−4a²d with (n+e)/4 coprime to n, which ET attribute to Rosati [58].
>
> **Dictionary (rechecked).** Set h=a²d, D=f, Q=e. Then X=abd=(n+e)/4 and Y′=acd. Moreover
> u=QY′−X=acde−abd=ad(ce−b)=a²d by (2.14), so my u is exactly ET's a²d. Conversely, given §1 data, write h=a²d with
> a=∏ℓ^⌊v_ℓ/2⌋ and d equal to the squarefree part of h. Then ad=b(h), and c=(D+1)/(4b) is a natural number, so
> (2.18)–(2.19) hold.
>
> **Exact scope of necessity.** Let p be prime, p≡1 mod 4, and let h≥1 with p∤h; the §1 proof never uses that h is odd.
> For such h, D↦(X, pY′, pZ′) is a bijection between:
> * divisors D of p+4h with D≡−1 mod 4b(h), and
> * Type II solutions (ordered, y attached to u) whose parameter u=QY′−X=a²d equals h.
>
> The inverse is u=h, D=(p+4h)/Q. Swapping y and z replaces u by X²/u.
>
> **Consequences.**
> * **Every** Type II solution of 4/p arises from §1 at *some* h=a²d. That h can be even, and INTERIOR states §1 only for
>   odd h. The claim "exactly the Type II criterion" therefore applies only at a fixed odd h, as written above. It is not a
>   claim that odd h exhaust Type II.
> * Odd h suffice when the solution has odd a²d (equivalently, a and d both odd). The opposite ordering is also covered if
>   X²/u is odd.
> * This changes no verdict. It only fixes the citation and makes the scope explicit.

Consequence for §4 "Actual distinction": the miss of z93 §9's first test (−1 mod 4h=108) against the success at
−1 mod 4b=36 is mostly a statement that z93 §9's first test is a strict sub-test of full Type II at the *same* h=27. The
weight theorem adds a pointwise *certificate* that the full test succeeds; it does not add a new solution family. The note
should say this in one sentence, so that a reader of WAVES does not take the example as evidence of a new word beyond
Type II.

## 2. §2 — one-sided forcing (checked line by line)

* **Hypotheses.** The z93 unmatched branch has p+4h=FV and F=2dh−1≡−1 mod h, hence ≡−1 mod b because b|h. F≡1 mod 4 in
  that branch (z93 §7). The case F=N when b|p+1 is also correct: N≡p≡−1 mod b and N≡1 mod 4.
* **Letters.** All letters are coprime to b, since gcd(N,h)=1 and b has the same primes as h.
* **EGZ step.** A_i/A_{i−1} is cyclic of odd prime order r_i, so any 2r_i−1 letters at layer i contain r_i whose product
  lies in A_{i−1}. A product of r_i letters, each 3 mod 4, is 3 mod 4. The new weight is ≥1/|A_{i−1}|=r_i/|A_i|. Processing
  goes top-down, and letters only ever move down.
* **Terminal bound.** Σ(2r_i−2)/|A_i| telescopes to 2(1−1/m). The weight never decreases, so an initial weight
  >2(1−1/m) forces a letter at the identity.
* **Payment, all four cases.**
  * T≡−1 mod b on either side: T≡−1 mod 4b by CRT, since b is odd.
  * T≡+1 mod b on F: F/T≡−1 mod b and ≡3 mod 4.
  * T≡+1 mod b on V: FT≡−1 mod b and ≡3 mod 4, and FT|N.
* **"Combined > 4(1−1/m)" corollary.** This is pigeonhole over the two sides. ✓
* **3-power weights.** For b=3^a, (ℤ/b)^×≅C₂×C_{3^{a−1}}. The image of ℓ in A has the order of ℓ² mod 3^a, which is
  3^{max(0,a−v₃(ℓ²−1))}. Lifting-the-exponent at 3 holds because ℓ²≡1 mod 3. 3∤N because 3|h. a=1 gives the trivial group,
  so any 3 mod 4 letter pays, consistent with z93 §9's h=3 paragraph. ✓
* **Sharpness.** Take (m−1)g and (m−1)g⁻¹. An odd x+y with x≡y mod m and 0≤x,y≤m−1 forces x=y, so x+y is even. ✓

## 3. §4 — two-sided 3-power theorem

* **Discard sum.** Σ_{i=2}^{a−1}8/3^i=4/3−4/m. ✓ With five nonzero letters of C₃, three are equal, which leaves ≤4 per
  side per layer.
* **Model.** The order-6 subgroup is isomorphic to (ℤ/9)^×, and the note's caveat "not by reduction" is right: for a≥3 that
  subgroup reduces mod 9 to ±1.
* **(ε,c) model.**
  * Direct test: Σc=0 ⇒ avoidance requires Σε=0.
  * Anchor test: F·∏V/∏F has sign 1+Σε, so Σ_F c=Σ_V c ⇒ avoidance requires Σε=1.
  * Both are odd-cardinality divisors of N that are 3 mod 4. ✓
* **Case analysis.** Three equal c on one side violate one of the two tests, so the sides are 4+3, split (2,2) and (2,1).
  The rest follows:
  1. The duplicated pair plus an S₄ letter of the same c: direct test, ε_x=ε₁+ε₂.
  2. Opposite c: 2γ≡−γ, so the anchor test applies and ε_x=1+ε₁+ε₂.
  3. Hence each c-pair on S₄ has equal ε, so each pair's ε-sum is 0.
  4. An S₄ pair with a same-c S₃ letter: direct test, so that letter has ε=0.
  5. An S₄ pair with an opposite-c S₃ letter: anchor test needs Σε=1 but gets 0, which is a contradiction.

  All steps are valid. ✓
* **Comparison.** 10/3−4/m ≥ 3−3/m iff m≥3, with equality at m=3. So §5 supersedes §4 except at m=3, as the note says.

## 4. §5 — minimal (movable) anchor

* **Anchors.** An anchor is a divisor of F that is ≡1 mod 4 and ≡−1 mod b and is built from a subset of the designated
  letters together with all or none of the undesignated part. F₀ has the fewest letters among these.
* **Proper zero sums in A.**
  * Odd sublist, T≡−1: pays.
  * Odd sublist, T≡+1: F₀/T pays.
  * Even sublist, T≡+1: F₀/T is a smaller anchor.
  * Even sublist, T≡−1: T itself is a smaller anchor (no undesignated part, which is allowed).
  * Full list, odd length: T or F₀/T=U is ≡3 mod 4 and ≡−1 mod b, so it pays.

  Every case is valid. (Stronger: a full even zero list must have T≡−1, otherwise U is a 0-letter anchor. This is not
  needed.)
* **Weighted Davenport.** Compressing ≤r_i letters at layer i does not decrease weight (k/|A_i|≤1/|A_{i−1}|). Zero sums of
  compressed letters lift to zero sums of the original letters, preserving properness. The bound is 1−1/m, or exactly 1 for
  a minimal whole-list zero. The parity step is right: m·W is a sum of an even number of odd integers, so W≠1, hence
  m·W≤m−1.
* **V₀ bound.** V₀ consists of the original V letters plus the F letters dropped from the anchor. These are disjoint, 3 mod 4
  factors of N/F₀, and §2 with anchor F₀ bounds them by 2(1−1/m). The total is ≤3(1−1/m). ✓
* **"Only a divisor ≡−1 mod b" variant.** If that divisor is ≡3 mod 4 it pays at once. Otherwise the theorem applies with
  prime occurrences as letters. This is correct. It makes the criterion depend only on N and the existence of some divisor
  ≡−1 mod b.
* **m=1.** The criterion degenerates correctly.
* **m=3 equality miss.** The anchor (2·4) and V letters (2,4,4,7) were checked (§6 below).

**Optional prior-work pointers.** None of these changes a result.
* The §5 bound for a zero-sum-free list is the classical *cross number* bound (Geroldinger; Krause–Zahlten; Chapman). For a
  cyclic A_s, the chain weight equals 1/ord, which is the cross number. For non-cyclic A_s the chain weight is ≤1/ord, so
  the chain bound is weaker but self-contained.
* z84 `BUDGET_MULTI` Thm B item 3 and z83 §2 treat the **free-sign** alphabet, where cyclic odd m has threshold m letters.
  INTERIOR's two operations fix each letter's orientation by its side. The models differ, the results do not overlap, and
  the note's "rather than assuming independent inverse copies" is accurate.
* `z52_deep_thin_pointwise_astra.md` §2.3 is a different reserved-occurrence criterion. I found no prior statement of the
  §2/§5 thresholds in the repository (`git grep` for EGZ, cross number, Davenport, h|b²).

**Barriers.** These are sufficient criteria at fixed (p,h) with no counting, so B2, B3 and B6 are not engaged. Any
future *supply* claim would sit inside B4. z84 Thm C rules out universal polylog mark-count lifts at forced windows on a
positive density. INTERIOR's alphabet (3 mod 4 occurrences of p+4h) and its moving modulus 4b are not literally Thm C's,
so I see no conflict now. But the §5 "next direct target" (varying h) must be screened against B4/Thm C before any supply
statement is made. Suggest one clause in §3.

## 5. Screens (§3)

* **F1.** (−h/D)=−(s/D) with s the squarefree part of h. s|b, so D≡−1 mod s, and reciprocity with D≡3 mod 4 gives
  (s/D)=1. ✓
* **F2–F4.** The note's scoping is adequate.
* **F2 (optional).** Add the explicit hypothesis p≡1 mod 4 to §1.

## 6. Independent replays (all exact integer or Fraction arithmetic; total under 90 s)

1. **Astra's script.** `scripts/z95_interior.py` at ef13e84f2 runs in 0.14 s and reproduces the note's output: 1716/3432
   lists; 8 six-letter misses; 0 seven-letter misses; the four D≡−1 mod 36 and their triples.
2. **Own engine (`opus_replay.py`, embedded below).**
   * Primality and arithmetic: p is prime by Miller–Rabin (12 bases) **and** by full trial division to 138,500>√p. p≡529
     mod 840 (a Mordell-hard class) and p≡1 mod 8.
   * Factorisations, computed from scratch by trial division and not from Astra's lists: F=7²·23·31, V=7²·67·167,
     M=5·11·373·17291. p+108=FV, 647p+2=FM, M=dV−2, (F+1)/d=54=2h.
   * χ(F)=−1 by Euler's criterion and h≡3 mod 4, so the example really lies in z93's unmatched k=2 branch (§§7–8
     hypotheses).
   * Divisor scans: all 80 divisors of N and all 192 of pd+2. None is ≡−1 mod 108 and none ≡−1 mod 5176, so both z93 §9
     tests miss with all divisors. Exactly {47771, 55223, 346859, 400967} are ≡−1 mod 36.
   * Payments: each D gives an exact Fraction check of 4/p. The note's triple for D=47771 matches exactly:
     (4788748854, 228763321504407, 40573707173757873229614).
   * No odd sub-product of the F occurrences [7,7,23,31] or of the V occurrences [7,7,67,167] is ≡±1 mod 9.
   * The §3 control at 6180049: V=363533 is prime and ≡1 mod 4, M=1090597 is prime.
3. **Exhaustive b=9 model with atomic undesignated units.** U_F is forced by F≡−1 mod 9 and F≡1 mod 4. U_V ranges over
   all 6 units.
   * n=7: 20592 configurations, **0 misses**. This confirms the §4/§5 seven-letter statement even when extra residues are
     available.
   * n=6: 8 misses, all with U_V≡1, including the note's ((2,4),(2,4,4,7)). This confirms the sharpness claims and their
     caveat "ignores other factors".
4. **Random stress of §2 (F-only and V-only) and §5 (two-sided) just above threshold.**
   * Setup: b∈{9, 27, 81} (cyclic odd parts) and b∈{63, 91, 117} (odd part C₃×C₃, explicit prime-step chain), 1500 trials
     each, U units atomic. **0 misses** in all 18 runs.
   * Power caveat: below-threshold sampling finds misses only at b=9. A hill-climb for missing configurations reached
     W=16/9 at m=9 and 44/27 at m=27, far below the thresholds. So for m≥9 these runs are sanity checks only. My
     correctness verdict rests on the hand proof (§§2–4 above), not on these runs.
5. **Bonus, not claimed in the note.** At p=19,154,594,449, the z93 §10 released rows also miss for j=0,1,2 on both the F
   row and the M row: no z|R·L_j with z≡−1 mod D and χ(z)=−1. So among the z93 §§9–10 tests examined, Type II at the
   reduced modulus 4b is the one that pays here. This strengthens the "distinction" only within z93's own test menu. Per F1
   it is not a new solution type.

Replay: the full scratch script ran as `(ulimit -v 2000000; timeout 85 uv run --offline --no-project python opus_replay.py 1500)`
in 5.2 s, and its headline output is quoted above. The condensed excerpt below contains the complete example check (all
asserts) and runs in under 1 s. The abstract drivers are described in comments.

<details><summary>opus_replay.py, condensed (the example part runs standalone: append `example()`; verified)</summary>

```python
import random, sys
from fractions import Fraction
from math import gcd

def mr(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d, s = n-1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def factor(n):
    f, q = {}, 2
    while q*q <= n:
        while n % q == 0: f[q] = f.get(q,0)+1; n//=q
        q += 1 if q == 2 else 2
    if n > 1: f[n] = f.get(n,0)+1
    return f

def divisors(f):
    ds = [1]
    for q,e in f.items(): ds = [d*q**k for d in ds for k in range(e+1)]
    return ds

def typeII(p, h, D):
    N = p+4*h; assert N % D == 0
    Q = N//D; assert (p+Q) % 4 == 0
    X = (p+Q)//4
    assert (X*X) % h == 0 and (X+h) % Q == 0
    Y = p*(X+h)//Q; assert (p*(X*X+h*X)) % (h*Q) == 0
    Z = p*(X*X+h*X)//(h*Q)
    assert Fraction(4,p) == Fraction(1,X)+Fraction(1,Y)+Fraction(1,Z)
    return X, Y, Z

def example():
    p, h, d = 19154594449, 27, 647
    assert mr(p) and all(p % q for q in range(2, 138500))
    N = p+4*h; P2 = p*d+2; F = 2*d*h-1
    assert N % F == 0 and P2 % F == 0
    V, M = N//F, P2//F
    fN, fP2 = factor(N), factor(P2)
    assert M == d*V-2 and (F+1)//d == 2*h and pow(F,(p-1)//2,p) == p-1
    dN, dP2 = divisors(fN), divisors(fP2)
    assert not [x for x in dN if (x+1) % 108 == 0]
    assert not [x for x in dP2 if (x+1) % (8*d) == 0]
    b = next(b for b in range(1, h+1) if (b*b) % h == 0)        # 9
    good = sorted(x for x in dN if (x+1) % (4*b) == 0)
    assert good == [47771, 55223, 346859, 400967]
    for D in good: typeII(p, h, D)
    assert typeII(p, h, 47771) == (4788748854, 228763321504407, 40573707173757873229614)

def pays(b, atoms):           # atoms: (residue mod b, class mod 4); any subproduct == -1 mod 4b?
    reach = {(1, 1)}
    for r, c in atoms: reach |= {(a*r % b, k*c % 4) for a, k in reach}
    return (b-1, 3) in reach

def order_mod_pm(x, b):
    k, y = 1, x % b
    while y not in (1, b-1): y = y*x % b; k += 1
    return k

# Abstract tests: letters drawn from the preimage of the odd part of (Z/b)^x/{+-1}, weight 1/|A_i| for a
# prime-step chain (cyclic: 1/ord; C3xC3: chain 1<<g1><whole). Letters are 3 mod 4. Atomic undesignated units:
# U_F := -1/prod(F letters) mod b with class making F==1 mod 4; U_V random unit with class making V==1 mod 4.
# Add letters at random sides until W > thr (thr = 3(1-1/m) two-sided, 2(1-1/m) one-sided); test pays().
# Exhaustive b=9: all splits of n in {6,7} letters from classes {2,4,5,7}, U_V over all 6 units.
```
(The random/hill-climb drivers are summarised in the comments; their outputs are quoted in §6. The z93 §10 bonus check
uses D=(d+(2j+1)R)/2, L_j=(R′+(2j+1)p)/2 with Dp+1=R·L_j, (R,R′)∈{(F,M),(M,F)}, and scans divisors z of R·L_j.)
</details>

## 7. Labels, limits, scope

* The §0 label "PROVED (rel. EGZ); finite example EVIDENCE" is correct. After this replay the example can become
  **CERTIFIED (two engines)**.
* Triage NULL and STATUS delta none: agree. The note forces no supply, and its own §3 counterexample (p=6180049, zero
  weight) shows that the criterion cannot be a pointwise forcing statement for every charge-two witness.
* No overclaim found. Every theorem is stated as a sufficient condition at one prescribed prime.
* Recommended edits:
  1. (F1) One sentence saying that §1 is the full Type II criterion at odd h, so the 19,154,594,449 example distinguishes
     z93 §9's 4h-test from full Type II rather than exhibiting a new word.
  2. (F2) State p≡1 mod 4 in §1.
  3. (optional) Add the cross-number pointer and a B4/z84 Thm C clause before any supply attempt.

## 8. Not checked

* Lean: not attempted.
* Literature beyond the repository: only classical results I recognised (ET §2 Props 2.6–2.7, cross number; R1a: corrected from a wrong "Prop 1.6" citation); no external search.
* The trap notes listed in §3 (`Z52D_PELLCYCLE`, `LOWER_TAIL_ASTRA`, z86 `WILD` §4, z87 `SIBLINGS`, z89 `PROOF`) were not
  reopened. I relied on z93 §§7–11 and FRONTIER B2/B4 only.
* Whether K=1 (charge one) already holds at p=19,154,594,449 through other z93 routes: not checked. The note makes no
  claim either way.
* Sharpness of §5 for m≥9: not established, and not claimed.
* The random tests at m≥9 have low power (§6 item 4).

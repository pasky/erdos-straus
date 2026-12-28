# Hostile cross-lab review: z122 WILD (Opus)

Reviewer: Claude Opus (independent of the Astra author). Commits reviewed:
* **R1 `6b2b199bf`**: `notes/z122/WILD.md` §§0–8 and `scripts/z122_wild.py`, i.e. the whole lane diff `b417d43b5..6b2b199bf`.
* **R2 `669e02642`** (supersedes R1): diff `6b2b199bf..669e02642`, touching only `notes/z122/WILD.md`. It adds the §0 "Result (R2)" line, edits the §8 screen table and adds the new §9.

**The final verdict below is on `669e02642`.**

Comparison sources read: WILD2 `96ca4c1c9` §§0,1,5; WILD2 `f8413fbea` §§0,1,5,6; ORDER `665ea4f18` §6. Of the cited prior notes I checked only that the files and sections exist.

## Verdict: **ACCEPT-WITH-FIXES**

* **No ES proof or disproof is claimed. None is CLAIMED, and I found none.**
* **No major flaw.** Every main deduction checks line by line, and every independent replay agrees.
* The fixes are about scope and wording. The important one is **F1**: the §9 "positive joint descent" pays only primes that the classical identity already solves, so it is a no-go result and not an exit.
* Triage: **METHOD-CX**. STATUS delta: none (agreed).

## 1. Coverage

| section | how checked | result |
|---|---|---|
| §1 graph, identity (1), converse, two-term criterion (2) | by hand, line by line | correct |
| §2 strong connectivity (coset/gap argument), marked edge, return cost H, Lemma H≤3 | by hand; replays R1 and R2 | correct |
| §3 theorem statement; §3.1 nonsquare count, the identities (4), classification of all factorizations | by hand; R4 brute-forces the combinatorial core | correct; F3, F8 |
| §4 Dirichlet choices, coprimalities, (6) vertex list and triples; §4.1 admissibility of (7), signs, existence, simplicity, chords; §4.2 plant | by hand | correct; F4 |
| §5 fixed slots (l≤k, Y_k via (4), level D inequality, 5D) | by hand | correct |
| §6 moving slots (first two slots; (8); Y_l Vieta/Pell count) | by hand | correct; F9 |
| §7 sign in place of square budget; cost-3 lift; 409 / 1201 / 104161 examples | by hand; R3 and R5 | correct; F5 |
| §8 screens and finite controls (R1 version and R2 edits) | read; author script rerun | OK; F7 |
| §9 (R2) joint opposite-Farey descent | by hand, all branches; R6 brute force | proof correct; **scope F1**, F2 |

**Not checked:**
* §§3–6 cannot be instantiated numerically, because the primes are astronomically large under the hypothesis. They were verified by reading only.
* The same applies to the quantitative character-sum count ≫k^{m−2} and to the ideal/unit counting in §6.
* I did not check that the cited z80/z84/z106/z111/z112/z120/z121 content matches what WILD attributes to it.
* No Lean.

## 2. Line-by-line notes on the main deductions

**§1.**
* A_{i+1}x_{i+1}=A_i(p+x_i) gives (1) by induction, and p∤x_1 gives N=kp+1 and kx_1=S_{d+1}.
* The converse holds: a_1S^{(2)}=S^{(1)}+kp, and the labels are units modulo k because they divide kp+1.
* For criterion (2), sufficiency comes from the explicit pair. Necessity comes from reducing x/y, and it needs (Z,l)=1. That condition holds at every place where the note uses it: (X_l,l)=(p,l)=1, (C_l,l)=1 and (Y_l,l)=1.

**§2.**
* q<√p is the standard argument. Since p≡1 (mod 8), 2 is a residue, so q is odd.
* Odd z ↦ oddpart(p+z) is "the next odd element of z·2^{−i}", hence a single cycle on the odd part of each ⟨2⟩-orbit.
* An even reached vertex z has its odd part reached from the same predecessor, so the reached set C really is a union of orbits.
* The gap argument for t<2p/m checks out, including the −D branch via p mod E.
* Hence m∈H for every m<p, so H=F_p^× and C=F_p^×.
* H≤3 forces length 2 (H=1) or labels (a,2,c) (H=3).
* Reciprocity chain at H=3: χ(a)=(p/a_o)=(−x/a_o)=(−k/a_o)=(a_o/k)=(a/k)=−(3/k). This gives k≡7 (8) and k≡2 (3), so 3|2ac.
* Both branches pay at Y_k, as stated: 3|c gives 6|c, and 3∤c gives 12|a.

**§3.1 (the key uniqueness).**
* Every prefix excludes T, so k|S_{d+1} reduces to P(r)≡0 for a multiaffine P with nested monomials.
* P vanishes on F=0 and is multiaffine, so P=λF. λ≠0 because γ_0≥B and γ_0<k.
* Hence the supports coincide, and γ_j=4^jγ_0 holds as an integer equality once k>B³.
* h in a proper prefix is excluded in both sub-cases. Where h enters at the last monomial, α_{m−1}=Bα_0/4−1 is odd, which forces 2-part 1 throughout and contradicts γ_1=4γ_0.
* Without h, t=α_0∈{1,3,5,7} and the binary digits give exactly (5) and the three refinements.
* **Replay R4 confirms the classification for m=4, 6 and 8.** Exactly the four chains survive among 2.3·10⁴, 6.3·10⁵ and 1.5·10⁷ DFS nodes respectively.
* (4) is exactly the Y_k divisor-pair condition after T≡(∏R)^{−1} (exponents in [−2,2]), and the claim that it is not an identity is right.

**§4.**
* D≡3 (4); kD≡S_{j+1} (mod R_j); (A_i,S_i)=1.
* Each relevant prime forbids at most one class of R_{m−1}, because (S,4A_{m−1})=1.
* The triples (t,u,v) are exactly the vertices of the refined blocks: (2,2r), (4,r) and (2,2,r) start at t·x_i.
* (s,b)=1 and (D,s)=1, using s≡(u−t)A (mod D) at i=m.
* Admissibility of (7):
  * At small primes, high powers make every form ≡1, or a unit.
  * At the R_i, p≡−1/k, and the size conditions keep S_{i+1}≠1 (except i=1), k² and 5S_{i+1}≠1, k².
  * At w, x>5D.
  * At the remaining primes there are fewer forms than residues, and the roots are distinct.
* Signs: χ(R_i)=(−k/R_i)=(R_i/k)=−1, and χ(T)=−1 because m−1 is odd.
* Below kp+1, every prime of jp+1 is positive.
* Simplicity (a bounded subcycle product ≢1 mod p), the vertex bound M<p and chordlessness (proportional affine forms ⇒ S_{i+1}=S_j) are fine.
* **§4.2 plant:**
  * y≡1 (4) and 3∤y follow from p+x≡12 (mod 144).
  * χ(12w)=(w/x)=(−1/x)=−1.
  * x | 3p+y but x∤p+y, because 12w(p+y)≡(2/3)p (mod x).
  * 3∤c, because 2(p+z)≡y (mod 3).

**§5.**
* For l≤k, X_l, pC_l and Y_l (l≠k) are C_l times primes ≡1 (mod l), and C_l+1<l, so these slots fail.
* At Y_k, (4) does the work.
* Level D: the identity (4nvz−R)D=R+4v²z is right, and R+4R²<D follows from D>100R_1⁴.
* 5D is eligible (≡3 mod 4); 3D and 7D are not.

**§6.**
* First two slots: the residue tables for X_l and C_l are correct. Non-proportional lines divide Z² only for bounded p. The proportional case forces D|Z, then D|b+s, then v+u=t at i=m (exactly rows (1,0,1), (3,1,2), (5,1,4), (7,3,4)), and finally k(b+d)≡v(k+1)A (mod s), which is impossible.
* (8) is fine in all three sub-cases.
* Y_l:
  * f=4gan−p and (nsf−ba)l=ns+a(sf−d) are checked.
  * The left coefficient cannot vanish, by (8).
  * The equation sg(nl−2a)²=Δl²+dl−s and its Pell form are checked.
  * There are P^{o(1)} ideals of each norm and O(log P) units per window (golden-ratio lower bound), so the exceptional set is P^{1/2+o(1)}. This is negligible against the quantitative prime-tuples count; **qualitative Dickson would not suffice, and the note correctly assumes the quantitative form.**

**§7.**
* (9) gives kx−1=au and p+x=av, so 4|a.
* χ(a)=χ(AD) needs χ(u)=1, which holds for u|6 at p≡1 (24).
* (a/x)=−(u/x), using v_2(a)=2 when x≡3 (8).
* This forces 4u|a for u=1, 2, 3, and for u=6 outside x≡19 (24). The pX_x slot then pays.
* The cost-3 lift satisfies Dk=Ap+B because xyk=3p+3x+y follows from the §2 equations.
* The 409 and 104161 examples are correct, and 104161 sits exactly in the u=6, x≡19 (24) exception.

**§9 (R2).**
* The two determinants are ≡−(F+G)−1 (mod 4), so they share the same sign ε.
* With X=dr, X′=ds, Y=es, Y′=er:
  * L=(εa+W)/E≡1 (4).
  * s(εd+e)=(L−ε)F: I checked this identity directly via LF=εK−G+W.
* ε=1:
  * 4·lcm(F,G) divides d+e.
  * Equation (11) holds.
  * Vieta descent works for P,Q>1: f(d)=d²(P+Q−4tPQ)−1<0.
  * P=1 is impossible: a=dM, b=eM, M | W−E≡4tsE (mod M), and (M,sE)=1 with M>4t. **This is the only place the common p is used.**
* ε=−1: e−d=2tPg, and the two-step descent works for Q>1.
* So Q=1, which gives E=K, W=H and a,b | p²−1.
* The payment (Cz, pCz, pC) is right.
* **Replay R6:** I took all layout pairs with 4|a, b≤640 (5.49·10⁷ pairs). Hypothesis (10) holds for only 24 of them, and every one of those 24 is coincident (E=K, W=H). The check covered pairs with or without CRT compatibility of a common p.

## 3. Required fixes (by location)

**F1 (R2 §0 "Result (R2)" line, §9 final paragraph): scope of the "payment". This one matters.**
* Under (10), a and b divide p²−1 for either sign.
* A negative label then needs a prime l≡3 (mod 4) with l | p+1.
* The payment is the **classical identity for p≡−1 (mod l), l≡3 (mod 4)**, which ES-solves every such p already.
* So (10) with a negative label **never occurs at a prime outside this classically solved class**. At every hard prime (p+1 free of such primes), every configuration satisfying (10) is positive and nothing is paid.
* §9 is therefore a valid **no-go for the joint opposite-Farey test**. It is not a positive exit and must not be labelled one.
* State this in the §0 R2 line: "PROVED; the negative case occurs only at primes solved by the classical p≡−1 (mod 4C−1) identity, so this is a METHOD-CX for ORDER §6 × WILD2 §6."
* Move "the second opposite test turns out to be too strong" into §0.
* The phrase "positive joint descent" should not appear in master files.

**F2 (§9 setup):**
* "2 is positive" needs p≡1 (mod 8).
* §9 does not restate the §1 standing hypothesis p≡1 (mod 24).
* Add it, or note that p≡5 (mod 8) is classically soluble anyway.

**F3 (§0 Result sentence 1 and §3 theorem):**
* Put "conditional on quantitative prime tuples (§§3–6)" inline in the Result sentence. The trap clauses currently read as unconditional there, and the Label line alone disambiguates them.
* In the theorem statement, say that k runs through the thin family k=4^m h−1 with h prime. "Arbitrarily large prime k" means "some arbitrarily large".

**F4 (§3 third bullet and §4.2):**
* "A different marked edge has minimum return cost 3" is the minimum over the returns of *that* edge.
* The global minimum of H over all marked edges at these p is not determined. A cost-1 marked 2-cycle at a higher product is not excluded (it would also pay).
* Say this.

**F5 (§7, priority and duplication):**
* The "sign in place of square budget" mechanism is the same character transfer as ORDER `665ea4f18` §6 bullet 2 ("at negative χ(u) a label with F≤3 pays Type I").
* It is also the same as WILD2 `f8413fbea` §6 ("unpaid part cannot be 2 or 3"), which explicitly subsumes WILD §2's H≤3 exits "even without a path".
* Cross-reference both, and count all three as one mechanism, not as independent exits.

**F6 (form, whole note): notation collisions.**
* B is 4^m in §3 and a path start in §7.
* A and D are cycle quantities in §4 and path quantities in §7.
* u and v carry four different meanings: (2), (4), (6) and (9).
* t is used in §3.1, in (6) and in §7.
* H is a return cost in §2 and an inverse residue in §9.
* Rename in §7 and §9, or add a one-line warning. The note is correct but very hard to audit at this density.

**F7 (§8 finite controls):**
* The author script only replays the three worked examples.
* Add (optionally) brute-force controls of the §2 Lemma, the §7 lemma and §9. R1–R6 below are small enough (<1 GB, under 3 min) to adopt.
* The §8 line "No numerical input to §§1–6" is accurate.

**F8 (§3.1, clarity):**
* Add one sentence that h≡B^{−1} (mod k), so after multiplying by B every pattern polynomial and every relation (4) has integer coefficients bounded in terms of m alone.
* This is what makes the excluded-root counts O_m(k^{m−3}) uniform in k. It is implicit but load-bearing.

**F9 (§6, "Thus l≪a²"):**
* Add the missing line: f≥1 gives n≤nf≪a, so ns≪a and the ns term is absorbed.
* Without it, small a looks unhandled.

## 4. Stress points tried, and none broke

* Alternative orders and regroupings of the factors at kp+1, including odd labels and h in a prefix: handled by §3.1 (R4).
* Shared factor t when u=0: the note's weaker modulus-x_i argument is valid.
* Admissibility at 2, at h and at the R_i: handled by the lift choices modulo R_1².
* Proportional lines in the first two moving slots: handled by the D | b+s and s | b+d contradictions.
* Small a in the Y_l count: handled via f≥1 (F9).
* §9's P=1 branch without a common p: R6 found no counterexample, even unlinked.

## 5. Independent replays (all exact integer arithmetic, `ulimit -v`≤3 GB, one process, each ≤2 min)

* **R0.** The author script `scripts/z122_wild.py` passes.
* **R1.** Every vertex is reachable from 1, for all 160 primes p≡1 (mod 24) with 256<p<12000.
* **R2.** §2 Lemma, same primes. All 380 H=1 and 151 H=3 marked returns satisfy k<p, k≡7 (8), k≡2 (3), and the stated Y_k pair pays in the stated branch.
* **R3.** §7, all open paths of length 1–2 at the 115 primes p≡1 (mod 24) below 8000, plus length 3 below 1500:
  * all 4,987 signed (9)-roots with u≤3 pay at pX_x, with 4u² | kx−1;
  * all 25 roots with u=6 and x≢19 (24) pay;
  * at u=6 with x≡19 (24), 13 of 21 fail, consistent with the stated exception.
* **R4.** §3.1 classification, replayed by DFS for m=4, 6, 8, given the support and integer equality: exactly the four chains of (5) and its refinements.
* **R5.** The examples at 409 (Egyptian triple, paths), 104161 (all three slots shut at 379, 331, 2279) and 1201 (no marked H≤3 return among 242 marked edges) hold, checked with my own code.
* **R6.** §9: (10) has 24 hits among 5.49·10⁷ layout pairs with a,b≤640, all coincident.

<details><summary>Replay code (stored in /tmp during review; reproduced here)</summary>

```python
# rlib.py
from math import gcd, isqrt
def isprime(n): return n>1 and all(n%q for q in range(2,isqrt(n)+1))
def divs(n):
    s=[]
    for i in range(1,isqrt(n)+1):
        if n%i==0: s+= [i] if i*i==n else [i,n//i]
    return s
def chi(a,p): return 1 if pow(a%p,(p-1)//2,p)==1 else -1
def pays(Z,l):            # criterion (2), gcd(Z,l)=1
    assert gcd(Z,l)==1
    return any((u+v)%l==0 for u in divs(Z) for v in divs(Z//u))
# R1/R2: for p≡1 (24): DFS from 1 over z->divisors(p+z)<p; for x≡3(4), y|(p+x)/4, y≡1(4),
#   chi((p+x)/y)=-1: if x|p+y check H=1 pair (b,1) at Y_k; if x|p+(p+y)/2 check k≡7(8),k≡2(3)
#   and the 3|c / 12|a branch divisibilities and k|1+3a or k|3+2c.
# R3: backward paths from k via preds(v)={(a v-p,a)}; state (B,A,D): A<-1+aA, D<-aD; for x|D,
#   x≡3(4), B==A x+D/x, chi(AD)=-1: u=A/g; if u<=3 or (u==6 and x%24!=19) assert pays(p*(p+x)//4,x).
# R4: DFS over chains (e,f,j) (2-exponent, h-flag, R-monomial index), gamma_j=sum(B<<e if f==0 else 1<<e),
#   require gamma_j==4**j*gamma_0 for j=1..m-1; print surviving label sequences.
# R6: for 4|a,b<=640, E≡3(4) unit mod a, K=E^-1 mod a, F=(EK-1)/a (same for b,W,H,G);
#   if |FW+GE-EW|==|FH+GK-KH|==1 assert E==K and W==H (also record CRT-compatibility (E-W)%gcd(a,b)==0).
```
</details>

## 6. Triage recommendation

* **Main theorem (§§3–6), CONDITIONAL on quantitative prime tuples: METHOD-CX.**
  * It shows that "minimum-product mixed cycle plus all realizations and splits" does not force a payment at the minimizers or below.
  * Give it one FRONTIER §6 line, **merged** with WILD2's BARRIER-SCOPED line. The root cause is the same: product levels programmed by prime tuples or sieves with every slot shut.
* **§2 Lemma and §7 sign lemma: PROVED small exits.** They are the same character-transfer mechanism as ORDER §6 and WILD2 §6 (F5). They do not enter STATUS.
* **§9: PROVED, but a METHOD-CX/NULL for the joint opposite-Farey test** (F1). The negative case reaches only classically solved primes. It does not enter STATUS.
* STATUS delta: none.

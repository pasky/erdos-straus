# REVIEW_WILD3_OPUSC — second independent full-chain hostile audit of `notes/z126/WILD3.md` (Theorem C focus)

Reviewer: Opus (Claude), cross-lab of the Astra author. Object: `1f51cacba:notes/z126/WILD3.md` (the only file in
`c284767f2..1f51cacba`; no scripts or data were committed by the lane). I did not read the parallel A/B specialist reviews
and did not coordinate. No changes to the work.

## Verdict

**ACCEPT-WITH-FIXES.** No mathematical error found in Theorem C or in the parts of Theorem A it uses. No CLAIMED proof
or disproof of ES; nothing to alert. Theorem C is a correct, modest, genuinely new extension of B1. **Promote** it to
FRONTIER §3 as a *sub-bullet of B1* (not a new B-number) and to §4 as one clause/line under item 8, after fixes F1–F4 below
and **conditional on** the A/B specialists not finding a gap in §§1–4 (I audited those at argument level only, see
Coverage). Triage: **BARRIER-BROAD (scoped as below)**. STATUS delta: none (agree).

## 1. What Theorem C actually says (my restatement)

Fix a finite tree (ring/field ops, floor, gcd, least modular inverse, arbitrary finite-outcome branch tests, the true least
nonresidue L of p, a bounded number of calls to an ES-witness oracle for m/q, 2≤q<p, m in a fixed finite list, fixed
answer counts, adversarial but honest and repetition-consistent answers; output slots may be integer roots of polynomial
equations in the final registers). Then for every large L there is a reduced progression in 1 mod 840 on which every large
prime has least nonresidue L, is soluble (II2/★ at a fresh f≡3 mod 4), and an honest adversary defeats the tree.
Mechanism: (i) on a refinement through the sterile profile α of Theorem A all registers are rational functions of p, every
growing valid query is affine (Ap+B)/C with B≠0, and A supplies polynomial replies there; (ii) any polynomial output triple
working on the α-class would make it ET-solvable by polynomials, contradicting sterility via ET Prop 1.9 + Dirichlet;
(iii) nonlinear root predictions are killed by Hilbert irreducibility + Jordan derangement + Chebotarev at fresh primes;
(iv) fresh conditions (ℓ, f) are imposed by CRT off the α-modulus, so they cannot disturb (i)–(ii).

## 2. Line-by-line checks of the sharpest steps (all pass unless flagged)

**Passage from the infinite profile to ordinary primes (§5).** The argument never needs an integer realizing α: every
statement used is clopen at a finite modulus D'' through α (integrality of finitely many polynomial readings, the finitely
many A-formulas used by the tree, floor fractional parts, gcd/Bézout constants, the finitely many ET atoms produced by
Prop 1.9 for a hypothetical polynomial output). The target plant p≡−1 (f) and the derangement classes p≡t (ℓ) are at
primes chosen *after* D'', so they neither enter any register nor change any reply. Checked the order of quantifiers:
tree → α (depends on L only) → symbolic run and D'' → ET block → ℓ's → f → Dirichlet. Correct.

* ET input checked against `sources/elsholtz-tao-1107.1010.pdf` pp. 7–8: "solvable by polynomials" = rational-coefficient
  polynomials positive-integral at all large n of the class with the identity in n; Prop 1.9 gives "all sufficiently large
  primes in this class lie in one of a finite number of residue classes" from the 4+3 families. The note's use (refine α to
  the finitely many periods, α avoids each atom, Dirichlet in the subclass) is exactly right. Integrality is decided at
  D'' because N·g∈ℤ[P] makes g(P) mod 1 a function of P mod N.
* Reciprocity: p≡1 (8) gives (2/p)=1 and (l/p)=(p/l); α square below L, nonsquare at L ⇒ least nonresidue L on the
  progression. Fresh ℓ, f exceed L, so the nonresidue data are untouched. Correct.
* Affine reduction: deg≥2 eventually exceeds p or is negative; nonpolynomial rational functions are eventually non-integral
  (polynomial part has fixed fractional part, proper part →0, nonzero); B=0 is impossible (C|Ap with gcd(A,C)=1 forces
  C=1, then q≥p). Correct. Note that the restriction q<p is essential, not cosmetic: with q≥p the query (12, 3p) returns
  4/p witnesses outright.
* Floors (tie case included), gcd of coprime residual polynomials (bounded by the Bézout constant D₁, decided mod
  ∏l^{v_l(D₁)+1}), least modular inverse via j with D₁|U+jB, D₁|V−jA (j mod D₁ is determined by values mod D₁ since one of
  A(p),B(p) is a unit at each l|D₁). Correct.
* Consistency: oracle is per target p (legitimate: any per-p oracle restricted to n<p extends to a global one), keyed by
  the pair (m,q); distinct affine Q₁≠Q₂ coincide at ≤1 value; identical functions share one ordered list. Correct.
* Output blocking: linear-in-T factors give rational functions → identity must hold identically, eventually positive,
  integral on D'' → contradiction with sterility. T-degree≥2 irreducible factors: Hilbert keeps degree/irreducibility at
  some t, transitive group has a derangement (Jordan), Chebotarev gives ℓ∤t·lc·disc with no root of G(t,T) mod ℓ; then
  for p≡t (ℓ), G(p,T)≡G(t,T) has no integer root. Degree-0 factors eventually nonzero. Correct.
* ★ plant: 4·1·((p+1)/f)·((f+1)/4) = p+1+(p+1)/f identically (replayed symbolically, §4 below).
* The "precondition" sentence (a guarded induction correct in ℕ implies ES, so C applies) is logically right but
  convoluted; see F4.

**Parity case.** For m odd and Q(α) even, m·u·v·d = Q+u+v with uvd odd is impossible (odd LHS, even RHS); replayed by
brute force (0 counterexamples) and in a concrete planting (all 41 m=3 instances at Q=(p−1)/2 have 2|gcd(Q,uvd)). C only
needs ordinary witnesses, so the parity case costs C nothing. **But** the obstruction is specific to shape (1): strict
Type II replies in the note's own sense exist in the parity case in general, e.g. 1/Q = 1/(Q+1)+1/(2Q(Q+1))+1/(2Q(Q+1))
for every Q (non-Q slot coprime to Q). §0's "strict Type II except in a parity case" must say "of shape (1)" (F1).

**Polynomial/strictness cases (§3).** Identities (1) and (2) verified symbolically. Coprimality bookkeeping for (1):
(Q,u)=1 (u built from primes >T where Q is a unit), (Q,d)=1 via v_s(r+1)=v_s(m) at s∈S and unit status at primes >T,
(Q,v)|(Q,u) from rv=Q+u. Replayed at Q=(p−1)/2, p≡1 (840) (S={2,3,5,7}), m=4, with the §3 side conditions: 8/8 planted
instances strict, all identities exact. For (2): e≡−Q⁻¹ (m), r≢−1 at s∈S, d|Qe+1, c|r+1. Correct. Digit squareness: s∥Ch+B
(resp. C+Bh), l_i≡1 (s²m) ⇒ s∥ every numerator, the quadratic character in r is nonprincipal on the r-progression;
conductors exp(O((log R)^{1/4})) are inside the clean-scale PNT range. Clean scales: Landau–Page with c≤c₀/2 forces a
persistent exceptional character to have β=1; truncated explicit formula error R·exp(−c'√log R). Correct.

**Root claims in Lemma B.** After r=Mt−1 and division by g=(M,F(−1)), each of ru+1, rA+b ((A,b)=1, A≠b), 4rA²d+1,
4r²A²d+1 has ≤2 roots mod every prime power (slope and F(−1) coprime; at odd l|4A²d+1 the derivative at −1 is a unit;
the quadratic is odd at 2). Replayed on 9600 (polynomial, prime power) cases with random odd M: never >2 roots. The u∈{1,4}
omission (the rows where τ(r+1) is unboundedly large on r≡−1 (M)) is justified: every atom of period r or 4r avoids unit
squares and α is square at 2 and r; replayed: 548 atoms over r<120, no square hit. Observation (not an error): since α is
square at every prime except L, only atoms with L in the period can ever hit; the note overcounts harmlessly.

**Theorem A assembly (§§1, 4), argument level.** V≤1 ⇒ D²w_q²≤1 ⇒ forbidden mass ≤1/D; Markov on the strictly later
terms; good square set ≥1/2−2/32−1/8, density ≤3.2≤D; (5) propagates with unchanged C₀ under ordinary sampling; at the
exceptional r the inflation is O(R/k^J), hit probability O(C₀H(r)/k^J), later potential O(C₀log^K R/k^J), and J>4(K+3)
wins because C₀ is fixed before R. Compactness with closed conditions and the finite-valuation device for pre-activation
nonvanishing: correct. The genuine novelty versus `notes/z108/ADD.md` §8 Thm D (which plants one root of the query and
scales a prime triple) is the k^J-digit dilution: a single planted residue would cost O(C₀H(r)), not small.

**Corollary D (§6), argument level.** Contents finite by A; modulus includes all primes ≤ total degree so no fixed prime
divisor; generic u with h(−u)≠0 for the ★ plant keeps formal primes units at f. Correct; CONDITIONAL on H as labelled.

## 3. Required fixes (by location)

* **F1 (§0 Result; Thm A text after (1)).** "strict Type II except in a parity case" → "strict Type II of shape (1), except
  when m is odd and Q(α) even (then shape (1) cannot be strict; other strict Type II shapes are not excluded, e.g.
  1/Q=1/(Q+1)+2·1/(2Q(Q+1)))".
* **F2 (§0 Result/Scope; Thm C statement).** State the nonresidue scope exactly: L is a *fixed* prime above an absolute but
  unspecified/ineffective threshold, constant on the progression; every defeating p is a quadratic residue mod every prime
  <L. Hence **no conclusion** for trees restricted to primes with a small least nonresidue (e.g. (11/p)=−1 or any
  subfamily cut out by small signs), nor for growing nonresidue data. "even with the true least nonresidue" should read
  "even given the (large, fixed) least nonresidue".
* **F3 (attack section / §5 prior art).** Credit `notes/z108/ADD.md` §8 Theorem D explicitly as the template of the
  adaptive-tree model and of polynomial defeating replies (there for a Goldbach target, any-size queries, one planted
  root + scaling), and `notes/z108/NUMERATOR.md` §4 (prime-argument oracle) and `Z53_NONCRTLOGIC.md` (finite-valued
  oracles). Say what is new: ES as the target (sterility must survive the plants, via A's multi-digit dilution),
  arbitrary composite q<p, floors/gcd/inverses, unconditional prime failures on a progression.
* **F4 (§0 Scope; §5 end).** List the exclusions in one place: canonical or least-witness selection (the adversary chooses
  answers; a transfer that uses e.g. the witness with least x is not covered); unbounded loops over smaller inputs or over
  answer sets (CONV-type pooling over all q<p); valuations, radicals, factorisation (only D, under H); nonresidue data of
  registers other than p; reductio arguments using the target's failure. Replace the "precondition" sentence by: "If a
  guarded step 'all n<p soluble ⇒ p soluble' were implemented by such a tree and correct for all p, ES would hold, so all
  oracle replies are honest and C applies; hence no such tree is correct."
* **F5 (form).** Notation collisions: theorems A/B/C vs coefficients A,B,C of Q ("Apply A and further refine" in §5); s
  for S-primes and the fresh prime of §3; u for atom co-periods (§§1–2, (7)) and the planting parameter (§3); a for
  exponent and row parameter; D=32 vs moduli D₀,D₁,D''. Triage line "for §5" reads as FRONTIER §5; write "Theorem C (note
  §5)". Label dependencies omit `EXPONENT_COVERING.md` Thm 1.2 (square avoidance of atoms, used in §2's u∈{1,4}
  omission), the z78 `WILD_ES` §6 Lemma E table for (7), quadratic reciprocity, Jordan's derangement lemma. Review line
  must be updated with the reviews.
* No fix required in the mathematics of §5, §3 identities, or Lemma B root claims.

## 4. Recommended master-file text (for the orchestrator; ≤ cap)

FRONTIER §3, B1, new sub-bullet: "**Smaller-input ES oracles (z126, `notes/z126/WILD3.md` Thm C, PROVED rel. ET Prop 1.9,
BLIND, PNT/Landau–Page, Hilbert, Chebotarev; Thm D adds full factorisation CONDITIONAL on H).** For each fixed finite
tree (ring ops, floor, gcd, modular inverse, arbitrary branch tests, the least nonresidue of p) making boundedly many calls
to an adversarial honest ES-witness oracle at arbitrary q<p, every large fixed L has a reduced progression in 1 mod 840 of
soluble primes with least nonresidue L on which the tree fails. Not excluded: canonical-witness selection, unbounded loops
over inputs or answers, valuations/factorisation without H, small-nonresidue subfamilies, reductio using failure at p.
Template: z108 `ADD` §8 Thm D (Goldbach target)." §4 item 8, add: "If the step at p uses ES witnesses at smaller inputs
through a fixed finite tree that must work for every legitimate witness, it is dead (WILD3 C); name the unbounded loop,
canonical selection, growing search or use of failure at p that escapes."

## 5. Coverage

Checked line by line: §0; attack table (claims are disclaimers, consistent); §5 entirely; §3 identities, coprimality,
digit squareness, PNT/clean-scale argument; ET Prop 1.9 statement against the source PDF. Checked at argument level: §1
potential/Markov/tail estimate, Lemma B structure (both u-ranges and the exponent≥2 Cauchy step), §4 assembly and
compactness, §6. **Not checked:** the moment (3) from BLIND §2 in detail; the full multiplicity bookkeeping of (7) for all
seven rows (spot-checked I1, I4/II1, II2 and the A=b⇒u=4 remark); the u>R⁴ tail constants; that K is literally absolute
across all bounds; ET's proof of Prop 1.9 (input). The lane committed no scripts or data, so nothing to replay from the
author.

**Replays** (scratch `mktemp -d`, `ulimit -v 2000000`, `timeout 90`, one process each, all <10 s,
`uv run --offline --no-project --with sympy python`):
1. chk.py: identities (1), (2), ★ symbolic = 0; parity brute force (m∈{1,3,5}, Q even ≤58, u,d odd <30): 0 odd-uvd solutions;
   naive planting at Q=(p−1)/2, m=4 without the §3 side conditions: 65 exact witnesses, many non-strict (expected).
2. chk2.py: same Q with §3 side conditions (u prime to 210, v₂(r+1)=2, r≢0,−1 at 3,5,7): m=4 8/8 strict; m=3 (parity
   case) 41/41 non-strict with 2|gcd (extra factors 11, 13 arise only because the toy does not impose "Q unit at primes >T").
3. chk3.py: all I1–I4, II1–II3 atoms of period r or 4r, 3≤r<120 (548): none contains a unit square mod its period.
4. chk4.py: 9600 root counts of F(Mt−1)/(M,F(−1)) mod l^e (l≤23, e≤3), random odd M and the four (7) shapes: max ≤2.

Scripts (verbatim, for replay):

```python
# chk.py
import sympy as sp, random, math
from math import gcd
P,u,v,d,m,r,c,e,Q=sp.symbols('P u v d m r c e Q',positive=True)
# (1) identity: m/Q = 1/(uvd)+1/(Qud)+1/(Qvd) iff m u v d = Q+u+v
expr=sp.simplify(1/(u*v*d)+1/(Q*u*d)+1/(Q*v*d) - (Q+u+v)/(Q*u*v*d))
print("id1",expr)
# (2): m r d = Q e + 1, r+1 = c e ; triple (Q r d, r c d, c d)
dd=(Q*e+1)/(m*r); cc=(r+1)/e
print("id2",sp.simplify(1/(Q*r*dd)+1/(r*cc*dd)+1/(cc*dd)-m/Q))
# star plant: u=1,d=(f+1)/4,v=(p+1)/f at m=4,Q=p
f,p=sp.symbols('f p')
print("star",sp.simplify(4*1*((p+1)/f)*((f+1)/4)-(p+1+(p+1)/f)))
# parity: m odd, Q even => uvd odd impossible: brute small
bad=0
for M_ in [1,3,5]:
  for Qv in range(2,60,2):
    for U in range(1,30,2):
      for D_ in range(1,30,2):
        # v from m u v d = Q+u+v -> v(m u d -1) = Q+u
        den=M_*U*D_-1
        if den>0 and (Qv+U)%den==0:
          V=(Qv+U)//den
          if V%2==1: bad+=1
print("parity counterexamples",bad)
# concrete planting (1): Q=(P-1)/2 (A=1,B=-1,C=2), m=4, search prime r = -1 mod 4u, digit target -(Cu+B)/A mod r
A_,B_,C_=1,-1,2
cnt=0
for U in [3,5,7,11,15]:
  for R_ in sp.primerange(100,2000):
    if (R_+1)%(4*U): continue
    dig=(-(C_*U+B_)*pow(A_,-1,R_))%R_
    if sp.legendre_symbol(dig,R_)!=1: continue
    # progression p = dig mod r, p=1 mod 840, also Q integral (p odd)
    mod=840*R_
    p0=sp.ntheory.modular.crt([840,R_],[1,dig])[0]
    for k in range(200):
      pp=int(p0)+k*mod
      if not sp.isprime(pp): continue
      Qn=(pp-1)//2
      V=(Qn+U)//R_; D_=(R_+1)//(4*U)
      assert (Qn+U)%R_==0
      x,y,z=U*V*D_,Qn*U*D_,Qn*V*D_
      assert sp.Rational(1,x)+sp.Rational(1,y)+sp.Rational(1,z)==sp.Rational(4,Qn)
      cnt+=1
      if gcd(Qn,x)!=1: print("nonstrict",pp,U,R_,gcd(Qn,x))
      break
print("planted instances ok",cnt)
```
```python
# chk2.py
import sympy as sp
from math import gcd
# Q=(P-1)/2 at p=1 mod 840 => S={2,3,5,7}; m=4: need v2(r+1)=2, r != -1,0 mod 3,5,7; u coprime to 210
A_,B_,C_=1,-1,2
for m in [4,3]:
 cnt=bad=0
 for U in [11,13,143,17*19]:
  for R_ in sp.primerange(100,20000):
    if (R_+1)%(m*U): continue
    if m%2==0 and (R_+1)%8==0: continue   # v2(r+1)=v2(m)=2
    if any((R_+1)%s==0 or R_%s==0 for s in [3,5,7] if m%s): continue
    if m==3 and ((R_+1)%9==0): continue
    dig=(-(C_*U+B_))%R_
    if sp.legendre_symbol(dig,R_)!=1: continue
    p0=int(sp.ntheory.modular.crt([840,R_],[1,dig])[0])
    for k in range(300):
      pp=p0+k*840*R_
      if not sp.isprime(pp): continue
      Qn=(pp-1)//2; V=(Qn+U)//R_; D_=(R_+1)//(m*U)
      x,y,z=U*V*D_,Qn*U*D_,Qn*V*D_
      assert sp.Rational(1,x)+sp.Rational(1,y)+sp.Rational(1,z)==sp.Rational(m,Qn)
      cnt+=1
      if gcd(Qn,x)!=1: bad+=1; print("nonstrict",m,pp,U,R_,gcd(Qn,x))
      break
 print("m",m,"instances",cnt,"nonstrict",bad)
```
```python
# chk3.py
import sympy as sp
from math import gcd
def divs(n): return sp.divisors(n)
bad=[]
def issq(n,mod): # n unit mod `mod`, check is a square mod mod
    return any((x*x-n)%mod==0 for x in range(mod) if gcd(x,mod)==1)
tot=0
for r in sp.primerange(3,120):
  M=4*r; cls=set()
  for (a,dd) in [(1,r),(r,1)]:
    for f in divs(4*a*a*dd+1):
      if gcd(f,M)==1: cls.add(('I1',(-f)%M))
  # I2,I3 with f=r (a=c=1 / c=d=1)
  f=r
  for n in range(M):
    if gcd(n,M)!=1: continue
    if (n+f)%4==0 and (n+1)%r==0: cls.add(('I2',n))
    if (n+f)%4==0 and (n*n+4)%r==0: cls.add(('I3',n))
  for (a,b) in [(1,r),(r,1)]:
    for e in divs(a+b):
      if gcd(e,M)==1:
        cls.add(('I4',(-pow(e,-1,M))%M)); cls.add(('II1',(-e)%M))
  for (a,dd,e) in [(1,1,r),(1,r,1),(r,1,1)]:
    if gcd(4*a*dd,e)==1: cls.add(('II3',(-4*a*a*dd-e)%M))
  for (row,n) in cls:
    tot+=1
    if gcd(n,M)==1 and issq(n,M): bad.append((r,row,n))
  # II2 period r
  if r%4==3:
    k=(r+1)//4
    for a in divs(k):
      for c in divs(k//a):
        dd=k//a//c
        n=(-4*a*a*dd)%r; tot+=1
        if sp.legendre_symbol(n,r)==1: bad.append((r,'II2',n))
print("atoms checked",tot,"square hits",bad[:10])
```
```python
# chk4.py
import random
from math import gcd
random.seed(1)
primes=[3,5,7,11,13,17,19,23]
worst=0;cases=0
def poly_eval(cs,t,mod): return sum(c*pow(t,i,mod) for i,c in enumerate(cs))%mod
for trial in range(400):
  M=1
  for l in random.sample([3,5,7,11,13],random.randint(1,3)): M*=l**random.randint(1,3)
  kind=random.choice(['ru1','rAb','I1a','I1b'])
  if kind=='ru1':
    u=random.randint(2,3000); F=[1,u]           # u r + 1
  elif kind=='rAb':
    while True:
      A=random.randint(1,60); b=random.randint(1,60)
      if gcd(A,b)==1 and A!=b: break
    F=[b,A]
  else:
    A=random.randint(1,20); d=random.randint(1,20)
    F=[1,4*A*A*d] if kind=='I1a' else [1,0,4*A*A*d]
  # substitute r=Mt-1
  # expand
  from itertools import product
  deg=len(F)-1
  G=[0]*(deg+1)
  from math import comb
  for i,c in enumerate(F):
    for j in range(i+1):
      G[j]+=c*comb(i,j)*(M**j)*((-1)**(i-j))
  g=gcd(M,G[0])
  assert all(x%g==0 for x in G)
  G=[x//g for x in G]
  for l in primes:
    for e in (1,2,3):
      mod=l**e
      nr=sum(1 for t in range(mod) if poly_eval(G,t,mod)==0)
      cases+=1
      if nr>2: worst=max(worst,nr); print("BAD",kind,M,F,l,e,nr)
print("cases",cases,"max>2 found:",worst)
```

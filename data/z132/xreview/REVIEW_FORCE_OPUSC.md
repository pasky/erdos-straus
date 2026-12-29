# Hostile review of z132 FORCE (`notes/z132/FORCE.md` at `56c7c4578`), Opus, reviewer C

Reviewer: Claude Opus (cross-lab vs. the Astra author). Object: `git show 56c7c4578:notes/z132/FORCE.md`. The diff
`471e59584..56c7c4578` touches only the note (103 lines). There are no scripts or data. Context: PUSH at `1a8d3708c` (§1 (1)–(3))
and at `da8854de0` (§6 (8)).

**Verdict: ACCEPT-WITH-FIXES.** The fixes are editorial or scope fixes. I found no mathematical error. I found no
**CLAIMED** proof of ES, and nothing in the note claims one.
**Triage:** BARRIER-SCOPED, as proposed (FRONTIER §6, one line). **STATUS delta:** none, as proposed.
**Label:** correct. The result is CONDITIONAL on qualitative Dickson, used twice (§2 for ℓ and the R's, §3 for p and the Q's),
plus Dirichlet, CRT and reciprocity. §1 (the sign lemma and the common-factor reduction) is unconditional and elementary.

## 1. What was checked line by line

**Sign lemma (§1, (2)).** I re-derived it by hand.
* (m,ab)=1 needs only `m|ap+b`, (a,b)=1 and ab<p. It does not need the congruence.
* Odd y forces m≡3 (4). Then χ(m)=(−ab/m). For odd r|ab, (r/m)=(−m/r)=(α/r). At 2|ab, m≡−α≡−1 (8).
* Even y forces 4|m, ab odd and a≡−b (4), so ab≡3 (4). Then (−ab/M)=(M/ab). If e is odd then 8|m, so ab≡7 (8).
* The case y=0 is impossible (it would need 4|p+1).
* p≡1 (8) is used both for (2/p)=1 and for α=p≡1 (8). Correct.

**Common-factor reduction.**
* s²|m holds because s²|ab and s²|y².
* (N,g/s)=1: if r|g/s and r|N, then r|y′, so rs|y and rs|g. This contradicts s=(g,y). For α=p, r≠p since g<p.
* From s²N|g(Ap+B) we get sN|(g/s)(Ap+B), hence N|Ap+B. Correct. The price falls (AB≤ab).

**Transfer paragraph.**
* `ka=b+dy²` is exact.
* The II congruence is `k|p+4Gd²y²`. It is equivalent to `k|4Gd(b+dy²)` via 4Gdb≡p. The gcd is a′=d·(y,b)=d, so the credit is Gd and the debt is y.
* The full-credit derivation reproduces PUSH (8) with h=a and b=1: the quotient is a, α=1 in II and α=p in I, consistent with PUSH's T=p/T=1.
* PUSH (3) (`m|ph+1`, `4hG=m+y²`) is exactly (1) with (a,b)=(h,1) and α=1. So "excludes PUSH (3) … through Jℓ" is correct, for every h≤Jℓ, every divisor m and every y.

**§2 construction of ℓ.**
* (6) gives r_i≡3 (4), so −1 is a nonsquare. Every q≤B₀, including 2 and C, is a square mod r_i: (r_i/q)=(−1/q) cancels the reciprocity sign.
* z_i ∈ {Ce/c, e/c} is a nonzero square.
* The zero analysis is correct. Only first-kind sums `cZ−(C−1)e` have positive zeros. Second-kind sums `(cZ+(C−1)e)/C` and the sums in (5) have negative zeros.
* An incidence S_j(z_i)=0 forces z_i=(C−1)e_j/c_j<z_j, so the incidence graph is acyclic and ties carry no edges. With r_i≡r_j≡3 (4) and r_j≡−1 (r_i): (r_i/r_j)=−(r_j/r_i)=−(−1/r_i)=1. Correct, and r_j is chosen after r_i.
* When S_i is proportional to L_j (both vanish at z_j), freezing v_{r_j}(L_j) also freezes v_{r_j}(S_i). This is consistent.
* Admissibility holds. Slopes are c·M₀ or c·M₀/C with c≤N≤B₀, all fixed. The number of forms is below every non-fixed prime.
* C∤e+jZ since 2e+j≤3J<C. C is the unique prime ≤B₀ that is a nonsquare mod ℓ ((C/ℓ)=(2/C)=−1), so this exclusion is genuinely needed.
* Fact 1 and Fact 2 are correct.

**§3 construction of p.**
* χ(ℓ)=(C/ℓ)=(ℓ/C)=(2⁻¹/C)=(2/C)=−1.
* Every prime q≤B₁, q≠ℓ, has p≡1 (q). B₁>2Jℓ>ℓ, so ℓ is the least nonresidue.
* Every prime of a, b and a+b (all ≤Jℓ+1<B₁) other than ℓ has χ=+1.
* Exact ℓ-valuation one: each ray in (4) excludes one digit mod ℓ², and there are ≤2N²<ℓ rays.
* Admissibility of the Q's holds: q|aM/F with q>B₁ is impossible, and Q is a unit at f because aR>b.
* ★ holds: `4R·((p+R)/f)·((f+1)/(4R))−R−(p+R)/f=p`. With n=p this is 4/n=1/(uBC₀)+1/(nBC₀)+1/(nuC₀).

**Case analysis, including ℓ|a and ℓ|b (the brief's specific worry).**

The coprime pairs with ab≤Jℓ<ℓ² split into exactly the three cases below. ℓ² never divides a or b. ℓ|ab and ℓ|a+Cb are
mutually exclusive. ℓ|a+Cb forces ℓ∤a+b (else ℓ|(C−1)b, so ℓ|b, so ℓ|a).
* **Case 1** (ℓ∤ab(a+Cb)). ℓ|a+b is possible here; S then drops the ℓ-part and v_ℓ(ap+b)=0, which is consistent with (7). Every divisor has χ=+1. This kills α=1, and kills α=p since χ(ab)=1.
* **Case 2** (ℓ|a+Cb). The bounds are actually min(a,b)≤CJ and c≤CJ for large ℓ; see Fix 1. The pair lies on (4).
  * All prime factors of `ap+b=(a+b)ℓQ` are squares mod r_i: Fact 1, ℓ≡z_i, and Q≡1/ℓ because p≡1 (r_i).
  * The unit y follows from (m,ab)=1.
  * Since r_i|ab, −y² and −py²≡−y² are nonsquares. Correct.
* **Case 3a** (ℓ|a, a=j′ℓ, b≤J/j′). ap+b=(b+j′ℓ)Q with Q≡1 (ℓ) and χ(Q)=+1.
  * α=1 is killed by sign.
  * α=p is killed mod ℓ: −p is a nonsquare since (−1/ℓ)=1 and (p/ℓ)=(C/ℓ)=−1.
* **Case 3b** (ℓ|b). Here χ(Q)=−1 and Q≡p (ℓ).
  * For α=1, m must contain Q, so m is a nonsquare mod ℓ, but −y² is a square.
  * For α=p, m must avoid Q, so m is a square, but −py² is a nonsquare. Correct.

**Minimum active price.**
* The first active hp+1 is at h=ℓ−C: for h<ℓ−C it lies in Case 1, which is inactive.
* Second-kind prices are e(cℓ−e)/C with c≡2e (C). For ec≤2, only (e,c)=(1,2) survives, since (2,1) needs C|3. This gives (2ℓ−1)/C.
* First kind, and Case 3b, have price ≥ℓ−O(1).
* Non-coprime pairs g(A,B) have price g²AB≥AB and the same activity, because the primes of g are <ℓ.

## 2. Independent replays (all small, one process, `ulimit -v 2000000`, scratch `mktemp -d`)

The script is reproduced below. It ran under `uv run --offline --no-project --with sympy` in <300 s.
* **Sign lemma (2):** 8,275 instances of (1), coprime a,b, ab≤40. Primes: 12 primes p≡1 (840) and 25 primes p≡1 (8) below 4000. Every divisor m and both α. **0 failures.**
* **Common-factor reduction:** 2,330 non-coprime instances. The reduced pair always admits (1). **0 failures.**
* **Lift ↔ (1) converse, for all credits:** 28,044 lifts of either type, at every direct level k of 20 primes p≡1 (8)<1200, all F|x, u<3k. Writing d=(u,x/F), z=u/d, v=x/(Fd), a=(v+αdz²)/k, I checked that a is an integer and that m=4avF−αz² is positive with (ap+v)/m=d and (z,v)=1. **0 failures.** See Fix 3.

```python
from math import gcd
from sympy import isprime, divisors, legendre_symbol as L
def chi(m,p): return L(m%p,p)
def has1(a,b,m,al,p):
    n=4*a*b; return any((m+al*y*y)%n==0 for y in range(n))
ps=[p for p in range(841,200000,840) if isprime(p)][:12]
ps8=[p for p in range(17,4000,8) if isprime(p)][:25]
# sign lemma + reduction
for p in ps+ps8:
  for a in range(1,40):
    for b in range(1,40):
      if a*b>40 or a*b>=p: continue
      for m in divisors(a*p+b):
        for al in (1,p):
          if not has1(a,b,m,al,p): continue
          g=gcd(a,b)
          if g==1: assert chi(m,p)==(-1 if al==1 else -chi(a*b,p))
          else: assert any(has1(a//g,b//g,M,al,p) for M in divisors((a//g)*p+b//g))
# converse: every lift at a direct level is an instance of (1) at (a,v)
for p in [p for p in range(17,1200,8) if isprime(p)][:20]:
  for k in range(3,p,4):
    x=(p+k)//4
    for F in divisors(x):
      for u in range(1,3*k):
        for T,al in ((1,p),(p,1)):
          if (T+4*F*u*u)%k: continue
          d=gcd(u,x//F); y=u//d; b=x//(F*d); num=b+al*d*y*y
          assert num%k==0; a=num//k; m=4*a*b*F-al*y*y
          assert m>0 and (a*p+b)%m==0 and (a*p+b)//m==d and gcd(y,b)==1
```

**Not checked, and why.** No numerical instance of the theorem exists at feasible size. It needs p≡1 mod every prime ≤B₁>2Jℓ
and ℓ≥Dickson-sized above the r_i, so p is astronomically large. Dickson itself is of course unverified. I did not
re-review PUSH's own theorems; I only checked the interface with PUSH (3) and (8). I did not check priority against the
literature. I did no density or prevalence analysis, and the note claims none.

## 3. Challenges and debate

* **Is the result weaker than it looks?** Yes, in a precise way, and the note says so correctly.
  * ℓ is fixed before p, so at these p the threshold Jℓ is o(log p).
  * Any proposal with prices growing faster than ℓ (J→∞ with p, a polylog or p^ε) is untouched.
  * The ★ hit is itself (1) at (a,b)=(1,R), α=1, y=1, m=f, with R any integer >Jℓ, for example Jℓ+1. So the construction shows that the threshold Jℓ is sharp for this construction, not that hits are rare. The note should say this explicitly (Fix 2).
* **Is it stronger than it says?** Yes.
  * By the converse replayed in §2, every lift of either type at any direct level, of any credit, is an instance of (1) at the pair (a,b)=((v+αdz²)/k, v). So FORCE excludes **all** lifts with a·v≤Jℓ at these p, not only full-credit lifts (v=1).
  * The Scope phrase "not a barrier to … other transfers at the same levels" could be read as conceding that non-full-credit lifts escape. Lifts with a·v≤Jℓ do not escape.
  * This is an understatement, not an error. Proof: (k,4Gd)=1 because any common prime would divide p; then `k|4Gd(v+dz²)` (II) or `k|v+pdz²` (I), and `(4avG−αz²)d=a(p+k)−(ka−v)=ap+v`.
* **Unconditionality?** Dickson is used to make every unfixed cofactor (R, Q) prime, so that the residue and sign of all its divisors are controlled. I see no cheap removal. An almost-prime version would leave divisors of mixed sign. The CONDITIONAL label is appropriate.
* **Overlap and novelty.** This sits in the family of FRONTIER §6 least-nonresidue traps: z83 `CAP_POINTWISE` N at FRONTIER:1549, z93 `GLUE` §6.2 at FRONTIER:1482, z126 `WILD3` at FRONTIER:424, and z82 `WALKS_FIBRES` "finite delay CONDITIONAL on Dickson". Its new content is the priced both-class statement for all (a,b). It should be merged as one line in that cluster, not added as a new BARRIER-BROAD.

## 4. Required fixes, by location

1. **§2, after "We have min(a,b),c≤(C+1)J":** add the one-line proof. cℓ=a+Cb≤C(ab+1) gives c≤CJ. If b is the minimum, b(cℓ−Cb)≤Jℓ gives b≤J. If a is the minimum, a(ℓ−a)/C≤Jℓ with a≤√(Jℓ) gives a≤CJ, for ℓ large.
2. **§0 Result / §1 third bullet:** state that ★ is (1) at (1,R) with m=f and y=1, at a price R>Jℓ that may be taken to be Jℓ+1. So "no hit through Jℓ, a hit at any prescribed price above it".
3. **§0 Scope and the §1 transfer paragraph:** either add the general-credit converse (every lift ↔ (1) at (a,v), so all lifts with a·v≤Jℓ are excluded), or reword "other transfers at the same levels" so that it does not suggest that small-(a,v) lifts with partial credit escape.
4. **§1 last paragraph:** reword "A common factor at a smaller price has positive χ…" as "a non-coprime g(A,B) has price g²AB≥AB and is active iff (A,B) is, as the primes of g are <ℓ".
5. **§0 Scope "the two-parameter version in §1"** and the **Screen paragraph:** the wording is opaque. Say "the (a,b) transfer `x=Gdb`" and condense the first-person screen narrative.
6. **§0 Review:** replace "none" with this file, plus any other reviews.
7. **Export:** merge the result into the existing FRONTIER §6 least-nonresidue-trap cluster (see §3), as one line.

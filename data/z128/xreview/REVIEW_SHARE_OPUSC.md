# Hostile cross-lab review of z128 SHARE (`notes/z128/SHARE.md` at `1606cfa22`)

Reviewer: Claude Opus (side agent z128-rsharec); the author is Astra. Scope: the whole note, §§0–6. I read it at
`git show 1606cfa22:notes/z128/SHARE.md`; `752b47eba..1606cfa22` touches only that file. Cited sources checked for
consistency: z127 `LEAST.md` §§1–2, z116 `REMDESC.md` §§1,17, z127 `BANK.md` §8, z120 `LIULIFT.md` §§0–3.

**Verdict: ACCEPT-WITH-FIXES** (only minor fixes, nothing in the mathematics). I found no gap in §§1–5. The §1
theorem is correct as stated, at the stated scope, and is not an ES result. Triage NULL for STATUS is right; see T
below for an optional FRONTIER merge. No CLAIMED proof, no major flaw.

## 1. What is claimed, restated

Fix p≡1 (8) and L=log p. For a dichotomy P∈{1,p} chosen from p alone, almost all primes W in each dyad of
[p^.35,p^.4] (exceptions O(Y/L³)) have, for each sign σ, ≫_ε L³ distinct k≡3 (4), k≤p^{θ+ε}, with 4Ga|p+k and
k | P+4G(aW)², (−k/W)=σ. These are ES Type II/I root lifts u=aW. The only missing divisibility is W|p+k. The proof is a
mean-square over W of congruence conditions modulo k≤p^{θ+ε/2}, where (#indices)² ≤ p^{2θ+ε+o(1)} ≪ Y. §6 notes that
this mechanism cannot reach payment.

## 2. Line-by-line checks (by hand unless marked)

* **§1 identities.** I re-derived both rows from N=g·U·V ⇒ k/N=1/(gU(U+V))+1/(gV(U+V)). II has g=pG, U=u, V=v; I has
  g=G, U=pu, V=v. Both match the table. Integrality: II gives k|x+Gu² ⇔ k|p+4Gu² (4x≡p mod k); I gives
  k|x+pGu² ⇔ k|1+4Gu². The identity G a²(W²x+GC²)=x(x+Gu²) together with (k,Ga)=1 (a common prime would divide P;
  k<p) gives W²z∈ℤ. (2) uses W∤4Ga (W>p^.35≫A⁴) and (W,k)=1 (W>k). The converse "W∤C ⇒ z has denominator exactly
  W²" holds. Numerically replayed (§4).
* **Compact coordinates.** II: N=(x/G+u²)/k=a(C+aW²)/k∈ℤ, e=N mod u, so a|e and e=0 ⇔ Wk|C+aW² ⇔ W|C. V>u needs
  x>Gu²+Gku, which holds since Gu², Gku=o(p). I: 4G(uV+te)=−4Gu²+t(p+k)=pt+1 holds; t≡3 (4). This matches REMDESC §17
  (ℓ→G). Replayed.
* **§2 Burgess/Mertens mass.** This is the standard Vinogradov smooth-number argument (as in LEAST §2):
  c₀=1/2−log((1/4+ξ)/(θ+ε/4))−o(1)>0. The left inequality "1<" in the choice of ξ is unnecessary but harmless.
* **§2 dichotomy and b₀.** If the negative mass through p^κ is <η<1/B, there is no negative prime ≤B, so every odd
  b≤B has χ(b)=1. The fraction 2^{−(π(B)−1)} and the BT mass hold as in LEAST §2. Pigeonholing gives mass
  ≥c₀/(4π(B)), independent of η. Correct, and it is the reason for η<1/B.
* **§2 scales.** I checked every inequality in the table: 4A⁴<p^{.4s}, Ga²≤A⁶<r, r<q (II), k≤p^{θ+ε/2}, G,a≤p^{.006},
  and κ<b in I (G=lg≤A²). Q≡3 (4) follows from d≡1 (4) and k≡3 (4).
* **§3 sign logic.** (G/k)=(p/G)=χ(G) from k≡3 (4) and k≡−p mod 4G, hence (−PG/k)=−(P/k)χ(G). In I it equals 1 via
  χ(G)=−1. In II it equals 1 via χ(d)=χ(r)=1, χ(q)=−1, χ(G)=1. Since d and q split by imposition, r splits by the
  Jacobi product. Toggling g↔b₀g fixes (−pG/q) while keeping χ(G). Replayed numerically.
* **§3 supply.** The Euler products, the half-weight from the nonnegative twisted product and the Rankin tail all check.
  In I the excluded subset has mass ≤η+1<2, so ρ can be absolute. The good-G second moment is valid because
  squarefreeness is dropped by nonnegativity before using complete character means; the error is O(D²/X) with D²<X.
  The note should say this (fix F5). (6) holds uniformly over good G. The extra χ(w)=1 exclusions in II cost a bounded
  factor because the negative mass ≤p^κ is <η.
* **§4 (7).** Given W mod d, the 2^{ω(Q)} roots mod Q pair off under W↦−W with opposite (W/Q), since Q≡3 (4). So the
  conditional mean is exact. Replayed.
* **§4 (8), (9).** The a/φ(a) divisor expansion and the R(d) root classes (automatically units) check, as do the BT
  upper bound, φ(4Ga)≥φ(G)φ(a) and the bounded q-mass log(θ/κ). On the lower bound: BV is applied with moduli
  ≤p^{.4s}≤r^{.4}, uniformly over classes. The bad set is converted by m=4Ga (≤τ(m) representations) plus Cauchy. The
  omitted B_{G,a} mass is bounded through the lcm root count and ∏(1+6/w)≪L⁶. All correct. The unit class
  −p/(dq) mod 4Ga needs (d,G)=1, which is automatic because (−PG/w)=0 for w|G. The note could say so.
* **§4 deleting negative r (II).** Swapping the roles (q in one class mod 4Ga) and using BT over the q band gives
  O_ε(η)·∑1/φ(4Ga). Both this and the lower bound have constants independent of η, so the order of choices
  (B, then η, then M with M independent of η in II) is consistent. Correct.
* **§5 variance.** Q_i is coprime to all d's by the separated ranges, so E[F_iF_j]=0 whenever (Q_i,Q_j)=1. Otherwise
  E[F_iF_j]=E[I_iI_j]−E[μ_iμ_j]≤E[I_iI_j]. A shared prime ℓ forces ℓ|Ga²−G′a′². Here ℓ∤W, since W≡0 would give ℓ|P,
  and |Ga²−G′a′²|<A⁶<ℓ. So Ga²=G′a′², and squarefreeness gives G=G′ and a=a′. If all large primes agree, d is fixed
  since d≤D<4Ga. So only II pairs sharing exactly one large prime remain; the q and r ranges are disjoint, so the
  shared prime is in the same role. The bound ∑1/φ(4Ga)²·L⁶≪L^{O(1)}/A=o(1) holds. The interval transfer error is
  ≤(#classes)≤p^{o(1)} per pair over ≤p^{2θ+ε+o(1)} pairs, and 2θ+ε<.3133<.35. Chebyshev gives O(Y/L³) exceptions
  per σ. The distinct-k claim holds: k fixes (d,q,r) by ranges, and r fixes Ga².
* **§6.** ∑|C_W|/(W−1)≫L³ over the whole band holds: about L² per dyad over about L dyads. The point that every
  1≤n<p^.35−T avoids all lists holds: the digits W−k lie in [W−T,W). The bound of ≤2T paying primes per dyad holds,
  since each p+m has ≤2 prime factors >p^.35, and 2T≪Y/L³. So the exceptional set can swallow the entire paying set.
  This sharp self-limitation is correct and is the main methodological lesson.

## 3. Debate / challenges

* *Is §1 nontrivial, or a restatement of LIULIFT A?* LIULIFT A (Type I, eligible g≤L^{2−ε}, possibly empty) is the
  direct precursor, and the note credits it. SHARE adds four things:
  * G on power scales;
  * the II branch, which makes the supply nonempty at **every** large p;
  * the exact log³ order;
  * conditioning on W mod d, which replaces LIULIFT's W=exp(L^ν) floor on the d primes.

  These are genuine but incremental. NULL triage is appropriate.
* *Is any step a hidden independence assumption?* No. (7) is an exact conditional expectation; overlaps of small parts
  are absorbed by conditioning, and overlaps of large parts are counted explicitly. The CRT-independence caveat in §6
  is correctly flagged as *not* used.
* *Effectivity.* The proof uses BV with an arbitrary log-power saving (Siegel), so "sufficiently large p" is
  ineffective. "No numerical onset" hints at this but should say so (F1).
* *Falsifier screens F1–F4.* They are adequate. The result is about prime p (F3), makes no claim at 409/2521/3361
  (F4), and the sign requirements are non-square (F1).
* *Priority.* No external claim is made. I know of no published fixed-p, almost-all-auxiliary-prime statement of this
  form; the closest is Liu II §6.3, which averages over untwisted primes, as LIULIFT records. I did not do a literature
  search.

## 4. Numerical replay (CERTIFIED-style sanity only; one engine, mine)

The script below (sympy) was run with `ulimit -v 2000000` and `timeout 90`, in a mktemp scratch dir, on random
admissible (P,G,a,d,q,r) and prime W in a root class mod k. Results:

* **p=1000000000121**: 3183 and 3189 index draws.
* **p=10³⁰+57**: 3174 draws.

Checks and failures:

* Jacobi identity (−PG/k)=−(P/k)χ(G): 0 failures out of 9546.
* Root count 2^{ω(Q)} and exact half-split of (W/Q): 567+582+662 out of 567+582+662.
* Identity 4/p=1/x+1/y+1/z with y∈ℤ, W²z∈ℤ, the (2) equivalences, and exact denominator W² when W∤C: 845/845 and
  948/948.
* Compact coordinates (both rows), in regime u>k and Gu², Gku<p/1000: 852 in-regime instances, 0 failures. At
  p≈10¹² the regime is never met, so this is not tested there.

Not checked numerically:
* the e=0 direction of (2), which never occurs at random W (proved by hand above);
* any of the asymptotic estimates (3), (5)–(10), which cannot be tested at the real exponents A=p^.003 or p^{κ/200}.

## 5. Required fixes (all minor)

* **F1 (§0 Label).** Add "ineffective (BV with arbitrary log-power saving, via Siegel)" alongside "no numerical
  onset".
* **F2 (§6 "Sharp gap").** State that the exp(−cL³) CRT bound uses the whole band [p^.35,p^.4]; a single dyad gives
  only exp(−cL²). State that "use a top dyad" refers only to the log ≫ p^.4 bound on the product of moduli.
* **F3 (§6 last paragraph).** Label the "order of selection that needs changing…" sentence as Assessment.
* **F4 (§1 (2)).** Say explicitly that W>4Ga and W>k are used, i.e. W∤4Gak.
* **F5 (§3 after (5)).** Note that the squarefree/odd restriction is dropped by nonnegativity before taking complete
  character means. At (4), note that (d,G)=1 is automatic, so −p/(dq) is a unit mod 4Ga.
* **F6 (§0 Review).** Update it to cite this file.

## 6. Triage

**T.** The NULL class for STATUS is endorsed, with STATUS delta none. Optionally the §6 observation (BARRIER-SCOPED)
could go into FRONTIER §6 as one clause merged into the existing z120 LIULIFT "Returning from square multiples" line
(same root cause: almost-all-auxiliary-prime supply, where the paying W's form an O(p^{θ+ε}) set inside the
exceptional set). It should not get a new line.

## Appendix: replay script (`chk3.py`)

```python
import random, math
from sympy import isprime, primerange, jacobi_symbol as J, factorint, nextprime
from fractions import Fraction as Fr
random.seed(1)
def sqf(n): return all(e==1 for e in factorint(n).values())
def roots_mod(c, m):  # W^2 == c mod m, brute (m small)
    return [w for w in range(m) if (w*w-c)%m==0]
bad=0; reached=0; ucond=0; tested=0; half_ok=0; cnt_ok=0; ident_ok=0; coord_ok=0
p = 10**30
while True:
    p = nextprime(p)
    if p%8==1: break
print("p",p)
for trial in range(4000):
    P = random.choice([1,p])
    G = random.choice([g for g in range(3,200,2) if sqf(g)])
    a = random.randint(1,30)
    if math.gcd(a,1)!=1: pass
    d = random.choice([1,5,13,17,21,29,33,37,41,45]) if random.random()<.7 else 1
    if not sqf(d) or math.gcd(d,G*a)!=1 : continue
    q = 1 if P==1 else random.choice(list(primerange(300,800)))
    if math.gcd(q,G*a*d)!=1: continue
    m=4*G*a
    cls = (-p*pow(d*q,-1,m))%m
    # find prime r = cls mod m, r in range
    r = cls + m*random.randint(5,50)
    while not isprime(r) or math.gcd(r,G*a*d*q)!=1: r+=m
    k=d*q*r
    assert (p+k)%(4*G*a)==0 and k%4==3
    x=(p+k)//4; C=x//(G*a)
    # Jacobi identity
    lhs=J((-P*G)%k,k); rhs=-J(P%k,k)*J(G%p,p)
    tested+=1
    if lhs!=rhs: bad+=1; print("JACOBI FAIL",P,G,a,d,q,r); continue
    # root test: all primes of k split for -PG?
    if any(J((-P*G)%w,w)!=1 for w in factorint(k)): continue
    # root count mod Q and half split by (W/Q)
    Q=q*r; c=(-P*pow(4*G*a*a,-1,Q))%Q
    # count via CRT: count roots mod q and r
    if Q<=10**6:
        R=roots_mod(c,Q); 
        if len(R)==2**len(factorint(Q)): cnt_ok+=1
        s=sum(J(w,Q) for w in R)
        if s==0: half_ok+=1
    # choose W prime > k in root class mod k (search)
    ck=(-P*pow(4*G*a*a,-1,k))%k
    # find root mod k by CRT from prime roots (sympy sqrt_mod)
    from sympy.ntheory import sqrt_mod
    w0=sqrt_mod(ck,k)
    if w0 is None: continue
    W = w0 + k*random.randint(10,10**3)
    while not isprime(W): W+=k
    assert (P+4*G*(a*W)**2)%k==0
    u=a*W; v=Fr(C,W)
    if P==p: y=Fr(p*(x+G*u*u),k); z=p*(x+G*v*v)/k
    else: y=Fr(p*(x+p*G*u*u),k); z=(p*x+G*v*v)/k
    ok = (Fr(4,p)==Fr(1,x)+1/y+1/z) and y.denominator==1 and (W*W*z).denominator==1
    zint = z.denominator==1
    ok = ok and (zint == (C%W==0)) and ((C%W==0)==((p+k)%W==0))
    if not zint: ok = ok and z.denominator==W*W
    ident_ok+=ok; reached+=1
    if not ok: print('IDENT FAIL',P==p,G,a,d,q,r,W)
    # coordinates
    if P==p:
        N=(x//G+u*u); assert N%k==0; N//=k
        j=(x//G+u*u)//(k*u); V=j*k-u; e=Fr(x//G-u*V,k)
        cok = e.denominator==1 and 0<=e<u<V and ((e==0)==(C%W==0)) and e%a==0
    else:
        t=(1+4*G*u*u); assert t%k==0; t//=k
        j=x//(G*u); e=x//G-j*u; V=j*t-u
        cok = t%4==3 and 4*G*(u*V+t*e)==p*t+1 and 0<=e<u<V and ((e==0)==(C%W==0)) and e%a==0
    coord_ok+=cok
    big = (u>k) and (G*u*u*1000<p) and (G*k*u*1000<p)
    ucond+=big
    if big and not cok: print('COORD FAIL',P==p,G,a,d,q,r,W)
print(dict(tested=tested,jac_bad=bad,cnt_ok=cnt_ok,half_ok=half_ok,reached=reached,ucond=ucond,ident_ok=ident_ok,coord_ok=coord_ok))
```

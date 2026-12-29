# Hostile review of `notes/z127/SIGNED.md` @ `ae0af1a75` (Opus 5.5)

Reviewer: Claude Opus 5.5 (side agent z127-rsigned), independent of the Astra author. The diff `446540a69..ae0af1a75` holds only
the note (105 lines). It adds no scripts or data, so every number below was recomputed here.

**Verdict: ACCEPT-WITH-FIXES** (all fixes are expository or labelling; no mathematical error found).
**Triage: NULL** is acceptable as proposed. Optionally, it could be merged as half a line into the existing WILD4 FRONTIER §6 METHOD-CX line (see §6). STATUS delta: none (agree).
No CLAIMED proof, no major flaw.

## 1. What was checked, and how

* **By hand, line by line:** all of §1 (the payments I and II, the denominators, integrality of b, (2) and its discriminant
  identity), §2 (sign, ordering over orders, representations and markers, the proof of (3), the nonresidue step, the converse list (4), and the
  "why this order matters" bounds), and §3 (the root residues, the II exclusion, the parametrization (6), the three test equivalences, the mixed
  root, χ(L), forced reduction, the neighbour identities and the gcd argument).
* **Replay A (`rep.py`, single engine, exact integers):** this covers every prime `p≡1 (4)` with `29≤p≤8000` (496 primes) and every slot
  `p/4<n<p`. At each slot it tries every `T|n²` and both orders.
  * **Type II (17248 ordered splits, 50120 markers `q|b`).** Every V is <0. On each of the 8624 triples, the minimum of |V| over both orders and all
    markers is attained uniquely at `c<a, q=b`. All 394 short-range carries (`4V²≤p`) satisfy `k=f+4T<q` and
    `V=−4L²c³f·b/q`, with `χ(Lf)=−1`. For every p, the least P in list (4) equals the global Type II minimum whenever either
    is `≤√p/2`, and the list is empty exactly when that minimum exceeds the cutoff (258 primes with a non-empty list).
    No Type II slot has a square `f²−16pT`.
  * **Type I with square Δ (16441 slots).** Parametrization (6) is recovered every time. All three test equivalences hold.
    I-on-T always has `1<A<f−1` and f is never a prime power. `χ(L)=−1` throughout. Whenever test 1 or test 3 passes (410 and 120 passes), the packet is reduced.
    The neighbour identities `ff′=p²+4NA²` (or `+4NB²`) and `f+f′=4NA−2p` (or `4NB−2p`) hold in all 32882 cases, and no neighbour pair passes test 2 at both ends.
  * Zero failures. Runtime 17 s, under `ulimit -v 1000000`.
* **Replay B (`ex.py`):** every displayed example.
  * **3361:** the II triple `841, 974690, 28266010` satisfies the equation exactly. It has `b=10, k=39, V=−9782`, and `ℓ=11`, so `4ℓ=44>28.99`.
  * **The table rows** are prime. Their residues mod 840 are 289, 289 and 1, so all three lie in hard classes. Each is reduced with `3∤g`. Exactly one of the three tests passes at each row, as stated, and each
    resulting triple satisfies `4/p` exactly: `(8925, 2423316, 718291056700)`, `(17556, 5717404, 42886043211)`, `(19140, 12612765, 487693580)`.
  * **49037:** it is prime and `r=999>560`. The second test passes, and `839160, 12441, 170648589351240` is an exact solution.
* **Not checked:**
  * MINWIND §§6–7 themselves (rigidity and uniqueness of the reduced packet). I took them as cited inputs and checked only that the table
    hypotheses match MINWIND §7.1 (C, D squarefree; reduced; `r∤g`).
  * Any priority or literature search.
  * Primes above 8000, apart from the four examples.
  * WILD4 itself.

## 2. §1: correct

* `pn+T≡T(4U+1)` and `n+U≡(n/T)(n+T)` mod f, with `(Tn,f)=1`. Together these give (1) and the `U↔T` symmetry of II.
* The least denominator lies in `(p/4,3p/4]`, so `p∤n`. The split of `(fy−pn)(fz−pn)=(pn)²` is exhaustive.
* `Lc·b = (pn+dT)/(f)` up to the factor p in II, so `q|b ⇒ q|pn+dT`. Since `p²+fp+4dT=4(pn+dT)`, V is an integer, and
  `f²−16dT=(2k−f)²+16qV` is an identity. This matches WILD4 (13) when d=1.

## 3. §2, the least-carry theorem: correct, with two expository gaps

* **Sign.**
  * `f≤a+c≤ac+1≤n+1` gives `f≤(p+4)/3` and `b≤(p+4)/(3f)`. Also `p+f+4T=4Lcfb`, so the representative `f+4T` is `≡−p mod 4q` and hence `k≤f+4T`.
  * With `k<4q`, (5) follows.
  * The lower bound `(3p/(p+4)−1)Tf>0` gives `V<0` for every marker of every Type II triple. The bound is uniform, not asymptotic.
  * `a≠c` holds because `f≡3 (4)` forces `f≥3`.
* **Ordering.**
  * Proper divisors: `pT/b≥3pTf/(p+4)>(7/3)Tf≥f+4T`, using `f≥3, T≥1`.
  * Swapped order: `p/b≥(2Lc−1)f` and `a²−c²≥2c+1`. The inequality `(2Lc−1)L(2c+1)f>f+4Lc²` holds for all `L,c≥1, f≥3`; I re-derived it, and the binding case is `L=c=1,f=3` (9>7).
  * Non-squarefree representations keep T fixed and replace b by `b/m`. They therefore add no marker, and V depends only on `(T,q)`. The
    minimum is in fact **strict** (unique (T,q)); the replay confirms this.
* **(3).**
  * `p≥29` gives `3p/(p+4)−1>3/2`, hence `Tf<(2/3)|V|`, `f+4T<2|V|`, `q>p/(2|V|)≥√p>f+4T`, so `k=f+4T`.
  * Substitution then gives `V=−4T·4Lcfb/(4q)`.
  * The threshold p≥29 is exactly what is used (any p>20 works).
* **Converse (4).** `b=(p+f+4Lc²)/(4Lcf)` and `a=fb−c` give `4Lac−p=f`. Also `b>pLc²/P≥2Lc²√p`, so `a>c`, and `f+4T<P<b` makes the
  lift least. (L,c,f) coprimality is automatic from the congruence. The minimum statement is correct.
* **Gap 1 (nonresidue).** The proof shows only `χ(ac)=(ac/f)=(−c²/f)=−1`, and then asserts `χ(Lf)=χ(ac)`. The missing one-liner is
  `f≡4n mod p`, so `χ(f)=χ(L)χ(ac)`. The l=2 case via `p≡−f mod 8` is fine.
* **Gap 2 (wording).** §0's "Below `√p/2` the source label is forced" is opaque. It should say that the minimizing marker is q=b, the lift is `f+4T`,
  and (L,c,f) are read off from (4). The §0 clause "among all compatible markers of one triple" should say "Type II triple".
* **The "why this order matters" bounds** `L²c³f/2<|V|<6L²c³f` (with the Lc=1 exception) check out. The 3361 numbers check out
  (`9782` lies between 1261.5 and 15138, and the nonleast-lift price is 10092).
* **Substance (challenge).** Condition (4) is just the standard Type II parametrization `p=4Lcf·b−f−4Lc²` with bounded
  `(L,c,f)`. So the theorem says: *in the short range, the minimal signed Type II carry equals the minimal Type II parameter
  product `4L²c³f`*. It is an exact dictionary, and the carry gives no new handle on supply.
  * The lower bound `4ℓ` is weak: `ℓ≪p^{0.152}` unconditionally, and `ℓ≪log²p` under GRH.
  * This supports triage NULL. It also shows that any "short signed carry" route for Type II is literally "find a Type II solution with
    tiny ET parameters", which is worth one clause in WAVES.

## 4. §3, the owner transfer: correct

* **Roots.** `A≡3, B≡0 (4)`. For II, `p|A` or `p|B` with `A,B<f<3p` is impossible by residues mod 4, so II never has a square Δ.
* **(6).** `(A,B)|f` and `(A,B)²|4n²` give coprimality. Then `T=LR²|n²` with L squarefree gives `n=gLR`. The legs satisfy
  `4Cx(gDr−x)=p+A`. Direct payment needs `Dr²|gDr`, that is `r|g`, matching WILD4 §8 and MINWIND §6.
* **The three tests.** `4T=AB≡−A²` and `16NT=16n²≡p²` (mod f) give tests 1 and 2. Test 3 is `f|LR(g+R)`.
* **Mixed root.** A≥3, and `A=f−1` would force B=1, which is not 0 mod 4. So test 2 needs a nontrivial square root of 1, hence f has ≥2 prime factors.
* **χ(L).** `−CD≡(Dr/2x)²` mod f, then reciprocity. Correct.
* **Forced reduction.** `x>gDr/2⇒B>NA` and `r>2gCx⇒A>NB`, so `f>3(N+1)>(4N+1)/3`.
  **Gap 3:** "Also `f≥4√LR`, so `f>g+R`" needs a case split. If `g≤R`, AM–GM gives `f≥4√L R>2R≥g+R`. If `g>R`, then
  `f>3(g²L+1)>2g>g+R`. Neither bound alone suffices.
* **Neighbours.** I verified both the A-retaining and the B-retaining identities symbolically by hand (A case) and exhaustively in the replay
  (both cases). The gcd argument (`G>4N` versus `G|N+1`, with `(N,f)=1`) is right.
* **Table.** All rows check (see §1). The statement "only one passing among the three tests" is exact. I also checked WILD4 §8's *other* Type II
  test (J=1, split `t=Cx²`, i.e. `f|n+Cx²`): it fails at all three rows, so the rows remain singletons even with that fourth test.
* **Overlap with WILD4 §§7–11.**
  * Test 1 is exactly WILD4 Theorem E (15) in MINWIND coordinates, and the note says so ("only the first is WILD4's split").
  * Test 2, the complement order, is not covered by WILD4: E treats only `T=AB/4`. It is new.
  * Test 3 (II at split `T=LR²`) is **not** WILD4's J=1 II, which uses split `t=Cx²`. The replay shows the two tests disagree on 293 of
    16441 square-Δ slots at p≤8000 (WILD4-II passes 173 times, test 3 120 times).
  * §2's Type II sign/min theorem has no WILD4 counterpart. WILD4 treats Type I carries only, and its §7 "follow-up" asks for a minimized
    |U|, which §2 supplies for Type II only.
  * WILD4 §§9–11 (supply on constructed families) are not touched.
* **Noncentral caveat.** The 49037 example is a slot with n>p, and the note correctly makes no assertion inside n<p. Finite datum
  worth adding: for p≤8000 there are 2844 unreduced square-Δ slots with n<p, and **none** passes test 2. So "this does not apply
  to the second test" is so far witnessed only outside the ES slot range.

## 5. Labels, scope, screens

* **PROVED (elementary + QR)** is appropriate for §§1–3. The MINWIND §7 dependence is correctly flagged.
* The numerical claims (four examples, plus the 3361 control) have no label, and the commit contains no replay. They are exact substitutions, so a short replay block or a
  "CERTIFIED by exact substitution, single engine" tag is owed (AGENTS §3, labels).
* **Scope** (p≡1 (4), p≥29, cofactor markers, no ES/eventual-ES claim) is precise and matches what is proved.
* **Screens.** F1 (χ(Lf)=−1 and χ(CD)=−1 have no odd-square analogue) and F2 (coefficient 4) are correct. F3 and F4 are harmless.
* **"Review: none"** must be updated to cite this report.
* **Naming.** `SIGNED` collides with `Z60_SIGNED.md` and `SIGNED_ROOT_TRANSFER.md` in `git grep`. Cite it as `notes/z127/SIGNED.md`
  in every master-file pointer.

## 6. Required fixes (by location)

1. **§2 proof, nonresidue sentence:** add `f≡4n (mod p) ⇒ χ(f)=χ(L)χ(ac)`, so `χ(Lf)=χ(ac)=−1`.
2. **§3 "Where the first and third tests can occur":** replace "Also `f≥4√LR`, so `f>g+R`" with the two-case argument (§4 above).
3. **§0 Result:** say "Type II triple". Replace "the source label is forced" with "the minimizing marker is q=b with lift `f+4T`, and (L,c,f) is an entry of (4)".
4. **Finite examples (§2 3361 control, §3 table, 49037):** add a replay block or an explicit CERTIFIED-by-substitution label. The
   commit has no script. `ex.py` below can be reused.
5. **§3:** add one sentence noting that test 3 (II at `T=LR²`) differs from WILD4 §8's J=1 II at `t=Cx²`.
6. **§0 Review line:** cite this report.

Optional:
* Add to §2 one sentence of substance noting that (4) is the classical Type II parametrization, so the minimal carry is a re-encoding.
* Add the n<p null for unreduced test-2 slots (≤8000).

**Proposed WAVES line (orchestrator's choice):** "SIGNED (`notes/z127/SIGNED.md`, PROVED elementary, NULL): Type II carries are all negative;
the short-range minimum is the least Type II parameter product `4L²c³f≤√p/2`, at least 4ℓ. At a square-Δ direct packet, the complement-order I test
`f|A²−1` and II test `f|g+R` are exact; tests 1 and 3 force reduction. Opus xreview ACCEPT-WITH-FIXES."

## Appendix: replay scripts (run in `mktemp -d`, `ulimit -v 1000000`, `timeout 90 uv run --offline --no-project python`)

### `rep.py` (argument PMAX; run with 8000: 17 s, `bad 0`)
```python
import sys
from math import isqrt, gcd
from itertools import product
PMAX=int(sys.argv[1])
def isprime(m):
    if m<2: return False
    i=2
    while i*i<=m:
        if m%i==0: return False
        i+=1
    return True
def fac(m):
    d={};i=2
    while i*i<=m:
        while m%i==0: d[i]=d.get(i,0)+1; m//=i
        i+=1
    if m>1: d[m]=d.get(m,0)+1
    return d
def divs_from(fd):
    ds=[1]
    for pr,e in fd.items():
        ds=[x*pr**j for x in ds for j in range(e+1)]
    return ds
def sqfree_split(T):
    L=1;c=1
    for pr,e in fac(T).items():
        if e%2: L*=pr
        c*=pr**(e//2)
    return L,c
def chi(a,p): return pow(a%p,(p-1)//2,p)
stats=dict(p=0,II=0,markers=0,short=0,list_ok=0,sq=0,t1=0,t2=0,t3=0,neigh=0,minok=0,minstrict=0)
bad=[]
for p in range(29,PMAX+1,4):
    if not isprime(p): continue
    stats['p']+=1
    rt=isqrt(p)/2  # sqrt(p)/2 approx; use exact compare 4V^2<=p
    gmin=None
    for n in range(p//4+1,p):
        f=4*n-p
        nd=fac(n); n2={k:2*v for k,v in nd.items()}
        Ts=divs_from(n2)
        trip={}
        for T in Ts:
            U=n*n//T
            # Type II
            if (n+T)%f==0:
                stats['II']+=1
                L,c=sqfree_split(T); a=isqrt(U//L); assert L*a*a==U and L*a*c==n
                b=(a+c)//f; assert b*f==a+c
                for q in divs_from(fac(b)):
                    k=(-p)%(4*q)
                    num=k*(f-k)-4*p*T
                    assert num%(4*q)==0; V=num//(4*q)
                    stats['markers']+=1
                    if V>=0: bad.append(('Vnonneg',p,n,T,q,V))
                    key=frozenset((T,U))
                    trip.setdefault(key,[]).append((abs(V),c<a,q==b,T))
                    if 4*V*V<=p:
                        stats['short']+=1
                        if not (k==f+4*T and k<q and V==-4*L*L*c**3*f*(b//q)): bad.append(('eq3',p,n,T,q,V))
                        if chi(L*f,p)!=p-1: bad.append(('chiLf',p,n,T))
                    if gmin is None or abs(V)<gmin: gmin=abs(V)
            # Type I d=1 square discriminant
            Dl=f*f-16*T
            if Dl>=0 and isqrt(Dl)**2==Dl:
                stats['sq']+=1
                s=isqrt(Dl); A=(f-s)//2; B=(f+s)//2
                if A%4==0: A,B=B,A
                assert A%4==3 and B%4==0 and A*B==4*T and A+B==f
                assert gcd(A,B)==1
                D,r=sqfree_split(A); C,x=sqfree_split(B//4)
                L=C*D; R=r*x; assert T==L*R*R and n%(L*R)==0
                g=n//(L*R); N=g*g*L; assert U==N and p==4*g*L*R-A-B
                y=g*D*r-x; assert 4*C*x*y==p+A
                I_U=(4*U+1)%f==0; I_T=(4*T+1)%f==0; II=(n+T)%f==0
                assert I_U==((4*N+1)%f==0)
                assert I_T==((A*A-1)%f==0)==((p*p+4*N)%f==0)
                assert II==((g+R)%f==0)
                if I_T: assert 1<A<f-1 and len(fac(f))>1
                assert chi(L,p)==p-1
                red = (2*x<=g*D*r) and (r<=2*g*C*x)
                if (I_U or II) and not red: bad.append(('nored',p,n,T))
                stats.setdefault('unred',0); stats.setdefault('unredIT',0); stats.setdefault('WII',0); stats.setdefault('WIIeq',0)
                if not red: stats['unred']+=1; stats['unredIT']+=I_T
                W=(n+C*x*x)%f==0; stats['WII']+=W; stats['WIIeq']+=(W==II)
                stats['t1']+=I_U; stats['t2']+=I_T; stats['t3']+=II
                # neighbours
                for (A2,B2) in [(A,4*C*(g*D*r-x)**2),(D*(4*g*C*x-r)**2,B)]:
                    f2=A2+B2
                    if A2==A: assert f*f2==p*p+4*N*A*A and f+f2==4*N*A-2*p
                    else: assert f*f2==p*p+4*N*B*B and f+f2==4*N*B-2*p
                    stats['neigh']+=1
                    if (A*A-1)%f==0 and (A2*A2-1)%f2==0 and f2!=f: bad.append(('neigh',p,n,T))
            # II never square disc
            Dp=f*f-16*p*T
            if Dp>=0 and isqrt(Dp)**2==Dp: bad.append(('IIsq',p,n,T))
        for key,lst in trip.items():
            m=min(v[0] for v in lst)
            ach=[v for v in lst if v[0]==m]
            if all(v[1] and v[2] for v in ach): stats['minok']+=1
            else: bad.append(('min',p,n,lst))
            if len(ach)==1: stats['minstrict']+=1
    # list (4)
    ent=[]
    Lmax=isqrt(p)
    for L in range(1,Lmax+1):
        if any(L%(q*q)==0 for q in range(2,isqrt(L)+1)): continue
        c=1
        while 4*L*L*c**3*3<=isqrt(p)//2+1:
            f=3
            while True:
                P=4*L*L*c**3*f
                if 4*P*P>p: break
                if (p+f+4*L*c*c)%(4*L*c*f)==0: ent.append(P)
                f+=4
            c+=1
    if ent:
        if gmin!=min(ent): bad.append(('list',p,gmin,min(ent)))
        else: stats['list_ok']+=1
    elif gmin is not None and 4*gmin*gmin<=p: bad.append(('listempty',p,gmin))
print(stats); print('bad',len(bad),bad[:10])
```

### `ex.py`
```python
from fractions import Fraction as F
from math import isqrt
def isprime(m): return m>1 and all(m%i for i in range(2,isqrt(m)+1))
# 3361
p,n=3361,841; f=4*n-p; L,a,c=29,29,1; T,U=L*c*c,L*a*a
assert f==3 and (n+T)%f==0; b=(a+c)//f; y,z=p*(n+T)//f,p*(n+U)//f
assert F(4,p)==F(1,n)+F(1,y)+F(1,z) and y==p*L*c*b
k=(-p)%40; V=(k*(f-k)-4*p*T)//40; print('3361',b,k,V,y,z)
ell=next(l for l in range(2,p) if pow(l,(p-1)//2,p)==p-1); print('ell',ell,4*ell,p**.5/2)
for (p,g,C,D) in [(35569,25,17,7),(70009,28,11,19),(76441,116,5,11)]:
    r,x=3,1; A,B=D*r*r,4*C*x*x; f=A+B; L=C*D; R=r*x; N=g*g*L; n=g*L*R
    assert p==4*n-f and isprime(p) and n<p
    t=[(4*N+1)%f==0,(A*A-1)%f==0,(g+R)%f==0]
    red=2*x<=g*D*r and r<=2*g*C*x
    T,U=L*R*R,N
    sols=[]
    if t[0]: sols.append((n,(p*n+T)//f,(p*n+p*p*U)//f))
    if t[1]: sols.append((n,(p*n+U)//f,(p*n+p*p*T)//f))
    if t[2]: sols.append((n,p*(n+T)//f,p*(n+U)//f))
    for s in sols: assert F(4,p)==sum(F(1,v) for v in s)
    print(p,p%840,f,t,red,g%3,sols)
p,g,C,D,r,x=49037,1,1,3,999,280
A,B=D*r*r,4*C*x*x; f=A+B; L=C*D; R=r*x; N=g*g*L; n=g*L*R
print(isprime(p),f,n,p==4*n-f,(A*A-1)%f,(4*N+1)%f,(g+R)%f, r>2*g*C*x)
y,z=(p*n+N)//f,(p*n+p*p*L*R*R)//f; print(y,z,F(4,p)==F(1,n)+F(1,y)+F(1,z),(p*n+N)%f,(p*n+p*p*L*R*R)%f)
```

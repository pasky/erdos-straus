# Hostile cross-lab review (Opus B) of `notes/z126/WILD2.md` at 05299fa0e — §§5.1–5.5, arithmetic replay, §10

Result: §§5.1–5.5 and §10 hold up. The main deductions check out by hand, and every certified computation replays in a reviewer engine written from scratch. Fixes needed: wording, labels and the script's self-checks.   Label: Assessment
Scope: §0 (the lines touching §5/§10), §§5.1–5.5, §10, and the commands in §§5.2–5.4 plus `scripts/z126_wild2.py`. §§1–4 and §§6–9 are reviewed separately. I re-derived the parts of §§1–3 that §5 uses (see "Coverage"). Nothing here concerns ES itself. No CLAIMED proof, no major flaw.
Review: this file. Author: Astra. Reviewer: Opus (other lab).
Triage (proposed): agree with BARRIER-SCOPED (§5.1, §5.5) / METHOD-CX (§§5.2–5.3) / sharpness construction (§5.4). STATUS delta: none. At most one merged FRONTIER §6 line.

**Verdict: ACCEPT-WITH-FIXES** (all fixes minor; none changes a theorem).

## 1. Line-by-line checks (by hand)

**Inputs from §§1–3 used by §5 (re-derived).**
* Gram (1): det = 4gbd(kI−4gb²) − k = 4gabd − k = p. With U=(I,−2b,0) one gets (U,l)=0, (U,W)=−2b and Q(U)=I(kI−4gb²)=aI.
* The four rows of the table match the 2×2 minors, and the normal of U,W is (2b,I,0). Primitivity of U,W uses (I,2b)=1.
* (4) uses b≤t, through a≤b+t≤2t and k/p≤3.
* Cauchy step: n(V)² ≤ (N/p)Q(V), since Q*(n)=adj[n]/p.
* ND≥p for distinct primitive planes holds for prime p (adj G has rank 1 mod p, because p² ∤ det G).
* Tilted case: b/t ≥ 1/N − (N+1)/(2p). For p>4N² this gives t/b ≤ 8N²/(7N−1) ≤ 3N/2. Then H ≤ (1+1.5N)N ≤ 2N², and H ≥ p/N forces p ≤ 2N³. OK.
* (6) is correct: adj[(x,y,0)] = 4bd(gIx²−4gbxy+ky²) − x², and mI = g r² + a y².

**§5.1 (iff), necessity.**
* For p>2q³ the lemma puts the q-plane in the table. Odd determinant leaves ga or 4gIbd−1.
* Case ga=q: δ²|q forces δ=1. Then a=1 gives test 1 with g=q. I=1 gives a≡3 (4), hence (g,a)=(1,q), which is test 2.
* Case 4gIbd−1=q: this is invariant under (3).
  * A normalized Type I (a₀=1) would give p = 4g₀bd₀ − k ≤ q. Contradiction.
  * I₀=1 gives q·t = d₀(p+a₀) − t = pd₀ + b, which is test 3.

**§5.1, sufficiency.**
* Test 1: I | 4qb²+1 follows from t≡−b (I) and 4qbt≡1 (I). (I,2b)=1 holds. The leading minors k, q, p are positive.
* Test 3: a=(b+t)/d=(p+4gb²)/q is integral because 4gbd≡1 (q) and p≡−b/d (q). Then 4gbt=p+a and b+t=da. OK.
* All three constructions satisfy the §1 frame axioms: (W,Z)=4bd−4bd=0, U is primitive, and (W,U)=−2b is even.

**§5.2.**
* At 3361 the frame (1,2750,1,1,3,917) satisfies (2): k=307, gcd(3,917)=1, 4gIbd−1=11.
* Test 2: bt=843=3·281, and both b+t (844 and 284) are nonzero mod 11.
* Test 3: −b/d ∈ {10,7,8} while p≡6 (11).
* Test 1 loop: the bounds qbd≤p (after sorting b≤t; test 1 is symmetric in b,t) and k|44b²+1 are valid necessary conditions.
* 11 is the least quadratic nonresidue of 3361 (2,3,5,7 are residues), so §5.2 is a genuine "first nonresidue fails" instance.

**§5.3.**
* Price = min(I,a)/gcd(I,a) = min(I₀,a₀). The enumeration bound p/4 < X < p is exactly k>0 together with k<3p.
* The author's Selling step (e_j→−e_j, e_s→e_s+e_j for the other two indices) and its Gram update are correct.
* Vonorms (the 7 coset minima of an obtuse superbase) are isometry invariants, so "different signature ⇒ not the same lattice" is the direction actually used.
* Move (ii) as defined (any squareclass match among marks, both orientations) is a superset of marked chain transport (§2). That only strengthens the non-contact claim.
* The 455 example checks: the I=3 frame satisfies 5408=5403+5, and the Type II triple sums to 4/1801.

**§5.4.**
* g=b²−3, k=2b²−4b+1, and kI=(2b²+1)²−16b²=4b⁴−12b²+1=4gb²+1.
* 4gbt=pI+1. The normal (1,y,0) has r=1, so m=1 and N=4b−1.
* The cubic has no rational roots among ±1,±½,±¼. p(95)=3410689≡289 (840), and both p and N are prime.
* The bounds are 4q² < p < 2q³, so §5.1 does not apply, which is the intended point.
* Admissibility of b=95+840j: primes dividing 840 do not divide f(0); for any prime ℓ>4, f has at most 4 roots mod ℓ.

**§5.5.**
* The bounds (|r|, d, x, m ≪ 1; b ≍ N; t ≍ N²; I ≫ N; a ≪ N) follow from the §3 inequalities with p ≥ cN³. They do not use paying.
* (13): from 4gbt=pI+a, multiply by x and use Ix=2by+r.
* Derived (14) by hand:
  * pr² = aI(N+2x²) − 4a²bdy² − 4mb² − 2axr, using 4b²y²−r² = Ix(Ix−2r).
  * Multiplying by x and substituting Ix=2by+r gives (14) exactly.
* Disc/4 = (bN)² − 4bdxr(xpr−Na). OK.
* The a=1 inverse via divisors of pr+x and the I|a cubic p = 4g₀a₀bd((2by+r)/x)² − 4g₀b² − a₀ both check.

**§10.**
* (5) summed over N ≤ P^ρ gives P^{(7ρ−1)/2+o(1)}, which is o(P/log P) for ρ<3/7. In (5) the r-range does not hide a "+1" term: if √2N^{3/2}/√P < 1 there is no nonzero r.
* The I|a half of (5) (the a₀ bookkeeping) is not re-verified here; it belongs to the §3 complement.

## 2. Independent replay (reviewer engine, Appendix; `ulimit -v ≤ 1e6`, each run ≤ 30 s, one process, `mktemp -d`)

| claim | reviewer check | result |
|---|---|---|
| §5.1 iff, **without** the §3 lemma | All primes p≡1 (4), 50<p<9000, with every odd prime q satisfying 2q³<p (547 primes, 2197 pairs; two runs 50–1200 and 1200–9000). Reached set: every paying frame enumerated, every primitive plane found by a Cauchy-box search on all integer normals (x,y,z). Test set: tests 1–3 computed exactly. | **0 mismatches**. Over p<3000: 294 of 565 pairs hit. Over p<9000 all three tests fire, and each also fires as the sole test (386 / 7 / 19 times) |
| §3 lemma, tilted-case sanity | Sampled primes 1000–9000: tilted planes with 4N²<p on paying frames | none found (so z=0 and p≤2N³ hold vacuously; tilt branch not exercised empirically, see §5.5 row) |
| §5.2 | Full frame list at 3361 (33 frames), all planes of determinant ≤13 | The only 11-plane is on the unpaid (1,2750,1,1,3,917). The only paid 13-plane is (9,79,13,8,11,1), which is §4's second row at j=0. Own loops for tests 1–3: `[] [] []`. Author snippet: `[]` |
| §5.3 | Own enumeration (different loop order). Isometry test by **theta series** (vector counts Q≤120 after my own exact LLL), not vonorms. Marks via adjugate on explicit normals, with the swapped orientation built as its own Gram (and checked isometric) | 47 / 26 / 5 / 3. No price-3→paid contact. The I=3 set is closed. The two (I,a)=(53,3) frames contact each other and the price-5 frame (1,2254,1,41,5,11), consistent with the note's disclaimer. Author script output identical |
| §5.4 | Family identities for odd 5≤b<200, plus N not among the table rows of either orientation; b=95 numbers; own test loops at 379; rational roots; primes dividing 840 | all pass; tests `[] [] []`; author snippet `[] [] []`. 35 odd b<1200 give p,N both prime with p>4N² (first: 21, 35, 45, 95, …) |
| §5.5 | The (6)/(13)/(14)/discriminant identities, the quadratic inverse recovering Y=ay, and the I\|a cubic formula, on random frames (arbitrary positive p, not necessarily prime) and tilted normals | 2,815,785 (frame, normal) pairs, 453,285 of them in I\|a; all identities exact |
| §1 sign, used for fix F3 | For p<6000, 2q³<p: test 1 or 2 at a residue q | 0 cases (as predicted by (ga/p)=−1 with ga=q) |
| F2 row (bonus) | (1,69,1,2,1,35) at 241 | (69,482,33258), sums to 4/241 |

**Not checked:** §§1–4 and §§6–9 beyond the inputs listed in §1 above. The I|a branch of (5). Asymptotics with growing c. Whether the §5.5 tilts actually occur at a positive proportion (the note does not claim this). No priority search.

## 3. Critique and debate

1. **§5.1 is correct but undersells itself.** By §1's sign, tests 1 and 2 (both have ga=q) force (q/p)=−1. So for a **residue** q≡1 (4) with p>2q³, *no* lattice with a primitive q-plane carries any paying frame. For a residue q≡3 (4), only test 3 is available. This follows in one line and was confirmed empirically. It should be stated (F3), because it sharpens §10's "negative prime" sentence.
2. **Least nonresidue.** By Burgess (q ≪ p^{1/(4√e)+ε}) the bound 2q³<p holds for every large p. So §5.1 applies to the least nonresidue unconditionally for large p, whereas "whenever it meets the bounds" reads as a restriction. Optional remark (F3).
3. **§5.3 strength.** The closure statement holds inside a restricted move graph: same-lattice refits plus *marked* squareclass contact. It is a METHOD-CX and not an ES trap, and 1801 has 26 paying frames. The note says so. Fine.
4. **§5.4 conditionality.** "Conditional on Schinzel H if both p and N are to be prime" suggests p prime alone is unconditional. It is not: infinitely many primes of a cubic is Bunyakovsky, and the lemma needs prime p. Wording (F2).
5. **§5.5 statement wording.** "Count up to the integral isometries of marked frames, with the plane specified" is opaque. Say instead: the set of (oriented b≤t frame, tilted normal ±n) on determinant-p lattices with adj[n]=N has size O_c(1), each obtained from a quadratic in Y=ay (F4). The b≤t orientation is used through (4) and must be stated.
6. **§0 label line.** "§5.5 incl. quadratic reciprocity and the divisor bound" misattributes: QR is §1 and the divisor bound is (5)/§3. §5.5 is purely elementary. "CERTIFIED §§5.2–4 … no independent replay" is now outdated (F1).
7. **§10 phrasing.** "Costs P^((7ρ−1)/2)" should read "the number of p∈(P,2P] admitting a paying tilt with N≤P^ρ is ≪ P^{(7ρ−1)/2+o(1)}, by (5)". The ρ<3/7 conclusion inherits (5) from the separately reviewed §3 (F5).

## 4. Required fixes by location

* **F1 (§0 Label/Review):**
  * Move "quadratic reciprocity" to §1 and "divisor bound" to §3/(5). Mark §5.5 as elementary.
  * Change §§5.2–4 to "CERTIFIED, author engine + independent reviewer replay (REVIEW_WILD2_OPUSB)".
  * Fill in the Review line.
* **F2 (§5.4 ¶1):** "conditional on Bunyakovsky for infinitely many prime p, Schinzel H for p and N both prime". Optionally cite a few unconditional instances (b = 21, 35, 45, 95, …).
* **F3 (§5.1 last ¶ and §10 ¶2):**
  * Add the residue corollary (critique 1).
  * Replace "1 mod 4 negative prime" with "prime q≡1 (4) with (q/p)=−1", noting that the conclusion holds for every q≡1 (4).
  * Define "Type I at level q" as giving (qbd, qtd, pqbt).
  * Optional: the Burgess remark.
* **F4 (§5.5 statement):** clarify the counted object (critique 5) and the b≤t orientation.
* **F5 (§10):** use the quantitative form and name the dependence on (5).
* **F6 (`scripts/z126_wild2.py`):** assert the printed counts (47, 26, 5, 3), so the replay is self-verifying rather than read-off.

## Appendix: reviewer engine (run as `python -B ind.py {51 lo hi|51s|52|53|54|55}` under `uv run --offline --no-project`)

```python
# Independent reviewer replay for WILD2 §§5.1-5.5 (Opus B). Exact integers only.
from math import gcd, isqrt
from fractions import Fraction as F
import itertools, sys, time

def isprime(n):
    if n<2: return False
    for d in range(2,isqrt(n)+1):
        if n%d==0: return False
    return True

def divtab(n):
    D=[[] for _ in range(n+1)]
    for i in range(1,n+1):
        for m in range(i,n+1,i): D[m].append(i)
    return D

def frames(p,D):
    out=[]
    for X in range(p//4+1,p):
        k=4*X-p
        for d in D[X]:
            for g in D[X//d]:
                for b in D[X//(d*g)]:
                    a=X//(d*g*b)
                    num=4*g*b*b+a
                    if num%k: continue
                    I=num//k
                    if gcd(I,2*b)!=1: continue
                    t=d*a*I-b
                    if t<b: continue
                    out.append((b,t,g,d,I,a))
    return out

def gram(f,p):
    b,t,g,d,I,a=f
    k=(4*g*b*b+a)//I
    return [[k,2*g*b,0],[2*g*b,g*I,1],[0,1,4*b*d]]

def det3(G):
    return (G[0][0]*(G[1][1]*G[2][2]-G[1][2]*G[2][1])-G[0][1]*(G[1][0]*G[2][2]-G[1][2]*G[2][0])+G[0][2]*(G[1][0]*G[2][1]-G[1][1]*G[2][0]))

def adj(G):
    A=[[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r=[x for x in range(3) if x!=j]; c=[x for x in range(3) if x!=i]
            m=G[r[0]][c[0]]*G[r[1]][c[1]]-G[r[0]][c[1]]*G[r[1]][c[0]]
            A[i][j]=(-1)**(i+j)*m
    return A

def qf(A,n): return sum(n[i]*A[i][j]*n[j] for i in range(3) for j in range(3))

def check_frame(f,p):
    b,t,g,d,I,a=f
    G=gram(f,p); assert det3(G)==p
    k=G[0][0]
    assert 4*g*b*t==p*I+a and b+t==d*a*I and k*I==4*g*b*b+a and p==4*g*a*b*d-k
    # frame vectors: W=e3, U=I e1-2b e2, Z=W+2dU; check orthogonality etc.
    def ip(x,y): return sum(x[i]*G[i][j]*y[j] for i in range(3) for j in range(3))
    W=(0,0,1); U=(I,-2*b,0); l=(0,1,0); Z=tuple(W[i]+2*d*U[i] for i in range(3))
    assert ip(W,Z)==0 and ip(l,W)==1 and ip(l,Z)==1 and ip(U,l)==0 and ip(U,U)==a*I
    return G

def solution(f,p):
    b,t,g,d,I,a=f; de=gcd(I,a); g0,I0,a0,d0=g//de,I//de,a//de,d*de*de
    assert g%de==0
    if I0==1: s=(g0*b*t,p*g0*b*d0,p*g0*t*d0)
    elif a0==1: s=(g0*b*d0,g0*t*d0,p*g0*b*t)
    else: return None
    assert sum(F(1,x) for x in s)==F(4,p); return s

def planes_bruteforce(G,p,Nmax):
    """All primitive planes (normal n up to sign) with adj[n]<=Nmax, via Cauchy box."""
    A=adj(G); res={}
    R=[isqrt(Nmax*G[i][i]//p)+1 for i in range(3)]
    for x in range(-R[0],R[0]+1):
        for y in range(-R[1],R[1]+1):
            for z in range(-R[2],R[2]+1):
                n=(x,y,z)
                if n==(0,0,0) or gcd(gcd(x,y),z)!=1: continue
                if next(c for c in n if c)<0: continue
                N=qf(A,n)
                if N<=Nmax: res[n]=N
    return res

if __name__=='__main__':
    t0=time.time()
    part=sys.argv[1]
    if part=='51':  # empirical iff of §5.1 for small primes, no use of §3
        lo,hi=int(sys.argv[2]),int(sys.argv[3])
        D=divtab(hi); bad=0; tested=0; pairs=0
        for p in range(lo,hi):
            if p%4!=1 or not isprime(p): continue
            qs=[q for q in range(3,p) if isprime(q) and 2*q**3<p]
            if not qs: continue
            fr=frames(p,D); tested+=1
            reach=set()
            for f in fr:
                G=check_frame(f,p)
                if solution(f,p) is None: continue
                for n,N in planes_bruteforce(G,p,max(qs)).items():
                    if N in qs: reach.add(N)
            tests=set()
            for q in qs:
                ok1=any((4*q*b*b+1)%(4*q*b*d-p)==0 and ((4*q*b*b+1)//(4*q*b*d-p))*d-b>0
                        for b in range(1,p//q+1) for d in range(1,p//(q*b)+1) if 4*q*b*d>p)
                ok2=(p+q)%4==0 and any(((p+q)//4)%b==0 and (b+(p+q)//4//b)%q==0 for b in range(1,isqrt((p+q)//4)+1))
                ok3=(q+1)%4==0 and any(((q+1)//4)%(b*d)==0 and (p*d+b)%q==0 for b in range(1,q) for d in range(1,q))
                if ok1 or ok2 or ok3: tests.add(q)
            pairs+=len(qs)
            HIT=globals().setdefault('HIT',[0]); HIT[0]+=len(tests)
            if reach!=tests: bad+=1; print('MISMATCH',p,sorted(reach),sorted(tests))
        print('5.1 iff: primes',tested,'(p,q) pairs',pairs,'mismatches',bad,'hits',HIT[0],'time %.1f'%(time.time()-t0))
    if part=='51s':  # sanity: how many (p,q) reached; and the threshold matters
        D=divtab(9000); hits=0; tot=0; viol=[]
        for p in [p for p in range(1000,9000) if p%4==1 and isprime(p)][::7]:
            fr=frames(p,D)
            for f in fr:
                G=gram(f,p)
                if solution(f,p) is None: continue
                for n,N in planes_bruteforce(G,p,isqrt(p//4)).items():
                    # tilted? normal (x,y,z) relative to table rows
                    b,t,g,d,I,a=f; x,y,z=n
                    rows={(0,0,1),(1,0,0),(0,1,0)}
                    gg=gcd(2*b,I); rr=(2*b//gg,I//gg,0)
                    if n in rows or n==rr: continue
                    if 4*N*N<p:
                        assert z==0, (p,f,n,N)
                        assert p<=2*N**3, ('lemma3 violated',p,f,n,N)
                        viol.append((p,N,f,n))
        print('tilted planes with p>4N^2 on paying frames (sampled primes):',len(viol)); print(viol[:5])
    if part=='52':
        p,q=3361,11; D=divtab(p); fr=frames(p,D)
        f=(1,2750,1,1,3,917); assert f in fr; G=check_frame(f,p)
        assert adj(G)[0][0]==11 and solution(f,p) is None
        reach={}
        for f in fr:
            G=gram(f,p)
            for n,N in planes_bruteforce(G,p,13).items():
                reach.setdefault(N,[]).append((f,solution(f,p) is not None))
        print('3361: frames',len(fr),'paid frames with 11-plane:',[x for x in reach.get(11,[]) if x[1]],
              'all frames with 11-plane:',[x[0] for x in reach.get(11,[])])
        print('  paid frames with 13-plane:',[x[0] for x in reach.get(13,[]) if x[1]])
        # legendre symbols
        print('  least nonresidue:',next(q for q in range(2,p) if pow(q,(p-1)//2,p)==p-1))
    if part=='53':
        p=1801; D=divtab(p); fr=frames(p,D)
        def lll(G):
            # exact Gram LLL (delta=3/4) on 3x3, returns reduced Gram
            B=[[1 if i==j else 0 for j in range(3)] for i in range(3)]
            def ip(u,v): return sum(u[i]*G[i][j]*v[j] for i in range(3) for j in range(3))
            k=1
            while k<3:
                # Gram-Schmidt
                mu=[[F(0)]*3 for _ in range(3)]; bs=[F(0)]*3
                for i in range(3):
                    bs[i]=F(ip(B[i],B[i]))
                    for j in range(i):
                        mu[i][j]=(F(ip(B[i],B[j]))-sum(mu[j][l]*mu[i][l]*bs[l] for l in range(j)))/bs[j]
                        bs[i]-=mu[i][j]**2*bs[j]
                for j in range(k-1,-1,-1):
                    q=round(mu[k][j])
                    if q:
                        B[k]=[B[k][i]-q*B[j][i] for i in range(3)]
                        mu=[[F(0)]*3 for _ in range(3)]; bs=[F(0)]*3
                        for i in range(3):
                            bs[i]=F(ip(B[i],B[i]))
                            for jj in range(i):
                                mu[i][jj]=(F(ip(B[i],B[jj]))-sum(mu[jj][l]*mu[i][l]*bs[l] for l in range(jj)))/bs[jj]
                                bs[i]-=mu[i][jj]**2*bs[jj]
                if bs[k]>=(F(3,4)-mu[k][k-1]**2)*bs[k-1]: k+=1
                else: B[k],B[k-1]=B[k-1],B[k]; k=max(k-1,1)
            return [[ip(B[i],B[j]) for j in range(3)] for i in range(3)]
        def theta(G,Bd):
            Gr=lll(G); assert det3(Gr)==p; A=adj(Gr)
            R=[isqrt(Bd*A[i][i]//p)+1 for i in range(3)]
            cnt=[0]*(Bd+1)
            for x in range(-R[0],R[0]+1):
                for y in range(-R[1],R[1]+1):
                    for z in range(-R[2],R[2]+1):
                        v=(x,y,z); Q=sum(v[i]*Gr[i][j]*v[j] for i in range(3) for j in range(3))
                        if Q<=Bd: cnt[Q]+=1
            return tuple(cnt)
        def swapped(f):
            b,t,g,d,I,a=f; return (t,b,g,d,I,a)
        TH={}; marks={}
        for f in fr:
            check_frame(f,p); G=gram(f,p); TH[f]=theta(G,120)
            fs=swapped(f); Gs=gram(fs,p); assert det3(Gs)==p and Gs[0][0]*fs[4]==4*fs[2]*fs[0]**2+fs[5]
            assert theta(Gs,120)==TH[f], ('swap not isometric?',f)
            m=set()
            for ff,GG in ((f,G),(fs,Gs)):
                A=adj(GG); b,t,g,d,I,a=ff
                for n in ((0,0,1),(1,0,0),(0,1,0),(2*b,I,0)): m.add(qf(A,n))
            marks[f]=m
        price={f:min(f[4],f[5])//gcd(f[4],f[5]) for f in fr}
        paid={f for f in fr if price[f]==1}; three={f for f in fr if price[f]==3}; thin={f for f in three if f[4]==3}
        print('frames',len(fr),'paid',len(paid),'price3',len(three),'thin',len(thin),'prices',sorted(set(price.values())))
        classes=len(set(TH.values())); print('distinct theta(<=120) classes',classes)
        def sq(n): return isqrt(n)**2==n
        def contact(f,h): return TH[f]==TH[h] or any(sq(x*y) for x in marks[f] for y in marks[h])
        print('price3->paid contacts:',[(f,h) for f in three for h in paid if contact(f,h)])
        print('thin->outside contacts:',[(f,h) for f in thin for h in fr if h not in thin and contact(f,h)])
        print('nonthin price3 contacts to anything:',[(f,h) for f in three-thin for h in fr if h!=f and contact(f,h)])
        print('same-theta pairs:',[(f,h) for f in fr for h in fr if f<h and TH[f]==TH[h]])
        print('marks thin:',{f:sorted(marks[f]) for f in sorted(thin)})
        # §5.3 resplit example
        f=(1,104,13,7,3,5); h=(1,455,1,24,1,19); assert f in fr and h in fr
        print('455 example:', f[2]*f[5]*f[0]*f[3], solution(h,p))
        print('time %.1f'%(time.time()-t0))
    if part=='54':
        for b in range(5,200,2):
            y=b+2; I=1+2*b*y; g=I-y*y; k=4*b*b-2*b*y+1; d=a=1; t=I-b; p=4*g*b-k
            assert g==b*b-3 and p==4*b**3-2*b*b-8*b-1 and k*I==4*g*b*b+1 and gcd(I,2*b)==1
            f=(b,t,g,d,I,a); G=check_frame(f,p); A=adj(G)
            n=(1,y,0); N=qf(A,n); assert N==4*b-1
            rows=[qf(A,(0,0,1)),qf(A,(1,0,0)),qf(A,(0,1,0)),qf(A,(2*b,I,0))]
            fs=(t,b,g,d,I,a); As=adj(gram(fs,p)); rows+= [qf(As,(1,0,0)),qf(As,(0,1,0))]
            assert N not in rows and solution(f,p)
        b=95; y=97; I=1+2*b*y; g=b*b-3; t=I-b; p=4*b**3-2*b*b-8*b-1; q=4*b-1
        assert (p,q,g,t)==(3410689,379,9022,18336) and isprime(p) and isprime(q) and p%840==289 and p>4*q*q and p<2*q**3
        print('5.4 sol',solution((b,t,g,1,I,1),p), 'p mod 840',p%840)
        # tests at q=379: own loops (outer d), and full test1 with t>0
        T1=[(bb,dd) for dd in range(1,p//q+1) for bb in range(1,p//(q*dd)+1) if 4*q*bb*dd>p and (4*q*bb*bb+1)%(4*q*bb*dd-p)==0]
        n=(p+q)//4; T2=[bb for bb in range(1,n+1) if bb*bb<=n and n%bb==0 and (bb+n//bb)%q==0]
        T3=[(bb,dd) for bb in range(1,96) for dd in range(1,96) if 95%(bb*dd)==0 and (p*dd+bb)%q==0]
        print('5.4 tests at 379:',T1,T2,T3, (p+q)%4)
        # admissibility of b=95+840j for p(b)*N(b)
        for l in (2,3,5,7): assert (p*q)%l
        print('cubic rational roots?',[r for r in (F(1),F(-1),F(1,2),F(-1,2),F(1,4),F(-1,4)) if 4*r**3-2*r*r-8*r-1==0])
        # 5.2 tests at 3361,q=11 by own loops
        p,q=3361,11
        T1=[(bb,dd) for dd in range(1,p//q+1) for bb in range(1,p//(q*dd)+1) if 4*q*bb*dd>p and (4*q*bb*bb+1)%(4*q*bb*dd-p)==0]
        n=(p+q)//4; T2=[bb for bb in range(1,isqrt(n)+1) if n%bb==0 and (bb+n//bb)%q==0]
        T3=[(bb,dd) for bb in range(1,4) for dd in range(1,4) if 3%(bb*dd)==0 and (p*dd+bb)%q==0]
        print('5.2 tests at 11:',T1,T2,T3)
        # F2 row example at 241
        print('241:',solution((1,69,1,2,1,35),241))
    if part=='55':
        import random; random.seed(1); cnt=0; inv=0
        for _ in range(4000):
            b=random.randint(1,60); g=random.randint(1,60); a=random.randint(1,40); d=random.randint(1,4)
            num=4*g*b*b+a
            Is=[I for I in range(1,min(num,4000)+1) if num%I==0 and gcd(I,2*b)==1]
            for I in Is:
                k=num//I; p=4*g*a*b*d-k; t=d*a*I-b
                if p<=0 or t<b: continue
                f=(b,t,g,d,I,a); G=check_frame(f,p); A=adj(G)
                for x in range(1,6):
                    for y in range(-30,31):
                        r=I*x-2*b*y
                        if y==0 or r==0 or gcd(x,y)!=1: continue
                        N=qf(A,(x,y,0)); m=(N+x*x)//(4*b*d)
                        assert (N+x*x)%(4*b*d)==0 and m*I==g*r*r+a*y*y
                        assert (p*r+a*x)%b==0                       # (13)
                        Y=a*y
                        assert 4*b*d*x*Y*Y-2*b*(N+2*x*x)*Y+x*(p*r*r+4*m*b*b)-N*a*r==0   # (14)
                        Dq=(b*N)**2-4*b*d*x*r*(x*p*r-N*a)
                        assert Dq==(b*(N+2*x*x))**2-4*b*d*x*(x*(p*r*r+4*m*b*b)-N*a*r)
                        # inverse: from (x,r,d,m,a,N,p) recover y
                        s=isqrt(Dq); assert s*s==Dq
                        roots=[F(b*(N+2*x*x)+e*s,4*b*d*x) for e in (1,-1)]
                        assert F(Y) in roots
                        # I|a branch cubic formula
                        if a%I==0:
                            g0,a0=g//I,a//I; assert g%I==0
                            assert m==g0*r*r+a0*y*y and p==F(4*g0*a0*b*d*(2*b*y+r)**2,x*x)-4*g0*b*b-a0
                            inv+=1
                        cnt+=1
        print('5.5 identities checked on',cnt,'(frame,tilted normal) pairs; I|a cases',inv)
```

The one-off checks (the per-test firing counts, the residue-q check and the b<1200 family scan) were short inline `uv` snippets whose logic is the same as `ind.py 51`/`54`.

# Independent hostile review (Opus, lane B): z129 WILD at bb68117c0

Reviewed: `git show bb68117c0:notes/z129/WILD.md` (108 lines), with emphasis on the supplementary diff
`f60bb55fe..bb68117c0` (§0 Result/Label/Scope for §4 and the new §4, §§4.1–4.2). The diff touches only the note: no
scripts or data were committed by the lane. §§1–3 (from f60bb55fe) were also re-derived because no earlier review of
them exists in `data/z129/xreview/`. Author: Astra. Reviewer: Opus 5.5, other lab.

**Verdict: ACCEPT-WITH-FIXES** (minor fixes to form and statement; no mathematical gap found).
**Triage: BARRIER-SCOPED** (agree), **STATUS delta: none** (agree). No CLAIMED proof or disproof of ES. Nothing here
bears on ES itself.

## 1. What I checked line by line (hand)

### §1 setup
* At h=1, (1) is NF1 Type II: with C=acd and b=(pc+a)/m, 4abcd=pc+a+b. I re-derived 4/p = 1/(abd)+1/(pacd)+1/(pbcd).
  The identity does not need gcd(a,c)=1. So §1's relaxation (non-coprime splits allowed) contains NF1 Type II at h=1 ✓.
* The sign: for t|C, m≡−1 mod t, and m≡3 mod 4 give (t/m)=1 by reciprocity (and by the supplement at t=2, where 8|m+1).
  So (p/m)=(−1/m)=−1, and (p/m)=(m/p) since p≡1 mod 4 ✓.
* The existence of a minimum at m∈{ℓ,3ℓ} with χ(3)=1 for p≡1 mod 840 ✓. The price is <m≤3ℓ ✓.

### §2 count (3)
* I checked all five displayed identities (Jc=Na+e, J′a=Nhc+e, JJ′=N²h+4de², fJ=4a²d+h, fJ′=4hc²d+1) symbolically
  (sympy, all residuals 0). Positivity of J and J′ ✓.
* The a≤hc branch: ade≤(2/3)Nh from 4acd−1≥3acd ✓. The product f·(HJ)·(Hde)²·(ae)≪H³(ade)³≤H⁶N³=B⁵ holds when a²d≥h ✓.
  Each of the four small-factor reconstructions closes:
  * HJ small: factor 4ade=Nh+J, then c, then f.
  * Hde small: factor JJ′, then a from J, then c.
  * f small: factor Nf+1; then h lies in one class mod f because (c,f)=1; then e.
  * ae small: J|Na+e; the h-count is 1+H(4ae,N)/(4ae); then d.

  Each costs ≪(B+H)N^{o(1)}. The exceptional a²d<h case costs O(H²log H)≤B because H^{4/5}≤N^{3/5} ✓.
* The a>hc branch: cde≤(2/3)N ✓, and f·J′·(de)²·(ce)≪H(cde)³ ✓. All four reconstructions close with h fixed ✓.
  Summing over h gives H·(HN³)^{1/5}=B ✓.
* "Polynomially bounded / uniform in T" (the count is over all f) ✓. Computational check: see §2 below.

### §3 profile
* With p≡1 at all prime powers ≤max(T,840) away from ℓ, we get χ(m)=(−1)^k for m=ℓ^k f ✓.
* Mod f, either test becomes a+hc≡0 after renaming ✓. Mod N it fixes p's class, because c is a unit mod ℓ ✓.
* The excluded fraction is ≪H^{6/5}ℓ^{−2/5+o(1)}=ℓ^{−6ε/5+o(1)}→0. The k≥2 terms are smaller ✓.
* ★ at a fresh prime r≡3 mod 4 with p≡−1 mod r ✓. The least nonresidue is ℓ, because every q<ℓ has (q/p)=(p/q)=1 ✓.
* Nit: "fixes g or its inverse … since h<ℓ" is muddled. Each tuple fixes p mod N for each orientation, so at most 2
  classes per tuple. The condition h<ℓ is not needed: if ℓ|h, the test is insoluble anyway.

### §4.1 arithmetic of m=(p+55)/8 (the progression p≡1 (3360), 8 (11), −1 (19))
* m≡3 mod 4, 2 mod 5, 1 mod 11, 1 mod 3, and 7|m ✓.
* λ(m)=+1 ✓.
* χ(m)=(p/m)=(−55/m)=(−1)(−1)(−1)=−1 ✓.
* (m+1,55)=1 ✓.
* ★ holds by 19 ✓.
* The λ-negative primes of M are exactly 2, 11 and 19, and m is a unit at all three ✓. (λ(3)=λ(7)=+1, λ(11)=λ(19)=λ(2)=−1.)
* **Rigidity lemma.**
  * D|Ax−By with Ax≠By gives max(x,y)≥D/max(A,B).
  * Eliminating the larger coordinate gives D | 4dBy²−AL₀ (or the x-version) without inverting A mod D ✓.
  * If that integer is nonzero, D≪d·min², hence D³≪d(xy)²≤(4dxy)² ✓. This is valid for composite D ✓.
* **Min = 55.**
  * Direction 1 is (A,B)=(h,55): 220dy²−h≠0 by size (h≤55<220), and 4dhx²−55 is odd ✓.
  * Direction 2 is (1,55h): 220dhy²−1 is odd. 4dx²=55h is impossible because d,x | m+1 and (m+1,55)=1 ✓.
  * Alignment in direction 1 is ha=55c. It forces 55|h because (a,55)=1. No coprimality of (a,c) is needed ✓.
  * Alignment in direction 2 forces 55|a, which is impossible ✓.
* **(5).** D=gcd(m,r), p≡−55 mod D, L₀∈{1,−55}. The integers are odd for L₀=1 and positive for L₀=−55 ✓.
  * Alignment x=55y with (x,y)=1 gives y=1, r|p+55, r≡−L mod 220, r odd, so r|m ✓.
  * λ(−1)=λ(19)=−1, and λ(−p)=λ(19)=−1 since p≡1 mod 20 ✓. r≠1 since 1≢−L mod 220 ✓.
  * (4) is exactly NF1 (`notes/z113/TRYHARD.md` §2), Type II Q=4acd−1 and Type I Q=4acd−p with coprime (a,c). So
    "every actual Type I or II payment" is correctly covered, including both triples per solution ✓.
* Consequence for r≤p^{3/2−δ}: gcd≫p^{1−δ/2} versus (5)≪p^{1−2δ/3} ✓.
* **Multiplicity.** t|W with W a product of primes ≡1 mod 220 leaves the class of m/t mod 4, 5 and 11 unchanged. The
  sign, the min-55 argument and (m/t+1,55)=1 all carry over, and gcd(r,m/t)≤gcd(r,m) ✓.

### §4.2 sieve (compared with z126 WILD §7, the "cited proof")
* **Lower-bound setup.**
  * The dimension is 1/2, with density 1/(l−1) on λ-negative l∤M ✓.
  * Each sieve divisor gives a reduced class, because 5 and 11 divide M ✓.
  * BV gives level X^{1/2−η/2} ✓.
* **Semilinear lower bound.**
  * The lower function is f(s)=2√(e^γ/(πs))·asinh√(s−1) on 1≤s≤3. At s=(1−η)/(1−2η)≈1+η this is ≍√η ✓.
  * The main term X·V(z)/(φ(M)log X)≍_M X/(log X)^{3/2} ✓.
* **The parity tail.**
  * λ(m)=1 and z³>m leave 0 or 2 λ-negative factors ✓.
  * w≤m/z²≤X^{2η} ✓.
  * The upper sieve on (t, 8wut−55) is ≪X/(wu log²X)∏(1+C/l) ✓.
  * The u-sum is O(η) and the w-sum is O(√(η log X)) by the λ-positive Euler product ✓.
  * The tail is O(η^{3/2}X/(log X)^{3/2}) ✓.
* **Two form slips relative to z126 §7** (fixes F3 and F4 below).
  * (a) The tail bound is *absolute* (the progression was dropped), while the main term is ≫_M. So η must be chosen
    small **in terms of M** (hence of J). z126 says this explicitly ("ε small in terms of M₀"). z129 says only "η
    sufficiently small and fixed".
  * (b) "u in (z,X/z]" together with "X/(wu) exceeds z" only holds using u≤t, i.e. u≤√(m/w). The superset range is fine
    for the Mertens sum. The case u=t (u²|m) is trivially O(X^{1/2+3η}) but not mentioned.

  Neither slip is a gap.

## 2. Independent computations (replayed; scratch `mktemp -d`, uv offline + sympy 1.14, ulimit -v 2 GB, each <90 s, one process)

| check | scope | result |
|---|---|---|
| §2 identities | symbolic | all 5 residuals 0 |
| §2 completeness/boundedness | (N,H)∈{(11,2),(19,3),(43,3),(121,2),(343,2)} | the J/J′-enumeration of (2) (branches a≤hc via ade≤2Nh/3, a>hc via cde≤2N/3) equals brute force over f≤3·max f+50. Counts are 23, 52, 74, 21, 115 against B=9.7…76.3, consistent with N^{o(1)}B |
| §4 min = 55 | all 743 progression primes p<2.11·10⁹ (k<3000; λ-condition **not** imposed) | min over both directions and all splits is exactly 55 in every case, attained only in direction 1 with a=c. This confirms that the min-55 claim does not need λ, even at small m |
| multiplicity | 25 primes with p≡−55 mod 661·881 | all four levels m/t, t|661·881, are signed and ≡3 mod 4, with exact min 55 |
| alignment necessity | progression primes, k<1500 | 222 λ-positive primes: **0** have a divisor r|m with r≡−1 or −p mod 220. 19 of 162 λ-negative controls have one, and each is a genuine Type II label (x,y)=(55,1). Example: p=3279361, r=1099 | m, d=5, gcd(r,m)=r≫r^{2/3}. **So the λ-support hypothesis is load-bearing and necessary for (5)** |
| (5), multiples of divisors | 8 primes near 1.41·10⁹ (4 λ-positive), r=D·k with D|m, D≥200, k≤40, both types | no NF1 label at all (vacuous but consistent) |
| (5), all small labels | 5 primes near 1.41·10⁹ (2 λ-positive), all r<6·10⁴, both types (265–463 labels per p) | max gcd(r,m)³/(r+L)² = 0.403 (r=539=7²·11, g=49) |

**Not checked.**
* Neither sieve theorem was numerically tested: such tests are infeasible and the inputs are classical.
* The §3 excluded-fraction bound was not tested at ℓ large enough to bite.
* There was no test of (5) at r≫p, and no Lean.
* §2's (3) was checked for completeness of the reconstruction only, not for the exponent.

## 3. Debate and challenge on substance and scope

1. **§4 is weaker than its title suggests.**
   * At every prime in §4's population, ★ holds via p≡−1 (19). So the *signed level 19 has price 1*, and the global
     price minimum is 1.
   * m=(p+55)/8 is a selected level of order p with local (per-level) minimum 55. It is in no sense a minimum among
     levels, and the note does say "No minimality among different m".
   * What is blocked is only a transfer rule of the form "from a given cheap level, retain a large divisor of it in a
     paid label r≤p^{3/2−δ}".
   * §0's "Not the global price minimum" is correct but too soft. It should say explicitly that the global minimum is 1
     at these primes (F1).
2. **The lemma is generic.** It applies to any level m|p+K with K bounded. The only escape is the alignment r|p+K,
   r≡−L mod 4K, and the λ-support blocks exactly that. So §4 is a soft rigidity observation plus a standard
   half-dimensional sieve. That makes it a METHOD-CX-grade scoped barrier, not a broad one. BARRIER-SCOPED is acceptable.
   Merge it into one FRONTIER §6 line with §§1–3, next to the z86 WILD §4 line (same mechanism: soluble hard primes with
   a prescribed least nonresidue defeat a finite search).
3. **The λ-condition** is stated in §4.1 but **missing from the §4 Theorem statement and from §0 Result (§4)**. My
   control census shows (5) is false without it (F2).
4. The scope statements otherwise hold:
   * "silent on r much larger than p^{3/2}" is right, and it matters: NF1 Type I mirrored triples can have c≈p²/4.
   * "This constructs adverse primes, not an averaged claim" ✓.
   * The Remaining question is correctly left open.
5. Label "PROVED (… BV, lower semilinear and upper-bound sieves)" is acceptable as PROVED rel. classical theorems. The
   semilinear sieve should be cited by name rather than "as in the cited proof" (F4).

## 4. Required fixes (by location)

* **F1 (§0 Result (§4) and Scope).**
  * "with their common multiple m" is wrong wording. gcd(m,r) is a common *divisor*; m is the selected level. Rephrase,
    e.g. "the overlap gcd(m,r) of any Type I/II label r with the selected level m satisfies ≪(r+L)^{2/3}≤(p+r)^{2/3}".
  * Add: "At these primes level 19 has price 1 (★), so the global price minimum is 1. The levels m are selected, not
    minimal."
* **F2 (§0 Result (§4) and the §4 Theorem).** State the hypotheses in the theorem:
  * the progression mod lcm(32,840)·11·19;
  * every prime factor of m is λ-positive, λ=(−5/·);
  * for the multiplicity version, p≡−55 mod W.

  Note in one clause that (5) fails without the λ-support (aligned Type II labels r|m, e.g. p=3279361, r=1099).
* **F3 (§4.2, last part).**
  * Say that η is chosen small in terms of M (hence J), since the tail bound is absolute and the main term is ≫_M.
  * Restrict the length claim to u≤t (u≤√(m/w)), and dismiss u=t in one clause.
* **F4 (§0 Label / §4.2).** Name the inputs:
  * PROVED rel. Bombieri–Vinogradov and Iwaniec's semilinear (κ=1/2) lower-bound sieve, e.g. Friedlander–Iwaniec,
    *Opera de Cribro* ch. 14, with f(s)=2√(e^γ/(πs)) asinh√(s−1);
  * a dimension-2 upper-bound sieve (Selberg or β).
* **F5 (minor, §3).**
  * Replace "fixes g or its inverse … since h<ℓ" with "each tuple fixes p mod N for each orientation (≤2 classes)".
  * §0 line 1: "hard" → "in the six Mordell classes".
* Optional: give an explicit constant in (5). The data so far give a maximum of 0.40 for g³/(r+L)².

## Appendix: replay scripts (verbatim; run `uv run --offline --no-project --with sympy python <file> …`)
Invocations: `s2.py`; `s4.py min 3000`; `s4.py align 1500`; `s4.py gcd 2000 2040 40`;
`s4.py small <k> <k+1> 60000` for the k of p∈{1417590721,1425315361} and the k range 2000–2016; `s5.py`.
SHA-256: s2 0ce0c775…, s4 9b58ef11…, s5 96d26f52….

### s2.py
```python
import sympy as sp, math
a,c,d,e,h,N=sp.symbols('a c d e h N',positive=True)
f=(a+h*c)/e
cons=4*a*c*d-(N*f+1)  # =0 on solutions; express identities modulo this
J=4*a*d*e-N*h; Jp=4*c*d*e-N
# solve N from constraint
Nsol=sp.solve(sp.Eq(4*a*c*d,N*f+1),N)[0]
ids=[J*c-(N*a+e), Jp*a-(N*h*c+e), J*Jp-(N**2*h+4*d*e**2), f*J-(4*a**2*d+h), f*Jp-(4*h*c**2*d+1)]
print([sp.simplify(x.subs(N,Nsol)) for x in ids])
# completeness: enumerate tuples via J-parametrisation vs brute over f
def viaJ(N,H):
    S=set()
    for hh in range(1,H+1):
        # case a<=h c : a d e <= N h *2/3
        L=(2*N*hh)//3
        for A in range(1,L+1):
            for D in range(1,L//A+1):
                for E in range(1,L//(A*D)+1):
                    JJ=4*A*D*E-N*hh
                    if JJ<=0 or (N*A+E)%JJ: continue
                    C=(N*A+E)//JJ
                    if A>hh*C: continue
                    if (4*A*C*D-1)%N: continue
                    F=(4*A*C*D-1)//N
                    if E*F==A+hh*C: S.add((A,C,D,E,F,hh))
        L=(2*N)//3
        for C in range(1,L+1):
            for D in range(1,L//C+1):
                for E in range(1,L//(C*D)+1):
                    JJ=4*C*D*E-N
                    if JJ<=0 or (N*hh*C+E)%JJ: continue
                    A=(N*hh*C+E)//JJ
                    if A<=hh*C: continue
                    if (4*A*C*D-1)%N: continue
                    F=(4*A*C*D-1)//N
                    if E*F==A+hh*C: S.add((A,C,D,E,F,hh))
    return S
def brute(N,H,Fmax):
    S=set()
    for F in range(1,Fmax+1):
        n=N*F+1
        if n%4: continue
        C4=n//4
        for A in sp.divisors(C4):
            for C in sp.divisors(C4//A):
                D=C4//(A*C)
                for hh in range(1,H+1):
                    if (A+hh*C)%F==0: S.add((A,C,D,(A+hh*C)//F,F,hh))
    return S
for N,H in [(11,2),(19,3),(43,3),(121,2),(7**3,2)]:
    S=viaJ(N,H); mf=max(t[4] for t in S)
    B=brute(N,H,3*mf+50)
    print(N,H,len(S),'maxf',mf,'brute',len(B),'equal',S==B, 'B=',round(N**0.6*H**1.2,1))
```

### s4.py
```python
import sympy as sp, math, sys, itertools
from sympy.ntheory.modular import crt
M=3360*11*19
p0=int(crt([3360,11,19],[1,8,18])[0])
def lam(q): # Kronecker (-5/q) for prime q
    return sp.jacobi_symbol(-5 % q, q) if q%2 else (-1 if (-5)%8 in (3,5) else 1)
def minprice(p,m):
    C=(m+1)//4; best=None; arg=[]
    for a in sp.divisors(C):
        ia=pow(a,-1,m)
        for c in sp.divisors(C//a):
            h1=(-p*c*ia)%m; h2=(-a*pow(p*c,-1,m))%m
            for h,dr in ((h1,1),(h2,2)):
                if h==0: h=m
                if best is None or h<best: best=h; arg=[(dr,a,c)]
                elif h==best: arg.append((dr,a,c))
    return best,arg
def labels_for(p,r):
    # all NF1 (x,y,d,L) with 4dxy=r+L, r|py+x, gcd(x,y)=1
    out=[]
    for L in (1,p):
        if (r+L)%4: continue
        n=(r+L)//4
        for x in sp.divisors(n):
            for y in sp.divisors(n//x):
                if math.gcd(x,y)==1 and (p*y+x)%r==0: out.append((x,y,n//(x*y),'II' if L==1 else 'I'))
    return out
mode=sys.argv[1]
if mode=='min':
    # all progression primes up to bound: check min price 55 (no lambda condition needed)
    bad=[];cnt=0;good_lam=0
    for k in range(0,int(sys.argv[2])):
        p=p0+k*M
        if not sp.isprime(p): continue
        m=(p+55)//8; cnt+=1
        assert m%4==3 and sp.jacobi_symbol(m% p,p)==-1
        b,arg=minprice(p,m)
        fm=sp.factorint(m); lp=all(lam(q)==1 for q in fm)
        good_lam+=lp
        if b!=55 or any(t[0]!=1 or t[1]!=t[2] for t in arg): bad.append((p,m,b,arg[:3]))
    print('primes',cnt,'lambda-positive',good_lam,'exceptions',bad[:10],len(bad))
if mode=='gcd':
    lo,hi,K=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    res=[]
    for k in range(lo,hi):
        p=p0+k*M
        if not sp.isprime(p): continue
        m=(p+55)//8; fm=sp.factorint(m); lp=all(lam(q)==1 for q in fm)
        worst=0;wit=None;nhit=0;align=[]
        for D in sp.divisors(m):
            if D<200: continue
            # aligned candidates r|m, r = D
            for kk in range(1,K+1):
                r=D*kk
                for (x,y,d,T) in labels_for(p,r):
                    g=math.gcd(r,m); L=1 if T=='II' else p
                    rat=g**3/(r+L)**2; nhit+=1
                    if (x,y)==(55,1): align.append((r,T))
                    if rat>worst: worst,wit=rat,(r,kk,x,y,d,T,g)
        res.append((p,lp,len(fm),nhit,round(worst,4),wit,align[:3]))
        print(res[-1],flush=True)
if mode=='align':
    n_pos=n_ctl=0; viol=0; ctl=[]
    for k in range(int(sys.argv[2])):
        p=p0+k*M
        if not sp.isprime(p): continue
        m=(p+55)//8; fm=sp.factorint(m); lp=all(lam(q)==1 for q in fm)
        al=[r for r in sp.divisors(m) if r%220 in (219,(-p)%220)]
        if lp:
            n_pos+=1; viol+=bool(al)
        else:
            n_ctl+=1
            if al:
                r=al[0]; labs=labels_for(p,r)
                ctl.append((p,r,[t for t in labs if (t[0],t[1])==(55,1)]))
    print('lam-pos',n_pos,'with aligned divisor',viol,'| controls',n_ctl,'with aligned divisor',len(ctl)); print(ctl[:5])
if mode=='small':
    lo,hi,R=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    for k in range(lo,hi):
        p=p0+k*M
        if not sp.isprime(p): continue
        m=(p+55)//8; fm=sp.factorint(m); lp=all(lam(q)==1 for q in fm)
        worst=0;wit=None;nh=0
        for r in range(3,R,4):
            for (x,y,d,T) in labels_for(p,r):
                nh+=1; g=math.gcd(r,m); L=1 if T=='II' else p
                rat=g**3/(r+L)**2
                if rat>worst: worst,wit=rat,(r,x,y,d,T,g)
        print(p,lp,fm,'labels',nh,'max g^3/(r+L)^2',worst,wit,flush=True)
```

### s5.py
```python
import sympy as sp
exec(open('s4.py').read().split("mode=sys.argv[1]")[0])
W=661*881  # first two primes =1 mod 220 above 19?
print([q for q in range(20,1000) if sp.isprime(q) and q%220==1])
q0=int(crt([M,W],[p0,(-55)%W])[0]); MW=M*W
out=[]
for k in range(0,4000):
    p=q0+k*MW
    if not sp.isprime(p): continue
    m=(p+55)//8
    for t in (1,661,881,W):
        mt=m//t; assert m%t==0 and mt%4==3 and sp.jacobi_symbol(mt%p,p)==-1
        b,arg=minprice(p,mt); assert b==55 and all(x[0]==1 and x[1]==x[2] for x in arg),(p,t,b)
    out.append(p)
    if len(out)>=25: break
print('checked',len(out),'primes, all 4 levels min 55; first',out[:3])
```

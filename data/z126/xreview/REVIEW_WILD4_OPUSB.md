# REVIEW — z126 WILD4 (Theorem C, §§4–5): independent hostile review (Opus, reviewer B)

Target: `notes/z126/WILD4.md` at 1c914d624. The diff c284767f2..1c914d624 contains only that note: no scripts, no data.
Author: Astra (GPT). Reviewer: Claude Opus, i.e. the other lab. Focus as tasked: Theorem C, especially the §5
Maynard block-weight calculation, uniformity and progression hypotheses. Theorem A and Lemma B are reviewed
separately; I tested them numerically only where C depends on them.

## Verdict: **ACCEPT-WITH-FIXES** (minor; no flaw in substance found). Triage METHOD-CX is correct. STATUS delta none: agree.

No CLAIMED proof of ES. Nothing here implies ES for any family beyond the trivially ★-soluble constructed inputs,
and the note says so.

## 1. What I checked line by line (by hand)

**§4, construction of the tuple.**
* `P_i = M_{ij}P_j − k_{ij}` with `k_{ij}=Σ S^{r−i}z_r`. ρ-residues: `P_i ≡ S(−1)−(1−S) = −1`, and
  `k_{ij} ≡ 1−M_{ij} mod ρ` (telescoping). ★ word: `4Cz−1−z = ρz−1 = p`. Correct.
* T-units mod ρ: `T_{ij}(h) ≡ 1+(h−1)M_{ij}`. This needs `S^{j−i} ≢ ±1 mod ρ`, which is exactly why `ρ>10S^N`.
  The note uses this silently (fix F3).
* Difference identity for new rows i<a<j: `T_{ij}(h)−M_{ia}T_{aj}(h′) = k_{ia}+(h−h′)M_{ij}` follows from
  `k_{i,j−1}=k_{ia}+M_{ia}k_{a,j−1}`. The difference is odd (k odd, M even), so nonzero. Correct.
  Forbidden residues per prime ≤ 3(j−1)+2(j−1) < 5N < 6N+11, with unit slopes. Fresh g with `k≡g² mod g³`. Large z
  gives `H=k/g>4B²+B+1`. Correct.
* Sign and bit conditions. At primes ℓ|k_{ij} every prime of k divides H (because g²|k), so `P_j≡−1`.
  Then `P_a≡−T_{aj}(1)` for a<j, and `M_{jt}P_t≡k_{jt}−1` for t>j; these are nonzero by conditions 1 and 2. At F_{ij}
  with bit 1 the same holds with −2 and T(2). The moduli are pairwise coprime by condition 1, so CRT applies.
  Admissibility after restricting n to the CRT progression: at its primes the forms are nonzero constants; elsewhere
  the slopes are units and ℓ>6N+11>N. Correct.
* (1) and the character claims. `gcd(k,q+1)=gcd(k,H)=H`. `k≡−u≡7 mod 8`, which needs `u≡1 mod 8` (fix F2).
  `p≡1 mod 4`, `(ℓ/p)=(p/ℓ)=1` for ℓ|S, and `(2/p)=1`.
  `(q/p)=(p/q)=(−k/q)=(k/q)=(q/k)=(−1/k)=−1`, using q≡1 mod 4 and Jacobi reciprocity.
  `(p/k)=(4Bq/p)=−1`. `q^g≡−1 mod k`, since g is odd and k|H².
  All correct.
* (8): the remainders are `r_i=(g−i)H+i`, `r_g=g`, and then `(sg+g−1)/g` gives quotient s+1 with remainder 1.
  Correct.

**§5, block lemma.**
* U is exactly Maynard's weight `Σ_{d|L}λ_d` written in the y-variables. To see this, expand
  `λ_d=μ(d)d Σ_{r: d|r} y_r/φ(r)`: then `Σ_{d|(r,L)} μ(d)d = Π_{ℓ|r}(1−ℓ·1_{ℓ|L})`, which gives the note's `y_{ℓi}`.
* Local moments.
  * Uniform law: mean 0, square mean `1/(ℓ−1)`, cross mean `−1/(ℓ−1)²`.
  * Omitted-root law: mean `−1/(ℓ−1)²`, square mean `1/(ℓ−1)+(ℓ−2)/(ℓ−1)³`.

  I recomputed all of these exactly. They agree with the note's O-claims.
* Variable counts N, N+1, N+4 and the limits I, J_i, J_{ij}: correct.
  * Weak convergence of the normalized harmonic measure (Σ_{d≤y,(d,W₀)=1}μ²/φ = V log y+O_w(1)) together with
    Riemann-integrability is legitimate, and portmanteau covers the discontinuous F.
  * Collisions: O_N(Σ_{ℓ>w}ℓ⁻²)·e^{O(D)}K^D. Correct.
* **Two-prime majorant.** On n where L_i and L_j are both prime and >R, the frozen U equals U and `Z_i=Z_j=K_R`.
  Elsewhere the majorant is ≥0. So the bound is valid pointwise. Total modulus ≤R⁶=Y^{0.3}, so the interval
  remainder is negligible. Correct.
* **Prime moment / BV.** The moduli are `a_iW₀r` with r≤R²=Y^{1/10}, well inside BV's level ½. The class is reduced
  because the indicators avoid the i-root and `L_i(n₀)` is a unit at ℓ≤w. Also `φ(a_iW₀r)=a_iφ(W₀)φ(r)`, since w
  exceeds every slope prime, and this gives the prefactor `1/(V log Y)`. The Cauchy–Schwarz step against the trivial
  bound is standard. Correct.
* **Uniformity and progression hypotheses.** Only fixed forms occur. N, the colours, the CRT data and hence the
  slopes `S^{N−i}Q` are all fixed before w and then Y→∞, and w is taken above every prime of Q. No uniformity in the
  coefficients is needed. No EH, GEH, prime-tuple or Siegel-zero hypothesis is used; BV is unconditional.
  **However, the onset is ineffective** (Siegel–Walfisz inside BV). The note's "infinitely often" is fine, but say
  "ineffective" (fix F4).
* **Choice of F.**
  * Exactly: `A=N/((N+1)L)`, `D₀=log(N+1)/L`, so `D₀²/A ≥ log N/(4N)`. The mean is
    `(log(N+1)−1+o(1))/(4N log N)`, which is ≤1/(4N)(1+o(1)). Markov gives ≥2/3 (the note says ≥1/2; still valid).
  * With the note's constants: E#primes ≥ δ·N·D₀²/(2A) ≥ log N/160, and E#same-block pairs ≤ (log N)²/(8t³)·(1+o(1)).
  * `1_{r≥1} ≥ r−C(r,2)`. With log N = Ct+O(log t), **C>160 suffices explicitly**. I recommend stating this (F5).
* **Pattern extraction.**
  * The m-sets pairwise share ≤1 vertex, so the colour events are independent. There are ≫_m t² such sets.
  * `t^{3t}·exp(−c_m t²)<1`.
  * The order of quantifiers is right: t, then N, then colours, then forms, then the block lemma.
  * Index order equals block order equals size order p₁>…>p_m. Correct.
* **No circularity.** The block lemma's N depends only on t, not on the forms.

## 2. Independent replays (scratch `mktemp -d`, ulimit -v ≤1e6, timeout ≤300 s, one process)

| check | result |
|---|---|
| note §6 and §7 scripts, verbatim | both exit 0 (0.6 s, 0.1 s) |
| own C enumerator of **all** x≤y≤z for 4/P (code below); validated against a Python Fraction brute force at P=197 (23) and P=2521 (9) | agrees |
| Thm A, B=1, k=27, H=9 (g=3), F=31: (p,q)=(465089,116279), (478481,119627) with 31∣q+2 | exactly 1 triple containing q, `x=q+1=B(q+1)`, q exactly once in y and in z |
| same, 31∤q+2: (394529,98639), (395321,98837) | q occurs nowhere |
| Thm A, g²∤k: B=1, k=35, H=7: (868409,217111), (883697,220933) **with** 39∣q+2; (863537,215893), (865889,216481) without | q occurs nowhere (all four) |
| Thm A, B=2, k=63, H=21, F=71: (40094473,5011817) | exactly 1 triple, x=10023636=2(q+1) (14 s) |
| Lemma B, B=1, k=27, q>10k⁴: q=5325767 (p=21303041), q=5316119 (p=21264449) | p divides no denominator at q |
| toy replay of the §4 CRT construction (code below) | see the next paragraph |

The toy replay of the §4 CRT construction uses S=840·11·13. This **deviates** from the note's "all primes ≤6N+11",
which is needed only for the forbidden-residue count. The other deviation: for bit 0 the condition F∤q+2 is checked
a posteriori instead of avoided prime by prime.
* N=3, bits (1,2)=1, (1,3)=0, (2,3)=1, two seeds. All residue conditions, gcd(form,Q)=1, (1), the Jacobi
  conditions, q^g≡−1 and the occurrence predicate hold. No primality was required here.
* N=2 with **actual primes** (~120-digit), both for bit 1 and for bit 0. Every hypothesis of (1) holds, together with
  q>10k⁴ and the character conditions. For bit 1 the explicit A-triple satisfies `4xyz=p(xy+yz+zx)`, with
  `x=B(q+1)` and q∥b.

**Not checked:** the A/B proofs line by line (other reviewer); the §7 noncoprime-carry paragraph beyond the script;
an N≥3 prime instance (too costly: about 10⁻⁶ density at 200-digit values); and any ES enumeration at the §6 13-digit
primes (the note's script verifies only the predicted triple, not completeness).

## 3. Challenges considered and rejected

* *"U is not Maynard's weight / squares not controlled."* Rejected: U is exactly Maynard's weight (§1), so U²≥0
  trivially.
* *"Freezing requires L_i>R."* Satisfied, since n>Y>R.
* *"Admissibility fails after the CRT restriction."* Rejected. The slope primes are absorbed into W₀, and the forms
  are units at all CRT primes (I checked this in the toy).
* *"Bit-0 needs F's factorization."* Only existentially, which is harmless. It is also unnecessary (F6).
* *"Pattern needs Ramsey numbers that grow too fast."* Rejected: a random colouring with t³ blocks suffices, and
  N=t³e^{Ct} absorbs everything.
* *"The o(1) in (9) must beat A^N≈(4N log N)^{−N}."* Yes, and it does, because N is fixed before w and Y.

## 4. Required fixes (by location)

* **F1 (§5 heading / block lemma): priority and citation.** The partition statement "≥t of t³ blocks of size
  ≈e^{Ct} contain primes" is, as far as I know, the known Banks–Freiberg–Maynard block lemma (*On limit points of the
  sequence of normalized prime gaps*, 2016). It is derived from Maynard's *Dense clusters of primes in subsets*
  (2016), Thm 3.1. The Ramsey/colouring step is in the spirit of Pintz's Maynard–Ramsey results.
  * Cite these and present §5 as a reproduction or sketch. The exact lemma numbers must be verified; I did not check
    them.
  * Keep "No priority claim".
  * Today the PROVED label rests on a dense self-written sketch. With the citation it becomes PROVED rel. a published
    lemma.
* **F2 (§4, choice of u):** state `u≡1 mod 8`. It follows from the square class mod W with 8∣W, and it is needed for
  k≡3 mod 4 and (2/p)=1. "A square modulo each prime of S" is vacuous at 2.
* **F3 (§4, choice of ρ):** say that `ρ>10S^N` is used to make `S^{j−i}≢±1 mod ρ`, so that T(0) and T(2) are units
  at ρ.
* **F4 (§0 label / §5):** add "ineffective onset (BV)" and "Review: cross-model (this file)". Strictly, the §0
  label's "PROVED" for C still depends on A and B passing their separate review.

## 5. Recommended (optional)

* **F5:** make the constant explicit: E#primes ≥ log N/160 − o(1) and E#pairs ≤ (1+o(1))(log N)²/(8t³), so C=161
  works.
* **F6:** for bit 0, `P_j≢−2` modulo **one** prime of F suffices. Admissibility at the other primes of F is automatic
  (unit slopes, ℓ>N).
* **Triage placement:** one FRONTIER §6 line, merged by root cause ("retaining/relocating a single negative prime
  does not force usability") with z122 MINIMUM §6 / z108 POWER §7 / z81 GEOM_COMB §2. Do not create a new barrier
  entry.

## Appendix: replay code (scratch copies; md5 enum.c e121fb3f…, toyC.py db8ad2f0…)

Build and run (P = the input prime, Q = the tracked prime):
`gcc -O2 -o enum enum.c && ./enum P Q`
Toy construction:
`uv run --offline --no-project python toyC.py N seed [prime]`

```c
// enumerate all x<=y<=z with 4/P=1/x+1/y+1/z; report triples where Q divides some denominator
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 gcd(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  u64 P=strtoull(argv[1],0,10), Q=strtoull(argv[2],0,10);
  u64 X1=P/4+1, X2=(3*P)/4;
  int *spf=calloc(X2+2,sizeof(int));
  for(u64 i=2;i<=X2;i++) if(!spf[i]) for(u64 j=i;j<=X2;j+=i) if(!spf[j]) spf[j]=i;
  long total=0, withQ=0;
  u128 divs[200000];
  for(u64 x=X1;x<=X2;x++){
    u64 n=4*x-P, m=P*x, g=gcd(n,m); n/=g; m/=g;
    // factor m: m = P^a * (x part)
    u64 pr[32]; int ex[32]; int np=0; u64 r=m;
    if(r%P==0){pr[np]=P;ex[np]=0;while(r%P==0){r/=P;ex[np]++;}np++;}
    while(r>1){u64 s=spf[r];pr[np]=s;ex[np]=0;while(r%s==0){r/=s;ex[np]++;}np++;}
    int nd=1; divs[0]=1;
    for(int i=0;i<np;i++){int cur=nd;u128 pw=1;for(int e=1;e<=2*ex[i];e++){pw*=pr[i];for(int j=0;j<cur;j++)divs[nd++]=divs[j]*pw;}}
    u128 M=m, M2=M*M;
    for(int i=0;i<nd;i++){u128 d=divs[i]; if(d>M) continue; if((M+d)%n) continue; u128 y=(M+d)/n; if(y<x) continue;
      u128 zz=M+M2/d; if(zz%n){printf("ERR\n");return 1;} u128 z=zz/n; total++;
      if(x%Q==0||y%Q==0||z%Q==0){withQ++; printf("Q-triple x=%llu y=%llu z=%llu y/Q=%llu z/Q=%llu\n",x,(u64)y,(u64)z,(u64)(y%Q?0:y/Q),(u64)(z%Q?0:z/Q));}}
  }
  printf("P=%llu Q=%llu total=%ld withQ=%ld\n",P,Q,total,withQ);
}
```

```python
# Toy replay of WILD4 §4 construction (deviation: S=840*11*13 for N<=3 instead of all primes <= 6N+11;
# bit-zero F-avoidance replaced by an a-posteriori check). Verifies residue bookkeeping and Theorem-A inputs.
import random, sys
from math import gcd
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
def isprime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def crt(rs):
    r,m=0,1
    for a,mm in rs:
        g=gcd(m,mm); assert g==1
        t=((a-r)*pow(m,-1,mm))%mm; r+=m*t; m*=mm
    return r%m,m
def jac(a,n):
    a%=n;t=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): t=-t
        a,n=n,a
        if a%4==3 and n%4==3: t=-t
        a%=n
    return t if n==1 else 0
N=int(sys.argv[1]); bits={(1,2):1,(1,3):0,(2,3):1}
S=840*11*13; u=121  # 121 = 11^2 is a square class mod 840; must be unit mod S: use u=1+840*... square mod 11,13
u=crt([(121,840),(4,11),(4,13)])[0]
rho=10*S**N+1
while not(isprime(rho) and rho%4==3 and S%rho): rho+=1
z={}; k={}; M=lambda i,j:S**(j-i); G={}
for j in range(2,N+1):
    rows=list(range(1,j))
    for attempt in range(1000):
        gs={}
        cons=[(-u%S,S),((1-S)%rho,rho)]
        used=set(G.values())
        for i in rows:
            g=37+2*random.randrange(200)
            while not isprime(g) or g in used or g in gs.values(): g+=2
            gs[i]=g
        # k_ij = k_{i,j-1} + M_{i,j-1} z ; impose k_ij ≡ g^2 mod g^3
        for i in rows:
            g=gs[i]; base=k.get((i,j-1),0); sl=M(i,j-1)
            cons.append((((g*g-base)*pow(sl,-1,g**3))%g**3,g**3))
        r,m=crt(cons)
        zz=r+m*random.randrange(10**6,10**7)
        kk={(i,j):k.get((i,j-1),0)+M(i,j-1)*zz for i in rows}
        ok=all(kk[(i,j)]//gs[i] > 4*(M(i,j)//4)**2+M(i,j)//4+1 for i in rows)
        allk={**k,**kk}
        T=[allk[(a,b)]+h*M(a,b) for (a,b) in allk for h in (0,1,2)]
        ok&=all(gcd(T[x],T[y])==1 for x in range(len(T)) for y in range(x))
        ok&=all(gcd(t,S*rho)==1 for t in T)
        ok&=all(gcd(allk[(j2,t)]-1,allk[(i,j2)])==1 and gcd(allk[(j2,t)]-2,allk[(i,j2)]+M(i,j2))==1
                for (i,j2) in allk for (jj,t) in allk if jj==j2)
        for i in rows:
            g=gs[i]; ok&= allk[(i,j)]%(g*g)==0 and allk[(i,j)]%(g**3)!=0
        if ok: break
    else: raise SystemExit("construction failed")
    z[j-1]=zz; k.update(kk); G.update({(i,j):gs[i] for i in rows})
# forms P_i(n): P_N=n, P_i = S P_{i+1} - z_i ; check P_i = M_ij P_j - k_ij symbolically via two n values
def P(n):
    v={N:n}
    for i in range(N-1,0,-1): v[i]=S*v[i+1]-z[i]
    return v
for n0 in (0,1):
    v=P(n0)
    assert all(v[i]==M(i,j)*v[j]-k[(i,j)] for (i,j) in k)
cons=[(u,S),(rho-1,rho)]
for (i,j),kk in k.items():
    H=kk//G[(i,j)]; sl=S**(N-j); c0=P(0)[j]  # P_j(n)=sl*n + c0
    cons.append((((H-1-c0)*pow(sl,-1,kk))%kk,kk))
    if bits[(i,j)]:
        F=kk+M(i,j); cons.append((((-2-c0)*pow(sl,-1,F))%F,F))
r,Q=crt(cons)
print("N",N,"S",S,"rho",rho,"z",z,"log10 Q",len(str(Q)))
kmax=max(k.values())
start=(10*kmax**4)//1+1
n=r+Q*(start//Q+1)
tries=0; need_prime = (len(sys.argv)>3)
while True:
    v=P(n); tries+=1
    assert all(gcd(v[i],Q)==1 for i in v)  # forms are units at every CRT prime
    if not need_prime or all(isprime(v[i]) for i in v): break
    n+=Q
    if tries>200000: raise SystemExit("no primes")
print("tries",tries,"primes" if need_prime else "(no primality)", [len(str(v[i])) for i in sorted(v)])
for (i,j),kk in sorted(k.items()):
    p,q=v[i],v[j]; B=M(i,j)//4; g=G[(i,j)]; H=kk//g; F=kk+4*B; s=kk//g**2
    assert p==4*B*q-kk and kk%4==3 and q>5*B*B*kk**3 and q>10*kk**4
    assert gcd(kk,q+1)==H and 4*B*B+B+1<H<kk and gcd(kk,B)==1
    assert q%kk==H-1 and kk%g**2==0 and kk%g**3
    occ=(q+2)%F==0; assert occ==bool(bits[(i,j)])
    assert jac(q,p)==-1 and all(jac(l,p)==1 for l in (2,3,5,7,11,13)) and jac(p,kk)==-1
    assert pow(q,g,kk)==kk-1 and (p+1)%rho==0
    if occ:
        a=(q+1)//H; c=g; d=B*s
        assert (4*d*a*a+1)%F==0
        e=(4*d*a*a+1)//F; b=c*e-a
        x,y,zz=d*a*c,d*b*c,p*d*a*b
        assert 4*x*y*zz==p*(x*y+y*zz+zz*x) and x==B*(q+1) and b%q==0 and (b//q)%q
    print((i,j),"bit",bits[(i,j)],"k digits",len(str(kk)),"g",g,"occ",occ,"ok")
print("ALL OK")
```

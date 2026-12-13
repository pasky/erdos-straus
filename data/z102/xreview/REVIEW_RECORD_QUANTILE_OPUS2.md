# Second hostile review (Opus): notes/z102/RECORD.md §§18–21 (uniform progression theorem, prime quantile theorem)

Reviewed commit: `5b5fd874a` (`git show 5b5fd874a:notes/z102/RECORD.md`, lines 366–437). Scope: §§18–21 only, plus the definitions these sections use (§1 admissibility/payment, the fresh-maximum definition in §10, z99 §1 sign rule). I did not read the first review. Reviewer: Claude Opus, independent of the author (Astra/GPT).

**Verdict: ACCEPT. No mathematical error found. Scoped promotion as METHOD-CX/lower-tail and quantile statement is warranted, with STATUS delta none as proposed.** Two cosmetic fixes are optional (§5). Neither the uniform-progression theorem (§18, proved in §§18–20) nor the quantile theorem (§21) claims or implies ES at any prescribed prime, and the note says so correctly. The §18 exceptional set `N exp(−c√log N)` is far weaker than the known ES exceptional-set bounds, and the note says it gives no improvement.

Dependencies used as black boxes (standard and correctly invoked): Bombieri–Vinogradov with the maximum over reduced classes and the maximum over `y≤X`, Brun–Titchmarsh `π(2N;k,a)−π(N;k,a)≤2N/(φ(k)log(N/k))`, Mertens, PNT in the six fixed classes mod 840 (the "hard primes"), and the asymmetric Lovász local lemma (only in the non-pointwise comparison).

## 1. Line-by-line attack on the proofs

**Charge-one implication and bridge (§18, (B)).** If `p(x+y)≡−1 mod 4xy`, then `d=(p(x+y)+1)/(4xy)` is an integer and `n=1`. Also `4dxy≡1 mod p` gives `p∤dxy`, `gcd(x,y)|n` forces a primitive pair, and payment `n|pdxy` is trivial. Opposite signs follow from z99 §1: `χ(dx)χ(dy)=χ(xy)=−1`. First crossing: `W(y)≥x`, so the least `y′≤y` with `W(y′)≥x` has a maximizing row at budget exactly `y′` with `x′/n′≥x` and `x′<y′≤y<2x`. Hence `n′=1`, `x′≥x`, and `y′/x′≤y/x`. The row is fresh by definition. Correct. Note that `y²G=y/w` depends only on the fresh pair `(y,w)`, so R in §21 is well defined under ties. **Replayed** (§3a): 0 failures.

**Disjoint cells versus `[L,1.3L]`.** Cell i covers `x/L∈[U,U+0.1/K]` and `y/L∈[U+0.2/K,U+0.3/K]`, with `U=1+i/(2K)`. Apply the bridge with `L_i=UL`: `(U+0.3/K)L≤1.3UL`. All the bridge needs is `y<2x`. Within a scale the cells are disjoint, because the next one starts at `U+0.5/K`. Every cell lies below `1.5L`, while the cells of the next scale start at `2L`. The bridge yields `[x′,y′]⊂[x,y]`, so distinct hit cells give distinct fresh maxima. Ratio: `≤1+0.3/K`. Budget: `y≤1.5H^{1.01}≤exp(Kσ)`. Correct.

**CRT classes, uniform in θ.** Write `x=Aq`, `y=Br` with A odd, B even, `(A,B)=1` and `r≡1 mod 4`. Then `Br≡B mod 4B`, so the q-class `(−θ⁻¹−B)/A mod 4B` is right. It is a unit: it is odd, and `≡−θ⁻¹` at odd `ℓ|B`. The r-class is `−(θB)⁻¹ mod A`, and together with `r≡1 mod 4` this is one class mod 4A. The large labels are `−y⁻¹ mod q` and `−x⁻¹ mod r`. The moduli 4AB, q and r are pairwise coprime: `q∈[H^.98,1.6H]`, `r∈[H^.95,1.8H^.97]`, and these ranges are disjoint for large H. **Replayed**: 2487 random instances, 0 failures (§3b).

**Arbitrary small residues and BV.** For fixed A, the q-moduli 4B (`B≤H^.05`) are distinct and lie far below `X^{1/2}` (`X≍L/A≥H^.98`). Symmetrically, for fixed B the r-moduli 4A are distinct. The class depends on θ and on the other small factor, and BV's maximum over classes absorbs that. This gives uniformity in θ. Each count and each main term is `≪L/(AB)`, using `φ(n)≫n/log log n` and `K log H` in the denominator. So a count error enters with multiplier `O(1/L)`, and the total is `O(log^{-9}H)`. Since `log H=δKσ≥10K`, we have `K^{-2}≥100/log²H`, so this is `o(K^{-2})` **uniformly as K grows**. Main terms: the upper bound comes from `∑1/φ(m)≪log u`. The lower bound comes from the odd harmonic mass with a coprimality loss `≤∑_{ℓ≥3}ℓ^{-2}≈0.20`. Correct.

**Growth of K up to `log N/s²`.** I checked every place where K enters:
- `K≤log H/10` (from `δσ₀≥10`), so the BV error is fine.
- The short q-intervals have length `≥H^.98/log H`, which BV handles as a difference of two counts.
- At `K≍log N/s²` we get `m=2⌈δσ⌉=O(s)` and `μ≍δs`, so the matching bound gives `exp(−c₁δs)`.
- The transfer cost is `H^{O(m)}=exp(O(log²H/K))=N^{O(δ²)}`, because `log²H/K=δ²Kσ²=δ² log N`. This holds for every admissible K.
- `exp(Kσ)=exp(√(K log N))≤N^{1/s}≤N^α`.
- All "N sufficiently large" conditions hold uniformly in K, because `H≥exp(δ√log N)`.

No gap.

**Sparsity and matching majorant (§19).** Fixed q and label: `O(H^.03)` values of y, then B and r are unique, `O(H^.02)` values of A, and each edge has probability `≤H^{-.95}`. Fixed r: `O(H^.06·H^.05)` edges, each with probability `≤H^{-.98}`. So `η=H^{-.7}` is safe, and the unconditional incident weight is `≪H^{-.91}log H`. At most one parallel edge succeeds for given labels: the two labels determine B and A. Pointwise majorant: if `C=0`, then `M_k=binom(S,k)` and the even truncation is `binom(S−1,m)≥0`, which equals 1 when `S=0`; if `C≥1`, then `P≥∑((−1)^k+1)M_k≥0`. **Replayed** on 3000 random multigraphs, including parallel edges: 0 violations. Expectation bound: the non-matching ordered k-tuples are bounded by `binom(k,2)·2μη·μ^{k−2}`, which gives the stated `μημ^{k−2}/(k−2)!`, and the alternating Taylor remainder at even m is right. With `μ≤.05log H/K` and `m+1>2log H/K`, the term `(eμ/(m+1))^{m+1}` is exponentially small. The C-term conditioning is correct: residues at the three prescribed vertices are fixed, edges among prescribed vertices are only e and f because the graph is bipartite with at most one parallel success, and the rest is `≤e^μ`. `E P≪exp(−c₁log H/K)=exp(−c₁δσ)`.

**Conditioning and CRT transfer (§20).** The synthetic small residues agree with the actual ones for hard `p>2H^{1.01}`, since `p≡1 mod 8` and p is a unit at odd `ℓ≤H^.06`. Conditional on all small residues, the large residues on a full period are independent and uniform (zero included) by CRT, because large vertices dividing Q are deleted. The deleted weight is `O(H^.3η)` and the smooth-step case `c≤.3δ` gives none. Fixed residues at primes dividing Q are harmless because §19 is uniform in θ. Each monomial (degree `≤m+2`, at most `H^{O(m)}` of them) is periodic with period `≤H^{3(m+2)}`, so the discrepancy is `≤N^{O(δ²)}/N` per unit mean. Correct. Random half-retention: the probability that t given cells are all excluded is `≥(1/2−t/JK)^t≥3^{−t}` when `t≤JK/6`. `JK≍δK²σ` and γ is small relative to δ, so the averaging over R is valid. The §19 bound is required for every retained half and holds because `≥JK/3` cells remain.

**LLL comparison ("why not pointwise").** Events on vertex-disjoint edges are independent of the whole family of non-neighbours. Using `x_e=2P(A_e)`, each neighbourhood sum is `O(η)`, and `∑x_e≍log H/K`. So `Pr[no hit]≥exp(−C log H/K)` in the unit-residue model. This is correctly labelled as a model limitation, not a claim about actual primes.

**Prime sieve (§21).** ℒ is divisor-closed, so the dual Möbius inversion gives `∑_{r|d}λ_d/d=b_r` on ℒ and 0 off ℒ. Hence `E S=∑φ(r)b_r²=1/G₀` and `λ₁=1`. The usual Selberg argument even gives `|λ_d|≤1` (the note uses `≤d`, which is weaker and enough). `S(p)=1` for primes `p>D`. The sieve omits the band `[H^.95,H^{1.02}]`, which contains every large vertex (`q≤1.6H<H^{1.02}`, `r≥H^.95`). Therefore `E[PS]=E[S·E[P|outside-band residues]]≤O(e^{−c₁δσ})/G₀`. `G₀≥∑_{ℒ}1/r≥(6/π²)log D−(1+log D)(log(1.02/.95)+o(1))≫log N`. The extra discrepancy is `D⁶=N^{.18}`, which is negligible. **Replayed** the identity `E S=1/G₀`, `λ₁=1` and `max|λ_d|=1` exactly for `(D,band)=(30,[5,7])` and `(60,[7,13])` (§3c).

**Quantile theorem.**
- *Upper quantile:* `K=⌊log N/s²⌋`, `σ≥s`. Exceptions are `O((N/log N)e^{−cs})` against `≍N/log N` hard primes, and `R≤0.3/K≤0.6s²/log N`. Correct.
- *Lower quantile:* excess `≤τ<1` forces `n=1` and `y≤(1+τ)x`, and integrality forces `x≥1/τ`. The pair is then one class mod `4xy≤4N^{2α}<N^{1−ε}`. Brun–Titchmarsh (with no "+1" term, since the modulus is below the interval length) gives `≪_α 1/φ(xy)` relative to the hard-prime density. The inner sum is `≪τ+log(2x)/x` and the dyadic tail is `O(τlog(2/τ))`. The total is `≪_α b+o(1)`. Correct.
- *Extension to all admissible pairs:* this is the bridge with `y<2x`. Correct, and **replayed**: the minimum over paid fresh maxima equals the minimum over (B) pairs whenever either is `<1` (§3a).

## 2. Attempts to break that failed
- **Cells overlapping across scales or counting one fresh maximum twice:** ruled out above.
- **θ-dependence breaking uniformity:** handled by the class maximum in BV, and the main terms do not depend on θ.
- **Parallel q–r edges invalidating `E M_k` or the C-bound:** at most one can succeed, and matchings exclude them.
- **Large Q with many large prime factors:** `≤H^.3` deleted vertices, total weight `o(1)`.
- **Upper quantile needing σ→∞:** it does not. Bounded σ=s gives `e^{−cs}`, and the prime cost removes the `log N` loss.
- **Lower tail for pairs with `y≥2x`:** these have excess `≥1`, so they are irrelevant.
- **"Hard" meaning a sparser set:** in this note it means the six Mordell classes mod 840 (§1), so PNT in fixed classes gives density `≍1/log N`.

## 3. Independent replay (own code; nothing from the author's scripts)
(a) `fresh.c`, appended. For hard p it computes the complete fresh-maximum path up to budget Y by direct maximization of `x/n` over all `x<y` with `χ(xy)=−1`, using the least admissible d (skipping `p|d`) and exact 128-bit comparisons. It tests every (B) pair with `y<2x`. Then:
- The first crossing of `W≥x` must have `n′=1`, `x′≥x` and `y′/x′≤y/x`.
- The minimum excess over paid fresh maxima must equal the minimum over (B) pairs whenever either is `<1`.

|p range|Y|hard primes|(B) pairs tested|bridge failures|min mismatches|
|---|---:|---:|---:|---:|---:|
|[1e5, 4e5)|250|1180|890|0|0|
|[1e6, 1.06e6)|300|139|87|0|0|
|[1e7, 1.06e7)|600|732|466|0|0|

(b) `crt.py`: 2487 random `(A,B,θ,q,r)` instances. The CRT-built p satisfies `4xy | p(x+y)+1` in every case.

(c) Selberg identity: exact match (values listed in §1).

(d) `quant.c`, appended, as a shape check (EVIDENCE, not a proof check). It inverts each (B) pair `x<y<2x`, `y≤N^{0.4}`, to its class mod `4xy` and runs over all hard primes in `[N,2N]`.

|N|hard primes|share with no (B) pair|P(R log N≤0.1)|P(≤0.2)|P(≤0.5)|median R log N|
|---|---:|---:|---:|---:|---:|---:|
|1e6|2149|0.54|0.0033|0.0112|0.0330|∞|
|1e7|18878|0.44|0.0046|0.0129|0.0344|13.1|
|1e8|166140|0.36|0.0059|0.0142|0.0407|10.9|

The lower tail is linear in b and stable in N, as §21 predicts. The share of primes with no pair falls slowly, roughly like `exp(−κα log N)` with fitted `κ≈0.12–0.14`. This is consistent with the upper-quantile mechanism: Poisson-like supply whose mean is `≍α log N·τ`. Tightness is therefore very slow in practice, with `ε=1%` needing log N in the high tens, but it is not contradicted. Nobody should read §21 as an effective statement at accessible N.

## 4. Not checked
- I did not re-derive BV, Brun–Titchmarsh, Mertens or the LLL; they were used as black boxes.
- I did not check the existence of the absolute constants beyond the dependency order δ → σ₀ → ρ → c₀, c₁ → γ → c, which is consistent.
- I did not verify the sparsity exponent bookkeeping numerically.
- I did no literature or priority check (none is claimed).
- I did not audit §§1–17 beyond the definitions used, or the null search mentioned in the R2c decision.

## 5. Fixes
- **Required:** none.
- **Optional:**
  1. §19 says "uniformly even after any permitted *scale* deletion". It means the *cell* retention of §20, i.e. any `≥JK/3` cells.
  2. The bridge is stated for `[L,1.3L]`, but cells with `U>1` use it at `L_i=UL` (`y/L≤U+0.3/K≤1.3U`). One clause, "apply with `UL` in place of L", would remove a reader's doubt.
  3. Optionally state in §21 that the result is not effective at accessible N; see the shape check in §3d.

## Appendix: replay code (gcc -O2; Python via `uv run --offline --no-project --with sympy`)
```c
// fresh.c  usage: ./fresh P0 P1 Y
// independent check of §18 bridge and §21 "same min over fresh paid vs (B) pairs"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll; typedef __int128 L;
static ll powmod(ll a, ll e, ll m){ll r=1;a%=m;while(e){if(e&1)r=(L)r*a%m;a=(L)a*a%m;e>>=1;}return r;}
static int isprime(ll n){if(n<2)return 0;for(ll d=2;d*d<=n;d++)if(n%d==0)return 0;return 1;}
int main(int argc,char**argv){
  ll P0=atoll(argv[1]), P1=atoll(argv[2]); int Y=atoi(argv[3]);
  int *chi=malloc(sizeof(int)*(Y+2));
  ll bx[Y+2], bn[Y+2], bd[Y+2]; // best at each y (ties: prefer n==1 flag separately)
  int bone[Y+2];
  long nprimes=0, nbridge=0, bridgefail=0, minmismatch=0, nfresh=0, npaidfresh=0;
  for(ll p=P0;p<P1;p++){ int r=p%840; if(!(r==1||r==121||r==169||r==289||r==361||r==529))continue; if(!isprime(p))continue;
    if(p<=4*Y) continue; nprimes++;
    for(int a=1;a<=Y;a++){ ll e=powmod(a,(p-1)/2,p); chi[a]=(e==1)?1:-1; }
    // best inverse slope per y over admissible rows
    for(int y=2;y<=Y;y++){ bx[y]=0;bn[y]=1;bone[y]=0;
      for(int x=1;x<y;x++){ if(chi[x]*chi[y]!=-1)continue;
        L s=(L)p*(x+y); L q4=(L)4*x*y; ll d=(ll)(s/q4)+1; if(d%p==0)d++;
        ll n=(ll)((L)4*d*x*y - s);
        // compare x/n vs bx/bn
        L lhs=(L)x*bn[y], rhs=(L)bx[y]*n;
        if(bx[y]==0||lhs>rhs){bx[y]=x;bn[y]=n;bd[y]=d;bone[y]=(n==1);}
        else if(lhs==rhs){ if(n==1)bone[y]=1; }
      }}
    // running max W, fresh maxima
    ll Wx=0,Wn=1; double Rfresh=1e18; int firstcross[Y+2]; 
    ll WxA[Y+2],WnA[Y+2];
    for(int y=2;y<=Y;y++){ if(bx[y]&&(Wx==0||(L)bx[y]*Wn>(L)Wx*bn[y])){ Wx=bx[y];Wn=bn[y]; nfresh++;
        // paid? any tie with n==1 counted; else check n | d x y for chosen row
        int paid = bone[y] || ((L)bd[y]*bx[y]*y % bn[y]==0);
        if(paid){ npaidfresh++; double ex; if(bone[y]){ /* find max x with n=1 among ties: x=Wx when n==1 */ }
          ex=(double)bn[y]*y/bx[y]-1.0; if(ex<Rfresh)Rfresh=ex; }
      }
      WxA[y]=Wx;WnA[y]=Wn; }
    // (B) pairs with y<2x
    double RB=1e18;
    for(int y=2;y<=Y;y++) for(int x=y/2+1;x<y;x++){ L s=(L)p*(x+y)+1; if(s%((L)4*x*y))continue;
        nbridge++; double ex=(double)y/x-1; if(ex<RB)RB=ex;
        // first crossing of W>=x
        int yc=-1; for(int t=2;t<=y;t++) if(WxA[t]>=(ll)x*WnA[t]){yc=t;break;}
        if(yc<0){bridgefail++;printf("FAIL nocross p=%lld x=%d y=%d\n",p,x,y);continue;}
        // maximizing row at yc must have n=1, x'>=x
        if(!(bn[yc]==1 && bx[yc]>=x && WxA[yc-1]<(ll)x*WnA[yc-1])){bridgefail++;printf("FAIL p=%lld x=%d y=%d yc=%d bx=%lld bn=%lld\n",p,x,y,yc,bx[yc],bn[yc]);}
        else if((double)yc/bx[yc] > (double)y/x+1e-12){bridgefail++;printf("FAIL excess p=%lld\n",p);} }
    if((RB<1||Rfresh<1) && (RB<1? (Rfresh>RB+1e-12||Rfresh<RB-1e-12):1)){minmismatch++; printf("MISMATCH p=%lld RB=%g Rf=%g\n",p,RB,Rfresh);}
  }
  printf("primes=%ld freshmax=%ld paidfresh=%ld Bpairs(y<2x)=%ld bridgefail=%ld minmismatch=%ld\n",nprimes,nfresh,npaidfresh,nbridge,bridgefail,minmismatch);
}
```
```c
// quant.c  usage: ./quant N 0.4
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll;
static ll inv(ll a, ll m){ ll g=m,x=0,x1=1,a1=a%m; if(a1<0)a1+=m; ll b=a1; ll r0=m,r1=b,s0=0,s1=1; while(r1){ll q=r0/r1,t=r0-q*r1;r0=r1;r1=t;t=s0-q*s1;s0=s1;s1=t;} if(r0!=1)return -1; s0%=m; if(s0<0)s0+=m; return s0;}
static ll gcd(ll a,ll b){while(b){ll t=a%b;a=b;b=t;}return a;}
int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return x<y?-1:x>y;}
int main(int c,char**v){ ll N=atoll(v[1]); double al=atof(v[2]); ll Y=(ll)pow((double)N,al);
  ll M=2*N+1; char*comp=calloc(M+1,1); for(ll i=2;i*i<=M;i++) if(!comp[i]) for(ll j=i*i;j<=M;j+=i) comp[j]=1;
  float*R=malloc(sizeof(float)*(N+1)); for(ll i=0;i<=N;i++)R[i]=1e9;
  for(ll y=3;y<=Y;y++) for(ll x=y/2+1;x<y;x++){ if(((x+y)&1)==0||gcd(x,y)!=1)continue; ll m=4*x*y;
      ll cl=(m - inv(x+y,m))%m; float ex=(float)((double)(y-x)/x);
      ll p0=N+((cl-N%m)%m+m)%m; for(ll p=p0;p<=2*N;p+=m){ if(ex<R[p-N])R[p-N]=ex; } }
  ll nh=0, ninf=0; double *a=malloc(sizeof(double)*(N/10+100)); ll k=0; double LN=log((double)N);
  for(ll p=N;p<=2*N;p++){ int r=p%840; if(!(r==1||r==121||r==169||r==289||r==361||r==529))continue; if(comp[p])continue; nh++;
     if(R[p-N]>=1)ninf++; a[k++]=(R[p-N]>=1)?1e9:R[p-N]*LN; }
  qsort(a,k,sizeof(double),cmp);
  printf("N=%lld alpha=%.2f Y=%lld hard=%lld noRB<1=%lld | R*logN quantiles:",N,al,Y,nh,ninf);
  double qs[]={.01,.05,.1,.25,.5,.75,.9,.95,.99}; for(int i=0;i<9;i++)printf(" q%.2f=%.3g",qs[i],a[(ll)(qs[i]*(k-1))]); printf("\n");
  // P(R*logN<=b) for b
  double bs[]={.05,.1,.2,.5}; for(int i=0;i<4;i++){ll cnt=0; for(ll j=0;j<k;j++) if(a[j]<=bs[i])cnt++; printf("  P(RlogN<=%.2f)=%.4f",bs[i],(double)cnt/k);} printf("\n");
}
```
```python
# crt.py (CRT class check + Selberg identity)
import random
from sympy import isprime, nextprime, factorint
from sympy.ntheory.modular import crt
from math import gcd
random.seed(1); bad=0; tot=0
for it in range(3000):
    A=random.randrange(1,60)*2+1; B=random.randrange(1,60)*2
    if gcd(A,B)!=1: continue
    M=4*A*B
    while True:
        th=random.randrange(1,M)
        if gcd(th,M)==1 and th%4==1: break
    tq=((-pow(th,-1,4*B)-B)*pow(A,-1,4*B))%(4*B)
    tr=(-pow(th*B,-1,A))%A
    assert gcd(tq,4*B)==1 and (A==1 or gcd(tr,A)==1)
    # find primes q≡tq mod 4B, r≡tr mod A, r≡1 mod 4, large and distinct, coprime to AB
    q=tq+4*B*random.randrange(10**4,10**5)
    while not isprime(q): q+=4*B
    rr=crt([A,4],[tr,1])[0]; r=int(rr)+4*A*random.randrange(10**4,10**5)
    while not (isprime(r) and r!=q): r+=4*A
    x=A*q; y=B*r
    p=int(crt([M,q,r],[th,(-pow(y,-1,q))%q,(-pow(x,-1,r))%r])[0])
    tot+=1
    if (p*(x+y)+1)%(4*x*y)!=0: bad+=1
print("CRT tests",tot,"bad",bad)
# Selberg weight identity with restricted set L (band removed)
from sympy import totient, mobius, primerange
def check(D,band):
    Ls=[r for r in range(1,D+1) if all(e==1 for e in factorint(r).values()) and not any(band[0]<=l<=band[1] for l in factorint(r))]
    Lset=set(Ls); G0=sum(1/totient(r) for r in Ls)
    b={r:mobius(r)/(totient(r)*G0) for r in Ls}
    lam={d:d*sum(mobius(r//d)*b[r] for r in Ls if r%d==0) for d in Ls}
    from math import lcm
    ES=sum(lam[d]*lam[e]/lcm(d,e) for d in Ls for e in Ls)
    # direct average over a full period
    import math
    per=1
    for d in Ls: per=lcm(per,d)
    return float(lam[1]), max(abs(float(v)) for v in lam.values()), float(ES), float(1/G0), per
print(check(30,(5,7)))
print(check(60,(7,13)))
# bonf.py (pointwise majorant)
import random, itertools
random.seed(2); bad=0; trials=0
for t in range(3000):
    nq,nr=random.randint(1,4),random.randint(1,4)
    E=[(random.randrange(nq),random.randrange(nr)) for _ in range(random.randint(0,7))]
    succ=[e for e in range(len(E)) if random.random()<0.5]
    m=random.choice([0,2,4,6])
    C=sum(1 for a,b in itertools.combinations(succ,2) if E[a][0]==E[b][0] or E[a][1]==E[b][1])
    def M(k): return sum(1 for S in itertools.combinations(succ,k) if len({E[s][0] for s in S})==k and len({E[s][1] for s in S})==k)
    P=sum((-1)**k*M(k) for k in range(m+1))+C*sum(M(k) for k in range(m+1))
    trials+=1
    if P < (1 if not succ else 0): bad+=1
print("trials",trials,"violations",bad)
```

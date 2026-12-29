# Cross-lab hostile review of z126 UNROLL (dd5873b88): Opus, review B

Reviewed: `git show dd5873b88:notes/z126/UNROLL.md` and `scripts/z126_unroll.py` (the only lane files in `c284767f2..dd5873b88`).
Reviewer: Claude Opus (author: Astra). Focus: §§5–6, all §0 claims, §3–4 interfaces and certificates. §§1–4 were assumed as stated, but I checked their interfaces and the main identities.

## Verdict: **ACCEPT-WITH-FIXES**. Triage METHOD-CX / BARRIER-SCOPED is right; STATUS delta none is right.

There is no claimed proof and no major flaw. Every finite claim I replayed holds exactly. The §5 lemma and the "other primes" dichotomy are correct. I checked both by hand and by brute force. Four statements in §0, §4 and §6 are scoped looser than what is proved, or leave out adverse facts that a hostile reader would find in minutes (R2–R4).

## 1. What I checked, and how

**Author replay.** `(ulimit -v 680000; timeout 130 uv run … z126_unroll.py)` passes. It takes 37 s with a 36 MB RSS. The outputs match the note: 1330 walks, last separating moduli 421 and 475, 9 triples at 2521.

**Independent engines.** All were run in `mktemp -d` scratch, one process at a time, each under 35 s and 1 GB.

| claim | independent method | result |
|---|---|---|
| §3: every walk at 753001 (minima `p/4<X<p`) | My own C enumerator. It factors by trial division (no sieve), assigns each prime power of `4X²` recursively to a or b, and checks `F∣a+b`, the condition `max(a,b)≤2hX` and the identity (1) in 128-bit arithmetic. It also runs at 2521 and 20521. | 1330 walks; the set equals the author's `lists(p)` exactly. 2521: 107 walks, and N=1862 occurs only for (646,39786). 20521: (5148,1489950,15486262) with split (81,59488,839) is present. |
| §3: no payment at any term ≤2p² of the four walks | (a) The direct test (5) at each term: the divisors D of `(pX)²` with `D≡−pX mod F`, from a fresh trial-division factorization. (b) A separate C enumeration of **all** ES triples at p, with the least denominator `x≤3p/4`. It finds 167 triples, each checked against the identity. | Terms (3,3,2,18), as in the note. None pays under (a), and none is a denominator of any of the 167 triples under (b). |
| §3: no MINWIND direct trace | Type II traces `(y+z)/p` read off the full list of 167 triples, instead of the author's discriminant test | none equals 15603291, 2786531506 or 2 |
| §3: modular cut | Independently coded orbit-residue separation. It covers X:X, X:S, S:X, S:S and `S·N′≡S′·N`, plus the six slot ratios mod p and N inequality. | Separated, last useful moduli 421 and 475. The design is the same certificate design as the author's, in independent code. |
| §§1,3: interfaces | By hand: the CORNERS rows map to rows 1–2 (`X=Knrx`, `a=r²`, `b=4Kx²`, `N=11·1191²`). The split of row 3 gives J=4114 and `2040200=2·1010²`. The N=2 launch is u=649, w=999, v=299, with `2u²−v²=p`. The CAP_TO_ZERO packet at 2521 has y=118 and x+y=hr. | all consistent |
| §6 at 2521 | A brute-force list of all ES triples (9), with my own type and primitive-ratio extraction. The five primes are checked absent by period iteration. I recomputed `X₋₁, X₋₂` and the identities of (8) by hand. | Each of the 9 triples has a banned prime in AB, as claimed. The 29-adjacent class is 25≡−3 (mod 28). |
| §5 lemma | A brute-force period scan at 20521 for q=29,59 at levels k=1,2,3 | Exactly one adjacent-zero class at each level (13, 477, 16456 and 10, 2665, 114057), and one class 187 mod 1711. |
| §5 allocation at i=129 | Instead of the author's letter recursion, I recovered the letters from the two incident sums `X₁₂₈+X₁₂₉` and `X₁₂₉+X₁₃₀` (`=Jh r²` and `Jh·4Kx²`) | 59∣r₁₂₉ and 29∣x₁₂₉ ✓ |
| §5 "other primes" dichotomy | Brute force on all 308 walks at 20521, for q∈{3,5,7,11,13} with q∤pN(N−1). At levels up to t+2 I counted the adjacent indices per period and compared them with the prediction. | 661 cases with an adjacent pair, including 86 with t≥2 (both branches, v<t and v≥t), and **0 mismatches** |

**Hand checks of the proofs.**
* (2) from (1); N nonsquare, via a prime ℓ≡3 (4) with odd exponent in F.
* The reflection is the second root of `4NX²−4NSX+S(S+pN)=0`, which gives (3).
* Both identities in (4); (5) in both directions, including `uv∣X`; the bound `2p²` of §2 and the inequality (6).
* The mod-p geometric constancy `X₋X₊≡X²`, and the four cross-type denominator comparisons of §3. The rational denominators have `v_p=1`, and `Z/p≡1/4` cannot equal `S/(4X)`.
* §5: Δ has constant second difference mod q, and `Δ²+pS≡0`. Cayley–Hamilton gives `V³=4(N−1)(V+V²)`, so `q²∣V⁵`. `L^q≡I+q(V−V²/2) mod q²` (this uses q≥5), and the induction holds. The first coordinate of `W(0,0,1)` is `Np/2`. Equal valuations follow from `S(S+pN)=4NX_iX_{i+1}`, and the letter allocation follows from `X=Knxr` with `q∤Knh`.
* "Other primes": `det(v,Av)=4(N−1)c²`. The binomial lift needs t≥1 and q odd. B is trace-free, so `B=α(A−(2N−1)I)` and the first coordinate of Bv is `2α(N−1)c`.
* (8) both ways. The numbers of §4 and of §5 at 20521: `e=7`, `M=76·2477`, trace 2098019, `p+11=4·3·29·59`, trace 2112.

**Not checked.**
* That OFFAXIS (7) is equivalent to (5) (§1, "ratios … independent valuations"), beyond the interface.
* The full ℤ[√2] argument (I read it only; it is standard).
* The F1–F4 screens, except F1's Jacobi claim, which holds: every ℓ∣X has `(ℓ/F)=+1`.
* The priority and novelty claims against HSUPPLY and MINWIND.
* The "Remaining gap" paragraph, which makes no claim.
* §5 allocation patterns other than the one at i=129.
* The cut at any other prime.

## 2. Required fixes

**R1 (§0 Label).** The finite parts are exact computations, so under AGENTS §3 they should be labelled **CERTIFIED**, not "EVIDENCE pending replay". Suggested wording: "CERTIFIED: author Python, plus an independent C/Python replay in `data/z126/xreview/REVIEW_UNROLL_OPUSB.md`, covering the walk list, payment, trace and separation at 753001, all of §6 at 2521, and §5 at 20521." Update the Review field to match.

**R2 (§0, last sentence; §5 heading).** "§5 supplies simultaneous prime-power factors on arbitrary walks" overclaims. What is proved is narrower:
* unconditional, all powers, independently allocatable: **only primes q≥5, q≠p, dividing N−1**;
* other odd primes q∤pN(N−1): only when an adjacent zero pair exists mod q. Unlimited powers then need `v_q≥t`; otherwise the adjacent valuation is capped at an exact value below t;
* q=2, q=3, and q∣N: nothing.

At N=2 (the universal launch), N−1=1, so §5 gives nothing; the note says this in its last paragraph, but it belongs in §0.

**R3 (§4, and "Eight steps out" in §0).** "Take the least new prime q>7" hides the fact that **3 and 7 are also new**: both are absent from walks 1–2 at every index (complete periods), and both are present on walk 3. 3 divides X₁ and X₂, and 7 divides X₃ and X₄. Moreover, 3 already pays **Type I** by §4's own second bullet:
* `e=[−p]₁₂=11`, `M=(p+11)/4=188253=3·62751`, `11∣1+3p`, `t=205364`;
* the triple is `(188253, p·188253·205364, 12886796364)`, checked exactly.

3 fails Type II (`11∤13`), and 7 fails both. So the "eight steps out" is an artefact of the cutoff q>7 together with the demand for both types at a single q. Required:
* list 3 and 7 with their indices and outcomes;
* say why q>7 is imposed, or drop "least";
* rephrase §0 as "the least new prime paying both types under this rule is 19, eight steps out; the new prime 3, at i=1, already pays Type I".

Also replace "the other escape … mentioned by the director" with a mathematical pointer (A,B=1,11, e=3 in (8)). A process reference does not belong in a note. Note too that this escape shows the §6 pooling rule **already pays at 753001 with the old factor 11**. That deserves a sentence in §0, since §0 currently reads as if leaving the component were necessary.

**R4 (§0 Result/Scope; §6).** The 2521 obstruction depends on excluding the packet's own parameter **h=7**. h=7 also divides N=2·7²·19. Since 2, 3, 23 and 47 all occur on the original walk, adding 7 to the alphabet makes two of the nine triples supported:
* Type II `(644, 2521·12, 2521·483)`, with A:B = 4:161 = 4:7·23;
* Type I `(636, 69748, 131876031)`, with A:B = 3:329 = 3:7·47.

§6 does say "not an alphabet also containing h, N …", but §0's phrase "even pooling the original factors with unrestricted exponents cannot supply" must carry the same scope, and should name this fact. Otherwise it reads as a stronger obstruction than it is.

**R5 (minor, form).**
* Define or point to "hard prime 20521".
* Terms such as "mark", "inventory", "pays" and "buys" are used before they are defined; one sentence in the screen paragraph would fix that.
* §3's rule list should say explicitly that cross-type retention is not included (for example a slot equal to another walk's N, or a ratio equal to a slot).
* §5's 20521 example and §4 should each say in one line that the paying factors come from N−1, or from an arbitrary choice of q, and not from any mechanism forced by the walk. §5 already says this; §4 says it only implicitly.

## 3. Debate / challenges, answered

* *Could another split at the same X re-enter the cut?* No. Every split at X lies on some walk among the 1330, and the X:X separation excludes them all. I confirmed this independently: no term ≤2p² of the component is a denominator of any of the 167 triples.
* *Is "unique adjacent class" stable for q∣N−1 at higher powers, or could wild lifts split?* No splitting. The induction is correct for q≥5, and the brute force at levels 1–3 for 29 and 59 agrees.
* *Is the "other primes" exact cap (v<t) real?* Yes. Of the 661 brute-force cases, 86 have t≥2, and both branches occur.
* *Is the counterexample at 2521 a statement about ES?* No, and the note does not claim that. It is a counterexample to the method "fund both letters from one orbit's X-alphabet", and it is defeated by h (R4).

## Appendix: the independent engines (verbatim core)
```c
// walks.c — usage: ./walks P > list   (prints X0 X1 N a b h)
// Independent enumeration of integral-slot walks (UNROLL (1)) by their minimum vertex.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 P; static u64 X, F; static u64 pq[40]; static int pe[40]; static int np;
static long cnt=0;
static void pr128(u128 v){char b[64];int i=63;b[i]=0;if(!v){putchar('0');return;}while(v){b[--i]='0'+(int)(v%10);v/=10;}fputs(b+i,stdout);}
static void rec(int k,u64 a,u64 b){
  if(k==np){
    if(a>b) return;               // unordered; a==b only for a=b=1
    if((a+b)%F) return;
    u64 h=(a+b)/F;
    u128 fx2=(u128)4*X*X; if(fx2%((u128)a*b)) {fprintf(stderr,"bad\n");exit(1);}
    u128 J=fx2/((u128)a*b);
    if((u128)a>(u128)2*h*X || (u128)b>(u128)2*h*X) return;
    u128 N=J*h*h, Sa=J*h*a, Sb=J*h*b; u128 s=Sa<Sb?Sa:Sb;
    // check (1)
    if(Sa*Sb!=(u128)4*N*X*X || Sa+Sb!=N*F){fprintf(stderr,"eq fail\n");exit(1);}
    printf("%llu ",X); pr128(s-X); putchar(' '); pr128(N); printf(" %llu %llu %llu\n",a,b,h); cnt++;
    return;
  }
  u64 q=pq[k]; int E=pe[k]; u64 w=1;
  rec(k+1,a,b);
  for(int i=1;i<=E;i++){ w*=q; rec(k+1,a*w,b); rec(k+1,a,b*w);}
}
int main(int argc,char**argv){
  P=strtoull(argv[1],0,10);
  for(X=P/4+1;X<P;X++){
    F=4*X-P; u64 t=X; np=0;
    int e2=2; while(t%2==0){t/=2;e2+=2;} pq[np]=2;pe[np++]=e2;
    for(u64 d=3;d*d<=t;d+=2) if(t%d==0){int e=0;while(t%d==0){t/=d;e++;} pq[np]=d;pe[np++]=2*e;}
    if(t>1){pq[np]=t;pe[np++]=2;}
    rec(0,1,1);
  }
  fprintf(stderr,"walks %ld\n",cnt);
}
```
```c
// sols.c — usage: ./sols P   (all ES triples x<=y<=z, x least)
// All ES triples 4/p=1/x+1/y+1/z, x<=y<=z, x least denominator.
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static void pr(u128 v){char b[64];int i=63;b[i]=0;if(!v){putchar('0');return;}while(v){b[--i]='0'+(int)(v%10);v/=10;}fputs(b+i,stdout);}
u64 dv[200000];
int main(int c,char**v){u64 p=strtoull(v[1],0,10);long n=0;
 for(u64 x=p/4+1;4*x<=3*p;x++){u64 F=4*x-p,t=x;int nd=1;dv[0]=1;
  for(u64 q=2;q*q<=t;q++) if(t%q==0){int e=0;while(t%q==0){t/=q;e++;} int m=nd;u64 w=1;for(int i=1;i<=2*e;i++){w*=q;for(int j=0;j<m;j++)dv[nd++]=dv[j]*w;}}
  if(t>1){int m=nd;u64 w=1;for(int i=1;i<=2;i++){w*=t;for(int j=0;j<m;j++)dv[nd++]=dv[j]*w;}}
  u128 px=(u128)p*x;
  for(int j=0;j<nd;j++) for(int k=0;k<3;k++){u128 D=dv[j];for(int l=0;l<k;l++)D*=p;
    if(D>px) continue; if((px+D)%F) continue; u128 y=(px+D)/F; u128 E=px*px/D; if((px+E)%F){fprintf(stderr,"z?\n");exit(1);} u128 z=(px+E)/F;
    if(y<x) continue;
    // verify 4xyz = p(xy+xz+yz)
    u128 X=x; if((u128)4*X*y*z!=(u128)p*(X*y+X*z+y*z)){fprintf(stderr,"id fail\n");exit(1);}
    printf("%llu ",x);pr(y);putchar(' ');pr(z);putchar('\n');n++;}
 }
 fprintf(stderr,"triples %ld\n",n);}
```

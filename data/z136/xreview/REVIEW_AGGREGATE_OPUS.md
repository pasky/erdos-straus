# Hostile cross-lab review — notes/z136/AGGREGATE.md at `1e2342888`

Reviewer: Opus 5.5 (Claude), side session z136-raggregate. Author: Astra (GPT). Scope as requested: §§0–3
(armed test, arithmetic/sign obstructions, Gallagher construction, all-height cut, 3361 product zero) plus
`scripts/z136_aggregate.py`. §4 **not reviewed** beyond a spot check (below). No changes made to the work.

**Verdict: ACCEPT-WITH-FIXES.** No error found in any main deduction; fixes are expository/robustness.
**Triage:** agree METHOD-CX / BARRIER-SCOPED; STATUS delta none (agree). No ES claim, no CLAIMED proof.

## 1. What was checked by hand (line by line)

* **(1)**: `RT=4H+p`, `H=4xy−x−py`, `p∤H` iff `p∤xT`, `gcd(H,x)=gcd(H,y)=h`, and `H|xy ⇔ H|h²` (prime-by-prime
  valuation argument, both orderings of `v(x),v(y)`). Correct.
* **(2) is exactly the common doubled word on X and S**: non-p part of cost divides `gcd(x²,y²)=h²`; Jacobi
  sign of every odd ℓ|y at `T=4y−1` is + (reciprocity), 2 is + when `y` even (`T≡7 mod 8`), so the p-exponent
  must be ±1. Existence via `R,T|F`, `R≡−p, T≡−1 mod 4d`; `p∤x` is automatic from `p∤F`, `p∤y` is not
  (correctly "retained"). Correct.
* **(1) ⇔ enlarged overlap with V=1, F=RT, U=4H**; "pays 16/p" side remark (4|h, 4|xy/H). Correct.
* **Sign split** a=V / a<V / a>V: `u=(U,h)`, `U|u²`, `u|a−V` (needs `p∤u`, true), `u<p ⇒ RT<p`, `u≥p`
  impossible via `RT≥3h(4h−1)>max(h²,p)` and `aRT≥VRT+RT`. Correct.
* **Examples** 193 and 2521: x,y,h,H, `UV=h²`, `RT|F`, a, coprimality, `RT>p`, `H∤h²`. Correct.
* **HSUPPLY §10 pivots at 193**: X: `A=s=1, n=5, B=1, J=16, G=38, t=(4·16·38·5−1)/193=63=25+38`, `H=608`,
  `d=2432−193·63<0`; S: `G=254, J=1, t=5, H=254, d=1016−965=51`. Both reject by (11). Correct.
* **F2 controls** (131;5,7,4) and (241;7,23,2): x=17,y=1 resp. x=31,y=3; F=525=3·5²·7, 483=3·7·23; UV|4. Correct.
* **§2 static exclusion (5)**: digit grouping (prime powers OK), erasure via `W≡1/(4q^δ)` mod L, rational case
  (positivity at q; 2-adic ⇒ k=0; q-valuation ⇒ f=2e; sign ⇒ e=±1 ⇒ δ=1 ⇒ word `(pq²)^{±1}`, also when equal
  primes sit in opposite-digit groups), non-rational case `O(D^{4/5+o(1)})` bad labels. Correct.
* **§2 label choice**: signs `(q/p)=(2/q)=−1`, `(L/p)=(−1/L)=−1`; BV moduli `9240q≪√Z`; spacing/prime-divisor
  avoidance of `L≡q^{±2} mod L′`. Checked `(W,M)=1` for X and Y budgets at every label incl. q, class by class
  (8, 3·5·7, 11, q², other labels, own label). Note: S budgets contain 11 (`L≡−1 mod 11`) but S is handled by
  (4) alone, so nothing is needed there.
* **§2 moving part (6)**: size `O(Q^{12.8})<Z` resp. `O(Q^{.8})<q` in the small-groups case; `D₀≤P^{.81}`,
  `MD₀≤P^{.9}` absorbs the +1 term; ≤4 residues per large group; loss `(I+1)(log P)^4(Q^{−1/20}+log P/Q)=o(1)`
  since `log P=Q^{1/200}`, `I≤Q^{.005}`. Fixed-I: `M≤(log P)^{O_I(1)}` so Siegel–Walfisz applies.
* **Gallagher interface** against H4 Lemma 7b's exact (G0)/(G1): `U=P^η`, `U^{6c}≤x` iff `6cη<1`; relative
  errors `O(e^{−1/(κ_Gη)})`, `O(η^{−1}e^{−1/η})` as stated; ordering is sound (exceptional character depends only
  on Q via P, then one of its conductor primes is avoided in q and the labels, so it induces nothing mod M;
  conductors supported on {2,3,5,7,11} are finitely many and non-exceptional for large Q); induced/primitive
  correction `log M≪P^{1−η}`. Correct at the level of orders of magnitude (no explicit constants).
* **§2 pivots**: S: `n=q, J=y/q, d=(1+G)/q=(T+1+pq²)/(qT)>1`, t=q; X: `t=q²+G`, `d=(p+R)G/q−p(q²+G)<0` since
  `(p+R)/q<p`. Correct. Repair set `{q}` follows from the complete doubled list. Optimality claim: k distinct
  prime labels on both faces divide one `F≤64p⁷`, so `k≪log p/log log p`. Correct (construction constant
  ≈η/20000 vs. upper ≈7: order only).
* **§3 F≤64p⁷**: `uv|2h`, `R=2uvm−p≥uvm` when `uv≥p`, `g|m−pn≠0`, (7), all six congruences in (8) re-derived,
  `gV≠b` (else V=1 and `RT>u²+p`), both cases. **Correct but two steps are elided** (Fix A). Share vectors
  `(U,pV,pF/R)`, `(U,pV,F/T)` with sums `≤pF`; HSUPPLY §8 seed: all orbit sums are multiples of `4CJ>p^i≥p^{11}>64p⁸`.
* **3361 enumeration reduction**: low h (a-class mod 4h, bounds via least R,T); high h (`RT≥6h²`,
  `aU≤p/5` from `6aU≤U+p`, `V|(ap−U)²`, `a≤V` so `F−ap>0`, `4h|F−ap`). All correct; script implements them
  faithfully (Python `%` gives least nonneg reps; `isqrt` never sees a negative argument after the `4f≥6ap²` filter).

## 2. Independent replays (mktemp scratch, ulimit -v ≤900000, timeouts ≤120 s, one process)

1. Author script as given: output matches note exactly (`193 [16,6,12] [4,4,4]`, `2521 [16,6,12] [8,8,8]`, the
   three 3361 tuples); 43.3 s.
2. **Second engine (C, my code, source below)**: low h<p/2 enumerates **all** overlaps (2) (not only RT|F) by
   factoring F and pairing divisors; high h≥p/2 enumerates the product case via `aU≤p/5`, `V|(ap−U)²`, and
   **steps h over multiples of d=∏ℓ^{⌈v(UV)/2⌉}** up to `√(F/6a)` (no divisor enumeration of `F−ap`). At 3361:
   34 overlaps (2) with h<p/2, exactly 3 with RT|F (the note's three, all `h=3`), **0 coprime**; high part
   165,281 (a,U,V) items, none. Product lists agree exactly with `product_words` at 17 primes
   5,13,…,409 (`p≡1 mod 4` up to 113, plus 193, 241, 409). 2521 has 6 coprime product overlaps incl. the note's.
   Independence: different loop structure and code; the high-h reduction (`aU≤p/5`, `V|(ap−U)²`) is shared but
   was re-derived by hand.
3. **Misses with the exact criterion** (coprime a,b, `ab|Z`, `a+b≡0 mod L`, `(L,Z)=1` asserted, budgets asserted
   divisible) at all 2×2 labels × X,Y,S of 193 and 2521: all 12 empty. Also checked the word is doubled but not
   paying on X and S.
4. On all 291 overlaps found at 19 primes: `uv|2h`, `U≤u²`, `V≤v²`, `F≤64p⁷`. (The `uv≥p` branch of §3 with
   (7),(8) is **not exercised** by any found instance — h<p/2 forces uv<p; it rests on the hand check.)

Not checked: any instance of the §2 array (sizes astronomically large; asymptotic only), explicit constants,
the Gallagher/BV/SW literature (taken as imported via H4 Lemma 7b), §4 (Chebotarev/Hooley tail, graded lowering,
three-marker separation; spot check only: markers `≡−1 mod 8p,ℓ` make every target share a nonzero square and
pivots preserve units/square ratios since −1 is a nonsquare — fine), BRACE/VEER/HSUPPLY themselves, priority.

## 3. Required fixes (by location)

* **A (§3, both bullets).** "Including u≤2pV this gives u≤4p²" silently needs `V≤v²≤2p/b≤2p` (from `bv²≤2p`), so
  `4pV/v≤4pv≤4p√(2p)`; likewise "v≤4√2p³" needs `u²≤2p²/b` and `U/u≤u`. Add these clauses. In "both arms cannot be
  large" the reason is `U≤u², V≤v²` (not `UV≤(uv)²`).
* **B (§1 heading "Six misses").** It is six per prime, twelve in total; say so.
* **C (§3 end).** "can even produce one side of such an overlap" — make explicit that the cut needs an actual X–S
  overlap (both R and T) since `F≤64p⁷` uses both labels; it does not exclude an X-only doubled-word triple.
  "This compares with every opposite label…" is unclear; rephrase or drop.
* **D (script, robustness).** Replace `//4` budgets by asserted exact divisions; assert `H>0`, `h²%H≠0` (the claimed
  failure of (1)), `p∤T`, and print `a`. Results unaffected (checked).
* **E (§0).** Review line → this file; CERTIFIED line can now cite an independent second engine (§2 item 2 above,
  with the stated shared high-h reduction). §4 still owes a review: keep its label pending one.
* Optional (§2): note that `(W,M)=1` is claimed only for X,Y budgets (S budgets contain 11), and that "optimal
  order" is up to a large constant (≈η/20000 vs 7).

## 4. Replay source (second engine)

```c
/* Independent replay (Opus review) of AGGREGATE §3 3361 product test.
   Low h<p/2: ALL overlaps (2) R|F,T|F (not only RT|F), via factoring F and divisor lists.
   High h>=p/2: product case F=aRT via a*U<=p/5, V|(ap-U)^2, h stepping over multiples of
   d=prod l^ceil(v(UV)/2) (no divisor enumeration of F-ap). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned long long u64; typedef __int128 i128;
static u64 P;
static u64 gcd(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
static int factor(u64 n,u64*pr,int*ex){int k=0;for(u64 d=2;d*d<=n;d+=(d==2?1:2)){if(n%d==0){pr[k]=d;ex[k]=0;while(n%d==0){n/=d;ex[k]++;}k++;}}if(n>1){pr[k]=n;ex[k]=1;k++;}return k;}
static int divs(u64*pr,int*ex,int k,u64*out){int c=1;out[0]=1;for(int i=0;i<k;i++){int c0=c;u64 m=1;for(int e=1;e<=ex[i];e++){m*=pr[i];for(int j=0;j<c0;j++)out[c++]=out[j]*m;}}return c;}
static u64 dv[200000],dv2[200000];
static long nall=0,nprod=0,ncop=0;
static void report(u64 h,u64 U,u64 V,u64 R,u64 T,u64 F,const char*tag){
  int prod = (F % ((i128)R*T)==0); int cop = gcd(R,T)==1;
  nall++; if(prod)nprod++; if(cop)ncop++;
  printf("%s h=%llu U=%llu V=%llu R=%llu T=%llu F=%llu prod=%d cop=%d\n",tag,h,U,V,R,T,F,prod,cop);
}
int main(int argc,char**argv){
  P=strtoull(argv[1],0,10);
  u64 pr[64];int ex[64];
  /* low part */
  for(u64 h=1;2*h<P;h++){
    int k=factor(h,pr,ex); for(int i=0;i<k;i++)ex[i]*=2;
    int nd=divs(pr,ex,k,dv); u64 hh=h*h, k4=4*h;
    for(int i=0;i<nd;i++)for(int j=0;j<nd;j++){u64 U=dv[i],V=dv[j];
      if(gcd(U,V)!=1||hh%(U*V))continue;
      u64 F=U+P*V; u64 fp[64];int fe[64]; int fk=factor(F,fp,fe); int nf=divs(fp,fe,fk,dv2);
      for(int a=0;a<nf;a++){u64 R=dv2[a]; if((R+P)%k4)continue;
        for(int b=0;b<nf;b++){u64 T=dv2[b]; if((T+1)%k4)continue;
          u64 x=(P+R)/4,y=(T+1)/4; if(gcd(x,y)!=h||x%P==0||y%P==0)continue;
          report(h,U,V,R,T,F,"LOW");}}}
  }
  /* high part, product case only */
  long items=0;
  for(u64 a=1;5*a<=P;a++)for(u64 U=1;5*a*U<=P;U++){
    u64 n=a*P-U; int k=factor(n,pr,ex); for(int i=0;i<k;i++)ex[i]*=2; int nd=divs(pr,ex,k,dv);
    for(int i=0;i<nd;i++){u64 V=dv[i]; if(gcd(U,V)!=1)continue; items++;
      u64 F=U+P*V; if(F%a)continue;
      /* d = prod l^ceil(v(UV)/2) */
      u64 m=U*V,d=1; int mk=factor(m,pr,ex); for(int t=0;t<mk;t++)for(int e=0;e<(ex[t]+1)/2;e++)d*=pr[t];
      u64 h0=((P+1)/2+d-1)/d*d; /* first multiple of d with 2h>=P */
      for(u64 h=h0; (i128)6*a*h*h<=F; h+=d){
        if((h*h)%m) continue; if(h%P==0)continue;
        u64 k4=4*h; if(F<a*P || (F-a*P)%k4) continue;
        for(u64 R=(k4-P%k4)%k4; R*a*(k4-1)<=F; R+=k4){ if(R==0)continue; if(F%(a*R))continue;
          u64 T=F/(a*R); if((T+1)%k4)continue; u64 x=(P+R)/4,y=(T+1)/4;
          if(gcd(x,y)!=h||x%P==0||y%P==0)continue; report(h,U,V,R,T,F,"HIGH");}}
    }}
  fprintf(stderr,"p=%llu all=%ld prod=%ld cop=%ld highitems=%ld\n",P,nall,nprod,ncop,items);
}
```

Build/run: `gcc -O2 -o ov ov.c && (ulimit -v 900000; timeout 120 ./ov 3361)` (0.16 s).

# Hostile cross-lab review: z126 WILD4 (Opus 5.5 on Astra work)

Object: `notes/z126/WILD4.md` at commit 1c914d624. `git diff c284767f2..1c914d624` touches only that note: the note ships no scripts or data, only two inline scripts.

**Verdict: ACCEPT-WITH-FIXES** for §§1–4, 6 and 7. The fixes are minor clarifications of labels and statements. Nothing in the mathematics is broken. **§5 (the Maynard block lemma: moments (9), the BV transfers and the choice of F) was not reviewed, as the brief asked.** Theorem C inherits that gap.
**Triage: METHOD-CX** (agreed). It gets one line in FRONTIER §6. **STATUS delta: none** (agreed). The note claims no ES result and none is implied: every constructed prime is ★-soluble.

## 1. What was checked by hand, line by line

* **§1 (the X-miss).** I checked the opposite-divisor criterion for `k/(pX)`, which needs `(k,pX)=1`. That holds because `(k,B)=(k,q)=1`, both following from p prime. Every coprime ratio of divisors of `pBq` has the form `p^i q^j A/C`, because `q∤B` and `p∤B`. Modulo H we have `p≡−4B` and `q≡−1`. Clearing denominators gives an integer of absolute value at most `4B²+B` or `2B`, which is less than H, so it must be 0. That leaves only the ratio `q^{±1}`, and `k∤q+1` excludes it. ✔. Only the shape of the ratios and the bound on H are used; the size condition plays no part.
* **§2, the parametrisation.** I matched it against z84 GEOM_LATTICE Thm 1 (II and I), with the letter dictionary e→d, b→a, d/t→b, f/d→c. In Type I, c divides a+b because p∤c. Least denominators: x is dab or dac, with `p/4<x≤3p/4<3Bq`. `(a,c)=1` holds in I. The identities (3) all check.
* **§2, all branches.** Each branch's case split covers its alternatives.
  * II with q|x: L<B is impossible by positivity and L=B is excluded by §1 (the note credits only §1). The sub-cases q|d, q|a and q|b give `a=ck` against `a<3B`.
  * II with q|c: `4(daet−B)q=4da²+e−k` forces `daet=B`, so `k≤4B²+B`.
  * I with q|x: the sub-cases q|c, q|d (`1<ke<q`) and q|a (`f|dA²k²+4(L−B)²`) each fail.
  * I with q|b: c<q. The case j=0 reduces to the §1 ratio `p/f` with i=1. For j>0 I re-derived both halves of (5). Both `kf` and `4dc²+k²` lie in `(0,4q)`, so (6) `dcj=Bk` holds.
  * v-step: from `v|k` and `v²|k` I get `s=k/v²` and `(s,CJ)=1` (because `s<q`). That gives `d=sD` and `B=DCJ`. I checked `gcd(H,k/v) | C−J`. The bound `gcd(H,k/v) ≥ √H` holds prime by prime, since `(k/v)²=ks`. With `C,J≤B<√H` this forces `C=J=1`. Then `H=sv`, `v=g`, `x=B(q+1)` and `f=F`, and (7) and `F|q+2` follow, using `(F,4Bq)=1` and `q>F`. ✔
* **Sufficiency and uniqueness.** I checked `F|4da²+1` (via (7) and `(F,k)=1`), `4dac=p+F`, `Fb=pa+c`, `q|b` (since `pa+g≡−g(q+1)+g≡0`), the relation `4dab=pe+1`, and `1≤b/q=(4Ba−g)/F<q`. Every parameter was forced in the necessity proof, so the triple is unique. ✔
* **The unmarked Type II companion.** At `x′=B(q+1)` the shift is `4x′−p=F`. The divisors u=q+1 and v=1 are opposite mod F and coprime to F. This gives `(B(q+1), pB(q+1)(q+2)/F, pB(q+2)/F)`, which contains no q. ✔ Checked numerically at p=465089.
* **Lemma B.** Every inequality checks:
  * `c≥p/(8B)` gives `da<2` and `e≤5`, so `ke+4B` lies in `(0,p)`;
  * otherwise `a>p/(2k)`, `dc<k/(2B)`, and `dj<(k+4B)/(4B)<k/(2B)` (which needs k>4B);
  * the identity `4Bfb=p(a+j)` holds, so `f|a+j` and `f|4dj²+1≤k²+1`;
  * the identity `(16Bdcj−k)a=4Bjf+4Bc+kj` holds, so `a<4k³<p/(2k)`. ✔
* **§4 CRT construction and signs.**
  * The forms: `P_i=M_{ij}P_j−k_{ij}`, `k≡−u≡−1 mod 8`, and `k≡1−M mod ρ`.
  * The difference trick: `T_{ij}(h)−M_{ia}T_{aj}(h′)=k_{ia}+(h−h′)M_{ij}`, which is odd, hence nonzero and fixed. With fewer than 5N forbidden residues at primes greater than 6N+11, conditions 1–3 can be met.
  * Admissibility at primes of k (and of F for bit one): the values are `−T_{aj}(1)` and `−T_{aj}(2)`, with condition 2 covering later indices.
  * Signs: `(q/p)=(p/q)=(−k/q)=(q/k)=(−1/k)=−1`, using `p≡q≡1 mod 4` and `q≡−1` at every prime of k (all of which divide H). The primes of B are residues, from u being a square at the odd primes and `u≡1 mod 8`. `(p/k)=(4Bq/p)=−1`.
  * `q^g≡−1 mod k` because `k|H²`, `gH=k` and g is odd.
  * The ★ word: `4/p=1/(Cp)+1/(Cz)+1/(Cpz)`.

  All ✔.
* **(8), the negative continued fraction.** It follows from the remainders `(g−i)H+i`, an arithmetic progression with step `1−H`, ending at `(s+1)g−1` and then 1. Numerically it agrees for both §6 primes. It does **not** hold for general (1) instances with `q≢H−1 mod k`: at p=465089 the expansion is `[[4,4307,3,4,2,2]]`. The note scopes (8) to "here", so no error.
* **§5 pattern extraction (the combinatorics only).** The number of edge-disjoint m-sets is ≫t². The union over the at most `t^{3t}` t-subsets of blocks is bounded against `exp(−c_m t²)`. The count of occupied blocks is at least the number of primes minus the number of same-block pairs. ✔. The moments and transfers were **not** checked.
* **Lemma D.**
  * Sufficiency: `T|h²` holds prime by prime, `dcj=D`, `dc²=T`, and `k(f+p)=4dc(c+jq)`. Since `(k,D)=1`, a is integral. Identities (11) hold, `(f,dc)=1` since `dc≤D<p`, then `f|4Ba−j` and `b=ql`, and finally `e=(a+b)/c` with `4dab=pe+1`.
  * Necessity: `f|E` because `E=f(dcl−B)`; `T|D²` because `D²=T·dj²`. Primitivity is not used.
  * The noncoprime extension: the reduced split, scaling by w, `v|w`, and w=v works. ✔
  * The counterexample at 2521 (B=79, k=7, U=14) checks.

## 2. Independent replays (mktemp scratch, `ulimit -v ≤1.5 GB`, single process; each run under 17 s)

* Both inline scripts in the note pass unchanged.
* **I wrote an independent brute-force enumerator** in C (below). It lists all solutions of `4/p=1/x+1/y+1/z` with x≤y≤z, as divisors δ≤N of `N²` with `δ≡−N mod m`, where `m=4x−p` and `N=px`. I validated it against a naive `Fraction` enumeration at p=73, 409 and 2521 (7, 15 and 9 solutions).
* **Theorem A, 10 instances satisfying (1), every one an exact match.** In each case "hit" means a solution with q dividing some denominator.

  | B | k | H | p (q) | case | hits | match |
  |---|---|---|---|---|---|---|
  | 1 | 27 | 9 | 465089, 478481 | positive | exactly 1 | the predicted triple, e.g. `(116280, 1744533837, 3494272130165696520)` |
  | 1 | 27 | 9 | 394529, 395321 | F∤q+2 | 0 | ✔ |
  | 1 | 35 | 7 | 863537, 865889 | g²∤k | 0 | ✔ |
  | 1 | 63 | 21 | 5401469 | positive | exactly 1 | predicted triple ✔ |
  | 1 | 63 | 21 | 5003813 | negative | 0 | ✔ |
  | 2 | 63 | 21 | 40094473 (q=5011817) | positive | exactly 1 | predicted triple ✔ |
  | 2 | 63 | 21 | 40008121 (q=5001023) | negative | 0 | ✔ |

  The k=27 instances have `g²|k` but not `g²∥k`. The two instances at p=863537 and 865889 include one with q a residue at p.
* **Lemma B, 2 instances** (B=1, k=27, q>10k⁴), both exact. In all solutions of 4/q, p divides no denominator:
  * q=5325767 (positive case), p=21303041: 665 solutions, 0 hits;
  * q=5316119 (negative case), p=21264449: 678 solutions, 0 hits.
* **Lemma D as an equivalence.** The setup:
  * I built the brute-force set of tuples `(B,k,U,T=dc²,f)`. It comes from every representation `(d,a,b,c)` of every Type I solution, **including non-primitive ones**, over every window with q>k and q|b, with D>0 and |U|≤60.
  * I compared it with the set obtained by solving (10), with the `v²|d` test added when `(k,U)>1`.

  The result:
  * The two sets are **identical** at p ∈ {73, 193, 409, 1201, 2521, 3361}.
  * The unit carries agree with the note: none at 2521, and only `(1,59,−1,29,3)` at 3361.
  * If only primitive representations are used, the sets differ at p=409. The tuple `(B,k,U,T,f)=(4,7,−2,52,7)` gives the representation `a=4, b=234=9·26, c=2, d=13`, which is non-primitive (gcd 2). Its primitive form `(a,b,c,d)=(2,117,1,52)` has q=26∤b′, although 26 still divides `dbc`. This is the basis of fix 1.

Not run: any check of the §4 construction on actual primes (S and ρ are astronomically large), and anything in §5. No B≥3 instance of A was run, because the size condition makes p too large for brute force.

## 3. Required fixes (all minor)

1. **§7, Lemma D: the scope of the converse.** Sufficiency can produce non-primitive representations with `gcd(a,b)>1` (p=409 above), so (10) is an equivalence with *all* representations `(dac, dbc, pdab)` with `a+b=ce`, not with §2's primitive table. The necessity proof does not use primitivity, so restate the converse that way. Also add `j>0` (so that `0<D`) to its hypotheses. Note that `ka≡c mod q` is automatic once q|b. For composite q, say explicitly that a miss in (10) excludes only solutions in which q divides b in some representation. This does not affect the 2521 claim as worded, but it does limit the phrase "can lose q".
2. **§0 label and §4, Theorem C.** Theorem C rests on the §5 block lemma, a self-proved Maynard variant with sketched transfers and no review. Mark it "PROVED rel. BV, *modulo the unreviewed §5 block lemma*". Consider replacing §5 with a citation: a "primes in many distinct blocks of a partitioned admissible tuple" statement in the style of Banks–Freiberg–Maynard (2016) may be directly available. I did not verify its exact form. Say where Dirichlet is used: as far as I can tell, ρ≡3 mod 4 needs only Euclid.
3. **§4.** "u a square modulo each prime of S" should read "u ≡ 1 mod 8 and u a square at each odd prime of S". The 2-part follows from W being divisible by 8, but `(2/p)=1` is what is used.
4. **Definitions.** ★ is used but not defined in the note. Give `p≡−1 mod ρ`, `ρ=4C−1`, and the identity for `4/p`.
5. **§2 II.** "L>B by §1" should read "L≥B by e>0, L≠B by §1". The same fix applies to the Type I `x=Lq` branch.

Optional: §6 checks only the positive triple, and "none by A" rests on the theorem. Pointing to the brute-force cross-check of A in this review (at small sizes) would strengthen §6.

## 4. Challenges and debate (not fixes)

* **The force of the result.** WILD4 refutes a specific forcing rule: that a negative prime retained in a failed window must be usable somewhere. It refutes it only in the regime `q>5B²k³`, `H>4B²+B+1`. It is a genuine METHOD-CX and it does not bear on supply. The note says this itself (Gap; "circular" remark on the companion `p+4B=F(…)` word). The §7 example at 197172049 shows that the size regime is essential to A's "nowhere" conclusion, so no all-negative-primes rigidity statement at a given p follows.
* **Is the obstruction trivially avoidable?** Yes: the companion Type II at `X+B` and the ★ word both solve p. As a guide for which rules *not* to use, the result is sound.
* **Falsifiers.** F1–F4 are correctly addressed: there are no odd-square or composite claims, no claim about C-even, and the ★ clusters are not models of ★ zeros.

## 5. Coverage

* **Checked:** §1, §2 in full (necessity, sufficiency, uniqueness and all inequalities), the Type II companion, Lemma B, §4's construction and every sign/reciprocity step, (8), §5's pattern-extraction bookkeeping, Lemma D with its noncoprime extension, and the §6/§7 numerics.
* **Not checked:** the §5 analytic moments and transfers; the content of the cross-referenced notes (z81, z104, z108, z120, z122), except z84 Thm 1; priority.

## Appendix: the brute-force enumerator (`es.c`, gcc -O2; usage `es p Q` prints every solution with Q dividing a denominator)
```c
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
int main(int argc,char**argv){ u64 p=strtoull(argv[1],0,10),Q=strtoull(argv[2],0,10),xmax=3*p/4;
 uint32_t*spf=calloc(xmax+1,4); for(u64 i=2;i<=xmax;i++) if(!spf[i]) for(u64 j=i;j<=xmax;j+=i) if(!spf[j]) spf[j]=i;
 u64 total=0,hits=0,pr[64],divs[200000]; int ex[64];
 for(u64 x=p/4+1;x<=xmax;x++){ u64 m=4*x-p,N=p*x; u128 N2=(u128)N*N; int np=0; u64 t=x;
  while(t>1){u64 r=spf[t];int e=0;while(t%r==0){t/=r;e++;} pr[np]=r;ex[np]=2*e;np++;} pr[np]=p;ex[np]=2;np++;
  int nd=1; divs[0]=1;
  for(int i=0;i<np;i++){int cur=nd;u64 pw=1;for(int e=1;e<=ex[i];e++){pw*=pr[i];for(int k=0;k<cur;k++){u128 v=(u128)divs[k]*pw;if(v<=N)divs[nd++]=(u64)v;}}}
  for(int k=0;k<nd;k++){u64 d=divs[k]; if((d%m+N%m)%m) continue; u64 y=(N+d)/m; if(y<x) continue;
   u128 z=((u128)N+N2/d)/m; total++;
   if(x%Q==0||y%Q==0||z%Q==0){hits++; printf("HIT %llu %llu %llu%018llu\n",(unsigned long long)x,(unsigned long long)y,
     (unsigned long long)(z/1000000000000000000ULL),(unsigned long long)(z%1000000000000000000ULL));}}}
 printf("p=%llu Q=%llu total=%llu hits=%llu\n",(unsigned long long)p,(unsigned long long)Q,(unsigned long long)total,(unsigned long long)hits);}
```
The output carries leading zeros in z (strip them with `sed 's/ 0*\([0-9]\)/ \1/g'`). The Lemma D comparison script took each Type I triple, enumerated `dc | gcd(x,y)`, and kept every representation with `d|dc` and `c|a+b`. It then compared the result against the (10) enumeration with the `v²|d` filter. It is not committed, since only this file may be written, but the description above is enough to reproduce it.

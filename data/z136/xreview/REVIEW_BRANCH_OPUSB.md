# REVIEW — z136 BRANCH (pin 6832dccd9), independent hostile review (Opus, B)

Reviewed: `notes/z136/BRANCH.md` and `scripts/z136_branch.py` at 6832dccd9 (diff fe0055107..6832dccd9, lane files only).
Context read: BILATERAL §1, WEDGE §§1–4, HSUPPLY §7 (8)–(9) and §11, POINTWISE_SIZE Thm C (statement only).

**Verdict: ACCEPT-WITH-FIXES** (all fixes minor; no mathematical error found). No ES proof/disproof claimed or implied.
Triage agreed: BARRIER-SCOPED / METHOD-CX; STATUS delta none. §5 may be upgraded EVIDENCE → **CERTIFIED** (second engine below).

## 1. Independent replay of the 2521 certificate (second engine)

* Author script: `(ulimit -v 800000; timeout 30 uv run … scripts/z136_branch.py)` → `198 9 [...13 labels]`, `dyadic slot matches vetoed: 17`, 1.7 s. Reproduced.
* **Independent engine** (`enum.c` below, C, brute force over the least denominator): all solutions of `4/p² = 1/x+1/y+1/z`,
  p=2521, x over `(p²/4, 3p²/4]`, all ordered coprime `(U,V)` with `UV | p²x`, the **general** integrality test
  `g | (p²x/UV)(U+V)` (g=4x−p²; this matters when p|x), exact verification of every hit in 128-bit. It does **not** use the
  author's `min(C,F) ≤ 2p^{3/2}` bound nor the author's payment enumeration. 5.8 s, one process, <1 GB. Output: **207 solutions**.
* Independent Python classifier/checker (`check.py`, own code, exact `Fraction`):
  * valuation patterns: every solution is either p·(ES solution of 4/p) (**9**) or has p-valuations exactly {0,1,2} (**198**);
    no other pattern occurs (confirms §1's "exactly" at 2521). Payment list equals the 9 in the author's run (incl. §3's
    `748, 4004, 17·91·11·p`).
  * every donor: recovered `(a,b,c,D)` with D = gcd(Z,A,T); asserted (1), pairwise coprimality, `p∤Dabc`; (2)
    `Cr=p+4Db², rF=1+4pDc², CF=p³+4Da²`; `rCF=C+pF+2p²+p³r`; `C,r,F≡3 (4)`; (3) `χ(ac)=χ(C)=−1`; `min(C,F)≤2p^{3/2}`
    (so the author's search bound is confirmed a posteriori); §2's `R,N=Ar, Rb=c+ar², (1+16g)/R=F, (1+4h)/R=4rT−p`;
    the §2 pivot `r/Z+1/(pAr)+1/(rT)=4/p`.
  * §3 Proposition by **brute force** over all 6 grade triples on all 198 donors: regrade exists ⇔ `ab|P₂ or bc|P₂`
    (2521 is outside the `p+1` exception: p+1=2·13·97). 7/198 donors regrade; source (8,207,145,960) has none;
    (17,4,91,23366) regrades only via (1,0,1) with d=11 as stated.
  * §5 isolation, my own implementation of the necessary conditions derived independently from the orbit invariant
    (§2 below): card/label disjointness (donor cards T,A,Z,rT,rA,C; payment cards = p-free denominators), ray squareclass
    test (squarefree kernels), slot test = equal v₂ of base + odd-prime veto in **both** directions with the grade-parity
    from each orbit's own exponents (payments included with their own grades, not just by "not divisible by 8").
    Result: **17 dyadic slot coincidences, 0 surviving transitions**. Matches the author.
  * Numerator-eight F2 examples at 131, 241 verified.
* Extra observation (not in note): applying the same screens to every donor as a source, **the stated source is the only one
  of the 198 that is isolated**. So the example is a selected unique case; this is fine for a METHOD-CX but should be said.

Coverage: p=2521 only; the finite claims of §3 (example) and §5 completely; the §1 classification only at 2521. Not checked:
any other prime; the HSUPPLY §11 remark; Lean.

## 2. Line-by-line on the theory

**§1.** Checked the classification proof: `UV|p²T`, `C|U+V` (`(C,pT)=1`), `(T/C)=+1` (odd q|T: `(q/C)=(−1/q)²`; `C≡7 (8)` if
2|T), `(UV/C)=(−V²/C)=−1` ⇒ p to odd power in UV, hence exactly once, and `v_p(s)=1` gives valuations (2,1,0). Coprimalities
"by reduction" OK (a common prime of a,c would divide pb). (2),(3) verified symbolically and numerically. Sentence "p cannot be
replaced here by an odd square with unit data" is cryptic (fix F4).

**§2.** All identities in (4) verified; the two "shortages" `r|Dc²`, `r|Db²` impossible since `pr=4Dbc−1`. Correct.

**§3.** All six nonconstant binary grade triples covered: (0,1,0)⇔ab|P₂ with d>0 from `4Dab>p²−1`; (1,0,1)⇔bc|P₂ with
`4bc·d=p+r` (integrality since p∤4bc); (0,1,1)⇒4ab|p−1 and (0,0,1)⇒4bc|p−1 (uses `(r,bc)=1`, r odd), both subsumed;
(1,j,0)⇒`a|p^{1+j}−1, c|p^{2−j}−1`⇒`ac|p²−1`, and a χ-negative prime of p²−1 must be ≡3 (4) dividing p+1 (2 is χ-positive
as p≡1 (8)). ★ identity checked. WEDGE paragraph: with u|v, g=u, a=1, (4) gives `4Bhet=h+e+pt`, letters pairwise coprime,
`ht=fu²t | (p²−1)²`; symmetric case `4ftu²|C+1` & `u|D` ⇒ `4ab|p²−1`. Correct. HSUPPLY (9) violation `pc>a` correct (and is
already HSUPPLY §7 "one zero exponent, r=1" — the note says so).

**§4 Theorem (CONDITIONAL on Dickson).** Hardest part; checked step by step, no gap found:
* Sign lemma: both equal-grade shapes give `L≡3 (4)`, `(q/L)=χ(q)` for every prime of UV (`L≡7 (8)` when UV even), and
  `(UV/L)=−1` from `L|U+V`. Correct. Consequence (6) with `χ(m)=χ(f)=−1` correct in both δ cases.
* Large letters: `Q_i|f+δ` ⇒ f≫p (δ=p via `a_i f−b_i≡0 mod Q_i`, the degenerate `a_i f=b_i` killed by the sign);
  m≪p in both size cases; `m≡H_i (mod Q_i)` with H_i a fixed nonzero rational (distinct primitive forms are non-proportional);
  j bounded; `B_ih_im≡A_ih_i+jb_i (mod p)` with a nonzero bounded right side ⇒ χ(m)=+1. Order of quantifiers is right:
  prefix → h_i, W, shapes, bounds → M; raising M later keeps the bounds.
* Small letters: auxiliary affine forms `u+pv`, uv|W, with prime residuals; all primes of `fm=u+pv` χ-positive ⇒ χ(f)=+1.
  Correct. This also kills the q|p+1 exception (pair (1,1)).
* Planting: donor `C=Q, a=A, b=1, c=(p+A)/Q, D=(p²+Q)/(4A)` verified (A|p²+Q from Q≡−t², 4|p²+Q). Consistency check: by
  reciprocity `(p/Q)=(−A/Q)=−1` automatically for both A mod 4, as §1 demands. ★ with K: the exclusion `u−Kv≠0` is exactly
  what prevents K|W (otherwise the pair (K,1) of the ★ payment would be funded and the small-letter form p+K, divisible by q,
  could not have a prime residual); handled correctly. Admissibility argument fine; 121 mod 840 is QR at 2,3,5,7.
* Novelty/overlap: the conclusion is an instance of the odd-square/character-mimicking principle of POINTWISE_SIZE Thm C
  (Mordell/Schinzel lineage). The genuine gain is that only **affine** forms need prime values (Dickson rather than H for the
  higher-degree `u(p)+pv(p)`), with the third letter unrestricted, plus simultaneous J donors and ★. Say this (fix F3).

**§5 invariants.** Re-derived: pivot root `X=p^h4Da_ja_kL_jL_k−p^{e_i}L_i`, odd, coprime off p to `Da_ja_kL_jL_k`; new sum
`S(S−u_i)/u_i` keeps the shape; `e_i+e_j` parity invariant; slot p-free part `Da_ja_kL_jL_k/L_i` in lowest terms; ray ⇒
two squareclass equalities; veto: ℓ|base on one side, ℓ∤ matching base ⇒ ℓ divides a complementary root ⇒ (if ℓ∤ slot letter)
the other two numerators are ℓ-units summing to 0 ⇒ `−a_na_m p^{e_n+e_m}` square mod ℓ. Script uses parity `(j+k)%2`, correct
for seeds with grades (0,1,2). Sound; valid for unbounded words. The `min(C,F)` bound proof is correct (r≥3).

## 3. Required fixes (by location)

* **F1 §0 Label / §5**: change "EVIDENCE pending independent replay" to "CERTIFIED (author Python + independent C/Python
  engine, this review)"; §0 Review: cite this file.
* **F2 §0 Result & §5 Example**: the isolation is relative to the stated move menu (denominator/ratio up to p-powers, seed
  cards only); add "under the §5 moves" in §0, and state that this source is the **only** one of the 198 donors passing these
  screens (selection effect; the other 197 are not shown isolated).
* **F3 §4**: one sentence placing the theorem as an instance of the POINTWISE_SIZE Thm C principle; the novelty is the
  Dickson-only (affine) hypothesis with an unrestricted third letter, plus planted donors/★.
* **F4 §1** last paragraph: rewrite "p cannot be replaced here by an odd square with unit data" so it says what is meant
  (the χ(C)=−1 step uses that the input square is p² with p prime; for an odd square s² with p∤s the analogue …).
* **F5 "Actual exit" para**: define "hard primes" (here: p≡121 mod 840 with large least nonresidue).
* **F6 script (optional)**: `main` relies implicitly on `v₂` of the source's bases (6,9,9) exceeding 2 for the payment
  check `w % 8`; assert it explicitly, or apply the slot test to payments as well (I did; same result).

## 4. Not checked

Primes other than 2521; WEDGE/BILATERAL beyond the quoted identities; HSUPPLY §11 triviality remark; Dickson admissibility
beyond the argument as written (no numeric instance of the §4 construction was built); priority literature search.

## 5. Replay

Scratch `mktemp -d`; `gcc -O2 enum.c -o enum; (ulimit -v 800000; timeout 120 ./enum > sols.txt)` → 207 lines
(sha256 prefix 362e00824b3be78d); then `check.py` (own classifier/screens, 0.3 s; prints `198 9`, `exception False donors with
a regrade 7`, `dyadic matches 17 surviving transitions []`, `isolated donors by these tests 1`). Engine source:

```c
// Independent: all solutions of 4/P = 1/x+1/y+1/z, x<=y<=z, P = p^2 (p=2521). Brute over x.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static void pr128(u128 v){char b[50];int n=0;if(!v){putchar('0');return;}while(v){b[n++]='0'+(int)(v%10);v/=10;}while(n--)putchar(b[n]);}
int main(){
  const u64 p=2521, P=p*p; u64 X=(3*P)/4+1;
  int *spf=calloc(X+1,sizeof(int));
  for(u64 i=2;i<=X;i++) if(!spf[i]) for(u64 j=i;j<=X;j+=i) if(!spf[j]) spf[j]=i;
  long cnt=0;
  for(u64 x=P/4+1; x<=X; x++){
    if(4*x<=P) continue; u64 g=4*x-P; if(3*P<4*x) break;   // need 4/P <= 3/x
    u64 N=P*x; u64 q[20]; int e[20]; int k=0; u64 t=x;
    // factor N = p^2 * x
    int ep=2; while(t%p==0){t/=p;ep++;}
    while(t>1){u64 r=spf[t]; int c=0; while(t%r==0){t/=r;c++;} q[k]=r;e[k]=c;k++;}
    q[k]=p;e[k]=ep;k++;
    // enumerate coprime (U,V) with UV|N
    static u64 Us[200000],Vs[200000]; int m=1; Us[0]=1;Vs[0]=1;
    for(int i=0;i<k;i++){int m0=m; u64 pw=1; for(int c=1;c<=e[i];c++){pw*=q[i]; for(int j=0;j<m0;j++){Us[m]=Us[j]*pw;Vs[m]=Vs[j];m++;Us[m]=Us[j];Vs[m]=Vs[j]*pw;m++;}}}
    for(int j=0;j<m;j++){u64 U=Us[j],V=Vs[j]; if(U>V) continue;
      u64 M=N/(U*V); if(((M%g)*((U+V)%g))%g) continue;
      u128 s=(u128)M*(U+V)/g; u128 y=s*U, z=s*V; if(y<x) continue;
      // verify exactly: 4xyz == P(xy+xz+yz)  -- avoid overflow: check 4/P-1/x == 1/y+1/z via g*y*z == N*(y+z)
      // g*y*z = g*s^2*U*V ; N*(y+z)=N*s*(U+V) -> g*s*U*V == N*(U+V)
      if((u128)g*s*U*V != (u128)N*(U+V)) {fprintf(stderr,"bad\n");return 1;}
      printf("%llu ",x); pr128(y); putchar(' '); pr128(z); putchar('\n'); cnt++; }
  }
  fprintf(stderr,"solutions %ld\n",cnt); return 0;}
```

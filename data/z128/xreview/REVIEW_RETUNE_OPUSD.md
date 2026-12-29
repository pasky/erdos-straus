# Hostile cross-lab review (Opus) — RETUNE §4 extension at 7fd677bff

Target: `git show 7fd677bff:notes/z128/RETUNE.md`, diff `75851eccb..7fd677bff` (only `notes/z128/RETUNE.md` §4 changed: +11/−3; no script or data in the diff). Author lab: Astra (GPT). Reviewer: Opus (Claude). Scope of review: §4 extension, and §0 insofar as it should reflect §4. **§0 is unchanged by this commit.** §§1–3 not re-reviewed.

**Verdict: ACCEPT-WITH-FIXES.** The criterion (7) and the D=9 implication are correct elementary lemmas. They need a missing step (q∤h), one sharpening that partly undercuts the "release D" framing, and a priority/context pointer: the D=9 outputs are the known CAP_ZERO Prop S root-3 packets. No CLAIMED proof, no major flaw. Triage **NULL** stands, with STATUS delta none and no FRONTIER change; at most a merge into the existing CAP_ZERO S / fixed-x line in FRONTIER §6 if the orchestrator wants one.

## 1. Line-by-line check of §4

**The test (pre-existing paragraph, rechecked).** `k′Q″=p+4G′h²w²` and `Q″≡−1 (4G′h)` give `k′≡−p (4G′h)`. So `x′=(p+k′)/4≡0 (G′h)`, and `u′=hw` is a root at `k′`, with unpaid part `u′/gcd(u′,x′/G′)` dividing w. ✓. `k′≡3 (4)` since `p≡1 (4)`. ✓. Dropping `k′<p`: the derivation of (2) needs only `G|x`, `d|u`, `d|x/G` and `(k′,Gd)=1`, which gives `Q≡−1 (4Gd)`. Here `gcd(k′,x′)` divides `gcd(k′,p)`, so `p∤k′` suffices. And `p|k′` would force `p|4G′h²w²`, impossible for `h<p`, `p∤G′w`. ✓. I re-derived (2) by hand: `4/p−1/x=k/(px)`, `k/(px)−1/(pC)=Gu²/(pxC)=h²/(pGab)`. ✓

**(7) necessity.** If q divides `p+4GD²h²` and `p+4G′h²w²`, then `q | 4h²(G′w²−GD²)`. The note cancels `4h²` **without saying why q∤h**. It is true: `q|k` and `4G u²≡−p (q)` with `q<p` make u a unit mod q, so `q∤h`, and q is odd. Sizes: `G′w²≤FB·B²=FB³` and `GD²≤FB²`. Branch 1: `F≤35B^{A}`, `q>B^{C₀}`, `C₀=100H²≫A+3`. Branch 2: `F≤35(log L)²`, `q≥ℓ>B^{A}`, `A=6H≥12`. Hence both lie in `(0,q)`, so `G′w²=GD²`. G is squarefree (`G|F`), so `G′=Gj²` and `jw=D`. Then the product is literally `kQ′`, and `Q″≡−1 (4Gj²h)` implies (7). ✓. Converse with `G′=G≤FB`, `w=D≤B`, `p∤D` (D≤B<p), q in `k′Q″=kQ′`. ✓. Old `Q′` excluded: `Q′+1=4C=4GDb`, h is odd (h=mv, m odd, v prime to 2) and `(h,GDb)=1` (`(h,x)=1` and `kb=a+dh²`). ✓

**The D=9 variant.**
* §1 admissibility: in (5), `−p+36Fc` is a unit at 3 (`p≡1 (3)`), and `k≡3 (8)`. ✓
* `3∤F` holds in both branches (`ℓ>7`, `b≥13`). ✓
* `d=9` exactly: `v₃(u)=2` since `3∤mv`. ✓
* `Q″≡−1 (12Gh)` with `lcm(4,12Gh)=12Gh` gives `3Gh | x′`, so `h′=9h/gcd(9h,x′/G)∈{1,3}`. ✓
* If `h′=3`: `v₃(x′/G)=1`, so `3∤a′`. Then `k′b′=a′+27h` gives `3∤b′`. Both slots are multiples of 3 (`d′=3h`). ✓
* So 4/p = 1/x′ + 1/(pC′) + 1/z with `den z=9`, `r=3`, `rad r | y=pC′` and `v₃(r)=1`. That is cap ≤1 in the STATUS §1B capped relaxation. ✓. The phrase "reduced square denominator 9" should read "the third term is 1/z with den z = 3²".
* Why D=9 and not D=3: with D=3, a cofactor 3 need not divide `y`, so the packet is unlinked. The note's choice is right but unexplained.

## 2. Substantive critique

**(a) Under q-retention, releasing D buys nothing for full payment.** (7)'s proof shows that every q-retaining switch has `G′=Gj²`, `w=D/j`. Full payment in the new state needs `Gj²·(hD/j) | x′`, i.e. `Q″≡−1 (4GjDh)`. The weakest case, j=1, is exactly the "keep exact G,u" condition `Q″≡−1 (4Gu)` from the previous paragraph. The note's "w=1 pays directly" corresponds inside q-retention to `G′=GD²` (needs `D²≤B`) and is **strictly stronger**. So the sentence "A better next test is to **release D**" is only true outside q-retention, i.e. on different integers `p+4G′h²w²` that the anchor does not see, or for partial (cap) steps. Inside q-retention, (7) is a partial step whose remaining debt divides D. The note should state this corollary explicitly. As written, the reader may infer that releasing D widens the route to ES at the anchored levels. It does not.

**(b) The D=9 variant is a known packet family and makes the descent irrelevant.** Replay (§3) found 4 cap-1 outputs. At 1201 and 2521 they have `k′=11`, `G=1`, and at 2521 the output is literally `(x,y,z)=(633, 826620774, 1305878/9)`. That is the CAP_ZERO §3 **Prop S** packet (`m=11 | 9p+4`, K=633), whose fixed-x integral completion is **certified impossible**. The general-G D=9 family contains the S-type packets. So:
* the one-prime variant produces a known root-exactly-3 cap-1 family;
* its next step (removing the last 3 at fixed x′) can fail (2521);
* the note should cite `notes/z81/CAP_ZERO.md` §3 (Prop S and the 2521 fixed-x counterexample) and claim no novelty.

Also, `D=9` is a fresh start (`D_0=9`). Along the online path `D_i` grows by `r_i | h_i`, so D=9 is never the end state of a nontrivial descent. The variant is therefore a single-level criterion on any level with `9 | x/G`, and the retuning plays no role in it. "allowed on its own by §1" hints at this but should say it plainly.

**(c) Relevance of q-retention.** The hypothesis is natural only because §3's constant-G variant carries the root through q. Without it, the restriction `G′≤FB`, `w≤B` alone says nothing. That is fine but worth one clause. "Retaining q in either factor" should read "q | k′Q″".

**(d) Falsifier screens.** No supply is claimed, so F1–F4 are not engaged. Cap 1 at hard primes remains open unconditionally (FRONTIER: bounded cap open; prime-root cap 1 CONDITIONAL on HC). The D=9 route meets the 2521 fixed-x obstruction (above), which the note's "No conflict at 2521" (F4) does not address. It should, at least in §4.

## 3. Independent replay (scratch `mktemp -d`, uv offline, `ulimit -v 2000000`, `timeout`, one process, 1.4 s)

Coverage:
* the first 14 hard-class primes ≥1000 (1009…5209);
* all `k≡3 (4)`, `k<min(p,1500)`;
* squarefree `G|x`, `G≤60`, `3∤G`, `9 | x/G`;
* roots `u=r+tk`, `t<30`, with `9|u`, `3∤u/9`, `(u/9,x)=1`, `h>1`;
* exact `Fraction` check of (2) for every state.

Results:
* 1208 states with d=9 exactly.
* All divisors Q″ of `p+4Gu²` with `Q″≡−1 (4Gh)`: 17 switches, every one with new unpaid part dividing 9, and Q″≠Q′ always (asserted).
* 5 met the strengthened `−1 (12Gh)`: 4 cap-1 (den z = 9, 3∤a′b′, 3 | x′, C′) and 1 ES solution.
* q-retention congruence: for every odd prime q|k (k<800, G≤30, first 2 roots), G′<40, w<12 with `q | p+4G′h²w²`: 223 045 checks of `G′w²≡GD² (q)`, 0 violations.

Not checked:
* the equality step at real sizes (small p have no `q>FB³` structure);
* any supply of (7);
* §§1–3;
* asymptotic constants.

Script, verbatim:
```python
from fractions import Fraction as Fr
from math import gcd
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f
def divisors(n):
    ds=[1]
    for q,e in factor(n).items(): ds=[d*q**i for d in ds for i in range(e+1)]
    return ds
sqfree=lambda n: all(e==1 for e in factor(n).values()); isprime=lambda n: n>1 and factor(n)=={n:1}
def state(p,k,G,u):
    x=(p+k)//4; assert x%G==0 and (4*G*u*u+p)%k==0
    d=gcd(u,x//G); h=u//d; Q=(p+4*G*u*u)//k; C=(Q+1)//4
    assert (Q+1)%4==0 and C%(G*d)==0; a=x//(G*d); b=C//(G*d); assert k*b==a+d*h*h
    third=Fr(h*h,p*G*a*b); assert Fr(4,p)==Fr(1,x)+Fr(1,p*C)+third
    return dict(x=x,d=d,h=h,Q=Q,C=C,a=a,b=b,third=third)
ps=[p for p in range(1000,30000) if p%840 in (1,121,169,289,361,529) and isprime(p)][:14]
for p in ps:
  for k in range(3,min(p,1500),4):
    x=(p+k)//4
    for G in divisors(x):
      if G%3==0 or not sqfree(G) or G>60 or (x//G)%9: continue
      for r in [r for r in range(k) if (4*G*r*r+p)%k==0]:
        for t in range(30):
          u=r+t*k
          if u==0 or u%9 or (u//9)%3==0: continue
          h=u//9
          if gcd(h,x)!=1 or h<=1: continue
          s=state(p,k,G,u); assert s['d']==9; N=p+4*G*u*u
          for Qn in divisors(N):
            if (Qn+1)%(4*G*h): continue
            assert Qn!=s['Q']; sn=state(p,N//Qn,G,u); assert 9%sn['h']==0
            if (Qn+1)%(12*G*h)==0:
              assert sn['h'] in (1,3) and sn['x']%3==0 and sn['C']%3==0
              if sn['h']==3: assert (1/sn['third']).denominator==9 and sn['a']%3 and sn['b']%3
```
(The q-congruence loop is omitted; it is a direct transcription of the statement above.)

## 4. Required fixes, by location
1. **§4, proof of (7):** insert "q∤h, since q|k, q∤p, so u is a unit mod q; q odd" before cancelling. Make the sizes explicit: `0<G′w²≤FB³<q`, `0<GD²<q`, with the two branch bounds.
2. **§4, after (7):** add the corollary of §2(a). Under q-retention, w | D, and full payment ⟺ `Q″≡−1 (4Gu)`, exactly the exact-(G,u) condition. Reword "A better next test is to release D" so that it is clearly better only outside q-retention or as a partial step.
3. **§4, D=9 sentence:**
   * cite `notes/z81/CAP_ZERO.md` §3 (Prop S, and the 2521 fixed-x counterexample, which the replay reproduces as the D=9 output);
   * say that D=9 is a fresh single-level start, independent of the descent;
   * say why D=9 and not D=3 (linkage `3 | y`);
   * replace "reduced square denominator 9" with "the third term is 1/z, den z=3², i.e. cap ≤1 in the STATUS §1B sense (r=3, rad r | y)".
4. **Labels/§0:**
   * the §4 heading says Assessment; label the (7) equivalence and the D=9 implication **PROVED (elementary)**, the rest Assessment;
   * add one §0 Scope clause: "§4: q-retaining switches are refactorizations of the same `kQ′` (7); a D=9 cap-1 sufficient condition (CAP_ZERO S family); no supply";
   * set Review to this file.

Recommended: in "even variable w would give a decrease below the guaranteed endpoint range", note that the new credit `G′d′≥h>B` may exceed Z, so this is outside μ_Z, consistent with the first paragraph's large-credit remark.

**Triage:** NULL (WAVES line only). STATUS delta: none. No FRONTIER change required.

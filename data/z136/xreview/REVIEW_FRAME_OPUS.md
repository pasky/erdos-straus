# Hostile cross-lab review: z136 FRAME (Opus, of Astra work)

Object: `notes/z136/FRAME.md` at 449823049 (diff fe0055107..449823049 touches only that note; no scripts or data).
Scope requested: §§0–3 line by line, and the statement assumptions of §§4–5 (optimizer, pin costs at powers,
precision of the relative progression majorant (7)–(8)).

**Verdict: ACCEPT-WITH-FIXES** (form). No CLAIMED proof of ES. No flaw found in substance within the coverage below.
**Triage:** agree with BARRIER-SCOPED / METHOD-CX: one FRONTIER §6 line, merged with the WILD (z126/z127) / CONTRARY / LOGJAM
"isolated unpaid label, exits vetoed by an upper sieve" root cause. **STATUS delta: none** (agree).

## 1. Coverage

Hand-checked line by line:
* §1 (1): `u=sv−D`, `ru=pD+v` and integrality of D.
* §1 (2): the exits. X, pS, pY exhaust every denominator x of a solution of 4/p: p∤x gives X with k=4x−p; x=px″ gives S
  (p∤4x″−1) or Y (p|4x″−1). The equivalence with "ab|N, k|a+b" needs gcd(k,N)=1. That holds for all three N, since
  gcd(k,p+k)=gcd(k,k+1)=gcd(k,pk+1)=1. In general it fails: 3/3=1/2+1/2, but no ab|3 has 3|a+b. The note does not say
  this. "p-letter necessary on S" is correct by size.
* §1 theorem, table (3): χ(f)=(−5/f)=−1; χ(W)=−1 by χ(6fW)=χ(5)=1; r=5 for all eight; D=[−1/q]_5 gives 4,2,3,4; W≡11 (20)
  from p≡1 (40); the heights from mf and 5/((6/m)f), unique by cross-multiplication since 72f²<p. 2f is the unique minimum
  of the eight for f>~15. 2W ties on D but loses on height. The D=4 labels at height f lose since
  ((1+log 2f)/(1+log f))³<5/3. The sublevel fits: 3λ<1−δ.
* (4)→(12): since b<f, reduction never cancels f, and β<1−λ covers the product/occurrence clause. The products are
  correct as stated: z=0 is excluded, and an odd number of factors forces z≠0.
* §2 completeness lemma: every inequality checked. These are s≥(p−2h)/h²≥p/(5h²), r≤5(d+1)h², i≤b, and
  ir+a≤5(d+1)h³+h<(p−h)/h. The lemma then forces ε=1, a=ir, b=iv, i=1. The congruences of rows A, B, C, (d,r)=1, χ(n)=−1
  through qu≡1 and qv≡r, and n>1 all hold.
* §2.1: all four exceptional contacts. A r=5 → q=mf; B v=5d is impossible, since i|6 and i≡4 (5); C f|v, r=5 → 6W/m;
  C f|r, v=5d is impossible, since m≡4 (5). Compatibility classes mod f: A r≡5, s≡1/5; B s≡1/5, v≡5d; C as stated. The
  minimal representatives are ≫f (1/5 mod f is (4f+1)/5), which gives a harmonic mass of ≪d(log T)²/f² per d. Hence any
  compatible non-exceptional f-multiple has rs≫f², so n≫f²/H. No pinned f-multiple atom is deterministic: for example
  q=4f has r=2f+5 and D≫f. The parameter order B<f≤T (γ<λ<(1−δ/2)/3) is implied by the hypotheses.
* §3 bookkeeping, not the BYPASS internals:
  * (6) and ★: 4/p=1/(CV)+1/(pC)+1/(pCV), p≡−1 (2g) gives D(2g)=0 and χ(2g)=−1, and h(2g)≥2g by §2, so 2g lies far
    outside the sublevel.
  * log g≈2L/log L=o(L).
  * The tail exponent of the potential 1−δ/4−aδ/4<0. The union bound for (8) is o(1), since γ<λ.
  * The Markov selection needs C₀ independent of K. It is, because the Y-factors cost only (K log L)^{O(1)}.
  * The upper-bound square: Minkowski gives a mean ≤(1+0.1/√(J+1))²θ′<2θ′. The integer extension by
    unit-replacement preserves the mean. θ′≤θη^{ω(d)} gives 2^{ω(d)}.
  * log M, Σx_E(1+log n)=o(L) with σ<δ/4, and θ=exp(−O(L^{1−δ/4}))=N^{−o(1)}. Heuristically the expected sublevel
    size is ≍Σ_d t_d²≍H, which is why the threshold sits at (log p)^{1−δ}.
* §4 short k (α=0, k=aF): the mod-f congruences on X, X with p-letter, and Y. The exclusion of A=5V (k|p+5 ⇒ i=1, m=1,
  5∤p+f) holds, and so does max(x,y)≫f^{1/3}. Both forms are prime to f and g, and (8) applies with (a,c)=(1,k),(k,1).
  The costs P₀f^{.01−1/6}, N^{2/3+o(1)} hold. In S at i≥2, (M,k)≤fm holds because the f-part of M is exactly f (f² is an
  avoidance, not a pin) and g>B. The cost P₀f^{1−i+o(1)} sums. In S at i=1 (5V≠A), the bound
  max≥f/5 ⇒ 20DV²<f or 4DA²<f is impossible.
* (13): (m,A)=1 from (A,c)=1, f,g∤m, and cost P₀f^{−.49}.
* Assumption uses in §5:
  * §5.1 i≥2: the p≡−e (F) cost.
  * §5.3, zero right side: j|b with j≡3 (4) excludes j=1,5, so f,g∤p+j. (8) holds for (1,j), with cost P₀f^{−.99}.
  * §5.3 large lifts: N^{.95+o(1)} triples, each giving N^{o(1)} choices of p. This is o(|𝒫|) even though
    f^I=exp(2L/log L), since P₀=N·exp(−O(L/log L)).
* Falsifier I added: the ★ solution's own exits have k≡(g+1)/g, g and 1/g mod p. These have height ≥g>Bf^I, so they lie
  outside (4) by cross-multiplication. The theorem is consistent with the ★ solubility it assumes, and this is why g is
  placed above f^{I+1}.

Replayed (`uv`, one process, <1 GB, ~40 s; script reproduced in §4):
* §2 lemma, every q with 100(d+1)h⁴<p, at 3 random primes p≡1 (840) near 10¹², heights ≤60: 112, 125 and 32 negative
  labels, all A/B/C exactly as in (5), all congruences and signs OK, 0 failures.
* Instance f=31, p=1144081, W=6151 (prime, ≡11 mod 20):
  * The table rows χ, r=5, D=4,2,3,4,4,2,3,4 and h=31,62,93,186,186,93,62,31 match (3) exactly. The full height map
    covers all p−1 residues.
  * As expected at this size without the sieve, unrelated labels beat the table (q=19, D=1, h=19, E≈123), in quadruples
    (19, 60215, 286025, 301074). This shows the sublevel claim genuinely relies on §3. It is not a fact about every p with
    p+5=6fW.

**Not checked:**
* BYPASS §§4,6,8–9 internals: the potential argument, (9) on retained sets, the truncated projections u_i and their
  error (7) there, the local lemma θ≥exp(−4Σx/3), local deletion, and the clean-subsequence/Gallagher transfer. Also
  BLIND, STEER, WILD_ES, OMEGA10/11, H4 Lemma 5.
* The τ-block moment argument of §3.1 beyond a plausibility read.
* The Hölder exponents in (10).
* §§5.1–5.3 algebra beyond the assumption uses listed above, ALLOY §2 (14), CROSS (15), DEDEKIND_ES §4 (the five-slot
  claim) and the priority/novelty statements vs z126/z127 WILD.
* No exit search at the instance: the claim is asymptotic.

## 2. Required fixes

* **R1 (§0 Result, overstatement).** The phrase "signed rational rescalings mod p of their indicated products and quotients,
  followed by arbitrary positive lifts" omits three things:
  * the condition **net f-exponent ≠0**;
  * the multiplier height ≤exp((log p)^β) and at most (log p)^β occurrences;
  * k≡3 (4), p∤k.

  Products with z=0 (e.g. f·W≡5/6, or 2f·3W·…) are explicitly *not* covered. Small rational k are not claimed to miss,
  so the sentence as written overclaims. Also state p≡1 (2520) with the ★ pin, not only "p≡1 (840)".
* **R2 (§0 Label).** "PROVED relative to the inputs in §1" hides that the sieve is internal. Name the inputs in the Label:
  * internal BYPASS §§4,6,8–9 (Opus-reviewed, post-review fixes not re-audited, per STATUS §1), BLIND, STEER, WILD_ES,
    OMEGA10/11, H4 Lemma 5, ALLOY §2, CROSS §4, DEDEKIND_ES §4;
  * published: QR, Mertens, PNT in APs, log-free density/Gallagher, Landau–Page.

  Also state "infinitely many dyads (clean subsequence), not every large N".
* **R3 (§0 Review).** Replace "none" with a pointer to this file, and note the coverage limits above.
* **R4 (§1 Theorem).** "with a boundary ★ solution" is used before it is defined. Point to (6), the factorisation
  `p=4CV−1−V`. The congruence is p≡1 mod 2520 in the construction. Say "for every positive lift k≡3 (4), p∤k, of a
  residue (4)".
* **R5 (§1 exit equivalence).** Add "(here gcd(k,N)=1 for all three N; the equivalence needs it)".

## 3. Recommended (non-blocking)

* §0 "paired with a distant determinant two": name it. It is 2W, of height 3f and integer size ≈p/(3f).
* §2 "every reduced representative of that height is positive" → "the (unique, since 2h²<p) reduced representative has
  a>0".
* §2.1 B case: write "i≤u≤T_d≤T, and W has no prime ≤T, so i|6".
* Notation clashes:
  * D (determinant vs gcd in §5);
  * h (height vs the integers in §§5.1–5.2);
  * F (power vs avoidance indicator);
  * i (index vs the quotient in §2.1).

  Rename at least the §5 ones.
* §4 S, i=1: spell out "20DV²=mf+1 with m|6 forces m≡9 (20), impossible". The text's "as before with 5∤f+1" only covers
  m=1 after the 4-adic step.
* Add the ★-exit consistency remark (§1 above) as a falsifier line: it shows why g>f^{I+1} is needed.
* §6 is appropriately scoped. Keep the explicit "no pointwise existence / counting variable is p" disclaimers.

## 4. Replay script (as run; scratch dir from `mktemp -d`)

Run with `ulimit -v 2000000; timeout 120 uv run --offline --no-project --with sympy python chk.py`.
```python
import math, random, sys
from sympy import isprime, jacobi_symbol, factorint
def chi(q,p): return jacobi_symbol(q%p,p)
def lab(q,p):
    r=(-p)%q; s=(-pow(p,-1,q))%q
    D=(r*s-1)//q; assert (r*s-1)%q==0
    v=(p+r)//q; u=(p*s+1)//q
    assert (p+r)%q==0 and (p*s+1)%q==0 and u==s*v-D and r*u==p*D+v
    return r,s,D,v,u
# (a) Section 2 lemma at large p: all q with 100(d+1)h^4<p
def sec2(p,H0):
    best={}
    for b in range(1,H0+1):
        ib=pow(b,-1,p)
        for a in range(-H0,H0+1):
            if a==0 or math.gcd(a,b)!=1: continue
            q=(a*ib)%p; h=max(abs(a),b)
            if q<=1: continue
            if q not in best or h<best[q][0]: best[q]=(h,a,b)
    cnt={'A':0,'B':0,'C':0}; n=0
    for q,(h,a,b) in best.items():
        if chi(q,p)!=-1: continue
        r,s,d,v,u=lab(q,p)
        if not 100*(d+1)*h**4<p: continue
        n+=1
        # all reps of height h positive
        reps=[(aa,bb) for (aa,bb) in [(a,b)]]
        assert a>0, (q,a,b)
        if q<=h and a==q and b==1:
            assert d*q+1==r*s and (p+r)%q==0; cnt['A']+=1
        elif u<=h and a==1 and b==u:
            assert (u+d)%s==0 and (p*s+1)%u==0; cnt['B']+=1
        else:
            assert (a,b)==(r,v) and math.gcd(r,v)==1 and (p+r)%v==0 and (p*d+v)%r==0 and math.gcd(d,r)==1, (q,a,b,r,v)
            assert chi(r*v,p)==-1; cnt['C']+=1
    return n,cnt
random.seed(1)
for _ in range(3):
    while True:
        p=840*random.randrange(10**8,10**9)+1
        if isprime(p): break
    print('sec2',p,sec2(p,60))
# (b) concrete instance f=31: p=1 mod 2520, p=-5 mod f, W prime
f=31
M=2520*f
import itertools
found=[]
p0=next(x for x in range(1,M) if x%2520==1 and x%f==f-5)
for t in range(0,200000):
    p=p0+M*t
    if p<10**6: continue
    if not isprime(p) or (p+5)%(f*f)==0: continue
    W=(p+5)//(6*f)
    if isprime(W): found.append(p)
    if len(found)>=1: break
p=found[0]; W=(p+5)//(6*f); print('instance p',p,'W',W,W%20,'p+5==6fW',p+5==6*f*W)
for q in [f,2*f,3*f,6*f,W,2*W,3*W,6*W]:
    r,s,d,v,u=lab(q,p); print(q,'chi',chi(q,p),'r',r,'D',d)
# heights for all q via fraction enumeration up to sqrt(p)
H0=int(math.isqrt(p))+1
hh={}
for b in range(1,H0+1):
    ib=pow(b,-1,p)
    for a in range(-H0,H0+1):
        if a==0: continue
        h=max(abs(a),b)
        q=(a*ib)%p
        if q in hh and hh[q]<=h: continue
        if math.gcd(a,b)!=1: continue
        hh[q]=h
E=[]
for q,h in hh.items():
    if 1<q<p and chi(q,p)==-1:
        r,s,d,v,u=lab(q,p)
        E.append(((1+d)*(1+math.log(h))**3,q,d,h))
E.sort(); print('coverage',len(hh),'of',p-1)
for e in E[:12]: print('E %.1f q=%d D=%d h=%d'%e)
for q in [f,2*f,3*f,6*f,W,2*W,3*W,6*W]:
    print(q,hh.get(q))
```

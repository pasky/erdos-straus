# REVIEW_TAIL_OPUSF — hostile cross-lab review of z132 TAIL §8 (commit 130bcbeec)

Reviewer: Claude Opus (Pi side agent z132-rtailf), reviewing Astra-authored work. Internal review, not a referee report.
Object: `git show 130bcbeec:notes/z132/TAIL.md`, the diff `a45b7ba70..130bcbeec` (it touches only the note: §0 lines and the new §8, 92 lines added; **no scripts or data** in the range).

**Verdict: ACCEPT-WITH-FIXES.** Every fix is about form or scope. I found no mathematical error in §8. The theorem (one positive-slope affine relation of height ≤X^κ with an arbitrary shift h, shared z, e≠f ⇒ O(X^{1−β/2}) pairs) holds as stated, given the cited classical inputs. Its exponents have explicit slack. It is not a CLAIMED proof of ES. It does not bear on the open estimate (10), and the note says so.

Triage: agree with **NULL for STATUS** and no STATUS delta. At most one WAVES line ("§8: uniform-in-shift power saving for a single affine relation, shared z; (10) still open"). There is no FRONTIER §3 or §4 item. This is a positive technical lemma, not a barrier.

## 1. Coverage

| item | how checked |
|---|---|
| §8.1: h=0 exclusion, h bound, d=(n,h), the identity d(uT−vq′)=4pa(e−f), d∣4a(e−f), (16), (17) offset range, (18)–(19) CRT/floor reduction, (21) and its W-simplification | by hand line by line, **and** an exact replay with `Fraction` on 1438 random genuine instances: small primes p∈[10⁵,10⁶], z≤3000, e≠f≤30, random divisors n,n′, a,b≤12, sign normalised h>0, random sieve primes r,s∤abhd. All asserts pass, including `1≤k≤⌊dz²/(nn′)⌋+1` and `T≡v(⌊D F_D⌋+k) mod D` |
| §8.2 (20): CRT factorisation, j=1 Weil step (simple pole at 0, non-Artin–Schreier), j≥2 stationary phase, Q(0)=−ξP₀, the Lagrange-interpolation root-class bound, combining local factors | by hand, **and** an exact replay on 454 cases: λ∈{2,3,5,7}, λ^j≤4000, j=2..6, m=1..3 (B₀=4..16), random shifts with repeats, ξ sometimes divisible by λ. Checked: the complete sum equals the sum over critical y mod λ^{j0}, exactly; Q(0)=−ξP₀; deg Q≤B₀; when b₀<j₀ the critical y occupy ≤B₀ classes mod λ^{r₀} and number ≤B₀λ^{j−r₀}. Worst ratio of the normalised sum to the local bound was 0.5. The j=1 Weil bound itself is taken as a citation |
| §8.3 exponents: the 20th-derivative window [X^{−1.01},X^{−.97}] (actual: −1−κ, −.981), the second-derivative window (−.621), the saving .02/2¹⁸=7.63e−8>6e−8, the m=21 real-phase kill (exponent −2.001), P₀≤X^{4.19e−6}<X^{5e−6}, (.001/3−5e−6)/2²²=7.83e−11>7e−11, ρ/2²¹=4.77e−19>ν | by hand and numerically. All margins hold |
| §8.4: centred square sieve, exceptional classes, the cost D²X^{1−ν}=X^{1−9.6e−21}≤X^{1−β}, the 1/9, the k, d, e, f counts, the final X^{1−β+κ+o(1)}≤X^{1−β/2}, and the menu X^{1−β/2+κ}≤X^{1−β/3} | by hand |
| §0 edits | read against §8 |

**Not checked:** the Weil/Bombieri rational-function bound, van der Corput's inequality, the second-derivative test and Erdős–Turán (all classical, used in their standard forms). §§1–7 were read only as context for (10), (11) and the §7.2 template; their content was **not** re-reviewed. The conditional three-move application was not checked. No large-parameter run is possible: the replays are structural identity checks at small sizes, not tests of the asymptotic inequalities.

## 2. Line-by-line findings (substance)

1. **§8.1 h=0.** a n′=b n gives (n,n′)≥n/a. This divides 4p(e−f), and since (n,n′)<p it divides 4(e−f)≤4E_*=X^{o(1)}, which contradicts (n,n′)≥X^{1−κ}/L. ✓
2. **The gcd is forced small.** d(uT−vq′)=4pa(e−f) (verified symbolically and numerically). Together with d≤n<p this gives d∣4a(e−f), so d≤X^{κ+o(1)}, with X^{o(1)} choices. This is the step that makes arbitrary h harmless, and it is correct.
3. **Floor sign (17).** T−W=va z²/(du(bu+v))>0 because h>0 and z≥1. Then k=m−⌊(W−t₀)/v⌋∈[1, 4dL²+1], where m=(T−t₀)/v. The range of k does not depend on v, so "no factor v in the offsets" is right. W can be negative and the floor is still fine. The replay confirms k≥1 in every case. *Sharpening:* the note's `|k|≤X^{κ+o(1)}` could be stated as `1≤k≤4dL²+1`.
4. **(19).** Put m₀=(v r₀−t₀)/D. Then ⌊(W−t₀)/v⌋=−r₀+⌊D(W/(vD)+m₀/v)⌋ and m₀≡−C·inv_v(D)·inv_v(u) (mod v). The sign in (18) is correct, and the reduction mod D depends only on F_D mod 1. ✓ (exact replay)
5. **(20).** At j=1, λ∤ξP₀ makes the pole at y=0 simple with residue ξ≢0. No other s_I vanishes mod λ, because positive shifts give s_I>0, so P₀≠0 always. This is what makes repeated or degenerate shift tuples harmless, which is a sound design choice. At j≥2, c=⌈j/2⌉ satisfies 2c≥j, so the first-order Taylor term is exact. The sum collapses exactly to critical points mod λ^{⌊j/2⌋}. The interpolation argument is valid: the nodes are distinct mod λ^{r₀}, the denominators have valuation ≤B₀(r₀−1)<j₀−b₀, and Q(y_k)≡0 mod λ^{j₀}. Each local bound gives the claimed shape with min(j,b₀). The step ⌊j/2⌋≥j/3 for j≥2 is ✓.
6. **§8.3, large v.** The coprimality indicator inside van der Corput is legitimate (the inequality holds for any bounded sequence). The 21-fold differenced real phase is ≤X^{−2.0}. The total cost of dropping it is X^{−.9}. ξ=∓iC·inv_v(D), and gcd(v,ξ)∣i·4a(e−f)/d because p∤v. Completion gives max|ĝ|·(|I|+v log v) with v≤X^{1+κ+o(1)}. Since 1/J=X^{−ρ} dominates X^{−6e−11}, the recursion's output is X^{−ρ/2²¹}. ✓
7. **§8.3, small v.** Splitting mod v freezes the inverse phase. W′′…′ (20 times) ~ 20!|e−f|/u²¹ uses e≠f and v/(bu)≤X^{−.998}. The normalisation M=10XL/(dDv)≥X^{.99} is valid as an upper bound on the length. Summed over φ(v) classes, the total is ≤X^{1−6e−8}. ✓
8. **§8.4.** The coefficient vdu(bu+v)/a is invertible off r∣u(bu+v) because r∤abhd⊇v,d. When T mod D is uniform, CRT makes the centred tests independent with exact mean (r+1)/(2r). The 1/9, the diagonal by PNT, and the off-diagonal D²X^{1−ν}+O(XLX^{−β}+1) are all ✓. For each (e,f,d,k,u) there is at most one pair. ✓

I found no gap.

## 3. Required fixes (form and scope)

* **F1 (§0 Result (§8) and the Theorem): pin the slope class.** The proof uses 1≤a,b≤X^κ, **positive** coefficients: h>0 gives bu+v>0 and the positive sign of (16). Mixed-sign relations a n′+b n=h are not covered. "Any one affine relation of small slope height" should read "any one relation a n′−b n=h with 1≤a,b≤X^{10^{−24}} and arbitrary integer h". The parent-difference application only needs positive slopes, so no result is lost.
* **F2 (Theorem, "for example" sentence): menu size mismatch.** X^κ prescribed differences give L²X^κ relations, which exceeds the "menu of ≤X^κ" just stated. The conclusion survives, since X^{1−β/2+κ+o(1)}L^{O(1)}≤X^{1−β/3}. Fix: say "a menu of ≤X^{κ+o(1)} relations", or state the L² factor explicitly.
* **F3 (Theorem, "after the weighting"): define the restricted part of (10).** R_e(z) aggregates over labels, so state that the restricted sum is over pairs of weighted quadruples whose labels satisfy a menu relation. Also name the bounds used: per-quadruple mass ≤L^{B+o(1)} (§4) and L^{o(1)} quadruples per label after the §5 deletion.
* **F4 (§8 throughout): symbol collisions.** These make line-by-line checking error-prone:
  * `C` (=4pa(e−f)/d) vs `C_m` in (20);
  * `r₀` used twice (t₀/v mod D in §8.1, ⌈(j₀−b₀)/B₀⌉ in §8.2);
  * `l` used for both the class mod D and the linear coefficient in (20);
  * `i` used for both the frequency and the shift index h_i;
  * `J` (⌊X^.02⌋ in "as in §7.2" for small v, but ⌊X^ρ⌋ in §8.2/large v);
  * d, D, u, T, k, m and v are redefined relative to §§3 and 7.

  Rename locally (for example J_s/J_ℓ, ρ₀ for the residue), or add a one-line symbol table at the head of §8.
* **F5 (§0 Label, §8): cite the external bound precisely.** "Weil bound for rational functions" should be pinned to Bombieri (1966) / Perel'muter (1969), including the count of poles with multiplicity that is used (≤2^m+1 simple poles, plus the pole at ∞ of order ≤1). Also list Erdős–Turán, van der Corput and PNT as reused from the §7 list, so the relative label is self-contained.
* **F6 (§0 Review line):** after the reviews, update "Review: none." to cite this file and the second review.

**Optional:** replace `|k|≤X^{κ+o(1)}` by the exact `1≤k≤4dL²+1`. In §8.3, note explicitly that the eligible set at small v is a union of ≤φ(v) progressions mod Dv.

## 4. Debate and challenge (significance)

* **What it buys.** The power saving is uniform in the size of h, because the gcd is forced to be ≤X^{κ+o(1)} and the offset count does not grow with v. This genuinely extends §7, whose bound was only for |h|≤X^κ.
* **What it does not buy.** For two generic labels of size ≍X, the shortest positive-slope relation a n′−b n=h has height about √X or more (Dirichlet), far above X^{10^{−24}}. Any menu of X^κ relations therefore covers a vanishing fraction of the possible pairs. The note's closing paragraph says this correctly: summing over all shifts loses linearly, and even a=b=1 over O(XL) shifts is worse than the divisor bound.
* **The (10) gap is unchanged.** The labels of (§0/§6) remain "no proof of (10)", and nothing in §8 suggests otherwise. The exponents (β=10^{−22}) are cosmetic, and the method has no visible route to the X^{1/2}-height regime.
* **Falsifier screens.** The F1–F4 table at the top is for the conditional moves. §8 is an unconditional counting lemma at fixed p and makes no ES claim at 4545, 409, 2521, 3361 or 131,241. Nothing in it needs a screen.

## 5. Replay scripts (run in a mktemp -d directory, `ulimit -v 2000000`, `timeout 90`, `uv run --offline --no-project [--with sympy]`; each <10 s, <200 MB)

`t.py`, the §8.1/(16)–(19)/(21) identities:
```python
import random, math, cmath, itertools
from fractions import Fraction as Fr
from sympy import isprime, divisors, primerange, nextprime
random.seed(1)
def inv(a,m): return pow(a,-1,m)
def floor(x): return math.floor(x)
ok=0; tested=0
for trial in range(4000):
    p=nextprime(random.randint(10**5,10**6))
    z=random.randint(1,3000); e=random.randint(1,30); f=random.randint(1,30)
    if e==f: continue
    ne=[x for x in divisors(z*z+4*p*e) if x>1]; nf=[x for x in divisors(z*z+4*p*f) if x>1]
    n=random.choice(ne); n2=random.choice(nf)
    a=random.randint(1,12); b=random.randint(1,12)
    h=a*n2-b*n
    if h==0: continue
    if h<0: n,n2,a,b,e,f,h=n2,n,b,a,f,e,-h
    if n>=p or n2>=p: continue
    d=math.gcd(n,h); u=n//d; v=h//d
    assert math.gcd(u,v)==1 and a*n2==d*(b*u+v)
    assert (4*a*(e-f))%d==0
    q=(z*z+4*p*e)//n; q2=(z*z+4*p*f)//n2; T=a*q-b*q2
    assert d*(u*T-v*q2)==4*p*a*(e-f)
    C=4*p*a*(e-f)//d
    W=Fr(4*p*a,d)*(Fr(e,u)-Fr(b*f,b*u+v))
    assert T==W+Fr(v*a*z*z,d*u*(b*u+v))
    assert Fr(a*z*z,d*u*(b*u+v))==Fr(d*z*z,n*n2)
    t0=(C*inv(u,v))%v if v>1 else 0
    assert (T-t0)%v==0
    k=(T-t0)//v - floor((W-t0)/v)
    assert 1<=k<=floor(Fr(d*z*z,n*n2))+1, (k,)
    # (19)
    ps=[r for r in primerange(13,400) if (a*b*h*d)%r]
    r,s=random.sample(ps,2); D=r*s
    invpart = Fr((C*inv(D,v)*inv(u,v))%v, v) if v>1 else 0
    F=(W/(v*D) - invpart)%1
    assert (T - v*(floor(D*F)+k))%D==0
    # (21)
    rhs=Fr(v*d*u*(b*u+v),a)*(T-W)
    assert rhs==(v*z)**2
    assert Fr(v*d*u*(b*u+v),a)*W==4*p*v*(e*(b*u+v)-b*f*u)
    tested+=1
print("identity trials passed",tested)
```

`w.py`, the (20) local structure (stationary-phase collapse, Q(0), root classes, normalised bound):
```python
import random, cmath, math, itertools
random.seed(2)
def val(x,l):
    if x==0: return 10**9
    c=0
    while x%l==0: x//=l; c+=1
    return c
def polymul(A,B,M):
    R=[0]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        for j,y in enumerate(B): R[i+j]+=x*y
    return R
worst=0; cases=0; zero_ok=0
for trial in range(600):
    m=random.choice([1,2,3]); B0=2**(m+1)
    lam=random.choice([2,3,5,7]); j=random.randint(2,6); q=lam**j
    if q>4000: continue
    D=random.choice([1,3,7,11]) 
    if math.gcd(D,lam)>1: continue
    hs=[random.randint(1,4) for _ in range(m)]
    subs=[I for k in range(m+1) for I in itertools.combinations(range(m),k)]
    sI=[D*sum(hs[i] for i in I) for I in subs]; sg=[(-1)**len(I) for I in subs]
    xi=random.randint(1,q)*random.choice([1,lam]); l=random.randint(0,q-1)
    # exact sum
    tot=0; crit=[]
    c=(j+1)//2; j0=j//2
    for y in range(q):
        if any(math.gcd(y+s,lam)>1 for s in sI): continue
        R=sum(g*pow(y+s,-1,q) for g,s in zip(sg,sI))%q
        tot+=cmath.exp(2j*math.pi*((xi*R+l*y)%q)/q)
        Rp=sum(-g*pow(y+s,-2,q) for g,s in zip(sg,sI))
        if (xi*Rp+l)%(lam**j0)==0: crit.append(y)
    totc=sum(cmath.exp(2j*math.pi*((xi*sum(g*pow(y+s,-1,q) for g,s in zip(sg,sI))+l*y)%q)/q) for y in crit)
    assert abs(tot-totc)<1e-6, (tot,totc)
    # Q polynomial, constant term
    Pi=[1]
    for s in sI: Pi=polymul(Pi,[s*s,2*s,1],0)
    Q=[l*x for x in Pi]
    for g,s,I in zip(sg,sI,subs):
        P=[1]
        for g2,s2 in zip(sg,sI):
            if s2 is s: pass
        # product over I'!=I
        P=[1]
        for idx,s2 in enumerate(sI):
            if idx!=subs.index(I): P=polymul(P,[s2*s2,2*s2,1],0)
        P=[-xi*g*x for x in P]+[0,0]
        Q=[x+y for x,y in zip(Q,P+[0]*(len(Q)-len(P)))]
    P0=1
    for s in sI[1:]: P0*=s*s
    assert Q[0]==-xi*P0
    assert len([x for x in Q])-1<=B0
    for y in crit: assert sum(cf*y**i for i,cf in enumerate(Q))%(lam**j0)==0
    b0=val(xi*P0,lam)
    if b0<j0:
        r0=-(-(j0-b0)//B0)
        classes=set(y%(lam**r0) for y in crit)
        assert len(classes)<=B0, (len(classes),B0)
        assert len(crit)<=B0*lam**(j-r0)
        bound=B0*lam**(-(j0-b0)/B0)
    else: bound=1
    worst=max(worst,abs(tot)/q/bound); cases+=1
print("cases",cases,"max |sum|/q / localbound",worst)
```

Outputs: `identity trials passed 1438`; `cases 454 max |sum|/q / localbound 0.5`.

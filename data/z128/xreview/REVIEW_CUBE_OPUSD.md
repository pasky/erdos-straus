# REVIEW_CUBE_OPUSD — independent hostile review of `notes/z128/CUBE.md` at 82116a9dc

Reviewer: Claude Opus (other lab than the Astra author), side agent z128-rcubed, 2026-12-29.
Object: `git show 82116a9dc:notes/z128/CUBE.md` (146 lines). `git diff 752b47eba..82116a9dc` changes only this note; it adds no scripts or data, so the lane has nothing to replay.
Cross-reads, spot-checked only: `notes/z127/BANK.md` §8, `notes/z116/REMDESC.md` §1, `notes/z90/JOINT.md` §§18–22, `notes/z128/SCARCITY.md` §§2,4, `notes/z82/CAP_TO_ES.md` §1.

## Verdict: ACCEPT-WITH-FIXES. Triage NULL is fine; adding a METHOD line is recommended (below). STATUS delta: none (agree).

No CLAIMED proof, and no major mathematical flaw found. I checked every displayed deduction in §§1–6 by hand, and the algebra
also by machine on toy instances. The theorem in §1 appears **correct as stated** relative to the listed inputs, and it
genuinely avoids GRH. The problems are about **form and meaning**. The §0 headline words "actual partial payment" and
"exponentially small" are literally true, but without their scales they mislead. The comparison with JOINT also understates
how close (4) is to JOINT R3a.

## A. Pointwise audit (✓ = verified by hand; ✓m = also machine-checked)

**§1 hypotheses and identities.**
* Sizes. `θ=1/(4√e)`, `δ=ε/20`, `n≍δL/(20 log L)`, `Y=e^{1e-7 n}`, `Z=e^{1e-4 n}=Y^1000`. Then `S≤(2L²)^n=p^{(.1+o(1))δ}` ✓.
* Moving side. `k≡z mod M` gives `k≡−p mod D_mF_m`, hence `G_mD_m | x` even when `3|G_m`, since `D_mF_m` contains `3^{a+1}` ✓. The identities `k(T+1)=4(x+Gu²)`, `4G|T+1` (using `(k,4G)=1`) and `x/G=k(T+1)/(4G)−u²` hold ✓m. The floor `e=((T+1)/(4G)) mod u` is exactly BANK §8's `e=(x/G−uv)/k` with `j=⌊N/u⌋` ✓m. `D|e` follows from `ke≡x/G≡0 mod D` ✓m.
* Static side. `k≡−1 mod 4D_sF_s` gives `4G_sD_s | k+1`, also when `2|G_s` ✓. The identities `X/G=UT−u²=uv+Te`, `e≤2u/Y`, `D|e` and `D|X/G` hold ✓m. `T≡3 mod 4` holds (it needs only `p≡1 mod 4`, `k≡3 mod 4`), so (3) really is a REMDESC §1 II state `4G(uv+Te)=p+T` with `J=(u+v)/T` ✓m. `u|X/G ⇔ u|e ⇔ e=0`, using `(u,T)|p` ✓m. The equivalence with `r|U/D` holds ✓.
* Other side. With `h=1−4Ge=4GJu−k` one gets `4Guv−p=hT`, `u+v=JT`, `1≤h≤1+(k+1)/Y²` and `(h,J)|(k,J)=1` ✓m. Hence *this pair* pays iff `h=1` ✓m (`u+v≡0 mod hT` iff `h|J`).
* The bound `ω(r),ω(h)=O_ε(log log p)` holds ✓.

**§2 alphabets and the circuit rule.** ✓
* The reciprocity computation shows that moving G need `(G/p)=1` while static G are unconstrained, given (5) and `k≡3 mod 4` ✓.
* Joint surjectivity onto the two duals holds because the alphabets are disjoint ✓. `v_i(z)=0` ✓. `w_s≠0` via `(2/s)=−1`, and `w_m≠0` via `G=3` with `(3/p)=1` ✓.
* Circuit rule. The S conditions coincide because `s≡1 mod 4` and the s share one pattern. The last condition follows from `v_i(k)=0` and `(−p/k)=(−1/k)(p/k)=1` ✓. Independence of `w,v(t_1..t_{j−1})` follows from independence of the π-images ✓.
* Toy evidence that a sign argument is needed: in 371 of 553 random toy moving-side trials with the correct product sign `(G/k)=1` but no circuit control, `4Gu²≡−p` had no root ✓m. So (6) is necessary, not decorative.

**§3 alternative versus character.** ✓ I checked line by line.
* The flip branch: exactly one of `S h t_a t_b t_c` and `S h t_{ab} t_c` has `(p/k)=−1`. Both lists are circuits because `α,π(a),π(b)` are independent. `π(ab)≠π(c)=π(ab)+α`, so `t_{ab}≠t_c`; the τ-images do coincide, but the π-images do not, which is what the note means ✓.
* The no-flip ⇒ character argument works: the b-avoidance needs at most 6 excluded values per quotient. Multiplicativity and `χ=f` on 𝒟 hold ✓.
* (8): `(p/k)=(p/S)σ(P)χ(z/S)` ✓. The completing class `z/(SP)` lies in 𝒟 because `τ(z/(SP))=τ(P)` ✓.
* All four sign cases (negative or positive (8), h alone or a fixed q) close. `m≤H^.4` and `k≤p^{θ+ε}` hold in each ✓. The `t_a` cannot divide S because `π(S-primes)=0` ✓. Only BT upper bounds, pigeonholing and Linnik are used. There is no lower-bound equidistribution modulo the growing M, so **no GRH** ✓.

**§4.** ✓
* χ factors through `8F_sF_m`: quadratic characters on `(ℤ/3^{a+1})^*` and `(ℤ/2^b)^*` factor through 3 and 8 ✓.
* Burgess on translates of length `V/q₀`, with `q₀=L^{o(1)}` ✓.
* The Mertens/LEAST deletion: `1/2−log(log V/log y)≈2√e ε>0` for small ξ ✓.
* The 𝒟-exclusion cost: at most 8 raw patterns, and BT at a modulus `≤√Q` gives a dyad sum `O(2^{−π(B)/2}log L)=o(1)` ✓.

**§5 (requested focus: signs and budgets).** ✓
* The CRT expression for the Fourier coefficient is right ✓m: I compared the exact coefficient with the cosine product on a 5-prime toy S for several `(j,a,b)`, agreement to 1e-9.
* The second moment over units is `1/2−1/(2(s−1))` ✓m. So the mean is `≤(1/√2)^{n−o(n)}=e^{−(.3466−o(1))n}≤e^{−.33n}` ✓.
* The averaging over l uses only `#{l≡c mod S}≤1+H/S`, which gives `≤2H/|ℋ|≤2Y⁴` times the uniform mean. This is the key unconditional device, and it is sound ✓.
* Budget chain: failure probability `≤2Y⁴e^{−.33n}e^{.1n}·e^{.04n}·2=e^{−(.19−o(1))n}` ✓. Erdős–Turán gives `O(e^{−.02n})` ✓. The divisors satisfy `Db≤Y·e^{.01n}≤e^{.02n}` ✓.
* Sieve remainder `≪e^{−.02n}Σ_{b≤e^{.01n}}τ(b)≪ne^{−.01n}` ✓. Fundamental lemma at `s=100`, κ≤2 ✓. Main term `≫|I|/(Dkn²)≥Y^{−4−o(1)}` on the static side and `≫1/(Dn²)` on the moving side ✓.
* Local counts: `ρ(2)=1` because h is odd; the h-class is distinct from 0 because k is a unit; primes of `k`, `J`, `G` and `D` behave as stated ✓.
* Signs: `h<0` exactly when `e>0` (indeed `h≤1−8G<0`, since `D|e`); `h≥1` when `e≤0`. The large-square argument for h uses `h²+4GpJ²>0` and so is sign-blind ✓. The identity `k | h²+4GpJ²` holds ✓.
* Large squares: the classes modulo m are units, which forces `(w,m)=1` even for the possibly large fixed q ✓. The `O(1/δ)` primes l per r (or h) hold ✓. The loss/keep ratio is `Y^{10}(1/Z+H^{−.3})→0` ✓, and averaging over l gives a common good k ✓.
* `2^{n−1}Y^{−5}≥e^{.6n}` ✓.

**§6.**
* The identity `4/p=1/A+1/(pC)+Gu²/(pAC)` holds on both sides, with `C=GU` (static) and `C=(T+1)/4` (moving) ✓m.
* "The reduced denominator of `pAC/(Gu²)` is the square of the unfunded factor `f=u/gcd(u,A/G)`" ✓m, under the stated conditions: the primes of f occur once in u and are coprime to G.
* The ω(k) factorial-tail count holds. At most `P^{1−c_ε+o(1)}` primes in a dyad can have a zero from such labels, by the divisor bound and `Gu | (k+1)/4` ✓.
* Note: `e=0` in (2) and `h=1` in (4) are **the same event** (`h=1−4Ge`), so the "same warning" is literal.

## B. Required fixes (by location)

1. **§0 Result: "actual partial root payment"** is too strong without its scale. The paid part is the planted CRT factor `D≤Y=exp(c_ε log p/log log p)=p^{o(1)}`. The unpaid rough part is `r≥p^{δ−o(1)}`, so the paid share of `log u` tends to 0. Moreover D-payment is *count-neutral*: `D|e` is a density-`1/D` congruence filter and gives no net gain towards `e=0`. State this, and say that on the moving side the only content is `D|e`; that side has no smallness of e at all.
2. **§0 "exponentially small relative floor error"**: replace with `0≤e≤U/Y²`, i.e. relative error `≤p^{−c_ε/log log p}` (exponential in n, *sub-polynomial* in p). The absolute e may still be `p^{δ−o(1)}`. This is the same scale as JOINT §19's `h/A≤exp(−c log p/log log p)`.
3. **§0 Label/onset.** Add "onset astronomical". `D_s≥2` and `D_m≥3` already need `log p≳10^{13}` (for ε near .01). Below that `D=1` and the partial payment is vacuous. The `o(1)` terms of §4 need `log log log p` large. Add to the label list the divisor bound (§6) and Chebyshev/PNT for the primorial (§4).
4. **Prior paragraph, JOINT comparison.** Say explicitly that (4) *is* JOINT R3a's identity `4uv=p+hd, u+v=d`, with `A↔k`, `d↔T` and the extra G,J. The real advance is that the coefficient root cube equidistributes **without GRH**, via a fixed-pattern S plus one varying prime with a BT upper bound, and that `(p/k)=−1` is forced. List what is *not* recovered: the JOINT coefficient size `p^{.2}`, `(p/d)=−1` on the cut, the R/Q primitive-order corrections, and the level count. List what is new: the window for h starts at 1, the label sign, and G,J.
5. **§6 "pay at X₊ iff h=1"** (and §1's "They pay"): say *this pair (u,v)* pays iff `h=1`. Other divisor pairs of `pX₊` are not addressed.
6. **§6 Next test.** As worded, "a ratio of divisors of pX₊ paying −1 mod hT" is just the full Type II test at `X₊`, i.e. ES at that denominator. Label it as such and add a concrete falsifier, or drop it. Also add the heuristic budget (Assessment). The whole cube offers about `2^n=p^{o(1)}` points per k, while a hit at `e=0` needs about `u/D≥p^{δ−o(1)}` trials. Even summed over all of ℋ and over all J the expected number of zeros is about `p^{−.1δ+o(1)}`. This agrees with the rigorous §6 count.
7. **§1 moving side.** State its purpose. Nothing in the note uses the simultaneity of the two sides at one k, so either justify it or demote it to a remark.
8. Minor:
   * The note should say that `p≡1 (8)` is not used beyond `p≡1 (4)` and `(3/p)=1`. This is harmless, since `p≢1 (24)` is classical.
   * State `e=0 ⇔ h=1` in (2)/(4).
   * Define "cut", "unlinked" and "pays" once, or point to their sources.
   * Give per-section labels: §6 count PROVED, Next test Assessment.

## C. Triage

NULL is acceptable for STATUS (no record; nothing a number theorist reading STATUS would miss). Recommended additions at
export:
* A FRONTIER §6 **METHOD** line: "the GRH input of JOINT §18 for equidistribution of the coefficient root cube can be replaced unconditionally by a fixed-pattern S times one varying prime, with Burgess sign forcing (CUBE §§2–5)".
* Merge §6's ω(k) self-barrier into the existing SCARCITY factorial-tail line (same root cause).
* Review owed: none further for a NULL. A second review would be needed only if the METHOD line is promoted.

## D. Coverage

* **By hand:** every displayed equation and deduction in §§1–6, including both sign branches of §3 and all four completion cases, the §4 Burgess/Mertens/BT chain, the §5 exponent bookkeeping and the large-square counts.
* **By machine** (the script below; sympy, single process, under 2 GB, under 1 s): 207 static e≥0 states, 1561 states with e<0, and 182 moving states. These used random primes `p≡1 (24)` in `[10^11,10^12]` and toy k. The checks covered (1)–(4), the REMDESC equation, `T≡3 mod 4`, the BANK floor, `D|e`, `(h,J)=1`, payment iff `h=1`, the §6 identity and the reduced denominator `f²`, the §5 Fourier product formula and the second moment.
* **Not checked:**
  * effectivity and uniformity constants in Burgess, Linnik and the fundamental lemma;
  * the exact `o(1)` rates;
  * that the cross-referenced BANK, REMDESC and CAP_TO_ES statements are themselves correct (only the definitions used were spot-read);
  * literature priority;
  * the circuit/character dichotomy beyond toy linear algebra. Toy simulation of §3 is infeasible, since it is only meaningful at astronomical sizes.

<details><summary>Replay script (scratch only; run with `ulimit -v 2000000; timeout 90 uv run --offline --no-project --with sympy python chk.py`)</summary>

```python
import math, cmath, random, itertools
from sympy import isprime, factorint, jacobi_symbol as jac, sqrt_mod, primerange
from fractions import Fraction as Fr
random.seed(1)
def sqf(n): return all(e==1 for e in factorint(n).values())
def roots(G,p,k):
    # all u mod k with 4G u^2 = -p mod k
    fs=list(factorint(k)); loc=[]
    for l in fs:
        inv=pow(4*G,-1,l); r=sqrt_mod((-p*inv)%l,l,all_roots=True)
        if not r: return []
        loc.append((l,r))
    out=[]
    for combo in itertools.product(*[r for _,r in loc]):
        x=0
        for (l,_),c in zip(loc,combo):
            x+= c*(k//l)*pow(k//l,-1,l)
        out.append(x%k)
    return sorted(out)
cnt=dict(static=0,neg=0,moving=0,sec6=0,hJ=0,fail=0)
ps=[]
while len(ps)<300:
    q=random.randrange(10**11,10**12)//24*24+1
    if isprime(q): ps.append(q)
for trial in range(4000):
    p=random.choice(ps)
    # static side: G squarefree small, k = -1 mod 4G*Dpow, k=3 mod4, squarefree, (p/k)=-1
    G=random.choice([1,2,5,10,11,22,55]); Dp=random.choice([2,4,8])
    mod=4*G*Dp//math.gcd(G,Dp) if False else 4*G*Dp
    k=random.randrange(mod-1, 4000, mod)
    if k<7 or not sqf(k) or math.gcd(k,p)>1 or jac(p,k)!=-1: continue
    R=roots(G,p,k)
    if not R: continue
    U=(k+1)//(4*G); assert (k+1)%(4*G)==0
    for u in R:
        if not (0<u<k/2): continue
        T=(p+4*G*u*u)//k; assert k*T==p+4*G*u*u; assert T%4==3
        J=U//u
        for JJ in set([J,J+1]):
            if JJ<1 or math.gcd(JJ,k)>1: continue
            e=U-JJ*u; v=JJ*T-u
            if e>=0:
                X=(p+T)//4; assert 4*X==p+T and X%G==0
                assert X//G==U*T-u*u==u*v+T*e
                assert 4*G*(u*v+T*e)==p+T and u<T/2<v and (u+v)%T==0
                assert (p+4*G*u*u)//T==k
                # u | X/G iff u | e iff e==0 (given e<u)
                if e<u: assert ((X//G)%u==0)==(e==0)
                # sec6 identity and reduced denominator
                A=X; C=(A+G*u*u)//T; assert (A+G*u*u)%T==0 and C==G*U
                assert Fr(4,p)==Fr(1,A)+Fr(1,p*C)+Fr(G*u*u,p*A*C)
                g=math.gcd(u,X//G); f=u//g
                den=Fr(p*A*C,G*u*u).denominator
                if all(factorint(u).get(q,0)==1 for q in factorint(f)) and math.gcd(f,G)==1:
                    assert den==f*f,(den,f)
                cnt['static']+=1
            else:
                h=1-4*G*e; assert h==4*G*JJ*u-k and h>=1
                Xp=G*u*v; assert 4*Xp-p==h*T and u+v==JJ*T
                assert math.gcd(h,JJ)==1; cnt['hJ']+=1
                paid=((u+v)%(h*T)==0); assert paid==(h==1)
                cnt['neg']+=1
# moving side
for trial in range(4000):
    p=random.choice(ps)
    G=random.choice([1,3,7,13,21,39]); 
    if jac(G,p)!=1: continue
    Dm=random.choice([3,9,27])
    # k = -p mod 4? need k=3 mod 4 and k=-p mod G*Dm (G odd, may contain 3)
    M=4*G*Dm
    k0=next(t for t in range(3,M+4) if t%4==3 and (t+p)%(G*Dm)==0)
    k=random.randrange(k0,6000,M)
    if not sqf(k) or math.gcd(k,6*p)>1 or jac(p,k)!=-1: continue
    x=(p+k)//4; assert (p+k)%4==0 and x%(G*Dm)==0
    R=roots(G,p,k)
    if not R: cnt['fail']+=1; continue
    for u in R:
        if not(0<u<k/2) or u%Dm: continue
        T=(p+4*G*u*u)//k; assert (T+1)%(4*G)==0
        N=(T+1)//(4*G); assert x//G==k*N-u*u
        e=N%u; jj=N//u; v=jj*k-u
        assert x//G==u*v+k*e  # BANK floor
        assert e%Dm==0
        A=x; C=(A+G*u*u)//k; assert C==(T+1)//4 and C%G==0
        assert Fr(4,p)==Fr(1,A)+Fr(1,p*C)+Fr(G*u*u,p*A*C)
        cnt['moving']+=1
print(cnt)
# Fourier product formula check, toy S
def fourier_check():
    p=1000033 if isprime(1000033) else None
    for p in [q for q in primerange(10**6,10**6+2000) if q%24==1][:3]:
        S=[s for s in primerange(29,200) if s%24==5 and jac(-p,s)==1][:5]
        if len(S)<5: continue
        k=math.prod(S); G=1
        R=roots(G,p,k); assert len(R)==32
        for (j,a,b) in [(1,0,1),(3,7,2),(11,5,7)]:
            if math.gcd(b,k)>1: continue
            binv=pow(b,-1,k)
            c=sum(cmath.exp(2j*math.pi*j*(((u-a)*binv)%k)/k) for u in R)/len(R)
            prod=1
            for s in S:
                zs=sqrt_mod((-p*pow(4*G,-1,s))%s,s)
                prod*=abs(math.cos(2*math.pi*j*zs*pow(b*(k//s),-1,s)/s))
            assert abs(abs(c)-prod)<1e-9,(abs(c),prod)
        print('fourier ok p',p,'S',S)
fourier_check()
# second moment: average over units of cos^2(2pi t/s) = 1/2 - 1/(2(s-1))
for s in [5,29,101]:
    m=sum(math.cos(2*math.pi*t/s)**2 for t in range(1,s))/(s-1)
    assert abs(m-(0.5-0.5/(s-1)))<1e-12
print('second moment ok')
```
</details>

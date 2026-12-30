# REVIEW_INVERSE_OPUSB — independent hostile cross-lab review of z133 INVERSE

Reviewed: `notes/z133/INVERSE.md` at `9c724ee52` (diff `64dabdfcc..9c724ee52` touches only that note; no scripts or data in the lane commit).
Reviewer: Claude Opus (side agent z133-rinverseb), hostile cross-lab review of Astra work. Author lab ≠ reviewer lab.
Inputs taken as given (not re-proved): ISLAND §§1–3 (z132), FIVE §1 (z132), WILD §§2–2.1 (z127), TRYHARD §2 NF1 (z113); I re-read each cited statement and checked that its hypotheses are met, and replayed parts of them numerically (§4 below).

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §§1–3; the fixes are about framing, rate and wording. No CLAIMED proof of ES. Triage NULL and STATUS delta none: **agree**.

## 1. Line-by-line checks of §1 (all by hand, then numerically)

* **(2)** `4x−p=k`: `4·6Q(m+9)/20=(6Qm+54Q)/5=(5p+1+54Q)/5`, so `k=(54Q+1)/5`. This is integral since `Q≡1 mod 5`. `G` is integral since `m≡11 mod 20`. `k<p` follows from `6Q(m−9)>2` (FIVE §1). Also `k≡3 mod 4` (`5k=54Q+1≡7`) and `k≡2 mod 3` (`5k≡1 mod 3`). ✔
* **First side and ISLAND.** ISLAND's `m` is Q, `d=6m`, `y=U=3`. Its (2) reads `Q⁵·81≤9p/10000`, i.e. exactly (1). Its other hypotheses: `1<3<√Q`, `9≡9 mod 20`, `(3,Q)=1`, `p≡1 mod 8` in all three classes 1, 121 and 361 mod 840 (these are exactly the Mordell classes with `p≡1 mod 5`). Composite Q is allowed (ISLAND does not need primality of m; FIVE §5 relies on this as well). In ISLAND's notation the triple has `F=G₀,a=d₀,z=3,c=5`. Gcd, credit, debt and quotient are as stated, and the third slot `5pG₀/9` is nonintegral since `3∤G₀⇔3∤Q`. ✔
* **(4)** Put `x=FAV`. Then `1/(pFAh)+1/(pFVh)=(A+V)/(pxh)=k/(px)=4/p−1/x`. ✔ In ISLAND (1) this is the II lift `a=A, v=V, z=1, c=h`: a debt-one lift at k, so the minimum at k is 1 trivially. By ISLAND isolation (output debt 1 ≤ U=3, and `x≠x₀` unless `m=Q`), the output shares no denominator with the input vertex. The claim "without retaining any denominator" is therefore correct. That (4) is not the FIVE retaining move is also consistent: FIVE §1 shows that no completion retaining `5px` exists at y=3, since `M≥14>45/4`.
* **Bullet 1.** `V₀=k−6Q=(24Q+1)/5`. If `V₀|G`, then `p=24QG−k≡−6Q≡1/4 mod V₀`. Conversely `24QG≡0` forces `V₀|G` when `(V₀,24Q)=1`, and `V₀` is automatically odd, prime to 3 and prime to Q. `5|V₀⇔Q≡1 mod 25`, which would force `p≡4 mod 5`. Each prime factor of `V₀` sees p as a square, so has positive symbol. ✔
* **Bullet 2.** `A=3a, V=b`, `b≡−3a mod k`. Then `AV=3ab|6QG` and `3|x/V`. Also `(x,k)|p` with `k<p`, so `(G,k)=1`. Sign: `(b/p)=(p/b)=(−k/b)`; Jacobi reciprocity with `k≡3 mod 4` gives `(−k/b)=(b/k)=(−3/k)=(k/3)=(2/3)=−1`. ✔ With `g=(3a,b)`, the price `hb` follows from the classical form `pγ+α+β=4αβγδ` with `γ=h/g`. ✔
* **Remark (form, see fix 2).** The third condition `3|x/V` in (3) holds automatically whenever `3∤V`, because `3∥6Q` contributes to x. Both routes have `3∤V` (`V₀≡1 mod 3`; `b` prime ≠3). So "3 divides the new credit" comes from the factor 6 in `d=6Q`; it is not a property that has to be won. In the general criterion it is a real restriction: my sweep found 2178 classical payments `AV|x, k|A+V` with `3∤x/V`.

## 2. §2 (qualitative Dickson) — checked by hand

* **Classes for Q.** They give `Q≡11 mod 20` and `V₀≡53≡3 mod 5` (`24·11+1=265`). For odd `ℓ≤B` with `ℓ≠5`, `5V₀≡25 mod ℓ`, so `V₀` has no prime factor ≤B. ✔ The CRT moduli (high powers of primes ≤B, `Q²`, `V₀`) are pairwise coprime and the prescribed residues are units, so Dirichlet applies. ✔
* **Units at the prescribed primes.**
  * At `ℓ≤B`, `(ap+b)/(a+b)≡1` given one extra digit. `(5p+1)/6≡1` at 2, 3 and 5. `(p+Q)/4`: `p+Q≡4 mod 8`, `≡2 mod ℓ` for odd `ℓ≠5`, and `≡12 mod 25`.
  * At Q, `ap+b≡(5b−a)/5` with `0<|5b−a|≤5J<Q`. The only zero is at `(5,1)`, which is excluded.
  * At `r|V₀`: `(a+4b)/4` with `a+4b≤5J<r`; `p+Q≡5/24`; `5p+1≡9/4`. ✔
* **Admissibility elsewhere.** `t=3+|S|<B<r`, and the roots `0, −1/5, −Q, −b/a` are pairwise distinct (`b/a=Q` would need `b>J`). ✔ After the prime values: `m≡1/11≡11 mod 20` and `V₀|G`.
* **Screens.**
  * The shifts in S have symbol `(b/p)=+1`. Every prime ≤2J is positive (`p≡1 mod 8` and `p≡1 mod ℓ`), so the cofactor `(ap+b)/(a+b)` is positive and the shift is inactive. ✔
  * **NF1** (TRYHARD §2: Q≡−1 or −p mod 4ac, which coincide since `p≡1 mod 4ab`): `(p/f)=(−ab/f)=−1` for `f≡−1 mod 4ab`. I checked this by Jacobi reciprocity for each odd prime of ab and by the 2-supplement for `f≡7 mod 8`. This is impossible on S. On `(5,1)`, `f≡4 mod 5` is impossible on divisors that are 1, 2 or 3 mod 5. ✔
  * **WILD §2.1 at the labels.** Only the labels Q and m survive mod 4. At m the bound `m≤400Q²` fails eventually. At Q only Type I is possible, and `X≡5Y mod Q`. Because `(p+Q)/4` is prime, the ratio `X/Y` lies in `{1,−1/20,−20}` mod Q, and `−1/20≡5⇔Q|101`. ✔ The WILD §2.1 II-exclusion and its size bound do not use primality of Q (re-derived).
* **F4 table.** 2521: `(5p+1)/6=2101=11·191`, both factors 11 mod 20, and `2521≡1 mod 840`, so it is **in** the domain. Replayed: G=10, k=119; neither route nor the general `AV|x` criterion holds, so "not automatic" is correct. 3361: `2801` is prime and `≡1 mod 20`, so there is no split. ✔

## 3. §3 (quantitative Dickson, the sieve, simultaneity) — checked by hand

* **Parity and classes.** Odd s together with odd `|I|` gives `Q≡3 mod 8`, `Q≡1 mod 5` and `m_Q=ZW/Q≡11 mod 20`, since the complement has an even number of `Q_j` (`11²≡1 mod 20`) and `W≡1/Z≡11 mod 20` at large argument. There are `2^{s−1}` odd subsets. ✔
* **Units at Q_i.** For `Q_i∤Q`, the earlier `Q_j` stay themselves and the later ones are ≡1 mod `Q_i`. Hence `5Q′−1∈(0,Q_i)` by the growth `Q_i>100J∏_{j<i}Q_j`. ✔ At 5 one only needs `Q≡1 mod 5` (the mod 25 class is not preserved under products, but it is no longer used). ✔
* **G's root vs the list.** `G=(p+k)/(24Q)`. Distinct subset products differ by a factor >100J (take the largest index in the symmetric difference), and `k∈(10Q,11Q)`, so `k` is not in 𝒬. Also `k>J≥b/a`. ✔
* **Sieve.** The local densities are `ρ(r)=t+1_{r≡c}` off a finite set. The remainders are `|R_d|≤ρ(d)`. Level `X^{0.1}` (Selberg λ) gives a total remainder `X^{0.2+o(1)}`. The lower bound for the Selberg denominator via the product measure and Markov (expected `log d≤(t+1)δ log X+O(1)` against `log √D`) is the standard argument and is correct for small δ. Mertens in the class c mod k gives `V(z)≍(log X)^{−t−1/φ(k)}`. Comparing with the assumed `≫X/(log X)^t` lower bound gives relative density one, and a union over the `2^{s−1}` fixed Q is fine. Here `c=−3` is a unit since `k≡2 mod 3`, and `r=3` is impossible. ✔
* **Simultaneity is honest.** p is fixed first and each Q uses its own prime `r_Q|G_Q`. There is no re-selection.

**Verdict on the quantitative claim: correct as stated, but its effective content is nil at any accessible size** (fix 1). Two reasons:
* The exceptional proportion is only `≪(log X)^{−1/φ(k_Q)}`.
* §§2–3 force `Q≡1 mod ℓ` for all odd `ℓ≤B` with `ℓ≠5`, `B>101`. So Q exceeds the product of those primes (>10³⁰), φ(k) is of the same size, and the bound is below 1/2 only once `log X>2^{φ(k)}`.

The note's last paragraph already disclaims growing Q, but §0 advertises "relative-density-one" without the rate.

## 4. Independent numerical replays (exact integer arithmetic; Python via uv)

Scratch `/tmp/z133inv.anwLuo` (mktemp), `ulimit -v 1000000`, `timeout ≤88`, one process each, all runs <3 s except the fixed-Q runs (<60 s).

**(a) Sweep.** `replay.py 40000000` covers all primes `p<4·10⁷` in 1, 121 and 361 mod 840 with all prime factors of `(5p+1)/6` ≡1 mod 5: 6788 primes, 1957 ordered splits `Q<m` with both 11 mod 20, 87 of them with composite Q. Results:
* **Algebra.** `k=(54Q+1)/5`, `k≡3 mod 4`, `k≡2 mod 3` and `(G,k)=1` hold in all 1957 splits. The FIVE (1) identity holds in all of them.
* **Identity (4).** It holds for **every** classical payment `AV|x, k|A+V` found (791 splits pay; 0 identity failures).
* **Bullet 1.** `V₀|G⇔4p≡1 mod V₀` in all splits (18 with `V₀|G`).
* **Bullet 2.** In all 8 splits with a prime `r≡−3 mod k` dividing G, `(r/p)=−1`.
* **WILD (5)** by brute force over all X,Y (and D):
  * At label Q: 665/1957 hits, **all Type I** (consistent with WILD §2.1). Among the 54 splits with `(p+Q)/4` prime there were **0** hits, which confirms that the §2 ratio argument is load-bearing and works.
  * At label m: 0 hits whenever `m>400Q²`.

**(b) Fixed Q in ISLAND's regime (1).** `fixedQ.py` samples consecutive primes with prime `m`.

| sample | ISLAND (1) | x₀-sterility (Types I and II at k₀) | §3 route (prime `r≡−3 mod k` divides G) | general bullet 2 (`ab|G`, `b≡−3a`) | full criterion |
|---|---|---|---|---|---|
| Q=11, k=119, first 150 primes above 2·10¹⁰ | holds in all | no failures | 3/150 | 78/150 | 139/150 |
| Q=31, k=335, first 60 primes above 3·10¹² | holds in all | no failures | 0/60 | 16/60 | 47/60 |

So the route that §3 proves almost always occurs is the rarest of the three at accessible sizes. The general classical criterion succeeds typically but is not what is proved. This matches fix 1. (Q=11 and 31 do not satisfy §2's `Q≡1 mod 3`; these replays test §1 and the rate, not §2's progression.)

**Not checked:** the ISLAND, FIVE and WILD proofs themselves (only their hypotheses and numerical consequences); any realization of the full §2 or §3 prime list (for J≥5, `p≡1 mod lcm(1..20)` with Q above the primorial-sized B, this is out of reach); the Selberg constants; the EIGHTH and HINGE "evasion" remarks beyond confirming that the output releases `5px`; priority.

## 5. Required fixes (by location)

1. **§0 Result and §3 Theorem.** State the rate: the exceptional proportion is `≪_{list,Q}(log X)^{−1/φ(k_Q)}`, with `k_Q=(54Q+1)/5` and `Q` larger than the product of the odd primes ≤B except 5. Say that density one is therefore purely asymptotic, and cite the numerics above or an equivalent replay.
2. **§0 Result and §1 "Thus 3 divides the new credit".** Add a one-sentence plain translation: "(4) is a classical Elsholtz–Tao Type II solution at `x=(p+k)/4`, `k=(54Q+1)/5`; 'paying debt three' means only that the credit `x/V` contains the factor 3 of `d=6Q`, automatic when `3∤V`." Without it, a reader of §0 could take "pays the isolated debt" to be more than bookkeeping.
3. **§0 "The WILD tests at all price-five labels fail first."** This is unclear. Rewrite as: "no NF1 payment through price J, and no WILD (5) payment at any negative 3 mod 4 label of `5p+1` at any price."
4. **§3 "with all the negative labels now allowed".** Replace with: "at every 3 mod 4 negative label, namely all Q∈𝒬 and all `m_Q`." Also note there that WILD §2.1's Type II exclusion and its size bound do not use primality of the label (true; currently implicit).
5. **§0 Label.** Name the inputs separately: §2 qualitative Dickson, and §3 the Bateman–Horn-order **lower bound** for one fixed list. As written, "specified affine prime-tuple inputs" is vague.
6. **Review line.** Update it with this report. Optionally add a replay script; the lane commit has no numerical sanity check at all, although the claims are cheap to test (§4).

## 6. Triage

NULL (positive conditional partial transfer) is correct. It is a planted or typical classical Type II solution on conditional, density-zero prime families. It gives no new ES coverage and no bound. STATUS delta: none. At most a WAVES line; nothing for FRONTIER.

## Appendix: replay sources (as run)

```python
# Independent replay of INVERSE §1 algebra, §1 bullets, §2/§3 screen ingredients on small residual primes.
import sys, math
from fractions import Fraction as Fr
LIM=int(sys.argv[1]) if len(sys.argv)>1 else 3*10**7
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f
def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def divisors(f):
    ds=[1]
    for q,e in f.items(): ds=[d*q**i for d in ds for i in range(e+1)]
    return ds
def leg(a,p): 
    r=pow(a%p,(p-1)//2,p); return -1 if r==p-1 else r
stats=dict(primes=0,splits=0,full_pay=0,prime_r=0,V0=0,signfail=0,id_fail=0,k_mod=0,wildQ_hits=0,wildQ_tested=0,ratio_tested=0,ratio_hits=0,wild_m_hits=0,three_credit_fail=0,composite_Q=0)
examples=[]
for p in range(1,LIM,840):
  for off in (0,120,360):
    P=p+off
    if P>=LIM or not isprime(P): continue
    n=(5*P+1)//6; fn=factor(n)
    if any(q%5!=1 for q in fn): continue
    stats['primes']+=1
    for Q in divisors(fn):
        if Q%20!=11: continue
        m=n//Q
        if m%20!=11 or m<=Q: continue  # Q the smaller side; opposite orientation uses x=6QG
        stats['splits']+=1
        if len(factor(Q))>1: stats['composite_Q']+=1
        G=(m+9)//20; x=6*Q*G; k=4*x-P
        assert k==(54*Q+1)//5 and (54*Q+1)%5==0
        if k%3!=2 or k%4!=3 or math.gcd(G,k)!=1: stats['k_mod']+=1
        # 4/p = 1/x + 1/(5px) + 9/(5pG) (displayed debt-three lift)
        assert Fr(4,P)==Fr(1,x)+Fr(1,5*P*x)+Fr(9,5*P*G)
        # full criterion: AV|x, k|A+V
        fx=factor(x); pays=[]
        for A in divisors(fx):
            for V in divisors(factor(x//A)):
                if (A+V)%k==0:
                    pays.append((A,V))
                    F=x//(A*V); h=(A+V)//k
                    if Fr(4,P)!=Fr(1,x)+Fr(1,P*F*A*h)+Fr(1,P*F*V*h): stats['id_fail']+=1
                    if (x//V)%3!=0: stats['three_credit_fail']+=1
        if pays: stats['full_pay']+=1
        fG=factor(G)
        rs=[r for r in fG if r%k==(k-3)]
        if rs:
            stats['prime_r']+=1
            for r in rs:
                if leg(r,P)!=-1: stats['signfail']+=1
        V0=(24*Q+1)//5
        if G%V0==0:
            stats['V0']+=1
            assert (4*P-1)%V0==0
        elif math.gcd(V0,30*Q)==1: assert (4*P-1)%V0!=0
        # WILD (5) at label Q: type II 4XY|Q+1 and type I 4DXY=Q+P, Q|X P+Y (X,Y ordered)
        stats['wildQ_tested']+=1
        hit=False
        for tgt in (Q+1,Q+P):
            if tgt%4: continue
            for X in divisors(factor(tgt//4)):
                for Y in divisors(factor(tgt//4//X)):
                    if (X*P+Y)%Q==0: hit=True; wt=('II' if tgt==Q+1 else 'I')
        if hit:
            stats['wildQ_hits']+=1
            if wt=='II': print('TYPE II at Q?!',P,Q)
        if isprime((P+Q)//4):
            stats['ratio_tested']+=1
            if hit: stats['ratio_hits']+=1
        # label m: WILD says no payment if m>400Q^2
        if m>400*Q*Q:
            for tgt in (m+1,m+P):
                if tgt%4: continue
                for X in divisors(factor(tgt//4)):
                    for Y in divisors(factor(tgt//4//X)):
                        if (X*P+Y)%m==0: stats['wild_m_hits']+=1
        if len(examples)<12: examples.append((P,Q,m,G,k,len(pays),rs,G%V0==0))
print(stats)
for e in examples: print(e)
```

```python
# fixedQ.py
import sys
exec(open('replay.py').read().split('stats=dict')[0].replace('LIM=int','LIM=0 and int'))
Q=int(sys.argv[1]); start=int(sys.argv[2]); want=int(sys.argv[3])
k=(54*Q+1)//5; G0=(Q+9)//20
cnt=dict(n=0,prime_r=0,anyr_sub=0,full=0,x0_ster_fail=0,island_ok=0)
P=start-(start%840)+1
while cnt['n']<want:
    P+=840
    if (5*P+1)%(6*Q): continue
    m=(5*P+1)//(6*Q)
    if m%20!=11 or not isprime(m) or not isprime(P): continue
    cnt['n']+=1
    if 90000*Q**5<=P: cnt['island_ok']+=1
    # first side sterility of x0 (ISLAND): no rt|x0 with k0|r+t or k0|p r+t
    d0=6*m; x0=G0*d0; k0=4*x0-P; assert k0==(54*m+1)//5
    fx0=factor(x0)
    for r in divisors(fx0):
        for t in divisors(factor(x0//r)):
            if (r+t)%k0==0 or (P*r+t)%k0==0: cnt['x0_ster_fail']+=1
    G=(m+9)//20; x=6*Q*G; fG=factor(G)
    if any(r%k==k-3 for r in fG): cnt['prime_r']+=1
    # signed subproducts b/a = -3 with ab|G (bullet 2 general)
    dG=divisors(fG); ok=False
    for a in dG:
        for b in divisors(factor(G//a)):
            if (b+3*a)%k==0: ok=True;break
        if ok: break
    if ok: cnt['anyr_sub']+=1
    fx=factor(x); ok=False
    for A in divisors(fx):
        for V in divisors(factor(x//A)):
            if (A+V)%k==0: ok=True;break
        if ok:break
    if ok: cnt['full']+=1
print(Q,k,start,cnt)
```

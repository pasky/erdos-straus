# REVIEW_SMALL_OPUSF — hostile cross-lab review of `notes/z128/SMALL.md` at a6e9df6f2

Reviewer: Opus (Claude) side agent z128-rsmallf, hostile and independent of the Astra author. I read the
note at `a6e9df6f2` (`git show a6e9df6f2:notes/z128/SMALL.md`) and the diff `78d9b4014..a6e9df6f2`. That
diff touches only the note: §0 Extension, the new STATUS delta, and §§8–9. The lane added no scripts or data.
Priority went to §§8–9, but §§2–6 carry the load for §8, so I re-derived them as well.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in §§1–9. The required fixes concern scope and
wording in §0 and in the STATUS delta, and the redundant bookkeeping in §9. **No CLAIMED ES proof**, and nothing
here pretends to be one: the result is a pointwise capped-relaxation rate.
**Triage:** RECORD (repository comparison only; not cap 0 and not bounded cap). This review is the one required
other-lab review. The record is not a published one, so the gate does not require a second review. Even so, a
second audit of §5 (the new sequential-fibre mechanism) would be cheap insurance before HEADLINE-style wording,
since the new rate also beats the Chowla-conditional z82 Q rate (for a different support).

## 1. What is claimed, stated precisely

* §§1–7: at `p≡1 (8)` with q the least prime `3 mod 4` nonresidue, `U=⌈log q⌉`, a packet has
  `log(1+cap) ≪ Z:=log U·log₂U` and `log k ≪ U^51`. The variant `q=ℓ≡1 (4)` holds rel. Dirichlet GRH.
* §8 (new): the same cap rate and `log k ≪ U^51` at `U=⌈log ℓ⌉` for **any** least nonresidue ℓ, **without
  GRH**. This works by taking a pivot prime `q>ℓ`, `q≡3 (4)`, `log q≪U`, and planting ℓ exactly once in x. There
  is an auxiliary form with M (squarefree, primes ≥p, `M≤e^U`) for which `(x,M)=1` under (7).
* §9 (new): `log(1+e*(n)) ≪ Z` at `U=⌈log rad n⌉` for every integer n>1 as R→∞, by scaling from the smallest
  prime factor. The same holds at `U=⌈log₂R⌉` rel. Dirichlet GRH (+LLS). The root support is unrestricted.

## 2. Line-by-line checks

### §6 packet algebra (both §§1–7 and §8 depend on it): checked by hand
Let `y=px(1+w)/k` and `z=y/w`. Then `1/x+1/y+1/z=1/x+k/(px)=4/p` ✓. `k|1+w` makes y an integer ✓.
`gcd(w,1+w)=gcd(w,p)=gcd(w,k)=1` gives `den z = w/gcd(w,x)` ✓. W₊ takes exponents {1,3} at odd-valuation primes
of G and {0,2} at even-valuation `v_i`. Because h is odd, `h·e−v_l(x)` is even ✓. `rad r | y` holds because
`v_l(y)=v_l(x)≥1` at every prime of w (`D|x` covers the even-valuation `v_i`) ✓. r is odd and coprime to p ✓.
`cap≤3h/2` ✓. Euler: `(W₊/t)=−1` and `h/((t−1)/2)` odd give `W₊^h≡−1 (t)` ✓. `h=H·(t′−1)/2` is odd ✓.
The funded variant keeps `|e_l|≤v_l(x)`, so num·den divides x ✓.

### §6 signs and t′
`4x≡p` at primes of k ⇒ `(x/l)=(p/l)` ✓. At q: `−1`, and `(b/q)=−(−1/q)` gives `(G/q)=(−1/q)` ✓. At t<q,
`t≡3 (4)`: `(t/p)=1` by the minimality of q ✓.

For t′, I recomputed `(t′/b)` as Jacobi symbols. `qat′≡−p (mod r,s)` and `b≡1 (4)` give
`(t′/b)=(p/b)(q/b)(a/b)=(b/q)(−1)^{|A|}=−1` ✓. The lift to `2^j∈(4X,8X]` with a representative above X forces
`t′>X`. Linnik gives `log t′=O(Z)<log q` ✓. The `b²` condition gives `b∥x` ✓.

### §§2–3: donors and the cut
* Prime count: there are ≥1000 log U primes in (z/2,z], so `binom(1000 log U,200 log U)≥5^{200 log U}>U^{200}` ✓.
* `log D₀=O(Z)` ✓.
* Exceptional conductor: omitting one of its odd prime factors means it cannot divide 4d. Conductors 4 and 8
  are handled ✓. This is the BANK §3/H4 Lemma 7b input at `X₀=D₀^B`, a per-modulus lower bound. I did not
  re-audit that input.
* Pigeonhole on odd `b₀` gives `≫U^{200}/Z²≫U^{55}` ✓. `H=b₀∏l` is odd and `log H=O(Z)` ✓.
* §3 second moment `B₁²N+X⁴N²` ✓. The exceptional count `o((B₁/log B₁)²)` follows from `N≫Z²` ✓.
* The q-sign requirement on b is the **only** place §§1–7 needs GRH when `q≡1 (4)`. §8 has no such requirement ✓.

### §4: coverage and (3)
* `q≡3 (4)` ⇒ `(q−1)/2` is odd ⇒ `v↦χ(v²)` has odd order >1, so it is nonreal ✓.
* At `q≡1 (4)` the order-2 χ on the squares pulls back to the Legendre symbol mod q. So the restriction to
  `q≡3 (4)` without GRH is genuinely needed, and §8 respects it.
* The sizes are right: Bonferroni moduli `≤exp(O(log²U))` and conductor log `O(U)=o(√log V)` with `V=e^{U³}`.
* Truncation: `(O(log₂U))^j/j!` at `j≈log U` is `U^{−(1−o(1))log₂U}=o(1/(U³log U))` ✓.
* Coverage: `q·.51^{10U}→0` because `10·|ln .51|≈6.73>1` and `U≥log q` ✓. In §8, `n=⌈20(U+log q)⌉` handles
  the Linnik-sized q ✓.

### §5: the new mechanism, re-derived
* **5.1.** `|F|≥binom(U^8,U^5)/(m₀D_{i−1})≥exp(3U^5log U−O(U⁴))>V²` ✓. A nonzero difference has `≤U^5·O(Z)/U³`
  prime factors above V ✓. That gives `Σ_v C_v≪U²Z`, hence `Pr(C_v>U^9/V)≪U^{−3}log U` ✓. Markov plus a union
  over the n steps gives `o(1)` ✓.
* The "good block" event depends only on `(v_i,F)` and not on ξ, so a single draw serves every ξ ✓.
* Order of `ξ²_{v_i}`: since `v−1=2·(U^{11}-rough odd)`, the order exceeds `U^{11}` ✓. The arc count
  `2V(4U^{−12}+U^{−11})<V/U^9` ✓. Later quadratic components die on squaring; the old component is constant on F ✓.
* **5.2.** Reciprocity for `t,v≡3 (4)` turns a prescription on `(t/v)` into one on `(v/t)`, of density
  `≤2^{−100U}`. `Π=exp(O(UZ))=o(V)` ✓. The union over `φ(m₀)2^{i−1}`, `U^{42}` blocks and n steps is `o(1)` ✓.
  In §8, `φ(m₀)≤e^{4U}` is beaten by `2^{−100(n+U)}` ✓.
* **(4)⇒(5).** `|cos πθ|≤exp(−2‖θ‖²)` holds (π²/2>2) ✓. Fourier inversion keeping the pure m₀ terms gives a main
  term `Pr(A≡a)/φ(D)≥1/(2φ(m₀)φ(D))` and an error `≤exp(−U^8)`, with `log φ(m₀D)=O(U⁴)` ✓. The parity class is
  determined mod 4 and has mass exactly 1/2 ✓.

### §8, line by line
* Donors < X < ℓ and `r,s<2X^5<ℓ` by (7). So all of them are residues at p ✓.
* Number of donors: `N/2` have constant `(ℓ/t)`, and `≥N/8≥U^{50}` of those have `(b/t)=−1` ✓.
* `log m₀ ≤ 3+O(Z)+2U+U ≤ 4U` ✓.
* (8) is compatible:
  * `−p+bℓ` is a unit mod each prime of bℓ, because ℓ, r, s < p ✓.
  * For `l|M`, one may fix one unit class `≠−p/a` (here `l≥17` is odd). When `l=p` the condition just says `q≠p` ✓.
  * With the 2-adic lift `(8ℓ,16ℓ]` and representatives >ℓ: `q>ℓ`, `q≡3 (4)` (since `a≡1 (4)`), `log q≪U` by
    Linnik ✓.
  * q is distinct from every prime of M, from the donors and from the `v_i` (`V=e^{U³}≫q,M`) ✓.
* Consequences: `k≡3 (8)` ⇒ x is odd; `bℓ∥x`; `(x,M)=1`; `D|x`; `(k,px)=1` ✓.
* **Sign adjustment (the crux of the pivot change):**
  * For an odd prime `l|x` and `k≡3 (4)`, `(l/k)=(−k/l)=(p/l)` ✓. So `(ℓ/k)=−1` and `(b/k)=+1`.
  * Since |S| is even, `(ℓ/S)=ε^{|S|}=1` and `(b/S)=(−1)^{|S|}=1`. Hence `(ℓ/q)=−1` and `(b/q)=+1` ✓.
  * Four cases (remove ℓ or not, then b or not) reach `(G/q)=−1` and `(G/t)=−1` on all selected t. ℓ and b are
    removed whole (their exponent is 0, outside w), so no parity mismatch arises ✓.
  * `h=H` works because there is no t′ ✓.
* Toy replay (§3 below): 1586 real CRT instances passed every sign assertion.

### §9, line by line
* Scaling by `m=n/p`: `den(zm)=r²` requires `(r,m)=1`. Together with `(r,p)=1` this is `(r,R)=1` ✓. `rad r|ym` ✓.
* `p≢1 (8)` (including p=2): an integral solution scales to cap 0 ✓ (replayed).
* Branch (7), `M=R`: M is squarefree with primes ≥p and `M≤e^U` ✓. The root lies on x, and `(x,R)=1` ✓.
* Branch `ℓ≤exp(CZ)`: z81 P (re-read at a6e9df6f2) gives a root that is a **power of ℓ**, with
  `e≤13(q−1)/4`, `q≪ℓ^L`, offset `≤q·F_a`, `F_a<ℓ^{12}`. Since `ℓ<p≤` every prime of R, coprimality is
  automatic. So `log(1+cap)≪L·C·Z` ✓.
* The note's sub-split `p>2exp(C₁Z)` / q₀ fallback is therefore **redundant**. It is correct, though: x<p, and
  the CRTWIND L4 packet has root primes <p and cap `≤(q₀−1)/4`.
* GRH branch, `M=1`: `ℓ≤(log p)²` (LLS). Then `log k≪(log₂p)^{51}=o(log p)` ⇒ x<p eventually ⇒ root primes <p ✓.
  With bounded ℓ the cap is bounded (z81 P), and bounded p uses q₀ ✓. Large ℓ forces large p ✓.

## 3. Independent replays (exact; scratch `mktemp -d`, uv + sympy, `ulimit -v 2000000`, one process, <90 s each)
* **§7 direct q₀ packet + CRTWIND L4** (§9 fallback): for all 4466 primes `p≡1 (8)`, `17≤p<2·10⁵`:
  * `(q₀+2)²≤p+8` ✓;
  * the packet is a valid capped relaxation (Fraction identity, den square, r odd, `(r,p)=1`, `rad r|y`) ✓;
  * x<p and root primes <p ✓;
  * cap ≤ `(q₀−1)/4`, max cap 16 ✓.
* **z81 Corollary P re-derived** (as the §9 bounded-ℓ fallback): primes `p≡1 (8)` below 2·10⁴, with the
  F₅/F₁₃ lift when `s²|p+q`. All packets are valid. The root is exactly a power of s=ℓ, with
  `cap=(h−1)/2≤13(q−1)/4` (max 87) ✓.
* **§9 scaling:** 300 random composites (smallest prime `p≡1 (8)`, with extra primes and square factors) are
  valid for n after scaling by n/p. The classical `p∈{2, 3 (4), 5 (8)}` cases scale to cap 0 ✓.
* **§8 sign algebra, toy:** p≡1 (8) in [10⁶,6·10⁶] with ℓ≥23. Donors are `t≡3 (4)` below ℓ; S is a pair with
  constant `(ℓ/t)`; `b=rs<ℓ²` with `(b/t)=−1` on S; `M=nextprime(p)·nextprime(p+1000)`. q is found by exact CRT,
  then a prime search. 1586 instances checked:
  * x is odd; `bℓ∥x`; `(x,M)=(k,px)=1`;
  * `(ℓ/q)=−1`, `(b/q)=+1`;
  * the four-case adjustment gives `(G/q)=−1` and `(G/t)=−1` ✓.

  W₊≡−1 coverage failed in all 1586. That is expected and **not** a falsifier: the toy has no `v_i` pool (x has
  only a few primes and q≈10⁹). The packet algebra after coverage is covered by the §6 hand check and the
  direct-packet replay.
* Not replayed: §2 Gallagher/BANK input, §4 BV/linear sieve and the zero-free-region bounds, and §5's
  probabilistic estimates. The asymptotic parameters (U^55 donors, V=e^{U³}) are unreachable numerically, so I
  checked these by re-derivation only.

## 4. Exact comparison with z85 (and neighbours)
| result | inputs | support | scale | log-cap | window |
|---|---|---|---|---|---|
| z85 A | Gallagher, dispersion etc. | root 1 or `s^e`, `log s≪U` | all n, U=log R (GRH: log₂R) | `(log U)^C`, C large | `log m≪U` at p |
| SMALL §9 | §0 inputs + z81 P | **unrestricted** | all n, U=log R (GRH: log₂R) | `≪log U·log₂U` | not controlled at U=log R (§8 branch `log k≪U^{51}`, may exceed p) |
| z85 B | as A | unrestricted | hard p, U=log ℓ | `(log U)^C` | `log(4x−p)≪U²/log U`; GRH `≪U` |
| SMALL §8 | §0 inputs, no GRH | unrestricted | all p≡1 (8) ⊇ hard, U=log ℓ | `≪log U·log₂U` | `log k≪U^{51}` |
| z82 Q | Chowla (+GRH) | z81 I single carrier | log R / log₂R | every C>2; `O_J((log U log₂U)²)` endpoint | — |
| z127 LEAST | no GRH | unrestricted | large p | `(log₂p)^C` | `≤p^{1/(4√e)+ε}` |

What changes and what does not:
* SMALL supersedes **only** the e*-rate content of z85 A and B, i.e. cap without support or window guarantees.
* z85 A (prime-power root, small window), z85 B's window, z120 P (≤3 root primes, polynomial shift) and
  z127 LEAST (simultaneous shift) all remain.
* The rate attains the z81 CAP_ZERO "scope of this certificate" barrier `log h≫log U·log₂U` for full-support
  synchronised proofs. That is consistent and gives it no slack. §7's "natural order" remark is accurate.

## 5. Required fixes (by location)
1. **§0 STATUS delta (required).**
   * State that the implied constants are absolute and that there is **no effective onset** (BV, Gallagher/
     Landau–Page, Linnik). State that the root is unrestricted and typically composite with many primes.
   * Instruct the export to rewrite STATUS line ~93 consistently. Its sentences "The stronger every C>2 in A
     remains CONDITIONAL on Chowla …" and the `O_J((log U log₂U)²)` endpoint must be scoped to root 1/prime-power
     (z81 I carrier) support. Otherwise a reader of STATUS alone would believe that Chowla is still needed for any
     e* rate below `(log U)^C`, which is now false for e* as STATUS defines it.
2. **§0 Result/Label (required, wording).**
   * Say that §8 removes GRH from the **cap** statement at `U=log ℓ` (pivot q≠ℓ).
   * The GRH alternative of §§0–7 then adds only "pivot equal to ℓ itself" and the passage to `U=log₂` scales or
     offset `<p` via LLS.
   * As written, §0 still presents GRH as the route to the least-nonresidue scale.
3. **§9 ¶3 (recommended).** The root of z81 P is a power of ℓ<p, so coprimality with R needs neither `x<p` nor
   the `p>2exp(C₁Z)` split. Simplify the passage, or mark the q₀ branch as optional. If the q₀ branch is kept, add
   CRTWIND Lemma 4 (and the classical `p≢1 (8)` identities) to the Extension's input list.
4. **§8 (minor clarity).**
   * Say that r and s are any two distinct primes in `(X^5,2X^5]` with no condition mod 4: b≡1 (4) is not used in
     §8.
   * In (8), say that for each `l|M` one fixes a single unit class `≠−p/a` (needed for Linnik), and that `l=p`
     only forces q≠p.
5. **Review line.** Cite this file.

No falsifier screen fails: F1–F4 apply unchanged, and in §8 the target sign product is `(−1)·(−1)^{|S|}=−1` with
|S| even.
Not checked: the BANK §3/H4 Lemma 7b provenance itself, the effectivity of any constant, external priority, and
the LLS constant.

## Appendix: replay scripts (verbatim, sha256 prefixes `3da2bd0134aefb8f` replay.py, `9dcd3a3b2dd932ab` toy8.py)
Run: `uv run --offline --no-project --with sympy python replay.py 200000` and then `python toy8.py`. Here
`lib.py` is `replay.py` up to `N=int(sys.argv[1])`.
```python
# replay.py
# Replay of SMALL §7 direct packet, z81 P packet, §9 scaling, §8 toy sign algebra.
from fractions import Fraction as Fr
from sympy import isprime, primerange, factorint, legendre_symbol as leg, jacobi_symbol as jac, nextprime
import random, math, sys
random.seed(1)

def check_packet(n,x,y,z):
    # capped relaxation: x,y pos ints, z pos rational, den z = r^2, r odd, gcd(r,n)=1, rad r | y; return cap
    assert x>0 and y>0 and z>0 and Fr(4,n)==Fr(1,x)+Fr(1,y)+1/Fr(z)
    d=Fr(z).denominator
    r=math.isqrt(d); assert r*r==d and r%2==1 and math.gcd(r,n)==1
    f=factorint(r)
    for l in f: assert y%l==0
    return max(f.values(),default=0), f

def lnr(p):
    for l in primerange(2,p):
        if leg(l,p)==-1: return l
def q0(p):
    for q in primerange(3,p):
        if q%4==3 and leg(q,p)==-1: return q

def direct(p):  # §7 bounded-q packet: k=q0, kernel of odd part of x, power (q-1)/2
    q=q0(p); assert q+2<=math.isqrt(p+8)+1e-9 or (q+2)**2<=p+8
    x=(p+q)//4; assert 4*x==p+q
    xo=x
    while xo%2==0: xo//=2
    W=1
    for l,e in factorint(xo).items():
        if e%2: W*=l
    w=W**((q-1)//2); assert (w+1)%q==0
    y=p*x*(1+w)//q; assert p*x*(1+w)%q==0
    z=Fr(y,w)
    cap,f=check_packet(p,x,y,z)
    assert x<p and all(l<p for l in f)
    assert cap<=(q-1)//4
    return q,cap

def z81P(p):
    s=lnr(p)
    q=next(q for q in primerange(3,10**9) if q%4==3 and (q+p)%s==0)
    j=(q-1)//2
    for a in (5,13):
        Fa=(s**a+1)//(s+1)
        if Fa%q: break
    h=a*j
    m=q*Fa if (p+q)%(s*s)==0 else q
    assert (p+m)%4==0; x=(p+m)//4
    w=s**h; assert (w+1)%m==0
    assert x%s==0 and (x//s)%s!=0, (p,s,q,m)
    y=p*x*(1+w)//m; assert p*x*(1+w)%m==0
    z=Fr(y,w)
    cap,f=check_packet(p,x,y,z)
    assert set(f)<= {s} and cap==(h-1)//2 and cap<=13*(q-1)//4
    return s,q,cap,m

N=int(sys.argv[1])
ps=[p for p in primerange(17,N) if p%8==1]
mx=0; mxz=0
for p in ps:
    q,c=direct(p); mx=max(mx,c)
    if p<20000:
        s,qq,c2,m=z81P(p); mxz=max(mxz,c2)
print("direct q0 packets ok for",len(ps),"primes 1(8) <",N,"max cap",mx)
print("z81 P packets ok for primes 1(8) < 20000, max cap",mxz)

# §9 scaling: composite n with smallest prime p≡1(8), packet from p scaled by n/p
cnt=0
for _ in range(300):
    p=random.choice(ps[:200])
    others=[random.choice(list(primerange(p+1,p+3000))) for _ in range(random.randint(1,3))]
    n=p*math.prod(others)*random.choice([1,p,others[0]])
    q=q0(p); x=(p+q)//4; xo=x
    while xo%2==0: xo//=2
    W=math.prod(l for l,e in factorint(xo).items() if e%2)
    w=W**((q-1)//2); y=p*x*(1+w)//q; z=Fr(y,w); m=n//p
    check_packet(n,x*m,y*m,z*m); cnt+=1
# p=2 and p≡3(4), 5(8) classical
for n in [2*3*5,2*101,6,3*7*11,5*13,13*29*37, 7, 2]:
    p=min(factorint(n)); m=n//p
    if p==2: X,Y,Z=1,2,2
    elif p%4==3: X,Y,Z=(p+1)//4,p*(p+1)//2,p*(p+1)//2
    else:  # p≡5 mod 8
        X=(p+3)//4; rem=Fr(4,p)-Fr(1,X)  # =12/(p(p+3)) ; p+3≡0 mod 8
        Y=p*(p+3)//8 ; Z=p*(p+3)//4
    assert Fr(4,n)==Fr(1,X*m)+Fr(1,Y*m)+1/(Fr(Z)*m) and (Fr(Z)*m).denominator==1, n
print("scaling checks ok:",cnt,"composites + classical cases")
```
```python
# toy8.py
# Toy replay of SMALL §8 sign algebra and §6 capped packet with real small numbers.
from fractions import Fraction as Fr
from sympy import isprime, primerange, factorint, legendre_symbol as leg, jacobi_symbol as jac, nextprime
import itertools, math, random
from lib import check_packet, lnr
random.seed(2)
ok=fail_cov=tried=0; caps=[]
for p in primerange(10**6, 6*10**6):
    if p%8!=1: continue
    l=lnr(p)
    if l<23: continue
    don=[t for t in primerange(3,l) if t%4==3]
    odd=[r for r in primerange(3,l)]
    for eps in (1,-1):
        cls=[t for t in don if leg(l,t)==eps]
        for Ssel in itertools.combinations(cls,2):
            S=math.prod(Ssel)
            bs=[r*s for r,s in itertools.combinations([u for u in odd if u not in Ssel],2) if all(jac(r*s,t)==-1 for t in Ssel)]
            if not bs: continue
            b=random.choice(bs)
            M=nextprime(p)*nextprime(p+1000)   # squarefree, primes >= p
            mod=(b*l)**2
            q=None
            from sympy.ntheory.modular import crt
            r8=(3*pow(S,-1,8))%8; rb=((-p+b*l)*pow(S,-1,mod))%mod
            c0,MM=crt([8,mod],[r8,rb]); c0=int(c0); MM=int(MM)
            while c0<=l: c0+=MM
            for j in range(20000):
                c=c0+j*MM
                if c!=p and isprime(c) and all((c*S+p)%ll for ll in factorint(M)):
                    q=c;break
            if q is None: continue
            tried+=1
            k=q*S; x=(p+k)//4; assert 4*x==p+k and x%2==1 and math.gcd(x,M)==1 and math.gcd(k,p*x)==1
            for u in factorint(b*l): assert x%u==0 and x%(u*u)
            assert jac(l,q)==-1 and jac(b,q)==1, (p,l,q,b)
            fx=factorint(x); K=math.prod(u for u,e in fx.items() if e%2)
            G=K; removed=set()
            if jac(G,q)!=-1: G//=l; removed.add(l)
            if Ssel and jac(G,Ssel[0])!=-1: G//=b; removed|=set(factorint(b))
            assert jac(G,q)==-1 and all(jac(G,t)==-1 for t in Ssel)
            avail=[u for u in fx if u not in removed]
            hit=None
            for rmax in range(0,len(avail)+1):
                for sub in itertools.combinations(avail,rmax):
                    if (G*math.prod(u*u for u in sub)+1)%q==0: hit=sub;break
                if hit is not None: break
            if hit is None: fail_cov+=1; continue
            Wp=G*math.prod(u*u for u in hit)
            h=1
            for t in Ssel: h=h*((t-1)//2)//math.gcd(h,(t-1)//2)
            assert h%2==1
            w=Wp**h; assert (w+1)%k==0
            y=p*x*(1+w)//k; z=Fr(y,w)
            cap,f=check_packet(p,x,y,z); assert math.gcd(math.prod(f),M)==1 and cap<=3*h//2+1
            ok+=1; caps.append(cap)
            break
        if ok>=40: break
    if ok>=40: break
print("toy §8 instances: tried",tried,"packets ok",ok,"coverage misses (toy has no v_i pool)",fail_cov,"caps",sorted(set(caps))[:10])
```

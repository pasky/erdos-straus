# REVIEW_SMALL_OPUSB — independent hostile cross-lab review of z128 SMALL

Reviewed object: `notes/z128/SMALL.md` at `78d9b4014` (the only file in `git diff 752b47eba..78d9b4014`; the lane added no scripts or data).
Reviewer: Claude Opus (cross-lab relative to the Astra author), side-agent z128-rsmallb. I read the whole note, §§1–7, line by line, and spent most effort on §§3–5.2 and §6.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in the construction (§§2–6). Every algebraic step and every analytic threshold I checked closes, and the margins are large. All the required fixes concern **comparison and scope wording** (§7, §0 STATUS delta, label inputs). One of them, F1, is substantive: the unconditional result does **not** pointwise dominate z85 B or z120 P, and the note's "replaces" overstates it. Not a claim about ES; no CLAIMED proof, nothing to escalate.

Proposed triage: **RECORD**, a cap-only improvement of the §1B capped-relaxation row (worst case on the p-scale). It should be **merged into the existing row**, not added as a new one. Cross-review is owed until this and any further review are recorded in the note's `Review:` field.

---

## 1. What the note proves (as I reconstruct it)

Let `p≡1 (8)` be prime and q the least prime `≡3 (4)` with `(q/p)=−1`. Equivalently, relative to Dirichlet GRH, q is the least nonresidue ℓ. Put `U=⌈log q⌉` and `Z=log U·log₂U`. For large U the note builds the following:

* an offset `k=qS≡3 (8)`, where S is squarefree on primes `3 mod 4` below q (`S=A·t′`, `A⊂T`);
* `x=(p+k)/4` odd, with `D=∏v_i | x` and a switch `b=rs` with `b∥x`;
* `G=` the squarefree kernel of `x/b`, with signs (6);
* `W₊=G·∏v_i^{2ε_i}≡−1 (q)` and `w=W₊^h≡−1 (k)`, where `h=H(t′−1)/2` is odd and `log h≪Z`.

Then `y=px(1+w)/k` and `z=y/w` give a capped packet with `cap≤(3h−1)/2`, hence `log(1+e*(p))≪Z`. Bounded q is handled by §7. On the p-scale, `q+2≤√(p+8)` (CRTWIND L4) gives the unconditional bound `≪log₂p·log₃p`. Under GRH, `ℓ≪log²p` gives `≪log₃p·log₄p`.

This beats the `(log U)^C` with an unspecified absolute C of z85 A/B, z120 P and z127 LEAST. It does so at the price of support (the root support is unrestricted) and shift (`log k≪U^51`: unconditionally the shift can be as large as `exp((log p)^51)`; under GRH it is `p^{o(1)}`).

## 2. Line-by-line checks

### §6 packet algebra and signs (checked first, since everything feeds into it)
* **Identity.** `1/y+1/z=(1+w)/y=k/(px)`, so `1/x+k/(px)=4x/(px)=4/p`. ✔ y is an integer because `w≡−1 (k)`.
* **Denominator.** We have `gcd(w,1+w)=gcd(w,k)=gcd(w,p)=1`, so `den z=∏_{l|w} l^{max(0,h e_l−ord_l x)}`.
  * When `l|G` and l is not a `v_i`: `e_l=1` and `ord_l x` is odd, so the difference is even.
  * When `v_i|G`: `e∈{1,3}` and the valuation is odd, so the difference is even.
  * When `v_i∤G`: the valuation is even and at least 2 (because `D|x`), and `e∈{0,2}`, so the difference is even.
  * The b-primes are absent from W₊, since `b∥x`.

  Hence `den z=r²`, r is odd, `(r,p)=1`, and `rad r|y` because `ord_l y=ord_l x≥1`. Also `cap≤(3h−1)/2`. ✔ This matches the STATUS §1B definition of `e*`.
* **`w≡−1 mod k`.**
  * At q: `W₊≡−1` and h is odd.
  * At `t∈A`: `(t−1)/2` is odd and divides H, and `h/((t−1)/2)=(H/((t−1)/2))·(t′−1)/2` is a product of two odd numbers. Euler's criterion then gives −1.
  * At t′: the quotient is H, which is odd.

  ✔
* **Signs (6).** `(x/t)=(p/t)` because 4 is a square. `(p/q)=−1`, and `(p/t)=+1` for every prime `t≡3 (4)` below q, including the primes of b, t′ and T (all below q because `log X, log t′=O(Z)`). From `(b/q)=−(−1/q)` and `(b/t)=−1` on `T∪{t′}` we get `(G/q)=(−1/q)` and `(G/t)=−1`. ✔ It follows that `−G^{-1}` is a square mod q, so the squares coverage of §4 reaches −1. ✔
* **The t′ chain.**
  * We have `(t′/b)=(−1/b)(p/b)(q/b)(a/b)`, with `(−1/b)=1` since `b≡1 (4)` and `(p/b)=1`.
  * Next, `(q/b)=(b/q)`. When `q≡3 (4)` both factors flip, and when `q≡1 (4)` there is no flip. So `(q/b)=−(−1/q)`.
  * `(a/b)=∏(t/b)=∏(b/t)=(−1)^{|A|}`, and the parity is chosen so that this equals `(−1/q)`. Therefore `(t′/b)=−1`.
  * `qa≡q²≡1 (4)` forces `t′≡3 (4)`.
  * The class mod `b²` is a unit because `r,s<q<p`.
  * `p+k≡b (b²)` gives `b∥x`, and `k≡3 (8)` makes x odd.

  ✔ The 2-adic trick (a residue class mod `2^J∈(4X,8X]` whose least positive representative exceeds X) does force `t′>X`, and Linnik keeps `log t′=O(Z)<U−1`. ✔
* **(5).** Splitting characters mod `m₀D` into their `m₀` part and their D part, the principal-D terms give exactly `Pr(A≡a mod m₀)/φ(D)≥1/(2φ(m₀)φ(D))`. The parity class has mass exactly 1/2, so this bound is even loose by a factor of 2. The remainder is at most `exp(−U^8)`, against `log φ(m₀D)=O(U⁴)`. ✔ The inequality `|cos πθ|≤exp(−π²‖θ‖²/2)≤exp(−2‖θ‖²)` holds. ✔
* **`D|x`.** The class `d=−p/(qt′)` mod D is a unit, since `v_i≠p` was excluded and `v_i>q,t′`. ✔
* **Funded statement (1).** The exponents `{−1,1}` and `{0,2}` lie inside `[−v_i(x),v_i(x)]`, and the coverage is the coset `G·(squares)`. ✔ The note is honest that (1) is weaker than −1 mod k.

### §2 donors
* With `z=10000Z`, there are about `z/(2log z)≈5000 log U` primes in `(z/2,z]`, which exceeds `1000 log U`. The binomial count `C(M,a)≥(M/a)^a≈5^{200log U}≈U^{320}`, which exceeds `U^200`. Pigeonholing over the `a` dyads gives `U^200/a`. ✔
* The Landau–Page device is sound. The exceptional conductor is fixed by the conductor bound `4D₀` **before** d is chosen. If any odd prime factor of that conductor lies in `(z/2,z]`, omitting it is enough, and conductors 4 and 8 cannot divide 4d unless they are bounded. ✔ The use agrees with BANK §3 (2): `X₀=D₀^B` and `m=4d≤4D₀`, with B large in the same sense as BANK's `C/C₀`.
* `b₀=(t−1)/(2d)` is odd and at most `X₀/D`, distinct d give distinct t, and dividing `#pairs` by `#b₀` gives `≫U^200/(log D₀ log X₀)≫U^55`. H is odd and `log H≤log X₀+θ(z)=O(Z)`. ✔

### §3 switch
* **Second moment.** The diagonal contributes `≤N B₁²`. For `t≠t′`, `(·/tt′)` is nonprincipal mod `tt′≤X²`, so each such pair contributes `≤X⁴`. Restricting to primes `3 mod 4` only drops nonnegative terms. The exceptional count is `4B₁²/N+4X⁴=o((B₁/log B₁)²)`, since `N=U^55≫log²B₁=O(Z²)`. ✔
* **`q≡3 (4)`.** "Two from the more common sign" needs no distributional input, and the diagonal `r=s` is negligible. ✔
* **`q≡1 (4)`.** Here one prime of each sign mod q is needed at scale `B₁≪q`, i.e. GRH. `√B₁` exceeds any power of `U` because `log D₀≍log U·log₂U`. ✔ Correctly flagged as the GRH entry point.
* Having `(b/t)=−1` for at least `N/4≥U^50` donors leaves room for the blocks. ✔

### §4 correction pool and squares coverage
* **(2).** The sifting range `U^11` is tiny compared with the level `V^{.2}`, so the fundamental lemma is enough. The density `≍1/log U` gives `|P|≍V/(U³log U)`. ✔
* **(3).**
  * The pointwise Bonferroni bound `|[m=0]−Σ_{s<j}(−1)^sC(m,s)|=C(m−1,j−1)≤C(m,j)` holds. ✔
  * The truncated `d` satisfy `d≤(U^11)^j=exp(O(log²U))`, and the moduli `4dq` satisfy `≤exp(U+O(log²U))≤exp(c√log V)=exp(cU^{1.5})`.
  * At `q≡3 (4)` the q part `v↦χ(v²)` has odd order greater than 1, so the full character is nonreal and the classical zero-free region applies with no Siegel issue. ✔
  * The tail is `(log₂U+O(1))^j/j!=U^{−(1+o(1))log₂U}=o(1/(U³log U))`. ✔
  * One phrasing point: BV is not needed for `d≤exp(O(log²U))`, since Brun–Titchmarsh already gives the upper bound. Harmless.
* **Coverage.** `E|(1+χ(v²))/2|²=1/2+Re Eχ(v²)/2≤.51`, and `q·.51^{10U}≤e^{U−6.7U}=o(1)`. ✔ Repetitions occur with probability `≪n²/|P|`. ✔

### §5 fresh-coordinate estimate (the main new step)
* **§5.1 collision bound.**
  * `|F|≥C(U^8,U^5)/(m₀D_{i−1})`, which is at least `exp(3U^5log U−O(U⁴))` and so exceeds `V²`.
  * `Σ_{v∈P}C_v≤|P|/|F|+max_{f≠f′}ω_{>V}(f−f′)`.
  * Since `log|f−f′|≤U^5·O(Z)`, `ω_{>V}≤O(U²Z)`, which is at most `U³`. ✔
  * Markov over `v∈P` (with uniform `v_i` from P drawn **after** F is fixed) gives `Pr(C_v>U^9/V)≪U³·V/(U^9|P|)=O(U^{−3}log U)`. ✔
  * Markov over blocks and a union over `n=20U` steps gives `O(U^{−2}log U)`. ✔ A coincident draw `v_i=v_j` makes the block bad, and it is already inside this count.
* **High-order case.** Take the last i at which some component has order greater than 2. Squaring kills the later components, which are quadratic or trivial. Because `v_i−1=2·(U^11-rough odd)`, `ξ_{v_i}²` has order `m>U^11`. The `m₀` part and the earlier parts are constant on the single class F mod `m₀D_{i−1}`.
  * If every `‖ξ(t)‖≤U^{−17}` on the block, then `‖ξ²(f)‖≤2U^5U^{−17}`.
  * The number of units mod `v_i` in a χ-arc of length `4U^{−12}` is then at most `(v_i−1)(4U^{−12}+1/m)<2V(4U^{−12}+U^{−11})`, which is less than `V/U^9`.
  * That contradicts Cauchy–Schwarz (`#images≥1/C_v>V/U^9`). ✔
  * Half of the `U^42` blocks contribute more than `U^{−34}` each, for a total of at least `U^8/2`. ✔
* **§5.2 quadratic case.** For each old choice (`φ(m₀)·2^{i−1}` of them), the 100U test primes either admit no sign vector or prescribe one sign vector `(t/v_i)=−(v_i/t)`. The latter cuts out `2^{−100U}` of the classes mod `Q=∏t`, where `Q=exp(O(UZ))` is far smaller than `V2^{−100U}`. The total failure probability is `≪20U·U^42·e^{O(Z)}2^{20U}·U^4 2^{−100U}=o(1)`. ✔ Every block contributes, giving a total of at least `U^8`. ✔
* **Ordering and independence.** b and T are fixed before the v's (§1's "Legendre cut before choosing v"). F is defined after conditioning on `v_1…v_{i−1}`. No independence between blocks is used. ✔ I could not construct a character that escapes both cases: a nonprincipal D part forces some nontrivial component, and that component has either order greater than 2 or order 2.

### §7 bounded q and scales
* **Bounded q.** The packet `k=q`, `G=` the kernel of the odd part, `w=G^{(q−1)/2}` checks out. When x is even, `q≡7 (8)` makes `(2/q)=1`. ✔
* **Bounded ℓ under GRH.** z81 Cor. P is a bounded packet for bounded `s=ℓ`. ✔
* **p-scale translations.** These are as above. "Offset `p^{o(1)}`" under GRH is correct: `log k≪(log₂p)^{51}`.

## 3. Required fixes, by location

**F1 (§7 ¶2 and §0 STATUS delta; substantive scope).** The sentence "replaces the unspecified large power C … in z85 B and z120 SYNTHETIC P by … `log U·log₂U` at the indicated scales" is only true under GRH, or when the least nonresidue is `≡3 (4)`.
* Unconditionally, z85 B (hard primes) works at `U=log ℓ` for the least nonresidue ℓ **in any class mod 4**, and z120 P works at `U=log Q` for **any** large prime nonresidue Q.
* SMALL needs q, the least **`3 mod 4`** prime nonresidue, which can be much larger than ℓ. At hard primes with `ℓ≡1 (4)` (for example ℓ=13 or 17 while q is large), the old `(log log ℓ)^C` is smaller than `log log q·log₃q`.

Required: state that the unconditional gain is on the **worst-case p-scale** (`(log₂p)^C → log₂p·log₃p` at primes `p≡1 (8)`, hence at all primes, because `e*=0` for `p≢1 (8)`). Then the GRH version is the one that replaces z85 B at its scale (shift degraded from polynomial in ℓ to `exp(O(log^{51}ℓ))`). State also that z85 B and z120 P remain better at primes where `log log ℓ` (resp. Q) is much smaller than `log log q`.

**F2 (§0 STATUS delta, form per AGENTS §3).** "§1B add" must be "§1B **amend**". Merge the result into the existing capped-relaxation block (`STATUS.md` lines 91–93: z85 A, z120, z127) as a cap-only clause. Do not open a new row for the same quantity. Also note the following for the orchestrator:
* the §1B summary sentence at `STATUS.md:28` ("`log(1+e*) ≪ (log log Q)^C`") needs the new p-scale bound;
* the §2 open-problem line at `STATUS.md:206` ("polylog pointwise log-cap for some absolute exponent") also needs updating;
* the result is **primes only**. z85 A for composite n, with root 1 or a prime power, is untouched.

**F3 (§0 Label).** The label lists only external inputs, but the proof also uses internal notes, which should be named: z127 BANK §3 (2) (whose PROVED status rests on its own Opus reviews), z115 CRTWIND Lemma 4 (`q+2≤√(p+8)`, which is stronger than the "q<p" stated in §1), and z81 CAP_ZERO Cor. P (effective Linnik). Write "PROVED rel. … and internal BANK §3, CRTWIND L4, CAP_ZERO Cor. P".

**F4 (§0 Result / STATUS delta, form).** Write `log(1+e*(p)) ≪ 1+log U·log₂U` (or "for large U"), since §7 supplies the bounded-U case. Spell out the p-scale forms `log₂p·log₃p` and (GRH) `log₃p·log₄p` instead of "hence also `U=log p`/`U=log₂p`". Record the explicit `cap≤(3h−1)/2`.

**F5 (§7 ¶2, heuristic remark).** The "τ(h) slots" explanation of naturalness is garbled as written. The binary slots that cover mod q are the `v_i`, and these are **not** synchronized with h. Within this construction the right chain is:
1. covering mod q needs `n≫log q` correction primes;
2. forcing `D=∏v_i|x` needs subset products of T to hit classes mod `D≥2^n`, so `|T|≥log₂D≥n`;
3. T is synchronized, so `|T|≤τ(h)`.

Rephrase along these lines and label it Assessment, or delete it. "Full-support synchronized subset methods" is undefined.

**F6 (notation, §§2–5).** D is overloaded: §2 uses `D₀=z^a` and a dyad `(D,2D]`, while §5 uses `D_i` and `D=D_n`, and "`D₀′=1`" is a third symbol. B (the constant) and `B₁` are also overloaded. Rename the §2 symbols (for example `M₀` and a dyad `(M,2M]`). Also, in §4, Brun–Titchmarsh suffices where "untwisted BV" is cited for `d≤exp(O(log²U))` (optional).

None of F1–F6 changes the theorem as proved.

## 4. Replays (scratch: one `mktemp -d`, `ulimit -v 2000000`, `timeout ≤120 s`, about 5 s CPU, a single process)

The script is below, so the results can be replayed: `uv run --offline --no-project python final.py`.

* **(i) §7 bounded-q packets.** All 6,394 primes `p≡1 (8)` below `3·10⁵` with `q≤40`. Each packet checked: the exact Fraction identity, `den z=r²`, r odd, `(r,p)=1`, `rad r|y`, and `w≡−1 (q)`.
* **(ii) §6 sign mechanism in toy size.** At 645 configurations (prime p, least `3 mod 4` nonresidue `q≥30`, random S on primes `3 mod 4` below q with `k≡3 (8)`, and a switch `b=rs∥x` with `(b/q)=−(−1/q)` and `(b/t)=−1` on S), (6) held every time (0 failures). In 60 of these, `W₊=G·∏v²` was found with `W₊≡−1 (q)`, `h=lcm((t−1)/2)` was odd with odd quotients, and `w=W₊^h≡−1 (k)` was asserted. 10 of the 60 were small enough for the full packet check (identity, square odd denominator, `rad r|y`); their max cap was 7.
* **(iii) t′ chain (§6).** 142 random instances (p near 10⁶, b and A as in §§3,6, the parity rule, t′ the least prime in the CRT class mod `8b²`). All gave `t′≡3 (4)`, `(t′/b)=(b/t′)=−1`, `b∥p+k` and `k≡3 (8)`.

**Not checked.**
* The analytic inputs themselves: Gallagher (G) with Landau–Page as in H4/BANK, BV, the zero-free region, Linnik, the linear sieve. I also did not re-audit BANK §3.
* The asymptotic estimates of §§3–5 at true scale. This is impossible numerically; I checked them only by hand.
* Effectivity and the onset.
* Priority against the literature.
* The Lean GRH provenance (taken as in the STATUS convention).

<details><summary>final.py</summary>

```python
import random, math, itertools
from fractions import Fraction
random.seed(128)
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
def jac(a,n):
    a%=n;r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in(3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1;n//=d
        d+=1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f
def packet_check(p,k,x,w):
    assert (p*x*(1+w))%k==0
    y=p*x*(1+w)//k; z=Fraction(y,w)
    assert Fraction(1,x)+Fraction(1,y)+z**-1==Fraction(4,p)
    den=z.denominator
    r=math.isqrt(den); assert r*r==den and r%2==1 and math.gcd(r,p)==1
    assert y % math.prod(factor(r).keys() if r>1 else [1])==0
    return max(factor(r).values()) if r>1 else 0
n7=0
for p in range(17,300000,8):
    if not isprime(p): continue
    q=next(t for t in range(3,p,4) if isprime(t) and jac(p,t)==-1)
    if q>40: continue
    x=(p+q)//4; xo=x
    while xo%2==0: xo//=2
    G=math.prod(l for l,e in factor(xo).items() if e%2)
    assert jac(G,q)==-1
    w=pow(G,(q-1)//2); assert w%q==q-1
    packet_check(p,q,x,w); n7+=1
print("sec7 packets",n7)
ok=0;tries=0;sigfail=0;PK=[]
for p in range(17,4000000,8):
    if ok>=60: break
    if not isprime(p): continue
    q=next(t for t in range(3,p,4) if isprime(t) and jac(p,t)==-1)
    if q<30: continue
    small=[t for t in range(3,q,4) if isprime(t)]
    assert all(jac(p,t)==1 for t in small)
    for _ in range(40):
        Ssub=random.sample(small,random.randint(1,min(3,len(small))))
        S=math.prod(Ssub);k=q*S
        if k%8!=3: continue
        x=(p+k)//4; assert x%2==1
        fx=factor(x)
        ex1=[l for l,e in fx.items() if e==1 and l%4==3 and l not in Ssub]
        for r_,s_ in itertools.combinations(ex1,2):
            b=r_*s_
            if jac(b,q)!=-jac(-1,q): continue
            if any(jac(b,t)!=-1 for t in Ssub): continue
            tries+=1
            xb=x//b
            G=math.prod(l for l,e in factor(xb).items() if e%2)
            if not (jac(G,q)==jac(-1,q) and all(jac(G,t)==-1 for t in Ssub)): sigfail+=1;continue
            vs=[l for l in factor(xb) if l!=q]
            found=None
            for m in range(0,len(vs)+1):
                for sub in itertools.combinations(vs,m):
                    W=G*math.prod(v*v for v in sub)
                    if W%q==q-1: found=W;break
                if found: break
            if not found: continue
            h=1
            for t in Ssub: h=h*((t-1)//2)//math.gcd(h,(t-1)//2)
            assert h%2==1 and all((h//((t-1)//2))%2==1 for t in Ssub)
            w=pow(found,h)
            if w.bit_length()>3000: continue
            assert w%k==k-1
            cap=packet_check(p,k,x,w) if w<10**60 else None
            PK.append(cap)
            ok+=1;break
        if ok>=60: break
print("sec6 toy packets",ok,"switch tries",tries,"sign failures",sigfail,
      "full packet checks",sum(c is not None for c in PK),"max cap",max(c for c in PK if c is not None))
QS=[t for t in range(3,2000,4) if isprime(t)]
PR=[p for p in range(10**6+1,10**6+400000,8) if isprime(p)]
cnt=0
for trial in range(20000):
    p=random.choice(PR)
    q=next((t for t in QS if jac(p,t)==-1),None)
    if q is None or q<12: continue
    small=[t for t in range(3,q,4) if isprime(t)]
    r_,s_=random.sample(small,2); b=r_*s_
    if jac(b,q)!=-jac(-1,q): continue
    T=[t for t in small if t not in(r_,s_) and jac(b,t)==-1]
    if len(T)<2: continue
    A=random.sample(T,random.randint(1,len(T)))
    if (-1)**len(A)!=-jac(b,q): continue
    a=math.prod(A)
    c8=(3*pow(q*a,-1,8))%8; cb=((b-p)*pow(q*a,-1,b*b))%(b*b)
    M=8*b*b; tp=next(n for n in range(1,M) if n%8==c8 and n%(b*b)==cb)
    while not isprime(tp): tp+=M
    assert tp%4==3 and jac(tp,b)==-1 and jac(b,tp)==-1
    k=q*a*tp; assert (p+k)%b==0 and (p+k)%(b*b)!=0 and k%8==3
    cnt+=1
print("t' chain checks",cnt)
```
Output: `sec7 packets 6394` / `sec6 toy packets 60 switch tries 645 sign failures 0 full packet checks 10 max cap 7` / `t' chain checks 142`.
</details>

## 5. Falsifier and label screen
* The note's F1–F4 screens are accurate. The negative q is essential: the target sign product is `(−1/k)=−1`. `k≡3 (8)` avoids numerator 8, and no integral claim is made.
* The label "PROVED rel. …" is appropriate once F3 is applied. The GRH alternative is correctly tagged as Lean-checked and unrefereed.
* Scope: a prescribed p, primes only, no ES, no bounded cap, no effective onset, and the unconditional shift is unbounded relative to p. All of this is stated correctly.

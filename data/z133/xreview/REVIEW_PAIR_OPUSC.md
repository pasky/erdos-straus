# REVIEW_PAIR_OPUSC — independent hostile cross-lab review of z133 PAIR §6 at `8ae0458d7`

Reviewer: Claude Opus (Pi side agent z133-rpairc), reviewing Astra-authored work. Target: `notes/z133/PAIR.md` at
`8ae0458d7`, i.e. the diff `a54e7cd00..8ae0458d7`. That commit touches only the note: no scripts or data were added.
The diff adds the §0 lines "Result §6", "Scope … §6", "Triage §6" and the new **§6** (a partial-transfer obstruction at
the alternate level `k′=dc²`, plus the parity supply). Compatibility with the earlier pin is checked: §§4–5 at
`a54e7cd00`, reviewed in `REVIEW_PAIR_OPUSB.md` (commit `d4caf61f6`).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES. No major flaw. The theorem in §6 is correct as stated. Its
proof is elementary and checks line by line, and a toy brute-force replay of the reduction chain found no
discrepancy. The parity supply is a faithful adaptation of DUAL §3 (5). The fixes concern how strong the barrier is
described as being, notation, §0 bookkeeping and triage placement. Triage BARRIER-SCOPED is acceptable but borderline
(see §5). STATUS delta **none** agreed.

## 1. Coverage

* **Line by line:** all of §6 (setting (7); the theorem with (8); "Why this tests payment" (9); the pointwise count
  (10) with all three divisor-list forms, the nonvanishing claims and the size bookkeeping; the parity supply,
  including the χ₄ rank extension and its counting display); the three §0 lines added by the diff.
* **Interfaces checked against the sources at `8ae0458d7`:** HUB §1 (any `B≥1`, including even B; any class
  `v mod B`; `BZ≤L^.472`; `p∈{1,121,169,289,361,529} mod 840`, hence `p≡1 mod 8`); HUB §5 (the Boolean test,
  M′, τ, the rank display); DUAL §3 (4)–(5) and its f-sum (the template for the χ₄ extension); SCARCITY §1 (the
  divisor criterion, both orientations); PAIR §5 as pinned at `a54e7cd00` and as reviewed in OPUSB.
* **Not checked:** the upstream proofs (HUB, CORREL/Hughes, COSINE, COVER, HARMONIC, TAIL §7, DUAL §3 itself, CHARGE
  §3, the GRH inputs), only their statements at the interfaces; §§1–5 beyond what §6 uses (§§4–5 are covered by
  OPUSB, §§1–3 by `91cd84745`); priority; anything at asymptotic scale. The result is ineffective, and the supply is
  numerically vacuous at any testable p.
* **Replay** (scratch `mktemp -d`, uv, `ulimit -v 1000000`, one process, under 45 s). The script is in the
  appendix. 60 toy cases: random `p≡1,121,169,289,361,529 mod 840` in `(10⁶,10⁶+4·10⁴)`, `e∈{1,3,5,7,15,21}`,
  `d≡3 mod 4` below 200, `n=4ed−1`, a random odd c with `n|p+dc²`. The asymptotic sizes are **not** respected; only
  the identities and implications are tested.
  * `4|V`, `4x′=p+k′`, `k′≡3 mod 4`, `(x′,k′)=1`: all 60 cases.
  * `W≡p/(4nF) mod k′` for divisors F of `V/4`: 292/292.
  * All Type I and Type II lifts at `k′` with `u<4000`, over every `G|x′`: 208 lifts, and (9) holds for every one
    (0 failures). This confirms the j-orientation (Type I has `j=1`, Type II `j=0`).
  * For each lift, each `F|V/4` and each `b∈{−1,0,1}`, I tested whether `D′/V′` lies in class (8) by a per-prime
    split into n-part and F-part. There were 1,115 class memberships.
    * 391 have `f=0`. In every one, the positive sum (`y²Ua₁+Ta₂` or `4nFy²Ua₁+Ta₂`) is divisible by k′ and
      `≥k′`. This is consistent with the theorem's "impossible below k′".
    * 724 have `f≠0`. All three tested integers (the U,T form, the U,Q form and the T,Q form) are divisible by d in
      every one, and none is zero.

## 2. The theorem: correct

Setting. From §5, `nV=p+dc²`, `n=4ed−1`, `X<b<2X`, `s≤L^σ`, `e≤exp(100wL^τ)=X^{o(1)}`, and `c∈(Y,2Y)`. Hence
`n,d=X^{1+o(1)}`, `k′=dc²=X^{3+o(1)}` and `V=X^{19+o(1)}`.
* (7) is a valid level. `p≡1 mod 8`, c odd and `d≡3 mod 4` give `p+dc²≡0 mod 4`; n is odd, so `4|V`. Also
  `k′≡3 mod 4`, `0<k′<p` and `(x′,k′)=(p,k′)=1`. `(x′,c)=(p,c)=1`. ✓
* (9). Write `x′=GD′V′`, `u=D′y`. Multiplying `k′|T₀+4GD′²y²` by the unit V′ and using `4x′≡p` gives
  `V′+pD′y²` for `T₀=1` and `p(V′+D′y²)` for `T₀=p`. ✓ (also replayed). The converse `G=x′/(D′V′)`, `u=D′` gives
  `y=1`. ✓
* Class (8) is closed under the expected operations. Every divisor of `x′=nFW` factors as an n-part times an F-part
  times a W-part, and reduced ratios of coprime divisors satisfy `UT|n` and `a₁a₂|F`. So (8) is exactly "any ratio
  of n-divisors times any ratio of F-divisors, times `W^{±1}` or `W⁰`". This remains true when `(n,V)>1`, which
  happens under §5's `R|n`, `A|V`. ✓
* (10): `W≡p/(4nF)`, and every factor is a unit mod k′. ✓
* **`f=0`** (`(j,b)=(0,0)` or `(1,−1)`). The sums are `y²Ua₁+Ta₂≤2y²nF` and `4nFy²Ua₁+Ta₂≤8y²n²F²`. Both are
  positive and `≤8H₁²n²=X^{8/3−2ε+o(1)}<k′=X^{3+o(1)}`. ✓ This case needs no deletion and works for every ε<1/2.
* **`f≠0`.** Modulo d, `n≡−1`, so `(4nF)^{−b}≡(−1)^b(4F)^{−b}`. Multiplying `LHS+1` by `P₋s₂T` gives exactly
  `(−1)^bP₊s₁U+P₋s₂T`. ✓ The U,Q and T,Q variants follow by multiplying by `UQ` and `TQ` and using `n≡−1`. ✓
  Nonvanishing: the term carrying `p^{|f|}` is `≥p`, and the other is `≤4H₁²n²<p=X²⁰` in every form. I checked all
  six sign and form combinations by hand. ✓ The integers are `≤X^{O(1)}`, so τ is `X^{o(1)}`. ✓
* Counting. The two smallest of `U,T,Q` have product `≤n^{2/3}`, and there are `≪n^{2/3}log n` ordered pairs. The
  number of tuples `(F,y,a₁,a₂)` is `∑_{F≤H₁}(H₁/F)τ₃(F)=H₁X^{o(1)}`. There are 6 choices of `(j,b)`. This gives
  `≤X^{1−ε+o(1)}` bad d, and each d carries `X^{o(1)}` triples `(b₀,s,e)` (choose e and s; then
  `b₀=ed/s`). The deletion is power-small against `≫XL^{.083}`. ✓ The bad set depends only on d, so the
  obstruction is pointwise per member and immune to adaptive choice of F. The note claims this correctly.

## 3. Parity supply: correct at the level of the cited template

* `b≡1 mod 2R` is allowed by HUB §1, which takes any integer `B≥1`. `2RL^.47≤L^.472` eventually. The loss is a
  constant factor and fits the `.084→.083` slack. Restricting to odd s with `4s≡1 mod R` halves `J_s`. The choice
  `c=1+2z` is valid because nA is odd (`rad A|R`, R odd). Each switch is multiplied by `2⁻¹ mod r`, which is a
  bijection on the uniform digits. The spacing bound becomes `8XL^{−.002}<Y/2`. ✓
* `d≡3 mod 4 ⇔ χ₄(e)=−χ₄(bs)`, because b, s and e are odd. This is a single prescribed bit. If the original
  system has the hyperplane as its image but the extended one does not, then the χ₄ row lies in the row span. Hence
  `χ₄(r)(r/f)=1` on the b-columns for some `f|n`. Passing to the complement is valid by `(r/n)=1` (from
  `n≡−1 mod r`, `n≡3 mod 4` and reciprocity). Here f may be 1, a square or non-squarefree, and `χ₄·(·/f)` is
  nonprincipal for odd f. ✓
* The display parallels DUAL (5) with no F-list and no negative-sign allowance. The masses are `τw/2` (b),
  `τw` (n) and `2τw` (no-hit). The f-sum outside M′ is `L^{1−τ+o(1)}` (DUAL has `L^η`, with `S=1−η`), allowing
  squares. Convolution gives `2^{m₀}`. Relative to the profile density this is exactly `L^{1−τ}2^{m₀−k_b}`, i.e.
  HUB/§5's rank display. So the summed cost is `O(L^{−.135})` (OPUSB replayed the exponent `−.1358`). ✓ The
  extra bit halves the `2^{.004w}` solutions, which remains `≫L^{o(1)}`. ✓

## 4. Substance: what the barrier is worth (challenge)

1. **It is a generic menu-size count, not a pairing phenomenon.** The proof uses only `n≡−1 mod d`, the sizes, and
   the divisor bound, which is SCARCITY §1's root cause. Neither the collision, nor the shared digit A, nor any
   other member enters. A menu of `H₁X^{o(1)}` residues in a ring of size `≈X` misses −1 except for `X^{1−ε+o(1)}`
   values of d. The threshold `X^{1/3}` is an artefact of the "two smallest of U,T,Q" enumeration. The naive
   heuristic for unstructured lifts at `k′≈X³` would put the minimal debt far higher. So the theorem confirms the
   expected behaviour on a restricted ratio class, with a weak exponent.
2. **"cannot … pay" is unquantified (§6 theorem, "In particular").** The theorem only excludes `Fy≤X^{1/3−ε}`.
   With `F=A≤L^{.008}` it excludes debts `y≤X^{1/3−ε}/A`. The previous debt is `c≍XL^{−.001}`, so debts in
   `(X^{1/3−ε}/A, c)` are **not** excluded, even in class (8). The barrier therefore says nothing about whether the
   level gives a strict decrease. It does settle completion (`y=1`) for `F≤X^{1/3−ε}`. The note must say so.
3. **§6's title and closing paragraph are appropriately hedged** ("can be insufficient"; "No exclusion of an
   adaptive larger piece"). §0's "does not exclude arbitrary V-factors or other levels" is right. One more
   exclusion should be stated: an F above `X^{1/3}` is not addressed, while `V/4=X^{19+o(1)}`. The excluded window
   is therefore a tiny corner of the possible openings.
4. **Conditionality.** The obstruction ("for all but `X^{1−ε+o(1)}` values of d") is elementary, and §0 labels it
   correctly. Its realisation on a population is PROVED rel. §5's inputs (Dirichlet GRH; Hughes internals via
   CORREL, unrefereed) plus DUAL §3. Also correctly labelled.
5. **Compatibility with the earlier pin.** §6 is a subconstruction of §5 at `a54e7cd00`. All §5 counts survive with
   constant factors, and A odd makes `A|V/4` follow from `A|V`. The closing sentence of §6 ("prescribed powers of
   a small prime") agrees with OPUSB's corrected F1 scope. However, OPUSB's fixes F1–F5 postdate `8ae0458d7` and are
   **not** applied: the §0 Result still says "any remaining digit of V", the Review line still says "none", and
   the screen table has no §5 or §6 rows.

## 5. Required fixes (by location)

* **C1 (§6 theorem, "In particular …" sentence; §0 Result §6).** Replace "cannot be used … to pay" with the
  quantified statement: with `F=A`, no lift in class (8) has debt `y≤X^{1/3−ε}/A`. In particular there is no
  completion (`y=1`). Add explicitly that debts in `[X^{1/3−ε}/F, c)` (strict decreases relative to the current
  debt `c≈X`) are **not** excluded, and that openings `F>X^{1/3−ε}` are not addressed.
* **C2 (§6, after the pointwise count).** Add one sentence on the nature of the result: the obstruction uses only
  `n≡−1 mod d`, sizes and the divisor bound (the SCARCITY §1 root cause). It does not use the pairing or the
  prescribed digits, and the exponent `1/3` comes from the proof (enumerating the two smallest of `U,T,Q`), not
  from a heuristic threshold.
* **C3 (notation, §6).** Rename the letters that collide within the note: the exponent `b∈{−1,0,1}` (§5's debt
  is b, already patched as `b₀`); `T`, which is also §1's bank; `f=j+b` versus the parity paragraph's divisor f;
  `s₁,s₂` versus the multiplier s; `F` versus COVER's list product F in §5. Suggested replacements: β, `T_n`,
  `ι`, `σ₁,σ₂`. Readers will otherwise misparse "`b₀s=ed`".
* **C4 (§0).** Record the reviews: OPUSB (§§4–5 at `a54e7cd00`) and this one (§6 at `8ae0458d7`). Apply OPUSB
  F1–F5 if that has not been done yet. Add a §6 note to the screen table: the obstruction is elementary at every
  p; the population (and hence the theorem's realisation) needs the §5 launch, which is absent at odd squares.
* **C5 (§0 Triage).** BARRIER-SCOPED is acceptable. If it is exported, it should be **one clause merged into the
  existing SCARCITY / divisor-bound menu line** of FRONTIER §6 (same root cause), not a new line. NULL would also
  be defensible, given C2. STATUS delta: none.
* **Optional.** In the "Counting" step, state "divisor-sum bound" rather than "hyperbola bound". Note that the
  `f=0` case needs no deletion. State once that the bad-d set is independent of c, so the obstruction holds for
  every c.

## 6. Triage and labels

Labels are appropriate: the obstruction is PROVED elementary; the simultaneous supply is PROVED rel. §5's inputs
and DUAL §3. Triage BARRIER-SCOPED (or NULL; see C5). STATUS delta **none**. There is no claim about ES, no claim of
payment, and nothing that changes FRONTIER §3/§4.

## Appendix: replay script (toy, identities only)

```python
import random, math
from fractions import Fraction as Fr
random.seed(133)
def isprime(n):
    if n<2: return False
    for q in range(2,int(n**.5)+1):
        if n%q==0: return False
    return True
def fac(n):
    f={};q=2
    while q*q<=n:
        while n%q==0: f[q]=f.get(q,0)+1; n//=q
        q+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def divisors(n):
    ds=[1]
    for q,e in fac(n).items(): ds=[d*q**i for d in ds for i in range(e+1)]
    return sorted(ds)
def v(fr,q):
    a,b=fr.numerator,fr.denominator; c=0
    while a%q==0: a//=q;c+=1
    while b%q==0: b//=q;c-=1
    return c
st=dict(cases=0,lifts=0,eq9fail=0,classhits=0,f0=0,f0viol=0,Nchk=0,Nfail=0,Nzero=0,wfail=0,wtot=0)
ps=[q for q in range(10**6,10**6+40000) if q%840 in (1,121,169,289,361,529) and isprime(q)]
while st['cases']<60:
    p=random.choice(ps); e=random.choice([1,3,5,7,15,21]); d=random.randrange(3,200,4); n=4*e*d-1
    cs=[c for c in range(1,n,2) if (p+d*c*c)%n==0]
    if not cs: continue
    c=random.choice(cs); V=(p+d*c*c)//n; assert V%4==0
    kp=d*c*c; xp=n*V//4; assert 4*xp==p+kp and kp%4==3 and math.gcd(xp,kp)==1
    st['cases']+=1; W4=V//4; Fs=divisors(W4)
    for F in Fs[:6]:
        st['wtot']+=1; st['wfail']+=(4*n*F*(W4//F)-p)%kp!=0
    for G in divisors(xp):
        for T0,j in ((1,1),(p,0)):
            for u in range(1,4000):
                if (T0+4*G*u*u)%kp: continue
                st['lifts']+=1
                Dp=math.gcd(u,xp//G); y=u//Dp; Vp=xp//(G*Dp)
                if (pow(p,j,kp)*y*y*Dp*pow(Vp,-1,kp)+1)%kp: st['eq9fail']+=1
                r=Fr(Dp,Vp)
                for F in Fs:
                    W=W4//F
                    for b in (-1,0,1):
                        rr=r/Fr(W)**b; ok=True; U=T=a1=a2=1
                        for q in set(fac(rr.numerator))|set(fac(rr.denominator)):
                            vv=v(rr,q); vn=v(Fr(n),q); vF=v(Fr(F),q)
                            if abs(vv)>vn+vF: ok=False;break
                            t=min(abs(vv),vn); s_=abs(vv)-t
                            if vv>0: U*=q**t; a1*=q**s_
                            else: T*=q**t; a2*=q**s_
                        if not ok: continue
                        st['classhits']+=1; f=j+b
                        if f==0:
                            st['f0']+=1
                            S_=y*y*U*a1+T*a2 if b==0 else 4*n*F*y*y*U*a1+T*a2
                            if S_%kp or S_<kp: st['f0viol']+=1
                            continue
                        Pp=p**max(f,0); Pm=p**max(-f,0)
                        s1=y*y*a1*(4*F)**max(-b,0); s2=a2*(4*F)**max(b,0)
                        Q=n//(U*T); assert U*T*Q==n; sg=(-1)**(b%2)
                        Ns=[sg*Pp*s1*U+Pm*s2*T, sg*Pp*s1*U*U*Q-Pm*s2, -sg*Pp*s1+Pm*s2*T*T*Q]
                        st['Nchk']+=1
                        if any(N%d for N in Ns): st['Nfail']+=1
                        if any(N==0 for N in Ns): st['Nzero']+=1
print(st)
# observed: cases 60, lifts 208, eq9fail 0, classhits 1115, f0 391, f0viol 0, Nchk 724, Nfail 0, Nzero 0, wfail 0/292
```

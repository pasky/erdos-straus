# Hostile review D (Opus) of z129 PIVOTS at 8d82cc109 — §5 supplement

Reviewer: Claude Opus (independent from the author's lab, Astra). Object: `git show 8d82cc109:notes/z129/PIVOTS.md`, delta
`017f5b5ee..8d82cc109` (only `notes/z129/PIVOTS.md` changed; no scripts or data in the delta). Focus as commissioned:
§5 (the no-refit / sparsity bound), its proof, its dependence on §§1–3 and the commit's re-parametrised §2, and its scope.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §5 or in the re-parametrised §2. The fixes are about the
label, the scope and the presentation. There is no CLAIMED proof of ES and no major flaw. Triage NULL (or at most one
BARRIER-SCOPED line in FRONTIER §6). STATUS delta: none, as the note proposes.

## 1. What the delta does

1. **§2 re-parametrised silently.** `J` draws at `Y=(log p)^20` become `m=⌊J/10⌋` draws at `Y=(log p)^200`. The conclusion
   "some distinct draw" becomes "conditional probability `1−o(1)`". The commit title mentions only §5, but this changes the
   proof of the main Theorem (1), so it needs a review too (§3 below).
2. **New §0 Result (§5)** and the new §5: (a) the short-root refit paragraph, previously "Next test", now made precise;
   (b) a lower bound of `p^(.0995−o(1))` distinct supplied B; (c) an upper bound of `p^(.0992+o(1))` on all B that pass the
   "price test"; (d) the conclusion that almost all supplied B fail it.

## 2. Line-by-line check of §5

**(a) Short-root refit.** I verified each step by hand.
* Take `U|N(v)` and `H=N(v)/U`. Then `N(v)≡1 mod 4Gv`, so `U≡H⁻¹` and `4Gv|p+UV ⟺ V≡−pH mod 4Gv`. ✓
* `gcd(UV,UH)=U·gcd(V,H)`, so the remainder is exactly `V/gcd(V,H)≤V`. Exact payment holds iff `V|H`. ✓
* §3 gives `U≡1 mod 4G`, so `H≡1 mod 4G`. With `V=RW` and `R≡−p⁻¹ mod 4G` this gives `W≡p² mod 4G`. ✓
* For `X=p₀+2Gx` with `p₀≡p (2G)`: `X²≡p₀²≡p² mod 4G`. Of the two lifts in `[1,4G]`, at most one is `≡0 mod R`, because
  `R>4G`. ✓
* `R|x,y` gives `W≡p₀²≢0 mod R`. The target `−pH/R mod v` is a unit, since `(v,2GRp)=1` (the condition `v<p` handles p).
  §3's count is insensitive to the unit target and the progression offsets, given `(v,2GR)=1`. ✓
* Signs: W is primitive, odd and prime to G, so `(−G/l)=1` at every prime l of W. Also `χ(R)=1` by §2. ✓
* Size: `V=v^(1.6+o(1))`, because `R,G=v^{o(1)}` and `v≥U^{.5−o(1)}=p^{.08−o(1)}`. Then `v≤U^.62` gives `V≤U^(.992+o(1))`. ✓
* Form: "Indeed `v≥U^(.5−o(1))`" does not justify the preceding sentence. It is a side remark (F6).

**(b) Lower bound `≥p^(.0995−o(1))` distinct supplied B.**
* The per-draw probability of a fixed prime ρ is `log ρ/((1/2+o(1))Y)=O(log Y/Y)`. The sign projector has main term about
  `Y/2` (by GRH, `(−P/·)` is nonprincipal). There are `m!` orderings, so the mass is `≤m!(O(log Y/Y))^m`. ✓
* Exponents. With `L=log log p`, `m log Y=200mL≤log p/10`. Also `log m!/log p=(L−log(2000L)−1+o(1))/(2000L)<.0005`, and
  `m log(C log Y)/log p=log(200CL)/(2000L)=o(1)`. Total `p^(−.0995+o(1))`. ✓
* Conditioning divides by `(1+o(1))/φ(a₀)` with `a₀≍E³⁵=p^{o(1)}`. ✓
* Multiplicity: each B arises from at most `τ(B²+P)=p^{o(1)}` values A. ✓
* Every supplied B is prime to `2GRp` and has size `p^(.1+o(1))`, so §3 applies. ✓

**(c) Upper bound `≤p^(.0992+o(1))`.** I re-derived the necessity claim. Write `p=4gvb′−UV`. If a prime `l|(U,b′)`, then
`l|pv`, hence `l|v`, hence `l|x′`, hence `l|p`, which is impossible. So b′ is a unit mod U. Then `pv/b′≡4gv²` and
`v/b′≡4gv²/p (mod U)`, which give `U|1+4gv²` and `U|p+4gv²` respectively. ✓ The counting chain is:
* pick `n=gv≤U^.62≤p^(.16·.62+o(1))=p^(.0992+o(1))`;
* split n as g·v in `τ(n)` ways;
* pick `U|C+4gv²` (a nonzero value of size `p^{O(1)}`);
* pick `B|U+Rp`, which is forced by `U≡−Rp mod 4GB` (§1 row 2: `RT≡1 mod 4GB`).

The bound is unconditional and elementary, uniform over all integers B, signs and both types. It covers `g=G` at a cost
of `G=p^{o(1)}`. ✓ Threshold: `.0995/.16=.621875`, so "loses force at .622" is correct. ✓

**(d) Conclusion.** Bad B form a fraction `≤p^(−.0003+o(1))` of the supplied B. The same holds by mass: at most
`p^{.0992+o(1)}` B, times `p^{o(1)}` A each, times mass `p^{−.0995+o(1)}` each. ✓

## 3. Re-parametrised §2 (needed by (b))

* Single-draw GRH mean: `√Y log²(pY)/Y=(log p)^{−100+2}`. ✓
* `(log p)^{−98m}=p^{−.049+o(1)}`, and `7m/8` draws give `p^{−.042875}`, so "`≤p^{−.042}`" is correct. ✓
* `Va₀≤p^{.0125+o(1)}`. ✓
* `(1/√2)^{m/8−o(m)}=exp(−.0433m+o(m))≤exp(−.04m)`. ✓ Only `o(m)` primes `≥Y` divide `j≤exp(.015m)`. ✓
* Markov plus a union bound give failure probability `≤exp(−.005m)=o(1)`. ✓ Erdős–Turán with `K=exp(.015m)` gives
  `O(exp(−.015m))=O(exp(−.0015J))`. The window is `exp(−.001J)/H≥exp(−.001018J)`, since `H=2GR≤8E¹⁷≤E¹⁸`. ✓
* `A=p^{.1+o(1)}` is unchanged. The repeat cost `m²log Y/Y` is `o(1)`. ✓
* The root-averaging cosine product, the independence of `(A/V)⁻¹ mod ρ` given V, and the nonprincipality of `χ·(−P/·)`
  (because `−P<0`) were all re-derived. ✓

## 4. Substantive critique and challenges (no error, but scope and meaning)

**C1. What §5 really says: an information count, sharp up to constants.** In §3, `U=B^{1.6+o(1)}`. The norm refit drops
iff `v^{1.6}<U`, i.e. iff `v<B^{1−ε}`. The upper count says that at most `Z^{1+o(1)}` integers B admit a priced root
`gv≤Z`, because `(g,v,C)` determines B up to `p^{o(1)}` choices.
* So §5 says: a decreasing short root must be shorter than B, and B's with such roots are `B^{−ε}`-sparse.
* A random-U heuristic gives the same answer. There are about `B^{.6}` admissible U per B, and each has a root `≤U^θ` with
  chance about `U^{θ−1}`. That gives `B^{1.6θ−1}`, which crosses 1 at `θ=.625`, the drop threshold.
* So the bound is essentially sharp, not an artifact. The `.622` versus `.625` gap is a parameter loss only. Taking
  `Y=(log p)^K` with large K pushes the supplied-B exponent to `.1−.1/K` and the threshold to `.625−ε`. This is optional.

**C2. The price window is tied to the 1.6 refit.** If the next step used a cheaper sign-guaranteeing refit (exponent
`λ<1.6` while U stays `B^{1.6}`), drops would be possible for prices up to `U^{1/λ}>U^{.625}`. There the count fails and,
by the heuristic in C1, typical B have such roots. A refit using sign-good V of size about v (a Linnik-type input for
sifted progressions, unproved) would allow prices up to `U^{1−ε}`. The note's "larger prices are not excluded" covers this
formally, but §0 should say plainly that the excluded range is exactly the one useful to the **1.6** refit (F2).

**C3. Not a barrier to joint choice; heuristically it is bypassable.**
* The good set S has up to `p^{.0992}` elements.
* A random B in the window has a valid `A|B²+P` with probability about `p^{−.0005−o(1)}`, since the supplied set is
  `p^{−.0005}`-dense.
* So one expects about `p^{.0987}` B that are both supplied-type and priced.

The obstruction therefore excludes only non-adaptive B, which the note concedes ("choose B jointly"). FRONTIER, if it
records this at all, must not describe it as a barrier to the PIVOTS continuation (F3).

**C4. Effectivity.** The margin is `p^{.0003}`, while the four divisor bounds cost `p^{≈1.07/log log p}` each. The
statement is non-vacuous only once `log log p` is in the tens of thousands. "Almost none" is purely asymptotic. §0
already says "no effectivity claim", so I ask for no fix beyond a word in F1.

**C5. The chain shape is assumed.** The test assumes the PIVOTS shape: the next level is `UV`, with the whole previous
remainder U paid at a factorization `x′=gvb′`. Restarts at levels not divisible by U, or partial payment of U, are outside
scope (F2).

## 5. Required fixes (by location)

* **F1 (§0 Result (§5), label).** "PROVED rel. (1) and divisor bounds" is wrong as stated. The lower bound uses §2's
  *measure* form (conditional probability `1−o(1)` plus the mass bound), not the existence statement (1), so it inherits
  Dirichlet GRH and the rest of §0. Suggested label: "PROVED rel. §0 inputs (via §2 in its probability form and §3) and
  divisor bounds; the upper count alone is unconditional and elementary". Add: "asymptotic, margin `p^{.0003}`, non-effective".
* **F2 (§0 Result (§5) scope, and the last §5 paragraph).** State that:
  * the excluded prices `gv≤U^.62` are the range useful to the §3-type refit with exponent 1.6, i.e. roots `v<B^{1−ε}`;
  * prices in `(U^{.622},U)` stay open, including all of the range useful to cheaper or sifted refits;
  * only the PIVOTS shape with U wholly paid at the next level is tested.
* **F3 (§5 last paragraph, and any export).** Add one sentence: "heuristically joint choices of B with a priced root are
  abundant (about `p^{.0987}`), so this is a cost of non-adaptive choice, not a barrier".
* **F4 (§5 "For every p").** Replace with "for every sufficiently large `p≡1 (8)` under §0 (and every launch through `a₀`)".
* **F5 (commit, §2, WAVES line).** Record that this commit re-parametrised §2 (`m=⌊J/10⌋`, `Y=(log p)^200`, probability
  `1−o(1)`). Theorem (1)'s proof changed under a §5-only title. The earlier Opus C review (at 017f5b5ee) covered §4 only.
* **F6 (form, §5 ¶1).** "Indeed `v≥U^(.5−o(1))` by `U|N(v)`" reads as a justification but is a remark; reword. "This gives
  all signs and a new remainder at most V": add "exactly `V/gcd(V,H)`".
* **F7 (pre-existing, §1).** "by §7 under the same GRH" points to a §7 that this note does not have, presumably
  [z128 SMALL] §7. Fix the pointer.

## 6. Coverage

**Checked by hand:**
* all of §5: the refit congruences, the sizes, the necessity of `U|C+4gv²` for both ratio types, the counting chain, and
  the Stirling and mass exponents;
* §2's re-parametrised constants and its probabilistic logic: orthogonality, conditioning, the cosine product,
  Markov / union bound / Erdős–Turán, and the window margin;
* §1's row congruence `U≡−Rp mod 4GB`.

**Replayed** (Python, `uv run --offline --no-project`, `ulimit -v 1000000`, timeout 90 s, scratch `mktemp -d`; script in
the appendix):
* (A) For 35 594 random instances `(p≡1 (8), k, U|k, x=gvb′)`, both payments are equivalent to `U|1+4gv²` and `U|p+4gv²`
  respectively, and b′ is always a unit mod U.
* (B) For 25 full toy chains (G∈{3,7}, small R, B, norm-form U, least root v with `(v,2GR)=1`, norm-form `W≡p² (4G)` with
  `R|x′,y′`), all of the following hold:
  * `4GB|p+TU` and `H≡1 (4G)`;
  * `4Gv|p+UV` and the remainder equals `V/gcd(V,H)`;
  * `(−G/l)=1` at every prime of U and of UV.
* (C) Exponent arithmetic: `.16·.62=.0992`, `.0995/.16=.621875`, `1.6·.62=.992`, `98/2000=.049`, `98·7/(8·2000)=.042875`,
  `ln2/16=.0433`.

**Not checked:**
* the GRH prime-character estimates themselves;
* §3's Weil–Estermann count (re-used, not re-proved);
* §4 (reviewed earlier in `REVIEW_PIVOTS_OPUSC.md`);
* §1's SMALL extension and the Lean input;
* large-p behaviour of any constant (non-effective).

The toy runs test the algebra only, not the asymptotics.

## Appendix: replay script (as run)

```python
import random, math
random.seed(1)
def isprime(n):
    if n<2: return False
    for q in range(2,int(n**.5)+1):
        if n%q==0: return False
    return True
def fac(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def leg(a,l): return pow(a%l,(l-1)//2,l)
def sq_ok(l,G): return l!=2 and ((-G)%l)!=0 and leg(-G,l)==1
inst=0; bad=0
# Part A: payment <=> divisibility identity at arbitrary levels
for trial in range(400):
    p=random.choice([q for q in range(10**4,3*10**4) if isprime(q) and q%8==1])
    k=random.randrange(3,p,4)
    if (p+k)%4: continue
    x=(p+k)//4
    for U in [d for d in range(2,k+1) if k%d==0][:6]:
        for v in [d for d in range(1,x+1) if x%d==0][:8]:
            for g in [d for d in range(1,x//v+1) if (x//v)%d==0][:6]:
                b=x//(g*v)
                if math.gcd(b,U)!=1: bad+=1; continue
                inv=pow(b,-1,U)
                A1=(p*v*inv+1)%U==0; B1=(1+4*g*v*v)%U==0
                A2=(v*inv+1)%U==0; B2=(p+4*g*v*v)%U==0
                inst+=1
                assert A1==B1 and A2==B2
print("partA instances",inst,"nonunit b' (should be 0)",bad)
# Part B: toy instance of §1/§3/§5 congruence chain
found=0
for G in [3,7,11,19,23]:
  for p in [q for q in range(10**5,4*10**5) if isprime(q) and q%8==1 and leg(q,G)==G-1][:40]:
    for R in [r for r in range(4*G+1,300) if isprime(r) and (r*p+1)%(4*G)==0][:3]:
      P=(R*p+1)//(4*G)
      for B in range(1+2*G,400,2*G):
        if (4*G*B*B+1)%R or math.gcd(B,2*G*R*p)!=1: continue
        T=(4*G*B*B+1)//R
        # §3 search small
        done=False
        for xx in range(R,12*R,R):
          for yy in range(R,12*R,R):
            X=1+2*G*xx; Uu=X*X+4*G*yy*yy
            if math.gcd(X,yy)!=1 or (Uu+R*p)%B: continue
            assert (p+T*Uu)%(4*G*B)==0
            assert all(sq_ok(l,G) for l in fac(Uu))
            # §5 root v
            if Uu>3*10**6: continue
            roots=[v for v in range(1,Uu) if (4*G*v*v+1)%Uu==0 and math.gcd(v,2*G*R)==1]
            if not roots: continue
            v=min(roots); H=(4*G*v*v+1)//Uu
            assert H%(4*G)==1
            p0=[t for t in range(1,4*G+1) if (t-p)%(2*G)==0 and t%R][0]
            tgt=(-p*H*pow(R,-1,v))%v
            ok=False
            for x2 in range(R,60*R,R):
              for y2 in range(R,60*R,R):
                X2=p0+2*G*x2; W=X2*X2+4*G*y2*y2
                if math.gcd(X2,y2)!=1 or (W-tgt)%v: continue
                assert W%(4*G)==(p*p)%(4*G)
                V=R*W; k=Uu*V
                assert (p+k)%(4*G*v)==0
                bp=(p+k)//(4*G*v)
                rem=k//math.gcd(k,4*G*v*v+1)
                assert rem==V//math.gcd(V,H)
                assert all(sq_ok(l,G) for l in fac(k))
                ok=True;break
              if ok:break
            if ok:
                found+=1; done=True; break
          if done: break
        if found>=25: break
      if found>=25: break
    if found>=25: break
  if found>=25: break
print("partB full toy chains verified",found)
# exponent arithmetic
import math
print(.16*.62, .0995/.16, 1.6*.62, 98/2000, 98*7/8/2000, math.log(2)/16)
```

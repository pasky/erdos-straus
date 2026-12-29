# Hostile review D of z131 SCALE at 1f225e75b: §2.1 (continuous spectrum without BBK 10.5), the CM-packet bridge

Reviewer: Claude Opus (claude-opus-5-5, side agent z131-rscaled). Author lab: GPT/Astra. Pin: `1f225e75b`; diff base `2ea69e000`.
The diff touches only `notes/z131/SCALE.md` (+26/−2): it adds §2.1, drops BBK Lemma 10.5 and its "normalization caution",
and restricts the "losses" paragraph to the cuspidal case. There are no new scripts or data.

**Verdict: ACCEPT-WITH-FIXES** (the fixes are about form and precision; none is a gap in substance).
**Triage:** unchanged, NULL (pointwise partial descent). STATUS delta: none. No CLAIMED proof, no ES conclusion, no major flaw.

## 1. What §2.1 claims, restated precisely

Fix a level `J=2M²` (M odd, its primes split in `Q(√−D₀)`, `D₀≡4 mod 8`). Fix a BBK §9.4 continuous basis vector `f^{(L,m,J)}_χ`, where
χ has conductor m with `m²|J`, and put `T=∏l^{j_l}` with `e_l≤j_l≤k_l−e_l`. Take the aligned fundamental packet: forms
`Q=[a₀,2B,c₀]` of discriminant `−D₀` with `J|a₀` and B fixed mod J, one per class. Then for `Re s>1`, and hence after continuation:

    Σ_packet E_{f,χ}(z_Q,s) = κ ψ(−2B)^{-1} ∏A_j · Σ_{δ|R_u, γ|R_d} μ(δ)μ(γ)ψ(γδ) (√D₀/(2Tγδ))^s · (|O^×|/2) L(s,ψ)L(s,ψχ_{−D₀}) / L^{(J)}(2s,ψ²).

Here `ψ=∏_{l|m}χ_l^{-1}|_{ℤ_l^×}` is primitive mod m, `κ=∏_{l|m}χ_l(T)^{-1}`, and `R_u` (resp. `R_d`) is the product of
the primes l of R (the level primes with `e_l=0`) with `j_l<k_l` (resp. `j_l>0`). Bounding the scalar by Siegel, the L-value
`L(s,ψ)` by convexity, and `L(s,ψχ_{−D₀})` by MV Thm 1.1 in degree one gives (2) on the continuous spectrum, with polynomial
dependence on J and ν.

## 2. Line-by-line check of §2.1 (by hand, against bb.txt 2020–2192 and §§9–10)

| step | check | result |
|---|---|---|
| induced model, `|a/d|^s` with unitary axis `Re s=1/2`, so the height factor is `y^s/|cz+d|^{2s}` | BBK §9.3 (bb.txt ~2020–2035) | ✓ |
| `P(Q)\G(Q)` ↔ primitive `(c,d)` mod ±, SL₂(ℤ) representatives, `f_p(γ)` read from the `K_p` formula | left `P(Q)`-invariance (χ trivial on `Q^×`). Representatives differ by `±[[1,n],[0,1]]` | ✓ |
| archimedean factor for odd χ | `P(ℝ)∩PSO(2)` is trivial in PGL₂, so a weight-0 vector exists for either parity. SL₂(ℤ) representatives keep `a/d>0` ("archimedean determinant positive"). ψ(ud) is invariant under `(u,d)→(−u,−d)` | ✓ |
| supports (`v_l(c)=j` for `j<k`, `v_l(c)≥k` for `j=k`), then the unit conditions on u, d | Lemma 9.3. Coprimality at l is forced in every case (at each level prime at least one of u, d is a unit) | ✓ |
| ramified weight `χ_l(a/c)=χ_l(ud)^{-1}χ_l(T)^{-1}` | `ad−bc=1`, `l^e|c`, conductor `l^e` | ✓ (also replayed, §3) |
| `c=0` term when `j=k` everywhere and `m=1` | BBK prints `1_{p^kℤ_p−{0}}`. A smooth vector of the induced model must take the value `A_k` at `c=0`, so the note's "continuous representative" is the correct pointwise choice | ✓, but see fix F2 |
| `a₀|Tuz+d|²=Q(d,−Tu)`, `Im z=√D₀/(2a₀)`, so `y/|Tuz+d|²=√D₀/(2TQ_T(d,−u))` | direct expansion with `|z|²=c₀/a₀`, `Re z=−B/a₀` | ✓ |
| `Q_T(d,−u)≡−2Bud mod m` | needs `m|a₀/T` and `m|c₀T`. Both hold because `e≤j≤k−e` | ✓ |
| m odd, `2B` a unit at m | `v₂(J)=1` forces `e₂=0`. B is a unit at split primes | ✓ |
| Möbius off J: `1/L^{(J)}(2s,ψ²)` | the note writes `L^{(R)}`. This is the same thing, since `ψ²(l)=0` for `l|m` | ✓ (notation, F3) |
| inclusion–exclusion: `V=Tδ/γ` is an integer, `V|J`, `Q_T(γd′,−δu′)=γδQ_V(d′,−u′)` | γ lives on primes with `j>0`, so `γ|T`; δ lives on primes with `j<k`, so `v_l(Tδ)≤k` | ✓ |
| `Q_V` is primitive | odd l: 2B is a unit. At 2, `B²+D₀/4≡2 mod 4` gives `v₂(a₀)=1` with `c₀` odd, so `a₀/V` or `c₀V` is odd | ✓ (the note asserts this without the reason) |
| as the packet runs, `[Q_V]=[Q]·[𝔫_V]^{∓1}` permutes the classes, and the inner sum is the full-lattice Epstein sum | for fixed V, the class of `Q_V` is shifted by the class of the fixed ideal `(V,−B+√−D₀/4)`. The full sum over `ℤ²∖0` is SL₂(ℤ)-invariant | ✓ |
| `Σ_classes Σ_{ℤ²∖0} ψ(Q)Q^{-s} = |O^×| L(s,ψ)L(s,ψχ_{−D₀})` | norm form ↔ ideals of the inverse class. At `l|D₀` the Euler factor is `(1−ψ(l)l^{-s})^{-1}` | ✓ |
| size on `Re s=1/2` | `|(√D₀/2)^s|/h ≪_ε D₀^{−1/4+ε}` (Siegel; ineffective, matching "no effective onset"). `A_j≪J^{1/2}`. There are at most `4^{ω(J)}` inclusion–exclusion terms, each of modulus ≤1. `1/|L(1+2iν,ψ²)|` is polynomial in `m(2+|ν|)`, and its pole at `ν=0` gives a zero. Convexity on `L(·,ψ)` and MV Thm 1.1 on `L(·,ψχ_{−D₀})` (analytic conductor `≍mD₀(2+|ν|)`; mv.txt l.73–79 covers GL₁ and the t-aspect) give `D₀^{−δ+ε}[J(2+|ν|)]^{O(1)}` | ✓ |
| absorbing J losses | `M=9qtfP=exp(O(w⁴))=N^{o(1)}`, so `J^{O(1)}=N^{o(1)}`. The Plancherel constant relating BBK's probability μ to `[Γ:Γ₀(J)]` is likewise `J^{O(1)}` | ✓ |
| spectral summation | the number of continuous basis vectors is at most `J^{2}`. The polynomial ν-bound against `(1+Δ)^{-A}` is summable. Smoothing kernels have spherical transforms `|ĥ|≤1` | ✓ |

**On dropping BBK 10.5 (Assessment).** Under BBK's normalization (`f°=1` on K, so E is the classical `ΣIm(γz)^s`), the
classical Hecke formula gives a level-1 period of size `D^{−1/4}|ζ(½+it)L(½+it,χ_D)|/|ζ(1+2it)|`, which does not decay
exponentially in t. BBK's displayed factor `exp(−π|t|/2)` is therefore inconsistent with their own normalization; it looks
like an artefact of completed L-functions. The author was right not to rely on it. §2.1 needs only polynomial growth.

## 3. Independent replay (exact identity at Re s>1, numerics)

Script: Appendix A (self-contained; it reproduces the J=450 run, and the J=50 run is the same code with `M=5`, `P={2:1,5:2}`). The scratch directory was created with `mktemp -d`; the run used one process, under
`ulimit -v 1.5e6`, in about 1 s and 36 MB.

For each basis vector the script computes the LHS **directly from BBK's literal local formula**: `χ_l(a·c^{-1})` with `a=d^{-1} mod c`,
the `A_j` constants dropped, and the supports of Lemma 9.3. It does not use the note's ψ(ud) rewriting. It compares the result
with the predicted right-hand side of §1 and with the closed form `L(s,ψ)L(s,ψχ)`.

* `D₀=164` (h=8), `J=50`, s=3, 7 basis vectors: m=5 with an **order-4** χ (j₂∈{0,1}), and m=1 with all `(j₂,j₅)` including the
  `c=0` vector `(1,2)`. LHS/pred agrees to within 1.5e-4, and to within 1e-6 on most vectors. `Σ_classes Z/(LL)=1` to 1e-9.
* `D₀=164`, `J=450` (`M=15`, both 3 and 5 split), s=4, 6 vectors, including a composite `m=15` (quadratic × quartic) and the
  mixed cases (e=1 at 5, e=0 at 3 with j=0,1,2). LHS/pred agrees to within 5e-7 and `Z/(LL)` to 1e-14.
* Γ₀(J)-invariance: two different representatives of the same class agree to 7e-10 and 1e-5, which is the truncation level.
* **Negative controls (the test has teeth):**
  * replacing ψ by ψ^{-1} in the prediction gives a mismatch of up to 2.3e-2, against a noise level of 1e-7;
  * dropping the `c=0` term breaks the `(j₂,j₅)=(1,2)` vector by a factor of 24.
* §2 geometry: for `N=41`, `M=5`, the residue triple `(H,B,C)≡(1,0,1) mod 5` together with H, C odd meets all 8 classes. This
  tests the nonemptiness half of the "one orbit per class" claim; transitivity is checked by hand below.

## 4. The bridge to the CM packet (§2 "Level" and §2.1)

The question was whether this bridge is rigorous. **It is, at research-note standard, modulo standard facts.** Each link was
checked by hand:
1. The residue orbit at `l^e||M`. The SL₂ stabilizer of `2B₀xy` mod `l^e` is exactly diagonal: a swap would need `βγ=−1`
   against `+1`. The orbit has size `l^{2e}(1+1/l)=[Γ:Γ₀(l^{2e})]`. Mod 2, the stabilizer of the linear form `y` is `c≡0`.
   So the joint stabilizer is `{b≡0 (M), c≡0 (2M)}`, and `diag(M,1)^{-1}(·)diag(M,1)=Γ₀(2M²)` (verified).
2. One Γ′-orbit per proper class. In each class, two forms with the same residue differ by `g` with `ḡ∈Stab`, so `g∈Γ′`
   (automorphs are ±1). Nonemptiness follows from surjectivity of `SL₂(ℤ)→SL₂(ℤ/2M)`, and was replayed.
3. After `x→Mx` and division by M one gets `J|a`, `v₂(a)=1`, B odd, and B mod `M²` fixed by Hensel. Γ₀(J) preserves both `J|a`
   and B mod J. The ideal `(J,−B+√−N)` is invertible, since F is odd and prime to M.
4. Passing to the fundamental packet: `𝔫O_K=(J,−B/F+√−D₀/4)`, i.e. `B₁≡B·F^{-1} mod J`. This is what "the fundamental packet's
   own orientation" means, but §2.1 never says it.
5. Compatibility with BBK 10.3 (cuspidal part). BBK Lemma 7.4 and (7.3) say that aligned packets are the classical Heegner
   points `(Λ,𝔫^{-1}Λ)`. The ramified 2 with exponent 1 is allowed (`s_p` a uniformizer of `T(ℚ_2)`). Waldspurger and the
   local bounds of 10.3 hold for any orientation. §2.1 is computed directly for whatever B the packet carries, so the
   Eisenstein and cuspidal parts refer to the same point set.

## 5. Required fixes, by location

* **F1 (§2.1, paragraph 3).** Rename B to `B₁` (or similar). In §2 the letter B is the even middle coefficient of `[H,2B,C]`;
  in §2.1 it is the odd one after transformation, for discriminant −D₀. State `B₁≡B′F^{-1} mod J`. State that the value of E
  at `z_Q` depends only on the Γ₀(J)-orbit, since Γ₀(J) preserves `J|a₀` and B mod J.
* **F2 (§2.1, paragraph 1).** Justify the `c=0` value. Smoothness of vectors in `H(χ_p)` forces the value `A_k`, whereas BBK's
  `p^kℤ_p−{0}` is only an a.e. description. Say that this matters pointwise; the replay above shows the identity fails without it.
* **F3 (§2.1, Möbius step).** Write `L^{(J)}` (or note that `L^{(R)}=L^{(J)}` because ψ vanishes at m). Display the full scalar,
  as in §1 above: `κ ψ(−2B)^{-1}`, `ψ(γδ)μ(δ)μ(γ)`, the factor `½` from the ± identification, and the `A_j`.
* **F4 (§2.1, "For every fixed V these are primitive forms").** Add the one-line reason: odd l by 2B; at 2 by `v₂(a₀)=1`, c₀ odd.
* **F5 (§0, Label/Review).** The label still cites "BBK §§9–10 toric-period bounds". Narrow it to "BBK §9 and Lemma 10.3
  (cuspidal); continuous spectrum by the classical Hecke unfolding of §2.1". Update `Review:` to cite this file and the
  companion reviews.
* *Optional:* cite a classical source for the Hecke/Epstein unfolding with level and character (e.g. DFI §10, or Zagier's
  Eisenstein–zeta note), and add the replay script to `scripts/` so the identity is replayable from the repository.

## 6. Coverage: what was checked and what was not

**Checked:**
* all of §2.1, line by line;
* the "Level" paragraph of §2 (stabilizer, orbit count, conjugation, Hensel, behaviour at 2);
* the algebra of the Hecke recursion in the "Conductor" paragraph (the eigen-relation and the first rescaled coefficient);
* the conditions of the support of Φ in §3;
* the diff against BBK §§9.2–9.5, 7.3–7.4 and 10.1–10.2, and MV Thm 1.1.

**Not checked:**
* the cuspidal adaptation of BBK 10.3 at split levels `l^{2e}` (matrix-coefficient decay with a polynomial loss in
  `l^{v_l(J)}`);
* the applicability of Kim–Sarnak/Hoffstein–Lockhart, beyond citation;
* the elementary Weyl-bound paragraph;
* the uniformity of the Hecke recursion over many primes of F, beyond the algebra;
* §§3–6 (prime choices under GRH, the guards, the divisor moments, the bank/sign argument) — not in this diff;
* a numerical check on the unitary line (only Re s=3,4 replayed; continuation is by uniqueness);
* larger D₀ or J.

---
## Appendix A: replay script (`uv run --offline --no-project python replay_s21.py`)
```python
import itertools
import math, cmath
from math import gcd
def vp(n,p):
    if n==0: return 10**9
    v=0
    while n%p==0: n//=p; v+=1
    return v
def kron(a,n):
    r=1; m=n; p=2
    while p*p<=m:
        while m%p==0:
            r*=kp(a,p); m//=p
        p+=1
    if m>1: r*=kp(a,m)
    return r
def kp(a,p):
    if p==2:
        if a%2==0: return 0
        return 1 if a%8 in (1,7) else -1
    t=pow(a%p,(p-1)//2,p)
    return 0 if t==0 else (1 if t==1 else -1)
def reduce_form(a,b,c):
    while True:
        if c<a: a,b,c=c,-b,a; continue
        if b>a or b<=-a:
            k=(a-b)//(2*a); b,c=b+2*a*k, a*k*k+b*k+c; continue
        if a==c and b<0: b=-b
        return (a,b,c)
def hcount(D):
    h=0
    for a in range(1,int(math.isqrt(D//3))+2):
        for b in range(-a+1,a+1):
            if (b*b+D)%(4*a): continue
            c=(b*b+D)//(4*a)
            if c<a or (a==c and b<0) or gcd(gcd(a,abs(b)),c)!=1: continue
            h+=1
    return h


n2=41; D0=164; M=15; J=2*M*M; s=4.0
h=hcount(D0)
P={2:1,3:2,5:2}  # l: k
# characters on units: order-4 mod 5 (2->i), quadratic mod 3
chtab={5:{1:1,2:1j,4:-1,3:-1j},3:{1:1,2:-1}}
def lamp(l,n):
    n%=l; return 0 if n==0 else chtab[l][n]
B1=[B for B in range(1,J,2) if (B*B+n2)%J==0][0]
best={}
for t in range(0,20000):
    B=B1+J*t; num=B*B+n2
    for a0 in range(J,min(num,60*J)+1,J):
        if num%a0: continue
        c0=num//a0
        if gcd(gcd(a0,2*B),c0)!=1: continue
        r=reduce_form(a0,2*B,c0)
        if r not in best or best[r][0]>a0: best[r]=(a0,B,c0)
    if len(best)==h and t>3000: break
print("h",h,"found",len(best),"max a0",max(v[0] for v in best.values()))
def run(js,es,Cmax=400,R=30):
    # js: dict l->j ; es: dict l->e (0/1), ramified char at l if e=1
    T=math.prod(l**js[l] for l in P)
    def psi(n):
        v=1
        for l in P:
            if es.get(l,0):
                x=lamp(l,n)
                if x==0: return 0
                v*=1/x
        return v
    lhs=0
    for (a0,B,c0) in best.values():
        x=-B/a0; y=math.sqrt(n2)/a0
        for c in range(0,Cmax+1):
            ds=[1] if c==0 else [d for d in range(math.floor(-c*x-R),math.ceil(-c*x+R)+1) if gcd(c,d)==1]
            for d in ds:
                ok=True; w=1
                for l,k in P.items():
                    v=vp(c,l); j=js[l]
                    if (j<k and v!=j) or (j==k and v<k): ok=False;break
                    if es.get(l,0):
                        a=pow(d,-1,c); cp=c//l**j
                        w*=lamp(l,a)/lamp(l,cp)
                if ok: lhs+=w*(y/((c*x+d)**2+(c*y)**2))**s
    # prediction
    kappa=1
    for l in P:
        if es.get(l,0):
            cpT=T//l**js[l]; kappa*=1/lamp(l,cpT)
    pref=kappa/psi(-2*B1)
    tu=[l for l in P if not es.get(l,0) and js[l]<P[l]]
    td=[l for l in P if not es.get(l,0) and js[l]>0]
    def subsets(L):
        for r in range(len(L)+1):
            yield from itertools.combinations(L,r)
    def Zf(a,b,c,RR=60):
        a,b,c=reduce_form(a,b,c); tot=0
        for X in range(-RR,RR+1):
            for Y in range(0,RR+1):
                if Y==0 and X<=0: continue
                q=a*X*X+b*X*Y+c*Y*Y; p=psi(q)
                if p: tot+=p*q**(-s)
        return tot
    ZZ=None
    pred=0
    for dl in subsets(tu):
        for gl in subsets(td):
            de=math.prod(dl); ga=math.prod(gl); mu=(-1)**(len(dl)+len(gl))
            V=T*de//ga; assert (T*de)%ga==0 and J%V==0
            zs=sum(Zf(a0//V,2*B,c0*V) for (a0,B,c0) in best.values())
            pred+=mu*psi(ga*de)*(math.sqrt(D0)/(2*T*de*ga))**s*zs
    den=1
    for p in range(2,3000):
        if all(p%q for q in range(2,int(p**.5)+1)) and J%p:
            den*=1/(1-psi(p)**2*p**(-2*s))
    pred=pref*pred/den
    Lp=sum(psi(n)*n**(-s) for n in range(1,20000))*sum(psi(n)*kron(-D0,n)*n**(-s) for n in range(1,20000))
    print(js,es,"LHS/pred",complex(lhs/pred),"|LHS|",abs(lhs), "zs/LL", complex(zs/Lp))
run({2:0,3:1,5:1},{5:1})
run({2:1,3:0,5:1},{5:1})
run({2:1,3:2,5:1},{5:1})
run({2:0,3:1,5:1},{3:1,5:1})
run({2:1,3:1,5:2},{3:1})
run({2:0,3:1,5:0},{})
```

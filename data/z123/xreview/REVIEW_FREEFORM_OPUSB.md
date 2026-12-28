# REVIEW_FREEFORM_OPUSB — hostile cross-lab pressure audit of `notes/z123/FREEFORM.md`

Reviewer: Opus 5.5 (Claude), side agent z123-rfreeform-2, acting as the pressure specialist. Target: `af2ae9cab:notes/z123/FREEFORM.md`
(118 lines; the diff `d9d8e4c6e..af2ae9cab` touches only this note, with no scripts or data). Sources read at `af2ae9cab`: `notes/z120/UNWIND.md`
§§0–5 and the erratum, `notes/z115/MINWIND.md` §8, `notes/z122/THREE.md` §§0,8, `notes/z120/FLOW.md` §§6–7,13,17.3, and `notes/z114/EISEN.md`
§11 Step 3 (skimmed).

**Verdict: ACCEPT-WITH-FIXES.** I found no major flaw and no CLAIMED proof of ES. Every fix below concerns form, scope or labels, and none
changes the theorem. Triage: **downgrade** RECORD to *BARRIER-SCOPED (§2) plus a minor RECORD clause (§§3–5)*; see §5.

## 1. What is claimed, restated precisely

At each sufficiently large prime `p≡1 (8)`, let `H=p^{1/4+η}`. The reservoir is the set of matrices `M=[−U,z;z,−K]` with `H/2<U≤H`, `U≡3 (4)`,
z even, `0<z<U` and `U|p+z²`. These are negative Fricke cells, and `N=RMR⁻¹` is the quarter-turn mate of M. The note claims:

* (a) **§2** `r_N ≥ (√T−5)/4`, where `T=p/U²`, for every cell N of this form. This is a lower bound for every symmetric odd return with
  midpoint N.
* (b) **§3** the reservoir has size `≫ H p^{−ξ}` (Burgess and Siegel).
* (c) **§§4–5** fewer than `p^{1/4}` reservoir cells have `r_M > C p^{31/368}`.

From (a)–(c), more than `p^{1/4}` pairs (N,M) have `r_N ≫ p^{1/4−ε}` and `r_M ≪ p^{31/368}`. In addition `r_sym ≪ p^{31/368}`.

## 2. Pressure audit, §§4–5 (the main task)

**2.1 Hypotheses of UNWIND §4 versus how FREEFORM uses them.** UNWIND's theorem is stated for `A=p^δ` with `4/5≤δ<1`. FREEFORM runs it
at `A=p^α` with α only slightly above `61/92≈0.663`, so it is **outside the stated range**, and FREEFORM must justify the extension. I traced
every place A or σ enters UNWIND §§1–4:

| where | requirement | holds at `A=p^α`? |
|---|---|---|
| §1 intro, §1.2 count `O((1+σ²√p)(1+σ√p))` | `p^{−1/4}≤σ=o(1)` | yes: `σ=p^{−(1−α)/4}` |
| (2) exceptional term `p^{1+ε}σ³` | `≪ p^ε Q(K)/σ`, i.e. `pσ⁴=A≪Q(K)` | yes, since `Q_j(K₀)≫A` |
| (4) imbalance `H L₀` with `H=σp^{−2ε}` | `≪p^{−ε}Q(K)` | yes, by the same two facts |
| (6) `P_H≫Q(K)` | `H=o(σ)` | yes |
| hierarchy | `m` steps of `p^ε` must cover `p^{1−α}` | yes: `m>2/ξ>(1−α)/ξ` |
| level count | bins × `O(1/H)` × m | gives `p^{3ξ}(p/A)^{1/4}` |

Nothing in UNWIND §§1–4 uses `δ≥4/5`. The bound on δ only reflects which pressure input was available when UNWIND was written. FLOW §17.3
is a precedent inside the repository: it runs the same fourth-power cut argument at `δ₁≈0.516`. FREEFORM's sentence "Its §§1–3 require only
`p^{−1/4}≤σ=o(1)`" matches UNWIND §1's own wording. **Accepted**, subject to fix F1, which asks for this table or an equivalent sentence in
§5.

**2.2 The two anchor supplies and the cut sides.**
* The forward anchors are the `≫p^δ` anchors of MINWIND §8.2 and UNWIND §4, with `δ>19/23`. I replayed the integer pressure check
  `scripts/z120_unwind_pressure.py` (one process, 10 s, `ulimit -v 900000`): the endpoint values are `100310654874`, `100347285029` and
  `>10¹¹`. This matches UNWIND §4.
* The backward anchors are at least `p^{1/4}·T^δ/O(1)` with `T≥p^{1/2−2η}`. That is `≥p^α`, because `1/4+(1/2−2η)δ>α`. We also need `α<δ`,
  which holds because `δ>1/2`.
* **Side placement.** Every backward anchor reaches its own lift `M̃` in `O(log p)` switches. Hence `D₀(anchor) ≥ D₀(M̃)−O(log p) ≥
  D_min−O(log p)`, so for every middle level j all backward anchors are above the cut and all forward anchors below it. This is correct. It
  matters that the terminal value is the *minimum* over the family, not an arbitrary member.
* **Label overlap.** MINWIND's forward and backward lists were disjoint by their opposite ranges mod p, but here the two lists can share f
  labels. FREEFORM handles this in two cases:
  * If at least half the backward labels are shared, the within-tile joins give cut crossings. Each join stays in one strong f label with
    both endpoints compact, so MINWIND §8.3's determinant lower bound (with `W=I`) gives `μ≫1`, and the multiplicity is O(1).
  * Otherwise the ordinary comparison runs on the disjoint half.

  Both cases are correct. Coincident *cells* give a short path outright.

**2.3 Construction of the backward anchors (§4).** I checked each item by hand.
* The vertical leg uses `Im f=Tt/(c²+t²)` with `c=ρ−y₀∈(3,5)`. This is unimodal in t, so along the leg `Im f≥min(≈√T, L/c²)≫L`. Hence f
  crosses only vertical lines, and `Re f` is monotone along both parts. This is the claimed single f-run.
* On the horizontal part, `d/ds[Ts/(s²+T)]>0` for `s<√T`.
* Equation (5) is correct.
* At the anchor, `Im f∈[L/25, 2L/9]`, a fixed compact set.
* Shifting by `2j` costs hyperbolic length `O(J₀/L)` in both charts: `dy/df≈c²/T` against `Im y≈L/T`.

**2.4 Compactness and the no-vertical-row property.** I recomputed the rows of `p^{−1/2}ℤ²MB^{−i}` and got
`(a,(2i−ρ)a−np/U)/√p` with `a=−mU+nz`. This matches the note. Using `2i−ρ=T/c+O(1)`, the second entry is
`√T[(−m+nρ)/c−n]+O(a/√p)`. So a bounded row with `a=o(√p)` forces `|ny₀−m|≪1/√T` with `n=o(√T)`, which contradicts uniform bad
approximation of `y₀=−4+x`. The note's argument is correct.
* **Direction bookkeeping.** `B^{−i}=[[1,2i],[0,1]]` fixes exactly the vertical rows. So "vertical" here plays the role that "horizontal"
  plays under MINWIND's F shifts.
* **Condition 2.** It follows because every lattice in the finite union is rational up to scaling and therefore has a vertical row.
* **Condition 3.** It follows by the same limiting argument as MINWIND §8.2, applied to arbitrary sequences `(p,M,x,j)`. This makes it
  uniform over the families.
* **Constant order.** l, then `J₀`, then η, L and R, then ρ and ε. This is consistent with MINWIND.

**2.5 Distinct labels (§4, "Different endpoints").** I rechecked each step:
* The row line of `MB^{−i}` mod p is `(1,2i−ρ)`.
* The coincidence equation is `2(i₁−i₂)U₁U₂=z₁U₂−z₂U₁+ph`.
* h is bounded, because `|i_j|≪T_j`, the U's are within a factor 2, and `|z₁U₂−z₂U₁|<2H²=o(p)`.
* Reducing mod U₁ gives `U₂≡hz₁`, using `p≡−z₁²` and `(z₁,U₁)=1`. Since `U₂∈(H/2,H]` and `U₁>H/2`, there are O(1) choices of U₂.
* Mod U₂, the congruence `hz₂≡−U₁` has at most `(h,U₂)≤|h|` solutions.
* `h=0` forces `|2(i₁−i₂)|<1`, hence equal pairs.
* Within one M the labels are distinct: `di/dx≥T/50` and the x-spacing is `C/T`.

The multiplicity is O(1) per label. **Correct.**

**2.6 Exponent loss.** I recomputed the exponent: `61/92=1/4+19/46` and `(1−61/92)/4=31/368≈0.0842`, which is strictly above the unrestricted
`1/23≈0.0435`. The loss is forced by the unconditional reservoir scale. A reservoir at `U≈p^θ` gives anchor exponent `θ+(1−2θ)δ`, which
decreases in θ because `δ>1/2`, while Burgess forces `θ>1/4`. A single cell with `U=p^{o(1)}` would give about `1/23`, but that needs a
small prime `≡3 (4)` that is a non-residue, i.e. GRH-type input. The note's remark that "one is not enough" is right. **The amplification idea
is genuine and correctly sized.**

**2.7 Strength of the conclusion for a prescribed p.** The result is pointwise in p: it uses Burgess at p, Siegel's (ineffective) bound for
`L(1,χ_{−4p})`, and uniform-in-p compactness. It concerns **individual cells**, not a union of paths: if at least `p^{1/4}` bad cells existed,
running §5 on that family would produce a good member, which is a contradiction. That logic needs C and the threshold for large p to be
uniform over all families. They are, because every constant comes from the fixed construction and from limits over arbitrary sequences.
**But:**
* the exceptional set (fewer than `p^{1/4}` cells) is not identified;
* there is **no bound for any prescribed reservoir cell**;
* the matched pairs are not effective.

§0 says "all but a power-saving exceptional set", which is accurate. F2 asks for the "prescribed cell" caveat to be stated explicitly.

## 3. Spot-checks of §§1–3

**§1, algebra.** These checks were exact on 12 reservoir cells at 6 primes near `10⁵`, and also checked by hand:
* `K≡3 (4)`.
* `N=[−(U+K+2z)/2,(K−U)/2;(K−U)/2,−(U+K−2z)/2]`, with diagonals `≡1 (4)` (this needs `p≡1 (8)`) and even off-diagonal.
* `det N=p`.
* N satisfies THREE (16): `|off|<min diag` is equivalent to `z<U`.

The realization of the cell is as in THREE §8.

**§2, geometry.** Let `R=[[1,−1],[1,1]]`. I checked the following:
* Exact checks:
  * `RAR⁻¹∼A⁻¹S`, `RBR⁻¹∼B⁻¹S`, `SBS⁻¹=A` and `R²∼S`.
  * R maps every slit (a det-1 Farey edge with exactly one endpoint of colour (1,1)) to a slit with its orientation swapped. All 1476
    slits among cusps of height ≤30 were tested.
* Relation (2), `y=ρ−T/(f−ρ)`, after `f=R⁻¹f_N` and `y=SR⁻¹g_N`: checked numerically, with error 1e−9.
* By hand:
  * R fixes the quadrangle `{∞,−1,0,1}`.
  * The common endpoint 0 of O is mapped to colour 1, hence to finite x and y₀ with `|x−ρ||y₀−ρ|=T`.
  * The tiles of the strip at ∞ appear consecutively in the reduced tree path. Around a colour-1 cusp the letters alternate. So a run of
    length k becomes about k−1 switches.

**§2, falsifier (new, EVIDENCE).** §2 implies a positivity-free statement about reduced words. For **every** chart pair `(X,Y)∈Γ(2)²` with
`Y⁻¹DX=N`, the reduced word of X or of Y must end, at the N end, in an alternating suffix of length `≥(√T−3)/2`. For M itself the
corresponding forced structure is only a same-letter run, so it costs little.

I sampled 25 random chart pairs per cell at `p∈{200009,200017,200033}` and `U∈{3,7,11,19}` (6 cells, `T` from 554 to 22226). The reduced
words were verified by reconstructing the matrix and checking that no inverse pairs remain. Results:
* **Suffix alternation for N** had a worst case of `87–6303`, against requirements of `10.3–73`. It never failed.
* **Suffix run for M** had a worst case of `12–81`, against `(√T−3)/2≈10–73`. So the M control shows a run of the expected size, not a long
  alternation.

This is the cheap-run/expensive-alternation dichotomy that §2 asserts. The script is in the appendix.

**§3, reservoir count.**
* `b(n)=Σ_{j²|n}a(n/j²)` holds at every odd prime power: in the split case the counts are k+1 on both sides, and in the inert case 1 or 0.
* The main term `XL(1,χ)/4` comes from `(1−χ₄)/2`. The twisted sum has coefficient `χ_p(d)` on odd d and an O(Y) head.
* The tail is handled by the Burgess bound (`4p` is cube-free) and by partial summation through `p²`.
* In the Möbius step with `j≤p^{η/5}`, `X/j²` stays `≥p^{1/4+η/2}`. The large-j remainder is `≪H log H/p^{η/5}`, and Siegel with `ξ<min(c,η/5)`
  absorbs it.
* There is exactly one even lift per root, and negation pairs the roots, so `#(U,z)=a(U)/2`.
* The structure of the argument is correct. I did not re-derive the Burgess exponents numerically.

**Screens.**
* F1 holds: for `U≡3 (4)` coprime to n, `−n²` is a non-square.
* The F4 data agree with UNWIND §6: at 193 and 3361 no tuple has `D₀=1`.
* I did not check F2's `(1,9,62)` claim at 241.

## 4. Required fixes, by location

* **F1 (§0 Label, §5).** Make the inherited inputs explicit. Use `WINDSEMI` §19.1 (the circulation μ) and §19.6 (bounded distortion and
  blocking), `EISEN` §12 (the crossing table used by MINWIND §8.3 and UNWIND §1.1), Bourgain–Gamburd, and the UNWIND §4 integer check
  `scripts/z120_unwind_pressure.py`. At present they are only implied by "their … inputs". In §5, state that UNWIND §4 is stated for
  `δ≥4/5` and that FREEFORM uses it outside that range. List where A enters (the §2.1 table above) and cite FLOW §17.3 as a precedent.
* **F2 (§0 Scope).**
  * Replace "through the specified cell" with "with the specified cell as Fricke midpoint (THREE (16))". The lower bound (3) is proved only for
    symmetric returns of the form JJ* with midpoint N.
  * Add that the exceptional set is unidentified, that no bound is claimed for any prescribed reservoir cell, and that the pairs are
    ineffective.
* **F3 (§5, "absolute C").** Write "C depending only on η, ξ and the fixed bounded-digit and walk construction (ineffective)".
* **F4 (§1, last lines).** Give the source section for "winding ∈ [d/2,(d+1)/2] by the two joins and the switch formula". The explicit
  constant in (3) depends on it. The asymptotic claims do not.
* **F5 (§0 Result wording).** "Strict descent" suggests an operation on paths. What is proved is a gap between two separately bounded minima:
  `r_N≫p^{1/4−ε}` for every mate and `r_M≪p^{31/368}` off the exceptional set. Say "gap" or "comparison", or state that no path
  transformation is given, as the Gap paragraph already says. Also split the Result into one sentence, as AGENTS §2 requires.
* **F6 (Triage and STATUS delta).** See §5. Do not add a §1 STATUS row.
* **Optional O1.** §§3–5 do not use `p≡1 (8)`. For `p≡5 (8)` the matrices M still have `K≡3 (4)` and diagonals `≡1 (4)`. So `r_sym≪p^{31/368}`
  and the many-cell upper bound appear to hold at every `p≡1 (4)`, and only N and (3) need `p≡1 (8)`. The author may widen the scope after
  checking this.

## 5. Triage recommendation

* **§2 (lower bound (3)): BARRIER-SCOPED, FRONTIER §6, one line.** A prescribed negative Fricke midpoint can force symmetric odd cost
  `≫p^{1/4−ε}`: the quarter-turn mate of a skew cell forces an alternating string of length about `√T/2`. This bears directly on FRONTIER's
  z122 lead "least-cost path to a fixed negative cell" (THREE §§8–12): approaches that fix the midpoint must choose it well.
* **§§3–5: RECORD-minor.** This is the first power bound on the symmetric odd minimum, `r_sym≪p^{31/368}`, and it is weaker than the
  unrestricted `1/23`. It belongs at most as a half-line clause inside the existing odd-θ row, labelled "cross-review owed" until a second
  review. It fails the STATUS test as a standalone row: it does not reach `II₁`, nor the bounded-winding regime that THREE §12 needs, and a
  strong reader would miss nothing about ES without it.
* There is no CLAIMED proof, no refutation of a master-file item and no correction owed elsewhere.

## 6. Coverage

**Checked line by line:** §0 statements; §1; §2; the structure of §3 (exponents not recomputed); §4; §5. I also checked, against the
sources, the hypotheses of UNWIND §§1–4 (theorem statement, erratum, (1), (2), (4)–(7), the hierarchy and bins), MINWIND §8.1–8.3 and
THREE §8.

**Not checked:**
* The internal proofs of UNWIND §§1–3, MINWIND §8.1 and WINDSEMI §19, which I took as stated (previously Opus-reviewed).
* The sign conventions of EISEN §11 Step 3 for the reflected reduced ray, i.e. that the y itinerary at `−4+x` is positive. I accepted this.
* Bourgain–Gamburd and the explicit Burgess and Siegel constants.
* The switch formula behind `[d/2,(d+1)/2]`.
* F2's 241 example, the REDUCE-lane attribution and the CAP_DOWN/Pollack remark.

**Not attempted:** any graph-level computation of the minima `r_M` and `r_N`. The falsifier tests the combinatorial core of §2 on random
chart pairs, not minimal paths.

**Replays.** Everything ran under `ulimit -v 900000`, one process each, all under 15 s:
* `scripts/z120_unwind_pressure.py`;
* the three inline scripts below.

## Appendix: replay scripts (run with `uv run --offline --no-project python -B`)

```python
# A. §1/§2 identities
from fractions import Fraction as F
import math
def mul(a,b): return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def adj(a): return [[a[1][1],-a[0][1]],[-a[1][0],a[0][0]]]
R=[[1,-1],[1,1]]; Ri=adj(R) # = 2 R^{-1}
A=[[1,0],[2,1]]; B=[[1,-2],[0,1]]; S=[[0,-1],[1,0]]
Ai=adj(A); Bi=adj(B)
def proj_eq(X,Y):
    # X = c Y
    r=None
    for i in range(2):
        for j in range(2):
            if X[i][j]*Y[0][0]!=Y[i][j]*X[0][0] and Y[0][0]!=0: pass
    import itertools
    v1=[X[i][j] for i in range(2) for j in range(2)]; v2=[Y[i][j] for i in range(2) for j in range(2)]
    return all(v1[i]*v2[j]==v1[j]*v2[i] for i in range(4) for j in range(4))
print("RAR^-1 = A^-1 S:",proj_eq(mul(mul(R,A),Ri),mul(Ai,S)))
print("RBR^-1 = B^-1 S:",proj_eq(mul(mul(R,B),Ri),mul(Bi,S)))
print("SBS^-1 = A:",proj_eq(mul(mul(S,B),adj(S)),A), " R^2 ~ S:",proj_eq(mul(R,R),S))
# reservoir + N formula
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
bad=0;tot=0
for p in [p for p in range(10**5,10**5+4000) if isprime(p) and p%8==1][:6]:
    H=int(p**0.25*1.3); cnt=0
    for U in range(H//2+1,H+1):
        if U%4!=3: continue
        for z in range(2,U,2):
            if (p+z*z)%U: continue
            K=(p+z*z)//U; M=[[-U,z],[z,-K]]
            N2=mul(mul(R,M),Ri) # = 2N
            N=[[x//2 for x in r] for r in N2]
            ok = all(x%2==0 for r in N2 for x in r) and N==[[-(U+K+2*z)//2,(K-U)//2],[(K-U)//2,-(U+K-2*z)//2]]
            ok &= K%4==3 and (-U)%4==1 and N[0][0]%4==1 and N[1][1]%4==1 and N[0][1]%2==0 and K>U
            ok &= N[0][0]*N[1][1]-N[0][1]**2==p and abs(N[0][1])<min(-N[0][0],-N[1][1])
            tot+=1; bad+= not ok; cnt+=1
    print(p,H,cnt)
print("tot",tot,"bad",bad)
# relation (2): g_N = N f_N with f_N = R f, g_N = R S^-1 y  =>  y = rho - T/(f-rho)
p=100049
for U in range(3,200,4):
    zs=[z for z in range(2,U,2) if (p+z*z)%U==0]
    if zs: z=zs[0];break
K=(p+z*z)//U; M=[[-U,z],[z,-K]]; N2=mul(mul(R,M),Ri); N=[[x//2 for x in r] for r in N2]
def mob(m,w): return (m[0][0]*w+m[0][1])/(m[1][0]*w+m[1][1])
f=0.3+0.7j; fN=mob(R,f); gN=mob(N,fN); y=mob(mul(S,Ri),gN)
rho=z/U;T=p/U**2
print("rel(2) err",abs(y-(rho-T/(f-rho))))
```

```python
# B. R preserves slits and swaps their orientation
from math import gcd
def col(v): return (v[0]%2,v[1]%2)
def prim(v):
    g=gcd(abs(v[0]),abs(v[1])); return (v[0]//g,v[1]//g)
def isslit(v,w):
    return abs(v[0]*w[1]-v[1]*w[0])==1 and ((col(v)==(1,1))!=(col(w)==(1,1)))
cols=[(a,b) for a in range(-30,31) for b in range(0,31) if gcd(a,b)==1 and (b>0 or a==1)]
bad=0;n=0
for i,v in enumerate(cols):
    for w in cols[i+1:]:
        if isslit(v,w):
            n+=1
            Rv=prim((v[0]-v[1],v[0]+v[1])); Rw=prim((w[0]-w[1],w[0]+w[1]))
            if not isslit(Rv,Rw): bad+=1
            # orientation: color-1 endpoint should swap role
            if (col(v)==(1,1)) == (col(Rv)==(1,1)): bad+=1
print(n,bad)
```

```python
# Falsifier for FREEFORM §2: for cells N=R M R^-1, every chart pair (X,Y) in Gamma(2) with Y^-1 D X = N
# has an alternating (A/B-switching) string of length >= (sqrt T -3)/2 in reduced X or reduced Y.
# For M itself: a long same-letter run instead (control).
import random, math
from math import gcd, isqrt
random.seed(1)
def mul(a,b): return ((a[0][0]*b[0][0]+a[0][1]*b[1][0], a[0][0]*b[0][1]+a[0][1]*b[1][1]),
                      (a[1][0]*b[0][0]+a[1][1]*b[1][0], a[1][0]*b[0][1]+a[1][1]*b[1][1]))
A=((1,0),(2,1)); Ai=((1,0),(-2,1)); B=((1,-2),(0,1)); Bi=((1,2),(0,1))
G={'A':A,'a':Ai,'B':B,'b':Bi}
def size(m): return sum(abs(x) for r in m for x in r)
def reduce_word(m):
    w=[]
    while True:
        if m in (((1,0),(0,1)),((-1,0),(0,-1))): return w
        (a,b),(c,d)=m
        cands=[]
        # left factor B^k : m = B^k m2, m2 = B^-k m : row0 += 2k row1
        ks=set()
        for num,den in ((a,c),(b,d)):
            if den:
                q=-num/(2*den); ks|={math.floor(q),math.ceil(q)}
        for k in ks:
            if k==0: continue
            m2=((a+2*k*c,b+2*k*d),(c,d)); cands.append((size(m2),'B' if k>0 else 'b',abs(k),m2))
        ks=set()
        for num,den in ((c,a),(d,b)):
            if den:
                q=num/(2*den); ks|={math.floor(q),math.ceil(q)}
        for k in ks:
            if k==0: continue
            m2=((a,b),(c-2*k*a,d-2*k*b)); cands.append((size(m2),'A' if k>0 else 'a',abs(k),m2))
        best=min(cands)
        if best[0]>=size(m): raise Exception("stuck")
        w+= [best[1]]*best[2]; m=best[3]
def maxalt(w):
    b=c=1 if w else 0
    for i in range(1,len(w)):
        c = c+1 if w[i].lower()!=w[i-1].lower() else 1
        b=max(b,c)
    return b
def sufalt(w):
    c=1 if w else 0
    for i in range(len(w)-1,0,-1):
        if w[i].lower()!=w[i-1].lower(): c+=1
        else: break
    return c
def sufrun(w):
    c=1 if w else 0
    for i in range(len(w)-1,0,-1):
        if w[i]==w[i-1]: c+=1
        else: break
    return c
def maxrun(w):
    b=c=1 if w else 0
    for i in range(1,len(w)):
        c = c+1 if w[i]==w[i-1] else 1
        b=max(b,c)
    return b
def isprime(n):
    if n<2: return False
    for q in range(2,isqrt(n)+1):
        if n%q==0: return False
    return True
def adj(a): return ((a[1][1],-a[0][1]),(-a[1][0],a[0][0]))
def charts(Nm,p,trials):
    # rows of Nm mod p span a line; bottom row of X must lie on it
    n1,n2 = Nm[1][0]%p, Nm[1][1]%p
    if n1==0: n1,n2=Nm[0][0]%p,Nm[0][1]%p
    r = n2*pow(n1,-1,p)%p   # line (1,r)
    out=[]
    while len(out)<trials:
        c=2*random.randint(1,3000)*random.choice([1,-1])
        d=c*r%p
        d+= p*random.randint(-3,3)
        if d%2==0: d+=p
        if gcd(c,d)!=1: continue
        # complete: a d - b c =1, a odd, b even
        # solve a*d ≡ 1 mod c (c even, d odd)
        a=pow(d,-1,abs(c)); 
        if a%2==0: a+=abs(c)
        b=(a*d-1)//c
        if b%2: continue
        X=((a,b),(c,d))
        DX=((p*a,p*b),(c,d))
        Y=mul(DX,adj(Nm)); 
        if any(x%p for r_ in Y for x in r_): continue
        Y=tuple(tuple(x//p for x in r_) for r_ in Y)
        if Y[0][1]%2 or Y[1][0]%2: continue
        out.append((X,Y))
    return out
res=[]
for p in [p for p in range(200001,203000,8) if isprime(p)][:3]:
    for U in [3,7,11,19]:
        zs=[z for z in range(2,U,2) if (p+z*z)%U==0]
        for z in zs[:1]:
            K=(p+z*z)//U; T=p/U**2
            M=((-U,z),(z,-K))
            N=((-(U+K+2*z)//2,(K-U)//2),((K-U)//2,-(U+K-2*z)//2))
            need=(math.sqrt(T)-3)/2
            worstN=10**9; worstMrun=10**9
            for X,Y in charts(N,p,25):
                wx,wy=reduce_word(X),reduce_word(Y)
                worstN=min(worstN,max(sufalt(wx),sufalt(wy)))
            for X,Y in charts(M,p,25):
                wx,wy=reduce_word(X),reduce_word(Y)
                worstMrun=min(worstMrun,max(sufrun(wx),sufrun(wy)))
            res.append((p,U,z,round(T),round(need,1),worstN,worstMrun))
for r in res: print(r, "OK" if r[5]>=r[4] else "FAIL")
# reconstruct check
from functools import reduce
p=200009; U=7; z=4; K=(p+z*z)//U
N=((-(U+K+2*z)//2,(K-U)//2),((K-U)//2,-(U+K-2*z)//2))
okc=0
for X,Y in charts(N,p,10):
    for m in (X,Y):
        w=reduce_word(m)
        P=reduce(mul,[G[k] for k in w],((1,0),(0,1)))
        okc+= P in (m, tuple(tuple(-x for x in r) for r in m))
        # free reduction check: no adjacent inverse pair
        okc-= any(w[i]!=w[i+1] and w[i].lower()==w[i+1].lower() for i in range(len(w)-1))
print("reconstruct ok",okc,"of 20")
```

# REVIEW — z124 GRADE (independent hostile cross-model review, Opus 5.5)

Object: `notes/z124/GRADE.md` at `013406b08` (diff `903e8d724..013406b08` touches only this note, 147 lines; no scripts or
data). Author lane: Astra. Reviewer: Claude Opus 5.5, independent session, worktree `side-agent/z124-rgrade`.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–4. The geometric lower bound, the uniqueness of the
words, the minus-branch characterization by the exponent `s`, the small-rational test and the sieve supply all check line
by line. The sharp upper bound and the branch comparison are correct *relative to* FREEFORM (14), as the label says. The
fixes are about scope, attribution and wording: one hypothesis is missing from §1, a headline phrase is a tautology, and
the lower-bound mechanism is not new. **No CLAIMED proof of ES, and no major flaw.** Triage BARRIER-SCOPED, no STATUS
change. I agree with the note's own triage.

## 1. What was checked, and how

| item | method | result |
|---|---|---|
| `X=kt+W`, `det M=p`, `B^s D A^d B^i = M`, `s=ik+v`, `X=sd` | sympy, symbolic | exact |
| identification with CURL (5): `E=k, U=d, V=v, Q=k′` (j=0); `θ(M)∈(π/2,π)` | hand | ✓ |
| `M/√p→−I`, open overlap at f=i | hand | ✓ |
| **compactness of M** (not proved in the note) | hand: images of `0,∞,1,−1` are `2v/k′`, `−k/(2d)`, `(k+2v)/(k′−2d)`, `−(k−2v)/(k′+2d)`; the last two equal `±1` iff `λ₋=0` or `λ₊=0` | ✓ given `λ_σ>0` |
| §2 uniqueness: alternatives have exponents `(d+j′k, v+i′k)` with product X; the test forces `j′=0, i′=i` | hand, through CURL (5) | ✓ (uniqueness of words only, as stated) |
| §2 interval bounds `2s−1<pz<2s`, `2u−1<1/z<2u−1/(2j)` | hand (A, B as Möbius maps; the exact f interval is `(2u−1/(2j−1), 2u−1/(2j))`, which the note relaxes correctly) | ✓; `u=d`, `j≥i+1` |
| §3 sign analysis of `w` on both branches, `x,y>0` | hand | ✓ |
| (4): `y=(bx+2d)/(λx−a)`, `(λx−a)(λy−b)=p=ab+2dλ` | sympy, both σ | exact |
| positivity of both factors (product p, and `y>0` excludes both negative) | hand | ✓ |
| fan geometry: `x=1/(σ−z)` has matrix `[0,1;−1,σ]`; Q maps to the strip `[0,1]` (σ=1) or `[−1,0]` (σ=−1) with bottom semicircles of diameter 1/2; colors alternate along the fan | hand | ✓ |
| seam argument (an alternating string cannot cross the period seam) | hand, from EISEN §8 (first and last letters forced: A on f, `B⁻¹` on original g) | ✓ |
| sharpness identity `x+y=x₀+y₀+h²/(T+h)` | sympy | exact |
| recentered chart is integral `[mλ−b, mλn−ma−bn−2d; λ, λn−a]` of det `ab+2dλ=p`, normalized limit a translation by `−β` | sympy and hand | ✓ |
| strips after n and m fan steps, and the interior witness `c+2i ↦ ≈c−β+2i` | hand, both σ | ✓ |
| ordinary terminal cells (finitely many limits, none rational up to scale; order of choices of FREEFORM §12) | hand against FREEFORM §§7,12 | ✓ (see N3) |
| price gap `P|k−k′|/(2λ₊λ₋)≍p^.020 d²`; the cheaper branch follows the sign of `k−k′` | sympy and hand | ✓ |
| §4 small-rational identity `(4jl−ab)k=ab(k′+1−k)−4δ(jbW+la)` | sympy | exact |
| §4 inequalities `HW=o(k)`, `H³W=o(k)`, `H²(|k−k′|+1)=o(W)`, `W>HL`, `jl≪ab` | hand: exponents `.465+3η<.5`, `.45+2η<.465` | ✓ |
| §4 construction: `X_E=N−t`, `X_Q=N−u`, `W=N−4ut=N−C²+(2t−C)²`; the t-window has length `≍p^.015`; `Q−E≍p^.45` | sympy and hand | ✓ |
| sieve: local classes (including q∣RS via `(RS,p−1)=1`), level `p^.007`, dimension 2, removal of large shared primes, the gcd and coprimality conclusions | hand | ✓ |
| label uniqueness (a partner lies in an interval of length `≍p^−.035`; the roles are fixed by size) | hand | ✓ |
| ET Prop 1.7 is `f_II(n)≪n^{2/5+O(1/log log n)}` | checked in `sources/elsholtz-tao-1107.1010.pdf` | ✓; with at most one p-free denominator per Type II solution, at most `p^{.4+o(1)}` labels |
| §5 two-slot criterion, `4AB≡−1`, height-`H/4` exclusion, (6), the §5 Assessment pigeonhole | hand | ✓ (a reformulation, correctly labelled) |
| **numerical sanity replay** (pre-asymptotic): exact overlap graph, polar-angle Dijkstra, branch-resolved minimum winding through M | `branch.py` below, using the CURL-review engine | see §2 |

**Not checked.** FREEFORM (14) and its upstream chain (REDUCE, STRIP, MINWIND, UNWIND, Bourgain–Gamburd) are taken as
inputs. So are EISEN §§8,10 and CURL §§1,3. I did not check the odd minimum numerically (no signed-cover run), the
uniqueness of the shortest pair numerically, the claim that every return with g exponent exactly `s` passes through M
(proved by hand only), or anything at composite level. The §4 construction cannot be replayed at all: with `η≤10⁻⁴`,
`H=p^η<3` unless `p>3^{10⁴}`, so the sieve and the prescribed spectra are vacuous at every computable p. I also did not
check priority outside the repository.

## 2. Numerical replay (EVIDENCE, outside the theorem's regime)

These primes are far too small for §1's hypotheses: W is tiny and H is trivial. The geometry of §3 only needs `λ_σ>0`,
`2v<k` and `2d<k′`, and these hold in every case below. Engine: the exact Klein-disk overlap test and polar angle from
the Opus CURL review appendix (`data/z123/xreview/REVIEW_CURL_OPUS.md`). Minimum winding through M on a branch is
`(h(M)+min continuation)/2π`, where the continuation's first f letter is constrained (a wrapped A counts as plus).

| p | k,k′,d,v | first lift | plus: min / `P/4λ₊` | minus: min / `P/4λ₋` | cheaper |
|---|---|---|---|---|---|
| 1697 | 39,43,1,5 | yes | 6 / 5.14 | 4 / 2.57 | minus (k<k′) ✓ |
| 1697 | 43,39,1,5 | yes | 3 / 2.57 | 6 / 5.14 | plus (k>k′) ✓ |
| 1697 | 43,39,5,1 | yes | 3 / 2.57 | 6 / 5.14 | plus ✓ |
| 2081 | 43,47,3,5 | yes | 5 / 3.78 | 3 / 2.27 | minus ✓ |
| 2081 | 47,43,1,15 | yes | 2 / 1.26 | 3 / 1.62 | plus ✓ |

The lower bound is never violated. The branch ordering agrees in all five cases, and the excess over the leading term
is 0.4–3.4, which is consistent with the `O(1)` and connector terms. Resources: one process under `ulimit -v 3000000` (peak not measured), under 40 s
per prime.

## 3. Debate and stress points

**S1. Is the "reversal between the windows" a phenomenon?** No. It is forced by `λ_σ=2v+2d+σ(k−k′)` and by the row
swap `k↔k′`: the minus branch is cheaper iff `k<k′`. The two rows of a pair are, by definition, the smaller-k and the
larger-k rows, so the reversal is a tautology once (3) is known. The content is (3) itself: a sharp, branch-resolved
price at a first-lift cell. The §0 Result and the "cheaper choice reversed" sentence in §1 oversell this (fix R2).

**S2. Novelty of the lower bound.** The mechanism is a corner product identity `(λx−a)(λy−b)=p` that forces two long
alternating cusp fans. It is the same mechanism as FREEFORM §2 (`|x−ρ||y₀−ρ|=T`, (3)) and REDUCE §1 (2) (near-corner
cost), both listed in the FRONTIER §6 z123 line ("REDUCE §1 (2) forces long returns near a corner"). GRADE's increments
are real but modest:
* the cell is unsymmetric and first-lift, rather than a Fricke midpoint;
* each branch is priced separately with the exact constant, and an AM–GM-sharp matching upper bound is constructed;
* the minus branch is characterized by the single g exponent `s`.

Attribution is required (fix R3). The triage stays BARRIER-SCOPED and should be **merged** into that FRONTIER §6 line,
not given a new one.

**S3. Is the lower bound prefix-independent, as claimed?** Yes. It uses only the identity `w=M z` for the two endpoints
read from the cut, which is algebraic, and the seam repetition, which keeps both fans inside one period. A
higher-lift prefix only adds to the cost. I tried to break the seam argument with a period shorter than the fan. That
fails, because the fan string is alternating and the seam is `A|A` on f and `B⁻¹|B⁻¹` on original g.

**S4. Could the minus price be undercut by a return that is not routed through M?** The §2 claim says that any return
with normalized g exponent exactly `s` has f word starting `A^d B^j`, `j≥i+1`. I rederived this: the f interval forces
`u=d` from `1/z∈(2d−k/(2s), 2d)`, and then `j>s/k`. Retiming through M then uses EISEN §§8,10 geodesic realization
across the two ordered cuts. This is sound. It needs the f word to contain a B after `A^u`, which holds because pure
powers are excluded (EISEN §8). Say so (fix R5).

**S5. Uniformity of the upper bound.** The convergence to translation by `−β` is uniform, since `T≍p^{.035}d→∞` for all
pairs and all d. The limit set is finite: it depends on σ, on the parities of n and m, and on a fixed irrational β. The
interior witness and the sandwich clearance are therefore uniform. The marked-lattice clearance holds because
`ℤ²C_lim=ℤ²C_rat` would make `C_lim` rational up to scale, which is impossible since the entries 1 and β are not
commensurable. FREEFORM §12's order of choices is respected: first `J_*`, then ℒ, then θ and `r₀`. The reflected-anchor
final leg is not literally covered by FREEFORM §12's "any signed lifts of §11's strong anchors". GRADE's one-line
justification (reflection preserves rationality and compact clearance) is adequate, but it is a small extension of §12,
not a citation of it (fix N3).

**S6. The upper bound and the branch comparison depend entirely on FREEFORM (14).** Without it only the two lower bounds
remain, and no branch comparison follows. The label says this ("only for upper bounds and global comparisons"). Keep it
prominent, because (14) is internally reviewed only.

**S7. Labels and falsifiers.** The F1–F4 screens are appropriate. F1 is trivially passed, because nothing here forces
odd winding below the global minimum. F4 is correct: the through-cell minimum is neither the global nor the Fricke
minimum. Nothing in the note claims winding one, ES, or eventual ES.

## 4. Required fixes (by location)

* **R1 (§1 Statement).** Restate "p≡1 (8) prime, sufficiently large". It is in §0 but missing from §1, and §4 uses it:
  `x=(p−1)/4` must be even so that both X are odd. Without it, `2∣X/L` would violate the sieve condition.
* **R2 (§0 Result; §1 paragraph after (3)).** Say explicitly that the cheaper branch is minus iff `k<k′`, from
  `λ₊−λ₋=2(k−k′)`, so the reversal across a pair is automatic from the row swap. Lead the Result with the sharp
  two-branch price (3) at `≫p^.41` first-lift cells, not with the reversal.
* **R3 (§0 Label or new attribution line, and §3).** Credit FREEFORM §2 (2)–(3) and REDUCE §1 (2) for the
  corner-product, forced-fan lower-bound mechanism. State the increment (S2).
* **R4 (§1 or §2).** Add the compactness proof of M. The vertex images are `2v/k′`, `−k/(2d)`, `(k+2v)/(k′−2d)` and
  `−(k−2v)/(k′+2d)`; the last two hit `±1` exactly when `λ₋=0` or `λ₊=0`. Note that this is where `λ_σ>0`, i.e.
  `2v>|k−k′|`, enters. Also state the side conditions `2v<k` and `2d<k′` used in the sign analysis of `w`.
* **R5 (§2, interval display).** Note that `j≥1` because the f word is not a pure power, and that the displayed upper
  bound is a relaxation of `2u−1/(2j−1)<1/z<2u−1/(2j)`.
* **R6 (§0 Result/Scope).** The spectra "can be prescribed" only subject to `(R,S)=1`, `(RS,p−1)=1`, R and S odd and
  `RS≤p^{η/4}`. Add a clause. Also add to Scope: "asymptotic only; with `η≤10⁻⁴` the sieve is vacuous below
  `p≈3^{10⁴}`".
* **R7 (§1 branch definition).** Say explicitly what happens when the suffix from M has no f letter: the branch is plus,
  through the wrapped initial A. This is consistent with the lower bound, but it is implicit.
* **R8 (§0 Label).** Gloss ET Prop. 1.7 as `f_II(n)≪n^{2/5+o(1)}`. State that a Type II solution has exactly one
  p-free denominator, so at most `p^{.4+o(1)}` labels are removed.

**Nice to have.**
* **N1 (§5).** "Every allowed reserve choice" and "No supporting reserve combination is lost" are unclear; say "for every
  `d|L`".
* **N2 (§3).** Cite EISEN §8 for the forced first and last letters behind the seam argument.
* **N3 (§3).** Call the reflected-anchor endpoint "an extension of FREEFORM §12 by the same proof", not an instance of it.
* **N4 (Review line).** After the fixes, point the `Review:` line to this file, with its coverage pins from §1 above.

## 5. Triage recommendation

BARRIER-SCOPED, merged into the existing FRONTIER §6 z123 line "Midpoint, tilt and turn selection" (same root cause as
REDUCE §1 (2) and FREEFORM §2). Suggested clause: "`GRADE.md` §§1–4: at `≫p^.41` first-lift cells near `−I` the two
exits cost `(k+k′+2√p)/(4λ_σ)+O_ε(p^ε)` each, separated by `≍p^.020d²`, and their small divisor spectra can be
prescribed (upper bound rel. FREEFORM (14))." WAVES line only otherwise. **STATUS delta: none**, as the note proposes.

## Appendix A: `sym.py` (sympy; `timeout 120 uv run --offline --no-project --with sympy python sym.py`)
```python
import sympy as sp
k,kp,d,i,v,p,z,sig,x,h,a_,b_,W=sp.symbols('k kp d i v p z sigma x h a b W')
# B^s D A^d B^i = M with s=i k+v, p = k kp + 4 d v, t = d i, kp = 4t-1
pp = k*kp+4*d*v
s = i*k+v
Bs=sp.Matrix([[1,-2*s],[0,1]]); D=sp.diag(pp,1); Ad=sp.Matrix([[1,0],[2*d,1]]); Bi=sp.Matrix([[1,-2*i],[0,1]])
M=sp.Matrix([[-k,-2*v],[2*d,-kp]])
prod=(Bs*D*Ad*Bi).subs(kp,4*d*i-1)
print('matrix identity:', sp.simplify(prod-M.subs(kp,4*d*i-1)))
print('X = s d:', sp.simplify(((pp+k)/4 - s*d).subs(kp,4*d*i-1)))
for S in (1,-1):
    w=(k*z+2*v)/(kp-2*d*z)
    X=1/(S-z); Y=1/(w-S)
    a=k+2*S*d; b=kp-2*S*d; lam=2*v+2*d+S*(k-kp)
    zx=sp.solve(sp.Eq(x,1/(S-z)),z)[0]
    Yx=sp.simplify(Y.subs(z,zx))
    print('sigma',S,'(4) y-formula:', sp.simplify(Yx-(b*x+2*d)/(lam*x-a)), ' product-p:', sp.simplify((lam*x-a)*(lam*Yx-b)-pp))
# sharpness
T,lam,a,b,P=sp.symbols('T lam a b P',positive=True)
pv=(lam*T)**2
x0=a/lam+T; y0=b/lam+T
xx=x0+h; yy=(b*xx+(pv-a*b)/lam/1)/(lam*xx-a)  # 2d = (p-ab)/lam
print('sharp:', sp.simplify(xx+yy-(x0+y0+h**2/(T+h))))
# difference of prices
lp=2*v+2*d+(k-kp); lm=2*v+2*d-(k-kp); PP=sp.Symbol('PP')
print('diff:', sp.simplify(PP/(4*lp)-PP/(4*lm) - (-PP*(k-kp)/(2*lp*lm))))
# small rational test identity
j,l,a,b,dl=sp.symbols('j l a b delta')
X=(k*kp+4*W+k)/4
Bv=(j*k+dl*a)/b; D1=(l*k+dl*b*W)/a
expr=sp.expand(Bv*D1*a*b - X*a*b)   # should vanish under the identity
ident=(4*j*l-a*b)*k - (a*b*(kp+1-k)-4*dl*(j*b*W+l*a))
print('small-rational identity:', sp.simplify(sp.expand(4*expr/k).subs(dl**2,1) - ident))
# construction
C,t,xq=sp.symbols('C t xq')
u=C-t; E=4*u-1; Q=4*t-1; N=xq+C; pp2=4*xq+1
Wc=(pp2-E*Q)/4
print('W=N-4ut:', sp.simplify(Wc-(N-4*u*t)), ' alt:', sp.simplify(Wc-(N-C**2+(2*t-C)**2)))
print('X_E:', sp.simplify((pp2+E)/4-(N-t)), ' X_Q:', sp.simplify((pp2+Q)/4-(N-u)))
```

## Appendix B: `branch.py` (with `graph.py` = the graph section of the REVIEW_CURL_OPUS appendix; `ulimit -v 3000000; timeout 300 uv run --offline --no-project python branch.py 1697 39,43,1,5 43,39,1,5`)
```python
import sys, math, heapq
from graph import *
from collections import defaultdict
TP=2*math.pi
def run(p,rows):
    D,cells,edges=build(p)
    cs=set(cells); out=defaultdict(list)
    for e in edges: out[e[0]].append(e)
    print(f"p={p} cells={len(cells)}")
    # h from D
    h={D:0.0}; pq=[(0.0,0,D)]; c=0
    while pq:
        dd,_,M=heapq.heappop(pq)
        if dd>h.get(M,1e18)+1e-12: continue
        for e in out[M]:
            N=e[1]; nd=dd+delta(M,N)
            if nd<h.get(N,1e18)-1e-9: h[N]=nd; c+=1; heapq.heappush(pq,(nd,c,N))
    for (k,kp,d,v) in rows:
        M=((-k,-2*v),(2*d,-kp))
        assert -k*-kp-(-2*v)*(2*d)==p
        if M not in cs: print(" row",k,kp,d,"NOT A CELL"); continue
        th=polar(M)
        # continuation Dijkstra with phase: 0=no f-step yet
        res={}
        for br in ('A','B'):
            dist={(M,0):0.0}; pq=[(0.0,0,M,0)]; c=0; best=1e18
            while pq:
                dd,_,X,ph=heapq.heappop(pq)
                if dd>dist.get((X,ph),1e18)+1e-12: continue
                if X==D and dd>0:
                    if ph==1 or br=='A': best=min(best,dd)
                    continue
                for e in out[X]:
                    if ph==0 and e[2]=='f' and e[3]!=br: continue
                    nph=1 if (ph==1 or e[2]=='f') else 0
                    nd=dd+delta(X,e[1]); key=(e[1],nph)
                    if nd<dist.get(key,1e18)-1e-9: dist[key]=nd; c+=1; heapq.heappush(pq,(nd,c,e[1],nph))
            res[br]=(h[M]+best)/TP
        P=k+kp+2*math.sqrt(p)
        lam={s:2*v+2*d+s*(k-kp) for s in (1,-1)}
        print(f" row k={k} k'={kp} d={d} v={v}: h(M)/2pi={h[M]/TP:.4f} theta/2pi={th/TP:.4f} firstlift={abs(h[M]-th)<1e-6}")
        print(f"   plus : min winding={res['A']:.4f}  formula P/(4lam+)={P/(4*lam[1]):.3f}")
        print(f"   minus: min winding={res['B']:.4f}  formula P/(4lam-)={P/(4*lam[-1]):.3f}")
p=int(sys.argv[1]); rows=[tuple(map(int,r.split(','))) for r in sys.argv[2:]]
run(p,rows)
```

## S1 — delta recheck at `c514b6513` (supersedes `013406b08`)

Scope: `git diff 013406b08..c514b6513`. The diff touches only `notes/z124/GRADE.md` (+22/−20). This is a recheck of the
changed wording and proofs only. Everything unchanged keeps the coverage pins of §1 above.

**Final verdict on `c514b6513`: ACCEPT.** R1–R8 and N1–N4 are all addressed correctly. No new error was introduced.

| fix | where | check |
|---|---|---|
| R1 | §1, first sentence | `p≡1 (8)`, sufficiently large, now stated ✓ |
| R2 | §0 Result; §1 after (3) | Leads with the sharp prices (3). States `λ₊−λ₋=2(k−k′)`, so minus is cheaper iff `k<k′` and the reversal is automatic ✓ |
| R3 | §3, first paragraph | Credits REDUCE §1 (2) and FREEFORM §2 (2)–(3). The stated increment matches my S2 ✓ |
| R4 | §2, new paragraph | `2v<k`, `2d<k′`, `2v>\|k−k′\|` follow from (1) and `d≤H^(1/4)`. The vertex images are as I computed. `M(1)=1⇔λ₊=0` and `M(−1)=−1⇔λ₋=0` are rechecked. 0 and ∞ go to points that are not vertices. Compactness follows ✓ |
| R5 | §2 display | `j≥1` with reason (EISEN §8). The relaxation `2u−1≤2u−1/(2j−1)` is explicit ✓ |
| R6 | §0 Result and Scope | The R,S restrictions are in the Result. "Asymptotic only … `p≥3^10000`" is in the Scope ✓ |
| R7 | §1 branch definition | The wrapped A counts as `+` ✓ |
| R8 | Label; §4 | ET Prop. 1.7 is glossed as `f_II(n)≪n^{2/5+o(1)}`. The one-p-free-denominator count is in §4 ✓ |
| N1 | §5 | Reworded as "allowing every divisor of L in each slot" ✓ |
| N2 | §3 seam | `A\|A` and `B⁻¹\|B⁻¹`, citing EISEN §8 ✓ |
| N3 | §3 final leg | Now "extends FREEFORM §12 by the same proof" ✓ |
| N4 | §0 Review line | Points to this file at `46bb3a80b`, with pins ✓. My checks were §§1–4 line by line plus §5 by hand, which matches "§§1–5 by hand" |

**New proof text, rechecked line by line**
* **§4, `jl≪ab`.** The identity `abt=jlk+δ(jbW+la)` follows from `abX=(jk+δa)(lk+δbW)` and `X=kt+W` ✓.
  * For `δ=+1`, `jl≤abt/k` ✓.
  * For `δ=−1`, `lk−bW≥lk/2` because `bW≤HW=o(k)`, and `la≤jlk/4` because `a≤H`. So `abt≥jlk/4` ✓, and therefore
    `j,l≪H²` ✓.
* **§4, label uniqueness.** k′ lies in an interval of length `4p^.465/k<1` ✓.
* **§5, two-divisor criterion.**
  * The forward direction checks: `(u+w)/(hpX)=k/(pX)` ✓.
  * In the converse, `uw|pX` follows from `gcd(uw,u+w)=1`. The step `k|u+w` silently uses `gcd(k,pX)=1`. That holds
    because `gcd(k,X)|gcd(k,p)=1` with `k<p`. Optional: add these four words.
  * p-placement. After cancellation at most one of u,w contains p, since `p∤X`. With opposite placement, `p∤u+w` and
    hence `p∤h` ✓.
* **§5, height argument.** Now explicit in both sign cases ✓.
* **§5 Assessment.** It now correctly calls the deficit a restatement of a violation of (6) ✓. The "soluble or not"
  sentence is accurate, because the price gap uses no solubility input.
* **§3 next-g-letter test.** It is correct, and it is a cleaner justification of the exterior-exponent claim than the
  original §1 sentence. Optional nit: "there must still be a B (EISEN §8)" only says that the normalized g word is not a
  pure power. It is not needed for the dichotomy, which follows from the sign of `w`.
* **Scope.** The exterior-exponent assertion is now confined to the unrestricted minimizer at the shortest-prefix cut,
  and it is not asserted for the odd minimum. That is the correct scope.

**Triage** is unchanged: BARRIER-SCOPED, merged into the FRONTIER §6 z123 "Midpoint, tilt and turn selection" line.
STATUS delta: none.

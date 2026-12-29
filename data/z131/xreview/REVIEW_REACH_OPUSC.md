# Hostile review (Opus, Claude lab) of z131 REACH at `8db1013c0`

Reviewer: Opus 5.5 (cross-lab; author Astra). Object: `git show 8db1013c0:notes/z131/REACH.md`; the diff
`454061169..8db1013c0` touches only that note (+33 lines: one §0 "Separate result" line and new §4). No scripts or data in the diff.

**Verdict: ACCEPT-WITH-FIXES** (minor, form only). §4 inequality (8) is correct as stated; label "PROVED, elementary"
is right. No ES claim, no CLAIMED proof, no major flaw. Triage of REACH unchanged (NULL); §4 is a method tool → WAVES line only,
STATUS delta none.

## 1. Line-by-line check of §4 (the abstract Doob/Schur lemma)

Setup re-read: kernel K with positive Schur weights, row/column bounds H; Ω=∏Ω_r independent; for each edge e and r an
observation O_{e,r}(ω_r), blank off a hit set of probability ≤p_r; fixed-ω_r Schur bounds δ on hit edges; U_e any
1-bounded function of (O_{e,r})_r; operator Π_B T Π_B with T_e = K_e·(U_e−𝔼U_e) by multiplication. Each step checked:

* **Telescoping.** U−𝔼U=∑_r D_r for a finite index set; P_r D_r=0 since P_r𝔼(U|ω_{≤r})=𝔼(U|ω_{<r}). ✓
* **|D_r|≤2W_r.** With φ(ω_r)=𝔼(U|ω_{<r},ω_r): φ is constant (=φ₀) off the hit because U sees ω_r only through O_{e,r}.
  Off hit D_r=π_hφ₀−∫_{hit}φ, so |D_r|≤2π_h≤2p_r; on hit |D_r|≤2. ✓ (Uses that U depends on ω only through *this edge's*
  observations — stated.)
* **Three-term split.** E[D_r·P_rf·overline(P_rg)]=0 because P_rf·P_rg is ω_r-free and P_rD_r=0. No ordering needed. ✓
* **First pairing.** Cauchy with |K|W_r and ratios b_y/a_x vs a_x/b_y. Input side: for fixed x,r,ω, ∑_y|K|(b_y/a_x)(1_hit+p_r)≤δ+Hp_r
  (column bound + fixed-ω_r active column bound), then ∑_r‖Q_rf‖²=∑_S|S|‖f_S‖²≤B‖f‖² (needs deg f≤B). ✓ Output side:
  𝔼[1_hit|g|²]≤2p_r‖P_rg‖²+2‖Q_rg‖² (P_rg independent of the hit), plus p_r‖g‖², row bound H ⇒ H(3P+2B)‖g‖². ✓
* **Second pairing.** Output side uses the active row bound: (δ+Hp_*)B‖g‖²; input side 𝔼[W_r|P_rf|²]≤2p_r‖P_rf‖² ⇒ 2HP‖f‖². ✓
* **Constant.** Total ≤2√((δ+Hp_*)B)·√H·(√(3P+2B)+√(2P)) ≤2(√3+√2)√((δ+Hp_*)B·H(P+B)) ≈6.29·(…) ≤ 8·(…). ✓
* Both-sided compression is genuinely used (∑‖Q_rg‖²≤B‖g‖² on the output side); one-sided compression would not suffice. Stated. ✓
* Corollary "H,B=L^{o(1)}, P=O(w), δ+p_*≤L^{−A} ⇒ saving L^{−A/2+o(1)}": δ+Hp_*≤L^{−A+o(1)}, B·H(P+B)=L^{o(1)}. ✓ "Saving"
  is relative to the trivial Schur bound H; K must be ω-independent ("deterministic"), as stated.

**Numerical falsifier (replayable, appendix).** Random small instances (2–4 coordinates, |Ω_r|≤4, ≤3×3 kernels, random hit sets,
random unimodular/±1 U of the observations, a=b=1, exact Hoeffding projector, exact δ,H): 160 instances, seeds 1 and 7, **no
violation**; max ‖ΠTΠ‖/bound(8) = 0.105. (Sanity only; the bound is loose by design.) <1 s, <200 MB.

Novelty/priority: a standard martingale-difference + weighted Schur argument (Efron–Stein flavour). No novelty is claimed;
none should be.

## 2. Applicability limits to INTERSECT (`23d29bcd8`) and SIDESTEP (H)

REACH §4 says only that it "concerns a possible proof of" SIDESTEP (H) and "does not dispose of degree truncation or estimate
uncentered means". My assessment, beyond what the note says:

1. **Where it fits (plausible, not fully checked).** INTERSECT §4.1 (clean old sector, fixed old excited set, old matrix scalar ⊗ identity,
   new variables g_r∈SL₂(𝔽_r) independent, per-edge observation = pair of mark outcomes, hit prob ≤12/r) matches the hypotheses with
   U=F(t)F(t′), δ≪2^K·6(1/r+Y^{−.1}) from INTERSECT (5) at |J₁|=1, H=O(2^K), P≤24w, B=⌈10⁸Rw⌉=L^{o(1)}. It would give the
   centered part of ‖ΠAΠ‖≤L^{−5·10⁸+o(1)}, replacing subset inversion (6), the loop operators and (7) — a real simplification of
   §4.1. The mean part is still INTERSECT (4). I did not re-verify the Hughes frame/Schur-weight structure (7.1)/(4.2); REACH
   does not claim this application, so no fix is required.
2. **What it does not touch.** INTERSECT §4.2 (degree truncation along words) and §5 (arithmetic transfer, cost O(B log max 𝓛))
   are untouched; the lemma's √B dependence does not relax the length-floor obstacle of SIDESTEP §4 bullet 2.
3. **δ fails for vertex-determined hits — the classes SIDESTEP needs.** In INTERSECT (3), t=P₁Q₂/(Db), t′=Q₁P₂/(Da). A mark at
   C=0 is hit by *every* edge out of an input with Q₁≡0 (t′≡0) or into an output with P₁≡0; for fixed g_r those columns/rows have
   active Schur sum ≍H, so δ≍H and (8) saves nothing. The class C=−ν instead breaks the mean estimate (4) (simultaneous hits
   for all b), which is outside the lemma. These are exactly the n-hit classes `0,−(u−s)` of SIDESTEP §4 bullet 1. Such hits
   would have to be absorbed into vertex coefficients, which is where SIDESTEP §4 bullet 3 (coefficients reading c-hits) bites.
4. **Model freedom ≠ arithmetic freedom.** (8) allows f,g∈L²(Ω) of degree ≤B depending on the model variables. That does not
   license arithmetic coefficients α,β,γ depending on observed hit lists (INTERSECT "Limit"; SIDESTEP §4 bullet 3).

So the lemma is a correct, cleaner local norm bound for non-degenerate marks; it does not address any of the three listed
obstacles to (H). The note's own caveats are accurate but understate point 3.

## 3. Rest of the note (not in the diff)

§§0–3 are unchanged from `454061169`. Hand-checked only the numerics: 𝒟(2)=2ℓ−1=.386294, +.004 ⇒ .390294 ✓; 𝒟(.2)=.478>.47 ✓;
tℓ−1≤𝒟(t) (equality t=2) and 2(tℓ−1)≤𝒟(t)+1 (equality t=4) ✓; I>1.80⇒I−Δ≥(I−1)/2>.40 ✓; Δ≤1.40 at I≤1.80 ✓;
min_v 𝒟(v)+vℓ=.5 at v=.5 ✓, .9ℓ=.6238>.62 ✓, (3)⇒(2) for both v≤.9 (−I−.4169) and v>.9 ✓; X L^{−.3903}≫X L^{−.399} and
X L^{−.3903−1.40}≥X L^{−1.80} ✓; N′L^{−.686}≤2XL^{−.006}<XL^{−.005} ✓. **Not checked:** the MESH §4 moment adaptation behind (6),
the multiplicity discards, COVER transfer, MANY input (A), (B) itself, CHARGE minimality, Hughes internals.

## 4. Required fixes (by location)

* **§0 Review line:** "none" → cite this file (and any other reviews of `454061169`).
* **§0 "Separate result":** "at bounded register degree" → "at register degree ≤B (B may be L^{o(1)}); the bound is (8)". The
  proof and corollary use growing B; "bounded" misdescribes it.

Recommended (not blocking):
* §4, after "not their means over arithmetic graphs": add that δ fails (δ≍H) for vertex-determined hits, e.g. marks at 0 in INTERSECT (3),
  and that the C=−ν class breaks the mean, so §4 does not remove SIDESTEP §4 bullets 1–3; and that the model freedom of f,g does not transfer
  to arithmetic coefficients.
* §4: the constant 8 can be stated as 2(√3+√2); call the decomposition Hoeffding/Efron–Stein for readers.

## Appendix: falsifier script (run in `mktemp -d`, `ulimit -v 2000000`, `uv run --offline --no-project --with numpy python schur.py SEED 80`)

```python
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]))
def run(n,q,nx,ny,B,hitsz,dens):
    N=q**n; grid=np.array(list(itertools.product(range(q),repeat=n)))
    Pm=np.full((q,q),1/q); Qm=np.eye(q)-Pm; Pi=np.zeros((N,N))
    for S in itertools.product([0,1],repeat=n):
        if sum(S)<=B:
            M=np.array([[1.0]])
            for s in S: M=np.kron(M,Qm if s else Pm)
            Pi+=M
    K=(rng.random((ny,nx))<dens)*rng.standard_normal((ny,nx)); T=np.zeros((ny*N,nx*N),complex); hits={}
    for y in range(ny):
        for x in range(nx):
            if K[y,x]==0: continue
            hs=[rng.choice(q,size=hitsz[r],replace=False) for r in range(n)]; hits[(y,x)]=hs
            obs=np.stack([np.where(np.isin(grid[:,r],hs[r]),grid[:,r],-1) for r in range(n)],1); keys={}; U=np.empty(N,complex)
            for i,o in enumerate(map(tuple,obs)):
                if o not in keys: keys[o]=np.exp(2j*np.pi*rng.random()) if rng.random()<.7 else rng.choice([-1,1])
                U[i]=keys[o]
            T[y*N:(y+1)*N,x*N:(x+1)*N]=K[y,x]*np.diag(U-U.mean())
    nrm=np.linalg.norm(np.kron(np.eye(ny),Pi)@T@np.kron(np.eye(nx),Pi),2)
    A=np.abs(K); H=max(A.sum(1).max(),A.sum(0).max()); pr=[hitsz[r]/q for r in range(n)]; dl=0
    for r in range(n):
        for v in range(q):
            Ah=np.zeros_like(A)
            for (y,x),hs in hits.items():
                if v in hs[r]: Ah[y,x]=A[y,x]
            dl=max(dl,Ah.sum(1).max(),Ah.sum(0).max())
    return nrm, 8*np.sqrt((dl+H*max(pr))*B*H*(sum(pr)+B))
worst=0
for t in range(int(sys.argv[2])):
    n=rng.integers(2,5); q=rng.integers(2,5); B=int(rng.integers(1,n+1)); hz=[int(rng.integers(1,q+1)) for _ in range(n)]
    nrm,bd=run(n,q,int(rng.integers(1,4)),int(rng.integers(1,4)),B,hz,rng.uniform(.3,1))
    if bd>0: worst=max(worst,nrm/bd)
    if bd>0 and nrm>bd: print("VIOLATION",n,q,B,hz,nrm,bd)
print("max norm/bound",worst)
```
Output: seed 1 → 0.1053, seed 7 → 0.0612, no violations.

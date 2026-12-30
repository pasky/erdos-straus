# Hostile cross-lab review of z133 CROSS (Opus) — `notes/z133/CROSS.md` at `537222aa2`

Reviewer: Claude Opus (cross-lab vs Astra author). Read via `git show 537222aa2:notes/z133/CROSS.md`; the diff
`64dabdfcc..537222aa2` touches only that note (no scripts or data). Inputs consulted at `537222aa2`: HUB §§0–2, §5,
CHARGE §§0–1, §3 head, FREE §0–§1, CRTWIND §0–§1.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. §§1–2 are correct line by line (every identity
re-derived by hand and replayed). One application statement is inaccurate (third lift's `G,d,S` ranges, fix A) but the
§0 bounds survive because (3) is monotone in S. Remaining fixes are precision/notation.

Triage agreed: BARRIER-SCOPED, but **merge** into the existing FREE "cofactor recycling" FRONTIER §6 line (same root
cause, same triage tag in FREE §0); no new line, no STATUS change. WAVES line only otherwise.

## 1. Line-by-line check

### §1 interface
* (1): with `x=Gdv, u=dy`, `d=(u,x/G)` forces `(v,y)=1` (gcd of `dy,dv` is d). `p≡4x (k)`, `(k,x)|(k,p)=1`, so
  `k|p+4Gu² ⇔ k|4Gd(v+dy²) ⇔ k|v+S`. `nv=4Gdhv−v=h(p+k)−v=hp+S` ✓. Also `nk=4Gd(v+S)−k=p+4Gu²`, so n is the label
  (HUB's m / n_s) — worth one sentence in the note.
* **h is not the debt here** (debt is y); in the cited CHARGE §1 and FREE §1, h *is* the debt. See fix D.
* (2): `u=iz`, `X/F=ib`, `(b,z)=1` ⇒ credit `F·(iz,ib)=Fi` ✓. `q|b(1+4Fi²z²)` and `4X≡p (q)`, `(q,X)=1` ⇒ `q|b+piz²` ✓.
  `q(iz²+j)=iz²·4X+b=bqL` ✓; `q(pL+1)=4X+4pFi²z²=4Fi·qj` ✓.
* z=1 triple: `(p(i+j)+b)/(pFijb)=b(pL+1)/(pFijb)=4/p` ✓. Converse ✓ (`qL=4Fi(i+j)−pL=4Fi²+1`).
* Orientation of any Type I payment: `pD(X+Z)=(4D−1)XZ`, `p∤XZ` ⇒ `4D=pL+1`, `L≡3 (4)`; `X≤2D/L=p/2+1/(2L)`, p odd,
  L≥3 ⇒ `X≤(p−1)/2` ✓; `X>p/4` from `1/X<4/p` (needed for `q>0`; unstated). `D(i+j)=Lcij`, `(i+j,ij)=1` ⇒ `ij|D` ✓.
  **Unstated step:** `X=Fib` with `i+j=bL` needs `L|i+j`, which follows from `(L,D)=1` (as `4D−pL=1`). Fix E.
* CRTWIND remark: `qL−1=4Fi²` holds only at z=1 (in general `4Fi²z²`); context is z=1 but say so. Fix E.

### §2 overlap bound
* `B=(v,b)=(A,b)` since `b|X` ✓. `hq≠S`: `y|Fi|X`, `(q,X)=1` ⇒ `(q,y)=1`; `(h,y)=1` from `kh=v+dy²`, `(v,y)=1`;
  `hq=dy²` would force `y²|q`, impossible for `y>1` ✓.
* `A|hq−S`: `hp≡−S (v)` from `nv=hp+S`; `p≡−q (A)` from `A|X`, `4X=p+q` ⇒ `hq≡S (A)` ✓.
* Case `hq<S`: `A≤S<hp` ⇒ both parts of (3) ✓ (`S³<h³p³≤8h³p⁴z⁴`).
* Case `hq>S`: `Fb²qL=Fb²+4X²z²≤5X²z²<2p²z²` ✓ (uses `Fb²≤X²`, `X<p/2`). `rAFb²L<hqFb²L≤2hp²z²` and
  `B³≤Ab²≤rAFb²L` ✓ (the middle inequality is left implicit).
* `R|Fi`: **true, but the given reason ("use the other orientation in (2)") is not an argument.** Correct proof: at a
  prime ℓ with `a=v_ℓ(v), β=v_ℓ(b), c=v_ℓ(Fi)`, `v_ℓ(R)=min(a,β+c)−min(a,β)`, which is 0 if `a≤β` and `min(a−β,c)≤c`
  otherwise. Fix B.
* `R|pL+1=4Fij`, `R|v|hp+S` ⇒ `R|L(hp+S)−h(pL+1)=SL−h` ✓; `Z≥1` uses `S>h` ✓.
* (4): substituting `A=BR, Fi=IR, L=(RZ+h)/S` into `(S+rA)L=h(1+4Fi²z²)`, multiplying by SF and dividing by R gives
  `FSZ+FrBRZ+FrBh=4hSI²Rz²`, i.e. (4) exactly ✓. RHS>0 ⇒ bracket ≥1 ⇒ `R≤F(SZ+rhB)` ⇒ `A≤FB(SZ+rhB)` ✓.
* `rFBZ≤rFB²SL/A≤U` using `rFL≤2hp²z²/(Ab²)`, `B≤b` ✓. `FBSZ≤SU` (r≥1) ✓; `rhFB²≤h(rFB)²≤hU²` (uses `Z≥1` so
  `rFB≤U`; unstated) ✓. `U≥S ⇔ A²≤2hp²z²`, true as `A≤X<p/2` ✓. Hence `A≤2hU²=8h³S²p⁴z⁴/A⁴` ✓.
* Remark: q=k is not excluded by the proof ("any other" is unnecessary). There `A=v`, so (3) says a covering Type I lift
  *at the old level itself* has `z≥p^{.1125−o(1)}` at HUB inputs — a consistent sharpening of HUB's lock (debt ≥ y), not
  a contradiction. The toy replay includes q=k.

### Application (HUB inputs) — exponents re-derived
* Second lift (HUB §1 k₁: `G=g, u=(H/g)b`): `x/G=(H/g)V`, `(V,b)=1` ⇒ `d=H/g`, credit H, `y=b`, `v=V`; `n=m=4H−1` ⇒ `h=1`.
  `G=g≈L^α=p^{o(1)}`, `d,y=p^{.05+o(1)}`, `v=p^{.95+o(1)}`, `S=(H/g)b²=p^{.15+o(1)}` ✓.
* **Third lift (HUB §5: `G=e, u=(bs/e)c`) does not satisfy the stated ranges.** e is any squarefree product of M′ primes
  of b with `e≥H₀=exp(w^{3/2})`; it may be as large as `b≈p^{.05}`. Then `G=e∈[H₀,2X]` (not `p^{o(1)}`), `d=bs/e` can be
  as small as `s=L^σ`, and `S=(bs/e)c²∈[p^{.10+o(1)},p^{.15+o(1)}]`. h=1, `y=c=p^{.05+o(1)}`, `v≈p/(4bs)=p^{.95+o(1)}` ✓.
  Since (3)'s right sides increase with S and only `S>h`, `y>1` are needed, **the §0 bounds still hold** (and are stronger
  for large e). Fix A.
* Exponents: z=1: `A≤(8S²p⁴)^{1/5}=p^{(.30+4)/5}=p^{.86}` ✓; `B≤max(S,(2p²)^{1/3})=p^{2/3}` ✓. `z≤y=p^{.05}`:
  `A≤p^{(.30+4+.20)/5}=p^{.90}`, `B≤p^{(2+.10)/3}=p^{.70}` ✓. Against trivial `A,B≤min(v,X)<p/2`; v≈p^{.95}.
* Corollaries: `b=v` ⇒ `B=v≈p^{.95}>p^{.70}` ✓; `v|Fi` ⇒ `A≥v>p^{.90}` ✓; `pGdh` equal to the p-divisible denominator
  `pFij` ⇒ `4Gdh=pL+1` ⇒ `p|n`, impossible as `n≈p^{.05}<p` ✓ (holds for equality only — fix F).

## 2. Independent replay (toy scale)
Script (in `mktemp -d`, uv, `ulimit -v 2000000`, 17 s, one process): all primes `p≡1 (4)`, `5≤p<200`, all direct k, all
`G|x`, `1≤u≤k` (and separately `p<120`, `u≤2k`), both types. Checked: (1) and `nk=p+4Gu²`; (2) including `(b,z)=1`; the
z=1 ES identity; for every pair (Type II lift with `S>h, y>1`) × (Type I lift with `y|Fi` or `hq≠S`): `A|hq−S`,
`B=(A,b)`, `R|Fi`, `R|SL−h`, (4) and positivity of its bracket, and both bounds (3). **278,402 pairs (u≤k run;
199,528 in the u≤2k run), 0 violations, 0 identity failures**; split `hq<S`/`hq>S` 135,538/142,864. Max of
`log A⁵/log(8h³S²p⁴z⁴)` = .73, of `log B³/log max(...)` = .74 (bounds not tight at toy scale). Separately 170 ES
solutions `4/p=1/X+1/Z+1/(pD)`, `p∤XZ`, `X≤Z` (enumeration bounded by `Z≤4pX`, so not exhaustive) all decomposed per
§1 with `X<p/2`, `L|i+j`, `X=Fib`, `q|1+4Fi²`.

Not checked: asymptotic-scale instances (HUB inputs are not toy-realizable), HUB/CHARGE themselves or their analytic
inputs, exhaustiveness of the payment enumeration, priority, sharpness of .86/.90/2/3/.70.

## 3. Labels, scope, falsifiers
* Label "PROVED elementary" is right for §§1–2 and for the application read as "for every input lift with these
  parameters". The *existence* of such inputs is HUB's (rel. GRH etc.); the note says "not a population lower bound",
  acceptable; better to say explicitly that the application is a universally quantified implication. 
* Scope statements are accurate; "no claim about the other, possibly nondirect, denominator" is appropriate (`(v,Fjb)`
  is not bounded).
* §0 "covering the preceding debt" is orientation-dependent (credit Fi of the direct orientation). A payment whose
  coverage is only via Fj is still bounded whenever `q≠S` (h=1); fix C.
* Screens F1–F4: formal for an upper-bound result; no false positive claims. Fine.
* Value: modest — improves the trivial `A<p/2` to `p^{.86}` and rules out wholesale reuse of v; it explicitly does not
  limit small-A routes. Not a STATUS item.

## 4. Required fixes
* **A (Application para).** Replace "`G=p^o(1)`, `d,y=p^(.05+o(1))`, `S=p^(.15+o(1))`" by per-lift data: HUB §1 k₁
  (`G=g`, `d=H/g`, `y=b`, `S=p^{.15+o(1)}`) and HUB §5 (`G=e∈[H₀,2X]`, `d=bs/e`, `y=c`, `S∈[p^{.10},p^{.15}]p^{o(1)}`);
  add "(3) is increasing in S". Name the two lifts explicitly instead of "second or third displayed".
* **B (§2, R|Fi).** Replace "use the other orientation in (2): R|Fi" by the valuation argument above.
* **C (§0 Result/§2 hypothesis).** Define "covering" as `y|Fi` for the direct orientation and state the actual
  hypothesis: any Type I lift at a direct q with `hq≠S` (at HUB inputs, `q≠S`).
* **D (notation).** Warn that h here is `(v+S)/k`, not CHARGE/FREE's debt; X, L, Z, B clash with HUB's `X=p^.05`,
  `L=log p`, Z, B (and Z also names a denominator in §1). Rename or add a notation line.
* **E (small gaps).** State `(L,D)=1 ⇒ L|i+j`; `X>p/4`; `B³≤Ab²`; `rFB≤U` from `Z≥1`; "`qL−1=4Fi²` at z=1".
* **F (Application last lines).** "carrying pGdh" = equality with `pFij`; divisibility not covered. "Strict debt drop …
  costs a power": state the numbers `A≤p^{.90}, B≤p^{.70}` there.
* **G (§0 Review/Triage).** Record this review; triage BARRIER-SCOPED merged into FREE's cofactor-recycling FRONTIER §6
  line.

# REVIEW_LANDING — single independent hostile audit (z111)

## FINAL VERDICT: **ACCEPT** — final author pin `9af810d1621acfbd2c4b512925a649b79556087a`
The scope is exactly that of the note §0: a necessary test at a *hypothetical* all-squares prime P, PROVED relative to z83 U,
z110 SECTION §§1–6 and QUAD §§3–4, and classical inputs. It does not show that P cannot exist, does not decide IE₁ and says
nothing about ES. Triage BARRIER-SCOPED and "STATUS delta: none" are appropriate, with no unqualified promotion.
The initial pin `dbb311b1c351342e52a10c0d407bcb01607f1dbf` got REVISE (minor); see the audit below. The final pin closes every item:
* **R1 closed.** §3 now derives `a₂+1∈ℤ_{>0}` from SECTION §6 (m=k≠0, second variable 1, sign of `a+√P>0`) and `d²=k+1`
  from `P₂=1` (QUAD §§3–4). QUAD §15 has been dropped from the inputs, so §3 no longer depends on (F). I checked this derivation.
* **R2 closed.** The real place is now argued inline: choose a real-algebraic point in the same semialgebraic component. Over ℝ
  the identity component is divisible, so the Kummer class depends only on the component, and for each fixed level this
  transfers to the real closure by Tarski, because the components are definable over the real algebraic numbers. This is
  correct. The Nullstellensatz height bound is now argued inline: c·(coordinate)^N is an integral combination of the two
  degree-m² forms, so the gcd at primitive inputs divides c, which gives `H(V)^{m²}≤C_m H(·)`. This is correct and valid in an
  ordered GCD ring. FREY is now only a "compare" pointer with an explicit SHA `b4520216e5f79cd004305206146b650d58518a49`, which
  exists in the repo. Per the director, FREY was accepted by two other auditors and I did not re-audit it. LANDING no longer
  needs it as an input.
* **N1–N3 closed.** §0 now states the hypothesis as "`E(ℚ)` and `Sha(E/ℚ)[2^∞]` finite". The §1 Theorem specifies the real-closure
  representative at infinity. §4 explains why 821 is a bad prime of the first curve.
* **Diff check.** The diff from `dbb311b1` to `9af810d1` touches only `notes/z111/LANDING.md`: 7 lines changed, all of them in the
  passages above. `scripts/z111_landing.py` is byte-identical (`cmp`). The same-engine replay on the final pin exits 0 and
  prints the same tables. The independent coverage below applies unchanged.
* **Remaining limitations.** These are unchanged. §§1–3 are pen-and-paper, replayed by hand. I took the z110 U-inputs as
  reviewed and did not re-audit them.

---
*Audit of the initial pin (kept for the record):*

Reviewer: Claude (Opus), cross-lab to the Astra author. Report only; no edits to the author note.
**Reviewed author pin:** `dbb311b1c351342e52a10c0d407bcb01607f1dbf` (branch `campaign/z111-landing`), files
`notes/z111/LANDING.md`, `scripts/z111_landing.py` (the only files in the pin's diff against `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`).
Inputs consulted: z110 `SECTION.md` §§1,5,6 and `QUAD.md` §15 on main at `0421c518d`. No other reviews, no suspended work read.

## Verdict
**REVISE (minor) — no mathematical error found; ACCEPT once R1–R2 below are fixed.** Scope as stated in the note §0
("necessary test, not a contradiction"; no claim that P exists; nothing about ES) is correct and is not inflated.
Triage BARRIER-SCOPED and "STATUS delta: none" are appropriate. Nothing here is CLAIMED-level.

## Required fixes
* **R1 (citation makes §3 formally conditional).** §3 obtains `a₂=d∈ℤ_{≥0}`, `d²=k+1` "by QUAD §15 applied to a". On main,
  QUAD §15 consequence 1 asserts this for a general ordinary norm m **under (F)** (only `m=±2^j` is (F)-free). LANDING does not
  assume (F). The fact is nevertheless unconditional from SECTION §6 (which is in the declared inputs): with `x=a, y=1, m=k`,
  `b₊=a₂+1∈ℤ` with sign of `a+√P>0`; and `a₂²−P₂=k` with `P₂=1` (QUAD §§3–4) gives `a₂²=k+1`, so `a₂=d≥0`. Replace the pointer by
  this two-line derivation from SECTION §6; otherwise the "PROVED rel. inputs" label of §3 silently imports (F).
* **R2 (off-main input).** §1 (real place) and §2 (lower height bound for `[m]`) point to "z111 FREY §§2–3", which is not on main at
  `0421c518d` nor in this pin (it lives on `campaign/z111-frey`). LANE requires reviewed main inputs. Both uses are classical and
  short; replace with (a) Tarski transfer between the chosen real closure F and ℝ for "class lies in the Kummer image" (A, its
  2^r-torsion and the torsors are defined over real algebraic numbers), and (b) the standard Nullstellensatz/resultant bound
  `H(φ(x)) ≥ c_φ H(x)^{deg φ}` for a morphism of ℙ¹ with ordinary integral coefficients (Hindry–Silverman Thm B.2.5 / Silverman
  AEC VIII.5.6), whose proof is a polynomial identity and transfers verbatim to an ordered GCD ring. Or pin a reviewed FREY SHA.

## Recommended (non-blocking)
* N1. §0 says "under a rank-zero hypothesis"; the actual hypothesis of §3 is `E(ℚ)` finite **and** `Sha(E/ℚ)[2^∞]` finite. Say so.
* N2. §1 Theorem "for all v": at v=∞ the specialization lies in `A(F)`, F the chosen real closure, not `A(ℝ)`; state this.
* N3. §4: mod 821 is used on the **first** curve too (classes 2,10). This is legitimate because 821 | `A²−4B=16(b²−k)` is a bad
  prime of E; say so, since the displayed support is only "divisors of B".

## What was checked (hostile)
**§1.** Checked against SECTION §§1,5,6: π₁(X)(2)=s(G)*⟨τ⟩ with matching at all ordinary places incl. ∞ up to N-conjugation; G
acts on `A[2^r]` through Gal(ℚ_S(2)/ℚ) because the image on A[2] is a 2-group and `ker(GL(A[2^r])→GL(A[2]))` is a 2-group; the
multiplication torsor has 2-group monodromy over X after taking the core (so the class lives on the open subgroup of Π for Y,
not merely on π₁(Y)); conjugators in N act trivially on coefficients; a conjugator moving the sheet is absorbed by transporting
the sheet, as in SECTION §6. Passage Sel→`A(ℚ)⊗ℤ₂` under finite Sha[2^∞] and the single T from the inverse limit: correct.
`⋂2^r E(ℚ₂)` = prime-to-2 torsion: correct. No gap found beyond N2.
**§2.** Kummer injection `E_P(K)/2 ↪ Hom(Π,𝔽₂²)` (abelian scheme over X after inverting hP and the discriminant); free product ⇒
a hom is determined by its restriction to s(G) (≤4 values, Selmer by §1 via the untwisting ψ, which is the identity on 2-torsion)
and τ (≤4): ≤16. T injects mod 2: verified the argument (an order-4 half would be torsion in `E(K(√P))`, hence rational since K
is regular over ℚ and `v_P(cP)` is odd; then σ-anti-invariance forces order ≤2). Note this correctly covers E with rational
ℤ/4 torsion. Filtration argument `|G/(2^rG+T)| ≤ 4^r` (each layer is a quotient of `G/(2G+T)` because T is 2-torsion): correct.
`P | bF(a,b)` with nonzero quotient ⇒ `H(Q) ≥ (P/C)^{1/4}` for Q∉T: correct. Kummer x-only law: identities verified
(142 exact rational instances, `formulas.py`) and the common-zero exclusion (needs b≠0 and a²≠4b, i.e. nonsingularity):
correct. Degenerate case u=v (Q₁=−Q₂) handled by the linear equation. `m²>16D`, least power of 2 gives `m²≤64D`, ≤4 points per
coset ⇒ ≤256D: correct.
**§3.** Point `X=2(a+t), Y=2xX` lies on E (hand-checked; reduces to `t²−a²+k=0`). Specialization `(2(d+1),4x₂(d+1))`,
`Y²=4αX²`, doubling abscissa `1/α` (verified symbolically by hand and exactly for 1,100+ (d,b) pairs). Formal-group no-torsion for
`e≤2<q−1`, q≥5, valid without good reduction on the integral model. `α∈ℤ₂^{×2}` ⇒ `α=4^i·3^{2j}` square ⇒ point rational ⇒
integral torsion abscissa (Nagell–Lutz-type with a1=a3=0; 2-torsion abscissas integral as roots of a monic cubic) ⇒ α=1 ⇒ next
doubling `(1−4k)²/(4(1+4b+4k))` not 2-integral, contradiction. Hence α=0, `x₂=0`, `b=−d≤0`, `k=b²−1`. Correct (modulo R1).
**§4.** Isogenous model `(−2b,b²−k)` (scaling by 4 of the standard `(−2A,A²−4B)`); `b²−k=66455024=2⁴·821·5059`; residual
discriminants `16(b²−k)` and `4k=320` nonsquares ⇒ `E(ℚ)[2]`, `E′(ℚ)[2]` of order 2; sequence bound `|Sel₂(E)|≤2·2/2=2` ⇒ rank 0,
`Sha[2]=0` ⇒ `Sha[2^∞]=0`. Correct.

## Coverage
* **Same-engine replay** (author script, unmodified copy of the pin's file):
  `(ulimit -v 450000; timeout 12 uv run --offline --no-project python -B scripts/z111_landing.py)` → exit 0, left `{1,5}` and
  `{1,4153439}` as asserted.
* **Independent engine** (reviewer-written, different algorithm: exact Hensel-tree decision of local solubility of
  `w²=cu⁴+Au²v²+(B/c)v⁴` at every place 2,5,821,5059 and ∞ for both curves, both unit charts; not mod-m enumeration). Result:
  locally soluble everywhere exactly for c∈{1,5} (curve (32608,320)) and c∈{1,4153439} (curve (−16304,66455024)); no undetermined
  branch at depth 14. This confirms both isogeny Selmer groups have order exactly 2, hence `|Sel₂(E/ℚ)|=2` for b=8152, k=80.
  (A first run that only tested places dividing B wrongly admitted c=2,10 for curve 1 — reviewer error, fixed by testing all bad
  places; this is the source of N3.) Script `RLANDING-scratch/indep.py` sha256 `3ee3942c…638263c`, reproduced in the appendix.
* **Not machine-checked:** §§1–3 are pen-and-paper; replayed by hand above. The U-model inputs (SECTION, QUAD) were taken as
  reviewed in z110, not re-audited.

## Why this is not ES, and what remains
It constrains a *hypothetical* all-squares prime P (a necessary test): a fixed rank-0 curve family forces `x₂=0`, and twists
have ≤256D points of height ≤P^D. It does not show P cannot exist, does not decide IE₁, and gives no Egyptian-fraction
consequence (F2). To move the problem one would need a family where the forced profile (`x₂=0, k=b²−1`) is itself
contradicted, or a rank-0 input that must apply to every candidate P.

## Appendix: independent engine
```python
# Independent local-solubility decision (Hensel tree), not mod-m enumeration.
import sys
def vp(x,p):
    if x==0: return 10**9
    e=0
    while x%p==0: x//=p; e+=1
    return e
def sq_status(val,n,p):
    # val known mod p^n; return True/False if square status in Q_p determined for all lifts, else None
    e=vp(val % p**n, p) if val % p**n else n
    if e>=n: return None
    if e%2: return False
    u=(val//p**e)
    need = 3 if p==2 else 1
    if e+need>n: return None
    if p==2: return u%8==1
    return pow(u%p,(p-1)//2,p)==1
def soluble_p(F,p,maxdepth=14):
    # primitive pairs: charts (x,1) and (1,p*y)
    stack=[]
    for x in range(p): stack.append(((x,1),(1,0),1))   # u=x+p*t, v=1
    for y in range(p):
        if y%p==0: stack.append(((1,y),(0,1),1))      # u=1, v in pZ
    while stack:
        (u,v),dirv,n=stack.pop()
        s=sq_status(F(u,v),n,p)
        if s is True: return True
        if s is False: continue
        if n>=maxdepth: return 'undet'
        for j in range(p):
            uu=u+dirv[0]*j*p**n; vv=v+dirv[1]*j*p**n
            stack.append(((uu,vv),dirv,n+1))
    return False
def real_sol(c,A,Bc):
    # does c u^4 + A u^2 v^2 + Bc v^4 take a value >=0 at nonzero real point? check positivity via sampling+roots
    if c>0 or Bc>0: return True
    # both negative: max of c s^2 + A s + Bc over s>=0
    if A<=0: return False
    s=A/(-2*c); return c*s*s+A*s+Bc>=0
def run(A,B,primes):
    res={}
    ds={1,-1}
    for p in primes: ds|={p*d for d in ds}
    for c in sorted(ds):
        Bc=B//c
        F=lambda u,v,c=c,Bc=Bc: c*u**4+A*u*u*v*v+Bc*v**4
        ok=real_sol(c,A,Bc)
        st=[ok]
        for p in primes:
            if not ok: break
            r=soluble_p(F,p); st.append((p,r))
            if r is not True: ok=False if r is False else 'undet'
        res[c]=ok
    return res
b,k=8152,80
assert b*b-k==2**4*821*5059
r1=run(4*b,4*k,[2,5]); r2=run(-2*b,b*b-k,[2,821,5059])
print({c for c,o in r1.items() if o is True},{c:o for c,o in r1.items() if o is not True and o is not False})
print({c for c,o in r2.items() if o is True},{c:o for c,o in r2.items() if o is not True and o is not False})
# torsion: discriminants of residual quadratics
from math import isqrt
for D_ in [16*(b*b-k), 4*b*b-4*(b*b-k)]:
    print(D_, isqrt(D_)**2==D_)
def run2(A,B,supp,places):
    ds={1,-1}
    for p in supp: ds|={p*d for d in ds}
    out={}
    for c in sorted(ds):
        Bc=B//c; F=lambda u,v,c=c,Bc=Bc: c*u**4+A*u*u*v*v+Bc*v**4
        st={'inf':real_sol(c,A,Bc)}
        for p in places: st[p]=soluble_p(F,p)
        out[c]=st
    return out
print('--- full bad-place check')
for (A,B,supp) in [(4*b,4*k,[2,5]),(-2*b,b*b-k,[2,821,5059])]:
    o=run2(A,B,supp,[2,5,821,5059])
    print(A,B,{c for c,s in o.items() if all(x is True for x in s.values())}, [ (c,s) for c,s in o.items() if any(x=='undet' for x in s.values())])
    print('  fails:',{c:[p for p,x in s.items() if x is False] for c,s in o.items()})
```

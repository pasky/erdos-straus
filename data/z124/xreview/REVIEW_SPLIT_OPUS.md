# Review of SPLIT (z124), §§0–2 — Opus 5.5 hostile cross-lab review

Object: `notes/z124/SPLIT.md` at `7f1ff478d` (diff `903e8d724..7f1ff478d`: the note only, no scripts or data).
Reviewer: Claude Opus 5.5 (side agent `z124-rsplit`), reviewing Astra-authored work. Scope as the director asked: §0 and
§§1–2 line by line. §§3–5 are audited separately and **not** covered here, apart from checking that §0 does not contradict §2.

**Verdict: ACCEPT-WITH-FIXES** for §§0–2. The §2 theorem (a return in the union exists iff `k | p+4` at some layout) is
correct. I checked every case of the necessity proof by hand and found no gap that the stated facts cannot close. An
independent formal-cut replay found no mismatch (§2 below). The required fixes are expository: four places where a step is
asserted without its one-line reason, and one F4 sentence. **Triage:** BARRIER-SCOPED is right. It belongs in one
FRONTIER §6 line (it answers TRANSPORT §6 "Gap": crossing before the last turn inside this union never pays beyond a
classical `p≡−4 (k)` window). STATUS delta: none. Not a CLAIMED proof, and no major flaw.

## 1. What was replayed (coverage)

Scripts were run ad hoc in `/tmp` (uv + sympy, `ulimit -v` ≤ 3 GB, each run under 30 s, one process). They are condensed in
the appendix; no repo scripts were added.

| item | check | range | result |
|---|---|---|---|
| (1) identities | by hand, symbolically | all d | ✓ (`p=k²+4dY`, `4X=p+k`, `kT=X+Y`, `kx=hp+Y`, `X=dY+hk`) |
| (2) all arms end at `M=[−k,2d;−2Y,−k]` | exact SL₂ product `(JGJ)⁻¹ diag(p,1) F`, integrality of `v,n` | every layout `d|P, d≡2 (4), T>h`, every `s|X, s≡1 (k)`, all primes `p≡1 (8)` <20000 | 4429 arms, 0 failures |
| opposite signs of `M(0),M(∞)` | by hand: `−2d/k<0<k/(2Y)` | — | ✓ (the diagonal `0∞` of Q meets its image) |
| sufficiency cell | `rel(A^C, AB^h)=[−(p+4)/k,−2;−2,−k]`, `C=(hp+1)/k=x−(Y−1)/k∈[1,x]` | every layout with (3), p<20000 | 402 cells ✓; overlap with Q also checked by hand (`iy` with `y²∈(2(L−2)/(k(k−2)), L(L−2)/(2(k−2)))`, `L=(p+4)/k`) |
| one-turn return `(C,h,1;1,h,C)` satisfies EISEN (7) | by hand: `E=(p+4)/k`, `q=k`, `p=Eq−4` | — | ✓ |
| **§2 theorem, necessity and sufficiency, formal cuts** | all one-turn returns (via `E≡3 (4)`, `X_E=(p+E)/4`, divisors `a,f|X_E`, `a+f≡0 (E)`, `E≤(p+4)/3`; each return verified by matrix product), all four images (id, exchange, reversal, star), left piece = any formal prefix pair of any arm or its exchange in **any** layout, right piece reversed = same; meeting iff `lcp` intervals overlap on both tapes | all primes `p≡1 (8)` <20000 (556 primes with a layout); all primes `p≡1 (840)` <150000 (69 primes, 781 layouts, 17 with (3)) | **0 mismatches** between "some meeting exists" and "(3) at some layout" |
| arithmetic in §2's example | `3365=5·673`, 673 prime, so no divisor `≡3 (4)` | 3361 | ✓. Only 6 of the 8 d qualify at 3361 (`d=70,210` have `T≤h`), which does not affect the claim |

Observation (EVIDENCE, not in the note): in both ranges **every** meeting has both arms in the **same** layout. The
cross-layout branches of the proof (shared street with `i≥1`; the final A of V) are logically necessary but were never
realized. Most meetings are `U₁`-exchanged against some `U_s`, or `V` against exchanged `V`.

**Not checked:** §§3–5 (separate audit); upstream EISEN (7), SPLICE §1 switch counting, and the TRANSPORT §4/ORBIT §1
physicality criterion, all taken as inputs; physical realisation of intermediate arm cells for general d (not
load-bearing, see F6); any priority search.

## 2. Line-by-line audit of §2 necessity

The notation is the note's. `(C,v₀,b;a,t,Z)` is the one-turn output. The left piece is a prefix of an outward arm, and the
reversed right piece is a prefix of an arm. All steps below were verified. ⚠ marks a step stated without justification.

* **First meeting.** Arms have at most 2 switches (U_s: 1+1; V: 0+2). A prefix that returned to O would be a positive return
  with at most 2 switches, but such a return needs 4ν. So the path has an outward-then-inward transition at a cell ≠ O.
  Original prefix + original suffix gives a valid paired identity (equal relative matrices), at most 2+2+2 switches, hence
  exactly 4, hence one turn. ✓ The edge-labelling subtlety (an edge lying on both an outward and an inward arm) is harmless:
  the first edge cannot be inward-only, nor the last outward-only, by the same no-return fact.
* **Cap calculation.** `C₀=X/a`; caps `(C₀+Y)/k` at `a=s`, `(C₀+d)/k` at `a=u`; `u≡−Y (k)` since `X≡−Y`. With
  `C=C₀−i`: `E=k−4ai` and `b≤(ED−ip)/k`. I re-derived this as `kD−4aiD−i(4aC₀−k)`. Then `kD<p` for both `D` forces
  `i=0`. ✓
* **Both tapes, other piece B-free:** `b≤Y, Z≤d` from `kt=u+b≤u+Y`, `kv₀=s+Z≤s+d`, against `bZ=X=dY+hk>dY`. ✓
* **Both tapes, other piece V:** `b≡Y`, `Z≡−1`. ⚠ The note says only "forcing `Y≡1`". `Z=1` is excluded because
  `1≢−1 (k)` with k odd ≥3, so only `b=1` remains, which gives `Y≡1`. ✓ after the fix.
* **Shared street, `i≥1`.** `k₂=k+4bi` follows from `4bZ−p=k`, `4bZ₀−p=k₂`. `ip≤k₂D₁+kD₂` was re-derived via
  `k₂Z−kZ₀=i(4bZ−k)=ip`. ⚠ The note asserts "`Z≤Z₀`" without its reason: U tapes end in B, so the left piece cannot hold any
  of the trailing `A^Z`, so the right piece's B-free tape covers all of it, inside the arm's first A run `Z₀`. ⚠ "`b=1` and
  we already have (3)": `b≡−C (k)`, so at `C=u` this gives `Y≡1`; at `C=s` it gives `1≡−1`, a contradiction. Either way
  the case closes, but the note should say so. The `C=s` branch (`b≡−1`, `b≤D₃=d` so `b=d∤X` since `X≡h (d)`) is
  independent of i. ✓ The `D₁=d, D₂=d₂` branch: `Y₂≥k₂−b>3k₂/4` gives `p>k₂²+3d₂k₂≥2k₂²>k₂d+kd₂` (using `d<k<k₂`,
  `d₂<k₂`), which contradicts `p≤k₂d+kd₂`. ✓ The orientation bookkeeping `{D₁,D₃}={d,Y}` was checked for both orientations
  of U_s. ✓
* **`i=0` and both-tapes U×U:** `k₂=k`, hence the same d and the same layout. ⚠ "Some exponent from `{1,−Y}` must be
  opposite an exponent from that same set" is too loose. The actual constraint is ordered: `(b,Z)≡(−C,−a)`, where `(C,a)` and
  `(b,Z)` are each a permutation of `(u,s)≡(−Y,1)`. Both orientations then force `Y≡1` (the alternatives need `1≡−1` or
  `2Y≡0`). ✓ after rewording.
* **One B tape per piece.** Opposite tapes are forced, since otherwise one tape has no B. ✓ U×U: the cap calculation applies
  twice. ⚠ It needs `C≤C₀` (and its mirror), which holds for the same reason as `Z≤Z₀` above: the right U cannot pass its own
  B run into the C run. ✓ U×V: `q≤k₂<√p` and `E=k<√p` contradict `p<Eq`, unless the final A of V gives `C=C₀+1`,
  `q=k₂`, `E=k+4a`, `p=kq+4a(q−1)`, `k≡1 (d₂)`, so `q≤k`. Then `a=s` gives `a=1` and `p+4=q(k+4)`; `a=u` gives
  `1=d−(v−t)k+q`, so `q≡2 (k)`, impossible. All re-derived. ✓ V×V: `C=(pt+1)/q≤x+1`, multiplied by k, gives
  `p(h−t)+k≤q(Y+k)` via `kt−qh=h−t`; `q(Y+k)<kY+k²<p`. `t=h` gives `k|hp+1`, i.e. `Y≡1`. ✓ V×U follows from U×V by
  reversing the output, and U-on-f/V-on-g by tape exchange. ✓
* **Case completeness.** (B on both tapes of one piece) × (other piece: none / V / U both / U one) ∪ (one B tape each) ×
  {UU, UV, VU, VV}. This is exhaustive. ✓

## 3. Form, labels, scope, falsifiers

* **Label** PROVED rel. the listed sections: adequate. §2 uses only EISEN (7), SPLICE §1, the TRANSPORT §4/ORBIT §1 overlap
  criterion (for sufficiency only) and THREE §8. ORBIT §§1–2 and SWITCH §2 enter only in §3. That is fine, though the
  per-section dependence could be stated.
* **Scope** is accurate and appropriately narrow: the union of the specified arms, no unrestricted tails, no claims about the
  least odd winding.
* **F1–F3** are fine. **F4** (⚠): "The unmodified criterion gives only `II₁`" is ambiguous. The precise and stronger
  statement: the union contains returns (possibly **asymmetric** ones, e.g. `(1,150,17;425,6,25)` at 1697 from `U₁`
  exchanged against `U₂₅`) **only** when (3) holds, and (3) already gives the symmetric `II₁` return. So the union is blind
  at every `II₁` miss, 3361 included.
* **§1 "large p≡1 (840) ... all eight":** true, but at 3361 only six qualify. The threshold for `d=210` is `P≥210·54`, i.e.
  `p≥45361`.
* **Significance:** the theorem is correct and useful as a negative answer to TRANSPORT §6 "Gap". Its content reduces to a
  classical single-window congruence (`k|p+4`, `k≡3 (4)`, with the extra layout condition `k−1|P`). BARRIER-SCOPED, not
  BARRIER-BROAD: it says nothing about H-arms into the tails or redistributed cuts (§3 indeed breaks it).

## 4. Required fixes (by location)

1. **§2, "B's on both tapes", V subcase:** add "`Z=1` is impossible since `Z≡−1 (k)`, k odd ≥3; so `b=1`".
2. **§2, shared street:** justify `Z≤Z₀` (U tapes end in B, so the right piece's B-free tape covers the whole trailing
   `A^Z`). Likewise state `C≤C₀` in the U×U one-tape case.
3. **§2, shared street, "b=1 … (3)":** spell out `b≡−C (k)`: at `C=u` this gives `Y≡1`; at `C=s` it is a contradiction.
4. **§2, `i=0`/same-layout residue step:** replace "some exponent … opposite an exponent" with the ordered congruence
   `(b,Z)≡(−C,−a)`, both pairs being permutations of `(−Y,1)`.
5. **§0 F4:** reword as in §3 above (existence of any return in the union implies (3), hence `II₁`; outputs may be
   asymmetric; blind at `II₁` misses).

Optional: (6) the size threshold for all eight d (§1); (7) say that §1's physical realisation of intermediate cells for
general d is not load-bearing for §2 (necessity is formal, and sufficiency uses only the midpoint cell's overlap plus
THREE §8); (8) record the EVIDENCE that all realized meetings are same-layout.

## Appendix: condensed replay code

```python
# arms.py (sympy for isprime/divisors)
A=((1,0),(2,1)); B=((1,-2),(0,1)); J=((0,1),(1,0))
def word(runs): R=I; [R:=mm(R,mpow(A if i%2==0 else B,e)) for i,e in enumerate(runs)]; return R
def rel(p,F,G): return mm(inv(mm(mm(J,word(G)),J)), mm(((p,0),(0,1)), word(F)))
def layouts(p):  # d|P, d≡2 (4), k=d+1, h=(k+1)/4, T=P/d>h, Y=T-h, X=P+h, x=kT
def arms(p,L):   # ('U%d'%s,(X/s,(s+d)/k),(s,(X/s+Y)/k)) for s|X, s≡1 (k); ('V',(x,),(1,h,1))
# meet.py
def oneturns(p):  # E≡3 (4), E≤(p+4)/3; a,f|X_E=(p+E)/4, a+f≡0 (E): ((a,(S+z)/E,f),(S,(a+f)/E,z)), S=X/a, z=X/f
def lcp(r1,r2):   # common letter prefix of two run lists starting in A
# meeting iff ∃ image (f,g) of a return, ∃ arms α,β (each possibly tape-exchanged, any layouts):
#   lcp(f,α_f)+lcp(rev f,β_f) ≥ |f|  and  lcp(g,α_g)+lcp(rev g,β_g) ≥ |g|
# compare bool(meetings) with bool(any layout: (p+4)%k==0)
```

## S1. Delta recheck on the updated pin `b2e11dd88` (supersedes `7f1ff478d`)

Diff `7f1ff478d..b2e11dd88`, which touches only `notes/z124/SPLIT.md` (+23/−23). **Final verdict on `b2e11dd88`: ACCEPT.**
Every required fix from both reviews is applied correctly, and I found no new error. The original review above (§§1–4) is of
`7f1ff478d`; this supplement covers only the delta.

**This review's fixes (§4):**
1. The V subcase now says "`Z=1` is impossible (k odd ≥3), so `b=1`". ✓
2. Shared street: "the left g piece ends in B, so the B-free right g piece supplies all of `A^Z` within capacity `Z₀`". The
   U×U one-tape case now states `C≤C₀` and `Z≤Z₀` with the right reason. ✓
3. "`1=b≡−C`: `C=u` gives `Y≡1`, `C=s` gives a contradiction" is spelled out. The `D₂=d₂` branch is unchanged and still
   correct. ✓
4. The residue step is now the ordered congruence `(b,Z)≡(−C,−a)`, both pairs being permutations of `(−Y,1)`, with
   `1≢−1` and `2Y≢0` excluded. ✓ (At `i=0` both of `b,Z` are exact initial exponents, so the permutation claim holds.)
5. F4 now says that any return in the union, even an asymmetric one, implies (3), hence `II₁`, so the union misses at every
   `II₁` zero. ✓
6. (Optional) The §1 threshold for all eight d is `p≥45361`, which is correct for `p≡1 (840)`: `210·54|P`. ✓

**OPUSB's fixes 1–9 (§§0, 3–5), delta checked only; the substance belongs to that reviewer:**
1. "Tilted fold (literal or redistributed)" appears in §0 and §3. ✓
2. The literal cut at 12601 is correct: d=2, `X=3151=23·137`, `z=23≡Y=1574 (mod 3)`, `j=(3151+23)/3=1058`. ✓
3. Empty-tape cuts: I recomputed `D·A^uB^j=[p,−2pj;2u,1−4uj]`, so `λ=−u/(pj)<0` and the fold test fails outright. The
   SWITCH dependency was removed from the Label. ✓
4. Primality: the gcd step now reads `gcd(i,z)=gcd(i,pj)=gcd(i,j)` with `0<i≤x<p`, and the F1/F3 rows record the spurious
   pass at odd squares with `gcd(n²,k)>1`. ✓
5. The §3 scope is restricted to the outward `U₁` and V, in both tape orders. ✓
6. The §5 rows are now separate implications: U at 3 and 7, (8) at 11 and 15. ✓
7. (8) is identified as the p-containing half of GAP_ES §3 (ET Type I at X), the 11 profile as the GAP_ES §10 pattern, and
   the rows are labelled "not a new obstruction". ✓
8. The §4 title has been renamed, and the EVIDENCE that equality in (6) can be attained is recorded. ✓
9. The §0 Review line records both reviews accurately: commits, scopes and replay ranges all match the two review files. ✓

**Coverage of S1:** I read the diff by hand and hand-checked the 12601 literal cut, the λ formula, and the 45361 threshold.
I did not re-run my §2 replay, because §2's mathematics is unchanged apart from the added justifications. I did not
re-audit the substance of §§3–5. Triage BARRIER-SCOPED and STATUS delta none are unchanged.

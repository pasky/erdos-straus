# REVIEW_REDUCE_OPUS — independent hostile cross-lab review of z123 REDUCE

Reviewer: Claude Opus (side agent `z123-rreduce`), cross-lab review of Astra work.
Object: `notes/z123/REDUCE.md` at `abb95db84` (the whole lane diff `d9d8e4c6e..abb95db84` is this single 137-line
note, with no scripts or data).
Mandate: hostile review of the full note, with emphasis on §§1–3 and 6 (exact Euclid, near-corner geometry, the paired
sign/word and product interpretations); interface check of §§4–5; second specialist audit of the FLOW exponent
transfer.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES. No major flaw found. I hand-checked every algebraic and
geometric deduction in §§1–3 and 6 and the exponent ledger of §5, and the finite replays (Appendix) agree with every
exact claim I could test. The fixes are about scope and wording: the "descent" is weaker than its name suggests. One fix
concerns an input: the GRH dependence can very probably be dropped at θ≈1/4. Triage should come down from RECORD
(§6 below).

## 1. What the note actually proves (restated by the reviewer)

Notation: M=[−U,−h;−h,−K] with UK−h²=p, U,K≡3 (4), h even, 0<|h|<min(U,K). r_M is the minimum odd winding of J J*
over directed paths J: O→M.

* **(A) Near-corner lower bound (2):** r_M ≥ (√p/Q−1)/2, where Q=(U+K−2|h|)/2. This is elementary given the
  word/cost dictionary of §2. **Correct.**
* **(7) Exact unit cost at U≥K, h>0:** r_M=1 iff 2h | K+1. **Correct.**
* **(B) Prescribed-cell supply:** for K≤p^θ(log p)^{B₀} with θ≤.32 there are many symmetric odd returns through either
  lift of M, at one common winding ≪p^{σ_θ}. This is a transplant of FLOW/MINWIND with new terminal anchors.
  **Interfaces check out** at the depth reviewed. The FLOW internals are taken as stated (§5 below).
* **"Descent":** at p≡1 (8), with Q≤p^.32, the cell N of (4) has r_N ≪ p^{.176} < r_M. This is a **conjunction of (A)
  at M and (B) at N**, with no relation between the paths through M and those through N (fix F1).
* **§6 existence:** under Dirichlet GRH some K=q≤(log p)^5 exists. **Correct.** The inverse dyadic map supplies a
  descent input. **Correct** (replayed).

## 2. Line-by-line checks of §1 and §6 (hand, with replay)

* Fixed point and quadrangle. M·x for x=(−h+i√p)/U gives (h+i√p)/K=−1/x. Membership: |h|/U<1, and |x|²=K/U>|h|/U
  because K>|h|. ✓
* Descent algebra (4). PQ−R²=((U+K)²−4h²−(U−K)²)/4=UK−h²=p. |R|=|a−b|/2<(a+b)/2=Q, since a=U−|h|>0 and
  b=K−|h|>0. R≡0 (2) because U≡K (4). Next, 2QU=(U−|h|)²+p≡2 (8), so Q≡3 (4), and P=Q+2|h|≡Q (4). U=K forces
  (U−|h|)(U+|h|)=p, hence U=(p+1)/2≡1 (4) at p≡1 (8). ✓ **Replay:** on all 7 340 cells (1) at primes p≡1 (8) below
  6000, N is again a cell (1). The §6 inverse map, applied to cells with U>K and h>0, returns a cell (1) with corner
  parameter exactly K. ✓
* Numbers. σ_.32=(1−.36·19/23)/4=0.17565…<.176<.18=.5−.32. ✓ The largest θ for which the comparison works solves
  .5−θ=σ_θ, giving θ=42/130≈.323, so .32 is essentially optimal for this method. ✓
* §6 under GRH. Expanding (1−χ₄)(1−χ_p)/4 gives main term x/4 and three nonprincipal terms O(√x log²(4px)). At
  x=(log p)^5 the error is (log p)^{4.5}=o(x). Prime powers and the prime 2 are negligible. ✓ q≡3 (4) with
  (q|p)=−1 gives (−p|q)=+1 by reciprocity. One of the two roots is even. U=(p+h²)/q≡3 (4) because p+h²≡1 (4). And
  U>p/q>q>h. ✓
* 3361 example. (307,11,4) is a cell, 11 is the least admissible q (3 and 7 are residues mod 3361), and 8∤12. ✓
  **Replay:** no cell at 3361 with U≥K satisfies 2|h| | K+1. ✓

## 3. Line-by-line checks of §2 (exact Euclid, signs, product law)

* (5). The first row of Y=DXM⁻¹ is (a,b)·adj(M)=(−Ka+hb, ha−Ub). ✓ Tape exchange is pE M⁻¹E=[−U,h;h,−K]: only the
  sign of h flips. ✓ **Replay** (cost preserved under h↦−h): every apparent mismatch at box R=30 disappeared when the
  box was enlarged on the cases I re-ran (box truncation). This is consistent with the claim, not a proof of it.
* Ranges of x and y and the parity dictionary, the even Euclid rule, and uniqueness: right multiplication by B^v,A^v
  gives x↦x−2v and x↦x/(1+2vx). The first row determines the word up to a left A-power. Strict reduction holds because
  a is odd and b is even, so there are no ties. ✓
* Sufficiency, step by step:
  * X=D⁻¹YM has first row (a,b) and integral second row.
  * c=(pag−h)/e, rederived via Ue+hf=−pa. ✓
  * K−hx>0 for every admissible x, so e has the sign of −a and |e|=|a|(K−hx)>1. ✓
  * u>0. **Replay:** in 28 124 row-test solutions (all cells at p<400, both signs of h, |a|,|b|≤70), X=D⁻¹YM was
    always integral and always equal to A^u W with u>0. There were no non-integral cases and no u≤0 cases. ✓
* Completeness ("all half-word pairs are obtained"). I enumerated X=A^uW directly (W with ≤4 runs, exponents ≤8,
  u≤3p) at two cells. Every pair with Y∈B⁻¹·Mon(B⁻¹,A⁻¹) also passes the row test (220/220 and 235/235). ✓
* Cost formula. The doubled f word X Yᵀ starts and ends in A. The g word Y Xᵀ merges at its join under exactly the
  same parity condition, so the two tapes have equal switch counts and winding = #B-runs of X Yᵀ =
  (l+m)/2 or (l+m−1)/2. ✓ **Replay:** asserted on every solution, together with Dγ=YMYᵀ symmetric and negative
  definite, and odd winding. ✓
* Product law (6), rederived:
  * 1+y=(αx+β)/(K−hx), and K−hx>0, so ns−α>0 is automatic.
  * t=(βs+h)/(ns−α).
  * nh+αβ=UK−h²=p. ✓
  * s≤l+1 and t≤m+1 (all-2 extremal). In the merged-join case one of the parameters is <1/2. Together these give
    s+t≤2ν+2. ✓ **Replay:** asserted exactly (Fractions) on every solution with h>0, including x,y ranges and |e|>1. ✓
  * AM–GM then gives (2). ✓
* **Sharpness evidence for (2).** At p=4049, cell (679,675,674), Q=3, the bound is 10.11. The box search (R=90) finds
  a symmetric return of winding exactly 11. So (2) is attained there, as far as the box can show.
* (7), "only if". With x<−1 excluded at U≥K and m≥2, only (l,m)=(0,2) costs one, and that forces the row (−K,h) of
  B^{−h/2}A^{−(K+1)/(2h)}. ✓ **Replays:**
  * 101/101 cells (p<400, U≥K, h>0) agree with "minimum in box =1 iff 2h|K+1".
  * At 407 cells with 2h|K+1 (the first 200 primes p≡1 (4)), the explicit pair has len(X)=1 and len(Y)=2, with u>0.
  * Cross-check against II₁ (enumerated independently as 4ab−p=(a+b)/d). For p<400, "some cell has a cost-one
    return in the box" ⇔ II₁ holds. All 17 II₁ zeros below 4000 have no (7)-cell. 24 of 252 II₁ primes below 4000
    have their unit cost only at cells with U<K, which is consistent with (7) being restricted to U≥K.

## 4. §3 near-corner geometry (hand-checked)

* (8). Writing hw−U=h(w−a)−p/K gives g=a−H/(w−a). The fixed point is a+i√H, which equals −1/z at
  z=(−h+i√p)/U. ✓ The quadrangle Q₀ is S-invariant, so the f tile is Q₀ in w as well.
* Letters:
  * A acts on w as w↦w−2, so moving right in w is A⁻¹ backwards, i.e. forward A. ✓
  * Moving left in g from Re g=a∈(−1,1) to y∈(−4,−3) crosses Re=−1 and Re=−3, which is backwards B², i.e. forward
    B⁻². ✓
  * The vertical descent to x after recentering reads A^{k₁}B^{k₂}… backwards (the reflection of EISEN §11 Step 3),
    i.e. forward inverse letters. ✓
  * No common slit can be crossed, since that would put one tape's letter in the forbidden direction. ✓
* f height and position:
  * On piece 1, Re w=a+Hu/(u²+H) is increasing for u<√H. ✓
  * On piece 2, Re w=a+Hd/(d²+t²) increases as t decreases. Im w=Ht/(d²+t²) is unimodal in t, so its minimum is
    at an endpoint, giving Im w ≥ min(≍√H, L/25)>1/2 for large L. So only vertical f slits are crossed. ✓
* End position. H/d−Hd/(d²+t²)=O(L²/H), so the "O_L(1/H)" is right. ✓
* Labels:
  * A spacing of C/H in x gives a spacing ≥C/25 in H/d, so the shifted j's are distinct for large C. ✓
  * The bottom-row line of M A^{−j} is [−h+2jK : −K] mod p, injective in j mod p because p∤K. ✓
* Clearance. This is the same compactness argument as MINWIND §8.2. The upward direction of the ray stays in the
  compact for geodesic time ≍log(H/L)→∞, and the note says so ("any fixed enlargement"). ✓ The f-shift by 2i at
  height ≍L has hyperbolic length O(J₀/L) in **both** charts (it is a single point of ℍ). ✓
* Uniformity in the cell. All limits are taken along sequences with p→∞, a=h/K∈(−1,1), x in the compact Cantor set
  and H≥p^{.36−o(1)}→∞. Hence the constants depend only on θ and B₀. ✓

## 5. §§4–5 interfaces and the FLOW exponent audit (second specialist pass)

* (9) rederived: V₂=(ua+v)/√H and V₁=√H u−(2j−a)V₂=−√H(uy+v)/d+O(|V₂|), using uU+vh=up/K+a(uh+vK). Excluding
  bounded rows with V₂=o(1) uses bad approximation of y=x−4: from u·d=o(√H) and |uy+v|≪H^{−1/2} one gets u=0,
  and then v=0. ✓
* Conditions 1–3 of MINWIND §8.1 transfer as in MINWIND §8.2: shifts act by (V₁,V₂)↦(V₁−2iV₂,V₂), which is
  injective on non-horizontal directions. ✓ Thinning to disjoint signed labels and keeping the forward g-prefix
  separation are as stated. ✓
* FLOW invocation with d₀ in place of δ:
  * Requirements found: T,A<p^{.2} (FLOW §5 and §8.2's divisor count), which needs d₀>1/5. Here
    d₀>.36·19/23=.2974. ✓
  * E′/T=c^{−3}p^{1+ε}/T⁴=c^{−3}p^{d₀−3ε}=o(p^{d₀}). ✓
  * ε<(1−d₀)/1000 is harmless.
  * The dyadic layer count gives O(p^{(1−d₀)/4+67ε}log p)<p^{σ_θ}, because d₀>δ_θ. ✓
  * Pigeonhole: d₀−σ_θ>δ_θ−σ_θ. ✓
* Locations where δ>9/11 is used in FLOW: only §7's absorption and pigeonhole remarks, which are restated here. I
  found no use of δ in (3)–(14) beyond the T-scaling.
* FLOW §7's substantial cuts S_j={D≤j} need the terminal anchors to reach the target in O(log p). With target M̃
  instead of O₋, the range C log p≤j≤D(M̃)−C log p works verbatim. ✓
* The flow/residual version needs no other change. ✓
* Remark (optional): B itself needs only d₀>1/5, i.e. θ<≈.379. The cap .32 is needed only for the comparison.

**Not checked:**
* the MINWIND §8.1 core construction and the FLOW §§3–8 internals (taken as stated, only their exponent
  bookkeeping was audited);
* Bourgain–Gamburd;
* the WINDSEMI §19.6 and FLOW §13 pressure checks (not rerun);
* the EISEN §11 Step 3 Cantor construction;
* THREE §8 cell existence and oddness;
* the tape-exchange symmetry beyond the finite consistency check;
* the GRH explicit-formula input (read only);
* the Pollack reference below, which I saw only in its introduction.

## 6. Critique, required fixes and triage

**F1 (§0 Result, §1 "Descent", title). Required.** The strict inequality r_N<r_M is exactly "(2) at M" plus "(3) at
N". It uses no path or donor through either cell, and N could be **any** cell with K≤p^{.32}, for instance the §6
cell itself. The dyadic map is incidental, and so is the "descent" picture: no path through M is shortened, and
nothing about the global or symmetric minimum follows. Fixes:
* State this explicitly in §0 and §1.
* Rename the result "comparison" (or similar), or add the sentence.
* Remove any suggestion that this is a step toward winding one. The note already says it does not iterate.

The informative reformulation is: **any cell attaining r_sym has Q ≫ p^{1/2}/r_sym**, so minimizing midpoints stay
p^{1/2−σ−o(1)} away from the corner wherever a small-K cell exists. Consider stating that instead.

**F2 (§0 Label, §6, STATUS delta). Required, either way.** GRH is used only to get a *polylogarithmic* K. For θ≤.32
it suffices to have **some** prime q≡3 (4) with (q|p)=−1 and q≤p^{.32}. Pollack (*The least prime quadratic
nonresidue in a prescribed residue class mod 4*, J. Number Theory 2018; intro, citing its ref. [11]) states that
n₃(p)≤p^{1/4+o(1)}, ineffectively. If that is confirmed from the primary source, then **unconditionally**:
* every large p≡1 (4) has a symmetric odd return through a prescribed cell at cost ≪p^{σ_{.26}}≈p^{0.151};
* every large p≡1 (8) has a descent input (Q=q≤p^{.26}).

Either add this (with the exact reference checked) or state in §6 that unconditional existence at θ≤.32 was not
examined. The GRH clause is not wrong, just weaker than needed.

**F3 (§0 Triage and STATUS delta). Required.** "RECORD" does not fit AGENTS §3. No listed quantity improves: the
§1B row already has p^{1/23} and 18/23 for the unrestricted cone. Here the same exponents hold for symmetric returns,
only relative to GRH (or with weaker exponents unconditionally, per F2). Proposed triage:
* **BARRIER-SCOPED + DATA:**
  * (2) is a sharp-looking lower bound at near-corner Fricke midpoints;
  * (7) is an exact unit-cost criterion restricted to U≥K, which shows that better access to a prescribed small-K
    centre cannot pay II₁ there;
  * B is supply data.
* **STATUS:** none, or at most a ≤1-line parenthetical in the §1B odd-winding row ("symmetric through prescribed
  small-K Fricke cells, same exponents rel. GRH; `notes/z123/REDUCE.md`; cross-review owed"), if the orchestrator
  judges R2 needs it.
* **FRONTIER §6:** one line for (2)/(7) as a midpoint-prescription limit.

**F4 (F2 screen row). Required (cosmetic).** "Q=7,h=2" should read "K=7, h=2, U=35 (Q=19)", since (7) concerns K.
Replay: (35,7,2) is a cell at 241 with a cost-one return, and II₁(241) holds.

**F5 (F4 screen row). Required (cosmetic).** "the II₁ zeros 13, 37, 97, 181, 193, 3361" reads as a complete list.
II₁ has 160 prime zeros ≤10⁷ (FRONTIER). The replay finds 17 below 4000: 13, 37, 97, 181, 193, 541, 673, 757, 1033,
1093, 1297, 1621, 1777, 2293, 2473, 3361, 3877. Write "e.g.".

**F6 (§2). Recommended.** Notation clashes:
* "g" is used both for the lower-left entry of Y and for the tape;
* Q is the corner parameter here and FLOW's outward weight (renamed Q′ in §5, good);
* the letter x is reused in §3 (flagged in the note, good).

Also, "no bound on rows follows from Euclid" is honest. Consider adding that (2) is attained in examples (4049
above), so it cannot be improved in general.

**F7 (§0 Review line).** Update the line with this review once the fixes are applied.

**Debate points considered and rejected as flaws:**
* (i) r_M depends on the chart. It does not: Θ⁺-translates fix Y⁻¹DX, and equal M forces the same cell up to the
  χ-sheet.
* (ii) The half-path need not be geometrically realizable. It is: geodesics between convex tile trees cross exactly
  the separating sides, so they read the reduced positive words, and no common slit can be crossed.
* (iii) The near-corner bound could conflict with (B). It cannot: Q small forces K≈p/(2Q)≫√p, i.e. H<1, which is
  outside (B)'s range.
* (iv) The upward ray in the clearance argument is non-compact. This is handled by the growing geodesic time.

**Scope labels.** §0 is correctly scoped: no ES claim, a minimum through a prescribed cell, ineffective constants, and
"cost one = II₁, not full Type II". The F1–F4 screens pass substantively. F1 (odd squares): at n=s² no q≡3 (4) has
−n square mod q.

## Appendix: replay

Commands:
* `ulimit -v 1000000; timeout 170 uv run --offline --no-project python -B replay_reduce.py 70` (39 s, one
  process, <100 MB);
* ad hoc variants for the box enlargements, the direct enumeration, the 241 and 4049 cases, and the II₁ zeros below
  4000 (each under 10 s).

Key output (R=70):
```
stats {'nonint': 0, 'u_fail': 0, 'checked': 28124}
(7) agreement 101 / 101
II1 vs some cell cost-1 (within box) mismatches: []
3361 II1: None cell (307,11,4) in cells: True
3361 cells with U>=K and 2|h| | K+1: []
descent map checked on 7340 cells
3361 (307,11,4) best in box R=40: 7
```
Additional runs:
* Box-enlargement reruns turned the exchange mismatches at 281 (3,95,±2), 313 (23,31,±20) and 373 (19,23,±8) into
  agreement (1/1, 3/3, 3/3).
* Direct enumeration ⊆ row test: 220/220 at 281 (3,95,2) and 235/235 at 73 (7,11,2).
* p=4049, (679,675,674): bound 10.11, box minimum 11.
* II₁ zeros below 4000 with a (7)-cell: none. II₁ primes below 4000 without a U≥K (7)-cell: 24/252.

Script (main replay; the review commits only this file, so the script is reproduced here):
```python
# Independent replay for REVIEW_REDUCE_OPUS.md (z123 REDUCE §§1-2,6).
# Run: ulimit -v 1000000; timeout 90 uv run --offline --no-project python -B data/z123/xreview/replay_reduce.py
from math import gcd, isqrt
import sys

A = ((1, 0), (2, 1)); B = ((1, -2), (0, 1))
def mul(X, Y):
    return ((X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]),
            (X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]))
def tr(X): return ((X[0][0], X[1][0]), (X[0][1], X[1][1]))
def pw(L, k):
    if L == 'A': return ((1, 0), (2*k, 1))
    return ((1, -2*k), (0, 1))
def word_mat(w):
    X = ((1, 0), (0, 1))
    for L, k in w: X = mul(X, pw(L, k))
    return X

def decode(X):
    """Decode X in <A,B> (free, diag = 1 mod 4) to reduced word [(L,k)], left to right."""
    (a, b), (c, d) = X
    assert a*d - b*c == 1
    right = []
    while not (a == 1 and b == 0):
        if a == -1 and b == 0: return None
        if abs(b) > abs(a):
            # (a,b) B^{-k} = (a, b+2ka) in (-|a|,|a|)
            k = round(-b/(2*a)) if abs(a) < 10**15 else None
            k = (-b) // (2*a) if k is None else k
            for kk in (k-1, k, k+1):
                if abs(b+2*kk*a) < abs(a): k = kk; break
            else: return None
            right.append(('B', k)); b = b + 2*k*a
        else:
            if b == 0: return None
            k = None
            k0 = a // (2*b)
            for kk in (k0-1, k0, k0+1, k0+2):
                if abs(a-2*kk*b) < abs(b): k = kk; break
            if k is None: return None
            right.append(('A', k)); a = a - 2*k*b
    W = list(reversed(right))
    # remaining left factor: X * W^{-1} has first row (1,0)
    Wm = word_mat(W)
    Winv = ((Wm[1][1], -Wm[0][1]), (-Wm[1][0], Wm[0][0]))
    L = mul(X, Winv)
    if L[0] != (1, 0) or L[1][1] != 1 or L[1][0] % 2: return None
    u = L[1][0]//2
    word = ([('A', u)] if u else []) + W
    # merge (decode yields reduced words; merge just in case)
    out = []
    for l, k in word:
        if k == 0: continue
        if out and out[-1][0] == l: out[-1] = (l, out[-1][1]+k)
        else: out.append((l, k))
    assert word_mat(out) == X
    return out

def runs_B(word):
    return sum(1 for l, k in word if l == 'B')

def cells(p):
    """All (U,K,h) with UK-h^2=p, U,K=3 mod 4, h even nonzero, |h|<min(U,K)."""
    out = []
    for K in range(3, isqrt(p)*2+p, 4):
        if K*K - 0 > p + K*K and False: pass
        # |h| < K and U > |h| ; U = (p+h^2)/K
        if K > p: break
        for h in range(-K+1, K, 1):
            if h == 0 or h % 2: continue
            if (p + h*h) % K: continue
            U = (p+h*h)//K
            if U % 4 != 3 or abs(h) >= U: continue
            out.append((U, K, h))
    return out

def II1(p):
    for a in range(1, p+1):
        if 4*a - 1 > p + 2*a: break
        b = a
        while 4*a*b - p <= a + b:
            e = 4*a*b - p
            if e >= 1 and (a+b) % e == 0: return (a, b, (a+b)//e)
            b += 1
    return None

def row_test(M, p, a, b):
    """Note's §2 procedure for row (a,b). Returns (X,Y words, cost, l, m) or None."""
    (mU, mh), (_, mK) = M  # M = [[-U,-h],[-h,-K]]
    U, h, K = -mU, -mh, -mK
    Wd = decode_row(a, b)
    if Wd is None: return None
    if any(k <= 0 for _, k in Wd): return None
    if Wd and Wd[0][0] != 'B': return None
    e, f = -K*a + h*b, h*a - U*b
    Yd = decode_row(e, f)
    if Yd is None or not Yd: return None
    if any(k >= 0 for _, k in Yd) or Yd[0][0] != 'B': return None
    Ym = word_mat(Yd)
    YM = mul(Ym, M)
    if YM[0][0] % p or YM[0][1] % p: return ('NONINTEGRAL',)
    X = ((YM[0][0]//p, YM[0][1]//p), YM[1])
    Xd = decode(X)
    return Xd, Yd, Wd

def decode_row(a, b):
    """Words W with first row (a,b) and no leading A-power (unique)."""
    if gcd(a, b) != 1 or a % 4 != 1 or b % 2: return None
    right = []
    while not (a == 1 and b == 0):
        if abs(b) > abs(a):
            k = None
            k0 = (-b)//(2*a)
            for kk in (k0-1, k0, k0+1, k0+2):
                if abs(b+2*kk*a) < abs(a): k = kk; break
            right.append(('B', k)); b += 2*k*a
        else:
            k = None; k0 = a//(2*b)
            for kk in (k0-1, k0, k0+1, k0+2):
                if abs(a-2*kk*b) < abs(b): k = kk; break
            right.append(('A', k)); a -= 2*k*b
    return list(reversed(right))

def analyse(p, U, K, h, R, stats):
    M = ((-U, -h), (-h, -K))
    D = ((p, 0), (0, 1))
    Q2 = U+K-2*abs(h); Q = Q2//2
    bound = (p**0.5/Q - 1)/2
    best = None; sols = 0
    for a in range(-R+((R+1) % 4)-4, R+1):
        if a % 4 != 1: continue
        for b in range(-R, R+1, 2):
            if b % 2: continue
            res = row_test(M, p, a, b)
            if res is None: continue
            if res[0] == 'NONINTEGRAL': stats['nonint'] += 1; continue
            Xd, Yd, Wd = res
            sols += 1
            # X = A^u W with u>0
            if not (Xd[0][0] == 'A' and Xd[0][1] > 0 and Xd[1:] == Wd and all(k > 0 for _, k in Xd)):
                stats['u_fail'] += 1; continue
            Xm, Ym = word_mat(Xd), word_mat(Yd)
            assert mul(D, Xm) == mul(Ym, M)
            # doubled f word X Y^T: Y^T letters: B^{-k} -> A^{k}, A^{-k} -> B^{k}, reversed
            YT = [('A' if l == 'B' else 'B', -k) for l, k in reversed(Yd)]
            gam = Xd + YT
            merged = []
            for l, k in gam:
                if merged and merged[-1][0] == l: merged[-1] = (l, merged[-1][1]+k)
                else: merged.append((l, k))
            nu = runs_B(merged)
            gm = word_mat(merged)
            assert gm == mul(Xm, tr(Ym))
            Dg = mul(D, gm)
            assert Dg == tr(Dg) and Dg == mul(mul(Ym, M), tr(Ym))
            assert Dg[0][0] < 0 and Dg[1][1] < 0  # negative definite
            assert nu % 2 == 1, (p, U, K, h, merged)
            l = len(Wd); m = len(Yd)
            same = (Xd[-1][0] == YT[0][0])
            assert nu == ((l+m-1)//2 if same else (l+m)//2), (l, m, same, nu)
            # product law (6) with |h| (note takes h>0 after tape exchange)
            if h > 0:
                from fractions import Fraction as F
                x = F(b, a); e, f = -K*a+h*b, h*a-U*b; y = F(f, e)
                assert (0 <= x < 1) == (l % 2 == 0) and (x < -1) == (l % 2 == 1)
                assert ((-1 < y < 0) and m % 2 == 0) or (y > 1 and m % 2 == 1)
                al, be = U-h, K-h; n = al+be
                s = 1/(1-x); t = 1/(1+y)
                assert (n*s-al)*(n*t-be) == p and n*s-al > 0 and n*t-be > 0
                assert s <= l+1 and t <= m+1 and s+t <= 2*nu+2
                assert abs(e) > 1
            assert nu >= bound - 1e-9
            stats['checked'] += 1
            if best is None or nu < best: best = nu
    return best, sols, bound

def main():
    stats = {'nonint': 0, 'u_fail': 0, 'checked': 0}
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    primes = [p for p in range(5, 400) if p % 4 == 1 and all(p % q for q in range(2, isqrt(p)+1))]
    zeros = {13, 37, 97, 181, 193}
    crit_ok = 0; crit_tot = 0; ii1_mismatch = []
    for p in primes:
        cl = cells(p)
        anycost1 = False
        for (U, K, h) in cl:
            best, sols, bound = analyse(p, U, K, h, R, stats)
            best_m, _, _ = analyse(p, U, K, -h, R, stats)  # tape exchange: same min?
            if best != best_m: print('EXCHANGE MISMATCH', p, U, K, h, best, best_m)
            if best == 1: anycost1 = True
            if U >= K and h > 0:
                crit = (K+1) % (2*h) == 0
                crit_tot += 1
                if crit == (best == 1): crit_ok += 1
                else: print('CRIT(7) MISMATCH', p, U, K, h, best)
        ii = II1(p) is not None
        if ii != anycost1: ii1_mismatch.append((p, ii, anycost1))
        if p in zeros: assert not anycost1
    print('stats', stats)
    print('(7) agreement', crit_ok, '/', crit_tot)
    print('II1 vs some cell cost-1 (within box) mismatches:', ii1_mismatch)
    # 3361 example
    p = 3361
    print('3361 II1:', II1(p), 'cell (307,11,4) in cells:', (307, 11, 4) in cells(p))
    bad = [(U, K, h) for (U, K, h) in cells(p) if U >= K and (K+1) % (2*abs(h)) == 0]
    print('3361 cells with U>=K and 2|h| | K+1:', bad)
    # descent map (4) and its inverse (§6) at p = 1 mod 8
    nd = 0
    for p in [q for q in range(17, 6000) if q % 8 == 1 and all(q % r for r in range(2, isqrt(q)+1))]:
        cs = set(cells(p))
        for (U, K, h) in cs:
            P2, R2, Q2 = U+K+2*abs(h), U-K, U+K-2*abs(h)
            assert P2 % 2 == 0 and Q2 % 2 == 0 and R2 % 2 == 0
            N = (P2//2, Q2//2, R2//2)
            assert N in cs or (N[0], N[1], -N[2]) in cs, (p, U, K, h, N)
            if U > K:  # inverse (§6) from a cell with K small
                M0 = ((U+K+2*h)//2, (U+K-2*h)//2, (U-K)//2) if h > 0 else None
                if M0: assert M0 in cs and (M0[0]+M0[1]-2*abs(M0[2]))//2 == K
            nd += 1
    print('descent map checked on', nd, 'cells')
    st = {'nonint': 0, 'u_fail': 0, 'checked': 0}
    print('3361 (307,11,4) best in box R=40:', analyse(3361, 307, 11, 4, 40, st)[0], st)

main()
```

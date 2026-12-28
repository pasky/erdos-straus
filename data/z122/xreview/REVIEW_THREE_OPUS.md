# Hostile cross-model review of THREE (Opus 5.5 reviewing Astra)

Reviewed: `notes/z122/THREE.md` at **`3c0957305`** (§§0–2) and the superseding pin **`aa274a9fc`** (diff `3c0957305..aa274a9fc`: §0 edits and new §3, "same-slit rigidity and nested loans"). **Final verdict is on `aa274a9fc`.** The lane commits touch only the note; there are no lane scripts or data. Upstream inputs (BRIDGE §§3–4, EISEN §§5–6, 8, 10, SPLICE §1, SWITCH §§1, 4, MINWIND §5, ORDER §2 at `fbdd37fa8`) were read where they are invoked, not re-audited.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES. No major flaw found. Every identity, normal-form equivalence, sign and switch I could test is correct, with zero exceptions in exhaustive and complete-family replays. The fixes are about rigor and wording (one terse Jacobi step that has to cover even t), plus stating what §3 actually obstructs, since the triage depends on it.

**Triage.** §§1–2: NULL / candidate-level positive (as the author says). §3: BARRIER-SCOPED only once F4 below is done; otherwise it is a structural lemma (NULL). STATUS delta: none (agree). There is nothing for STATUS. A FRONTIER §6 line is justified only after F4.

## 1. What I checked, and how

### 1.1 §1 normal form (1)–(3): checked by hand, line by line
* The ceilings in BRIDGE's ⌊·⌋+1 form agree with the ceiling form: E≡3 (4), and gcd(E,4u) divides p with E<p.
* Forward direction from BRIDGE §4:
  * from `c=E′+c′`, `E+W=2c` and `G=bη+2S′μ` (with μ=η=1) one gets `E=W+4d`, `u=nE+d`, `w=hW−d` and `v(W+2d)=(2n+1)S+(2h+1)Z−1`;
  * from `4(Su−Zw)=E−W` one gets `(hZ−nS)W=((4n+1)S+Z−1)d`;
  * the elimination with X=hZ−nS gives `v=K/W`, hence `X=vd`, which is correct;
  * `c(Y_u−v)=(2n+1)S−(2h+1)Z=S−Z−2vd` is correct.
* Converse:
  * (1) gives `W>2(4n+1)d`, from vW>(4n+1)(Z+2vd)+Z−1;
  * that gives all four ceiling values, `Y_u>v` and `Y_w>v`;
  * `vw=tS−h` with 0<h<t means t∤vw, so there is no positive partner at all;
  * J′=2h even then puts the failure on the u side (BRIDGE parity).
* Consistency of the implicit prime is automatic: `4uS−E−(4wZ−W)=4W(nS−hZ)+4d·vW=0` under (1). The note does not say this (F2).
* (2):
  * `(4h+1)u+w=tE`;
  * `vu+n=tZ` and `vw+h=tS`;
  * `pt=4uvw−u−w`;
  * h>n.
  
  All are correct.

### 1.2 §2 by hand
* (4) and the coprimality are correct.
* (5):
  * `(a|4ab−1)=1` holds for a odd and for a even (4ab−1≡7 mod 8).
  * χ(q₀)=(d|q₀) and χ(q₁)=−(d|q₁) are correct.
  * The character m↦(d|m) is periodic mod 4d for every d, so the two d-symbols agree.
  * χ(Q)=−1 holds, but the written step `(t|Q)=(t|L)` silently needs the Kronecker symbol when t is even (F1).
* Switch (6):
  * the substitution is correct: `q₁=4abD−1`, `q₁f=pb+a`, `p=4Daf−(a+f)/b`;
  * the denominators follow EISEN 6.1;
  * the tapes `(f,Db,a)` and `(Da,b,Df)` satisfy EISEN (7) with the split m=D, k=1.
* BRIDGE sharpness family, checked symbolically:
  * `c′=J′E′−2w=2vuφ/5−(4vuφ/5−4)/2=2`, so d=1;
  * the switch is `p=4w−(w+1)/h` with Z=1, h=vu/5 and `(w+1)/h=φ`, which is consistent.

### 1.3 Independent replay (Python under uv, `ulimit -v 2000000`, one process, <100 MB)
Scripts are in the Appendix (they are not committed separately, as instructed).
* **Exhaustive census, all primes p≡1 (4) with p<2000** (147 primes, 44,011,868 candidates with 1≤u,w≤(p−1)/2, 1≤v<p, p|4uvw−u−w):
  * **16 exceptional candidates**: 8, plus their 8 reversals. Here "exceptional" means both Y>v and BRIDGE (6) failing, computed from the *BRIDGE definitions*, independently of (1).
  * The exceptional set coincides exactly with "(1) holds in some orientation", checked in both directions on every candidate. That is the "exactly" of §1.
  * No candidate fails on both sides. No exceptional candidate has a positive partner. No candidate with both Y>v satisfies (6) without a partner.
  * For every exceptional candidate, (2), (3), (4) and (5) hold: the exact SL₂ identity `H P H⁻¹ = A^S B^n A^(−1) B^h A^Z`, the top row (−Q,−2t) and the corner −q.
  * The smallest exceptional prime is **461**, at (u,v,w)=(20,2,119). The list is 461, 701, 941, 1181, 1217, 1481, 1801, 1901.
* **Complete (1)-family for p<20000**:
  * The generator uses the valid lower bound p>4u(S−1)≥2uS>2n(4n+1)S²/v. It agrees with the exhaustive set below 2000.
  * It finds 230 u-oriented exceptional candidates at 204 primes. All pass the BRIDGE-side exceptional test, have no partner, and satisfy (2)–(5).
  * t is even in 63 of them, and χ(Q)=−1 still holds.
  * The switch (6) is available in 200 and **fails in 30**. The first failure is **p=1217, (u,v,w)=(45,1,313), n=1, h=9, d=2, Z=1**, where g=1 and 2∤Z. This confirms the "divisibility cost in general" in the Result.
  * In all 200 available cases the produced triple pays 4/p exactly and the tapes satisfy EISEN (7).
* **§3 replay, exhaustive p<700**:
  * The relaxed set has 78 walks: (1) without S−Z>2vd, actual ceilings with J=2n+1, J′=2h, c=W+2d, c′=2d, and Y_u≥v/2. Of these, 77 are non-strict and 26 have h≤n.
  * For all 78:
    * the original-chart g word `B^(−S)A^(−n)B A^(−h)B^(−Z)` equals D P D⁻¹;
    * (Φ+2e) is 9 on f and −3 on g, using the Rademacher Φ computed from Dedekind sums, independently of EISEN's product law, so ν=1;
    * the matrices M and N of (8) are exact for every 0≤i≤v;
    * the tile condition `2i−1<Y_u` is equivalent to `k<p/(E−2d)+2d` for every i;
    * Y_u<2v.
  * Same-slit uniqueness, over all 65 same-prime pairs:
    * 29 pairs share a projected g slit. I tested this with my own criterion, p | (Y₁Y₂⁻¹)₁₂, equivalent to D⁻¹Y₁Y₂⁻¹D∈Θ. Exactly those 29 have an integral H₀, and all 29 have equal (E,d), so the nesting case is non-vacuous.
    * No original/reflected pair, including a walk against its own reflection, gives an integral H₀.

### 1.4 §3 by hand
* The y→x Möbius formula holds: `X/(p−2SX)+2n=(2dy+q₀)/(2S−Ey)`.
* The endpoints are y=−q₀/(2d) and Y_u. The identity `q₀c+2d(2SJ−1)=p` holds.
* `Y_u<2v` follows from (1) without the strict inequality. M and N are correct, and det M=p gives `p=Ek+4dl`.
* The class of k mod 4d is fixed because (E,4d)=1. Nesting follows because the upper bound is common.
* H₀ integrality: D⁻¹(g-deck)D∈Θ and the X's are unimodular.
* Original pairs:
  * the bound `(H₀)₂₂<(E₁+4d₁/3)/E₂≤4/3` uses k₂E₂<p, k≥3S and d<E/4;
  * the second diagonal is below 16/9;
  * off-diagonal zero, then coprimality, then `d<k`, which uses `2SJ−1=k+2S≤5k/3`.
  
  All of this is correct.
* Reflected case: the diagonal numerators `k₁W₂−4S₁d₂` and `W₁k₂−4d₁S₂` are recomputed from my own M₁⁻¹, and the positivity and <p case split are correct.
* SWITCH §4 applicability: the walk leaves O forward along A^u, its one reversed step is not at O, and the net exit count is ≥1. As far as I can tell from reading SWITCH §4, it qualifies as a target T.

## 2. Required fixes (by location)

* **F1 — §2, the proof of χ(Q)=−1.** The written chain `(t|Q)=(t|L)` treats `(t|·)` as periodic mod 4t and applies it to Q≡−L. With t=4nh+n+h possibly even, this is a Kronecker-symbol step. It is valid because t>0 makes (t/·) an even character, but it must be said. A Jacobi symbol with a negative or even "denominator" is not defined.
  * Even t is common: 63/230 family cases, e.g. t=46 at p=1217.
  * Alternatively give the odd-t reciprocity route and a separate 2-part.
  * The conclusion is numerically confirmed in every case.
* **F2 — §1, the converse of "exactly".** State that in the converse p is *defined* as 4uS−E, and that it automatically equals 4wZ−W under (1) (the one-line identity in 1.1). The hypotheses "p prime ≡1 (4)" and "u,w≤(p−1)/2, v<p" have to be imposed, not derived.
* **F3 — §2 switch.**
  * Give the explicit failure (1217; 45,1,313; d=2, h=9, Z=1) as the witness for the "divisibility cost".
  * Say plainly that the switched tape is a *different candidate*, with B length hZ instead of v. It pays the prime, not the BRIDGE candidate; BRIDGE's sharpness examples were never ES counterexamples. "Keeps w" should read "keeps w as an exterior A run (as the first run of `(w,hZ,1)`)".
* **F4 — §3, consequence and triage.** The theorem concludes that one projected slit carries a unique (E,W,d) and one orientation, with nested k-sets, "so there is always a single common segment". It does not say which construction this blocks.
  * SWITCH §4 needs loans from *disjoint occurrences* of a minimum odd path P. Nesting of the walks' segment sets is not a statement about P's occurrences: P may cross a projected slit at several of these segments, as the note concedes.
  * Spell out the corollary. Is it, for example, "all such loans financed by P on one projected g slit lie in the k-interval of the walk with the largest q₀, hence come from one (E,d) family and one orientation"? And say what it rules out.
  * Without that, triage §3 as a NULL lemma, not BARRIER-SCOPED.
* **F5 — §3, reflection matrix.** The reflection of N under SPLICE/SWITCH is `−J₀NJ₀=[[W,−2(S+k)],[2d,k]]`. The note writes the negative of it. That is harmless projectively and for integrality of H₀, but it should be written correctly or marked "projectively".
* **F6 — §3, hypotheses and notation.**
  * "Only `Y_u≥v/2`" is used only as `Y_u≥1/2`, in `2SJ−1≥c/2>2d`. Weaken the hypothesis, or say why v/2 is kept (to include ORDER §2's ρ>2/3).
  * D is reused (diag(p,1) here, g²Z/d in §2) and k is reused ("abbreviate k_j=q₀" against k=q₀+4id). Rename, or state "i=0" explicitly in the H₀ paragraph.
* **F7 — §0.**
  * Extend the F-screen table to §3. For F1, ν=1 walks need χ(γ)=−1, impossible at squares. For F4, state that no ★ is used.
  * After the fixes, update `Review:` to point here.

## 3. Not checked
* The upstream results BRIDGE §§3–4 (the derivation of failure ⇒ J odd, which I used as given), EISEN (5)/(7) and SWITCH §4 are relied on; their proofs were not re-audited.
* The geometry of §3 (7) was read only, not checked numerically: the open slit meets *exactly* the tiles A^uB^i, and every such position is realized by a walk with the prescribed itineraries. I checked only the coordinate algebra and the i⇔k equivalence.
* I only checked by reading that the projected-slit identification in the reflected case matches SWITCH's reflection convention, and that loans lie only in the middle f street.
* The BRIDGE sharpness progression was checked symbolically (c′=2, d=1 switch), not at actual primes ≡1 (840).
* No priority search for the five-run partner identity (3).
* Composite and square levels (F1, F3) were not replayed.

## Appendix — replay scripts (run from the repo root)
Commands, all under `ulimit -v 2000000` with `uv run --offline --no-project python`:
* `replay_three_opus.py 2000`: about 2.5 min.
* `gen_three_family.py 20000`: 1 s; it writes `three_family_20000.json`.
* `check_family_opus.py`: reads that JSON.
* `replay_three_s3_opus.py 700`: 10 min, dominated by Dedekind sums.

The outputs are quoted in §1.3. The files lived in `data/z122/xreview/` of the review worktree; only this file is committed, so they are reproduced here.


### `replay_three_opus.py`
```python
"""Independent replay of THREE §§1-2 (Opus xreview). Exhaustive over candidates at primes p≡1 (4), p<PMAX.
Candidate: 1<=u,w<=(p-1)/2, 1<=v<p, p | 4uvw-u-w (v unique mod p).
Checks: exceptional set (Y_u,Y_w>v, BRIDGE (6) fails) == {(1) holds in some orientation}; (2),(3),(4),(5),(6)."""
import sys
from fractions import Fraction as F
from math import gcd

PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 600

def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

def side(p, u):
    S = p // (4 * u) + 1; E = 4 * u * S - p
    J = (2 * u) // E + 1; c = J * E - 2 * u
    return S, E, J, c, F(2 * S * J - 1, c)

def mm(X, Y):
    return [[X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]],
            [X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]
def mpow(X, k):
    if k < 0:
        X = [[X[1][1], -X[0][1]], [-X[1][0], X[0][0]]]; k = -k
    R = [[1, 0], [0, 1]]
    for _ in range(k): R = mm(R, X)
    return R
A = [[1, 0], [2, 1]]; B = [[1, -2], [0, 1]]

def normal_form(p, u, v, w):
    """Return (n,h,d) if (1) holds with failure oriented at u, else None. Uses actual ceilings."""
    S, E, J, c, Yu = side(p, u); Z, W, Jp, cp, Yw = side(p, w)
    if (E - W) <= 0 or (E - W) % 4: return None
    d = (E - W) // 4
    if (u - d) <= 0 or (u - d) % E: return None
    n = (u - d) // E
    if (w + d) % W: return None
    h = (w + d) // W
    if n < 1 or h < 1: return None
    if h * Z - n * S != v * d: return None
    if v * W != (4 * n + 1) * S + Z - 1: return None
    if not (S - Z > 2 * v * d): return None
    return n, h, d

stats = dict(primes=0, cand=0, exc=0, nf=0, sw_ok=0, sw_fail=0, fail_both=0, bigY_6holds_nopartner=0)
examples_fail = []; examples_ok = []
errors = []
exc_list = []
for p in range(5, PMAX, 4):
    if not isprime(p): continue
    stats['primes'] += 1
    half = (p - 1) // 2
    sides = {x: side(p, x) for x in range(1, half + 1)}
    quickY = {x: float(sides[x][4]) for x in sides}
    for u in range(1, half + 1):
        Su, Eu, Ju, cu, Yu = sides[u]
        for w in range(1, half + 1):
            inv = pow(4 * u * w % p, -1, p)
            v = (u + w) * inv % p
            if v == 0: continue
            stats['cand'] += 1
            Sw, Ew, Jw, cw, Yw = sides[w]
            if not (Yu > v and Yw > v):
                # exceptional needs both Y>v; still test converse: (1) must not hold
                if quickY[u] > v + 1 and quickY[w] > v + 1: pass
                if normal_form(p, u, v, w) is not None or normal_form(p, w, v, u) is not None:
                    errors.append(('nf-nonbig', p, u, v, w))
                continue
            num = 4 * u * v * w - u - w; assert num % p == 0; t = num // p
            partner = (v * w) % t == 0 and (v * u) % t == 0
            six_u = Yu >= 2 * v - F(1, 2 * w); six_w = Yw >= 2 * v - F(1, 2 * u)
            big = Yu > v and Yw > v
            exc_u = big and not six_u; exc_w = big and not six_w
            if big and six_u and six_w and not partner:
                stats['bigY_6holds_nopartner'] += 1
            if exc_u and exc_w: stats['fail_both'] += 1
            nf_u = normal_form(p, u, v, w)
            nf_w = normal_form(p, w, v, u)  # reversed orientation
            if (nf_u is not None) != exc_u: errors.append(('nf_u', p, u, v, w, exc_u, nf_u))
            if (nf_w is not None) != exc_w: errors.append(('nf_w', p, u, v, w, exc_w, nf_w))
            if exc_u or exc_w: stats['exc'] += 1
            if exc_u: exc_list.append((p,u,v,w))
            if exc_u and partner: errors.append(('partner', p, u, v, w))
            if nf_u is None: continue   # analyse each exceptional case once, in u-orientation (w-orientation is the reversed candidate, also enumerated)
            stats['nf'] += 1
            n, h, d = nf_u
            S, E, J, c = Su, Eu, Ju, cu; Z, W, Jp, cp = Sw, Ew, Jw, cw
            tt = 4 * n * h + n + h
            chk = [J == 2*n+1, Jp == 2*h, c == W + 2*d, cp == 2*d, t == tt, E == W + 4*d, u == n*E + d, w == h*W - d,
                   4*v*w - 1 == 4*S*t - (4*h+1), 4*v*u - 1 == 4*Z*t - (4*n+1), h > n,
                   v*u + n == t*Z, v*w + h == t*S, W > 2*(4*n+1)*d, (4*h+1)*u + w == t*E]
            if not all(chk): errors.append(('(1)(2)', p, u, v, w, chk))
            # (3)
            P = mm(mm(mpow(A, u), mpow(B, v)), mpow(A, w))
            # H P H^-1 with H=[[0,1],[p,0]]: entries [[d, c/p],[p b, a]] for P=[[a,b],[c,d]]
            a_, b_, c_, d_ = P[0][0], P[0][1], P[1][0], P[1][1]
            assert c_ % p == 0
            HPH = [[d_, c_ // p], [p * b_, a_]]
            R = mm(mm(mm(mm(mpow(A, S), mpow(B, n)), mpow(A, -1)), mpow(B, h)), mpow(A, Z))
            if HPH != R: errors.append(('(3)', p, u, v, w, HPH, R))
            Q = 4*v*u - 1; q = 4*v*w - 1
            if not (R[0][0] == -Q and R[0][1] == -2*t and R[1][1] == -q): errors.append(('(3)entries', p, u, v, w, R))
            # (4),(5)
            q0 = 4*n*S - 1; q1 = 4*h*Z - 1
            ok4 = q0*u == p*n - d and q1*w == p*h + d and q1 - q0 == 4*v*d and 0 < q0 < p and 0 < q1 < p and gcd(q0, d) == 1 and gcd(q1, d) == 1
            if not ok4: errors.append(('(4)', p, u, v, w))
            chi = lambda x: jacobi(x, p)
            ok5 = chi(q0) == jacobi(d, q0) and chi(q1) == -jacobi(d, q1) and chi(q1) == -chi(q0) and chi(Q) == -1
            if not ok5: errors.append(('(5)', p, u, v, w, chi(q0), chi(q1), chi(Q)))
            # (6) switch
            g = gcd(d, h)
            if (g * g * Z) % d == 0:
                a, b, f = d // g, h // g, w // g; D = g * g * Z // d
                assert w % g == 0
                ok = (q1 == 4*a*b*D - 1 and q1*f == p*b + a and (a + f) % b == 0 and p == 4*D*a*f - (a + f)//b
                      and F(4, p) == F(1, D*a*f) + F(1, p*b*D*a) + F(1, p*b*D*f))
                # tapes (f,Db,a) and (Da,b,Df) satisfy EISEN (7)
                U, V, Wt = f, D*b, a; U2, V2, W2 = D*a, b, D*f
                ok = ok and V*Wt == V2*U2 and V*U == V2*W2 and p*V2 == 4*U*V*Wt - U - Wt
                if not ok: errors.append(('(6)', p, u, v, w))
                stats['sw_ok'] += 1
                if len(examples_ok) < 5: examples_ok.append((p, u, v, w, n, h, d))
            else:
                stats['sw_fail'] += 1
                if len(examples_fail) < 8: examples_fail.append((p, u, v, w, n, h, d, g, Z))
print('PMAX', PMAX, stats)
print('errors', len(errors), errors[:10])
print('switch-available examples (p,u,v,w,n,h,d):', examples_ok)
print('switch (6) FAILS examples (p,u,v,w,n,h,d,g,Z):', examples_fail)

import json; json.dump(exc_list, open('data/z122/xreview/three_exhaustive_exc_%d.json'%PMAX,'w'))
```

### `gen_three_family.py`
```python
"""Generate all exceptional candidates (THREE (1)) with p<LIM: loop n,d,v,S (bounded by p>16n(4n+1)... lower bounds), h; Z=(nS+vd)/h."""
import sys
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
LIM=int(sys.argv[1]) if len(sys.argv)>1 else 20000
out=[]
# p=4uS-E >= 3uS >= 3 n E S, E>W>=(4n+1)S/v  => p > 2n(4n+1)S^2/v (p>4u(S-1)>=2uS) ; S>2vd
n=1
while 2*n*(4*n+1)*9 <= LIM:  # v>=1, S>=3
  d=1
  while True:
    found_v=False
    v=1
    while True:
      Smin=2*v*d+1
      if 2*n*(4*n+1)*Smin*Smin/v > LIM: break
      found_v=True
      S=Smin
      while 2*n*(4*n+1)*S*S/v <= LIM:
        for h in range(n+1, n*S+v*d+1):
          if (n*S+v*d)%h: continue
          Z=(n*S+v*d)//h
          if not S-Z>2*v*d: continue
          num=(4*n+1)*S+Z-1
          if num%v: continue
          W=num//v; E=W+4*d; u=n*E+d; w=h*W-d; p=4*u*S-E
          assert p==4*w*Z-W
          if p<LIM and p%4==1 and isprime(p) and v<p and 2*u<=p-1 and 2*w<=p-1:
            out.append((p,u,v,w,n,h,d,S,Z,W))
        S+=1
      v+=1
    if not found_v: break
    d+=1
  n+=1
out=sorted(set(out))
print(len(out)); print(out[:20])
import json; json.dump(out, open('data/z122/xreview/three_family_%d.json'%LIM,'w'))
```

### `check_family_opus.py`
```python
"""Run THREE §§1-2 checks on the complete (1)-family p<20000 (gen_three_family.py output): exceptional per BRIDGE ceilings, no partner, (2),(3),(4),(5),(6)."""
import json
from fractions import Fraction as F
from math import gcd
exec(open('data/z122/xreview/replay_three_opus.py').read().split("stats = dict")[0].replace("PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 600", "PMAX=0"))
L = json.load(open('data/z122/xreview/three_family_20000.json'))
bad = []; nsw = 0; teven = 0
for (p,u,v,w,n,h,d,S,Z,W) in L:
    Su,Eu,Ju,cu,Yu = side(p,u); Sw,Ew,Jw,cw,Yw = side(p,w)
    t = (4*u*v*w-u-w)//p
    exc = Yu > v and Yw > v and Yu < 2*v - F(1,2*w) and Yw >= 2*v - F(1,2*u)
    nopartner = (v*w) % t != 0
    nf = normal_form(p,u,v,w) == (n,h,d) and normal_form(p,w,v,u) is None
    P = mm(mm(mpow(A,u),mpow(B,v)),mpow(A,w)); HPH = [[P[1][1], P[1][0]//p],[p*P[0][1], P[0][0]]]
    R = mm(mm(mm(mm(mpow(A,S),mpow(B,n)),mpow(A,-1)),mpow(B,h)),mpow(A,Z))
    q0 = 4*n*S-1; q1 = 4*h*Z-1; Q = 4*v*u-1
    s5 = jacobi(q0,p) == jacobi(d,q0) == -jacobi(q1,p) and jacobi(Q,p) == -1
    if t % 2 == 0: teven += 1
    g = gcd(d,h); sw = (g*g*Z) % d == 0
    if sw:
        a,b,f = d//g,h//g,w//g; D0 = g*g*Z//d; nsw += 1
        sw_ok = F(4,p) == F(1,D0*a*f)+F(1,p*b*D0*a)+F(1,p*b*D0*f)
    else: sw_ok = True
    if not (exc and nopartner and nf and HPH == R and s5 and sw_ok and q0*u == p*n-d and q1*w == p*h+d): bad.append((p,u,v,w))
print('family', len(L), 'bad', bad[:5], 'switch available', nsw, 'even t', teven)
```

### `replay_three_s3_opus.py`
```python
"""Independent replay of THREE §3 (aa274a9fc), Opus xreview.
Relaxed set: (1) without S-Z>2vd, actual ceilings J=2n+1,J'=2h,c=W+2d,c'=2d (2d<W), Y_u>=v/2; p prime 1 mod 4, exhaustive candidates.
Checks: (8) matrices for all i; k-range == (7) condition; winding one of the signed walk via Rademacher Phi;
uniqueness of (E,d) among walks sharing a projected g slit (downstairs test p | (Y1 Y2^-1)_12 and H0-integrality), and
no integral H0 between an original and a reflected walk (incl. same candidate)."""
import sys
from fractions import Fraction as F
from math import gcd, floor
sys.path.insert(0, 'data/z122/xreview')
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1200
def isprime(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True
def mm(X, Y):
    return [[X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]],
            [X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]
def inv(X): return [[X[1][1], -X[0][1]], [-X[1][0], X[0][0]]]
def mpow(X, k):
    if k < 0: X = inv(X); k = -k
    R = [[1,0],[0,1]]
    for _ in range(k): R = mm(R, X)
    return R
A = [[1,0],[2,1]]; B = [[1,-2],[0,1]]
def word(*runs):
    R = [[1,0],[0,1]]
    for L, e in runs: R = mm(R, mpow(L, e))
    return R
# Rademacher Phi
def dedekind(h, k):
    k = abs(k); s = F(0)
    def saw(x):
        if x.denominator == 1: return F(0)
        return x - floor(x) - F(1, 2)
    for r in range(1, k):
        s += saw(F(r, k)) * saw(F(h*r, k))
    return s
def Phi(M):
    a, b, c, d = M[0][0], M[0][1], M[1][0], M[1][1]
    if c == 0: return F(b, d)
    sg = 1 if c > 0 else -1
    return F(a + d, c) - 12*sg*dedekind(d, c)
def side(p, u):
    S = p//(4*u) + 1; E = 4*u*S - p; J = (2*u)//E + 1; c = J*E - 2*u
    return S, E, J, c, F(2*S*J - 1, c)
def relaxed(p, u, v, w):
    S, E, J, c, Yu = side(p, u); Z, W, Jp, cp, Yw = side(p, w)
    if E - W <= 0 or (E - W) % 4: return None
    d = (E - W)//4
    if (u - d) <= 0 or (u - d) % E: return None
    n = (u - d)//E
    if (w + d) % W: return None
    h = (w + d)//W
    if n < 1 or h < 1: return None
    if h*Z - n*S != v*d or v*W != (4*n+1)*S + Z - 1: return None
    if not (J == 2*n+1 and Jp == 2*h and c == W + 2*d and cp == 2*d): return None
    if not (2*Yu >= v): return None
    return dict(p=p,u=u,v=v,w=w,S=S,E=E,Z=Z,W=W,n=n,h=h,d=d,Yu=Yu,strict=(S - Z > 2*v*d))
stats = dict(relaxed=0, strict=0, nonstrict=0, h_le_n=0, pairs=0, same_slit_orig=0, H0int_orig=0, H0int_refl=0, phi_checked=0)
errors = []; nonstrict_ex = []
by_p = {}
for p in range(5, PMAX, 4):
    if not isprime(p): continue
    half = (p-1)//2
    for u in range(1, half+1):
        for w in range(1, half+1):
            v = (u + w) * pow(4*u*w % p, -1, p) % p
            if v == 0: continue
            r = relaxed(p, u, v, w)
            if r: by_p.setdefault(p, []).append(r)
D = lambda p: [[p,0],[0,1]]
for p, L in sorted(by_p.items()):
    for r in L:
        stats['relaxed'] += 1; stats['strict' if r['strict'] else 'nonstrict'] += 1
        if r['h'] <= r['n']: stats['h_le_n'] += 1
        if not r['strict'] and len(nonstrict_ex) < 6: nonstrict_ex.append((p, r['u'], r['v'], r['w'], r['n'], r['h'], r['d']))
        u, v, w, S, E, Z, W, n, h, d = (r[k] for k in 'u v w S E Z W n h d'.split())
        q0 = 4*n*S - 1
        # (3) in original g chart: g word
        P = word((A,u),(B,v),(A,w))
        g = word((B,-S),(A,-n),(B,1),(A,-h),(B,-Z))
        # D P D^-1 == g ?  (g(gamma)=D gamma D^-1); compare projectively
        DPD = [[P[0][0], p*P[0][1]], [F(P[1][0], p), P[1][1]]]
        if not (DPD == g or DPD == [[-x for x in row] for row in g]): errors.append(('g-word', p, u, v, w))
        # winding: (Phi+2e)/3 on f and g, nu = ((Phi+2e)f - (Phi+2e)g)/12
        ef = u + v + w; eg = -S - n + 1 - h - Z
        nu = ((Phi(P) + 2*ef) - (Phi(g) + 2*eg)) / 12
        if not ((Phi(P) + 2*ef) == 9 and (Phi(g) + 2*eg) == -3 and nu == 1): errors.append(('winding', p, u, v, w, Phi(P), Phi(g)))
        stats['phi_checked'] += 1
        # (8) and (7)
        Y = word((B,-S),(A,-n))
        imax = -1
        for i in range(0, v+1):
            X = word((A,u),(B,i))
            M = mm(mm(inv(Y), [[p,0],[0,1]]), X)
            k = q0 + 4*i*d; l = S - i*E
            if M != [[-E, -2*l],[2*d, -k]]: errors.append(('(8)M', p, u, v, w, i, M))
            N = mm(inv(B), M)
            if N != [[-W, -2*(l+k)],[2*d, -k]]: errors.append(('(8)N', p, u, v, w, i))
            in7 = (2*i - 1 < r['Yu'])
            inK = k < F(p, E - 2*d) + 2*d
            if in7 != inK: errors.append(('(7)vsK', p, u, v, w, i))
            if in7: imax = i
        if not (r['Yu'] < 2*v): errors.append(('Yu<2v', p, u, v, w))
        r['M0'] = [[-E, -2*S],[2*d, -q0]]
        r['N0'] = [[-W, -2*(S+q0)],[2*d, -q0]]
        r['R0'] = [[-W, 2*(S+q0)],[-2*d, -q0]]   # reflection J0 N0 J0 (projective)
        r['Y'] = Y
    for i1, r1 in enumerate(L):
        for i2, r2 in enumerate(L):
            M1inv = inv(r1['M0'])
            # reflected comparison, including i1==i2
            H = mm(M1inv, r2['R0'])
            if all(x % p == 0 for row in H for x in row):
                stats['H0int_refl'] += 1; errors.append(('refl-int', p, r1['u'], r2['u']))
            if i2 <= i1: continue
            stats['pairs'] += 1
            H = mm(M1inv, r2['M0'])
            same = (r1['E'], r1['d']) == (r2['E'], r2['d'])
            if all(x % p == 0 for row in H for x in row):
                stats['H0int_orig'] += 1
                if not same: errors.append(('H0-int-diff', p, r1['u'], r2['u']))
            YY = mm(r1['Y'], inv(r2['Y']))
            if YY[0][1] % p == 0:
                stats['same_slit_orig'] += 1
                if not same: errors.append(('slit-diff', p, r1['u'], r2['u']))
    # nesting at fixed (E,d): k sets = class from q0 to common bound
print('PMAX', PMAX, stats)
print('relaxed per p (first 12):', [(p, len(L)) for p, L in sorted(by_p.items())][:12])
print('nonstrict examples (p,u,v,w,n,h,d):', nonstrict_ex)
print('errors', len(errors), errors[:10])
```

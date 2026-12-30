# Hostile review: z133 `notes/z133/TWODIC.md` at `3417508f6` (Opus 5.5, cross-lab of Astra work)

**Verdict: ACCEPT-WITH-FIXES.** The mathematics I checked is correct: the §1 seed, the §2 relative-interpolation lemma
including its integral constant `C_m`, the §2 calibration at m=2, and the §3 twist and class-three descent.
The required fixes concern form and scope. The note's target ("the proposed pro-2 criterion", "the proposed `4p^8`
cutoff") is undefined anywhere in the repository. The real GLN hypothesis, which I checked against the pinned source,
needs to be stated. Two limitations belong in §0 rather than being implicit. No CLAIMED proof or disproof of ES is
involved. **Triage:** BARRIER-SCOPED, agreed: one FRONTIER §6 line, STATUS delta none.

Scope of this review: diff `64dabdfcc..3417508f6`, which is the one 83-line note. It adds no scripts or data.

## 1. What I checked, and how

| item | method | result |
|---|---|---|
| §1 congruences (g class, `(k/g)=1`, `(−p/k ∣ g)=1`, `(E,g−1)=2`, solvability of `kQ^E≡−p (g)`) | by hand | ✓ `g=2kh′−1≡7 (8)` for both k; the 32nd powers mod g are the squares |
| `gx=ph+Q^E` divisible; `t₃=Q^E/(xy)`; `kxy/p=(g+1)x`; `Q∤xy` | by hand and replay | ✓ |
| 2-adic claims: `v₂(x)=0`, `v₂(y)=1`, `v₂(x+1)=1`, `v₂(x−1)=2`, all 21 pairwise differences of `{0,1,w,r,s,R,S}` in `[−1,3]`, `v₂(t)=(0,−1,−1)` | by hand (full table) and replay | ✓ The condition `h′(p−k)≡1 (4)` is exactly what pins `v₂(x−1)=2`. `Q≡3 (8)` is not used in §1, only in §2 |
| "all other primes pass": for q≠Q with `v_q(t_i)<0`, `v_q(1−t_i)=v_q(t_i)` | by hand | ✓ (including q=p and q∣x) |
| Concrete instances (k,p) = (8,131), (8,241), (4,409), (4,2521), (4,13): least g and Q, and every assertion above | replay (script below) | ✓ all asserts pass. For example 8/131 gives g=239, h=30, Q=691, and x has 89 digits |
| F2: 8/131 and 8/241 are **not** sums of three positive unit fractions | exhaustive search over `x≤y≤z` | ✓ none. For contrast, 4/409, 4/2521 and 4/3361 are representable (F4 is about restricted-family zeros, as the note says) |
| §2 Poitou–Tate image = annihilator of `L_A`. Passage from the finite levels: `L_A` in `H¹(G_B,D)` contains the images of the level-n locally-zero classes, so orthogonality to `L_A` suffices at every level, and compactness gives the limit. Descent of classes that are locally zero at A from `G_{B∪A}` to `G_B` | line by line | ✓ |
| Finite A attaining `∩ L_{a}` (Artinian `H¹(G_B,D)`) | line by line | ✓ |
| (1) by Chebotarev plus closedness: the kernel of f−1 on `D⁻` is killed by `2^{B′}`, and the divisible trivial `D₀` lets one pick the primitive in the finite `D[2^{N+B′}]` | line by line | ✓ This is the key step, and it is right. Also `v₂(χ^n−1)=v₂(3^n−1)` for `χ≡3 (8)` |
| Bound `2^{B″}` at Q (unramified H¹ = 0, inertia part killed by `Q^j−1`); then `D₀∩(Fτ−1)D` is killed by `2^{B′}`; F and Fτ generate `G_Q` | line by line | ✓ |
| Calibration: `C₂=4`; `H²(G_Q,ℤ₂(2))≅ℤ/2` because `v₂(Q−1)=1`, so `2κ(Q)` lifts; `2^4·2=32=E`; zero cocycle on the fixed `G_{ℚ₂}` | by hand | ✓ |
| §3: T is abelian, `0→∧²H→T→ℤ₂(1)→0`, `∧²H≅ℤ₂(2)^{15}`; the twist `c·s` is a section mod `Γ₃Π`; Kummer change in `S−w` only; IA/Johnson `Γ₃Π→J₃` acts trivially on `F/Γ₄F`; the pro-2 factorisation via the Frattini criterion | line by line | ✓ |
| z is not the Kummer class of a rational (`ℚ₂^×→(ℚ₂^×)^∧` is injective); `∑ v_q(z) log₂ q=0` | by hand | ✓ |
| GLN hypothesis content | fetched `Challenge.lean` at the pin. SHA-256 `7192667d…1e54e1d` matches z132. Read L36425–48, 37205–07, 37713 | see F2 below: **the note's "only 2-adic geometry" is the correct reading** |

**Not checked:**
* The §3 paragraph that reads the Kummer cocycles of `(z_i−z_j)/(z_l−z_j)` off the conjugators of the class-two outer
  action (tangential base at ∞, orientation conventions). It is standard (Ihara/Nakamura type) and I judge it plausible.
  I did not re-derive its signs.
* The comparison and exactness of the profinite configuration-space sequence, beyond the sketch given.
* The existence of the specific A and z beyond the lemma: no numeric instance of A was computed, and none is needed.

Replay (Python 3, sympy; ulimit 2 GB; runs in under 5 s):

```python
from fractions import Fraction as Fr
from sympy import isprime, legendre_symbol as L, nextprime
import math
def rep3(k,p):
    t=Fr(k,p)
    for x in range(p//k+1, 3*p//k+2):
        r1=t-Fr(1,x)
        if r1<=0: continue
        for y in range(max(x,math.ceil(1/r1)), int(2/r1)+1):
            r2=r1-Fr(1,y)
            if r2>0 and r2.numerator==1 and r2.denominator>=y: return (x,y,r2.denominator)
for k,p in [(8,131),(8,241),(4,409),(4,2521),(4,3361)]: print(k,p,rep3(k,p))
def v(fr,q=2):
    a,b=fr.numerator,fr.denominator; c=0
    while a%q==0: a//=q; c+=1
    while b%q==0: b//=q; c-=1
    return c
E=32
for k,p in [(8,131),(8,241),(4,409),(4,2521),(4,13)]:
    hp=next(h for h in range(1,10**5) if (h*(p-k))%4==1 and isprime(2*k*h-1) and L(p,2*k*h-1)==-1)
    h=2*hp; g=k*h-1
    assert g%8==7 and math.gcd(E,g-1)==2 and L(k,g)==1 and L((-p)%g,g)==1
    Q=3
    while not (Q%8==3 and (p*h)%Q and (k*pow(Q,E,g)+p)%g==0): Q=nextprime(Q)
    x=(p*h+Q**E)//g; y=p*h; assert (p*h+Q**E)%g==0
    w=Fr(k,p); r=Fr(1,x); s=r+Fr(1,y); R=1+r; S=1+s; t3=w-s
    assert t3==Fr(Q**E,x*y) and 0<r<s<w<1<R<S and x%Q and y%Q and v(t3,Q)==E and v(1-t3,Q)==0
    M=[Fr(0),Fr(1),w,r,s,R,S]
    assert all(-1<=v(a-b)<=3 for i,a in enumerate(M) for b in M[i+1:])
    assert v(Fr(x))==0 and v(Fr(y))==1 and v(Fr(x+1))==1 and v(Fr(x-1))==2 and [v(r),v(Fr(1,y)),v(t3)]==[0,-1,-1]
```

## 2. Debate: the plausible failure points I stress-tested

**F1. Is the "pro-2 criterion" that the note bars actually GLN's?** The note bars "the proposed pro-2 criterion" and "the
proposed `4p^8` cutoff". Neither is defined in the note. `git grep` at `3417508f6` finds `4p^8` only in unrelated contexts
(z100 denominator caps, z108). So a reader cannot tell which test is barred. **Required fix (§0 Result/Scope and the
Interface).** State the decoder explicitly:
* the full GLN hypothesis;
* then the curve with rational cusps;
* then the rational differences;
* the zero test `v_q(t_i)≤0` together with the signs;
* hence `k/p=1/x+1/y+1/z`.

Say that the barred object is the class-three truncation of the *existence* half. If `4p^8` is a ramification bound on Σ
from the z133 plan, define it and point to its source; otherwise delete it.

**F2. Does the fake pass the real GLN hypothesis, or only a straw test?** My first suspicion was a straw test. The fake is
visibly non-geometric locally at Q: `v_Q(S−w)=32=v_Q(w−s)`, yet `v_Q(S−s)=0`, which violates the ultrametric inequality
for any `ℚ_Q`-point. The only cuspidal candidate (the packet at the cusp s) needs `χ_Q(s−z)=χ_Q(S−z)` for z = 0, 1, r, R.
In all five replayed instances at least one of these fails. A test with local geometricity at odd primes would therefore
reject the fake already on `Π^ab`. **However**, the pinned `IsGeometricWithCusps` (L36425–48) is exactly:
* unramified at cofinitely many places;
* a local curve with matching group **only at the places above the pro-p prime** (`(p : 𝓞 K) ∈ v.asIdeal`).

`ProPLawWithCuspsAtEveryPrime` (L37205–07) then concludes `IsPuncturedCurve`. So the hypothesis imposes no local
condition at Q or at A. The note's "only 2-adic geometry" is the faithful reading, and the barrier is not a straw man.
**Required fix:** quote this content of the definition in the note. Its "Why these screens" paragraph gives only the
predicate name. Also add one sentence saying the fake fails local geometricity at Q, with or without cusps (cusp-at-s
mismatches in the replayed cases). Any decoder that adds odd-place local tests kills this particular fake at the abelian
level, so the barrier covers only tests that, like GLN's hypothesis, look at 2 alone.

**F3. Σ is not controlled.** Σ = B ∪ A contains:
* every prime of collision of the marks. These include the prime divisors of x, x±1, `p−kx`, … with x about `Q^32/g`
  (89 digits already at p=131).
* the A of the lemma, which comes from an Artinian-stabilisation argument with no size bound.

The Scope line says this. **Required fix:** carry it into the Result sentence as well ("with ramification set depending
on the construction and not bounded in p"). Any version of the criterion with Σ bounded in terms of p is untouched by
this note.

**F4. Outer action versus extension.** GLN's `Extension K` is a group extension of `G_K` by Δ with cusp groups. The note
produces an **outer** action of `G_{ℚ,Σ}(2)` on `F/Γ₄F`. That quotient has nontrivial centre, so an outer action does not
determine an extension, and it may not lift to one: there is an obstruction in `H²(G, Z(F/Γ₄F))`. The class-three
section does not obviously provide one either. `Γ₃Π` acts on `F/Γ₄F` by *inner* automorphisms, not trivially, so the
configuration-space extension does not descend along `π₁(V)→π₁(V)/Γ₃Π`. The note claims only an outer action, so this is
**not an error**. It is one more gap between the construction and a truncated GLN object. **Fix:** one clause in Scope.

**F5. Moving mark and sensor choice.** S is the base point of Π, so it is the right moving mark. The sensor `S−w=1−t₃`
is forced: t₃ is a fixed difference and cannot move under a section twist, and `1−t₁=1−r` and `1−t₂=R−s` are also
fixed. So `1−t₃` is the only complement visible through S. `K(S−s)=0` stays 0 because the displacement lies on the w-axis.
At a ∈ A, `v_a(t_i)=0`, so the zero test is vacuous there. This part is ✓ and well chosen.

**F6. Is the lemma trivial or known?** It is a relative Grunwald–Wang / Poitou–Tate interpolation with auxiliary
ramification. Such statements are standard in spirit (e.g. the Ramakrishna/Taylor style of "allow auxiliary primes to
kill the dual Selmer"). The explicit integral exponent `C_m`, uniform in u, is a clean touch. It is correct, but the note
should not suggest novelty. **Fix:** say "standard type; the constant is ours" or similar.

**F7. Labels.** "PROVED rel. the classical inputs" fits §1, the §2 lemma and the §3 twist and descent. The §3
Kummer-coordinate dictionary should read "rel. standard (Ihara/Nakamura) description, conventions not re-derived" or
carry a citation. "Interpretation for the GLN route: Assessment" is right.

## 3. Required fixes by location

1. **§0 Result/Scope and the Interface:** define the barred test (F1), or delete `4p^8`. Add "Σ unbounded in p" to the
   Result sentence (F3). Add "outer action only, no extension of G by `F/Γ₄F`" to Scope (F4).
2. **"Why these screens":** quote what `IsGeometricWithCusps` actually requires: cofinite unramifiedness and local
   geometricity only above 2 (F2). Add one sentence that the fake is non-geometric at Q even with cusps, so tests with
   odd-place local conditions are not covered.
3. **§2:** fix the notation clashes. B is both the place set and the root of `B′, B″`; b is both `b_j` and `b=K(S−w)` in
   §1; "Q" is both the prime and the local subscript. Add an attribution line for the lemma type (F6).
4. **§3:** label or cite the Kummer-coordinate dictionary (F7).
5. **Interface:** the sentence "Class at ∞ below means the real place when referring to signs, the eighth label when
   referring to marks" is garbled. Rewrite it. Explain "class three": a section mod `Γ₃Π`, giving an outer action on
   `F/Γ₄F`. Explain or drop "avoids paying the tied divisor only at low weight".
6. **Replay:** add a small script (for example the one above) certifying the §1 arithmetic and the F2 non-representability
   of 8/131 and 8/241. Update the Review line.

None of these fixes blocks the triage. The 6th FRONTIER line can be drafted now: "Class-three truncations of the GLN
pro-2 hypothesis (local at 2 only, Σ unbounded) pass dyadic matching, signs and valuation-zero tests at every prime p>k,
including the numerator-8 failures 131, 241; any decoder must use the full pro-2 kernel or odd-place/Σ-bounded conditions
(z133 TWODIC)."
